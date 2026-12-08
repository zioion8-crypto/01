#!/usr/bin/env python3
"""390x844 screenshot of the live /near/ page (one per language).

Writes downloads/pseo-near-seongsu-390.png (English) plus the ja/tw/cn/es twins,
and prints the overflow measurement taken on the live page.

Usage: python3 scripts/shot_pages_390.py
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

OUT = "/workspace/downloads"
PAGES = [
    ("pseo-near-seongsu-390.png", "https://koreatravelbible.com/near/seoul/seongsu/?qa=1"),
    ("pseo-near-seongsu-ja-390.png", "https://koreatravelbible.com/ja/near/seoul/seongsu/?qa=1"),
    ("pseo-near-seongsu-tw-390.png", "https://koreatravelbible.com/tw/near/seoul/seongsu/?qa=1"),
    ("pseo-near-seongsu-cn-390.png", "https://cn.koreatravelbible.com/near/seoul/seongsu/?qa=1"),
    ("pseo-near-seongsu-es-390.png", "https://koreatravelbible.com/es/near/seoul/seongsu/?qa=1"),
]
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")


def main():
    res = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                            user_agent=UA, is_mobile=True)
        pg = ctx.new_page()
        for name, url in PAGES:
            pg.goto(url, wait_until="load", timeout=45000)
            m = pg.evaluate("""() => {
                const W=390, over=[];
                document.querySelectorAll('body *').forEach(el=>{
                    const r=el.getBoundingClientRect();
                    if(r.width>0 && r.right>W+0.5) over.push(el.tagName+'.'+el.className);
                });
                return {scrollWidth:document.documentElement.scrollWidth,
                        overflow:over.slice(0,5), title:document.title};
            }""")
            path = os.path.join(OUT, name)
            pg.screenshot(path=path, full_page=False)
            res.append({"file": path, "url": url, **m})
            print(json.dumps(res[-1], ensure_ascii=False))
        b.close()
    return 0 if all(r["scrollWidth"] <= 390 and not r["overflow"] for r in res) else 1


if __name__ == "__main__":
    sys.exit(main())
