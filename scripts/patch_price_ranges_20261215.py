#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Partner prices stop pretending to be exact (2026-12-15).

Every affiliate platform price on the six homes and on /hub/booking/ was written
to the cent — `$1.59`, `$8.69`, `US$15.54`, `US$18.49`, `US$21.89`. Those cents
are a screenshot of one currency, one day and one promotion on a partner site
that reprices itself; on our page they read as a price we promise, and they are
wrong by the next morning. The official won prices (AREX ₩13,000, the all-stop
₩4,750, the tower booth ₩29,000) are the operator's own and stay as they are.

What replaces them: a range that matches what the platforms actually quote, and
one plain sentence per section saying the partner side moves and the checkout
total is the price.

  data eSIM            ~$3–5 (days and data change it)
  eSIM with 010 + counter pickup   ~$11–14 (CN: LG U+ product)
  AREX Express online  ~$8–9 against ₩13,000 at the counter
  N Seoul Tower        ~$15–22 against ₩29,000 at the booth (≈30% off at best)

Files
  index.html · en/ · ja/ · tw/ · cn/ · es/     the six homes (hand-authored HTML)
  hub/lang.js                                  jn.esim.cs / jn.esim.v — the same
                                               two strings the homes swap in on
                                               load, so leaving them would put
                                               the cents straight back
  scripts/booking_text.py                      the five-language card copy behind
                                               /hub/booking/ (build_booking.py
                                               regenerates all five pages)
  scripts/patch_persona5_20261215.py           the CN eSIM explainer line it writes
  scripts/patch_3sources_20261215.py           the tower paragraph it writes

Usage:  python3 scripts/patch_price_ranges_20261215.py [--dry-run]
Exit:   0 clean · 1 a page no longer holds the string a replacement expects,
        or a decimal dollar price survived somewhere it should not have
