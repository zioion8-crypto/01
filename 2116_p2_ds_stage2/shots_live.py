#!/usr/bin/env python3
"""Stage 2 · the evidence: 390x844 screenshots of the LIVE pages.

Every shot is of koreatravelbible.com (not the checkout), taken at 390x844 with
the iPhone UA, after the deployment of fb214ec3. Each one is named for what it
has to prove:

  nearby-sheet-top        the 4:5 photo, the name, where it is, today in one line
  nearby-sheet-facts      the checked date + source, solo / minimum order /
                          reservation / price, the contextual Trip.com card
  nearby-sheet-feed       the report button and the same-neighbourhood feed
  route-first             the one Primary (saved places) + the photo area cards
  route-timeline          the stops as shrunken Checked Cards + the way home
  card-first              the four situation buttons (+ allergy door, offline)
  card-show               28px Korean line on the white card, favourite hearts
  card-footer-ja/tw/es    the house banner + legal footer in the page's language
  route-footer-ja/es      the same two blocks plus the checklist form

Usage: python3 2116_p2_ds_stage2/shots_live.py
"""
import json
import os
import pathlib
import time

os.environ["LD_LIBRARY_PATH"] = ":".join([
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
])
from playwright.sync_api import sync_playwright  # noqa: E402

OUT = pathlib.Path("/workspace/downloads/p2-subpages-stage2")
BASE = "https://koreatravelbible.com"
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
SAVED = [4, 45, 7, 16, 50]


def shot(pg, name):
    p = OUT / f"{name}-390.png"
    pg.screenshot(path=str(p))
    info = pg.evaluate("""() => ({sw: document.documentElement.scrollWidth,
                                 title: document.title.slice(0, 60)})""")
    print(json.dumps({"shot": str(p), **info}, ensure_ascii=False))
    return p


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    bad = 0
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                            user_agent=UA, is_mobile=True, has_touch=True)
        ctx.add_init_script("try{localStorage.setItem('ktbhub.favs.v1', JSON.stringify(%s));}catch(e){}"
                            % SAVED)
        pg = ctx.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))

        # --- the place sheet ---
        pg.goto(f"{BASE}/hub/nearby/?spot=4&qa=1", wait_until="load")
        pg.wait_for_timeout(2500)
        shot(pg, "nearby-sheet-top")
        pg.eval_on_selector(".ktb-sd-scroll", "e=>e.scrollTo(0, 470)")
        pg.wait_for_timeout(500)
        shot(pg, "nearby-sheet-facts")
        pg.eval_on_selector(".ds-sd-report", "e=>e.scrollIntoView({block:'center'})")
        pg.wait_for_timeout(600)
        shot(pg, "nearby-sheet-feed")
        pg.close()

        # --- day route ---
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(f"{BASE}/tools/day-route/?qa=1", wait_until="load")
        pg.wait_for_timeout(2600)
        shot(pg, "route-first")
        pg.click("#savedCta")
        pg.wait_for_timeout(1000)
        pg.click("#staychips button[data-stay='myeongdong']")
        pg.wait_for_timeout(700)
        pg.eval_on_selector("#result", "e=>e.scrollIntoView({block:'start'})")
        pg.wait_for_timeout(600)
        shot(pg, "route-timeline")
        pg.close()

        # --- order card ---
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(f"{BASE}/tools/order-card/?qa=1", wait_until="load")
        pg.wait_for_timeout(1600)
        shot(pg, "card-first")
        pg.click(".chip[data-id='bibimbap']")
        pg.click(".chip[data-id='mild']")
        pg.wait_for_timeout(500)
        shot(pg, "card-show")
        pg.close()

        # --- the footers that used to print English ---
        for lg in ("ja", "tw", "es"):
            pg = ctx.new_page()
            pg.goto(f"{BASE}/tools/order-card/?lang={lg}&qa=1", wait_until="load")
            pg.wait_for_timeout(1500)
            pg.evaluate("()=>window.scrollTo(0, document.body.scrollHeight)")
            pg.wait_for_timeout(600)
            shot(pg, f"card-footer-{lg}")
            pg.close()
        for lg in ("ja", "es"):
            pg = ctx.new_page()
            pg.goto(f"{BASE}/tools/day-route/?lang={lg}&qa=1", wait_until="load")
            pg.wait_for_timeout(1800)
            pg.evaluate("()=>window.scrollTo(0, document.body.scrollHeight)")
            pg.wait_for_timeout(600)
            shot(pg, f"route-footer-{lg}")
            pg.close()

        if errs:
            bad = 1
            print("PAGE ERRORS", errs[:4])
        b.close()
    return bad


if __name__ == "__main__":
    raise SystemExit(main())
