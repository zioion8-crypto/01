#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the public Verified Change Log (5 languages + cn. mirror).

    python3 scripts/build_changelog.py            # write pages + sitemap + cn worker entry
    python3 scripts/build_changelog.py --check    # write nothing; fail if a page differs

Source of truth: hub/data/changelog.json — a list of dated, sourced facts
(변동/정정/신규/특보), newest first. The daily rollover adds a new entry there
and reruns this script; nothing in the page copy holds a date or a fact.

Pages: /changelog/ (EN), /ja/changelog/, /tw/changelog/, /es/changelog/ and
/cn/changelog/ (served at cn.koreatravelbible.com/changelog/ by the ktb-cn
Worker). Each entry carries: KST date/time, a type badge, a 1–2 line fact and
a source link (official notice, repository data or the internal check page —
never a third-party blog). Corrections stay: the log is a record of what we
got wrong and fixed, not only of what changed.

The script also:
  * upserts the four <url> blocks (with xhtml hreflang alternates) into
    sitemap.xml and stamps lastmod = meta.updated;
  * keeps the `_cn-worker/worker.js` CN_PAGES entry (/changelog/) and its
    LANG_PATH cluster in step (needed for the cn. sitemap; deploy the Worker
    only when its source changed).
"""
import argparse
import html
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone

import seori_stamp  # 서리 확인 도장 (Seori & World stage 1, 2026-12-31)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'hub', 'data', 'changelog.json')
SITE = 'https://koreatravelbible.com'
CN = 'https://cn.koreatravelbible.com'
KST = timezone(timedelta(hours=9))

LANGS = ('en', 'ja', 'tw', 'cn', 'es')
PATHS = {'en': 'changelog', 'ja': 'ja/changelog', 'tw': 'tw/changelog',
         'cn': 'cn/changelog', 'es': 'es/changelog'}
CANON = {'en': SITE + '/changelog/', 'ja': SITE + '/ja/changelog/',
         'tw': SITE + '/tw/changelog/', 'cn': CN + '/changelog/',
         'es': SITE + '/es/changelog/'}
HREFLANG = [('en', SITE + '/changelog/'),
            ('ja', SITE + '/ja/changelog/'),
            ('zh-Hant', SITE + '/tw/changelog/'),
            ('zh-Hans', CN + '/changelog/'),
            ('es', SITE + '/es/changelog/'),
            ('x-default', SITE + '/changelog/')]

COPY = {
    'en': {
        'lang_attr': 'en', 'locale': 'en_US',
        'title': 'Verified change log — what changed, what we fixed',
        'desc': 'Every change and correction we made in the last 7 days, with the time (KST) and the official source — only what we verified, no guesses.',
        'h1': 'Verified change log: what changed, what we corrected',
        'intro': 'Everything we changed or corrected over the last 7 days, newest first. Each line gives the time (KST) and the official notice, data or live reading it was checked against.',
        'note': 'Corrections are never deleted: when a fact is fixed, the old line stays above with the new one. Place checks are 105 spots every morning plus 4 street-level anchors checked weekly.',
        'src': 'Source',
        'open': 'What is open today →', 'alerts': 'Travel alerts →', 'home': 'Korea Travel Bible',
        'updated': 'Last updated',
        'stamp_sub': '{n} entries in 7 days',
    },
    'ja': {
        'lang_attr': 'ja', 'locale': 'ja_JP',
        'title': '検証・訂正の記録（過去7日）｜Korea Travel Bible',
        'desc': '過去7日間の変更・訂正を、時刻（KST）と公式出典つきで記録。推測ではなく公式発表・実測で確認したものだけ。',
        'h1': '検証・訂正の記録：何が変わったか、何を直したか',
        'intro': '過去7日間の変更・訂正を新しい順に記録しています。各行に時刻（KST）と、確認した公式発表・データ・実測を添えています。',
        'note': '訂正は削除しません。事実を直したときは、古い記述もここに残ります。スポットの確認は毎日105か所＋週次確認の路上アンカー4か所です。',
        'src': '出典',
        'open': '今日の109スポットを見る →', 'alerts': '旅行の最新情報 →', 'home': 'Korea Travel Bible',
        'updated': '最終更新',
        'stamp_sub': '過去7日 {n} 件',
    },
    'tw': {
        'lang_attr': 'zh-Hant', 'locale': 'zh_TW',
        'title': '查證與更正紀錄（近 7 天）｜Korea Travel Bible',
        'desc': '記錄過去 7 天的每一項變更與更正，附上時間（KST）與官方來源——只寫以官方公告、實測核對過的內容。',
        'h1': '查證與更正紀錄：什麼變了、我們更正了什麼',
        'intro': '過去 7 天的每一項變更與更正，新的在上。每一行都附上時間（KST）與核對用的官方公告、資料或實測。',
        'note': '更正不會刪除：事實修正後，舊的說明仍留在這裡。景點核對是每日 105 處＋每週核對的街邊點位 4 處。',
        'src': '來源',
        'open': '看今天 109 處 →', 'alerts': '旅遊最新提醒 →', 'home': 'Korea Travel Bible',
        'updated': '最後更新',
        'stamp_sub': '近 7 天 {n} 筆',
    },
    'cn': {
        'lang_attr': 'zh-CN', 'locale': 'zh_CN',
        'title': '核查与更正记录（近 7 天）｜Korea Travel Bible',
        'desc': '记录过去 7 天的每一项变更与更正，附上时间（KST）与官方来源——只写以官方公告、实测核对过的内容。',
        'h1': '核查与更正记录：什么变了、我们更正了什么',
        'intro': '过去 7 天的每一项变更与更正，新的在上。每一行都附上时间（KST）与核对用的官方公告、数据或实测。',
        'note': '更正不会删除：事实修正后，旧的说明仍留在这里。地点核对是每日 105 处＋每周核对的街边点位 4 处。',
        'src': '来源',
        'open': '看今天 109 个地点 →', 'alerts': '旅游最新提醒 →', 'home': 'Korea Travel Bible',
        'updated': '最后更新',
        'stamp_sub': '近 7 天 {n} 条',
    },
    'es': {
        'lang_attr': 'es', 'locale': 'es_ES',
        'title': 'Registro de cambios y correcciones | Korea Travel Bible',
        'desc': 'Cada cambio y corrección de los últimos 7 días, con la hora (KST) y la fuente oficial: solo lo verificado, sin suposiciones.',
        'h1': 'Registro verificado: qué cambió y qué corregimos',
        'intro': 'Todo lo que cambiamos o corregimos en los últimos 7 días, lo más reciente primero. Cada línea lleva la hora (KST) y la fuente oficial, el dato o la lectura en vivo con que se comprobó.',
        'note': 'Las correcciones no se borran: cuando se arregla un dato, la línea antigua se queda aquí. La comprobación es de 105 lugares cada mañana más 4 puntos de calle revisados cada semana.',
        'src': 'Fuente',
        'open': 'Qué está abierto hoy →', 'alerts': 'Avisos de viaje →', 'home': 'Korea Travel Bible',
        'updated': 'Última actualización',
        'stamp_sub': '{n} entradas en 7 días',
    },
}

# local links per edition (cn links stay under /cn/; the Worker makes them root-relative on cn.)
LINKS = {
    'en': {'home': '/en/', 'open': '/open-today/', 'alerts': '/en/alerts/'},
    'ja': {'home': '/ja/', 'open': '/ja/open-today/', 'alerts': '/ja/alerts/'},
    'tw': {'home': '/tw/', 'open': '/tw/open-today/', 'alerts': '/tw/alerts/'},
    'cn': {'home': '/cn/', 'open': '/cn/open-today/', 'alerts': '/cn/alerts/'},
    'es': {'home': '/es/', 'open': '/es/open-today/', 'alerts': '/es/alerts/'},
}

VER = datetime.now(KST).strftime('%Y%m%d') + 'a'
ANALYTICS_TAG = f'<script defer src="/assets/ktb-analytics.js?v={VER}"></script>'
SHARE_TAG = f'<script defer src="/assets/ktb-share.js?v={VER}"></script>'
GA4 = ('<script async src="https://www.googletagmanager.com/gtag/js?id=G-LZJCQWM2YS"></script>\n'
       '<script>\n'
       '  window.dataLayer = window.dataLayer || [];\n'
       '  function gtag(){dataLayer.push(arguments);}\n'
       "  gtag('js', new Date());\n"
       "  if (!/[?&]qa=1(?:&|$)/.test(location.search)) gtag('config', 'G-LZJCQWM2YS');\n"
       '</script>')

CSS = """
body{margin:0;background:#fcfaf7;color:#2b2620;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"PingFang SC","Microsoft YaHei",sans-serif;line-height:1.6}
.wrap{max-width:760px;margin:0 auto;padding:22px 16px 44px}
header .brand{font-size:13px;letter-spacing:.02em;color:#7a6a54;margin:0 0 10px}
header .brand a{color:inherit;text-decoration:none}
h1{font-size:1.45rem;line-height:1.32;margin:0 0 10px}
.lead{font-size:15px;color:#4b4136;margin:0 0 8px}
.note{font-size:13px;color:#6a5d4c;margin:0 0 18px}
.topnav{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 20px}
.topnav a{display:inline-block;padding:8px 13px;border-radius:999px;background:#fff;border:1px solid #cfe3d6;color:#14563a;text-decoration:none;font-weight:700;font-size:13.5px}
.updated{font-size:12.5px;color:#7a6a54;margin:0 0 14px}
ol.cl{list-style:none;margin:0;padding:0}
li.cl-item{background:#fff;border:1px solid #ecdcc9;border-radius:12px;padding:13px 14px;margin:0 0 12px}
.cl-meta{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:0 0 6px;font-size:12.5px;color:#6a5d4c}
.cl-time{font-weight:700;color:#3c3328}
.cl-badge{display:inline-block;padding:1px 9px;border-radius:999px;font-size:11.5px;font-weight:800;letter-spacing:.02em}
.cl-badge.change{background:#e6eff7;color:#1f4e79}
.cl-badge.correction{background:#fbe6e1;color:#8f2c1e}
.cl-badge.new{background:#e2f2e7;color:#14563a}
.cl-badge.warning{background:#fdf0cf;color:#7a5300}
.cl-text{margin:0 0 8px;font-size:15px;overflow-wrap:anywhere}
.cl-src{margin:0;font-size:12.5px;color:#6a5d4c;overflow-wrap:anywhere}
.cl-src a{color:#14563a;word-break:break-word}
footer{margin-top:22px;border-top:1px solid #ecdcc9;padding-top:12px;font-size:12.5px;color:#6a5d4c}
footer .more a{color:#14563a;margin-right:10px;text-decoration:none;font-weight:700}
"""


def esc(s):
    return html.escape(str(s or ''), quote=True)


def load():
    with open(DATA, encoding='utf-8') as f:
        return json.load(f)


def sort_items(items):
    def key(it):
        t = (it.get('time') or '00:00').split()[0]
        return (it.get('date', ''), t)
    return sorted(items, key=key, reverse=True)


def badge_label(meta, typ, lang):
    types = (meta.get('types') or {})
    lab = (types.get(typ) or {})
    return lab.get(lang) or lab.get('en') or typ


def build_page(doc, lang):
    c = COPY[lang]
    meta = doc['meta']
    items = sort_items(doc['items'])
    lk = LINKS[lang]
    canon = CANON[lang]
    alts = '\n'.join(f'<link rel="alternate" hreflang="{hl}" href="{href}">' for hl, href in HREFLANG)
    ld = {
        '@context': 'https://schema.org',
        '@graph': [
            {'@type': 'WebPage', 'name': c['title'], 'url': canon,
             'description': c['desc'], 'inLanguage': c['lang_attr'],
             'dateModified': meta['updated'], 'isAccessibleForFree': True,
             'publisher': {'@type': 'Organization', 'name': 'Korea Travel Bible'},
             'about': ['Verified change log', 'Korea travel alerts']},
            {'@type': 'ItemList', 'name': c['h1'], 'numberOfItems': len(items),
             'itemListElement': [
                 {'@type': 'ListItem', 'position': i + 1,
                  'name': f"{it['date']} {it['time']} · {badge_label(meta, it['type'], 'en')}",
                  'url': canon}
                 for i, it in enumerate(items)]},
        ],
    }
    head = [
        '<!DOCTYPE html>',
        f'<html lang="{c["lang_attr"]}">',
        '<head>',
        '<meta charset="utf-8">',
    ]
    if lang != 'cn':
        head.append(GA4)
    head += [
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">',
        '<meta name="theme-color" content="#fcfaf7">',
        '<meta name="robots" content="index,follow,max-image-preview:large">',
        f'<title>{esc(c["title"])}</title>',
        f'<meta name="description" content="{esc(c["desc"])}">',
        '<link rel="icon" href="/favicon.ico" sizes="any">',
        f'<link rel="canonical" href="{canon}">',
        alts,
        f'<meta property="og:title" content="{esc(c["title"])}">',
        f'<meta property="og:description" content="{esc(c["desc"])}">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:url" content="{canon}">',
        f'<meta property="og:locale" content="{c["locale"]}">',
        f'<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-{lang}-1200x630.png">',
        '<meta name="twitter:card" content="summary">',
        '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>',
        '<style>' + (CSS + seori_stamp.CSS).strip() + '</style>',
        ANALYTICS_TAG,
    ]
    if lang != 'cn':
        head.append(SHARE_TAG)
    head.append('</head>')

    _sr_state = seori_stamp.resolve('corrected', meta['updated'], seori_stamp.kst_today())
    _sr_sub = c['stamp_sub'].format(n=len(items))
    _sr_html = seori_stamp.render(lang, _sr_state, meta['updated'], None, _sr_sub)
    b = ['<body>', seori_stamp.SPRITE, '<div class="wrap">', '<header>',
         f'  <p class="brand"><a href="{lk["home"]}">{esc(c["home"])}</a></p>',
         f'  <h1>{esc(c["h1"])}</h1>',
         f'  <p class="lead">{esc(c["intro"])}</p>',
         f'  <p class="note">{esc(c["note"])}</p>',
         '  <nav class="topnav">'
         f'<a href="{lk["open"]}">{esc(c["open"])}</a>'
         f'<a href="{lk["alerts"]}">{esc(c["alerts"])}</a></nav>',
         f'  <p class="updated">{esc(c["updated"])}: {esc(meta["updated"])} KST</p>',
         '  ' + _sr_html,
         '</header>', '<main>', '<ol class="cl">']
    for it in items:
        typ = it['type'] if it['type'] in ('change', 'correction', 'new', 'warning') else 'change'
        bl = badge_label(meta, it['type'], lang)
        date, time = it['date'], it['time']
        iso = date + 'T' + time.split()[0] + '+09:00'
        src = it.get('source') or {}
        slabel = (src.get('label') or {}).get(lang) or (src.get('label') or {}).get('en') or 'source'
        surl = src.get('url') or ''
        b.append(f'<li class="cl-item" id="{esc(it["id"])}">')
        b.append(f'  <div class="cl-meta"><time class="cl-time" datetime="{iso}">{esc(date)} {esc(time)}</time>'
                 f'<span class="cl-badge {typ}">{esc(bl)}</span></div>')
        b.append(f'  <p class="cl-text">{esc(it["text"][lang])}</p>')
        if surl:
            b.append(f'  <p class="cl-src">{esc(c["src"])}: <a href="{esc(surl)}" rel="noopener">{esc(slabel)}</a></p>')
        b.append('</li>')
    b += ['</ol>', '</main>', '<footer>',
          f'<p style="margin:0 0 8px">{esc(c["note"])}</p>',
          f'<p class="more"><a href="{lk["open"]}">{esc(c["open"])}</a>'
          f'<a href="{lk["alerts"]}">{esc(c["alerts"])}</a>'
          f'<a href="{lk["home"]}">{esc(c["home"])}</a></p>',
          '</footer>', '</div>', '</body>', '</html>']
    return '\n'.join(head + b) + '\n'


def check_page(lang, page):
    errs = []
    c = COPY[lang]
    if len(c['title']) > 60:
        errs.append(f'{lang}: title {len(c["title"])} chars > 60')
    if len(c['desc']) > 160:
        errs.append(f'{lang}: description {len(c["desc"])} chars > 160')
    if lang != 'cn' and re.search(r'[\uac00-\ud7a3]', page):
        errs.append(f'{lang}: Hangul on a non-Korean page')
    if lang == 'cn':
        rest = page.replace(ANALYTICS_TAG, '')
        rest = re.sub(r'<script type="application/ld\+json">.*?</script>', '', rest, flags=re.S)
        if '<script' in rest:
            errs.append('cn: unexpected <script> tag (only analytics + JSON-LD allowed)')
        for bad in ('googletagmanager', 'fonts.googleapis', 'tp-em.com', 'klook', 'kkday'):
            if bad in page.lower():
                errs.append(f'cn: external reference "{bad}"')
    if 'https://koreatravelbible.com/changelog/' not in page:
        errs.append(f'{lang}: missing x-default alternate')
    return errs


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(text)


SM_BLOCK = """  <url>
    <loc>{loc}</loc>
    <lastmod>{mod}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.8</priority>
{xalts}  </url>
"""


def update_sitemap(updated):
    path = os.path.join(ROOT, 'sitemap.xml')
    with open(path, encoding='utf-8') as f:
        xml = f.read()
    xalts = ''.join(f'    <xhtml:link rel="alternate" hreflang="{hl}" href="{href}"/>\n'
                    for hl, href in HREFLANG)
    changed = False
    for lang in ('en', 'ja', 'tw', 'es'):
        loc = CANON[lang]
        if f'<loc>{loc}</loc>' in xml:
            new = re.sub(r'(<loc>' + re.escape(loc) + r'</loc>\s*<lastmod>)[^<]*(</lastmod>)',
                         lambda m: m.group(1) + updated + m.group(2), xml, count=1)
        else:
            new = xml.replace('</urlset>', SM_BLOCK.format(loc=loc, mod=updated, xalts=xalts) + '</urlset>')
        if new != xml:
            changed = True
            xml = new
    if changed:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(xml)
    return changed


def update_cn_worker(updated):
    """Keep the ktb-cn Worker's CN_PAGES entry + LANG_PATH cluster for /changelog/."""
    path = os.path.join(ROOT, '_cn-worker', 'worker.js')
    with open(path, encoding='utf-8') as f:
        js = f.read()
    before = js
    entry_re = re.compile(r"(\{ path: '/changelog/', lastmod: ')[\d-]+(')")
    if entry_re.search(js):
        js = entry_re.sub(lambda m: m.group(1) + updated + m.group(2), js, count=1)
    else:
        anchor = "  { path: '/alerts/', lastmod:"
        i = js.index(anchor)
        entry = ("  /* 2026-12-31 (1337 · 1336): the public verified change log "
                 "(/cn/changelog/ on the origin, canonical on this host like /alerts/). */\n"
                 f"  {{ path: '/changelog/', lastmod: '{updated}', priority: '0.85', "
                 "langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },\n")
        js = js[:i] + entry + js[i:]
    if "'/changelog/': {" not in js:
        anchor = "  '/alerts/': {\n"
        i = js.index(anchor)
        lang_entry = ("  '/changelog/': {\n"
                      "    en: '/changelog/',\n    ja: '/ja/changelog/',\n"
                      "    'zh-Hant': '/tw/changelog/',\n    'zh-Hans': '/changelog/',\n"
                      "    es: '/es/changelog/',\n  },\n")
        js = js[:i] + lang_entry + js[i:]
    if js != before:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(js)
        return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='write nothing; fail if a page differs')
    args = ap.parse_args()
    doc = load()
    updated = doc['meta']['updated']
    errs = []
    for lang in LANGS:
        page = build_page(doc, lang)
        errs += check_page(lang, page)
        out = os.path.join(ROOT, PATHS[lang], 'index.html')
        if args.check:
            if not os.path.exists(out):
                errs.append(f'{lang}: {PATHS[lang]}/index.html missing')
            elif open(out, encoding='utf-8').read() != page:
                errs.append(f'{lang}: file on disk differs from the build')
        else:
            write(os.path.join(PATHS[lang], 'index.html'), page)
            print('wrote', PATHS[lang] + '/index.html', len(page), 'chars')
    if not args.check:
        if update_sitemap(updated):
            print('sitemap.xml: /changelog/ cluster stamped', updated)
        else:
            print('sitemap.xml unchanged — /changelog/ cluster already current')
        if update_cn_worker(updated):
            print('_cn-worker/worker.js: /changelog/ entry current (deploy the Worker to publish the cn. sitemap)')
        else:
            print('_cn-worker/worker.js unchanged')
    if errs:
        print('\n'.join('FAIL ' + e for e in errs))
        return 2
    print('OK — changelog x5 (title<=60, desc<=160, cn script-light, hreflang6)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
