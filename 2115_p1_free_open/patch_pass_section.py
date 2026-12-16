#!/usr/bin/env python3
"""2026-12-14 P1 (#111224) — the #ktb-pass anchor becomes the free-access section.

Seven home pages and twelve place-list/thanks pages carried empty pass mounts
(picker, trial form, 24h banner, pass-gated .kml card). All of that is replaced by
one static section in the page's language:

  * "109 places · 39 lines · every tool — all free" with the honest check rhythm
    (101 daily + 8 weekly) and no price anywhere;
  * the 109-pin map file as a plain <a download> to a file in this tree, so one tap
    saves it with no token, no email and no Worker round-trip;
  * three links to the free list, the 39 lines and the tools.

A static block, not a script: the Simplified Chinese pages stay script-free and the
section survives a blocked-JS browser.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

KML_FILE = "/free/Korea_Local_Guide_Spots_109.kml"

T = {
 "en": {
  "h2": "109 places, 39 Korean lines, every tool — all free",
  "lede": "Seoul, Busan and Jeju: all 109 places open in full — hours, prices, the queue, the photo spot and how to pay. No pass, no sign-up, no payment.",
  "note": "109 of 109 verified — 101 re-checked daily, the other 8 street-level anchors weekly (last 14 Dec 2026).",
  "kmlT": "🗺️ The map file with all 109 pins",
  "kmlB": "One file: every place with its hours, the Korean name and both map links. Import it into Google Maps (My Maps) or Google Earth and the pins sit on the map on your phone.",
  "kmlBtn": "Download the 109-pin map file (.kml)",
  "kmlN": "Apple Maps cannot open .kml — use Google Maps or a KML viewer. Free to download; please do not repost it as your own.",
  "l1": "All 109 places ↗", "l2": "The 39 Korean lines ↗", "l3": "Every free tool ↗",
 },
 "ja": {
  "h2": "109か所・韓国語39フレーズ・全ツール——すべて無料",
  "lede": "ソウル・釜山・済州の109か所すべてが記事まで開きます — 営業時間・料金・行列・写真スポット・支払い方。パスも登録も支払いもありません。",
  "note": "109か所すべて確認済み — 101か所は毎日、残り8か所の路上アンカーは毎週（最終 2026-12-14）。",
  "kmlT": "🗺️ 109ピンの地図ファイル",
  "kmlB": "109か所ぶんの営業時間・韓国語名・2つの地図リンクを1ファイルに。Googleマップ（マイマップ）かGoogle Earthに読み込めば、スマホの地図にピンが残ります。",
  "kmlBtn": "109ピンの地図ファイル（.kml）を無料ダウンロード",
  "kmlN": "Appleマップは.kmlを開けません（GoogleマップかKMLビューアで）。無料でダウンロードできます。再配布はご遠慮ください。",
  "l1": "109か所すべて ↗", "l2": "韓国語39フレーズ ↗", "l3": "無料ツール一覧 ↗",
 },
 "tw": {
  "h2": "109 處地點、39 句韓語、全部工具——完全免費",
  "lede": "首爾、釜山、濟州的 109 處全部開到完整條目 — 營業時間、價格、排隊、拍照點、怎麼付錢。免通行證、免註冊、免付費。",
  "note": "109 處全部查核完成 — 101 處每日、其餘 8 處街邊點位每週（最後 2026-12-14）。",
  "kmlT": "🗺️ 109 釘點地圖檔",
  "kmlB": "109 處的營業時間、韓文名與兩個地圖連結都在一個檔案裡。匯入 Google 地圖（我的地圖）或 Google Earth，手機地圖上就有這些釘點。",
  "kmlBtn": "免費下載 109 釘點地圖檔（.kml）",
  "kmlN": "Apple 地圖不能開 .kml（請用 Google 地圖或 KML 檢視器）。免費下載，請不要當成自己的內容轉貼。",
  "l1": "109 處全部 ↗", "l2": "39 句韓語 ↗", "l3": "全部免費工具 ↗",
 },
 "cn": {
  "h2": "109 处地点、39 句韩语、全部工具——完全免费",
  "lede": "首尔、釜山、济州的 109 处全部开到完整条目 — 营业时间、价格、排队、拍照点、怎么付钱。免通行证、免注册、免付费。",
  "note": "109 处全部核验完成 — 101 处每日、其余 8 处街边点位每周（最后 2026-12-14）。",
  "kmlT": "🗺️ 109 钉点地图文件",
  "kmlB": "109 处的营业时间、韩文名和两个地图链接都在一个文件里。导入 Google 地图（我的地图）或 Google Earth，手机地图上就有这些钉点。",
  "kmlBtn": "免费下载 109 钉点地图文件（.kml）",
  "kmlN": "Apple 地图打不开 .kml（请用 Google 地图或 KML 查看器）。免费下载，请不要当成自己的内容转发。",
  "l1": "109 处全部 ↗", "l2": "39 句韩语 ↗", "l3": "全部免费工具 ↗",
 },
 "es": {
  "h2": "109 lugares, 39 frases en coreano y todas las herramientas: todo gratis",
  "lede": "Seúl, Busan y Jeju: los 109 lugares se abren enteros — horario, precios, la cola, el punto de la foto y cómo pagar. Sin pase, sin registro y sin pago.",
  "note": "109 de 109 verificados — 101 revisados a diario y los otros 8 puntos de calle cada semana (último 2026-12-14).",
  "kmlT": "🗺️ El archivo de mapa con los 109 pines",
  "kmlB": "Un solo archivo con los 109 lugares, su horario, el nombre en coreano y los dos enlaces de mapa. Impórtalo en Google Maps (My Maps) o Google Earth y los pines quedan en el mapa de tu móvil.",
  "kmlBtn": "Descargar gratis el archivo de mapa (.kml)",
  "kmlN": "Apple Maps no abre .kml (usa Google Maps o un visor de KML). Es gratis: no lo republiques como propio.",
  "l1": "Los 109 lugares ↗", "l2": "Las 39 frases ↗", "l3": "Todas las herramientas ↗",
 },
}

PAGES = {
 "index.html": "en", "en/index.html": "en", "ja/index.html": "ja",
 "tw/index.html": "tw", "cn/index.html": "cn", "es/index.html": "es",
}


def kml_block(lang: str) -> str:
    t = T[lang]
    return ('<div class="fo-kml">\n'
            f'  <p class="fo-kml-t">{t["kmlT"]}</p>\n'
            f'  <p class="fo-kml-b">{t["kmlB"]}</p>\n'
            f'  <a class="fo-kml-btn" href="{KML_FILE}" download="Korea_Local_Guide_Spots_109.kml" '
            f'data-ktb-placement="free-kml">{t["kmlBtn"]}</a>\n'
            f'  <p class="fo-kml-n">{t["kmlN"]}</p>\n'
            '</div>')


def section(lang: str) -> str:
    t = T[lang]
    return (f'<section id="ktb-pass" class="ktb-free-open" aria-labelledby="ktb-free-h">\n'
            f'<h2 id="ktb-free-h">{t["h2"]}</h2>\n'
            f'<p class="fo-lede">{t["lede"]}</p>\n'
            f'<p class="fo-note">{t["note"]}</p>\n'
            f'{kml_block(lang)}\n'
            f'<div class="fo-links">'
            f'<a href="/hub/nearby/">{t["l1"]}</a>'
            f'<a href="/hub/speak/">{t["l2"]}</a>'
            f'<a href="/tools/">{t["l3"]}</a></div>\n'
            f'</section>')


CSS_LINK = '<link rel="stylesheet" href="/assets/ktb-free-open.css?v=20261214a">'


def add_css(s: str) -> str:
    if "ktb-free-open.css" in s:
        return s
    m = re.search(r'^.*ktb-pass\.css[^>]*>\s*$', s, re.M)
    if m:
        return s[:m.end()] + "\n" + CSS_LINK + s[m.end():]
    return s.replace("</head>", CSS_LINK + "\n</head>", 1)


def main() -> int:
    n = 0
    for rel, lang in PAGES.items():
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        m = re.search(r'<section id="ktb-pass".*?</section>', s, re.S)
        if not m:
            print("no pass section:", rel)
            continue
        s = s[:m.start()] + section(lang) + s[m.end():]
        s = add_css(s)
        p.write_text(s, encoding="utf-8")
        n += 1

    # the place list and the thanks page: the pass-gated map-file card
    for rel, lang in [("hub/nearby/index.html", "en"), ("hub/nearby/ja/index.html", "ja"),
                      ("hub/nearby/tw/index.html", "tw"), ("hub/nearby/cn/index.html", "cn"),
                      ("hub/nearby/es/index.html", "es"), ("thanks/index.html", "en")]:
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        # 2026-12-17: the nearby pages' #mappack card already carries the .kml download
        # button — never put a second .fo-kml block above it (회장님 지적 12-17).
        if rel.startswith("hub/nearby/") and 'id="mappack"' in s:
            print("mappack already carries the .kml button:", rel)
            continue
        m = re.search(r'<div class="nb-kml" data-ktb-pass-kml></div>', s)
        if not m:
            m = re.search(r'<div data-ktb-pass-kml(="open")?[^>]*></div>', s)
        if not m:
            print("no kml mount:", rel)
            continue
        s = s[:m.start()] + '<div class="nb-kml">' + kml_block(lang) + '</div>' + s[m.end():]
        s = add_css(s)
        p.write_text(s, encoding="utf-8")
        n += 1
    print(f"rewrote {n} pages")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
