#!/usr/bin/env python3
"""KTB programmatic long-tail pages (/near/...), rendered straight into the repo.

Input   hub/data/spots.json (public fields only: name, area, category, address,
        map link, verified date, night/rain flags, notices)
Output  {lang}/near/{city}/{group}/[cat/]index.html for en ja tw es, cn/near/... for
        Simplified Chinese, sitemap-pseo.xml (main host) and cn/sitemap-pseo.xml,
        report.json

Paid boundary: hours, prices and tips are never rendered — those are the paid Map
Pack. A page is written only when it can carry MIN_SPOTS places (no thin pages).

Rules carried over from the 2026-12-08 review (Hark's 175-page set):
  * no bare "KTB" in copy — the brand is spelled out per language
  * no discount code of any kind (codes expire; the pages outlive them)
  * cn. pages carry no <script> at all and load nothing from a third-party host
    (mainland China: everything blocked is simply absent)
  * <title> stays inside 70 UTF-8 bytes; the brand tail is dropped when it does
    not fit, so no title is ever cut mid-character
  * one canonical, five hreflang alternates + x-default (zh-Hans -> cn host)
  * CTA paths are the live per-language hub entries, not a guessed /{lang}/hub/

Usage
  python3 scripts/gen_pages.py              # write into this repo
  python3 scripts/gen_pages.py --dry-run    # report only, touch nothing
  python3 scripts/gen_pages.py --out /tmp/x # write elsewhere (QA)
"""
import argparse
import datetime
import html
import json
import math
import os
import re
import shutil
import sys
from collections import defaultdict

MIN_SPOTS = 3
TITLE_MAX = 70  # UTF-8 bytes

ORIGIN = "https://koreatravelbible.com"
CN_HOST = "https://cn.koreatravelbible.com"

BASE = {
    "en": ORIGIN,  # English sits at the root: /near/... (the brief's path, x-default target)
    "ja": ORIGIN + "/ja",
    "tw": ORIGIN + "/tw",
    "cn": CN_HOST,
    "es": ORIGIN + "/es",
}
# Folder in the repo (and URL prefix) each language renders into.
LANGDIR = {"en": "", "ja": "ja", "tw": "tw", "cn": "cn", "es": "es"}
HREFLANG = {"en": "en", "ja": "ja", "tw": "zh-Hant", "cn": "zh-Hans", "es": "es"}
LANGS = ["en", "ja", "tw", "cn", "es"]

NAMEKEY = {"en": "en", "ja": "ja", "tw": "zh", "cn": "cn", "es": "en"}
ADDRKEY = {"en": "addr", "ja": "addrJa", "tw": "addrZh", "cn": "addrCn", "es": "addr"}
MAPKEY = {"en": "google", "ja": "google", "tw": "google", "cn": "naver", "es": "google"}

# The live entry of each language's nearby hub (verified 200 on 2026-12-08).
HUB = {
    "en": ORIGIN + "/hub/nearby/",
    "ja": ORIGIN + "/hub/nearby/ja/",
    "tw": ORIGIN + "/hub/nearby/tw/",
    "es": ORIGIN + "/hub/nearby/es/",
    "cn": CN_HOST + "/hub/nearby/cn/",
}
# The paid pack sits in the #paid-packs block of each language home.
PACK = {
    "en": ORIGIN + "/#paid-packs",
    "ja": ORIGIN + "/ja/#paid-packs",
    "tw": ORIGIN + "/tw/#paid-packs",
    "es": ORIGIN + "/es/#paid-packs",
    "cn": CN_HOST + "/#paid-packs",
}
HOME = {
    "en": ORIGIN + "/",
    "ja": ORIGIN + "/ja/",
    "tw": ORIGIN + "/tw/",
    "es": ORIGIN + "/es/",
    "cn": CN_HOST + "/",
}
BRAND = {
    "en": "Korea Travel Bible",
    "ja": "ソウル攻略",
    "tw": "首爾攻略",
    "cn": "首尔攻略",
    "es": "Korea Travel Bible",
}

CAT = {
    "en": {"food": "local food", "cafe": "cafes", "beauty": "K-beauty & tax refund",
           "transit": "transit & lockers", "culture": "palaces, views & culture",
           "kpop": "K-pop spots", "market": "markets & night streets",
           "indoor": "rain-proof indoor spots"},
    "ja": {"food": "ローカルグルメ", "cafe": "カフェ", "beauty": "Kビューティー・免税",
           "transit": "交通・コインロッカー", "culture": "王宮・景色・文化",
           "kpop": "K-POPスポット", "market": "市場・夜の街", "indoor": "雨の日の屋内スポット"},
    "tw": {"food": "在地美食", "cafe": "咖啡廳", "beauty": "韓國美妝・退稅",
           "transit": "交通・寄物櫃", "culture": "宮殿・景觀・文化",
           "kpop": "K-POP景點", "market": "市場・夜間街道", "indoor": "雨天室內景點"},
    "cn": {"food": "本地美食", "cafe": "咖啡馆", "beauty": "韩国美妆・退税",
           "transit": "交通・寄存柜", "culture": "宫殿・景观・文化",
           "kpop": "K-POP打卡点", "market": "市场・夜间街道", "indoor": "雨天室内景点"},
    "es": {"food": "comida local", "cafe": "cafeterías", "beauty": "K-beauty y tax free",
           "transit": "transporte y consignas", "culture": "palacios, vistas y cultura",
           "kpop": "lugares K-pop", "market": "mercados y calles nocturnas",
           "indoor": "planes bajo techo"},
}
# Shorter label for the <title> only, so the 70-byte budget fits a place name too.
CAT_SHORT = {
    "en": {"food": "local food", "cafe": "cafes", "beauty": "K-beauty", "transit": "transit",
           "culture": "palaces & views", "kpop": "K-pop spots", "market": "markets",
           "indoor": "indoor spots"},
    "ja": {"food": "ローカルグルメ", "cafe": "カフェ", "beauty": "Kビューティー",
           "transit": "交通", "culture": "王宮・景色", "kpop": "K-POP", "market": "市場・夜街",
           "indoor": "雨の日屋内"},
    "tw": {"food": "在地美食", "cafe": "咖啡", "beauty": "韓國美妝", "transit": "交通",
           "culture": "宮殿・景觀", "kpop": "K-POP", "market": "市場・夜街", "indoor": "雨天室內"},
    "cn": {"food": "本地美食", "cafe": "咖啡", "beauty": "韩国美妆", "transit": "交通",
           "culture": "宫殿・景观", "kpop": "K-POP", "market": "市场・夜街", "indoor": "雨天室内"},
    "es": {"food": "comida local", "cafe": "cafeterías", "beauty": "K-beauty",
           "transit": "transporte", "culture": "palacios y vistas", "kpop": "K-pop",
           "market": "mercados", "indoor": "planes bajo techo"},
}
CITY = {
    "en": {"Seoul": "Seoul", "Busan": "Busan", "Jeju": "Jeju"},
    "es": {"Seoul": "Seúl", "Busan": "Busan", "Jeju": "Jeju"},
    "ja": {"Seoul": "ソウル", "Busan": "釜山", "Jeju": "済州"},
    "tw": {"Seoul": "首爾", "Busan": "釜山", "Jeju": "濟州"},
    "cn": {"Seoul": "首尔", "Busan": "釜山", "Jeju": "济州"},
}

