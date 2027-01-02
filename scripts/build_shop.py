#!/usr/bin/env python3
"""Build /hub/shop/ — Shop Korea, one static page per language (en root + ja · tw · cn · es).

2026-12-23 (784 · 785 · chairman approved): the shop MVP page. Five addresses,
same shape as /hub/booking/:

    /hub/shop/            en        (canonical + x-default)
    /hub/shop/ja/         ja
    /hub/shop/tw/         zh-Hant
    /hub/shop/cn/         zh-Hans   (canonical home https://cn.koreatravelbible.com/hub/shop/cn/)
    /hub/shop/es/         es

What is on the page (checked live on Klook 2026-12-23, browser session):
  §1 In Korea — Instant Store Vouchers   Olive Young e-Gift Card (126803) · Daiso
                                          Mobile Coupon (138143) · GS25 Cash Voucher (158146)
  §2 In Korea — Duty-Free & Airport       Shinsegae Duty Free Seoul / Incheon Airport
     Pickup                               Shopping Voucher (100312) · Shinsegae Myeongdong
                                          Benefit (112263) + airport pickup checklist
  §3 In Korea — Tax Refund & Shopping     tax-refund fact card + /near/ Myeongdong ·
     Areas                                Seongsu · Hongdae pages + the language's tax guide
  §4 Back Home — Restock K-Beauty         reserved shelf: partner approval pending, NO link

The five Klook links are Travelpayouts tracking deep links in long form
(tp.media/r?campaign_id=137&marker=818623&p=4110&trs=613450&u=<product>),
the same parameters the existing klook.tp.st short links expand to (verified
2026-12-23: 302 to affiliate.klook.com with pid 818623, then the product page).
Short klook.tp.st tokens are minted in the Travelpayouts dashboard / partner
links API, which needs an API token this run does not have, so the long form
carries the tracking until short tokens are issued. Cards say "Partner" and
the disclosure says a commission may be earned at no extra cost.

Usage:  python scripts/build_shop.py [--root .]
"""

from __future__ import annotations

# Cache-bust stamp derived from run date (same rule as gen_pages ASSET_VER);
# a hardcoded stamp regresses pages when regenerated after the daily bump.
VER = __import__('datetime').date.today().strftime('%Y%m%d') + 'a'


import argparse
import html
import json
import sys
from pathlib import Path

SITE = "https://koreatravelbible.com"
CN = "https://cn.koreatravelbible.com"
CHECKED = "2026-12-23"

# language -> (directory under /hub/shop/, <html lang>, canonical URL, og:locale)
LANGS = {
    "en": ("", "en", SITE + "/hub/shop/", "en_US"),
    "ja": ("ja/", "ja", SITE + "/hub/shop/ja/", "ja_JP"),
    "tw": ("tw/", "zh-Hant", SITE + "/hub/shop/tw/", "zh_TW"),
    "cn": ("cn/", "zh-Hans", CN + "/hub/shop/cn/", "zh_CN"),
    "es": ("es/", "es", SITE + "/hub/shop/es/", "es_ES"),
}

ALT = [
    ("en", SITE + "/hub/shop/"),
    ("ja", SITE + "/hub/shop/ja/"),
    ("zh-Hant", SITE + "/hub/shop/tw/"),
    ("zh-Hans", CN + "/hub/shop/cn/"),
    ("es", SITE + "/hub/shop/es/"),
    ("x-default", SITE + "/hub/shop/"),
]

BAR = [
    ("en", "/hub/shop/", "EN", "en"),
    ("ja", "/hub/shop/ja/", "日本語", "ja"),
    ("tw", "/hub/shop/tw/", "繁體", "zh-Hant"),
    ("cn", "/hub/shop/cn/", "简体", "zh-Hans"),
    ("es", "/hub/shop/es/", "Español", "es"),
]

HOME = {"en": "/", "ja": "/ja/", "tw": "/tw/", "cn": "/cn/", "es": "/es/"}
BOOKING = {"en": "/hub/booking/", "ja": "/hub/booking/ja/", "tw": "/hub/booking/tw/",
           "cn": "/hub/booking/cn/", "es": "/hub/booking/es/"}
BOOKING_LABEL = {"en": "Booking — flight, bed, ride", "ja": "予約（航空券・宿・交通）",
                 "tw": "預訂（機票・住宿・交通）", "cn": "预订（机票・住宿・交通）",
                 "es": "Reservas (vuelo, hotel, transporte)"}
BAR_ARIA = {"en": "Interface language", "ja": "表示言語", "tw": "介面語言",
            "cn": "界面语言", "es": "Idioma de la interfaz"}
NEARBY = {"en": "/hub/nearby/", "ja": "/hub/nearby/ja/", "tw": "/hub/nearby/tw/",
          "cn": "/hub/nearby/cn/", "es": "/hub/nearby/es/"}

# ---- the five Klook products, checked live in the browser on 2026-12-23 -----------
# (key, section, category, href). Stock status is per language text below.
CARDS = [
    ("olive", 1, "shop-voucher",
     "https://tp.media/r?campaign_id=137&marker=818623&p=4110&sub_id=ktb-shop-olive&trs=613450&u=https%3A%2F%2Fwww.klook.com%2Factivity%2F126803-olive-young-cash-voucher%2F"),
    ("daiso", 1, "shop-voucher",
     "https://tp.media/r?campaign_id=137&marker=818623&p=4110&sub_id=ktb-shop-daiso&trs=613450&u=https%3A%2F%2Fwww.klook.com%2Factivity%2F138143-daiso-mobile-coupon-cash-voucher-in-korea%2F"),
    ("gs25", 1, "shop-voucher",
     "https://tp.media/r?campaign_id=137&marker=818623&p=4110&sub_id=ktb-shop-gs25&trs=613450&u=https%3A%2F%2Fwww.klook.com%2Factivity%2F158146-korea-gs25-convenience-store-cash-voucher%2F"),
    ("shin", 2, "shop-dutyfree",
     "https://tp.media/r?campaign_id=137&marker=818623&p=4110&sub_id=ktb-shop-shin&trs=613450&u=https%3A%2F%2Fwww.klook.com%2Factivity%2F100312-shinsegae-duty-free-myeongdong-busan-incheon-airport-store-voucher-fit-seoul%2F"),
    ("shin2", 2, "shop-dutyfree",
     "https://tp.media/r?campaign_id=137&marker=818623&p=4110&sub_id=ktb-shop-shin2&trs=613450&u=https%3A%2F%2Fwww.klook.com%2Factivity%2F112263-shinsegae-duty-free-myeongdong-busan%2F"),
]

# Areas for §3, per language: (link, name, description)
AREAS = {
    "en": [
        ("/near/seoul/myeongdong-namdaemun/", "Myeongdong · Namdaemun",
         "Duty-free flagships, Olive Young, Myeongdong Kyoja and Namdaemun Market — 4 checked places."),
        ("/near/seoul/seongsu/", "Seongsu-dong",
         "Seoul Forest, Daelim Changgo and Yeonmujang-gil — 10 checked places."),
        ("/near/seoul/hongdae-mapo/", "Hongdae · Mapo",
         "Hongdae, Mangwon Market and Haneul Park — 8 checked places."),
    ],
    "ja": [
        ("/ja/near/seoul/myeongdong-namdaemun/", "明洞・南大門",
         "免税店の旗艦店、Olive Young、明洞餃子、南大門市場 — 確認済み4か所。"),
        ("/ja/near/seoul/seongsu/", "聖水洞",
         "ソウルの森、大林倉庫、練武場通り — 確認済み10か所。"),
        ("/ja/near/seoul/hongdae-mapo/", "弘大・麻浦",
         "弘大、望遠市場、天空公園 — 確認済み8か所。"),
    ],
    "tw": [
        ("/tw/near/seoul/myeongdong-namdaemun/", "明洞・南大門",
         "免稅店旗艦、Olive Young、明洞餃子、南大門市場 — 已核對 4 處。"),
        ("/tw/near/seoul/seongsu/", "聖水洞",
         "首爾林、大林倉庫、練武場街 — 已核對 10 處。"),
        ("/tw/near/seoul/hongdae-mapo/", "弘大・麻浦",
         "弘大、望遠市場、天空公園 — 已核對 8 處。"),
    ],
    "cn": [
        ("/cn/near/seoul/myeongdong-namdaemun/", "明洞・南大门",
         "免税店旗舰、Olive Young、明洞饺子、南大门市场 — 已核实 4 处。"),
        ("/cn/near/seoul/seongsu/", "圣水洞",
         "首尔林、大林仓库、练武场街 — 已核实 10 处。"),
        ("/cn/near/seoul/hongdae-mapo/", "弘大・麻浦",
         "弘大、望远市场、天空公园 — 已核实 8 处。"),
    ],
    "es": [
        ("/es/near/seoul/myeongdong-namdaemun/", "Myeongdong · Namdaemun",
         "Tiendas duty-free, Olive Young, Myeongdong Kyoja y el mercado de Namdaemun — 4 lugares comprobados."),
        ("/es/near/seoul/seongsu/", "Seongsu-dong",
         "Seoul Forest, Daelim Changgo y Yeonmujang-gil — 10 lugares comprobados."),
        ("/es/near/seoul/hongdae-mapo/", "Hongdae · Mapo",
         "Hongdae, el mercado de Mangwon y Haneul Park — 8 lugares comprobados."),
    ],
}

# Tax-refund guide: only pages that exist. ES has no Spanish guide -> the EN hub section.
TAX_LINK = {
    "en": ("/#refund", "The full tax-refund table and the brackets →"),
    "ja": ("/ja/tax-refund-korea-2026/", "税還付の表と区分はこちら →"),
    "tw": ("/tw/tax-refund-emart-oliveyoung-2026/", "完整退稅表與級距 →"),
    "cn": ("/cn/seoul-tax-refund-myeongdong-seongsu-2026/", "完整退税表与级距 →"),
    "es": ("/#refund", "La tabla completa de devoluciones (en inglés) →"),
}

# The house banner (109 places, free) — same wording the site ships per language.
BANNER = {
    "en": ("109 places · 39 lines · all free",
           "Seoul, Busan, Jeju — every place free, no sign-up",
           "No pass · no account · the 109-pin map file (.kml) is free too",
           "Open the 109 →"),
    "ja": ("109か所 · 39フレーズ · すべて無料",
           "ソウル・釜山・済州の109か所を、登録なしで全部無料",
           "パス不要 · アカウント不要 · 109ピンの地図ファイル（.kml）も無料",
           "109か所を開く →"),
    "tw": ("109 處 · 39 句 · 全部免費",
           "首爾、釜山、濟州 109 處，免註冊全部免費",
           "免通行證 · 免帳號 · 109 釘點地圖檔（.kml）也免費",
           "打開 109 處 →"),
    "cn": ("109 处 · 39 句 · 全部免费",
           "首尔、釜山、济州 109 处，免注册全部免费",
           "免通行证 · 免账号 · 109 钉点地图文件（.kml）也免费",
           "打开 109 处 →"),
    "es": ("109 lugares · 39 frases · todo gratis",
           "Seúl, Busan, Jeju: todos los lugares, gratis, sin registro",
           "Sin pase · sin cuenta · el mapa de 109 puntos (.kml) también es gratis",
           "Abrir los 109 →"),
}

LEGAL_NAV = {
    "en": ("Site information", "Privacy Policy", "Terms", "About", "Contact"),
    "ja": ("サイト情報", "プライバシーポリシー", "利用規約", "運営について", "お問い合わせ"),
    "tw": ("網站資訊", "隱私權政策", "服務條款", "關於本站", "聯絡我們"),
    "cn": ("网站信息", "隐私政策", "服务条款", "关于本站", "联系我们"),
    "es": ("Información del sitio", "Privacidad", "Condiciones", "Quiénes somos", "Contacto"),
}

