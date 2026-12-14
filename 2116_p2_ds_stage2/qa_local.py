#!/usr/bin/env python3
"""Stage 2 · 390x844 QA on a local copy of the site, before anything is pushed.

Serves the checkout on 127.0.0.1 (so fetch() of hub/data works exactly as on the
live host), opens each page at 390x844, and reports for every page:
  * JavaScript errors and failed requests,
  * documentElement.scrollWidth (must stay 390 — nothing may overflow),
  * the first element that sticks out past 390 px, if any,
and saves a screenshot per page into downloads/p2-subpages-stage2/.

Usage: python3 2116_p2_ds_stage2/qa_local.py [--only nearby|route|card] [--live]
--live points the same checks at koreatravelbible.com instead of the local copy.
"""
import argparse
import json
import os
import pathlib
import subprocess
import sys
import time

os.environ["LD_LIBRARY_PATH"] = ":".join([
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
])
from playwright.sync_api import sync_playwright  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = pathlib.Path("/workspace/downloads/p2-subpages-stage2")
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
PORT = 8123

PAGES = {
    "nearby": [
        ("nearby-en", "/hub/nearby/?qa=1"),
        ("nearby-en-sheet", "/hub/nearby/?spot=4&qa=1"),
        ("nearby-ja-sheet", "/hub/nearby/ja/?spot=4&qa=1"),
        ("nearby-tw-sheet", "/hub/nearby/tw/?spot=4&qa=1"),
        ("nearby-cn-sheet", "/hub/nearby/cn/?spot=4&qa=1"),
        ("nearby-es-sheet", "/hub/nearby/es/?spot=4&qa=1"),
    ],
    "route": [
        ("day-route", "/tools/day-route/?qa=1"),
        ("day-route-picked", "/tools/day-route/?spots=myeongdong,bukchon,hongdae&stay=myeongdong&qa=1"),
        ("day-route-ja", "/tools/day-route/?lang=ja&qa=1"),
        ("day-route-es", "/tools/day-route/?lang=es&qa=1"),
    ],
    "card": [
        ("order-card", "/tools/order-card/?qa=1"),
        ("order-card-ja", "/tools/order-card/?lang=ja&qa=1"),
        ("order-card-es", "/tools/order-card/?lang=es&qa=1"),
        ("order-card-spot", "/tools/order-card/?spot=4&tab=food&name=%EB%AA%85%EB%8F%99%EA%B5%90%EC%9E%90&qa=1"),
    ],
}

SHOT_JS = """() => {
  const W = window.innerWidth, over = [];
  const inScroller = el => {
    let p = el.parentElement;
    while (p && p !== document.body) {
      const s = getComputedStyle(p);
      if (s.overflowX === 'auto' || s.overflowX === 'scroll' || s.overflowX === 'hidden') return true;
      p = p.parentElement;
    }
    return false;
  };
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && r.right > W + 0.5 && !inScroller(el)) {
      over.push(el.tagName + '.' + (el.className || '').toString().slice(0, 40));
    }
  });
  const sheet = document.querySelector('.ktb-sd-sheet');
  return { sw: document.documentElement.scrollWidth, over: over.slice(0, 6),
           h: document.documentElement.scrollHeight,
           sheet: sheet ? {
             h: Math.round(sheet.getBoundingClientRect().height),
             state: (document.querySelector('.ds-sd-state') || {}).textContent || '',
             facts: document.querySelectorAll('.ds-sd-fact').length,
             acts: document.querySelectorAll('.ds-sd-act').length,
             feed: document.querySelectorAll('.ds-sd-feed .fc').length,
             report: !!document.querySelector('.ds-sd-report a')
           } : null };
}"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--live", action="store_true")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)

    base = "https://koreatravelbible.com"
    srv = None
    if not args.live:
        base = f"http://127.0.0.1:{PORT}"
        srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                               cwd=str(ROOT), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1.2)

    bad = 0
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                user_agent=UA, is_mobile=True, has_touch=True)
            for group, pages in PAGES.items():
                if args.only and args.only != group:
                    continue
                for name, path in pages:
                    pg = ctx.new_page()
                    errs, failed = [], []
                    def own(m, base_url=base):
                        u = (m.location or {}).get("url") or ""
                        return u.startswith(base_url)
                    pg.on("console", lambda m: errs.append(m.text)
                          if m.type == "error" and own(m) else None)
                    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
                    pg.on("requestfailed", lambda r: failed.append(r.url.split("?")[0]))
                    pg.goto(base + path, wait_until="load", timeout=45000)
                    pg.wait_for_timeout(2600)
                    m = pg.evaluate(SHOT_JS)
                    file = OUT / f"{name}-390.png"
                    pg.screenshot(path=str(file), full_page=False)
                    ok = m["sw"] <= 390 and not errs and not [f for f in failed if "/img/" not in f]
                    if not ok:
                        bad += 1
                    print(json.dumps({"page": name, "url": base + path, "ok": ok, "sw": m["sw"],
                                      "over": m["over"], "errors": errs[:3],
                                      "failed": failed[:4], "sheet": m["sheet"],
                                      "shot": str(file)}, ensure_ascii=False))
                    pg.close()
            b.close()
    finally:
        if srv:
            srv.terminate()
    print("FAILED" if bad else "ALL OK", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
