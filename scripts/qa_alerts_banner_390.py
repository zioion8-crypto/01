#!/usr/bin/env python3
"""390px check for the 13 December alerts pass: the six home banners and the five
/alerts/ pages.

  * the KTB-ALERTS row is present, closed by default, and no taller than 44 px
  * the row carries the Asiana → Korean Air brief in the page's own language
  * the /alerts/ page carries the two 17 December rows
  * no horizontal overflow at 390 px (document scrollWidth = 390, no element
    right edge past it)
  * screenshots the home banner (closed + open) and the alerts status box

Usage: python3 scripts/qa_alerts_banner_390.py [--shots DIR]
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

PORT = 8796
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

HOMES = [('/en/', 'en'), ('/', 'en'), ('/ja/', 'ja'), ('/tw/', 'tw'), ('/cn/', 'cn'), ('/es/', 'es')]
ALERTS = [('/en/alerts/', 'en'), ('/ja/alerts/', 'ja'), ('/tw/alerts/', 'tw'),
          ('/cn/alerts/', 'cn'), ('/es/alerts/', 'es')]

# what the banner must say, in each edition's own words
BRIEF = {
    'en': 'Korean Air', 'ja': '大韓航空', 'tw': '改大韓', 'cn': '变韩航', 'es': 'Korean Air',
}

PROBE_ALERT = r"""() => {
  const a = document.querySelector('#ktb-alerts');
  if (!a) return {found: false};
  const d = a.querySelector('details');
  const s = a.querySelector('summary');
  const r = s.getBoundingClientRect();
  const line = s.textContent.replace(/\s+/g, ' ').trim();
  const over = [];
  const scrollable = el => {
    for (let p = el.parentElement; p; p = p.parentElement) {
      const cs = getComputedStyle(p);
      if (/(auto|scroll)/.test(cs.overflowX)) return true;
    }
    return false;
  };
  document.querySelectorAll('body *').forEach(el => {
    const b = el.getBoundingClientRect();
    if (b.width > 0 && b.right > 390.5 && !scrollable(el)) over.push(el.tagName + '.' + (el.className || ''));
  });
  return {found: true, open: d.hasAttribute('open'), height: Math.round(r.height),
          line: line, right: Math.round(r.right), scrollWidth: document.documentElement.scrollWidth,
          overflow: over.slice(0, 4)};
}"""

PROBE_ROWS = r"""() => {
  const rows = [...document.querySelectorAll('.status .row')].map(r => ({
    k: r.querySelector('dt').textContent.trim(),
    v: r.querySelector('dd').textContent.replace(/\s+/g, ' ').trim()
  }));
  const over = [];
  const scrollable = el => {
    for (let p = el.parentElement; p; p = p.parentElement) {
      const cs = getComputedStyle(p);
      if (/(auto|scroll)/.test(cs.overflowX)) return true;
    }
    return false;
  };
  document.querySelectorAll('body *').forEach(el => {
    const b = el.getBoundingClientRect();
    if (b.width > 0 && b.right > 390.5 && !scrollable(el)) over.push(el.tagName + '.' + (el.className || ''));
  });
  return {rows: rows, scrollWidth: document.documentElement.scrollWidth,
          overflow: over.slice(0, 4), h1: document.querySelector('h1').textContent.trim(),
          stamp: (document.querySelector('.stamp') || {}).textContent || ''};
}"""


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--shots', default='')
    args = ap.parse_args()

    handler = functools.partial(Handler, directory=ROOT)
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(('127.0.0.1', PORT), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()

    from playwright.sync_api import sync_playwright

    bad, rows_out = [], []
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)

        for path, lang in HOMES:
            page.goto('http://127.0.0.1:%d%s' % (PORT, path), wait_until='load')
            page.wait_for_timeout(600)
            d = page.evaluate(PROBE_ALERT)
            if not d.get('found'):
                bad.append('%s: no alert row' % path)
                continue
            if d['open']:
                bad.append('%s: alert row open by default' % path)
            if d['height'] > 44:
                bad.append('%s: row %d px tall' % (path, d['height']))
            if BRIEF[lang] not in d['line']:
                bad.append('%s: brief missing (%s)' % (path, d['line'][:80]))
            if d['overflow']:
                bad.append('%s: overflow %s' % (path, d['overflow']))
            if d['scrollWidth'] > 390:
                bad.append('%s: scrollWidth %d' % (path, d['scrollWidth']))
            rows_out.append({'page': path, 'lang': lang, 'h': d['height'], 'line': d['line'][:90]})
            if args.shots and path in ('/en/', '/ja/', '/cn/'):
                a = page.query_selector('#ktb-alerts')
                a.screenshot(path=os.path.join(args.shots, 'banner-%s-closed.png' % lang))
                page.evaluate("() => document.querySelector('#ktb-alerts details').setAttribute('open','')")
                page.wait_for_timeout(250)
                a.screenshot(path=os.path.join(args.shots, 'banner-%s-open.png' % lang))
                page.evaluate("() => document.querySelector('#ktb-alerts details').removeAttribute('open')")

        for path, lang in ALERTS:
            page.goto('http://127.0.0.1:%d%s' % (PORT, path), wait_until='load')
            page.wait_for_timeout(500)
            d = page.evaluate(PROBE_ROWS)
            keys = ' | '.join(r['k'] for r in d['rows'])
            if '17' not in keys:
                bad.append('%s: no 17 December row (%s)' % (path, keys[:80]))
            if d['overflow']:
                bad.append('%s: overflow %s' % (path, d['overflow']))
            if d['scrollWidth'] > 390:
                bad.append('%s: scrollWidth %d' % (path, d['scrollWidth']))
            rows_out.append({'page': path, 'h1': d['h1'][:70], 'stamp': d['stamp'],
                             'rows': [r['k'] for r in d['rows']]})
            if args.shots and lang in ('en', 'cn'):
                box = page.query_selector('.status')
                if box:
                    box.screenshot(path=os.path.join(args.shots, 'alerts-%s-status.png' % lang))
        br.close()

    httpd.shutdown()
    for r in rows_out:
        print(json.dumps(r, ensure_ascii=False))
    if bad:
        print(json.dumps({'ok': False, 'problems': bad}, ensure_ascii=False, indent=1))
        return 1
    print(json.dumps({'ok': True}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
