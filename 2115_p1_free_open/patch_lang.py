#!/usr/bin/env python3
"""Rewrite the hub interface strings for the 2026-12-14 P1 free-open release.

Every place, every line and every tool is free (#111224), and the numbers have one
source: 109 places checked — 101 daily + 8 street-level anchors weekly. This script
replaces whole string lines inside hub/lang.js so the five language blocks cannot
drift apart, and fails loudly when a key is missing.
"""
import re, sys, json
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "hub" / "lang.js"
BLOCKS = {"en": (5, 232), "ja": (233, 459), "tw": (460, 686), "cn": (687, 917), "es": (918, 1130)}

FREE = "109 places, 39 Korean lines and every tool — all free, no sign-up, no payment."

NEW = {
 "en": {
  "c.freeLb": "Free — every tool",
  "c.paidLb": "Free — no pass needed",
  "c.priceNote": "There is no pass and no price: all 109 places, the 39 Korean lines and every tool are free, with no account. The 109-pin map file (.kml) is a free download too.",
  "m.diff.nearby": FREE,
  "m.diff.around": FREE,
  "m.diff.speak": FREE,
  "free.nearby.name": "All 109 places — open in full, free",
  "free.nearby.sub": "Every one of the 109 places in Seoul, Busan and Jeju opens in full: the name in Korean, the address, both map links, hours, prices, the queue, the photo spot and how to pay. No sign-up and no payment.",
  "free.nearby.btn": "Open the 109 places",
  "free.speak.name": "Korean lines to speak &amp; show — all 39, free",
  "free.speak.sub": "All 39 checked lines open: restaurant, allergy, taxi, hotel, pharmacy, pay and emergency. Tap one and the screen becomes one sentence in big type.",
  "free.speak.btn": "Open the 39 lines",
  "title.nearby": "Find nearby: 109 checked places, all free (Seoul·Busan·Jeju)",
  "title.speak": "Korean lines to speak &amp; show: all 39 phrases, free",
  "home.sub": "Airport to city, which transit card pays off, the tax refund and 109 places re-checked every day (101 daily + 8 weekly; last 14 Dec). Seoul travel, solved on one page — all of it free, no sign-up.",
  "home.t1d": "109 places · all free",
  "home.t3d": "39 lines · all free",
  "home.f3": "More from Korea Travel Bible: <a href=\"../hub/nearby/\">All 109 places</a> · <a href=\"../tools/subway-cost-calc/\">Transit cost calculator</a> · <a href=\"../tools/order-card/\">Korean order &amp; allergy card</a> · <a href=\"../en/\">Transit, tax &amp; payment cheat sheet</a> · <a href=\"https://seoultravelinsider.blogspot.com/\" target=\"_blank\" rel=\"noopener\">The weekly English blog ↗</a>",
  "nb.sub": "Seoul, Busan and Jeju: <b>109 places, all open in full and free</b> — hours, prices, the queue, the photo spot and how to pay — last checked <b id=\"covDate\">2026-12-14</b> (101 daily, the other 8 street-level anchors weekly).",
  "nb.about": "<b>All of it is free.</b> <span id=\"covNote\">109 of 109 verified — 101 re-checked daily, the remaining 8 street-level anchors weekly</span>. Every place opens in full: the day-1 route (7 stops), the other 102, the 39 Korean lines and every tool. No pass, no sign-up, no payment.",
  "nb.aboutT": "What is free, and how we check it",
  "lk.k": "Free to read",
  "lk.hint": "No pass to open",
  "lk.nearbyTitle": "All 109 places are open",
  "lk.nearbyBody": "Every one of the {t} places opens in full, free.",
  "lk.speakTitle": "All 39 lines are open",
  "lk.speakBody": "Every line opens, free — the six you may need first and the other 33.",
  "lk.aroundTitle": "Every fare is open",
  "lk.aroundBody": "The airport rows, the late-night buses and the A→B tool are all free.",
  "lk.note": "Free · no account · no payment.",
  "nb.lockBtn": "Open the place",
  "nb.lockNote": "Every one of the {t} places is open, free.",
  "ar.sub": "The airport leg with real 2026 fares, or any two points on the map. Every train, bus and late-night row is free to read, and the A→B tool is free too. Every fare carries the date it was checked.",
  "ar.airLead": "Four ways in, every one of them free to read: the two AREX route cards, the airport limousines and the late-night buses. The airport leg is paid separately from any Seoul pass — the Climate Card cannot be used to board at Incheon T1 or T2.",
  "ar.nightLock": "<b>Landing after 01:40?</b> The next departure at your stop is listed below, free — routes, fares and first–last times too.",
  "sp.sub": "Checked Korean lines by situation — all 39 are free. Tap one and the screen becomes one sentence in big type — turn the phone around and let them read it.",
  "sp.lockSub": "",
 },
 "ja": {
  "c.freeLb": "無料 — 全ツール",
  "c.paidLb": "無料 — パス不要",
  "c.priceNote": "パスも料金もありません。109か所・韓国語39フレーズ・全ツールを、登録なしで無料で使えます。109ピンの地図ファイル（.kml）も無料ダウンロードです。",
  "m.diff.nearby": "109か所・韓国語39フレーズ・全ツール——登録も支払いもなく、すべて無料。",
  "m.diff.around": "109か所・韓国語39フレーズ・全ツール——登録も支払いもなく、すべて無料。",
  "m.diff.speak": "109か所・韓国語39フレーズ・全ツール——登録も支払いもなく、すべて無料。",
  "free.nearby.name": "全109か所 — 記事まで全部、無料",
  "free.nearby.sub": "ソウル・釜山・済州の109か所すべてが記事まで開きます。韓国語名・住所・2つの地図リンク・営業時間・料金・行列・写真スポット・支払い方。登録も支払いも不要です。",
  "free.nearby.btn": "109か所を開く",
  "free.speak.name": "見せる韓国語 — 39フレーズ全部、無料",
  "free.speak.sub": "確認済み39フレーズが全部開きます。レストラン・アレルギー・タクシー・ホテル・薬局・支払い・緊急。1つ押すと画面が大きな1文になります。",
  "free.speak.btn": "39フレーズを開く",
  "title.nearby": "近くを探す｜109か所すべて無料（ソウル・釜山・済州）",
  "title.speak": "見せる韓国語：39フレーズすべて無料",
  "home.sub": "仁川から市内への行き方、交通カードの選び方、免税の手続き、毎日確認している109か所（毎日101か所＋週1回8か所・最終 12-14）。ソウル旅行で迷うところを1ページに — すべて無料、登録不要。",
  "home.t1d": "109か所・すべて無料",
  "home.t3d": "39フレーズ・すべて無料",
  "home.f3": "Korea Travel Bible のほか: <a href=\"../hub/nearby/\">109か所すべて</a> · <a href=\"../tools/subway-cost-calc/\">交通費計算</a> · <a href=\"../tools/order-card/\">韓国語の注文・アレルギーカード</a> · <a href=\"../ja/\">交通・免税・支払いのチートシート</a>",
  "nb.sub": "ソウル・釜山・済州 <b>109か所すべてが無料で記事まで開きます</b> — 営業時間・料金・行列・写真スポット・支払い方。最終確認 <b id=\"covDate\">2026-12-14</b>（毎日101か所、残り8か所は週1回）。",
  "nb.about": "<b>全部無料です。</b> <span id=\"covNote\">109か所すべて確認済み — 101か所は毎日、残り8か所の路上アンカーは週1回</span>。1日目ルート（7か所）も残り102か所も記事まで開き、韓国語39フレーズと全ツールも無料。パスも登録も支払いもありません。",
  "nb.aboutT": "無料の範囲と、確認のしかた",
  "lk.k": "無料で読めます",
  "lk.hint": "パス不要",
  "lk.nearbyTitle": "109か所すべて開いています",
  "lk.nearbyBody": "{t}か所すべてが記事まで無料で開きます。",
  "lk.speakTitle": "39フレーズすべて開いています",
  "lk.speakBody": "最初に使う6つも残り33も、すべて無料で開きます。",
  "lk.aroundTitle": "運賃はすべて開いています",
  "lk.aroundBody": "空港の路線も深夜バスもA→Bツールも、すべて無料です。",
  "lk.note": "無料・アカウント不要・支払い不要。",
  "nb.lockBtn": "この場所を開く",
  "nb.lockNote": "{t}か所すべてが無料で開いています。",
  "ar.sub": "空港からの移動を2026年の実運賃で、または地図上の2地点。電車・バス・深夜バスのすべてが無料で読め、A→Bツールも無料です。運賃には確認日を添えています。",
  "ar.airLead": "入り方は4つ、どれも無料で読めます。AREX2本の運賃カード、リムジン、深夜バス。空港区間はソウルのパスとは別料金です — 気候カードは仁川T1・T2では使えません。",
  "ar.nightLock": "<b>01:40以降の到着ですか？</b> 次の便は下に無料で載っています — 路線・運賃・始発終電も。",
  "sp.sub": "状況別の確認済み韓国語 — 39フレーズすべて無料です。1つ押すと画面が大きな1文になります。スマホを向けて読んでもらいましょう。",
  "sp.lockSub": "",
 },
 "tw": {
  "c.freeLb": "免費 — 全部工具",
  "c.paidLb": "免費 — 免通行證",
  "c.priceNote": "沒有通行證、也沒有價格：109 處地點、39 句韓語、全部工具都免費，免註冊。109 釘點地圖檔（.kml）也是免費下載。",
  "m.diff.nearby": "109 處地點、39 句韓語、全部工具——完全免費，免註冊、免付費。",
  "m.diff.around": "109 處地點、39 句韓語、全部工具——完全免費，免註冊、免付費。",
  "m.diff.speak": "109 處地點、39 句韓語、全部工具——完全免費，免註冊、免付費。",
  "free.nearby.name": "全部 109 處 — 條目全開，免費",
  "free.nearby.sub": "首爾、釜山、濟州的 109 處全部開到完整條目：韓文名、地址、兩個地圖連結、營業時間、價格、排隊、拍照點、怎麼付錢。免註冊、免付費。",
  "free.nearby.btn": "打開 109 處",
  "free.speak.name": "給店員看的韓語 — 39 句全部免費",
  "free.speak.sub": "39 句查核過的韓語全部開放：餐廳、過敏、計程車、飯店、藥局、付款、緊急。點一句，畫面就變成大字的一句話。",
  "free.speak.btn": "打開 39 句",
  "title.nearby": "找附近：109 處查核地點，全部免費（首爾・釜山・濟州）",
  "title.speak": "給店員看的韓語：39 句全部免費",
  "home.sub": "仁川到市區、交通卡買哪張、退稅怎麼辦、每天核對的 109 處（每日 101 處＋每週 8 處，最近 12-14）。首爾旅遊最容易卡住的幾件事，一頁講清楚——全部免費，不用註冊。",
  "home.t1d": "109 處・全部免費",
  "home.t3d": "39 句・全部免費",
  "home.f3": "Korea Travel Bible 其他內容：<a href=\"../hub/nearby/\">109 處全部</a> · <a href=\"../tools/subway-cost-calc/\">車資計算</a> · <a href=\"../tools/order-card/\">韓語點餐與過敏卡</a> · <a href=\"../tw/\">交通・退稅・付款小抄</a>",
  "nb.sub": "首爾、釜山、濟州 <b>109 處全部免費開到完整條目</b> — 營業時間、價格、排隊、拍照點、怎麼付錢。最後核對 <b id=\"covDate\">2026-12-14</b>（每日 101 處，其餘 8 處每週）。",
  "nb.about": "<b>全部免費。</b> <span id=\"covNote\">109 處全部查核完成 — 101 處每日、其餘 8 處街邊點位每週</span>。第一天路線（7 處）與其餘 102 處都開到完整條目，39 句韓語與全部工具也免費。沒有通行證、不用註冊、不用付費。",
  "nb.aboutT": "免費範圍與查證方式",
  "lk.k": "免費閱讀",
  "lk.hint": "不用通行證",
  "lk.nearbyTitle": "109 處全部開放",
  "lk.nearbyBody": "{t} 處全部免費開到完整條目。",
  "lk.speakTitle": "39 句全部開放",
  "lk.speakBody": "最先用得到的 6 句與其餘 33 句，全部免費開放。",
  "lk.aroundTitle": "票價全部開放",
  "lk.aroundBody": "機場路線、深夜巴士與 A→B 工具全部免費。",
  "lk.note": "免費・免帳號・免付費。",
  "nb.lockBtn": "打開這一處",
  "nb.lockNote": "{t} 處全部免費開放。",
  "ar.sub": "用 2026 年實際票價看機場到市區，或地圖上任意兩點。電車、巴士、深夜巴士全部免費閱讀，A→B 工具也免費。每筆票價都附核對日期。",
  "ar.airLead": "四種進市區的方式，全部免費閱讀：兩張 AREX 票價卡、機場巴士、深夜巴士。機場區間與首爾通行證分開計費 — 氣候卡不能在仁川 T1、T2 上車。",
  "ar.nightLock": "<b>01:40 之後才落地？</b> 下一班車就寫在下面，免費 — 路線、票價、首末班時間都有。",
  "sp.sub": "依情境查核過的韓語 — 39 句全部免費。點一句，畫面就變成大字的一句話，把手機轉過去讓對方讀。",
  "sp.lockSub": "",
 },
 "cn": {
  "c.freeLb": "免费 — 全部工具",
  "c.paidLb": "免费 — 免通行证",
  "c.priceNote": "没有通行证，也没有价格：109 处地点、39 句韩语、全部工具都免费，免注册。109 钉点地图文件（.kml）也免费下载。",
  "m.diff.nearby": "109 处地点、39 句韩语、全部工具——完全免费，免注册、免付费。",
  "m.diff.around": "109 处地点、39 句韩语、全部工具——完全免费，免注册、免付费。",
  "m.diff.speak": "109 处地点、39 句韩语、全部工具——完全免费，免注册、免付费。",
  "free.nearby.name": "全部 109 处 — 条目全开，免费",
  "free.nearby.sub": "首尔、釜山、济州的 109 处全部开到完整条目：韩文名、地址、两个地图链接、营业时间、价格、排队、拍照点、怎么付钱。免注册、免付费。",
  "free.nearby.btn": "打开 109 处",
  "free.speak.name": "给店员看的韩语 — 39 句全部免费",
  "free.speak.sub": "39 句核对过的韩语全部开放：餐厅、过敏、出租车、酒店、药店、付款、紧急。点一句，画面就变成大字的一句话。",
  "free.speak.btn": "打开 39 句",
  "title.nearby": "找附近：109 处核验地点，全部免费（首尔・釜山・济州）",
  "title.speak": "给店员看的韩语：39 句全部免费",
  "home.sub": "仁川到市区、交通卡买哪张、退税怎么办、每天核验的 109 处（每日 101 处＋每周 8 处，最近 12-14）。首尔旅行最容易卡住的几件事，一页讲清楚——全部免费，不用注册。",
  "home.t1d": "109 处・全部免费",
  "home.t3d": "39 句・全部免费",
  "home.f3": "Korea Travel Bible 其他内容：<a href=\"../hub/nearby/\">109 处全部</a> · <a href=\"../tools/subway-cost-calc/\">车费计算</a> · <a href=\"../tools/order-card/\">韩语点餐与过敏卡</a> · <a href=\"../cn/\">交通・退税・付款小抄</a>",
  "nb.sub": "首尔、釜山、济州 <b>109 处全部免费开到完整条目</b> — 营业时间、价格、排队、拍照点、怎么付钱。最后核验 <b id=\"covDate\">2026-12-14</b>（每日 101 处，其余 8 处每周）。",
  "nb.about": "<b>全部免费。</b> <span id=\"covNote\">109 处全部核验完成 — 101 处每日、其余 8 处街边点位每周</span>。第一天路线（7 处）与其余 102 处都开到完整条目，39 句韩语与全部工具也免费。没有通行证、不用注册、不用付费。",
  "nb.aboutT": "免费范围与核实方式",
  "lk.k": "免费阅读",
  "lk.hint": "不用通行证",
  "lk.nearbyTitle": "109 处全部开放",
  "lk.nearbyBody": "{t} 处全部免费开到完整条目。",
  "lk.speakTitle": "39 句全部开放",
  "lk.speakBody": "最先用得到的 6 句与其余 33 句，全部免费开放。",
  "lk.aroundTitle": "票价全部开放",
  "lk.aroundBody": "机场路线、深夜巴士与 A→B 工具全部免费。",
  "lk.note": "免费・免账号・免付费。",
  "nb.lockBtn": "打开这一处",
  "nb.lockNote": "{t} 处全部免费开放。",
  "ar.sub": "用 2026 年实际票价看机场到市区，或地图上任意两点。电车、巴士、深夜巴士全部免费阅读，A→B 工具也免费。每笔票价都附核验日期。",
  "ar.airLead": "四种进市区的方式，全部免费阅读：两张 AREX 票价卡、机场巴士、深夜巴士。机场区间与首尔通行证分开计费 — 气候卡不能在仁川 T1、T2 上车。",
  "ar.nightLock": "<b>01:40 之后才落地？</b> 下一班车就写在下面，免费 — 路线、票价、首末班时间都有。",
  "sp.sub": "按情境核对过的韩语 — 39 句全部免费。点一句，画面就变成大字的一句话，把手机转过去让对方读。",
  "sp.lockSub": "",
 },
 "es": {
  "c.freeLb": "Gratis — todas las herramientas",
  "c.paidLb": "Gratis — sin pase",
  "c.priceNote": "No hay pase ni precio: los 109 lugares, las 39 frases en coreano y todas las herramientas son gratis, sin cuenta. El archivo de mapa con los 109 pines (.kml) también se descarga gratis.",
  "m.diff.nearby": "109 lugares, 39 frases en coreano y todas las herramientas: todo gratis, sin registro y sin pago.",
  "m.diff.around": "109 lugares, 39 frases en coreano y todas las herramientas: todo gratis, sin registro y sin pago.",
  "m.diff.speak": "109 lugares, 39 frases en coreano y todas las herramientas: todo gratis, sin registro y sin pago.",
  "free.nearby.name": "Los 109 lugares — abiertos del todo, gratis",
  "free.nearby.sub": "Los 109 lugares de Seúl, Busan y Jeju se abren enteros: el nombre en coreano, la dirección, los dos enlaces de mapa, el horario, los precios, la cola, el punto de la foto y cómo pagar. Sin registro y sin pago.",
  "free.nearby.btn": "Abrir los 109 lugares",
  "free.speak.name": "Frases en coreano para mostrar — las 39, gratis",
  "free.speak.sub": "Las 39 frases verificadas están abiertas: restaurante, alergias, taxi, hotel, farmacia, pago y emergencias. Toca una y la pantalla se convierte en una frase en letra grande.",
  "free.speak.btn": "Abrir las 39 frases",
  "title.nearby": "Buscar cerca: 109 lugares verificados, todos gratis (Seúl·Busan·Jeju)",
  "title.speak": "Frases en coreano para mostrar: las 39, gratis",
  "home.sub": "Del aeropuerto a la ciudad, qué tarjeta de transporte conviene, la devolución de impuestos y 109 lugares revisados cada día (101 a diario + 8 cada semana; último 14 dic). Seúl resuelto en una página: todo gratis, sin registro.",
  "home.t1d": "109 lugares · todos gratis",
  "home.t3d": "39 frases · todas gratis",
  "home.f3": "Más de Korea Travel Bible: <a href=\"../hub/nearby/\">Los 109 lugares</a> · <a href=\"../tools/subway-cost-calc/\">Calculadora de transporte</a> · <a href=\"../tools/order-card/\">Tarjeta coreana para pedir y alergias</a> · <a href=\"../es/\">Chuleta de transporte, tasas y pago</a>",
  "nb.sub": "Seúl, Busan y Jeju: <b>109 lugares, todos abiertos y gratis</b> — horario, precios, la cola, el punto de la foto y cómo pagar — última revisión <b id=\"covDate\">2026-12-14</b> (101 a diario, los otros 8 cada semana).",
  "nb.about": "<b>Todo es gratis.</b> <span id=\"covNote\">109 de 109 verificados — 101 revisados a diario y los otros 8 puntos de calle cada semana</span>. Cada lugar se abre entero: la ruta del día 1 (7 paradas), los otros 102, las 39 frases y todas las herramientas. Sin pase, sin registro y sin pago.",
  "nb.aboutT": "Qué es gratis y cómo lo comprobamos",
  "lk.k": "Gratis de leer",
  "lk.hint": "Sin pase",
  "lk.nearbyTitle": "Los 109 lugares están abiertos",
  "lk.nearbyBody": "Los {t} lugares se abren enteros y gratis.",
  "lk.speakTitle": "Las 39 frases están abiertas",
  "lk.speakBody": "Las seis que puedes necesitar primero y las otras 33: todas abiertas y gratis.",
  "lk.aroundTitle": "Todas las tarifas están abiertas",
  "lk.aroundBody": "Las líneas del aeropuerto, los buses nocturnos y la herramienta A→B son gratis.",
  "lk.note": "Gratis · sin cuenta · sin pago.",
  "nb.lockBtn": "Abrir el lugar",
  "nb.lockNote": "Los {t} lugares están abiertos y gratis.",
  "ar.sub": "El trayecto del aeropuerto con tarifas reales de 2026, o dos puntos cualquiera del mapa. Todos los trenes, buses y buses nocturnos son gratis de leer, y la herramienta A→B también. Cada tarifa lleva la fecha en que se comprobó.",
  "ar.airLead": "Cuatro maneras de entrar, todas gratis de leer: las dos tarjetas de tarifas de AREX, los autobuses del aeropuerto y los nocturnos. El tramo del aeropuerto se paga aparte de cualquier pase de Seúl: la Climate Card no sirve para subir en Incheon T1 ni T2.",
  "ar.nightLock": "<b>¿Aterrizas después de la 01:40?</b> La siguiente salida en tu parada está abajo, gratis: rutas, tarifas y primera–última hora.",
  "sp.sub": "Frases en coreano verificadas por situación: las 39 son gratis. Toca una y la pantalla se convierte en una frase en letra grande; gira el teléfono y que la lean.",
  "sp.lockSub": "",
 },
}


