#!/usr/bin/env python3
"""390px QA for /hub/shop/ — the five language editions (2026-12-23, 784 · 785).

Without --base it serves this checkout over http and drives a 390×844 Chromium
through the five pages (the same pattern as scripts/qa_booking_1215.py). With
--base https://koreatravelbible.com it checks the live pages after the push.

Checks per page:
  * HTTP 200 (live) · <html lang> · canonical · six hreflang alternates
  * title ≤ 60 chars · description ≤ 160 chars
  * five Klook cards: href, sponsored+noopener, data-partner/category/lang/placement
  * the two stock-status notices (GS25 sold out · Shinsegae benefit unavailable)
  * internal links: 3 /near/ areas + 1 tax-refund guide, all returning 200
  * window.__ktbAnalytics === 1
  * no sideways scroll at 390 px (scrollWidth ≤ 390, zero elements past 390.5)
  * full-page screenshot → downloads/shop-<lang>-390.png

Usage: python scripts/qa_shop_390.py [--root .] [--base URL] [--shots downloads]
Exit 0 = every check passed.
"""

from __future__ import annotations

import argparse
import functools
import http.server
import os
import re
import socketserver
import sys
import threading

os.environ["LD_LIBRARY_PATH"] = ":".join([
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
])

PORT = 8797

PAGES = [
    ("en", "/hub/shop/", "en", "https://koreatravelbible.com/hub/shop/"),
    ("ja", "/hub/shop/ja/", "ja", "https://koreatravelbible.com/hub/shop/ja/"),
    ("tw", "/hub/shop/tw/", "zh-Hant", "https://koreatravelbible.com/hub/shop/tw/"),
    ("cn", "/hub/shop/cn/", "zh-Hans", "https://cn.koreatravelbible.com/hub/shop/cn/"),
    ("es", "/hub/shop/es/", "es", "https://koreatravelbible.com/hub/shop/es/"),
]

KLOOK_URLS = {
    "olive": "https://tp.media/r?campaign_id=137&marker=818623&p=4110&sub_id=ktb-shop-olive&trs=613450&u=https%3A%2F%2Fwww.klook.com%2Factivity%2F126803-olive-young-cash-voucher%2F",
    "daiso": "https://tp.media/r?campaign_id=137&marker=818623&p=4110&sub_id=ktb-shop-daiso&trs=613450&u=https%3A%2F%2Fwww.klook.com%2Factivity%2F138143-daiso-mobile-coupon-cash-voucher-in-korea%2F",
    "gs25": "https://tp.media/r?campaign_id=137&marker=818623&p=4110&sub_id=ktb-shop-gs25&trs=613450&u=https%3A%2F%2Fwww.klook.com%2Factivity%2F158146-korea-gs25-convenience-store-cash-voucher%2F",
    "shin": "https://tp.media/r?campaign_id=137&marker=818623&p=4110&sub_id=ktb-shop-shin&trs=613450&u=https%3A%2F%2Fwww.klook.com%2Factivity%2F100312-shinsegae-duty-free-myeongdong-busan-incheon-airport-store-voucher-fit-seoul%2F",
    "shin2": "https://tp.media/r?campaign_id=137&marker=818623&p=4110&sub_id=ktb-shop-shin2&trs=613450&u=https%3A%2F%2Fwww.klook.com%2Factivity%2F112263-shinsegae-duty-free-myeongdong-busan%2F",
}

PROBE = r"""
() => {
  const q = (s) => document.querySelector(s);
  const anchors = [...document.querySelectorAll('a.ds-bk-go')].map(a => ({
    partner: a.getAttribute('data-partner'),
    category: a.getAttribute('data-category'),
    lang: a.getAttribute('data-lang'),
    placement: a.getAttribute('data-placement'),
    label: a.textContent.trim(),
    href: a.getAttribute('href'),
    target: a.getAttribute('target'),
    rel: a.getAttribute('rel') || '',
  }));
  const internal = [...document.querySelectorAll('main a[href]')]
    .map(a => a.getAttribute('href'))
    .filter(h => h && h.startsWith('/'));
  const statuses = [...document.querySelectorAll('.ds-sh-status')].map(s => s.textContent.trim());
  const langLinks = [...document.querySelectorAll('#langs a')].map(a => ({
    href: a.getAttribute('href'), lang: a.getAttribute('lang'),
    current: a.getAttribute('aria-current'), text: a.textContent.trim() }));
  return {
    htmlLang: document.documentElement.getAttribute('lang'),
    title: document.title, titleLen: [...document.title].length,
    desc: (q('meta[name=description]') || {}).content || '',
    descLen: [...((q('meta[name=description]') || {}).content || '')].length,
    canonical: (q('link[rel=canonical]') || {}).href || '',
    alternates: [...document.querySelectorAll('link[rel=alternate][hreflang]')]
      .map(l => l.getAttribute('hreflang') + ' ' + l.getAttribute('href')),
    h1: (q('h1') || {}).textContent || '',
    cards: anchors, internal, statuses, langLinks,
    analytics: window.__ktbAnalytics || 0,
    scrollWidth: Math.max(document.documentElement.scrollWidth, document.body.scrollWidth),
    horizontalOverflow: [...document.querySelectorAll('body *')].filter(el => {
      const r = el.getBoundingClientRect();
      return r.width > 0 && r.right > 390.5;
    }).length,
    klookLinks: [...document.querySelectorAll('a[href*="klook.com"]')].length,
  };
}
"""


