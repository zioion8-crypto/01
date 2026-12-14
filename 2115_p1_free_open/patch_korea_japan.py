#!/usr/bin/env python3
"""2026-12-14 P1 (#111224) — the Korea + Japan dual-trip page in five languages.

The pack itself (a 35-page PDF) is still sold, so its buy card stays. What goes is the
time-pass cross-sell on the same page: five "optional 72-hour pass — $4.99" links, the
"the paid option is a time pass" lines, and the footer link. Each becomes a free link to
the 109 places and the .kml.
"""
import re
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "korea-japan" / "index.html"
KML = "/free/Korea_Local_Guide_Spots_109.kml"
LIST = "/hub/nearby/"

# the five "Optional: 72-hour pass" links, one per language
OPTIONAL = [
 '<a data-ktb-placement="inline" class="free" href="/#ktb-pass" data-ktb-legacy="https://www.creem.io/product/prod_ZWD2PZT3J2OKTTsO6ba7t">Optional: 72-hour pass — all 109 places — $4.99 with code</a>',
 '<a data-ktb-placement="inline" class="free" href="/#ktb-pass" data-ktb-legacy="https://www.creem.io/product/prod_ZWD2PZT3J2OKTTsO6ba7t">Opcional: pase de 72 horas — los 109 lugares — US$4.99 con el código</a>',
 '<a data-ktb-placement="inline" class="free" href="/#ktb-pass" data-ktb-legacy="https://www.creem.io/product/prod_ZWD2PZT3J2OKTTsO6ba7t">選購：72 小時通行證（全部 109 處） — $4.99</a>',
 '<a data-ktb-placement="inline" class="free" href="/#ktb-pass" data-ktb-legacy="https://www.creem.io/product/prod_ZWD2PZT3J2OKTTsO6ba7t">任意：72時間パス（全109か所） — $4.99</a>',
 '<a data-ktb-placement="inline" class="free" href="/#ktb-pass" data-ktb-legacy="https://www.creem.io/product/prod_ZWD2PZT3J2OKTTsO6ba7t">选买：72 小时通行证（全部 109 处） — $4.99</a>',
]
FREE_LINK = {
 "en": f'<a class="free" href="{LIST}">Free: all 109 places, hours and prices included</a> · <a class="free" href="{KML}" download="Korea_Local_Guide_Spots_109.kml">the 109-pin map file (.kml)</a>',
 "es": f'<a class="free" href="{LIST}">Gratis: los 109 lugares, con horarios y precios</a> · <a class="free" href="{KML}" download="Korea_Local_Guide_Spots_109.kml">el archivo de mapa (.kml)</a>',
 "tw": f'<a class="free" href="{LIST}">免費：全部 109 處，含營業時間與價格</a> · <a class="free" href="{KML}" download="Korea_Local_Guide_Spots_109.kml">109 釘點地圖檔（.kml）</a>',
 "ja": f'<a class="free" href="{LIST}">無料：全109か所、営業時間・料金つき</a> · <a class="free" href="{KML}" download="Korea_Local_Guide_Spots_109.kml">109ピン地図ファイル（.kml）</a>',
 "cn": f'<a class="free" href="{LIST}">免费：全部 109 处，含营业时间与价格</a> · <a class="free" href="{KML}" download="Korea_Local_Guide_Spots_109.kml">109 钉点地图文件（.kml）</a>',
}

SMALL = [
 ("<p class=\"small\">The paid option is a time pass: the 72-hour pass ($4.99) or the 7-day pass ($6.99), each opening all 109 places in the browser — full entries + the 109-pin map file, no code needed.</p>",
  "<p class=\"small\">The Korea side is free: all 109 places open in the browser with hours, prices and both map links, and the 109-pin map file (.kml) downloads in one tap.</p>"),
 ("<p class=\"small\">La opción de pago es el pase: 72 horas (US$4.99) o 7 días (US$6.99), cada uno con los 109 lugares en el navegador — fichas completas + archivo de mapa, sin código y sin descargar nada.</p>",
  "<p class=\"small\">El lado coreano es gratis: los 109 lugares se abren en el navegador con horario, precios y los dos enlaces de mapa, y el archivo de mapa (.kml) se descarga con un toque.</p>"),
 ("<p class=\"small\">付費選項是期間通行證：72 小時通行證（$4.99）或 7 天通行證（$6.99），都在瀏覽器打開全部 109 處 — 完整條目＋109 釘點地圖檔，免折扣碼、無需下載。</p>",
  "<p class=\"small\">韓國這一邊全部免費：109 處在瀏覽器打開，含營業時間、價格與兩個地圖連結；109 釘點地圖檔（.kml）一點就下載。</p>"),
 ("<p class=\"small\">有料オプションは期間パスです：72時間パス（$4.99）または7日パス（$6.99）で、全109か所がブラウザで開きます — 各地点の記事＋109ピン地図ファイル、コード不要。</p>",
  "<p class=\"small\">韓国側はすべて無料です：109か所が営業時間・料金・2つの地図リンクつきでブラウザに開き、109ピン地図ファイル（.kml）も1タップで落とせます。</p>"),
 ("<p class=\"small\">付费选项是期间通行证：72 小时通行证（$4.99）或 7 天通行证（$6.99），都在浏览器打开全部 109 处 — 完整条目＋109 钉点地图文件，免折扣码。</p>",
  "<p class=\"small\">韩国这一边全部免费：109 处在浏览器打开，含营业时间、价格和两个地图链接；109 钉点地图文件（.kml）一点就下载。</p>"),
]

