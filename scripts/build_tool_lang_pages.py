#!/usr/bin/env python3
"""Build the static Japanese / Traditional Chinese / Spanish tool pages.

2026-12-17 (chairman decision 13:43 KST, B안): the nine free tools each get
one indexable address per language — /ja/tools/<slug>/, /tw/tools/<slug>/,
/es/tools/<slug>/ (27 pages) — instead of living only behind ?lang=, which
robots.txt disallows.  The English page stays at /tools/<slug>/ and the four
Simplified Chinese mirrors stay where they are (cn.koreatravelbible.com/<slug>/);
this script never touches the cn mirrors' bodies, only their hreflang block so
the cluster is declared back.

How a language page is made: the English tool page is the single source.  Its
own in-page dictionaries already carry the ja/tw/es title and description
(the search-question wording of 2026-12-17), so those are read out of the
page, never re-typed here.  The copy then gets, deterministically:

  * <html lang> for the language plus data-lang-lock (the hub convention)
  * that language's <title>, meta description, og:/twitter: title+description,
    og:url, og:image (the per-language share card), og:locale
  * a self-canonical and the full hreflang cluster
    (en, ja, zh-Hant, es, zh-Hans where a cn mirror exists, x-default)
  * the language's <h1> as the static heading (H1 below; each string is
    asserted to exist in the source page's dictionary)
  * the interface language locked: the tool's own init
    (if(q)lang=q;else …navigator…) becomes if(true){lang="ja";}else …, so
    neither ?lang=, localStorage nor the browser language can flip the page
    away from the language its address, title and canonical declare.
    applyMeta()/setMeta() then repaint the same title/description from the
    dictionary, so the static head and the rendered head agree.
  * JSON-LD url/inLanguage/name/description pointed at this language page.

The script also rewrites, idempotently, the hreflang block of the nine
English tool pages and the four cn mirrors, and the nine tools' entries in
sitemap.xml (52 -> 79 URLs: each English entry gains the ja/tw/es alternates
and each language page gets its own entry with the same cluster).

Regeneration order (drift guard): the four generated tools
(build_airport_transfer / build_booking_app_check / build_locker_fit /
build_night_arrival) emit the English page and the cn mirror with the static
/ja|tw|es/tools/ hreflang addresses already in their templates; run this
script after any of them (and after editing a manual tool page) and the
27 language pages, the English/cn hreflang blocks and the sitemap are back
in step.  Running it twice changes nothing the second time.

2027-01-02 (1516 follow-up): the ja edition of airport-transfer is also given
a Japanese static body (localize_ja_airport_static) — the shared page's static
HTML is English and only repainted by JS, so JS-less crawlers saw English.
That step touches the ja page only; en/tw/es/cn stay byte-identical.

Usage:  python3 scripts/build_tool_lang_pages.py [--check]
  --check  build in memory, exit 1 and list files that would change.
"""
from __future__ import annotations

import argparse
import html as html_mod
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://koreatravelbible.com"
CN = "https://cn.koreatravelbible.com"
import datetime as _dt
TODAY = _dt.datetime.now(_dt.timezone(_dt.timedelta(hours=9))).date().isoformat()  # 836: dynamic KST date, never hardcode/regress

TOOLS = [
    "airport-transfer", "arrival-checklist", "booking-app-check", "day-route",
    "locker-fit", "night-arrival", "order-card", "seoul-transit-map",
    "subway-cost-calc",
]
# Tools with a static Simplified Chinese mirror on the cn host.
CN_MIRRORS = {"airport-transfer", "booking-app-check", "locker-fit", "night-arrival"}
# 769: the other five tools live on the cn host under /tools/<slug>/ (the main
# /cn/tools/<slug>/ address is a static redirect there), so zh-Hans joins
# every tool cluster.
CN_TOOL_PATHS = {"arrival-checklist", "day-route", "order-card",
                 "seoul-transit-map", "subway-cost-calc"}
LANGS = ["ja", "tw", "es"]
HTML_LANG = {"ja": "ja", "tw": "zh-Hant", "es": "es", "cn": "zh-CN"}
HREFLANG = {"en": "en", "ja": "ja", "tw": "zh-Hant", "es": "es", "cn": "zh-Hans"}
OG_LOCALE = {"ja": "ja_JP", "tw": "zh_TW", "es": "es_ES", "cn": "zh_CN"}

# The static <h1> per language, copied from each tool's own dictionary
# (asserted present in the source page below, so a dictionary edit that
# renames the heading fails here instead of silently shipping a stale h1).
H1 = {
    "airport-transfer": {
        "ja": "仁川空港からホテルまで、結局いくらかかるか",
        "tw": "仁川機場到飯店：每一種交通到底多少錢",
        "es": "Del aeropuerto de Incheon a tu hotel: lo que cuesta de verdad",
    },
    "arrival-checklist": {
        "ja": "2027 韓国 入国チェックリスト",
        "tw": "2027 韓國入境檢查清單",
        "es": "Lista de llegada a Corea 2027",
        "cn": "2027 韩国入境检查清单",
    },
    "booking-app-check": {
        "ja": "韓国のレストラン予約、韓国の電話番号なしで使えるアプリはどれ？",
        "tw": "沒有韓國電話號碼，哪個韓國餐廳訂位 App 真的能用？",
        "es": "¿Qué app de reservas de restaurantes de Corea funciona sin un número de teléfono coreano?",
    },
    "day-route": {
        "ja": "今日のソウル、ワンタップで順路",
        "tw": "今天的首爾路線，一鍵排好",
        "es": "La ruta de hoy por Seúl, en un toque",
        "cn": "今天的首尔路线，一键排好",
    },
    "locker-fit": {
        "ja": "ソウルの地下鉄ロッカーにスーツケースは入る？3サイズで判定",
        "tw": "首爾地鐵置物櫃，行李箱放得進去嗎？三種尺寸一次判斷",
        "es": "¿Cabe tu maleta en la taquilla del metro de Seúl? Tres tamaños, una respuesta",
    },
    "night-arrival": {
        "ja": "仁川空港 終電後に到着したら：深夜バス・タクシー・朝5時8分の始発",
        "tw": "仁川機場末班車之後：深夜巴士、計程車，或清晨 5:08 的首班車",
        "es": "Aeropuerto de Incheon después del último tren: bus nocturno, taxi o el tren de las 05:08",
    },
    "order-card": {
        "ja": "見せる韓国語カード：タクシー・バス・薬局・オリーブヤング",
        "tw": "給韓國人看的韓語卡：計程車、公車、藥局、Olive Young",
        "es": "Tarjetas para enseñar en coreano: taxi, bus, farmacia, Olive Young",
        "cn": "给韩国人看的韩语卡：出租车、公交、药局、Olive Young",
    },
    "seoul-transit-map": {
        "ja": "観光客のためのソウル路線図",
        "tw": "觀光客的首爾交通路線圖",
        "es": "Mapa de transporte de Seúl para turistas",
        "cn": "游客版首尔交通线路图",
    },
    "subway-cost-calc": {
        "ja": "空港から市内へ・1日の交通費",
        "tw": "機場到市區・每日交通費",
        "es": "Aeropuerto a la ciudad y coste diario de transporte",
        "cn": "机场到市区・每天交通费",
    },
}


def tool_url(slug: str, lang: str) -> str:
    if lang == "en":
        return f"{SITE}/tools/{slug}/"
    if lang == "cn":
        return f"{CN}/tools/{slug}/" if slug in CN_TOOL_PATHS else f"{CN}/{slug}/"
    return f"{SITE}/{lang}/tools/{slug}/"


def cluster(slug: str) -> list[tuple[str, str]]:
    """(hreflang, url) pairs every member of the cluster declares."""
    pairs = [(HREFLANG[l], tool_url(slug, l)) for l in ("en", "ja", "tw", "es")]
    pairs.append((HREFLANG["cn"], tool_url(slug, "cn")))
    pairs.append(("x-default", tool_url(slug, "en")))
    return pairs


def hreflang_block(slug: str) -> str:
    return "\n".join(
        f'<link rel="alternate" hreflang="{hl}" href="{url}">'
        for hl, url in cluster(slug)
    )


