#!/usr/bin/env python3
"""2026-12-14 P1 (#111224) — English left in the four localized /hub/nearby/ pages.

Each of /hub/nearby/{ja,tw,cn,es}/ still carried English in four places: the legal
footer (affiliate disclosure + the no-ad sentence), the "plan around a closing day"
lede, the JavaScript note inside <noscript>, and the aria-label on the site-info nav.
The brief asks for no English left on those pages, so every one of them is written in
the page's own language here.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FOOTER = {
 "ja": {
  "nav": "サイト情報",
  "aff": "<p><b>広告の表示：</b>このページの予約リンクの一部（Klook、KKday、Trip.com、GetYourGuide、Creatrip、Rakuten Advertising）はアフィリエイトリンクです。そこから予約しても、支払う金額は変わりません。デジタルガイドは Creem で販売しています。</p>",
  "noad": "<p><b>広告スクリプトなし：</b>当サイトは広告ネットワークのスクリプトも広告 Cookie も読み込みません。無料で使えるのは、表示箇所に「sponsored」と記した提携リンクによるものです。詳しくは<a href=\"/privacy.html\">プライバシーポリシー</a>。</p>",
  "navlabels": ("プライバシーポリシー", "利用規約", "このサイトについて", "お問い合わせ"),
 },
 "tw": {
  "nav": "網站資訊",
  "aff": "<p><b>聯盟連結說明：</b>本頁部分訂位連結（Klook、KKday、Trip.com、GetYourGuide、Creatrip、Rakuten Advertising）是聯盟連結；透過它們訂購，你付的價格不變。數位指南由 Creem 販售。</p>",
  "noad": "<p><b>沒有廣告腳本：</b>本站不載入任何廣告聯播網腳本，也不寫廣告 Cookie。本站免費，靠的是標示為贊助的聯盟連結。詳見<a href=\"/privacy.html\">隱私權政策</a>。</p>",
  "navlabels": ("隱私權政策", "服務條款", "關於本站", "聯絡我們"),
 },
 "cn": {
  "nav": "网站信息",
  "aff": "<p><b>联盟链接说明：</b>本页部分预订链接（Klook、KKday、Trip.com、GetYourGuide、Creatrip、Rakuten Advertising）是联盟链接；通过它们下单，你付的价格不变。数字指南由 Creem 销售。</p>",
  "noad": "<p><b>没有广告脚本：</b>本站不加载任何广告网络脚本，也不写广告 Cookie。本站免费，靠的是标示为赞助的联盟链接。详见<a href=\"/privacy.html\">隐私政策</a>。</p>",
  "navlabels": ("隐私政策", "服务条款", "关于本站", "联系我们"),
 },
 "es": {
  "nav": "Información del sitio",
  "aff": "<p><b>Enlaces de afiliado:</b> algunos enlaces de reserva de esta página (Klook, KKday, Trip.com, GetYourGuide, Creatrip, Rakuten Advertising) son de afiliado; si reservas por ellos, el precio que pagas no cambia. Las guías digitales se venden a través de Creem.</p>",
  "noad": "<p><b>Sin scripts de publicidad:</b> el sitio no carga ninguna red publicitaria ni escribe cookies de publicidad. Se mantiene gratis con los enlaces de afiliado, marcados como patrocinados donde aparecen. Detalles en la <a href=\"/privacy.html\">Política de privacidad</a>.</p>",
  "navlabels": ("Política de privacidad", "Términos", "Acerca de", "Contacto"),
 },
}

DAYLEDE = {
 "ja": "この一覧を歩く日を選んでください。その日に運営者が休む場所には印が付くので、閉まった扉まで歩かずに済みます。",
 "tw": "選一個你要走這份清單的日子。當天營運者公休的地點會被標示出來，不用走到關著的門前。",
 "cn": "选一个你要走这份清单的日子。当天运营方休息的地点会被标出来，不用走到关着的门前。",
 "es": "Elige el día en que vas a caminar esta lista. Los lugares que el operador cierra ese día quedan marcados, para que no camines hasta una puerta cerrada.",
}
DAYS = {
 "ja": "日付フィルターには JavaScript が必要です。各カードには、運営者が公開している定休日がそのまま書かれています。",
 "tw": "日期篩選需要 JavaScript。每張卡片仍寫著營運者公開的公休日。",
 "cn": "日期筛选需要 JavaScript。每张卡片仍写着运营方公开的闭馆日。",
 "es": "El filtro por fecha necesita JavaScript. Cada ficha sigue indicando el día de cierre que publica el operador.",
}
ARIA = {"ja": "日付", "tw": "日期", "cn": "日期", "es": "Fecha"}


def main() -> int:
    import re
    for lang in ("ja", "tw", "cn", "es"):
        p = ROOT / "hub" / "nearby" / lang / "index.html"
        s = p.read_text(encoding="utf-8")
        f = FOOTER[lang]
        # legal footer: nav labels + the two paragraphs
        s = re.sub(r'<nav aria-label="Site information"><a href="/privacy.html">.*?</nav>',
                   f'<nav aria-label="{f["nav"]}"><a href="/privacy.html">{f["navlabels"][0]}</a> · '
                   f'<a href="/terms.html">{f["navlabels"][1]}</a> · '
                   f'<a href="/about.html">{f["navlabels"][2]}</a> · '
                   f'<a href="/contact.html">{f["navlabels"][3]}</a></nav>', s, count=1, flags=re.S)
        s = re.sub(r'<p><b>Affiliate disclosure:</b>.*?</p>', f["aff"], s, count=1, flags=re.S)
        s = re.sub(r'<p><b>No ad scripts:</b>.*?</p>', f["noad"], s, count=1, flags=re.S)
        # the closing-day lede and the JavaScript note
        s = re.sub(r'(<p class="dayl" data-i18n="nb.dayLede">).*?(</p>)',
                   lambda m: m.group(1) + DAYLEDE[lang] + m.group(2), s, count=1, flags=re.S)
        s = re.sub(r'(<noscript><p class="msg warn" data-i18n="nb.dayJs">).*?(</p></noscript>)',
                   lambda m: m.group(1) + DAYS[lang] + m.group(2), s, count=1, flags=re.S)
        s = s.replace('<input type="date" id="dayInput" class="day-in" hidden aria-label="Date">',
                      f'<input type="date" id="dayInput" class="day-in" hidden aria-label="{ARIA[lang]}">')
        p.write_text(s, encoding="utf-8")
        left = "Affiliate disclosure" in s or "No ad scripts" in s or "Pick the day you will walk" in s
        print(lang, "english left:", left)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
