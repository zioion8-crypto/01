#!/usr/bin/env python3
"""Build /hub/booking/ — one static page per language (en root + ja · tw · cn · es).

Before 2026-12-15 the page was a single English URL whose five languages were
painted in the browser from a data-i18n dictionary, so a search engine or an AI
crawler could only ever read English there (Red Team audit 2026-12-15, P0-2).
This builder writes the text into the HTML of five addresses instead:

    /hub/booking/            en        (canonical + x-default)
    /hub/booking/ja/         ja
    /hub/booking/tw/         zh-Hant
    /hub/booking/cn/         zh-Hans   (canonical home https://cn.koreatravelbible.com/hub/booking/cn/)
    /hub/booking/es/         es

Each page carries a self-referencing canonical and the same six hreflang
alternates (five languages + x-default), so the five addresses confirm each other.
The language bar is real anchors, not buttons: a crawler follows it, and a reader
lands on the address of their language.

The Simplified Chinese page is the one Baidu reads, so nothing on its render path
waits for a blocked domain: it is google-zero (no gtag.js, no Clarity — 2026-12-27,
the 836 rule), events go to the first-party /__ktb/e beacon through ktb-analytics.js,
and the Travelpayouts Drive script (tp-em.com) is not included at all — its plain
affiliate links need no script.

Card copy lives in scripts/booking_text.py (the five-language string table); the
partner links and their call-to-action labels live here. Re-running this file
regenerates all five pages, so a hand edit to any of them is lost on the next run.

Usage:  python scripts/build_booking.py [--root .]
"""

from __future__ import annotations

import argparse
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import booking_text as BT  # noqa: E402  (the five-language string table)

SITE = "https://koreatravelbible.com"
CN = "https://cn.koreatravelbible.com"

# 2026-12-27: date-derived cache key (same rule as build_open_today / build_shop).
# sync_hub_spots.py bumps every ?v= key to <run date>a each morning; a hardcoded
# stamp here would roll the pages back to an older cache key on regeneration.
VER = __import__("datetime").date.today().strftime("%Y%m%d") + "a"

# language -> (directory under /hub/booking/, <html lang>, canonical URL, og:locale)
LANGS = {
    "en": ("", "en", SITE + "/hub/booking/", "en_US"),
    "ja": ("ja/", "ja", SITE + "/hub/booking/ja/", "ja_JP"),
    "tw": ("tw/", "zh-Hant", SITE + "/hub/booking/tw/", "zh_TW"),
    "cn": ("cn/", "zh-Hans", CN + "/hub/booking/cn/", "zh_CN"),
    "es": ("es/", "es", SITE + "/hub/booking/es/", "es_ES"),
}

# hreflang value -> address. The Chinese edition's canonical home is the cn. host
# (see _cn-worker/README.md, 2026-12-02); the apex /hub/booking/cn/ answers 200 too.
ALT = [
    ("en", SITE + "/hub/booking/"),
    ("ja", SITE + "/hub/booking/ja/"),
    ("zh-Hant", SITE + "/hub/booking/tw/"),
    ("zh-Hans", CN + "/hub/booking/cn/"),
    ("es", SITE + "/hub/booking/es/"),
    ("x-default", SITE + "/hub/booking/"),
]

# The language bar, in the order the site uses everywhere (en · 日本語 · 繁體 · 简体 ·
# Español). The label of each edition is written in its own language; the HTML path
# is the apex one, so the bar works on both hosts.
BAR = [
    ("en", "/hub/booking/", "EN", "en"),
    ("ja", "/hub/booking/ja/", "日本語", "ja"),
    ("tw", "/hub/booking/tw/", "繁體", "zh-Hant"),
    ("cn", "/hub/booking/cn/", "简体", "zh-Hans"),
    ("es", "/hub/booking/es/", "Español", "es"),
]

# Home of each edition (the brand link and the footer's last link).
HOME = {"en": "/", "ja": "/ja/", "tw": "/tw/", "cn": "/cn/", "es": "/es/"}

# Language bar's screen-reader name (the site's existing wording per language).
BAR_ARIA = {
    "en": "Interface language",
    "ja": "表示言語",
    "tw": "介面語言",
    "cn": "界面语言",
    "es": "Idioma de la interfaz",
}

