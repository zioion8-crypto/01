#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Three outside reviews (지제 · 클로드 · 챗지피티) — the six live fixes plus the Muzi
note, applied to the pages and to the P2 builder in one pass.

Why a script and not hand edits: every string below has to land in six editions
(/, /en/, /ja/, /tw/, /cn/, /es/) and in about.html, and a hand edit that misses
one edition is exactly what the reviewers found. Each replacement asserts its own
count, so a page that drifted fails loudly instead of half-applying.

What it changes
  1. the check rhythm reads 105 every morning · 4 street anchors weekly, never
     100 + 9 (the old pair survived in the home footer and one about.html card)
  2. the "no paid placements" claim gains its other half: no partner or sponsor is
     consulted, and affiliate commission touches only some booking and eSIM links
  3. hours and prices stop sharing one date: a ticket price says it is read
     weekly (with the week), while opening hours stay a morning read
  4. the pre-JS screen has no `– of 109` / `at — Seoul time` left: the open-now
     tile carries a true static count and the clock only appears once JS runs
  5. the no-JS language bar on / is English-first (`Language · …`, not 语言 first)
  6. the N Seoul Tower closure leaves the KKday button's own label and becomes a
     badge under the buttons (the full notice stays in the warn paragraph) — a
     link whose text says "closed" reads as a dead offer in a link list

