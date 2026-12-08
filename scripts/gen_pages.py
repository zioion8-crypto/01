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
ADDRKEY = {"en": "addr", "ja": "addr", "tw": "addrZh", "cn": "addrCn", "es": "addr"}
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


def page(lang, path, spots, data, kinds, siblings):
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
        sib = '<nav class="sib"><p>%s</p><p>%s</p></nav>' % (
            E(t["more"].format(c=CITY[lang][p["c"]])), links)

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
<style>body{font-family:system-ui,-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;max-width:720px;margin:auto;padding:16px;color:#2B2120;background:#FAF7F2;overflow-wrap:anywhere;line-height:1.55}h1{font-size:1.35rem;line-height:1.3;margin:18px 0 8px}li{list-style:none;border-bottom:1px solid #e5ded3;padding:12px 0}h2{font-size:1.05rem;margin:0 0 2px}.ad{margin:0;color:#5c5348;font-size:.95rem}.mt{margin:6px 0 0;font-size:.9rem}a{color:#3f6b55}.n{color:#a9512c;font-size:.9rem;margin:6px 0 0}.cta{display:block;background:#3f6b55;color:#fff;padding:13px;border-radius:10px;text-align:center;text-decoration:none;margin:14px 0;font-weight:600}.crumb{font-size:.85rem;margin:0}.crumb a{text-decoration:none}.lead{margin:8px 0 0}.sib{font-size:.9rem;margin:16px 0}.sib p{margin:4px 0}.pack{margin:20px 0 40px}</style>
</head><body><p class="crumb"><a href="%s">%s</a></p>
<h1>%s</h1><p class="lead">%s</p>
<a class="cta" href="%s">%s</a><ul>%s</ul>
%s
<a class="cta" href="%s">%s</a>
<p class="pack"><a href="%s">%s</a></p></body></html>""" % (
        HREFLANG[lang], E(title), E(desc), url, alts, og, ld,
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
            html_out = page(lang, path, L, data, dict(kind=kind, params=params), sibs)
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
    rep = {"generated": today, "verifiedDate": data["meta"].get("verifiedDate"),
           "page_types": len(defs), "pages_total": len(urls),
           "by_kind": {k: sum(1 for v in defs.values() if v[0] == k)
                       for k in ("area", "areacat", "rain", "night")},
           "by_lang": per_lang,
           "written": len(written), "removed": removed,
           "sitemap_pseo_urls": len(main_urls), "cn_sitemap_urls": len(cn_urls)}
    if not a.dry_run:
        open(os.path.join(out_root, "sitemap-pseo.xml"), "w", encoding="utf-8").write(
            sitemap(main_urls, lastmod))
        os.makedirs(os.path.join(out_root, "cn"), exist_ok=True)
        open(os.path.join(out_root, "cn", "sitemap-pseo.xml"), "w", encoding="utf-8").write(
            sitemap(cn_urls, lastmod))
    print(json.dumps(rep, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