# ---- the fifteen partner cards -------------------------------------------------
# (key, section, partner, category, href, the "when the price was read" key)
# key picks the title/sub text out of booking_text.C; the CTA label out of CTA below.
# 2026-12-15 (P2-4): the AREX ticket was three cards in a row (Klook · KKday · Trip.com,
# $8.60–$8.69). To a reader seeing the section for the first time the only difference was
# the cents, and the three cards pushed everything else down the screen. One card stays —
# the AREX Express on Klook — and the other two sellers are named under it as text links,
# so the choice is still there (and still sends its own affiliate click) without the
# three-look-alike wall. ALT_CARDS holds those secondary sellers: the same hrefs and the
# same GA4 labels, rendered one size down.
CARDS = [
    ("tF", 1, "trip.com", "flight",
     "https://www.anrdoezrs.net/click-101945522-15735051?sid=ktb-flights&url=https%3A%2F%2Fwww.trip.com%2Fflights%2F", "live"),
    ("tH", 1, "trip.com", "hotel",
     "https://www.kqzyfj.com/click-101945522-15735051?sid=ktb-seoul-hotels&url=https%3A%2F%2Fwww.trip.com%2Fhotels%2Flist%3Fcity%3D274", "live"),
    # 2026-12-23: Agoda Global (CJ advertiser 7865252, offer accepted 19:24 KST) —
    # CJ Click URL issued from Links & Products: Evergreen link 17364407
    # (https://www.dpbolvw.net/click-101945522-17364407), deep-linked to Agoda's
    # Seoul city page under publisher PID 101945522 (checked 302 -> agoda.com, 200).
    # No iframe; the card states only what the link does (rates are shown on Agoda).
    ("tAg", 1, "agoda", "hotel",
     "https://www.dpbolvw.net/click-101945522-17364407?sid=ktb-agoda-hotels&url=https%3A%2F%2Fwww.agoda.com%2Fcity%2Fseoul-kr.html", "live"),
    ("tAk", 2, "klook", "airport-rail",
     "https://klook.tp.st/Sk58hvPT", "read"),
    ("tPt", 2, "trip.com", "airport-transfer",
     "https://www.dpbolvw.net/click-101945522-15735051?sid=ktb-icn-pickup&url=https%3A%2F%2Fwww.trip.com%2Fairport-transfers%2Fairport-icn%2F", "live"),
    ("tPw", 2, "welcomepickups", "airport-transfer",
     "https://tp.st/UGLqaGLU", "live"),
    ("tEk", 3, "klook", "esim",
     "https://klook.tp.st/6tnZ3KWJ", "read"),
    ("tEd", 3, "kkday", "esim",
     "https://kkday.tp.st/q4JXjrY0", "read"),
    ("tEa", 3, "airalo", "esim",
     "https://airalo.tp.st/xsyqoCch", "live"),
    ("tK", 4, "trip.com", "rail",
     "https://www.anrdoezrs.net/click-101945522-15735051?sid=ktb-ktx-sb&url=https%3A%2F%2Fwww.trip.com%2Ftrains%2Ftt-common%2Fttlist%3Fdeparturecitycode%3DKR0001%26arrivalcitycode%3DKR0020", "live"),
    ("tX", 5, "trip.com", "tour",
     "https://www.anrdoezrs.net/click-101945522-15735051?sid=ktb-seoul-todo&url=https%3A%2F%2Fwww.trip.com%2Fthings-to-do%2Fexperiences%2Fseoul%2F", "live"),
    ("tT", 5, "getyourguide", "attraction",
     "https://www.getyourguide.com/seoul-l197/seoul-n-seoul-tower-observatory-ticket-t1210829/?partner_id=LG89NEJ&utm_medium=online_publisher", "live"),
    ("tB", 5, "creatrip", "beauty",
     "https://creatrip.com/en/k-beauty?utm_source=AFF-2yll1an&aff_id=AFF-2yll1an", "live"),
    ("tL", 5, "radicalstorage", "luggage",
     "https://radicalstorage.tp.st/t9WlSEgQ", "live"),
]

# The card that keeps a secondary row of sellers: card key -> [(CTA key, partner, href)]
ALT_CARDS = {
    "tAk": [
        ("tAd", "kkday", "https://kkday.tp.st/AIDiHV68"),
        ("tAt", "trip.com",
         "https://www.dpbolvw.net/click-101945522-15735051?sid=ktb-arex-ticket&url=https%3A%2F%2Fwww.trip.com%2Fthings-to-do%2Fdetail%2F50095890%2F"),
    ],
}

