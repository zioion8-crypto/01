#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Live 390px verification of the three reviews' six points, after the push.

Waits for the deploy to reach the host (the open-now tile reads "109 checked"), then
checks /, /en/, /ja/, /tw/, /cn/, /es/ and about.html on koreatravelbible.com and
writes downloads/live3-*.png.

Usage: python3 scripts/verify_3sources_live.py
Exit: 0 all checks passed, 1 something is still wrong on the host
"""
import os
import sys
import time

os.environ["LD_LIBRARY_PATH"] = ":".join([
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
])
from playwright.sync_api import sync_playwright  # noqa: E402

UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
OUT = "/workspace/downloads"
BASE = "https://koreatravelbible.com"
PAGES = [("/", "en"), ("/en/", "en2"), ("/ja/", "ja"), ("/tw/", "tw"),
         ("/cn/", "cn"), ("/es/", "es"), ("/about.html", "about")]


def wait_for_deploy(ctx, limit=420):
    """Fetch the raw HTML (no JS) until the new static tile is on the host."""
    t0 = time.time()
    while time.time() - t0 < limit:
        try:
            r = ctx.request.get(BASE + '/?cb=%d' % int(time.time()), timeout=30000)
            if 'data-p2-opentile>109 checked<' in r.text():
                print('deploy seen after %.0fs' % (time.time() - t0))
                return True
        except Exception as e:
            print('poll failed:', e)
        time.sleep(10)
    return False


def main():
    fails = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                            user_agent=UA, is_mobile=True)
        if not wait_for_deploy(ctx):
            print("deploy not seen in 7 minutes; checking anyway")
        ctx.close()

        for path, slug in PAGES:
            ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                user_agent=UA, is_mobile=True, java_script_enabled=False)
            pg = ctx.new_page()
            pg.goto(BASE + path + '?qa=1', wait_until="load", timeout=60000)
            body = pg.inner_text('body')
            pre = {
                'dash_tile': ('– of 109' in body) or ('— of 109' in body) or ('109か所中 –' in body)
                             or ('109 處中 –' in body) or ('– de 109' in body),
                'dash_clock': 'at — Seoul time' in body,
                'lang_cn_first': '语言 / Language' in body,
                'w': pg.evaluate('document.documentElement.scrollWidth'),
            }
            for k, v in (('pre-JS dash placeholder', pre['dash_tile']),
                         ('pre-JS clock placeholder', pre['dash_clock']),
                         ('no-JS language label', pre['lang_cn_first'])):
                if v:
                    fails.append('%s %s' % (path, k))
            if pre['w'] > 390:
                fails.append('%s overflow 390 (no JS): %d' % (path, pre['w']))
            if slug in ('en', 'ja', 'es'):
                pg.screenshot(path='%s/live3-top-nojs-%s.png' % (OUT, slug))
            ctx.close()

            ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                user_agent=UA, is_mobile=True)
            pg = ctx.new_page()
            pg.goto(BASE + path + '?qa=1', wait_until="domcontentloaded", timeout=60000)
            pg.wait_for_timeout(2500)
            info = pg.evaluate("""() => {
              const kk = [...document.querySelectorAll('a[href*="kkday"]')].map(a => a.innerText);
              const badge = [...document.querySelectorAll('.ktb-jn-closed')].map(e => e.innerText.replace(/\\s+/g,' '));
              const affAll = /No partner or sponsor|提携先・スポンサーと無関係|合作・贊助無關|合作・赞助无关|Ningún socio ni patrocinador/.test(document.body.textContent);
              const tile = document.querySelector('[data-p2-opentile]');
              const tick = [...document.querySelectorAll('.ktb-alerts li')].map(li => (li.textContent||'').replace(/\\s+/g,' ').trim().slice(0,30));
              return {kk, badge, affAll, tile: tile ? tile.innerText : null, tick,
                      w: document.documentElement.scrollWidth,
                      stale: document.body.textContent.includes('the 100 pins')};
            }""")
            closelink = any(('closed' in k) or ('休止' in k) or ('暫停' in k) or ('暂停' in k) or ('cerrado' in k)
                            for k in info['kk'])
            christmas = any(t.startswith(('25 Dec', '12/25', '25 dic')) for t in info['tick'])
            print('%-11s tile=%-14s kkday_closed_in_link=%s badge=%d aff=%s tick25=%s w=%d'
                  % (path, info['tile'], closelink, len(info['badge']), info['affAll'], christmas, info['w']))
            if path != '/about.html':
                if closelink:
                    fails.append('%s closed text inside a KKday link' % path)
                if not info['badge']:
                    fails.append('%s closure badge missing' % path)
                if not info['affAll']:
                    fails.append('%s affiliate line missing' % path)
                if not christmas:
                    fails.append('%s Christmas row missing' % path)
            if info['w'] > 390:
                fails.append('%s overflow 390 (JS): %d' % (path, info['w']))
            if info['stale']:
                fails.append('%s stale 100 pins' % path)

            if slug in ('en', 'en2', 'about'):
                pg.screenshot(path='%s/live3-top-%s.png' % (OUT, slug))
            if slug == 'en':
                pg.add_style_tag(content='*{content-visibility:visible !important}')
                pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                pg.wait_for_timeout(400)
                box = pg.evaluate("""() => {
                  const e = [...document.querySelectorAll('li.ktb-jn-card')].find(x => x.querySelector('.ktb-jn-closed'));
                  if (!e) return null;
                  e.scrollIntoView({block: 'center'});
                  const r = e.getBoundingClientRect();
                  return {x: r.x + window.scrollX, y: r.y + window.scrollY, w: r.width, h: Math.min(r.height, 780)};
                }""")
                if box:
                    pg.wait_for_timeout(300)
                    pg.screenshot(path='%s/live3-tower-en.png' % OUT, full_page=True,
                                  clip={'x': max(0, box['x'] - 4), 'y': max(0, box['y'] - 4),
                                        'width': min(390, box['w'] + 8), 'height': box['h'] + 8})
            ctx.close()
        b.close()
    print()
    if fails:
        print('FAILED %d' % len(fails))
        for f in fails:
            print('  ' + f)
        return 1
    print('live checks passed')
    return 0


if __name__ == '__main__':
    sys.exit(main())
