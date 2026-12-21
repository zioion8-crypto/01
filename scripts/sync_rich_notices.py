#!/usr/bin/env python3
"""762: keep rich/*.json notices in step with hub/data/spots.json.

spots.json is canonical for notice; rich is the per-place copy the detail
sheet fetches. Run after any spots.json notice edit, before deploy:
    python3 scripts/sync_rich_notices.py [--check]
Stale rich-only todayEvent entries named in 762 (#51 ended takeover,
#62 2026-12-06 wording) are cleared; other rich-only events (#53, #59)
are kept because spots.json does not carry todayEvent for them.
"""
import copy, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
CLEAR_TODAY_EVENT = {51, 62}
def main():
    check = "--check" in sys.argv
    spots = json.loads((ROOT/"hub/data/spots.json").read_text(encoding="utf-8"))["spots"]
    changed = []
    for s in spots:
        p = ROOT/f"hub/data/rich/{s['no']}.json"
        d = json.loads(p.read_text(encoding="utf-8")); r = d["rich"]; before = copy.deepcopy(r)
        if s.get("notice") is None: r.pop("notice", None)
        else: r["notice"] = copy.deepcopy(s["notice"])
        if s["no"] in CLEAR_TODAY_EVENT: r["todayEvent"] = None
        if r != before:
            changed.append(s["no"])
            if not check: p.write_text(json.dumps(d, ensure_ascii=False, separators=(",",":")), encoding="utf-8")
    print(("would sync" if check else "synced"), changed)
    return 1 if check and changed else 0
if __name__ == "__main__": raise SystemExit(main())