# fmt: off
T = {
 "en": {
  "title": "Shop Korea 2026: Olive Young, Daiso, duty-free vouchers",
  "desc": "Olive Young, Daiso and GS25 store vouchers on Klook, the tax-refund route and Seoul shopping areas. Re-checked 1 Jan 2027.",
  "locale": "en_US",
  "kicker": "Korea Travel Bible · shop",
  "h1": "Shop Korea: the vouchers that work at the till",
  "sub": "The cards for the shops you'll actually walk into — Olive Young, Daiso, GS25 — plus the Shinsegae duty-free voucher (ended 31 Dec 2026), the tax-refund route and the neighbourhoods to spend it in. Nothing to sign up for, nothing popping up.",
  "free": "Free to check",
  "pill": "the price you pay is the shop's price",
  "topNote": "About these links: the Klook buttons are partner (affiliate) links to the Klook product pages. If you book through one, Korea Travel Bible may earn a small commission at no extra cost to you; the price you pay is Klook's price. Prices and stock were read from Klook on 23 Dec 2026 with the currency set to USD; they move with the exchange rate and promotions, so the total at checkout is the price. Sold out and unavailable are Klook's own status on the day we checked.",
  "badge": "Partner",
  "chk": "checked 23 Dec 2026",

  "s1": "In Korea — Instant Store Vouchers",
  "s1s": "Buy on your phone before you reach the counter, show the barcode at the till. No paper, no Korean card needed.",
  "olive_t": "Olive Young e-Gift Card",
  "olive_s": "The beauty-store staple. Choose ₩5,000 to ₩50,000 and show the mobile barcode at any Olive Young store — a few mall, department-store and KTX-station branches don't take it. Valid to 1 Jan 2027 23:59 KST — that date has passed; no refunds. Check Klook for current availability.",
  "olive_p": "from US$3.75",
  "olive_ps": "₩5,000 card · 4.7★ · 60K+ booked",
  "olive_c": "Open the Olive Young card on Klook",
  "olive_st": "Validity ended · 1 Jan 2027 23:59 KST",
  "olive_chk": "re-checked 1 Jan 2027",
  "daiso_t": "Daiso Mobile Coupon (Cash Voucher)",
  "daiso_s": "Use it at the self-checkout: pick your language, then Daiso Gift. Valid on the date you choose — no refunds, instant confirmation.",
  "daiso_p": "US$7.49 for ₩10,000",
  "daiso_ps": "or US$22.45 for ₩30,000 · 4.6★ · 10K+ booked",
  "daiso_c": "Open the Daiso coupon on Klook",
  "gs25_t": "GS25 Convenience Store Cash Voucher",
  "gs25_s": "A mobile coupon for snacks, drinks and late-night runs — scan the QR at the counter. Klook showed it sold out on the day we checked; the page is still live, so it can come back.",
  "gs25_st": "Sold out at check · 23 Dec 2026",
  "gs25_p": "Sold out · check again",
  "gs25_ps": "4.7★ · 4K+ booked · ₩5,000 / ₩10,000 / ₩30,000",
  "gs25_c": "Check availability on Klook",

  "s2": "In Korea — Duty-Free & Airport Pickup",
  "s2s": "The free Shinsegae Duty Free voucher ended on 31 Dec 2026 (Klook showed it unavailable when re-checked on 1 Jan 2027). Then the Incheon pickup counter, which nobody explains until you're standing in front of it.",
  "shin_t": "Shinsegae Duty Free — Seoul / Incheon Airport Shopping Voucher",
  "shin_s": "A free voucher for foreign FIT visitors: a Gold membership card (15% off), a shopping voucher for the online mall, and use at the Myeongdong store and the Incheon Airport store. Non-Korean passports only; once per day; bring your passport and the same-day receipt. Valid to 31 Dec 2026 — ended; Klook showed it unavailable when re-checked on 1 Jan 2027.",
  "shin_p": "Expired · no longer on sale",
  "shin_ps": "4.4★ · 10K+ booked · no cancellation",
  "shin_c": "Ended — view the old voucher page on Klook",
  "shin_st": "Expired · ended 31 Dec 2026",
  "shin_chk": "re-checked 1 Jan 2027",
  "shin2_t": "Shinsegae Duty Free Myeongdong Benefit — Gift Card + Transit Card",
  "shin2_s": "Shop at the Myeongdong store, register before you pay and submit the receipt: a Klook gift card by your purchase plus a free transit card (no balance loaded). Klook showed it unavailable on the day we checked.",
  "shin2_st": "Unavailable at check · 23 Dec 2026",
  "shin2_p": "Currently unavailable",
  "shin2_ps": "4.3★ · 90K+ booked",
  "shin2_c": "Check on Klook",
  "checkHead": "Airport pickup checklist — for anything bought downtown",
  "check1": "Your voucher names your pickup counter. It sits after immigration, in Terminal 1 or Terminal 2 — follow the voucher, not a blog.",
  "check2": "Bring the physical passport, the boarding pass and the exchange voucher. Your name and passport number must match the order.",
  "check3": "Be at the counter at least 1 hour before departure — the counter closes before the gate does.",
  "check4": "Pickup is on departure day only. Duty-free does not deliver to your hotel and you can't collect it when you arrive.",
  "check5": "Check the item and the seal at the counter, then leave the sealed bag closed until you're past your last transit.",
  "check6": "No time at the airport? Buy at the duty-free shop inside security instead and carry it out with you.",

  "s3": "In Korea — Tax Refund & Shopping Areas",
  "s3s": "Where to spend it and how the VAT comes back. The short version: in Korea the refund usually happens at the till, not at the airport.",
  "taxHead": "Ask at the till",
  "tax1": "Spend ₩15,000 or more at one store (under ₩1,000,000 per purchase, ₩5,000,000 across your stay) and show your passport original — the VAT comes off the bill on the spot.",
  "tax2": "Look for the Tax Free sticker. Registration is per branch — the same brand can refund in one store and not in another.",
  "tax3": "Buying something big? Keep the receipt and the unopened goods; a refund desk or airport kiosk handles receipts over ₩1,000,000.",
  "areaHead": "Where to spend it",
  "areaGo": "Open the area →",

  "s4": "Back Home — Restock K-Beauty Worldwide",
  "s4s": "The sunscreen, sheet masks and ampoules you'll want again next month. This shelf is reserved — and right now it is empty on purpose.",
  "waitHead": "Partner approval pending — no links yet",
  "waitBody": "We're waiting on affiliate approval from the overseas-shipping K-beauty shops we asked to partner with. Until a partnership is confirmed there is no link here: we won't post an unapproved link and pretend it's a partner.",
  "wait1": "Sunscreen — the SPF you bought at Olive Young",
  "wait2": "Sheet masks — boxes, not singles",
  "wait3": "Ampoules & serums — the 30-day bottle",
  "wait4": "Lip tint & cushion — the shade you can't get home",
  "waitNote": "When a shop is approved it will appear on this shelf with its name, the price we saw and the day we checked — the same card as above.",

  "note": "How this page stays free: when a partner link earns a small commission it costs you nothing extra, and the 109 checked places, the 39 Korean phrases and every tool stay free without an account. No ad network, no pop-up.",
  "back": "Not shopping yet? Start with the free part:",
  "places": "The 109 places — free",
  "kv": "109 places · 39 lines · ₩0",
  "tools": "All free tools",
  "home": "Korea Travel Bible",
  "legal": "Korea Travel Bible · independent page, not an agency: vouchers are bought from the partner named on each card, under that partner's terms and refund rules. Prices and stock are read from the partner on the date stamped on the card and can change. Google Analytics 4 counts visits anonymously; a link-click script reports clicks on the links we write by hand.",
  "aff": "<b>Affiliate disclosure:</b> the Klook buttons on this page are partner (affiliate) links. If you book through one, Korea Travel Bible may earn a small commission at no extra cost to you.",
  "ads": "<b>No ad scripts:</b> this site carries no advertising network and writes no ad cookie. Details in the <a href=\"/privacy.html\">Privacy Policy</a>.",
 },
 "ja": {
  "title": "韓国ショッピング2026：Olive Young・Daiso・免税クーポン",
  "desc": "Olive Young・Daiso・GS25の店舗クーポン（Klook）、韓国の税還付、ソウルで買い物するエリアを1ページに。2027-01-01 再確認。",
  "locale": "ja_JP",
  "kicker": "Korea Travel Bible · ショッピング",
  "h1": "韓国で使える店舗クーポン、レジでそのまま",
  "sub": "実際に入るお店のカードを集めました — Olive Young・Daiso・GS25、それに新世界免税店クーポン（2026-12-31で終了）、税還付のルート、買い物エリアまで。登録もポップアップもなし。",
  "free": "確認は無料",
  "pill": "支払う価格はお店の価格のまま",
  "topNote": "リンクについて：Klook のボタンは Klook 商品ページへの提携（アフィリエイト）リンクです。こちらから予約すると、追加料金なしで Korea Travel Bible に少額の手数料が入ることがあります。支払う金額は Klook の表示価格です。価格と在庫は 2026-12-23 に Klook を USD 表示で確認したものです。為替とキャンペーンで動くので、決済画面の合計が実際の価格です。売り切れ・販売停止は確認日時点の Klook の表示です。",
  "badge": "提携",
  "chk": "価格確認 2026-12-23",

  "s1": "韓国で — その場で使える店舗クーポン",
  "s1s": "レジに並ぶ前にスマホで買って、カウンターでバーコードを見せるだけ。紙も韓国のカードもいりません。",
  "olive_t": "Olive Young e-Gift Card",
  "olive_s": "韓国コスメの定番。5,000〜50,000ウォンから選んで、Olive Young の店頭でモバイルバーコードを提示。一部のモール・百貨店・KTX駅の店舗では使えません。有効期限は 2027-01-01 23:59（KST）まで — 期限切れ、返金不可。現在の販売状況は Klook で確認してください。",
  "olive_p": "US$3.75〜",
  "olive_ps": "5,000ウォン券・4.7★・6万件超",
  "olive_c": "Klook で Olive Young カードを開く",
  "olive_st": "有効期限終了・2027-01-01 23:59 KST",
  "olive_chk": "2027-01-01 再確認",
  "daiso_t": "Daiso Mobile Coupon (Cash Voucher)",
  "daiso_s": "セルフレジでは言語を選んで「Daiso Gift」を選択。選んだ日付のみ有効、返金不可、即時発行。",
  "daiso_p": "US$7.49（10,000ウォン分）",
  "daiso_ps": "30,000ウォン分は US$22.45・4.6★・1万件超",
  "daiso_c": "Klook で Daiso クーポンを開く",
  "gs25_t": "GS25 コンビニ現金クーポン",
  "gs25_s": "おやつも飲み物も深夜のお買い物も、カウンターで QR をスキャンするだけ。確認した日は Klook で売り切れ表示でした。ページは残っているので再入荷の可能性があります。",
  "gs25_st": "確認時 売り切れ・2026-12-23",
  "gs25_p": "売り切れ・再確認を",
  "gs25_ps": "4.7★・4千件超・5,000 / 10,000 / 30,000ウォン",
  "gs25_c": "Klook で在庫を確認",

  "s2": "韓国で — 免税店と空港の受け取り",
  "s2s": "無料の新世界免税店クーポンは 2026-12-31 で終了（2027-01-01 の Klook では販売停止）。次に、空港の受け取りカウンター — 目の前に立つまで誰も説明してくれないところ。",
  "shin_t": "新世界免税店 ソウル / 仁川空港 ショッピングクーポン",
  "shin_s": "外国人 FIT 旅行者向けの無料クーポン。ゴールド会員カード（15%オフ）とオンラインモール用クーポン、明洞店と仁川空港店で使えます。韓国パスポート以外の方限定、1日1回、パスポートと当日のレシートを持参。有効期限は 2026-12-31 — 終了。2027-01-01 の再確認では Klook で販売停止でした。",
  "shin_p": "期限切れ・販売終了",
  "shin_ps": "4.4★・1万件超・キャンセル不可",
  "shin_c": "終了したクーポンページを Klook で見る",
  "shin_st": "期限切れ・2026-12-31 終了",
  "shin_chk": "2027-01-01 再確認",
  "shin2_t": "新世界免税店 明洞 ベネフィット — ギフトカード＋交通カード",
  "shin2_s": "明洞店で買い物をして、支払い前に登録、レシートを提出すると購買額に応じた Klook ギフトカードと交通カード（残高なし）がもらえます。確認した日は Klook で販売停止中でした。",
  "shin2_st": "確認時 販売停止・2026-12-23",
  "shin2_p": "現在利用不可",
  "shin2_ps": "4.3★・9万件超",
  "shin2_c": "Klook で確認",
  "checkHead": "空港受け取りチェックリスト — 市内で買ったもの用",
  "check1": "受け取りカウンターは交換券に書いてあります。入国審査の先、第1ターミナルか第2ターミナル。ブログではなく交換券に従ってください。",
  "check2": "パスポート原本・搭乗券・交換券を持参。名前とパスポート番号が注文と一致していないと受け取れません。",
  "check3": "出発の1時間前にはカウンターに着いてください。カウンターはゲートより先に閉まります。",
  "check4": "受け取りは出発日のみ。ホテルへの配達はなく、到着時に受け取ることもできません。",
  "check5": "カウンターで品物と封印を確認し、最後の乗り継ぎを過ぎるまで免税の袋は開けないでください。",
  "check6": "空港で時間がないなら、保安検査の内側にある免税店で買ってそのまま持ち歩くのが早いです。",

  "s3": "韓国で — 税還付と買い物エリア",
  "s3s": "どこで使って、VAT をどう取り戻すか。ひとことで言うと、韓国はレジで還付されることが多いです（空港ではなく）。",
  "taxHead": "レジで聞く",
  "tax1": "1店舗で 15,000ウォン以上（1回の購入 100万ウォン未満、滞在全体で 500万ウォンまで）、パスポート原本を見せれば VAT がその場で引かれます。",
  "tax2": "「Tax Free」ステッカーを探して。登録は店舗ごとなので、同じブランドでも店によって還付できたりできなかったりします。",
  "tax3": "高額な買い物はレシートと未開封の商品を保管。100万ウォン以上のレシートは還付デスクか空港のキオスクで。",
  "areaHead": "買い物エリア",
  "areaGo": "エリアを見る →",

  "s4": "帰国後に — K-Beauty を世界中に取り寄せる",
  "s4s": "来月また欲しくなる日焼け止め、シートマスク、アンプル。この棚は予約席で、今はあえて空けています。",
  "waitHead": "提携承認待ち — リンクはまだありません",
  "waitBody": "海外発送の K-Beauty ショップに提携を打診し、アフィリエイトの承認待ちです。提携が確定するまでここにリンクは置きません。未承認のリンクを提携先のように載せることはしません。",
  "wait1": "日焼け止め — Olive Young で買ったあの SPF",
  "wait2": "シートマスク — 1枚ではなく箱で",
  "wait3": "アンプル・セラム — 30日分の1本",
  "wait4": "リップティント・クッション — 日本で買えない色",
  "waitNote": "承認されたショップは、上のカードと同じように、店名・確認した価格・確認日つきでこの棚に並びます。",

  "note": "このページが無料で続く理由：提携リンクから少額の手数料が入っても、あなたの支払う価格は増えません。109か所・韓国語39フレーズ・全ツールはアカウントなしで無料です。広告ネットワークもポップアップもありません。",
  "back": "まだ買わない？ まずは無料のほうから：",
  "places": "109か所 — 無料",
  "kv": "109か所・39フレーズ・0ウォン",
  "tools": "無料ツール一覧",
  "home": "Korea Travel Bible",
  "legal": "Korea Travel Bible · 独立したページで、旅行代理店ではありません。クーポンの購入は各カードに記載の提携先との契約で、その提携先の条件と返金規定に従います。価格と在庫はカードに記載の日付に提携先から読み取ったもので、変わることがあります。Google Analytics 4 は訪問を匿名で集計し、リンクのクリックは手書きのリンクについて記録します。",
  "aff": "<b>アフィリエイト表記：</b>このページの Klook ボタンは提携（アフィリエイト）リンクです。こちらから予約すると、追加料金なしで Korea Travel Bible に少額の手数料が入ることがあります。",
  "ads": "<b>広告スクリプトなし：</b>当サイトは広告ネットワークを持たず、広告Cookieも書きません。詳細は<a href=\"/privacy.html\">プライバシーポリシー</a>へ。",
 },
 "tw": {
  "title": "韓國購物 2026：Olive Young・大創・免稅店優惠券",
  "desc": "Olive Young、大創、GS25 的店內優惠券（Klook），韓國退稅怎麼做，還有首爾好逛的購物區，一頁看完。2027-01-01 再核對。",
  "locale": "zh_TW",
  "kicker": "Korea Travel Bible · 購物",
  "h1": "韓國購物：在櫃台直接刷得過的優惠券",
  "sub": "你真的會走進去的店——Olive Young、大創、GS25——再加上新世界免稅店優惠券（已於 2026-12-31 結束）、退稅路線，還有把錢花掉的那幾個街區。不用註冊，沒有彈窗。",
  "free": "查看免費",
  "pill": "你付的價格就是店家的價格",
  "topNote": "關於連結：Klook 按鈕是連到 Klook 商品頁的合作（聯盟行銷）連結。透過此連結預訂，Korea Travel Bible 可能獲得少量佣金，不會增加您的費用；您付的是 Klook 的價格。價格和庫存是在 2026-12-23 以 USD 檢視 Klook 的結果；會隨匯率和活動變動，結帳頁的總額才是真正的價格。售完與停售是查看當天 Klook 的顯示。",
  "badge": "合作",
  "chk": "價格核對 2026-12-23",

  "s1": "在韓國 — 現場就能用的店內優惠券",
  "s1s": "排隊前先用手機買好，到櫃台出示條碼就好。不用紙本，也不用韓國銀行卡。",
  "olive_t": "Olive Young e-Gift Card",
  "olive_s": "韓國美妝的定番。從 ₩5,000 到 ₩50,000 任選，在 Olive Young 門市出示手機條碼即可。部分商場、百貨和 KTX 車站的門市不適用。有效期限至 2027-01-01 23:59（KST）——已過期，不可退款。目前是否仍可購買請在 Klook 確認。",
  "olive_p": "US$3.75 起",
  "olive_ps": "₩5,000 券・4.7★・6 萬次以上預訂",
  "olive_c": "在 Klook 打開 Olive Young 禮物卡",
  "olive_st": "有效期限已過・2027-01-01 23:59 KST",
  "olive_chk": "2027-01-01 再核對",
  "daiso_t": "Daiso Mobile Coupon (Cash Voucher)",
  "daiso_s": "自助結帳時：選語言，再選 Daiso Gift。只限你選的那一天使用，不可退款，即時確認。",
  "daiso_p": "US$7.49（₩10,000）",
  "daiso_ps": "₩30,000 為 US$22.45・4.6★・1 萬次以上預訂",
  "daiso_c": "在 Klook 打開大創優惠券",
  "gs25_t": "GS25 便利商店現金券",
  "gs25_s": "零食、飲料、半夜的補貨，櫃台掃 QR 就好。我們查看當天 Klook 顯示售完；頁面還在，可能會補貨。",
  "gs25_st": "查看時售完・2026-12-23",
  "gs25_p": "售完・再查看",
  "gs25_ps": "4.7★・4 千次以上預訂・₩5,000 / ₩10,000 / ₩30,000",
  "gs25_c": "在 Klook 查看是否有貨",

  "s2": "在韓國 — 免稅店與機場取貨",
  "s2s": "新世界免稅店的免費優惠券已於 2026-12-31 結束（2027-01-01 在 Klook 顯示目前不可用）。接著是仁川機場的取貨櫃台——沒有人會在你站到它面前之前跟你說明。",
  "shin_t": "新世界免稅店 首爾／仁川機場 購物優惠券",
  "shin_s": "給外國 FIT 旅客的免費優惠券：Gold 會員卡（15% 折扣）、線上商城購物券，明洞店和仁川機場店都能用。限非韓國護照、每日一次，請帶護照和當日收據。有效期限至 2026-12-31——已結束。2027-01-01 再核對時 Klook 顯示目前不可用。",
  "shin_p": "已過期・不再販售",
  "shin_ps": "4.4★・1 萬次以上預訂・不可取消",
  "shin_c": "在 Klook 看已結束的優惠券頁面",
  "shin_st": "已過期・2026-12-31 結束",
  "shin_chk": "2027-01-01 再核對",
  "shin2_t": "新世界免稅店明洞禮遇 — 禮物卡＋交通卡",
  "shin2_s": "在明洞店購物，付款前先登記，再交收據，就能拿到依消費金額計算的 Klook 禮物卡和一張免費交通卡（無儲值）。我們查看當天 Klook 顯示目前不可用。",
  "shin2_st": "查看時不可用・2026-12-23",
  "shin2_p": "目前不可用",
  "shin2_ps": "4.3★・9 萬次以上預訂",
  "shin2_c": "在 Klook 查看",
  "checkHead": "機場取貨檢查表 — 給在市區買的東西",
  "check1": "取貨櫃台寫在你的兌換券上，在入境審查之後，第一或第二航廈——看兌換券，不要看部落格。",
  "check2": "帶護照正本、登機證和兌換券；姓名和護照號碼要和訂單一致。",
  "check3": "至少起飛前 1 小時到櫃台；櫃台會比登機門先關。",
  "check4": "只能在出發當天取；免稅品不送到飯店，入境時也不能領。",
  "check5": "在櫃台檢查商品和封條，最後一段轉機結束前都不要拆開免稅袋。",
  "check6": "在機場沒有時間？乾脆在安檢內的免稅店買，直接帶上飛機。",

  "s3": "在韓國 — 退稅與購物區",
  "s3s": "錢花在哪、VAT 怎麼回來。一句話：韓國通常是結帳時就退（不是機場）。",
  "taxHead": "在櫃台問",
  "tax1": "同一家店消費滿 ₩15,000（單次未滿 ₩1,000,000、全趟合計 ₩5,000,000 以內），出示護照正本，VAT 會直接從帳單扣掉。",
  "tax2": "找 Tax Free 貼紙；登記是以分店為單位，同一個品牌在這家能退、那家不一定。",
  "tax3": "買大件的話，收好收據和未開封的商品，₩1,000,000 以上的收據走退稅櫃台或機場自助機。",
  "areaHead": "購物區",
  "areaGo": "打開這個區域 →",

  "s4": "回國之後 — 在世界各地補貨 K-Beauty",
  "s4s": "下個月還想再買的防曬、面膜和安瓶。這一格是預留的——現在故意空著。",
  "waitHead": "等合作核准中 — 先不放連結",
  "waitBody": "我們正在等幾家海外寄送的 K-Beauty 網路商店回覆聯盟申請。合作確認之前，這裡不會有連結：我們不放沒核准的連結，也不假裝它是合作夥伴。",
  "wait1": "防曬 — 你在 Olive Young 買的那支 SPF",
  "wait2": "面膜 — 一片不夠，要整盒",
  "wait3": "安瓶與精華 — 30 天的那一瓶",
  "wait4": "唇釉與氣墊 — 台灣買不到的色號",
  "waitNote": "商店核准之後，會像上面的卡片一樣，寫上店名、我們看到的價格和查看日期，放到這一格。",

  "note": "這個頁面能免費的原因：合作連結有少量佣金時，你的價格不會多一毛；109 處景點、39 句韓語和所有工具都免帳號免費。沒有廣告聯播網，沒有彈窗。",
  "back": "還沒要買？先從免費的開始：",
  "places": "109 處 — 免費",
  "kv": "109 處・39 句・0 韓元",
  "tools": "全部免費工具",
  "home": "Korea Travel Bible",
  "legal": "Korea Travel Bible · 獨立頁面，不是旅行社：優惠券是和卡片上標示的合作方購買，依該合作方的條款與退款規定。價格與庫存為卡片標示日期自合作方讀取，可能變動。Google Analytics 4 匿名統計流量；連結點擊腳本記錄我們手寫的連結。",
  "aff": "<b>聯盟連結說明：</b>本頁的 Klook 按鈕為合作（聯盟行銷）連結。透過此連結預訂，Korea Travel Bible 可能獲得少量佣金，不會增加您的費用。",
  "ads": "<b>沒有廣告腳本：</b>本站沒有廣告聯播網，也不寫廣告 Cookie。詳見<a href=\"/privacy.html\">隱私權政策</a>。",
 },
 "cn": {
  "title": "韩国购物 2026：Olive Young・大创・免税店优惠券",
  "desc": "Olive Young、大创、GS25 的门店优惠券（Klook），韩国退税怎么做，还有首尔好逛的购物区，一页看完。2027-01-01 再核对。",
  "locale": "zh_CN",
  "kicker": "Korea Travel Bible · 购物",
  "h1": "韩国购物：收银台直接能用的门店券",
  "sub": "你真的会走进去的店——Olive Young、大创、GS25——加上新世界免税店券（已于 2026-12-31 结束）、退税路线，还有花钱的商圈。不用注册，没有弹窗。",
  "free": "查看免费",
  "pill": "你付的价格就是店家的价格",
  "topNote": "关于链接：Klook 按钮是连到 Klook 商品页的合作（联盟营销）链接。通过此链接预订，Korea Travel Bible 可能获得少量佣金，不会增加您的费用；您付的是 Klook 的价格。价格和库存是 2026-12-23 以 USD 查看 Klook 的结果；会随汇率和活动变动，结账页的总额才是真正的价格。售罄与停售是查看当天 Klook 的显示。",
  "badge": "合作",
  "chk": "价格核对 2026-12-23",

  "s1": "在韩国 — 现场就能用的门店优惠券",
  "s1s": "排队前先用手机买好，到柜台出示条码就行。不用纸质，也不用韩国银行卡。",
  "olive_t": "Olive Young e-Gift Card",
  "olive_s": "韩国美妆的常青款。从 ₩5,000 到 ₩50,000 任选，在 Olive Young 门店出示手机条码即可。部分商场、百货和 KTX 车站门店不适用。有效期至 2027-01-01 23:59（KST）——已过期，不可退款。目前是否仍可购买请在 Klook 确认。",
  "olive_p": "US$3.75 起",
  "olive_ps": "₩5,000 券 · 4.7★ · 6 万次以上预订",
  "olive_c": "在 Klook 打开 Olive Young 礼品卡",
  "olive_st": "有效期已过 · 2027-01-01 23:59 KST",
  "olive_chk": "2027-01-01 再核对",
  "daiso_t": "Daiso Mobile Coupon (Cash Voucher)",
  "daiso_s": "自助结账时：选语言，再选 Daiso Gift。只限你选的那一天使用，不可退款，即时确认。",
  "daiso_p": "US$7.49（₩10,000）",
  "daiso_ps": "₩30,000 为 US$22.45 · 4.6★ · 1 万次以上预订",
  "daiso_c": "在 Klook 打开大创优惠券",
  "gs25_t": "GS25 便利店现金券",
  "gs25_s": "零食、饮料、半夜补货，柜台扫 QR 就行。我们查看当天 Klook 显示售罄；页面还在，可能会补货。",
  "gs25_st": "查看时售罄 · 2026-12-23",
  "gs25_p": "售罄 · 再查看",
  "gs25_ps": "4.7★ · 4 千次以上预订 · ₩5,000 / ₩10,000 / ₩30,000",
  "gs25_c": "在 Klook 查看是否有货",

  "s2": "在韩国 — 免税店与机场提货",
  "s2s": "新世界免税店的免费券已于 2026-12-31 结束（2027-01-01 在 Klook 显示目前不可用）。接着是仁川机场的提货柜台——没有人会在你站到它面前之前跟你解释。",
  "shin_t": "新世界免税店 首尔／仁川机场 购物优惠券",
  "shin_s": "给外国 FIT 旅客的免费优惠券：Gold 会员卡（15% 折扣）、线上商城购物券，明洞店和仁川机场店都能用。限非韩国护照、每日一次，请带护照和当日收据。有效期至 2026-12-31——已结束。2027-01-01 再核对时 Klook 显示目前不可用。",
  "shin_p": "已过期 · 不再销售",
  "shin_ps": "4.4★ · 1 万次以上预订 · 不可取消",
  "shin_c": "在 Klook 查看已结束的优惠券页面",
  "shin_st": "已过期 · 2026-12-31 结束",
  "shin_chk": "2027-01-01 再核对",
  "shin2_t": "新世界免税店明洞礼遇 — 礼品卡＋交通卡",
  "shin2_s": "在明洞店购物，付款前先登记，再交收据，就能拿到按消费金额计算的 Klook 礼品卡和一张免费交通卡（无余额）。我们查看当天 Klook 显示目前不可用。",
  "shin2_st": "查看时不可用 · 2026-12-23",
  "shin2_p": "目前不可用",
  "shin2_ps": "4.3★ · 9 万次以上预订",
  "shin2_c": "在 Klook 查看",
  "checkHead": "机场提货清单 — 给在市区买的东西",
  "check1": "提货柜台写在你的兑换券上，在入境审查之后，第一或第二航站楼——看兑换券，不要看攻略。",
  "check2": "带护照原件、登机牌和兑换券；姓名和护照号要和订单一致。",
  "check3": "至少起飞前 1 小时到柜台；柜台会比登机口先关。",
  "check4": "只能在出发当天提；免税品不送到酒店，入境时也不能领。",
  "check5": "在柜台检查商品和封条，最后一段转机结束前都不要拆开免税袋。",
  "check6": "在机场没有时间？干脆在安检内的免税店买，直接带上飞机。",

  "s3": "在韩国 — 退税与购物区",
  "s3s": "钱花在哪、VAT 怎么退回来。一句话：韩国通常是在结账时就退（不是机场）。",
  "taxHead": "在柜台问",
  "tax1": "同一家店消费满 ₩15,000（单次未满 ₩1,000,000、全程合计 ₩5,000,000 以内），出示护照原件，VAT 会直接从账单里扣掉。",
  "tax2": "找 Tax Free 贴纸；登记以分店为单位，同一个品牌这家能退、那家不一定。",
  "tax3": "买大件的，收好收据和未拆封的商品，₩1,000,000 以上的收据走退税柜台或机场自助机。",
  "areaHead": "购物区",
  "areaGo": "打开这个区域 →",

  "s4": "回国之后 — 在世界各地补货 K-Beauty",
  "s4s": "下个月还想再买的防晒、面膜和安瓶。这一格是预留的——现在故意空着。",
  "waitHead": "等合作审批中 — 先不放链接",
  "waitBody": "我们正在等几家海外直邮的 K-Beauty 网店回复联盟申请。合作确认之前，这里不会有链接：我们不放没获批的链接，也不假装它是合作伙伴。",
  "wait1": "防晒 — 你在 Olive Young 买的那支 SPF",
  "wait2": "面膜 — 一片不够，要整盒",
  "wait3": "安瓶与精华 — 30 天的那一瓶",
  "wait4": "唇釉与气垫 — 国内买不到色号",
  "waitNote": "店铺获批之后，会像上面的卡片一样，写上店名、我们看到的日期和查看日期，放到这一格。",

  "note": "这个页面能免费的原因：合作链接有少量佣金时，你的价格不会多一分；109 处地点、39 句韩语和全部工具都免账号免费。没有广告网络，没有弹窗。",
  "back": "还没要买？先从免费的开始：",
  "places": "109 处 — 免费",
  "kv": "109 处 · 39 句 · 0 韩元",
  "tools": "全部免费工具",
  "home": "Korea Travel Bible",
  "legal": "Korea Travel Bible · 独立页面，不是旅行社：优惠券与卡片上标示的合作方成立，按其条款与退款规则办理。价格与库存为卡片标示日期从合作方读取，可能变动。Google Analytics 4 匿名统计流量；链接点击脚本记录我们手写的链接。",
  "aff": "<b>联盟链接说明：</b>本页的 Klook 按钮为合作（联盟营销）链接。通过此链接预订，Korea Travel Bible 可能获得少量佣金，不会增加您的费用。",
  "ads": "<b>没有广告脚本：</b>本站没有广告网络，也不写广告 Cookie。详见<a href=\"/privacy.html\">隐私政策</a>。",
 },
 "es": {
  "title": "Comprar en Corea 2026: Olive Young, Daiso y duty-free",
  "desc": "Cupones de Olive Young, Daiso y GS25 en Klook, la devolución de IVA y las mejores zonas de compras de Seúl. Revisado el 2027-01-01.",
  "locale": "es_ES",
  "kicker": "Korea Travel Bible · compras",
  "h1": "Comprar en Corea: los cupones que se usan en la caja",
  "sub": "Las tarjetas de las tiendas donde de verdad vas a entrar —Olive Young, Daiso y GS25— más el cupón de Shinsegae Duty Free (terminó el 31 de diciembre de 2026), el camino de la devolución del IVA y los barrios donde gastarlo. Nada de registro, nada de ventanas.",
  "free": "Mirar es gratis",
  "pill": "el precio que pagas es el de la tienda",
  "topNote": "Sobre los enlaces: los botones de Klook son enlaces de socio (afiliado) a las páginas del producto en Klook. Si reservas a través de uno, Korea Travel Bible puede recibir una pequeña comisión sin coste adicional para ti; pagas el precio de Klook. Los precios y el stock se leyeron en Klook el 23 de diciembre de 2026 con la moneda en USD; cambian con el tipo de cambio y las promociones: el total en el pago es el precio. Agotado y no disponible es el estado de Klook el día en que lo comprobamos.",
  "badge": "Socio",
  "chk": "precio leído el 2026-12-23",

  "s1": "En Corea — cupones de tienda para usar en el momento",
  "s1s": "Cómpralo en el móvil antes de llegar a la caja y enseña el código de barras. Sin papel y sin tarjeta coreana.",
  "olive_t": "Olive Young e-Gift Card",
  "olive_s": "La tienda de belleza de siempre. Elige de ₩5,000 a ₩50,000 y enseña el código de barras móvil en cualquier Olive Young — algunas sucursales de centros comerciales, grandes almacenes y estaciones de KTX no lo aceptan. Válido hasta el 1 de enero de 2027 a las 23:59 (KST) — ya caducó, sin reembolsos. Comprueba en Klook si sigue disponible.",
  "olive_p": "desde US$3,75",
  "olive_ps": "tarjeta de ₩5,000 · 4,7★ · más de 60 mil reservas",
  "olive_c": "Abrir la tarjeta Olive Young en Klook",
  "olive_st": "Caducado · 1 ene 2027, 23:59 KST",
  "olive_chk": "revisado el 2027-01-01",
  "daiso_t": "Daiso Mobile Coupon (Cash Voucher)",
  "daiso_s": "En la caja de autopago: elige el idioma y luego Daiso Gift. Válido solo el día que eliges, sin reembolso, confirmación inmediata.",
  "daiso_p": "US$7,49 por ₩10,000",
  "daiso_ps": "o US$22,45 por ₩30,000 · 4,6★ · más de 10 mil reservas",
  "daiso_c": "Abrir el cupón de Daiso en Klook",
  "gs25_t": "GS25 Convenience Store Cash Voucher",
  "gs25_s": "Para los snacks, las bebidas y las compras de medianoche: escanea el QR en el mostrador. El día que lo comprobamos, Klook lo mostraba agotado; la página sigue activa, así que puede volver.",
  "gs25_st": "Agotado al comprobar · 23 dic 2026",
  "gs25_p": "Agotado · vuelve a mirar",
  "gs25_ps": "4,7★ · más de 4 mil reservas · ₩5,000 / ₩10,000 / ₩30,000",
  "gs25_c": "Ver disponibilidad en Klook",

  "s2": "En Corea — duty-free y recogida en el aeropuerto",
  "s2s": "El cupón gratis de Shinsegae Duty Free terminó el 31 de diciembre de 2026 (Klook lo muestra no disponible desde el 2027-01-01). Después, el mostrador de recogida de Incheon, ese que nadie te explica hasta que lo tienes delante.",
  "shin_t": "Shinsegae Duty Free — cupón de compras Seúl / Aeropuerto de Incheon",
  "shin_s": "Cupón gratis para viajeros FIT extranjeros: tarjeta de miembro Gold (15 % de descuento), cupón para la tienda online y uso en la tienda de Myeongdong y en la del aeropuerto de Incheon. Solo pasaporte no coreano, una vez al día, lleva el pasaporte y el recibo del mismo día. Válido hasta el 31 de diciembre de 2026 — terminó; Klook lo mostraba no disponible en la revisión del 2027-01-01.",
  "shin_p": "Caducado · ya no está a la venta",
  "shin_ps": "4,4★ · más de 10 mil reservas · sin cancelación",
  "shin_c": "Ver en Klook la página del cupón terminado",
  "shin_st": "Caducado · terminó el 31 dic 2026",
  "shin_chk": "revisado el 2027-01-01",
  "shin2_t": "Shinsegae Duty Free Myeongdong Benefit — tarjeta de regalo + tarjeta de transporte",
  "shin2_s": "Compra en la tienda de Myeongdong, regístrate antes de pagar y envía el recibo: recibes una tarjeta de regalo de Klook según tu compra y una tarjeta de transporte gratis (sin saldo). El día que lo comprobamos, Klook lo mostraba no disponible.",
  "shin2_st": "No disponible al comprobar · 23 dic 2026",
  "shin2_p": "No disponible ahora",
  "shin2_ps": "4,3★ · más de 90 mil reservas",
  "shin2_c": "Ver en Klook",
  "checkHead": "Lista para la recogida en el aeropuerto — para lo comprado en la ciudad",
  "check1": "Tu voucher dice tu mostrador de recogida: está después del control de pasaportes, en la Terminal 1 o 2. Sigue el voucher, no un blog.",
  "check2": "Lleva el pasaporte físico, la tarjeta de embarque y el voucher de cambio. El nombre y el número de pasaporte tienen que coincidir con el pedido.",
  "check3": "Llega al mostrador al menos 1 hora antes de la salida: el mostrador cierra antes que la puerta.",
  "check4": "La recogida es solo el día de salida. El duty-free no entrega en tu hotel y no se puede recoger a la llegada.",
  "check5": "Revisa el artículo y el precinto en el mostrador y no abras la bolsa sellada hasta después de tu última escala.",
  "check6": "¿Sin tiempo en el aeropuerto? Compra en la tienda duty-free de dentro del control y llévatelo en la mano.",

  "s3": "En Corea — devolución de IVA y zonas de compras",
  "s3s": "Dónde gastarlo y cómo vuelve el IVA. En corto: en Corea la devolución suele hacerse en la caja, no en el aeropuerto.",
  "taxHead": "Pregunta en la caja",
  "tax1": "Gasta ₩15,000 o más en una tienda (menos de ₩1,000,000 por compra y hasta ₩5,000,000 en todo el viaje) y enseña el pasaporte original: el IVA se descuenta en el momento.",
  "tax2": "Busca la pegatina Tax Free. El registro es por sucursal: la misma marca puede devolver en una tienda y no en otra.",
  "tax3": "¿Compra grande? Guarda el recibo y el artículo sin abrir; un mostrador de devolución o un kiosco del aeropuerto atiende los recibos de más de ₩1,000,000.",
  "areaHead": "Dónde gastarlo",
  "areaGo": "Abrir la zona →",

  "s4": "Al volver a casa — reabastece K-Beauty en todo el mundo",
  "s4s": "El protector solar, las mascarillas y los ampollas que volverás a querer el mes que viene. Esta estantería está reservada — y por ahora está vacía a propósito.",
  "waitHead": "Esperando la aprobación de socios — todavía sin enlaces",
  "waitBody": "Estamos esperando la aprobación de afiliado de las tiendas de K-Beauty con envío internacional a las que pedimos colaborar. Hasta que haya un socio confirmado, aquí no hay enlace: no vamos a poner un enlace no aprobado haciendo ver que es de un socio.",
  "wait1": "Protector solar — ese SPF de Olive Young",
  "wait2": "Mascarillas — en caja, no de una en una",
  "wait3": "Ampollas y sérums — el frasco de 30 días",
  "wait4": "Lip tint y cushion — el tono que no encuentras en casa",
  "waitNote": "Cuando una tienda esté aprobada aparecerá en esta estantería con su nombre, el precio que vimos y el día en que lo comprobamos — la misma tarjeta de arriba.",

  "note": "Cómo se mantiene gratis esta página: cuando un enlace de socio da una pequeña comisión, a ti no te cuesta nada más; los 109 lugares comprobados, las 39 frases en coreano y todas las herramientas siguen siendo gratis y sin cuenta. Sin red publicitaria y sin ventanas.",
  "back": "¿Todavía no vas a comprar? Empieza por lo gratis:",
  "places": "Los 109 lugares — gratis",
  "kv": "109 lugares · 39 frases · ₩0",
  "tools": "Todas las herramientas gratis",
  "home": "Korea Travel Bible",
  "legal": "Korea Travel Bible · página independiente, no es una agencia: los cupones se compran al socio que figura en cada tarjeta, con sus condiciones y su política de reembolso. Los precios y el stock se leen del socio en la fecha marcada en la tarjeta y pueden cambiar. Google Analytics 4 cuenta las visitas de forma anónima; un script de clics informa de los clics en los enlaces que escribimos a mano.",
  "aff": "<b>Aviso de afiliación:</b> los botones de Klook de esta página son enlaces de socio (afiliado). Si reservas a través de uno, Korea Travel Bible puede recibir una pequeña comisión sin coste adicional para ti.",
  "ads": "<b>Sin scripts de publicidad:</b> este sitio no tiene red publicitaria ni escribe cookies de anuncios. Detalles en la <a href=\"/privacy.html\">política de privacidad</a>.",
 },
}
# fmt: on

