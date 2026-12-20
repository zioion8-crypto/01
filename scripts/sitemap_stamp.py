#!/usr/bin/env python3
"""763: stamp sitemap.xml lastmod by read-modify-write, never regressing.

Partial builds must not rewrite sitemap.xml from an older copy. This helper
only touches the <lastmod> of the URLs named on the command line, keeps every
other entry byte-identical, and refuses to move a date backwards.

Usage:
    python3 scripts/sitemap_stamp.py 2026-12-20 /open-today/ /ja/open-today/
    python3 scripts/sitemap_stamp.py --check   # parse + report distribution
"""
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITEMAP = ROOT / "sitemap.xml"
HOST = "https://koreatravelbible.com"


def parse(text):
    return dict(re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", text))


def main(argv):
    text = SITEMAP.read_text(encoding="utf-8")
    entries = parse(text)
    if not entries:
        print("FAIL sitemap.xml: no <loc>/<lastmod> entries parsed")
        return 1
    if argv == ["--check"]:
        print(f"sitemap.xml {len(entries)} URLs")
        for date, n in sorted(Counter(entries.values()).items()):
            print(f"  {date} {n}")
        if f"{HOST}/cn/open-today/" in entries:
            print("FAIL main sitemap must not list /cn/open-today/ (canonical is cn. host)")
            return 1
        return 0
    if len(argv) < 2 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", argv[0]):
        print(__doc__)
        return 2
    date, paths = argv[0], argv[1:]
    for path in paths:
        loc = path if path.startswith("http") else HOST + path
        if loc not in entries:
            print(f"FAIL {loc} not in sitemap.xml; add the entry deliberately, not via stamp")
            return 1
        if entries[loc] > date:
            print(f"FAIL {loc} lastmod {entries[loc]} would regress to {date}")
            return 1
        text = re.sub(
            r"(<loc>" + re.escape(loc) + r"</loc>\s*<lastmod>)[^<]+(</lastmod>)",
            r"\g<1>" + date + r"\g<2>",
            text,
            count=1,
        )
        print(f"stamp {loc} {entries[loc]} -> {date}")
    SITEMAP.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
