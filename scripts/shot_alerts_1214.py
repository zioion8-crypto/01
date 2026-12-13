#!/usr/bin/env python3
"""Evidence shots for the 14 December re-stamp of /alerts/, at 390x844.

Three frames, all live:
  1. /en/alerts/ first screen — the h1 date and the "Checked …" line
  2. /en/alerts/ the status box and tonight's weather (scrolled)
  3. the home first screen — the "Today's news" card that opens the page

    python3 scripts/shot_alerts_1214.py
"""
import os

os.environ.setdefault("LD_LIBRARY_PATH", ":".join([
    "/workspace/work-tmp/tablibs/root/usr/lib/x86_64-linux-gnu",
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
]))
from playwright.sync_api import sync_playwright  # noqa: E402

EXE = "/workspace/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome"
OUT = "/workspace/evidence/alerts-1214"


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=EXE,
                              args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu"])
        ctx = b.new_context(viewport={"width": 390, "height": 844},
                            device_scale_factor=2, is_mobile=True, has_touch=True)

        pg = ctx.new_page()
        pg.goto("https://koreatravelbible.com/en/alerts/", wait_until="load", timeout=60000)
        pg.wait_for_timeout(800)
        pg.screenshot(path=f"{OUT}/01-alerts-en-first-screen-390.png")

        wx = pg.query_selector("section.wx")
        if wx:
            wx.scroll_into_view_if_needed()
            pg.wait_for_timeout(400)
            pg.screenshot(path=f"{OUT}/02-alerts-en-status-and-weather-390.png")

        head = pg.inner_text("header p")
        footer = pg.inner_text("footer .stamp")
        print("CHECKED LINE:", head.split(".")[0] + ".")
        print("FOOTER STAMP:", footer)

        home = ctx.new_page()
        home.goto("https://koreatravelbible.com/", wait_until="load", timeout=60000)
        home.wait_for_timeout(800)
        home.screenshot(path=f"{OUT}/03-home-todays-news-390.png")
        print("HOME BANNER DATE:", home.get_attribute("#ktb-alerts", "data-generated"))
        b.close()
    for f in sorted(os.listdir(OUT)):
        print(os.path.join(OUT, f))


if __name__ == "__main__":
    main()