# 771 (2026-12-21): every edition used to send ja/cn/tw/es readers to the English
# landing of Klook, KKday and Creatrip. Each language edition now uses the short
# link for that language (the same links the language /hub/nearby/ pages and the
# language homes already carry; all checked 200/302 to the target-language
# landing — the 403s are bot walls, not broken links). Keys are CARDS / ALT_CARDS
# keys. A language absent here keeps the English href: es has no Spanish Klook
# product, and GetYourGuide blocks server IPs (403 on the whole domain), so the
# language landings could not be confirmed and that link stays as it was.
LINK_OVERRIDES = {
    "ja": {
        "tAk": "https://klook.tp.st/dZosoqEC",
        "tAd": "https://kkday.tp.st/0ud3VVOK",
        "tEk": "https://klook.tp.st/iPbZEc6y",
        "tEd": "https://kkday.tp.st/u1I3i8Dq",
        "tB": "https://creatrip.com/ja/k-beauty?utm_source=AFF-2yll1an&aff_id=AFF-2yll1an",
        # 2026-12-23: the Agoda Global evergreen link, deep-linked to the same city page
        # in the edition's language (each checked 200 through the CJ click: 302 -> agoda.com).
        "tAg": "https://www.dpbolvw.net/click-101945522-17364407?sid=ktb-agoda-hotels&url=https%3A%2F%2Fwww.agoda.com%2Fja-jp%2Fcity%2Fseoul-kr.html",
    },
    "tw": {
        "tAk": "https://klook.tp.st/zzaH4nKj",
        "tAd": "https://kkday.tp.st/FzAvYQAh",
        "tEk": "https://klook.tp.st/TdPfDgTi",
        "tEd": "https://kkday.tp.st/kUmHm9qt",
        "tB": "https://creatrip.com/zh-TW/k-beauty?utm_source=AFF-2yll1an&aff_id=AFF-2yll1an",
        "tAg": "https://www.dpbolvw.net/click-101945522-17364407?sid=ktb-agoda-hotels&url=https%3A%2F%2Fwww.agoda.com%2Fzh-tw%2Fcity%2Fseoul-kr.html",
    },
    "cn": {
        "tAk": "https://klook.tp.st/xpKoGyd4",
        "tAd": "https://kkday.tp.st/Ysvk7HVg",
        "tEk": "https://klook.tp.st/u8L6UsVN",
        "tEd": "https://kkday.tp.st/4xkMpqcj",
        "tB": "https://creatrip.com/zh-CN/k-beauty?utm_source=AFF-2yll1an&aff_id=AFF-2yll1an",
        "tAg": "https://www.dpbolvw.net/click-101945522-17364407?sid=ktb-agoda-hotels&url=https%3A%2F%2Fwww.agoda.com%2Fzh-cn%2Fcity%2Fseoul-kr.html",
    },
    "es": {
        "tAd": "https://kkday.tp.st/s716WAy2",
        "tEd": "https://kkday.tp.st/HTw3srCJ",
        "tB": "https://creatrip.com/es/k-beauty?utm_source=AFF-2yll1an&aff_id=AFF-2yll1an",
        "tAg": "https://www.dpbolvw.net/click-101945522-17364407?sid=ktb-agoda-hotels&url=https%3A%2F%2Fwww.agoda.com%2Fes-es%2Fcity%2Fseoul-kr.html",
    },
}

# Partner name printed on the card (a proper noun, the same in every language).
PARTNER_NAME = {
    "trip.com": "Trip.com",
    "klook": "Klook",
    "kkday": "KKday",
    "airalo": "Airalo",
    "welcomepickups": "Welcome Pickups",
    "getyourguide": "GetYourGuide",
    "creatrip": "Creatrip",
    "radicalstorage": "Radical Storage",
    "agoda": "Agoda",
}

# Cards whose GA4 placement label is not the section default booking-s{n}.
PLACEMENT_OVERRIDE = {"tAg": "booking-agoda"}

# ---- a closure warning line under a partner card (2026-12-23) ------------------
# The N Seoul Tower observatory (GetYourGuide t1210829): YTN Seoul Tower's notice of
# 2026-12-22 says the observatory closes temporarily Jan–Mar 2027, reopening planned
# April 2027. GetYourGuide's page carries no closure wording yet its calendar blocks
# Jan–May 2027 — the card says so before a reader buys a non-refundable ticket.
CARD_WARN = {
    "en": "⚠ Observatory temporarily closed January–March 2027 (reopening planned April 2027). GetYourGuide blocks January–May — check the date before buying.",
    "ja": "⚠ 展望台は2027年1〜3月臨時休業（4月再開予定）。GetYourGuideは1〜5月を予約不可にしています — 購入前に日付をご確認ください。",
    "tw": "⚠ 觀景台 2027 年 1–3 月臨時休館（預計 4 月重開）。GetYourGuide 把 1–5 月設為不可預約 — 購買前請確認日期。",
    "cn": "⚠ 观景台 2027 年 1–3 月临时闭馆（预计 4 月重新开放）。GetYourGuide 把 1–5 月设为不可预约 — 购买前请确认日期。",
    "es": "⚠ Mirador cerrado temporalmente de enero a marzo de 2027 (reapertura prevista en abril). GetYourGuide bloquea de enero a mayo — confirma la fecha antes de comprar.",
}
CARD_WARN_KEYS = {"tT"}