ALT_LINK = re.compile(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?')


def set_hreflang(page: str, slug: str) -> str:
    """Replace the page's whole hreflang set with the cluster, in place."""
    block = hreflang_block(slug) + "\n"
    hits = list(ALT_LINK.finditer(page))
    if not hits:
        raise SystemExit(f"{slug}: no hreflang links to replace")
    start, end = hits[0].start(), hits[-1].end()
    # Blank lines left between stripped ?lang= alternates sit inside the span.
    return page[:start] + block + page[end:]


def meta_of(source: str, slug: str, lang: str) -> tuple[str, str]:
    """Title/description for lang, read from the tool's own dictionary."""
    m = re.search(
        r'"?' + lang + r'"?\s*:\s*\{\s*"?title"?\s*:\s*"([^"]+)"\s*,\s*"?desc"?\s*:\s*"([^"]+)"',
        source,
    )
    if not m:
        raise SystemExit(f"{slug}: no {lang} title/desc in the source dictionary")
    title, desc = m.group(1), m.group(2)
    if len(title) > 60 or len(desc) > 160:
        raise SystemExit(
            f"{slug} {lang}: title {len(title)}/60 or desc {len(desc)}/160 over the seo_check cap"
        )
    return title, desc


def esc_attr(text: str) -> str:
    return html_mod.escape(text, quote=True)


def sub_once(page: str, pattern: str, repl: str, what: str, flags=0) -> str:
    page2, n = re.subn(pattern, lambda _m: repl, page, count=1, flags=flags)
    if n != 1:
        raise SystemExit(f"expected exactly one {what}, found {n}")
    return page2


def lock_language(page: str, slug: str, lang: str) -> str:
    """Force the tool's init to this language (see module docstring)."""
    patterns = [
        (r'if\(q\)(lang|LANG)=q;', r'if(true){\1="' + lang + '";}'),
        (r'if\(q\)\{(lang|LANG)=q;\}', r'if(true){\1="' + lang + '";}'),
        (r'if \(q\) (lang|LANG) = q;', r'if (true) { \1 = "' + lang + '"; }'),
    ]
    for pat, repl in patterns:
        page2, n = re.subn(pat, repl, page, count=1)
        if n == 1:
            return page2
    raise SystemExit(f"{slug}: language init pattern not found")


# 838 P0-3/P0-4: per-tool fact-check date (the day its facts were last
# actually re-read against the operator; never bump without re-reading) and
# official sources for the pages that had none.  Sources were fetched and
# returned HTTP 200 on 2026-12-27; subway/transit carry that date.  day-route
# follows the daily 105-place check date (2026-12-28, 105 checked daily + 4
# checked weekly, 109 total); the rest keep the date stated in their body copy.
CHECKED = {
    "airport-transfer": "2026-12-09",
    "arrival-checklist": "2026-12-17",
    "booking-app-check": "2026-12-09",
    "day-route": "2026-12-28",
    "locker-fit": "2026-12-27",
    "night-arrival": "2026-12-09",
    "order-card": "2026-12-23",
    "seoul-transit-map": "2026-12-27",
    "subway-cost-calc": "2026-12-27",
}
SOURCES = {
    "subway-cost-calc": [
        ("AREX (airportrailroad.com)", "https://www.airportrailroad.com/train/express/introduce"),
        ("Airport Limousine (airportlimousine.co.kr)", "https://www.airportlimousine.co.kr/sub/sub02_01.php"),
        ("Seoul Metropolitan Government (news.seoul.go.kr)", "https://news.seoul.go.kr/traffic/archives/1659"),
    ],
    "seoul-transit-map": [
        ("AREX (airportrailroad.com)", "https://www.airportrailroad.com/train/express/introduce"),
        ("Airport Limousine (airportlimousine.co.kr)", "https://www.airportlimousine.co.kr/sub/sub02_01.php"),
        ("Seoul Metropolitan Government (news.seoul.go.kr)", "https://news.seoul.go.kr/traffic/archives/1659"),
    ],
    "day-route": [
        ("Royal Palaces and Tombs Center (royal.khs.go.kr)", "https://royal.khs.go.kr/ROYAL/contents/R702000000.do/"),
    ],
}
CHECKED_WORD = {"en": "Checked", "ja": "確認", "tw": "核對", "es": "Comprobado", "cn": "核对"}
SOURCES_WORD = {"en": "Sources", "ja": "出典", "tw": "來源", "es": "Fuentes", "cn": "来源"}

# 2026-12-31 (운영대장 1371행 · P2-CN-TOOLS-EN-TITLE): the five tools whose zh-Hans
# edition lives at /tools/<slug>/ on the cn host were redirect stubs, so the
# cn host served the shared ENGLISH page (only <html lang> was rewritten) and
# its <title>, <h1> and og:title stayed English. They are now built like the
# ja/tw/es pages, from the tool's own cn dictionary, into cn/tools/<slug>/.
GTAG_BLOCK_RE = re.compile(
    r'<!-- Google tag \(gtag\.js\)[^\n]*-->\s*<script\b[^>]*></script>\s*<script>.*?</script>\s*', re.S)
TP_BLOCK_RE = re.compile(
    r'<!-- Travelpayouts Drive[^\n]*-->\s*<script\b[^>]*>.*?</script>\s*', re.S)


LEAD_BLOCK_RE = re.compile(
    r'<link rel="stylesheet" href="/assets/ktb-leadmagnet\.css[^"]*">\s*'
    r'<section class="ktb-lead-inline">.*?</section>\s*'
    r'(?:<script src="/assets/ktb-leadmagnet\.js[^"]*" defer></script>\s*)?', re.S)
LANG_LINK_RE = re.compile(
    r'<script src="/assets/ktb-lang-link\.js[^"]*" defer></script>\s*')


def build_cn_page(source: str, slug: str) -> str:
    """zh-Hans edition of a shared tool: static Chinese head + body, cn."""
    page = build_lang_page(source, slug, "cn")
    # cn. is outside Google's reach: the shared page's GA4 loader and the
    # Travelpayouts third-party script do not belong on the Chinese edition
    # (the tool's own window.gtag-guarded calls stay harmless without them).
    page = GTAG_BLOCK_RE.sub("", page, count=1)
    page = TP_BLOCK_RE.sub("", page, count=1)
    # 2026-12-31 (지하 CN 색인 점검 P0): the English email-checklist lead form is a
    # Google Form (docs.google.com, blocked in the mainland) and its copy is not
    # Chinese — it comes off the zh-Hans edition, as does the ?lang= helper that
    # cn never uses (3203f59c).
    page = LEAD_BLOCK_RE.sub("", page, count=1)
    page = LANG_LINK_RE.sub("", page)
    return page


def checked_block(slug: str, lang: str) -> str:
    d = CHECKED[slug]
    src = ""
    if slug in SOURCES:
        items = "".join(
            f'<li><a href="{u}" rel="nofollow noopener">{n}</a> — {d}</li>'
            for n, u in SOURCES[slug])
        src = f"<p>{SOURCES_WORD[lang]}</p><ul>{items}</ul>"
    return (f'<section class="ktb-checked" data-838="1">'
            f"<p>{CHECKED_WORD[lang]} {d} KST</p>{src}</section>")


def inject_checked(page: str, slug: str, lang: str) -> str:
    page = re.sub(r'<section class="ktb-checked" data-838="1">.*?</section>\s*',
                  "", page, flags=re.S)
    if "</body>" in page:
        return page.replace("</body>", checked_block(slug, lang) + "</body>", 1)
    return page + checked_block(slug, lang)


def inject_date_modified(page: str, slug: str) -> str:
    def repl(m: re.Match) -> str:
        try:
            data = json.loads(m.group(1))
        except json.JSONDecodeError:
            return m.group(0)
        def walk(node):
            if isinstance(node, dict):
                if node.get("@type") in ("WebApplication", "WebPage", "HowTo"):
                    node["dateModified"] = CHECKED[slug]
                for v in node.values():
                    walk(v)
            elif isinstance(node, list):
                for v in node:
                    walk(v)
        walk(data)
        return ('<script type="application/ld+json">'
                + json.dumps(data, ensure_ascii=False) + "</script>")
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>',
                  repl, page, flags=re.S)

def fix_json_ld(page: str, slug: str, lang: str, title: str, desc: str) -> str:
    en_url, lang_url = tool_url(slug, "en"), tool_url(slug, lang)

    def walk(node):
        if isinstance(node, dict):
            for key, val in list(node.items()):
                if key == "url" and val == en_url:
                    node[key] = lang_url
                elif key == "inLanguage":
                    node[key] = HTML_LANG[lang]
                elif key == "name" and node.get("@type") in ("WebApplication", "WebPage"):
                    node[key] = title
                elif key == "description" and node.get("@type") in ("WebApplication", "WebPage"):
                    node[key] = desc
                else:
                    walk(val)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    def repl(m: re.Match) -> str:
        raw = m.group(1)
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            return m.group(0)
        walk(data)
        def _stamp(node):
            if isinstance(node, dict):
                if node.get("@type") in ("WebApplication", "WebPage", "HowTo"):
                    node["dateModified"] = CHECKED[slug]
                for v in node.values():
                    _stamp(v)
            elif isinstance(node, list):
                for v in node:
                    _stamp(v)
        _stamp(data)
        return '<script type="application/ld+json">' + json.dumps(
            data, ensure_ascii=False
        ) + "</script>"

    return re.sub(
        r'<script type="application/ld\+json">(.*?)</script>', repl, page, flags=re.S
    )


