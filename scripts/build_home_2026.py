#!/usr/bin/env python3
"""Build the 12-13 home first screen (mockup 1000023489) into the five home files.

Writes nothing that the page did not already have words for: the hero <h1> keeps
its keyword line as the lede under the new catchphrase, the language links stay
links, and the search is the same GET form -> /hub/nearby/…?q=
Run from the repo root:  python3 scripts/build_home_2026.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
       'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{}</svg>')
BOWL = SVG.format('<path d="M3.5 11.5h17a8.5 8.5 0 0 1-17 0Z"/>'
                  '<path d="M7.5 8.5c.7-.8.7-1.6 0-2.4"/>'
                  '<path d="M12 8.5c.7-.8.7-1.6 0-2.4"/>'
                  '<path d="M16.5 8.5c.7-.8.7-1.6 0-2.4"/>')
RAIN = SVG.format('<path d="M8 15.5a3.2 3.2 0 0 1 .4-6.4 5 5 0 0 1 9.5 1.1A3.1 3.1 0 0 1 17 15.5Z"/>'
                  '<path d="M8.6 18.4l-.6 1.9"/><path d="M12 18.4l-.6 1.9"/><path d="M15.4 18.4l-.6 1.9"/>')
TRAIN = SVG.format('<rect x="6" y="3.5" width="12" height="12.5" rx="3.2"/>'
                   '<path d="M6 9.8h12"/><path d="M9.8 16v1.4"/><path d="M14.2 16v1.4"/>'
                   '<path d="M6.8 20.5l2.2-3"/><path d="M17.2 20.5l-2.2-3"/>')
CLOSED = SVG.format('<rect x="3.6" y="5.2" width="16.8" height="15.2" rx="2.6"/>'
                    '<path d="M8 3v4"/><path d="M16 3v4"/><path d="M3.6 10.2h16.8"/>'
                    '<path d="M9.6 14.4l4.8 3.8"/><path d="M14.4 14.4l-4.8 3.8"/>')
PLANE = SVG.format('<path d="M20.5 4.5 3.8 11.2l5.6 2.2 2.2 5.6 2.7-4.1 6.2-10.4Z"/>'
                   '<path d="m20.5 4.5-8.9 8.9"/>')
MAP = SVG.format('<path d="M3.4 6.4 9 4.2l6 2.2 5.6-2.2v13.4L15 19.8l-6-2.2-5.6 2.2Z"/>'
                 '<path d="M9 4.2v13.4"/><path d="M15 6.4v13.4"/>')
SPEAK = SVG.format('<path d="M20 12.4a2.6 2.6 0 0 1-2.6 2.6H9.4L5 18.6v-3.6H6.6A2.6 2.6 0 0 1 4 12.4V7.6'
                   'A2.6 2.6 0 0 1 6.6 5h10.8A2.6 2.6 0 0 1 20 7.6Z"/>')
LIST = SVG.format('<path d="M4 6.4 5.6 8l2.6-3"/><path d="M4 12.4 5.6 14l2.6-3"/>'
                  '<path d="M4 18.4 5.6 20l2.6-3"/><path d="M11 7h9"/><path d="M11 13h9"/><path d="M11 19h9"/>')
NEWS = SVG.format('<path d="M7 3.6h6.8L18 7.8v12.6H7Z"/><path d="M13.8 3.6v4.2H18"/>'
                  '<path d="M9.4 12h5.2"/><path d="M9.4 15.6h5.2"/>')
SEARCH = SVG.format('<circle cx="11" cy="11" r="6.2"/><path d="m15.6 15.6 4 4"/>')
HEART = ('<svg class="ic-heart" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
         '<path d="M12 20.3c-.3 0-.58-.1-.8-.3C7.2 16.7 3.4 13.5 3.4 9.7c0-2.6 2-4.6 4.5-4.6 '
         '1.4 0 2.8.7 3.7 1.9 1.1-1.2 2.4-1.9 3.8-1.9 2.5 0 4.5 2 4.5 4.6 0 3.8-3.8 7-7.8 '
         '10.3-.22.2-.5.3-.8.3z"/></svg>')

LANGS = [('en', '/', 'EN'), ('ja', '/ja/', '日本語'), ('zh-Hant', '/tw/', '繁體'),
         ('zh-Hans', '/cn/', '简体'), ('es', '/es/', 'Español')]

L = {
    'index.html': dict(
        home='/', hreflang='en',
        h1='Go to Korea. Checked daily.',
        lede='Airport to city, which transit card pays off, the tax refund and 109 places '
             're-checked every day (last: 13 Dec). Seoul travel, solved on one page — free to start, no sign-up.',
        subnote='',
        search_action='/hub/nearby/',
        ph='Where to today?', search_label='Search',
        quick_aria='Pick a situation',
        quick=[('Solo dining', 'Eat and drink — places for one', '/hub/nearby/?cat=food', BOWL),
               ('Rainy day', 'Rain-proof indoors, open today', '/hub/nearby/?flag=rain', RAIN),
               ('Last train', 'Landing after the last train', '/tools/night-arrival/?lang=en', TRAIN),
               ('Closed today', 'What is shut today', '/en/alerts/', CLOSED)],
        tools_aria='Quick tools', tools_lb='Tools',
        tools=[('Arrival', '/en/arrival/', PLANE), ('Transit', '/tools/seoul-transit-map/?lang=en', MAP),
               ('Speak', '/hub/speak/?lang=en', SPEAK), ('Checklist', '/checklist/', LIST)],
        news_eyebrow="Today's news",
        news_sub='109 places re-checked overnight — hours, fares and what is shut today',
        news_href='/en/alerts/',
        feed_h='Places to explore', feed_p='109 places · 9 open free',
        viewall='View all', nearby='/hub/nearby/',
        checked='✓ Checked 13 Dec', save='Save: ', open_in='Open {} in the nearby list',
        cta=''),
    'ja/index.html': dict(
        home='/ja/', hreflang='ja',
        h1='韓国へ。毎日確認ずみ。',
        lede='仁川から市内への行き方、交通カードの選び方、免税の手続き、毎日確認している109か所（最終 12-13）。'
             'ソウル旅行で迷いやすいところを、1ページに。まずは無料から、登録なしで。',
        subnote='',
        search_action='/hub/nearby/ja/',
        ph='今日はどこへ行きますか？', search_label='検索',
        quick_aria='状況から選ぶ',
        quick=[('一人ごはん', '一人でも入りやすい食事処', '/hub/nearby/ja/?cat=food', BOWL),
               ('雨の日', '雨でも動ける屋内・屋内型', '/hub/nearby/ja/?flag=rain', RAIN),
               ('終電', '終電後に着いたときの動き方', '/tools/night-arrival/?lang=ja', TRAIN),
               ('本日休み', '今日休みの場所と変更', '/ja/alerts/', CLOSED)],
        tools_aria='ツールへすぐ', tools_lb='ツール',
        tools=[('到着', '/ja/arrival/', PLANE), ('路線図', '/tools/seoul-transit-map/?lang=ja', MAP),
               ('会話', '/hub/speak/?lang=ja', SPEAK), ('出発準備', '/ja/checklist/', LIST)],
        news_eyebrow='今日のニュース',
        news_sub='109か所を今朝も再確認 — 営業時間・運賃・本日の休み',
        news_href='/ja/alerts/',
        feed_h='場所を探す', feed_p='109か所 · 9か所無料',
        viewall='すべて見る', nearby='/hub/nearby/ja/',
        checked='✓ 12月13日確認済み', save='保存: ', open_in='「{}」を近くの場所リストで開く',
        cta=''),
    'tw/index.html': dict(
        home='/tw/', hreflang='zh-Hant',
        h1='去韓國。每天確認。',
        lede='仁川到市區、交通卡買哪張、退稅怎麼辦、每天核對的 109 處（最近 12-13）。'
             '首爾旅遊最容易卡住的幾件事，一頁講清楚——先免費看，不用註冊。',
        subnote='',
        search_action='/hub/nearby/tw/',
        ph='今天想去哪裡？', search_label='搜尋',
        quick_aria='依情境選擇',
        quick=[('一個人吃飯', '一個人也能好好吃一頓', '/hub/nearby/tw/?cat=food', BOWL),
               ('下雨天', '下雨也能走的室內點', '/hub/nearby/tw/?flag=rain', RAIN),
               ('末班車', '末班車之後落地怎麼辦', '/tools/night-arrival/?lang=tw', TRAIN),
               ('今天公休', '今天休息的地方與變更', '/tw/alerts/', CLOSED)],
        tools_aria='快速工具', tools_lb='工具',
        tools=[('抵達', '/tw/arrival/', PLANE), ('路線圖', '/tools/seoul-transit-map/?lang=tw', MAP),
               ('會話', '/hub/speak/?lang=tw', SPEAK), ('清單', '/tw/checklist/', LIST)],
        news_eyebrow='今日新聞',
        news_sub='109 處今早重新確認 — 營業時間・票價・今天公休',
        news_href='/tw/alerts/',
        feed_h='探索地點', feed_p='109 處 · 9 處免費',
        viewall='全部查看', nearby='/hub/nearby/tw/',
        checked='✓ 12月13日已確認', save='儲存: ', open_in='在地點列表中開啟 {}',
        cta=''),
    'cn/index.html': dict(
        home='/cn/', hreflang='zh-Hans',
        h1='去韩国。每天确认。',
        lede='仁川到市区、交通卡买哪个、退税怎么办、每天核对的 109 处（最近 12-13）。'
             '首尔旅行最容易卡住的几件事，一页讲清楚——先免费看，不用注册。',
        subnote='大陆直连优化：不加载外部字体、地图接口或广告脚本，首屏不等任何外部请求。',
        search_action='/hub/nearby/cn/',
        ph='今天想去哪里？', search_label='搜索',
        quick_aria='按情境选择',
        quick=[('一个人吃饭', '一个人也能好好吃一顿', '/hub/nearby/cn/?cat=food', BOWL),
               ('下雨天', '下雨也能走的室内点', '/hub/nearby/cn/?flag=rain', RAIN),
               ('末班车', '末班车之后落地怎么办', '/tools/night-arrival/?lang=cn', TRAIN),
               ('今天休息', '今天休息的地方与变更', '/cn/alerts/', CLOSED)],
        tools_aria='快捷工具', tools_lb='工具',
        tools=[('抵达', '/cn/arrival/', PLANE), ('线路图', '/tools/seoul-transit-map/?lang=cn', MAP),
               ('会话', '/hub/speak/?lang=cn', SPEAK), ('清单', '/cn/checklist/', LIST)],
        news_eyebrow='今日新闻',
        news_sub='109 处今早重新核对 — 营业时间・票价・今天休息',
        news_href='/cn/alerts/',
        feed_h='探索地点', feed_p='109 处 · 9 处免费',
        viewall='查看全部', nearby='/hub/nearby/cn/',
        checked='✓ 12月13日已确认', save='收藏: ', open_in='在地点列表中打开 {}',
        cta=''),
    'es/index.html': dict(
        home='/es/', hreflang='es',
        h1='Ve a Corea. Revisado a diario.',
        lede='Del aeropuerto al centro, qué tarjeta de transporte conviene, la devolución del IVA y '
             '109 sitios revisados cada día (último, 13 dic). Guía de viaje a Seúl en una página: '
             'empieza gratis, sin registro.',
        subnote='',
        search_action='/hub/nearby/es/',
        ph='¿Adónde vamos hoy?', search_label='Buscar',
        quick_aria='Elige una situación',
        quick=[('Comer solo', 'Mesas para uno, sin esperar', '/hub/nearby/es/?cat=food', BOWL),
               ('Día de lluvia', 'Plan interior cuando llueve', '/hub/nearby/es/?flag=rain', RAIN),
               ('Último tren', 'Llegar después del último tren', '/tools/night-arrival/?lang=es', TRAIN),
               ('Cerrado hoy', 'Lo que hoy está cerrado', '/es/alerts/', CLOSED)],
        tools_aria='Herramientas rápidas', tools_lb='Herramientas',
        tools=[('Llegada', '/es/arrival/', PLANE), ('Mapa', '/tools/seoul-transit-map/?lang=es', MAP),
               ('Hablar', '/hub/speak/?lang=es', SPEAK), ('Lista', '/es/checklist/', LIST)],
        news_eyebrow='Noticias de hoy',
        news_sub='109 lugares revisados esta mañana — horarios, tarifas y qué cierra hoy',
        news_href='/es/alerts/',
        feed_h='Lugares que explorar', feed_p='109 lugares · 9 gratis',
        viewall='Ver todos', nearby='/hub/nearby/es/',
        checked='✓ Verificado el 13 dic', save='Guardar: ', open_in='Abrir {} en la lista de lugares cercanos',
        cta='<div class="cta"><a class="btn ghost" href="/tools/?lang=es">Las vistas previas gratis (sin registro)</a></div>'),
}

NEW_CARDS = {
    'index.html': [
        dict(no=25, img='/img/ktb/gukje-market.webp', tag='#Busan / Nampo',
             name='Gukje Market &amp; Bupyeong Kkangtong Night Market',
             alt='Stalls in Gukje Market, Busan, with food and goods on both sides of the aisle'),
        dict(no=33, img='/img/ktb/dongmun-market.webp', tag='#Jeju City',
             name='Dongmun Night Market &amp; Sashimi Alley',
             alt='Dongmun Night Market in Jeju City, lit stalls along the lane in the evening'),
    ],
    'ja/index.html': [
        dict(no=25, img='/img/ktb/gukje-market.webp', tag='#Busan / Nampo',
             name='国際市場・富平（プピョン）缶詰夜市',
             alt='釜山・国際市場の屋台。通路の両側に食べ物と商品が並ぶ'),
        dict(no=33, img='/img/ktb/dongmun-market.webp', tag='#Jeju City',
             name='東門（トンムン）在来市場 夜市・刺身横丁',
             alt='済州市の東門夜市。夜の通路に灯りがともる屋台'),
    ],
    'tw/index.html': [
        dict(no=25, img='/img/ktb/gukje-market.webp', tag='#Busan / Nampo',
             name='國際市場・富平罐頭夜市',
             alt='釜山國際市場的攤位，走道兩側擺滿食物與商品'),
        dict(no=33, img='/img/ktb/dongmun-market.webp', tag='#Jeju City',
             name='東門傳統市場 夜市・生魚片巷',
             alt='濟州市東門夜市，夜晚走道上的燈亮攤位'),
    ],
    'cn/index.html': [
        dict(no=25, img='/img/ktb/gukje-market.webp', tag='#Busan / Nampo',
             name='国际市场 · 富平罐头夜市',
             alt='釜山国际市场的摊位，通道两侧摆满食物与商品'),
        dict(no=33, img='/img/ktb/dongmun-market.webp', tag='#Jeju City',
             name='济州 东门传统市场 夜市（8号门）',
             alt='济州市东门夜市，夜晚通道上的灯亮摊位'),
    ],
    'es/index.html': [
        dict(no=25, img='/img/ktb/gukje-market.webp', tag='#Busan / Nampo',
             name='Gukje Market &amp; Bupyeong Kkangtong Night Market',
             alt='Puestos del mercado Gukje de Busan, con comida y productos a los dos lados del pasillo'),
        dict(no=33, img='/img/ktb/dongmun-market.webp', tag='#Jeju City',
             name='Dongmun Night Market &amp; Sashimi Alley',
             alt='Mercado nocturno de Dongmun, en la ciudad de Jeju, con puestos iluminados en el pasillo'),
    ],
}


def langbar(d, root):
    cur = d['hreflang']
    items = []
    for code, href, label in LANGS:
        mark = ' aria-current="page"' if code == cur else ''
        items.append(f'<a href="{href}" hreflang="{code}" lang="{code}"{mark}>{label}</a>')
    if root:
        return ('<div class="langbar kh-lang" data-langbar data-langbar-mode="links" role="group" '
                'aria-label="Language">' + ''.join(items) + '</div>')
    return '<nav class="kh-lang" aria-label="Language">' + ''.join(items) + '</nav>'


def header(d, root):
    quick = ''.join(
        f'<a href="{href}" title="{title}"><span class="kh-qi">{ic}</span><b>{label}</b></a>'
        for label, title, href, ic in d['quick'])
    tools = ''.join(
        f'<a href="{href}" title="{label}">{ic}<span>{label}</span></a>'
        for label, href, ic in d['tools'])
    subnote = f'<p class="kh-subnote">{d["subnote"]}</p>' if d['subnote'] else ''
    return f'''<header class="kh-top">
  <div class="kh-head">
    <a class="kh-brand" href="{d['home']}" aria-label="Korea Travel Bible — home"><img class="kh-logo" src="/assets/seori-logo.png" alt="Seori — Korea Travel Bible" width="36" height="36" decoding="async"><span class="kh-name">Korea Travel Bible</span></a>
    {langbar(d, root)}
  </div>
  <h1 class="kh-h1">{d['h1']}</h1>
  <p class="kh-lede">{d['lede']}</p>
  {subnote}
  <form class="kh-search" action="{d['search_action']}" method="get" role="search">
    <span class="kh-s-ic" aria-hidden="true">{SEARCH}</span>
    <input type="search" name="q" id="ktbQ" placeholder="{d['ph']}" aria-label="{d['ph']}" autocomplete="off">
    <button type="submit" aria-label="{d['search_label']}">{SEARCH}</button>
  </form>
  <nav class="kh-quick" aria-label="{d['quick_aria']}">{quick}</nav>
  <nav class="kh-tools" aria-label="{d['tools_aria']}"><span class="kh-tools-lb" aria-hidden="true">{d['tools_lb']}</span>{tools}</nav>
  <a class="kh-news" href="{d['news_href']}">
    <span class="kh-news-ic" aria-hidden="true">{NEWS}</span>
    <span class="kh-news-tx"><small>{d['news_eyebrow']}</small><b>Korea 109 Checked Today</b><span>{d['news_sub']}</span></span>
    <span class="kh-news-go" aria-hidden="true">›</span>
  </a>
  {d['cta']}
</header>'''


def feed_head(d):
    return (f'<div class="ktb-feed-head"><div><h2>{d["feed_h"]}</h2><p>{d["feed_p"]}</p></div>'
            f'<div class="ktb-feed-acts"><a class="kh-viewall" href="{d["nearby"]}">{d["viewall"]} ›</a>'
            f'<div class="ktb-feed-toggle" role="group" aria-label="Card layout">'
            f'<button type="button" data-cols="2" aria-pressed="true" aria-label="2">▦</button>'
            f'<button type="button" data-cols="1" aria-pressed="false" aria-label="1">☰</button>'
            f'</div></div></div>')


def card(d, c):
    return (f'<article class="ktb-fcard"><div class="ktb-fcard-media" '
            f'style="background:linear-gradient(150deg,#FFE3D3,#FFC9AE)" data-photo-slot="spot-{c["no"]}">'
            f'<img class="ktb-fcard-photo" src="{c["img"]}" alt="{c["alt"]}" width="720" height="900" '
            f'loading="lazy" decoding="async"><span aria-hidden="true">🧺</span>'
            f'<button type="button" class="ktb-fsave" data-no="{c["no"]}" aria-pressed="false" '
            f'aria-label="{d["save"]}{c["name"]}"><span class="ktb-fsave-g" aria-hidden="true">{HEART}</span></button>'
            f'</div><div class="ktb-fcard-body"><div class="ktb-fcard-name">{c["name"]}</div>'
            f'<div class="ktb-fcard-status">{d["checked"]}</div>'
            f'<span class="ktb-fcard-tag">{c["tag"]}</span></div>'
            f'<a class="ktb-fcard-link" href="{d["nearby"]}#spot-{c["no"]}" '
            f'aria-label="{d["open_in"].format(c["name"])}"></a></article>')


def main():
    for name, d in L.items():
        p = ROOT / name
        s = p.read_text(encoding='utf-8')
        before = len(s)
        if '<header class="kh-top">' in s:
            print(f'{name}: already built, skipped')
            continue

        # 1 · the header (and the old badge/h1/sub inside it) becomes the new block
        m = re.search(r'<header[^>]*>.*?</header>', s, re.S)
        assert m, name
        s = s[:m.start()] + header(d, name == 'index.html') + s[m.end():]

        # 2 · the standalone search form moved inside the header
        s, n = re.subn(r'\n*<form class="ktb-searchbar".*?</form>\n*', '\n', s, count=1, flags=re.S)
        assert n == 1, ('form', name)

        # 3 · the feed head gains "View all" and the explore wording
        s, n = re.subn(r'<div class="ktb-feed-head">.*?</button></div></div>', feed_head(d), s,
                       count=1, flags=re.S)
        assert n == 1, ('feedhead', name)

        # 4 · the two free samples (Busan, Jeju) join the grid: 9 free + 3 locked = 12
        if 'spot-25' not in s.split('<div class="ktb-feed-grid">')[1][:4000]:
            anchor = '<article class="ktb-fcard ktb-fcard--locked">'
            assert anchor in s, ('locked', name)
            s = s.replace(anchor, ''.join(card(d, c) for c in NEW_CARDS[name]) + anchor, 1)

        # 5 · the sheet, last in <head>
        if 'ktb-home-2026.css' not in s:
            s = s.replace('</head>',
                          '<link rel="stylesheet" href="/assets/ktb-home-2026.css?v=20261213a">\n</head>', 1)

        p.write_text(s, encoding='utf-8')
        print(f'{name}: {before} -> {len(s)} chars')


if __name__ == '__main__':
    main()