# ---- the call-to-action label on each card, per language ------------------------
# Red Team P1-4 (2026-12-15): fifteen identical "Book" anchors told a reader on a
# 390 px screen nothing about what they were about to open. Each label now names
# the service and what it books, in the language of the page.
CTA = {
    "en": {
        "tF": "Book a flight (Trip.com)",
        "tH": "Book a Seoul hotel (Trip.com)",
        "tAg": "Compare hotels on Agoda",
        "tAk": "Book AREX Express (Klook)",
        "tAd": "Book the AREX ticket (KKday)",
        "tAt": "Book the AREX ticket (Trip.com)",
        "tPt": "Book an airport pickup (Trip.com)",
        "tPw": "Book a Welcome Pickup",
        "tEk": "Buy a data eSIM (Klook)",
        "tEd": "Buy the SKT eSIM + 010 (KKday)",
        "tEa": "Buy an unlimited eSIM (Airalo)",
        "tK": "Book the KTX (Trip.com)",
        "tX": "Find tours by area (Trip.com)",
        "tT": "Book the tower ticket (GetYourGuide)",
        "tB": "Book beauty in won (Creatrip)",
        "tL": "Book a locker (Radical Storage)",
    },
    "ja": {
        "tF": "航空券を検索（Trip.com）",
        "tH": "ソウルのホテルを予約（Trip.com）",
        "tAg": "Agodaでホテルを比較",
        "tAk": "AREX 直通列車を予約（Klook）",
        "tAd": "AREX チケットを予約（KKday）",
        "tAt": "AREX チケットを予約（Trip.com）",
        "tPt": "空港送迎を予約（Trip.com）",
        "tPw": "送迎を予約（Welcome Pickups）",
        "tEk": "データeSIMを購入（Klook）",
        "tEd": "010番号つきSKT eSIM（KKday）",
        "tEa": "無制限eSIMを購入（Airalo）",
        "tK": "KTXを予約（Trip.com）",
        "tX": "エリア別ツアーを探す（Trip.com）",
        "tT": "展望台チケットを予約（GetYourGuide）",
        "tB": "韓国ウォンで美容予約（Creatrip）",
        "tL": "ロッカーを予約（Radical Storage）",
    },
    "tw": {
        "tF": "搜尋機票（Trip.com）",
        "tH": "預訂首爾住宿（Trip.com）",
        "tAg": "在 Agoda 比較飯店",
        "tAk": "預訂 AREX 直達車（Klook）",
        "tAd": "預訂 AREX 車票（KKday）",
        "tAt": "預訂 AREX 車票（Trip.com）",
        "tPt": "預訂機場接送（Trip.com）",
        "tPw": "預約接送（Welcome Pickups）",
        "tEk": "購買數據 eSIM（Klook）",
        "tEd": "含 010 號碼 SKT eSIM（KKday）",
        "tEa": "購買不限流量 eSIM（Airalo）",
        "tK": "預訂 KTX 車票（Trip.com）",
        "tX": "找分區行程（Trip.com）",
        "tT": "預訂觀景台門票（GetYourGuide）",
        "tB": "以韓元預約美容（Creatrip）",
        "tL": "預訂置物櫃（Radical Storage）",
    },
    "cn": {
        "tF": "搜索机票（Trip.com）",
        "tH": "预订首尔住宿（Trip.com）",
        "tAg": "在 Agoda 比较酒店",
        "tAk": "预订机场快线 AREX（Klook）",
        "tAd": "预订 AREX 车票（KKday）",
        "tAt": "预订 AREX 车票（Trip.com）",
        "tPt": "预订机场接送（Trip.com）",
        "tPw": "预约接送（Welcome Pickups）",
        "tEk": "购买流量 eSIM（Klook）",
        "tEd": "含 010 号码 SKT eSIM（KKday）",
        "tEa": "购买不限流量 eSIM（Airalo）",
        "tK": "预订 KTX 车票（Trip.com）",
        "tX": "找分区行程（Trip.com）",
        "tT": "预订观景台门票（GetYourGuide）",
        "tB": "以韩元预约美容（Creatrip）",
        "tL": "预订储物柜（Radical Storage）",
    },
    "es": {
        "tF": "Buscar un vuelo (Trip.com)",
        "tH": "Reservar un hotel en Seúl (Trip.com)",
        "tAg": "Comparar hoteles en Agoda",
        "tAk": "Reservar el AREX Express (Klook)",
        "tAd": "Reservar el billete AREX (KKday)",
        "tAt": "Reservar el billete AREX (Trip.com)",
        "tPt": "Reservar el traslado del aeropuerto (Trip.com)",
        "tPw": "Reservar un Welcome Pickup",
        "tEk": "Comprar una eSIM de datos (Klook)",
        "tEd": "Comprar la eSIM SKT con 010 (KKday)",
        "tEa": "Comprar una eSIM ilimitada (Airalo)",
        "tK": "Reservar el KTX (Trip.com)",
        "tX": "Buscar tours por zona (Trip.com)",
        "tT": "Reservar la entrada del observatorio (GetYourGuide)",
        "tB": "Reservar belleza en wones (Creatrip)",
        "tL": "Reservar una taquilla (Radical Storage)",
    },
}

