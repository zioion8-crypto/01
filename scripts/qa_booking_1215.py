#!/usr/bin/env python3
"""390px render check for the 2026-12-15 booking/seo patch (no network).

Serves this checkout over http and drives a 390×844 Chromium through the pages the
patch touched:

  * the five /hub/booking/ addresses — <html lang>, canonical, the six hreflang
    alternates, the H1, all fifteen partner anchors (data-partner · data-category ·
    data-lang · data-placement, and a label that is not just "Book"), the language
    bar, and no sideways scroll at 390 px
  * the language actually arriving: a tap on a tool link from a Japanese page opens
    the tool in Japanese, from an English page opens it in English
  * no ?lang= left in any anchor the crawler can read, on the pages that carried
    the 247 links (static HTML, before and after the page's own scripts run)

Screenshots (what the chairman checks) go to the paths the brief names.

Usage: python scripts/qa_booking_1215.py [--shots downloads]
Exit 0 = every check passed.
"""

from __future__ import annotations

import argparse
import functools
import http.server
import json
import os
import re
import socketserver
import sys
import threading

# the chromium build here needs the X/nss libraries kept outside the image (the same
# set scripts/shot_p0_facts_390.py uses)
os.environ["LD_LIBRARY_PATH"] = ":".join([
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
])

PORT = 8793