# kind -> {lang: template}. {n} count, {c} city, {g} group (local script), {cat} category
HEAD = {  # H1 and the long form
    "area": {
        "en": "{n} verified places in {g}, {c}",
        "ja": "{c}・{g}の確認済みスポット{n}選",
        "tw": "{c}・{g}已查證景點{n}選",
        "cn": "{c}・{g}已核实地点{n}个",
        "es": "{n} lugares verificados en {g}, {c}",
    },
    "areacat": {
        "en": "{n} verified {cat} in {g}, {c}",
        "ja": "{c}・{g}の{cat}{n}選（確認済み）",
        "tw": "{c}・{g}{cat}{n}選（已查證）",
        "cn": "{c}・{g}{cat}{n}个（已核实）",
        "es": "{n} {cat} verificados en {g}, {c}",
    },
    "rain": {
        "en": "{n} rainy-day places in {c}",
        "ja": "{c}の雨の日スポット{n}選",
        "tw": "{c}雨天景點{n}選",
        "cn": "{c}雨天去处{n}个",
        "es": "{n} planes para días de lluvia en {c}",
    },
    "night": {
        "en": "{n} places open into the night in {c}",
        "ja": "{c}の夜も楽しめるスポット{n}選",
        "tw": "{c}夜間可去景點{n}選",
        "cn": "{c}夜间可去地点{n}个",
        "es": "{n} lugares abiertos de noche en {c}",
    },
}
TITLE = {  # short form candidates (short cat, short city words) — brand tail optional
    "area": {
        "en": "{n} checked places · {g}, {c}",
        "ja": "{c}・{g}の確認済みスポット{n}選",
        "tw": "{c}・{g}已查證景點{n}選",
        "cn": "{c}・{g}已核实地点{n}个",
        "es": "{n} lugares verificados · {g}, {c}",
    },
    "areacat": {
        "en": "{n} {cat} · {g}, {c}",
        "ja": "{c}・{g}の{cat}{n}選（確認済み）",
        "tw": "{c}・{g}{cat}{n}選（已查證）",
        "cn": "{c}・{g}{cat}{n}个（已核实）",
        "es": "{n} {cat} · {g}, {c}",
    },
    "rain": {
        "en": "{n} rainy-day places · {c}",
        "ja": "{c}の雨の日スポット{n}選",
        "tw": "{c}雨天景點{n}選",
        "cn": "{c}雨天去处{n}个",
        "es": "{n} planes para días de lluvia · {c}",
    },
    "night": {
        "en": "{n} night spots · {c}",
        "ja": "{c}の夜も楽しめるスポット{n}選",
        "tw": "{c}夜間可去景點{n}選",
        "cn": "{c}夜间可去地点{n}个",
        "es": "{n} lugares abiertos de noche · {c}",
    },
}
TITLE_NC = {  # fallback without the city, for a long group name
    "area": {"en": "{n} checked places · {g}", "ja": "{g}の確認済みスポット{n}選",
             "tw": "{g}已查證景點{n}選", "cn": "{g}已核实地点{n}个",
             "es": "{n} lugares · {g}"},
    "areacat": {"en": "{n} {cat} · {g}", "ja": "{g}の{cat}{n}選",
                "tw": "{g}{cat}{n}選", "cn": "{g}{cat}{n}个",
                "es": "{n} {cat} · {g}"},
    "rain": {"en": "{n} rainy-day places", "ja": "雨の日スポット{n}選",
             "tw": "雨天景點{n}選", "cn": "雨天去处{n}个",
             "es": "{n} planes para días de lluvia"},
    "night": {"en": "{n} night spots", "ja": "夜も楽しめるスポット{n}選",
              "tw": "夜間可去景點{n}選", "cn": "夜间可去地点{n}个",
              "es": "{n} lugares abiertos de noche"},
}
DESC = {
    "en": {"area": "{n} places in {g}, {c}, each re-checked on {d}: name, address and a map link. Hours, prices and tips stay in the paid Map Pack.",
           "areacat": "{n} {cat} in {g}, {c}, re-checked on {d}: name, address, map link. Hours, prices and tips stay in the paid Map Pack.",
           "rain": "{n} rainy-day places in {c}, re-checked on {d}: name, address and a map link. Hours and prices stay in the paid Map Pack.",
           "night": "{n} places open into the night in {c}, re-checked on {d}: name, address and a map link. Hours and prices stay in the paid Map Pack."},
    "ja": {"area": "{c}・{g}の{n}か所を{d}に運営者の公開情報と照合。名称・住所・地図リンクのみ。営業時間・料金・コツは有料マップパックに。",
           "areacat": "{c}・{g}の{cat}{n}か所を{d}に照合。名称・住所・地図リンクのみ。営業時間・料金・コツは有料マップパックに。",
           "rain": "{c}の雨の日{n}か所を{d}に照合。名称・住所・地図リンクのみ。営業時間・料金は有料マップパックに。",
           "night": "{c}の夜{n}か所を{d}に照合。名称・住所・地図リンクのみ。営業時間・料金は有料マップパックに。"},
    "tw": {"area": "{c}・{g}{n}處地點於{d}對照業者公開資訊查證。只列名稱、地址與地圖連結；營業時間、價格與小撇步在付費地圖包。",
           "areacat": "{c}・{g}{cat}{n}處於{d}查證。只列名稱、地址與地圖連結；營業時間、價格與小撇步在付費地圖包。",
           "rain": "{c}雨天{n}處於{d}查證。只列名稱、地址與地圖連結；營業時間、價格在付費地圖包。",
           "night": "{c}夜間{n}處於{d}查證。只列名稱、地址與地圖連結；營業時間、價格在付費地圖包。"},
    "cn": {"area": "{c}・{g}{n}个地点均于{d}对照运营方公开信息核实。只列名称、地址和Naver地图链接；营业时间、价格与攻略在付费地图包。",
           "areacat": "{c}・{g}{cat}{n}个均于{d}核实。只列名称、地址和Naver地图链接；营业时间、价格与攻略在付费地图包。",
           "rain": "{c}雨天{n}个去处均于{d}核实。只列名称、地址和Naver地图链接；营业时间、价格在付费地图包。",
           "night": "{c}夜间{n}个地点均于{d}核实。只列名称、地址和Naver地图链接；营业时间、价格在付费地图包。"},
    "es": {"area": "{n} lugares en {g}, {c}, revisados el {d}: nombre, dirección y enlace al mapa. Horarios, precios y consejos, en el Map Pack.",
           "areacat": "{n} lugares de {cat} en {g}, {c}, revisados el {d}: nombre y mapa. Horarios y precios, en el Map Pack.",
           "rain": "{n} planes para días de lluvia en {c}, revisados el {d}: nombre y mapa. Horarios y precios, en el Map Pack.",
           "night": "{n} lugares abiertos de noche en {c}, revisados el {d}: nombre y mapa. Horarios y precios, en el Map Pack."},
}
LEAD = {
    "en": {"area": "{n} places in {g}, {c}. Each was checked against its operator's public listing on {d} — tap Map to open the pin. Hours, prices and tips for all 109 places are in the paid Map Pack.",
           "areacat": "{n} {cat} in {g}, {c}. Each was checked against its operator's public listing on {d} — tap Map to open the pin. Hours, prices and tips are in the paid Map Pack.",
           "rain": "{n} places in {c} that keep working when it rains, checked against their operator's public listing on {d}. Tap Map to open the pin. Hours and prices are in the paid Map Pack.",
           "night": "{n} places in {c} that run into the night, checked against their operator's public listing on {d}. Tap Map to open the pin. Hours and prices are in the paid Map Pack."},
    "ja": {"area": "{c}・{g}の{n}か所です。すべて{d}に運営者の公開情報と照合し、ピンをタップすると地図が開きます。営業時間・料金・コツ（109か所）は有料のマップパックに収録しています。",
           "areacat": "{c}・{g}の{cat}{n}か所です。すべて{d}に照合済みで、ピンをタップすると地図が開きます。営業時間・料金・コツは有料のマップパックに。",
           "rain": "{c}で雨の日にも使える{n}か所です。{d}に照合済み。ピンをタップすると地図が開きます。営業時間・料金は有料のマップパックに。",
           "night": "{c}で夜まで使える{n}か所です。{d}に照合済み。ピンをタップすると地図が開きます。営業時間・料金は有料のマップパックに。"},
    "tw": {"area": "{c}・{g}的{n}處地點，全部於{d}對照業者公開資訊查證，點選地圖即可開啟座標。營業時間、價格與小撇步（109處）收錄在付費地圖包。",
           "areacat": "{c}・{g}的{cat}{n}處，全部於{d}查證，點選地圖即可開啟座標。營業時間、價格與小撇步收錄在付費地圖包。",
           "rain": "{c}雨天也能走的{n}處，於{d}查證，點選地圖即可開啟座標。營業時間與價格收錄在付費地圖包。",
           "night": "{c}夜間可去的{n}處，於{d}查證，點選地圖即可開啟座標。營業時間與價格收錄在付費地圖包。"},
    "cn": {"area": "{c}・{g}的{n}个地点，全部于{d}对照运营方公开信息核实，点击“Naver地图”即可打开。营业时间、价格与攻略（109个地点）收录在付费地图包。",
           "areacat": "{c}・{g}的{cat}{n}个，全部于{d}核实，点击“Naver地图”即可打开。营业时间、价格与攻略收录在付费地图包。",
           "rain": "{c}雨天可去的{n}个地点，于{d}核实，点击“Naver地图”即可打开。营业时间与价格收录在付费地图包。",
           "night": "{c}夜间可去的{n}个地点，于{d}核实，点击“Naver地图”即可打开。营业时间与价格收录在付费地图包。"},
    "es": {"area": "{n} lugares de {g}, {c}. Cada uno se comprobó con su ficha oficial el {d}; toca Mapa para abrir el pin. Horarios, precios y consejos de los 109 lugares están en el Map Pack.",
           "areacat": "{n} lugares de {cat} en {g}, {c}. Cada uno se comprobó con su ficha oficial el {d}; toca Mapa para abrir el pin. Horarios y precios, en el Map Pack.",
           "rain": "{n} planes bajo techo en {c}, comprobados con su ficha oficial el {d}. Toca Mapa para abrir el pin. Horarios y precios, en el Map Pack.",
           "night": "{n} lugares de {c} que aguantan la noche, comprobados el {d}. Toca Mapa para abrir el pin. Horarios y precios, en el Map Pack."},
}
STR = {
    "en": {"map": "Map", "checked": "Checked", "cta": "See what's near you now — free",
           "cta2": "Open the free nearby map", "pack": "Hours, prices & tips for all 109 places: the Map Pack",
           "more": "More areas in {c}", "notice": "Notice", "label": "verified places"},
    "ja": {"map": "地図", "checked": "確認日", "cta": "今いる場所の近くを無料でチェック",
           "cta2": "無料の近くマップを開く", "pack": "109か所の営業時間・料金・コツはマップパックで",
           "more": "{c}の他のエリア", "notice": "お知らせ", "label": "確認済みスポット"},
    "tw": {"map": "地圖", "checked": "查證日", "cta": "免費查看你附近的地點",
           "cta2": "開啟免費附近地圖", "pack": "109處的營業時間、價格與小撇步：地圖包",
           "more": "{c}其他區域", "notice": "公告", "label": "已查證景點"},
    "cn": {"map": "Naver地图", "checked": "核实日", "cta": "免费查看你附近的地点",
           "cta2": "打开免费附近地图", "pack": "109个地点的营业时间、价格与攻略：地图包",
           "more": "{c}其他区域", "notice": "通知", "label": "已核实地点"},
    "es": {"map": "Mapa", "checked": "Comprobado", "cta": "Mira qué hay cerca de ti, gratis",
           "cta2": "Abrir el mapa cercano gratis", "pack": "Horarios, precios y consejos de los 109 lugares: Map Pack",
           "more": "Más zonas de {c}", "notice": "Aviso", "label": "lugares verificados"},
}
GRPNAME = {"cn": "groupsCn", "tw": "groupsZh", "ja": "groupsJa"}
E = html.escape

HERE = os.path.dirname(os.path.abspath(__file__))
CLOSURES = os.path.join(HERE, "..", "hub", "data", "spot-closures.json")
CLOSURE_INDEX = os.path.join(HERE, "..", "hub", "data", "closure-pages.json")

# The shared sheet style. /near/ area pages and the closing-day pages wear the
# same one, so the two read as one set of pages on a 390px phone.
CSS_BASE = ('body{font-family:system-ui,-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;'
            'max-width:720px;margin:auto;padding:16px;color:#2B2120;background:#FAF7F2;'
            'overflow-wrap:anywhere;line-height:1.55}h1{font-size:1.35rem;line-height:1.3;margin:18px 0 8px}'
            'li{list-style:none;border-bottom:1px solid #e5ded3;padding:12px 0}h2{font-size:1.05rem;margin:0 0 2px}'
            '.ad{margin:0;color:#5c5348;font-size:.95rem}.mt{margin:6px 0 0;font-size:.9rem}'
            'a{color:#3f6b55}.n{color:#a9512c;font-size:.9rem;margin:6px 0 0}'
            '.cta{display:block;background:#3f6b55;color:#fff;padding:13px;border-radius:10px;'
            'text-align:center;text-decoration:none;margin:14px 0;font-weight:600}'
            '.crumb{font-size:.85rem;margin:0}.crumb a{text-decoration:none}.lead{margin:8px 0 0}'
            '.sib{font-size:.9rem;margin:16px 0}.sib p{margin:4px 0}.pack{margin:20px 0 40px}')

# ---------------------------------------------------------------------------
# Closing-day pages — "Gyeongbokgung closed Tuesday, what to do instead"
#
# Input   hub/data/spot-closures.json, the same file the /hub/nearby/ date
#         filter reads: a closing day exists only where the operator writes one
#         down. Nothing here is guessed, and a place with no entry is never
#         called open or closed.
# Output  /near/{city}/{place}-closed-{weekday}/ in five languages and
#         hub/data/closure-pages.json, the index the hub's link block reads.
#
# A page is written only when MIN_ALTS places in the same city are open on that
# weekday and inside ALT_KM — the thin-page rule the area pages already keep.
# The place itself and every place that shares its closing day are left out of
# the list, so the page cannot send a reader to a second locked door.
# ---------------------------------------------------------------------------
MIN_ALTS = 3
ALT_N = 6
ALT_KM = 3.5

DAY = {
    "en": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
    "ja": ["日曜日", "月曜日", "火曜日", "水曜日", "木曜日", "金曜日", "土曜日"],
    "tw": ["週日", "週一", "週二", "週三", "週四", "週五", "週六"],
    "cn": ["周日", "周一", "周二", "周三", "周四", "周五", "周六"],
    "es": ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"],
}
DAYS = {  # the plural the copy uses ("closed on Tuesdays")
    "en": [d + "s" for d in DAY["en"]],
    "ja": DAY["ja"], "tw": DAY["tw"], "cn": DAY["cn"],
    "es": ["los domingos", "los lunes", "los martes", "los miércoles", "los jueves",
           "los viernes", "los sábados"],
}
MONTH = {    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
           "septiembre", "octubre", "noviembre", "diciembre"],
}

