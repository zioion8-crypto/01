#!/usr/bin/env python3
"""Split hub/data/spots.json into the public file and the locked file (2093 A-4).

SUPERSEDED 2026-12-14 (#111224): the chairman ended the paywall, so there is no
free boundary left to compute. meta.freeOpen marks the free-open state and this
script refuses to run against it; scripts/build_spots_public.py now writes
spots.public.json as all 109 places, and no page reads a locked file. Kept as the
record of how the split was built for the pass era, and for the Worker's KV shape.

  spots.public.json  free day-1 places in full + locked places as metadata
                     only (area and category; no coordinates — 2096 §4.1).
                     A locked place also carries its dated notice as
                     notice{kind,from,to,asOf} — no prose, no name — so the
                     locked card can say "closure notice" (P2-NOTICE-LOCK).
                     Safe to commit to the public repo.
  spots.locked.json  the locked places in full, for the Worker KV upload.
                     NEVER commit this to the public repo: the script
                     refuses to write it inside a git working tree.

Free boundary (2093 decision 6, widened 2026-12-13): the 7 stops of the Seoul
day-1 route (meta.freePreview.day1.stops) plus the regional full samples in
meta.freePreview.samples (one Busan, one Jeju). Everything else is locked.

The script self-checks and prints: total / free / locked counts, missing
places, and leaked locked names, addresses or map links in the public
file. Any leak or missing place exits non-zero.

Usage:
  python3 scripts/split_spots.py \
      [--in hub/data/spots.json] \
      [--public-out hub/data/spots.public.json] \
      --locked-out /path/outside/the/repo/spots.locked.json \
      [--report /path/to/report.md]
"""
import argparse
import copy
import json
import pathlib
import sys

# Fields a locked place may expose publicly. No name (en/cn/zh/ja/kr),
# no address (addr/addrCn/addrZh), no map links (naver/google).
LOCKED_META_FIELDS = ("no", "city", "area", "grp", "cat", "night", "rain")
# A dated operational notice travels with a locked place as its four keys only.
# `kind` is what /hub/nearby/ reads to pick the one-line hint (season-ended, event,
# closure, service-change) and the dates say when it applies; the notice's own prose
# (en/cn/zh/ja/kr/es) names the place and is part of what a pass unlocks, so it stays
# out. 2026-12-14 P2-NOTICE-LOCK: the locked 100 carried no notice at all, so the
# page's locked-card hint branch could never run.
NOTICE_META_FIELDS = ("kind", "from", "to", "asOf")
# Coordinates are secret too (2096 §4.1): lat/lng alone identify a place
# by reverse geocoding, so they stay out of the public file entirely.
SECRET_FIELDS = ("en", "cn", "zh", "ja", "kr", "addr", "addrCn", "addrZh",
                 "naver", "google")


