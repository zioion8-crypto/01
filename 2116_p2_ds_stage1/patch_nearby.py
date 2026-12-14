#!/usr/bin/env python3
"""Stage 1 · /hub/nearby/ top rebuilt on the design system (2026-12-15, #112016).

What this does to each of the five language entries (en · ja · tw · es · cn):

  1. <body> gets class="ds-page ds-nearby" and the entry loads
     /assets/ktb-ds.css (shared tokens + Checked Card + chips + switch);
  2. right under the pass banner a hero opens with the date line, the live
     "N places open right now" line (filled by nearby.js from the operator
     hours; the static text never states a number), the 💖 혼밥 OK switch, the
     day chips, the situation chips and the one-line .kml banner;
  3. the search field and the day chips move out of the filter card into that
     hero (same ids, same handlers);
  4. what is left of the filter card folds into one "Filters" line, and the
     long verification text stays where it was — under the feed;
  5. a feed head sits above #list.

The list itself is drawn by nearby.js as Checked Cards (same markup as /near/).
Everything the page shipped with stays in the DOM: no copy is deleted, only
moved, so the indexed text is unchanged.

Run: python3 2116_p2_ds_stage1/patch_nearby.py
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = {
    "en": "hub/nearby/index.html",
    "ja": "hub/nearby/ja/index.html",
    "tw": "hub/nearby/tw/index.html",
    "es": "hub/nearby/es/index.html",
    "cn": "hub/nearby/cn/index.html",
}

KML = {
    "en": "All 109 places on one map file (.kml) — free",
    "ja": "109か所を1つの地図ファイル（.kml）に — 無料",
    "tw": "109 處一次匯入一張地圖檔（.kml）— 免費",
    "es": "Los 109 lugares en un solo archivo de mapa (.kml) — gratis",
    "cn": "109 个地点一次导入一张地图文件（.kml）— 免费",
}
DATE = {
    "en": "SEOUL · BUSAN · JEJU · CHECKED 14 DEC 2026",
    "ja": "ソウル・釜山・済州・2026-12-14 確認",
    "tw": "首爾・釜山・濟州・2026-12-14 查證",
    "es": "SEÚL · BUSAN · JEJU · COMPROBADO 14 DIC 2026",
    "cn": "首尔・釜山・济州・2026-12-14 核实",
}
OPEN_TPL = {
    "en": "{n} places open right now",
    "ja": "{n}か所 いま営業中",
    "tw": "現在營業 {n} 處",
    "es": "{n} lugares abiertos ahora",
    "cn": "现在营业 {n} 处",
}
OPEN_STATIC = {
    "en": "Places open right now",
    "ja": "いま営業中",
    "tw": "現在營業中",
    "es": "Abiertos ahora",
    "cn": "现在营业中",
}
SOLO_T = {
    "en": "Solo OK · no minimum order",
    "ja": "お一人様OK・最低注文なし",
    "tw": "一人也能吃・無低消",
    "es": "Para uno · sin mínimo",
    "cn": "一人也能吃・无低消",
}
SOLO_S = {
    "en": "Counter seats · one person can order",
    "ja": "カウンター席・1人で注文できます",
    "tw": "吧台座位・一個人也能點",
    "es": "Barra · puedes pedir solo",
    "cn": "吧台座位・一个人也能点",
}
FILTERS = {
    "en": "Filters · city, area, sort, saved",
    "ja": "絞り込み（街・エリア・並び順・保存）",
    "tw": "篩選（城市・分區・排序・已存）",
    "es": "Filtros · ciudad, zona, orden, guardados",
    "cn": "筛选（城市・分区・排序・已存）",
}
FEEDH = {
    "en": "Places, checked one by one",
    "ja": "1か所ずつ確認したリスト",
    "tw": "逐一查證的地點",
    "es": "Lugares, comprobados uno a uno",
    "cn": "逐一核实的地点",
}
CHIPS = {
    "en": ["Open now", "Photo spot", "Rainy day", "Open late"],
    "ja": ["営業中", "フォトスポット", "雨の日", "夜も営業"],
    "tw": ["營業中", "拍照點", "雨天", "夜間"],
    "es": ["Abiertos ahora", "Para fotos", "Día de lluvia", "De noche"],
    "cn": ["营业中", "拍照点", "雨天", "夜间"],
}
SIT = ["open", "photo", "rain", "night"]

HERO = """
<section class="ds-hero" aria-label="%(albl)s">
  <p class="ds-hero-k">%(date)s</p>
  <p class="ds-hero-n" data-nb-openline data-tpl="%(tpl)s">%(static)s</p>
  <div class="ds-solo">
    <span class="ds-solo-emo" aria-hidden="true">\U0001F496</span>
    <span class="ds-solo-t"><b>%(solo_t)s</b><span>%(solo_s)s</span></span>
    <button type="button" class="ds-sw" role="switch" aria-checked="false" aria-label="%(solo_t)s" data-nb-solo></button>
  </div>
  <div class="ds-rail" id="nb-dayrail" role="group" data-i18n-aria="nb.dayAria" aria-label="Day">%(day)s</div>
  <div class="ds-rail" role="group" aria-label="%(sitlbl)s">%(chips)s</div>
  %(search)s
  <a class="ds-kml" href="%(kml_url)s" download="Korea_Local_Guide_Spots_109.kml"><i aria-hidden="true">\U0001F5FA\uFE0F</i><span>%(kml)s</span></a>
