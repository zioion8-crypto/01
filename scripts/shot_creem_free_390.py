#!/usr/bin/env python3
"""390x844 proof of the $0 one-page guide CTA on the live site.

For each page it scrolls the Creem CTA into view, reads the anchor's href and
visible text, and writes a screenshot. Prints one JSON line per page.

  python3 scripts/shot_creem_free_390.py
"""
import json
import os

os.environ["LD_LIBRARY_PATH"] = ":".join([
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
])
from playwright.sync_api import sync_playwright  # noqa: E402

OUT = "/workspace/downloads"
TAG = "?qa=1"
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

# (output file, url, css selector of the CTA)
PAGES = [
    ("creem_free_webapp_linked_390.png",
     "https://koreatravelbible.com/free/" + TAG, "#one-pager a"),
    ("creem_free_en_390.png",
     "https://koreatravelbible.com/en/" + TAG, ".ktb-free-entry .ktb-free-button"),
    ("creem_free_root_390.png",
     "https://koreatravelbible.com/" + TAG, ".kfr"),
    ("creem_free_ja_390.png",
     "https://koreatravelbible.com/ja/" + TAG, ".ktb-free-rows .kfr"),
    ("creem_free_tw_390.png",
     "https://koreatravelbible.com/tw/" + TAG, ".ktb-free-rows .kfr"),
    ("creem_free_es_390.png",
     "https://koreatravelbible.com/es/" + TAG, ".ktb-free-rows .kfr"),
    ("creem_free_tools_390.png",
     "https://koreatravelbible.com/tools/" + TAG, "#exitFree"),
]


def main():
    rows = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--no-sandbox"])
        ctx = browser.new_context(viewport={"width": 390, "height": 844},
                                  device_scale_factor=2, is_mobile=True,
                                  has_touch=True, user_agent=UA)
        page = ctx.new_page()
        for name, url, sel in PAGES:
            page.goto(url, wait_until="networkidle", timeout=60000)
            el = page.query_selector(sel)
            if not el:
                rows.append({"page": url, "selector": sel, "found": False})
                continue
            info = el.evaluate("""el => ({
                href: el.href,
                text: (el.innerText || '').replace(/\\s+/g, ' ').trim().slice(0, 160),
                visible: !!(el.offsetWidth || el.offsetHeight)
            })""")
            el.evaluate("el => el.scrollIntoView({block: 'center', behavior: 'instant'})")
            page.wait_for_timeout(900)
            box = el.bounding_box() or {}
            # one screenshot of the block the button sits in, plus the viewport
            page.screenshot(path=os.path.join(OUT, name))
            rows.append({"page": url, "selector": sel, "found": True,
                         "href": info["href"], "text": info["text"],
                         "visible": info["visible"],
                         "box": {k: round(v) for k, v in box.items()},
                         "shot": os.path.join(OUT, name)})
        browser.close()
    print(json.dumps(rows, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