# ---- the legal footer (privacy / terms / about / contact + the two notices) -----
# Same wording the rest of the site already uses per language (/assets/ktb-static-i18n.js),
# with the partner list of this page spelled out rather than the generic one.
LEGAL = {
    "en": {
        "navA": "Site information",
        "privacy": "Privacy Policy", "terms": "Terms", "about": "About", "contact": "Contact",
        "aff": "<b>Affiliate disclosure:</b> the partner links on this page (Trip.com, Agoda, Klook, KKday, Airalo, Welcome Pickups, GetYourGuide, Creatrip, Radical Storage, Rakuten Advertising) are affiliate links — if you book through one, we may earn a small commission and the price you pay stays the same. Everything is free: all 109 places, the 39 Korean phrases, the map file and every tool — no pass, no account, no payment. The site runs on these affiliate links.",
        "ads": "<b>No ad scripts:</b> this site carries no advertising network and writes no ad cookie. Details in the <a href=\"/privacy.html\">Privacy Policy</a>.",
    },
    "ja": {
        "navA": "サイト情報",
        "privacy": "プライバシーポリシー", "terms": "利用規約", "about": "運営について", "contact": "お問い合わせ",
        "aff": "<b>アフィリエイト表記：</b>このページの提携リンク（Trip.com・Agoda・Klook・KKday・Airalo・Welcome Pickups・GetYourGuide・Creatrip・Radical Storage・Rakuten Advertising）はアフィリエイトリンクです。そこから予約すると当サイトに少額の手数料が入り、あなたの支払う価格は変わりません。すべて無料です。109か所、韓国語39フレーズ、地図ファイル、すべてのツール——パス不要・アカウント不要・支払い不要。運営はこのアフィリエイトリンクで成り立っています。",
        "ads": "<b>広告スクリプトなし：</b>当サイトは広告ネットワークを持たず、広告Cookieも書きません。詳細は<a href=\"/privacy.html\">プライバシーポリシー</a>へ。",
    },
    "tw": {
        "navA": "網站資訊",
        "privacy": "隱私權政策", "terms": "服務條款", "about": "關於本站", "contact": "聯絡我們",
        "aff": "<b>聯盟連結說明：</b>本頁的合作連結（Trip.com、Agoda、Klook、KKday、Airalo、Welcome Pickups、GetYourGuide、Creatrip、Radical Storage、Rakuten Advertising）為聯盟連結，透過它們預訂時本站可能獲得少量佣金，你付的價格不變。全部免費：109 處、39 句韓語、地圖檔與所有工具——免通行證、免帳號、免付款。本站靠這些聯盟連結維持運作。",
        "ads": "<b>沒有廣告腳本：</b>本站沒有廣告聯播網，也不寫廣告 Cookie。詳見<a href=\"/privacy.html\">隱私權政策</a>。",
    },
    "cn": {
        "navA": "网站信息",
        "privacy": "隐私政策", "terms": "服务条款", "about": "关于本站", "contact": "联系我们",
        "aff": "<b>联盟链接说明：</b>本页的合作链接（Trip.com、Agoda、Klook、KKday、Airalo、Welcome Pickups、GetYourGuide、Creatrip、Radical Storage、Rakuten Advertising）为联盟链接，通过这些链接预订时本站可能获得少量佣金，你付的价格不变。全部免费：109 处、39 句韩语、地图文件与所有工具——免通行证、免账号、免付款。本站依靠这些联盟链接维持运营。",
        "ads": "<b>没有广告脚本：</b>本站没有广告网络，也不写广告 Cookie。详见<a href=\"/privacy.html\">隐私政策</a>。",
    },
    "es": {
        "navA": "Información del sitio",
        "privacy": "Privacidad", "terms": "Condiciones", "about": "Quiénes somos", "contact": "Contacto",
        "aff": "<b>Aviso de afiliación:</b> los enlaces de socio de esta página (Trip.com, Agoda, Klook, KKday, Airalo, Welcome Pickups, GetYourGuide, Creatrip, Radical Storage, Rakuten Advertising) son enlaces de afiliado: si reservas desde uno, podemos ganar una pequeña comisión y el precio que pagas sigue siendo el mismo. Todo es gratis: los 109 lugares, las 39 frases en coreano, el archivo de mapa y todas las herramientas — sin pase, sin cuenta y sin pago. El sitio funciona con estos enlaces de afiliado.",
        "ads": "<b>Sin scripts de publicidad:</b> este sitio no tiene red publicitaria ni escribe cookies de anuncios. Detalles en la <a href=\"/privacy.html\">política de privacidad</a>.",
    },
}

# The house banner (109 places, free) — the wording the site already ships per
# language. Pure HTML + CSS, so the Chinese page stays readable with no script.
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

