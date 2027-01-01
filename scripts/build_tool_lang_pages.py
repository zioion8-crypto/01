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

Usage:  python3 scripts/build_tool_lang_pages.py [--check]
  --check  build in memory, exit 1 and list files that would change.
"""
from __future__ import annotations

import argparse
import html as html_mod
import json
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
    return page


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
    args = ap.parse_args()
    cn_prefix = (ROOT / "cn" / "tools").as_posix() + "/"
    changed = []
    for path, content in planned().items():
        if args.only_cn and not path.as_posix().startswith(cn_prefix):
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
