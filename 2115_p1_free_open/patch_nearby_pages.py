#!/usr/bin/env python3
"""2026-12-14 P1 (#111224) — the five /hub/nearby/ list pages in free terms.

Removes what is left of the paywall copy around the list: the "9 open free, the other
100 with a pass" subtitle, the empty lock-note line, the day-1 line that sold the
passes, the map-pack block's paid buttons and its "the list is a preview" sentence,
plus the titles/descriptions that still counted nine free places.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KML = "/free/Korea_Local_Guide_Spots_109.kml"

PAIRS = {
 "hub/nearby/index.html": [
  ("<title>Find nearby: 109 checked places, 9 free (Seoul·Busan·Jeju)</title>",
   "<title>Find nearby: all 109 checked places, free (Seoul·Busan·Jeju)</title>"),
  ('<p class="sub" data-i18n="nb.sub">Seoul, Busan and Jeju: <b>109 places</b>, <b>9 open free</b>, the other 100 with a pass — last checked <b id="covDate">2026-12-14</b>.</p>',
   '<p class="sub" data-i18n="nb.sub">Seoul, Busan and Jeju: <b>109 places, all open in full and free</b> — hours, prices, the queue, the photo spot and how to pay — last checked <b id="covDate">2026-12-14</b> (101 daily, the other 8 street-level anchors weekly).</p>'),
  ('<p class="d1-up">The other 100 of the 109 places open with a pass: 24h $2.99 · 72h $4.99 · 7 days $6.99. <a href="/#ktb-pass">See the passes ↗</a></p>',
   '<p class="d1-up">The other 102 places are open too, free: hours, prices, the queue and how to pay on each one. <a href="#mappack">Take all 109 pins with you ↗</a></p>'),
  ('<a class="mp-btn free" href="../../free/">The 9 free places ↗</a>',
   '<a class="mp-btn free" href="' + KML + '" download="Korea_Local_Guide_Spots_109.kml">Download the 109-pin map file (.kml) — free ↗</a>'),
 ],
 "hub/nearby/ja/index.html": [
  ("<title>ソウル・プサン・チェジュ109か所｜無料9か所</title>",
   "<title>ソウル・プサン・チェジュ109か所｜すべて無料</title>"),
  ('<meta name="description" content="日本語ガイドの定番と韓国人が実際に行く店を、オールシーズン＋冬の二段で。ソウル1日目ルート7か所に釜山・済州のサンプル各1か所を加えた9か所が、営業時間・料金まで無料。残り100か所はパックで。種類・都市・エリアで絞り込み、現在地から直線距離。">',
   '<meta name="description" content="日本語ガイドの定番と韓国人が実際に行く店を、オールシーズン＋冬の二段で。ソウル66・釜山20・済州23の109か所すべてを、営業時間・料金・行列・支払い方まで無料公開。種類・都市・エリアで絞り込み、現在地から直線距離。">'),
  ('<p class="sub" data-i18n="nb.sub">ソウル・プサン・チェジュ <b>109か所</b>、<b>9か所は無料</b>、残り100か所はパスに収録 — 最終確認 <b id="covDate">2026-12-14</b>。</p>',
   '<p class="sub" data-i18n="nb.sub">ソウル・プサン・チェジュ <b>109か所すべてが無料で記事まで開きます</b> — 営業時間・料金・行列・写真スポット・支払い方。最終確認 <b id="covDate">2026-12-14</b>（毎日101か所、残り8か所は週1回）。</p>'),
  ('<p class="d1-up">残り100か所はパスで開きます：24時間 $2.99・72時間 $4.99・7日間 $6.99。 <a href="#mappack">パスを比べる ↗</a></p>',
   '<p class="d1-up">残り102か所も無料で開いています — 営業時間・料金・行列・支払い方まで。 <a href="#mappack">109ピンを地図に持ち出す ↗</a></p>'),
  ('<a class="mp-btn free" href="/free/">無料の9か所 ↗</a>',
   '<a class="mp-btn free" href="' + KML + '" download="Korea_Local_Guide_Spots_109.kml">109ピン地図ファイル（.kml）を無料ダウンロード ↗</a>'),
 ],
 "hub/nearby/tw/index.html": [
  ('<meta name="description" content="台灣・香港旅客常看的中文遊記與韓國人真正會去的地方，四季常青＋冬季限定。首爾第一天路線 7 處加上釜山、濟州樣本各 1 處，共 9 處含營業時間與價格免費公開，其餘 100 處在付費組合裡。可依類型・城市・區域篩選，用目前位置排直線距離。">',
   '<meta name="description" content="台灣・香港旅客常看的中文遊記與韓國人真正會去的地方，四季常青＋冬季限定。首爾 66、釜山 20、濟州 23 共 109 處，營業時間・價格・排隊・怎麼付錢全部免費公開。可依類型・城市・區域篩選，用目前位置排直線距離。">'),
  ('<p class="sub" data-i18n="nb.sub">首爾、釜山、濟州 <b>109 處</b>，<b>9 處免費</b>，其餘 100 處在通行證裡 — 最後核對 <b id="covDate">2026-12-14</b>。</p>',
   '<p class="sub" data-i18n="nb.sub">首爾、釜山、濟州 <b>109 處全部免費開到完整條目</b> — 營業時間、價格、排隊、拍照點、怎麼付錢。最後核對 <b id="covDate">2026-12-14</b>（每日 101 處，其餘 8 處每週）。</p>'),
  ('<p class="d1-up">其餘 100 處用通行證解鎖：24 小時 $2.99・72 小時 $4.99・7 天 $6.99。 <a href="#mappack">比較通行證 ↗</a></p>',
   '<p class="d1-up">其餘 102 處也免費開放 — 營業時間、價格、排隊、怎麼付錢都在條目裡。 <a href="#mappack">把 109 個釘點帶進地圖 ↗</a></p>'),
  ('<a class="mp-btn free" href="/free/">免費的 9 處 ↗</a>',
   '<a class="mp-btn free" href="' + KML + '" download="Korea_Local_Guide_Spots_109.kml">免費下載 109 釘點地圖檔（.kml）↗</a>'),
 ],
 "hub/nearby/cn/index.html": [
  ('<meta name="description" content="中国游客常看的中文游记和韩国人真正会去的地方，四季常青＋冬季限定。首尔第一天路线 7 处加上釜山、济州样本各 1 处，共 9 处含营业时间与价格免费公开，其余 100 处在付费组合里。可按类型・城市・区域筛选，用当前位置排直线距离。">',
   '<meta name="description" content="中国游客常看的中文游记和韩国人真正会去的地方，四季常青＋冬季限定。首尔 66、釜山 20、济州 23 共 109 处，营业时间・价格・排队・怎么付钱全部免费公开。可按类型・城市・区域筛选，用当前位置排直线距离。">'),
  ('<p class="sub" data-i18n="nb.sub">首尔、釜山、济州 <b>109 处</b>，<b>9 处免费</b>，其余 100 处在通行证里 — 最后核对 <b id="covDate">2026-12-14</b>。</p>',
   '<p class="sub" data-i18n="nb.sub">首尔、釜山、济州 <b>109 处全部免费开到完整条目</b> — 营业时间、价格、排队、拍照点、怎么付钱。最后核验 <b id="covDate">2026-12-14</b>（每日 101 处，其余 8 处每周）。</p>'),
  ('<p class="d1-up">其余 100 处用通行证解锁：24 小时 $2.99・72 小时 $4.99・7 天 $6.99。 <a href="#mappack">比较通行证 ↗</a></p>',
   '<p class="d1-up">其余 102 处也免费开放 — 营业时间、价格、排队、怎么付钱都在条目里。 <a href="#mappack">把 109 个钉点带进地图 ↗</a></p>'),
  ('<a class="mp-btn free" href="/free/">免费的 9 处 ↗</a>',
   '<a class="mp-btn free" href="' + KML + '" download="Korea_Local_Guide_Spots_109.kml">免费下载 109 钉点地图文件（.kml）↗</a>'),
 ],
 "hub/nearby/es/index.html": [
  ("<title>109 lugares en Seúl, Busan y Jeju — 9 gratis, ruta día 1</title>",
   "<title>109 lugares en Seúl, Busan y Jeju — todos gratis</title>"),
  ('<meta name="description" content="109 lugares de Seúl, Busan y Jeju comprobados el 2026-12-14: 9 gratis, ruta del día 1 incluida. Horarios, precios, filtro por zona o distancia. Sin cuenta.">',
   '<meta name="description" content="109 lugares de Seúl, Busan y Jeju comprobados el 2026-12-14: todos abiertos y gratis, con horarios, precios y los dos enlaces de mapa. Filtro por zona o distancia. Sin cuenta.">'),
  ('<p class="sub" data-i18n="nb.sub">Seúl, Busan y Jeju: <b>109 lugares</b>, <b>9 gratis</b>, los otros 100 con el pase — comprobados el <b id="covDate">2026-12-14</b>.</p>',
   '<p class="sub" data-i18n="nb.sub">Seúl, Busan y Jeju: <b>109 lugares, todos abiertos y gratis</b> — horario, precios, la cola, el punto de la foto y cómo pagar — comprobados el <b id="covDate">2026-12-14</b> (101 a diario, los otros 8 cada semana).</p>'),
  ('<a class="mp-btn free" href="/free/">Los 9 gratuitos ↗</a>',
   '<a class="mp-btn free" href="' + KML + '" download="Korea_Local_Guide_Spots_109.kml">Descargar el archivo de mapa (.kml), gratis ↗</a>'),
 ],
}

# the paid button block inside the map-pack card, and the "this list is a preview"
# sentence under the map pack: both go, whatever their wording
DROP_PAID = re.compile(r'\s*<div class="paid">.*?</div>\s*(?=<p class="mp-ref"|<div class="fo-kml"|<p class="mp-cap")', re.S)

MPD = {
 "en": "Every one of the 109 places above is open in full — hours, prices, the queue and how to pay. What the map file adds is the pins in your own map app before you leave the hotel.",
 "ja": "上の109か所はすべて記事まで開いています — 営業時間・料金・行列・支払い方。地図ファイルは、ホテルを出る前に自分の地図アプリへピンを入れておくためのものです。",
 "tw": "上面 109 處全部開到完整條目 — 營業時間、價格、排隊、怎麼付錢。地圖檔是給你在離開飯店前，把釘點放進自己地圖 App 用的。",
 "cn": "上面 109 处全部开到完整条目 — 营业时间、价格、排队、怎么付钱。地图文件是给你在离开酒店前，把钉点放进自己地图 App 用的。",
 "es": "Los 109 lugares de arriba están abiertos del todo: horario, precios, la cola y cómo pagar. El archivo de mapa sirve para llevar los pines a tu propia app de mapas antes de salir del hotel.",
}

# the other inline strings that still described a preview
PREVIEW = {
 "hub/nearby/index.html": [
   ("<b>The list above is a preview: the day-1 route in full (7 places), free to read. When you would rather have all 109 pins saved in your own Google or Apple Maps before you leave the hotel (offline, one tap each), that is what the pass is for.</b>", ""),
 ],
}


def main() -> int:
    for rel, pairs in PAIRS.items():
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        miss = []
        for a, b in pairs:
            if a in s:
                s = s.replace(a, b)
            else:
                miss.append(a[:60])
        s = s.replace('<p class="lk-note" id="lockNote"></p>', '')
        n_paid = len(DROP_PAID.findall(s))
        s = DROP_PAID.sub("", s)
        lang = "en"
        if rel.startswith("hub/nearby/ja"):
            lang = "ja"
        elif rel.startswith("hub/nearby/tw"):
            lang = "tw"
        elif rel.startswith("hub/nearby/cn"):
            lang = "cn"
        elif rel.startswith("hub/nearby/es"):
            lang = "es"
        # the map-pack sentence: rewrite whatever the page carried
        s = re.sub(r'(<p class="mp-d" data-i18n="nb.mpD">).*?(</p>)',
                   lambda m: m.group(1) + MPD[lang] + m.group(2), s, flags=re.S)
        p.write_text(s, encoding="utf-8")
        print(rel, "unmatched:", len(miss), "paid blocks dropped:", n_paid)
        for m in miss:
            print("   ", m)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