# The free-map address of each edition, for the banner and the "start free" link.
NEARBY = {"en": "/hub/nearby/", "ja": "/hub/nearby/ja/", "tw": "/hub/nearby/tw/",
          "cn": "/hub/nearby/cn/", "es": "/hub/nearby/es/"}

GA_HEAD = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-LZJCQWM2YS"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  if (!/[?&]qa=1(?:&|$)/.test(location.search)) gtag('config', 'G-LZJCQWM2YS');
</script>"""

# The Chinese edition is google-zero (2026-12-27, same rule as 836 on the cn home):
# no googletagmanager.com request, no Clarity — the events go to the first-party
# /__ktb/e beacon (own Worker + D1) through ktb-analytics.js only.
GA_CN = """<!-- google-zero on the Simplified Chinese edition: no Google tag, first-party /__ktb/e beacon only -->"""

TRAVELPAYOUTS = """<!-- Travelpayouts Drive (affiliate link automation, account 613450) -->
<script nowprocket data-noptimize="1" data-cfasync="false" data-wpfc-render="false" seraph-accel-crit="1" data-no-defer="1" data-cmp-ab="2"> (function () { var script = document.createElement("script"); script.async = 1; script.setAttribute("data-cmp-ab","2"); script.src = 'https://tp-em.com/NjEzNDUw.js?t=613450'; document.head.appendChild(script); })(); </script>"""

TRACK = """<script>
/* One event per tap on a partner card: which situation, which partner, which slot —
   and never who. The labels on the anchors (data-partner · data-category ·
   data-placement · data-lang) are what GA4 groups by (Red Team P1-4, 2026-12-15).
   2026-12-27: send through ktb-analytics.js (window.ktbTrack -> GA4 on global +
   first-party /__ktb/e on every edition) so the same click also lands in D1 and
   survives the CN gtag stub; gtag() is only the fallback. */