# Place no -> (slug base, short name per language). The short name is what a
# title can hold: spots.json keeps the long form with its parentheses.
CLOSE_SPOTS = {
    10: ("namdaemun-market", {
        "en": "Namdaemun Market", "ja": "南大門市場", "tw": "南大門市場",
        "cn": "南大门市场", "es": "Mercado de Namdaemun"}),
    14: ("gyeongbokgung", {
        "en": "Gyeongbokgung Palace", "ja": "景福宮", "tw": "景福宮",
        "cn": "景福宫", "es": "Palacio Gyeongbokgung"}),
    61: ("deoksugung", {
        "en": "Deoksugung Palace", "ja": "徳寿宮", "tw": "德壽宮",
        "cn": "德寿宫", "es": "Palacio Deoksugung"}),
    67: ("jongmyo", {
        "en": "Jongmyo Royal Shrine", "ja": "宗廟", "tw": "宗廟",
        "cn": "宗庙", "es": "Santuario Jongmyo"}),
    78: ("leeum-museum", {
        "en": "Leeum Museum of Art", "ja": "リウム美術館", "tw": "Leeum 美術館",
        "cn": "Leeum 美术馆", "es": "Museo Leeum"}),
}
# The one place worth naming when the reader wanted this kind of place: a palace
# for a palace, a museum for a museum, a market for a market. It must itself be
# open that weekday or the line is dropped (checked below).
KINDRED = {14: 61, 61: 14, 67: 61, 78: 81, 10: 2}
# Places with a closing day the weekly entry cannot express, so they never appear
# as an alternative on that weekday: the National Museum of Korea shuts its
# permanent galleries on the first Monday of March, June, September and December
# (museum.go.kr, checked 2026-12-09).
WEEKDAY_CAVEAT = {66: (1,)}
# A closing note that belongs on the page but is not a weekly rule.
CLOSE_NOTE = {
    78: {"en": "It also closes on 1 January, Seollal day and Chuseok day.",
         "ja": "1月1日・旧正月・秋夕（チュソク）当日も休館です。",
         "tw": "1月1日、舊正月與秋夕當天也休館。",
         "cn": "1月1日、旧正月和秋夕当天也闭馆。",
         "es": "También cierra el 1 de enero y los días de Seollal y Chuseok."},
}
CCOPY = {
    "en": dict(
        h1="{place} is closed on {days} — {n} places open that day",
        title="{place} closed {days}: {n} open places nearby",
        title_short="{place} closed {days} · {n} nearby",
        desc="{place} shuts every {day}. {n} places nearby stay open that day, checked on {d}: name, address, map. Hours and prices: paid Map Pack.",
        lead="{place} is shut every {day}. These {n} places within {km} stay open, each checked against its operator's public listing on {d}. Tap Map to open the pin.",
        rule="Palace rule: when a public holiday lands on a {day}, the palace opens that day and the next non-holiday becomes its closing day.",
        hol="{date} ({hname}) falls on a {day}, so {place} opens that day and closes on {next} instead.",
        kind="For the same kind of place on a {day}: {name}, {km} away.",
        alts="Open on {days} near {place}",
        about="The place itself",
        area="Every checked place in {area}",
        others="Other closing days",
        faqh="Quick answers",
        q1="Is {place} open on {days}?",
        a1="No. {place} keeps {day} as its weekly closing day.",
        a1b="No. {place} keeps {day} as its weekly closing day, unless a public holiday falls on it.",
        q2="What is open nearby on a {day}?",
        a2="{names} — the {n} places above, all within {km}, each checked on {d}.",
    ),
    "ja": dict(
        h1="{place}は{days}休館 — その日に開いている近くの{n}か所",
        title="{place}{day}休館：近くの代替{n}選",
        title_short="{place}{day}休館・近くの代替{n}選",
        desc="{place}は毎週{day}が休館日です。その日も開いている近くの{n}か所を{d}に運営者の公開情報と照合しました。名称・住所・地図リンクのみで、営業時間・料金は有料マップパックに収録しています。",
        lead="{place}は毎週{day}が休館日です。代わりに使える{n}か所（{km}以内）を{d}に照合しました。ピンをタップすると地図が開きます。",
        rule="宮殿のルール：{day}が祝日と重なる場合は開館し、そのあとの最初の平日が休館日になります。",
        hol="{date}（{hname}）は{day}の祝日のため{place}は開館し、代わりに{next}が休館日になります。",
        kind="同じ系統でよければ{name}（{km}）が{day}も開いています。",
        alts="{place}の近くで{days}に開いている場所",
        about="この場所について",
        area="{area}の確認済みスポット一覧",
        others="ほかの休館日",
        faqh="よくある質問",
        q1="{place}は{days}に開いていますか？",
        a1="いいえ。{place}は毎週{day}が休館日です。",
        a1b="いいえ。{place}は毎週{day}が休館日です（祝日と重なる場合を除く）。",
        q2="{day}の近くで開いているのは？",
        a2="{names}など、上の{n}か所です。すべて{km}以内で、{d}に照合済みです。",
    ),
    "tw": dict(
        h1="{place}{days}休館 — 當天有開的附近{n}處",
        title="{place}{day}休館：附近{n}個替代去處",
        title_short="{place}{day}休館・附近{n}個替代",
        desc="{place}{day}休館。以下{n}處當天照常開放，已於{d}對照業者公開資訊查證；只列名稱、地址與地圖連結，營業時間與價格在付費地圖包。",
        lead="{place}{day}休館。以下{n}處（{km}以內）當天照常開放，已於{d}查證；點選地圖即可開啟座標。",
        rule="宮殿規則：若{day}遇到國定假日則照常開放，並以之後第一個非假日為休館日。",
        hol="{date}（{hname}）是{day}的國定假日，{place}當天開放，改以{next}為休館日。",
        kind="想要同類型的地方，{name}（{km}）{day}也有開。",
        alts="{place}附近{days}有開的地點",
        about="關於這個地方",
        area="{area}已查證景點一覽",
        others="其他休館日",
        faqh="常見問題",
        q1="{place}{days}有開嗎？",
        a1="沒有。{place}{day}休館。",
        a1b="沒有。{place}{day}休館（遇國定假日例外）。",
        q2="{day}附近有什麼有開？",
        a2="{names}等，就是上面{n}處；全部在{km}以內，已於{d}查證。",
    ),
    "cn": dict(
        h1="{place}{days}闭馆 — 当天开放的附近{n}个地点",
        title="{place}{day}闭馆：附近{n}个替代去处",
        title_short="{place}{day}闭馆・附近{n}个替代",
        desc="{place}{day}闭馆。以下{n}处当天照常开放，已于{d}对照运营方公开信息核实；只列名称、地址和地图链接，营业时间与价格在付费地图包。",
        lead="{place}{day}闭馆。以下{n}处（{km}以内）当天照常开放，已于{d}核实；点击“Naver地图”即可打开。",
        rule="宫殿规则：如{day}遇公休日则照常开放，并以之后第一个非公休日为闭馆日。",
        hol="{date}（{hname}）是{day}的公休日，{place}当天开放，改以{next}为闭馆日。",
        kind="想要同类地点，{name}（{km}）{day}也开放。",
        alts="{place}附近{days}开放的地点",
        about="关于这个地点",
        area="{area}已核实地点一览",
        others="其他闭馆日",
        faqh="常见问题",
        q1="{place}{days}开放吗？",
        a1="不开放。{place}{day}闭馆。",
        a1b="不开放。{place}{day}闭馆（遇公休日例外）。",
        q2="{day}附近有哪些开放的地点？",
        a2="{names}等，即上面{n}处；全部在{km}以内，已于{d}核实。",
    ),
    "es": dict(
        h1="El {place} cierra {days} — {n} lugares abiertos ese día",
        title="{place} cerrado {days}: {n} planes cerca",
        title_short="{place} cerrado {days} · {n} cerca",
        desc="El {place} cierra {days}. {n} lugares cerca abren ese día, comprobados el {d}: nombre, dirección y mapa. Horarios y precios: Map Pack.",
        lead="El {place} no abre {days}. Estos {n} lugares a menos de {km} sí abren ese día, comprobados con su ficha oficial el {d}. Toca Mapa para abrir el pin.",
        rule="Regla de los palacios: si un festivo cae un {day}, el palacio abre ese día y el primer día no festivo siguiente pasa a ser su cierre.",
        hol="El {date} ({hname}) cae un {day} y es festivo: el {place} abre y cierra el {next} en su lugar.",
        kind="Para lo mismo un {day}: {name}, a {km}.",
        alts="Abierto {days} cerca del {place}",
        about="El lugar",
        area="Todos los lugares comprobados de {area}",
        others="Otros días de cierre",
        faqh="Respuestas rápidas",
        q1="¿El {place} abre {days}?",
        a1="No. El {place} cierra todos {days}.",
        a1b="No. El {place} cierra todos {days}, salvo que caiga un festivo.",
        q2="¿Qué hay abierto cerca un {day}?",
        a2="{names}: los {n} lugares de arriba, todos a menos de {km}, comprobados el {d}.",
    ),
}
STR_EXTRA = {
    "en": {"near": "Nearby", "dist_km": "{v} km", "dist_m": "{v} m",
           "closedq": "Closed on a weekday?"},
    "ja": {"near": "近くのスポット", "dist_km": "{v}km", "dist_m": "{v}m",
           "closedq": "週に1日の休館日は？"},
    "tw": {"near": "附近景點", "dist_km": "{v}km", "dist_m": "{v}m",
           "closedq": "每週有休館日嗎？"},
    "cn": {"near": "附近地点", "dist_km": "{v}km", "dist_m": "{v}m",
           "closedq": "每周有闭馆日吗？"},
    "es": {"near": "Cerca de ti", "dist_km": "{v} km", "dist_m": "{v} m",
           "closedq": "¿Cierra algún día a la semana?"},
}


# ---------------------------------------------------------------------------
# Holiday pages — "Seoul on Christmas Day: 12 places open"
#
# Input   hub/data/holiday-open.json: per spot and per holiday, the status its
#         operator publishes ('open all year', holiday hours, an explicit closing
#         list that leaves the date out, the palace rule, or an explicit closure).
#         Dates and holiday kinds come from spot-closures.json 'holidays', so the
#         page rolls to next year's date when that file does — the URL does not.
# Output  /near/{city}/{city}-open-{christmas|new-years-day|seollal}/ in five
#         languages and hub/data/holiday-pages.json, the index the hub reads.
#
# Nothing is inferred: a place with no published status is not on the page, and a
# status that contradicts the operator's closing-day entry in spot-closures.json
# drops the place rather than the fact. Hours, prices and tips stay in the pack.
# ---------------------------------------------------------------------------
MAX_OPEN = 20
HOLIDAYS = os.path.join(HERE, "..", "hub", "data", "holiday-open.json")
HOL_SLUG = {"christmas": "christmas", "newyear": "new-years-day", "seollal": "seollal"}
# The kind a closure entry uses for each holiday (spot-closures.json 'hol').
HOL_CLOSE_KIND = {"newyear": "newyear", "seollal": "lunar_day", "christmas": "xmas"}
HPUB = {"en": "Public holidays", "ja": "祝日の営業", "tw": "國定假日",
        "cn": "公休日", "es": "Festivos"}

