#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""390px pictures of the four places three reviews pointed at, from this checkout.

  qa3-top-nojs-<lang>.png    the first screen with JS off (tile count, clock line)
  qa3-tower-<lang>.png       the N Seoul Tower card's buttons: no closure inside the link,
                             a badge under the row, the price line saying it is a weekly read
  qa3-verify.png             the "How we verify" block with the affiliate line
  qa3-ticker.png             the live ticker opened

Usage: python3 scripts/shot_3sources_390.py
"""
import functools
import http.server
import os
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
from playwright.sync_api import sync_playwright  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8793
OUT = "/workspace/downloads"
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def main():
    tag = sys.argv[1] if len(sys.argv) > 1 else 'local'
    base = sys.argv[2] if len(sys.argv) > 2 else 'http://127.0.0.1:%d' % PORT
    if base.startswith('http://127.0.0.1'):
        handler = functools.partial(Quiet, directory=ROOT)
        httpd = Server(("127.0.0.1", PORT), handler)
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch()
        for lang, path in (('en', '/'), ('ja', '/ja/'), ('es', '/es/')):
            ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                user_agent=UA, is_mobile=True, java_script_enabled=False)
            pg = ctx.new_page()
            pg.goto(base + path, wait_until="load", timeout=60000)
            pg.screenshot(path='%s/%s-top-nojs-%s.png' % (OUT, tag, lang))
            ctx.close()

            ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                user_agent=UA, is_mobile=True)
            pg = ctx.new_page()
            pg.goto(base + path, wait_until="networkidle", timeout=60000)
            pg.wait_for_timeout(1000)
            # long pages here carry content-visibility:auto, so an off-screen card has an
            # empty box and cannot be scrolled to or shot; draw everything for the capture
            pg.add_style_tag(content='*{content-visibility:visible !important}')
            # the trip-prep cards live inside a closed <details> fold; open every fold so the
            # card can be shot the way a reader sees it after tapping "Your trip"
            pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
            try:
                pg.evaluate("""() => {
                  const c = [...document.querySelectorAll('li.ktb-jn-card')].find(x => x.querySelector('.ktb-jn-closed'));
                  if (c) { c.id = 'qa3-tower'; c.scrollIntoView({block: 'center'}); }
                }""")
                pg.wait_for_timeout(400)
                box = pg.evaluate("""() => {
                  const e = document.getElementById('qa3-tower');
                  if (!e) return null;
                  e.scrollIntoView({block: 'center'});
                  const r = e.getBoundingClientRect();
                  return {x: r.x + window.scrollX, y: r.y + window.scrollY, w: r.width,
                          h: Math.min(r.height, 780)};
                }""")
                if box:
                    pg.wait_for_timeout(300)
                    pg.screenshot(path='%s/%s-tower-%s.png' % (OUT, tag, lang), full_page=True,
                                  clip={'x': max(0, box['x'] - 4), 'y': max(0, box['y'] - 4),
                                        'width': min(390, box['w'] + 8), 'height': box['h'] + 8})
                else:
                    print('no tower card on', path)
            except Exception as e:
                print('tower shot failed on', path, e)
            if lang == 'en':
                # `.ktb-verify` is a <details>: open it before the shot
                v = pg.query_selector('.ktb-verify')
                if v:
                    v.scroll_into_view_if_needed()
                    pg.evaluate("document.querySelector('.ktb-verify').open = true")
                    pg.wait_for_timeout(250)
                    v.screenshot(path='%s/%s-verify.png' % (OUT, tag))
                a = pg.query_selector('.ktb-alerts')
                if a:
                    a.scroll_into_view_if_needed()
                    pg.evaluate("document.querySelector('#ktb-alerts details').open = true")
                    pg.wait_for_timeout(300)
                    a.screenshot(path='%s/%s-ticker.png' % (OUT, tag))
            ctx.close()
        b.close()
    print("shots written to", OUT)


if __name__ == '__main__':
    main()
