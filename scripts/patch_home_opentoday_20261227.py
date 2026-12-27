#!/usr/bin/env python3
"""KTB — 2026-12-27: one direct link from each home to /open-today/ (1 hop, not 2).

The audit on 2026-12-27 (conversion audit) found the six homes had no href to
/open-today/ at all: the only route was home -> /hub/nearby/ -> the "Open today
& tomorrow" line -> /open-today/. This pass adds one small chip at the head of
the home chip rail (the row that already carries "Today's changes" and the
category chips), so a reader sees it on the first screen without pushing any
layout down. The chip inherits the rail's own pill style; only its colour is set.

  /            -> /open-today/        (English hub)
  /en/         -> /open-today/
  /ja/         -> /ja/open-today/
  /tw/         -> /tw/open-today/
  /cn/         -> /cn/open-today/     (the cn. Worker strips the /cn/ prefix, so on
                                       cn.koreatravelbible.com it is /open-today/)
  /es/         -> /es/open-today/

Written between KTB-OTLINK markers, so re-running replaces its own output and
nothing else. The home header is not rebuilt daily (build_home_p2.py is a one-off
pass, patch_persona5_20261215.py touches only its own markers), so a re-run of
either leaves this chip in place.

Usage:  python3 scripts/patch_home_opentoday_20261227.py [--root .]
"""
from __future__ import annotations

import argparse
from pathlib import Path

MARK = "<!-- KTB-OTLINK:START -->"
END = "<!-- KTB-OTLINK:END -->"
CSS_MARK = '<style id="ktbOtlinkCss">'

CSS = (
    CSS_MARK
    + "/* KTB-OT 2026-12-27: the one direct /open-today/ chip in the home rail */"
    "body.p2-home .p2-rail>a.p2-otlink{background:#fff1e9;border-color:#ffd0bd;color:#c2410c}"
    "@media (prefers-color-scheme:dark){body.p2-home .p2-rail>a.p2-otlink{background:#3a2418;"
    "border-color:#6b3d26;color:#ffb38f}}"
    "</style>"
)

# file -> (href, chip label)
HOMES = {
    "index.html": ("/open-today/", "Open today &amp; tomorrow"),
    "en/index.html": ("/open-today/", "Open today &amp; tomorrow"),
    "ja/index.html": ("/ja/open-today/", "今日・明日オープン"),
    "tw/index.html": ("/tw/open-today/", "今天・明天有開"),
    "cn/index.html": ("/cn/open-today/", "今天・明天营业"),
    "es/index.html": ("/es/open-today/", "Abierto hoy y mañana"),
}

RAIL_OPEN = '<nav class="p2-rail"'


def chip(href: str, label: str) -> str:
    return (MARK + '<a class="p2-otlink" href="' + href + '" data-ktb-opentoday="1">'
            '<span aria-hidden="true">📅</span>' + label + '</a>' + END)


def patch(text: str, href: str, label: str) -> str:
    # 1 · the chip itself: first child of the chip rail, replaced in place on re-run
    if MARK in text:
        i = text.index(MARK)
        j = text.index(END, i) + len(END)
        text = text[:i] + chip(href, label) + text[j:]
    else:
        k = text.index(RAIL_OPEN)
        k = text.index(">", k) + 1
        text = text[:k] + chip(href, label) + text[k:]
    # 2 · the 2-rule style, once, just before the home header
    if CSS_MARK not in text:
        h = text.index('<header class="kh-top">')
        text = text[:h] + CSS + "\n" + text[h:]
    return text


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    a = ap.parse_args()
    root = Path(a.root)
    changed = []
    for rel, (href, label) in HOMES.items():
        p = root / rel
        s0 = s = p.read_text(encoding="utf-8")
        s = patch(s, href, label)
        if s != s0:
            p.write_text(s, encoding="utf-8")
            changed.append(rel)
    print("changed: " + (", ".join(changed) if changed else "(none)"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
