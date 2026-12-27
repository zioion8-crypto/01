#!/usr/bin/env python3
"""Observed log extractor (841 §2, 2026-12-27).

Reads the daily snapshot commit for --date (the newest commit whose
hub/data/spot-status.json meta.updated == date) and, from that same commit,
spots / spot-closures / holiday-open / today-alerts / rich records. Never
recomputes the past from current HEAD data. No snapshot -> fails with
not_observed; nothing is estimated.

Output hub/data/observed/<date>.json + index.json (or --out DIR for dry runs).
Corrections come from hub/data/observed-corrections.json (append-only).
No network. Usage: python3 scripts/build_observed_report.py --date 2027-01-01
"""
import argparse, json, subprocess, sys
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KST = timezone(timedelta(hours=9))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_spot_status import closure_reason  # pure rule function

METHOD_GLOSSARY = {
    "operator_page": "The operator's own published page for the place.",
    "operator_rule": "The operator's published opening/closing rule, applied to the date.",
    "operator_notice": "A dated notice the operator published for that day.",
    "map_app": "The status shown in a map app that day.",
    "not_observed": "Not observed that day; no claim is made.",
}


def git_show(sha, path):
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"{sha}:{path}"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return None
    try:
        return json.loads(r.stdout)
    except ValueError:
        return None