def inside_git_tree(path: pathlib.Path) -> bool:
    p = path.resolve()
    for parent in [p, *p.parents]:
        if (parent / ".git").exists():
            return True
    return False


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--in", dest="src", default="hub/data/spots.json")
    ap.add_argument("--public-out", default="hub/data/spots.public.json")
    ap.add_argument("--locked-out", required=True,
                    help="must be outside the git working tree")
    ap.add_argument("--report", default="")
    args = ap.parse_args()

    locked_out = pathlib.Path(args.locked_out)
    if inside_git_tree(locked_out):
        print(f"REFUSED: {locked_out} is inside a git working tree; "
              "spots.locked.json must never be committed to the public repo.",
              file=sys.stderr)
        return 2

    data = json.loads(pathlib.Path(args.src).read_text(encoding="utf-8"))
    if (data.get("meta") or {}).get("freeOpen"):
        print("REFUSED: meta.freeOpen says the paywall ended on 2026-12-14 — nothing is "
              "locked any more, so there is nothing to split. Use "
              "scripts/build_spots_public.py instead.", file=sys.stderr)
        return 3
    spots = data["spots"]
    preview = data.get("meta", {}).get("freePreview", {})
    day1 = preview.get("day1", {}).get("stops", [])
    if len(day1) != 7:
        print(f"REFUSED: expected 7 day-1 free stops, found {len(day1)}: {day1}",
              file=sys.stderr)
        return 2
    samples = preview.get("samples") or {}
    sample_nos = list(samples.get("busan", [])) + list(samples.get("jeju", []))
    if sample_nos and (len(samples.get("busan", [])) > 1 or len(samples.get("jeju", [])) > 1):
        print(f"REFUSED: at most one sample per city (Busan/Jeju), found {sample_nos}",
              file=sys.stderr)
        return 2
    free_nos = set(day1) | set(sample_nos)
    declared = preview.get("free")
    if declared is not None and set(declared) != free_nos:
        print(f"REFUSED: meta.freePreview.free {declared} does not match day-1 + samples "
              f"{sorted(free_nos)}", file=sys.stderr)
        return 2

    free, locked_full, locked_meta = [], [], []
    for spot in spots:
        if spot["no"] in free_nos:
            free.append(spot)
        else:
            locked_full.append(spot)
            meta = {k: spot[k] for k in LOCKED_META_FIELDS if k in spot}
            notice = spot.get("notice")
            if isinstance(notice, dict):
                nm = {k: notice[k] for k in NOTICE_META_FIELDS if notice.get(k)}
                if nm.get("kind"):
                    meta["notice"] = nm
            locked_meta.append(meta)

    # Coverage travels whole, and the two fields the page's sentence counts on are
    # guaranteed to be there: `daily` (the morning pass) and `weekly.behind` (the
    # anchors that pass did not open, so checked + behind = total). Without the
    # latter /hub/nearby/ painted 101 + 9 = 110 because it fell back to weekly.count
    # (P3-COV-SUM, 2026-12-14); without either it read "undefined of undefined".
    coverage = copy.deepcopy(data.get("meta", {}).get("verifiedCoverage") or {})
    if coverage:
        if coverage.get("daily") is None and coverage.get("checked") is not None:
            coverage["daily"] = coverage["checked"]
        weekly = coverage.get("weekly")
        if isinstance(weekly, dict) and "behind" not in weekly:
            checked_date = coverage.get("checkedDate")
            weekly["behind"] = sorted(
                int(s["no"]) for s in spots
                if s.get("verified") and checked_date and s["verified"] != checked_date)

    public = {
        "meta": {
            "title": "Korea Travel Bible Hub — public places (2093 split)",
            "count": len(spots),
            "freeCount": len(free),
            "lockedCount": len(locked_meta),
            "freeRule": "Seoul day-1 route (7) plus one Busan and one Jeju full sample "
                        "(%d places in full); the rest is metadata only until a pass "
                        "unlocks it." % len(free),
            "verifiedDate": data.get("meta", {}).get("verifiedDate", ""),
            # 2096: the public file feeds /hub/nearby/ in live mode, so the header
            # sentence (checked / total / weekly) has to travel with it; without this
            # the page painted "undefined of undefined" the moment the mode went live.
            **({"verifiedCoverage": coverage} if coverage else {}),
            "updated": data.get("meta", {}).get("updated", ""),
        },
        "cats": data.get("cats", {}),
        "groups": data.get("groups", {}),
        "groupsCn": data.get("groupsCn", {}),
        "groupsZh": data.get("groupsZh", {}),
        "groupsJa": data.get("groupsJa", {}),
        "free": free,
        "locked": locked_meta,
    }
    public_text = json.dumps(public, ensure_ascii=False, indent=1)

    # Self-check: every place accounted for, no locked secret in public.
    seen = [s["no"] for s in free] + [s["no"] for s in locked_meta]
    missing = sorted(set(s["no"] for s in spots) - set(seen))
    dupes = sorted({n for n in seen if seen.count(n) > 1})
    # 2026-12-13: a free entry's walking route names the next place by name
    # ("… → Gamcheon Culture Village"), which can be a locked one. That is an
    # editorial cross-reference inside a free entry's prose, not the locked
    # place's own record, so the name check exempts prose fields while every
    # address, map link and coordinate still has to be absent everywhere.
    PROSE_FIELDS = ("walkCourse", "tip", "howToEnjoy", "localTip", "highlights",
                    "uniqueInsight", "waitTip", "etiquette", "photoSpot")
    prose_text = ""
    for row in free:
        for field in PROSE_FIELDS:
            value = row.get(field)
            if isinstance(value, dict):
                value = " ".join(str(v) for v in value.values())
            if value:
                prose_text += str(value) + "\n"

    leaks, crossrefs = [], []
    for spot in locked_full:
        for field in SECRET_FIELDS:
            value = str(spot.get(field, "")).strip()
            # Short generic values (e.g. a 2-char name) can appear inside
            # other words; only flag values long enough to identify a place.
            if len(value) < 4 or value not in public_text:
                continue
            if field in ("en", "cn", "zh", "ja", "kr") and value in prose_text:
                crossrefs.append((spot["no"], field))
                continue
            leaks.append((spot["no"], field))
        for field in ("lat", "lng"):
            if spot.get(field) is not None and str(spot[field]) in public_text:
                leaks.append((spot["no"], field))

    pathlib.Path(args.public_out).write_text(public_text + "\n", encoding="utf-8")
    locked_out.parent.mkdir(parents=True, exist_ok=True)
    locked_out.write_text(
        json.dumps({"meta": {"count": len(locked_full),
                             "verifiedDate": public["meta"]["verifiedDate"]},
                    "spots": locked_full}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")

    lines = [
        "# spots split report (2093 A-4)",
        f"- total: {len(spots)}",
        f"- free (day-1 + regional samples, full): {len(free)}",
        f"- locked (metadata only in public): {len(locked_meta)}",
        f"- locked carrying a notice{{kind,from,to,asOf}}: "
        f"{sum(1 for m in locked_meta if m.get('notice'))}",
        f"- coverage: daily {coverage.get('daily')} / checked {coverage.get('checked')} "
        f"/ total {coverage.get('total')} / weekly behind "
        f"{len((coverage.get('weekly') or {}).get('behind') or [])}",
        f"- missing: {len(missing)} {missing if missing else ''}".rstrip(),
        f"- duplicates: {len(dupes)} {dupes if dupes else ''}".rstrip(),
        f"- leaked locked name/address/map-link values in public: {len(leaks)}",
        f"- name cross-references inside a free entry's prose (allowed): {len(crossrefs)} "
        f"{crossrefs[:10] if crossrefs else ''}".rstrip(),
    ]
    if leaks:
        lines.append(f"- leak detail (spot no, field): {leaks[:20]}")
    report = "\n".join(lines) + "\n"
    print(report, end="")
    if args.report:
        pathlib.Path(args.report).write_text(report, encoding="utf-8")
    return 1 if (missing or dupes or leaks) else 0


if __name__ == "__main__":
    sys.exit(main())