def build_lang_page(source: str, slug: str, lang: str) -> str:
    title, desc = meta_of(source, slug, lang)
    h1 = H1[slug][lang]
    if h1 not in source:
        raise SystemExit(f"{slug} {lang}: h1 not in the source dictionary: {h1}")
    url = tool_url(slug, lang)
    page = source

    page = sub_once(
        page, r'<html lang="en">',
        f'<html lang="{HTML_LANG[lang]}" data-lang-lock="{lang}">', "html tag")
    page = sub_once(page, r"<title>.*?</title>",
                    f"<title>{esc_attr(title)}</title>", "title", re.S)
    page = sub_once(
        page, r'<meta name="description" content="[^"]*">',
        f'<meta name="description" content="{esc_attr(desc)}">', "meta description")
    page = sub_once(
        page, r'<link rel="canonical"[^>]*>',
        f'<link rel="canonical" href="{url}">', "canonical")
    page = set_hreflang(page, slug)
    # og:/twitter: — title and description follow the language; url, image
    # and locale point at this page.  Alternate locales are dropped: the
    # hreflang cluster already names every language address.
    page = re.sub(r'<meta property="og:locale:alternate" content="[^"]*">\n?', "", page)
    for prop, val in (("og:title", title), ("og:description", desc),
                      ("og:url", url),
                      ("og:image", f"{SITE}/assets/og/ktb-og-{lang}-1200x630.png"),
                      ("og:locale", OG_LOCALE[lang])):
        page = re.sub(
            r'(<meta property="' + prop + r'"(?: id="[^"]*")? content=")[^"]*(">)',
            lambda m, v=val: m.group(1) + esc_attr(v) + m.group(2), page, count=1)
    if 'name="twitter:card"' not in page:  # 836 twitter:card restore
        page = page.replace('<meta property="og:title"',
                            '<meta name="twitter:card" content="summary">\n<meta property="og:title"', 1)
    for name, val in (("twitter:title", title), ("twitter:description", desc)):
        page = re.sub(
            r'(<meta name="' + name + r'" content=")[^"]*(">)',
            lambda m, v=val: m.group(1) + esc_attr(v) + m.group(2), page, count=1)
    # 836: LT city FAQ is EN-only; strip section + its FAQPage JSON-LD
    page = re.sub(r'<section id="lt-city-faq".*?</section>\s*<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>\s*', "", page, flags=re.S)
    page, n = re.subn(r"(<h1[^>]*>).*?(</h1>)",
                      lambda m: m.group(1) + esc_attr(h1) + m.group(2),
                      page, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f"{slug} {lang}: expected exactly one h1, found {n}")
    # Three manual tools repaint the canonical from a hard-coded English
    # base in applyMeta(); point that base at this language page so the
    # rendered canonical still matches the static one.
    page = page.replace(
        f'var base="{tool_url(slug, "en")}";', f'var base="{url}";')
    if slug == "arrival-checklist":
        # 769: the static e-Arrival banner must be in the page language, not
        # the English source text (JA/TW shipped English). Text comes from
        # the page's own EAC dictionary, never re-typed here.
        m = re.search(r'\n' + lang + r':\{h:"([^"]+)",\nb:"([^"]+)"\}', source)
        if not m:
            raise SystemExit(f"arrival-checklist {lang}: EAC banner text not found")
        page = re.sub(
            r'(<section class="eacNote"[^>]*>\s*<b>).*?(</b>\s*<span>).*?(</span>)',
            lambda mm: mm.group(1) + m.group(1) + mm.group(2) + m.group(2) + mm.group(3),
            page, count=1, flags=re.S)
    page = lock_language(page, slug, lang)
    page = fix_json_ld(page, slug, lang, title, desc)
    if slug == "arrival-checklist" and lang == "tw":
        page = inject_tw_next_trip(page)
    page = inject_checked(page, slug, lang)
    # GEO-First P0 #4 (2027-01-02): the static first answer for this language,
    # written from the page's own dictionary (see the P0 #4 block below).
    if slug == "airport-transfer" and lang == "ja":
        page = localize_ja_airport_static(page)
    elif slug == "airport-transfer":
        page = fill_airport_blocks(page, lang)
    elif slug == "arrival-checklist":
        page = fill_arrival_static(page, lang)
    elif slug == "day-route":
        page = fill_day_route_static(page, lang)
    return page


# ── 2027-01-02 (1516 follow-up): Japanese static body for /ja/tools/airport-transfer/ ──
# The shared tool page ships an ENGLISH static body and only repaints it from
# its own dictionary in JS (paint() / build()).  A reader without JS — search
# indexer, AI crawler, curl — therefore saw the Japanese address in English.
# The JA edition's static HTML is now written from that same ja dictionary
# (the very strings the JS paints, so static and rendered copy are identical),
# plus the handful of strings the dictionary never carried (the header note,
# the four source labels, the iframe title) and the Japanese station /
# bus-stop / terminal names.  Default state = myeongdong · T1 · 2 people · day,
# mirrored from build() so the pre-JS paint matches what JS shows afterwards.
# ONLY the ja airport-transfer page is changed: the en/tw/es/cn pages and the
# shared generator's output stay byte-identical (run this script and the ja
# page alone differs for this slug).
JA_AIRPORT_STOP = {
    "Seoul Station": "ソウル駅",
    "Hongik University Station": "弘大入口駅",
    "Myeongdong Station (명동역)": "明洞駅（명동역）",
    "Myeongdong (Haeun Center, 해운센터)": "明洞（ヘウンセンター・해운센터）",
    "Seoul Station (서울역)": "ソウル駅（서울역）",
    "Seoul Station Bus Transfer Center, platform 3 (서울역 환승센터 3번 승강장)":
        "ソウル駅バス乗換センター 3番のりば（서울역 환승센터 3번 승강장）",
    "Hongik University Station (홍대입구역)": "弘大入口駅（홍대입구역）",
    "Gwanghwamun, Koreana Hotel (광화문 코리아나호텔)": "光化門・コリアナホテル（광화문 코리아나호텔）",
    "Gwanghwamun, Four Seasons (광화문 포시즌스)": "光化門・フォーシーズンズ（광화문 포시즌스）",
    "Dongdaemun DDP (동대문 DDP)": "東大門DDP（동대문 DDP）",
    "Dongdaemun Station (동대문역)": "東大門駅（동대문역）",
    "Gangnam / COEX (강남·코엑스)": "江南・COEX（강남·코엑스）",
    "COEX, Samseong Station (코엑스·삼성역)": "COEX・三成駅（코엑스·삼성역）",
    "Gangnam Station (강남역)": "江南駅（강남역）",
    "Jamsil Lotte World (잠실 롯데월드)": "蚕室・ロッテワールド（잠실 롯데월드）",
    "Jamsil Saenae Station (잠실새내역)": "蚕室セネ駅（잠실새내역）",
    "Itaewon 2-dong / Grand Hyatt (이태원2동·그랜드하얏트)":
        "梨泰院2洞・グランドハイアット（이태원2동·그랜드하얏트）",
    "Yeouido, IFC / Conrad (여의도 IFC·콘래드)": "汝矣島・IFC／コンラッド（여의도 IFC·콘래드）",
}

# Strings the tool dictionary never carried.  en = today's English static copy
# (also the fallback when a reader switches this page to tw/cn/es in place);
# ja = the Japanese copy.  The four source links keep their hrefs.
JA_AIRPORT_EXTRA = {
    "ja": {
        "note": "運賃は選んだエリアの目安で、特定のホテル1軒の見積もりではありません。駅やバス停からホテルの入口までの最後の数分は徒歩（運賃なし）で、メーター制タクシーは定額ではなく幅のある金額です。このページは各運営者が公表する2026年の運賃を比べるもので、個別のホテルを検索するものではありません。",
        "src1": "AREX — 直通・一般列車の運賃",
        "src2": "空港リムジン — 運賃表",
        "src3": "ソウル特別市 — タクシー運賃と空港定額運賃",
        "src4": "ソウル市物価情報 — タクシー",
        "embedT": "仁川空港→ホテル 運賃計算 — Korea Travel Bible",
    },
    "en": {
        "note": "The fare is the one for the area you pick, not a quote for one building: the last few minutes from the station or the bus stop to your door are walked, not paid for, and a metered taxi is a range rather than a fixed price. This page compares the operators' published 2026 fares — it does not look up your hotel.",
        "src1": "AREX — Express and all-stop fares",
        "src2": "Airport Limousine — fare table",
        "src3": "Seoul Metropolitan Government — taxi tariff and airport zone fares",
        "src4": "Seoul price information — taxi",
        "embedT": "Incheon Airport to hotel fare calculator — Korea Travel Bible",
    },
}
JA_AIRPORT_SRC = [
    "https://www.airportrailroad.com/train/express/introduce",
    "https://airportlimousine.co.kr/sub/sub02_01.php",
    "https://news.seoul.go.kr/traffic/archives/1659",
    "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200023",
]
AIRPORT_EMBED = "https://koreatravelbible.com/embed/airport-transfer/"


def _airport_js_globals(page: str):
    """Locate / decode `var D={..}, T={..}, META={..};` in the tool page."""
    marker = "var D="
    i = page.find(marker)
    if i < 0:
        raise SystemExit("airport-transfer ja: var D= not found")
    dec = json.JSONDecoder()
    D, k = dec.raw_decode(page, i + len(marker))
    if page[k:k + 4] != ", T=":
        raise SystemExit("airport-transfer ja: expected ', T=' after D")
    T, k2 = dec.raw_decode(page, k + 4)
    if page[k2:k2 + 7] != ", META=":
        raise SystemExit("airport-transfer ja: expected ', META=' after T")
    META, k3 = dec.raw_decode(page, k2 + 7)
    if page[k3:k3 + 1] != ";":
        raise SystemExit("airport-transfer ja: expected ';' after META")
    return i, k, k2, k3, D, T, META


def _ja_sub_once(page: str, old: str, new: str, what: str) -> str:
    n = page.count(old)
    if n != 1:
        raise SystemExit(f"airport-transfer ja: expected exactly one {what}, found {n}")
    return page.replace(old, new, 1)


def _ja_won(v) -> str:
    return "₩" + format(int(round(v)), ",")


