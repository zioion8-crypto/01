#!/usr/bin/env python3
"""2026-12-14 P1 (#111224) — the ten localized guides stop selling the passes.

Each /tw/, /ja/ and /cn/ guide carried a "<section id=paid>" block with three pass
cards (or one), an upsell paragraph above the tools and a footer line saying the site
lives on the 24-hour pass. This removes the sales block and puts a short free box in
its place — all 109 places, the 39 lines and the .kml, in the page's own language.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KML = "/free/Korea_Local_Guide_Spots_109.kml"

PAGES = {
 "tw": ["tw/korea-mobile-payment-2026/index.html", "tw/tax-refund-emart-oliveyoung-2026/index.html",
        "tw/twqr-linepay-korea-2026/index.html", "tw/incheon-midnight-transport-2026/index.html"],
 "ja": ["ja/tax-refund-korea-2026/index.html", "ja/incheon-midnight-transport-2026/index.html"],
 "cn": ["cn/alipay-wechat-korea-2026/index.html", "cn/incheon-midnight-bus-2026/index.html",
        "cn/ktx-korail-booking-2026/index.html", "cn/seoul-tax-refund-myeongdong-seongsu-2026/index.html"],
}

BOX = {
 "tw": ('<section id="free-all" class="card">\n'
        '  <h2><span class="n">＋</span>全部免費</h2>\n'
        f'  <p>109 處地點、39 句韓語、全部工具都免費 —— 免註冊、免付費。<a href="/hub/nearby/?lang=tw">打開 109 處地點</a>（營業時間、價格、排隊、怎麼付錢都在裡面），或<a href="{KML}" download="Korea_Local_Guide_Spots_109.kml">下載 109 釘點地圖檔（.kml）</a>放進自己的地圖 App。</p>\n'
        '</section>'),
 "ja": ('<section id="free-all" class="card">\n'
        '  <h2><span class="n">＋</span>すべて無料</h2>\n'
        f'  <p>109か所・韓国語39フレーズ・全ツールが無料です — 登録も支払いも不要。<a href="/hub/nearby/?lang=ja">109か所を開く</a>（営業時間・料金・行列・支払い方つき）、または<a href="{KML}" download="Korea_Local_Guide_Spots_109.kml">109ピン地図ファイル（.kml）</a>を自分の地図アプリへ。</p>\n'
        '</section>'),
 "cn": ('<section id="free-all" class="card">\n'
        '  <h2><span class="n">＋</span>全部免费</h2>\n'
        f'  <p>109 处地点、39 句韩语、全部工具都免费 —— 免注册、免付费。<a href="/hub/nearby/?lang=cn">打开 109 处地点</a>（营业时间、价格、排队、怎么付钱都在里面），或<a href="{KML}" download="Korea_Local_Guide_Spots_109.kml">下载 109 钉点地图文件（.kml）</a>放进自己的地图 App。</p>\n'
        '</section>'),
}

TEXT = [
 # the upsell paragraph above the tools
 ('<p class="up"><b>深度版（付费，价格含税，支付宝/卡/Apple Pay；免折扣码）：</b>', '<p class="up"><b>全部免费（不用通行证、不用注册）：</b>'),
 ('<p class="up"><b>深度版（付费，含税，支付宝/卡/Apple Pay）：</b>', '<p class="up"><b>全部免费（不用通行证、不用注册）：</b>'),
 ('<p class="up"><b>深度版（付费）：</b>', '<p class="up"><b>全部免费：</b>'),
 # footer lines
 ("數位商品與72 小時通行證由 Creem 銷售。", "數位 PDF 指南由 Creem 銷售。"),
 ("數位商品與7 天通行證由 Creem 銷售。", "數位 PDF 指南由 Creem 銷售。"),
 ("數字商品與72 小时通行证由 Creem 销售。", "数字 PDF 指南由 Creem 销售。"),
 ("数字商品与72 小时通行证由 Creem 销售。", "数字 PDF 指南由 Creem 销售。"),
 ("本站免費，靠的是自選的 24 小時通行證（$2.99 起）與標示為贊助的聯盟連結。",
  "本站免費，靠的是標示為贊助的聯盟連結。"),
 ("本站免费，靠的是自选的 24 小时通行证（$2.99 起）与标示为赞助的联盟链接。",
  "本站免费，靠的是标示为赞助的联盟链接。"),
]


def main() -> int:
    for lang, files in PAGES.items():
        for rel in files:
            p = ROOT / rel
            s = p.read_text(encoding="utf-8")
            n_sec = 0
            m = re.search(r'<section id="paid">.*?</section>', s, re.S)
            if m:
                s = s[:m.start()] + BOX[lang] + s[m.end():]
                n_sec = 1
            else:
                # no whole section: drop this page's single pass card (.deal or .pcard)
                s, k = re.subn(r'\s*<a data-ktb-placement="card" class="(?:deal|pcard)"[^>]*>.*?</a>', '', s, flags=re.S)
                n_sec = k
                s = s.replace("</main>", BOX[lang] + "\n</main>", 1) if "</main>" in s else s
            for a, b in TEXT:
                s = s.replace(a, b)
            p.write_text(s, encoding="utf-8")
            left = len(re.findall(r'通行證 — 全部 109|通行证 — 全部 109|\$2\.99|\$4\.99|\$6\.99|prod_ZWD2PZT3J2OKTTsO6ba7t', s))
            print(f"{rel}: block={n_sec} pass artefacts left={left}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
