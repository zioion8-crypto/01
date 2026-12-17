#!/usr/bin/env python3
"""KTB /hub/nearby/ — the area-guide block that links the five editions to /near/.

The 175 programmatic pages (/near/...) were published, but the hub page they were
built for never linked to them, so a visitor who lands on /hub/nearby/ and does not
find their area had no way through, and the crawler saw 175 pages with no internal
link from the hub. This renders one small block — three city rows of area chips and
one row for night / rainy-day — into each of the five /hub/nearby/ editions.

Source of truth for *which* pages exist: sitemap-pseo.xml (written by
scripts/gen_pages.py, which runs every morning from sync_hub_spots.py). A page that
falls under MIN_SPOTS disappears from the sitemap and therefore from this block on
the same run — nothing is listed here that is not live. Labels come from
hub/data/spots.json (groupsJa / groupsCn / groupsZh), the same mapping gen_pages.py
uses, so an area is named the same way on both pages.

Paths: root-relative and per language (/near/, /ja/near/, /tw/near/, /cn/near/,
/es/near/). The Chinese edition keeps the /cn/ prefix because the main host serves
it there; cn.koreatravelbible.com rewrites a /cn/... link to /... when it proxies
the page (worker.js rewriteRef), so the same HTML is right on both hosts.

The block lives between its own markers, so the daily sync rewrites the markers and
never touches anything else on the page, and build_day1_course.py (which owns the
KTB-DAY1 block higher up) cannot collide with it. It carries no script and loads
nothing from another host, so the Chinese edition stays script-free.

Usage
  python3 scripts/build_nearby_links.py            # write into this repo
  python3 scripts/build_nearby_links.py --dry-run  # report only, touch nothing
"""
import argparse
import datetime
import json
import os
import re
import sys
from collections import defaultdict
from html import escape as E

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
SPOTS = os.path.join(ROOT, 'hub', 'data', 'spots.json')
SITEMAP = os.path.join(ROOT, 'sitemap-pseo.xml')
CLOSURE_INDEX = os.path.join(ROOT, 'hub', 'data', 'closure-pages.json')
HOLIDAY_INDEX = os.path.join(ROOT, 'hub', 'data', 'holiday-pages.json')

# language -> (page in this repo, URL prefix on the main host)
EDITIONS = [
    ('en', 'hub/nearby/index.html', ''),
    ('ja', 'hub/nearby/ja/index.html', '/ja'),
    ('tw', 'hub/nearby/tw/index.html', '/tw'),
    ('cn', 'hub/nearby/cn/index.html', '/cn'),
    ('es', 'hub/nearby/es/index.html', '/es'),
]
CITY_ORDER = ['Seoul', 'Busan', 'Jeju']
THEMES = ['night', 'rainy-day', 'solo-dining', 'open-early']

# The closing-day pages (scripts/gen_pages.py) sit under the same /near/ tree but
# are not areas, so they get their own row and never become an area chip.
CLOSE_H = {
    'en': 'Closed on a weekday?',
    'ja': '週に1日の休館日は？',
    'tw': '每週有休館日嗎？',
    'cn': '每周有闭馆日吗？',
    'es': '¿Cierra algún día a la semana?',
}

HOL_H = {
    'en': 'Open on the holidays?',
    'ja': '祝日も開いてる？',
    'tw': '國定假日有開嗎？',
    'cn': '公休日开放吗？',
    'es': '¿Abierto en festivo?',
}