(function(){
document.addEventListener("click",function(e){
  var a=e.target.closest&&e.target.closest("a.ds-bk-go");if(!a)return;
  var li=a.closest(".ds-bk-c");
  var d={
    partner:a.getAttribute("data-partner")||a.hostname.replace(/^www\\./,""),
    category:a.getAttribute("data-category")||"",
    placement:a.getAttribute("data-placement")||"booking",
    section:li?li.getAttribute("data-sec"):"",
    lang:a.getAttribute("data-lang")||document.documentElement.lang,
    page_path:location.pathname};
  try{
    if(typeof window.ktbTrack==="function"){window.ktbTrack("affiliate_click",d);}
    else if(typeof window.gtag==="function"){window.gtag("event","affiliate_click",d);}
  }catch(err){}
},true);
})();
</script>"""

# The one share button under the hero (2026-12-27): same labels as ktb-share.js.
SHARE_LABEL = {
    "en": "Send to a friend",
    "ja": "友だちに送る",
    "tw": "傳給朋友",
    "cn": "发给朋友",
    "es": "Enviar a un amigo",
}


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def build(lang: str) -> str:
    folder, html_lang, canon, _locale = LANGS[lang]
    meta = BT.META[lang] if lang in BT.META else BT.META["en"]
    T = BT.T[lang]
    C = BT.C[lang]
    legal = LEGAL[lang]
    cta = CTA[lang]
    hbk, hbt, hbs, hbgo = BANNER[lang]
    title, desc = meta["title"], meta["desc"]

    # seo_check.py fails a sitemap page whose <title> passes 60 characters or whose
    # description passes 160; fail here instead, where the fix is obvious.
    if len(title) > 60:
        raise SystemExit(f"{lang}: title is {len(title)} characters (max 60): {title}")
    if len(desc) > 160:
        raise SystemExit(f"{lang}: description is {len(desc)} characters (max 160)")

    alts = "\n".join(
        f'<link rel="alternate" hreflang="{hl}" href="{href}">' for hl, href in ALT)

    bar_parts = []
    for code, path, label, hl in BAR:
        current = ' aria-current="page"' if code == lang else ""
        bar_parts.append(
            f'<a href="{path}" hreflang="{hl}" lang="{hl}"{current}>{label}</a>')
    bar = "".join(bar_parts)

    ov = LINK_OVERRIDES.get(lang, {})

    # 828 P1-A: stay check cards inside s1, before the partner cards.
    ST = BT.STAY[lang]
    agoda_href = ov.get("tAg", [c[4] for c in CARDS if c[0] == "tAg"][0])
    tool_prefix = {"en": "", "ja": "/ja", "tw": "/tw", "es": "/es", "cn": ""}[lang]
    def stay_card(tkey, bkey, extra=""):
        body = esc(ST[bkey]).replace("\n", "<br>")
        return ('      <li class="ds-bk-c">\n'
                f'        <p class="ds-bk-t">{esc(ST[tkey])}</p>\n'
                f'        <p class="ds-bk-s">{body}</p>\n{extra}      </li>')
    stay_block = (
        f'    <h3 class="ds-bk-sec-h" style="font-size:17px;margin-top:18px">{esc(ST["title"])}</h3>\n'
        '    <ul class="ds-bk-list">\n'
        + stay_card("c1t", "c1b",
            '        <p class="ds-bk-alt"><a href="https://safestay.visitkorea.or.kr/usr/mbkinfo/mbkinfo/mbkInfoSelectList.kto?currentMenuSn=16"'
            f' target="_blank" rel="noopener" style="display:inline-block;min-height:44px;line-height:44px">{esc(ST["safe"])}</a></p>\n')
        + "\n"
        + stay_card("c2t", "c2b",
            f'        <p class="ds-bk-alt"><a href="/hub/speak/" style="display:inline-block;min-height:44px;line-height:44px">{esc(ST["speak"])}</a></p>\n')
        + "\n"
        + stay_card("c3t", "c3b",
            f'        <p class="ds-bk-alt"><a href="{tool_prefix}/tools/night-arrival/" style="display:inline-block;min-height:44px;line-height:44px">{esc(ST["night"])}</a> · '
            f'<a href="{tool_prefix}/tools/airport-transfer/" style="display:inline-block;min-height:44px;line-height:44px">airport-transfer</a></p>\n'
            f'        <a class="ds-bk-go" href="{esc(agoda_href)}" target="_blank" rel="sponsored noopener"'
            f' data-partner="agoda" data-category="hotel" data-lang="{lang}"'
            f' data-placement="booking-staycheck">{esc(ST["agoda"])}</a>\n')
        + '\n    </ul>\n')
    secs = []
    for n in (1, 2, 3, 4, 5):
        cards = [c for c in CARDS if c[1] == n]
        lis = []
        for key, sec, partner, category, href, stamp in cards:
            href = ov.get(key, href)
            alt = ""
            if key in ALT_CARDS:
                links = []
                for akey, apartner, ahref in ALT_CARDS[key]:
                    ahref = ov.get(akey, ahref)
                    links.append(
                        '<a href="{href}" target="_blank" rel="sponsored noopener"'
                        ' data-partner="{partner}" data-category="{category}" data-lang="{lang}"'
                        ' data-placement="booking-s{n}-alt">{name}</a>'.format(
                            href=esc(ahref), partner=apartner, category=category, lang=lang,
                            n=n, name=esc(PARTNER_NAME[apartner])))
                alt = ('        <p class="ds-bk-alt">{label} {links}</p>\n'
                       .format(label=esc(T["alt"]), links=" · ".join(links)))
            warn = ""
            if key in CARD_WARN_KEYS:
                warn = ('        <p class="ds-bk-warn" style="margin:5px 0 0;font-size:12px;'
                        'font-weight:700;line-height:1.42;color:#9a3b12">{w}</p>\n'
                        .format(w=esc(CARD_WARN[lang])))
            lis.append(
                '      <li class="ds-bk-c" data-sec="{sec}">\n'
                '        <div class="ds-bk-top"><span class="ds-bk-aff">{aff}</span>'
                '<span class="ds-bk-op">{op}</span>'
                '<span class="ds-bk-chk">{stamp}</span></div>\n'
                '        <p class="ds-bk-t">{t}</p>\n'
                '        <p class="ds-bk-s">{s}</p>\n'
                '{warn}'
                '        <a class="ds-bk-go" href="{href}" target="_blank" rel="sponsored noopener"'
                ' data-partner="{partner}" data-category="{category}" data-lang="{lang}"'
                ' data-placement="{placement}">{cta}</a>\n'
                '{alt}'
                '      </li>'.format(
                    sec=sec, aff=esc(T["aff"]), op=PARTNER_NAME[partner],
                    stamp=esc(T[stamp]), t=esc(C[key]), s=esc(C["f" + key[1:]]),
                    href=esc(href), partner=partner, category=category, lang=lang, n=n,
                    placement=PLACEMENT_OVERRIDE.get(key, f"booking-s{n}"),
                    cta=esc(cta[key]), alt=alt, warn=warn))
        secs.append(
            '  <section class="ds-bk-sec" id="s{n}">\n'
            '    <h2 class="ds-bk-sec-h">{h}</h2>\n'
            '    <p class="ds-bk-sec-s">{s}</p>\n'
            '{stay}'
            '    <ul class="ds-bk-list">\n{cards}\n    </ul>\n'
            '  </section>'.format(n=n, h=esc(T[f"s{n}"]), s=esc(T[f"s{n}s"]),
                                 cards="\n".join(lis), stay=stay_block if n == 1 else (f'    <p class="ds-bk-alt"><a href="{"https://cn.koreatravelbible.com/beyond-seoul/" if lang=="cn" else ("/beyond-seoul/" if lang=="en" else f"/{lang}/beyond-seoul/")}" style="display:inline-block;min-height:44px;line-height:44px">All 17 provinces by KTX →</a></p>\n' if n == 4 else "")))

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
    # 2026-12-17 P3-CN-PWA-LANG: the cn. edition installs with the Simplified Chinese manifest
    man_href = "/cn/manifest-cn.json" if lang == "cn" else "/manifest.json"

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
<meta property="og:locale" content="{meta['locale']}">
<meta property="og:site_name" content="Korea Travel Bible">
<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-{lang}-1200x630.png">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<script type="application/ld+json">
{jsonld}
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
{tp}</head>
<body class="ds-page ds-hub">
<header class="ds-top">
  <div class="ds-wrap ds-top-in">
    <a class="ds-brand" href="{home}" aria-label="Korea Travel Bible"><img src="/assets/seori-logo.png" alt="Seori — Korea Travel Bible" width="28" height="28" decoding="async"><b>Korea Travel Bible</b></a>
    <div class="ds-lang" id="langs" role="group" aria-label="{BAR_ARIA[lang]}">{bar}</div>
  </div>
</header>
<main class="ds-wrap">
  <section class="ds-hero ds-bk-hero">
    <span class="ds-hero-k">{esc(T['kicker'])}</span>
    <h1 class="ds-hero-h">{esc(T['h1'])}</h1>
    <p class="ds-hero-sub">{esc(T['sub'])}</p>
    <span class="ds-pill"><b>{esc(T['free'])}</b> · <span>{esc(T['pill'])}</span></span>
    <div class="ds-bk-share" style="margin-top:10px"><button type="button" class="ktb-share-btn" data-ktb-share data-placement="booking" data-share-url="{canon}" style="display:inline-flex;align-items:center;gap:6px;margin:0;padding:10px 18px;border:0;border-radius:999px;background:#f0643c;color:#fff;font-weight:700;font-size:14px;cursor:pointer;min-height:44px">↗ {esc(SHARE_LABEL[lang])}</button></div>
  </section>

  <p class="ds-bk-note">{esc(T['affTop'])}</p>

{chr(10).join(secs)}

  <p class="ds-bk-note">{esc(T['note'])}</p>

  <div class="ds-feed-h" style="margin-top:18px"><h2>{esc(T['back'])}</h2></div>
  <a class="ds-saved" href="{nearby}" id="placesLink" style="margin-top:8px">
    <b>{esc(T['places'])}</b>
    <span>{esc(T['kv'])}</span>
  </a>

  <footer class="ds-foot">
    <div class="links">
      <a href="/tools/">{esc(T['tools'])}</a>
      <a href="{nearby}">{esc(T['places'])}</a>
      <a href="{home}" rel="noopener">{esc(T['home'])}</a>
    </div>
    <p>{esc(T['legal'])}</p>
  </footer>
</main>

<!-- KTB-HOUSEBANNER · pure HTML + CSS: no script, no iframe, no third-party domain -->
<a class="ktb-hb" data-ktb-placement="booking" href="{nearby}">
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
  <nav aria-label="{legal['navA']}"><a href="/privacy.html">{legal['privacy']}</a> · <a href="/terms.html">{legal['terms']}</a> · <a href="/about.html">{legal['about']}</a> · <a href="/contact.html">{legal['contact']}</a></nav>
  <p>{legal['aff']}</p>
  <p>{legal['ads']}</p>
</footer>
<script src="/assets/ktb-lang-link.js?v={VER}" defer></script>
<script src="/assets/ktb-pass-config.js?v={VER}" defer></script>
<script src="/assets/ktb-track.js?v={VER}" defer></script>
<script src="/assets/ktb-tabbar.js?v={VER}" defer></script>
<script src="/assets/ktb-analytics.js?v={VER}" defer></script>
<script src="/assets/ktb-share.js?v={VER}" defer></script>
{TRACK}
<script>
/* 2026-12-15 (P2-1) — an old ?lang= link to this hub used to leave the body in English
   while only the bottom bar switched language. Each edition has its own address now, so
   the link is sent there, and the parameter is not forwarded: robots.txt disallows
   ?lang=, and the address itself names the language. The check runs once the document
   has parsed, the way hub.js sends /hub/nearby/?lang=es to /hub/nearby/es/. */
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
    var path = lang === 'en' ? '/hub/booking/' : '/hub/booking/' + lang + '/';
    location.replace(path + (keep.length ? '?' + keep.join('&') : '') + location.hash);
  }}
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go);
  else go();
}})();
</script>
</body>
</html>
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".", help="repository root (default: .)")
    args = ap.parse_args()
    root = Path(args.root).resolve()

    for lang in LANGS:
        folder = LANGS[lang][0]
        out = root / "hub" / "booking" / folder / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        page = build(lang)
        out.write_text(page, encoding="utf-8")
        print(f"wrote {out.relative_to(root)}  ({len(page.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
