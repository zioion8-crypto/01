#!/usr/bin/env python3
"""2026-12-14 P1 — the legal footer of the two language-switchable hub screens.

/hub/speak/ and /hub/around/ render their chrome in five languages from hub/lang.js, but
the footer under them stayed English whatever language was chosen. The three footer
lines get data-i18n keys, and the keys are added to lang.js for en/ja/tw/cn/es.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FOOT_NEW = """<footer class="ktb-legal">
  <nav aria-label="Site information" data-i18n-aria="lf.navA"><a href="/privacy.html" data-i18n="lf.privacy">Privacy Policy</a> · <a href="/terms.html" data-i18n="lf.terms">Terms</a> · <a href="/about.html" data-i18n="lf.about">About</a> · <a href="/contact.html" data-i18n="lf.contact">Contact</a></nav>
  <p data-i18n="lf.aff"><b>Affiliate disclosure:</b> some booking links on this page (Klook, KKday, Trip.com, GetYourGuide, Creatrip, Rakuten Advertising) are affiliate links — if you book through one, we may earn a small commission and the price you pay stays the same. The digital guides are sold through Creem; all 109 places, the 39 lines and the map file are free.</p>
  <p data-i18n="lf.noad"><b>No ad scripts:</b> this site carries no advertising network and writes no ad cookie — no page loads an ad script. It stays free through the affiliate links, each marked as sponsored where it appears. Details in the <a href="/privacy.html">Privacy Policy</a>.</p>
</footer>"""

KEYS = {
 "en": {
  "lf.navA": "Site information", "lf.privacy": "Privacy Policy", "lf.terms": "Terms",
  "lf.about": "About", "lf.contact": "Contact",
  "lf.aff": "<b>Affiliate disclosure:</b> some booking links on this page (Klook, KKday, Trip.com, GetYourGuide, Creatrip, Rakuten Advertising) are affiliate links — if you book through one, we may earn a small commission and the price you pay stays the same. The digital guides are sold through Creem; all 109 places, the 39 lines and the map file are free.",
  "lf.noad": "<b>No ad scripts:</b> this site carries no advertising network and writes no ad cookie — no page loads an ad script. It stays free through the affiliate links, each marked as sponsored where it appears. Details in the <a href=\"/privacy.html\">Privacy Policy</a>.",
 },
 "ja": {
  "lf.navA": "サイト情報", "lf.privacy": "プライバシーポリシー", "lf.terms": "利用規約",
  "lf.about": "このサイトについて", "lf.contact": "お問い合わせ",
  "lf.aff": "<b>広告の表示：</b>このページの予約リンクの一部（Klook、KKday、Trip.com、GetYourGuide、Creatrip、Rakuten Advertising）はアフィリエイトリンクです。そこから予約しても支払う金額は変わりません。デジタルガイドは Creem で販売しています。109か所・39フレーズ・地図ファイルは無料です。",
  "lf.noad": "<b>広告スクリプトなし：</b>当サイトは広告ネットワークのスクリプトも広告 Cookie も読み込みません。無料で使えるのは、表示箇所に「sponsored」と記した提携リンクによるものです。詳しくは<a href=\"/privacy.html\">プライバシーポリシー</a>。",
 },
 "tw": {
  "lf.navA": "網站資訊", "lf.privacy": "隱私權政策", "lf.terms": "服務條款",
  "lf.about": "關於本站", "lf.contact": "聯絡我們",
  "lf.aff": "<b>聯盟連結說明：</b>本頁部分訂位連結（Klook、KKday、Trip.com、GetYourGuide、Creatrip、Rakuten Advertising）是聯盟連結；透過它們訂購，你付的價格不變。數位指南由 Creem 販售；109 處、39 句與地圖檔都免費。",
  "lf.noad": "<b>沒有廣告腳本：</b>本站不載入任何廣告聯播網腳本，也不寫廣告 Cookie。本站免費，靠的是標示為贊助的聯盟連結。詳見<a href=\"/privacy.html\">隱私權政策</a>。",
 },
 "cn": {
  "lf.navA": "网站信息", "lf.privacy": "隐私政策", "lf.terms": "服务条款",
  "lf.about": "关于本站", "lf.contact": "联系我们",
  "lf.aff": "<b>联盟链接说明：</b>本页部分预订链接（Klook、KKday、Trip.com、GetYourGuide、Creatrip、Rakuten Advertising）是联盟链接；通过它们下单，你付的价格不变。数字指南由 Creem 销售；109 处、39 句和地图文件都免费。",
  "lf.noad": "<b>没有广告脚本：</b>本站不加载任何广告网络脚本，也不写广告 Cookie。本站免费，靠的是标示为赞助的联盟链接。详见<a href=\"/privacy.html\">隐私政策</a>。",
 },
 "es": {
  "lf.navA": "Información del sitio", "lf.privacy": "Política de privacidad", "lf.terms": "Términos",
  "lf.about": "Acerca de", "lf.contact": "Contacto",
  "lf.aff": "<b>Enlaces de afiliado:</b> algunos enlaces de reserva de esta página (Klook, KKday, Trip.com, GetYourGuide, Creatrip, Rakuten Advertising) son de afiliado; si reservas por ellos, el precio que pagas no cambia. Las guías digitales se venden a través de Creem; los 109 lugares, las 39 frases y el archivo de mapa son gratis.",
  "lf.noad": "<b>Sin scripts de publicidad:</b> el sitio no carga ninguna red publicitaria ni escribe cookies de publicidad. Se mantiene gratis con los enlaces de afiliado, marcados como patrocinados donde aparecen. Detalles en la <a href=\"/privacy.html\">Política de privacidad</a>.",
 },
}


def main() -> int:
    import re
    # 1) the markup
    for rel in ("hub/speak/index.html", "hub/around/index.html"):
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        m = re.search(r'<footer class="ktb-legal">.*?</footer>', s, re.S)
        if not m:
            print("no footer:", rel)
            continue
        s = s[:m.start()] + FOOT_NEW + s[m.end():]
        p.write_text(s, encoding="utf-8")
        print("footer wired:", rel)

    # 2) the keys, appended to each language block in hub/lang.js
    p = ROOT / "hub" / "lang.js"
    lines = p.read_text(encoding="utf-8").split("\n")
    blocks = {}
    for i, l in enumerate(lines, 1):
        m = re.match(r'^  (en|ja|zh|cn|es): \{', l)
        if m:
            blocks[m.group(1)] = i
    # last line of each block = the line before the next block start
    order = sorted(blocks.items(), key=lambda kv: kv[1])
    inserts = []
    for idx, (lang, start) in enumerate(order):
        end = (order[idx + 1][1] - 1) if idx + 1 < len(order) else len(lines)
        key = lang
        if lang == "zh":
            key = "tw"
        # insert before the closing "  }," of the block
        j = end - 1
        while j > start and lines[j].strip() not in ("},", "};"):
            j -= 1
        add = []
        for k, v in KEYS[key].items():
            esc = v.replace("\\", "\\\\").replace("'", "\\'")
            add.append(f"    '{k}': '{esc}',")
        inserts.append((j, add))
    for j, add in sorted(inserts, key=lambda x: -x[0]):
        lines[j:j] = add
    p.write_text("\n".join(lines), encoding="utf-8")
    print("keys added to", [k for k in blocks])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