def _ja_rep(s: str, o: dict) -> str:
    return re.sub(r"\{(\w+)\}", lambda m: str(o.get(m.group(1), m.group(0))), s)


# ── 2027-01-02 (GEO-First P0 #4): static first answer for the blank result blocks ──
# /tools/airport-transfer/ (en/tw/es), /tools/arrival-checklist/ (5 languages) and
# /tools/day-route/ (5 languages) shipped their result blocks EMPTY in the static
# HTML and filled them only from JS, so a reader that does not run JS (AI crawler,
# curl) saw "— —", "Your answer —" or "0/5".  Each page now carries the same first
# answer in its initial DOM, computed by the very formula its JS uses for the state
# the tool opens on, and the JS repaints it on load exactly as before.  No number is
# typed in here: airport-transfer reads its D / T objects out of the page, and the
# output was compared byte for byte with what the live page's JS paints
# (koreatravelbible.com, 2027-01-02: en/tw/es/ja airport-transfer default state).


def _airport_won(v, lang: str) -> str:
    """The page's won(): en/tw group thousands with ','; es-ES (CLDR,
    minimumGroupingDigits=2) leaves a 4-digit number ungrouped and uses '.' above
    that — 6300 -> ₩6300, 14550 -> ₩14.550, as the browser renders it."""
    v = int(round(v))
    if lang == "es":
        if abs(v) >= 10000:
            return "₩" + format(v, ",").replace(",", ".")
        return "₩" + str(v)
    return "₩" + format(v, ",")


def _airport_rep(s: str, o: dict) -> str:
    return re.sub(r"\{(\w+)\}", lambda m: str(o.get(m.group(1), m.group(0))), s)


def airport_static_blocks(D: dict, T: dict, lang: str, stop_names: dict | None = None) -> dict:
    """What the airport-transfer page's build() paints for myeongdong · T1 · 2 · day."""
    def t(k):
        return (T.get(lang) or {}).get(k) or T["en"].get(k) or ""

    if stop_names is not None:
        for a0 in D["areas"]:
            for name in [a0["arex"]["station"]] + [b["stop"] for b in a0["bus"]]:
                if name not in stop_names:
                    raise SystemExit(f"airport-transfer {lang}: no local name for stop: {name}")

    def stn(name):
        return stop_names[name] if (stop_names is not None and name in stop_names) else name

    def won(v):
        return _airport_won(v, lang)

    a = next(x for x in D["areas"] if x["id"] == "myeongdong")
    n, car_n, T1 = 2, 1, True
    z = a["zone"]
    tx = D["taxi"]
    x = tx["mid"]
    dist = max(0.0, a["km"] * 1000 - x["base_km"] * 1000)
    df = math.ceil(dist / x["per_m"]) * x["per_won"]
    # The page's JS writes Math.round(lo, -3): Math.round takes one argument, so
    # the -3 is ignored and the meter is NOT rounded to ₩1,000 (verified live).
    mlo = x["base"] + df + int(tx["slow_min_low"] * 60 / x["time_sec"]) * x["per_won"]
    mhi = x["base"] + df + int(tx["slow_min_high"] * 60 / x["time_sec"]) * x["per_won"]
    exp_to_station = a["arex"]["station"] == "Seoul Station"
    exp_extra = a["arex"]["extra"] if exp_to_station else D["subway"]["base"]
    exp_extra_min = a["arex"]["extra_min"] if exp_to_station else 20
    exp_fare = D["arex"]["express"]["adult"] + exp_extra
    exp_min = (D["arex"]["express"]["t1_min"] if T1 else D["arex"]["express"]["t2_min"]) + exp_extra_min
    if a["arex"]["station"] == "Hongik University Station":
        all_fare = (D["arex"]["allstop"]["t1_hongdae"] if T1 else D["arex"]["allstop"]["t2_hongdae"]) + a["arex"]["extra"]
        all_min = (47 if T1 else 54) + a["arex"]["extra_min"]
    else:
        all_fare = (D["arex"]["allstop"]["t1_seoul"] if T1 else D["arex"]["allstop"]["t2_seoul"]) + a["arex"]["extra"]
        all_min = (D["arex"]["allstop"]["t1_min"] if T1 else D["arex"]["allstop"]["t2_min"]) + a["arex"]["extra_min"]
    bus = sorted(a["bus"], key=lambda b: (b["fare"], float(b["min"])))[0]

    def plus(p):
        return _airport_rep(t("plusSubway"), {"p": won(p)})

    if exp_to_station:
        exp_door = stn("Seoul Station") + " " + (plus(a["arex"]["extra"]) if a["arex"]["extra"] else " · " + t("noTransfer"))
    else:
        exp_door = stn("Seoul Station") + " " + plus(exp_extra)
    all_door = stn(a["arex"]["station"]) + (plus(a["arex"]["extra"]) if a["arex"]["extra"] else " · " + t("noTransfer"))
    car_door = t("perCar") + (" · " + _airport_rep(t("cars"), {"n": car_n}) if car_n > 1 else "")
    rows = [
        {"id": "exp", "k": "mExp", "ks": "mExpS", "each": exp_fare, "total": exp_fare * n,
         "time": "≈" + str(exp_min) + "′", "door": exp_door},
        {"id": "all", "k": "mAll", "ks": "mAllS", "each": all_fare, "total": all_fare * n,
         "time": "≈" + str(all_min) + "′", "door": all_door},
        {"id": "bus", "k": "mLim", "ks": "mLimS", "each": bus["fare"], "total": bus["fare"] * n,
         "time": "≈" + str(bus["min"]) + "′", "door": stn(bus["stop"]) + " · " + bus["no"]},
        {"id": "fix", "k": "mFix", "ks": "mFixS", "each": tx["zones"][z]["mid"],
         "total": tx["zones"][z]["mid"] * car_n, "time": "≈" + a["drive"] + "′", "door": car_door},
        {"id": "meter", "k": "mMeter", "ks": "mMeterS", "each": None, "total": None,
         "time": "≈" + a["drive"] + "′", "door": car_door},
    ]

    def per_of(r):
        if r["id"] == "meter":
            return (mlo + mhi) / 2 * car_n / n
        if r["id"] == "fix":
            return tx["zones"][z]["mid"] * car_n / n
        return r["total"] / n

    def group_of(r):
        if r["id"] == "meter":
            return won(mlo * car_n) + "–" + won(mhi * car_n)
        if r["id"] == "fix":
            return won(tx["zones"][z]["mid"] * car_n)
        return won(r["total"])

    per = [per_of(r) for r in rows]
    min_per = min(per)
    cards = []
    for i, r in enumerate(rows):
        best_each = per[i] == min_per
        each = won(r["each"]) if r["each"] is not None else won(mlo) + "–" + won(mhi)
        cards.append(
            '<div class="mode' + (" best" if best_each else "") + '">'
            '<div class="top"><div class="nm">'
            + ('<span class="badge">' + t("cheapestEach") + "</span>" if best_each else "")
            + t(r["k"]) + "<small>" + t(r["ks"]) + "</small></div>"
            '<div class="pr">' + each + ("<small>" + t("perCar") + "</small>" if r["id"] == "fix" else "") + "</div></div>"
            '<div class="meta"><span>' + t("thGroup") + ": <b>" + group_of(r) + "</b></span>"
            "<span>" + t("thTime") + ": " + r["time"] + "</span>"
            "<span>" + t("thDoor") + ": " + r["door"] + "</span></div></div>"
        )
    best = rows[per.index(min_per)]
    if best["id"] == "meter":
        big_val = won(mlo) + "–" + won(mhi)
    else:
        big_val = won(best["each"])
    big_name = t(best["k"]) + " · " + t(best["ks"])
    if best["id"] == "fix":
        big_group = won(tx["zones"][z]["mid"] * car_n)
    elif best["id"] == "meter":
        big_group = won(mlo * car_n) + "–" + won(mhi * car_n)
    else:
        big_group = won(best["total"])
    gvals = [((mlo + mhi) / 2 * car_n if r["id"] == "meter" else
              (tx["zones"][z]["mid"] * car_n if r["id"] == "fix" else r["total"])) for r in rows]
    g_idx = 0
    for i in range(1, len(gvals)):
        if gvals[i] < gvals[g_idx]:
            g_idx = i
    bus_kv = "<br>".join(b["no"] + " · " + won(b["fare"]) + " · " + stn(b["stop"]) for b in a["bus"])
    arex_line = stn(a["arex"]["station"]) + (" · " + plus(a["arex"]["extra"]) if a["arex"]["extra"] else " · " + t("noTransfer"))
    taxi_line = _airport_rep(t("taxiZone"), {"z": z, "mid": won(tx["zones"][z]["mid"]),
                                             "dlx": won(tx["zones"][z]["deluxe"]),
                                             "lo": won(mlo), "hi": won(mhi)})
    km = a["km"]
    return {
        "modes": "".join(cards),
        "big_val": big_val,
        "big_name": big_name,
        "big_group": big_group,
        "big_group_name": t(rows[g_idx]["k"]),
        "group_label": t("thGroup") + " · " + _airport_rep(t("paxN"), {"n": n}),
        "area_h": _airport_rep(t("areaH"), {"a": D["names"][a["id"]][lang]}),
        "area_kv": ("<b>" + t("areaBusH") + "</b><span>" + bus_kv + "</span>"
                    + "<b>" + t("areaArexH") + "</b><span>" + arex_line + "</span>"
                    + "<b>" + t("areaTaxiH") + "</b><span>" + taxi_line + "</span>"),
        "area_tip": D["tips"][a["id"]][lang],
        "km": str(int(km)) if float(km).is_integer() else str(km),
    }


