import os, sys, json
from playwright.sync_api import sync_playwright

OUT = '/workspace/work/01/check-lock-1205'
os.makedirs(OUT, exist_ok=True)
BASE = 'https://koreatravelbible.com'

PAGES = [
    ('nearby-en', '/hub/nearby/'),
    ('nearby-cn', '/hub/nearby/cn/'),
    ('nearby-ja', '/hub/nearby/ja/'),
    ('nearby-tw', '/hub/nearby/tw/'),
    ('speak', '/hub/speak/'),
    ('around', '/hub/around/'),
    ('home', '/'),
    ('en', '/en/'),
    ('ja', '/ja/'),
    ('tw', '/tw/'),
    ('cn', '/cn/'),
    ('es', '/es/'),
    ('free', '/free/'),
]

report = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=3,
                        is_mobile=True, has_touch=True,
                        user_agent='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36')
    for name, path in PAGES:
        pg = ctx.new_page()
        errs = []
        pg.on('console', lambda m: errs.append(('console', m.type, m.text)) if m.type in ('error',) else None)
        pg.on('pageerror', lambda e: errs.append(('pageerror', str(e))))
        r = pg.goto(BASE + path + '?cb=1205a', wait_until='networkidle', timeout=45000)
        pg.wait_for_timeout(600)
        info = {'status': r.status if r else None, 'title': pg.title(), 'errors': errs}
        if path.startswith('/hub/nearby'):
            info['spots'] = pg.evaluate("document.querySelectorAll('li.spot').length")
            info['locked'] = pg.evaluate("document.querySelectorAll('li.spot.locked').length")
            info['free'] = info['spots'] - info['locked']
            info['lockNote'] = pg.evaluate("(document.getElementById('lockNote')||{}).textContent||''")
            info['h1'] = pg.evaluate("(document.querySelector('h1')||{}).innerText||''")
        if path == '/hub/speak/':
            info['cards'] = pg.evaluate("document.querySelectorAll('li.ph').length")
            info['locked'] = pg.evaluate("document.querySelectorAll('li.ph.locked').length")
        if path == '/hub/around/':
            info['lockedRows'] = pg.evaluate("document.querySelectorAll('table.fare tr.locked').length")
        if path in ('/', '/en/', '/ja/', '/tw/', '/cn/', '/es/'):
            info['h1'] = pg.evaluate("(document.querySelector('h1')||{}).innerText||''")
            info['h1lines'] = pg.evaluate("""(()=>{const h=document.querySelector('h1'); if(!h) return 0;
                const cs=getComputedStyle(h); const lh=parseFloat(cs.lineHeight)||parseFloat(cs.fontSize)*1.25;
                return Math.round(h.getBoundingClientRect().height/lh);})()""")
        report[name] = info
        print(name, json.dumps({k: v for k, v in info.items() if k != 'errors'}, ensure_ascii=False)[:300], 'ERR', len(errs), flush=True)
        for e in errs[:5]:
            print('   ', e, flush=True)
        pg.close()
    ctx.close()
    b.close()

json.dump(report, open(OUT + '/report.json', 'w'), ensure_ascii=False, indent=1)
