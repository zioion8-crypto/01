#!/usr/bin/env python3
"""Second pass of the 2026-12-15 price work, after ebcd9836.

Two things were still wrong after the first pass.

1) Welcome Pickups was sold as "at the taxi-line price". It is not. The partner's
   own Seoul route page prices the ICN → city-centre sedan at EUR 98 by day and
   EUR 123 from 22:00 (USD 106 / 134 on the same page's USD table), while a
   metered taxi to Myeongdong is ₩56,000–63,000 in this repo's own
   airport-transfer data and the fixed zone fare is ₩75,000–95,000. So the
   headline becomes what the partner actually sells — a fixed fare per car, paid
   before you land — and the number becomes a range, ~$105–135 a car (day →
   night), which is also the only version that stays true when the euro moves.

2) The same class of price was still printed to the cent elsewhere: the data eSIM
   ($1.59) and the AREX Express ($8.60 / $8.69) on /hub/nearby/ in five
   languages, /tools/order-card/, /tools/subway-cost-calc/,
   /tools/seoul-transit-map/, the cheat sheet ($8.60, $18.49 / $21.89) and eight
   pSEO articles. They now use the ranges the first pass settled on — ~$3–5 for
   the data-only eSIM, ~$8–9 for the AREX Express — next to the operator's own
   won prices, which do not move: ₩4,750 all-stop, ₩13,000 express, ₩29,000 at
   the tower booth.

   A range also retires the "12% off the walk-up price" arithmetic that had been
   derived from one day's screenshot: what a platform takes off depends on the
   rate and the promotion, so the line says so.

Nothing here invents a price. Every range is the one commit ebcd9836 already
established, and the exact figures left alone (the $50 DMZ tour, the $51.65 /
$27.90 day tours, the KTX article's markup table) only lose their fake cents
where that was a one-line fix, or keep the analysis they were computed for.

Idempotent: a string already replaced is skipped and counted.

Usage:  python scripts/patch_price_ranges_2_20261215.py [--root .]
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

# ---------------------------------------------------------------- 1. pickups
PICKUP = [
    # the two English homes (/ and /en/)
    ("index.html",
     '<b class="ktb-jn-l">Pre-book a pickup at the taxi-line price&nbsp;↗</b>'
     '<span class="ktb-jn-v">flat prepaid fare, English-speaking driver · Welcome Pickups</span>',
     '<b class="ktb-jn-l">A fixed fare per car, paid before you land&nbsp;↗</b>'
     '<span class="ktb-jn-v">~$105–135 a car · English-speaking driver · Welcome Pickups</span>'),
    ("en/index.html",
     '<b class="ktb-jn-l">Pre-book a pickup at the taxi-line price&nbsp;↗</b>'
     '<span class="ktb-jn-v">flat prepaid fare, English-speaking driver · Welcome Pickups</span>',
     '<b class="ktb-jn-l">A fixed fare per car, paid before you land&nbsp;↗</b>'
     '<span class="ktb-jn-v">~$105–135 a car · English-speaking driver · Welcome Pickups</span>'),
    ("ja/index.html",
     '<b class="ktb-jn-l">空港送迎を事前予約（タクシー定価）&nbsp;↗</b>'
     '<span class="ktb-jn-v">定額前払い・英語ドライバー · Welcome Pickups</span>',
     '<b class="ktb-jn-l">空港送迎を事前予約（定額・1台ごと）&nbsp;↗</b>'
     '<span class="ktb-jn-v">1台 約$105–135・英語ドライバー · Welcome Pickups</span>'),
    ("tw/index.html",
     '<b class="ktb-jn-l">機場接送事前預約（計程車跳表價）&nbsp;↗</b>'
     '<span class="ktb-jn-v">固定價預付・英語司機 · Welcome Pickups</span>',
     '<b class="ktb-jn-l">機場接送事前預約（固定價・每車計價）&nbsp;↗</b>'
     '<span class="ktb-jn-v">每車約 US$105–135・英語司機 · Welcome Pickups</span>'),
    ("cn/index.html",
     '<b class="ktb-jn-l">提前预约接机（按出租车打表价）&nbsp;↗</b>'
     '<span class="ktb-jn-v">一口价预付・英语司机 · Welcome Pickups</span>',
     '<b class="ktb-jn-l">提前预约接机（固定价・按车计价）&nbsp;↗</b>'
     '<span class="ktb-jn-v">每车约 $105–135・英语司机 · Welcome Pickups</span>'),
    ("es/index.html",
     '<b class="ktb-jn-l">Recogida reservada al precio del taxi&nbsp;↗</b>'
     '<span class="ktb-jn-v">tarifa fija pagada por adelantado, conductor que habla inglés · Welcome Pickups</span>',
     '<b class="ktb-jn-l">Recogida reservada, tarifa fija por coche&nbsp;↗</b>'
     '<span class="ktb-jn-v">unos US$105–135 por coche · conductor que habla inglés · Welcome Pickups</span>'),
    # /cn/night-arrival/ — the same claim in the CTA above the night-bus table
    ("cn/night-arrival/index.html", "<b>按出租车价格预约接机 ↗</b>", "<b>固定价预约接机（按车计价）↗</b>"),
    # /tools/night-arrival/ — the English default, then the four I18N tables
    ("tools/night-arrival/index.html", "Airport pickup at the taxi price, booked in advance ↗",
     "Airport pickup at a fixed fare per car, booked in advance ↗"),
    ("tools/night-arrival/index.html", "タクシー定価の空港送迎を事前予約 ↗",
     "空港送迎を定額で事前予約（1台ごと）↗"),
    ("tools/night-arrival/index.html", "以計程車定價預約機場接送 ↗", "以固定價預約機場接送（每車計價）↗"),
    ("tools/night-arrival/index.html", "按出租车价格预约接机 ↗", "固定价预约接机（按车计价）↗"),
    ("tools/night-arrival/index.html", "Recogida en el aeropuerto al precio del taxi, reservada ↗",
     "Recogida en el aeropuerto a tarifa fija por coche, reservada ↗"),
    # the text tables the night-arrival pages are built from
    ("scripts/night_arrival_text_en.py",
     '"cta_title": "Airport pickup at the taxi price, booked in advance ↗"',
     '"cta_title": "Airport pickup at a fixed fare per car, booked in advance ↗"'),
    ("scripts/night_arrival_text_ja_tw_cn_es.py", '"cta_title": "タクシー定価の空港送迎を事前予約 ↗"',
     '"cta_title": "空港送迎を定額で事前予約（1台ごと）↗"'),
    ("scripts/night_arrival_text_ja_tw_cn_es.py", '"cta_title": "以計程車定價預約機場接送 ↗"',
     '"cta_title": "以固定價預約機場接送（每車計價）↗"'),
    ("scripts/night_arrival_text_ja_tw_cn_es.py", '"cta_title": "按出租车价格预约接机 ↗"',
     '"cta_title": "固定价预约接机（按车计价）↗"'),
    ("scripts/night_arrival_text_ja_tw_cn_es.py", '"cta_title": "Recogida en el aeropuerto al precio del taxi, reservada ↗"',
     '"cta_title": "Recogida en el aeropuerto a tarifa fija por coche, reservada ↗"'),
    # /hub/booking/ card copy lives in booking_text.py; build_booking.py is
    # re-run after this, so the five pages are the same edit.
    ("scripts/booking_text.py",
     '"tPw": "A pre-booked pickup at the taxi-line price",\n  "fPw": "flat prepaid fare · English-speaking driver",',
     '"tPw": "A fixed fare per car, paid before you land",\n  "fPw": "~$105–135 a car · English-speaking driver",'),
    ("scripts/booking_text.py",
     '"tPw": "Recogida reservada al precio de la cola de taxis",\n  "fPw": "tarifa plana prepagada · conductor que habla inglés",',
     '"tPw": "Recogida reservada, tarifa fija por coche",\n  "fPw": "unos US$105–135 por coche · conductor que habla inglés",'),
    ("scripts/booking_text.py",
     '"tPw": "タクシー乗り場と同じ価格の事前予約送迎",\n  "fPw": "定額前払い · 英語対応のドライバー",',
     '"tPw": "事前予約の空港送迎（定額・1台ごと）",\n  "fPw": "1台 約$105–135 · 英語対応のドライバー",'),
    ("scripts/booking_text.py",
     '"tPw": "計程車排隊價的預約接送",\n  "fPw": "定額預付 · 英語司機",',
     '"tPw": "固定價的預約接送（每車計價）",\n  "fPw": "每車約 US$105–135 · 英語司機",'),
    ("scripts/booking_text.py",
     '"tPw": "出租车排队价的预约接送",\n  "fPw": "定额预付 · 英语司机",',
     '"tPw": "固定价的预约接送（按车计价）",\n  "fPw": "每车约 $105–135 · 英语司机",'),
]

# ------------------------------------------------------- 2. prices as ranges
# (file, old, new, expected count or None). Where the same string appears in two
# languages' tables, the anchor carries the neighbouring keys so only one of
# them matches.
PRICES = [
    # ---- /hub/nearby/ (five editions)
    ("hub/nearby/index.html", "Korean data eSIM — from $1.59 · Klook", "Korean data eSIM — ~$3–5 · Klook", 1),
    ("hub/nearby/index.html", "AREX express, Incheon → Seoul Station — $8.69 · Klook",
     "AREX express, Incheon → Seoul Station — ~$8–9 · Klook", 1),
    ("hub/nearby/ja/index.html", "韓国データeSIM — $1.59から · Klook", "韓国データeSIM — 約$3–5 · Klook", 1),
    ("hub/nearby/ja/index.html", "AREX直通 仁川→ソウル駅 — $8.69 · Klook", "AREX直通 仁川→ソウル駅 — 約$8–9 · Klook", 1),
    ("hub/nearby/tw/index.html", "韓國上網 eSIM — $1.59 起 · Klook", "韓國上網 eSIM — 約 $3–5 · Klook", 1),
    ("hub/nearby/tw/index.html", "AREX 直達車 仁川→首爾站 — $8.69 · Klook", "AREX 直達車 仁川→首爾站 — 約 $8–9 · Klook", 1),
    ("hub/nearby/cn/index.html", "韩国上网 eSIM — $1.59 起 · Klook", "韩国上网 eSIM — 约 $3–5 · Klook", 1),
    ("hub/nearby/cn/index.html", "AREX 直达列车 仁川→首尔站 — $8.69 · Klook", "AREX 直达列车 仁川→首尔站 — 约 $8–9 · Klook", 1),
    ("hub/nearby/es/index.html", "eSIM de datos para Corea — desde US$1,59 · Klook",
     "eSIM de datos para Corea — unos US$3–5 · Klook", 1),
    ("hub/nearby/es/index.html", "AREX exprés, Incheon → Estación de Seúl — US$8,69 · Klook",
     "AREX exprés, Incheon → Estación de Seúl — unos US$8–9 · Klook", 1),

    # ---- /tools/order-card/
    ("tools/order-card/index.html", "eSIM from $1.59 ↗", "eSIM ~$3–5 ↗", 2),
    ("tools/order-card/index.html", "AREX Express $8.69 ↗", "AREX Express ~$8–9 ↗", 2),
    ("tools/order-card/index.html", "Korean data eSIM — from $1.59 · Klook", "Korean data eSIM — ~$3–5 · Klook", 2),
    ("tools/order-card/index.html", "AREX express to Seoul Station — $8.69 · Klook",
     "AREX express to Seoul Station — ~$8–9 · Klook", 2),
    ("tools/order-card/index.html", 'affEsim:"eSIM desde US$1,59 ↗",affArex:"AREX Express US$8,69 ↗"',
     'affEsim:"eSIM unos US$3–5 ↗",affArex:"AREX Express unos US$8–9 ↗"', 1),
    ("tools/order-card/index.html", "eSIM de datos para Corea — desde US$1,59 · Klook",
     "eSIM de datos para Corea — unos US$3–5 · Klook", 1),
    ("tools/order-card/index.html", "AREX exprés a la Estación de Seúl — US$8,69 · Klook",
     "AREX exprés a la Estación de Seúl — unos US$8–9 · Klook", 1),
    ("tools/order-card/index.html", 'affEsim:"eSIM $1.59から ↗",affArex:"AREX直通 $8.69 ↗"',
     'affEsim:"eSIM 約$3–5 ↗",affArex:"AREX直通 約$8–9 ↗"', 1),
    ("tools/order-card/index.html", "韓国データeSIM — $1.59から · Klook", "韓国データeSIM — 約$3–5 · Klook", 1),
    ("tools/order-card/index.html", "AREX直通列車 仁川→ソウル駅 — $8.69 · Klook",
     "AREX直通列車 仁川→ソウル駅 — 約$8–9 · Klook", 1),
    ("tools/order-card/index.html", 'affEsim:"eSIM $1.59 起 ↗",affArex:"AREX 直達 $8.69 ↗"',
     'affEsim:"eSIM 約 $3–5 ↗",affArex:"AREX 直達 約 $8–9 ↗"', 1),
    ("tools/order-card/index.html", "韓國上網 eSIM — $1.59 起 · Klook", "韓國上網 eSIM — 約 $3–5 · Klook", 1),
    ("tools/order-card/index.html", "AREX 直達車 仁川→首爾站 — $8.69 · Klook",
     "AREX 直達車 仁川→首爾站 — 約 $8–9 · Klook", 1),
    ("tools/order-card/index.html", 'affEsim:"eSIM $1.59 起 ↗",affArex:"AREX 直达 $8.69 ↗"',
     'affEsim:"eSIM 约 $3–5 ↗",affArex:"AREX 直达 约 $8–9 ↗"', 1),
    ("tools/order-card/index.html", "韩国上网 eSIM — $1.59 起 · Klook", "韩国上网 eSIM — 约 $3–5 · Klook", 1),
    ("tools/order-card/index.html", "AREX 直达列车 仁川→首尔站 — $8.69 · Klook",
     "AREX 直达列车 仁川→首尔站 — 约 $8–9 · Klook", 1),

    # ---- /tools/subway-cost-calc/
    ("tools/subway-cost-calc/index.html", "Klook $8.69 ↗", "Klook ~$8–9 ↗", 2),
    ("tools/subway-cost-calc/index.html", "AREX Express from US$8.69 — the same ₩13,000 ride",
     "AREX Express ~$8–9 — the same ₩13,000 ride", 2),
    ("tools/subway-cost-calc/index.html",
     "₩13,000 at the counter, from $8.60 online (12% off the walk-up price)",
     "₩13,000 at the counter, about $8–9 online (a few percent off the walk-up price)", 2),
    ("tools/subway-cost-calc/index.html", "Klook — from US$8.69 ↗", "Klook — ~$8–9 ↗", 2),
    ("tools/subway-cost-calc/index.html", "KKday — from US$8.60 ↗", "KKday — ~$8–9 ↗", 2),
    ("tools/subway-cost-calc/index.html", "AREX exprés desde US$8,69: el mismo viaje de ₩13.000",
     "AREX exprés unos US$8–9: el mismo viaje de ₩13.000", 1),
    ("tools/subway-cost-calc/index.html",
     "₩13.000 en la taquilla, desde US$8,60 online (12% menos que en ventanilla)",
     "₩13.000 en la taquilla, unos US$8–9 online (algo menos que en ventanilla)", 1),
    ("tools/subway-cost-calc/index.html", "Klook — desde US$8,69 ↗", "Klook — unos US$8–9 ↗", 1),
    ("tools/subway-cost-calc/index.html", "KKday — desde US$8,60 ↗", "KKday — unos US$8–9 ↗", 1),
    ("tools/subway-cost-calc/index.html",
     'qaExpS:"sin paradas, 43 min, asiento asignado",qaExpV:"₩13.000",qaExpK:"Klook US$8,69 ↗"',
     'qaExpS:"sin paradas, 43 min, asiento asignado",qaExpV:"₩13.000",qaExpK:"Klook unos US$8–9 ↗"', 1),
    ("tools/subway-cost-calc/index.html", "AREX直通 US$8.69から：同じ₩13,000の列車",
     "AREX直通 約US$8–9：同じ₩13,000の列車", 1),
    ("tools/subway-cost-calc/index.html", "窓口₩13,000、オンラインはUS$8.60から（窓口価格の12%引き）",
     "窓口₩13,000、オンラインは約US$8–9（窓口価格より少し安い）", 1),
    ("tools/subway-cost-calc/index.html", "Klook — US$8.69から ↗", "Klook — 約$8–9 ↗", 1),
    ("tools/subway-cost-calc/index.html", "KKday — US$8.60から ↗", "KKday — 約$8–9 ↗", 1),
    ("tools/subway-cost-calc/index.html",
     'qaExpS:"ノンストップ・43分・座席指定",qaExpV:"₩13,000",qaExpK:"Klook US$8.69 ↗"',
     'qaExpS:"ノンストップ・43分・座席指定",qaExpV:"₩13,000",qaExpK:"Klook 約US$8–9 ↗"', 1),
    ("tools/subway-cost-calc/index.html", "AREX 直達 US$8.69 起：同一班 ₩13,000",
     "AREX 直達 約 US$8–9：同一班 ₩13,000", 1),
    ("tools/subway-cost-calc/index.html", "櫃檯 ₩13,000，線上 US$8.60 起（比現場價便宜 12%）",
     "櫃檯 ₩13,000，線上約 US$8–9（比現場價便宜一點）", 1),
    ("tools/subway-cost-calc/index.html",
     'bkxK:"Klook — US$8.69 起 ↗",bkxKS:"AREX 直達 · 4.8★ · 8.19 萬則評價 · 即時確認"',
     'bkxK:"Klook — 約 US$8–9 ↗",bkxKS:"AREX 直達 · 4.8★ · 8.19 萬則評價 · 即時確認"', 1),
    ("tools/subway-cost-calc/index.html", 'bkxD2:"KKday — US$8.60 起 ↗",bkxDS:"同一張 AREX 票 · 4.8★ · 12% OFF · 英文結帳"',
     'bkxD2:"KKday — 約 US$8–9 ↗",bkxDS:"同一張 AREX 票 · 4.8★ · 12% OFF · 英文結帳"', 1),
    ("tools/subway-cost-calc/index.html",
     'qaExpS:"直達、43 分、指定座",qaExpV:"₩13,000",qaExpK:"Klook US$8.69 ↗"',
     'qaExpS:"直達、43 分、指定座",qaExpV:"₩13,000",qaExpK:"Klook 約 US$8–9 ↗"', 1),
    ("tools/subway-cost-calc/index.html", "AREX 直达 US$8.69 起：同一班 ₩13,000",
     "AREX 直达 约 US$8–9：同一班 ₩13,000", 1),
    ("tools/subway-cost-calc/index.html", "柜台 ₩13,000，线上 US$8.60 起（比现场价便宜 12%）",
     "柜台 ₩13,000，线上约 US$8–9（比现场价便宜一点）", 1),
    ("tools/subway-cost-calc/index.html",
     'bkxK:"Klook — US$8.69 起 ↗",bkxKS:"AREX 直达 · 4.8★ · 8.19 万条评价 · 即时确认"',
     'bkxK:"Klook — 约 US$8–9 ↗",bkxKS:"AREX 直达 · 4.8★ · 8.19 万条评价 · 即时确认"', 1),
    ("tools/subway-cost-calc/index.html", 'bkxD2:"KKday — US$8.60 起 ↗",bkxDS:"同一张 AREX 票 · 4.8★ · 12% OFF · 英文结账"',
     'bkxD2:"KKday — 约 US$8–9 ↗",bkxDS:"同一张 AREX 票 · 4.8★ · 12% OFF · 英文结账"', 1),
    ("tools/subway-cost-calc/index.html",
     'qaExpS:"直达、43 分、指定座",qaExpV:"₩13,000",qaExpK:"Klook US$8.69 ↗"',
     'qaExpS:"直达、43 分、指定座",qaExpV:"₩13,000",qaExpK:"Klook 约 US$8–9 ↗"', 1),

    # ---- /tools/seoul-transit-map/
    ("tools/seoul-transit-map/index.html", "₩13,000 at the counter, from about $8.60 online",
     "₩13,000 at the counter, about $8–9 online", 2),
    ("tools/seoul-transit-map/index.html", "Klook — from US$8.69 ↗", "Klook — ~$8–9 ↗", 2),
    ("tools/seoul-transit-map/index.html", "KKday — from US$8.60 ↗", "KKday — ~$8–9 ↗", 2),
    ("tools/seoul-transit-map/index.html", "Same AREX ticket · 4.8★ · 12% off the gate price",
     "Same AREX ticket · 4.8★ · below the gate price", 2),
    ("tools/seoul-transit-map/index.html", "窓口では₩13,000、オンラインなら約$8.60。",
     "窓口では₩13,000、オンラインなら約$8–9。", 1),
    ("tools/seoul-transit-map/index.html", "Klook — US$8.69から ↗", "Klook — 約$8–9 ↗", 1),
    ("tools/seoul-transit-map/index.html", "KKday — US$8.60から ↗", "KKday — 約$8–9 ↗", 1),
    ("tools/seoul-transit-map/index.html", "同じAREX切符 · 4.8★ · 窓口価格の12%オフ",
     "同じAREX切符 · 4.8★ · 窓口価格より少し安い", 1),
    ("tools/seoul-transit-map/index.html", "窗口价 ₩13,000，网上约 $8.60——", "窗口价 ₩13,000，网上约 $8–9——", 1),
    ("tools/seoul-transit-map/index.html",
     'bkxK:"Klook — 低至 US$8.69 ↗",bkxKS:"AREX 直达 · 4.8★ · 即时确认"',
     'bkxK:"Klook — 約 US$8–9 ↗",bkxKS:"AREX 直达 · 4.8★ · 即时确认"', 1),
    ("tools/seoul-transit-map/index.html", 'bkxD2:"KKday — 低至 US$8.60 ↗",bkxDS:"同一张 AREX 票 · 4.8★ · 比窗口价低 12%"',
     'bkxD2:"KKday — 約 US$8–9 ↗",bkxDS:"同一张 AREX 票 · 4.8★ · 比窗口价略低"', 1),
    ("tools/seoul-transit-map/index.html", "窗口價 ₩13,000，網路約 $8.60——", "窗口價 ₩13,000，網路約 $8–9——", 1),
    ("tools/seoul-transit-map/index.html",
     'bkxK:"Klook — 低至 US$8.69 ↗",bkxKS:"AREX 直達 · 4.8★ · 即時確認"',
     'bkxK:"Klook — 約 US$8–9 ↗",bkxKS:"AREX 直達 · 4.8★ · 即時確認"', 1),
    ("tools/seoul-transit-map/index.html", 'bkxD2:"KKday — 低至 US$8.60 ↗",bkxDS:"同一張 AREX 票 · 4.8★ · 比窗口價低 12%"',
     'bkxD2:"KKday — 約 US$8–9 ↗",bkxDS:"同一張 AREX 票 · 4.8★ · 比窗口價略低"', 1),
    ("tools/seoul-transit-map/index.html", "₩13.000 en taquilla, desde unos $8,60 online",
     "₩13.000 en taquilla, unos $8–9 online", 1),
    ("tools/seoul-transit-map/index.html", "Klook — desde US$8,69 ↗", "Klook — unos US$8–9 ↗", 1),
    ("tools/seoul-transit-map/index.html", "KKday — desde US$8,60 ↗", "KKday — unos US$8–9 ↗", 1),
    ("tools/seoul-transit-map/index.html", "El mismo billete AREX · 4,8★ · 12% menos que en taquilla",
     "El mismo billete AREX · 4,8★ · algo menos que en taquilla", 1),

    # ---- /cheat-sheet/ (Simplified Chinese)
    ("cheat-sheet/index.html", "页面价 US$ 8.60 起（2026-11-30 确认）",
     "约 US$8–9（现场 ₩13,000・2026-11-30 确认）", 1),
    ("cheat-sheet/index.html",
     "页面价 US$18.49（原价 US$21.89；App／网页与地区不同，结账金额为准；2026-12-04 确认）",
     "现场 ₩29,000，线上约 US$15–22（最多约 30% 折扣）；票价每周核对一次，会随币种、日期与活动变动；2026-12-04 确认", 1),
    ("cheat-sheet/index.html", "页面价 US$ 50.00 起（2026-11-15 确认）", "页面价 US$50 起（2026-11-15 确认）", 1),

    # ---- the pSEO articles
    ("ja/incheon-midnight-transport-2026/index.html", "US$8.60〜（2026-11-15 ページ表示）",
     "約 US$8–9（窓口 ₩13,000・2026-11-15 時点）", 1),
    ("ja/tax-refund-korea-2026/index.html", "US$8.60〜（2026-11-15 ページ表示）",
     "約 US$8–9（窓口 ₩13,000・2026-11-15 時点）", 1),
    ("cn/incheon-midnight-bus-2026/index.html", "页面价 US$8.60 起（2026-11-15 确认）",
     "约 US$8–9（现场 ₩13,000・2026-11-15 确认）", 1),
    ("cn/alipay-wechat-korea-2026/index.html", "页面价 US$8.60 起（2026-11-15 确认）",
     "约 US$8–9（现场 ₩13,000・2026-11-15 确认）", 1),
    ("es/ruta-army/index.html", "desde US$8.60 · precio de la página, 2026-11-15",
     "unos US$8–9 · taquilla ₩13.000, 2026-11-15", 1),
    ("tw/incheon-midnight-transport-2026/index.html", "US$8.60 起 · Klook", "約 US$8–9（現場 ₩13,000）", 1),
    ("tw/twqr-linepay-korea-2026/index.html", "US$8.60 起（2026-11-15 頁面價）",
     "約 US$8–9（現場 ₩13,000・2026-11-15 頁面價）", 1),
    ("tw/tax-refund-emart-oliveyoung-2026/index.html", "US$8.60 起（2026-11-15 頁面價）",
     "約 US$8–9（現場 ₩13,000・2026-11-15 頁面價）", 1),
]

# hub/lang.js carries the five nb.cnE1/E2 tables that repaint the nearby cards
LANGJS = [
    ("'nb.cnE1': 'Korean data eSIM — from $1.59 · Klook'", "'nb.cnE1': 'Korean data eSIM — ~$3–5 · Klook'"),
    ("'nb.cnE2': 'AREX express, Incheon → Seoul Station — $8.69 · Klook'",
     "'nb.cnE2': 'AREX express, Incheon → Seoul Station — ~$8–9 · Klook'"),
    ("'nb.cnE1': '韓国データeSIM — $1.59から · Klook'", "'nb.cnE1': '韓国データeSIM — 約$3–5 · Klook'"),
    ("'nb.cnE2': 'AREX直通 仁川→ソウル駅 — $8.69 · Klook'", "'nb.cnE2': 'AREX直通 仁川→ソウル駅 — 約$8–9 · Klook'"),
    ("'nb.cnE1': '韓國上網 eSIM — $1.59 起 · Klook'", "'nb.cnE1': '韓國上網 eSIM — 約 $3–5 · Klook'"),
    ("'nb.cnE2': 'AREX 直達車 仁川→首爾站 — $8.69 · Klook'", "'nb.cnE2': 'AREX 直達車 仁川→首爾站 — 約 $8–9 · Klook'"),
    ("'nb.cnE1': '韩国上网 eSIM — $1.59 起 · Klook'", "'nb.cnE1': '韩国上网 eSIM — 约 $3–5 · Klook'"),
    ("'nb.cnE2': 'AREX 直达列车 仁川→首尔站 — $8.69 · Klook'", "'nb.cnE2': 'AREX 直达列车 仁川→首尔站 — 约 $8–9 · Klook'"),
    ("'nb.cnE1': 'eSIM de datos para Corea — desde US$1,59 · Klook'",
     "'nb.cnE1': 'eSIM de datos para Corea — unos US$3–5 · Klook'"),
    ("'nb.cnE2': 'AREX exprés, Incheon → Estación de Seúl — US$8,69 · Klook'",
     "'nb.cnE2': 'AREX exprés, Incheon → Estación de Seúl — unos US$8–9 · Klook'"),
]

# the old tokens that must not survive in the pages we publish
TOKENS = ["$1.59", "US$1,59", "$8.60", "$8.69", "US$8,60", "US$8,69", "$15.54", "$18.49",
          "$21.89", "US$15,54", "US$18,49", "US$21,89"]


def run(root: Path) -> int:
    done = skipped = 0
    for rel, old, new in PICKUP:
        p = root / rel
        s = p.read_text(encoding="utf-8")
        if new in s:
            skipped += 1
            continue
        if old not in s:
            raise SystemExit("%s: not found (and not already patched): %r" % (rel, old[:70]))
        n = s.count(old)
        p.write_text(s.replace(old, new), encoding="utf-8")
        print("pickup  %-44s x%d" % (rel, n))
        done += 1

    for rel, old, new, want in PRICES:
        p = root / rel
        s = p.read_text(encoding="utf-8")
        if old not in s:
            if new in s:
                skipped += 1
                continue
            raise SystemExit("%s: not found: %r" % (rel, old[:70]))
        n = s.count(old)
        if want is not None and n != want:
            raise SystemExit("%s: %r found %d times, expected %d" % (rel, old[:50], n, want))
        p.write_text(s.replace(old, new), encoding="utf-8")
        print("price   %-44s x%d  %s" % (rel, n, old[:46]))
        done += 1

    p = root / "hub/lang.js"
    s = p.read_text(encoding="utf-8")
    for old, new in LANGJS:
        if old in s:
            s = s.replace(old, new)
            print("lang.js %-44s x1  %s" % ("hub/lang.js", old[:46]))
            done += 1
        elif new in s:
            skipped += 1
        else:
            raise SystemExit("hub/lang.js: not found: %r" % old[:70])
    p.write_text(s, encoding="utf-8")

    # ---- verify: no old cent price survives on a published page
    left = []
    for path in sorted(root.rglob("*.html")):
        rel = path.relative_to(root).as_posix()
        if rel.startswith((".git", "2116_", "2115_", "deliverables", "tests")):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for tok in TOKENS:
            for m in re.finditer(re.escape(tok), text):
                line = text.count("\n", 0, m.start()) + 1
                left.append("%s:%d %s" % (rel, line, tok))
    print("\n%d edits applied, %d already in place" % (done, skipped))
    if left:
        print("\nSTILL PRESENT (%d):" % len(left))
        for x in left:
            print("  " + x)
        return 1
    print("no old cent price left in any published page")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    a = ap.parse_args()
    return run(Path(a.root))


if __name__ == "__main__":
    raise SystemExit(main())