</section>
"""

SEARCH_BLOCK = re.compile(r'\n(\s*<div class="field nb-q">.*?\n    </div>)', re.S)
DAY_BLOCK = re.compile(r'(\s*<div class="chips" id="dayChips".*?<p class="day-sum" id="daySum"[^>]*></p>)', re.S)


def patch(lang, path):
    p = os.path.join(ROOT, path)
    t = open(p, encoding="utf-8").read()
    orig = t

    # 1 · the page is a design-system page
    t = t.replace("<body>", '<body class="ds-page ds-nearby">', 1)

    # 2 · one stylesheet, versioned with the stage
    t = t.replace('<link rel="stylesheet" href="/assets/ktb-nearby-grid.css?v=20261214a">',
                  '<link rel="stylesheet" href="/assets/ktb-nearby-grid.css?v=20261215a">\n'
                  '<link rel="stylesheet" href="/assets/ktb-ds.css?v=20261215a">', 1)
    t = t.replace('nearby.js?v=20261214e', 'nearby.js?v=20261215a')
    t = t.replace('lang.js?v=20261214g', 'lang.js?v=20261215a')

    # 3 · the search and the day chips move into the hero
    m = SEARCH_BLOCK.search(t)
    if not m:
        raise SystemExit("%s: search block not found" % path)
    search = m.group(1)
    t = t[:m.start()] + t[m.end():]
    m = DAY_BLOCK.search(t)
    if not m:
        raise SystemExit("%s: day chips not found" % path)
    day = m.group(1)
    t = t[:m.start()] + t[m.end():]

    # 4 · the filter card folds into one line
    t = t.replace('<section class="card nb-tools"',
                  '<details class="card nb-tools ds-filters"><summary>%s</summary><div class="ds-filters-in">'
                  % FILTERS[lang], 1)
    n_section = t.count('</section>\n<div class="status">')
    if n_section != 1:
        raise SystemExit("%s: filter card end not unique (%d)" % (path, n_section))
    t = t.replace('</section>\n<div class="status">', '</div></details>\n<div class="status">', 1)

    # 5 · the hero, right under the pass banner
    mount = '<div class="ktb-pass-mounts" style="margin:0 0 10px"><div data-ktb-pass-banner></div></div>'
    if mount not in t:
        raise SystemExit("%s: pass mount not found" % path)
    chips = "".join('<button type="button" class="ds-chip" data-nb-sit="%s" aria-pressed="false">%s</button>'
                    % (k, c) for k, c in zip(SIT, CHIPS[lang]))
    kml_url = ("https://cn.koreatravelbible.com/free/Korea_Local_Guide_Spots_109.kml"
               if lang == "cn" else
               "https://koreatravelbible.com/free/Korea_Local_Guide_Spots_109.kml")
    hero = HERO % dict(albl=OPEN_STATIC[lang], date=DATE[lang], tpl=OPEN_TPL[lang],
                       static=OPEN_STATIC[lang], solo_t=SOLO_T[lang], solo_s=SOLO_S[lang],
                       day=day, chips=chips, search=search, kml=KML[lang], kml_url=kml_url,
                       sitlbl=CHIPS[lang][0])
    t = t.replace(mount, mount + hero, 1)

    # 6 · the feed head above #list
    t = t.replace('<div class="status">',
                  '<div class="ds-feed-h"><div><h2>%s</h2></div></div>\n<div class="status">'
                  % FEEDH[lang], 1)

    if t != orig:
        open(p, "w", encoding="utf-8").write(t)
    return path


if __name__ == "__main__":
    for lang, path in FILES.items():
        print("patched", patch(lang, path))