CITY = {
    'en': {'Seoul': 'Seoul', 'Busan': 'Busan', 'Jeju': 'Jeju'},
    'ja': {'Seoul': 'ソウル', 'Busan': '釜山', 'Jeju': '済州'},
    'tw': {'Seoul': '首爾', 'Busan': '釜山', 'Jeju': '濟州'},
    'cn': {'Seoul': '首尔', 'Busan': '釜山', 'Jeju': '济州'},
    'es': {'Seoul': 'Seúl', 'Busan': 'Busan', 'Jeju': 'Jeju'},
}
THEME = {
    'night': {'en': 'Night', 'ja': '夜', 'tw': '夜間', 'cn': '夜间', 'es': 'De noche'},
    'rainy-day': {'en': 'Rainy day', 'ja': '雨の日', 'tw': '雨天', 'cn': '雨天',
                  'es': 'Días de lluvia'},
    'solo-dining': {'en': 'Solo dining', 'ja': '一人ごはん', 'tw': '一個人吃飯',
                    'cn': '一个人吃饭', 'es': 'Comer solo'},
    'open-early': {'en': 'Open early', 'ja': '朝早く', 'tw': '一早開門',
                   'cn': '一早开门', 'es': 'Temprano'},
}
# The block's own copy. No bare acronym for the brand; the Chinese row is the
# Simplified Chinese the /cn/ edition uses.
COPY = {
    'en': dict(k='Area guides',
               h='One page per area — the checked list before you go',
               d="Each page lists that area's places, the day each was checked and a map link. Free, and no sign-in.",
               t='Night, rain, solo dining, early', all='All 54 verified lists →'),
    'ja': dict(k='エリア別ガイド',
               h='エリアごとに1ページ・出かける前の確認済みリスト',
               d='各ページにそのエリアのスポット、確認日、地図リンクを載せています。無料・登録不要。',
               t='夜・雨・一人ごはん・朝', all='54本のリストをすべて見る →'),
    'tw': dict(k='分區指南',
               h='每個區域一頁，出發前的已查證清單',
               d='每頁列出該區地點、查證日期與地圖連結。免費、免登入。',
               t='夜間・雨天・一人吃飯・一早', all='全部 54 份清單 →'),
    'cn': dict(k='分区指南',
               h='每个区域一页，出发前的已核实清单',
               d='每页列出该区域地点、核实日期和地图链接。免费，无需登录。',
               t='夜间・雨天・一人吃饭・一早', all='全部 54 份清单 →'),
    'es': dict(k='Guías por zona',
               h='Una página por zona: la lista comprobada antes de salir',
               d='Cada página reúne los lugares de la zona, el día en que se comprobó cada uno y un enlace al mapa. Gratis y sin registro.',
               t='Noche, lluvia, solo, temprano', all='Las 54 listas →'),
}

START = '<!-- KTB-NEARLINKS:START'
END = '<!-- KTB-NEARLINKS:END -->'
ANCHOR = '<section class="card nbc" id="connect"'

PAGE_RE = re.compile(r'^https://koreatravelbible\.com/near/([^/]+)/([^/]+)/$')


def grp_label(data, lang, grp):
    """The area name in `lang`, without the reading gloss gen_pages keeps in titles."""
    key = {'ja': 'groupsJa', 'tw': 'groupsZh', 'cn': 'groupsCn'}.get(lang)
    label = grp
    if key:
        for city, m in (data.get(key) or {}).items():
            if isinstance(m, dict) and grp in m:
                label = m[grp]
                break
    return re.sub(r'\s*[（(][^）)]*[）)]', '', label).strip()


def slug(s):
    """The same slug gen_pages.py builds a path from ('Hongdae & Mapo' -> hongdae-mapo)."""
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def near_pages(data):
    """(city, grp) pairs from the current sitemap-pseo.xml, in the spots.json spelling.

    The sitemap carries slugs; the labels and the counts are keyed by the real name,
    so each slug is resolved back through spots.json before it is used.
    """
    known = {}
    for s in data['spots']:
        known[(slug(s['city']), slug(s['grp']))] = (s['city'], s['grp'])
    city_by_slug = {slug(s['city']): s['city'] for s in data['spots']}
    skip = {c['path'] for c in closures()} | {h['path'] for h in holidays()}
    with open(SITEMAP, encoding='utf-8') as f:
        xml = f.read()
    pairs = []
    for loc in re.findall(r'<loc>([^<]+)</loc>', xml):
        m = PAGE_RE.match(loc)
        if not m:
            continue
        if '/near/%s/%s/' % (m.group(1), m.group(2)) in skip:
            continue                       # a closing-day page, not an area
        # A night / rainy-day page has no group of its own in spots.json, so its
        # city is resolved from the slug alone and its group stays as generated.
        pair = known.get((m.group(1), m.group(2)),
                         (city_by_slug.get(m.group(1), m.group(1)), m.group(2)))
        if pair not in pairs:
            pairs.append(pair)
    return pairs


