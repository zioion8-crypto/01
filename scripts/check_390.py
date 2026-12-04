"""Horizontal-overflow check at 390x844 for the pages touched by the P2 patch.

Loads each page from a local static server, scrolls to the bottom so the
lazy paid module renders, then reports document width and any element wider
than the viewport. Exit code 1 when any page overflows.
"""
import json
import sys
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8731"
PAGES = [
    ("/index.html?lang=en", "home EN"),
    ("/index.html?lang=cn", "home CN"),
    ("/hub/around/index.html", "around"),
    ("/hub/speak/index.html", "speak"),
    ("/tools/order-card/index.html", "order-card"),
    ("/cheat-sheet/index.html", "cheat-sheet"),
]

FIND_WIDE = """() => {
  const vw = window.innerWidth;
  const out = [];
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && (r.right > vw + 1 || r.left < -1)) {
      out.push({tag: el.tagName.toLowerCase(), cls: el.className && String(el.className).slice(0,60),
                left: Math.round(r.left), right: Math.round(r.right), w: Math.round(r.width)});
    }
  });
  return out.slice(0, 12);
}"""

fails = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    for path, name in PAGES:
        pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        pg.goto(BASE + path, wait_until="networkidle")
        for _ in range(4):
            pg.mouse.wheel(0, 4000)
            pg.wait_for_timeout(250)
        pg.wait_for_timeout(400)
        sw = pg.evaluate("() => document.documentElement.scrollWidth")
        bw = pg.evaluate("() => document.body.scrollWidth")
        wide = pg.evaluate(FIND_WIDE)
        ok = max(sw, bw) <= 390 and not wide
        print(f"{'OK  ' if ok else 'FAIL'} {name:12s} scrollWidth={sw} body={bw} wide={len(wide)}")
        if not ok:
            fails += 1
            print("   ", json.dumps(wide, ensure_ascii=False))
        pg.close()
    b.close()
sys.exit(1 if fails else 0)
