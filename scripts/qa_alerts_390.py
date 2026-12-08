#!/usr/bin/env python3
"""Local 390px check of the five /alerts/ pages before they ship.

Serves work/01 on 127.0.0.1:8799 and, for each language, measures horizontal
overflow, the rendered <title>/description lengths and any JS error, then
screenshots the English and Chinese pages at 390x844.

    python3 scripts/qa_alerts_390.py            # local files
    python3 scripts/qa_alerts_390.py --live     # the deployed URLs
"""
import functools
import http.server
import json
import os
import socketserver
import sys
import threading

os.environ.setdefault("LD_LIBRARY_PATH", ":".join([
    "/workspace/work-tmp/tablibs/root/usr/lib/x86_64-linux-gnu",
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
]))
from playwright.sync_api import sync_playwright  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
PORT = 8799
EXE = "/workspace/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome"
OUT = "/workspace/evidence/alerts-1209"

LOCAL = [
    ("en", f"http://127.0.0.1:{PORT}/en/alerts/"),
    ("ja", f"http://127.0.0.1:{PORT}/ja/alerts/"),
    ("tw", f"http://127.0.0.1:{PORT}/tw/alerts/"),
    ("cn", f"http://127.0.0.1:{PORT}/cn/alerts/"),
    ("es", f"http://127.0.0.1:{PORT}/es/alerts/"),
]
LIVE = [
    ("en", "https://koreatravelbible.com/en/alerts/"),
    ("ja", "https://koreatravelbible.com/ja/alerts/"),
    ("tw", "https://koreatravelbible.com/tw/alerts/"),
    ("cn", "https://cn.koreatravelbible.com/alerts/"),
    ("es", "https://koreatravelbible.com/es/alerts/"),
]

PROBE = r"""
() => {
  const W = 390;
  const over = [];
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && r.right > W + 0.5) over.push({tag: el.tagName, cls: el.className || '', right: Math.round(r.right)});
  });
  return {
    lang: document.documentElement.lang,
    docScrollWidth: document.documentElement.scrollWidth,
    clientWidth: document.documentElement.clientWidth,
    overflow: over.slice(0, 5),
    overflowCount: over.length,
    title: document.title,
    titleBytes: new TextEncoder().encode(document.title).length,
    descLen: [...((document.querySelector('meta[name=description]')||{}).content||'')].length,
    h1: (document.querySelector('h1')||{}).innerText,
    height: document.documentElement.scrollHeight,
    canon: (document.querySelector('link[rel=canonical]')||{}).href,
    affiliate: /klook|kkday|airalo|tp-em\.com|travelpayouts/i.test(document.documentElement.innerHTML),
  };
}
"""


def serve():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def main():
    live = '--live' in sys.argv
    os.makedirs(OUT, exist_ok=True)
    httpd = None if live else serve()
    rows = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=EXE, args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu"])
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        for lang, url in (LIVE if live else LOCAL):
            pg = ctx.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)[:150]))
            pg.goto(url, wait_until="load", timeout=60000)
            pg.wait_for_timeout(600)
            m = pg.evaluate(PROBE)
            m['url'] = url
            m['jserrors'] = errs
            rows.append(m)
            tag = 'live-' if live else ''
            pg.screenshot(path=f"{OUT}/{tag}alerts-390-{lang}.png")
            pg.close()
        b.close()
    if httpd:
        httpd.shutdown()
    print(json.dumps(rows, ensure_ascii=False, indent=1))
    bad = [r for r in rows if r['overflowCount'] or r['docScrollWidth'] > 390 or r['titleBytes'] > 70 or r['jserrors'] or r['affiliate']]
    if bad:
        print("FAIL:", [r['url'] for r in bad])
        return 1
    print("OK: 390px clean, titles <=70 bytes, no JS error, no affiliate link/script")
    return 0


if __name__ == '__main__':
    sys.exit(main())