GA_HEAD = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-LZJCQWM2YS"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  if (!/[?&]qa=1(?:&|$)/.test(location.search)) gtag('config', 'G-LZJCQWM2YS');
</script>"""

# The Chinese edition is google-zero (2026-12-27, same rule as 836 on the cn home,
# and as build_booking.py): no googletagmanager.com request, no Clarity — events go
# to the first-party /__ktb/e beacon (own Worker + D1) through ktb-analytics.js only.
GA_CN = """<!-- google-zero on the Simplified Chinese edition: no Google tag, first-party /__ktb/e beacon only -->"""

TRAVELPAYOUTS = """<!-- Travelpayouts Drive (affiliate link automation, account 613450) -->
<script nowprocket data-noptimize="1" data-cfasync="false" data-wpfc-render="false" seraph-accel-crit="1" data-no-defer="1" data-cmp-ab="2"> (function () { var script = document.createElement("script"); script.async = 1; script.setAttribute("data-cmp-ab","2"); script.src = 'https://tp-em.com/NjEzNDUw.js?t=613450'; document.head.appendChild(script); })(); </script>"""

TRACK = """<script>
/* One event per tap on a shop card: which partner, which slot, which language —
   never who. Same label shape as /hub/booking/ (data-partner · data-category ·
   data-placement · data-lang). */