HCOPY = {
    "en": dict(
        h1="{c} on {hol} ({date}): {n} places open",
        title="{c} on {hol}: {n} places open",
        title_short="{c} · {hol}: {n} open",
        desc="{n} places in {c} whose operator publishes them open on {hol}, {date}, checked {d} — and the ones closed that day.",
        lead="Each place below is open that day on its operator's own word — the palace rule for the palaces, the operator's own notice for everything else. {closed_lead}",
        lead_np="Each place below is open that day on its operator's own notice — open all year, published holiday hours, or a closing-day list that leaves the date out. {closed_lead}",
        closed_lead="{k} places in the same checked list publish {date} as a closed day; they are at the end.",
        closed_lead_none="No place in the same checked list publishes {date} as a closed day.",
        open_h="Open on {date}", closed_h="Closed on {date}",
        why={"palace": "Palace rule: opens on public holidays",
             "always": "Operator: open all year",
             "holiday_hours": "Operator publishes holiday hours",
             "not_closing_day": "Not one of its closing days",
             "published": "Operator publishes it closed"},
        src="Source", faqh="Quick answers",
        q_open="What is open in {c} on {hol}?",
        a_open="{names} — {n} places in all, each checked against its operator's page on {d}.",
        q_palace="Are the palaces open on {hol}?",
        a_palace="{palaces}. The palace rule opens them on a public holiday even when it lands on their weekly closing day.",
        q_closed="What is closed in {c} on {date}?",
        a_closed="{names}.",
        a_closed_none="Nothing in this checked list publishes {date} as a closing day.",
        others_hol="Other holidays in {c}",
        others_city="{hol} in the other cities",
        sources_h="What this page rests on",
        period="Seollal runs {a} to {b}; the day itself is {day}.",
        palace_seollal="At the last Seollal the palace office opened the four palaces and Jongmyo free for the five-day holiday (14–18 Feb 2026); the notice for this one is published closer to the date.",
        shift="{place} would close on {wd}, which is a holiday: it opens that day and takes {next} as its closing day instead.",
        back="All checked places in {c}",
    ),
    "ja": dict(
        h1="{c}・{hol}（{date}）に開いている{n}か所",
        title="{c}・{hol}に開いている{n}か所",
        title_short="{c}・{hol}・{n}か所",
        desc="{c}で{hol}（{date}）に開いていると運営者が公表している{n}か所を{d}に確認。当日休みの場所も併記。名称・住所・地図のみ。",
        lead="以下はすべて、その日に開くと運営者自身が公表している場所です。王宮は宮殿ルール、それ以外は各運営者の告知に従います。{closed_lead}",
        lead_np="以下はすべて、その日に開くと各運営者が公表している場所です（年中無休・祝日営業・休館日に該当せず）。{closed_lead}",
        closed_lead="同じ確認済みリストのうち{k}か所が{date}を休みと公表しており、末尾に載せています。",
        closed_lead_none="同じリストに{date}を休みとする場所はありません。",
        open_h="{date}に開いている場所", closed_h="{date}に休みの場所",
        why={"palace": "宮殿ルール：祝日は開館",
             "always": "年中無休（運営者）",
             "holiday_hours": "祝日も通常営業（運営者）",
             "not_closing_day": "休館日に該当せず",
             "published": "運営者が休みと公表"},
        src="出典", faqh="よくある質問",
        q_open="{c}の{hol}に開いているのは？",
        a_open="{names}など{n}か所。すべて{d}に運営者のページと照合済みです。",
        q_palace="{hol}に王宮は開いていますか？",
        a_palace="{palaces}。宮殿ルールにより、定休日と重なる祝日も開館します。",
        q_closed="{c}で{date}に休みなのは？",
        a_closed="{names}。",
        a_closed_none="この確認済みリストに{date}を休みとする場所はありません。",
        others_hol="{c}のほかの祝日",
        others_city="ほかの都市の{hol}",
        sources_h="このページの根拠",
        period="旧正月の連休は{a}から{b}まで、当日は{day}です。",
        palace_seollal="前回の旧正月（2026年）は、宮殿当局が4大宮と宗廟を5日間無料開放しました。今回の告知は近づいてから出ます。",
        shift="{place}の定休日{wd}が祝日に重なるため、その日は開館し、代わりに{next}が休館日になります。",
        back="{c}の確認済みスポット一覧",
    ),
    "tw": dict(
        h1="{c}・{hol}（{date}）當天開放的{n}處",
        title="{c}・{hol}當天開放{n}處",
        title_short="{c}・{hol}・{n}處",
        desc="{c}在{hol}（{date}）由業者公告照常開放的{n}處，已於{d}核對，並列出當天休息的地點。只列名稱、地址與地圖。",
        lead="以下每一處都是業者自己公告當天開放：宮殿依宮殿規則開門，其餘依各業者的公告。{closed_lead}",
        lead_np="以下每一處都是業者公告當天開放：全年無休、假日營業，或這天不在其休館日。{closed_lead}",
        closed_lead="同一份已查證清單中有{k}處公告{date}休息，列在最後。",
        closed_lead_none="同一份清單裡沒有地點把{date}列為休息日。",
        open_h="{date}開放的地點", closed_h="{date}休息的地點",
        why={"palace": "宮殿規則：國定假日開門",
             "always": "業者：全年無休",
             "holiday_hours": "業者公告假日營業",
             "not_closing_day": "不在其休館日",
             "published": "業者公告休息"},
        src="來源", faqh="常見問題",
        q_open="{c}在{hol}有什麼開放？",
        a_open="{names}等{n}處，全部於{d}對照業者頁面查證。",
        q_palace="{hol}宮殿有開嗎？",
        a_palace="{palaces}。依宮殿規則，即使國定假日落在每週休館日也照常開放。",
        q_closed="{c}在{date}哪裡休息？",
        a_closed="{names}。",
        a_closed_none="這份已查證清單裡，沒有地點把{date}列為休館日。",
        others_hol="{c}的其他節日",
        others_city="其他城市的{hol}",
        sources_h="本頁依據",
        period="舊正月連假為{a}至{b}，當天是{day}。",
        palace_seollal="上一次舊正月（2026年）宮殿當局開放四大宮與宗廟五天免費參觀；這次的公告會在接近時發布。",
        shift="{place}的每週休館日{wd}遇上假日，當天開放，改以{next}為休館日。",
        back="{c}已查證景點一覽",
    ),
    "cn": dict(
        h1="{c}・{hol}（{date}）当天开放的{n}个地点",
        title="{c}・{hol}当天开放{n}个",
        title_short="{c}・{hol}・{n}个",
        desc="{c}在{hol}（{date}）由运营方公告照常开放的{n}个地点，已于{d}核实，并列出当天闭馆的地方。只列名称、地址和地图。",
        lead="以下每个地点都是运营方自己公告当天开放：宫殿按宫殿规则开门，其余按各运营方的公告。{closed_lead}",
        lead_np="以下每个地点都是运营方公告当天开放：全年无休、假日营业，或这一天不在其闭馆日。{closed_lead}",
        closed_lead="同一份已核实清单中有{k}个公告{date}闭馆，列在最后。",
        closed_lead_none="同一份清单里没有地点把{date}列为闭馆日。",
        open_h="{date}开放的地点", closed_h="{date}闭馆的地点",
        why={"palace": "宫殿规则：公休日开门",
             "always": "运营方：全年无休",
             "holiday_hours": "运营方公告假日营业",
             "not_closing_day": "不在其闭馆日",
             "published": "运营方公告闭馆"},
        src="来源", faqh="常见问题",
        q_open="{c}在{hol}有哪些地方开放？",
        a_open="{names}等{n}个，全部于{d}对照运营方页面核实。",
        q_palace="{hol}宫殿开放吗？",
        a_palace="{palaces}。按宫殿规则，即使公休日落在每周闭馆日也照常开放。",
        q_closed="{c}在{date}哪里闭馆？",
        a_closed="{names}。",
        a_closed_none="这份已核实清单里，没有地点把{date}列为闭馆日。",
        others_hol="{c}的其他节日",
        others_city="其他城市的{hol}",
        sources_h="本页依据",
        period="旧正月连假为{a}至{b}，当天是{day}。",
        palace_seollal="上一次旧正月（2026年）宫殿当局开放四大宫和宗庙五天免费参观；这次的公告会在临近时发布。",
        shift="{place}的每周闭馆日{wd}遇上假日，当天开放，改以{next}为闭馆日。",
        back="{c}已核实地点一览",
    ),
    "es": dict(
        h1="{c} en {hol}: {n} lugares abiertos el {date}",
        title="{c} en {hol}: {n} lugares abiertos",
        title_short="{c} · {hol}: {n} abiertos",
        desc="{n} lugares de {c} que su operador publica abiertos el {hol} ({date}), comprobados el {d}, y los que cierran ese día.",
        lead="Cada lugar de la lista está abierto ese día según su propio operador: la regla palaciega para los palacios y el aviso del operador para el resto. {closed_lead}",
        lead_np="Cada lugar está abierto según el aviso de su operador: todo el año, horario de festivo, o una lista de cierre que no incluye esta fecha. {closed_lead}",
        closed_lead="{k} lugares de la misma lista publican el {date} como cierre; están al final.",
        closed_lead_none="Ningún lugar de la misma lista publica el {date} como cierre.",
        open_h="Abierto el {date}", closed_h="Cerrado el {date}",
        why={"palace": "Regla palaciega: abre en festivo",
             "always": "Operador: abre todo el año",
             "holiday_hours": "Operador publica horario de festivo",
             "not_closing_day": "No es día de cierre",
             "published": "El operador lo publica cerrado"},
        src="Fuente", faqh="Respuestas rápidas",
        q_open="¿Qué abre en {c} el {hol}?",
        a_open="{names}: {n} lugares, cada uno comprobado con su operador el {d}.",
        q_palace="¿Abren los palacios el {hol}?",
        a_palace="{palaces}. La regla palaciega los abre en festivo aunque caiga en su día de cierre semanal.",
        q_closed="¿Qué cierra en {c} el {date}?",
        a_closed="{names}.",
        a_closed_none="Ningún lugar de esta lista publica el {date} como día de cierre.",
        others_hol="Otros festivos en {c}",
        others_city="{hol} en las otras ciudades",
        sources_h="En qué se basa esta página",
        period="Seollal va del {a} al {b}; el día propio es el {day}.",
        palace_seollal="En el Seollal de 2026 la oficina de palacios abrió gratis los cuatro palacios y Jongmyo durante los cinco días de fiesta; el aviso de este año se publica más cerca de la fecha.",
        shift="{place} cerraría el {wd}, que es festivo: abre ese día y pasa su cierre al {next}.",
        back="Todos los lugares comprobados de {c}",
    ),
}
HOLNAME = {  # fallback names when the holidays file carries none in that language
    "en": {"christmas": "Christmas Day", "newyear": "New Year's Day", "seollal": "Seollal"},
    "ja": {"christmas": "クリスマス", "newyear": "元日", "seollal": "旧正月"},
    "tw": {"christmas": "聖誕節", "newyear": "元旦", "seollal": "舊正月"},
    "cn": {"christmas": "圣诞节", "newyear": "元旦", "seollal": "旧正月"},
    "es": {"christmas": "Navidad", "newyear": "Año Nuevo", "seollal": "Seollal"},
}


