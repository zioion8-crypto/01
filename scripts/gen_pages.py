#!/usr/bin/env python3
"""KTB programmatic long-tail pages (/near/...), rendered straight into the repo.

Input   hub/data/spots.json (public fields only: name, area, category, address,
        map link, verified date, night/rain flags, notices)
Output  {lang}/near/{c}/{group}/[cat/]index.html for en ja tw es, cn/near/... for
        Simplified Chinese, sitemap-pseo.xml (main host) and cn/sitemap-pseo.xml,
        report.json

Paid boundary: hours, prices and tips are never rendered — those are the paid Map
Pack. A page is written only when it can carry MIN_SPOTS places (no thin pages).

Rules carried over from the 2026-12-08 review (Hark's 175-page set):
  * no bare "KTB" in copy — the brand is spelled out per language
  * no discount code of any kind (codes expire; the pages outlive them)
  * cn. pages carry no <script> at all and load nothing from a third-party host
    (mainland China: everything blocked is simply absent)
  * <title> stays inside 60 characters and 70 UTF-8 bytes; the brand tail is dropped
    when it does not fit, so no title is ever cut mid-character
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

import cju_cancel_card  # 제주공항(CJU) 결항 3단계 생존 카드 (2027-01-01)

MIN_SPOTS = 3

# The free map file every page offers (2026-12-15: TRIAL below referenced a name
# that did not exist, so the generator could not run at all — the pages on disk
# had been patched after the fact by 2115_p1_free_open/patch_near.py).
KML_URL = "https://koreatravelbible.com/free/Korea_Local_Guide_Spots_109.kml"

# 2092 A안 (2026-12-12): /near/ 250장은 noindex 없이 발견·색인 유도가 먼저다.
# 2026-12-26 재판정 후 지피 지시로만 채운다 — 빈 목록 = 전부 유지, 동작 연결 없음.
NEAR_NOINDEX_KINDS: list[str] = []
TITLE_MAX = 70  # UTF-8 bytes
# A Latin title is cut by Google at roughly 60 characters; a CJK one is cut on the
# same pixel width at about 23 characters, which the 70-byte budget already holds.
# Both budgets are checked, so a Japanese or Chinese title keeps its old length and
# only the 19 English and Spanish ones above 60 characters had to give something up
# (P3-PSEO-TITLE, 2026-12-14).
TITLE_MAX_CHARS = 60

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
# The free guides block sits in the #free-guides block of each language home
# (the #paid-packs anchor no longer exists on any home — fix 741, 2026-12-18).
PACK = {
    "en": ORIGIN + "/#free-guides",
    "ja": ORIGIN + "/ja/#free-guides",
    "tw": ORIGIN + "/tw/#free-guides",
    "es": ORIGIN + "/es/#free-guides",
    "cn": CN_HOST + "/#free-guides",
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
    "solo": {
        "en": "{n} places in {c} where one person can order",
        "ja": "{c}で一人でも注文できる{n}選",
        "tw": "{c}一個人也能點餐的{n}處",
        "cn": "{c}一个人也能点餐的{n}个",
        "es": "{n} lugares en {c} donde una persona puede pedir",
    },
    "early": {
        "en": "{n} places in {c} open by 9 in the morning",
        "ja": "{c}で朝9時までに開く{n}選",
        "tw": "{c}早上9點前就開的{n}處",
        "cn": "{c}早上9点前就开的{n}个",
        "es": "{n} lugares en {c} abiertos antes de las 9",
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
    "solo": {
        "en": "Solo dining in {c}: {n} places, minimum orders",
        "ja": "{c} 一人ごはん{n}選・最低注文つき",
        "tw": "{c}一個人吃飯{n}處・最低消費",
        "cn": "{c}一个人吃饭{n}个・最低消费",
        "es": "Comer solo en {c}: {n} lugares y mínimos",
    },
    "early": {
        "en": "Open early in {c}: {n} places by 9am, checked",
        "ja": "{c} 朝早く開く{n}選・9時まで",
        "tw": "{c}一早開門{n}處・9點前",
        "cn": "{c}一早开门{n}个・9点前",
        "es": "Abierto temprano en {c}: {n} lugares antes de las 9",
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
    "solo": {"en": "Solo dining: {n} places, minimum orders",
             "ja": "一人ごはん{n}選・最低注文つき",
             "tw": "一個人吃飯{n}處・最低消費", "cn": "一个人吃饭{n}个・最低消费",
             "es": "Comer solo: {n} lugares y mínimos"},
    "early": {"en": "Open early: {n} places by 9am",
              "ja": "朝早く開く{n}選・9時まで",
              "tw": "一早開門{n}處・9點前", "cn": "一早开门{n}个・9点前",
              "es": "Abierto temprano: {n} lugares antes de las 9"},
}
DESC = {
    "en": {"area": "{n} places in {g}, {c}, each re-checked on {d}: name, address and a map link. Hours, prices and tips are open free.",
           "areacat": "{n} {cat} in {g}, {c}, checked {d}: name, address, map link; hours, prices and tips open free.",
           "rain": "{n} rainy-day places in {c}, re-checked on {d}: name, address and a map link. Hours and prices are open free.",
           "night": "{n} places open into the night in {c}, re-checked on {d}: name, address and a map link. Hours and prices are open free.",
           "solo": "{n} places in {c} where one person can order, checked {d}: minimum order, hours and map link. All free.",
           "early": "{n} food and cafe places in {c} open by 9am, checked {d}: opening time, address and map link. All free."},
    "ja": {"area": "{c}・{g}の{n}か所を{d}に運営者の公開情報と照合。名称・住所・地図リンクのみ。営業時間・料金・コツも無料で読めます。",
           "areacat": "{c}・{g}の{cat}{n}か所を{d}に照合。名称・住所・地図リンクのみ。営業時間・料金・コツも無料で読めます。",
           "rain": "{c}の雨の日{n}か所を{d}に照合。名称・住所・地図リンクのみ。営業時間・料金も無料で読めます。",
           "night": "{c}の夜{n}か所を{d}に照合。名称・住所・地図リンクのみ。営業時間・料金も無料で読めます。",
           "solo": "{c}で一人でも注文できる{n}か所を{d}に照合。最低注文・営業時間・地図つき。すべて無料。",
           "early": "{c}で朝9時までに開く飲食{n}か所を{d}に照合。開店時間・住所・地図つき。すべて無料。"},
    "tw": {"area": "{c}・{g}{n}處地點於{d}對照業者公開資訊查證。只列名稱、地址與地圖連結；營業時間、價格與小撇步全部免費。",
           "areacat": "{c}・{g}{cat}{n}處於{d}查證。只列名稱、地址與地圖連結；營業時間、價格與小撇步全部免費。",
           "rain": "{c}雨天{n}處於{d}查證。只列名稱、地址與地圖連結；營業時間、價格全部免費。",
           "night": "{c}夜間{n}處於{d}查證。只列名稱、地址與地圖連結；營業時間、價格全部免費。",
           "solo": "{c}一個人也能點餐的{n}處於{d}查證。最低消費、營業時間與地圖連結，全部免費。",
           "early": "{c}早上9點前就開的餐飲{n}處於{d}查證。開門時間、地址與地圖連結，全部免費。"},
    "cn": {"area": "{c}・{g}{n}个地点均于{d}对照运营方公开信息核实。只列名称、地址和Naver地图链接；营业时间、价格与攻略全部免费。",
           "areacat": "{c}・{g}{cat}{n}个均于{d}核实。只列名称、地址和Naver地图链接；营业时间、价格与攻略全部免费。",
           "rain": "{c}雨天{n}个去处均于{d}核实。只列名称、地址和Naver地图链接；营业时间、价格全部免费。",
           "night": "{c}夜间{n}个地点均于{d}核实。只列名称、地址和Naver地图链接；营业时间、价格与攻略全部免费。",
           "solo": "{c}一个人也能点餐的{n}个均于{d}核实。最低消费、营业时间和地图链接，全部免费。",
           "early": "{c}早上9点前就开的餐饮{n}个均于{d}核实。开门时间、地址和地图链接，全部免费。"},
    "es": {"area": "{n} lugares en {g}, {c}, revisados el {d}: nombre, dirección y enlace al mapa. Horarios, precios y consejos, gratis.",
           "areacat": "{n} lugares de {cat} en {g}, {c}, revisados el {d}: nombre y mapa. Horarios y precios, gratis.",
           "rain": "{n} planes para días de lluvia en {c}, revisados el {d}: nombre y mapa. Horarios y precios, gratis.",
           "night": "{n} lugares abiertos de noche en {c}, revisados el {d}: nombre y mapa. Horarios y precios, gratis.",
           "solo": "{n} lugares en {c} donde una persona puede pedir, revisados el {d}: pedido mínimo, horarios y mapa. Gratis.",
           "early": "{n} lugares de comida en {c} abiertos antes de las 9, revisados el {d}: hora, dirección y mapa. Gratis."},
}
LEAD = {
    "en": {"area": "{n} places in {g}, {c}. Each was checked against its operator's public listing on {d} — tap Map to open the pin. Hours, prices and tips for all 109 places are open free.",
           "areacat": "{n} {cat} in {g}, {c}. Each was checked against its operator's public listing on {d} — tap Map to open the pin. Hours, prices and tips are open free.",
           "rain": "{n} places in {c} that keep working when it rains, checked against their operator's public listing on {d}. Tap Map to open the pin. Hours and prices are open free.",
           "night": "{n} places in {c} that run into the night, checked against their operator's public listing on {d}. Tap Map to open the pin. Hours and prices are open free.",
           "solo": "{n} places in {c} where a one-person order was confirmed on {d}, with the minimum order recorded for each. Tap Map to open the pin. Hours and prices are open free.",
           "early": "{n} food and cafe places in {c} whose recorded opening time is 9am or earlier, checked on {d}. Tap Map to open the pin. Hours and prices are open free."},
    "ja": {"area": "{c}・{g}の{n}か所です。すべて{d}に運営者の公開情報と照合し、ピンをタップすると地図が開きます。営業時間・料金・コツ（109か所）も無料で読めます。",
           "areacat": "{c}・{g}の{cat}{n}か所です。すべて{d}に照合済みで、ピンをタップすると地図が開きます。営業時間・料金・コツも無料で読めます。",
           "rain": "{c}で雨の日にも使える{n}か所です。{d}に照合済み。ピンをタップすると地図が開きます。営業時間・料金も無料で読めます。",
           "night": "{c}で夜まで使える{n}か所です。{d}に照合済み。ピンをタップすると地図が開きます。営業時間・料金も無料で読めます。",
           "solo": "{c}で1人注文を確認した{n}か所です（{d}照合）。最低注文も記録しています。ピンをタップすると地図が開きます。",
           "early": "{c}で開店が朝9時以前と記録された飲食{n}か所です（{d}照合）。ピンをタップすると地図が開きます。"},
    "tw": {"area": "{c}・{g}的{n}處地點，全部於{d}對照業者公開資訊查證，點選地圖即可開啟座標。營業時間、價格與小撇步（109 處）全部免費。",
           "areacat": "{c}・{g}的{cat}{n}處，全部於{d}查證，點選地圖即可開啟座標。營業時間、價格與小撇步全部免費。",
           "rain": "{c}雨天也能走的{n}處，於{d}查證，點選地圖即可開啟座標。營業時間與價格全部免費。",
           "night": "{c}夜間可去的{n}處，於{d}查證，點選地圖即可開啟座標。營業時間與價格全部免費。",
           "solo": "{c}已確認一人可點餐的{n}處（{d}查證），每處都記錄了最低消費。點選地圖即可開啟座標。",
           "early": "{c}記錄開門時間為早上9點前的餐飲{n}處（{d}查證）。點選地圖即可開啟座標。"},
    "cn": {"area": "{c}・{g}的{n}个地点，全部于{d}对照运营方公开信息核实，点击“Naver地图”即可打开。营业时间、价格与攻略（109 个地点）全部免费。",
           "areacat": "{c}・{g}的{cat}{n}个，全部于{d}核实，点击“Naver地图”即可打开。营业时间、价格与攻略全部免费。",
           "rain": "{c}雨天可去的{n}个地点，于{d}核实，点击“Naver地图”即可打开。营业时间与价格全部免费。",
           "night": "{c}夜间可去的{n}个地点，于{d}核实，点击“Naver地图”即可打开。营业时间与价格全部免费。",
           "solo": "{c}已确认一人可点餐的{n}个（{d}核实），每处都记录了最低消费。点击“Naver地图”即可打开。",
           "early": "{c}记录开门时间为早上9点前的餐饮{n}个（{d}核实）。点击“Naver地图”即可打开。"},
    "es": {"area": "{n} lugares de {g}, {c}. Cada uno se comprobó con su ficha oficial el {d}; toca Mapa para abrir el pin. Horarios, precios y consejos de los 109 lugares son gratis.",
           "areacat": "{n} lugares de {cat} en {g}, {c}. Cada uno se comprobó con su ficha oficial el {d}; toca Mapa para abrir el pin. Horarios y precios, gratis.",
           "rain": "{n} planes bajo techo en {c}, comprobados con su ficha oficial el {d}. Toca Mapa para abrir el pin. Horarios y precios, gratis.",
           "night": "{n} lugares de {c} que aguantan la noche, comprobados el {d}. Toca Mapa para abrir el pin. Horarios y precios, gratis.",
           "solo": "{n} lugares de {c} donde se confirmó el pedido para una persona el {d}, con el pedido mínimo registrado. Toca Mapa para abrir el pin.",
           "early": "{n} lugares de comida de {c} con apertura registrada a las 9 o antes, comprobados el {d}. Toca Mapa para abrir el pin."},
}
# ---------------------------------------------------------------------------
# Two district queries that ranked and never earned a click (2026-12-17)
#
# GSC, 16 Dec: 'mapo district' 623 impressions / 0 clicks, 'yongsan district'
# 230 / 0. Both ranked the area page ('/near/seoul/hongdae-mapo/',
# '/near/seoul/itaewon-yongsan/'), but the snippet read like the site's own
# index — '8 checked places · Hongdae & Mapo, Seoul' — and the description was
# the same list-count boilerplate every other /near/ page carries, so nothing
# in the result said what the page holds or why it is worth a click.
#
# These two pages now lead with the name a searcher types (the ward, not the
# neighbourhood pair), the place count, the free promise and the date; the
# description names the landmarks that are actually on the page. Only those two
# area pages are affected: an entry here replaces the title, description, h1
# and hero line of that (city, group) page, and everything else is generated
# from the same rows as before. Limits stay the ones fit_title enforces
# (60 characters, 70 bytes) and the description limit of 160.
# ---------------------------------------------------------------------------
DISTRICT = {
    ("Seoul", "Hongdae & Mapo"): {
        "en": dict(
            gq="Mapo District",
            land="Hongdae, Mangwon Market, Haneul Park",
            title=["{gq} (Hongdae), {c}: {n} places & prices — free",
                   "{gq}, {c}: {n} checked places, free"],
            desc=("{gq}, {c}: {land}. {n} places, each checked on {d} — "
                  "hours, prices, solo dining at {solo} of the {n}. All 109 free."),
            h1="{gq}, {c} — {n} checked places",
            lead=("{n} places in {gq}, {c}. Each was checked against its operator's "
                  "public listing on {d} — hours, prices and the map link on every "
                  "card, and {solo} places where a single person can order. "
                  "All 109 places and the .kml map file are free.")),
        "ja": dict(
            gq="麻浦区（弘大）",
            land="弘大・望遠市場・天空公園",
            title=["{gq}{n}か所・料金と時間｜無料", "{gq}{n}か所｜無料"],
            desc=("{c}・{gq}の{n}か所。{land}など、すべて{d}に運営者の公開情報と"
                  "照合済み。営業時間・料金・お一人様可否まで無料で読めます。"),
            h1="{c}・{gq}の確認済み{n}か所",
            lead=("{c}・{gq}の{n}か所です。すべて{d}に運営者の公開情報と照合しました。"
                  "営業時間・料金・地図リンクは各カードに、{solo}か所はお一人様でも"
                  "注文できます。109か所と地図ファイル（.kml）はすべて無料です。")),
        "tw": dict(
            gq="麻浦區（弘大）",
            land="弘大、望遠市場、天空公園",
            title=["{gq}{n}處·營業時間與價格｜免費", "{gq}{n}處｜免費"],
            desc=("{c}・{gq}的{n}處：{land}等，全部於{d}對照業者公開資訊查證。"
                  "營業時間、價格、一人用餐資訊全部免費。"),
            h1="{c}・{gq}已查證{n}處",
            lead=("{c}・{gq}的{n}處，全部於{d}對照業者公開資訊查證。營業時間、價格與"
                  "地圖連結都在卡片上；其中{solo}處一人也能點餐。"
                  "109 處與地圖檔（.kml）全部免費。")),
        "cn": dict(
            gq="麻浦区（弘大）",
            land="弘大、望远市场、天空公园",
            title=["{gq}{n}处·营业时间与价格｜免费", "{gq}{n}处｜免费"],
            desc=("{c}・{gq}的{n}处：{land}等，全部于{d}对照运营方公开信息核实。"
                  "营业时间、价格、一个人吃饭信息全部免费。"),
            h1="{c}・{gq}已核实{n}处",
            lead=("{c}・{gq}的{n}处，全部于{d}对照运营方公开信息核实。营业时间、价格与"
                  "地图链接都在卡片上；其中{solo}处一人也能点餐。"
                  "109 处与地图文件（.kml）全部免费。")),
        "es": dict(
            gq="Distrito de Mapo",
            land="Hongdae, el mercado de Mangwon y el parque Haneul",
            title=["{gq} (Hongdae), {c}: metro y horarios",
                   "{gq} (Hongdae), {c}: {n} lugares"],
            desc=("{gq} (Hongdae y Yeonnam), {c}: Línea 2 y AREX. {n} lugares "
                  "comprobados el {d} con horario, precio y para uno. Gratis."),
            h1="{gq} (Hongdae), {c}: {n} lugares comprobados",
            lead=("El distrito de Mapo (마포구) reúne Hongdae, Yeonnam-dong y Sangsu, a 1 "
                  "parada de AREX desde la estación de Seúl o directo por la Línea 2. "
                  "{n} lugares comprobados el {d}: horario, estación más cercana y "
                  "precios en cada ficha, y {solo} donde se puede pedir para una "
                  "persona. Los 109 lugares y el archivo .kml son gratis.")),
    },
    ("Seoul", "Itaewon & Yongsan"): {
        "en": dict(
            gq="Yongsan District",
            land="N Seoul Tower, Leeum, the National Museum",
            title=["{gq} (Itaewon), {c}: {n} places & prices",
                   "{gq}, {c}: {n} checked places, free"],
            desc=("{gq}, {c}: {land}. {n} places checked on {d} — hours, prices, "
                  "{rain} indoors when it rains. All 109 free."),
            h1="{gq}, {c} — {n} checked places",
            lead=("{n} places in {gq}, {c}. Each was checked against its operator's "
                  "public listing on {d} — hours, prices and the map link on every "
                  "card, and {rain} of the {n} are indoors when it rains. "
                  "All 109 places and the .kml map file are free.")),
        "ja": dict(
            gq="龍山区（梨泰院）",
            land="Nソウルタワー・リーウム美術館・国立中央博物館",
            title=["{gq}{n}か所・料金と時間｜無料", "{gq}{n}か所｜無料"],
            desc=("{c}・{gq}の{n}か所。{land}など、すべて{d}に運営者の公開情報と"
                  "照合済み。営業時間・料金に加え、雨の日でも使える{rain}か所も"
                  "無料で読めます。"),
            h1="{c}・{gq}の確認済み{n}か所",
            lead=("{c}・{gq}の{n}か所です。すべて{d}に運営者の公開情報と照合しました。"
                  "営業時間・料金・地図リンクは各カードに、{n}か所のうち{rain}か所は"
                  "雨の日でも使えます。109か所と地図ファイル（.kml）はすべて無料です。")),
        "tw": dict(
            gq="龍山區（梨泰院）",
            land="N首爾塔、Leeum 美術館、國立中央博物館",
            title=["{gq}{n}處·營業時間與價格｜免費", "{gq}{n}處｜免費"],
            desc=("{c}・{gq}的{n}處：{land}等，全部於{d}對照業者公開資訊查證。"
                  "營業時間、價格、雨天也能走的{rain}處全部免費。"),
            h1="{c}・{gq}已查證{n}處",
            lead=("{c}・{gq}的{n}處，全部於{d}對照業者公開資訊查證。營業時間、價格與"
                  "地圖連結都在卡片上；{n}處中有{rain}處雨天也能走。"
                  "109 處與地圖檔（.kml）全部免費。")),
        "cn": dict(
            gq="龙山区（梨泰院）",
            land="N首尔塔、Leeum 美术馆、国立中央博物馆",
            title=["{gq}{n}处·营业时间与价格｜免费", "{gq}{n}处｜免费"],
            desc=("{c}・{gq}的{n}处：{land}等，全部于{d}对照运营方公开信息核实。"
                  "营业时间、价格、雨天也能去的{rain}处全部免费。"),
            h1="{c}・{gq}已核实{n}处",
            lead=("{c}・{gq}的{n}处，全部于{d}对照运营方公开信息核实。营业时间、价格与"
                  "地图链接都在卡片上；{n}处中有{rain}处雨天也能去。"
                  "109 处与地图文件（.kml）全部免费。")),
        "es": dict(
            gq="Distrito de Yongsan",
            land="N Seoul Tower, Leeum y el Museo Nacional",
            title=["{gq} (Itaewon), {c}: metro y horarios",
                   "{gq} (Itaewon), {c}: {n} lugares"],
            desc=("{gq} (Itaewon, Namsan y Samgakji), {c}: líneas 6 y 4. {n} lugares "
                  "comprobados el {d} con horario y precio. Gratis, sin registro."),
            h1="{gq} (Itaewon), {c}: {n} lugares comprobados",
            lead=("El distrito de Yongsan (용산구) conecta Itaewon, N Seoul Tower (Namsan) y "
                  "la estación Yongsan (KTX) por las líneas 4 y 6. {n} lugares "
                  "comprobados el {d}: horario, salidas de metro y precios en cada "
                  "ficha; {rain} de los {n} son bajo techo si llueve. Los 109 lugares "
                  "y el archivo .kml son gratis.")),
    },
}


# ---------------------------------------------------------------------------
# 2026-12-17: the rest of the area pages, same treatment as Mapo and Yongsan
#
# GSC on 16 Dec showed the two district queries ('mapo district' 623 impressions /
# 0 clicks, 'yongsan district' 230 / 0) landing on the area pages while the
# snippet read like the site's own index. The same list boilerplate is on every
# other area page, so the other 14 area lists (Seoul 7, Busan 4, Jeju 3) get the
# ward or neighbourhood name a searcher types in front of the title,
# description, h1 and hero line, with the numbers computed from the page's own
# rows: the place count, the solo-OK count (home-open.json), the rain count
# (rain flag or indoor category — list_facts), the check date and the free 109.
# No fact is typed in: an entry below holds only the name a searcher types (gq)
# and the landmarks that are rows on that page (land); the copy comes from the
# templates, filled by page(). 'both' names solo and rain stops; 'solo' (Nampo &
# Jung, where no row is flagged for rain) names only solo dining. Title limits
# stay the ones fit_title enforces (60 chars / 70 bytes); descriptions are kept
# inside the 160-char limit and seo_check verifies that on every page rendered.
# ---------------------------------------------------------------------------
DISTRICT_T = {
    "en": {
        "both": dict(
            title=["{gq}, {c}: {n} places, hours & prices — free",
                   "{gq}, {c}: {n} checked places, free"],
            desc="{gq}, {c}: {land}. {n} checked on {d}: hours, prices, {solo} solo-OK, {rain} rain-proof. All 109 free.",
            h1="{gq}, {c} — {n} checked places",
            lead="{n} places in {gq}, {c}. Each was checked against its operator's public listing on {d} — hours, prices and the map link on every card, {solo} of the {n} take a single diner, and {rain} work in rain. All 109 places and the .kml map file are free."),
        "solo": dict(
            title=["{gq}, {c}: {n} places, hours & prices — free",
                   "{gq}, {c}: {n} checked places, free"],
            desc="{gq}, {c}: {land}. {n} places checked on {d}: hours, prices, {solo} solo-OK. All 109 free.",
            h1="{gq}, {c} — {n} checked places",
            lead="{n} places in {gq}, {c}. Each was checked against its operator's public listing on {d} — hours, prices and the map link on every card, and {solo} of the {n} take a single diner. All 109 places and the .kml map file are free."),
    },
    "ja": {
        "both": dict(
            title=["{gq}{n}か所・料金と時間｜無料",
                   "{gq}{n}か所｜無料"],
            desc="{c}・{gq}の{n}か所。{land}など、すべて{d}に運営者の公開情報と照合済み。営業時間・料金・お一人様{solo}か所・雨の日{rain}か所も無料で読めます。",
            h1="{c}・{gq}の確認済み{n}か所",
            lead="{c}・{gq}の{n}か所です。すべて{d}に運営者の公開情報と照合しました。営業時間・料金・地図リンクは各カードに、{solo}か所はお一人様でも注文でき、{rain}か所は雨の日でも使えます。109か所と地図ファイル（.kml）はすべて無料です。"),
        "solo": dict(
            title=["{gq}{n}か所・料金と時間｜無料",
                   "{gq}{n}か所｜無料"],
            desc="{c}・{gq}の{n}か所。{land}など、すべて{d}に運営者の公開情報と照合済み。営業時間・料金・お一人様{solo}か所も無料で読めます。",
            h1="{c}・{gq}の確認済み{n}か所",
            lead="{c}・{gq}の{n}か所です。すべて{d}に運営者の公開情報と照合しました。営業時間・料金・地図リンクは各カードに、{solo}か所はお一人様でも注文できます。109か所と地図ファイル（.kml）はすべて無料です。"),
    },
    "tw": {
        "both": dict(
            title=["{gq}{n}處·營業時間與價格｜免費",
                   "{gq}{n}處｜免費"],
            desc="{c}・{gq}的{n}處：{land}等，全部於{d}對照業者公開資訊查證。營業時間、價格、一人用餐{solo}處、雨天{rain}處全部免費。",
            h1="{c}・{gq}已查證{n}處",
            lead="{c}・{gq}的{n}處，全部於{d}對照業者公開資訊查證。營業時間、價格與地圖連結都在卡片上；其中{solo}處一人也能點餐，{rain}處雨天也能走。109 處與地圖檔（.kml）全部免費。"),
        "solo": dict(
            title=["{gq}{n}處·營業時間與價格｜免費",
                   "{gq}{n}處｜免費"],
            desc="{c}・{gq}的{n}處：{land}等，全部於{d}對照業者公開資訊查證。營業時間、價格、一人用餐{solo}處全部免費。",
            h1="{c}・{gq}已查證{n}處",
            lead="{c}・{gq}的{n}處，全部於{d}對照業者公開資訊查證。營業時間、價格與地圖連結都在卡片上；其中{solo}處一人也能點餐。109 處與地圖檔（.kml）全部免費。"),
    },
    "cn": {
        "both": dict(
            title=["{gq}{n}处·营业时间与价格｜免费",
                   "{gq}{n}处｜免费"],
            desc="{c}・{gq}的{n}处：{land}等，全部于{d}对照运营方公开信息核实。营业时间、价格、一个人吃饭{solo}处、雨天{rain}处全部免费。",
            h1="{c}・{gq}已核实{n}处",
            lead="{c}・{gq}的{n}处，全部于{d}对照运营方公开信息核实。营业时间、价格与地图链接都在卡片上；其中{solo}处一人也能点餐，{rain}处雨天也能去。109 处与地图文件（.kml）全部免费。"),
        "solo": dict(
            title=["{gq}{n}处·营业时间与价格｜免费",
                   "{gq}{n}处｜免费"],
            desc="{c}・{gq}的{n}处：{land}等，全部于{d}对照运营方公开信息核实。营业时间、价格、一个人吃饭{solo}处全部免费。",
            h1="{c}・{gq}已核实{n}处",
            lead="{c}・{gq}的{n}处，全部于{d}对照运营方公开信息核实。营业时间、价格与地图链接都在卡片上；其中{solo}处一人也能点餐。109 处与地图文件（.kml）全部免费。"),
    },
    "es": {
        "both": dict(
            title=["{gq}, {c}: {n} lugares, gratis",
                   "{gq}, {c}: {n} lugares"],
            desc="{gq}, {c}: {land}. {n} lugares ({d}): horario, precio, {solo} para uno, {rain} bajo techo. Gratis.",
            h1="{gq}, {c}: {n} lugares comprobados",
            lead="{n} lugares de {gq}, en {c}. Cada uno se comprobó con su ficha oficial el {d}: horario, precio y mapa en cada ficha; {solo} donde se puede pedir para una persona y {rain} bajo techo si llueve. Los 109 lugares y el archivo .kml son gratis."),
        "solo": dict(
            title=["{gq}, {c}: {n} lugares, gratis",
                   "{gq}, {c}: {n} lugares"],
            desc="{gq}, {c}: {land}. {n} lugares ({d}): horario, precio y para uno. Gratis.",
            h1="{gq}, {c}: {n} lugares comprobados",
            lead="{n} lugares de {gq}, en {c}. Cada uno se comprobó con su ficha oficial el {d}: horario, precio y mapa en cada ficha, y {solo} donde se puede pedir para una persona. Los 109 lugares y el archivo .kml son gratis."),
    },
}
DISTRICT_MORE = {
    ("Seoul", "Bukchon & Samcheong"): dict(
        v="both",
        gq={"en": "Bukchon", "ja": "北村", "tw": "北村", "cn": "北村", "es": "Bukchon"},
        land={"en": "Bukchon Hanok Village, Gyeongbokgung Palace, MMCA Seoul", "ja": "北村韓屋村・景福宮・国立現代美術館", "tw": "北村韓屋村、景福宮、國立現代美術館", "cn": "北村韩屋村、景福宫、国立现代美术馆", "es": "la aldea hanok de Bukchon, el palacio Gyeongbokgung y el MMCA de Seúl"}),
    ("Seoul", "Euljiro"): dict(
        v="both",
        gq={"en": "Euljiro", "ja": "乙支路", "tw": "乙支路", "cn": "乙支路", "es": "Euljiro"},
        land={"en": "Euljiro Nogari Alley, Gwangjang Market, Cheonggyecheon Stream", "ja": "乙支路ノガリ横丁・広蔵市場・清渓川", "tw": "乙支路下酒菜巷、廣藏市場、清溪川", "cn": "乙支路下酒菜巷、广藏市场、清溪川", "es": "el callejón Nogari, Gwangjang Market y el arroyo Cheonggyecheon"}),
    ("Seoul", "Gangnam"): dict(
        v="both",
        gq={"en": "Gangnam District", "ja": "江南区", "tw": "江南區", "cn": "江南区", "es": "Gangnam"},
        land={"en": "Starfield Library, Banpo Hangang Park, SEA LIFE Coex", "ja": "スターフィールド図書館・盤浦漢江公園・COEXアクアリウム", "tw": "星院圖書館、盤浦漢江公園、COEX 水族館", "cn": "星院图书馆、盘浦汉江公园、COEX 水族馆", "es": "Starfield Library, parque Banpo Hangang y SEA LIFE Coex"}),
    ("Seoul", "Jongno & Gwanghwamun"): dict(
        v="both",
        gq={"en": "Jongno District", "ja": "鍾路区", "tw": "鍾路區", "cn": "钟路区", "es": "Jongno"},
        land={"en": "Gwanghwamun Square, Gwangjang Market, Jongmyo", "ja": "光化門広場・広蔵市場・宗廟", "tw": "光化門廣場、廣藏市場、宗廟", "cn": "光化门广场、广藏市场、宗庙", "es": "la plaza Gwanghwamun, el mercado de Gwangjang y Jongmyo"}),
    ("Seoul", "Myeongdong & Namdaemun"): dict(
        v="both",
        gq={"en": "Myeongdong", "ja": "明洞", "tw": "明洞", "cn": "明洞", "es": "Myeongdong"},
        land={"en": "Myeongdong Kyoja, Namdaemun Market, Olive Young", "ja": "明洞餃子・南大門市場・オリーブヤング", "tw": "明洞餃子、南大門市場、Olive Young", "cn": "明洞饺子、南大门市场、Olive Young", "es": "Myeongdong Kyoja, el mercado de Namdaemun y Olive Young"}),
    ("Seoul", "Seongsu"): dict(
        v="both",
        gq={"en": "Seongsu-dong", "ja": "聖水洞", "tw": "聖水洞", "cn": "圣水洞", "es": "Seongsu-dong"},
        land={"en": "Seoul Forest, Daelim Changgo, Yeonmujang-gil", "ja": "ソウルの森・大林倉庫・練武場通り", "tw": "首爾林、大林倉庫、練兵場街", "cn": "首尔林、大林仓库、练兵场街", "es": "el parque Seoul Forest, Daelim Changgo y Yeonmujang-gil"}),
    ("Seoul", "Yeouido"): dict(
        v="both",
        gq={"en": "Yeouido", "ja": "汝矣島", "tw": "汝矣島", "cn": "汝矣岛", "es": "Yeouido"},
        land={"en": "The Hyundai Seoul, IFC Mall, Yeouido Saetgang Eco Park", "ja": "ザ・ヒュンダイ・ソウル・IFCモール・汝矣島セッカン生態公園", "tw": "The Hyundai Seoul、IFC Mall、汝矣島細江生態公園", "cn": "The Hyundai Seoul、IFC Mall、汝矣岛细江生态公园", "es": "The Hyundai Seoul, el IFC Mall y el parque Saetgang de Yeouido"}),
    ("Busan", "Haeundae & Suyeong"): dict(
        v="both",
        gq={"en": "Haeundae District", "ja": "海雲台区", "tw": "海雲臺區", "cn": "海云台区", "es": "Haeundae"},
        land={"en": "Haeundae Blueline Park, Gwangalli Beach", "ja": "海雲台ブルーラインパーク・広安里・海雲台伝統市場", "tw": "海雲臺 Blue Line Park、廣安里、海雲臺傳統市場", "cn": "海云台 Blue Line Park、广安里、海云台传统市场", "es": "Haeundae Blueline Park y la playa de Gwangalli"}),
    ("Busan", "Nampo & Jung"): dict(
        v="solo",
        gq={"en": "Nampo-dong", "ja": "南浦洞", "tw": "南浦洞", "cn": "南浦洞", "es": "Nampo-dong"},
        land={"en": "Jagalchi Fish Market, Gukje Market, BIFF Square", "ja": "チャガルチ市場・国際市場・BIFF広場", "tw": "札嘎其市場、國際市場、BIFF廣場", "cn": "札嘎其市场、国际市场、BIFF广场", "es": "el mercado de pescado de Jagalchi, Gukje Market y la plaza BIFF"}),
    ("Busan", "Seomyeon & Jeonpo"): dict(
        v="both",
        gq={"en": "Seomyeon", "ja": "西面", "tw": "西面", "cn": "西面", "es": "Seomyeon"},
        land={"en": "Seomyeon Milmyeon, Jeonpo Cafe Street", "ja": "西面ミルミョン・田浦カフェ通り・釜山テジクッパ通り", "tw": "西面冷麥面、田浦咖啡街、釜山豬肉湯飯巷", "cn": "西面冷麦面、田浦咖啡街、釜山猪肉汤饭巷", "es": "Seomyeon Milmyeon y la calle de cafés de Jeonpo"}),
    ("Busan", "Yeongdo"): dict(
        v="both",
        gq={"en": "Yeongdo Island", "ja": "影島", "tw": "影島", "cn": "影岛", "es": "Yeongdo"},
        land={"en": "Taejongdae Park, Huinnyeoul Culture Village, Songdo Beach", "ja": "太宗台公園・ヒンニョル文化村・松島海水浴場", "tw": "太宗臺公園、白淺灘文化村、松島海水浴場", "cn": "太宗台公园、白浅滩文化村、松岛海水浴场", "es": "Taejongdae, Huinnyeoul y la playa de Songdo"}),
    ("Jeju", "East Jeju"): dict(
        v="both",
        gq={"en": "East Jeju", "ja": "済州東部", "tw": "濟州東部", "cn": "济州东部", "es": "East Jeju"},
        land={"en": "Manjanggul Lava Tube, Hamdeok Beach, Bijarim Forest", "ja": "万丈窟・咸徳海水浴場・榧子林", "tw": "萬丈窟、鹹德海水浴場、榧子林", "cn": "万丈窟、咸德海水浴场、榧子林", "es": "la cueva Manjanggul, la playa de Hamdeok y el bosque de Bijarim"}),
    ("Jeju", "Jeju City"): dict(
        v="both",
        gq={"en": "Jeju City", "ja": "済州市内", "tw": "濟州市", "cn": "济州市", "es": "Jeju City"},
        land={"en": "Dongmun Market, Hyeopjae Beach, Saryeoni Forest Path", "ja": "東門在来市場・挟才海水浴場・沙羅尼森の道", "tw": "東門傳統市場、挾才海水浴場、思連尼林道", "cn": "东门传统市场、挟才海水浴场、思连尼林道", "es": "el mercado Dongmun, la playa de Hyeopjae y el sendero Saryeoni"}),
    ("Jeju", "Seogwipo & Jungmun"): dict(
        v="both",
        gq={"en": "Seogwipo", "ja": "西帰浦", "tw": "西歸浦", "cn": "西归浦", "es": "Seogwipo"},
        land={"en": "Seongsan Ilchulbong, Cheonjiyeon Waterfall, Seogwipo Olle Market", "ja": "城山日出峰・天地淵の滝・西帰浦毎日オレ市場", "tw": "城山日出峰、天地淵瀑布、西歸浦每日偶來市場", "cn": "城山日出峰、天地渊瀑布、西归浦每日偶来市场", "es": "Seongsan Ilchulbong, la cascada de Cheonjiyeon y el mercado Olle"}),
}
for _key, _d in DISTRICT_MORE.items():
    DISTRICT[_key] = {lang: dict(gq=_d["gq"][lang], land=_d["land"][lang],
                               **DISTRICT_T[lang][_d["v"]]) for lang in LANGS}

STR = {
    "en": {"map": "Map", "checked": "Checked", "cta": "See what's near you now — free",
           "cta2": "Open the free nearby map", "pack": "All 109 places, hours and prices included — free",
           "more": "More areas in {c}", "notice": "Notice", "label": "verified places",
           "trial": "Download the 109-pin map file (.kml) — free"},
    "ja": {"map": "地図", "checked": "確認日", "cta": "今いる場所の近くを無料でチェック",
           "cta2": "無料の近くマップを開く", "pack": "109か所の営業時間・料金もすべて無料",
           "more": "{c}の他のエリア", "notice": "お知らせ", "label": "確認済みスポット",
           "trial": "109ピンの地図ファイル（.kml）を無料ダウンロード"},
    "tw": {"map": "地圖", "checked": "查證日", "cta": "免費查看你附近的地點",
           "cta2": "開啟免費附近地圖", "pack": "109 處的營業時間、價格全部免費",
           "more": "{c}其他區域", "notice": "公告", "label": "已查證景點",
           "trial": "免費下載 109 釘點地圖檔（.kml）"},
    "cn": {"map": "Naver地图", "checked": "核实日", "cta": "免费查看你附近的地点",
           "cta2": "打开免费附近地图", "pack": "109 处的营业时间、价格全部免费",
           "more": "{c}其他区域", "notice": "通知", "label": "已核实地点",
           "trial": "免费下载 109 钉点地图文件（.kml）"},
    "es": {"map": "Mapa", "checked": "Comprobado", "cta": "Mira qué hay cerca de ti, gratis",
           "cta2": "Abrir el mapa cercano gratis", "pack": "Los 109 lugares, con horarios y precios, gratis",
           "more": "Más zonas de {c}", "notice": "Aviso", "label": "lugares verificados",
           "trial": "Descargar el archivo de mapa con los 109 pines (.kml), gratis"},
}
TRIAL = {"en": KML_URL, "ja": KML_URL,
         "tw": HOME["tw"] + "#ktb-pass-trial", "cn": HOME["cn"] + "#ktb-pass-trial",
         "es": HOME["es"] + "#ktb-pass-trial"}
# ---------------------------------------------------------------------------
# Depth on the list pages (2026-12-11, GSC 'crawled - not indexed' 182)
#
# The 175 list pages were a name/address/map row per place and nothing else, so
# Google crawled them and kept them out of the index. Every line added below is
# computed from the same rows the list itself renders — the category mix, the
# widest pair, how many pins share one 800 m cluster, a nearest-neighbour order,
# and the rain/night flags — so no two areas read the same and no page can drift
# from its data. Nothing editorial is written here, and hours, prices and tips
# stay behind the paid pass.
# ---------------------------------------------------------------------------
CLUSTER_KM = 0.8

MIX_LABEL = {
    "en": {"food": "local food spots", "cafe": "cafés", "beauty": "K-beauty stops",
           "transit": "transit points", "culture": "palaces and views",
           "kpop": "K-pop spots", "market": "markets", "indoor": "indoor spots"},
    "ja": CAT_SHORT["ja"], "tw": CAT_SHORT["tw"], "cn": CAT_SHORT["cn"],
    "es": {"food": "lugares de comida local", "cafe": "cafeterías",
           "beauty": "paradas de K-beauty", "transit": "puntos de transporte",
           "culture": "palacios y vistas", "kpop": "lugares de K-pop",
           "market": "mercados", "indoor": "planes bajo techo"},
}

AREACOPY = {
    "en": dict(
        idx="Area guides",
        brief_h="What this list covers",
        head_k="{n} places in {k} categories: {mix}.",
        head_one="{n} places, all in one category: {mix}.",
        tail="{tight} of them sit within 800 m of a single pin; the two farthest are {span} apart.",
        tail_all="All of them sit within 800 m of one pin, so the list is a single walk.",
        walk_h="One order that works",
        walk="Start at {a}, then {b} ({d1} straight-line), then {c} ({d2} from {b}).",
        faq_h="Quick answers",
        q1="When was this list last checked?",
        a1="Each place was checked against its operator's public listing on {d}.",
        q2="How far apart are the places?",
        a2_loop="The widest pair is {span} apart, so the list holds together as one walk.",
        a2_cluster="{tight} of the {n} sit within 800 m of one pin; the widest pair is {span}, so one short ride covers the rest.",
        a2_spread="The list spreads over about {span}, in clusters of up to {tight} pins within 800 m — plan two or three stops, not one loop.",
        q3="What happens if it rains?",
        a3_ok="{r} of the {n} are indoors or keep working in rain; the {c} rain list has {rn} verified places.",
        a3_few="Only {r} of the {n} are indoor; the {c} rain list has {rn} verified places.",
        a3_solo="{r} of the {n} are indoors or keep working in rain.",
        q4="Can I go in the evening?",
        a4="{nt} of the {n} are flagged for the evening; the {c} night list has {nn} places that run late.",
        a4_solo="{nt} of the {n} are flagged for the evening.",
        rainq="Rainy days", nightq="Evenings", soloq="Solo dining", earlyq="Open early", also="Also in {c}",
    ),
    "ja": dict(
        idx="エリア一覧",
        brief_h="このリストの中身",
        head_k="{n}か所・{k}種類：{mix}。",
        head_one="{n}か所、すべて同じ種類：{mix}。",
        tail="うち{tight}か所は同じピンから800m以内にあり、最も離れた2か所は{span}です。",
        tail_all="すべてが同じピンから800m以内にまとまっているので、1回の散歩で回れます。",
        walk_h="回る順番の例",
        walk="{a}から{b}へ（直線{d1}）、そこから{c}へ（{b}から{d2}）。",
        faq_h="よくある質問",
        q1="このリストはいつ確認されましたか？",
        a1="各地点は{d}に運営者の公開情報と照合しています。",
        q2="地点どうしはどれくらい離れていますか？",
        a2_loop="最も離れた2か所でも{span}なので、1回の散歩でまとまります。",
        a2_cluster="{n}か所のうち{tight}か所は同じピンから800m以内。最も離れた2か所は{span}なので、残りは短い移動1回で足ります。",
        a2_spread="全体は約{span}に広がり、800m以内のかたまりが最大{tight}か所。1本の散歩ではなく2〜3か所の立ち寄りとして組んでください。",
        q3="雨の日はどうですか？",
        a3_ok="{n}か所のうち{r}か所は屋内か雨でも使えます。{c}の雨の日リストには{rn}か所あります。",
        a3_few="屋内は{n}か所中{r}か所。{c}の雨の日リストには{rn}か所あります。",
        a3_solo="{n}か所のうち{r}か所は屋内か雨でも使えます。",
        q4="夜でも行けますか？",
        a4="{n}か所のうち{nt}か所は夜向け。{c}の夜リストには{nn}か所あります。",
        a4_solo="{n}か所のうち{nt}か所は夜向けです。",
        rainq="雨の日", nightq="夜", soloq="一人ごはん", earlyq="朝早く", also="{c}のほか",
    ),
    "tw": dict(
        idx="區域清單",
        brief_h="這份清單包含什麼",
        head_k="{n}處、{k}種類：{mix}。",
        head_one="{n}處，全部同一類型：{mix}。",
        tail="其中{tight}處距同一個座標不到800公尺；最遠的兩處相距{span}。",
        tail_all="全部都在同一座標800公尺內，走一趟就能看完。",
        walk_h="一種走法",
        walk="從{a}出發，接著{b}（直線{d1}），再往前{c}（距{b}{d2}）。",
        faq_h="常見問題",
        q1="這份清單什麼時候查證的？",
        a1="每一處都在{d}對照業者公開資訊查證。",
        q2="各點之間有多遠？",
        a2_loop="最遠的兩處相距{span}，一趟走完即可。",
        a2_cluster="{n}處中有{tight}處距同一座標不到800公尺；最遠兩處相距{span}，其餘搭一趟短程車即可。",
        a2_spread="整份清單分布約{span}，800公尺內最多{tight}處一群——請安排2到3個停留點，而不是一條環線。",
        q3="下雨天怎麼辦？",
        a3_ok="{n}處中有{r}處在室內或雨天仍可用；{c}雨天清單另有{rn}處。",
        a3_few="室內只有{r}處（共{n}處）；{c}雨天清單另有{rn}處。",
        a3_solo="{n}處中有{r}處在室內或雨天仍可用。",
        q4="晚上可以去嗎？",
        a4="{n}處中有{nt}處適合晚上；{c}夜間清單另有{nn}處。",
        a4_solo="{n}處中有{nt}處適合晚上。",
        rainq="雨天", nightq="夜間", soloq="一個人吃飯", earlyq="一早開門", also="{c}其他",
    ),
    "cn": dict(
        idx="区域清单",
        brief_h="这份清单包含什么",
        head_k="{n}个、{k}种类别：{mix}。",
        head_one="{n}个，全部同一类别：{mix}。",
        tail="其中{tight}处距同一坐标不到800米；最远的两处相距{span}。",
        tail_all="全部都在同一坐标800米内，走一趟就能看完。",
        walk_h="一种走法",
        walk="从{a}出发，接着{b}（直线{d1}），再往前{c}（距{b}{d2}）。",
        faq_h="常见问题",
        q1="这份清单什么时候核实的？",
        a1="每一处都在{d}对照运营方公开信息核实。",
        q2="各点之间有多远？",
        a2_loop="最远的两处相距{span}，一趟走完即可。",
        a2_cluster="{n}个中有{tight}个距同一坐标不到800米；最远两处相距{span}，其余搭一趟短途车即可。",
        a2_spread="整份清单分布约{span}，800米内最多{tight}个一群——请安排2到3个停留点，而不是一条环线。",
        q3="下雨天怎么办？",
        a3_ok="{n}个中有{r}个在室内或雨天仍可用；{c}雨天清单另有{rn}个。",
        a3_few="室内只有{r}个（共{n}个）；{c}雨天清单另有{rn}个。",
        a3_solo="{n}个中有{r}个在室内或雨天仍可用。",
        q4="晚上可以去吗？",
        a4="{n}个中有{nt}个适合晚上；{c}夜间清单另有{nn}个。",
        a4_solo="{n}个中有{nt}个适合晚上。",
        rainq="雨天", nightq="夜间", soloq="一个人吃饭", earlyq="一早开门", also="{c}其他",
    ),
    "es": dict(
        idx="Guías por zona",
        brief_h="Qué cubre esta lista",
        head_k="{n} lugares de {k} categorías: {mix}.",
        head_one="{n} lugares, todos de la misma categoría: {mix}.",
        tail="{tight} están a menos de 800 m de un mismo punto y los dos más alejados quedan a {span}.",
        tail_all="Todos caben dentro de 800 m de un punto, así que la lista se recorre a pie de una vez.",
        walk_h="Un orden que funciona",
        walk="Empieza en {a}, sigue {b} (a {d1} en línea recta) y luego {c} ({d2} desde {b}).",
        faq_h="Respuestas rápidas",
        q1="¿Cuándo se revisó esta lista?",
        a1="Cada lugar se comprobó con su ficha oficial el {d}.",
        q2="¿A qué distancia están los lugares?",
        a2_loop="El par más separado queda a {span}, así que la lista se hace en una sola caminata.",
        a2_cluster="{tight} de {n} están a menos de 800 m de un punto; el par más separado queda a {span}, así que un trayecto corto cubre el resto.",
        a2_spread="La lista se extiende unos {span}, en grupos de hasta {tight} puntos a menos de 800 m: plantea dos o tres paradas, no un solo circuito.",
        q3="¿Y si llueve?",
        a3_ok="{r} de {n} son interiores o funcionan con lluvia; la lista de lluvia de {c} tiene {rn} lugares.",
        a3_few="Solo {r} de {n} son interiores; la lista de lluvia de {c} tiene {rn} lugares.",
        a3_solo="{r} de {n} son interiores o funcionan con lluvia.",
        q4="¿Se puede ir de noche?",
        a4="{nt} de {n} están marcados para la noche; la lista nocturna de {c} tiene {nn} lugares.",
        a4_solo="{nt} de {n} están marcados para la noche.",
        rainq="Días de lluvia", nightq="Noche", soloq="Comer solo", earlyq="Temprano", also="También en {c}",
    ),
}


NEAR_STAY_LINKS = {
    "/near/seoul/hongdae-mapo/",
    "/near/seoul/myeongdong-namdaemun/",
    "/near/seoul/euljiro/",
    "/near/seoul/seongsu/",
    "/near/busan/haeundae-suyeong/",
    "/near/jeju/jeju-city/",
}


def list_facts(spots):
    """The numbers a list page can state about itself, from its own rows."""
    n = len(spots)
    counts = defaultdict(int)
    for s in spots:
        counts[s["cat"]] += 1
    span = 0.0
    for i, a in enumerate(spots):
        for b in spots[i + 1:]:
            span = max(span, haversine(a["lat"], a["lng"], b["lat"], b["lng"]))
    core, core_n = None, -1
    for a in spots:
        cnt = sum(1 for b in spots if b["no"] != a["no"]
                  and haversine(a["lat"], a["lng"], b["lat"], b["lng"]) <= CLUSTER_KM)
        if cnt > core_n:
            core, core_n = a, cnt
    chain = []
    if core is not None:
        chain = [core]
        left = [s for s in spots if s["no"] != core["no"]]
        while left and len(chain) < 3:
            last = chain[-1]
            nxt = min(left, key=lambda s: haversine(last["lat"], last["lng"], s["lat"], s["lng"]))
            chain.append(nxt)
            left.remove(nxt)
    return dict(n=n, k=len(counts),
                order=sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])),
                span=span, tight=max(core_n + 1, 1), chain=chain,
                rain=sum(1 for s in spots if s.get("rain") or s["cat"] == "indoor"),
                night=sum(1 for s in spots if s.get("night") or s["cat"] == "market"))


def mix_line(lang, order):
    """'4 cafés, 3 local food spots and 2 markets' from the list's own counts."""
    parts = []
    for cat, k in order[:4]:
        lbl = MIX_LABEL[lang].get(cat) or CAT_SHORT[lang].get(cat, cat)
        parts.append(("%d %s" % (k, lbl)) if lang in ("en", "es") else ("%s%d" % (lbl, k)))
    if not parts:
        return ""
    if len(parts) == 1:
        return parts[0]
    last = parts.pop()
    if lang == "en":
        return ", ".join(parts) + " and " + last
    if lang == "es":
        return ", ".join(parts) + " y " + last
    return "、".join(parts) + "、" + last


