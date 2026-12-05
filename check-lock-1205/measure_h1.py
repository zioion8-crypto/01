import os, json
from playwright.sync_api import sync_playwright

BASE = 'https://koreatravelbible.com'
CAND = {
    '/': ['Free Previews<br>Unlock Full Korea Packs', 'Free Previews<br>Unlock Full Packs',
          'Free Previews<br>Unlock Korea Packs', 'Free previews<br>Full Korea packs'],
    '/ja/': ['基本ツール無料<br>全パック解除'],
    '/tw/': ['核心免費預覽<br>解鎖完整韓國攻略'],
    '/cn/': ['核心免费预览<br>解锁完整韩国攻略'],
    '/es/': ['Vistas previas gratis<br>desbloquea los packs', 'Vistas previas gratis<br>packs completos',
             'Gratis: previews<br>packs completos'],
}
out = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=3, is_mobile=True, has_touch=True)
    for path, cands in CAND.items():
        pg = ctx.new_page()
        pg.goto(BASE + path + '?cb=m1', wait_until='networkidle')
        pg.wait_for_timeout(300)
        res = []
        for c in cands:
            info = pg.evaluate("""(html)=>{const h=document.querySelector('h1'); const old=h.innerHTML; h.innerHTML=html;
              const cs=getComputedStyle(h); const lh=parseFloat(cs.lineHeight)||parseFloat(cs.fontSize)*1.2;
              const r=h.getBoundingClientRect();
              const rects=[...h.getClientRects()].map(x=>Math.round(x.width));
              h.innerHTML=old;
              return {fs:cs.fontSize, w:Math.round(r.width), h:Math.round(r.height), lines:Math.round(r.height/lh), rects};}""", c)
            res.append({'html': c, **info})
        out[path] = res
        print(path)
        for r in res:
            print('  ', r['lines'], 'lines', r['fs'], r['w'], r['html'])
        pg.close()
    ctx.close(); b.close()
json.dump(out, open('/workspace/work/01/check-lock-1205/h1measure.json', 'w'), ensure_ascii=False, indent=1)