def holiday_windows(clos, order):
    """{key: {day, first, last, names}} from the holiday list spot-closures.json holds."""
    hs = clos.get("holidays") or []
    kinds = (clos.get("holidayKinds") or {})
    out = {}
    for key in order:
        ks = kinds.get(key) or {"christmas": ["xmas"], "newyear": ["newyear"],
                                 "seollal": ["lunar", "lunar_day", "lunar_sub"]}[key]
        hits = [h for h in hs if h.get("kind") in ks]
        if not hits:
            continue
        dates = sorted(datetime.date.fromisoformat(h["date"]) for h in hits)
        single = next((h for h in hits if h.get("kind") == (kinds.get("singleDay") or {}).get(key)), None)
        if single is None:
            single = next((h for h in hits if h.get("kind") == {
                "christmas": "xmas", "newyear": "newyear", "seollal": "lunar_day"}[key]), hits[0])
        out[key] = {"day": datetime.date.fromisoformat(single["date"]),
                    "first": dates[0], "last": dates[-1],
                    "names": single.get("n") or {}}
    return out


def holiday_defs(data, clos, hopen):
    """{path: params} for every city x holiday that has MIN_SPOTS published-open places.

    A status that contradicts the operator's own closing-day entry (a weekly day
    that closes without the palace shift, or a listed holiday closure) drops the
    place from the page and is reported, so the page never argues with the data.
    """
    by_no = {s["no"]: s for s in data["spots"]}
    entries = hopen.get("spots") or {}
    meta = hopen.get("meta") or {}
    order = [k for k in (meta.get("order") or ["christmas", "newyear", "seollal"])]
    wins = holiday_windows(clos, order)
    close_entries = clos.get("spots") or {}
    out, skipped = {}, []
    for key in order:
        win = wins.get(key)
        if not win:
            continue
        wd = (win["day"].weekday() + 1) % 7
        per_city = defaultdict(lambda: {"open": [], "closed": []})
        for no_s, e in entries.items():
            try:
                no = int(no_s)
            except ValueError:
                continue
            st = (e.get("h") or {}).get(key)
            s = by_no.get(no)
            if not st or s is None:
                continue
            ce = close_entries.get(str(no)) or {}
            weekly = wd in (ce.get("w") or [])
            holiday_closed = HOL_CLOSE_KIND.get(key) in (ce.get("hol") or [])
            if st["st"] == "open" and ((weekly and not ce.get("shift")) or holiday_closed):
                skipped.append({"no": no, "holiday": key,
                                "why": "holiday-open.json says open, spot-closures.json says closed"})
                continue
            if st["st"] == "closed" and not (weekly or holiday_closed):
                skipped.append({"no": no, "holiday": key,
                                "why": "says closed but no closing entry backs it"})
                continue
            bucket = "open" if st["st"] == "open" else "closed"
            per_city[s["city"]][bucket].append((e.get("rank", 99), s, st, e))
        for city, lists in per_city.items():
            opens = sorted(lists["open"], key=lambda t: (t[0], t[1]["no"]))[:MAX_OPEN]
            closeds = sorted(lists["closed"], key=lambda t: (t[0], t[1]["no"]))
            if len(opens) < MIN_SPOTS:
                skipped.append({"city": city, "holiday": key,
                                "why": "only %d published-open places" % len(opens)})
                continue
            path = "/near/%s/%s-open-%s/" % (slug(city), slug(city), HOL_SLUG[key])
            out[path] = dict(key=key, city=city, win=win, wd=wd, opens=opens, closeds=closeds)
    return out, skipped, wins


def short_src(name):
    """'Visit Seoul — Gwangjang Market (updated 2026-11-20)' -> 'Visit Seoul'."""
    return re.split(r"\s+—\s+|\s+\(", name, 1)[0].strip()