"""
import argparse
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = {}


def add(path, old, new, count=1):
    R.setdefault(path, []).append((old, new, count))


# ------------------------------------------------------------------ the six homes
# 1. the one sentence per section: partner prices move, the checkout total is the price
AFF_EN = ('<p class="ktb-tp-aff">Partner links in this section: we may earn a small commission, and '
          'you pay the same price as on the partner\'s own site.')
AFF_EN_NEW = (AFF_EN + ' Partner prices move with the currency, the date and the promotion, so the '
              'figures below are a range — the total at checkout is the price.</p>')
add('index.html', AFF_EN + '</p>', AFF_EN_NEW)
add('en/index.html', AFF_EN + '</p>', AFF_EN_NEW)
add('ja/index.html',
    '<p class="ktb-tp-aff">このセクションのリンクはアフィリエイトです。少額の紹介料が入る場合がありますが、'
    'お支払い額は各社サイトと同じです。</p>',
    '<p class="ktb-tp-aff">このセクションのリンクはアフィリエイトです。少額の紹介料が入る場合がありますが、'
    'お支払い額は各社サイトと同じです。提携先の価格は通貨・日付・キャンペーンで動くため、'
    '以下の数字は目安の範囲です — 最終金額は決済画面で確認してください。</p>')
add('tw/index.html',
    '<p class="ktb-tp-aff">本區塊含聯盟連結：我們可能取得少量佣金，您支付的價格與平台官網相同。</p>',
    '<p class="ktb-tp-aff">本區塊含聯盟連結：我們可能取得少量佣金，您支付的價格與平台官網相同。'
    '平台價格會隨幣別、日期與活動變動，下方數字是範圍，最終金額以結帳頁為準。</p>')
add('cn/index.html',
    '<p class="ktb-tp-aff">本区块含联盟链接：我们可能获得少量佣金，您支付的价格与平台官网相同。</p>',
    '<p class="ktb-tp-aff">本区块含联盟链接：我们可能获得少量佣金，您支付的价格与平台官网相同。'
    '平台价格会随币种、日期与活动变动，下方数字是范围，最终金额以结账页为准。</p>')
add('es/index.html',
    '<p class="ktb-tp-aff">Esta sección incluye enlaces de afiliado: podemos recibir una pequeña comisión '
    'y pagas el mismo precio que en la web del socio.</p>',
    '<p class="ktb-tp-aff">Esta sección incluye enlaces de afiliado: podemos recibir una pequeña comisión '
    'y pagas el mismo precio que en la web del socio. Los precios del socio se mueven con la moneda, '
    'la fecha y la promoción, así que las cifras de abajo son un rango: el total en el pago es el precio.</p>')

# 2. the hero ticker (data eSIM · AREX) — / has it, /en/ opens straight into the trip
add('index.html', '<small>from $1.59 · data only · Klook</small>', '<small>~$3–5 · data only · Klook</small>')
add('index.html', '<small>AREX express · from $8.69 · Klook</small>', '<small>AREX express · ~$8–9 · Klook</small>')
add('ja/index.html', '<small>$1.59〜 · データ専用 · Klook</small>', '<small>約$3〜5 · データ専用 · Klook</small>')
add('ja/index.html', '<small>$8.69〜 · 4.8★ · Klook</small>', '<small>約$8〜9 · 4.8★ · Klook</small>')
add('tw/index.html', '<small>US$1.59 起 · 純流量 · Klook</small>', '<small>約 US$3–5 · 純流量 · Klook</small>')
add('tw/index.html', '<small>US$8.69 起 · 4.8★ · Klook</small>', '<small>約 US$8–9 · 4.8★ · Klook</small>')
add('cn/index.html', '<small>$1.59 起 · 纯流量 · Klook</small>', '<small>约 $3–5 · 纯流量 · Klook</small>')
add('cn/index.html', '<small>$8.69 起 · 4.8★ · Klook</small>', '<small>约 $8–9 · 4.8★ · Klook</small>')
add('es/index.html', '<small>desde US$1,59 · solo datos · Klook</small>', '<small>unos US$3–5 · solo datos · Klook</small>')
add('es/index.html', '<small>desde US$8,69 · 4,8★ · Klook</small>', '<small>unos US$8–9 · 4,8★ · Klook</small>')

# 3. AREX Express — the three platforms, one range
for f in ('index.html', 'en/index.html'):
    add(f, '<span class="ktb-jn-v">from $8.69 · 4.8★ · Klook</span>',
        '<span class="ktb-jn-v">~$8–9 vs ₩13,000 · 4.8★ · Klook</span>')
    add(f, '<span class="ktb-jn-v">from $8.60 · 4.8★ · KKday</span>',
        '<span class="ktb-jn-v">~$8–9 · 4.8★ · KKday</span>')
    add(f, '<span class="ktb-jn-v">from $8.63 · 4.8★ · Trip.com</span>',
        '<span class="ktb-jn-v">~$8–9 · 4.8★ · Trip.com</span>')
add('ja/index.html', '<span class="ktb-jn-v">$8.69〜 · 4.8★ · Klook</span>',
    '<span class="ktb-jn-v">約$8〜9 · 窓口₩13,000 · 4.8★ · Klook</span>')
add('ja/index.html', '<span class="ktb-jn-v">$8.60〜 · 4.8★ · KKday</span>',
    '<span class="ktb-jn-v">約$8〜9 · 4.8★ · KKday</span>')
add('ja/index.html', '<span class="ktb-jn-v">$8.63〜 · 4.8★ · Trip.com</span>',
    '<span class="ktb-jn-v">約$8〜9 · 4.8★ · Trip.com</span>')
add('tw/index.html', '<span class="ktb-jn-v">US$8.69 起 · 4.8★ · Klook</span>',
    '<span class="ktb-jn-v">約 US$8–9 · 窗口 ₩13,000 · 4.8★ · Klook</span>')
add('tw/index.html', '<span class="ktb-jn-v">US$8.60 起 · 4.8★ · KKday</span>',
    '<span class="ktb-jn-v">約 US$8–9 · 4.8★ · KKday</span>')
add('tw/index.html', '<span class="ktb-jn-v">US$8.63 起 · 4.8★ · Trip.com</span>',
    '<span class="ktb-jn-v">約 US$8–9 · 4.8★ · Trip.com</span>')
add('cn/index.html', '<span class="ktb-jn-v">$8.69 起 · 4.8★ · Klook</span>',
    '<span class="ktb-jn-v">约 $8–9 · 现场 ₩13,000 · 4.8★ · Klook</span>')
add('cn/index.html', '<span class="ktb-jn-v">$8.60 起 · 4.8★ · KKday</span>',
    '<span class="ktb-jn-v">约 $8–9 · 4.8★ · KKday</span>')
add('cn/index.html', '<span class="ktb-jn-v">$8.63 起 · 4.8★ · Trip.com（英文界面）</span>',
    '<span class="ktb-jn-v">约 $8–9 · 4.8★ · Trip.com（英文界面）</span>')
add('es/index.html', '<span class="ktb-jn-v">desde US$8,69 · 4,8★ · Klook</span>',
    '<span class="ktb-jn-v">unos US$8–9 · taquilla ₩13.000 · 4,8★ · Klook</span>')
add('es/index.html', '<span class="ktb-jn-v">desde US$8,60 · 4,8★ · KKday</span>',
    '<span class="ktb-jn-v">unos US$8–9 · 4,8★ · KKday</span>')
add('es/index.html', '<span class="ktb-jn-v">desde US$8,63 · 4,8★ · Trip.com</span>',
    '<span class="ktb-jn-v">unos US$8–9 · 4,8★ · Trip.com</span>')

# 4. eSIM — the card copy and the two buttons
ESIM_EN_OLD = ('No SIM shop, no queue. Klook\'s $1.59 plan is data only. KKday\'s SKT eSIM is data '
               'from $4.19; the Korean 010 number for SMS and restaurant queues only comes with a '
               '2-day plan or longer, from $7.73.')
ESIM_EN_NEW = ('No SIM shop, no queue. Klook\'s data-only eSIM runs about $3–5, depending on days and '
               'data. KKday\'s SKT eSIM is data-only from about $4; the Korean 010 number for SMS and '
               'restaurant queues comes only with a 2-day plan or longer, from about $8.')
add('index.html', '<p class="ktb-jn-cs" data-i18n="jn.esim.cs">' + ESIM_EN_OLD + '</p>',
    '<p class="ktb-jn-cs" data-i18n="jn.esim.cs">' + ESIM_EN_NEW + '</p>')
add('en/index.html', '<p class="ktb-jn-cs">' + ESIM_EN_OLD + '</p>',
    '<p class="ktb-jn-cs">' + ESIM_EN_NEW + '</p>')
for f in ('index.html', 'en/index.html'):
    add(f, '<span class="ktb-jn-v">from $1.59 · data only · Klook</span>',
        '<span class="ktb-jn-v">~$3–5 · data only · Klook</span>')
add('index.html',
    '<span class="ktb-jn-v" data-i18n="jn.esim.v">data $4.19 · 010 $7.73 (2 days+) · KKday</span>',
    '<span class="ktb-jn-v" data-i18n="jn.esim.v">data ~$4 · 010 ~$8 (2 days+) · KKday</span>')
add('en/index.html',
    '<span class="ktb-jn-v">data $4.19 · 010 $7.73 (2 days+) · KKday</span>',
    '<span class="ktb-jn-v">data ~$4 · 010 ~$8 (2 days+) · KKday</span>')

ESIM_JA_OLD = ('SIMショップにも行列にも寄りません。Klook の $1.59 はデータ専用。KKday の SKT eSIM は'
               'データ $4.19 からで、SMS と飲食店の順番待ちに使える 010 番号は 2 日以上のプランから'
               '（$7.73〜）です。')
ESIM_JA_NEW = ('SIMショップにも行列にも寄りません。Klook のデータ専用 eSIM は日数と容量で約$3〜5。'
               'KKday の SKT eSIM はデータのみが約$4からで、SMS と飲食店の順番待ちに使える 010 番号は'
               '2 日以上のプランから（約$8〜）です。')
add('ja/index.html', ESIM_JA_OLD, ESIM_JA_NEW)
add('ja/index.html', '<span class="ktb-jn-v">$1.59〜 · データ専用 · Klook</span>',
    '<span class="ktb-jn-v">約$3〜5 · データ専用 · Klook</span>')
add('ja/index.html', '<span class="ktb-jn-v">データ $4.19〜 · 010付き $7.73〜 · KKday</span>',
    '<span class="ktb-jn-v">データ 約$4〜 · 010付き 約$8〜 · KKday</span>')

ESIM_TW_OLD = ('不用找 SIM 卡店、不用排隊。Klook 的 $1.59 是純流量。KKday 的 SKT eSIM 流量 $4.19 起，'
               '可收簡訊、訂餐廳候位的韓國 010 門號只有 2 天以上的方案才有（$7.73 起）。')
ESIM_TW_NEW = ('不用找 SIM 卡店、不用排隊。Klook 的純流量 eSIM 依天數與流量約 US$3–5。'
               'KKday 的 SKT eSIM 純流量約 US$4 起，可收簡訊、訂餐廳候位的韓國 010 門號'
               '只有 2 天以上的方案才有（約 US$8 起）。')
add('tw/index.html', ESIM_TW_OLD, ESIM_TW_NEW)
add('tw/index.html', '<span class="ktb-jn-v">US$1.59 起 · 純流量 · Klook</span>',
    '<span class="ktb-jn-v">約 US$3–5 · 純流量 · Klook</span>')
add('tw/index.html', '<span class="ktb-jn-v">US$4.19 起 · 010 門號 US$7.73 起 · KKday</span>',
    '<span class="ktb-jn-v">純流量 約 US$4 起 · 010 門號 約 US$8 起 · KKday</span>')

ESIM_CN_OLD = ('不用找 SIM 卡店、不用排队。Klook 的 $1.59 是纯流量。KKday 这一款是 LG U+ 纯流量 eSIM：'
               '原价 $4.91，现在 85 折 $4.17，扫凭证上的 QR 码即可开通；同一商品页另有含 010 韩国号码的'
               '方案，要在 LG U+ 机场柜台领取并现场登记，原价 $13.58，85 折 $11.55 起。')
ESIM_CN_NEW = ('不用找 SIM 卡店、不用排队。Klook 的纯流量 eSIM 按天数与流量约 $3–5。'
               'KKday 这一款是 LG U+ 纯流量 eSIM，折后约 $4 起，扫凭证上的 QR 码即可开通；'
               '同一商品页另有含 010 韩国号码的方案，要在 LG U+ 机场柜台领取并现场登记，'
               '折后约 $11–14 起。')
add('cn/index.html', ESIM_CN_OLD, ESIM_CN_NEW)
add('cn/index.html', '<span class="ktb-jn-v">$1.59 起 · 纯流量 · Klook</span>',
    '<span class="ktb-jn-v">约 $3–5 · 纯流量 · Klook</span>')
add('cn/index.html', '<span class="ktb-jn-v">LG U+ 纯流量 eSIM · 原价 $4.91（85 折 $4.17）· KKday</span>',
    '<span class="ktb-jn-v">LG U+ 纯流量 eSIM · 约 $4 起（85 折）· KKday</span>')
add('cn/index.html',
    '<b>为什么价格和英文版写的 $1.59 不一样？</b> 不是同一件商品：$1.59 是 Klook 那档纯流量卡'
    '（不含韩国号码，价格随天数与流量变）；这里标的是 LG U+ 无限流量 eSIM，$4.17 起、扫 QR 码开通，'
    '含 010 号码的方案要在 LG U+ 机场柜台领取、$11.55 起。',
    '<b>为什么价格和英文版写的区间不一样？</b> 不是同一件商品：英文版那档是 Klook 的纯流量卡'
    '（不含韩国号码，价格随天数与流量变，约 $3–5）；这里标的是 LG U+ 无限流量 eSIM，约 $4 起、'
    '扫 QR 码开通，含 010 号码的方案要在 LG U+ 机场柜台领取、约 $11–14 起。')

ESIM_ES_OLD = ('Sin tienda de SIM ni cola. La eSIM de Klook (US$1,59) es solo datos. En KKday la eSIM '
               'SKT empieza en US$4,19 y el número coreano 010 (SMS y colas de los restaurantes) solo '
               'viene con 2 días o más, desde US$7,73.')
ESIM_ES_NEW = ('Sin tienda de SIM ni cola. La eSIM de solo datos de Klook cuesta unos US$3–5 según los '
               'días y los datos. En KKday la eSIM SKT empieza en unos US$4 (solo datos); el número '
               'coreano 010 (SMS y colas de los restaurantes) solo viene con 2 días o más, desde unos US$8.')
add('es/index.html', ESIM_ES_OLD, ESIM_ES_NEW)
add('es/index.html', '<span class="ktb-jn-v">desde US$1,59 · solo datos · Klook</span>',
    '<span class="ktb-jn-v">unos US$3–5 · solo datos · Klook</span>')
add('es/index.html', '<span class="ktb-jn-v">datos desde US$4,19 · 010 desde US$7,73 · KKday</span>',
    '<span class="ktb-jn-v">datos unos US$4 · 010 unos US$8 · KKday</span>')

# 5. N Seoul Tower — booth ₩29,000 is the anchor, the platforms are ~$15–22
TOWER_EN_OLD = ('Observatory ticket on three platforms. Ticket prices are checked weekly, not every '
                'morning: KKday was the cheapest at US$15.54 (week of 1 Dec) and Klook lists US$18.49 '
                'now (retail US$21.89; the app, the web and the region can differ) — check the total '
                'at checkout. Opening hours are the operator\'s own and are re-read every morning.')
TOWER_EN_NEW = ('Observatory ticket on three platforms: about $15–22 online against ₩29,000 at the '
                'booth, so roughly 30% off at the best. Ticket prices are read weekly, not every '
                'morning, and move with the currency, the date and the promotion — the total at '
                'checkout is the price. Opening hours are the operator\'s own and are re-read every '
                'morning.')
for f in ('index.html', 'en/index.html'):
    add(f, TOWER_EN_OLD, TOWER_EN_NEW)
    add(f, '<span class="ktb-jn-v">US$18.49 · 4.6★ · Klook</span>',
        '<span class="ktb-jn-v">~$15–22 · 4.6★ · Klook</span>')
    add(f, '<span class="ktb-jn-v">from $15.54 · cheapest · KKday</span>',
        '<span class="ktb-jn-v">~$15–22 · cheapest · KKday</span>')
add('en/index.html', '<div class="p">from US$8.69 · checked 2026-12-04</div>',
    '<div class="p">~$8–9 · checked 2026-12-04</div>')

TOWER_JA_OLD = ('展望台のチケットは3つのサイトで。チケット価格は週1回の確認で、毎朝の更新ではありません — '
                'KKday が最安 US$15.54（12/1の週）、Klook は現在 US$18.49（定価 US$21.89。'
                'アプリとWeb・地域で変わることがあります）。決済画面の金額が正です。'
                '営業時間は各社の公開値で、こちらは毎朝読み直しています。')
TOWER_JA_NEW = ('展望台のチケットは3つのサイトで、窓口₩29,000 に対してオンラインはおよそ$15〜22'
                '（最大で約30%安）。価格は週1回の確認で、毎朝の更新ではありません。'
                '通貨・日付・キャンペーンで動くので、決済画面の金額が正です。'
                '営業時間は各社の公開値で、こちらは毎朝読み直しています。')
add('ja/index.html', TOWER_JA_OLD, TOWER_JA_NEW)
add('ja/index.html', '<span class="ktb-jn-v">$18.49 · 4.6★ · Klook</span>',
    '<span class="ktb-jn-v">約$15〜22 · 4.6★ · Klook</span>')
add('ja/index.html', '<span class="ktb-jn-v">$15.54〜 · 最安 · KKday</span>',
    '<span class="ktb-jn-v">約$15〜22 · 最安 · KKday</span>')
add('ja/index.html', '<div class="p">US$8.69〜（2026-12-04 確認）</div>',
    '<div class="p">約$8〜9（2026-12-04 確認）</div>')

TOWER_TW_OLD = ('觀景台門票三個平台都有。票價每週核對一次，不是每天早上更新 — KKday 最便宜 US$15.54'
                '（12/1 當週），Klook 目前 US$18.49（定價 US$21.89；App 與網頁、地區可能不同），'
                '結帳金額才算數。營業時間是各平台公開值，每天早上重讀。')
TOWER_TW_NEW = ('觀景台門票三個平台都有：窗口 ₩29,000，線上大約 US$15–22（最多約 30% 折扣）。'
                '票價每週核對一次，不是每天早上更新，會隨幣別、日期與活動變動，結帳金額才算數。'
                '營業時間是各平台公開值，每天早上重讀。')
add('tw/index.html', TOWER_TW_OLD, TOWER_TW_NEW)
add('tw/index.html', '<span class="ktb-jn-v">US$18.49 · 4.6★ · Klook</span>',
    '<span class="ktb-jn-v">約 US$15–22 · 4.6★ · Klook</span>')
add('tw/index.html', '<span class="ktb-jn-v">US$15.54 起 · 最便宜 · KKday</span>',
    '<span class="ktb-jn-v">約 US$15–22 · 最便宜 · KKday</span>')
add('tw/index.html', '<div class="p">US$8.69 起 · 2026-12-04 核對</div>',
    '<div class="p">約 US$8–9 · 2026-12-04 核對</div>')

TOWER_CN_OLD = ('观景台门票三个平台都有。票价每周核对一次，不是每天早上更新 — KKday 最低价 $15.54'
                '（12/1 当周），Klook 目前 $18.49（原价 $21.89；App 与网页、地区可能不同），'
                '结账页的金额才算数。营业时间是各平台公开值，每天早上重读。')
TOWER_CN_NEW = ('观景台门票三个平台都有：现场 ₩29,000，线上大约 $15–22（最多约 30% 折扣）。'
                '票价每周核对一次，不是每天早上更新，会随币种、日期与活动变动，结账页的金额才算数。'
                '营业时间是各平台公开值，每天早上重读。')
add('cn/index.html', TOWER_CN_OLD, TOWER_CN_NEW)
add('cn/index.html', '<span class="ktb-jn-v">$18.49 · 4.6★ · Klook</span>',
    '<span class="ktb-jn-v">约 $15–22 · 4.6★ · Klook</span>')
add('cn/index.html', '<span class="ktb-jn-v">$15.54 起 · 最低价 · KKday</span>',
    '<span class="ktb-jn-v">约 $15–22 · 最低价 · KKday</span>')

TOWER_ES_OLD = ('Entrada al observatorio en tres plataformas. Los precios se comprueban cada semana, no '
                'cada mañana: KKday fue la más barata, US$15,54 (semana del 1 dic), y Klook muestra '
                'US$18,49 ahora (tarifa US$21,89; la app, la web y la región pueden cambiar el precio): '
                'mira el total en el pago. El horario es el que publica cada operador y se relee cada '
                'mañana.')
TOWER_ES_NEW = ('Entrada al observatorio en tres plataformas: unos US$15–22 en línea frente a ₩29.000 '
                'en taquilla (hasta un 30% menos). Los precios se comprueban cada semana, no cada '
                'mañana, y se mueven con la moneda, la fecha y la promoción: el total en el pago es el '
                'precio. El horario es el que publica cada operador y se relee cada mañana.')
add('es/index.html', TOWER_ES_OLD, TOWER_ES_NEW)
add('es/index.html', '<span class="ktb-jn-v">US$18,49 · 4,6★ · Klook</span>',
    '<span class="ktb-jn-v">unos US$15–22 · 4,6★ · Klook</span>')
add('es/index.html', '<span class="ktb-jn-v">desde US$15,54 · la más barata · KKday</span>',
    '<span class="ktb-jn-v">unos US$15–22 · la más barata · KKday</span>')

# ------------------------------------------------------- hub/lang.js (same two keys)
# The homes carry data-i18n on those two nodes and hub.js repaints them on load from
# this dictionary, so a changed page with an unchanged dictionary shows the cents again.
add('hub/lang.js',
    r"'jn.esim.cs': 'No SIM shop, no queue. Klook\'s $1.59 plan is data only. KKday\'s SKT eSIM is "
    r"data from $4.19; the Korean 010 number for SMS and restaurant queues only comes with a 2-day "
    r"plan or longer, from $7.73.',",
    r"'jn.esim.cs': 'No SIM shop, no queue. Klook\'s data-only eSIM runs about $3–5, depending on "
    r"days and data. KKday\'s SKT eSIM is data-only from about $4; the Korean 010 number for SMS and "
    r"restaurant queues comes only with a 2-day plan or longer, from about $8.',")
add('hub/lang.js',
    "'jn.esim.v': 'data $4.19 · 010 $7.73 (2 days+) · KKday',",
    "'jn.esim.v': 'data ~$4 · 010 ~$8 (2 days+) · KKday',")
add('hub/lang.js',
    "'jn.esim.cs': 'SIM ショップにも行列にも寄りません。Klook の $1.59 はデータ専用。KKday の SKT eSIM は"
    "データ $4.19 からで、SMS と飲食店の順番待ちに使える 010 番号は 2 日以上のプランから（$7.73〜）です。',",
    "'jn.esim.cs': 'SIM ショップにも行列にも寄りません。Klook のデータ専用 eSIM は日数と容量で約$3〜5。"
    "KKday の SKT eSIM はデータのみが約$4からで、SMS と飲食店の順番待ちに使える 010 番号は 2 日以上の"
    "プランから（約$8〜）です。',")
add('hub/lang.js', "'jn.esim.v': 'データ $4.19〜 · 010付き $7.73〜 · KKday',",
    "'jn.esim.v': 'データ 約$4〜 · 010付き 約$8〜 · KKday',")
add('hub/lang.js',
    "'jn.esim.cs': '不用找 SIM 卡店、不用排隊。Klook 的 $1.59 是純流量。KKday 的 SKT eSIM 流量 US$4.19 起；"
    "可收簡訊、餐廳候位的韓國 010 門號只有 2 天以上的方案才有（US$7.73 起）。',",
    "'jn.esim.cs': '不用找 SIM 卡店、不用排隊。Klook 的純流量 eSIM 依天數與流量約 US$3–5。KKday 的 SKT "
    "eSIM 純流量約 US$4 起，可收簡訊、餐廳候位的韓國 010 門號只有 2 天以上的方案才有（約 US$8 起）。',")
add('hub/lang.js', "'jn.esim.v': 'US$4.19 起 · 010 門號 US$7.73 起 · KKday',",
    "'jn.esim.v': '純流量 約 US$4 起 · 010 門號 約 US$8 起 · KKday',")
add('hub/lang.js',
    "'jn.esim.cs': '不用找 SIM 卡店、不用排队。Klook 的 $1.59 是纯流量。KKday 这一款是 LG U+ 纯流量 eSIM："
    "原价 $4.91，现在 85 折 $4.17，扫凭证上的 QR 码即可开通；同一商品页另有含 010 韩国号码的方案，"
    "要在 LG U+ 机场柜台领取并现场登记，原价 $13.59，85 折 $11.55 起。',",
    "'jn.esim.cs': '不用找 SIM 卡店、不用排队。Klook 的纯流量 eSIM 按天数与流量约 $3–5。KKday 这一款是 "
    "LG U+ 纯流量 eSIM，折后约 $4 起，扫凭证上的 QR 码即可开通；同一商品页另有含 010 韩国号码的方案，"
    "要在 LG U+ 机场柜台领取并现场登记，折后约 $11–14 起。',")
add('hub/lang.js', "'jn.esim.v': '纯流量 原价 $4.91（85 折 $4.17）· 含 010 $11.55 起 · KKday',",
    "'jn.esim.v': 'LG U+ 纯流量 eSIM · 约 $4 起（85 折）· 含 010 约 $11–14 起 · KKday',")
add('hub/lang.js',
    "'jn.esim.cs': 'Sin tienda de SIM y sin cola. El plan de 1,59 US$ de Klook es solo datos. El eSIM SKT "
    "de KKday son datos desde 4,19 US$; el número coreano 010 para SMS y colas de restaurante solo viene "
    "con un plan de 2 días o más, desde 7,73 US$.',",
    "'jn.esim.cs': 'Sin tienda de SIM y sin cola. La eSIM de solo datos de Klook cuesta unos US$3–5 según "
    "los días y los datos. En KKday la eSIM SKT empieza en unos US$4 (solo datos); el número coreano 010 "
    "(SMS y colas de los restaurantes) solo viene con 2 días o más, desde unos US$8.',")
add('hub/lang.js', "'jn.esim.v': 'datos 4,19 US$ · 010 7,73 US$ (2 días o más) · KKday',",
    "'jn.esim.v': 'datos unos US$4 · 010 unos US$8 · KKday',")

# ------------------------------------------------- /hub/booking/ (booking_text.py)
# build_booking.py regenerates the five pages from this table, so the table is the fix.
add('scripts/booking_text.py',
    '"fAk": "from $8.69 · the same ₩13,000 ride · 4.8★",',
    '"fAk": "~$8–9 · the same ₩13,000 ride · 4.8★",')
add('scripts/booking_text.py', '"fAd": "from $8.60 · 4.8★",', '"fAd": "~$8–9 · 4.8★",')
add('scripts/booking_text.py', '"fAt": "from $8.63 · 4.8★",', '"fAt": "~$8–9 · 4.8★",')
add('scripts/booking_text.py', '"fEk": "from $1.59 · data only",', '"fEk": "~$3–5 · data only",')
add('scripts/booking_text.py',
    '"fEd": "data from $4.19 · 010 number from $7.73 (2 days or longer)",',
    '"fEd": "data ~$4 · 010 number ~$8 (2 days or longer)",')
add('scripts/booking_text.py',
    '"fAk": "desde $8.69 · el mismo trayecto de ₩13.000 · 4,8★",',
    '"fAk": "unos $8–9 · el mismo trayecto de ₩13.000 · 4,8★",')
add('scripts/booking_text.py', '"fAd": "desde $8.60 · 4,8★",', '"fAd": "unos $8–9 · 4,8★",')
add('scripts/booking_text.py', '"fAt": "desde $8.63 · 4,8★",', '"fAt": "unos $8–9 · 4,8★",')
add('scripts/booking_text.py', '"fEk": "desde $1.59 · solo datos",', '"fEk": "unos $3–5 · solo datos",')
add('scripts/booking_text.py',
    '"fEd": "datos desde $4.19 · número 010 desde $7.73 (2 días o más)",',
    '"fEd": "datos unos $4 · número 010 unos $8 (2 días o más)",')
add('scripts/booking_text.py',
    '"fAk": "$8.69から · 同じ ₩13,000 の乗車 · 4.8★",',
    '"fAk": "約$8〜9 · 同じ ₩13,000 の乗車 · 4.8★",')
add('scripts/booking_text.py', '"fAd": "$8.60から · 4.8★",', '"fAd": "約$8〜9 · 4.8★",')
add('scripts/booking_text.py', '"fAt": "$8.63から · 4.8★",', '"fAt": "約$8〜9 · 4.8★",')
add('scripts/booking_text.py', '"fEk": "$1.59から · データのみ",', '"fEk": "約$3〜5 · データのみ",')
add('scripts/booking_text.py',
    '"fEd": "データ $4.19から · 010番号 $7.73から（2日以上）",',
    '"fEd": "データ 約$4から · 010番号 約$8から（2日以上）",')
add('scripts/booking_text.py',
    '"fAk": "$8.69 起 · 同樣 ₩13,000 的車程 · 4.8★",',
    '"fAk": "約$8–9 · 同樣 ₩13,000 的車程 · 4.8★",')
add('scripts/booking_text.py',
    '"tAd": "同一張 AREX 票在 KKday",\n  "fAd": "$8.60 起 · 4.8★",',
    '"tAd": "同一張 AREX 票在 KKday",\n  "fAd": "約$8–9 · 4.8★",')
add('scripts/booking_text.py',
    '"tAt": "同一張 AREX 票在 Trip.com",\n  "fAt": "$8.63 起 · 4.8★",',
    '"tAt": "同一張 AREX 票在 Trip.com",\n  "fAt": "約$8–9 · 4.8★",')
add('scripts/booking_text.py', '"fEk": "$1.59 起 · 純數據",', '"fEk": "約$3–5 · 純數據",')
add('scripts/booking_text.py',
    '"fEd": "數據 $4.19 起 · 010 號碼 $7.73 起（2 天以上）",',
    '"fEd": "數據 約$4 起 · 010 號碼 約$8 起（2 天以上）",')
add('scripts/booking_text.py',
    '"fAk": "$8.69 起 · 同样 ₩13,000 的车程 · 4.8★",',
    '"fAk": "约$8–9 · 同样 ₩13,000 的车程 · 4.8★",')
add('scripts/booking_text.py',
    '"tAd": "同一张 AREX 票在 KKday",\n  "fAd": "$8.60 起 · 4.8★",',
    '"tAd": "同一张 AREX 票在 KKday",\n  "fAd": "约$8–9 · 4.8★",')
add('scripts/booking_text.py',
    '"tAt": "同一张 AREX 票在 Trip.com",\n  "fAt": "$8.63 起 · 4.8★",',
    '"tAt": "同一张 AREX 票在 Trip.com",\n  "fAt": "约$8–9 · 4.8★",')
add('scripts/booking_text.py', '"fEk": "$1.59 起 · 纯流量",', '"fEk": "约$3–5 · 纯流量",')
add('scripts/booking_text.py',
    '"fEd": "流量 $4.19 起 · 010 号码 $7.73 起（2 天以上）",',
    '"fEd": "流量 约$4 起 · 010 号码 约$8 起（2 天以上）",')

# the booking page's own "a range, and the checkout total is the price" line
add('scripts/booking_text.py',
    '"affTop": "Partner cards: we may earn a small commission, and the price you pay stays the same '
    'as on the partner\'s site.",',
    '"affTop": "Partner cards: we may earn a small commission, and the price you pay stays the same '
    'as on the partner\'s site. Partner prices move with the currency, the date and the promotion, so '
    'the figures are a range — the total at checkout is the price.",')
add('scripts/booking_text.py',
    '"affTop": "Tarjetas de socios: podemos ganar una pequeña comisión y el precio que pagas sigue '
    'siendo el mismo que en la web del socio.",',
    '"affTop": "Tarjetas de socios: podemos ganar una pequeña comisión y el precio que pagas sigue '
    'siendo el mismo que en la web del socio. Los precios del socio se mueven con la moneda, la fecha '
    'y la promoción, así que las cifras son un rango: el total en el pago es el precio.",')
add('scripts/booking_text.py',
    '"affTop": "提携カード：予約が成立すると少額の手数料を受け取ることがあります。支払う価格は提携先の'
    'サイトと同じです。",',
    '"affTop": "提携カード：予約が成立すると少額の手数料を受け取ることがあります。支払う価格は提携先の'
    'サイトと同じです。提携先の価格は通貨・日付・キャンペーンで動くため、以下の数字は目安の範囲です — '
    '最終金額は決済画面で確認してください。",')
add('scripts/booking_text.py',
    '"affTop": "合作卡片：透過連結完成預訂，我們可能獲得少量佣金，你付的價格與合作方網站相同。",',
    '"affTop": "合作卡片：透過連結完成預訂，我們可能獲得少量佣金，你付的價格與合作方網站相同。'
    '平台價格會隨幣別、日期與活動變動，以下數字是範圍，最終金額以結帳頁為準。",')
add('scripts/booking_text.py',
    '"affTop": "合作卡片：通过链接完成预订，我们可能获得少量佣金，你付的价格与合作方网站相同。",',
    '"affTop": "合作卡片：通过链接完成预订，我们可能获得少量佣金，你付的价格与合作方网站相同。'
    '平台价格会随币种、日期与活动变动，以下数字是范围，最终金额以结账页为准。",')

# ------------------------------------------- the two patch scripts that write the text
add('scripts/patch_persona5_20261215.py',
    "        '<p class=\"ktb-jn-fine\"><b>为什么价格和英文版写的 $1.59 不一样？</b> 不是同一件商品：'\n"
    "        '$1.59 是 Klook 那档纯流量卡（不含韩国号码，价格随天数与流量变）；这里标的是 LG U+ '\n"
    "        '无限流量 eSIM，$4.17 起、扫 QR 码开通，含 010 号码的方案要在 LG U+ 机场柜台领取、'\n"
    "        '$11.55 起。中国购买的 iPhone 不支持 eSIM（港澳版只有 iPhone 12 mini／SE2／XS 支持），'\n",
    "        '<p class=\"ktb-jn-fine\"><b>为什么价格和英文版写的区间不一样？</b> 不是同一件商品：'\n"
    "        '英文版那档是 Klook 的纯流量卡（不含韩国号码，价格随天数与流量变，约 $3–5）；'\n"
    "        '这里标的是 LG U+ 无限流量 eSIM，约 $4 起、扫 QR 码开通，含 010 号码的方案要在 '\n"
    "        'LG U+ 机场柜台领取、约 $11–14 起。中国购买的 iPhone 不支持 eSIM（港澳版只有 '\n"
    "        'iPhone 12 mini／SE2／XS 支持），'\n")
add('scripts/patch_persona5_20261215.py',
    '    # the CN card says $13.59; the product page shows $13.58\n'
    '    s = s.replace("原价 $13.59，85 折 $11.55 起", "原价 $13.58，85 折 $11.55 起")',
    '    # 2026-12-15: the card and the explainer both read as ranges now — the old\n'
    '    # "$13.59 vs $13.58" correction has nothing left to correct\n'
    '    s = s.replace("原价 $13.59，85 折 $11.55 起", "折后约 $11–14 起")')
add('scripts/patch_persona5_20261215.py',
    "    page's $1.59 (a different product: LG U+ unlimited, 010 number at the airport counter)",
    "    page's data-eSIM range (a different product: LG U+ unlimited, 010 number at the airport counter)")

# NOTE: patch_3sources_20261215.py is left as it is. It is a dated one-shot whose
# "old" strings left the pages when it ran; re-running it stops on its own count
# assertions instead of writing a price back. The live text it produced is what
# this script changes above.

# ---------------------------------------------------------------------- the runner
DEC = re.compile(r'(?:US\$|\$)\s?[0-9]+[.,][0-9]{2}')
PAGES = ('index.html', 'en/index.html', 'ja/index.html', 'tw/index.html', 'cn/index.html',
         'es/index.html', 'hub/booking/index.html', 'hub/booking/ja/index.html',
         'hub/booking/tw/index.html', 'hub/booking/cn/index.html', 'hub/booking/es/index.html')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    bad = 0
    touched = 0
    for rel, items in R.items():
        path = os.path.join(ROOT, rel)
        with io.open(path, encoding='utf-8') as fh:
            s0 = s = fh.read()
        for old, new, count in items:
            got = s.count(old)
            if got != count:
                sys.stderr.write('%s: expected %d of %r…, found %d\n' % (rel, count, old[:60], got))
                bad += 1
                continue
            if old == new:
                sys.stderr.write('%s: replacement is identical\n' % rel)
                bad += 1
                continue
            s = s.replace(old, new)
        if bad:
            continue
        if s != s0:
            touched += 1
            if not a.dry_run:
                with io.open(path, 'w', encoding='utf-8') as fh:
                    fh.write(s)
            print('%-34s %d replacement group(s) %s' % (rel, len(items), '(dry-run)' if a.dry_run else ''))

    if bad:
        sys.stderr.write('\n%d replacement(s) could not be applied — nothing written for those files\n' % bad)
        return 1

    # booking_text.py feeds build_booking.py, so the five pages follow the table
    if not a.dry_run and 'scripts/booking_text.py' in R:
        import subprocess
        rc = subprocess.call([sys.executable, os.path.join(ROOT, 'scripts', 'build_booking.py'),
                              '--root', ROOT], cwd=ROOT)
        if rc != 0:
            sys.stderr.write('build_booking.py failed (%d)\n' % rc)
            return 1

    # nothing on those pages may still print a cent
    left = 0
    for rel in PAGES:
        with io.open(os.path.join(ROOT, rel), encoding='utf-8') as fh:
            for i, line in enumerate(fh, 1):
                m = DEC.search(line)
                if m:
                    left += 1
                    sys.stderr.write('leftover %s:%d %s\n' % (rel, i, m.group(0)))
    if left:
        sys.stderr.write('\n%d decimal dollar price(s) still on the pages\n' % left)
        return 1

    print('\n%d file(s) changed, 0 decimal dollar prices left on the 11 pages' % touched)
    return 0


if __name__ == '__main__':
    sys.exit(main())
