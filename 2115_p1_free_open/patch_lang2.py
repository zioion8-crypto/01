#!/usr/bin/env python3
"""Second pass over hub/lang.js (2026-12-14 P1): the strings the pages still render.

nb.mpD / nb.mpFree / nb.mpPaid / nb.mpAria / nb.f1 / nb.dayNote / nb.loadFail / nb.f4
carried the paywall ("the list is a preview", "the 9 free places", "$4.99"), and
title.home in three languages still called the site a "free preview". The dormant
upsell keys (p.*, prev.*, u.*) are rewritten as well so a rollback of the markup
cannot resurrect a price line from a string table.
"""
import re
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "hub" / "lang.js"
BLOCKS = {"en": (5, 232), "ja": (233, 459), "tw": (460, 686), "cn": (687, 917), "es": (918, 1070)}

NEW = {
 "en": {
  "title.home": "Korea Travel Bible Hub: all 109 places, fares, Korean lines — free",
  "nb.mpD": "Every one of the 109 places in the list is open in full — hours, prices, the queue, the photo spot and how to pay. What the map file adds is the same 109 pins inside the map app you already use, saved before you leave the hotel.",
  "nb.mpFree": "Download the 109-pin map file (.kml) — free ↗",
  "nb.mpPaid": "109 pins · free · Google Maps or Google Earth",
  "nb.mpAria": "All 109 map pins, Seoul 66, Busan 20 and Jeju 23, each opening Naver Map",
  "nb.f1": "<b>How the list is built.</b> Every place comes from the 109 pins checked each day: name, area, category, address, map links and the date it was last checked. Hours, prices and local notes open with each place — no pass.",
  "nb.dayNote": "The closing day of {c} of the 109 places is confirmed on the operator's own page — only places with a published fixed closing day are counted. Every other place still opens its full entry with its hours; the map link stays the last word.",
  "nb.loadFail": "The place list did not load in this browser — the data file did not arrive. <a href=\"/hub/nearby/\">Reload this page</a>, or open the map file of all 109 places: <a href=\"/free/Korea_Local_Guide_Spots_109.kml\">.kml</a>.",
  "nb.f4": "© 2026 Korea Travel Bible. <a href=\"/\">Korea Travel Bible Hub</a> · <a href=\"../../hub/nearby/\">All 109 places</a> · <a href=\"../../tools/subway-cost-calc/\">Transit calculator</a>",
  "p.starter.name": "All 109 places — free",
  "p.starter.sub": "Every place in full, the map file, no account",
  "p.map.name": "All 109 places — free",
  "p.map.sub": "Every place in full, the route, the map file",
  "p.kit.name": "All 109 places — free",
  "p.kit.sub": "Every place in full, the 7-day route, the map file",
  "c.paidTag": "Free",
  "prev.h2": "What each place opens",
  "prev.sub": "Hours, prices, the queue and how to pay, for all 109 places — free, no sign-up.",
  "prev.capGuide": "A place entry: hours, prices, the queue",
  "prev.capMap": "All 109 places, each with its Korean name and both map links",
  "prev.altMap": "A place entry: the Korean name, the Naver Map and Google Maps buttons.",
  "u.getMap": "Open all 109 places — free ↗",
  "u.getKit": "Download the 109-pin map file (.kml) ↗",
  "u.week20": "Free · no account",
  "up.h3": "Free — every tool",
 },
 "ja": {
  "title.home": "Korea Travel Bible Hub｜109か所すべて無料・運賃・韓国語フレーズ",
  "nb.mpD": "一覧の109か所はすべて記事まで開いています — 営業時間・料金・行列・写真スポット・支払い方。地図ファイルは、同じ109ピンをホテルを出る前に自分の地図アプリへ入れておくためのものです。",
  "nb.mpFree": "109ピンの地図ファイル（.kml）を無料ダウンロード ↗",
  "nb.mpPaid": "109ピン · 無料 · GoogleマップかGoogle Earth",
  "nb.mpAria": "地図上の109ピン、ソウル66・プサン20・チェジュ23、どれもNaver Mapで開きます",
  "nb.f1": "<b>一覧の作り方。</b>すべての場所は毎日確認している109ピンから来ています：名前・エリア・種類・住所・地図リンク・最終確認日。営業時間・価格・現地メモは1か所ずつ開きます — パスは不要です。",
  "nb.dayNote": "109か所のうち{c}か所は公休日を運営者のページで確認済みです — 公休日を公開している場所だけを数えています。それ以外の場所も営業時間つきの記事が開きます。地図リンクが最終的な判断材料です。",
  "nb.loadFail": "この端末では一覧を読み込めませんでした（データが届きませんでした）。<a href=\"/hub/nearby/ja/\">再読み込み</a>するか、109か所の地図ファイルを開いてください：<a href=\"/free/Korea_Local_Guide_Spots_109.kml\">.kml</a>。",
  "nb.f4": "© 2026 Korea Travel Bible. <a href=\"/\">Korea Travel Bible Hub</a> · <a href=\"../../hub/nearby/\">109か所すべて</a> · <a href=\"../../tools/subway-cost-calc/\">交通費計算機</a>",
  "p.starter.name": "全109か所 — 無料",
  "p.starter.sub": "各地点を記事として全部、地図ファイルつき、登録不要",
  "p.map.name": "全109か所 — 無料",
  "p.map.sub": "各地点を記事として全部、動線、地図ファイル",
  "p.kit.name": "全109か所 — 無料",
  "p.kit.sub": "各地点を記事として全部、7日動線、地図ファイル",
  "c.paidTag": "無料",
  "prev.h2": "1か所ごとに開くもの",
  "prev.sub": "109か所すべての営業時間・料金・行列・支払い方 — 無料、登録不要。",
  "prev.capGuide": "1か所の記事：営業時間・料金・行列",
  "prev.capMap": "109か所すべて、韓国語名と2つの地図リンクつき",
  "prev.altMap": "1か所の記事：韓国語名、Naver MapとGoogleマップのボタン。",
  "u.getMap": "109か所を開く — 無料 ↗",
  "u.getKit": "109ピン地図ファイル（.kml）をダウンロード ↗",
  "u.week20": "無料・登録不要",
  "up.h3": "無料 — 全ツール",
 },
 "tw": {
  "title.home": "Korea Travel Bible Hub｜109 處全部免費・票價・韓語會話",
  "nb.mpD": "上面這份清單的 109 處全部開到完整條目 — 營業時間、價格、排隊、拍照點、怎麼付錢。地圖檔是把同樣的 109 個釘點，在離開飯店前放進自己地圖 App 用的。",
  "nb.mpFree": "免費下載 109 釘點地圖檔（.kml）↗",
  "nb.mpPaid": "109 釘點 · 免費 · Google 地圖或 Google Earth",
  "nb.mpAria": "地圖上 109 個點，首爾 66・釜山 20・濟州 23，每個都用 Naver Map 打開",
  "nb.f1": "<b>清單怎麼來的。</b>每個景點都來自每日核對的 109 個定位點：名稱、區域、類型、地址、地圖連結與最後核對日。營業時間、價格與在地筆記在每一處的條目裡免費公開 — 不用通行證。",
  "nb.dayNote": "109 處中有 {c} 處的公休日已在營運者頁面確認——只收錄營運者公開固定公休日的地方。其餘地點也會開出含營業時間的完整條目；地圖連結仍是最終依據。",
  "nb.loadFail": "這個瀏覽器讀不到地點清單（資料沒有送達）。<a href=\"/hub/nearby/tw/\">重新載入</a>，或直接開 109 處的地圖檔：<a href=\"/free/Korea_Local_Guide_Spots_109.kml\">.kml</a>。",
  "nb.f4": "© 2026 Korea Travel Bible. <a href=\"/\">Korea Travel Bible Hub</a> · <a href=\"../../hub/nearby/\">109 處全部</a> · <a href=\"../../tools/subway-cost-calc/\">交通費計算機</a>",
  "p.starter.name": "全部 109 處 — 免費",
  "p.starter.sub": "每一處都是完整條目，附 109 釘點地圖檔，免註冊",
  "p.map.name": "全部 109 處 — 免費",
  "p.map.sub": "完整條目、動線、109 釘點地圖檔",
  "p.kit.name": "全部 109 處 — 免費",
  "p.kit.sub": "完整條目、7 天動線、109 釘點地圖檔",
  "c.paidTag": "免費",
  "u.getMap": "打開 109 處 — 免費 ↗",
  "u.getKit": "下載 109 釘點地圖檔（.kml）↗",
  "u.week20": "免費・免註冊",
  "up.h3": "免費 — 全部工具",
 },
 "cn": {
  "title.home": "首尔攻略｜109 处全部免费・票价・韩语会话",
  "nb.mpD": "上面这份清单的 109 处全部开到完整条目 — 营业时间、价格、排队、拍照点、怎么付钱。地图文件是把同样的 109 个钉点，在离开酒店前放进自己地图 App 用的。",
  "nb.mpFree": "免费下载 109 钉点地图文件（.kml）↗",
  "nb.mpPaid": "109 钉点 · 免费 · Google 地图或 Google Earth",
  "nb.mpAria": "地图上 109 个点，首尔 66・釜山 20・济州 23，每个都用 Naver Map 打开",
  "nb.f1": "<b>列表怎么来的。</b>每个景点都来自每日核验的 109 个地点：名称、区域、类型、地址、地图链接与最后核验日。营业时间、价格与当地笔记在每一处的条目里免费公开 — 不用通行证。",
  "nb.dayNote": "109 处中有 {c} 处的闭馆日已在运营方页面确认——只收录运营方公开固定闭馆日的地方。其余地点也会开出含营业时间的完整条目；地图链接仍是最终依据。",
  "nb.loadFail": "这个浏览器读不到地点清单（数据没有送达）。<a href=\"/hub/nearby/cn/\">重新加载</a>，或直接打开 109 处的地图文件：<a href=\"/free/Korea_Local_Guide_Spots_109.kml\">.kml</a>。",
  "nb.f4": "© 2026 Korea Travel Bible. <a href=\"/\">Korea Travel Bible Hub</a> · <a href=\"../../hub/nearby/\">109 处全部</a> · <a href=\"../../tools/subway-cost-calc/\">交通费计算器</a>",
  "p.starter.name": "全部 109 处 — 免费",
  "p.starter.sub": "每一处都是完整条目，附 109 钉点地图文件，免注册",
  "p.map.name": "全部 109 处 — 免费",
  "p.map.sub": "完整条目、动线、109 钉点地图文件",
  "p.kit.name": "全部 109 处 — 免费",
  "p.kit.sub": "完整条目、7 天动线、109 钉点地图文件",
  "c.paidTag": "免费",
  "u.getMap": "打开 109 处 — 免费 ↗",
  "u.getKit": "下载 109 钉点地图文件（.kml）↗",
  "u.week20": "免费・免注册",
  "up.h3": "免费 — 全部工具",
 },
 "es": {
  "nb.mpD": "Los 109 lugares de la lista están abiertos del todo: horario, precios, la cola, el punto de la foto y cómo pagar. El archivo de mapa sirve para llevar esos mismos 109 pines a tu app de mapas antes de salir del hotel.",
  "nb.mpPaid": "109 pines · gratis · Google Maps o Google Earth",
  "nb.f1": "<b>Cómo se hace la lista.</b> Cada lugar sale de los 109 puntos verificados cada día: nombre, zona, categoría, dirección, enlaces al mapa y la fecha de la última comprobación. Horario, precios y notas locales se abren en cada lugar — sin pase.",
  "nb.dayNote": "El día de cierre de {c} de los 109 lugares está confirmado en la página del operador: solo contamos los lugares con un cierre fijo publicado. El resto también abre su ficha completa con horario; el enlace al mapa manda.",
  "nb.loadFail": "La lista no se cargó en este navegador: el archivo de datos no llegó. <a href=\"/hub/nearby/es/\">Recarga la página</a> o abre el archivo de mapa de los 109 lugares: <a href=\"/free/Korea_Local_Guide_Spots_109.kml\">.kml</a>.",
  "nb.f4": "© 2026 Korea Travel Bible. <a href=\"/\">Korea Travel Bible Hub</a> · <a href=\"../../hub/nearby/\">Los 109 lugares</a> · <a href=\"../../tools/subway-cost-calc/\">Calculadora de tarifas</a>",
  "c.paidTag": "Gratis",
  "u.getMap": "Abrir los 109 lugares — gratis ↗",
  "u.getKit": "Descargar el archivo de mapa (.kml) ↗",
  "u.week20": "Gratis · sin cuenta",
  "up.h3": "Gratis — todas las herramientas",
 },
}


def js_escape(v: str) -> str:
    return v.replace("\\", "\\\\").replace("'", "\\'")


def main() -> int:
    lines = P.read_text(encoding="utf-8").split("\n")
    changed, missing = 0, []
    keys = {l: dict(d) for l, d in NEW.items()}
    for lang, (a, b) in BLOCKS.items():
        for i in range(a - 1, min(b, len(lines))):
            m = re.match(r"^(\s*)(?:'([^']+)'|\"([^\"]+)\"):(.*)$", lines[i])
            if not m:
                continue
            key = m.group(2) or m.group(3)
            if keys[lang].get(key) is not None:
                lines[i] = f"{m.group(1)}'{key}': '{js_escape(keys[lang][key])}',"
                changed += 1
                keys[lang][key] = None
        for k, v in keys[lang].items():
            if v is not None:
                missing.append((lang, k))
    P.write_text("\n".join(lines), encoding="utf-8")
    print(f"rewrote {changed} lines")
    if missing:
        print("not found:", missing)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