def holiday_page(lang, path, p, data, clos, all_hol, hopen):
    c = HCOPY[lang]
    key, city = p["key"], p["city"]
    win = p["win"]
    d = data["meta"].get("verifiedDate", "")
    n, k = len(p["opens"]), len(p["closeds"])
    date, datewd = fmt_date(lang, win["day"]), fmt_dateday(lang, win["day"])
    hol = hol_name(lang, p)
    fill = dict(c=CITY[lang][city], hol=hol, date=date, datewd=datewd, n=n, k=k, d=d)
    url = BASE[lang] + path
    t_full = c["title"].format(**fill)
    t_short = c["title_short"].format(**fill)
    title = fit_title([t_full + "｜" + BRAND[lang], t_full,
                       t_short + "｜" + BRAND[lang], t_short])
    desc = c["desc"].format(**fill)
    palaces = [(_s.get(NAMEKEY[lang]) or _s["en"]) for _r, _s, _st, _e in p["opens"]
               if _st.get("why") == "palace"]
    lead = (c["lead"] if palaces else c["lead_np"]).format(
        closed_lead=(c["closed_lead"] if k else c["closed_lead_none"]).format(**fill))

    def src_of(e):
        return ((hopen.get("meta") or {}).get("sources") or {}).get(e.get("src"), {}).get("name") or e.get("src")

    data_sources = (hopen.get("meta") or {}).get("sources") or {}

    def item(s, st, e, is_closed=False):
        nm = s.get(NAMEKEY[lang]) or s["en"]
        srckey = e.get("src")
        src = data_sources.get(srckey) or {}
        why = c["why"][st.get("why", "published")]
        src_url = src.get("url") or ""
        src_name = short_src(src.get("name") or srckey or "")
        link = ('<a href="%s" rel="nofollow noopener">%s</a>' % (E(src_url), E(src_name))
                if src_url else E(src_name))
        return ('<li%s><h2>%s</h2><p class="ad">%s</p>'
                '<p class="why">%s</p>'
                '<p class="mt"><a href="%s" rel="nofollow noopener">%s</a> · %s · %s %s</p></li>'
                % (' class="off"' if is_closed else "", E(nm),
                   E(s.get(ADDRKEY[lang]) or s["addr"]), E(why),
                   E(s[MAPKEY[lang]]), E(STR[lang]["map"]), link,
                   E(STR[lang]["checked"]), E(src.get("checked") or d)))

    opens_html = "".join(item(s, st, e) for _r, s, st, e in p["opens"])
    closed_html = "".join(item(s, st, e, True) for _r, s, st, e in p["closeds"])

    # facts that belong to this holiday only
    notes = []
    if key == "seollal":
        notes.append(c["period"].format(a=fmt_date(lang, win["first"]),
                                        b=fmt_date(lang, win["last"]),
                                        day=datewd))
        for _r, s, st, e in p["opens"]:
            ce = (clos.get("spots") or {}).get(str(s["no"])) or {}
            if not ce.get("shift"):
                continue
            pw = (ce.get("w") or [None])[0]
            for hd, nxt, hn in holiday_bends(clos, pw, lang):
                if not (win["first"] <= hd <= win["last"]):
                    continue
                notes.append(c["shift"].format(place=(s.get(NAMEKEY[lang]) or s["en"]),
                                                wd=DAY[lang][pw], next=fmt_dateday(lang, nxt)))
        if palaces:
            notes.append(c["palace_seollal"])
    notes_html = "".join('<p class="rule">%s</p>' % E(x) for x in notes)

    # FAQ: what opens, the palace rule where palaces are on the page, what closes
    names_open = ("、" if lang in ("ja", "tw", "cn") else ", ").join(
        (s.get(NAMEKEY[lang]) or s["en"]) for _r, s, _st, _e in p["opens"][:4])
    names_closed = ("、" if lang in ("ja", "tw", "cn") else ", ").join(
        (s.get(NAMEKEY[lang]) or s["en"]) for _r, s, _st, _e in p["closeds"][:5])
    faqs = [(c["q_open"].format(**fill), c["a_open"].format(names=names_open, **fill))]
    if palaces:
        faqs.append((c["q_palace"].format(**fill),
                     c["a_palace"].format(palaces=("、" if lang in ("ja", "tw", "cn") else ", ").join(palaces), **fill)))
    faqs.append((c["q_closed"].format(**fill),
                 c["a_closed"].format(names=names_closed, **fill) if k
                 else c["a_closed_none"].format(**fill)))
    faq_html = "".join('<p class="q">%s</p><p class="a">%s</p>' % (E(q), E(a)) for q, a in faqs)

    # sources actually used on this page, once each
    used = []
    for _r, _s, _st, e in p["opens"] + p["closeds"]:
        if e.get("src") and e["src"] not in [u for u, _x in used]:
            used.append((e["src"], data_sources.get(e["src"]) or {}))
    srcs_html = "".join('<li><a href="%s" rel="nofollow noopener">%s</a> — %s</li>'
                        % (E(x.get("url") or ""), E(x.get("name") or u),
                           E(x.get("checked") or d))
                        for u, x in used)

    nav = []
    for ap, q in sorted(all_hol.items()):
        if ap == path:
            continue
        if q["city"] == city:
            nav.append((BASE[lang] + ap, "%s · %s" % (hol_name(lang, q), len(q["opens"]))))
    city_nav = [(BASE[lang] + ap, hol_name(lang, q) + " · " + CITY[lang][q["city"]])
                for ap, q in sorted(all_hol.items())
                if ap != path and q["city"] != city and q["key"] == key]
    sib = '<nav class="sib">'
    if nav:
        sib += '<p>%s</p><p>%s</p>' % (E(c["others_hol"].format(c=CITY[lang][city])),
                                       " · ".join('<a href="%s">%s</a>' % (E(u), E(t)) for u, t in nav))
    if city_nav:
        sib += '<p>%s</p><p>%s</p>' % (E(c["others_city"].format(hol=hol)),
                                       " · ".join('<a href="%s">%s</a>' % (E(u), E(t)) for u, t in city_nav))
    sib += '<p><a href="%s">%s</a></p><p><a href="%s">%s</a></p></nav>' % (
        E(HUB[lang]), E(c["back"].format(c=CITY[lang][city])), E(HUB[lang]), E(STR_EXTRA[lang]["near"]))

    alts_line = "".join('<link rel="alternate" hreflang="%s" href="%s%s">'
                        % (HREFLANG[l], BASE[l], path) for l in LANGS)
    alts_line += '<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE["en"], path)
    og = ('<meta property="og:type" content="article">'
          '<meta property="og:title" content="%s">'
          '<meta property="og:description" content="%s">'
          '<meta property="og:url" content="%s">'
          '<meta property="og:site_name" content="%s">'
          % (E(title), E(desc), E(url), E(BRAND[lang])))

    ld = ""
    if lang != "cn":  # a mainland browser must not parse a single script
        ld = ('<script type="application/ld+json">%s</script>' % json.dumps({
            "@context": "https://schema.org",
            "@graph": [
                {"@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": BRAND[lang], "item": HOME[lang]},
                    {"@type": "ListItem", "position": 2, "name": STR_EXTRA[lang]["near"], "item": HUB[lang]},
                    {"@type": "ListItem", "position": 3, "name": c["h1"].format(**fill), "item": url}]},
                {"@type": "ItemList", "name": c["open_h"].format(**fill), "url": url,
                 "dateModified": d, "numberOfItems": n,
                 "itemListElement": [
                     {"@type": "ListItem", "position": i + 1,
                      "item": {"@type": "Place",
                               "name": s.get(NAMEKEY[lang]) or s["en"],
                               "address": s.get(ADDRKEY[lang]) or s["addr"],
                               "geo": {"@type": "GeoCoordinates",
                                       "latitude": s["lat"], "longitude": s["lng"]}}}
                     for i, (_r, s, _st, _e) in enumerate(p["opens"])]},
                {"@type": "FAQPage", "mainEntity": [
                    {"@type": "Question", "name": q,
                     "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
            ]}, ensure_ascii=False))

    css = CSS_BASE + ('.rule{background:#fff;border:1px solid #e5ded3;border-radius:10px;padding:10px 12px;'
                      'font-size:.92rem;margin:10px 0}.sec{font-size:1.1rem;margin:22px 0 6px}'
                      '.faq .q{margin:10px 0 0;font-weight:700}.faq .a{margin:2px 0 0;color:#5c5348;'
                      'font-size:.95rem}.why{margin:4px 0 0;font-size:.88rem;color:#3f6b55;font-weight:600}'
                      'li.off .why{color:#a9512c}.srcs{font-size:.85rem;color:#5c5348;margin:6px 0 0}'
                      '.srcs li{border:0;padding:3px 0}')
    return """<!doctype html><html lang="%s"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#faf7f2">
<title>%s</title>
<meta name="description" content="%s">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="%s">%s
%s%s
<style>%s</style>
</head><body><p class="crumb"><a href="%s">%s</a> › <a href="%s">%s</a></p>
<h1>%s</h1><p class="lead">%s</p>
%s
<a class="cta" href="%s">%s</a>
<h2 class="sec">%s</h2><ul>%s</ul>
%s
<h2 class="sec">%s</h2><div class="faq">%s</div>
%s
<h2 class="sec">%s</h2><ul class="srcs">%s</ul>
<a class="cta" href="%s">%s</a>
<p class="pack"><a href="%s">%s</a></p></body></html>""" % (
        HREFLANG[lang], E(title), E(desc), url, alts_line, og, ld, css,
        E(HOME[lang]), E(BRAND[lang]), E(HUB[lang]), E(STR_EXTRA[lang]["near"]),
        E(c["h1"].format(**fill)), E(lead), notes_html,
        E(HUB[lang]), E(STR[lang]["cta"]),
        E(c["open_h"].format(**fill)), opens_html,
        ('<h2 class="sec">%s</h2><ul>%s</ul>' % (E(c["closed_h"].format(**fill)), closed_html)) if k else "",
        E(c["faqh"]), faq_html, sib,
        E(c["sources_h"]), srcs_html,
        E(HUB[lang]), E(STR[lang]["cta2"]), E(PACK[lang]), E(STR[lang]["pack"]))


def hol_name(lang, q):
    """The holiday's own name in this language — Seollal keeps one spelling everywhere."""
    if q["key"] == "seollal":
        return HOLNAME[lang]["seollal"]
    key = "zh" if lang == "tw" else lang
    return (q["win"]["names"].get(key) or q["win"]["names"].get("en")
            or HOLNAME[lang][q["key"]])


def haversine(lat1, lng1, lat2, lng2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lng2 - lng1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def py_wd(wd):
    """The file numbers weekdays 0=Sunday; datetime uses 0=Monday."""
    return (wd - 1) % 7


def closes_on(entry, wd):
    """True when the operator's closing day can fall on weekday `wd`.

    An entry narrowed by `nth` (1st/3rd/5th) still counts: the page must not
    recommend a place that is shut on some of that weekday's visits.
    """
    return bool(entry) and wd in (entry.get("w") or [])


def dist_label(lang, km):
    s = STR_EXTRA[lang]
    return s["dist_km"].format(v=("%.1f" % km)) if km >= 1 else s["dist_m"].format(v=int(round(km * 1000)))


def dist_span(lang, km):
    """The radius a page's list covers, rounded up to the next half kilometre."""
    return STR_EXTRA[lang]["dist_km"].format(v=("%g" % (math.ceil(km * 2) / 2.0)))


def fmt_date(lang, dt):
    if lang == "en":
        return "%d %s %d" % (dt.day, MONTH["en"][dt.month - 1], dt.year)
    if lang == "es":
        return "%d de %s de %d" % (dt.day, MONTH["es"][dt.month - 1], dt.year)
    return "%d年%d月%d日" % (dt.year, dt.month, dt.day)


SHORTDAY = {"ja": ["日", "月", "火", "水", "木", "金", "土"]}


def fmt_dateday(lang, dt):
    """A date with its weekday, in the bracket each language closes it with."""
    wd = (dt.weekday() + 1) % 7
    if lang == "ja":
        return "%s（%s）" % (fmt_date(lang, dt), SHORTDAY["ja"][wd])
    if lang in ("tw", "cn"):
        return "%s（%s）" % (fmt_date(lang, dt), DAY[lang][wd])
    return "%s (%s)" % (fmt_date(lang, dt), DAY[lang][wd])


def holiday_bends(clos, wd, lang):
    """Public holidays that land on this closing weekday and the day it moves to.

    The palace rule the operator writes down: it opens on the holiday, and the
    first non-holiday after it becomes the closing day instead. Only dates in
    the file's holidayWindow are known, so the page says nothing outside it.
    """
    hol = {h["date"]: h for h in (clos.get("holidays") or [])}
    key = "zh" if lang == "tw" else lang
    out = []
    for iso, h in sorted(hol.items()):
        dt = datetime.date.fromisoformat(iso)
        if dt.weekday() != py_wd(wd):
            continue
        nxt = dt + datetime.timedelta(days=1)
        while nxt.isoformat() in hol:
            nxt += datetime.timedelta(days=1)
        out.append((dt, nxt, (h.get("n") or {}).get(key) or (h.get("n") or {}).get("en", "")))
    return out


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def grp_label(data, lang, grp):
    k = GRPNAME.get(lang)
    if k and isinstance(data.get(k), dict):
        m = data[k]
        for v in m.values():
            if isinstance(v, dict) and grp in v:
                return v[grp]
    return grp


def short_label(s):
    """Group label without its reading gloss: '乙支路（ウルジロ）' -> '乙支路'."""
    return re.sub(r"\s*[（(][^）)]*[）)]", "", s).strip()


def fit_title(cands):
    """First candidate inside TITLE_MAX UTF-8 bytes; otherwise the shortest one."""
    for c in cands:
        if len(c.encode("utf-8")) <= TITLE_MAX:
            return c
    return min(cands, key=lambda s: len(s.encode("utf-8")))


def closure_defs(data, clos):
    """One entry per place whose weekly closing day the operator writes down.

    Returns ({path: (params, [(km, spot), ...])}, skipped). A place is skipped
    when fewer than MIN_ALTS places in its city are open that weekday inside
    ALT_KM, or when its closing day is not a plain weekday (an `nth` narrowing
    would make "closed every Tuesday" false on most Tuesdays).
    """
    by_no = {s["no"]: s for s in data["spots"]}
    entries = clos.get("spots") or {}
    out, skipped = {}, []
    for no in sorted(CLOSE_SPOTS):
        base, names = CLOSE_SPOTS[no]
        s, entry = by_no.get(no), entries.get(str(no))
        if not s or not entry:
            continue
        w = entry.get("w") or []
        if len(w) != 1 or entry.get("nth"):
            skipped.append({"no": no, "why": "closing day is conditional (nth)"})
            continue
        wd = w[0]
        kin = by_no.get(KINDRED.get(no, -1))
        if kin is not None and (kin["city"] != s["city"] or closes_on(entries.get(str(kin["no"])), wd)
                                or wd in WEEKDAY_CAVEAT.get(kin["no"], ())):
            kin = None
        alts = []
        for t in data["spots"]:
            if t["no"] == no or t["city"] != s["city"]:
                continue
            if t["cat"] == "transit":       # a locker is not a plan for the day
                continue
            if kin is not None and t["no"] == kin["no"]:
                continue                       # named in its own line instead
            if wd in WEEKDAY_CAVEAT.get(t["no"], ()):
                continue
            if closes_on(entries.get(str(t["no"])), wd):
                continue
            km = haversine(s["lat"], s["lng"], t["lat"], t["lng"])
            if km <= ALT_KM:
                alts.append((km, t))
        alts.sort(key=lambda x: x[0])
        alts = alts[:ALT_N]
        if len(alts) < MIN_ALTS:
            skipped.append({"no": no, "why": "only %d open places within %.1f km" % (len(alts), ALT_KM)})
            continue
        path = "/near/%s/%s-closed-%s/" % (slug(s["city"]), base, DAY["en"][wd].lower())
        params = dict(c=s["city"], g=s["grp"], no=no, wd=wd, base=base, names=names,
                      place=s, kin=kin, entry=entry, clos=clos,
                      kin_names=(CLOSE_SPOTS.get(kin["no"], (None, None))[1] if kin is not None else None),
                      kin_km=(haversine(s["lat"], s["lng"], kin["lat"], kin["lng"])
                              if kin is not None else None))
        out[path] = (params, alts)
    return out, skipped


def closure_page(lang, path, p, alts, data, all_closure):
    """One closing-day page, in one language.

    Paid boundary kept: the day it closes is the operator's public notice, but the
    hours, prices and tips of every place stay in the Map Pack.
    """
    place = p["place"]
    name = p["names"][lang]
    n = len(alts)
    d = data["meta"].get("verifiedDate", "")
    t, c, x = STR[lang], CCOPY[lang], STR_EXTRA[lang]
    day, days = DAY[lang][p["wd"]], DAYS[lang][p["wd"]]
    url = BASE[lang] + path
    km_label = dist_span(lang, max(k for k, _ in alts))
    area = grp_label(data, lang, place["grp"])
    fill = dict(place=name, day=day, days=days, n=n, d=d, km=km_label, area=area)
    kin_name = ""
    if p["kin"] is not None:
        kin_name = (p.get("kin_names") or {}).get(lang) or p["kin"].get(NAMEKEY[lang]) or p["kin"]["en"]

    head = c["h1"].format(**fill)
    t_full = c["title"].format(**fill)
    t_short = c["title_short"].format(**fill)
    title = fit_title([t_full + "｜" + BRAND[lang], t_full,
                       t_short + "｜" + BRAND[lang], t_short])
    desc = c["desc"].format(**fill)

    notes = []
    entry = (p.get("entry") or {})
    if entry.get("shift"):
        notes.append(c["rule"].format(**fill))
        for hd, nxt, hn in holiday_bends(p.get("clos") or {}, p["wd"], lang):
            notes.append(c["hol"].format(date=fmt_date(lang, hd), hname=hn,
                                          next=fmt_dateday(lang, nxt), **fill))
    if p["no"] in CLOSE_NOTE:
        notes.append(CLOSE_NOTE[p["no"]][lang])
    if p["kin"] is not None:
        notes.append(c["kind"].format(name=kin_name, km=dist_label(lang, p["kin_km"]), day=day))

    items = []
    for km, s in alts:
        nm = s.get(NAMEKEY[lang]) or s["en"]
        note = ""
        for nt in (s.get("notices") or []):
            msg = nt.get(lang) or nt.get("en") or ""
            if msg:
                note = '<p class="n">%s: %s</p>' % (E(t["notice"]), E(msg))
        items.append(
            '<li><h2>%s</h2><p class="ad">%s</p>%s'
            '<p class="mt"><a href="%s" rel="nofollow noopener">%s</a> · %s · %s %s</p></li>'
            % (E(nm), E(s.get(ADDRKEY[lang]) or s["addr"]), note,
               E(s[MAPKEY[lang]]), E(t["map"]), E(dist_label(lang, km)),
               E(t["checked"]), E(s.get("verified") or d)))

    names3 = ("、" if lang in ("ja", "tw", "cn") else ", ").join(
        (s.get(NAMEKEY[lang]) or s["en"]) for _km, s in alts[:3])
    faqs = [(c["q1"].format(**fill),
             (c["a1b"] if entry.get("shift") else c["a1"]).format(**fill)),
            (c["q2"].format(**fill), c["a2"].format(names=names3, **fill))]
    faq_html = "".join('<p class="q">%s</p><p class="a">%s</p>' % (E(q), E(a)) for q, a in faqs)

    alts_nav = [(BASE[lang] + ap, ep["names"][lang] + " · " + DAY[lang][ep["wd"]])
                for ap, (ep, _a) in sorted(all_closure.items()) if ap != path]
    area_path = "/near/%s/%s/" % (slug(p["c"]), slug(p["g"]))
    sib = ('<nav class="sib"><p><a href="%s">%s</a></p><p><a href="%s">%s</a></p>'
           % (E(BASE[lang] + area_path), E(c["area"].format(area=area)),
              E(HUB[lang]), E(x["near"])))
    if alts_nav:
        sib += '<p>%s</p><p>%s</p>' % (E(c["others"]), " · ".join(
            '<a href="%s">%s</a>' % (E(u), E(lbl)) for u, lbl in alts_nav))
    sib += "</nav>"

    alts_line = "".join('<link rel="alternate" hreflang="%s" href="%s%s">'
                        % (HREFLANG[l], BASE[l], path) for l in LANGS)
    alts_line += '<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE["en"], path)
    og = ('<meta property="og:type" content="article">'
          '<meta property="og:title" content="%s">'
          '<meta property="og:description" content="%s">'
          '<meta property="og:url" content="%s">'
          '<meta property="og:site_name" content="%s">'
          % (E(title), E(desc), E(url), E(BRAND[lang])))

    ld = ""
    if lang != "cn":  # a mainland browser must not parse a single script
        ld = ('<script type="application/ld+json">%s</script>' % json.dumps({
            "@context": "https://schema.org",
            "@graph": [
                {"@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": BRAND[lang], "item": HOME[lang]},
                    {"@type": "ListItem", "position": 2, "name": x["near"], "item": HUB[lang]},
                    {"@type": "ListItem", "position": 3, "name": name, "item": url}]},
                {"@type": "ItemList", "name": head, "url": url, "dateModified": d,
                 "numberOfItems": n,
                 "itemListElement": [
                     {"@type": "ListItem", "position": i + 1,
                      "item": {"@type": "Place",
                               "name": s.get(NAMEKEY[lang]) or s["en"],
                               "address": s.get(ADDRKEY[lang]) or s["addr"],
                               "geo": {"@type": "GeoCoordinates",
                                       "latitude": s["lat"], "longitude": s["lng"]}}}
                     for i, (_km, s) in enumerate(alts)]},
                {"@type": "FAQPage", "mainEntity": [
                    {"@type": "Question", "name": q,
                     "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
            ]}, ensure_ascii=False))

    css = CSS_BASE + ('.rule{background:#fff;border:1px solid #e5ded3;border-radius:10px;padding:10px 12px;'
                      'font-size:.92rem;margin:10px 0}.sec{font-size:1.1rem;margin:22px 0 6px}'
                      '.faq .q{margin:10px 0 0;font-weight:700}.faq .a{margin:2px 0 0;color:#5c5348;'
                      'font-size:.95rem}.about{border-top:1px solid #e5ded3;margin:18px 0 0;padding-top:10px}'
                      '.d{font-size:.85rem;color:#7a6f61;margin:0 0 4px}')
    notes_html = "".join('<p class="rule">%s</p>' % E(s) for s in notes)

    return """<!doctype html><html lang="%s"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#faf7f2">
<title>%s</title>
<meta name="description" content="%s">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="%s">%s
%s%s
<style>%s</style>
</head><body><p class="crumb"><a href="%s">%s</a> › <a href="%s">%s</a></p>
<h1>%s</h1><p class="lead">%s</p>
%s
<a class="cta" href="%s">%s</a>
<h2 class="sec">%s</h2><ul>%s</ul>
<div class="about"><h2>%s</h2><p class="ad">%s</p><p class="mt"><a href="%s" rel="nofollow noopener">%s</a> · %s %s</p></div>
<h2 class="sec">%s</h2><div class="faq">%s</div>
%s
<a class="cta" href="%s">%s</a>
<p class="pack"><a href="%s">%s</a></p></body></html>""" % (
        HREFLANG[lang], E(title), E(desc), url, alts_line, og, ld, css,
        E(HOME[lang]), E(BRAND[lang]), E(HUB[lang]), E(x["near"]),
        E(head), E(c["lead"].format(**fill)), notes_html,
        E(HUB[lang]), E(t["cta"]),
        E(c["alts"].format(**fill)), "".join(items),
        E(c["about"]), E(place.get(ADDRKEY[lang]) or place["addr"]),
        E(place[MAPKEY[lang]]), E(t["map"]), E(t["checked"]), E(place.get("verified") or d),
        E(c["faqh"]), faq_html, sib,
        E(HUB[lang]), E(t["cta2"]), E(PACK[lang]), E(t["pack"]))


def page(lang, path, spots, data, kinds, siblings, closed=None, hol=None):
    n = len(spots)
    d = data["meta"].get("verifiedDate", "")
    t = STR[lang]
    url = BASE[lang] + path
    p = kinds["params"]
    fill = dict(n=n, c=CITY[lang][p["c"]], g=grp_label(data, lang, p.get("g", "")),
                cat=CAT[lang].get(p.get("cat", ""), ""), d=d)
    k = kinds["kind"]
    fill_title = dict(fill, g=short_label(fill["g"]),
                      cat=CAT_SHORT[lang].get(p.get("cat", ""), ""))
    head = HEAD[k][lang].format(**fill)
    t_full = TITLE[k][lang].format(**fill_title)
    t_short = TITLE_NC[k][lang].format(**fill_title)
    title = fit_title([t_full + "｜" + BRAND[lang], t_full,
                       t_short + "｜" + BRAND[lang], t_short])
    desc = DESC[lang][k].format(**fill)
    lead = LEAD[lang][k].format(**fill)

    items = []
    for s in spots:
        name = s.get(NAMEKEY[lang]) or s["en"]
        note = ""
        for nt in (s.get("notices") or []):
            msg = nt.get(lang) or nt.get("en") or ""
            if msg:
                note = '<p class="n">%s: %s</p>' % (E(t["notice"]), E(msg))
        items.append(
            '<li><h2>%s</h2><p class="ad">%s</p>%s'
            '<p class="mt"><a href="%s" rel="nofollow noopener">%s</a> · %s %s</p></li>'
            % (E(name), E(s.get(ADDRKEY[lang]) or s["addr"]), note,
               E(s[MAPKEY[lang]]), E(t["map"]), E(t["checked"]),
               E(s.get("verified") or d)))

    alts = "".join('<link rel="alternate" hreflang="%s" href="%s%s">'
                   % (HREFLANG[l], BASE[l], path) for l in LANGS)
    alts += '<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE["en"], path)

    # Traditional/Simplified share the schema block; the cn pages are script-free
    # (a mainland browser must not parse or fetch a single script), so JSON-LD is
    # limited to the four hosts that can render it.
    ld = ""
    if lang != "cn":
        ld = ('<script type="application/ld+json">%s</script>'
              % json.dumps({
                  "@context": "https://schema.org", "@type": "ItemList",
                  "name": head, "url": url, "dateModified": d,
                  "numberOfItems": n,
                  "itemListElement": [
                      {"@type": "ListItem", "position": i + 1,
                       "item": {"@type": "Place",
                                "name": s.get(NAMEKEY[lang]) or s["en"],
                                "address": s.get(ADDRKEY[lang]) or s["addr"],
                                "geo": {"@type": "GeoCoordinates",
                                        "latitude": s["lat"], "longitude": s["lng"]}}}
                      for i, s in enumerate(spots)]}, ensure_ascii=False))

    sib = ""
    if siblings:
        links = " · ".join('<a href="%s">%s</a>' % (E(u), E(lbl)) for u, lbl in siblings)
        sib = '<nav class="sib"><p>%s</p><p>%s</p>' % (
            E(t["more"].format(c=CITY[lang][p["c"]])), links)
        if closed:
            sib += '<p>%s</p><p>%s</p>' % (
                E(STR_EXTRA[lang]["closedq"]),
                " · ".join('<a href="%s">%s</a>' % (E(u), E(lbl)) for u, lbl in closed))
        if hol:
            sib += '<p>%s</p><p>%s</p>' % (
                E(HPUB[lang]),
                " · ".join('<a href="%s">%s</a>' % (E(u), E(lbl)) for u, lbl in hol))
        sib += "</nav>"

    og = ('<meta property="og:type" content="article">'
          '<meta property="og:title" content="%s">'
          '<meta property="og:description" content="%s">'
          '<meta property="og:url" content="%s">'
          '<meta property="og:site_name" content="%s">'
          % (E(title), E(desc), E(url), E(BRAND[lang])))

    return """<!doctype html><html lang="%s"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#faf7f2">
<title>%s</title>
<meta name="description" content="%s">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="%s">%s
%s%s
<style>%s</style>
</head><body><p class="crumb"><a href="%s">%s</a></p>
<h1>%s</h1><p class="lead">%s</p>
<a class="cta" href="%s">%s</a><ul>%s</ul>
%s
<a class="cta" href="%s">%s</a>
<p class="pack"><a href="%s">%s</a></p></body></html>""" % (
        HREFLANG[lang], E(title), E(desc), url, alts, og, ld, CSS_BASE,
        E(HOME[lang]), E(BRAND[lang]), E(head), E(lead),
        E(HUB[lang]), E(t["cta"]), "".join(items), sib,
        E(HUB[lang]), E(t["cta2"]), E(PACK[lang]), E(t["pack"]))


def sitemap(urls, lastmod):
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
           '        xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for u, alts in urls:
        out.append("  <url>")
        out.append("    <loc>%s</loc>" % u)
        out.append("    <lastmod>%s</lastmod>" % lastmod)
        out.append("    <changefreq>weekly</changefreq>")
        for l, href in alts:
            out.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (l, href))
        out.append("  </url>")
    out.append("</urlset>")
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    here = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument("--spots", default=os.path.join(here, "..", "hub", "data", "spots.json"))
    ap.add_argument("--out", default=None, help="repo root to render into (default: this repo)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    out_root = os.path.abspath(a.out) if a.out else os.path.abspath(os.path.join(here, ".."))

    data = json.load(open(a.spots, encoding="utf-8"))
    spots = data["spots"]

    defs = {}
    by_grp, by_gc, rain, night = defaultdict(list), defaultdict(list), defaultdict(list), defaultdict(list)
    for s in spots:
        by_grp[(s["city"], s["grp"])].append(s)
        by_gc[(s["city"], s["grp"], s["cat"])].append(s)
        if s.get("rain") or s["cat"] == "indoor":
            rain[s["city"]].append(s)
        if s.get("night") or s["cat"] == "market":
            night[s["city"]].append(s)
    for (c, g), L in by_grp.items():
        if len(L) >= MIN_SPOTS:
            defs["/near/%s/%s/" % (slug(c), slug(g))] = ("area", dict(c=c, g=g), L)
    for (c, g, cat), L in by_gc.items():
        if MIN_SPOTS <= len(L) < len(by_grp[(c, g)]):
            defs["/near/%s/%s/%s/" % (slug(c), slug(g), cat)] = ("areacat", dict(c=c, g=g, cat=cat), L)
    for c, L in rain.items():
        if len(L) >= MIN_SPOTS:
            defs["/near/%s/rainy-day/" % slug(c)] = ("rain", dict(c=c), L)
    for c, L in night.items():
        if len(L) >= MIN_SPOTS:
            defs["/near/%s/night/" % slug(c)] = ("night", dict(c=c), L)

    # Closing-day pages: "Gyeongbokgung closed Tuesday, what to do instead".
    clos = json.load(open(CLOSURES, encoding="utf-8")) if os.path.exists(CLOSURES) else {}
    close_defs, close_skipped = closure_defs(data, clos)
    for path, (params, alts) in close_defs.items():
        defs[path] = ("closure", params, alts)
    # Holiday pages: "Seoul on Christmas Day — the places the operator publishes open".
    hopen = json.load(open(HOLIDAYS, encoding="utf-8")) if os.path.exists(HOLIDAYS) else {}
    hol_defs, hol_skipped, hol_wins = holiday_defs(data, clos, hopen)
    # An area page that holds a closing-day place links to its page, and the page
    # links back to the area list, so neither is a dead end.
    close_by_grp = defaultdict(list)
    for path, (params, _alts) in close_defs.items():
        close_by_grp[(params["c"], params["g"])].append(path)

    today = datetime.date.today().isoformat()
    lastmod = data["meta"].get("updated") or today
    written, removed, urls, produced = [], [], [], set()
    per_lang = {l: 0 for l in LANGS}
    for path in sorted(defs):
        kind, params, L = defs[path]
        for lang in LANGS:
            # siblings: the other generated area pages of the same city, then the hub
            sibs = [(BASE[lang] + other, grp_label(data, lang, defs[other][1]["g"]))
                    for other in sorted(defs)
                    if other != path and defs[other][0] == "area"
                    and defs[other][1].get("c") == params.get("c")]
            sibs.append((HUB[lang], STR[lang]["label"]))
            fp = os.path.join(out_root, LANGDIR[lang], path.strip("/"), "index.html")
            rel = os.path.relpath(fp, out_root).replace(os.sep, "/")
            produced.add(rel)
            if kind == "closure":
                html_out = closure_page(lang, path, params, L, data, close_defs)
            else:
                close_links = [(BASE[lang] + cp, "%s · %s" % (close_defs[cp][0]["names"][lang],
                                                              DAY[lang][close_defs[cp][0]["wd"]]))
                               for cp in sorted(close_by_grp.get((params.get("c"), params.get("g")), []))]
                hol_links = [(BASE[lang] + hp, "%s · %s" % (hol_name(lang, hq), len(hq["opens"])))
                             for hp, hq in sorted(hol_defs.items()) if hq["city"] == params.get("c")]
                html_out = page(lang, path, L, data, dict(kind=kind, params=params), sibs,
                                closed=close_links, hol=hol_links)
            per_lang[lang] += 1
            urls.append((BASE[lang] + path, [(HREFLANG[l], BASE[l] + path) for l in LANGS]
                         + [("x-default", BASE["en"] + path)]))
            if a.dry_run:
                written.append(rel)
                continue
            os.makedirs(os.path.dirname(fp), exist_ok=True)
            old = open(fp, encoding="utf-8").read() if os.path.exists(fp) else None
            if old != html_out:
                open(fp, "w", encoding="utf-8").write(html_out)
                written.append(rel)

    # Holiday pages get their own pass: they list places rather than alternatives,
    # so they do not share the area loop's sibling and count bookkeeping.
    for path in sorted(hol_defs):
        q = hol_defs[path]
        for lang in LANGS:
            fp = os.path.join(out_root, LANGDIR[lang], path.strip("/"), "index.html")
            rel = os.path.relpath(fp, out_root).replace(os.sep, "/")
            produced.add(rel)
            html_out = holiday_page(lang, path, q, data, clos, hol_defs, hopen)
            per_lang[lang] += 1
            urls.append((BASE[lang] + path, [(HREFLANG[l], BASE[l] + path) for l in LANGS]
                         + [("x-default", BASE["en"] + path)]))
            if a.dry_run:
                written.append(rel)
                continue
            os.makedirs(os.path.dirname(fp), exist_ok=True)
            old = open(fp, encoding="utf-8").read() if os.path.exists(fp) else None
            if old != html_out:
                open(fp, "w", encoding="utf-8").write(html_out)
                written.append(rel)

    # prune pages this generator owns but no longer produces (an area that fell
    # under MIN_SPOTS, a group renamed) — only inside the near/ trees, never
    # anything else in the repo.
    if not a.dry_run:
        for lang in LANGS:
            root = os.path.join(out_root, LANGDIR[lang], "near")
            for dirpath, _dirs, files in os.walk(root):
                for f in files:
                    fp = os.path.join(dirpath, f)
                    rel = os.path.relpath(fp, out_root).replace(os.sep, "/")
                    if rel not in produced:
                        os.remove(fp)
                        removed.append(rel)
        for lang in LANGS:
            root = os.path.join(out_root, LANGDIR[lang], "near")
            for dirpath, _dirs, _files in os.walk(root, topdown=False):
                if dirpath != root and not os.listdir(dirpath):
                    os.rmdir(dirpath)

    main_urls = [(u, al) for u, al in urls if CN_HOST not in u]
    cn_urls = [(u, al) for u, al in urls if CN_HOST in u]
    # Hand-built pages on the cn host that the /near/ generator does not produce
    # (scripts/build_airport_transfer.py writes it): keep them in the cn sitemap
    # across every daily regeneration.
    cn_urls = cn_urls + [
        ("https://cn.koreatravelbible.com/airport-transfer/",
         [("zh-Hans", "https://cn.koreatravelbible.com/airport-transfer/"),
          ("en", "https://koreatravelbible.com/tools/airport-transfer/"),
          ("ja", "https://koreatravelbible.com/tools/airport-transfer/?lang=ja"),
          ("zh-Hant", "https://koreatravelbible.com/tools/airport-transfer/?lang=tw"),
          ("es", "https://koreatravelbible.com/tools/airport-transfer/?lang=es"),
          ("x-default", "https://koreatravelbible.com/tools/airport-transfer/")])]
    rep = {"generated": today, "verifiedDate": data["meta"].get("verifiedDate"),
           "page_types": len(defs), "pages_total": len(urls),
           "by_kind": {k: sum(1 for v in defs.values() if v[0] == k)
                       for k in ("area", "areacat", "rain", "night", "closure")},
           "closure_pages": len(close_defs), "closure_skipped": close_skipped,
           "holiday_pages": len(hol_defs), "holiday_skipped": hol_skipped,
           "holiday_dates": {"%s" % k: {"day": v["day"].isoformat(),
                                         "first": v["first"].isoformat(),
                                         "last": v["last"].isoformat()}
                             for k, v in sorted(hol_wins.items())},
           "by_lang": per_lang,
           "written": len(written), "removed": removed,
           "sitemap_pseo_urls": len(main_urls), "cn_sitemap_urls": len(cn_urls)}
    if not a.dry_run:
        open(os.path.join(out_root, "sitemap-pseo.xml"), "w", encoding="utf-8").write(
            sitemap(main_urls, lastmod))
        os.makedirs(os.path.join(out_root, "cn"), exist_ok=True)
        open(os.path.join(out_root, "cn", "sitemap-pseo.xml"), "w", encoding="utf-8").write(
            sitemap(cn_urls, lastmod))
        # The index the hub's link block reads: which closing-day pages are live,
        # what they are called and which sitemap path they sit at. Written from the
        # same run that writes the pages, so the two cannot disagree. No build date
        # in it, and rewritten only when the set actually moves, so a quiet morning
        # leaves the file (and git) as it was.
        idx = {"verifiedDate": data["meta"].get("verifiedDate"),
               "pages": [{"path": path, "no": params["no"], "city": params["c"],
                          "weekday": DAY["en"][params["wd"]], "wd": params["wd"],
                          "alt_count": len(alts),
                          "label": {l: "%s · %s" % (params["names"][l], DAY[l][params["wd"]])
                                    for l in LANGS}}
                         for path, (params, alts) in sorted(close_defs.items())]}
        idx_path = os.path.join(out_root, "hub", "data", "closure-pages.json")
        idx_out = json.dumps(idx, ensure_ascii=False, indent=1) + "\n"
        os.makedirs(os.path.dirname(idx_path), exist_ok=True)
        if not os.path.exists(idx_path) or open(idx_path, encoding="utf-8").read() != idx_out:
            open(idx_path, "w", encoding="utf-8").write(idx_out)
        # The same index for the holiday pages, read by build_nearby_links.py.
        hidx = {"verifiedDate": data["meta"].get("verifiedDate"),
                "pages": [{"path": path, "city": q["city"], "holiday": q["key"],
                           "date": q["win"]["day"].isoformat(),
                           "open_count": len(q["opens"]), "closed_count": len(q["closeds"]),
                           "label": {l: "%s · %s" % (hol_name(l, q), q["win"]["day"].isoformat())
                                     for l in LANGS}}
                          for path, q in sorted(hol_defs.items())]}
        hidx_path = os.path.join(out_root, "hub", "data", "holiday-pages.json")
        hidx_out = json.dumps(hidx, ensure_ascii=False, indent=1) + "\n"
        if not os.path.exists(hidx_path) or open(hidx_path, encoding="utf-8").read() != hidx_out:
            open(hidx_path, "w", encoding="utf-8").write(hidx_out)
    print(json.dumps(rep, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
