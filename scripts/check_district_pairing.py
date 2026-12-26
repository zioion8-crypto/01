#!/usr/bin/env python3
"""836 P2-2: district+dong pairing experiment guard.

Experiment window: 2026-12-28 to 2027-01-10 (14 days, Red Team reset).
Rule: body first paragraph, meta description and JSON-LD must carry both
district (gu) and dong names; the title stays within 20-60 chars and may
carry the district only. CN uses Simplified Chinese only.
Usage: check_district_pairing.py <file.html> <gu> <dong> [...]
Exit 0 = pass, 1 = violation.
"""
import re
import sys
from pathlib import Path


def check(path: str, names: list[str]) -> list[str]:
    html = Path(path).read_text(errors="ignore")
    errs = []
    m = re.search(r"<title>(.*?)</title>", html, re.S)
    title = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else ""
    if not 20 <= len(title) <= 60:
        errs.append(f"title length {len(title)} outside 20-60: {title!r}")
    meta = ""
    m = re.search(r'<meta name="description" content="([^"]*)"', html)
    if m:
        meta = m.group(1)
    body = re.sub(r"<script.*?</script>", "", html, flags=re.S)
    paras = re.findall(r"<p[^>]*>(.*?)</p>", body, re.S)
    first = re.sub(r"<[^>]+>", "", paras[0]) if paras else ""
    ld = " ".join(re.findall(r'application/ld\+json">(.*?)</script>', html, re.S))
    for name in names:
        if name not in first:
            errs.append(f"first paragraph missing {name!r}")
        if name not in meta:
            errs.append(f"meta description missing {name!r}")
        if ld and name not in ld:
            errs.append(f"JSON-LD missing {name!r}")
    return errs


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(2)
    errors = check(sys.argv[1], sys.argv[2:])
    for e in errors:
        print("FAIL", e)
    print("OK" if not errors else f"{len(errors)} violation(s)")
    sys.exit(1 if errors else 0)