def js_escape(v: str) -> str:
    return v.replace("\\", "\\\\").replace("'", "\\'")


def main() -> int:
    # es has no speak/around screen of its own (there is no /hub/speak/es or
    # /hub/around/es), and sp.lockSub no longer exists: those keys are not in the
    # Spanish or English dictionaries and must not fail the run.
    optional = {("es", "m.diff.around"), ("es", "m.diff.speak"),
                ("es", "free.speak.name"), ("es", "free.speak.sub"),
                ("es", "free.speak.btn"), ("es", "title.speak"),
                ("es", "home.t1d"), ("es", "home.t3d"), ("es", "home.f3"),
                ("es", "ar.sub"), ("es", "ar.airLead"), ("es", "ar.nightLock"),
                ("es", "sp.sub")}
    keys = {l: {k: v for k, v in d.items() if k != "sp.lockSub" and (l, k) not in optional}
            for l, d in NEW.items()}
    lines = P.read_text(encoding="utf-8").split("\n")
    changed, missing = 0, []
    for lang, (a, b) in BLOCKS.items():
        for i in range(a - 1, min(b, len(lines))):
            m = re.match(r"^(\s*)'([^']+)':(.*)$", lines[i])
            if not m:
                continue
            key = m.group(2)
            if keys[lang].get(key) is not None:
                lines[i] = f"{m.group(1)}'{key}': '{js_escape(keys[lang][key])}',"
                changed += 1
                keys[lang][key] = None  # type: ignore
        for k, v in keys[lang].items():
            if v is not None:
                missing.append((lang, k))
    P.write_text("\n".join(lines), encoding="utf-8")
    print(f"rewrote {changed} string lines")
    if missing:
        print("keys not found:", missing, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