AIRPORT_BLOCK_RE = [
    (r'(<div class="v" id="bigVal">)[^<]*(</div>)', "big_val", True),
    (r'(<div class="n" id="bigName">)[^<]*(</div>)', "big_name", True),
    (r'(<span data-i18n="thGroup">)[^<]*(</span>)', "group_label", True),
    (r'(<b id="bigGroup">)[^<]*(</b>)', "big_group", True),
    (r'(<b id="bigGroupName">)[^<]*(</b>)', "big_group_name", True),
    (r'(<h2 id="areaH">)[^<]*(</h2>)', "area_h", True),
    (r'(<div class="kv" id="areaKv">).*?(</div>)', "area_kv", False),
    (r'(<p class="tip" id="areaTip">).*?(</p>)', "area_tip", True),
    (r'(<div class="modes" id="modes">).*?(</div>\s*</section>)', "modes", False),
]


def fill_airport_blocks(page: str, lang: str, stop_names: dict | None = None) -> str:
    """Write the default-state result into the static DOM of an airport-transfer page."""
    _i, _k, _k2, _k3, D, T, _M = _airport_js_globals(page)
    st = airport_static_blocks(D, T, lang, stop_names)
    for pat, key, text in AIRPORT_BLOCK_RE:
        val = html_mod.escape(st[key], quote=False) if text else st[key]
        page, n = re.subn(pat, lambda m, v=val: m.group(1) + v + m.group(2), page, count=1, flags=re.S)
        if n != 1:
            raise SystemExit(f"airport-transfer {lang}: block {key} not found exactly once")
    return page


def localize_ja_airport_static(page: str) -> str:
    """Fill /ja/tools/airport-transfer/'s static body from its own ja dict."""
    i, k, k2, _k3, D, T, _META = _airport_js_globals(page)
    # the #book panel strings live only in the JS add-block; read them there.
    m = re.search(r"ja:\{bookH:'([^']*)',bookP:'([^']*)',book1:'([^']*)',book2:'([^']*)',bookRef:'([^']*)'\}", page)
    if not m:
        raise SystemExit("airport-transfer ja: #book ja strings not found in the add-block")
    ja_extra = dict(JA_AIRPORT_EXTRA["ja"])
    for idx, key in enumerate(("bookH", "bookP", "book1", "book2", "bookRef"), start=1):
        ja_extra[key] = m.group(idx)
    # 1) this page's dictionary gains the strings paint() must know for the
    #    note / source links / iframe title (en is the fallback the page showed
    #    before for tw/cn/es readers who switch in place).
    T["ja"].update(JA_AIRPORT_EXTRA["ja"])
    T["en"].update(JA_AIRPORT_EXTRA["en"])
    for L in ("tw", "cn", "es"):
        if L in T:
            T[L].update(JA_AIRPORT_EXTRA["en"])
    page = page[:k] + ", T=" + json.dumps(T, ensure_ascii=False) + page[k2:]
    ja = dict(T["ja"])
    ja.update(ja_extra)
    _a0 = next(x for x in D["areas"] if x["id"] == "myeongdong")
    _km = _a0["km"]
    km_s = str(int(_km)) if float(_km).is_integer() else str(_km)

    # 2) add the data-i18n hooks the static copy was missing, plus the
    #    Japanese-only labels the JS never touches.
    page = _ja_sub_once(page, '<p class="note" style="', '<p class="note" data-i18n="note" style="', "header note")
    for idx, href in enumerate(JA_AIRPORT_SRC, start=1):
        page = _ja_sub_once(page, f'<a href="{href}" rel="noopener">',
                            f'<a href="{href}" rel="noopener" data-i18n="src{idx}">', f"source link {idx}")
    page = _ja_sub_once(page, '<button type="button" data-t="T1" aria-pressed="true">Incheon T1</button>',
                        '<button type="button" data-t="T1" aria-pressed="true" data-i18n="t1">' + esc_attr(ja["t1"]) + '</button>', "T1 button")
    page = _ja_sub_once(page, '<button type="button" data-t="T2" aria-pressed="false">Incheon T2</button>',
                        '<button type="button" data-t="T2" aria-pressed="false" data-i18n="t2">' + esc_attr(ja["t2"]) + '</button>', "T2 button")
    for aid, nm in D["names"].items():
        old = f'<button type="button" data-a="{aid}">{nm["en"]}</button>'
        if old not in page:
            old = f'<button type="button" data-a="{aid}">{nm["ja"]}</button>'
        new = (f'<button type="button" data-a="{aid}" aria-pressed="'
               + ('true' if aid == "myeongdong" else 'false') + f'">{esc_attr(nm["ja"])}</button>')
        page = _ja_sub_once(page, old, new, f"area button {aid}")
    for old, new in (('aria-label="Language"', 'aria-label="言語"'),
                     ('aria-label="minus"', 'aria-label="人数を減らす"'),
                     ('aria-label="plus"', 'aria-label="人数を増やす"'),
                     ('aria-label="iframe code"', 'aria-label="iframeコード"')):
        page = _ja_sub_once(page, old, new, old)

    # 3) every data-i18n element gets the ja dictionary string the JS paints.
    pat = re.compile(
        r'(?P<open><(?P<tag>[a-zA-Z][a-zA-Z0-9]*)\b[^>]*\bdata-i18n="(?P<key>[A-Za-z0-9]+)"[^>]*>)'
        r'(?P<body>.*?)(?P<close></(?P=tag)>)', re.S)
    hit = []

    def repl(mm):
        key = mm.group("key")
        if key not in ja:
            raise SystemExit(f"airport-transfer ja: no dictionary string for data-i18n={key}")
        val = ja[key]
        if "{km}" in val:
            val = val.replace("{km}", km_s)
        hit.append(key)
        return mm.group("open") + html_mod.escape(val, quote=False) + mm.group("close")

    page, n = pat.subn(repl, page)
    if n < 37:
        raise SystemExit(f"airport-transfer ja: only {n} data-i18n elements matched")

    # 4) the blocks build() fills: default state, identical to the JS paint — the
    #    shared generic fill (same one the en/tw/es pages use), with the Japanese
    #    station / bus-stop names.
    page = fill_airport_blocks(page, "ja", stop_names=JA_AIRPORT_STOP)
    embed = ('<iframe src="' + AIRPORT_EMBED + "?area=" + _a0["id"] + '&lang=ja"'
             ' width="100%" height="380" style="border:0;max-width:560px" title="'
             + ja["embedT"] + '" loading="lazy"></iframe>')
    page = re.sub(r'(<textarea id="embedCode"[^>]*>)&lt;iframe.*?&lt;/iframe&gt;(</textarea>)',
                  lambda mm: mm.group(1) + html_mod.escape(embed, quote=False) + mm.group(2),
                  page, count=1, flags=re.S)
    if html_mod.escape(embed, quote=False) not in page:
        raise SystemExit("airport-transfer ja: embed textarea not replaced")

    # 5) JS: station / bus-stop names in Japanese, and the iframe title from
    #    the dictionary (so the screen matches the static copy).
    page = _ja_sub_once(page, "function build(){",
                        "var JA_STOP=" + json.dumps(JA_AIRPORT_STOP, ensure_ascii=False) + ";"
                        "function stopName(s){return lang===\"ja\"&&JA_STOP[s]?JA_STOP[s]:s;}\n"
                        "function build(){", "build() head")
    page = _ja_sub_once(page, 'door:"Seoul Station "+(expToStation',
                        'door:stopName("Seoul Station")+(expToStation', "exp door")
    page = _ja_sub_once(page, 'door:a.arex.station+(a.arex.extra',
                        'door:stopName(a.arex.station)+(a.arex.extra', "all-stop door")
    page = _ja_sub_once(page, 'door:bus.stop+" · "+bus.no',
                        'door:stopName(bus.stop)+" · "+bus.no', "bus door")
    page = _ja_sub_once(page, 'return b.no+" · "+won(b.fare)+" · "+b.stop;',
                        'return b.no+" · "+won(b.fare)+" · "+stopName(b.stop);', "area bus stop")
    page = _ja_sub_once(page, "'</b><span>'+a.arex.station+(a.arex.extra?",
                        "'</b><span>'+stopName(a.arex.station)+(a.arex.extra?", "area AREX station")
    page = _ja_sub_once(page,
                        ' title="Incheon Airport to hotel fare calculator — Korea Travel Bible" loading="lazy"></iframe>\';',
                        ' title="\'+t("embedT")+\'" loading="lazy"></iframe>\';', "embed title")
    return page


def _js_brace_block(src: str, i: int) -> str:
    """The {...} literal starting at src[i] == '{' (string literals respected)."""
    depth, j, quote, esc = 0, i, None, False
    while j < len(src):
        c = src[j]
        if quote:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == quote:
                quote = None
        else:
            if c in "\"'`":
                quote = c
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    return src[i:j + 1]
        j += 1
    raise SystemExit("unbalanced JS object literal")


