#!/usr/bin/env python3
"""390x844 screenshots of the three P0 fact fixes on the live site.

Writes /workspace/downloads/p0facts-*.png and prints the text each fix has to
show (or must no longer show), so the check is on the rendered page, not on the
source file.
"""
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

OUT = "/workspace/downloads"
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                            user_agent=UA, is_mobile=True)
        pg = ctx.new_page()

        # ---- (1) Anguk on the Seoul transit map, Spanish
        pg.goto("https://koreatravelbible.com/tools/seoul-transit-map/?lang=es&qa=1",
                wait_until="networkidle")
        pg.wait_for_timeout(1200)
        xfer = pg.inner_text("#xfer")
        print("XFER contains Anguk:", "Anguk" in xfer)
        print("XFER rows:", xfer.replace("\n", " | ")[:400])
        maps = pg.inner_text("#maps")
        print("Anguk line badge anywhere on the strips:", "↕6" in maps)
        line3 = pg.evaluate("""() => {
          const els=[...document.querySelectorAll('#maps *')];
          const hit=els.filter(e=>e.children.length===0 && /Anguk/.test(e.textContent));
          const card=hit.length? hit[0].closest('div') : null;
          return null;
        }""")
        el = pg.query_selector("#xfer")
        if el:
            el.scroll_into_view_if_needed()
            pg.wait_for_timeout(300)
            pg.screenshot(path=OUT + "/p0facts-anguk-es-390.png")
        pg.goto("https://koreatravelbible.com/tools/seoul-transit-map/?lang=es&qa=1#maps",
                wait_until="networkidle")
        pg.wait_for_timeout(800)
        pg.evaluate("""() => {
          const t=[...document.querySelectorAll('#maps *')].find(
            e=>e.children.length===0 && /^Anguk$|Anguk/.test(e.textContent) && e.textContent.length<20);
          if(t) t.scrollIntoView({block:'center'});
        }""")
        pg.wait_for_timeout(300)
        pg.screenshot(path=OUT + "/p0facts-anguk-strip-es-390.png")

        # ---- (2) the night notice on the fare calculator, Spanish
        pg.goto("https://koreatravelbible.com/tools/subway-cost-calc/?lang=es&qa=1",
                wait_until="networkidle")
        pg.wait_for_timeout(1000)
        nb = pg.inner_text(".nb5nt")
        print("--- night notice (es) ---")
        print(nb.replace("\n", " | ")[:600])
        print("says 11 de diciembre:", "11 de diciembre" in nb)
        pg.eval_on_selector(".nb5nt", "e=>e.scrollIntoView({block:'center'})")
        pg.wait_for_timeout(400)
        pg.screenshot(path=OUT + "/p0facts-night-es-390.png")

        # ---- (3) the pass bullet on the five homes
        homes = [
            ("en", "https://koreatravelbible.com/en/"),
            ("ja", "https://koreatravelbible.com/ja/"),
            ("tw", "https://koreatravelbible.com/tw/"),
            ("cn", "https://cn.koreatravelbible.com/"),
            ("es", "https://koreatravelbible.com/es/"),
        ]
        for code, url in homes:
            pg.goto(url + "?qa=" + code, wait_until="domcontentloaded", timeout=60000)
            pg.wait_for_timeout(2500)
            li = pg.evaluate("""() => {
              const l=[...document.querySelectorAll('li')].find(
                e=>/1, ?3, ?7|1, 3 o 7|1／3／7|1・3・7/.test(e.textContent) && /KTX/.test(e.textContent));
              return l ? l.textContent.trim() : null;
            }""")
            print(f"[{code}] {li}")
            if code in ("es", "ja"):
                pg.evaluate("""() => {
                  const l=[...document.querySelectorAll('li')].find(
                    e=>/1, ?3, ?7|1, 3 o 7|1／3／7|1・3・7/.test(e.textContent) && /KTX/.test(e.textContent));
                  if(l) l.scrollIntoView({block:'center'});
                }""")
                pg.wait_for_timeout(300)
                pg.screenshot(path=OUT + f"/p0facts-pass-{code}-390.png")
        b.close()


if __name__ == "__main__":
    sys.exit(main())