GRPNAME = {"cn": "groupsCn", "tw": "groupsZh", "ja": "groupsJa"}
E = html.escape

# 2107: /near/ 페이지별 고유 본문(동선 요약 5문장). 데이터는 hub/data/near-bodies.json.
_NEAR_BODIES = None
def near_body_html(path, lang):
    global _NEAR_BODIES
    if _NEAR_BODIES is None:
        _p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hub", "data", "near-bodies.json")
        try:
            _d = json.load(open(_p, encoding="utf-8"))
            _NEAR_BODIES = {e["path"]: e["lang"] for e in _d.get("pages", [])}
        except Exception:
            _NEAR_BODIES = {}
    b = (_NEAR_BODIES.get(path) or {}).get(lang)
    if not b:
        return ""
    parts = [b.get(k, "") for k in ("start", "exit", "order", "caution", "alt")]
    return ('<section class="near-body">%s</section>'
            % "".join("<p>%s</p>" % E(x) for x in parts if x))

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
            '.sib{font-size:.9rem;margin:16px 0}.sib p{margin:4px 0}.pack{margin:20px 0 40px}'
            '.br{margin:16px 0}.br h2{font-size:1rem;margin:0 0 4px}.br p{margin:0}'
            '.qa{margin:18px 0}.qa h2{font-size:1rem;margin:0 0 4px}'
            '.qa dl{margin:0}.qa dt{font-weight:600;font-size:.95rem;margin:10px 0 2px}'
            '.qa dd{margin:0;font-size:.95rem;color:#3a322d}'
            '.near-body{margin:14px 0}.near-body p{margin:0 0 8px}'
            '.trial{display:block;border:1px dashed #c9b9a3;background:#fffdf8;color:#3f6b55;'
            'padding:10px 12px;border-radius:10px;text-align:center;text-decoration:none;'
            'margin:0 0 4px;font-size:.92rem;font-weight:600}'
            '.trial b{color:#a9512c}'
            '.idx{margin:16px 0}.idx h2{font-size:1.1rem;margin:22px 0 6px}'
            '.idx ul{margin:0;padding:0}.idx li{padding:9px 0}.idx .n{font-size:.9rem}')

