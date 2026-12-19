#!/usr/bin/env python3
"""Build hub/data/spot-status.json (B1): one status per of the 109 places for today.

Synthesis: spot-closures rules (weekday/nth/holiday/palace shift) +
spots.json notices active today + today-alerts rows carrying spotNo.
Unobserved places (verifiedCoverage weekly.behind) are 'unknown' and never
produce a saved-change alert. Run in the dawn chain after the map-pack patch:
  python3 scripts/build_spot_status.py [--date YYYY-MM-DD]
"""
import argparse, json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KST = timezone(timedelta(hours=9))
WD = ["sun", "mon", "tue", "wed", "thu", "fri", "sat"]  # w: 0 Sunday .. 6 Saturday


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def js_weekday(d):  # python Mon=0 -> JS Sun=0
    return (d.weekday() + 1) % 7


def nth_weekday(d):
    return (d.day - 1) // 7 + 1


def closure_reason(rule, d, holidays):
    """Return reason string if the place is shut on d by its published rule."""
    if not rule:
        return None
    hol_kinds = {h["kind"] for h in holidays if h["date"] == d.isoformat()}
    # palace shift: closing weekday on a public holiday -> open that day,
    # the next non-holiday becomes the closing day.
    if rule.get("shift"):
        w = rule.get("w") or []
        if js_weekday(d) in w and hol_kinds:
            return None
        prev = d - timedelta(days=1)
        prev_hol = {h["date"] for h in holidays}
        if js_weekday(prev) in w and prev.isoformat() in prev_hol and d.isoformat() not in prev_hol:
            return "regular_" + WD[js_weekday(prev)] + "_shift"
    for kind in rule.get("hol") or []:
        if kind == "ph" and hol_kinds:
            return "holiday_" + sorted(hol_kinds)[0]
        if kind in hol_kinds:
            return "holiday_" + kind
    w = rule.get("w") or []
    if js_weekday(d) in w:
        nth = rule.get("nth")
        if nth and nth_weekday(d) not in nth:
            return None
        return "regular_" + WD[js_weekday(d)]
    return None


def notice_active(n, d):
    if not n:
        return False
    frm, to = n.get("from"), n.get("to")
    if frm and d.isoformat() < frm:
        return False
    if to and d.isoformat() > to:
        return False
    return bool(frm or to)


def build(d):
    spots_doc = load("hub/data/spots.json")
    closures = load("hub/data/spot-closures.json")
    alerts = load("hub/data/today-alerts.json")
    cov = (spots_doc.get("meta") or {}).get("verifiedCoverage") or {}
    behind = set((cov.get("weekly") or {}).get("behind") or [])
    alert_by_spot = {}
    for a in alerts.get("alerts") or []:
        no = a.get("spotNo")
        if isinstance(no, int) and (not a.get("from") or a["from"] <= d.isoformat()) \
                and (not a.get("to") or d.isoformat() <= a["to"]):
            alert_by_spot[no] = a
    out = {}
    for s in spots_doc["spots"]:
        no = s["no"]
        entry = {
            "status": "open",
            "verified": s.get("verified") or "",
            "city": s.get("city") or "",
            "grp": s.get("grp") or "",
            "name": {k: s.get(k) or s.get("en") or "" for k in ("en", "ja", "zh", "cn", "es")},
        }
        if no in behind:
            entry["status"] = "unknown"
        else:
            reason = closure_reason((closures.get("spots") or {}).get(str(no)), d,
                                    closures.get("holidays") or [])
            if reason:
                entry.update(status="closed_today", reason=reason,
                             **{"from": d.isoformat(), "to": d.isoformat()})
            elif no in alert_by_spot:
                a = alert_by_spot[no]
                entry.update(status="notice", reason="notice",
                             **{"from": a.get("from") or d.isoformat(),
                                "to": a.get("to") or d.isoformat()})
            elif notice_active(s.get("notice"), d):
                n = s["notice"]
                entry.update(status="notice",
                             reason="hours_change" if n.get("kind") == "service-change" else "notice",
                             **{"from": n.get("from") or d.isoformat(),
                                "to": n.get("to") or d.isoformat()})
        out[str(no)] = entry
    return {
        "meta": {
            "updated": d.isoformat(),
            "checkedAt": datetime.now(KST).strftime("%Y-%m-%dT%H:%M+09:00"),
            "coverage": {"checked": cov.get("checked", 105), "total": cov.get("total", 109)},
            "rule": "open|closed_today|notice|unknown; unknown = unobserved, never alerts. "
                    "Built by scripts/build_spot_status.py from spot-closures + spots notices + today-alerts spotNo.",
        },
        "spots": out,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date")
    args = ap.parse_args()
    d = date.fromisoformat(args.date) if args.date else datetime.now(KST).date()
    doc = build(d)
    p = ROOT / "hub/data/spot-status.json"
    p.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    from collections import Counter
    print(d, Counter(v["status"] for v in doc["spots"].values()))


if __name__ == "__main__":
    main()