def closures():
    """The live closing-day pages, as written by gen_pages.py this morning."""
    try:
        with open(CLOSURE_INDEX, encoding='utf-8') as f:
            return json.load(f).get('pages') or []
    except (OSError, ValueError):
        return []


def holidays():
    """The live holiday pages (Christmas / New Year / Seollal), same run."""
    try:
        with open(HOLIDAY_INDEX, encoding='utf-8') as f:
            return json.load(f).get('pages') or []
    except (OSError, ValueError):
        return []


def counts(data):
    n = defaultdict(int)
    for s in data['spots']:
        n[(s['city'], s['grp'])] += 1
    return n


def block(lang, prefix, areas, themes, close_row, hol_row=None):
    """The marked block for one edition.

    `areas` is {city: [(grp, label)]}; `themes` is {city: [grp]}. The night and
    rainy-day pages sit at the end of their own city's row (dashed chip), because a
    chip that only said "Night" could belong to any of the three cities.
    """
    c = COPY[lang]
    rows = []
    for city in CITY_ORDER:
        if not areas.get(city):
            continue
        chips = ''.join('<a href="%s/near/%s/%s/">%s</a>'
                        % (prefix, slug(city), slug(grp), E(label))
                        for grp, label in areas[city])
        chips += ''.join('<a class="th" href="%s/near/%s/%s/">%s</a>'
                         % (prefix, slug(city), slug(grp), E(THEME[grp][lang]))
                         for grp in themes.get(city, []))
        rows.append('    <div class="nlg"><p class="nlc">%s</p><p class="nll">%s</p></div>'
                    % (CITY[lang][city], chips))
    # 2092 A안 (2026-12-12): the holiday and closing-day rows lead the block for
    # the 2-week discovery window (to 2026-12-26) — those page types are the ones
    # GSC has not observed at all, so they sit above the area chips, with a D-day
    # counted from holiday-pages.json's date (never hard-coded).
    def hol_label(pg):
        label = (CITY[lang].get(pg['city'], pg['city']) + ' · '
                 + pg['label'][lang].split(' · ')[0])
        try:
            day = datetime.date.fromisoformat(pg['date'])
        except (KeyError, ValueError):
            return label
        delta = (day - datetime.date.today()).days
        if delta < 0:
            return label
        return '%s · %s · %s' % (label, day.strftime('%m-%d'),
                                 'D-Day' if delta == 0 else 'D-%d' % delta)
    season_rows = []
    if hol_row:
        season_rows.append('    <div class="nlg"><p class="nlc">%s</p><p class="nll">%s</p></div>'
                    % (HOL_H[lang],
                       ''.join('<a class="cl" href="%s%s">%s</a>'
                               % (prefix, E(pg['path']), E(hol_label(pg)))
                               for pg in hol_row)))
    if close_row:
        season_rows.append('    <div class="nlg"><p class="nlc">%s</p><p class="nll">%s</p></div>'
                    % (CLOSE_H[lang],
                       ''.join('<a class="cl" href="%s%s">%s</a>'
                               % (prefix, E(pg['path']), E(pg['label'][lang]))
                               for pg in close_row)))
    rows = season_rows + rows
    rows.append('    <div class="nlg"><p class="nll"><a class="th" href="%s/near/">%s</a></p></div>'
                % (prefix, E(c['all'])))
    return '\n'.join([
        START + ' · generated by scripts/build_nearby_links.py from sitemap-pseo.xml + '
        'hub/data/spots.json — edit the generator, not this block -->',
        '<style>',
        '  /* KTB-NEARLINKS — the area guides under the spot list (2026-12-08) */',
        '  .nlink .nlk{font-size:12px;font-weight:800;letter-spacing:.02em;color:var(--warn);margin:0 0 3px}',
        '  .nlink h2{font-size:17.5px;line-height:1.3;margin:0 0 6px;display:block;letter-spacing:-.005em}',
        '  .nlink .nld{font-size:13.5px;line-height:1.5;color:var(--ink2);margin:0 0 11px}',
        '  .nlink .nlg{min-width:0;margin:0 0 9px}',
        '  .nlink .nlc{font-size:12.5px;font-weight:800;color:var(--ink3);margin:0 0 5px;letter-spacing:.02em}',
        '  .nlink .nll{display:flex;flex-wrap:wrap;gap:6px;margin:0;min-width:0}',
        '  .nlink .nll a{display:inline-block;max-width:100%;font-size:13px;font-weight:600;line-height:1.35;'
        'padding:5px 10px;border:1px solid #e6dac8;border-radius:999px;background:#fff;color:var(--ink);'
        'text-decoration:none;overflow-wrap:anywhere}',
        '  .nlink .nll a:active{background:#f5ebdc;border-color:#d9c8b0}',
        '  .nlink .nll a.th{border-style:dashed;color:var(--ink2);background:#fffdf8}',
        '  .nlink .nll a.cl{border-color:#d9c8b0;background:#fff6e9;color:#8a4b1e}',
        '  .nlink .nlg:last-child{margin-bottom:0}',
        '</style>',
        '<section class="card nlink" id="nearlinks" aria-labelledby="nlh">',
        '    <p class="nlk">%s</p>' % c['k'],
        '    <h2 id="nlh">%s</h2>' % c['h'],
        '    <p class="nld">%s</p>' % c['d'],
        '\n'.join(rows),
        '</section>',
        END,
    ]) + '\n'