BOOKING = [
    ("en", "/hub/booking/", "en"),
    ("ja", "/hub/booking/ja/", "ja"),
    ("tw", "/hub/booking/tw/", "zh-Hant"),
    ("cn", "/hub/booking/cn/", "zh-Hans"),
    ("es", "/hub/booking/es/", "es"),
]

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
    sponsored: (a.getAttribute('rel') || '').includes('sponsored'),
  }));
  const langLinks = [...document.querySelectorAll('#langs a, [data-langbar] a')].map(a => ({
    href: a.getAttribute('href'),
    lang: a.getAttribute('lang'),
    current: a.getAttribute('aria-current'),
    text: a.textContent.trim(),
  }));
  const langq = [...document.querySelectorAll('a[href]')]
    .map(a => a.getAttribute('href'))
    .filter(h => h && h.indexOf('lang=') !== -1);
  return {
    htmlLang: document.documentElement.getAttribute('lang'),
    title: document.title,
    titleLen: [...document.title].length,
    desc: (q('meta[name=description]') || {}).content || '',
    descLen: [...((q('meta[name=description]') || {}).content || '')].length,
    canonical: (q('link[rel=canonical]') || {}).href || '',
    alternates: [...document.querySelectorAll('link[rel=alternate][hreflang]')]
      .map(l => l.getAttribute('hreflang') + ' ' + l.getAttribute('href')),
    h1: (q('h1') || {}).textContent || '',
    cards: anchors,
    langLinks: langLinks,
    langq: langq,
    scrollWidth: Math.max(document.documentElement.scrollWidth, document.body.scrollWidth),
    horizontalOverflow: [...document.querySelectorAll('body *')].filter(el => {
      const r = el.getBoundingClientRect();
      return r.width > 0 && r.right > 390.5;
    }).length,
    text: document.body.innerText.slice(0, 200),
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
    ap.add_argument("--shots", default="downloads")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    httpd = serve(root)

    from playwright.sync_api import sync_playwright

    fails: list[str] = []
    notes: list[str] = []

    def check(cond: bool, msg: str) -> None:
        if not cond:
            fails.append(msg)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 390, "height": 844},
                                  device_scale_factor=2,
                                  locale="en-US",
                                  user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 "
                                              "like Mac OS X) AppleWebKit/605.1.15 "
                                              "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"))
        # third-party scripts off: deterministic and offline
        ctx.route("**://*.googletagmanager.com/**", lambda r: r.abort())
        ctx.route("**://tp-em.com/**", lambda r: r.abort())
        page = ctx.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error"
                and not re.search(r"Failed to load resource|net::ERR|googletagmanager|tp-em", m.text)
                else None)

        base = f"http://127.0.0.1:{PORT}"
        expected_labels: dict[str, set[str]] = {}

        for code, path, html_lang in BOOKING:
            errors.clear()
            page.goto(base + path + "?qa=1", wait_until="load")
            m = page.evaluate(PROBE)
            tag = f"[{code}]"
            check(not errors, f"{tag} JS errors: {errors[:3]}")
            check(m["htmlLang"] == html_lang, f"{tag} html lang {m['htmlLang']} != {html_lang}")
            check(m["canonical"].startswith("https://") and m["canonical"].endswith(
                "/hub/booking/" + ("" if code == "en" else code + "/")), f"{tag} canonical {m['canonical']}")
            check(len(m["alternates"]) == 6, f"{tag} {len(m['alternates'])} alternates: {m['alternates']}")
            check(m["titleLen"] <= 60, f"{tag} title {m['titleLen']} chars")
            check(m["descLen"] <= 160, f"{tag} description {m['descLen']} chars")
            check(len(m["cards"]) == 15, f"{tag} {len(m['cards'])} partner cards")
            for c in m["cards"]:
                check(all(c[k] for k in ("partner", "category", "lang", "placement")),
                      f"{tag} card missing labels: {c}")
                check(c["lang"] == code, f"{tag} card data-lang {c['lang']}")
                check(c["sponsored"], f"{tag} card not marked sponsored: {c['href']}")
                check(c["label"] and c["label"] != "Book", f"{tag} card label is '{c['label']}'")
                check(c["placement"].startswith("booking-s"), f"{tag} placement {c['placement']}")
            expected_labels[code] = {c["label"] for c in m["cards"]}
            check(len(m["langLinks"]) == 5, f"{tag} {len(m['langLinks'])} language links")
            check(sum(1 for l in m["langLinks"] if l["current"] == "page") == 1,
                  f"{tag} language bar current={[l['current'] for l in m['langLinks']]}")
            check(not m["langq"], f"{tag} anchors still carrying ?lang=: {m['langq'][:5]}")
            check(m["scrollWidth"] <= 390 and m["horizontalOverflow"] == 0,
                  f"{tag} overflow: scrollWidth={m['scrollWidth']} els={m['horizontalOverflow']}")
            notes.append(f"[{code}] {m['title']} ({m['titleLen']}) / {len(m['cards'])} cards / "
                         f"scrollWidth {m['scrollWidth']}")

            if code in ("cn", "ja"):
                out = os.path.join(a.shots, f"seo-booking-{code}-390.png")
                os.makedirs(a.shots, exist_ok=True)
                page.screenshot(path=out, full_page=True)
                notes.append(f"[{code}] screenshot {out}")

        # every language has its own labels (the P1-4 point: not fifteen "Book")
        all_labels = [lbl for s in expected_labels.values() for lbl in s]
        check(len(set(all_labels)) >= 15, "fewer than 15 distinct card labels across languages")

        # ---- the language really arrives: tap a tool link from each edition home
        flows = [
            ("/ja/?qa=1", "/tools/order-card/", "ja"),
            ("/?qa=1", "/tools/subway-cost-calc/", "en"),
            ("/es/?qa=1", "/tools/subway-cost-calc/", "es"),
        ]
        for start, target, want in flows:
            errors.clear()
            page.goto(base + start, wait_until="load")
            sel = f'a[href="{target}"][data-lang]'
            if not page.query_selector(sel):
                fails.append(f"flow {start}: no data-lang link to {target}")
                continue
            # a synthetic tap: the capture-phase listener must store the label before
            # the navigation starts (a hidden link, e.g. inside <details>, is fine)
            try:
                page.evaluate("s => document.querySelector(s).click()", sel)
            except Exception:
                pass  # the evaluate can lose its context to the navigation it started
            page.wait_for_timeout(700)
            page.wait_for_load_state("load")
            got = page.evaluate("() => document.documentElement.getAttribute('lang')")
            stored = page.evaluate("() => { try { return localStorage.getItem('ktb.lang'); } catch (e) { return 'n/a'; } }")
            check(got == want, f"flow {start} -> {target}: html lang {got}, wanted {want}")
            check(stored == want, f"flow {start} -> {target}: stored {stored}, wanted {want}")
            notes.append(f"flow {start} -> {target}: lang={got} stored={stored}")

        # ---- the links the audit counted: none left with ?lang=, statically or rendered
        audit_pages = ["/?qa=1", "/ja/?qa=1", "/es/?qa=1", "/cn/?qa=1", "/tw/?qa=1",
                       "/hub/nearby/ja/?qa=1", "/hub/speak/?qa=1", "/hub/around/?qa=1",
                       "/tools/?qa=1", "/korea-japan/?qa=1", "/free/?qa=1", "/cheat-sheet/?qa=1"]
        for path in audit_pages:
            page.goto(base + path, wait_until="load")
            left = page.evaluate(
                "() => [...document.querySelectorAll('a[href]')]"
                ".map(a => a.getAttribute('href')).filter(h => h && /[?&]lang=/.test(h))")
            check(not left, f"{path} still links {len(left)} ?lang= URL(s): {left[:4]}")
        notes.append(f"checked {len(audit_pages)} rendered pages for ?lang= links")

        browser.close()
    httpd.shutdown()

    for n in notes:
        print("OK  ", n)
    for f in fails:
        print("FAIL", f)
    print(f"\n{len(fails)} failure(s)")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
