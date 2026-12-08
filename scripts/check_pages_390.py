#!/usr/bin/env python3
"""390px (iPhone-class) horizontal-overflow check for the /near/ pages.

Serves a generated tree from disk (no network) and measures, on every page:
  * document.scrollWidth <= 390  (no sideways scroll)
  * every element's right edge <= 390  (nothing bleeds off the screen)
  * <title> and <meta description> lengths as served

Usage: python3 scripts/check_pages_390.py --dir ../pseo-qa [--all]
Exit 0 = clean.
"""
import argparse
import functools
import http.server
import json
import os
import socketserver
import sys
import threading

PORT = 8791

PROBE = r"""
() => {
  const W = 390;
  const over = [];
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && r.right > W + 0.5) {
      over.push({tag: el.tagName, cls: el.className || '', right: Math.round(r.right)});
    }
  });
  return {
    docScrollWidth: document.documentElement.scrollWidth,
    bodyScrollWidth: document.body.scrollWidth,
    overflow: over.slice(0, 5),
    overflowCount: over.length,
    title: document.title,
    titleBytes: new TextEncoder().encode(document.title).length,
    desc: (document.querySelector('meta[name=description]') || {}).content || '',
    descLen: [...((document.querySelector('meta[name=description]') || {}).content || '')].length,
  };
}
"""


def serve(directory):
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=directory)
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--all", action="store_true", help="check every page, not a sample")
    a = ap.parse_args()
    root = os.path.abspath(a.dir)
    httpd = serve(root)

    rel = []
    # en renders at the root (/near/...), the others under /{lang}/near/
    for sub in ("near", "ja/near", "tw/near", "cn/near", "es/near"):
        for dirpath, _d, files in os.walk(os.path.join(root, sub)):
            for f in files:
                if f == "index.html":
                    rel.append(os.path.relpath(os.path.join(dirpath, f), root))
    rel.sort()
    if not a.all:
        pick = ["seoul/seongsu", "seoul/jongno-gwanghwamun/culture", "jeju/east-jeju",
                "busan/haeundae-suyeong", "seoul/rainy-day", "busan/night"]
        rel = [r for r in rel if any(p in r for p in pick)]

    from playwright.sync_api import sync_playwright
    bad = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        for r in rel:
            url = "http://127.0.0.1:%d/%s" % (PORT, r.replace(os.sep, "/"))
            page.goto(url, wait_until="load")
            m = page.evaluate(PROBE)
            ok = m["docScrollWidth"] <= 390 and m["bodyScrollWidth"] <= 390 and m["overflowCount"] == 0
            if not ok:
                bad.append(dict(page=r, **m))
            if r.endswith("seoul/seongsu/index.html"):
                print(json.dumps({"page": r, **m}, ensure_ascii=False))
        browser.close()
    httpd.shutdown()
    print(json.dumps({"checked": len(rel), "overflow_pages": len(bad), "bad": bad[:10]},
                     ensure_ascii=False))
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