def render(text, new):
    """Replace an existing marked block, or insert one before the #connect card."""
    i = text.find(START)
    if i != -1:
        j = text.find(END, i)
        if j == -1:
            raise SystemExit('marker start without end')
        tail = text[j + len(END):]
        if tail.startswith('\n'):
            tail = tail[1:]
        return text[:i] + new + tail
    k = text.find(ANCHOR)
    if k == -1:
        raise SystemExit('no #connect anchor to insert before')
    return text[:k] + new + '\n  ' + text[k:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    with open(SPOTS, encoding='utf-8') as f:
        data = json.load(f)
    n = counts(data)
    pages = near_pages(data)
    clos = closures()
    hols = holidays()

    # areas -> per city, biggest first (that is where a first-time visitor goes);
    # themes -> one row, each kept with its city for the URL.
    per_city = defaultdict(list)
    themes = []
    for city, grp in pages:
        if grp in THEMES:
            themes.append((grp, city))
        else:
            per_city[city].append(grp)
    for city in per_city:
        per_city[city].sort(key=lambda g: (-n[(city, g)], g))
    themes.sort(key=lambda t: (THEMES.index(t[0]), CITY_ORDER.index(t[1])
                               if t[1] in CITY_ORDER else 9))

    written, missing = [], []
    for lang, rel, prefix in EDITIONS:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            missing.append(rel)
            continue
        areas = {city: [(g, grp_label(data, lang, g)) for g in gs]
                 for city, gs in per_city.items()}
        by_theme = defaultdict(list)
        for grp, city in themes:
            by_theme[city].append(grp)
        new = block(lang, prefix, areas, by_theme, clos, hols)
        with open(path, encoding='utf-8') as f:
            old = f.read()
        out = render(old, new)
        if out != old:
            written.append(rel)
            if not a.dry_run:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(out)

    print(json.dumps({
        'area_pages': len([p for p in pages if p[1] not in THEMES]),
        'theme_pages': len(themes),
        'links_per_edition': len([p for p in pages]),
        'closure_links': len(clos),
        'holiday_links': len(hols),
        'by_city': {c: len(v) for c, v in per_city.items()},
        'editions': len(EDITIONS),
        'written': written,
        'missing_pages': missing,
    }, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
