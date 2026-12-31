#!/usr/bin/env python3
"""Build the P2 first screen ("travel's Pinterest · Xiaohongshu") into the homes.

회장님 2026-12-14 #111566 · #111583 · 시안 B (지뮤·지큐 선택, 해피 보완 4건).

Writes into / · /ja/ · /tw/ · /cn/ · /es/ (and /en/ when it already carries the
markers), between the two comments KTB-P2:HOME-START / KTB-P2:HOME-END:

  <header class="kh-top">   date line · "N places open right now" · the 혼밥 OK
                            switch · the three free-work tiles · the search ·
                            one chip rail (saved · persona · categories)
  <div id="ktb-install-slot"> 2026-12-17 P3-INSTALL-PILL-POS — the add-to-home-screen pill
                            mounts here, right under the kh-top header (ktb-install.js),
                            inside the first screen on 390x844 instead of ~3,800px
                            down at the old .fs-lead anchor
  <section class="ktb-feed">  the 4:5 photo cards: one status badge on the photo,
                            the heart top-right, tags and the check line under it
  the saved → tonight's route bar and its sheet

Everything the pages already had stays outside the markers: the KTB-ALERTS
ticker, the persona rows, the verify block, the free/109 section, the pass
mounts, the tab bar, every JSON-LD block and the sponsored links.

Run from the repo root:  python3 scripts/build_home_p2.py
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VER = '20261227b'

START = '<!-- KTB-P2:HOME-START · 시안 B · 지금 문 연 곳 + 혼밥 OK + 3대 작업 -->'
END = '<!-- KTB-P2:HOME-END -->'
FSTART = '<!-- KTB-P2:FEED-START · 4:5 사진 카드 + 저장→동선 -->'
FEND = '<!-- KTB-P2:FEED-END -->'

# the twelve cards, in the order the homes show them today.
# 2026-12-14 해피 23:30 QA (P2-HOME-DUP): the pre-P2 feed carried Euljiro Golden
# Pork Belly Alley twice. The board is keyed by the place number, so the list is
# de-duplicated here and the first occurrence wins — no locale can render the
# same place on two cards again.
CARD_NOS = list(dict.fromkeys([4, 9, 10, 15, 16, 70, 74, 25, 33, 1, 62, 7]))
assert len(CARD_NOS) == 12, CARD_NOS

# 2026-12-27: a card whose place already has its own /spot/{slug}/ page links
# straight to that page instead of the /hub/nearby/#spot-N anchor. The slug is
# the one build_spot_pilot.py writes (the English name without parentheses, ASCII
# slug) and the file must exist in the checkout — a place without a page keeps
# the anchor. load() fills this map before build_card() runs.
SPOT_PAGE: dict[int, str] = {}

# 2026-12-28: the p2 date chip is derived from spot-status.json meta.updated at
# build time (the hand-typed 'SEOUL · 14 DEC' default froze the static chip).
_MON_EN = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC']
_MON_ES = ['ENE', 'FEB', 'MAR', 'ABR', 'MAY', 'JUN', 'JUL', 'AGO', 'SEP', 'OCT', 'NOV', 'DIC']


def date_chip(lang: str) -> str:
    """The static p2 date chip from hub/data/spot-status.json meta.updated."""
    try:
        iso = json.loads((ROOT / 'hub/data/spot-status.json').read_text(encoding='utf-8'))['meta']['updated']
        _y, m, d = (int(x) for x in iso.split('-'))
    except Exception:
        return ''
    if lang == 'en':
        return f'SEOUL · {d} {_MON_EN[m - 1]}'
    if lang == 'es':
        return f'SEÚL · {d} {_MON_ES[m - 1]}'
    if lang == 'ja':
        return f'ソウル · {m}月{d}日'
    if lang == 'tw':
        return f'首爾 · {m}月{d}日'
    if lang == 'cn':
        return f'首尔 · {m}月{d}日'
    return ''


def spot_slug(name: str) -> str:
    name = re.sub(r"\(.*?\)", "", name)
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")

HEART = ('<svg class="ic-heart" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
         '<path d="M12 20.3c-.3 0-.58-.1-.8-.3C7.2 16.7 3.4 13.5 3.4 9.7c0-2.6 2-4.6 4.5-4.6 '
         '1.4 0 2.8.7 3.7 1.9 1.1-1.2 2.4-1.9 3.8-1.9 2.5 0 4.5 2 4.5 4.6 0 3.8-3.8 7-7.8 '
         '10.3-.22.2-.5.3-.8.3z"/></svg>')
ARROW = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
         '<path d="M9 6l6 6-6 6"/></svg>')

L = {
    'en': dict(
        file='index.html', lang='en', home='/', nearby='/hub/nearby/', speak='/hub/speak/?lang=en',
        pcgt='Visiting a spot? Make a travel photo postcard',
        transit='/tools/seoul-transit-map/?lang=en', alerts='/en/alerts/',
        order='/tools/order-card/?lang=en', order_s='Order card',
        date='SEOUL · 14 DEC', h1tpl='{n} places open right now', h1static='Places open right now',
        h1k='Seoul · Busan · Jeju · 109 checked places, all free',
        basis=('Open now = the hours each place publishes &mdash; re-read every morning for 105 places; '
               'the 4 street anchors were last checked 13 Dec 2026. Times are Seoul time<span data-p2-clockwrap hidden>, read at '
               '<b data-p2-clock style="font-weight:700;color:#5a5346">—</b></span>.'),
        solo_b='Solo OK', solo_s='Counter seats · one person can order',
        tile1='Open now', tile2='How to go', tile3='What to say', tile2s='Transit map', tile3s='39 phrases',
        ph='Where to today?', search='Search',
        rail_saved='Saved', rail_saved_a='Saved places', rail=['First time here|#p-first', 'Travelling solo|#p-solo', 'Been before|#p-return',
                                  'Rainy day|/hub/nearby/?flag=rain', 'Open late|/hub/nearby/?flag=night',
                                  'Eat &amp; Drink|/hub/nearby/?cat=food', 'Cafes|/hub/nearby/?cat=cafe',
                                  'Markets|/hub/nearby/?cat=market', 'K-Pop|/hub/nearby/?cat=kpop',
                                  'Arrival|/en/arrival/', 'Checklist|/checklist/', "Today's changes|/en/alerts/"],
        feed_h="Today's checked picks", feed_p='109 places · all open free',
        viewall='See all 109', checked='Checked 14 Dec', save='Save: ',
        open_in='Open {} in the nearby list', credit_rep='Representative photo', credit_ill='Illustration',
        open_spot="Open {} — hours, price and today's status",
        solo_note='Showing the places one person can order at.',
        openn='{n} of 109', openn_static='109 checked',
        route_saved='{n} saved', route_sub='Free · no sign-up', route_btn="Make tonight's route",
        sheet_h="Tonight's route", sheet_copy='Copy share link', sheet_nearby='Open in the map list',
        sheet_live='Live companion link — today\'s changes',
        nav_note=('Opens a Naver Map search result — start walking directions with the Directions '
                  'button inside the Naver Map app.'),
    ),
    'ja': dict(
        file='ja/index.html', lang='ja', home='/ja/', nearby='/hub/nearby/ja/', speak='/hub/speak/?lang=ja',
        pcgt='スポット訪問後に旅のポストカードを作ろう',
        transit='/tools/seoul-transit-map/?lang=ja', alerts='/ja/alerts/',
        order='/tools/order-card/?lang=ja', order_s='注文シート',
        date='ソウル · 12月14日', h1tpl='{n}か所 いま営業中', h1static='いま営業中',
        h1k='ソウル・釜山・済州 109か所（確認済み）・すべて無料',
        basis=('「いま営業中」＝各店が公開している営業時間をソウル時間で判定したものです &mdash; '
               '105か所は毎朝読み直し、路上アンカー4か所は2026年12月13日が直近の確認です。'),
        solo_b='お一人様OK', solo_s='カウンター席・1人で注文できます',
        tile1='いま営業中', tile2='行き方', tile3='話し方', tile2s='路線図', tile3s='39フレーズ',
        ph='今日はどこへ行きますか？', search='検索',
        rail_saved='保存', rail_saved_a='保存した場所', rail=['初めて|#p-first', '一人旅|#p-solo', '2回目|#p-return',
                                 '雨の日|/hub/nearby/ja/?flag=rain', '夜も営業|/hub/nearby/ja/?flag=night',
                                 '食事|/hub/nearby/ja/?cat=food', 'カフェ|/hub/nearby/ja/?cat=cafe',
                                 '市場|/hub/nearby/ja/?cat=market', 'K-POP|/hub/nearby/ja/?cat=kpop',
                                 '到着|/ja/arrival/', '出発準備|/ja/checklist/', '今日の変更|/ja/alerts/'],
        feed_h='今日の確認済みピック', feed_p='109か所 · すべて無料',
        viewall='109か所すべて', checked='12月14日 確認', save='保存: ',
        open_in='「{}」を近くの場所リストで開く', credit_rep='代表写真', credit_ill='イラスト',
        open_spot='「{}」を開く — 営業時間・料金・今日の状況',
        solo_note='1人でも注文できる場所だけを表示しています。',
        openn='109か所中 {n}か所', openn_static='109か所 確認済み',
        route_saved='{n}件保存', route_sub='無料・登録なし', route_btn='今夜のルートを作る',
        sheet_h='今夜のルート', sheet_copy='共有リンクをコピー', sheet_nearby='地図リストで開く',
        nav_note=('Naverマップの検索結果が開きます。実際の経路案内はNaverマップアプリの'
                  '「ルート」から開始してください。'),
    ),
    'tw': dict(
        file='tw/index.html', lang='zh-Hant', home='/tw/', nearby='/hub/nearby/tw/', speak='/hub/speak/?lang=tw',
        pcgt='走訪景點後，做一張旅行照片明信片',
        transit='/tools/seoul-transit-map/?lang=tw', alerts='/tw/alerts/',
        order='/tools/order-card/?lang=tw', order_s='點餐卡',
        date='首爾 · 12月14日', h1tpl='現在營業 {n} 處', h1static='現在營業中',
        h1k='首爾・釜山・濟州 109 處（已查核）・全部免費',
        basis=('「現在營業中」＝各店公開的營業時間，以首爾時間判斷 &mdash; '
               '109 處中 105 處每天早上重讀，其餘 4 處街邊點位最後查核為 2026年12月13日。'),
        solo_b='一人也可', solo_s='吧台座位・一個人也能點',
        tile1='現在營業', tile2='怎麼去', tile3='怎麼說', tile2s='路線圖', tile3s='39 句',
        ph='今天想去哪裡？', search='搜尋',
        rail_saved='收藏', rail_saved_a='已收藏的地點', rail=['第一次來|#p-first', '獨自旅行|#p-solo', '再次到訪|#p-return',
                                 '雨天|/hub/nearby/tw/?flag=rain', '營業到深夜|/hub/nearby/tw/?flag=night',
                                 '餐飲|/hub/nearby/tw/?cat=food', '咖啡|/hub/nearby/tw/?cat=cafe',
                                 '市場|/hub/nearby/tw/?cat=market', 'K-POP|/hub/nearby/tw/?cat=kpop',
                                 '抵達|/tw/arrival/', '清單|/tw/checklist/', '今日變更|/tw/alerts/'],
        feed_h='今日核對精選', feed_p='109 處 · 全部免費',
        viewall='109 處全部', checked='12月14日 已確認', save='儲存: ',
        open_in='在地點列表中開啟 {}', credit_rep='示意照片', credit_ill='插畫',
        open_spot='開啟「{}」— 營業時間、票價與今日狀態',
        solo_note='只顯示一個人也能點的地方。',
        openn='109 處中 {n} 處', openn_static='109 處已核對',
        route_saved='已存 {n} 處', route_sub='免費・不用註冊', route_btn='排今晚的路線',
        sheet_h='今晚路線', sheet_copy='複製分享連結', sheet_nearby='在地點列表開啟',
        nav_note='開啟 Naver 地圖的搜尋結果；實際導航請在 Naver 地圖 App 按「路線」開始。',
    ),
    'cn': dict(
        file='cn/index.html', lang='zh-Hans', home='/cn/', nearby='/hub/nearby/cn/', speak='/hub/speak/?lang=cn',
        pcgt='走访景点后，做一张旅行照片明信片',
        transit='/tools/seoul-transit-map/?lang=cn', alerts='/cn/alerts/',
        order='/tools/order-card/?lang=cn', order_s='点餐卡',
        date='首尔 · 12月14日', h1tpl='现在营业 {n} 处', h1static='现在营业中',
        h1k='首尔・釜山・济州 109 处（已核验）・全部免费',
        basis=('「现在营业中」＝各店公开的营业时间，按首尔时间判断 &mdash; '
               '109 处中 105 处每天早上重读，其余 4 处街边点位最后核对于 2026年12月13日。'),
        solo_b='一人也能吃', solo_s='吧台座位・一个人也能点',
        tile1='现在营业', tile2='怎么去', tile3='怎么说', tile2s='线路图', tile3s='39 句',
        ph='今天想去哪里？', search='搜索',
        rail_saved='收藏', rail_saved_a='已收藏的地点', rail=['第一次来|#p-first', '独自旅行|#p-solo', '再次到访|#p-return',
                                 '雨天|/hub/nearby/cn/?flag=rain', '营业到深夜|/hub/nearby/cn/?flag=night',
                                 '餐饮|/hub/nearby/cn/?cat=food', '咖啡|/hub/nearby/cn/?cat=cafe',
                                 '市场|/hub/nearby/cn/?cat=market', 'K-POP|/hub/nearby/cn/?cat=kpop',
                                 '抵达|/cn/arrival/', '清单|/cn/checklist/', '今日变更|/cn/alerts/'],
        feed_h='今日核对精选', feed_p='109 处 · 全部免费',
        viewall='109 处全部', checked='12月14日 已确认', save='收藏: ',
        open_in='在地点列表中打开 {}', credit_rep='示意照片', credit_ill='插画',
        open_spot='打开「{}」— 营业时间、票价与今日状态',
        solo_note='只显示一个人也能点的地方。',
        openn='免费 · 免注册', openn_static='免费 · 免注册',
        route_saved='已存 {n} 处', route_sub='免费・不用注册', route_btn='排今晚的路线',
        sheet_h='今晚路线', sheet_copy='复制分享链接', sheet_nearby='在地点列表打开',
        nav_note='打开 Naver 地图的搜索结果；实际导航请在 Naver 地图 App 点「路线」开始。',
    ),
    'es': dict(
        file='es/index.html', lang='es', home='/es/', nearby='/hub/nearby/es/', speak='/hub/speak/?lang=es',
        pcgt='¿Visitas un lugar? Crea tu postal de viaje',
        transit='/tools/seoul-transit-map/?lang=es', alerts='/es/alerts/',
        order='/tools/order-card/?lang=es', order_s='Tarjeta de pedido',
        date='SEÚL · 14 DIC', h1tpl='{n} lugares abiertos ahora', h1static='Abiertos ahora',
        h1k='Seúl · Busan · Jeju · 109 lugares comprobados, gratis',
        basis=('«Abiertos ahora» = el horario que publica cada lugar, en hora de Seúl &mdash; '
               '105 lugares se releen cada mañana y los otros 4 puntos de calle se comprobaron por última vez el 13 dic 2026.'),
        solo_b='Para uno', solo_s='Barra · puedes pedir solo',
        tile1='Abierto ahora', tile2='Cómo llegar', tile3='Qué decir', tile2s='Mapa', tile3s='39 frases',
        ph='¿Adónde vamos hoy?', search='Buscar',
        rail_saved='Guardados', rail_saved_a='Lugares guardados', rail=['Primera vez|#p-first', 'Solo|#p-solo', 'Ya estuve|#p-return',
                                      'Lluvia|/hub/nearby/es/?flag=rain', 'Hasta tarde|/hub/nearby/es/?flag=night',
                                      'Comer|/hub/nearby/es/?cat=food', 'Cafés|/hub/nearby/es/?cat=cafe',
                                      'Mercados|/hub/nearby/es/?cat=market', 'K-Pop|/hub/nearby/es/?cat=kpop',
                                      'Llegada|/es/arrival/', 'Lista|/es/checklist/', 'Cambios de hoy|/es/alerts/'],
        feed_h='Selección verificada de hoy', feed_p='109 lugares · todo gratis',
        viewall='Ver los 109', checked='Revisado el 14 dic', save='Guardar: ',
        open_in='Abrir {} en la lista de lugares cercanos', credit_rep='Foto representativa', credit_ill='Ilustración',
        open_spot='Abrir {}: horario, precio y estado de hoy',
        solo_note='Solo los lugares donde una persona puede pedir.',
        openn='{n} de 109', openn_static='109 comprobados',
        route_saved='{n} guardados', route_sub='Gratis · sin registro', route_btn='Armar la ruta de esta noche',
        sheet_h='Ruta de esta noche', sheet_copy='Copiar enlace', sheet_nearby='Abrir en la lista del mapa',
        nav_note=('Abre un resultado de búsqueda de Naver Map; para caminar, inicia la ruta con el botón '
                  '«Ruta» dentro de la app Naver Map.'),
    ),
}


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def image_for(spot: dict):
    """The 4:5 original when the repo has one, else the 16:10 the card used.

    The cache-busting query of the master file comes along: some of these photos
    were replaced today and an unversioned URL would bring the edge's old copy.
    """
    from PIL import Image
    raw = spot.get('photoUrl') or ''
    url, _, query = raw.partition('?')
    tail = ('?' + query) if query else ''
    cands = [url.replace('-16x10', ''), url]
    for c in cands:
        p = ROOT / c.lstrip('/')
        if p.exists():
            try:
                im = Image.open(p)
                if im.size[1] >= im.size[0]:
                    return c + tail
            except Exception:
                pass
    return (url or cands[-1]) + tail


def price_of(rich: dict, lang: str) -> str:
    pr = (rich.get('priceRange') or {})
    v = pr.get(lang) or pr.get('en') or ''
    v = v.split('(')[0].strip()
    return v[:42]


def build_header(d: dict, spots: dict, rich: dict) -> str:
    rail = ['<button type="button" class="p2-chip-save" id="ktbSavedChip" aria-pressed="false" '
            'data-empty="Tap the heart on a place you like — it lands here." '
            "data-none=\"None of your saved places are in today's free row — they are all on the map.\">"
            '❤ <span class="kb-n" data-p2-savedn>0</span> ' + d['rail_saved'] + '</button>']
    for item in d['rail']:
        label, href = item.split('|')
        rail.append(f'<a href="{href}">{label}</a>')
    tiles = (
        f'<a href="#ktb-feed" data-p2-open-tile><span class="p2-ti" aria-hidden="true">🕒</span>'
        f'<b>{d["tile1"]}</b><span data-p2-opentile>{d.get("openn_static") or d["openn"].replace("{n}", "–")}</span></a>'
        f'<a href="{d["transit"]}"><span class="p2-ti" aria-hidden="true">🚇</span>'
        f'<b>{d["tile2"]}</b><span>{d["tile2s"]}</span></a>'
        f'<a href="{d["speak"]}"><span class="p2-ti" aria-hidden="true">💬</span>'
        f'<b>{d["tile3"]}</b><span>{d["tile3s"]}</span></a>'
    )
    return f'''<header class="kh-top">
  <div class="kh-head">
    <a class="kh-brand" href="{d['home']}" aria-label="Korea Travel Bible — home"><img class="kh-logo" src="/assets/seori-logo.png" alt="Seori — Korea Travel Bible" width="30" height="30" decoding="async"><span class="kh-name">Korea Travel Bible</span></a>
    <div class="langbar kh-lang" data-langbar data-langbar-mode="links" role="group" aria-label="Language">{langbar(d['lang'])}</div>
  </div>
  <div class="p2-datebar">
    <span class="p2-date" data-p2-date>{d['date']}</span>
    <a class="p2-hbtn" href="#p2-routebar" id="p2-savedbtn" aria-label="{esc(d['rail_saved_a'])}"><span aria-hidden="true">{HEART}</span><b data-p2-savedn>0</b></a>
  </div>
  <h1 class="p2-h1"><span data-p2-h1 data-p2-h1tpl="{esc(d['h1tpl'])}">{esc(d['h1static'])}</span><span class="p2-h1k">{esc(d['h1k'])}</span></h1>
  <div class="p2-solo">
    <span class="p2-solo-emo" aria-hidden="true">💖</span>
    <span class="p2-solo-t"><b>{d['solo_b']}</b><span>{d['solo_s']}</span></span>
    <button type="button" class="p2-sw" role="switch" aria-checked="false" aria-label="{esc(d['solo_b'])}" data-p2-solo></button>
  </div>
  <nav class="p2-tiles" aria-label="{esc(d['tile1'])} · {esc(d['tile2'])} · {esc(d['tile3'])}">{tiles}</nav>
  <p class="p2-basis" style="margin:7px 0 0;font-size:11.6px;line-height:1.45;color:#7a6f60">{d['basis']}</p>
  <form class="kh-search" action="{d['nearby']}" method="get" role="search">
    <span class="kh-s-ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="11" cy="11" r="6.2"/><path d="m15.6 15.6 4 4"/></svg></span>
    <input type="search" name="q" id="ktbQ" placeholder="{esc(d['ph'])}" aria-label="{esc(d['ph'])}" autocomplete="off">
    <button type="submit" aria-label="{esc(d['search'])}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="11" cy="11" r="6.2"/><path d="m15.6 15.6 4 4"/></svg></button>
  </form>
  <a class="ktb-pcg" href="{d['nearby']}?postcard=1" data-pc-guide="1"><span class="ktb-pcg-ic" aria-hidden="true">📸</span><span class="ktb-pcg-t">{esc(d['pcgt'])}</span><span class="ktb-pcg-go" aria-hidden="true">→</span></a>
  <nav class="p2-rail" aria-label="{esc(d['rail_saved'])} · {' · '.join(esc(x.split('|')[0]) for x in d['rail'][:3])}">{''.join(rail)}</nav>
</header>
<div id="ktb-install-slot"></div>'''


def langbar(cur: str) -> str:
    items = []
    for code, href, label in [('en', '/', 'EN'), ('ja', '/ja/', '日本語'), ('zh-Hant', '/tw/', '繁體'),
                              ('zh-Hans', '/cn/', '简体'), ('es', '/es/', 'Español')]:
        mark = ' aria-current="page"' if code == cur else ''
        items.append(f'<a href="{href}" hreflang="{code}" lang="{code}"{mark}>{label}</a>')
    return ''.join(items)


CHECK = {'en': 'Checked {d} {m}', 'es': 'Revisado el {d} {m}', 'zh-Hant': '{mo}月{d}日 已確認',
         'zh-Hans': '{mo}月{d}日 已确认', 'ja': '{mo}月{d}日 確認'}
MON = {'en': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
       'es': ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic']}


def checked_line(d: dict, iso: str) -> str:
    y, m, dd = (iso or '2026-12-14').split('-')
    lang = d['lang']
    if lang in ('en', 'es'):
        return CHECK[lang].format(d=int(dd), m=MON[lang][int(m) - 1])
    return CHECK[lang].format(mo=int(m), d=int(dd))


def build_card(d: dict, no: int, spots: dict, rich: dict, op: dict) -> str:
    s = spots[no]
    lang = d['lang']
    key = {'zh-Hant': 'zh', 'zh-Hans': 'cn'}.get(lang, lang)
    name = s.get(key) or s.get('en')
    alt = ((s.get('photoSpot') or {}).get(key) or (s.get('photoSpot') or {}).get('en') or name)
    area_en = s.get('grp') or s.get('area') or ''
    area = {'ja': 'groupsJa', 'zh-Hant': 'groupsZh', 'zh-Hans': 'groupsCn'}.get(lang)
    if area:
        area = (GEO.get(area) or {}).get(area_en) or area_en
    else:
        area = area_en
    price = price_of(rich.get(no, {}), key if key != 'zh' else 'tw')
    meta = f'{area} · {price}' if price else area
    img = image_for(s)
    tags = []
    if op.get('solo'):
        tags.append(f'<span class="p2-tag p2-tag--solo">🍽 {TAG[lang]["solo"]}</span>')
    tags.append(f'<span class="p2-tag p2-tag--photo">📸 {TAG[lang]["photo"]}</span>')
    if op.get('night'):
        tags.append(f'<span class="p2-tag p2-tag--night">🌙 {TAG[lang]["night"]}</span>')
    elif op.get('rain'):
        tags.append(f'<span class="p2-tag p2-tag--rain">☔ {TAG[lang]["rain"]}</span>')
    tags = tags[:2]
    # 2026-12-27: a dated closure notice on the spot (spots.json notice, e.g. the
    # N Seoul Tower observatory Jan–Mar 2027) rides on the card as its own badge,
    # so the closure the detail page states is visible on the home card too.
    nt = s.get('notice') or {}
    if nt.get('kind') == 'closure' and (nt.get('to') or '') >= '2026-12-27':
        tags.append(f'<span class="p2-tag p2-tag--closed">🚫 {TAG[lang]["closed"]}</span>')
    credit = ''
    note = (s.get('photoNote') or '').lower()
    if 'representative' in note:
        credit = f'<span class="ktb-fcard-credit">{d["credit_rep"]}</span>'
    elif s.get('photoKind') == 'illustration' or 'illustr' in note:
        credit = f'<span class="ktb-fcard-credit">{d["credit_ill"]}</span>'
    aria_save = esc(d['save'] + name)
    if no in SPOT_PAGE:
        card_href = SPOT_PAGE[no]
        aria_open = esc(d['open_spot'].format(name))
    else:
        card_href = f'{d["nearby"]}#spot-{no}'
        aria_open = esc(d['open_in'].format(name))
    return (f'<article class="ktb-fcard" data-no="{no}" data-solo="{1 if op.get("solo") else 0}">'
            f'<a class="ktb-fcard-link" href="{card_href}" aria-label="{aria_open}"></a>'
            f'<div class="ktb-fcard-media" data-photo-slot="spot-{no}">'
            f'<img class="ktb-fcard-photo" src="{esc(img)}" alt="{esc(alt)}" width="720" height="900" loading="lazy" decoding="async">'
            f'<span class="p2-st" aria-hidden="true"></span>{credit}'
            f'<button type="button" class="ktb-fsave" data-no="{no}" aria-pressed="false" aria-label="{aria_save}">'
            f'<span class="ktb-fsave-g" aria-hidden="true">{HEART}</span></button></div>'
            f'<div class="ktb-fcard-body"><h3 class="ktb-fcard-name">{esc(name)}</h3>'
            f'<p class="ktb-fcard-meta">{esc(meta)}</p>'
            f'<p class="p2-tagrow">{"".join(tags)}</p>'
            f'<p class="ktb-fcard-status">✨ {esc(checked_line(d, s.get("verified")))}</p></div></article>')


def build_feed(d: dict, spots: dict, rich: dict, ops: dict) -> str:
    cards = ''.join(build_card(d, no, spots, rich, ops[no]) for no in CARD_NOS)
    return f'''<section class="ktb-feed" data-cols="2" aria-label="{esc(d['feed_h'])}">
  <div class="ktb-feed-head">
    <div><h2>{d['feed_h']}</h2><p>{d['feed_p']}<span data-p2-solonote hidden> · {d['solo_note']}</span></p></div>
    <div class="ktb-feed-acts"><a class="kh-viewall" href="{d['nearby']}">{d['viewall']} ›</a>
      <div class="ktb-feed-toggle" role="group" aria-label="Card layout"><button type="button" data-cols="2" aria-pressed="true" aria-label="2">▦</button><button type="button" data-cols="1" aria-pressed="false" aria-label="1">☰</button></div>
    </div>
  </div>
  <div class="ktb-feed-grid">{cards}</div>
</section>'''


def build_route(d: dict) -> str:
    # Live companion link (2026-12-31, EN only): the sheet's saved list as /route/?s=…
    live = ('<a href="/route/" data-p2-live>' + d['sheet_live'] + '</a>') if d.get('sheet_live') else ''
    return f'''<div class="p2-route" id="p2-routebar" hidden>
  <span class="p2-route-c"><b>{d['route_saved'].replace('{n}', '<span data-p2-savedn>0</span>')}</b><span>{d['route_sub']}</span></span>
  <button type="button" class="p2-route-btn" data-p2-route>{d['route_btn']} <span aria-hidden="true">{ARROW}</span></button>
</div>
<div class="p2-sheet" id="p2-sheet" hidden role="dialog" aria-modal="true" aria-labelledby="p2-sheet-h">
  <div class="p2-sheet-in">
    <div class="p2-sheet-hd"><h2 id="p2-sheet-h">{d['sheet_h']}</h2><button type="button" class="p2-sheet-x" data-p2-close aria-label="Close">✕</button></div>
    <ol class="p2-stops" data-p2-stops></ol>
    <p class="p2-nav-note">{esc(d['nav_note'])}</p>
    <div class="p2-sheet-acts"><a class="p2-primary" href="{d['speak']}">{d['tile3']}</a><a href="{d['order']}">{d['order_s']}</a><button type="button" data-p2-share>{d['sheet_copy']}</button>{live}<a href="{d['nearby']}?saved=1" data-p2-nearby>{d['sheet_nearby']}</a></div>
  </div>
</div>'''


L_EN_EDITION = dict(
    file='en/index.html', lang='en', home='/en/', nearby='/hub/nearby/', speak='/hub/speak/?lang=en',
    pcgt='Visiting a spot? Make a travel photo postcard',
    transit='/tools/seoul-transit-map/?lang=en', alerts='/en/alerts/',
    order='/tools/order-card/?lang=en', order_s='Order card',
    date='SEOUL · 14 DEC', h1tpl='{n} places open right now', h1static='Places open right now',
    h1k='Seoul, without the guesswork — 109 checked places, all free',
    basis=('Open now = the hours each place publishes &mdash; re-read every morning for 105 places; '
           'the 4 street anchors were last checked 13 Dec 2026. Times are Seoul time<span data-p2-clockwrap hidden>, read at '
           '<b data-p2-clock style="font-weight:700;color:#5a5346">—</b></span>.'),
    solo_b='Solo OK', solo_s='Counter seats · one person can order',
    tile1='Open now', tile2='How to go', tile3='What to say', tile2s='Transit map', tile3s='39 phrases',
    ph='Where to today?', search='Search',
    rail_saved='Saved', rail_saved_a='Saved places',
    rail=['First time here|#p-first', 'Travelling solo|#p-solo', 'Been before|#p-return',
          'Rainy day|/hub/nearby/?flag=rain', 'Open late|/hub/nearby/?flag=night',
          'Eat &amp; Drink|/hub/nearby/?cat=food', 'Cafes|/hub/nearby/?cat=cafe',
          'Markets|/hub/nearby/?cat=market', 'K-Pop|/hub/nearby/?cat=kpop',
          'Arrival|/en/arrival/', 'Checklist|/checklist/', "Today's changes|/en/alerts/"],
    feed_h="Today's checked picks", feed_p='109 places · all open free',
    viewall='See all 109', checked='Checked 14 Dec', save='Save: ',
    open_in='Open {} in the nearby list', credit_rep='Representative photo', credit_ill='Illustration',
    open_spot="Open {} — hours, price and today's status",
    solo_note='Showing the places one person can order at.',
    openn='{n} of 109', openn_static='109 checked',
    route_saved='{n} saved', route_sub='Free · no sign-up', route_btn="Make tonight's route",
    sheet_h="Tonight's route", sheet_copy='Copy share link', sheet_nearby='Open in the map list',
    sheet_live='Live companion link — today\'s changes',
    nav_note=('Opens a Naver Map search result — start walking directions with the Directions '
              'button inside the Naver Map app.'),
)

TAG = {
    'en': dict(solo='Solo OK', photo='Photo spot', night='Night OK', rain='Rain proof',
               closed='Observatory closed Jan–Mar 2027'),
    'ja': dict(solo='お一人様OK', photo='フォトスポット', night='夜も安心', rain='雨でもOK',
               closed='展望台 2027年1–3月 休館'),
    'zh-Hant': dict(solo='一人也可', photo='拍照點', night='晚上安心', rain='雨天可',
                    closed='觀景台 2027年1–3月 休館'),
    'zh-Hans': dict(solo='一人也能吃', photo='拍照点', night='晚上安心', rain='雨天可',
                    closed='观景台 2027年1–3月 闭馆'),
    'es': dict(solo='Para uno', photo='Para fotos', night='De noche', rain='Lluvia',
               closed='Observatorio cerrado ene–mar 2027'),
}

GEO = {}


def load():
    global GEO
    spots_doc = json.loads((ROOT / 'hub/data/spots.json').read_text(encoding='utf-8'))
    spots = {s['no']: s for s in spots_doc['spots']}
    GEO = {'groupsJa': spots_doc.get('groupsJa') or {}, 'groupsZh': spots_doc.get('groupsZh') or {},
           'groupsCn': spots_doc.get('groupsCn') or {}}
    SPOT_PAGE.clear()
    for no in CARD_NOS:
        slug = spot_slug(spots[no]['en'])
        if (ROOT / 'spot' / slug / 'index.html').is_file():
            SPOT_PAGE[no] = f'/spot/{slug}/'
    ops = {}
    ho = ROOT / 'hub/data/home-open.json'
    if ho.exists():
        for s in json.loads(ho.read_text(encoding='utf-8'))['spots']:
            ops[s['no']] = s
    rich = {}
    for no in CARD_NOS:
        p = ROOT / f'hub/data/rich/{no}.json'
        if p.exists():
            rich[no] = json.loads(p.read_text(encoding='utf-8')).get('rich') or {}
    return spots, rich, ops


def patch(path: Path, d: dict, spots: dict, rich: dict, ops: dict) -> str:
    s = path.read_text(encoding='utf-8')
    head_block = f'{START}\n{build_header(d, spots, rich)}\n{END}'
    feed_block = f'{FSTART}\n{build_feed(d, spots, rich, ops)}\n{build_route(d)}\n{FEND}'
    if START in s and END in s:
        s = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda m: head_block, s, count=1, flags=re.S)
        if FSTART in s and FEND in s:
            s = re.sub(re.escape(FSTART) + r'.*?' + re.escape(FEND), lambda m: feed_block, s, count=1, flags=re.S)
    else:
        # 1 · the old first-screen header becomes the P2 block
        m = re.search(r'<header class="kh-top">.*?</header>', s, re.S)
        assert m, path
        s = s[:m.start()] + head_block + s[m.end():]
        # 2 · the persona chips and the situation chips move into the header rail
        s = re.sub(r'\n*<nav class="ktb-pers"[\s\S]*?</nav>\n*', '\n', s, count=1)
        s = re.sub(r'\n*<nav class="ktb-sitchips"[\s\S]*?</nav>\n*', '\n', s, count=1)
        # 3 · the old feed section (its head and cards) is replaced by the new one
        m = re.search(r'<section class="ktb-feed"[\s\S]*?</section>', s)
        assert m, path
        s = s[:m.start()] + feed_block + s[m.end():]
    # 4 · body carries the scope class and the language the script reads
    m = re.search(r'<body([^>]*)>', s)
    body = m.group(1)
    if 'p2-home' not in body:
        if 'class="' in body:
            body = body.replace('class="', 'class="p2-home ', 1)
        else:
            body += ' class="p2-home"'
    if 'data-p2-lang' not in body:
        body += f' data-p2-lang="{d["lang"]}"'
    s = s[:m.start()] + f'<body{body}>' + s[m.end():]
    # 5 · the sheet and the tab bar keep their distance: the P2 sheet is the top layer
    if 'ktb-home-p2.css' not in s:
        s = s.replace('</head>', f'<link rel="stylesheet" href="/assets/ktb-home-p2.css?v={VER}">\n</head>', 1)
    else:
        s = re.sub(r'(ktb-home-p2\.css\?v=)[0-9a-z]+', r'\g<1>' + VER, s)
    if 'ktb-home-p2.js' not in s:
        s = s.replace('</body>', f'<script src="/assets/ktb-home-p2.js?v={VER}" defer></script>\n</body>', 1)
    else:
        s = re.sub(r'(ktb-home-p2\.js\?v=)[0-9a-z]+', r'\g<1>' + VER, s)
    if 'ktb-pc-guide.css' not in s:
        s = s.replace('</head>', '<link rel="stylesheet" href="/assets/ktb-pc-guide.css?v=20261216b">\n</head>', 1)
    path.write_text(s, encoding='utf-8')
    return f'{path.relative_to(ROOT)}: {len(s)} chars'


def patch_en(path: Path, d: dict, spots: dict, rich: dict, ops: dict) -> str:
    """The English edition (/en/) carries the same first screen.

    Its old hero still said "Free Previews" — a P1 leftover that contradicts the
    paywall coming down — and its feed was the pre-12-13 markup. The long-form body
    under it (the free/109 section, trip prep, the FAQ) is untouched.
    """
    s = path.read_text(encoding='utf-8')
    head_block = f'{START}\n{build_header(d, spots, rich)}\n{END}'
    feed_block = f'{FSTART}\n{build_feed(d, spots, rich, ops)}\n{build_route(d)}\n{FEND}'
    if START in s and END in s:
        s = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda m: head_block, s, count=1, flags=re.S)
        if FSTART in s and FEND in s:
            s = re.sub(re.escape(FSTART) + r'.*?' + re.escape(FEND), lambda m: feed_block, s, count=1, flags=re.S)
    else:
        m = re.search(r'<header>.*?</header>', s, re.S)
        assert m, path
        s = s[:m.start()] + head_block + s[m.end():]
        s = re.sub(r'\n*<form class="ktb-searchbar"[\s\S]*?</form>\n*', '\n', s, count=1)
        s = re.sub(r'\n*<nav class="ktb-pers"[\s\S]*?</nav>\n*', '\n', s, count=1)
        s = re.sub(r'\n*<nav class="ktb-sitchips"[\s\S]*?</nav>\n*', '\n', s, count=1)
        m = re.search(r'<section class="ktb-feed"[\s\S]*?</section>', s)
        assert m, path
        s = s[:m.start()] + feed_block + s[m.end():]
    m = re.search(r'<body([^>]*)>', s)
    b = m.group(1)
    if 'p2-home' not in b:
        b = b.replace('class="', 'class="p2-home ', 1) if 'class="' in b else b + ' class="p2-home"'
    if 'data-p2-lang' not in b:
        b += f' data-p2-lang="{d["lang"]}"'
    s = s[:m.start()] + f'<body{b}>' + s[m.end():]
    # /en/ is the one home that never loaded the 12-13 header sheet; the P2 header,
    # language pill and search take their base rules from it
    if 'ktb-home-2026.css' not in s:
        s = s.replace('</head>', '<link rel="stylesheet" href="/assets/ktb-home-2026.css?v=20261214a">\n</head>', 1)
    if 'ktb-home-p2.css' not in s:
        s = s.replace('</head>', f'<link rel="stylesheet" href="/assets/ktb-home-p2.css?v={VER}">\n</head>', 1)
    else:
        s = re.sub(r'(ktb-home-p2\.css\?v=)[0-9a-z]+', r'\g<1>' + VER, s)
    if 'ktb-home-p2.js' not in s:
        s = s.replace('</body>', f'<script src="/assets/ktb-home-p2.js?v={VER}" defer></script>\n</body>', 1)
    else:
        s = re.sub(r'(ktb-home-p2\.js\?v=)[0-9a-z]+', r'\g<1>' + VER, s)
    if 'ktb-pc-guide.css' not in s:
        s = s.replace('</head>', '<link rel="stylesheet" href="/assets/ktb-pc-guide.css?v=20261216b">\n</head>', 1)
    path.write_text(s, encoding='utf-8')
    return f'{path.relative_to(ROOT)}: {len(s)} chars'


def main():
    spots, rich, ops = load()
    for key, d in L.items():
        d['date'] = date_chip(d.get('lang', '')) or d['date']
        p = ROOT / d['file']
        print(patch(p, d, spots, rich, ops))
    en = ROOT / 'en/index.html'
    if en.exists():
        L_EN_EDITION['date'] = date_chip('en') or L_EN_EDITION['date']
        print(patch_en(en, L_EN_EDITION, spots, rich, ops))


if __name__ == '__main__':
    main()