(function(){
document.addEventListener("click",function(e){
  var a=e.target.closest&&e.target.closest("a.ds-bk-go");if(!a||!window.gtag)return;
  var li=a.closest(".ds-bk-c");
  try{gtag("event","affiliate_click",{
    partner:a.getAttribute("data-partner")||a.hostname.replace(/^www\\./,""),
    category:a.getAttribute("data-category")||"",
    placement:a.getAttribute("data-placement")||"shop",
    section:li?li.getAttribute("data-sec"):"",
    lang:a.getAttribute("data-lang")||document.documentElement.lang,
    page_path:location.pathname});}catch(err){}
},true);
})();
</script>"""


# ---- 849 (2026-12-27): cosmetic-clinic VAT refund ended + safe-clinic checklist ------
# Facts checked 2026-12-27 from the statute text and the 849 source pack:
#   Restriction of Special Taxation Act Art. 107-3 — the special VAT refund for
#   cosmetic medical services to foreign tourists ended for services supplied on
#   2025-12-31; claims were due within 3 months (last day 2026-03-31);
#   Act No. 22152 (passed 2026-12-02, promulgated 2026-12-22, effective 2027-01-01)
#   has no reinstatement clause; two reinstatement bills (2026-04-10, 2026-08-13)
#   are pending. Medical Korea Registered Hospitals is the official registration check.
# Guard: no clinic names, no prices/discounts, no booking or referral, no effect claims.
STATUTE_URL = "https://www.law.go.kr/lsLinkProc.do?joNo=010703000&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=2"
MEDKOREA_URL = "https://www.medicalkorea.or.kr/en/registeredhospitals"

CLINIC = {
 "en": {
  "h": "Can tourists still get a VAT refund for cosmetic procedures in Korea in 2026–2027?",
  "lead": "As of 2026-12-27, no. The special VAT refund for cosmetic medical services given to foreign tourists ended for services supplied on 2025-12-31, and the claim window for 2025 procedures closed on 2026-03-31. Act No. 22152 (promulgated 2026-12-22, effective 2027-01-01) has no reinstatement clause, so 2027 has no refund either.",
  "head": "Cosmetic clinic VAT refund — 5 questions",
  "q": [
   "If I have a cosmetic skin or plastic surgery procedure in Korea in 2026 or 2027, can I get the VAT back?",
   "Can I still claim a refund for a procedure I had in 2025?",
   "Did the December 2026 tax amendment bring the refund back for 2027?",
   "With no refund, what should I check on a written quote before paying?",
   "How is this different from disease treatment or regular shopping tax refunds?"
  ],
  "a": [
   "No. Under Article 107-3 of the Restriction of Special Taxation Act, the refund applied only to services supplied through 2025-12-31. Services received on or after 2026-01-01 are not eligible.",
   "No. Claims had to be filed within 3 months of the service supply date, so 2025-12-31 was the last service date and 2026-03-31 the final deadline. That deadline has passed as of 2026-12-27.",
   "No. Act No. 22152, passed 2026-12-02 and promulgated 2026-12-22 (effective 2027-01-01), neither restores nor extends Article 107-3. Two reinstatement bills (introduced 2026-04-10 and 2026-08-13) are still pending in the National Assembly and are not confirmed.",
   "Confirm in writing the final total including 10% VAT, any extra charges (interpretation, anesthesia, consumables, add-ons), and the cancellation and refund rules. Keep the receipt, a copy of the medical record and your signed consent form. Check whether the clinic is registered as a foreign-patient-attracting medical institution on Medical Korea (registration only, not a quality guarantee).",
   "Medical care for disease treatment is VAT-exempt under separate rules, and the departure tax refund on cosmetics, clothing and other retail goods is a different system. Confirm the tax treatment with the clinic."
  ],
  "src": 'Official statute (Article 107-3, Restriction of Special Taxation Act, checked 2026-12-27): <a href="' + STATUTE_URL + '" target="_blank" rel="noopener">National Law Information Center</a> · Registered foreign-patient medical institutions: <a href="' + MEDKOREA_URL + '" target="_blank" rel="noopener">Medical Korea Registered Hospitals</a> (registration check only, not a quality guarantee).',
  "note": "As of 2026-12-27 · Prepared with AI assistance by Korea Travel Bible. Travel information only — not medical or legal advice."
 },
 "ja": {
  "h": "2026〜2027年の韓国で、美容医療の付加価値税（VAT）還付はまだ受けられますか？",
  "lead": "2026-12-27 時点では受けられません。外国人観光客の美容医療サービスに対する付加価値税還付特例は 2025-12-31 提供分で終了し、2025年分の申請期限（2026-03-31）もすでに過ぎています。2026-12-22 公布・2027-01-01 施行の改正法（法律第22152号）にも再導入の規定はなく、2027年も還付はありません。",
  "head": "美容医療の還付に関するよくある質問 5",
  "q": [
   "2026年に韓国で美容皮膚・整形の施術を受けた場合、付加価値税は戻りますか？",
   "2025年に受けた施術の還付は、今からでも申請できますか？",
   "2026年12月の税制改正で、2027年の美容医療還付は復活しましたか？",
   "還付がない分、支払い前に見積書で何を確認すべきですか？",
   "病気の治療や一般の買い物の免税とはどう違いますか？"
  ],
  "a": [
   "いいえ。租税特例制限法第107条の3の還付特例は、2025-12-31 までに提供された医療サービスが対象でした。2026-01-01 以降の施術は対象外です。",
   "できません。申請はサービス提供日から3か月以内で、2025-12-31 の施術の最終期限は 2026-03-31 でした。2026-12-27 時点で期限は過ぎています。",
   "していません。2026-12-02 に国会を通過し 2026-12-22 に公布された法律第22152号（2027-01-01 施行）に、第107条の3の延長・再導入はありません。再導入を求める2法案（2026-04-10・2026-08-13 提出）は国会で審議中で、確定していません。",
   "10% の付加価値税を含む最終金額、追加費用（通訳費・麻酔費・消耗品費・追加施術）、キャンセルと返金の規定を書面で確認し、領収書・同意書・診療記録の写しを保管してください。施術機関が外国人患者誘致医療機関として登録されているかは Medical Korea で確認できます（登録の確認のみで、品質の保証ではありません）。",
   "疾病の治療を目的とする診療は別のルールで免税、化粧品や衣類などの購入品の出国時還付は別制度です。課税区分は医療機関に確認してください。"
  ],
  "src": '法令原文（租税特例制限法 第107条の3、2026-12-27 確認）：<a href="' + STATUTE_URL + '" target="_blank" rel="noopener">韓国法令情報センター</a> · 外国人患者誘致医療機関の登録検索：<a href="' + MEDKOREA_URL + '" target="_blank" rel="noopener">Medical Korea Registered Hospitals</a>（登録の確認のみで、品質の保証ではありません）。',
  "note": "2026-12-27 時点 · 本内容はソウル攻略 · Korea Travel Bible が AI の補助で整理した旅行情報です。医療・法律上の助言ではありません。"
 },
 "tw": {
  "h": "2026–2027 年外國旅客在韓國做美容醫療項目還能退增值稅嗎？",
  "lead": "截至 2026-12-27，不行。外國旅客美容醫療服務的增值稅退稅特例已於 2025-12-31 截止，2025 年項目的最終申請期限（2026-03-31）也已屆滿。2026-12-22 公布、2027-01-01 施行的第22152號修正法未納入再導入條款，2027 年同樣沒有退稅。",
  "head": "醫美退稅常見問題 5 題",
  "q": [
   "2026 年在韓國做美容皮膚或整形項目，還能申請退增值稅嗎？",
   "2025 年底完成的項目，現在還能補辦退稅嗎？",
   "2026 年底通過的稅法修正有恢復 2027 年醫美退稅嗎？",
   "既然沒有退稅，付款前應在報價單上確認哪些重點？",
   "這和疾病治療免稅或一般購物退稅有何不同？"
  ],
  "a": [
   "不能。依《租稅特例限制法》第107條之3，退稅特例僅適用於 2025-12-31 前提供的醫療服務，2026-01-01 起接受的項目均不適用。",
   "不能。申請須於醫療服務提供日起 3 個月內辦理，2025-12-31 施作項目的最終期限為 2026-03-31，截至 2026-12-27 已過期。",
   "沒有。2026-12-02 國會通過、2026-12-22 公布的第22152號修正法（2027-01-01 施行）未恢復或延長第107條之3。國會另有兩項再導入提案（2026-04-10、2026-08-13 提出）仍在審議中，尚未確定。",
   "請取得書面報價單，確認包含 10% 增值稅的最終應付金額、額外費用（翻譯費、麻醉費、耗材費與追加項目）、取消與退款規定，並妥善保存收據、同意書與病歷影本。也可在 Medical Korea 查詢該機構是否為官方登錄的外國人患者招攬醫療機構（僅核對登錄狀態，非品質保證）。",
   "以疾病治療為目的的醫療屬免稅，與美容目的不同；化妝品與服飾等一般商品的購物退稅則是另一套獨立制度。個別項目是否課稅，請向醫療機構確認。"
  ],
  "src": '法規原文（《租稅特例限制法》第107條之3，2026-12-27 確認）：<a href="' + STATUTE_URL + '" target="_blank" rel="noopener">韓國國家法令情報中心</a> · 外國人患者招攬醫療機構登錄查詢：<a href="' + MEDKOREA_URL + '" target="_blank" rel="noopener">Medical Korea Registered Hospitals</a>（僅核對登錄狀態，非品質保證）。',
  "note": "截至 2026-12-27 · 本內容由首爾攻略 · Korea Travel Bible 在 AI 輔助下整理，僅供旅遊資訊參考，不構成醫療或法律建議。"
 },
 "cn": {
  "h": "2026–2027 年外国游客在韩国做医美项目还能办理增值税退税吗？",
  "lead": "截至 2026-12-27，不能。外国游客美容医疗服务的增值税退税特例已于 2025-12-31 截止，2025 年项目的最终申请期限（2026-03-31）也已过期。2026-12-22 公布、2027-01-01 施行的第22152号修正法未包含再导入条款，2027 年同样没有退税。",
  "head": "医美退税常见问题 5 题",
  "q": [
   "2026 年去韩国做美容皮肤或整形项目，还能退增值税吗？",
   "2025 年底做的项目，现在还能补办退税申请吗？",
   "2026 年底的新税法修正案是否恢复了 2027 年医美退税？",
   "没有退税的情况下，付款前报价单需要核对什么？",
   "这与疾病治疗免税及普通购物退税有什么区别？"
  ],
  "a": [
   "不能。依据《租税特例限制法》第107条之3，退税仅适用于 2025-12-31 前提供的医疗服务，2026-01-01 起接受的项目均不享受退税。",
   "不能。申请须在服务提供日起 3 个月内完成，2025-12-31 项目的最晚申请日为 2026-03-31，截至 2026-12-27 已过期。",
   "没有。2026-12-02 国会通过、2026-12-22 公布的第22152号修正法（2027-01-01 施行）未恢复或延长第107条之3。国会另有两项再导入提案（2026-04-10、2026-08-13 提出）仍处审议阶段，尚未确定。",
   "请索取书面报价单，确认包含 10% 增值税的最终结算金额、额外费用（翻译费、麻醉费、耗材费及追加项目）、取消与退款规则，并保留收据、同意书和诊疗记录复印件。也可在 Medical Korea 查询该机构是否为官方登记的外国患者招揽医疗机构（仅确认登记状态，不代表品质保证）。",
   "出于疾病治疗目的的诊疗原本属于免税范围；化妆品、服饰等普通商品的购物退税属于独立制度，请勿混淆。具体税务处理请向医疗机构确认。"
  ],
  "src": '法规原文（《租税特例限制法》第107条之3，2026-12-27 确认）：<a href="' + STATUTE_URL + '" target="_blank" rel="noopener">韩国国家法令信息中心</a> · 外国患者招揽医疗机构登记查询：<a href="' + MEDKOREA_URL + '" target="_blank" rel="noopener">Medical Korea Registered Hospitals</a>（仅确认登记状态，不代表品质保证）。',
  "note": "截至 2026-12-27 · 本内容由首尔攻略（Korea Travel Bible）在 AI 辅助下整理，仅供旅行信息参考，不构成医疗或法律建议。"
 },
 "es": {
  "h": "¿Pueden los turistas recuperar el IVA de un tratamiento estético en Corea en 2026–2027?",
  "lead": "A 2026-12-27, no. La devolución especial del IVA para servicios médicos estéticos a turistas extranjeros terminó con los servicios prestados el 2025-12-31, y el plazo para reclamar los de 2025 venció el 2026-03-31. La Ley n.º 22152 (promulgada el 2026-12-22, vigente desde el 2027-01-01) no la restablece, así que en 2027 tampoco hay devolución.",
  "head": "Devolución del IVA en clínicas estéticas: 5 preguntas",
  "q": [
   "Si me hago un tratamiento estético o de cirugía plástica en Corea en 2026 o 2027, ¿puedo recuperar el IVA?",
   "¿Puedo reclamar todavía la devolución de un tratamiento de 2025?",
   "¿La reforma tributaria de diciembre de 2026 recuperó la devolución para 2027?",
   "Sin devolución, ¿qué debo revisar en el presupuesto por escrito antes de pagar?",
   "¿En qué se diferencia del tratamiento de enfermedades o de la devolución por compras?"
  ],
  "a": [
   "No. Según el artículo 107-3 de la Ley de Restricción de Exenciones Tributarias (Restriction of Special Taxation Act), la devolución solo cubría servicios prestados hasta el 2025-12-31. Los recibidos desde el 2026-01-01 no son elegibles.",
   "No. La solicitud debía presentarse en los 3 meses siguientes a la fecha del servicio: el último servicio fue el 2025-12-31 y el plazo final, el 2026-03-31. A 2026-12-27 ya venció.",
   "No. La Ley n.º 22152, aprobada el 2026-12-02 y promulgada el 2026-12-22 (vigente desde el 2027-01-01), no restablece ni prorroga el artículo 107-3. Dos proyectos para restablecerla (presentados el 2026-04-10 y el 2026-08-13) siguen en trámite en la Asamblea Nacional y no están aprobados.",
   "Confirma por escrito el importe final con el 10 % de IVA incluido, los cargos adicionales (intérprete, anestesia, consumibles, tratamientos añadidos) y las reglas de cancelación y reembolso. Guarda el recibo, una copia del historial médico y el consentimiento firmado. Puedes comprobar si el centro figura como institución médica registrada para captar pacientes extranjeros en Medical Korea (solo confirma el registro; no garantiza la calidad).",
   "La atención médica para tratar una enfermedad está exenta bajo otras reglas, y la devolución del IVA por cosméticos, ropa y otras compras es un sistema aparte. Confirma el tratamiento fiscal con el centro médico."
  ],
  "src": 'Texto de la ley (artículo 107-3, Ley de Restricción de Exenciones Tributarias, consultado el 2026-12-27): <a href="' + STATUTE_URL + '" target="_blank" rel="noopener">Centro de Información de Leyes de Corea</a> · Instituciones médicas registradas para pacientes extranjeros: <a href="' + MEDKOREA_URL + '" target="_blank" rel="noopener">Medical Korea Registered Hospitals</a> (solo confirma el registro; no garantiza la calidad).',
  "note": "A 2026-12-27 · Preparado con asistencia de IA por Korea Travel Bible. Solo información de viaje, no asesoramiento médico ni legal."
 },
}

SHOP_CSS = """<style>
/* /hub/shop/ — a few pieces that /hub/booking/ does not already style. The card,
   hero, note and button classes all come from ktb-ds.css · §20. */
