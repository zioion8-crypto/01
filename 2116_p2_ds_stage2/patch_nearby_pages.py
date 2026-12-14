#!/usr/bin/env python3
"""Stage 2 (#112016) · /hub/nearby/ — the five language entries.

1. The filter fold lost its > in stage 1: `<div class="ds-filters-in"> data-i18n-aria="nb.ariaFilters"
   aria-label="Filters">` printed the attributes as text on a 390 px screen. This puts the
   attributes back on the element and keeps the i18n hook.
2. The card and sheet scripts move to v=20261215c so a phone that already cached stage 1
   picks up the detail screen's new order (photo → state → checked → solo/min/reserve →
   price → bar → report → same-neighbourhood feed).
3. Nothing else in these pages changes; the copy stays per language.

Idempotent: a second run finds nothing to replace and prints "already done".
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
PAGES = ["index.html", "ja/index.html", "tw/index.html", "cn/index.html", "es/index.html"]

BAD = '<div class="ds-filters-in"> data-i18n-aria="nb.ariaFilters" aria-label="Filters">'
GOOD = '<div class="ds-filters-in" data-i18n-aria="nb.ariaFilters" aria-label="Filters">'


def main() -> int:
    changed = 0
    for rel in PAGES:
        p = ROOT / "hub" / "nearby" / rel
        s = p.read_text(encoding="utf-8")
        o = s
        s = s.replace(BAD, GOOD)
        s = s.replace("/assets/ktb-spot-detail.js?v=20261214a", "/assets/ktb-spot-detail.js?v=20261215c")
        s = s.replace("/assets/ktb-spot-detail.css?v=20261214a", "/assets/ktb-spot-detail.css?v=20261215c")
        s = s.replace("/assets/ktb-ds.css?v=20261215b", "/assets/ktb-ds.css?v=20261215c")
        s = re.sub(r"nearby\.js\?v=20261215b", "nearby.js?v=20261215c", s)
        if s != o:
            p.write_text(s, encoding="utf-8")
            changed += 1
            print("patched", rel)
        else:
            print("already done", rel)
    print("changed", changed)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
