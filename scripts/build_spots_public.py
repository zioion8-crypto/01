#!/usr/bin/env python3
"""Build hub/data/spots.public.json from hub/data/spots.json — all 109 places, all public.

Until 2026-12-14 this file was the pass-era split: 9 free places in full and
100 locked places as metadata only (scripts/split_spots.py). The chairman ended
the paywall on 2026-12-14 (#111224), so there is nothing left to split, and the
file keeps its old shape — meta / cats / groups / free / locked — with every
place in `free` and `locked` empty. Nothing is stripped from a place: the same
records the site reads in spots.json are what an outside reader gets here.

The URL stays alive because outside readers (AI crawlers, scrapers) already
point at it; a 404 would be a worse answer than the full list.

Usage (repository root):

    python3 scripts/build_spots_public.py            # writes the file
    python3 scripts/build_spots_public.py --check    # exits 1 if it is stale
"""
import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "hub", "data", "spots.json")
OUT = os.path.join(ROOT, "hub", "data", "spots.public.json")

FREE_RULE = (
    "All 109 places are free and open in full — no pass, no account and no payment. "
    "The 9-free / 100-locked split that this file used to describe ended on 2026-12-14."
)

# The sentence meta.richPreview carried through the pass era. It is the one place a
# reader outside the site (AI crawler, scraper) is told what this dataset holds, so a
# build that would ship it again stops here instead of publishing a paid/locked set
# that does not exist (the pass ended on 2026-12-14, #111224).
STALE_PREVIEW_COPY = (
    "the paid 100",
    "keep name/area/address/map link only",
    "nine free places",
)


def stale_preview(meta: dict) -> str:
    """The pass-era phrase still standing in meta, or an empty string."""
    text = str(meta.get("richPreview", "")).lower()
    for marker in STALE_PREVIEW_COPY:
        if marker in text:
            return marker
    return ""


def build():
    with open(SRC, encoding="utf-8") as f:
        data = json.load(f)
    meta = data.get("meta") or {}
    spots = data.get("spots") or []
    stale = stale_preview(meta)
    if stale:
        raise SystemExit(
            f"REFUSED: hub/data/spots.json meta.richPreview still says \"{stale}\" — "
            f"all {len(spots)} places are public, so the description has to say so "
            "before this file is built from it."
        )
    verified = meta.get("verifiedDate", "")
    public = {
        "meta": {
            "title": "Korea Travel Bible Hub — public places (all 109, free)",
            "count": len(spots),
            "freeCount": len(spots),
            "lockedCount": 0,
            "freeRule": FREE_RULE,
            "verifiedDate": verified,
            **({"verifiedCoverage": meta["verifiedCoverage"]} if meta.get("verifiedCoverage") else {}),
            "updated": meta.get("updated", ""),
        },
        "cats": data.get("cats", {}),
        "groups": data.get("groups", {}),
        "groupsCn": data.get("groupsCn", {}),
        "groupsZh": data.get("groupsZh", {}),
        "groupsJa": data.get("groupsJa", {}),
        "free": spots,
        "locked": [],
    }
    return json.dumps(public, ensure_ascii=False, indent=1) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="exit 1 if the file is stale")
    args = ap.parse_args()
    text = build()
    if args.check:
        current = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
        if current != text:
            print("STALE: hub/data/spots.public.json differs from spots.json")
            return 1
        print("OK: spots.public.json matches spots.json")
        return 0
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text)
    n = len(json.loads(text)["free"])
    print(f"wrote hub/data/spots.public.json — {n} places, 0 locked, {len(text)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
