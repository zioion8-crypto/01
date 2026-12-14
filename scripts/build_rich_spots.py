#!/usr/bin/env python3
"""Build the public per-place rich records for /hub/data/rich/{no}.json.

2026-12-14 P1 (chairman's #111224): every place detail is free, so the sheet in
assets/ktb-spot-detail.js must be able to open any of the 109. The list file
(hub/data/spots.json) stays the index — name, area, address, map links — and each
record's rich-v3 body (hours, price, solo dining, peak hours, tips, sources, in
en/ja/tw/cn/es plus the Korean operator wording) is fetched only when a reader
opens that place: one ~14 KB file instead of a 1.7 MB bundle on a phone.

Source: work/spots_109_rich/all_109_merged.json (rich-v3, built 2026-12-12 by
build_final_109.py; 109 places, 5 languages). Fields already carried by the list
record are dropped here so the two files cannot disagree about a name or address.

Usage:  python3 scripts/build_rich_spots.py [--src PATH] [--out DIR]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SRC = Path("/workspace/work/spots_109_rich/all_109_merged.json")
DEFAULT_OUT = ROOT / "hub" / "data" / "rich"

# Carried by hub/data/spots.json already (the index the card list renders from).
INDEX_KEYS = {
    "no", "name", "en", "cn", "zh", "ja", "kr", "city", "area", "grp", "cat",
    "lat", "lng", "night", "rain", "addr", "addrCn", "addrZh", "naver", "google",
    "verified", "photoUrl", "photoCredit", "photoLicense",
}

# Field order inside a rich file: what a reader looks at first, sources last.
ORDER = [
    "hours", "closed", "break", "priceRange", "payment", "subway", "waitTip",
    "orderCard", "soloDining", "peakHours", "photoSpot", "photoTip", "tip",
    "highlights", "howToEnjoy", "localTip", "uniqueInsight", "history",
    "kCulture", "facilities", "lockers", "etiquette", "souvenir", "walkCourse",
    "nearbyNos", "todayEvent", "notice", "discrepancy", "addrJa", "checkedAt",
    "updatedAt", "sourceUrl", "sourceUrls",
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", type=Path, default=DEFAULT_SRC)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    a = ap.parse_args()

    src = json.loads(a.src.read_text(encoding="utf-8"))
    spots = src["spots"] if isinstance(src, dict) else src
    index = json.loads((ROOT / "hub" / "data" / "spots.json").read_text(encoding="utf-8"))
    by_no = {int(s["no"]): s for s in index["spots"]}

    a.out.mkdir(parents=True, exist_ok=True)
    written = 0
    total = 0
    missing = []
    for s in spots:
        no = int(s["no"])
        if no not in by_no:
            missing.append(no)
            continue
        rec = {}
        for k in ORDER:
            if k in s and k not in INDEX_KEYS:
                rec[k] = s[k]
        # a name that exists only in the rich record (addrJa etc.) is not copied:
        # the list record owns identity, so the two can never drift apart.
        payload = {"no": no, "schemaVersion": "rich-v3", "rich": rec}
        text = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        (a.out / f"{no}.json").write_text(text, encoding="utf-8")
        written += 1
        total += len(text.encode())

    meta = {
        "count": written,
        "schemaVersion": "rich-v3",
        "source": "work/spots_109_rich/all_109_merged.json",
        "note": "One file per place, fetched by the detail sheet when a reader opens that place.",
    }
    (a.out / "index.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"wrote {written} rich records, {total/1024:.0f} KB total "
          f"({total/max(written,1)/1024:.1f} KB each) into {a.out}")
    if missing:
        print(f"spots missing from spots.json: {missing}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