FOOT = [
 ('<p><a href="/free/">Also free: the preview map (9 places)</a> · Optional paid: <a data-ktb-placement="inline" href="/#ktb-pass" data-ktb-legacy="https://www.creem.io/product/prod_ZWD2PZT3J2OKTTsO6ba7t">72-hour pass — all 109 places — $4.99</a> · <a data-ktb-placement="inline" href="/#ktb-pass" data-ktb-legacy="https://www.creem.io/product/prod_6Djyg7VKiPQwMbplXauout">7-day pass — $6.99</a></p>',
  f'<p><a href="{LIST}">Also free: all 109 places, with hours and prices</a> · <a href="{KML}" download="Korea_Local_Guide_Spots_109.kml">the 109-pin map file (.kml)</a></p>'),
 ('<p><a href="/free/">También gratis: el mapa de 9 lugares de Seúl</a> · De pago, opcional: <a data-ktb-placement="inline" href="/#ktb-pass" data-ktb-legacy="https://www.creem.io/product/prod_ZWD2PZT3J2OKTTsO6ba7t">pase de 72 horas — los 109 lugares — US$4.99</a>',
  f'<p><a href="{LIST}">También gratis: los 109 lugares, con horarios y precios</a> · <a href="{KML}" download="Korea_Local_Guide_Spots_109.kml">el archivo de mapa (.kml)</a>'),
 ('<p><a href="/free/">同樣免費：免費預覽地圖（9 處）</a> · 付費選項：<a data-ktb-placement="inline" href="/#ktb-pass" data-ktb-legacy="https://www.creem.io/product/prod_ZWD2PZT3J2OKTTsO6ba7t">72 小時通行證（全部 109 處） — $4.99</a>',
  f'<p><a href="{LIST}">同樣免費：全部 109 處，含營業時間與價格</a> · <a href="{KML}" download="Korea_Local_Guide_Spots_109.kml">109 釘點地圖檔（.kml）</a>'),
 ('<p><a href="/free/">こちらも無料：プレビューマップ（9か所）</a> · 任意の有料版：<a data-ktb-placement="inline" href="/#ktb-pass" data-ktb-legacy="https://www.creem.io/product/prod_ZWD2PZT3J2OKTTsO6ba7t">72時間パス（全109か所） — $4.99</a>',
  f'<p><a href="{LIST}">こちらも無料：全109か所、営業時間・料金つき</a> · <a href="{KML}" download="Korea_Local_Guide_Spots_109.kml">109ピン地図ファイル（.kml）</a>'),
 ('<p><a href="/free/">同样免费：免费预览地图（9 处）</a> · 付费选项：<a data-ktb-placement="inline" href="/#ktb-pass" data-ktb-legacy="https://www.creem.io/product/prod_ZWD2PZT3J2OKTTsO6ba7t">72 小时通行证（全部 109 处） — $4.99</a>',
  f'<p><a href="{LIST}">同样免费：全部 109 处，含营业时间与价格</a> · <a href="{KML}" download="Korea_Local_Guide_Spots_109.kml">109 钉点地图文件（.kml）</a>'),
]


def main() -> int:
    s = P.read_text(encoding="utf-8")
    # the five optional-pass links become a free pair (one per language, in page order)
    langs = ["en", "es", "tw", "ja", "cn"]
    for lang, old in zip(langs, OPTIONAL):
        if old in s:
            s = s.replace(old, FREE_LINK[lang] + " · " + FREE_LINK[lang].split(" · ")[-1] if False else FREE_LINK[lang], 1)
        else:
            print("MISS optional:", lang)
    for a, b in SMALL:
        if a in s:
            s = s.replace(a, b)
        else:
            print("MISS small:", a[:50])
    for a, b in FOOT:
        # these footer paragraphs continue with a second link; cut the paragraph tail too
        m = re.search(re.escape(a) + r'.*?</p>', s, re.S)
        if m:
            s = s[:m.start()] + b + "</p>" + s[m.end():]
        else:
            print("MISS foot:", a[:50])
    # the last footer nav link
    s = re.sub(r'<a data-ktb-placement="inline" href="/#ktb-pass" data-ktb-legacy="https://www\.creem\.io/product/prod_ZWD2PZT3J2OKTTsO6ba7t">72-hour pass — all 109 places — \$4\.99 with code</a>',
               '<a href="' + LIST + '">All 109 places — free</a>', s)
    P.write_text(s, encoding="utf-8")
    left = len(re.findall(r'creem\.io/product/prod_ZWD2PZT3J2OKTTsO6ba7t|72-hour pass', s))
    print("time-pass links left:", left)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