# ---------------------------------------------------------------------------
# Closing-day pages — "Gyeongbokgung closed Tuesday, what to do instead"
#
# Input   hub/data/spot-closures.json, the same file the /hub/nearby/ date
#         filter reads: a closing day exists only where the operator writes one
#         down. Nothing here is guessed, and a place with no entry is never
#         called open or closed.
# Output  /near/{c}/{place}-closed-{weekday}/ in five languages and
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
        desc="{place} shuts every {day}. {n} places nearby stay open that day, checked on {d}: name, address, map. Hours and prices: free.",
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
        desc="{place}は毎週{day}が休館日です。その日も開いている近くの{n}か所を{d}に運営者の公開情報と照合しました。名称・住所・地図リンクのみで、営業時間・料金も無料で読めます。",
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
        desc="{place}{day}休館。以下{n}處當天照常開放，已於{d}對照業者公開資訊查證；只列名稱、地址與地圖連結，營業時間與價格全部免費。",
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
        desc="{place}{day}闭馆。以下{n}处当天照常开放，已于{d}对照运营方公开信息核实；只列名称、地址和地图链接，营业时间与价格全部免费。",
        lead="{place}{day}闭馆。以下{n}处（{km}以内）当天照常开放，已于{d}核实；点击“Naver地图”即可打开。",
        rule="宫殿规则：如{day}遇休息日则照常开放，并以之后第一个非休息日为闭馆日。",
        hol="{date}（{hname}）是{day}的休息日，{place}当天开放，改以{next}为闭馆日。",
        kind="想要同类地点，{name}（{km}）{day}也开放。",
        alts="{place}附近{days}开放的地点",
        about="关于这个地点",
        area="{area}已核实地点一览",
        others="其他闭馆日",
        faqh="常见问题",
        q1="{place}{days}开放吗？",
        a1="不开放。{place}{day}闭馆。",
        a1b="不开放。{place}{day}闭馆（遇休息日例外）。",
        q2="{day}附近有哪些开放的地点？",
        a2="{names}等，即上面{n}处；全部在{km}以内，已于{d}核实。",
    ),
    "es": dict(
        h1="El {place} cierra {days} — {n} lugares abiertos ese día",
        title="{place} cerrado {days}: {n} planes cerca",
        title_short="{place} cerrado {days} · {n} cerca",
        desc="El {place} cierra {days}. {n} lugares cerca abren ese día, comprobados el {d}: nombre, dirección y mapa. Horarios y precios: el pase.",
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
# Output  /near/{c}/{c}-open-{christmas|new-years-day|seollal}/ in five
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
        "cn": "休息日", "es": "Festivos"}

