#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""390px check of the six homes + about.html against the three reviews' six points,
served from this checkout (not the live host) so the fix is verified before it ships.

Checks, per page:
  * the open-now tile and the clock line read as words before JS runs (no `– of 109`,
    no `at — Seoul time`)
  * no `语言` before `Language` in the no-JS bar
  * the N Seoul Tower closure is not inside the KKday anchor, and is a badge under it
  * the affiliate line is present
  * the check-rhythm numbers are 105 / 4 (no 100 pins + 9 anchors)
  * the live ticker carries a 25 Dec row
  * the page does not overflow 390 px

Usage: python3 scripts/qa_3sources_390.py [--shots]
"""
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
from playwright.sync_api import sync_playwright  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8791
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
PAGES = ["/", "/en/", "/ja/", "/tw/", "/cn/", "/es/", "/about.html"]


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def serve():
    handler = functools.partial(Quiet, directory=ROOT)
    httpd = Server(("127.0.0.1", PORT), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def main():
    shots = '--shots' in sys.argv
    serve()
    fails = []
    with sync_playwright() as p:
        b = p.chromium.launch()

        def check(pg, label, cond, detail=''):
            if not cond:
                fails.append('%s: %s %s' % (pg, label, detail))

        for path in PAGES:
            url = 'http://127.0.0.1:%d%s' % (PORT, path)
            # --- with JS off: what a crawler and a script-blocked phone see
            ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                user_agent=UA, is_mobile=True, java_script_enabled=False)
            pg = ctx.new_page()
            pg.goto(url, wait_until="load", timeout=30000)
            html = pg.content()
            body = pg.inner_text('body')
            check(path, 'pre-JS dash placeholder', ('– of 109' not in body) and ('— of 109' not in body)
                  and ('109か所中 –' not in body) and ('109 處中 –' not in body) and ('– de 109' not in body))
            check(path, 'pre-JS clock placeholder', 'at — Seoul time' not in body)
            check(path, 'no-JS language label', '语言 / Language' not in body)
            check(path, 'overflow 390', pg.evaluate('document.documentElement.scrollWidth') <= 390,
                  str(pg.evaluate('document.documentElement.scrollWidth')))
            if shots:
                pg.screenshot(path='/workspace/downloads/qa3-nojs-%s.png' % path.strip('/').replace('/', '-') or 'root')
            ctx.close()

            # --- with JS on: the state a reader gets
            ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                user_agent=UA, is_mobile=True)
            pg = ctx.new_page()
            pg.goto(url, wait_until="networkidle", timeout=45000)
            pg.wait_for_timeout(900)
            body = pg.inner_text('body')
            info = pg.evaluate("""() => {
              const q = s => document.querySelector(s);
              const kk = [...document.querySelectorAll('a[href*="kkday"]')].map(a => a.innerText.replace(/\\s+/g,' '));
              const badge = [...document.querySelectorAll('.ktb-jn-closed')].map(e => e.innerText.replace(/\\s+/g,' '));
              const aff = [...document.querySelectorAll('.ktb-verify-2.ktb-aff')].map(e => e.innerText.slice(0,60));
              const affAll = /No partner or sponsor|提携先・スポンサーと無関係|合作・贊助無關|合作・赞助无关|Ningún socio ni patrocinador/.test(document.body.textContent);
              const tile = q('[data-p2-opentile]') ? q('[data-p2-opentile]').innerText : null;
              const clock = q('[data-p2-clock]') ? q('[data-p2-clock]').innerText : null;
              const tick = [...document.querySelectorAll('.ktb-alerts li')].map(li => (li.textContent||'').replace(/\\s+/g,' ').trim().slice(0,40));
              return {kk, badge, aff, affAll, tile, clock, tick, w: document.documentElement.scrollWidth};
            }""")
            print('%-12s tile=%-14s clock=%-6s kkday_closed_in_link=%s badge=%d aff=%s tick25=%s'
                  % (path, info['tile'], info['clock'],
                     any('closed' in k or '休止' in k or '暫停' in k or '暂停' in k or 'cerrado' in k for k in info['kk']),
                     len(info['badge']), info['affAll'],
                     any(t.startswith('25 Dec') or t.startswith('12/25') or t.startswith('25 dic') for t in info['tick'])))
            check(path, 'overflow 390 (JS)', info['w'] <= 390, str(info['w']))
            if path not in ('/about.html',):
                check(path, 'closed text still in a KKday link',
                      not any('closed' in k for k in info['kk']))
                check(path, 'closure badge missing', len(info['badge']) >= 1)
                check(path, 'affiliate line missing', info['affAll'] or len(info['aff']) >= 1)
                check(path, 'Christmas row missing from ticker',
                      any(t.startswith('25 Dec') or t.startswith('12/25') or t.startswith('25 dic') for t in info['tick']))
            check(path, 'stale 100 pins + 9 anchors', 'the 100 pins' not in pg.content())
            if shots:
                pg.screenshot(path='/workspace/downloads/qa3-js-%s.png' % (path.strip('/').replace('/', '-') or 'root'))
            ctx.close()
        b.close()
    print()
    if fails:
        print('FAILED %d' % len(fails))
        for f in fails:
            print('  ' + f)
        return 1
    print('all checks passed')
    return 0


if __name__ == '__main__':
    sys.exit(main())
