#!/usr/bin/env python3
"""2026-12-15 · the photo postcard reaches all five place-detail pages.

The card itself lives in assets/ktb-postcard.{js,css}; the place sheet gains one
full-width row above its four fixed actions (assets/ktb-spot-detail.{js,css}).
This script only wires the five /hub/nearby/ entries to those files and moves
ktb-spot-detail to v=20261215i so a phone that cached the stage-2 sheet picks up
the new bar row.

Idempotent: a second run finds the tags already there and prints "already done".
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
PAGES = ["index.html", "ja/index.html", "tw/index.html", "cn/index.html", "es/index.html"]
V = "20261215i"

CSS_OLD = re.compile(r'<link rel="stylesheet" href="/assets/ktb-spot-detail\.css\?v=[0-9a-z]+">')
CSS_NEW = '<link rel="stylesheet" href="/assets/ktb-spot-detail.css?v=%s">\n<link rel="stylesheet" href="/assets/ktb-postcard.css?v=%s">' % (V, V)

JS_OLD = re.compile(r'<script src="/assets/ktb-spot-detail\.js\?v=[0-9a-z]+"></script>')
JS_NEW = '<script src="/assets/ktb-postcard.js?v=%s"></script>\n<script src="/assets/ktb-spot-detail.js?v=%s"></script>' % (V, V)


def main() -> int:
    changed = 0
    for rel in PAGES:
        p = ROOT / "hub" / "nearby" / rel
        s = p.read_text(encoding="utf-8")
        o = s
        # the postcard tags once; later runs only move the version string
        if "/assets/ktb-postcard.css" in s:
            s = re.sub(r'/assets/ktb-postcard\.css\?v=[0-9a-z]+', "/assets/ktb-postcard.css?v=%s" % V, s)
            s = CSS_OLD.sub('<link rel="stylesheet" href="/assets/ktb-spot-detail.css?v=%s">' % V, s)
        else:
            s = CSS_OLD.sub(CSS_NEW, s, count=1)
        if "/assets/ktb-postcard.js" in s:
            s = re.sub(r'/assets/ktb-postcard\.js\?v=[0-9a-z]+', "/assets/ktb-postcard.js?v=%s" % V, s)
            s = JS_OLD.sub('<script src="/assets/ktb-spot-detail.js?v=%s"></script>' % V, s, count=1)
        else:
            s = JS_OLD.sub(JS_NEW, s, count=1)
        assert "/assets/ktb-postcard.css" in s and "/assets/ktb-postcard.js" in s, rel
        assert s.count("/assets/ktb-postcard.js") == 1, rel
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