HCOPY = {
    "en": dict(
        h1="{c} on {hol} ({date}): {n} places open",
        title="{c} on {hol}: {n} places open",
        title_short="{c} · {hol}: {n} open",
        desc="{n} places in {c} whose operator publishes them open on {hol}, {date}, checked {d} — and the ones closed that day.",
        lead="Each place below is open that day on its operator's own word — the palace rule for the palaces, the operator's own notice for everything else. {closed_lead}",
        lead_np="Each place below is open that day on its operator's own notice — open all year, published holiday hours, or a closing-day list that leaves the date out. {closed_lead}",
        closed_lead="{k} places in the same checked list publish {date} as a closed day; they are at the end.",
        closed_lead_one="1 place in the same checked list publishes {date} as a closed day; it is at the end.",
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
        q_h2="Is {c} open on {hol} {year}?", a_h2="Yes \u2014 {n} of the {total} checked {c} places publish themselves open on {hol} day, {datewd}; {k} publish that day as closed. Checked {d} KST.", day_line="{date}: {k} of {total} checked places close by their published rules.", days_h="The four Seollal days",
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
        closed_lead_one="同じ確認済みリストのうち1か所が{date}を休みと公表しており、末尾に載せています。",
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
        q_h2="{c}は{year}年の{hol}に開いていますか？", a_h2="はい \u2014 確認済み{total}か所のうち{n}か所が{hol}当日（{datewd}）に開くと公表し、{k}か所が当日休みと公表しています。確認 {d} KST。", day_line="{date}：確認済み{total}か所のうち{k}か所が公表ルールで休み。", days_h="旧正月の4日間",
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
        closed_lead_one="同一份已查證清單中有1處公告{date}休息，列在最後。",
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
        q_h2="{c}在{year}年{hol}有開放嗎？", a_h2="有 \u2014 已查證{total}處中有{n}處公告{hol}當天（{datewd}）開放，{k}處公告當天休息。核對 {d} KST。", day_line="{date}：已查證{total}處中有{k}處依公告規則休息。", days_h="舊正月四天",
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
        closed_lead_one="同一份已核实清单中有1个公告{date}闭馆，列在最后。",
        closed_lead_none="同一份清单里没有地点把{date}列为闭馆日。",
        open_h="{date}开放的地点", closed_h="{date}闭馆的地点",
        why={"palace": "宫殿规则：休息日开门",
             "always": "运营方：全年无休",
             "holiday_hours": "运营方公告假日营业",
             "not_closing_day": "不在其闭馆日",
             "published": "运营方公告闭馆"},
        src="来源", faqh="常见问题",
        q_open="{c}在{hol}有哪些地方开放？",
        a_open="{names}等{n}个，全部于{d}对照运营方页面核实。",
        q_palace="{hol}宫殿开放吗？",
        a_palace="{palaces}。按宫殿规则，即使休息日落在每周闭馆日也照常开放。",
        q_closed="{c}在{date}哪里闭馆？",
        a_closed="{names}。",
        a_closed_none="这份已核实清单里，没有地点把{date}列为闭馆日。",
        others_hol="{c}的其他节日",
        others_city="其他城市的{hol}",
        sources_h="本页依据",
        period="旧正月连假为{a}至{b}，当天是{day}。",
        palace_seollal="上一次旧正月（2026年）宫殿当局开放四大宫和宗庙五天免费参观；这次的公告会在临近时发布。",
        shift="{place}的每周闭馆日{wd}遇上假日，当天开放，改以{next}为闭馆日。",
        q_h2="{c}在{year}年{hol}开放吗？", a_h2="开放 \u2014 已核实{total}个地点中有{n}个公告{hol}当天（{datewd}）开放，{k}个公告当天闭馆。核对 {d} KST。", day_line="{date}：已核实{total}个地点中有{k}个按公告规则闭馆。", days_h="旧正月四天",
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
        closed_lead_one="1 lugar de la misma lista publica el {date} como cierre; está al final.",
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
        q_h2="¿Está abierto {c} en {hol} {year}?", a_h2="Sí \u2014 {n} de los {total} lugares comprobados de {c} se publican abiertos el día de {hol}, {datewd}; {k} publican ese día como cierre. Comprobado {d} KST.", day_line="{date}: {k} de {total} lugares comprobados cierran según sus reglas publicadas.", days_h="Los cuatro días de Seollal",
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

# ---------------------------------------------------------------------------
# 2027-01-01: China's Spring Festival holiday runs 5–13 Feb 2027 (9 days, State
# Council notice 国办发明电〔2026〕10号) while Korea's Seollal break is 6–9 Feb
# 2027 (KASA 2027 calendar) — Chinese visitors stay on through 10–13 Feb, when
# Korea is back at weekday work and the Seoul palaces take 10 Feb as their
# substitute closing day. The six CN/TW Seollal pages carry a date bar in the
# first screen and a "back to weekdays" block at the bottom; the older
# Korean-adjacent name 旧正月 stays in the page body (notes · FAQ) only.
# ---------------------------------------------------------------------------
CNY = {
    "cn": dict(
        kicker="2027春节",
        title="韩国春节2027：2月5–13日{c}哪里开门？",
        title_short="韩国春节2027：{c}哪里开门？",
        h1="韩国春节2027：2月5日–13日{c}哪里开门？当天开放{n}处",
        desc="2027年中国春节2月5–13日放假9天，韩国连休只到2月9日。{c}在2月7日旧正月当天有{n}处照常开放（已核实{d}），并列出{k}处闭馆地点；附2月10日恢复平日后的宫殿休馆与退税提示。",
        desc_none="2027年中国春节2月5–13日放假9天，韩国连休只到2月9日。{c}在2月7日旧正月当天有{n}处照常开放（已核实{d}），没有地点公告当天闭馆；附2月10日恢复平日后的购物退税与出行提示。",
        bar_aria="2027年春节日期对比",
        bar_cn="<b>中国春节放假</b> 2/5–13（9天）",
        bar_kr="<b>韩国连休</b> 2/6–9（4天）",
        bar_back="<b>2/10–13 韩国恢复平日</b>",
        bar_shut="景福宫·宗庙 2/10休馆",
        card_png=("https://cn.koreatravelbible.com/assets/share-cards/cny-2027-seoul-cn.png", "cny-2027-seoul-cn.png"),
        card_label="保存一图版 · 发给同行朋友",
        week_h="春节连休结束：2/10–13 韩国恢复平日",
        week_p="中国春节假期一直到2月13日（周六），韩国春节连休（2月6日–9日）在2月9日就结束了。2月10日（周三）起，韩国回到平日节奏：百货商店、大型超市、银行、政府机关和大部分店铺按平日时间营业。各门店的休假安排不同，出发前请再看一眼门店公告。",
        week_dept="<b>百货商店・免税店・银行</b>：2/10（周三）起恢复正常营业；个别门店的休业日与营业时间不同，请以门店公告为准。",
        week_palace="<b>宫殿（首尔）</b>：景福宫、宗庙、德寿宫的每周闭馆日遇上春节连休，改在2/10（周三）休馆（替代休馆），2/11（周四）起照常开放。",
        week_free="<b>2027年春节宫殿免费开放</b>：官方尚未公布（2026年春节曾免费开放四大宫与宗庙5天）——请以官方公告为准。",
        week_temp="<b>临时公休日</b>：韩国政府尚未公布2027年春节是否指定临时公休日——请以官方公告为准。",
        week_links="<b>恢复平日后的实用链接</b>：%s",
        week_src="日期依据：%s · %s",
        src_cn='<a href="https://www.gov.cn/zhengce/content/202611/content_7085101.htm" rel="nofollow noopener">中国政府网《国务院办公厅关于2027年部分节假日安排的通知》（国办发明电〔2026〕10号）</a>',
        src_kr='<a href="https://www.kasa.go.kr/prog/plcyBrf/brief/kor/sub01_01_04/view.do?plcyBrfNo=431" rel="nofollow noopener">韩国宇宙航空厅（KASA）《2027年月历要项》</a>',
        faq_q="2027年春节连休结束后，韩国什么时候恢复平日？",
        faq_a="韩国春节连休为2月6日–9日，2月10日（周三）起百货商店、银行、政府机关等恢复正常平日营业。",
        faq_a_palace="首尔的景福宫、宗庙、德寿宫因每周闭馆日遇上连休，改在2月10日替代休馆，2月11日（周四）起照常开放。",
        links={
            "Seoul": [(BASE["cn"] + "/seoul-tax-refund-myeongdong-seongsu-2026/", "明洞・圣水・Olive Young 现场退税指南"),
                      (HUB["cn"] + "#spot-9", "Olive Young 明洞城旗舰店"),
                      (BASE["cn"] + "/tools/seoul-transit-map/", "首尔地铁线路图"),
                      (BASE["cn"] + "/tools/day-route/", "首尔一日游路线规划"),
                      (BASE["cn"] + "/open-today/", "今天的开放地点")],
            "Busan": [(BASE["cn"] + "/seoul-tax-refund-myeongdong-seongsu-2026/", "退税指南（明洞・圣水・Olive Young）"),
                      (BASE["cn"] + "/tools/ktx-open/", "KTX 车票开卖时间"),
                      (BASE["cn"] + "/tools/order-card/", "给店员看的韩语卡"),
                      (BASE["cn"] + "/open-today/", "今天的开放地点")],
            "Jeju": [(BASE["cn"] + "/seoul-tax-refund-myeongdong-seongsu-2026/", "退税指南（明洞・圣水・Olive Young）"),
                     (BASE["cn"] + "/tools/arrival-checklist/", "电子入境卡（K-ETA・e-Arrival Card）"),
                     (BASE["cn"] + "/tools/order-card/", "给店员看的韩语卡"),
                     (BASE["cn"] + "/open-today/", "今天的开放地点")],
        },
    ),
    "tw": dict(
        kicker="2027春節",
        title="韓國春節／農曆新年2027：{c}2月5–13日哪裡開放？",
        title_short="韓國春節／農曆新年2027：{c}哪裡開放？",
        h1="韓國春節／農曆新年2027：2月5–13日{c}哪裡開放？當天開放{n}處",
        desc="2027年中國春節2月5–13日放假9天，韓國連休只到2月9日。{c}在2月7日舊正月當天有{n}處照常開放（已核實{d}），並列出{k}處休館地點；附2月10日恢復平日後的宮殿休館與退稅提示。",
        desc_none="2027年中國春節2月5–13日放假9天，韓國連休只到2月9日。{c}在2月7日舊正月當天有{n}處照常開放（已核實{d}），沒有地點公告當天休館；附2月10日恢復平日後的購物退稅與出行提示。",
        bar_aria="2027年春節日期對比",
        bar_cn="<b>中國春節假期</b> 2/5–13（9天）",
        bar_kr="<b>韓國連休</b> 2/6–9（4天）",
        bar_back="<b>2/10–13 韓國恢復平日</b>",
        bar_shut="景福宮·宗廟 2/10休館",
        card_png=("https://koreatravelbible.com/assets/share-cards/cny-2027-seoul-tw.png", "cny-2027-seoul-tw.png"),
        card_label="儲存一圖版 · 傳給同行朋友",
        week_h="春節連休結束：2/10–13 韓國恢復平日",
        week_p="中國春節假期一直到2月13日（週六），韓國春節連休（2月6日–9日）在2月9日就結束了。2月10日（週三）起，韓國回到平日節奏：百貨公司、大型超市、銀行、政府機關和大部分店家按平日時間營業。各店家的休假安排不同，出發前請再看一眼店家公告。",
        week_dept="<b>百貨公司・免稅店・銀行</b>：2/10（週三）起恢復正常營業；個別店家的休館日與營業時間不同，請以店家公告為準。",
        week_palace="<b>宮殿（首爾）</b>：景福宮、宗廟、德壽宮的每週休館日遇上春節連休，改在2/10（週三）休館（替代休館），2/11（週四）起照常開放。",
        week_free="<b>2027年春節宮殿免費開放</b>：官方尚未公布（2026年春節曾免費開放四大宮與宗廟5天）——請以官方公告為準。",
        week_temp="<b>臨時公休日</b>：韓國政府尚未公布2027年春節是否指定臨時公休日——請以官方公告為準。",
        week_links="<b>恢復平日後的實用連結</b>：%s",
        week_src="日期依據：%s · %s",
        src_cn='<a href="https://www.gov.cn/zhengce/content/202611/content_7085101.htm" rel="nofollow noopener">中國政府網《國務院辦公廳關於2027年部分節假日安排的通知》（國辦發明電〔2026〕10號）</a>',
        src_kr='<a href="https://www.kasa.go.kr/prog/plcyBrf/brief/kor/sub01_01_04/view.do?plcyBrfNo=431" rel="nofollow noopener">韓國宇宙航空廳（KASA）《2027年月曆要項》</a>',
        faq_q="2027年春節連休結束後，韓國什麼時候恢復平日？",
        faq_a="韓國春節連休為2月6日–9日，2月10日（週三）起百貨公司、銀行、政府機關等恢復正常平日營業。",
        faq_a_palace="首爾的景福宮、宗廟、德壽宮因每週休館日遇上連休，改在2月10日替代休館，2月11日（週四）起照常開放。",
        links={
            "Seoul": [(BASE["tw"] + "/tax-refund-emart-oliveyoung-2026/", "Olive Young・E-mart 即時退稅"),
                      (HUB["tw"] + "#spot-9", "Olive Young 明洞城旗艦店"),
                      (BASE["tw"] + "/tools/seoul-transit-map/", "首爾地鐵路線圖"),
                      (BASE["tw"] + "/tools/day-route/", "首爾一日行程規劃"),
                      (BASE["tw"] + "/open-today/", "今天的開放地點")],
            "Busan": [(BASE["tw"] + "/tax-refund-emart-oliveyoung-2026/", "即時退稅（Olive Young・E-mart）"),
                      (BASE["tw"] + "/tools/ktx-open/", "KTX 車票開賣時間"),
                      (BASE["tw"] + "/tools/order-card/", "給店員看的韓文卡"),
                      (BASE["tw"] + "/open-today/", "今天的開放地點")],
            "Jeju": [(BASE["tw"] + "/tax-refund-emart-oliveyoung-2026/", "即時退稅（Olive Young・E-mart）"),
                     (BASE["tw"] + "/tools/arrival-checklist/", "電子入境卡（K-ETA・e-Arrival Card）"),
                     (BASE["tw"] + "/tools/order-card/", "給店員看的韓文卡"),
                     (BASE["tw"] + "/open-today/", "今天的開放地點")],
        },
    ),
}

CNY_CSS = (
    "<style>"
    ".ktb-cny-bar{display:flex;flex-wrap:wrap;align-items:center;gap:4px 0;margin:10px 0 0;"
    "padding:7px 12px;border:1px solid var(--ds-line);border-radius:14px;background:#fffdfc;"
    "font-size:12px;font-weight:700;line-height:1.5;color:var(--ds-ink)}"
    ".ktb-cny-bar .cny-i{display:inline-block;max-width:100%;overflow-wrap:anywhere}"
    ".ktb-cny-bar .cny-i+.cny-i::before{content:'·';margin:0 6px;color:var(--ds-ink-2);font-weight:800}"
    ".ktb-cny-bar b{font-weight:800}"
    ".ktb-cny-bar .cny-i--shut,.ktb-cny-bar .cny-i--shut b{color:var(--ds-amber-ink)}"
    ".ktb-cny-week{margin:22px 0 0;padding:14px 14px 10px;border:1px solid #ffd9c9;border-radius:16px;background:#fff8f4}"
    ".ktb-cny-week h2{margin:0 0 8px;font-size:16px;font-weight:800;line-height:1.32;letter-spacing:-.01em;color:var(--ds-ink)}"
    ".ktb-cny-week p{margin:0 0 8px;font-size:13px;line-height:1.62;color:#473a30}"
    ".ktb-cny-week ul{margin:0 0 8px;padding-left:18px}"
    ".ktb-cny-week li{margin:0 0 6px;font-size:13px;line-height:1.6;color:#473a30}"
    ".ktb-cny-week li b{color:var(--ds-ink)}"
    ".ktb-cny-week a{font-weight:700}"
    ".ktb-cny-week .cny-src{margin:8px 0 0;font-size:11.5px;line-height:1.5;color:var(--ds-ink-2)}"
    ".ktb-cny-cardp{margin:8px 0 0}"
    ".ktb-cny-card{display:inline-flex;align-items:center;gap:6px;max-width:100%;padding:8px 13px;"
    "border:1px solid #ffd9c9;border-radius:16px;background:#fff8f4;font-size:12.5px;font-weight:800;"
    "line-height:1.35;color:#b3401a;text-decoration:none}"
    ".ktb-cny-card:hover{background:#fff1e8}"
    "@media(prefers-color-scheme:dark){"
    ".ktb-cny-card{background:#221c18;border-color:#3c2f27;color:#f0b69e}"
    ".ktb-cny-card:hover{background:#2e2520}"
    ".ktb-cny-bar{background:#221c18;border-color:#3c2f27;color:#f1e6de}"
    ".ktb-cny-bar .cny-i--shut,.ktb-cny-bar .cny-i--shut b{color:#f0b69e}"
    ".ktb-cny-week{background:#221c18;border-color:#3c2f27}"
    ".ktb-cny-week h2{color:#f3ece3}"
    ".ktb-cny-week p,.ktb-cny-week li{color:#d8cdc0}"
    ".ktb-cny-week li b{color:#f6ece5}"
    "}</style>"
)


def cny_bar(lang, city):
    """First-screen date bar for the CN/TW Seollal pages (2027 Spring Festival)."""
    y = CNY[lang]
    items = ['<span class="cny-i">%s</span>' % y["bar_cn"],
             '<span class="cny-i">%s</span>' % y["bar_kr"],
             '<span class="cny-i">%s</span>' % y["bar_back"]]
    if city == "Seoul":
        items.append('<span class="cny-i cny-i--shut">%s</span>' % y["bar_shut"])
    bar = ('<div class="ktb-cny-bar" role="note" aria-label="%s">%s</div>'
           % (E(y["bar_aria"]), "".join(items)))
    if city == "Seoul" and y.get("card_png"):
        # 2027-01-01: the 1-card PNG for group chats (static image, script-free).
        href, fname = y["card_png"]
        bar += ('<p class="ktb-cny-cardp"><a class="ktb-cny-card" href="%s" download="%s">'
                '<span aria-hidden="true">\U0001F5BC\uFE0F</span> %s</a></p>'
                % (E(href), E(fname), E(y["card_label"])))
    return bar


def cny_week_block(lang, city):
    """Bottom block: Korea's weekdays resume 10–13 Feb after its Seollal break."""
    y = CNY[lang]
    lis = [y["week_dept"]]
    if city == "Seoul":
        lis.append(y["week_palace"])
        lis.append(y["week_free"])
    lis.append(y["week_temp"])
    links = " · ".join('<a href="%s">%s</a>' % (E(u), E(t)) for u, t in y["links"][city])
    lis.append(y["week_links"] % links)
    return ('<section class="ktb-cny-week" aria-labelledby="cny-week-h">'
            '<h2 id="cny-week-h">%s</h2><p>%s</p><ul>%s</ul>'
            '<p class="cny-src">%s</p></section>'
            % (E(y["week_h"]), E(y["week_p"]),
               "".join("<li>%s</li>" % x for x in lis),
               y["week_src"] % (y["src_cn"], y["src_kr"])))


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
    # 841 §3 pilot: EN Seoul Seollal only — question H1/title, city-pattern
    # first answer. Every other language/city/holiday is untouched.
    seollal_en = (lang == "en" and key == "seollal" and city == "Seoul")
    # 2027-01-01: the six CN/TW Seollal pages speak of China's Spring Festival
    # (春节 / 春節) and its 5–13 Feb 9-day break; 旧正月 stays in the body.
    cny = (lang in ("cn", "tw") and key == "seollal" and city in CNY[lang]["links"])
    h1_text = "Is Seoul open on Seollal 2027?" if seollal_en else c["h1"].format(**fill)
    t_full = c["title"].format(**fill)
    t_short = c["title_short"].format(**fill)
    desc = c["desc"].format(**fill)
    if cny:
        h1_text = CNY[lang]["h1"].format(**fill)
        t_full = CNY[lang]["title"].format(**fill)
        t_short = CNY[lang]["title_short"].format(**fill)
        desc = (CNY[lang]["desc"] if k else CNY[lang]["desc_none"]).format(**fill)
    title = fit_title([t_full + "｜" + BRAND[lang], t_full,
                       t_short + "｜" + BRAND[lang], t_short])
    if seollal_en:
        title = fit_title(["Is Seoul open on Seollal 2027?｜" + BRAND[lang],
                           "Is Seoul open on Seollal 2027?"])
    palaces = [(_s.get(NAMEKEY[lang]) or _s["en"]) for _r, _s, _st, _e in p["opens"]
               if _st.get("why") == "palace"]
    lead = (c["lead"] if palaces else c["lead_np"]).format(
        closed_lead=(c["closed_lead_one"] if k == 1 else c["closed_lead"] if k else c["closed_lead_none"]).format(**fill))

    def src_of(e):
        return ((hopen.get("meta") or {}).get("sources") or {}).get(e.get("src"), {}).get("name") or e.get("src")

    data_sources = (hopen.get("meta") or {}).get("sources") or {}

    def item(s, st, e, is_closed=False):
        srckey = e.get("src")
        src = data_sources.get(srckey) or {}
        why = c["why"][st.get("why", "published")]
        src_url = src.get("url") or ""
        src_name = short_src(src.get("name") or srckey or "")
        link = ('<a href="%s" rel="nofollow noopener">%s</a>' % (E(src_url), E(src_name))
                if src_url else E(src_name))
        why_html = ('<p class="ds-card-why">%s &#183; %s</p>' % (E(why), link))
        card, solo = ds_card(lang, s, STR[lang], d, shut=is_closed, why_html=why_html)
        return card, solo

    opens_cards, closed_cards, n_solo = [], [], 0
    for _r, s, st, e in p["opens"]:
        card, solo = item(s, st, e)
        opens_cards.append(card)
        n_solo += solo
    for _r, s, st, e in p["closeds"]:
        card, _solo = item(s, st, e, True)
        closed_cards.append(card)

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
    notes_html = near_body_html(path, lang) + "".join('<p class="rule">%s</p>' % E(x) for x in notes)

    # FAQ: what opens, the palace rule where palaces are on the page, what closes
    names_open = ("、" if lang in ("ja", "tw", "cn") else ", ").join(
        (s.get(NAMEKEY[lang]) or s["en"]) for _r, s, _st, _e in p["opens"][:4])
    # Every closed place is named: the lead says how many close (k), so a cap
    # would make the FAQ answer shorter than the count (2026-12-30: #53 added,
    # 6 closed in Seoul on 1 January).
    names_closed = ("、" if lang in ("ja", "tw", "cn") else ", ").join(
        (s.get(NAMEKEY[lang]) or s["en"]) for _r, s, _st, _e in p["closeds"])
    faqs = [(c["q_open"].format(**fill), c["a_open"].format(names=names_open, **fill))]
    if palaces:
        faqs.append((c["q_palace"].format(**fill),
                     c["a_palace"].format(palaces=("、" if lang in ("ja", "tw", "cn") else ", ").join(palaces), **fill)))
    faqs.append((c["q_closed"].format(**fill),
                 c["a_closed"].format(names=names_closed, **fill) if k
                 else c["a_closed_none"].format(**fill)))
    if cny:
        _a = CNY[lang]["faq_a"] + (CNY[lang]["faq_a_palace"] if city == "Seoul" else "")
        faqs.append((CNY[lang]["faq_q"], _a))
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
          '<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-%s-1200x630.png">'
          % (E(title), E(desc), E(url), E(BRAND[lang]), lang))

    ld = ('<script type="application/ld+json">%s</script>' % json.dumps({
            "@context": "https://schema.org",
            "@graph": [
                {"@type": "WebPage", "name": h1_text, "url": url,
                 **({"headline": h1_text} if cny else {}),
                 "dateModified": d, "inLanguage": HREFLANG[lang]},
                {"@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": BRAND[lang], "item": HOME[lang]},
                    {"@type": "ListItem", "position": 2, "name": STR_EXTRA[lang]["near"], "item": HUB[lang]},
                    {"@type": "ListItem", "position": 3, "name": h1_text, "item": url}]},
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

    notes_html = near_body_html(path, lang) + "".join('<p class="ds-note">%s</p>' % E(x) for x in notes)
    srcs_html = "".join('<li><a href="%s" rel="nofollow noopener">%s</a> \u2014 %s</li>'
                        % (E(x.get("url") or ""), E(x.get("name") or u),
                           E(x.get("checked") or d))
                        for u, x in used)
    prose_html = ('<div class="ds-prose">%s<h2>%s</h2><dl>%s</dl>%s'
                  '<h2>%s</h2><ul>%s</ul></div>'
                  % (notes_html, E(c["faqh"]),
                     "".join("<dt>%s</dt><dd>%s</dd>" % (E(q), E(a)) for q, a in faqs),
                     sib, E(c["sources_h"]), srcs_html))
    if cny:
        prose_html += cny_week_block(lang, city)
    feed_html = ('<section class="ktb-ds-feed" aria-labelledby="ds-feed-h">'
                 '<div class="ds-feed-h"><div><h2 id="ds-feed-h">%s</h2>'
                 '<p>%s</p></div></div>'
                 '<div class="ds-grid" data-ds-grid>%s</div></section>'
                 % (E(c["open_h"].format(**fill)), E(DS_T[lang]["feed_p"].format(d=d)),
                    "".join(opens_cards)))
    if closed_cards:
        feed_html += ('<section class="ktb-ds-feed" aria-labelledby="ds-shut-h">'
                      '<div class="ds-feed-h"><div><h2 id="ds-shut-h">%s</h2></div></div>'
                      '<div class="ds-grid">%s</div></section>'
                      % (E(c["closed_h"].format(**fill)), "".join(closed_cards)))
    total = sum(1 for _s in data["spots"] if _s["city"] == city)
    fill.update(total=total, year=win["day"].year)
    qa_html = ""
    if key == "seollal":
        day_lines = []
        kinds_by_date = {}
        for _h in (clos.get("holidays") or []):
            kinds_by_date[_h["date"]] = _h.get("kind")
        _dt = win["first"]
        while _dt <= win["last"]:
            _wd = (_dt.weekday() + 1) % 7
            _kind = kinds_by_date.get(_dt.isoformat())
            _k = 0
            for _s in data["spots"]:
                if _s["city"] != city:
                    continue
                _ce = (clos.get("spots") or {}).get(str(_s["no"])) or {}
                if _kind and _kind in (_ce.get("hol") or []):
                    _k += 1
                elif _wd in (_ce.get("w") or []) and not _ce.get("shift"):
                    _k += 1
            day_lines.append(c["day_line"].format(date=fmt_dateday(lang, _dt), k=_k, total=total))
            _dt += datetime.timedelta(days=1)
        if seollal_en:
            # 841 §3: city-pattern 5 lines first (2026 precedent / 2027 rule /
            # not yet announced labels are mandatory; copy pending Jije 842).
            _lines = [
                ("Banks & government offices",
                 "closed on Seollal day",
                 "2026 precedent: banks and government offices closed for the Seollal holiday, 16–18 Feb 2026"),
                ("Department stores",
                 "each store closes for two days around Seollal day, store by store",
                 "2026 precedent: most closed 16–17 or 17–18 Feb 2026"),
                ("Small restaurants & traditional markets",
                 "open or closed shop by shop on the day; many close on Seollal day",
                 "2026 precedent"),
                ("Palaces & Jongmyo",
                 "open through the Seollal holiday under the palace rule; Gyeongbokgung and Jongmyo take Wed 10 Feb 2027 as their closing day instead",
                 "2027 published rule"),
                ("Subway & bus",
                 "last-train extension for Seollal 2027: not yet announced",
                 "2026 precedent: Seoul extended last trains to 01:00 on Seollal day and the next day"),
            ]
            _five = "".join("<li><b>%s</b> — %s <em>(%s).</em></li>"
                            % (E(a), E(b), E(cc)) for a, b, cc in _lines)
            # 2027-01-02 (GEO-first P0-#5): the direct answer line the other 14
            # Seollal pages carry ("Yes — 9 of the 66 checked Seoul places …")
            # was missing on this one page; the five exception lines follow it.
            qa_html = ('<section class="ktb-hol-qa"><h2>%s</h2><p>%s</p><ul>%s</ul>'
                       '<p>What we checked: %d of %d Seoul places publish a Seollal-day '
                       'status — %d open, %d closed. Checked %s KST.</p>'
                       '<h3>%s</h3><ul>%s</ul></section>'
                       % (E(c["q_h2"].format(**fill)), E(c["a_h2"].format(**fill)), _five,
                          n + k, total, n, k, E(d), E(c["days_h"]),
                          "".join("<li>%s</li>" % E(x) for x in day_lines)))
        else:
            qa_html = ('<section class="ktb-hol-qa"><h2>%s</h2><p>%s</p>'
                       '<h3>%s</h3><ul>%s</ul></section>'
                       % (E(c["q_h2"].format(**fill)), E(c["a_h2"].format(**fill)),
                          E(c["days_h"]),
                          "".join("<li>%s</li>" % E(x) for x in day_lines)))
    hero = ('<header class="ds-hero">'
            '<span class="ds-hero-k">%s &#183; %s</span>'
            '<h1 class="ds-hero-h">%s</h1>%s'
            '<p class="ds-hero-sub">%s</p>%s'
            '<a class="ds-kml" href="%s" download="Korea_Local_Guide_Spots_109.kml">'
            '<i aria-hidden="true">\U0001F5FA\uFE0F</i><span>%s</span></a></header>'
            % (E(CITY[lang][city]), E(CNY[lang]["kicker"].format(**fill) if cny else hol),
               E(h1_text), ds_stats(lang, n, n_solo), E("" if seollal_en else lead),
               cny_bar(lang, city) if cny else "", E(KML_URL), E(DS_T[lang]["kml"]))) + qa_html
    return ds_shell(lang, path, title, desc, url, alts_line, og, ld, hero,
                    feed_html, prose_html, idx_lbl=STR_EXTRA[lang]["near"],
                    style=CNY_CSS if cny else "")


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
    """First candidate inside TITLE_MAX_CHARS and TITLE_MAX UTF-8 bytes; else the shortest."""
    for c in cands:
        if len(c) <= TITLE_MAX_CHARS and len(c.encode("utf-8")) <= TITLE_MAX:
            return c
    return min(cands, key=lambda s: (len(s), len(s.encode("utf-8"))))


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
    hours, prices and tips of every place open with the pass.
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

    items, n_solo = [], 0
    for km, s in alts:
        dist = '<span class="ds-tag">%s</span>' % E(dist_label(lang, km))
        card, solo = ds_card(lang, s, t, d, extra_tag=dist)
        items.append(card)
        n_solo += solo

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
          '<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-%s-1200x630.png">'
          % (E(title), E(desc), E(url), E(BRAND[lang]), lang))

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

    notes_html = near_body_html(path, lang) + "".join('<p class="ds-note">%s</p>' % E(x) for x in notes)
    about_html = ('<section class="ds-note-card"><h2>%s</h2><p>%s</p>'
                  '<p><a href="%s" rel="nofollow noopener">%s</a> &#183; %s %s</p></section>'
                  % (E(c["about"]), E(place.get(ADDRKEY[lang]) or place["addr"]),
                     E(place[MAPKEY[lang]]), E(t["map"]), E(t["checked"]),
                     E(place.get("verified") or d)))
    prose_html = ('<div class="ds-prose">%s%s<h2>%s</h2><dl>%s</dl>%s</div>'
                  % (notes_html, about_html, E(c["faqh"]),
                     "".join("<dt>%s</dt><dd>%s</dd>" % (E(q), E(a)) for q, a in faqs), sib))
    feed_html = ('<section class="ktb-ds-feed" aria-labelledby="ds-feed-h">'
                 '<div class="ds-feed-h"><div><h2 id="ds-feed-h">%s</h2>'
                 '<p>%s</p></div></div>'
                 '<div class="ds-grid" data-ds-grid>%s</div></section>'
                 % (E(c["alts"].format(**fill)), E(DS_T[lang]["feed_p"].format(d=d)),
                    "".join(items)))
    hero = ('<header class="ds-hero">'
            '<span class="ds-hero-k">%s &#183; %s</span>'
            '<h1 class="ds-hero-h">%s</h1>%s'
            '<p class="ds-hero-sub">%s</p>'
            '<a class="ds-kml" href="%s" download="Korea_Local_Guide_Spots_109.kml">'
            '<i aria-hidden="true">\U0001F5FA\uFE0F</i><span>%s</span></a></header>'
            % (E(DAY[lang][p["wd"]]), E(DS_T[lang]["checked"].format(d=d)), E(head),
               ds_stats(lang, n, n_solo), E(c["lead"].format(**fill)),
               E(KML_URL), E(DS_T[lang]["kml"])))
    return ds_shell(lang, path, title, desc, url, alts_line, og, ld, hero,
                    feed_html, prose_html, idx_lbl=x["near"])


# ---------------------------------------------------------------------------
# Stage 1 of the design system (2026-12-15, 회장님 #112016 · 지뮤 3_design_system.md)
#
# The /near/ page is a Checked Card feed: a number hero, then the places as
# 2-column photo cards with the checked badge, the hours line, the price, the
# solo/night/rain tags, the heart and the map button, and every long paragraph
# under the feed. The card reads with JavaScript off; assets/ktb-ds.js only
# upgrades the badge to the live open state and makes the heart save.
#
# The data is the same the page always used — spots.json for the place, the rich
# record (hub/data/rich/N.json) for hours/price, home-open.json for the opening
# rules the live badge is computed from — so a card cannot disagree with
# /hub/nearby/.
# ---------------------------------------------------------------------------
# Cache-bust token for the assets the /near/ pages load. The daily
# sync_hub_spots.py bump moves every ?v= key in the repo to <run date>a; the
# generator has to write the same token, or a rebuild after that bump rolls
# the pages back to an old key (P2-NEAR-REVERT, 2026-12-19). It is derived from
# the run date for the same reason the bump is.
ASSET_VER = datetime.date.today().strftime("%Y%m%d") + "a"
DS_VER = ASSET_VER
DS_CSS_VER = ASSET_VER
INSTALL_VER = ASSET_VER
_HERE = os.path.dirname(os.path.abspath(__file__))
RICH_DIR = os.path.join(_HERE, "..", "hub", "data", "rich")
HOPEN_PATH = os.path.join(_HERE, "..", "hub", "data", "home-open.json")

# what the new blocks say, per language
DS_T = {
    "en": dict(places="places in this list", open="open right now",
               solo="1-person order OK", checked="checked {d}",
               minLbl="Min. order",
               minNone="No minimum order confirmed · 1 person can order",
               feed_h="{n} places, checked one by one",
               feed_p="Tap a card for hours, price, the queue and both map links · checked {d}",
               kml="All 109 places on one map file (.kml) — free",
               soloTag="Solo OK", night="Night OK", rain="Rain proof",
               photo="Photo spot", map="Map", notice="Notice",
               saved="Saved", save="Save", shut="Shut on this day", img="Representative image"),
    "ja": dict(places="か所（このリスト）", open="今オープン中", solo="お一人様注文OK",
               checked="{d} 確認", minLbl="最低注文",
               minNone="最低注文の記載なし・1人で注文可", feed_h="{n}か所、すべて個別に確認済み",
               feed_p="カードを押すと営業時間・料金・待ち時間・地図2種が開きます・{d}確認",
               kml="109か所を1つの地図ファイル（.kml）に — 無料",
               soloTag="お一人様OK", night="夜も安心", rain="雨でもOK",
               photo="フォトスポット", map="地図", notice="お知らせ",
               saved="保存済み", save="保存", shut="この日は休み", img="参考イメージ"),
    "tw": dict(places="處（本清單）", open="現在營業中", solo="一人可點餐",
               checked="{d} 查證", minLbl="最低消費",
               minNone="未見最低消費標示・1人可點", feed_h="{n} 處，逐一查證",
               feed_p="點卡片看營業時間、價格、候位與兩種地圖連結・{d} 查證",
               kml="109 處一次匯入一張地圖檔（.kml）— 免費",
               soloTag="一人也可", night="晚上安心", rain="雨天可",
               photo="拍照點", map="地圖", notice="公告",
               saved="已存", save="儲存", shut="這天休息", img="示意圖"),
    "cn": dict(places="个（本清单）", open="现在营业中", solo="一人可点餐",
               checked="{d} 核实", minLbl="最低消费",
               minNone="未见最低消费标示・1人可点", feed_h="{n} 个地点，逐一核实",
               feed_p="点卡片看营业时间、价格、排队与两个地图链接・{d} 核实",
               kml="109 个地点一次导入一张地图文件（.kml）— 免费",
               soloTag="一人也能吃", night="晚上安心", rain="雨天可",
               photo="拍照点", map="地图", notice="通知",
               saved="已存", save="保存", shut="这天休息", img="示意图"),
    "es": dict(places="lugares en esta lista", open="abiertos ahora",
               solo="pedido para 1 persona", checked="comprobado {d}",
               minLbl="Pedido mín.",
               minNone="Sin pedido mínimo indicado · se puede pedir para 1",
               feed_h="{n} lugares, comprobados uno a uno",
               feed_p="Toca una ficha para ver horario, precio, cola y los dos mapas · comprobado {d}",
               kml="Los 109 lugares en un solo archivo de mapa (.kml) — gratis",
               soloTag="Para uno", night="De noche también", rain="A prueba de lluvia",
               photo="Para fotos", map="Mapa", notice="Aviso",
               saved="Guardado", save="Guardar", shut="Cerrado ese día", img="Imagen referencial"),
}

LANG_LABEL = {"en": "EN", "ja": "日本語", "tw": "繁體", "cn": "简体", "es": "Español"}

# 「Before you go」 aside under the feed (2026-12-18 15:20, fix 741 Track A).
# Three free next steps after the list: stays and bookings, airport transport,
# and the full 109-place map. It lives in the generator so the 04:10 rebuild
# keeps it (it was hand-patched into the HTML once and lost on the next build).
# The cn links are the live cn-host paths, verbatim from the 12-18 build.
NEXT_STEP = {
    "en": ('<aside class="ktb-next-step" aria-label="Before you go"><h3>Before you go</h3>'
           '<ul><li><a href="/hub/booking/">Compare stays & bookings</a></li>'
           '<li><a href="/tools/airport-transfer/">Airport transport</a></li>'
           '<li><a href="/hub/nearby/">See all 109 places on the map</a></li></ul></aside>'),
    "ja": ('<aside class="ktb-next-step" aria-label="出かける前にまとめて確認">'
           '<h3>出かける前にまとめて確認</h3>'
           '<ul><li><a href="/hub/booking/ja/">宿泊・予約を比較</a></li>'
           '<li><a href="/ja/tools/airport-transfer/">空港からの交通</a></li>'
           '<li><a href="/hub/nearby/ja/">109か所すべてを地図で見る</a></li></ul></aside>'),
    "tw": ('<aside class="ktb-next-step" aria-label="出發前一起確認"><h3>出發前一起確認</h3>'
           '<ul><li><a href="/hub/booking/tw/">比較住宿與預訂</a></li>'
           '<li><a href="/tw/tools/airport-transfer/">機場交通</a></li>'
           '<li><a href="/hub/nearby/tw/">在地圖上查看全部109個地點</a></li></ul></aside>'),
    "cn": ('<aside class="ktb-next-step" aria-label="出发前一起确认"><h3>出发前一起确认</h3>'
           '<ul><li><a href="https://cn.koreatravelbible.com/hub/booking/cn/">比较住宿与预订</a></li>'
           '<li><a href="https://cn.koreatravelbible.com/airport-transfer/">机场交通</a></li>'
           '<li><a href="/hub/nearby/cn/">在地图上查看全部109个地点</a></li></ul></aside>'),
    "es": ('<aside class="ktb-next-step" aria-label="Antes de salir"><h3>Antes de salir</h3>'
           '<ul><li><a href="/hub/booking/es/">Comparar alojamiento y reservas</a></li>'
           '<li><a href="/es/tools/airport-transfer/">Transporte al aeropuerto</a></li>'
           '<li><a href="/hub/nearby/es/">Ver los 109 lugares en el mapa</a></li></ul></aside>'),
}

# ---------------------------------------------------------------------------
# 2026-12-23: Agoda Global (CJ advertiser 7865252, evergreen 17364407) stay
# card on the sixteen area pages, one per page in each of the five languages.
# The click URL is the verified CJ click; the deep link lands on the Agoda city
# page for that edition's language (2 cities x 5 prefixes checked: 302 ->
# agoda.com 200, publisher=8140918&pid=101945522 kept). Copy only says what
# the link does — no discount, no price claim. The line under the card is the
# partner disclosure for these /near/ pages (they carry no other affiliate link).
# ---------------------------------------------------------------------------
AGODA_EVERGREEN = "https://www.dpbolvw.net/click-101945522-17364407"
AGODA_NEAR = {
    "/near/seoul/myeongdong-namdaemun/": ("myeongdong-namdaemun", "seoul"),
    "/near/seoul/hongdae-mapo/": ("hongdae-mapo", "seoul"),
    "/near/seoul/seongsu/": ("seongsu", "seoul"),
    "/near/busan/haeundae-suyeong/": ("haeundae-suyeong", "busan"),
    "/near/busan/seomyeon-jeonpo/": ("seomyeon-jeonpo", "busan"),
    # 2026-12-23 instruction 788: the remaining eleven area pages, same card.
    "/near/seoul/bukchon-samcheong/": ("bukchon-samcheong", "seoul"),
    "/near/seoul/euljiro/": ("euljiro", "seoul"),
    "/near/seoul/gangnam/": ("gangnam", "seoul"),
    "/near/seoul/itaewon-yongsan/": ("itaewon-yongsan", "seoul"),
    "/near/seoul/jongno-gwanghwamun/": ("jongno-gwanghwamun", "seoul"),
    "/near/seoul/yeouido/": ("yeouido", "seoul"),
    "/near/busan/nampo-jung/": ("nampo-jung", "busan"),
    "/near/busan/yeongdo/": ("yeongdo", "busan"),
    "/near/jeju/east-jeju/": ("east-jeju", "jeju"),
    "/near/jeju/jeju-city/": ("jeju-city", "jeju"),
    "/near/jeju/seogwipo-jungmun/": ("seogwipo-jungmun", "jeju"),
}
AGODA_PREFIX = {"en": "", "ja": "ja-jp/", "tw": "zh-tw/", "cn": "zh-cn/", "es": "es-es/"}
AGODA_T = {
    "en": dict(aff="Partner", chk="live rates on Agoda",
               title="Stay near {area} — check live rates on Agoda",
               sub="Hotels near {area} · search and see rates directly on Agoda",
               cta="Check live rates on Agoda",
               note="Partner disclosure: the Agoda link on this page is an affiliate link — if you book through it, Korea Travel Bible may earn a small commission at no extra cost to you."),
    "ja": dict(aff="提携", chk="Agodaで料金を確認",
               title="{area}の近くに泊まる — Agodaで最新の料金を確認",
               sub="{area}周辺のホテル · Agodaで直接検索・料金確認",
               cta="Agodaで料金を確認",
               note="提携の開示：このページのAgodaリンクはアフィリエイトリンクです。こちらから予約すると、追加料金なしでKorea Travel Bibleに少額の手数料が入ることがあります。"),
    "tw": dict(aff="合作", chk="Agoda 即時房價",
               title="住在{area}附近 — 在 Agoda 查看即時房價",
               sub="{area}附近的飯店 · 直接在 Agoda 搜尋並查看房價",
               cta="在 Agoda 查看即時房價",
               note="合作揭露：本頁的 Agoda 連結為聯盟行銷連結，透過此連結預訂，Korea Travel Bible 可能獲得少量佣金，不會增加您的費用。"),
    "cn": dict(aff="合作", chk="Agoda 实时房价",
               title="住在{area}附近 — 在 Agoda 查看实时房价",
               sub="{area}附近的酒店 · 直接在 Agoda 搜索并查看房价",
               cta="在 Agoda 查看实时房价",
               note="合作披露：本页的 Agoda 链接为联盟营销链接，通过此链接预订，Korea Travel Bible 可能获得少量佣金，不会增加您的费用。"),
    "es": dict(aff="Socio", chk="tarifas en Agoda",
               title="Alójate cerca de {area} — consulta tarifas actualizadas en Agoda",
               sub="Hoteles cerca de {area} · busca y consulta tarifas directamente en Agoda",
               cta="Ver tarifas en Agoda",
               note="Aviso de afiliación: el enlace de Agoda en esta página es un enlace de afiliado; si reservas a través de él, Korea Travel Bible puede recibir una pequeña comisión sin coste adicional para ti."),
}


def agoda_near_card(lang, path, area):
    """The Agoda stay card + partner disclosure for the sixteen area pages."""
    ent = AGODA_NEAR.get(path)
    if not ent:
        return ""
    from urllib.parse import quote
    key, city = ent
    target = "https://www.agoda.com/%scity/%s-kr.html" % (AGODA_PREFIX[lang], city)
    href = "%s?sid=ktb-near-%s&url=%s" % (AGODA_EVERGREEN, key, quote(target, safe=""))
    t = AGODA_T[lang]
    title = t["title"].format(area=area)
    return (
        '<section class="ds-bk-sec" aria-label="%s">'
        '<ul class="ds-bk-list">'
        '<li class="ds-bk-c">'
        '<div class="ds-bk-top"><span class="ds-bk-aff">%s</span>'
        '<span class="ds-bk-op">Agoda</span>'
        '<span class="ds-bk-chk">%s</span></div>'
        '<p class="ds-bk-t">%s</p>'
        '<p class="ds-bk-s">%s</p>'
        '<a class="ds-bk-go" href="%s" target="_blank" rel="sponsored noopener" '
        'data-partner="agoda" data-category="hotel" %s'
        'data-placement="near-%s-agoda">%s</a>'
        '</li></ul>'
        '<p class="ds-bk-note">%s</p>'
        '</section>'
    ) % (E(title), E(t["aff"]), E(t["chk"]), E(title), E(t["sub"].format(area=area)),
         E(href), ("" if lang == "cn" else 'data-lang="%s" ' % lang), E(key), E(t["cta"]), E(t["note"]))


HEART_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
             '<path d="M12 20.3c-.3 0-.58-.1-.8-.3C7.2 16.7 3.4 13.5 3.4 9.7c0-2.6 2-4.6 4.5-4.6 '
             '1.4 0 2.8.7 3.7 1.9 1.1-1.2 2.4-1.9 3.8-1.9 2.5 0 4.5 2 4.5 4.6 0 3.8-3.8 7-7.8 '
             '10.3-.22.2-.5.3-.8.3z"/></svg>')


def _load_ds_data():
    """rich/N.json per place + home-open.json rows, read once per run."""
    rich, hopen = {}, {}
    try:
        for fn in sorted(os.listdir(RICH_DIR)):
            if not fn.endswith(".json") or fn == "index.json":
                continue
            try:
                d = json.load(open(os.path.join(RICH_DIR, fn), encoding="utf-8"))
            except (OSError, ValueError):
                continue
            no = d.get("no") or int(fn[:-5])
            rich[int(no)] = d.get("rich") or {}
    except OSError:
        rich = {}
    try:
        h = json.load(open(HOPEN_PATH, encoding="utf-8"))
        for row in h.get("spots", []):
            hopen[int(row["no"])] = row
    except (OSError, ValueError):
        hopen = {}
    return rich, hopen


RICH, HOPEN_ROWS = _load_ds_data()


def _attr_json(o):
    """JSON for a single-quoted HTML attribute: no apostrophes, & < > escaped."""
    s = json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ---------------------------------------------------------------------------
# 2027-01-01: stay-hub modules for the five Seoul stay bases (지뮤 patch pack
# v2, data/stay-hubs-seoul5.json). The four bases that already have an area
# page (myeongdong-namdaemun, hongdae-mapo, jongno-gwanghwamun, gangnam) get
# the module inside that page; samseong-coex is rendered as its own area page
# (see main). The module is emitted here, not hand-patched, so the 04:40 daily
# rebuild keeps it (same reason as NEXT_STEP above).
# ---------------------------------------------------------------------------
_STAY_HUB = {}


def _stay_hub_state():
    if _STAY_HUB:
        return _STAY_HUB
    root = os.path.abspath(os.path.join(HERE, ".."))
    try:
        _here = os.path.dirname(os.path.abspath(__file__))
        if _here not in sys.path:
            sys.path.insert(0, _here)
        import build_stay_hub_solutions as _sh
        d = _sh.load_hubs(root)
        spots = {s["no"]: s for s in json.load(open(os.path.join(root, "hub", "data", "spots.json"), encoding="utf-8"))["spots"]}
        st = json.load(open(os.path.join(root, "hub", "data", "spot-status.json"), encoding="utf-8"))
        _STAY_HUB.update(sh=_sh, hubs={"/near/seoul/%s/" % h["slug"]: h for h in d["hubs"]},
                         spots=spots, status=st.get("spots", {}),
                         checked=st.get("meta", {}).get("updated", ""))
    except Exception as exc:      # a broken pack must not stop the /near/ build
        _STAY_HUB["error"] = repr(exc)
        print("stay-hub pack skipped:", exc, file=sys.stderr)
    return _STAY_HUB


def stay_hub_module(path, lang):
    st = _stay_hub_state()
    hub = (st.get("hubs") or {}).get(path)
    if not hub:
        return ""
    # The page already carries its own FAQPage JSON-LD in four languages, so the
    # module adds visible Q&A only there; cn pages stay script-free either way.
    return st["sh"].module(hub, lang, st["spots"], st["status"], st["checked"], with_ld=False)


def ds_shell(lang, path, title, desc, url, alts_line, og, ld, hero, feed, prose, idx_lbl=None, stay="", stay_hub="", style=""):
    """The document every /near/ page is made of (stage 1, 2026-12-15).

    head (title · description · canonical · hreflang · og · JSON-LD · the one
    stylesheet) + the brand bar + the hero + the card feed + the long copy
    under it + the two ways on. The caller supplies hero/feed/prose only, so
    an area page, a closing-day page and a holiday page cannot drift apart.
    """
    t = STR[lang]
    langbar = "".join('<a href="%s%s" hreflang="%s" lang="%s"%s>%s</a>'
                      % (BASE[l], path, HREFLANG[l], HREFLANG[l],
                         ' aria-current="page"' if l == lang else "", LANG_LABEL[l])
                      for l in LANGS)
    # the cn pages stay script-free (2026-12-08 rule): they show the checked badge
    # and the hours text, and the heart opens the place in the list
    script = ("" if lang == "cn" else
              '<script src="/assets/ktb-ds.js?v=%s" defer></script>' % DS_VER)
    logo = (CN_HOST if lang == "cn" else ORIGIN) + "/assets/seori-logo.png"
    # 2026-12-17 P3-CN-PWA-LANG: the cn. edition installs with its own Simplified
    # Chinese manifest (cn/manifest-cn.json), so the app name, id and shortcuts
    # arrive in Simplified Chinese instead of the English /manifest.json.
    man = "/cn/manifest-cn.json" if lang == "cn" else "/manifest.json"
    apptitle = "首尔攻略" if lang == "cn" else "Korea 109"
    body = """
<div class="ds-top"><div class="ds-top-in">
  <a class="ds-brand" href="%(home)s"><img src="%(logo)s" alt="" width="28" height="28" loading="lazy" decoding="async"><b>%(brand)s</b></a>
  <nav class="ds-lang" aria-label="Language">%(langbar)s</nav>
</div>
<p class="ds-crumb"><a href="%(home)s">%(brand)s</a> &#8250; <a href="%(idx)s">%(idx_lbl)s</a></p>
</div>
%(hero)s
%(feed)s%(stay)s%(stay_hub)s
%(prose)s
<a class="ds-cta" href="%(hub)s">%(cta)s</a>
<a class="ds-cta ds-cta--ghost" href="%(hub)s">%(cta2)s</a>
%(aside)s
<p class="ds-foot"><a href="%(pack)s">%(packline)s</a></p>
""" % dict(home=E(HOME[lang]), logo=E(logo), brand=E(BRAND[lang]), langbar=langbar,
           idx=E(BASE[lang] + "/near/"), idx_lbl=E(idx_lbl or STR_EXTRA[lang]["near"]),
           hero=hero, feed=feed, stay=("\n" + stay if stay else ""), stay_hub=("\n" + stay_hub if stay_hub else ""), prose=prose, hub=E(HUB[lang]), cta=E(t["cta"]),
           cta2=E(t["cta2"]), aside=NEXT_STEP[lang], pack=E(PACK[lang]),
           packline=E(t["pack"]))
    return ("""<!doctype html><html lang="%s"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#fff7f2">
<title>%s</title>
<meta name="description" content="%s">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="%s">%s
%s%s
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="stylesheet" href="/assets/ktb-ds.css?v=%s">%s
<link rel="manifest" href="%s"><link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png"><meta name="apple-mobile-web-app-title" content="%s"><meta name="mobile-web-app-capable" content="yes"><meta name="twitter:card" content="summary_large_image"><link rel="stylesheet" href="/assets/ktb-install.css?v=%s">%s<script defer src="/assets/ktb-analytics.js?v=%s"></script><script defer src="/assets/ktb-save-bundle.js?v=%s"></script></head><body class="ds-page ds-near"><div class="ds-wrap">%s</div><script src="/assets/ktb-install.js?v=%s" defer></script></body></html>"""
            % (HREFLANG[lang], E(title), E(desc), url, alts_line, og, ld, DS_CSS_VER, script, man, apptitle, INSTALL_VER, style, ASSET_VER, ASSET_VER, body, INSTALL_VER))


def ds_stats(lang, n, n_solo):
    """The three numbers under the hero. "Open now" is the only one that needs
    a script: the page ships it hidden and assets/ktb-ds.js fills it in, so a
    no-script reader never sees a number that could be wrong."""
    dt = DS_T[lang]
    return ('<div class="ds-stats">'
            '<div class="ds-stat"><b>%d</b><span>%s</span></div>'
            '<div class="ds-stat ds-stat--open" data-ds-openstat hidden><b data-ds-open-n>0</b>'
            '<span>%s</span></div>'
            '<div class="ds-stat ds-stat--solo"><b>%d</b><span>%s</span></div>'
            '</div>' % (n, E(dt["places"]), E(dt["open"]), n_solo, E(dt["solo"])))


def ds_card(lang, s, t, d, extra_tag="", shut=False, why_html="", show_min=False):
    """One Checked Card. Returns (html, 1 if one person can order else 0).

    extra_tag  an already-escaped <span class="ds-tag"> (a distance, a reason)
    shut       the place is shut on the day this page is about: dimmed, badged
    why_html   one more line under the tags (why this place is on the page)
    show_min   the solo-dining list: print the recorded minimum order on the card
    """
    no = int(s["no"])
    rich = RICH.get(no) or {}
    ho = HOPEN_ROWS.get(no) or {}

    def loc(field):
        v = rich.get(field)
        if isinstance(v, dict):
            return v.get(lang) or v.get("en") or ""
        return ""

    dt = DS_T[lang]
    name = s.get(NAMEKEY[lang]) or s["en"]
    addr = s.get(ADDRKEY[lang]) or s.get("addr") or ""
    hours = loc("hours")
    price = loc("priceRange")
    closed = loc("closed")
    solo = 1 if ho.get("solo") else 0
    url = HUB[lang] + "#spot-%d" % no
    mapurl = s[MAPKEY[lang]]

    tags = []
    if solo:
        tags.append('<span class="ds-tag ds-tag--solo">%s</span>' % E(dt["soloTag"]))
    if ho.get("night") or s.get("night"):
        tags.append('<span class="ds-tag ds-tag--night">%s</span>' % E(dt["night"]))
    if ho.get("rain") or s.get("rain"):
        tags.append('<span class="ds-tag ds-tag--rain">%s</span>' % E(dt["rain"]))
    if loc("photoTip"):
        tags.append('<span class="ds-tag">%s</span>' % E(dt["photo"]))
    if shut:
        tags.insert(0, '<span class="ds-tag ds-tag--shut">%s</span>' % E(dt["shut"]))
    if extra_tag:
        tags.append(extra_tag)

    pnote = ""
    if s.get("photoUrl"):
        # 2026-12-15: the long "not a photo of this shop" paragraph does not fit a
        # 173px card, so the card carries the short label and the place's own sheet
        # keeps the full sentence.
        if s.get("photoKind") in ("illustration", "representative"):
            pnote = dt["img"]
        media = ('<img src="%s" alt="%s" width="720" height="900" loading="lazy" decoding="async">'
                 % (E(s["photoUrl"]), E(name + (". " + pnote if pnote else ""))))
    else:  # a place with no photo keeps the same box (§1.5①)
        media = '<span class="ds-card-face">%s</span>' % E(name)

    rules = [dict(d=r.get("d"), m=r.get("m"), r=r["r"]) for r in (ho.get("rule") or []) if r.get("r")]
    attrs = ' data-no="%d" data-solo="%d"' % (no, solo)
    if hours:
        attrs += ' data-hours="%s"' % E(hours)
    if rules and ho.get("st") != "varies":
        attrs += " data-rules='%s'" % _attr_json(rules)
        if ho.get("st") == "always":
            attrs += ' data-always="1"'
        if ho.get("x"):
            attrs += ' data-x="%s"' % ",".join(str(int(w)) for w in ho["x"])
        if ho.get("xm"):
            attrs += " data-xm='%s'" % _attr_json(ho["xm"])

    # 2026-12-15 — a dated closure notice the operator published. spots.json keeps it
    # as `notice` (a dict); the loop below only read a `notices` list, so no card ever
    # carried one and an "always open" place kept its 営業中 badge on a day its own
    # hours line said entry was banned (Darangswi Oreum to 15 Dec, Jagalchi on the
    # 15th). The card now carries the range and assets/ktb-ds.js shuts it inside it.
    notice = s.get("notice") if isinstance(s.get("notice"), dict) else None
    if notice and notice.get("kind") == "closure" and notice.get("from"):
        attrs += ' data-notice-from="%s"' % E(notice["from"])
        attrs += ' data-notice-to="%s"' % E(notice.get("to") or notice["from"])

    note = ""
    for nt in (s.get("notices") or []):
        msg = nt.get(lang) or nt.get("en") or ""
        if msg:
            note = '<p class="ds-tags"><span class="ds-tag ds-tag--shut">%s: %s</span></p>' % (
                E(dt["notice"]), E(msg))
            break
    # the closure notice rides in the tag row, so the card says why the pin is shut
    # without a second empty tag paragraph above it.
    if notice and notice.get("kind") == "closure":
        # spots.json stores the Traditional Chinese copy under "zh" (NAMEKEY tw->zh)
        msg = notice.get(NAMEKEY.get(lang, lang)) or notice.get("en") or ""
        if msg:
            tags.append('<span class="ds-tag ds-tag--shut">%s: %s</span>' % (E(dt["notice"]), E(msg)))

    kr = ('<span class="ds-card-kr" lang="ko">%s</span>' % E(s["kr"])) if s.get("kr") else ""
    price_html = ('<p class="ds-card-price">%s</p>' % E(price)) if price else ""
    hours_html = (('<p class="ds-card-hours">%s</p>' % E(hours)) if hours else
                  (('<p class="ds-card-hours">%s</p>' % E(closed)) if closed else ""))
    pnote_html = ('<span class="ds-card-photo-note">%s</span>' % E(pnote)) if pnote else ""
    checked = dt["checked"].format(d=d)
    # 2026-12-17: the solo-dining page promises the minimum order is on each card.
    # ds_card never printed rich.soloDining.minOrder, so the 21 cards showed none.
    min_html = ""
    if show_min:
        sd = rich.get("soloDining") or {}
        mo = sd.get("minOrder")
        if isinstance(mo, dict):
            mo = mo.get(lang) or mo.get("en") or ""
        mo = (mo or "").strip()
        if mo:
            min_html = '<p class="ds-card-min"><b>%s</b> %s</p>' % (E(dt["minLbl"]), E(mo))
        else:
            min_html = '<p class="ds-card-min ds-card-min--none">%s</p>' % E(dt["minNone"])

    card = (
        '<article class="ds-card%(shut)s"%(attrs)s>'
        '<a class="ds-card-media" href="%(url)s" aria-label="%(openlbl)s">%(media)s%(pnote)s'
        '<span class="ds-st">\u2713 %(date)s</span></a>'
        '<a class="ds-heart" href="%(url)s" data-save-no="%(no)d" data-label="%(name)s" '
        'role="button" aria-pressed="false" aria-label="%(savelbl)s">%(heart)s</a>'
        '<div class="ds-card-body">'
        '<h2 class="ds-card-name"><a href="%(url)s">%(name)s</a>%(kr)s</h2>'
        '%(hours)s<p class="ds-card-meta">%(addr)s</p>%(price)s%(minorder)s'
        '<p class="ds-tags">%(tags)s</p>%(why)s%(note)s'
        '<p class="ds-card-check">\u2728 %(checked)s</p>'
        '<a class="ds-card-map" href="%(mapurl)s" target="_blank" rel="nofollow noopener">'
        '\U0001F4CD %(maplbl)s</a>'
        '</div></article>'
        % dict(attrs=attrs, shut=(' ds-card--shut' if shut else ''), url=E(url), media=media,
               pnote=pnote_html, checked=E(checked), date=E(d),
               openlbl=E(name + " — " + dt["map"]), no=no, name=E(name),
               savelbl=E(dt["save"] + ": " + name), heart=HEART_SVG, kr=kr,
               hours=hours_html, addr=E(addr), price=price_html, minorder=min_html,
               tags="".join(tags), why=why_html, note=note, mapurl=E(mapurl),
               maplbl=E(dt["map"])))
    return card, solo


def page(lang, path, spots, data, kinds, siblings, closed=None, hol=None, near=None):
    if path == "/near/jeju/seogwipo-jungmun/":  # 841 §1-3 Jungmun-first order
        _ord = {no: i for i, no in enumerate(SEOGWIPO_ORDER)}
        spots = sorted(spots, key=lambda s: _ord.get(int(s["no"]), 99))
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

    # 2026-12-17: the two district pages whose query never earned a click lead with
    # the ward name, the count and the free promise instead of the list boilerplate.
    ac = AREACOPY[lang]
    fx = list_facts(spots)
    d_seo = DISTRICT.get((p.get("c"), p.get("g"))) if k == "area" else None
    if d_seo:
        z = d_seo[lang]
        n_solo_seo = sum(1 for s in spots if (HOPEN_ROWS.get(int(s["no"])) or {}).get("solo"))
        fs = dict(fill, gq=z["gq"], land=z["land"], solo=n_solo_seo, rain=fx["rain"])
        head = z["h1"].format(**fs)
        cands = [t.format(**fs) for t in z["title"]]
        title = fit_title([cands[0] + "｜" + BRAND[lang]] + cands)
        desc = z["desc"].format(**fs)
        lead = z["lead"].format(**fs)

    # Depth, computed from this page's own rows (2026-12-11): what the list
    # covers, one nearest-neighbour order, and four answers. Same data the list
    # below renders, so the page cannot describe itself wrongly.
    span_lbl = dist_label(lang, fx["span"])
    mix = mix_line(lang, fx["order"])
    if fx["k"] == 1:                      # "3 places … 3 local food spots" reads twice
        mix = MIX_LABEL[lang].get(fx["order"][0][0]) or CAT_SHORT[lang].get(fx["order"][0][0], "")
    bhead = (ac["head_one"] if fx["k"] == 1 else ac["head_k"]).format(
        n=fx["n"], k=fx["k"], mix=mix)
    if fx["tight"] >= fx["n"] and fx["n"] >= 3:
        brief = bhead + ("" if lang in ("ja", "tw", "cn") else " ") + ac["tail_all"]
    else:
        brief = bhead + ("" if lang in ("ja", "tw", "cn") else " ") + ac["tail"].format(tight=fx["tight"], span=span_lbl)

    def nm(s):
        return s.get(NAMEKEY[lang]) or s["en"]

    walk = ""
    if len(fx["chain"]) >= 3:
        a, b, c = fx["chain"][:3]
        walk = ac["walk"].format(
            a=E(nm(a)), b=E(nm(b)), c=E(nm(c)),
            d1=dist_label(lang, haversine(a["lat"], a["lng"], b["lat"], b["lng"])),
            d2=dist_label(lang, haversine(b["lat"], b["lng"], c["lat"], c["lng"])))

    cityname = CITY[lang][p["c"]]
    if fx["tight"] >= fx["n"] or fx["span"] <= 1.2:
        ans2 = ac["a2_loop"].format(span=span_lbl)
    elif fx["tight"] >= 3:
        ans2 = ac["a2_cluster"].format(tight=fx["tight"], n=fx["n"], span=span_lbl)
    else:
        ans2 = ac["a2_spread"].format(span=span_lbl, tight=fx["tight"])
    rain_n = ((near or {}).get("rain") or (None, None))[1]
    if rain_n:
        ans3 = (ac["a3_ok"] if fx["rain"] >= 3 else ac["a3_few"]).format(
            r=fx["rain"], n=fx["n"], c=cityname, rn=rain_n)
    else:
        ans3 = ac["a3_solo"].format(r=fx["rain"], n=fx["n"])
    night_n = ((near or {}).get("night") or (None, None))[1]
    if night_n:
        ans4 = ac["a4"].format(nt=fx["night"], n=fx["n"], c=cityname, nn=night_n)
    else:
        ans4 = ac["a4_solo"].format(nt=fx["night"], n=fx["n"])
    qa = [(ac["q1"], ac["a1"].format(d=d)), (ac["q2"], ans2),
          (ac["q3"], ans3), (ac["q4"], ans4)]
    brief_html = near_body_html(path, lang) + '<section class="br"><h2>%s</h2><p>%s</p></section>' % (E(ac["brief_h"]), E(brief))
    walk_html = ('<section class="br"><h2>%s</h2><p>%s</p></section>'
                 % (E(ac["walk_h"]), walk)) if walk else ""
    qa_html = '<section class="qa"><h2>%s</h2><dl>%s</dl></section>' % (
        E(ac["faq_h"]),
        "".join("<dt>%s</dt><dd>%s</dd>" % (E(q), E(a)) for q, a in qa))

    alts = "".join('<link rel="alternate" hreflang="%s" href="%s%s">'
                   % (HREFLANG[l], BASE[l], path) for l in LANGS)
    alts += '<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE["en"], path)

    # Traditional/Simplified share the schema block; the cn pages are script-free
    # (a mainland browser must not parse or fetch a single script), so JSON-LD is
    # limited to the four hosts that can render it.
    ld = ""
    # 841: cn Jeju pages carry JSON-LD too (inline data block, no external
    # script, no Google host — cn. google-zero is about fetched resources).
    if lang != "cn" or path.startswith("/near/jeju/"):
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
        ld += ('<script type="application/ld+json">%s</script>'
               % json.dumps({
                   "@context": "https://schema.org", "@type": "FAQPage",
                   "mainEntity": [{"@type": "Question", "name": q,
                                   "acceptedAnswer": {"@type": "Answer", "text": a}}
                                  for q, a in qa]}, ensure_ascii=False))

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
        also = []
        if near:
            if near.get("rain"):
                also.append('<a href="%s">%s · %d</a>'
                            % (E(near["rain"][0]), E(ac["rainq"]), near["rain"][1]))
            if near.get("night"):
                also.append('<a href="%s">%s · %d</a>'
                            % (E(near["night"][0]), E(ac["nightq"]), near["night"][1]))
            if near.get("solo"):
                also.append('<a href="%s">%s · %d</a>'
                            % (E(near["solo"][0]), E(ac["soloq"]), near["solo"][1]))
            if near.get("early"):
                also.append('<a href="%s">%s · %d</a>'
                            % (E(near["early"][0]), E(ac["earlyq"]), near["early"][1]))
        if also:
            sib += '<p>%s</p><p>%s</p>' % (E(ac["also"].format(c=cityname)), " · ".join(also))
        sib += "</nav>"

    og = ('<meta property="og:type" content="article">'
          '<meta property="og:title" content="%s">'
          '<meta property="og:description" content="%s">'
          '<meta property="og:url" content="%s">'
          '<meta property="og:site_name" content="%s">'
          '<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-%s-1200x630.png">'
          % (E(title), E(desc), E(url), E(BRAND[lang]), lang))

    # ---------- the Checked Card feed (stage 1, 2026-12-15) --------------
    cards, n_solo = [], 0
    for s in spots:
        c, solo = ds_card(lang, s, t, d, show_min=(k == "solo"))
        cards.append(c)
        n_solo += solo
    feed_html = ('<section class="ktb-ds-feed" aria-labelledby="ds-feed-h">'
                 '<div class="ds-feed-h"><div><h2 id="ds-feed-h">%s</h2><p>%s</p></div></div>'
                 '<div class="ds-grid" data-ds-grid>%s</div></section>'
                 % (E(DS_T[lang]["feed_h"].format(n=n)), E(DS_T[lang]["feed_p"].format(d=d)),
                    "".join(cards)))
    prose_html = ('<div class="ds-prose">%s%s%s%s</div>'
                  % (brief_html, walk_html, qa_html, sib))
    # Live companion link pilot (2026-12-31, EN only): the listed place numbers
    # open as /route/?s=… so a reader can send the list as a link that reloads
    # today's closures and notices.
    if lang == "en" and spots:
        _live_nos = ",".join(str(s["no"]) for s in spots[:20])
        _live_line = ('<p class="ds-live"><b>Live companion link.</b> Send this list as one link that '
                      'shows what changed today: <a href="/route/?s=%s">open %d places as a live route &rarr;</a></p>'
                      % (_live_nos, min(len(spots), 20)))
        prose_html = prose_html.replace('<div class="ds-prose">', '<div class="ds-prose">' + _live_line, 1)
    # 2026-12-31 (지하 L6): the six pilot area pages point back to /stay/ so the
    # area list and the stay one-page link both ways (EN pilot only).
    if lang == "en" and path in NEAR_STAY_LINKS:
        _stay_line = ('<p class="ds-stay"><b>Hosting guests here?</b> Make a one-page guide for your stay: '
                      '<a href="/stay/">stay one-page &mdash; what is open near your stay today &rarr;</a></p>')
        prose_html = prose_html.replace('<div class="ds-prose">', '<div class="ds-prose">' + _stay_line, 1)
    kml_line = ('<a class="ds-kml" href="%s" download="Korea_Local_Guide_Spots_109.kml">'
                '<i aria-hidden="true">\U0001F5FA\uFE0F</i><span>%s</span></a>'
                % (E(KML_URL), E(DS_T[lang]["kml"])))
    hero = ('<header class="ds-hero">'
            '<span class="ds-hero-k">%s &#183; %s</span>'
            '<h1 class="ds-hero-h">%s</h1>%s'
            '<p class="ds-hero-sub">%s</p>%s</header>'
            % (E(CITY[lang][p["c"]]), E(DS_T[lang]["checked"].format(d=d)), E(head),
               ds_stats(lang, n, n_solo), E(lead), kml_line))
    stay_html = agoda_near_card(lang, path, short_label(fill["g"])) if k == "area" else ""
    if path in ("/near/jeju/seogwipo-jungmun/", "/near/jeju/jeju-city/"):
        hero = hero + jeju_alert_card(lang, d)  # 841 §1-2 data-driven, may be ""
    if path == "/near/jeju/seogwipo-jungmun/":  # 841 §1-3 Jungmun stay links first
        _links = " · ".join('<a href="%s">%s</a>' % (E(BASE[lang] + p), E(x)) for p, x in [
            ("/near/jeju/jeju-city/food/", CAT_SHORT[lang]["food"]),
            ("/near/jeju/night/", AREACOPY[lang]["nightq"]),
            ("/near/jeju/rainy-day/", AREACOPY[lang]["rainq"]),
            ("/near/jeju/solo-dining/", AREACOPY[lang]["soloq"]),
            ("/near/jeju/", JEJU_HUB[lang]["h1"])])
        prose_html = ('<div class="ds-prose"><p>%s</p></div>' % _links) + prose_html
    return ds_shell(lang, path, title, desc, url, alts, og, ld, hero,
                    feed_html, prose_html, idx_lbl=ac["idx"], stay=stay_html,
                    stay_hub=stay_hub_module(path, lang))


# The tools index is one English page; the query-string per-language view is
# Disallow-ed in robots.txt, so every language links the plain /tools/.
TOOLS = {"en": ORIGIN + "/tools/", "ja": ORIGIN + "/tools/", "tw": ORIGIN + "/tools/",
         "cn": CN_HOST + "/tools/", "es": ORIGIN + "/tools/"}

IDXCOPY = {
    "en": dict(
        title="Area guides: Seoul, Busan, Jeju｜Korea Travel Bible",
        h1="Verified place lists for Seoul, Busan and Jeju",
        lead="{np} lists and {n} places, each re-checked on {d}. Pick a city, an area, or the plan for a rainy day, an evening or a public holiday — every entry carries its map pin and the date it was checked.",
        desc="{np} verified place lists for Seoul, Busan and Jeju, re-checked on {d}: areas, rainy-day and evening plans, public holidays and weekly closing days.",
        weather="Weather and time of day", bycat="By category",
        hol="Public holidays", clos="Weekly closing days",
        map="Open the free nearby map", tools="Free tools",
    ),
    "ja": dict(
        title="エリア別リスト：ソウル・釜山・済州｜Korea Travel Bible",
        h1="ソウル・釜山・済州の確認済みスポット一覧",
        lead="{np}本のリスト、{n}か所。すべて{d}に運営者の公開情報と照合しています。街・エリア・雨の日・夜・祝日のリストから選べ、各項目に地図ピンと確認日があります。",
        desc="{np}本の確認済みリスト（{d}時点）。エリア別、雨の日・夜、祝日の営業、定休日をソウル・釜山・済州でまとめています。",
        weather="天気・時間帯別", bycat="カテゴリ別",
        hol="祝日の営業", clos="定休日",
        map="無料の近くマップを開く", tools="無料ツール",
    ),
    "tw": dict(
        title="分區清單：首爾・釜山・濟州｜Korea Travel Bible",
        h1="首爾・釜山・濟州已查證景點清單",
        lead="{np}份清單、{n}處地點，全部於{d}對照業者公開資訊查證。可依城市、分區、雨天、夜間或國定假日挑選，每一項都有地圖座標與查證日。",
        desc="{np}份已查證清單（{d}）：分區、雨天與夜間、國定假日營業、每週公休，涵蓋首爾・釜山・濟州。",
        weather="天氣與時段", bycat="分類",
        hol="國定假日", clos="每週公休",
        map="開啟免費附近地圖", tools="免費工具",
    ),
    "cn": dict(
        title="分区清单：首尔・釜山・济州｜Korea Travel Bible",
        h1="首尔・釜山・济州已核实地点清单",
        lead="{np}份清单、{n}个地点，全部于{d}对照运营方公开信息核实。可按城市、分区、雨天、夜间或休息日挑选，每一项都有地图坐标和核实日。",
        desc="{np}份已核实清单（{d}）：分区、雨天与夜间、休息日营业、每周闭馆，覆盖首尔・釜山・济州。",
        weather="天气与时段", bycat="类别",
        hol="休息日", clos="每周闭馆",
        map="打开免费附近地图", tools="免费工具",
    ),
    "es": dict(
        title="Guías por zona: Seúl, Busan y Jeju｜Korea Travel Bible",
        h1="Listas de lugares verificados: Seúl, Busan y Jeju",
        lead="{np} listas y {n} lugares, todos revisados el {d}. Elige una ciudad, una zona, o el plan para un día de lluvia, una noche o un festivo: cada ficha trae el pin y la fecha en que se comprobó.",
        desc="{np} listas de lugares verificados en Seúl, Busan y Jeju, revisadas el {d}: zonas, lluvia y noche, festivos y cierres semanales.",
        weather="Clima y hora", bycat="Por categoría",
        hol="Festivos", clos="Cierre semanal",
        map="Abrir el mapa cercano gratis", tools="Herramientas gratis",
    ),
}



# ---------------------------------------------------------------------------
# 841 (2026-12-27): Jeju city hub /near/jeju/ (was 404) + data-driven Jeju
# alert card. Alert copy comes only from hub/data/today-alerts.json entries
# whose id starts with "jeju-" and whose from/to window covers the verified
# date; no active entry -> no card (nothing hard-coded here).
# ---------------------------------------------------------------------------
ALERTS_PATH = os.path.join(HERE, "..", "hub", "data", "today-alerts.json")
SEOGWIPO_ORDER = [32, 31, 100, 99, 36, 35]  # Jungmun first (841 §1-3)

def jeju_alert_card(lang, d):
    try:
        alerts = json.load(open(ALERTS_PATH, encoding="utf-8")).get("alerts") or []
    except (OSError, ValueError):
        return ""
    for a in alerts:
        if not str(a.get("id", "")).startswith("jeju-"):
            continue
        if not (str(a.get("from", "")) <= d <= str(a.get("to", ""))):
            continue
        brief = (a.get("brief") or {}).get(lang) or (a.get("title") or {}).get(lang) or ""
        text = (a.get("text") or {}).get(lang) or ""
        link_text = (a.get("linkText") or {}).get(lang) or brief
        # same-host alerts page (cn. stays on cn. host)
        href = {"en": ORIGIN + "/alerts/", "ja": ORIGIN + "/ja/alerts/",
                "tw": ORIGIN + "/tw/alerts/", "cn": CN_HOST + "/alerts/",
                "es": ORIGIN + "/es/alerts/"}[lang]
        return ('<section class="ds-prose" aria-label="Jeju alert">'
                '<p class="ds-note"><b>%s</b></p><p>%s</p>'
                '<p><a href="%s">%s</a></p></section>'
                % (E(brief), E(text), E(href), E(link_text)))
    return ""

JEJU_HUB = {
 "en": dict(h1="What to see in Jeju: 23 checked places",
   title="What to see in Jeju: 23 checked places",
   desc="23 checked places in Jeju, Seogwipo & Jungmun first, re-checked on {d}: duty free, Osulloc, Cheonjiyeon, Olle Market, Seongsan. Hours and prices free.",
   lead="Start with Seogwipo & Jungmun in the south — duty free, tea fields, a waterfall and the market — then Jeju City, the east coast and Aewol. All 23 were checked on {d}; hours, prices and map links are free, no account.",
   food="Jeju food & cafes", hol="Jeju on public holidays",
   q1="What should I see first in Jeju?",
   a1="Seogwipo & Jungmun first: Jungmun Duty Free & Sanbangsan Springs, Osulloc Tea Museum, Cheonjiyeon Waterfall, Seogwipo Maeil Olle Market, Seopjikoji and Seongsan Ilchulbong — 6 of the 23 checked places, checked {d}.",
   q2="How many checked places are there in Jeju?",
   a2="23: Seogwipo & Jungmun 6, Jeju City 8, East Jeju 8 and Aewol 1, each re-checked on {d}."),
 "ja": dict(h1="済州で何を見る？確認済み23か所",
   title="済州で何を見る？確認済み23か所",
   desc="済州の確認済み23か所、西帰浦・中文を先頭に{d}照合。免税店・オソルロク・天地淵・オルレ市場・城山日出峰。時間・料金は無料。",
   lead="まずは南の西帰浦・中文（免税店・茶畑・滝・市場）から。次に済州市内、東部、涯月へ。23か所すべて{d}に照合済みで、時間・料金・地図は無料、アカウント不要です。",
   food="済州グルメ・カフェ", hol="祝日の済州",
   q1="済州でまず見るべきは？",
   a1="西帰浦・中文の6か所が先です：中文免税店＆山房山炭酸温泉、オソルロク茶博物館、天地淵瀑布、西帰浦毎日オルレ市場、渉地可支、城山日出峰（{d}照合）。",
   q2="済州の確認済みスポットは何か所？",
   a2="23か所です：西帰浦・中文6、済州市内8、済州東部8、涯月1。すべて{d}に照合しています。"),
 "tw": dict(h1="濟州有什麼可去？23處已查證",
   title="濟州有什麼可去？23處已查證",
   desc="濟州已查證23處，西歸浦・中文優先，於{d}查證：免稅店、Osulloc、天地淵、偶來市場、城山日出峰。時間與價格免費。",
   lead="先從南邊的西歸浦・中文開始——免稅店、茶園、瀑布與市場，再走濟州市、東部與涯月。23處全部於{d}查證，時間、價格與地圖連結免費，不用帳號。",
   food="濟州美食・咖啡", hol="國定假日的濟州",
   q1="濟州先去哪裡？",
   a1="先去西歸浦・中文6處：中文內國人免稅店與山房山碳酸溫泉、Osulloc 茶園博物館、天地淵瀑布、西歸浦每日偶來市場、涉地可支、城山日出峰（{d}查證）。",
   q2="濟州已查證地點有幾處？",
   a2="23處：西歸浦・中文6處、濟州市8處、濟州東部8處、涯月1處，全部於{d}查證。"),
 "cn": dict(h1="济州有什么可去？23处已核实",
   title="济州有什么可去？23处已核实",
   desc="济州已核实23处，西归浦・中文优先，于{d}核实：中文免税店、Osulloc、天地渊、偶来市场、城山日出峰。时间与价格免费。",
   lead="先从南边的西归浦・中文开始——中文 内国人免税店、茶园、瀑布与市场，再走济州市、东部与涯月。23处全部于{d}核实，时间、价格与地图链接免费，不用账号。",
   food="济州美食・咖啡", hol="休息日的济州",
   q1="济州先去哪里？",
   a1="先去西归浦・中文6处：中文 内国人免税店 & 山房山碳酸温泉、Osulloc 茶园博物馆、天地渊瀑布、西归浦 每日偶来市场、涉地可支、城山日出峰（{d}核实）。",
   q2="济州已核实地点有几处？",
   a2="23处：西归浦・中文6处、济州市8处、济州东部8处、涯月1处，全部于{d}核实。"),
 "es": dict(h1="Qué ver en Jeju: 23 lugares comprobados",
   title="Qué ver en Jeju: 23 lugares comprobados",
   desc="23 lugares comprobados en Jeju, Seogwipo y Jungmun primero, revisados el {d}: duty free, Osulloc, Cheonjiyeon, mercado Olle y Seongsan. Gratis.",
   lead="Empieza por Seogwipo y Jungmun, en el sur — duty free, campos de té, una cascada y el mercado — y sigue por la ciudad de Jeju, la costa este y Aewol. Los 23 se comprobaron el {d}; horarios, precios y mapas son gratis, sin cuenta.",
   food="Comida y cafés de Jeju", hol="Jeju en festivos",
   q1="¿Qué ver primero en Jeju?",
   a1="Seogwipo y Jungmun primero: Jungmun Duty Free y Sanbangsan Springs, Osulloc Tea Museum, Cheonjiyeon, el mercado Maeil Olle, Seopjikoji y Seongsan Ilchulbong — 6 de los 23 lugares, comprobados el {d}.",
   q2="¿Cuántos lugares comprobados hay en Jeju?",
   a2="23: Seogwipo y Jungmun 6, ciudad de Jeju 8, este de Jeju 8 y Aewol 1, comprobados el {d}."),
}

def jeju_hub_page(lang, data):
    t = JEJU_HUB[lang]
    d = data["meta"].get("verifiedDate", "")
    path = "/near/jeju/"
    url = BASE[lang] + path
    by_no = {int(s["no"]): s for s in data["spots"]}
    groups = [("Seogwipo & Jungmun", [by_no[n] for n in SEOGWIPO_ORDER if n in by_no]),
              ("Jeju City", [s for s in data["spots"] if s["grp"] == "Jeju City"]),
              ("East Jeju", [s for s in data["spots"] if s["grp"] == "East Jeju"]),
              ("Aewol", [s for s in data["spots"] if s["grp"] == "Aewol"])]
    all_spots = [s for _g, L in groups for s in L]
    n = len(all_spots)
    title = fit_title([t["title"] + "｜" + BRAND[lang], t["title"]])
    desc = t["desc"].format(d=d)
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s%s">'
                   % (HREFLANG[l], BASE[l], path) for l in LANGS)
    alts += '<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE["en"], path)
    og = ('<meta property="og:type" content="article">'
          '<meta property="og:title" content="%s">'
          '<meta property="og:description" content="%s">'
          '<meta property="og:url" content="%s">'
          '<meta property="og:site_name" content="%s">'
          '<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-%s-1200x630.png">'
          % (E(title), E(desc), E(url), E(BRAND[lang]), lang))
    qa = [(t["q1"], t["a1"].format(d=d)), (t["q2"], t["a2"].format(d=d))]
    ld = ('<script type="application/ld+json">%s</script>' % json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebPage", "name": t["h1"], "url": url,
             "dateModified": d, "inLanguage": HREFLANG[lang]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": BRAND[lang], "item": HOME[lang]},
                {"@type": "ListItem", "position": 2, "name": STR_EXTRA[lang]["near"],
                 "item": BASE[lang] + "/near/"},
                {"@type": "ListItem", "position": 3, "name": t["h1"], "item": url}]},
            {"@type": "ItemList", "name": t["h1"], "url": url, "dateModified": d,
             "numberOfItems": n,
             "itemListElement": [
                 {"@type": "ListItem", "position": i + 1,
                  "item": {"@type": "Place",
                           "name": s.get(NAMEKEY[lang]) or s["en"],
                           "address": s.get(ADDRKEY[lang]) or s["addr"],
                           "geo": {"@type": "GeoCoordinates",
                                   "latitude": s["lat"], "longitude": s["lng"]}}}
                 for i, s in enumerate(all_spots)]},
            {"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]},
        ]}, ensure_ascii=False))
    feed_parts, n_solo = [], 0
    area_slug = {"Seogwipo & Jungmun": "seogwipo-jungmun", "Jeju City": "jeju-city",
                 "East Jeju": "east-jeju"}
    for g, L in groups:
        cards = []
        for s in L:
            c, solo = ds_card(lang, s, STR[lang], d)
            cards.append(c); n_solo += solo
        lbl = grp_label(data, lang, g)
        more = ('<p><a href="%s">%s</a></p>' % (E(BASE[lang] + "/near/jeju/" + area_slug[g] + "/"), E(lbl))
                if g in area_slug else "")
        feed_parts.append(
            '<section class="ktb-ds-feed"><div class="ds-feed-h"><div><h2>%s · %d</h2></div></div>'
            '<div class="ds-grid" data-ds-grid>%s</div>%s</section>'
            % (E(lbl), len(L), "".join(cards), more))
    food_links = " · ".join('<a href="%s">%s</a>' % (E(BASE[lang] + p), E(x)) for p, x in [
        ("/near/jeju/jeju-city/food/", grp_label(data, lang, "Jeju City") + " · " + CAT_SHORT[lang]["food"]),
        ("/near/jeju/seogwipo-jungmun/culture/", grp_label(data, lang, "Seogwipo & Jungmun") + " · " + CAT_SHORT[lang]["culture"]),
        ("/near/jeju/night/", AREACOPY[lang]["nightq"]),
        ("/near/jeju/rainy-day/", AREACOPY[lang]["rainq"]),
        ("/near/jeju/solo-dining/", AREACOPY[lang]["soloq"])])
    hol_links = " · ".join('<a href="%s">%s</a>' % (E(BASE[lang] + p), E(x)) for p, x in [
        ("/near/jeju/jeju-open-new-years-day/", HOLNAME[lang]["newyear"]),
        ("/near/jeju/jeju-open-seollal/", HOLNAME[lang]["seollal"]),
        ("/near/jeju/jeju-open-christmas/", HOLNAME[lang]["christmas"])])
    alerts_href = {"en": ORIGIN + "/alerts/", "ja": ORIGIN + "/ja/alerts/",
                   "tw": ORIGIN + "/tw/alerts/", "cn": CN_HOST + "/alerts/",
                   "es": ORIGIN + "/es/alerts/"}[lang]
    prose = ('<div class="ds-prose"><section class="br"><h2>%s</h2><p>%s</p></section>'
             '<section class="br"><h2>%s</h2><p>%s · <a href="%s">%s</a></p></section>'
             '<section class="qa"><h2>%s</h2><dl>%s</dl></section></div>'
             % (E(t["food"]), food_links, E(t["hol"]), hol_links, E(alerts_href),
                E(CITY[lang]["Jeju"] + " alerts" if lang == "en" else CITY[lang]["Jeju"]),
                E(AREACOPY[lang]["faq_h"]),
                "".join("<dt>%s</dt><dd>%s</dd>" % (E(q), E(a)) for q, a in qa)))
    hero = ('<header class="ds-hero"><span class="ds-hero-k">%s &#183; %s</span>'
            '<h1 class="ds-hero-h">%s</h1>%s<p class="ds-hero-sub">%s</p>'
            '<a class="ds-kml" href="%s" download="Korea_Local_Guide_Spots_109.kml">'
            '<i aria-hidden="true">\U0001F5FA\uFE0F</i><span>%s</span></a></header>'
            % (E(CITY[lang]["Jeju"]), E(DS_T[lang]["checked"].format(d=d)), E(t["h1"]),
               ds_stats(lang, n, n_solo), E(t["lead"].format(d=d)), E(KML_URL),
               E(DS_T[lang]["kml"])))
    # 2027-01-01: Jeju Airport (CJU) cancellation — 3-step survival card at the very top
    # of the /near/jeju/ hub, above the live alert paragraph (chairman approved). The
    # card carries its own scoped CSS (<style>, not a script — cn stays script-free).
    cju_card = ('<style>' + cju_cancel_card.CSS + '</style>'
                + cju_cancel_card.render(lang, cju_cancel_card.HELP_ABS[lang]))
    return ds_shell(lang, path, title, desc, url, alts, og, ld,
                    hero + cju_card + jeju_alert_card(lang, d), "".join(feed_parts), prose,
                    idx_lbl=AREACOPY[lang]["idx"])

