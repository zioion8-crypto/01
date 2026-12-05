import os, json
from playwright.sync_api import sync_playwright

OUT = '/workspace/work/01/check-lock-1205'
os.makedirs(OUT, exist_ok=True)
BASE = 'https://koreatravelbible.com'
report = {}

def new_page(ctx):
    pg = ctx.new_page()
    errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: errs.append('PAGEERROR ' + str(e)))
    return pg, errs

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=3,
                        is_mobile=True, has_touch=True,
                        user_agent='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36')

    # ---------- nearby EN ----------
    pg, errs = new_page(ctx)
    pg.goto(BASE + '/hub/nearby/?cb=v1', wait_until='networkidle')
    pg.wait_for_timeout(500)
    info = {'errors': list(errs)}
    info['title'] = pg.title()
    # open all pages of the list, then count
    for _ in range(9):
        more = pg.query_selector('#btnMore')
        if more and more.is_visible():
            more.click()
            pg.wait_for_timeout(120)
        else:
            break
    info['spots'] = pg.evaluate("document.querySelectorAll('li.spot').length")
    info['locked'] = pg.evaluate("document.querySelectorAll('li.spot.locked').length")
    info['free'] = info['spots'] - info['locked']
    info['lockedHasLinks'] = pg.evaluate("[...document.querySelectorAll('li.spot.locked')].filter(l=>l.querySelector('a')).length")
    info['lockedHasKr'] = pg.evaluate("[...document.querySelectorAll('li.spot.locked')].filter(l=>l.querySelector('.kr')).length")
    info['lockNote'] = pg.evaluate("document.getElementById('lockNote').textContent")
    info['freeFirstCard'] = pg.evaluate("(document.querySelector('li.spot:not(.locked) h3')||{}).textContent")
    report['nearby-en'] = info
    pg.screenshot(path=OUT + '/01-nearby-en-top-390x844.png')
    # lock card + panel: click the first locked card's button
    btn = pg.query_selector('li.spot.locked .lkbtn')
    if btn:
        btn.scroll_into_view_if_needed(); pg.wait_for_timeout(200)
        btn.click(); pg.wait_for_timeout(400)
        report['nearby-en']['panel'] = pg.evaluate("(document.querySelector('li.spot.locked .lk')||{}).innerText||''")
        report['nearby-en']['panelCards'] = pg.evaluate("document.querySelectorAll('li.spot.locked .lk-card').length")
        pg.screenshot(path=OUT + '/02-nearby-en-lock-open-390x844.png')
        btn.scroll_into_view_if_needed()
        pg.wait_for_timeout(200)
        pg.screenshot(path=OUT + '/03-nearby-en-lockcard-390x844.png')
    report['nearby-en']['errors'] = errs
    pg.close()

    # ---------- nearby Busan (drop-down city) to check map-pack-only CTA ----------
    pg, errs = new_page(ctx)
    pg.goto(BASE + '/hub/nearby/?cb=v2', wait_until='networkidle')
    pg.wait_for_timeout(400)
    pg.select_option('#selCity', 'Busan')
    pg.wait_for_timeout(400)
    btn = pg.query_selector('li.spot.locked .lkbtn')
    if btn:
        btn.scroll_into_view_if_needed(); pg.wait_for_timeout(150); btn.click(); pg.wait_for_timeout(300)
    report['nearby-busan'] = {
        'spots': pg.evaluate("document.querySelectorAll('li.spot').length"),
        'locked': pg.evaluate("document.querySelectorAll('li.spot.locked').length"),
        'panelCards': pg.evaluate("document.querySelectorAll('li.spot.locked .lk-card').length"),
        'panel': pg.evaluate("(document.querySelector('li.spot.locked .lk')||{}).innerText||''"),
        'errors': errs,
    }
    if btn:
        btn.scroll_into_view_if_needed(); pg.wait_for_timeout(150)
        pg.screenshot(path=OUT + '/04-nearby-busan-lock-open-390x844.png')
    pg.close()

    # ---------- nearby CN ----------
    pg, errs = new_page(ctx)
    pg.goto(BASE + '/hub/nearby/cn/?cb=v3', wait_until='networkidle')
    pg.wait_for_timeout(500)
    pg.screenshot(path=OUT + '/05-nearby-cn-top-390x844.png')
    btn = pg.query_selector('li.spot.locked .lkbtn')
    if btn:
        btn.scroll_into_view_if_needed(); pg.wait_for_timeout(200); btn.click(); pg.wait_for_timeout(300)
        pg.screenshot(path=OUT + '/06-nearby-cn-lock-open-390x844.png')
    report['nearby-cn'] = {'errors': errs, 'locked': pg.evaluate("document.querySelectorAll('li.spot.locked').length"),
                           'panel': pg.evaluate("(document.querySelector('li.spot.locked .lk')||{}).innerText||''")}
    pg.close()

    # ---------- speak ----------
    pg, errs = new_page(ctx)
    pg.goto(BASE + '/hub/speak/?cb=v4', wait_until='networkidle')
    pg.wait_for_timeout(400)
    # scroll to a locked card
    lk = pg.query_selector('li.ph.locked')
    if lk:
        lk.scroll_into_view_if_needed(); pg.wait_for_timeout(250)
    pg.screenshot(path=OUT + '/07-speak-locked-cards-390x844.png')
    b2 = pg.query_selector('li.ph.locked button[data-lk]')
    if b2:
        b2.click(); pg.wait_for_timeout(350)
        pg.screenshot(path=OUT + '/08-speak-lock-open-390x844.png')
    report['speak'] = {'cards': pg.evaluate("document.querySelectorAll('li.ph').length"),
                       'locked': pg.evaluate("document.querySelectorAll('li.ph.locked').length"),
                       'free': pg.evaluate("document.querySelectorAll('li.ph:not(.locked)').length"),
                       'panel': pg.evaluate("(document.querySelector('li.ph.locked .lk')||{}).innerText||''"),
                       'errors': errs}
    pg.close()

    # ---------- around ----------
    pg, errs = new_page(ctx)
    pg.goto(BASE + '/hub/around/?cb=v5', wait_until='networkidle')
    pg.wait_for_timeout(400)
    row = pg.query_selector('table.fare tr.locked')
    if row:
        row.scroll_into_view_if_needed(); pg.wait_for_timeout(250)
    pg.screenshot(path=OUT + '/09-around-fares-locked-390x844.png')
    if row:
        row.click(); pg.wait_for_timeout(400)
        pg.screenshot(path=OUT + '/10-around-lock-open-390x844.png')
    report['around'] = {'lockedRows': pg.evaluate("document.querySelectorAll('table.fare tr.locked').length"),
                        'freeRows': pg.evaluate("document.querySelectorAll('table.fare tr:not(.locked)').length"),
                        'panelCards': pg.evaluate("document.querySelectorAll('#lockHost .lk-card').length"),
                        'errors': errs}
    pg.close()

    # ---------- heroes ----------
    for name, path in [('home', '/'), ('en', '/en/'), ('ja', '/ja/'), ('tw', '/tw/'), ('cn', '/cn/'), ('es', '/es/'), ('free', '/free/')]:
        pg, errs = new_page(ctx)
        pg.goto(BASE + path + '?cb=v6', wait_until='networkidle')
        pg.wait_for_timeout(400)
        h = pg.evaluate("""(()=>{const h=document.querySelector('h1'); if(!h) return null;
            const cs=getComputedStyle(h); const lh=parseFloat(cs.lineHeight)||parseFloat(cs.fontSize)*1.2;
            const r=h.getBoundingClientRect();
            return {text:h.innerText, lines:Math.round(r.height/lh), h:Math.round(r.height), fs:cs.fontSize};})()""")
        report[name] = {'h1': h, 'title': pg.title(), 'errors': errs}
        pg.screenshot(path=OUT + '/11-%s-hero-390x844.png' % name)
        pg.close()

    ctx.close(); b.close()

json.dump(report, open(OUT + '/verify.json', 'w'), ensure_ascii=False, indent=1)
for k, v in report.items():
    if k.startswith('nearby') or k in ('speak', 'around'):
        print(k, {x: v[x] for x in v if x in ('spots', 'locked', 'free', 'freeRows', 'lockedRows', 'cards', 'lockedHasLinks', 'lockedHasKr', 'panelCards')}, 'ERR', v.get('errors'))
print('---- panels ----')
for k in ('nearby-en', 'nearby-busan', 'nearby-cn', 'speak'):
    if k in report:
        print(k, repr(report[k].get('panel', ''))[:400])
print('---- heroes ----')
for k in ('home', 'en', 'ja', 'tw', 'cn', 'es', 'free'):
    print(k, report[k]['h1'], '|', report[k]['title'][:70], '| ERR', report[k]['errors'])
