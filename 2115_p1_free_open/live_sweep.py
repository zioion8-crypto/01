#!/usr/bin/env python3
"""Live sweep across every surface the P1 release touched (390x844, logged out).

One page per language edition, the four tools that carry the free CTA, the /free/
page and /thanks/, looking for what must not be there any more (a pass price, a
locked card, the pass picker) and for what must be there (the free block, the .kml
link). Screenshots land in evidence/p1-free/.
"""
import os
from pathlib import Path

os.environ["LD_LIBRARY_PATH"] = ":".join([
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
])
from playwright.sync_api import sync_playwright  # noqa: E402

OUT = Path("/workspace/work/ktb01/evidence/p1-free")
OUT.mkdir(parents=True, exist_ok=True)

PAGES = [
    ("home-ja", "https://koreatravelbible.com/ja/"),
    ("home-tw", "https://koreatravelbible.com/tw/"),
    ("home-cn", "https://koreatravelbible.com/cn/"),
    ("home-es", "https://koreatravelbible.com/es/"),
    ("free", "https://koreatravelbible.com/free/"),
    ("thanks", "https://koreatravelbible.com/thanks/"),
    ("tool-order-card", "https://koreatravelbible.com/tools/order-card/?lang=en"),
    ("tool-calc", "https://koreatravelbible.com/tools/subway-cost-calc/?lang=en"),
    ("tools-index", "https://koreatravelbible.com/tools/"),
    ("arrival-checklist", "https://koreatravelbible.com/tools/arrival-checklist/?lang=en"),
    ("nearby-es", "https://koreatravelbible.com/hub/nearby/es/"),
    ("nearby-ja", "https://koreatravelbible.com/hub/nearby/ja/"),
    ("cn-mirror", "https://cn.koreatravelbible.com/"),
]

BAD_TEXT = ["$2.99", "$4.99", "$6.99", "$19.99", "9 open free", "9 of the 109",
            "the other 100", "パスで開きます", "通行證解鎖", "通行证解锁", "paid pass"]

with sync_playwright() as pw:
    b = pw.chromium.launch(args=["--no-sandbox"])
    ctx = b.new_context(viewport={"width": 390, "height": 844},
                        user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                                    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 "
                                    "Mobile/15E148 Safari/604.1"))
    for name, url in PAGES:
        page = ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(url, wait_until="load")
        page.wait_for_timeout(2200)
        txt = page.locator("body").inner_text()
        hits = [t for t in BAD_TEXT if t in txt]
        picker = page.locator(".ktb-pass-tier").count()
        locks = page.locator(".ktb-fcard--locked").count() + page.locator("li.spot.locked").count()
        cta = page.locator(".ktpc").count()
        kml = page.locator('a[href$=".kml"]').count()
        page.screenshot(path=str(OUT / f"{name}-390.png"), full_page=False)
        print(f"{name:18s} legacy={hits} picker={picker} locks={locks} cta={cta} kml={kml} js_err={errors[:1]}")
        page.close()
    b.close()