def find_snapshot(target):
    r = subprocess.run(["git", "-C", str(ROOT), "log", "--format=%H", "--",
                        "hub/data/spot-status.json"],
                       capture_output=True, text=True)
    for sha in r.stdout.split():
        doc = git_show(sha, "hub/data/spot-status.json")
        if doc and (doc.get("meta") or {}).get("updated") == target:
            return sha, doc
    return None, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True)
    ap.add_argument("--out", default=None, help="output dir (default hub/data/observed)")
    a = ap.parse_args()
    target = a.date
    d = date.fromisoformat(target)

    sha, status_doc = find_snapshot(target)
    if not sha:
        print(f"not_observed: no snapshot commit with meta.updated == {target}; "
              "refusing to estimate", file=sys.stderr)
        return 2
    meta = status_doc.get("meta") or {}
    if not str(meta.get("checkedAt", "")).startswith(target):
        print(f"not_observed: snapshot checkedAt {meta.get('checkedAt')} is not {target}",
              file=sys.stderr)
        return 2

    spots_doc = git_show(sha, "hub/data/spots.json") or {}
    closures = git_show(sha, "hub/data/spot-closures.json") or {}
    hopen = git_show(sha, "hub/data/holiday-open.json") or {}
    alerts_doc = git_show(sha, "hub/data/today-alerts.json") or {}
    open_today = git_show(sha, "hub/data/open-today.json")  # may be absent

    holidays = closures.get("holidays") or []
    hol_today = [h for h in holidays if h.get("date") == target]
    kind = hol_today[0]["kind"] if hol_today else None
    hol_name = ((hol_today[0].get("n") or {}).get("en") if hol_today else None)
    # holiday-open key for this date's kind (christmas/newyear/seollal)
    kinds_map = (hopen.get("meta") or {}).get("kinds") or {}
    hol_key = next((k for k, ks in kinds_map.items() if kind in ks), None)
    sources = (hopen.get("meta") or {}).get("sources") or {}
    alert_by_spot = {}
    for al in alerts_doc.get("alerts") or []:
        no = al.get("spotNo")
        if isinstance(no, int) and (not al.get("from") or al["from"] <= target) \
                and (not al.get("to") or target <= al["to"]):
            alert_by_spot[no] = al

    rows = []
    for s in spots_doc.get("spots") or []:
        no = int(s["no"])
        st_entry = (status_doc.get("spots") or {}).get(str(no)) or {}
        checked_status = st_entry.get("status") or "unknown"
        reason_rule = closure_reason((closures.get("spots") or {}).get(str(no)), d, holidays)

        # column 1: official rule / notice
        entry = (hopen.get("spots") or {}).get(str(no)) or {}
        hol_entry = (entry.get("h") or {}).get(hol_key) if hol_key else None
        if hol_entry:
            src = sources.get(entry.get("src")) or {}
            official = {"st": hol_entry.get("st"), "why": hol_entry.get("why"),
                        "label": f"{hol_entry.get('st')} ({hol_entry.get('why')})",
                        "src": src.get("name") or entry.get("src"),
                        "url": src.get("url"), "notice_on_file": True}
        elif reason_rule:
            official = {"st": "closed", "why": reason_rule,
                        "label": f"closed by published rule ({reason_rule}); "
                                 "no operator notice on file",
                        "src": None, "url": None, "notice_on_file": False}
        elif no in alert_by_spot:
            official = {"st": "notice", "why": "notice", "label": "notice on the day",
                        "src": None, "url": None, "notice_on_file": True}
        else:
            official = {"st": "not_published", "why": None,
                        "label": "no published status for this date on file",
                        "src": None, "url": None, "notice_on_file": False}

        notice = None
        if no in alert_by_spot:
            al = alert_by_spot[no]
            notice = (al.get("brief") or {}).get("en") or (al.get("title") or {}).get("en")
        elif isinstance(s.get("notice"), dict) and s["notice"].get("from") \
                and s["notice"]["from"] <= target <= (s["notice"].get("to") or target):
            notice = s["notice"].get("en")

        rich = (git_show(sha, f"hub/data/rich/{no}.json") or {}).get("rich") or {}
        src_url = rich.get("sourceUrl")

        if checked_status == "unknown":
            method = "not_observed"
        elif checked_status == "notice":
            method = "operator_notice"
        elif str(rich.get("checkedAt") or "").startswith(target) and src_url:
            method = "operator_page"
        else:
            method = "operator_rule"

        # column 3: difference, neutral wording only
        diff = None
        if checked_status == "unknown":
            diff = "Not observed on the day (no claim made)."
        elif official["st"] == "open" and checked_status == "closed_today":
            diff = (f"Published as open; our check on {target} recorded it closed"
                    f" (reason {st_entry.get('reason')}). It differed from the published rule.")
        elif official["st"] == "closed" and official["notice_on_file"] \
                and checked_status == "open":
            diff = ("Published as closed; our check recorded it open. "
                    "It differed from the published rule.")
        elif checked_status == "notice" and official["st"] in ("open", "closed"):
            diff = f"Notice on the day: {notice or st_entry.get('reason') or 'notice'}."
        elif hol_key and not hol_entry and reason_rule and kind in (
                ((closures.get("spots") or {}).get(str(no)) or {}).get("hol") or []):
            diff = ("Rule says closed; no operator notice on file — "
                    "not listed on the holiday page.")

        rows.append({
            "no": no, "city": s.get("city"), "cat": s.get("cat"), "grp": s.get("grp"),
            "name": {"en": s.get("en"), "ja": s.get("ja"), "tw": s.get("zh"),
                     "cn": s.get("cn"), "es": s.get("es") or s.get("en")},
            "official": official,
            "checked": {"status": checked_status, "reason": st_entry.get("reason"),
                        "verified": st_entry.get("verified"),
                        "checkedAt": meta.get("checkedAt")},
            "difference": diff, "method": method, "notice": notice, "srcUrl": src_url,
        })

    counts = Counter(r["checked"]["status"] for r in rows)
    corr_path = ROOT / "hub" / "data" / "observed-corrections.json"
    corrections = []
    if corr_path.exists():
        all_corr = json.loads(corr_path.read_text(encoding="utf-8"))
        corrections = [c for c in all_corr if c.get("date") == target]
    doc = {
        "meta": {
            "date": target,
            "holiday": {"kind": kind, "name": hol_name, "key": hol_key},
            "snapshotCommit": sha,
            "snapshotTakenAt": meta.get("checkedAt"),
            "generatedAt": datetime.now(KST).strftime("%Y-%m-%dT%H:%M+09:00"),
            "total": len(rows),
            "coverage": {"checked": len(rows) - counts.get("unknown", 0),
                         "open": counts.get("open", 0),
                         "closed": counts.get("closed_today", 0),
                         "notice": counts.get("notice", 0),
                         "unknown": counts.get("unknown", 0),
                         "difference": sum(1 for r in rows if r["difference"]
                                   and r["checked"]["status"] != "unknown")},
            "license": "CC BY 4.0",
            "citation": f"Korea Travel Bible, observed log {target}, "
                        f"https://koreatravelbible.com/observed/{target}/ (CC BY 4.0)",
            "methodGlossary": METHOD_GLOSSARY,
            "ruleSource": "hub/data/spot-closures.json + hub/data/holiday-open.json "
                          f"at snapshot commit {sha[:7]}; checked status from "
                          "hub/data/spot-status.json at the same commit.",
            "openTodayPresent": open_today is not None,
        },
        "rows": rows,
        "corrections": corrections,
    }
    out_dir = Path(a.out) if a.out else ROOT / "hub" / "data" / "observed"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / f"{target}.json").write_text(
        json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    idx_path = out_dir / "index.json"
    dates = []
    if idx_path.exists():
        dates = json.loads(idx_path.read_text(encoding="utf-8")).get("dates") or []
    if target not in dates:
        dates.append(target)
    idx_path.write_text(json.dumps(
        {"dates": sorted(dates),
         "updated": datetime.now(KST).strftime("%Y-%m-%d")},
        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(target, "rows", len(rows), dict(counts),
          "difference", doc["meta"]["coverage"]["difference"],
          "snapshot", sha[:7], meta.get("checkedAt"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
