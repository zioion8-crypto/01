#!/usr/bin/env python3
"""Live check at 390x844 for the 2026-12-15 P1/P2 patch.

Reads, per page, what the 09:50 QA found wrong and prints one JSON line each:
  * any "$19.99" / "Creem" in the rendered text (paid remnant — must be 0)
  * horizontal overflow (scrollWidth - clientWidth — must be 0)
  * <html lang>, and whether the bottom bar / legal footer are in that language
  * the date chip that is pressed on /hub/nearby/ (P3-6)
  * the source badge on the first pick card of /hub/nearby/es/ (P3-5)
Screenshots go to /workspace/downloads.

  python3 scripts/qa_p1p2_390_20261215.py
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
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

PAGES = [
    ("p1p2_korea_japan_390", "https://koreatravelbible.com/korea-japan/?qa=1"),
    ("p1p2_privacy_390", "https://koreatravelbible.com/privacy.html?qa=1"),
    ("p1p2_tools_390", "https://koreatravelbible.com/tools/?qa=1"),
    ("p1p2_booking_390", "https://koreatravelbible.com/hub/booking/?qa=1"),
    ("p1p2_nearby_390", "https://koreatravelbible.com/hub/nearby/?qa=1"),
    ("p1p2_nearby_es_390", "https://koreatravelbible.com/hub/nearby/es/?qa=1"),
]


def probe(page):
    return page.evaluate("""() => {
      const T = document.body ? document.body.innerText : '';
      const foot = document.querySelector('footer.ktb-legal');
      const bar = document.querySelector('nav.ktb-tabbar');
      const dayPressed = [...document.querySelectorAll('button[data-day]')]
        .filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.dataset.day);
      const firstPick = document.querySelector('#pkSteadyList li, ol.pk-list li');
      const badge = firstPick ? (firstPick.querySelector('.pk-b') || {}).textContent || null : null;
      const firstPickName = firstPick ? firstPick.querySelector('h3') ? firstPick.querySelector('h3').textContent.trim() : null : null;
      const alt = document.querySelector('.ds-bk-alt');
      return {
        url: location.href,
        title: document.title,
        htmlLang: document.documentElement.getAttribute('lang'),
        overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
        creem: (T.match(/Creem/g) || []).length,
        price1999: (T.match(/19\\.99/g) || []).length,
        refundNotice: /not refund|refunded once|no se reembolsa|返金はできません|恕不退款|不支持退款/.test(T),
        footerNav: foot ? [...foot.querySelectorAll('nav a')].map(a => a.textContent.trim()).join('|') : null,
        tabbar: bar ? [...bar.querySelectorAll('a')].map(a => a.textContent.trim()).join('|') : null,
        dayPressed: dayPressed,
        firstPick: firstPickName,
        badge: badge,
        altRow: alt ? alt.innerText.replace(/\\s+/g, ' ').trim() : null,
        freeLine: (T.match(/[^\\n]*(both countries, all free|dos países, todo gratis|2か国とも、すべて無料|兩國都免費|两国都免费)[^\\n]*/i) || [null])[0]
      };
    }""")


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox"])
        ctx = b.new_context(viewport={"width": 390, "height": 844}, user_agent=UA,
                            device_scale_factor=2, is_mobile=True, has_touch=True)
        page = ctx.new_page()
        for name, url in PAGES:
            page.goto(url, wait_until="load")
            page.wait_for_timeout(1800)
            row = probe(page)
            row["shot"] = os.path.join(OUT, name + ".png")
            page.screenshot(path=row["shot"], full_page=False)
            # a second, full-height shot of the two pages where the change sits low
            if "korea_japan" in name or "nearby" in name:
                page.screenshot(path=os.path.join(OUT, name + "_full.png"), full_page=True)
            print(json.dumps(row, ensure_ascii=False))

        # the language path: /tools/ opened after a Japanese screen (storage carry-over)
        page.goto("https://koreatravelbible.com/hub/nearby/ja/?qa=1", wait_until="load")
        page.wait_for_timeout(800)
        page.goto("https://koreatravelbible.com/tools/?qa=1", wait_until="load")
        page.wait_for_timeout(1800)
        row = probe(page)
        row["shot"] = os.path.join(OUT, "p1p2_tools_after_ja_390.png")
        page.screenshot(path=row["shot"], full_page=False)
        print(json.dumps(row, ensure_ascii=False))
        b.close()


if __name__ == "__main__":
    main()