def _js_lang_blocks(src: str, start: int) -> dict:
    """Split the {en:{…}, ja:{…}, …} object at src[start] into lang -> block text."""
    text = _js_brace_block(src, start)
    out = {}
    i = 1
    key_re = re.compile(r'["\']?([A-Za-z]{2})["\']?\s*:\s*\{')
    while i < len(text) - 1:
        m = key_re.match(text, i)
        if not m:
            i += 1
            continue
        b = _js_brace_block(text, m.end() - 1)
        out[m.group(1)] = b
        i = m.end() - 1 + len(b)
        while i < len(text) and text[i] in " ,\n\t":
            i += 1
    return out


def _js_str_keys(block: str) -> dict:
    out = {}
    for m in re.finditer(r'([A-Za-z0-9_]+)\s*:\s*"((?:[^"\\]|\\.)*)"', block):
        try:
            out[m.group(1)] = json.loads('"' + m.group(2) + '"')
        except json.JSONDecodeError:
            out[m.group(1)] = m.group(2)
    return out


# arrival-checklist: the static answer card is a worked example — the strings the
# page's own paintVerdict() writes for a Japanese passport, adult, landing on
# 15 Mar 2027 (after the e-Arrival portal reopens on 25 Jan 2027, inside the
# K-ETA exemption to 31 Dec 2027): tagOk · vdHok · "from 12 March 2027 (3 days
# before)".  JS repaints the card on load, so the tool behaves as before.
ARRIVAL_EXAMPLE_NOTE = {"en": "example", "es": "ejemplo", "cn": "示例", "tw": "範例", "ja": "例"}
ARRIVAL_EXAMPLE_DATES = {
    "en": ("15 March 2027", "12 March 2027"),
    "es": ("15 de marzo de 2027", "12 de marzo de 2027"),
    "cn": ("2027年3月15日", "2027年3月12日"),
    "tw": ("2027年3月15日", "2027年3月12日"),
    "ja": ("2027年3月15日", "2027年3月12日"),
}


def fill_arrival_static(page: str, lang: str) -> str:
    """Write the worked example answer into the arrival-checklist result card."""
    vd_i = page.find("var VD=")
    t_i = page.find("var T=")
    if vd_i < 0 or t_i < 0:
        raise SystemExit("arrival-checklist: var VD= / var T= not found")
    vd = _js_str_keys(_js_lang_blocks(page, page.find("{", vd_i))[lang])
    tt = _js_str_keys(_js_lang_blocks(page, page.find("{", t_i))[lang])
    note = ARRIVAL_EXAMPLE_NOTE[lang]
    passport = tt["optJP"] + (" (" + note + ")" if lang in ("en", "es") else "（" + note + "）")
    d_arr, d_d3 = ARRIVAL_EXAMPLE_DATES[lang]
    values = {
        "vdTag": (r'(<span class="ds-vd-tag" id="vdTag">)[^<]*(</span>)', vd["tagOk"]),
        "vdH": (r'(<p class="ds-vd-h" id="vdH">)[^<]*(</p>)', vd["vdHok"]),
        "vdPassport": (r'(<span id="vdPassport">)[^<]*(</span>)', passport),
        "vdArrive": (r'(<span id="vdArrive">)[^<]*(</span>)', d_arr),
        "vdEarr": (r'(<span id="vdEarr">)[^<]*(</span>)', vd["vdEarrD3"].replace("{d}", d_d3)),
    }
    for key, (pat, text) in values.items():
        val = html_mod.escape(text, quote=False)
        page, n = re.subn(pat, lambda m, v=val: m.group(1) + v + m.group(2), page, count=1)
        if n != 1:
            raise SystemExit(f"arrival-checklist {lang}: {key} not replaced exactly once")
    return page


# day-route: the static example is the "First day" preset route (p1 = namdaemun ·
# myeongdong · namsan, stay myeongdong) exactly as the live planner renders it —
# read from the live page on 2027-01-02: 3 stops · 39 min moving, Myeongdong
# (start) -> Namdaemun Market (01A, 11 min) -> N Seoul Tower (01A/402, 14 min)
# -> back to Myeongdong (01A/01B, 14 min).  The total is the sum of the three
# legs and the places are the anchors of tools/day-route/route-data.js.
DAY_ROUTE_ANCHORS = {"start": "myeongdong", "a": "namdaemun", "b": "namsan", "stay": "myeongdong"}
DAY_ROUTE_LEGS = [("a", "01A", 11), ("b", "01A/402", 14)]
DAY_ROUTE_HOME = ("01A/01B", 14)
DAY_ROUTE_TOTAL = 39
DAY_ROUTE_TITLE = {
    "en": "Example route — First day",
    "ja": "モデルコース例 — 初日",
    "tw": "範例路線 — 第一天",
    "cn": "示例路线 — 第一天",
    "es": "Ruta de ejemplo — Primer día",
}
DAY_ROUTE_CSS = (
    "#staticRoute{background:#fff;border:1px solid var(--line);border-radius:14px;"
    "padding:13px 14px;margin:0 0 14px;font-size:14px;line-height:1.55}"
    "#staticRoute h2{font-size:15px;margin:0 0 6px}"
    "#staticRoute .sx-sum{display:flex;gap:8px;align-items:baseline;flex-wrap:wrap;margin:0 0 8px}"
    "#staticRoute .sx-sum b{font-size:15px}"
    "#staticRoute .sx-sum small{color:#7a6f60;font-weight:600;font-size:12px}"
    "#staticRoute ol{margin:0;padding-left:20px}"
    "#staticRoute li{margin:3px 0}"
    "#staticRoute li small{color:#5c5348}"
    "#staticRoute .sx-foot{margin:8px 0 0;font-size:12px;color:#7a6f60}"
)


def _day_route_anchor_names() -> dict:
    """Anchor names (n) straight from tools/day-route/route-data.js."""
    f = ROOT / "tools" / "day-route" / "route-data.js"
    raw = f.read_text(encoding="utf-8")
    k = raw.find("window.KTB_ROUTE=")
    if k < 0:
        raise SystemExit("day-route: window.KTB_ROUTE not found in route-data.js")
    data = json.loads(raw[k + len("window.KTB_ROUTE="):].strip().rstrip(";"))
    return {a["id"]: a["n"] for a in data["anchors"]}


def fill_day_route_static(page: str, lang: str) -> str:
    """Add the static example route (First day preset) after the #empty box."""
    if 'id="staticRoute"' in page:
        return page
    t_i = page.find("var T = {")
    if t_i < 0:
        raise SystemExit("day-route: var T = { not found")
    blocks = _js_lang_blocks(page, page.find("{", t_i))
    T = _js_str_keys(blocks["en"])
    Tl = _js_str_keys(blocks.get(lang) or "{}")

    def t(k):
        return Tl.get(k) or T.get(k) or ""

    def rep(s, o):
        return re.sub(r"\{(\w+)\}", lambda m: str(o.get(m.group(1), m.group(0))), s)

    def dur(m):
        if lang == "ja":
            return str(m) + "分"
        if lang == "tw":
            return str(m) + "分"
        if lang == "cn":
            return str(m) + "分钟"
        return str(m) + " min"

    names = _day_route_anchor_names()

    def nm(aid):
        n = names[aid]
        return n.get(lang) or n.get("en") or aid

    ex = DAY_ROUTE_ANCHORS
    total = sum(x[2] for x in DAY_ROUTE_LEGS) + DAY_ROUTE_HOME[1]
    if total != DAY_ROUTE_TOTAL:
        raise SystemExit("day-route: example legs no longer sum to the recorded total")
    sumline = rep(t("sum"), {"n": len(DAY_ROUTE_LEGS) + 1, "t": dur(total)})
    steps = ['<li><b>%s</b> <small>— %s</small></li>' % (html_mod.escape(nm(ex["start"]), quote=False),
                                                        html_mod.escape(t("start"), quote=False))]
    for key, bus, mins in DAY_ROUTE_LEGS:
        steps.append('<li><b>%s</b> <small>— 🚌 %s · %s</small></li>'
                     % (html_mod.escape(nm(ex[key]), quote=False), bus, dur(mins)))
    steps.append('<li><b>%s</b> <small>— 🚌 %s · %s · %s</small></li>'
                 % (html_mod.escape(rep(t("home"), {"name": nm(ex["stay"])}), quote=False),
                    DAY_ROUTE_HOME[0], dur(DAY_ROUTE_HOME[1]),
                    html_mod.escape(t("lastTrainLbl"), quote=False)))
    block = (
        '<style id="static-ex-css">' + DAY_ROUTE_CSS + '</style>\n'
        '<section id="staticRoute" aria-label="' + html_mod.escape(DAY_ROUTE_TITLE[lang], quote=True) + '">\n'
        '  <h2>' + html_mod.escape(DAY_ROUTE_TITLE[lang], quote=False) + '</h2>\n'
        '  <p class="sx-sum"><b>' + html_mod.escape(sumline, quote=False) + '</b> <small>'
        + html_mod.escape(t("sumSub"), quote=False) + '</small></p>\n'
        '  <ol>\n    ' + "\n    ".join(steps) + '\n  </ol>\n'
        '  <p class="sx-foot">' + html_mod.escape(t("note"), quote=False).replace("{date}", "2026-12-22")
        + '</p>\n'
        '</section>\n\n'
    )
    anchor = '  <section id="result" hidden>'
    if page.count(anchor) != 1:
        raise SystemExit("day-route: #result anchor found %d times" % page.count(anchor))
    return page.replace(anchor, '  ' + block + anchor, 1)