.ds-sh-status{display:inline-flex;align-self:flex-start;align-items:center;gap:4px;margin:3px 0 0;
  padding:3px 9px;border-radius:999px;background:#fff1e0;color:#b8551f;font-size:11px;
  font-weight:800;line-height:1.35}
.ds-sh-check{margin:9px 0 0;padding:0;list-style:none;display:grid;gap:7px}
.ds-sh-check li{position:relative;margin:0;padding:0 0 0 20px;font-size:11.9px;line-height:1.52;
  font-weight:600;color:#473a30}
.ds-sh-check li::before{content:"\\2713";position:absolute;left:0;top:0;font-weight:800;
  color:var(--ds-green-ink)}
.ds-sh-h{display:block;margin:0;font-size:13px;font-weight:800;line-height:1.32;color:var(--ds-ink)}
.ds-sh-go{display:inline-flex;align-items:center;min-height:44px;margin:1px 0 -9px;
  font-size:12.5px;font-weight:800;color:var(--ds-coral-deep);text-decoration:underline;
  text-underline-offset:2px;text-decoration-thickness:.6px}
.ds-sh-wait{margin:9px 0 0;padding:0;list-style:none;display:grid;gap:6px}
.ds-sh-wait li{position:relative;padding:0 0 0 18px;font-size:12.2px;font-weight:700;
  line-height:1.42;color:var(--ds-ink)}
.ds-sh-wait li::before{content:"\\00b7";position:absolute;left:2px;top:-1px;font-weight:900;
  color:var(--ds-coral)}
.ds-sh-sec-note{margin:9px 0 0}
.ds-sh-faq{margin:9px 0 0;display:grid;gap:8px}
.ds-sh-faq-i{margin:0}
.ds-sh-faq dt{font-size:12.4px;font-weight:800;line-height:1.45;color:var(--ds-ink)}
.ds-sh-faq dd{margin:2px 0 0;font-size:11.9px;font-weight:600;line-height:1.52;color:#473a30}
.ds-sh-faq a{color:var(--ds-coral-deep);font-weight:700}
@media (prefers-color-scheme:dark){
  .ds-sh-faq dt{color:#f6ece5}
  .ds-sh-faq dd{color:#c3b0a6}
  .ds-sh-check li{color:#c3b0a6}
  .ds-sh-wait li{color:#f6ece5}
  .ds-sh-h{color:#f6ece5}
  .ds-sh-status{background:#3a2a1c;color:#f0b27a}
}
</style>"""


def esc(s: str) -> str:
    return html.escape(s, quote=True)


# -- Korea Grand Sale 2027 checked deals (2026-12-25, ends 2027-02-13) --
# Source: MCST press release + official site; unconfirmed terms stay labelled.
GRAND = {'en': {'h': 'Korea Grand Sale 2027 — checked deals', 's': '23 Dec 2026 – 13 Feb 2027, for foreign visitors. Checked 25 Dec 2026 against the official announcement. Welcome Centers: Myeongdong Noon Square 1F, Seoul, daily 11:00–20:00; Gwangbok-ro Fountain Square by Nampo Station exit 7, Busan, daily 12:00–20:00. “Up to” is a ceiling, not a promise — recheck the official site before you go.', 'chk': 'checked 25 Dec 2026', 'nc': 'Not confirmed', 'go': 'Official Korea Grand Sale site', 'items': [('Olive Young', '5% off purchases of ₩100,000 or more, up to ₩20,000; up to 35,000 coupons; all stores including Olive Better.', 'Welcome Center coupon', 'per-person limit and whether it stacks with other discounts'), ('Musinsa', 'Musinsa Store up to 78% off, Musinsa Standard up to 80% season-off.', 'online/offline details not confirmed', 'whether it is foreigner-only, and the actual rate per item'), ('Ktown4u', 'Popular items up to 90% off.', 'online and offline', 'which items and stock, and whether it is foreigner-only'), ('Lotte Duty Free', '25,000 coupons for Welcome Center visitors.', 'collect at a Welcome Center', 'coupon face value and terms of use'), ('Shilla Duty Free', 'Discount coupons by purchase amount, up to ₩40,000; 30,000 coupons.', 'coupon distribution', 'amount tiers and where to collect'), ('Lotte · Shinsegae · Hyundai · Galleria', 'Spend-tier discounts, gift-certificate offers and foreigner membership; differs by store.', 'varies by department store', 'all tier and gift conditions by branch'), ('Lotte Mart', 'Spend-tier discount coupons; Ottogi and Nongshim ramen deals at Zettaplex Seoul Station and Gwangbok branches.', 'ramen deal at those two branches', 'coupon tiers and the ramen discount rate'), ('UnionPay', 'Up to 20% off when paying with an app-registered card at major stores.', 'app-registered card payment', 'participating store list and per-transaction cap'), ('WOWPASS', 'Busan: up to ₩3,000 instant cashback on payments of ₩10,000 or more at 365 restaurants.', 'foreigner prepaid card, Busan only', 'participating restaurant list and repeat-use limit'), ('Catch Table Global', '130+ restaurants across 10 regions; menu or drink gifts for foreign visitors who reserve and visit.', 'reserve in the app, then visit', 'per-store gift terms and whether solo booking works')]}, 'ja': {'h': '2027 コリアグランドセール — 確認済み特典', 's': '2026年12月23日〜2027年2月13日、外国人旅行者向け。2026年12月25日に公式発表で確認しました。ウェルカムセンター：ソウル・明洞ヌーンスクエア1F 毎日11:00〜20:00、釜山・南浦駅7番出口前の光復路噴水広場 毎日12:00〜20:00。「最大」は上限で保証ではありません。出発前に公式サイトで再確認してください。', 'chk': '2026年12月25日確認', 'nc': '未確認', 'go': 'コリアグランドセール公式サイト', 'items': [('CJオリーブヤング', '10万ウォン以上で5%割引、最大2万ウォン。クーポン最大3万5千枚、オリーブベター含む全国全店舗。', 'ウェルカムセンター専用クーポン', '1人あたりの枚数、他割引との併用可否'), ('ムシンサ', 'ムシンサストア最大78%、ムシンサスタンダード最大80%シーズンオフ。', 'オン・オフラインの詳細は未確認', '外国人専用かどうか、品目別の実際の割引率'), ('Ktown4u', '人気商品最大90%割引。', 'オン・オフライン', '対象品目・在庫、外国人専用かどうか'), ('ロッテ免税店', 'ウェルカムセンター訪問者専用クーポン2万5千部。', 'ウェルカムセンターで受領', 'クーポンの額面と使用条件'), ('新羅免税店', '購入金額別に最大4万ウォン割引の専用クーポン3万枚。', 'クーポン配布', '金額区分と受領場所'), ('ロッテ・新世界・現代・ギャラリア百貨店', '購入金額別の割引・商品券進呈・外国人メンバーシップ。店舗ごとに異なります。', '百貨店ごとに異なる', '支店別の区分・進呈条件すべて'), ('ロッテマート', '購入金額別の割引クーポン。ゼタプレックスソウル駅・光復店ではオットゥギ・農心ラーメン割引。', 'ラーメン特典は該当2店舗', 'クーポン区分とラーメン割引率'), ('銀聯（UnionPay）', '主要店舗でアプリ登録カード決済時に最大20%割引。', 'アプリ登録カード決済', '対象店舗一覧と1件あたりの上限'), ('WOWPASS', '釜山の飲食店365か所で1万ウォン以上決済時に最大3千ウォン即時還付。', '外国人専用プリペイドカード、釜山限定', '参加飲食店一覧と還付回数の制限'), ('キャッチテーブル グローバル', '全国10地域の飲食店130か所以上。予約して訪問した外国人に主要メニュー・ドリンク進呈など。', 'アプリ予約後に訪問', '店舗別の進呈条件、一人予約が可能かどうか')]}, 'tw': {'h': '2027 韓國大促銷（Korea Grand Sale）— 已核對優惠', 's': '2026年12月23日〜2027年2月13日，外國旅客專屬。2026年12月25日依官方公告核對。迎賓中心：首爾明洞 Noon Square 1F 每日 11:00〜20:00；釜山南浦站7號出口前光復路噴泉廣場 每日 12:00〜20:00。「最高」是上限不是保證，出發前請再看官方網站。', 'chk': '2026年12月25日核對', 'nc': '尚未確認', 'go': '韓國大促銷官方網站', 'items': [('CJ Olive Young', '消費滿10萬韓元享5%折扣，最高2萬韓元；優惠券最多3萬5千張，全國所有門市（含 Olive Better）。', '迎賓中心專用優惠券', '每人張數、能否與其他折扣併用'), ('Musinsa', 'Musinsa Store 最高78% off，Musinsa Standard 季末出清最高80% off。', '線上／線下細節尚未確認', '是否外國人專屬、各品項實際折扣'), ('Ktown4u', '熱門商品最高90% off。', '線上與線下', '品項與庫存、是否外國人專屬'), ('樂天免稅店', '迎賓中心訪客專用優惠券2萬5千份。', '在迎賓中心領取', '優惠券面額與使用條件'), ('新羅免稅店', '依消費金額最高折4萬韓元的專用優惠券3萬張。', '發放優惠券', '金額級距與領取地點'), ('樂天・新世界・現代・Galleria 百貨', '依消費金額折扣、贈商品券、外國人會員，各店不同。', '依百貨公司而異', '各分店級距與贈送條件全部'), ('樂天超市', '依消費金額折扣券；Zettaplex 首爾站與光復店有不倒翁、農心泡麵優惠。', '泡麵優惠限該2店', '優惠券級距與泡麵折扣率'), ('銀聯 UnionPay', '在主要門市以 App 登錄卡付款最高20% off。', 'App 登錄卡付款', '參加門市名單與每筆上限'), ('WOWPASS', '釜山365家餐廳消費滿1萬韓元，最高即時回饋3千韓元。', '外國人專用預付卡，限釜山', '參加餐廳名單與回饋次數限制'), ('Catch Table Global', '全國10個地區130多家餐廳；預約並到店的外國旅客可獲主餐或飲品贈送等。', 'App 預約後到店', '各店贈送條件、一人能否預約')]}}
GRAND_URL = "https://en.koreagrandsale.co.kr/?utm_source=koreatravelbible&utm_medium=referral&utm_campaign=grand_sale"

GRAND['es'] = {'h': 'Korea Grand Sale 2027 — ofertas comprobadas', 's': '23 dic 2026 – 13 feb 2027, para visitantes extranjeros. Comprobado el 25 dic 2026 contra el anuncio oficial. Welcome Centers: Myeongdong Noon Square 1F, Seúl, 11:00–20:00 diario; plaza Gwangbok-ro frente a la salida 7 de Nampo, Busan, 12:00–20:00 diario. «Hasta» es un techo, no una promesa: vuelve a comprobar el sitio oficial antes de ir.', 'chk': 'comprobado 25 dic 2026', 'nc': 'No confirmado', 'go': 'Sitio oficial Korea Grand Sale', 'items': [('Olive Young', '5% en compras de ₩100.000 o más, hasta ₩20.000; hasta 35.000 cupones; todas las tiendas.', 'cupón del Welcome Center', 'límite por persona y si se combina con otros descuentos'), ('Musinsa', 'Musinsa Store hasta 78% y Musinsa Standard hasta 80% de fin de temporada.', 'detalles online/offline no confirmados', 'si es solo para extranjeros y la tasa real por artículo'), ('Ktown4u', 'Artículos populares hasta 90%.', 'online y offline', 'qué artículos, stock y si es solo para extranjeros'), ('Lotte Duty Free', '25.000 cupones para visitantes del Welcome Center.', 'recoger en un Welcome Center', 'valor del cupón y condiciones'), ('Shilla Duty Free', 'Cupones según importe, hasta ₩40.000; 30.000 cupones.', 'reparto de cupones', 'tramos de importe y dónde recoger'), ('Lotte · Shinsegae · Hyundai · Galleria', 'Descuentos por importe, vales regalo y membresía extranjera; varía por tienda.', 'varía por centro comercial', 'todas las condiciones por sucursal'), ('Lotte Mart', 'Cupones por importe; ofertas de ramen Ottogi y Nongshim en Zettaplex Seoul Station y Gwangbok.', 'ramen solo en esas dos sucursales', 'tramos de cupón y tasa del ramen'), ('UnionPay', 'Hasta 20% pagando con tarjeta registrada en la app en tiendas principales.', 'pago con tarjeta registrada en la app', 'tiendas participantes y tope por operación'), ('WOWPASS', 'Busan: hasta ₩3.000 de reembolso instantáneo en pagos de ₩10.000 o más en 365 restaurantes.', 'tarjeta prepago extranjera, solo Busan', 'lista de restaurantes y límite de repetición'), ('Catch Table Global', '130+ restaurantes en 10 regiones; regalos de menú o bebida al reservar y visitar.', 'reserva en la app y visita', 'condiciones por tienda y si se puede reservar en solitario')]}
GRAND['cn'] = {'h': '2027 韩国大促销（Korea Grand Sale）— 已核对优惠', 's': '2026年12月23日–2027年2月13日，面向外国游客。2026年12月25日依官方公告核对。迎宾中心：首尔明洞 Noon Square 1F 每日 11:00–20:00；釜山南浦站7号出口前光复路喷泉广场 每日 12:00–20:00。「最高」是上限不是保证，出发前请再看官方网站。', 'chk': '2026年12月25日核对', 'nc': '尚未确认', 'go': 'Korea Grand Sale 官方网站', 'items': [('Olive Young', '消费满10万韩元享5%折扣，最高2万韩元；优惠券最多3万5千张，全国所有门店。', '迎宾中心专用优惠券', '每人张数、能否与其他折扣叠加'), ('Musinsa', 'Musinsa Store 最高78% off，Musinsa Standard 季末清仓最高80% off。', '线上／线下细节尚未确认', '是否外国人专属、各品项实际折扣'), ('Ktown4u', '热门商品最高90% off。', '线上与线下', '品项与库存、是否外国人专属'), ('乐天免税店', '迎宾中心访客专用优惠券2万5千份。', '在迎宾中心领取', '优惠券面额与使用条件'), ('新罗免税店', '依消费金额最高折4万韩元的专用优惠券3万张。', '发放优惠券', '金额级距与领取地点'), ('乐天・新世界・现代・Galleria 百货', '依消费金额折扣、赠商品券、外国人会员，各店不同。', '依百货公司而异', '各分店级距与赠送条件全部'), ('乐天超市', '依消费金额折扣券；Zettaplex 首尔站与光复店有不倒翁、农心泡面优惠。', '泡面优惠限该2店', '优惠券级距与泡面折扣率'), ('银联 UnionPay', '在主要门店以 App 登记卡付款最高20% off。', 'App 登记卡付款', '参加门店名单与每笔上限'), ('WOWPASS', '釜山365家餐厅消费满1万韩元，最高即时返现3千韩元。', '外国人专用预付卡，限釜山', '参加餐厅名单与返现次数限制'), ('Catch Table Global', '全国10个地区130多家餐厅；预约并到店的外国游客可获主餐或饮品赠送等。', 'App 预约后到店', '各店赠送条件、一人能否预约')]}


def grand_section(lang: str) -> str:
    if lang not in GRAND:
        return ""
    g = GRAND[lang]
    lis = []
    for name, cond, how, nc in g["items"]:
        lis.append(
            '      <li class="ds-bk-c" data-sec="grand-sale">\n'
            '        <div class="ds-bk-top"><span class="ds-bk-op">Korea Grand Sale</span>'
            '<span class="ds-bk-chk">' + esc(g["chk"]) + '</span></div>\n'
            '        <p class="ds-bk-t">' + esc(name) + '</p>\n'
            '        <p class="ds-bk-s">' + esc(cond) + '</p>\n'
            '        <p class="ds-bk-s">' + esc(how) + ' · ' + esc(g["nc"]) + ': ' + esc(nc) + '</p>\n'
            '      </li>')
    return (
        '  <section class="ds-bk-sec" id="grand-sale">\n'
        '    <h2 class="ds-bk-sec-h">' + esc(g["h"]) + '</h2>\n'
        '    <p class="ds-bk-sec-s">' + esc(g["s"]) + '</p>\n'
        '    <ul class="ds-bk-list">\n' + "\n".join(lis) + '\n    </ul>\n'
        '    <p class="ds-sh-sec-note"><a class="ds-sh-go" href="' + GRAND_URL + '"'
        ' target="_blank" rel="noopener">' + esc(g["go"]) + '</a></p>\n'
        '  </section>\n')



def build(lang: str) -> str:
    _folder, html_lang, canon, _locale = LANGS[lang]
    T_ = T[lang]
    title, desc = T_["title"], T_["desc"]
    if len(title) > 60:
        raise SystemExit(f"{lang}: title is {len(title)} characters (max 60): {title}")
    if len(desc) > 160:
        raise SystemExit(f"{lang}: desc is {len(desc)} characters (max 160): {desc}")

    alts = "\n".join(
        f'<link rel="alternate" hreflang="{hl}" href="{href}">' for hl, href in ALT)

    bar_parts = []
    for code, path, label, hl in BAR:
        current = ' aria-current="page"' if code == lang else ""
        bar_parts.append(
            f'<a href="{path}" hreflang="{hl}" lang="{hl}"{current}>{label}</a>')
    bar = "".join(bar_parts)

    # -- the five Klook cards, section by section
    secs = []
    for n in (1, 2):
        lis = []
        for key, sec, category, href in CARDS:
            if sec != n:
                continue
            status = ""
            st_key = key + "_st"
            chk_txt = T_.get(key + "_chk", T_["chk"])
            if st_key in T_:
                status = f'        <span class="ds-sh-status">{esc(T_[st_key])}</span>\n'
            lis.append(
                '      <li class="ds-bk-c" data-sec="{sec}">\n'
                '        <div class="ds-bk-top"><span class="ds-bk-aff">{badge}</span>'
                '<span class="ds-bk-op">Klook</span>'
                '<span class="ds-bk-chk">{chk}</span></div>\n'
                '        <p class="ds-bk-t">{t}</p>\n'
                '        <p class="ds-bk-s">{s}</p>\n'
                '{status}'
                '        <p class="ds-bk-price">{p}</p>\n'
                '        <p class="ds-bk-s">{ps}</p>\n'
                '        <a class="ds-bk-go" href="{href}" target="_blank" rel="sponsored noopener"'
                ' data-partner="klook" data-category="{cat}" data-lang="{lang}"'
                ' data-placement="shop-s{n}">{cta}</a>\n'
                '      </li>'.format(
                    sec=sec, badge=esc(T_["badge"]), chk=esc(chk_txt),
                    t=esc(T_[key + "_t"]), s=esc(T_[key + "_s"]), status=status,
                    p=esc(T_[key + "_p"]), ps=esc(T_[key + "_ps"]),
                    href=esc(href), cat=category, lang=lang, n=n, cta=esc(T_[key + "_c"])))
        cards = "\n".join(lis)
        if n == 1:
            extra = ""
        else:
            checks = "\n".join(
                f'        <li>{esc(T_[f"check{i}"])}</li>' for i in range(1, 7))
            extra = (
                '  <div class="ds-bk-note" id="pickup">\n'
                '    <span class="ds-sh-h">{h}</span>\n'
                '    <ul class="ds-sh-check">\n{checks}\n    </ul>\n'
                '  </div>\n'.format(h=esc(T_["checkHead"]), checks=checks))
        secs.append(
            '  <section class="ds-bk-sec" id="s{n}">\n'
            '    <h2 class="ds-bk-sec-h">{h}</h2>\n'
            '    <p class="ds-bk-sec-s">{s}</p>\n'
            '    <ul class="ds-bk-list">\n{cards}\n    </ul>\n'
            '{extra}'
            '  </section>'.format(n=n, h=esc(T_[f"s{n}"]), s=esc(T_[f"s{n}s"]),
                                 cards=cards, extra=extra))

    # -- §3 tax refund facts + shopping areas (internal links only)
    tax_link, tax_label = TAX_LINK[lang]
    tax_items = "\n".join(
        f'        <li>{esc(T_[f"tax{i}"])}</li>' for i in (1, 2, 3))
    area_lis = []
    for href, name, adesc in AREAS[lang]:
        area_lis.append(
            '      <li class="ds-bk-c">\n'
            '        <p class="ds-bk-t">{name}</p>\n'
            '        <p class="ds-bk-s">{desc}</p>\n'
            '        <a class="ds-sh-go" href="{href}">{go}</a>\n'
            '      </li>'.format(name=esc(name), desc=esc(adesc), href=esc(href),
                               go=esc(T_["areaGo"])))
    sec3 = (
        '  <section class="ds-bk-sec" id="s3">\n'
        '    <h2 class="ds-bk-sec-h">{h}</h2>\n'
        '    <p class="ds-bk-sec-s">{s}</p>\n'
        '    <div class="ds-bk-note" id="tax">\n'
        '      <span class="ds-sh-h">{th}</span>\n'
        '      <ul class="ds-sh-check">\n{tax}\n      </ul>\n'
        '      <p class="ds-sh-sec-note"><a class="ds-sh-go" href="{link}">{label}</a></p>\n'
        '    </div>\n'
        '    <ul class="ds-bk-list">\n{areas}\n    </ul>\n'
        '  </section>'.format(
            h=esc(T_["s3"]), s=esc(T_["s3s"]), th=esc(T_["taxHead"]), tax=tax_items,
            link=esc(tax_link), label=esc(tax_label), areas="\n".join(area_lis)))

    # -- §4 Back Home: reserved shelf, no link at all
    wait_items = "\n".join(
        f'        <li>{esc(T_[f"wait{i}"])}</li>' for i in (1, 2, 3, 4))
    sec4 = (
        '  <section class="ds-bk-sec" id="s4">\n'
        '    <h2 class="ds-bk-sec-h">{h}</h2>\n'
        '    <p class="ds-bk-sec-s">{s}</p>\n'
        '    <div class="ds-bk-note">\n'
        '      <span class="ds-sh-h">{wh}</span>\n'
        '      <p class="ds-bk-s" style="margin-top:5px">{wb}</p>\n'
        '      <ul class="ds-sh-wait">\n{items}\n      </ul>\n'
        '      <p class="ds-bk-s" style="margin-top:8px">{wn}</p>\n'
        '    </div>\n'
        '  </section>'.format(
            h=esc(T_["s4"]), s=esc(T_["s4s"]), wh=esc(T_["waitHead"]),
            wb=esc(T_["waitBody"]), items=wait_items, wn=esc(T_["waitNote"])))

    c = CLINIC[lang]
    faq_items = "\n".join(
        '        <div class="ds-sh-faq-i"><dt>{q}</dt><dd>{a}</dd></div>'.format(q=esc(q), a=esc(a))
        for q, a in zip(c["q"], c["a"]))
    sec_clinic = (
        '  <section class="ds-bk-sec" id="clinic-vat">\n'
        '    <h2 class="ds-bk-sec-h">{h}</h2>\n'
        '    <p class="ds-bk-sec-s">{lead}</p>\n'
        '    <div class="ds-bk-note">\n'
        '      <span class="ds-sh-h">{head}</span>\n'
        '      <dl class="ds-sh-faq">\n{items}\n      </dl>\n'
        '    </div>\n'
        '    <p class="ds-bk-s" style="margin-top:8px">{src}</p>\n'
        '    <p class="ds-sh-sec-note ds-bk-s">{note}</p>\n'
        '  </section>'.format(h=esc(c["h"]), lead=esc(c["lead"]), head=esc(c["head"]),
                             items=faq_items, src=c["src"], note=esc(c["note"])))
    faq_jsonld = (
        '{\n  "@context": "https://schema.org",\n  "@type": "FAQPage",\n'
        '  "inLanguage": "%s",\n  "mainEntity": [\n' % html_lang
        + ",\n".join(
            '    {"@type": "Question", "name": %s, "acceptedAnswer": {"@type": "Answer", "text": %s}}'
            % (json.dumps(q, ensure_ascii=False), json.dumps(a, ensure_ascii=False))
            for q, a in zip(c["q"], c["a"]))
        + '\n  ]\n}')

    jsonld = (
        '{\n'
        '  "@context": "https://schema.org",\n'
        '  "@type": "WebPage",\n'
        f'  "name": "{esc(title)}",\n'
        f'  "url": "{canon}",\n'
        f'  "description": "{esc(desc)}",\n'
        f'  "inLanguage": "{html_lang}",\n'
        '  "isAccessibleForFree": true,\n'
        '  "isPartOf": {"@type": "WebSite", "name": "Korea Travel Bible", "url": "https://koreatravelbible.com/"},\n'
        '  "publisher": {"@type": "Organization", "name": "Korea Travel Bible"}\n'
        '}')

    ga = GA_CN if lang == "cn" else GA_HEAD
    tp = "" if lang == "cn" else TRAVELPAYOUTS + "\n"
    nearby = NEARBY[lang]
    home = HOME[lang]
    man_href = "/cn/manifest-cn.json" if lang == "cn" else "/manifest.json"
    hbk, hbt, hbs, hbgo = BANNER[lang]
    navA, pv, tm, ab, ct = LEGAL_NAV[lang]

    return f"""<!DOCTYPE html>
<html lang="{html_lang}" data-lang-lock="{lang}">
<head>
<meta charset="utf-8">
{ga}
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#fff7f2">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
{alts}
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="{T_['locale']}">
<meta property="og:site_name" content="Korea Travel Bible">
<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-{lang}-1200x630.png">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<script type="application/ld+json">
{jsonld}
</script>
<script type="application/ld+json">
{faq_jsonld}
</script>
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/icons/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">
<link rel="manifest" href="{man_href}">
<link rel="stylesheet" href="/assets/ktb-ds.css?v={VER}">
<link rel="stylesheet" href="/assets/ktb-tabbar.css?v={VER}">
<link rel="stylesheet" href="/assets/ktb-seori.css?v={VER}">
<link rel="stylesheet" href="/assets/ktb-house-banner.css?v={VER}">
{tp}<meta name="apple-mobile-web-app-title" content="Korea 109"><link rel="stylesheet" href="/assets/ktb-install.css?v={VER}">
{SHOP_CSS}
</head>
<body class="ds-page ds-hub">
<header class="ds-top">
  <div class="ds-wrap ds-top-in">
    <a class="ds-brand" href="{home}" aria-label="Korea Travel Bible"><img src="/assets/seori-logo.png" alt="Seori — Korea Travel Bible" width="28" height="28" decoding="async"><b>Korea Travel Bible</b></a>
    <div class="ds-lang" id="langs" role="group" aria-label="{BAR_ARIA[lang]}">{bar}</div>
  </div>
</header>
<main class="ds-wrap">
  <section class="ds-hero ds-bk-hero">
    <span class="ds-hero-k">{esc(T_['kicker'])}</span>
    <h1 class="ds-hero-h">{esc(T_['h1'])}</h1>
    <p class="ds-hero-sub">{esc(T_['sub'])}</p>
    <span class="ds-pill"><b>{esc(T_['free'])}</b> · <span>{esc(T_['pill'])}</span></span>
  </section>

  <p class="ds-bk-note">{esc(T_['topNote'])}</p>

{grand_section(lang)}
{chr(10).join(secs)}

{sec3}

{sec_clinic}

{sec4}

  <p class="ds-bk-note">{esc(T_['note'])}</p>

  <div class="ds-feed-h" style="margin-top:18px"><h2>{esc(T_['back'])}</h2></div>
  <a class="ds-saved" href="{nearby}" id="placesLink" style="margin-top:8px">
    <b>{esc(T_['places'])}</b>
    <span>{esc(T_['kv'])}</span>
  </a>

  <footer class="ds-foot">
    <div class="links">
      <a href="{BOOKING[lang]}">{esc(BOOKING_LABEL[lang])}</a>
      <a href="/tools/">{esc(T_['tools'])}</a>
      <a href="{nearby}">{esc(T_['places'])}</a>
      <a href="{home}" rel="noopener">{esc(T_['home'])}</a>
    </div>
    <p>{esc(T_['legal'])}</p>
  </footer>
</main>

<!-- KTB-HOUSEBANNER · pure HTML + CSS: no script, no iframe, no third-party domain -->
<a class="ktb-hb" data-ktb-placement="shop" href="{nearby}">
  <span class="ktb-hb-top">
    <span class="ktb-hb-txt">
      <span class="ktb-hb-k">{hbk}</span>
      <b class="ktb-hb-t">{hbt}</b>
      <span class="ktb-hb-s">{hbs}</span>
    </span>
    <span class="ktb-hb-go">{hbgo}</span>
  </span>
</a>

<style>
  footer.ktb-legal{{max-width:760px;margin:34px auto 6px;padding:16px 20px 4px;border-top:1px solid rgba(128,128,128,.35);color:inherit;opacity:.92;font-size:.82rem;line-height:1.62;text-align:left;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"PingFang SC","Hiragino Sans","Malgun Gothic",sans-serif;letter-spacing:0}}
  footer.ktb-legal nav{{display:flex;flex-wrap:wrap;gap:4px 14px;margin:0 0 8px;font-size:.84rem;font-weight:700}}
  footer.ktb-legal a{{color:inherit;text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:.5px}}
  footer.ktb-legal p{{margin:0 0 7px;font-size:.82rem;line-height:1.62;color:inherit}}
</style>
<footer class="ktb-legal">
  <nav aria-label="{navA}"><a href="/privacy.html">{pv}</a> · <a href="/terms.html">{tm}</a> · <a href="/about.html">{ab}</a> · <a href="/contact.html">{ct}</a></nav>
  <p>{T_['aff']}</p>
  <p>{T_['ads']}</p>
</footer>
<script src="/assets/ktb-lang-link.js?v={VER}" defer></script>
<script src="/assets/ktb-pass-config.js?v={VER}" defer></script>
<script src="/assets/ktb-track.js?v={VER}" defer></script>
<script src="/assets/ktb-tabbar.js?v={VER}" defer></script>
<script defer src="/assets/ktb-analytics.js?v={VER}"></script>
{TRACK}
<script>
/* ?lang= on an old link -> the address of that edition (same rule as /hub/booking/). */
(function () {{
  function go() {{
    var parts = location.search.replace(/^[?]/, '').split('&');
    var lang = '', keep = [];
    for (var i = 0; i < parts.length; i++) {{
      var p = parts[i];
      if (!p) continue;
      var bits = p.split('=');
      if (bits[0].toLowerCase() !== 'lang') {{ keep.push(p); continue; }}
      var v = (bits[1] || '').toLowerCase();
      if (v === 'zh-hant' || v === 'zh-tw' || v === 'zh') v = 'tw';
      if (v === 'zh-hans' || v === 'zh-cn' || v === 'zh-sg') v = 'cn';
      if (v === 'en' || v === 'ja' || v === 'tw' || v === 'cn' || v === 'es') lang = v;
    }}
    if (!lang) return;
    var path = lang === 'en' ? '/hub/shop/' : '/hub/shop/' + lang + '/';
    location.replace(path + (keep.length ? '?' + keep.join('&') : '') + location.hash);
  }}
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go);
  else go();
}})();
</script>
<script src="/assets/ktb-install.js?v={VER}" defer></script></body>
</html>
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".", help="repository root (default: .)")
    args = ap.parse_args()
    root = Path(args.root).resolve()

    for lang in LANGS:
        folder = LANGS[lang][0]
        out = root / "hub" / "shop" / folder / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        page = build(lang)
        out.write_text(page, encoding="utf-8")
        print(f"wrote {out.relative_to(root)}  ({len(page.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
