#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Live check of the deployed /tools/night-arrival/ and /cn/night-arrival/.

- 390x844 iPhone-class viewport, sideways overflow per page
- the calculator answers for two landing times
- the affiliate link: <a> target, data-ktb-partner, and the GA4 affiliate_click
  the page's ktb-pdf-track.js sends when it is clicked (gtag is stubbed here, so
  nothing is sent to GA4 from this check)
- full-page screenshots to /workspace/downloads/
"""
import json
import os
import sys

os.environ["LD_LIBRARY_PATH"] = ":".join([
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
])
from playwright.sync_api import sync_playwright  # noqa: E402

UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
PROBE = """
() => {
  const W = window.innerWidth, over = [];
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && r.right > W + 0.5) over.push({tag: el.tagName, cls: String(el.className||'').slice(0,30), right: Math.round(r.right)});
  });
  return {sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
          over: over.slice(0,6), title: document.title, lang: document.documentElement.lang,
          h1: (document.querySelector('h1')||{}).textContent};
}
"""
OUT = "/workspace/downloads"


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                            user_agent=UA, is_mobile=True)
        pg = ctx.new_page()
        errs=[]
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append("PAGEERROR "+str(e)))

        pg.goto("https://koreatravelbible.com/tools/night-arrival/", wait_until="load")
        pg.wait_for_timeout(1200)
        print("EN", json.dumps(pg.evaluate(PROBE), ensure_ascii=False))
        print("EN calc:", pg.inner_text("#out").replace("\n"," | ")[:260])
        pg.screenshot(path=OUT+"/live-night-arrival-390-en.png", full_page=True)

        # affiliate wiring: stub gtag, block navigation, click the CTA
        pg.evaluate("""() => {
          window.__ev=[];
          window.gtag=function(){window.__ev.push(Array.prototype.slice.call(arguments));};
          var a=document.querySelector('a[data-ktb-partner="welcome-pickups"]');
          a.addEventListener('click',function(e){e.preventDefault();},false);
          window.__aff={href:a.getAttribute('href'),rel:a.getAttribute('rel'),target:a.getAttribute('target')};
        }""")
        pg.click('a[data-ktb-partner="welcome-pickups"]')
        pg.wait_for_timeout(400)
        print("AFF", json.dumps(pg.evaluate("() => ({aff:window.__aff, ev:window.__ev})"), ensure_ascii=False))
        print("url after click:", pg.url)

        for t in ("01:20", "23:50"):
            pg.fill("#land", t); pg.dispatch_event("#land","input"); pg.wait_for_timeout(200)
            print("calc", t, ":", pg.inner_text("#out").replace("\n"," | ")[:240])

        for lg, name in (("ja","ja"),("tw","tw"),("cn","cn"),("es","es")):
            pg.goto("https://koreatravelbible.com/tools/night-arrival/?lang=%s" % lg, wait_until="load")
            pg.wait_for_timeout(900)
            print(lg.upper(), json.dumps(pg.evaluate(PROBE), ensure_ascii=False))
            print("  related:", pg.eval_on_selector_all("#related a", "els=>els.map(e=>e.getAttribute('href'))"))
            pg.screenshot(path=OUT+"/live-night-arrival-390-%s.png" % name, full_page=True)

        pg.goto("https://cn.koreatravelbible.com/night-arrival/", wait_until="load")
        pg.wait_for_timeout(600)
        print("CN-STATIC", json.dumps(pg.evaluate(PROBE), ensure_ascii=False))
        pg.screenshot(path=OUT+"/live-night-arrival-390-cn-static.png", full_page=True)
        print("JS errors:", errs)
        b.close()


if __name__ == "__main__":
    main()