# ── Creatrip teardown pilot (2027-01-01): 「下次再來韓國卡」 — the 351-day return hook ──
# TW arrival-checklist only. A localStorage-only "didn't get to do this time"
# bucket list plus a client-side .ics reminder (Blob, text/calendar) set 10
# months from today. Zero sign-up, zero upload, zero PII: everything stays in
# the browser. Injected here (not only in the committed HTML) so any later
# regeneration of the TW page keeps the block; the English source stays as is.
TW_NEXT_TRIP_CARD = r'''<!-- 下次再來韓國卡（Creatrip teardown pilot, 2027-01-01）— 只在這一台手機的瀏覽器
     （localStorage）儲存：不上傳、不用註冊、不收個資。.ics 提醒由瀏覽器即時產生。 -->
<style>
#ntcCard{max-width:100%;background:#fff;border:1.5px solid #cfe3d6;border-radius:16px;padding:14px 14px 12px;margin:26px 0 10px;color:#2b2620;line-height:1.55;overflow-wrap:anywhere}
#ntcCard *{box-sizing:border-box}
#ntcCard .ntc-k{margin:0 0 4px;font-size:12px;font-weight:800;letter-spacing:.04em;color:#14563a}
#ntcCard h2{margin:0 0 6px;font-size:19px;line-height:1.3;color:#2b2620}
#ntcCard .ntc-lead{margin:0 0 10px;font-size:14px;color:#5c5348}
#ntcCard .ntc-cap{margin:10px 0 6px;font-size:12.5px;font-weight:700;color:#2b2620}
#ntcCard .ntc-tags{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}
#ntcCard .ntc-tags button{appearance:none;-webkit-appearance:none;border:1.5px solid #b9d3c2;background:#f3f8f4;color:#14563a;font-size:13px;font-weight:700;border-radius:999px;padding:7px 11px;line-height:1.25;cursor:pointer;font-family:inherit}
#ntcCard .ntc-tags button:active{background:#dcebe2}
#ntcCard .ntc-row{display:flex;gap:6px;margin:0 0 4px}
#ntcCard #ntcInput{flex:1 1 auto;min-width:0;font-size:14px;font-family:inherit;padding:9px 10px;border:1.5px solid #d8cdbb;border-radius:10px;background:#fff;color:#2b2620}
#ntcCard #ntcAdd{flex:0 0 auto;appearance:none;-webkit-appearance:none;border:0;background:#14563a;color:#fff;font-size:14px;font-weight:800;padding:9px 14px;border-radius:10px;cursor:pointer;font-family:inherit}
#ntcCard .ntc-msg{min-height:18px;margin:2px 0 4px;font-size:12.5px;font-weight:700;color:#14563a}
#ntcCard .ntc-empty{margin:4px 0 8px;font-size:13px;color:#5c5348}
#ntcCard .ntc-list{list-style:none;margin:4px 0 8px;padding:0;display:flex;flex-direction:column;gap:6px}
#ntcCard .ntc-list li{display:flex;align-items:center;gap:8px;background:#f8f4ec;border:1px solid #e6dccb;border-radius:10px;padding:8px 10px;font-size:14px;color:#2b2620}
#ntcCard .ntc-list li span{flex:1 1 auto;min-width:0;overflow-wrap:anywhere}
#ntcCard .ntc-list li button{flex:0 0 auto;appearance:none;-webkit-appearance:none;border:1px solid #d8b6a6;background:#fff;color:#a23b1e;font-size:12px;font-weight:700;border-radius:8px;padding:5px 8px;cursor:pointer;font-family:inherit}
#ntcCard .ntc-actions{display:flex;flex-direction:column;gap:8px;margin:6px 0 6px}
#ntcCard #ntcIcs{appearance:none;-webkit-appearance:none;width:100%;border:0;background:#14563a;color:#fff;font-size:15px;font-weight:800;border-radius:12px;padding:12px 12px;cursor:pointer;font-family:inherit;line-height:1.3}
#ntcCard .ntc-link{display:block;text-align:center;font-size:13.5px;font-weight:700;color:#14563a;text-decoration:underline;text-underline-offset:2px;padding:4px 0}
#ntcCard .ntc-note{margin:4px 0 0;font-size:11.5px;color:#5c5348}
@media(max-width:360px){#ntcCard{padding:12px 11px 10px}#ntcCard h2{font-size:17.5px}}
</style>
<section id="ntcCard" aria-labelledby="ntcTitle">
  <p class="ntc-k">下次再來韓國卡</p>
  <h2 id="ntcTitle">這次沒玩到的，10 個月後再提醒你</h2>
  <p class="ntc-lead">把這次沒吃、沒去、沒買的記在這裡。只存在這台手機的瀏覽器（localStorage），不上傳、不用註冊、不收個資。</p>
  <p class="ntc-cap">點一個加入，或自己寫一句（最多 30 字）</p>
  <div class="ntc-tags" id="ntcTags" role="group" aria-label="快速加入">
    <button type="button" data-t="沒去成的咖啡廳">沒去成的咖啡廳</button>
    <button type="button" data-t="想吃的餐廳">想吃的餐廳</button>
    <button type="button" data-t="想去的海邊">想去的海邊</button>
    <button type="button" data-t="想爬的山">想爬的山</button>
    <button type="button" data-t="想看的夜景">想看的夜景</button>
    <button type="button" data-t="想逛的市場">想逛的市場</button>
    <button type="button" data-t="想去的宮殿">想去的宮殿</button>
    <button type="button" data-t="想買的化妝品">想買的化妝品</button>
    <button type="button" data-t="想泡的汗蒸幕">想泡的汗蒸幕</button>
    <button type="button" data-t="想吃的路邊攤">想吃的路邊攤</button>
  </div>
  <div class="ntc-row">
    <input id="ntcInput" type="text" maxlength="30" autocomplete="off" enterkeyhint="done" placeholder="例：聖水洞那家麵包店" aria-label="自己寫一句">
    <button type="button" id="ntcAdd">加入</button>
  </div>
  <p class="ntc-msg" id="ntcMsg" role="status" aria-live="polite"></p>
  <p class="ntc-empty" id="ntcEmpty">清單還是空的 — 點上面的標籤，或自己寫一句。</p>
  <ul class="ntc-list" id="ntcList" aria-label="下次再來清單"></ul>
  <div class="ntc-actions">
    <button type="button" id="ntcIcs">下載 10 個月後的提醒（.ics）</button>
    <a class="ntc-link" href="/tw/open-today/">先看今天哪些景點有開 →</a>
  </div>
  <p class="ntc-note">日曆提醒：下載日起 10 個月後的上午 9:00，內容是「規劃下一趟韓國旅行 — 出發前看今天哪些景點有開：koreatravelbible.com/tw/open-today/」。.ics 檔只在你的瀏覽器產生。</p>
</section>
<script>
(function(){
"use strict";
var KEY="ktb_tw_next_trip_v1",MAX=20;
var list=[],memOnly=false;
var elList=document.getElementById("ntcList"),elEmpty=document.getElementById("ntcEmpty"),
    elMsg=document.getElementById("ntcMsg"),elIn=document.getElementById("ntcInput");
if(!elList||!elIn)return;
function load(){try{var r=localStorage.getItem(KEY);var a=r?JSON.parse(r):[];return (a&&a.length)?a:[]}catch(e){memOnly=true;return[]}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(list))}catch(e){memOnly=true}}
function say(t){if(elMsg)elMsg.textContent=t||""}
function pad2(n){return (n<10?"0":"")+n}
function escIcs(s){return String(s).replace(/\\/g,"\\\\").replace(/;/g,"\\;").replace(/,/g,"\\,").replace(/\r?\n/g,"\\n")}
function render(){
  elList.innerHTML="";
  for(var i=0;i<list.length;i++){
    var li=document.createElement("li"),sp=document.createElement("span"),b=document.createElement("button");
    sp.textContent=list[i];b.type="button";b.textContent="刪除";
    b.setAttribute("aria-label","刪除 "+list[i]);
    (function(idx){b.addEventListener("click",function(){list.splice(idx,1);save();render();say("已刪除");});})(i);
    li.appendChild(sp);li.appendChild(b);elList.appendChild(li);
  }
  if(elEmpty)elEmpty.hidden=list.length>0;
}
function add(t){
  t=String(t||"").replace(/\s+/g," ").trim();
  if(!t){say("先寫一句或點上面的標籤");return}
  if(t.length>30)t=t.slice(0,30);
  if(list.indexOf(t)>=0){say("清單裡已經有了");return}
  if(list.length>=MAX){say("最多 "+MAX+" 項 — 先刪掉一項");return}
  list.push(t);save();render();say("已加入："+t);
}
list=load();render();
if(memOnly)say("此瀏覽器不允許本機儲存 — 清單只能暫存，重新整理後會清空");
var tg=document.getElementById("ntcTags");
if(tg)tg.addEventListener("click",function(ev){var b=ev.target.closest?ev.target.closest("button"):null;if(b&&b.getAttribute("data-t"))add(b.getAttribute("data-t"));});
var addBtn=document.getElementById("ntcAdd");
if(addBtn)addBtn.addEventListener("click",function(){add(elIn.value);elIn.value="";});
elIn.addEventListener("keydown",function(ev){if(ev.key==="Enter"){ev.preventDefault();add(elIn.value);elIn.value="";}});
function nextDate(){
  var n=new Date();
  var t=new Date(n.getFullYear(),n.getMonth()+10,n.getDate());
  return {y:t.getFullYear(),m:t.getMonth()+1,d:t.getDate()};
}
function utcStamp(n){
  return n.getUTCFullYear()+pad2(n.getUTCMonth()+1)+pad2(n.getUTCDate())+"T"+pad2(n.getUTCHours())+pad2(n.getUTCMinutes())+pad2(n.getUTCSeconds())+"Z";
}
var icsBtn=document.getElementById("ntcIcs");
if(icsBtn)icsBtn.addEventListener("click",function(){
  var t=nextDate(),ds=""+t.y+pad2(t.m)+pad2(t.d);
  var title="下次再來韓國：規劃下一趟旅行";
  var url="https://koreatravelbible.com/tw/open-today/";
  var desc="規劃下一趟韓國旅行 — 出發前看今天哪些景點有開："+url;
  if(list.length){desc+="\n\n這次記下的清單：\n"+list.map(function(x){return "・"+x}).join("\n");}
  var lines=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//Korea Travel Bible//next korea trip//ZH-TW",
    "CALSCALE:GREGORIAN","METHOD:PUBLISH","X-WR-CALNAME:下次再來韓國",
    "BEGIN:VEVENT",
    "UID:ktb-next-korea-"+ds+"@koreatravelbible.com",
    "DTSTAMP:"+utcStamp(new Date()),
    "DTSTART:"+ds+"T090000","DTEND:"+ds+"T093000",
    "SUMMARY:"+escIcs(title),"DESCRIPTION:"+escIcs(desc),"URL:"+escIcs(url),
    "TRANSP:TRANSPARENT",
    "BEGIN:VALARM","TRIGGER:PT0S","ACTION:DISPLAY","DESCRIPTION:"+escIcs(title),"END:VALARM",
    "END:VEVENT","END:VCALENDAR",""];
  var txt=lines.join("\r\n");
  try{
    var blob=new Blob([txt],{type:"text/calendar;charset=utf-8"});
    var a=document.createElement("a");
    a.href=URL.createObjectURL(blob);a.download="ktb-next-korea-"+ds+".ics";a.rel="noopener";
    document.body.appendChild(a);a.click();
    setTimeout(function(){URL.revokeObjectURL(a.href);if(a.parentNode)a.parentNode.removeChild(a);},4000);
    say("已下載提醒（"+t.y+"-"+pad2(t.m)+"-"+pad2(t.d)+" 上午 9:00）— 用日曆 App 打開即可加入");
    if(window.gtag){try{gtag("event","next_trip_ics",{item_id:"tw-next-korea-card",items_count:list.length});}catch(e){}}
  }catch(e){say("這個瀏覽器不支援下載 — 請用 Chrome 或 Safari 再試一次");}
});
})();
</script>
'''


