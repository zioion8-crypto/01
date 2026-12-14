#!/usr/bin/env python3
"""Stage 3 · 390x844 live checks against koreatravelbible.com.

Opens each page on the live host, records the JavaScript errors, the document
scrollWidth (390 is the ceiling), the elements that stick out, and saves a
screenshot into downloads/p2-subpages-stage3/. Also scans the ja/tw/cn/es
screens of the surfaces this stage touched for text that is still English.

Usage: python3 2116_p3_ds_stage3/shots_live.py [--wait 1.5]
"""
import argparse
import json
import os
import pathlib
import re
import time

os.environ["LD_LIBRARY_PATH"] = ":".join([
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
])
from playwright.sync_api import sync_playwright  # noqa: E402

OUT = pathlib.Path("/workspace/downloads/p2-subpages-stage3")
BASE = "https://koreatravelbible.com"
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

PAGES = [
    ("live-tools-en", "/tools/?qa=1"),
    ("live-tools-ja", "/tools/?lang=ja&qa=1"),
    ("live-tools-cn-night", "/tools/?lang=cn&qa=1"),
    ("live-check-en", "/tools/arrival-checklist/?nat=exempt:JP&d=2027-03-12&age=adult&qa=1"),
    ("live-check-es", "/tools/arrival-checklist/?lang=es&nat=visa:CN&d=2027-03-12&qa=1"),
    ("live-booking-en", "/hub/booking/?qa=1"),
    ("live-booking-ja", "/hub/booking/?lang=ja&qa=1"),
    ("live-booking-cn", "/hub/booking/?lang=cn&qa=1"),
    ("live-arrival-en", "/en/arrival/?qa=1"),
    ("live-arrival-tw", "/tw/arrival/?qa=1"),
    ("live-calc-es", "/tools/subway-cost-calc/?lang=es&qa=1"),
    ("live-nearby-es", "/hub/nearby/es/?qa=1"),
]

STATE = """() => {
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
      over.push(el.tagName + '.' + (el.className || '').toString().slice(0, 36));
    }
  });
  const v = document.querySelector('.ds-verdict');
  return { sw: document.documentElement.scrollWidth, over: over.slice(0, 5),
           verdict: v ? (v.innerText || '').replace(/\\s+/g, ' ').slice(0, 120) : null };
}"""

RESIDUE = """() => {
  const out = [];
  const push = t => { t = (t || '').replace(/\\s+/g, ' ').trim(); if (t) out.push(t); };
  document.querySelectorAll('main *').forEach(e => { if (!e.children.length) push(e.textContent); });
  document.querySelectorAll('.ktb-hb-k, .ktb-hb-t, .ktb-hb-s, .ktb-hb-go').forEach(e => push(e.textContent));
  document.querySelectorAll('footer.ktb-legal nav a, footer.ktb-legal p').forEach(e => push(e.textContent));
  return [...new Set(out)];
}"""

EN = re.compile(r"\\b(the|and|your|you|this|that|with|from|please|days|rides|trip|plan|cost|total|"
                r"free|airport|city|station|card|cards|pass|best|same|than|one|two|three|more|next|"
                r"open|opens|book|booking|price|prices)\\b", re.I)
CJK = re.compile(r"[\uac00-\ud7a3\u3040-\u30ff\u3400-\u9fff]")
OK_EN = re.compile(r"^(AREX|K-ETA|Klook|KKday|Trip\.com|Airalo|T-money|Climate Card|WOWPASS|"
                   r"eSIM|SKT|KTX|N Seoul Tower|GetYourGuide|Creatrip|Radical Storage|"
                   r"Welcome Pickups|CATCHTABLE|Naver Map|Tabling|Olive Young|EN|ES|JA|TW|CN)", re.I)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--wait", type=float, default=2.4)
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)

    bad = 0
    residue_total = 0
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                            user_agent=UA, is_mobile=True, has_touch=True)
        for name, path in PAGES:
            pg = ctx.new_page()
            errs = []
            pg.on("console", lambda m: errs.append(m.text)
                  if m.type == "error" and "koreatravelbible.com" in ((m.location or {}).get("url") or "") else None)
            pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
            pg.goto(BASE + path, wait_until="load", timeout=60000)
            pg.wait_for_timeout(int(args.wait * 1000))
            m = pg.evaluate(STATE)
            shot = OUT / f"{name}-390.png"
            pg.screenshot(path=str(shot), full_page=False)
            ok = m["sw"] <= 390 and not errs
            if not ok:
                bad += 1
            # residue on a screen that should not be English
            left = []
            if re.search(r"lang=(ja|tw|cn|es)|/(ja|tw|es)/", path):
                txt = pg.evaluate(RESIDUE)
                left = [t for t in txt
                        if len(EN.findall(t)) >= 2 and not CJK.search(t)
                        and not re.search(r"[áéíóúñ¿¡]", t) and not OK_EN.match(t)]
                residue_total += len(left)
            print(json.dumps({"page": name, "ok": ok, "sw": m["sw"], "over": m["over"],
                              "errors": errs[:2], "verdict": m["verdict"],
                              "english_left": left[:4], "shot": str(shot)}, ensure_ascii=False))
            pg.close()
        b.close()
    print("FAILED" if bad else "ALL OK", bad, "| english left:", residue_total)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