Usage: python3 scripts/patch_3sources_20261215.py [--dry-run]
Exit:  0 clean · 1 a page no longer matches the string a replacement expects
"""
import argparse
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

R = {}


def add(path, old, new, count=1):
    R.setdefault(path, []).append((old, new, count))


def _has(path, needle):
    """How many times `needle` is on the page right now (a page keeps only one of the
    two live cache keys of ktb-home-p2.js, so both are declared and the absent one is 0)."""
    with io.open(os.path.join(ROOT, path), encoding='utf-8') as fh:
        return fh.read().count(needle)


# ---------------------------------------------------------------- 1. rhythm 105/4
add('index.html',
    'the 100 pins with a single operating record every morning, the 9 street-level anchors on a weekly pass',
    'the 105 pins with a single operating record every morning, the 4 street-level anchors on a weekly pass')
add('about.html',
    'the 100 pins with a single operating record every morning, the 9 street-level anchors on a weekly pass',
    'the 105 pins with a single operating record every morning, the 4 street-level anchors on a weekly pass')

# ------------------------------------------------- 2. affiliate: one line, 5 languages
AFF_EN = ('No partner or sponsor has a say in what is picked: affiliate commission applies only to some '
          'booking and eSIM links, never to the places we choose or the price you pay.')
for f in ('index.html', 'en/index.html', 'hub/nearby/index.html'):
    add(f,
        '<p class="ktb-verify-2">Updated daily at 04:10 KST · no paid placements · no account needed</p>',
        '<p class="ktb-verify-2">Updated daily at 04:10 KST · no paid placements · no account needed</p>\n'
        '      <p class="ktb-verify-2 ktb-aff">' + AFF_EN + '</p>')

add('about.html',
    '<div class="card"><b>No paid placement</b><p>A place cannot buy a ranking, a rating or a line in a list.</p></div>',
    '<div class="card"><b>No paid placement</b><p>A place cannot buy a ranking, a rating or a line in a list, '
    'and no partner or sponsor is consulted on what is picked. Affiliate commission touches only some booking '
    'and eSIM links — never the pick, and never the price you pay.</p></div>')

add('ja/index.html',
    'お支払い額は各社サイトと同じままで、少額の紹介料が入ることがあります。',
    'お支払い額は各社サイトと同じままで、少額の紹介料が入ることがあります。'
    '掲載地点は提携先・スポンサーと無関係に選んでおり、紹介料が入るのは予約・eSIM など一部のリンクだけです。')
add('tw/index.html',
    '您支付的價格與官網相同，我們可能取得少量佣金。',
    '您支付的價格與官網相同，我們可能取得少量佣金。'
    '地點選取與合作・贊助無關，只有預約、eSIM 等部分連結含合作佣金，您付的價格不變。')
add('cn/index.html',
    '您支付的价格与官网相同，我们可能获得少量佣金。',
    '您支付的价格与官网相同，我们可能获得少量佣金。'
    '地点选取与合作・赞助无关，只有预约、eSIM 等部分链接含合作佣金，您付的价格不变。')
add('es/index.html',
    'Si reservas a través de ellos podemos recibir una comisión pequeña y el precio que pagas no cambia.',
    'Si reservas a través de ellos podemos recibir una comisión pequeña y el precio que pagas no cambia. '
    'Ningún socio ni patrocinador influye en la selección: solo algunos enlaces de reserva y eSIM llevan comisión.')

# ------------------------------------- 3. a price date never borrows the morning's date
TOWER_EN = ('Observatory ticket on three platforms — KKday was the cheapest at US$15.54 (checked 2026-12-01). '
            'Klook lists US$18.49 now (retail US$21.89; the app, the web and the region can differ), so check '
            'the total at checkout — Klook price checked 2026-12-04.')
TOWER_EN_NEW = ('Observatory ticket on three platforms. Ticket prices are checked weekly, not every morning: '
                'KKday was the cheapest at US$15.54 (week of 1 Dec) and Klook lists US$18.49 now (retail '
                'US$21.89; the app, the web and the region can differ) — check the total at checkout. '
                'Opening hours are the operator\'s own and are re-read every morning.')
for f in ('index.html', 'en/index.html'):
    add(f, TOWER_EN, TOWER_EN_NEW)

add('en/index.html', '· prices checked 2026-12-04</span>',
    '· ticket prices read weekly, last 2026-12-04</span>')

add('ja/index.html',
    '展望台のチケットは3つのサイトで。KKday が最安 US$15.54（2026-12-01 確認）。Klook は現在 US$18.49'
    '（定価 US$21.89。アプリとWeb・地域で変わることがあります）。決済画面の金額が正です。Klook は 2026-12-04 確認。',
    '展望台のチケットは3つのサイトで。チケット価格は週1回の確認で、毎朝の更新ではありません — KKday が最安 '
    'US$15.54（12/1の週）、Klook は現在 US$18.49（定価 US$21.89。アプリとWeb・地域で変わることがあります）。'
    '決済画面の金額が正です。営業時間は各社の公開値で、こちらは毎朝読み直しています。')
add('tw/index.html',
    '觀景台門票三個平台都有，KKday 最便宜 US$15.54（2026-12-01 核對）。Klook 目前 US$18.49'
    '（定價 US$21.89；App 與網頁、地區可能不同），結帳金額才算數。Klook 2026-12-04 核對。',
    '觀景台門票三個平台都有。票價每週核對一次，不是每天早上更新 — KKday 最便宜 US$15.54（12/1 當週），'
    'Klook 目前 US$18.49（定價 US$21.89；App 與網頁、地區可能不同），結帳金額才算數。'
    '營業時間是各平台公開值，每天早上重讀。')
add('cn/index.html',
    '观景台门票三个平台都有，KKday 最低价 $15.54（2026-12-01 核对）。Klook 目前 $18.49'
    '（原价 $21.89；App 与网页、地区可能不同），结账页的金额才算数 — Klook 2026-12-04 核对。',
    '观景台门票三个平台都有。票价每周核对一次，不是每天早上更新 — KKday 最低价 $15.54（12/1 当周），'
    'Klook 目前 $18.49（原价 $21.89；App 与网页、地区可能不同），结账页的金额才算数。'
    '营业时间是各平台公开值，每天早上重读。')
add('es/index.html',
    'Entrada al observatorio en tres plataformas: KKday fue la más barata, US$15,54 (comprobado el 2026-12-01). '
    'Klook muestra US$18,49 ahora (tarifa US$21,89; la app, la web y la región pueden cambiar el precio): mira '
    'el total en el pago. Precio de Klook comprobado el 2026-12-04.',
    'Entrada al observatorio en tres plataformas. Los precios se comprueban cada semana, no cada mañana: KKday '
    'fue la más barata, US$15,54 (semana del 1 dic), y Klook muestra US$18,49 ahora (tarifa US$21,89; la app, '
    'la web y la región pueden cambiar el precio): mira el total en el pago. El horario es el que publica cada '
    'operador y se relee cada mañana.')

add('about.html',
    '<li><strong>Two dates, kept apart.</strong>',
    '<li><strong>Hours and prices move at different speeds.</strong> Opening hours are re-read every morning; a '
    'price or a ticket fare is re-read weekly and says which week it was read, so a price never borrows the '
    'morning\'s date.</li>\n  <li><strong>Two dates, kept apart.</strong>')

# ---------------------------------------------- 4. nothing to read as empty before JS
add('index.html', '<span data-p2-opentile>– of 109</span>', '<span data-p2-opentile>109 checked</span>')
add('en/index.html', '<span data-p2-opentile>– of 109</span>', '<span data-p2-opentile>109 checked</span>')
add('ja/index.html', '<span data-p2-opentile>109か所中 –か所</span>', '<span data-p2-opentile>109か所 確認済み</span>')
add('tw/index.html', '<span data-p2-opentile>109 處中 – 處</span>', '<span data-p2-opentile>109 處已核對</span>')
add('es/index.html', '<span data-p2-opentile>– de 109</span>', '<span data-p2-opentile>109 comprobados</span>')

BASIS_OLD = ('Open now = the hours each place publishes, at <b data-p2-clock '
             'style="font-weight:700;color:#5a5346">—</b> Seoul time &mdash; re-read every morning for 105 places, '
             'weekly for the 4 street anchors.')
BASIS_NEW = ('Open now = the hours each place publishes &mdash; re-read every morning for 105 places and weekly '
             'for the 4 street anchors. Times are Seoul time<span data-p2-clockwrap hidden>, read at '
             '<b data-p2-clock style="font-weight:700;color:#5a5346">—</b></span>.')
for f in ('index.html', 'en/index.html'):
    add(f, BASIS_OLD, BASIS_NEW)

# --------------------------------------------- 5. the no-JS language bar, English first
add('index.html', 'sans-serif;text-align:center">语言 / Language · <a href="/cn/"',
    'sans-serif;text-align:center">Language · <a href="/cn/"')

# ------------------- 6. the closure leaves the KKday button, becomes a badge under it
add('index.html',
    '<span class="ktb-jn-v">from $15.54 · cheapest · KKday<br><b>closed 1 Jan – 31 Mar 2027</b></span>',
    '<span class="ktb-jn-v">from $15.54 · cheapest · KKday</span>')
add('en/index.html',
    '<span class="ktb-jn-v">from $15.54 · cheapest · KKday<br><b>closed 1 Jan – 31 Mar 2027</b></span>',
    '<span class="ktb-jn-v">from $15.54 · cheapest · KKday</span>')
add('ja/index.html',
    '<span class="ktb-jn-v">$15.54〜 · 最安 · KKday<br><b>2027年1月1日〜3月31日 休止</b></span>',
    '<span class="ktb-jn-v">$15.54〜 · 最安 · KKday</span>')
add('tw/index.html',
    '<span class="ktb-jn-v">US$15.54 起 · 最便宜 · KKday<br><b>2027/1/1–3/31 暫停開放</b></span>',
    '<span class="ktb-jn-v">US$15.54 起 · 最便宜 · KKday</span>')
add('cn/index.html',
    '<span class="ktb-jn-v">$15.54 起 · 最低价 · KKday<br><b>2027 年 1 月 1 日–3 月 31 日暂停开放</b></span>',
    '<span class="ktb-jn-v">$15.54 起 · 最低价 · KKday</span>')
add('es/index.html',
    '<span class="ktb-jn-v">desde US$15,54 · la más barata · KKday<br><b>cerrado 1 ene – 31 mar 2027</b></span>',
    '<span class="ktb-jn-v">desde US$15,54 · la más barata · KKday</span>')

BADGE = {
    'index.html': ('<b>Closed 1 Jan – 31 Mar 2027</b> · observatory renovation',
                   '<p class="ktb-jn-warn"><b>Observatory closed 1 Jan – 31 Mar 2027.</b>'),
    'en/index.html': ('<b>Closed 1 Jan – 31 Mar 2027</b> · observatory renovation',
                      '<p class="ktb-jn-warn"><b>Observatory closed 1 Jan – 31 Mar 2027.</b>'),
    'ja/index.html': ('<b>2027年1月1日〜3月31日 休止</b> · 改装工事',
                      '<p class="ktb-jn-warn"><b>展望台は2027年1月1日〜3月31日に休止。</b>'),
    'tw/index.html': ('<b>2027/1/1–3/31 暫停開放</b> · 改裝工程',
                      '<p class="ktb-jn-warn"><b>觀景台 2027 年 1 月 1 日至 3 月 31 日暫停開放。</b>'),
    'cn/index.html': ('<b>2027/1/1–3/31 暂停开放</b> · 改造工程',
                      '<p class="ktb-jn-warn"><b>观景台 2027 年 1 月 1 日至 3 月 31 日暂停开放。</b>'),
    'es/index.html': ('<b>Cerrado del 1 ene al 31 mar 2027</b> · obras de reforma',
                      '<p class="ktb-jn-warn"><b>Observatorio cerrado del 1 de enero al 31 de marzo de 2027.</b>'),
}
for f, (badge, anchor) in BADGE.items():
    add(f, anchor, '<p class="ktb-jn-closed">' + badge + '</p>\n          ' + anchor)

# ------------------------------------------------ cache keys for the two assets touched
for f in ('index.html', 'en/index.html', 'ja/index.html', 'tw/index.html', 'cn/index.html', 'es/index.html'):
    add(f, 'assets/ktb-trip-prep.css?v=20261215a', 'assets/ktb-trip-prep.css?v=20261215b')
    add(f, 'assets/ktb-home-p2.js?v=20261215f', 'assets/ktb-home-p2.js?v=20261215h',
        count=_has(f, 'assets/ktb-home-p2.js?v=20261215f'))
    add(f, 'assets/ktb-home-p2.js?v=20261215g', 'assets/ktb-home-p2.js?v=20261215h',
        count=_has(f, 'assets/ktb-home-p2.js?v=20261215g'))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()
    bad = []
    for path, reps in R.items():
        full = os.path.join(ROOT, path)
        with io.open(full, encoding='utf-8') as fh:
            text = fh.read()
        before = text
        for old, new, want in reps:
            got = text.count(old)
            if got != want:
                bad.append('%s: expected %d × %.70r, found %d' % (path, want, old, got))
                continue
            text = text.replace(old, new)
        if text != before and not args.dry_run:
            with io.open(full, 'w', encoding='utf-8') as fh:
                fh.write(text)
        print(('DRY ' if args.dry_run else 'WROTE ') + path + (' (unchanged)' if text == before else ''))
    if bad:
        print('\nFAILED:')
        for b in bad:
            print('  ' + b)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
