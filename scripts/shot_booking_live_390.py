#!/usr/bin/env python3
"""390×844 screenshots of the live booking pages (the brief's live check).

Loads the addresses on koreatravelbible.com itself — not a checkout — so the picture
is what a phone gets after the push, and writes them to the paths the brief names
(downloads/seo-booking-cn-390.png, downloads/seo-booking-ja-390.png by default).

Usage: python scripts/shot_booking_live_390.py [--out downloads] [--base https://koreatravelbible.com]
"""

from __future__ import annotations

import argparse
import os
import sys

os.environ["LD_LIBRARY_PATH"] = ":".join([
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
])

PAGES = [("cn", "/hub/booking/cn/"), ("ja", "/hub/booking/ja/"),
         ("en", "/hub/booking/"), ("tw", "/hub/booking/tw/"), ("es", "/hub/booking/es/")]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="downloads")
    ap.add_argument("--base", default="https://koreatravelbible.com")
    ap.add_argument("--all", action="store_true", help="shoot all five, not just cn and ja")
    a = ap.parse_args()

    from playwright.sync_api import sync_playwright

    os.makedirs(a.out, exist_ok=True)
    todo = PAGES if a.all else [p for p in PAGES if p[0] in ("cn", "ja")]
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                  user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                                              "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 "
                                              "Mobile/15E148 Safari/604.1"))
        page = ctx.new_page()
        for code, path in todo:
            page.goto(a.base + path + "?qa=1", wait_until="load")
            page.wait_for_timeout(600)
            title = page.title()
            lang = page.evaluate("() => document.documentElement.lang")
            cards = page.evaluate("() => document.querySelectorAll('a.ds-bk-go').length")
            out = os.path.join(a.out, f"seo-booking-{code}-390.png")
            page.screenshot(path=out, full_page=True)
            print(f"{code}: {a.base + path} lang={lang} cards={cards} -> {out}")
            print(f"    {title}")
        browser.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