def serve(directory: str):
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=directory)
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--base", default="")
    ap.add_argument("--shots", default="downloads")
    a = ap.parse_args()

    httpd = None
    if a.base:
        base = a.base.rstrip("/")
    else:
        httpd = serve(os.path.abspath(a.root))
        base = f"http://127.0.0.1:{PORT}"

    from playwright.sync_api import sync_playwright

    fails: list[str] = []
    notes: list[str] = []

    def check(cond: bool, msg: str) -> None:
        if not cond:
            fails.append(msg)

    os.makedirs(a.shots, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                  locale="en-US",
                                  user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                                              "AppleWebKit/605.1.15 (KHTML, like Gecko) "
                                              "Version/17.0 Mobile/15E148 Safari/604.1"))
        ctx.route("**://*.googletagmanager.com/**", lambda r: r.abort())
        ctx.route("**://tp-em.com/**", lambda r: r.abort())
        ctx.route("**://static.cloudflareinsights.com/**", lambda r: r.abort())
        page = ctx.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda e: errors.append(str(e)))

        internal_seen: dict[str, str] = {}
        for code, path, html_lang, canon in PAGES:
            errors.clear()
            url = base + path + "?qa=1"
            resp = page.goto(url, wait_until="load")
            if a.base:
                check(resp is not None and resp.status == 200,
                      f"[{code}] live HTTP {resp.status if resp else 'none'}")
            try:
                page.wait_for_function("() => window.__ktbAnalytics === 1", timeout=6000)
            except Exception:
                pass
            page.wait_for_timeout(500)
            m = page.evaluate(PROBE)
            tag = f"[{code}]"
            check(not errors, f"{tag} JS errors: {errors[:3]}")
            check(m["htmlLang"] == html_lang, f"{tag} html lang {m['htmlLang']} != {html_lang}")
            check(m["canonical"] == canon, f"{tag} canonical {m['canonical']} != {canon}")
            check(len(m["alternates"]) == 6, f"{tag} {len(m['alternates'])} alternates")
            check(m["titleLen"] <= 60, f"{tag} title {m['titleLen']} chars")
            check(m["descLen"] <= 160, f"{tag} description {m['descLen']} chars")
            check(bool(m["h1"].strip()), f"{tag} empty h1")
            check(len(m["cards"]) == 5, f"{tag} {len(m['cards'])} Klook cards")
            got_urls = [c["href"] for c in m["cards"]]
            for k, u in KLOOK_URLS.items():
                check(u in got_urls, f"{tag} missing Klook card {k}: {u}")
            for c in m["cards"]:
                check(c["partner"] == "klook", f"{tag} partner {c['partner']}")
                check(c["lang"] == code, f"{tag} card data-lang {c['lang']}")
                check(c["placement"] in ("shop-s1", "shop-s2"), f"{tag} placement {c['placement']}")
                check("sponsored" in c["rel"] and "noopener" in c["rel"],
                      f"{tag} rel not sponsored+noopener: {c['href']} ({c['rel']})")
                check(c["target"] == "_blank", f"{tag} target {c['target']}")
                check(c["label"] != "Book" and len(c["label"]) > 4, f"{tag} label {c['label']!r}")
            for cat in ("shop-voucher", "shop-dutyfree"):
                check(any(c["category"] == cat for c in m["cards"]), f"{tag} no card in {cat}")
            check(len(m["statuses"]) == 2, f"{tag} {len(m['statuses'])} stock-status notices: {m['statuses']}")
            check(m["analytics"] == 1, f"{tag} window.__ktbAnalytics={m['analytics']}")
            check(m["klookLinks"] == 5, f"{tag} {m['klookLinks']} anchors to klook.com (want 5)")
            check(m["scrollWidth"] <= 390 and m["horizontalOverflow"] == 0,
                  f"{tag} overflow: scrollWidth={m['scrollWidth']} els={m['horizontalOverflow']}")
            check(len(m["langLinks"]) == 5 and
                  sum(1 for l in m["langLinks"] if l["current"] == "page") == 1,
                  f"{tag} language bar: {m['langLinks']}")
            for h in m["internal"]:
                internal_seen.setdefault(h, code)
            notes.append(f"[{code}] {m['title']} ({m['titleLen']}) · cards {len(m['cards'])} · "
                         f"status {len(m['statuses'])} · analytics {m['analytics']} · "
                         f"scrollWidth {m['scrollWidth']} · overflow {m['horizontalOverflow']}")
            out = os.path.join(a.shots, f"shop-{code}-390.png")
            page.screenshot(path=out, full_page=True)
            notes.append(f"[{code}] screenshot {out}")

        # internal links (areas + tax guide + nearby) must answer 200 (checked on page context)
        for h, code in sorted(internal_seen.items()):
            if h.startswith("/hub/") or h.startswith("/near/") or h.startswith("/en/") \
                    or re.match(r"^/(ja|tw|cn|es)/", h) or h in ("/tools/",):
                r = page.request.get(base + h)
                check(r.status == 200, f"internal {h} (from [{code}]) -> HTTP {r.status}")
        notes.append(f"checked {len(internal_seen)} distinct internal links")

        browser.close()
    if httpd:
        httpd.shutdown()

    for n in notes:
        print("OK  ", n)
    for f in fails:
        print("FAIL", f)
    print(f"\n{len(fails)} failure(s)")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