def idx_page(lang, defs, hol_defs, npages, d, n_places, data):
    """The /near/ index: every list in this language, one click from the home page.

    It exists because the 175 list pages were reachable only from each other and
    from /hub/nearby/ — two or three clicks from the pages that hold the site's
    links. One index per language gives every list a single inlink from a page the
    language home now links to.
    """
    t = IDXCOPY[lang]
    ac = AREACOPY[lang]
    url = BASE[lang] + "/near/"
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s/near/">'
                   % (HREFLANG[l], BASE[l]) for l in LANGS)
    alts += '<link rel="alternate" hreflang="x-default" href="%s/near/">' % BASE["en"]

    def sib_row(label, items):
        if not items:
            return ""
        parts = []
        for p, lbl, n in items:
            cnt = ' <span class="n">(%d)</span>' % n if n is not None else ""
            parts.append('<a href="%s">%s</a>%s' % (E(BASE[lang] + p), E(lbl), cnt))
        return '<p class="sib"><b>%s</b> %s</p>' % (E(label), " · ".join(parts))

    secs = []
    top_hol, top_clos = [], []
    for c in ("Jeju", "Seoul", "Busan"):  # 841: Jeju first
        area, areacat, rain, night, solo, early, hols, clos = [], [], None, None, None, None, [], []
        for path, (kind, params, L) in sorted(defs.items()):
            if params.get("c") != c:
                continue
            if kind == "area":
                area.append((path, grp_label(data, lang, params["g"]), len(L)))
            elif kind == "areacat":
                areacat.append((path, "%s · %s" % (grp_label(data, lang, params["g"]),
                                                   CAT_SHORT[lang].get(params["cat"], params["cat"])),
                                len(L)))
            elif kind == "rain":
                rain = (path, ac["rainq"], len(L))
            elif kind == "night":
                night = (path, ac["nightq"], len(L))
            elif kind == "solo":
                solo = (path, ac["soloq"], len(L))
            elif kind == "early":
                early = (path, ac["earlyq"], len(L))
            elif kind == "closure":
                clos.append((path, "%s · %s" % (params["names"][lang], DAY[lang][params["wd"]]), None))
        for path, q in sorted(hol_defs.items()):
            if q["city"] == c:
                hols.append((path, hol_name(lang, q), len(q["opens"])))
        if not area:
            continue
        area.sort(key=lambda x: (-x[2], x[1]))
        areacat.sort(key=lambda x: x[1])
        clos.sort(key=lambda x: x[1])
        rows = "".join('<li><a href="%s">%s</a> <span class="n">· %d</span></li>'
                       % (E(BASE[lang] + p), E(lbl), n) for p, lbl, n in area)
        if c == "Jeju":  # 841: city hub first inside the Jeju block
            rows = ('<li><a href="%s">%s</a> <span class="n">· 23</span></li>'
                    % (E(BASE[lang] + "/near/jeju/"), E(JEJU_HUB[lang]["h1"]))) + rows
        if c == "Seoul":
            # 2092 A안: 시즌 3유형 + 휴무 5유형을 인덱스 최상단에 먼저 둔다
            # (GSC 미관측 유형이라 내부 순환의 입구를 위로 올린다).
            top_hol, top_clos = list(hols), list(clos)
            # 99144: the top block already lists the season and closing-day links
            # once, so the Seoul section keeps only the area list and the
            # weather/category rows instead of repeating the same eight links.
            hols, clos = [], []
        weather = [x for x in (rain, night, solo, early) if x]
        secs.append('<section class="idx"><h2>%s</h2><ul>%s</ul>%s%s%s%s</section>' % (
            E(CITY[lang][c]), rows,
            sib_row(t["weather"], weather),
            sib_row(t["bycat"], areacat),
            sib_row(t["hol"], hols),
            sib_row(t["clos"], clos)))

    top = near_body_html("/near/", lang) + ('<section class="idx">%s%s</section>'
           % (sib_row(t["hol"], top_hol), sib_row(t["clos"], top_clos))
           if top_hol or top_clos else "")
    if lang == "en":
        top = ('<section class="idx"><p class="sib"><b>Live companion link</b> '
               '<a href="/route/?s=10,4,9,16,74,15,70">Seoul day 1 &middot; 7 stops</a> &middot; '
               '<a href="/route/?s=13,17,16,45,67&amp;d=2027-01-01">1 Jan 2027 sample</a> '
               '&mdash; one link that shows what changed on the route today.</p></section>') + top
    bottom = ('<p class="sib"><a href="%s">%s</a> · <a href="%s">%s</a></p>'
              % (E(HUB[lang]), E(t["map"]), E(TOOLS[lang]), E(t["tools"])))
    ld = ""
    if lang != "cn":
        ld = ('<script type="application/ld+json">%s</script>'
              % json.dumps({"@context": "https://schema.org", "@type": "CollectionPage",
                            "name": t["h1"], "url": url, "dateModified": d},
                           ensure_ascii=False))
    man = "/cn/manifest-cn.json" if lang == "cn" else "/manifest.json"
    apptitle = "首尔攻略" if lang == "cn" else "Korea 109"
    return """<!doctype html><html lang="%s"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#faf7f2">
<title>%s</title>
<meta property="og:title" content="%s">
<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-%s-1200x630.png">
<meta property="og:description" content="%s">
<meta property="og:type" content="website">
<meta name="description" content="%s">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="%s">%s
%s
<style>%s</style>
<link rel="manifest" href="%s"><link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png"><meta name="apple-mobile-web-app-title" content="%s"><meta name="mobile-web-app-capable" content="yes"><meta name="twitter:card" content="summary_large_image"><link rel="stylesheet" href="/assets/ktb-install.css?v=%s"><script defer src="/assets/ktb-analytics.js?v=%s"></script></head><body><p class="crumb"><a href="%s">%s</a> › %s</p>
<h1>%s</h1><p class="lead">%s</p>
%s
%s
<script src="/assets/ktb-install.js?v=%s" defer></script>%s
</body></html>""" % (
        HREFLANG[lang], E(t["title"]), E(t["title"]), lang,
        E(t["desc"].format(np=npages, n=n_places, d=d)),
        E(t["desc"].format(np=npages, n=n_places, d=d)), url, alts, ld, CSS_BASE, man, apptitle,
        INSTALL_VER, ASSET_VER,
        E(HOME[lang]), E(BRAND[lang]), E(ac["idx"]), E(t["h1"]),
        E(t["lead"].format(np=npages, n=n_places, d=d)),
        top + "".join(secs), bottom, INSTALL_VER, NEXT_STEP[lang])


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

    # Action-intent wave 1 (2026-12-17): solo dining by city, open-early where
    # the recorded opening time supports it. Solo = rich soloDining.ok on a
    # food/cafe place; early = home-open rule starts 09:00 or earlier with a
    # real opening time (street anchors that never close are excluded).
    solo_by, early_by = defaultdict(list), defaultdict(list)
    for s in spots:
        if s["cat"] not in ("food", "cafe"):
            continue
        sd = (RICH.get(int(s["no"])) or {}).get("soloDining") or {}
        if sd.get("ok"):
            solo_by[s["city"]].append(s)
        ho = HOPEN_ROWS.get(int(s["no"])) or {}
        starts = [seg[0] for rule in ho.get("rule") or []
                  for seg in rule.get("r") or []]
        if ho.get("st") == "ok" and starts and 0 < min(starts) <= 540:
            early_by[s["city"]].append(s)
    for c, L in solo_by.items():
        if len(L) >= MIN_SPOTS:
            defs["/near/%s/solo-dining/" % slug(c)] = ("solo", dict(c=c), L)
    for c, L in early_by.items():
        if len(L) >= MIN_SPOTS:
            defs["/near/%s/open-early/" % slug(c)] = ("early", dict(c=c), L)

    # 2027-01-01: the stay-hub pack's fifth base (samseong-coex) is rendered as
    # its own area page; the other four bases already have an area page and get
    # the module injected inside it (see stay_hub_module).
    _shs = _stay_hub_state()
    if _shs.get("hubs"):
        _by_no = {s["no"]: s for s in spots}
        for _path, _hub in sorted(_shs["hubs"].items()):
            if _hub.get("mode") != "new":
                continue
            _list, _seen = [], set()
            for _k in ("restaurants", "coffee_shops", "attractions", "walking_trails"):
                for _no in _hub["spots"].get(_k, []):
                    if _no in _seen or _no not in _by_no:
                        continue
                    _seen.add(_no)
                    _list.append(_by_no[_no])
            if len(_list) < MIN_SPOTS:
                continue
            _g = _hub["names"]["en"]
            for _gk, _lk in (("groupsJa", "ja"), ("groupsZh", "tw"), ("groupsCn", "cn")):
                data.setdefault(_gk, {}).setdefault("Seoul", {}).setdefault(_g, _hub["names"][_lk])
            defs[_path] = ("area", dict(c="Seoul", g=_g), _list)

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
                # The city's rain and night lists, so the four answers on the page
                # can send a reader to the list that covers the day it turns.
                near = {}
                for kk, seg in (("rain", "rainy-day"), ("night", "night"),
                                ("solo", "solo-dining"), ("early", "open-early")):
                    rp = "/near/%s/%s/" % (slug(params.get("c", "")), seg)
                    if rp != path and rp in defs and defs[rp][0] == kk:
                        near[kk] = (BASE[lang] + rp, len(defs[rp][2]))
                html_out = page(lang, path, L, data, dict(kind=kind, params=params), sibs,
                                closed=close_links, hol=hol_links, near=near)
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

    # 841: /near/jeju/ city hub, five languages (cn. host for Simplified).
    for lang in LANGS:
        fp = os.path.join(out_root, LANGDIR[lang], "near", "jeju", "index.html")
        rel = os.path.relpath(fp, out_root).replace(os.sep, "/")
        produced.add(rel)
        html_out = jeju_hub_page(lang, data)
        per_lang[lang] += 1
        urls.append((BASE[lang] + "/near/jeju/",
                     [(HREFLANG[l], BASE[l] + "/near/jeju/") for l in LANGS]
                     + [("x-default", BASE["en"] + "/near/jeju/")]))
        if a.dry_run:
            written.append(rel)
            continue
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        old = open(fp, encoding="utf-8").read() if os.path.exists(fp) else None
        if old != html_out:
            open(fp, "w", encoding="utf-8").write(html_out)
            written.append(rel)

    # /near/ index per language: the page that gives every list above one inlink
    # and gives a reader a way in by city, by category, by weather and by date.
    for lang in LANGS:
        fp = os.path.join(out_root, LANGDIR[lang], "near", "index.html")
        rel = os.path.relpath(fp, out_root).replace(os.sep, "/")
        produced.add(rel)
        html_out = idx_page(lang, defs, hol_defs, len(defs) + len(hol_defs), lastmod,
                            data["meta"].get("count", 0), data)
        per_lang[lang] += 1
        urls.append((BASE[lang] + "/near/", [(HREFLANG[l], BASE[l] + "/near/") for l in LANGS]
                     + [("x-default", BASE["en"] + "/near/")]))
        if a.dry_run:
            written.append(rel)
            continue
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        old = open(fp, encoding="utf-8").read() if os.path.exists(fp) else None
        if old != html_out:
            open(fp, "w", encoding="utf-8").write(html_out)
            written.append(rel)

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
    # Hand-built pages on the cn host (scripts/build_airport_transfer.py writes
    # /airport-transfer/) are NOT added here: since 2026-12-09 they live in the
    # worker's CN_PAGES list, which is the canonical Chinese sitemap at
    # cn.koreatravelbible.com/sitemap.xml. Listing one there and here listed the
    # same URL in two sitemaps of the same host (P3-SM1), so this list carries
    # only the pages the /near/ generator itself renders.
    rep = {"generated": today, "verifiedDate": data["meta"].get("verifiedDate"),
           "page_types": len(defs), "pages_total": len(urls),
           "by_kind": {k: sum(1 for v in defs.values() if v[0] == k)
                       for k in ("area", "areacat", "rain", "night", "solo", "early", "closure")},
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
