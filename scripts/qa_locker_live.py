#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Live check for /tools/locker-fit/ (five editions), /cn/locker-fit/ and the
links around them, as a phone sees them.

    python3 scripts/qa_locker_live.py [--shots]

Checks HTTP status, sideways overflow at 390 px, JavaScript errors, that each
?lang= edition really renders its own script, that the bonus (affiliate) click
reaches GA4 as affiliate_click, and that the new page is reachable from
/tools/, /tools/night-arrival/ and /tools/subway-cost-calc/.
"""
import json
import os
import re
import sys

os.environ["LD_LIBRARY_PATH"] = ":".join([
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
])
from playwright.sync_api import sync_playwright  # noqa: E402

BASE = "https://koreatravelbible.com"
CN = "https://cn.koreatravelbible.com"
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
PROBE = """
() => {
  const W = window.innerWidth, over = [];
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && r.right > W + 0.5) {
      over.push({tag: el.tagName, cls: String(el.className || '').slice(0, 40), right: Math.round(r.right)});
    }
  });
  return {sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
          over: over.slice(0, 6), lang: document.documentElement.lang,
          hangul: (document.body.innerText.match(/[\\uac00-\\ud7a3]/g) || []).length,
          title: document.title};
}
"""
HANGUL_EXPECTED = {"en", "ja", "tw", "cn", "es"}


def main():
    shots = "--shots" in sys.argv
    log = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                            user_agent=UA, is_mobile=True)
        pg = ctx.new_page()
        errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append("PAGEERROR " + str(e)))

        # 1. every edition
        for lg in ["en", "ja", "tw", "cn", "es"]:
            url = BASE + "/tools/locker-fit/" + ("?lang=%s&qa=1" % lg if lg != "en" else "?qa=1")
            r = pg.goto(url, wait_until="load")
            pg.wait_for_timeout(700)
            st = pg.evaluate(PROBE)
            log.append((lg, r.status if r else None, st))
            assert st["sw"] <= st["cw"] + 1, (lg, st)
            assert st["hangul"] == 0, (lg, "hangul", st["hangul"])
            log.append((lg + " h1", pg.inner_text("h1")))
            log.append((lg + " out", pg.inner_text("#out").split("\n")[0:2]))
            if shots:
                pg.screenshot(path="/workspace/downloads/live-locker-390-%s.png" % lg, full_page=True)

        # 2. the bonus click must reach GA4 as affiliate_click
        pg.goto(BASE + "/tools/locker-fit/?qa=1", wait_until="load")
        pg.wait_for_timeout(400)
        pg.evaluate("() => { window.__hits = []; const push = window.dataLayer.push.bind(window.dataLayer);"
                    " window.dataLayer.push = function(o){ try { window.__hits.push({ev: o && o.event,"
                    " a0: o && o[0], a1: o && o[1], keys: o ? Object.keys(o).slice(0, 6) : null}); } catch (e) {}"
                    " return push(o); }; }")
        with ctx.expect_page() as newp:
            pg.click('a[data-ktb-partner="radical-storage"]')
        partner = newp.value
        partner.wait_for_load_state("domcontentloaded")
        log.append(("partner tab", partner.url[:90]))
        partner.close()
        hits = pg.evaluate("() => window.__hits")
        log.append(("affiliate hits", hits))
        assert any(h.get("ev") == "affiliate_click" or h.get("a1") == "affiliate_click" for h in hits), hits

        # 3. the Chinese mirror, no script at all
        r = pg.goto(CN + "/locker-fit/", wait_until="load")
        st = pg.evaluate(PROBE)
        log.append(("cn mirror", r.status if r else None, st))
        assert st["sw"] <= st["cw"] + 1, st
        raw = pg.request.get(CN + "/locker-fit/").text()
        # 2026-12-26 (2149757) and 2026-12-27: every cn page carries the one shared
        # install script (/assets/ktb-install.js), which pulls the shared analytics
        # (GA4 gtag + ktb-analytics.js; Clarity itself must stay off the cn host)
        # and the site-wide ktb-share/ktb-map-bridge assets. The mirror's own markup
        # is still script-free apart from that one external tag: no inline script.
        ext = re.findall(r'<script[^>]*src="([^"]+)"', raw)
        inline = re.findall(r'<script(?![^>]*\bsrc=)', raw)
        assert not inline, "cn mirror carries an inline script"
        assert all(x.startswith("/assets/ktb-install.js") for x in ext), ext
        allowed = ("cloudflareinsights", "ktb-install.js", "ktb-analytics.js",
                   "ktb-share.js", "ktb-map-bridge.js", "googletagmanager.com/gtag")
        injected = [x for x in pg.evaluate("() => Array.from(document.scripts).map(s => s.src || 'inline')")
                    if not any(a in x for a in allowed)]
        assert not injected, injected
        clarity = pg.evaluate("() => Array.from(document.scripts).some(s => (s.src || '').indexOf('clarity.ms') >= 0)")
        assert not clarity, "Clarity must not load on the cn host"
        if shots:
            pg.screenshot(path="/workspace/downloads/live-locker-390-cn-mirror.png", full_page=True)

        # 4. the page is linked from the index and the two neighbour tools
        for page, needle in [("/tools/", "locker-fit"),
                             ("/tools/night-arrival/", "locker-fit"),
                             ("/tools/subway-cost-calc/", "locker-fit")]:
            r = pg.goto(BASE + page, wait_until="load")
            ok = pg.evaluate("n => document.body.innerHTML.indexOf(n) >= 0", needle)
            log.append(("linked from " + page, r.status if r else None, ok))
            assert ok, page
        log.append(("JS errors", errs))
        b.close()
    for row in log:
        print("== " + " ".join(str(x) for x in row))


if __name__ == "__main__":
    main()
