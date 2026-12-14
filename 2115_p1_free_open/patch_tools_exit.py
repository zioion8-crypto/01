#!/usr/bin/env python3
"""2026-12-14 P1 (#111224) — the static pass boxes under the free tools.

Five tool pages carried a hand-written "three passes" box (`section.exitb`) with the
four Creem products and a price in every language. The dynamic block in
assets/ktb-tool-pass-cta.js already renders the free version in five languages, so
each static box becomes an empty mount for it and the page loads that one script.
The old keys stay in each page's language table (unused) so nothing else breaks.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = '<script src="/assets/ktb-tool-pass-cta.js?v=20261214b" defer></script>'

PAGES = {
    "tools/order-card/index.html": "order-card",
    "tools/index.html": "tools-index",
    "tools/arrival-checklist/index.html": "arrival-checklist",
    "tools/seoul-transit-map/index.html": "seoul-transit-map",
    "tools/subway-cost-calc/index.html": "subway-cost-calc",
}


def main() -> int:
    for rel, tool in PAGES.items():
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        m = re.search(r'<section class="exitb">.*?</section>', s, re.S)
        if not m:
            print("no exitb:", rel)
            continue
        mount = (f'<section id="ktbToolCta" data-ktb-cta="{tool}" hidden></section>')
        s = s[:m.start()] + mount + s[m.end():]
        if "ktb-tool-pass-cta.js" not in s:
            s = s.replace("</body>", SCRIPT + "\n</body>", 1)
        p.write_text(s, encoding="utf-8")
        print("rewired", rel)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
