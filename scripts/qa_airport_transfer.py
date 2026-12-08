#!/usr/bin/env python3
"""QA the airport-transfer tool at 390 px: overflow, JS errors, screenshots."""
import functools, http.server, json, os, socketserver, sys, threading

PORT = 8812
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ROOT = os.path.abspath(ROOT)

PROBE = r"""
() => {
  const W = 390, over = [];
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && r.right > W + 0.5) over.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,40), right: Math.round(r.right)});
  });
  return {scroll: document.documentElement.scrollWidth, body: document.body.scrollWidth,
          over: over.slice(0,6), n: over.length,
          title: document.title, titleBytes: new TextEncoder().encode(document.title).length,
          desc: (document.querySelector('meta[name=description]')||{}).content||''};
}
"""

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
socketserver.TCPServer.allow_reuse_address = True
httpd = socketserver.TCPServer(("127.0.0.1", PORT), handler)
threading.Thread(target=httpd.serve_forever, daemon=True).start()

from playwright.sync_api import sync_playwright

pages = [
    ("/tools/airport-transfer/", "at-tool-en"),
    ("/tools/airport-transfer/?lang=ja", "at-tool-ja"),
    ("/tools/airport-transfer/?lang=cn", "at-tool-cn"),
    ("/tools/airport-transfer/?lang=es", "at-tool-es"),
    ("/tools/airport-transfer/?lang=tw", "at-tool-tw"),
    ("/embed/airport-transfer/", "at-embed"),
    ("/cn/airport-transfer/", "at-cn-static"),
    ("/tools/", "at-tools-index"),
    ("/hub/around/", "at-hub-around"),
]
out = []
with sync_playwright() as p:
    b = p.chromium.launch()
    for path, name in pages:
        pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("http://127.0.0.1:%d%s&qa=1" % (PORT, path) if "?" in path else "http://127.0.0.1:%d%s?qa=1" % (PORT, path),
                wait_until="load")
        pg.wait_for_timeout(400)
        m = pg.evaluate(PROBE)
        shot = "/workspace/downloads/%s-390.png" % name
        pg.screenshot(path=shot, full_page=True)
        out.append({"page": name, "errors": errs, "shot": shot, **m})
        pg.close()
    # interaction test on the English tool: pick Jamsil, T2, 4 people, night
    pg = b.new_page(viewport={"width": 390, "height": 844})
    pg.goto("http://127.0.0.1:%d/tools/airport-transfer/?qa=1" % PORT, wait_until="load")
    pg.click('#areas button[data-a="jamsil"]')
    pg.click('#term button[data-t="T2"]')
    for _ in range(2):
        pg.click("#plus")
    pg.click('#time button[data-n="n2"]')
    pg.wait_for_timeout(300)
    vals = pg.evaluate("() => ({big: document.getElementById('bigVal').textContent, name: document.getElementById('bigName').textContent, group: document.getElementById('bigGroup').textContent, pax: document.getElementById('paxV').textContent, rows: document.querySelectorAll('#modes .mode').length, area: document.getElementById('areaH').textContent, embed: document.getElementById('embedCode').value.slice(0,80)})")
    pg.screenshot(path="/workspace/downloads/at-tool-jamsil-390.png", full_page=True)
    out.append({"interaction": vals})
    pg.close()
    b.close()
httpd.shutdown()
print(json.dumps(out, ensure_ascii=False, indent=1))
