#!/usr/bin/env python3
"""SSOT sync: inject 100x100 count + weekly-closure count + checked date.

Sources (single source of truth):
  hub/data/spot100x100.json   -> matched count (len(spots))
  hub/data/spot-closures.json -> weekly closures (entries with 'w' and no 'nth'),
                                 Sunday/Monday split, meta.asOf as checked date
Targets: llms-full.txt, hub/nearby/nearby.js (PICK100_BANNER), stats/index.html
Run from repo root after the morning data update, before deploy:
  python3 scripts/sync_counts.py
Idempotent: running it twice changes nothing the second time.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f: return f.read()
def write(p, t):
    with open(os.path.join(ROOT, p), "w", encoding="utf-8") as f: f.write(t)

def main():
    picks = json.load(open(os.path.join(ROOT, "hub/data/spot100x100.json"), encoding="utf-8"))
    n_pick = len(picks["spots"])
    closures = json.load(open(os.path.join(ROOT, "hub/data/spot-closures.json"), encoding="utf-8"))
    as_of = closures["meta"]["asOf"]  # YYYY-MM-DD
    weekly = {int(k): v["w"] for k, v in closures["spots"].items() if "w" in v and "nth" not in v}
    n_week = len(weekly)
    n_sun = sum(1 for w in weekly.values() if 0 in w)
    n_mon = sum(1 for w in weekly.values() if 1 in w)
    print(f"picks={n_pick} weekly={n_week} sun={n_sun} mon={n_mon} asOf={as_of}")

    # llms-full.txt
    p = "llms-full.txt"; t = o = read(p)
    t = re.sub(r"Picked by Koreans: \d+ of 109", f"Picked by Koreans: {n_pick} of 109", t)
    t = re.sub(r"— \d+ of our 109 checked places", f"— {n_pick} of our 109 checked places", t)
    t = re.sub(r"Only \d+ of 109 checked places([^.\n]*close the same weekday weekly\. Solo dining: [^.\n]*\. Checked )\d{4}-\d{2}-\d{2}(\. \(updated )\d{4}-\d{2}-\d{2}(\))",
               rf"Only {n_week} of 109 checked places\g<1>{as_of}\g<2>{as_of}\g<3>", t)
    if t != o: write(p, t); print("updated", p)

    # hub/nearby/nearby.js banner (unicode escapes stored literally)
    p = "hub/nearby/nearby.js"; t = o = read(p)
    banner = re.search(r"PICK100_BANNER = \{.*?\};", t, re.S)
    if banner:
        b = re.sub(r"\b\d+(?=(?: of our 109| de nuestros 109|\\u304b\\u6240\\u304c|\\u8655\\u7372|\\u5904\\u5165\\u9009))",
                   str(n_pick), banner.group(0))
        t = t[:banner.start()] + b + t[banner.end():]
    if t != o: write(p, t); print("updated", p)

    # stats/index.html dates (figures themselves are editorial; keep in sync manually
    # when the weekly set changes — this script flags the mismatch instead of guessing prose)
    p = "stats/index.html"; t = read(p)
    m = re.search(r"only (\d+) places \(([\d.]+)%\) close on the same weekday", t)
    if m and int(m.group(1)) != n_week:
        print(f"WARNING {p}: prose says {m.group(1)} weekly closures, ledger says {n_week} "
              f"(sun {n_sun}, mon {n_mon}) — update prose, table and citations together", file=sys.stderr)
        return 1
    t2 = re.sub(r'"dateModified":"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{as_of}"', t)
    if t2 != t: write(p, t2); print("updated", p)
    return 0

if __name__ == "__main__":
    sys.exit(main())