def inject_tw_next_trip(page: str) -> str:
    """Insert the TW-only 「下次再來韓國卡」 bottom block before the in-main <footer>."""
    if 'id="ntcCard"' in page:
        return page
    anchor = '  <footer>\n    <div class="links">'
    if page.count(anchor) != 1:
        raise SystemExit(
            f"arrival-checklist tw: next-trip card anchor found {page.count(anchor)} times"
        )
    return page.replace(anchor, TW_NEXT_TRIP_CARD + anchor, 1)


# ---------------------------------------------------------------- sitemap

URL_BLOCK = re.compile(r"\n  <url>\n(.*?)\n  </url>\n", re.S)


def sitemap_entry(slug: str, lang: str, lastmod: str, freq: str, prio: str) -> str:
    lines = [
        "  <url>",
        f"    <loc>{tool_url(slug, lang)}</loc>",
        f"    <lastmod>{lastmod}</lastmod>",
        f"    <changefreq>{freq}</changefreq>",
        f"    <priority>{prio}</priority>",
    ]
    lines += [
        f'    <xhtml:link rel="alternate" hreflang="{hl}" href="{u}"/>'
        for hl, u in cluster(slug)
    ]
    lines.append("  </url>")
    return "\n" + "\n".join(lines) + "\n"


def update_sitemap(text: str) -> str:
    """Give each tool cluster its four sitemap entries (en + ja/tw/es)."""
    for slug in TOOLS:
        en_loc = tool_url(slug, "en")
        # Drop any existing entries for this cluster, remembering the
        # English entry's lastmod/frequency/priority and its position.
        kept, meta, anchor = [], None, None
        pos = 0
        for m in URL_BLOCK.finditer(text):
            kept.append(text[pos:m.start()])
            pos = m.end()
            block = m.group(0)
            loc = re.search(r"<loc>([^<]+)</loc>", block).group(1)
            if loc in {tool_url(slug, l) for l in ("en", "ja", "tw", "es")}:
                if loc == en_loc:
                    meta = (
                        re.search(r"<lastmod>([^<]+)</lastmod>", block).group(1),
                        re.search(r"<changefreq>([^<]+)</changefreq>", block).group(1),
                        re.search(r"<priority>([^<]+)</priority>", block).group(1),
                    )
                    anchor = len(kept)  # insert where the English entry sat
                continue
            kept.append(block)
        kept.append(text[pos:])
        if meta is None or anchor is None:
            raise SystemExit(f"sitemap: no English entry for {slug}")
        lastmod, freq, prio = meta
        entries = sitemap_entry(slug, "en", lastmod, freq, prio) + "".join(
            sitemap_entry(slug, lang, TODAY, freq, prio) for lang in LANGS
        )
        kept.insert(anchor, entries)
        text = "".join(kept)
    return text


# ------------------------------------------------------------------- main

# 2026-12-26 (828 report): the live assets/ktb-analytics.js carries the Microsoft
# Clarity loader (project zz01yoxh4v, global edition only, CN host and /cn/ path
# excluded, inputs kept masked).  This script never writes that asset, but a
# regenerated tree must not go out with a Clarity-less copy of it, so fail fast.
CLARITY_ASSET = ROOT / "assets" / "ktb-analytics.js"
CLARITY_PIECES = ("zz01yoxh4v", "data-clarity-mask", "location.hostname.indexOf('cn.') !== 0")


def check_clarity_asset() -> None:
    text = CLARITY_ASSET.read_text(encoding="utf-8") if CLARITY_ASSET.is_file() else ""
    missing = [piece for piece in CLARITY_PIECES if piece not in text]
    if missing:
        raise SystemExit(
            "assets/ktb-analytics.js lost the live Clarity loader pieces: " + ", ".join(missing)
        )


def planned() -> dict[Path, str]:
    check_clarity_asset()
    out: dict[Path, str] = {}
    for slug in TOOLS:
        en_path = ROOT / "tools" / slug / "index.html"
        source = en_path.read_text(encoding="utf-8")
        for lang in LANGS:
            out[ROOT / lang / "tools" / slug / "index.html"] = build_lang_page(
                source, slug, lang)
        en_page = inject_date_modified(set_hreflang(source, slug), slug)
        if slug == "airport-transfer":
            en_page = fill_airport_blocks(en_page, "en")
        elif slug == "arrival-checklist":
            en_page = fill_arrival_static(en_page, "en")
        elif slug == "day-route":
            en_page = fill_day_route_static(en_page, "en")
        out[en_path] = inject_checked(en_page, slug, "en")
        if slug in CN_MIRRORS:
            cn_path = ROOT / "cn" / slug / "index.html"
            out[cn_path] = set_hreflang(cn_path.read_text(encoding="utf-8"), slug)
        if slug in CN_TOOL_PATHS:
            out[ROOT / "cn" / "tools" / slug / "index.html"] = build_cn_page(source, slug)
    sm_path = ROOT / "sitemap.xml"
    out[sm_path] = update_sitemap(sm_path.read_text(encoding="utf-8"))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="exit 1 and list files that would change; write nothing")
    ap.add_argument("--only-cn", action="store_true",
                    help="write only the zh-Hans cn/tools/<slug>/ pages (leave ja/tw/es/en and sitemap alone)")
    ap.add_argument("--slugs", default="",
                    help="comma-separated tool slugs to rebuild (default: all nine + sitemap); "
                         "with --slugs the sitemap is left alone (stamp it with scripts/sitemap_stamp.py)")
    args = ap.parse_args()
    cn_prefix = (ROOT / "cn" / "tools").as_posix() + "/"
    only = {s.strip() for s in args.slugs.split(",") if s.strip()}
    changed = []
    for path, content in planned().items():
        if args.only_cn and not path.as_posix().startswith(cn_prefix):
            continue
        if only:
            parts = path.relative_to(ROOT).as_posix().split("/")
            if (len(parts) < 3 or parts[-1] != "index.html" or "tools" not in parts
                    or parts[parts.index("tools") + 1] not in only):
                continue
        old = path.read_text(encoding="utf-8") if path.exists() else None
        if old == content:
            continue
        changed.append(path.relative_to(ROOT).as_posix())
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    verb = "would change" if args.check else "changed"
    for rel in changed:
        print(f"{verb}: {rel}")
    print(f"{len(changed)} file(s) {verb}")
    return 1 if (args.check and changed) else 0


if __name__ == "__main__":
    sys.exit(main())
