#!/usr/bin/env python3
"""Build the Incheon Airport -> hotel transfer cost calculator (A-plan tool #1).

Outputs, all from hub/data/airport-transfer.json:
  tools/airport-transfer/index.html   5-language interactive calculator (main host)
  embed/airport-transfer/index.html   light iframe widget with one text backlink
  cn/airport-transfer/index.html      Simplified-Chinese static edition, no <script>

Rules carried from the 2026-12-09 SEO brief:
  * only operator-published fares; taxi meter ranges computed from the official
    tariff and a TMAP road distance, never guessed
  * a visible "How this is calculated" box
  * <title> <= 70 UTF-8 bytes, meta description <= 160 characters
  * brand spelled out as "Korea Travel Bible" (no bare KTB, no codes, no identity)
  * the cn edition carries no <script> and loads nothing from a third-party host
  * 390 px: no horizontal overflow

Usage: python3 scripts/build_airport_transfer.py [--dry-run]
"""
import argparse
import datetime
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
ROOT = os.path.join(HERE, "..")
import cn_tool_schema  # noqa: E402  (GEO-First P0 #2: JSON-LD for the zh-Hans static page)
from build_tool_lang_pages import fill_airport_blocks  # noqa: E402  (GEO-First P0 #4: static default answer)
DATA = os.path.join(ROOT, "hub", "data", "airport-transfer.json")
BASE = "https://koreatravelbible.com"
CN_BASE = "https://cn.koreatravelbible.com"
TOOL = "/tools/airport-transfer/"
EMBED = "/embed/airport-transfer/"
CNPAGE = "/airport-transfer/"
CHECKED = "2026-12-09"
VER = datetime.date.today().strftime("%Y%m%d") + "a"

AREA_NAMES = {
    "myeongdong": ["Myeongdong", "明洞", "明洞", "明洞", "Myeongdong"],
    "seoul-station": ["Seoul Station", "ソウル駅", "首爾站", "首尔站", "Estación de Seúl"],
    "hongdae": ["Hongdae", "弘大", "弘大", "弘大", "Hongdae"],
    "gwanghwamun": ["Gwanghwamun · Insadong", "光化門・仁寺洞", "光化門・仁寺洞", "光化门・仁寺洞", "Gwanghwamun · Insadong"],
    "dongdaemun": ["Dongdaemun · DDP", "東大門・DDP", "東大門・DDP", "东大门・DDP", "Dongdaemun · DDP"],
    "gangnam": ["Gangnam · COEX", "江南・COEX", "江南・COEX", "江南・COEX", "Gangnam · COEX"],
    "jamsil": ["Jamsil", "蚕室", "蠶室", "蚕室", "Jamsil"],
    "itaewon": ["Itaewon", "梨泰院", "梨泰院", "梨泰院", "Itaewon"],
    "yeouido": ["Yeouido", "汝矣島", "汝矣島", "汝矣岛", "Yeouido"],
}
AREA_TIP = {
    "myeongdong": [
        "6015 stops at Myeongdong Station itself, so it is the shortest walk. From Seoul Station, Myeongdong is two subway stops on line 4, or a 15-minute walk.",
        "6015が明洞駅前に停まるので一番歩きません。ソウル駅からは地下鉄4号線で2駅（徒歩15分）。",
        "6015 直接停在明洞站前，走路最少。從首爾站搭地鐵 4 號線兩站，或步行 15 分鐘。",
        "6015 直接停在明洞站前，走路最少。从首尔站坐地铁 4 号线两站，或步行 15 分钟。",
        "El 6015 para en la propia estación de Myeongdong. Desde Seúl, dos paradas de la línea 4 o 15 minutos a pie.",
    ],
    "seoul-station": [
        "The AREX Express ends inside Seoul Station, so a hotel here needs no transfer. From 23 November 2026 the 6001 bus stop is the station's bus transfer centre (platform 3), not the old exit-3 stop.",
        "AREX直通はソウル駅構内が終点なので乗り換えゼロ。6001のバス停は2026年11月23日から駅のバス乗換センター3番のりばに移りました（3番出口の旧停留所は閉鎖）。",
        "AREX 直達終點就在首爾站內，完全免轉乘。6001 巴士站自 2026 年 11 月 23 日起改到車站巴士轉運中心 3 號月台（3 號出口舊站牌已關閉）。",
        "AREX 直达终点就在首尔站内，完全免换乘。6001 大巴站自 2026 年 11 月 23 日起改到车站巴士换乘中心 3 号站台（3 号出口旧站牌已关闭）。",
        "El AREX Express termina dentro de la estación: cero transbordos. Desde el 23-11-2026 la parada del 6001 es el centro de autobuses de la estación (andén 3), no la antigua salida 3.",
    ],
    "hongdae": [
        "The all-stop AREX train stops at Hongdae on the way in — usually the fastest and always the cheapest way to this area.",
        "一般列車が弘大入口に停まります。このエリアは速さでも安さでも一般列車が有利です。",
        "普通車就停弘大入口，這一區不論速度或價格，普通車都最有利。",
        "普通车就停弘大入口，这一区不论速度还是价格，普通车都最划算。",
        "El tren que para en todas las estaciones llega a Hongdae: suele ser lo más rápido y siempre lo más barato.",
    ],
    "gwanghwamun": [
        "6701 is the K-limousine: fewer stops and a guaranteed seat, for ₩1,000 more than the standard bus.",
        "6701はKリムジンで停車駅が少なく席も確保。一般リムジンより₩1,000高いだけです。",
        "6701 是 K 機場巴士，停靠站少、有座位保障，只比一般巴士貴 ₩1,000。",
        "6701 是 K 机场大巴，停靠站少、有座位保障，只比普通大巴贵 ₩1,000。",
        "El 6701 es el K-limousine: menos paradas y asiento asegurado por ₩1.000 más.",
    ],
    "dongdaemun": [
        "Both 6001 and 6702 set you down at DDP. After the trains stop, the night bus N6701 also stops there.",
        "6001と6702はどちらもDDP前に停まります。終電後は深夜バスN6701もDDPに停まります。",
        "6001 與 6702 都停在 DDP 前。末班車之後，深夜巴士 N6701 也停 DDP。",
        "6001 和 6702 都停在 DDP 前。末班车之后，深夜大巴 N6701 也停 DDP。",
        "El 6001 y el 6702 paran en DDP. Después del último tren, el bus nocturno N6701 también para allí.",
    ],
    "gangnam": [
        "Gangnam is far from the AREX line: the limousine beats the train plus a transfer, and 6703 drops you at the big COEX hotels.",
        "江南はAREXの路線から離れています。リムジンの方が乗り換えより速く、6703はCOEXの大型ホテル前に停まります。",
        "江南離 AREX 路線較遠，搭機場巴士比轉乘快；6703 停在 COEX 大型飯店前。",
        "江南离 AREX 线路较远，坐机场大巴比换乘快；6703 停在 COEX 大型酒店前。",
        "Gangnam queda lejos del AREX: el bus es más rápido que el tren con transbordo, y el 6703 para en los grandes hoteles de COEX.",
    ],
    "jamsil": [
        "Only 6705A stops at Lotte World Tower; 6006 stops on the Jamsil Station side.",
        "6705Aだけがロッテワールドタワー前に停まります。6006は蚕室駅側です。",
        "只有 6705A 停在樂天世界塔前；6006 停在蠶室站一側。",
        "只有 6705A 停在乐天世界塔前；6006 停在蚕室站一侧。",
        "Solo el 6705A para en Lotte World Tower; el 6006 para en el lado de la estación de Jamsil.",
    ],
    "itaewon": [
        "6702 is the only airport limousine that runs through Itaewon; it also stops at the Millennium Hilton on Namsan.",
        "梨泰院を通る空港リムジンは6702だけです。南山のミレニアムヒルトンにも停まります。",
        "唯一經過梨泰院的機場巴士是 6702，也停南山千禧希爾頓。",
        "唯一经过梨泰院的机场大巴是 6702，也停南山千禧希尔顿。",
        "El 6702 es el único bus limusina que pasa por Itaewon; también para en el Millennium Hilton de Namsan.",
    ],
    "yeouido": [
        "6007 runs down Yeouido's hotel strip; the all-stop AREX to Hongdae plus one subway change is the cheaper way.",
        "6007は汝矣島のホテル街を通ります。安さなら一般列車で弘大まで出て地下鉄1回です。",
        "6007 走汝矣島飯店街；想省錢就搭普通車到弘大，再轉一次地鐵。",
        "6007 走汝矣岛酒店街；想省钱就坐普通车到弘大，再换一次地铁。",
        "El 6007 recorre la zona hotelera de Yeouido; lo más barato es el tren a Hongdae y un cambio de metro.",
    ],
}

T = {
"en": {
 "kicker": "Incheon Airport → your hotel · 2026 fares · checked 9 December 2026",
 "h1": "Incheon Airport to your hotel: what each way really costs",
 "sub": "Pick your hotel area. The AREX trains, the airport limousine and the taxi are compared per person and for your group, from the operators' own 2026 fares.",
 "lTerminal": "Airport terminal", "t1": "Incheon T1", "t2": "Incheon T2",
 "lArea": "Hotel area", "lPeople": "Travellers", "lTime": "Landing time",
 "tm1": "04:00–22:00", "tm2": "22–23 · 02–04 (+20%)", "tm3": "23–02 (+40%)",
 "thMode": "Way in", "thFare": "Fare", "thGroup": "Your group", "thTime": "Time", "thDoor": "Drops you at",
 "mExp": "AREX Express", "mExpS": "non-stop to Seoul Station, seat assigned",
 "mAll": "AREX all-stop", "mAllS": "subway rules, T-money accepted",
 "mLim": "Airport limousine", "mLimS": "one seat, luggage in the hold",
 "mFix": "Taxi — fixed fare", "mFixS": "airport ↔ Seoul zone price, tolls included",
 "mMeter": "Taxi — meter", "mMeterS": "official meter, tolls extra",
 "cheapestEach": "Cheapest each", "cheapestGroup": "Cheapest for the group",
 "perCar": "per car", "cars": "{n} cars", "paxN": "{n} people",
 "plusSubway": "+ subway {p}", "noTransfer": "no transfer",
 "areaH": "Your area: {a}", "areaBusH": "Limousine", "areaArexH": "AREX", "areaTaxiH": "Taxi",
 "taxiZone": "Zone {z} · fixed {mid} mid-size, {dlx} deluxe (tolls included) · meter about {lo}–{hi} + toll",
 "calcH": "How this is calculated",
 "calc1": "AREX: the operator's fares — Express ₩13,000 (standard ₩18,500 from T1, ₩19,100 from T2), all-stop ₩4,750 from T1 and ₩5,350 from T2 to Seoul Station, ₩4,650 / ₩5,250 to Hongdae. A single-ticket card adds ₩100.",
 "calc2": "Limousine: ₩17,000 adult on the Seoul direct routes (6001, 6002, 6006, 6007, 6015 and others), ₩18,000 on the K-limousine routes (6701, 6702, 6703, 6705); child ₩12,000.",
 "calc3": "Taxi, fixed: Seoul's airport ↔ Seoul zone table — mid-size ₩70,000 (zone A) to ₩95,000 (zone E), deluxe ₩100,000–140,000, tolls included. A mid-size taxi is a 5-seater: up to 4 passengers. With four large suitcases, two cars are more comfortable, and the international-taxi fixed product is sold for up to 3.",
 "calc4": "Taxi, meter: ₩4,800 for the first 1.6 km, then ₩100 every 131 m, plus ₩100 every 30 s below 15.72 km/h. The range is that meter over the {km} km TMAP road distance with 20–55 minutes of slow traffic; night adds 20% (22–23, 02–04) or 40% (23–02). Tolls are extra.",
 "calc5": "Subway: the ₩1,550 adult base fare is added only where the AREX does not reach your area. A T-money transfer discount can make that leg cheaper.",
 "calc6": "Nothing else is added — no booking fee, no tip expected. Fares change; the operator's page is the final word.",
 "nightH": "Landing after the last train",
 "nightBody": "Last AREX Express: 22:48 from T1, 22:40 from T2. Last all-stop train for Seoul Station: 23:38 from T1, 23:32 from T2. After that, the N6002 and N6701 night limousines run (₩17,000–18,000), and taxis charge the night meter shown above.",
 "embedH": "Put this calculator on your blog",
 "embedP": "Free to embed. The frame carries one visible link to Korea Travel Bible, and the fares follow our data, so the numbers on your page stay current.",
 "copy": "Copy the code", "copied": "Copied",
 "srcH": "Sources — all read 9 December 2026",
 "foot": "Korea Travel Bible · independent, not affiliated with any operator or government body. Fares are the operators' published adult prices, checked 9 December 2026. Fares change: the operator's page is final.",
 "relH": "More for the same trip",
 "relTransit": "Transit cost for your whole trip — Climate Card or T-money",
 "relAround": "Airport → hotel routes, A→B and the night bus",
        "relNight": "Landing after the last train? Night buses, taxi and the 05:08 train",
 "relNear": "What is open near your hotel today",
 "lblAreaPick": "Choose your hotel area",
},
"ja": {
 "kicker": "仁川空港→ホテル・2026年運賃・2026年12月9日確認",
 "h1": "仁川空港からホテルまで、結局いくらかかるか",
 "sub": "ホテルを選ぶと、空港鉄道（AREX）・空港リムジン・タクシーを1人分とグループ合計で比べます。運賃は各運営者の2026年公示運賃です。",
 "lTerminal": "空港ターミナル", "t1": "仁川 T1", "t2": "仁川 T2",
 "lArea": "ホテルのエリア", "lPeople": "人数", "lTime": "到着時間",
 "tm1": "04:00–22:00", "tm2": "22–23・02–04（+20%）", "tm3": "23–02（+40%）",
 "thMode": "移動手段", "thFare": "運賃", "thGroup": "グループ合計", "thTime": "所要時間", "thDoor": "降りる場所",
 "mExp": "AREX 直通", "mExpS": "ソウル駅まで無停車・指定席",
 "mAll": "AREX 一般列車", "mAllS": "地下鉄と同じ・T-money可",
 "mLim": "空港リムジン", "mLimS": "座席1つ・荷物はトランクへ",
 "mFix": "タクシー（定額）", "mFixS": "空港↔ソウル区間の定額・通行料込み",
 "mMeter": "タクシー（メーター）", "mMeterS": "公示メーター・通行料は別",
 "cheapestEach": "1人あたり最安", "cheapestGroup": "グループで最安",
 "perCar": "1台", "cars": "{n}台", "paxN": "{n}人",
 "plusSubway": "＋地下鉄 {p}", "noTransfer": "乗り換えなし",
 "areaH": "あなたのエリア：{a}", "areaBusH": "リムジン", "areaArexH": "AREX", "areaTaxiH": "タクシー",
 "taxiZone": "{z}地区・定額 {mid}（中型）／{dlx}（大型・模範・通行料込み）・メーター約 {lo}–{hi}＋通行料",
 "calcH": "この数字の出し方",
 "calc1": "AREX：運営者の公示運賃。直通₩13,000（正規₩18,500／T2₩19,100）、一般列車はソウル駅までT1 ₩4,750・T2 ₩5,350、弘大入口まで₩4,650／₩5,250。1回用きっぷは₩100増し。",
 "calc2": "リムジン：ソウル直通の一般路線（6001・6002・6006・6007・6015など）は大人₩17,000、Kリムジン（6701・6702・6703・6705）は₩18,000、子供₩12,000。",
 "calc3": "タクシー定額：ソウル市の空港↔ソウル区間運賃表。中型はA地区₩70,000〜E地区₩95,000、大型・模範は₩100,000〜140,000、通行料込み。中型は5人乗りで最大4人まで。大きなスーツケース4個なら2台が楽で、インターナショナルタクシーの定額商品は3人までです。",
 "calc4": "タクシーのメーター：初乗り1.6kmまで₩4,800、以降131mごとに₩100、時速15.72km未満は30秒ごとに₩100。ここではTMAPの道路距離{km}kmに、渋滞20〜55分を足して範囲を出しています。夜間は20%（22–23・02–04）または40%（23–02）増し、通行料は別。",
 "calc5": "地下鉄：AREXが通らないエリアに限り、大人の初乗り₩1,550を足しています。T-moneyの乗り継ぎ割引でこの区間は安くなることがあります。",
 "calc6": "ほかの費用は足していません。予約手数料なし、チップも不要です。運賃は変わります。最終的な数字は運営者のページが基準です。",
 "nightH": "終電後に着いた場合",
 "nightBody": "AREX直通の最終はT1 22:48・T2 22:40、ソウル駅行き一般列車の最終はT1 23:38・T2 23:32です。そのあとは深夜リムジンN6002・N6701（₩17,000–18,000）か、上に出す夜間メーターのタクシーになります。",
 "embedH": "この計算機をブログに貼る",
 "embedP": "無料で埋め込めます。枠内に Korea Travel Bible へのテキストリンクが1つ入り、運賃は私たちのデータ更新に追随するので、貼ったページの数字は古くなりません。",
 "copy": "コードをコピー", "copied": "コピーしました",
 "srcH": "出典（すべて2026年12月9日確認）",
 "foot": "Korea Travel Bible・運営者や政府機関とは無関係の独立メディアです。運賃は各運営者が公表する大人料金（2026年12月9日確認）。運賃は変わります。最終的な金額は運営者のページが基準です。",
 "relH": "同じ旅の続き",
 "relTransit": "旅全体の交通費 — 気候同行カードかT-moneyか",
 "relAround": "空港→ホテルの経路・A→B・深夜バス",
        "relNight": "終電後に着くなら — 深夜バス・タクシー・朝5時8分の始発",
 "relNear": "今日、ホテルの近くで開いている場所",
 "lblAreaPick": "ホテルエリアを選ぶ",
},
"tw": {
 "kicker": "仁川機場→飯店・2026 票價・2026 年 12 月 9 日確認",
 "h1": "仁川機場到飯店：每一種交通到底多少錢",
 "sub": "選好飯店區域，就能比較機場鐵道（AREX）、機場巴士與計程車的每人票價與同行總價。票價為各營運者 2026 年公告價格。",
 "lTerminal": "機場航廈", "t1": "仁川 T1", "t2": "仁川 T2",
 "lArea": "飯店區域", "lPeople": "同行人數", "lTime": "抵達時間",
 "tm1": "04:00–22:00", "tm2": "22–23・02–04（+20%）", "tm3": "23–02（+40%）",
 "thMode": "交通方式", "thFare": "票價", "thGroup": "同行合計", "thTime": "時間", "thDoor": "下車地點",
 "mExp": "AREX 直達", "mExpS": "直達首爾站・對號座",
 "mAll": "AREX 普通車", "mAllS": "比照地鐵・可刷 T-money",
 "mLim": "機場巴士", "mLimS": "一個座位・行李放行李艙",
 "mFix": "計程車（定額）", "mFixS": "機場↔首爾區間定額・含通行費",
 "mMeter": "計程車（跳表）", "mMeterS": "官方跳表・通行費另計",
 "cheapestEach": "每人最便宜", "cheapestGroup": "同行最便宜",
 "perCar": "每車", "cars": "{n} 輛車", "paxN": "{n} 人",
 "plusSubway": "＋地鐵 {p}", "noTransfer": "免轉乘",
 "areaH": "你的區域：{a}", "areaBusH": "機場巴士", "areaArexH": "AREX", "areaTaxiH": "計程車",
 "taxiZone": "{z} 區・定額 {mid}（中型）／{dlx}（大型・模範，含通行費）・跳表約 {lo}–{hi}＋通行費",
 "calcH": "這些數字怎麼算的",
 "calc1": "AREX：營運方公告票價。直達 ₩13,000（原價 T1 ₩18,500／T2 ₩19,100），普通車到首爾站 T1 ₩4,750、T2 ₩5,350，到弘大 ₩4,650／₩5,250。單程票卡加 ₩100。",
 "calc2": "機場巴士：首爾直達的一般路線（6001、6002、6006、6007、6015 等）成人 ₩17,000，K 巴士（6701、6702、6703、6705）₩18,000，兒童 ₩12,000。",
 "calc3": "計程車定額：首爾市機場↔首爾區間表。中型 A 區 ₩70,000 至 E 區 ₩95,000，大型・模範 ₩100,000–140,000，含通行費。中型車為 5 人座，最多 4 位乘客；4 個大行李箱時 2 台較輕鬆，國際計程車定額商品以 3 人為限。",
 "calc4": "計程車跳表：1.6 公里內 ₩4,800，之後每 131 公尺 ₩100，時速低於 15.72 公里時每 30 秒 ₩100。本頁用 TMAP 道路距離 {km} 公里，加上 20–55 分鐘慢速行駛計算範圍；夜間加 20%（22–23、02–04）或 40%（23–02），通行費另計。",
 "calc5": "地鐵：只有 AREX 未直達的區域，才加上成人基本票價 ₩1,550。T-money 轉乘優惠可能讓這一段更便宜。",
 "calc6": "沒有其他費用了：不收訂位費，也不用給小費。票價會調整，最終以營運方頁面為準。",
 "nightH": "末班車之後抵達",
 "nightBody": "AREX 直達末班：T1 22:48、T2 22:40；往首爾站的普通車末班：T1 23:38、T2 23:32。之後可搭深夜巴士 N6002、N6701（₩17,000–18,000），或跳表加夜間加成（如上）的計程車。",
 "embedH": "把這個計算機放進你的部落格",
 "embedP": "可免費嵌入。框內有一個連回 Korea Travel Bible 的文字連結，票價跟著我們的資料更新，貼在你頁上的數字不會過期。",
 "copy": "複製程式碼", "copied": "已複製",
 "srcH": "資料來源（全部於 2026 年 12 月 9 日確認）",
 "foot": "Korea Travel Bible・獨立媒體，與任何營運商或政府機關無關。票價為各營運方公告的成人價格（2026 年 12 月 9 日確認）。票價會變動，最終以營運方頁面為準。",
 "relH": "同一趟旅程的更多資訊",
 "relTransit": "整趟行程的交通費 — 氣候同行卡或 T-money",
 "relAround": "機場→飯店路線・A→B・深夜巴士",
        "relNight": "末班車之後抵達？深夜巴士、計程車與清晨 5:08 首班",
 "relNear": "今天飯店附近有開的地方",
 "lblAreaPick": "選擇飯店區域",
},
"cn": {
 "kicker": "仁川机场→酒店・2026 票价・2026 年 12 月 9 日核对",
 "h1": "仁川机场到酒店：每种交通到底多少钱",
 "sub": "选好酒店区域，即可比较机场铁路（AREX）、机场大巴与出租车的每人票价和同行合计。票价来自各运营方 2026 年公布价格。",
 "lTerminal": "机场航站楼", "t1": "仁川 T1", "t2": "仁川 T2",
 "lArea": "酒店区域", "lPeople": "同行人数", "lTime": "抵达时间",
 "tm1": "04:00–22:00", "tm2": "22–23・02–04（+20%）", "tm3": "23–02（+40%）",
 "thMode": "交通方式", "thFare": "票价", "thGroup": "同行合计", "thTime": "时间", "thDoor": "下车地点",
 "mExp": "AREX 直达", "mExpS": "直达首尔站・对号座",
 "mAll": "AREX 普通车", "mAllS": "按地铁计费・可刷 T-money",
 "mLim": "机场大巴", "mLimS": "一个座位・行李放行李舱",
 "mFix": "出租车（定额）", "mFixS": "机场↔首尔区间定额・含通行费",
 "mMeter": "出租车（打表）", "mMeterS": "官方打表・通行费另计",
 "cheapestEach": "每人最便宜", "cheapestGroup": "同行最便宜",
 "perCar": "每车", "cars": "{n} 辆车", "paxN": "{n} 人",
 "plusSubway": "＋地铁 {p}", "noTransfer": "免换乘",
 "areaH": "你的区域：{a}", "areaBusH": "机场大巴", "areaArexH": "AREX", "areaTaxiH": "出租车",
 "taxiZone": "{z} 区・定额 {mid}（中型）／{dlx}（大型・模范，含通行费）・打表约 {lo}–{hi}＋通行费",
 "calcH": "这些数字怎么算的",
 "calc1": "AREX：运营方公布票价。直达 ₩13,000（原价 T1 ₩18,500／T2 ₩19,100），普通车到首尔站 T1 ₩4,750、T2 ₩5,350，到弘大 ₩4,650／₩5,250。单程票卡加 ₩100。",
 "calc2": "机场大巴：首尔直通的一般线路（6001、6002、6006、6007、6015 等）成人 ₩17,000，K 大巴（6701、6702、6703、6705）₩18,000，儿童 ₩12,000。",
 "calc3": "出租车定额：首尔市机场↔首尔区间表。中型 A 区 ₩70,000 至 E 区 ₩95,000，大型・模范 ₩100,000–140,000，含通行费。中型车为 5 人座，最多 4 位乘客；4 个大行李箱时 2 辆更轻松，国际出租车定额商品以 3 人为限。",
 "calc4": "出租车打表：1.6 公里内 ₩4,800，之后每 131 米 ₩100，时速低于 15.72 公里时每 30 秒 ₩100。本页用 TMAP 道路距离 {km} 公里，加上 20–55 分钟慢速行驶得出范围；夜间加 20%（22–23、02–04）或 40%（23–02），通行费另计。",
 "calc5": "地铁：只有 AREX 未直达的区域，才加上成人基本票价 ₩1,550。T-money 换乘优惠可能让这一段更便宜。",
 "calc6": "没有其他费用：不收订位费，也不用给小费。票价会调整，最终以运营方页面为准。",
 "nightH": "末班车之后抵达",
 "nightBody": "AREX 直达末班：T1 22:48、T2 22:40；去首尔站的普通车末班：T1 23:38、T2 23:32。之后可坐深夜大巴 N6002、N6701（₩17,000–18,000），或打表加夜间加成（如上）的出租车。",
 "embedH": "把这个计算器放进你的博客",
 "embedP": "可免费嵌入。框内有一个连回 Korea Travel Bible 的文字链接，票价跟着我们的数据更新，贴在你页面上的数字不会过期。",
 "copy": "复制代码", "copied": "已复制",
 "srcH": "资料来源（全部于 2026 年 12 月 9 日核对）",
 "foot": "Korea Travel Bible・独立媒体，与任何运营商或政府机关无关。票价为各运营方公布的成人价格（2026 年 12 月 9 日核对）。票价会变动，最终以运营方页面为准。",
 "relH": "同一趟旅程的更多信息",
 "relTransit": "整趟行程的交通费 — 气候同行卡还是 T-money",
 "relAround": "机场→酒店路线・A→B・深夜大巴",
        "relNight": "末班车之后到达？深夜大巴、出租车与清晨 5:08 首班",
 "relNear": "今天酒店附近开着的地方",
 "lblAreaPick": "选择酒店区域",
},
"es": {
 "kicker": "Aeropuerto de Incheon → tu hotel · tarifas 2026 · comprobado el 9-12-2026",
 "h1": "Del aeropuerto de Incheon a tu hotel: lo que cuesta de verdad",
 "sub": "Elige la zona de tu hotel. Comparamos los trenes AREX, el bus limusina y el taxi por persona y para tu grupo, con las tarifas oficiales de 2026.",
 "lTerminal": "Terminal", "t1": "Incheon T1", "t2": "Incheon T2",
 "lArea": "Zona del hotel", "lPeople": "Viajeros", "lTime": "Hora de llegada",
 "tm1": "04:00–22:00", "tm2": "22–23 · 02–04 (+20%)", "tm3": "23–02 (+40%)",
 "thMode": "Cómo ir", "thFare": "Precio", "thGroup": "Tu grupo", "thTime": "Tiempo", "thDoor": "Te deja en",
 "mExp": "AREX Express", "mExpS": "sin paradas a la estación de Seúl, asiento asignado",
 "mAll": "AREX parando", "mAllS": "como el metro, acepta T-money",
 "mLim": "Bus limusina", "mLimS": "un asiento, maleta en bodega",
 "mFix": "Taxi — tarifa fija", "mFixS": "precio por zona aeropuerto ↔ Seúl, peajes incluidos",
 "mMeter": "Taxi — taxímetro", "mMeterS": "taxímetro oficial, peajes aparte",
 "cheapestEach": "Más barato por persona", "cheapestGroup": "Más barato para el grupo",
 "perCar": "por coche", "cars": "{n} coches", "paxN": "{n} personas",
 "plusSubway": "+ metro {p}", "noTransfer": "sin transbordo",
 "areaH": "Tu zona: {a}", "areaBusH": "Limusina", "areaArexH": "AREX", "areaTaxiH": "Taxi",
 "taxiZone": "Zona {z} · fijo {mid} (normal) / {dlx} (gran taxi, peajes incluidos) · taxímetro aprox. {lo}–{hi} + peaje",
 "calcH": "Cómo se calcula",
 "calc1": "AREX: tarifas del operador — Express ₩13.000 (normal ₩18.500 desde T1, ₩19.100 desde T2), tren parando ₩4.750 desde T1 y ₩5.350 desde T2 a Seúl, ₩4.650 / ₩5.250 a Hongdae. El billete sencillo cuesta ₩100 más.",
 "calc2": "Limusina: ₩17.000 por adulto en las rutas directas a Seúl (6001, 6002, 6006, 6007, 6015 y otras), ₩18.000 en las rutas K-limousine (6701, 6702, 6703, 6705); niño ₩12.000.",
 "calc3": "Taxi fijo: tabla oficial aeropuerto ↔ Seúl — normal de ₩70.000 (zona A) a ₩95.000 (zona E), gran taxi ₩100.000–140.000, peajes incluidos. Un taxi normal es un 5 plazas: hasta 4 pasajeros. Con cuatro maletas grandes, dos coches son más cómodos; el producto de tarifa fija del taxi internacional admite 3.",
 "calc4": "Taxi con taxímetro: ₩4.800 por los primeros 1,6 km, luego ₩100 cada 131 m y ₩100 cada 30 s por debajo de 15,72 km/h. El rango aplica ese taxímetro a los {km} km de ruta TMAP con 20–55 minutos de tráfico lento; de noche suma 20% (22–23, 02–04) o 40% (23–02). Los peajes van aparte.",
 "calc5": "Metro: la tarifa base de ₩1.550 solo se suma donde el AREX no llega a tu zona. El descuento de transbordo con T-money puede rebajarla.",
 "calc6": "No se añade nada más: sin comisión de reserva y sin propina. Las tarifas cambian; la página del operador manda.",
 "nightH": "Si aterrizas después del último tren",
 "nightBody": "Último AREX Express: 22:48 desde T1 y 22:40 desde T2. Último tren parando a Seúl: 23:38 desde T1 y 23:32 desde T2. Después quedan las limusinas nocturnas N6002 y N6701 (₩17.000–18.000) y el taxi con la tarifa nocturna de arriba.",
 "embedH": "Pon esta calculadora en tu blog",
 "embedP": "Se puede insertar gratis. El marco lleva un enlace de texto visible a Korea Travel Bible y las tarifas siguen nuestros datos, así que los números de tu página no se quedan viejos.",
 "copy": "Copiar el código", "copied": "Copiado",
 "srcH": "Fuentes — todas leídas el 9 de diciembre de 2026",
 "foot": "Korea Travel Bible · medio independiente, sin relación con ningún operador ni organismo público. Tarifas de adulto publicadas por los operadores, comprobadas el 9 de diciembre de 2026. Cambian: la página del operador es la definitiva.",
 "relH": "Más para el mismo viaje",
 "relTransit": "El coste de transporte de todo el viaje — Climate Card o T-money",
 "relAround": "Rutas aeropuerto → hotel, A→B y el bus nocturno",
        "relNight": "¿Aterrizas tras el último tren? Buses nocturnos, taxi y el tren de las 05:08",
 "relNear": "Qué está abierto hoy cerca de tu hotel",
 "lblAreaPick": "Elige la zona del hotel",
},
}

for _L, _d in {"en": ("Day", "Night"), "ja": ("昼", "夜間"), "tw": ("白天", "夜間"),
               "cn": ("白天", "夜间"), "es": ("Día", "Noche")}.items():
    T[_L]["dayLbl"], T[_L]["nightLbl"] = _d

META = {
"en": {"title": "Incheon Airport to Myeongdong: AREX, bus or taxi fare?",
       "desc": "Incheon Airport to Myeongdong, Hongdae, Gangnam and 6 more hotel areas: AREX ₩13,000, limousine ₩17,000, taxi ₩75,000–95,000 fixed. Per person and group totals.",
       "og": "What it costs from Incheon Airport to your hotel: AREX, bus and taxi, 2026", "locale": "en_US"},
"ja": {"title": "仁川空港から明洞 行き方と料金2026｜AREX・バス",
       "desc": "仁川空港から明洞・弘大・江南など9エリアへ。AREX直通₩13,000、リムジン₩17,000、タクシー定額₩75,000〜95,000。1人分とグループ合計で比較。",
       "og": "仁川空港からホテルまでの運賃：AREX・リムジン・タクシー（2026）", "locale": "ja_JP"},
"tw": {"title": "仁川機場到明洞怎麼去？AREX・巴士・計程車票價",
       "desc": "仁川機場到明洞、弘大、江南等 9 個住宿區：AREX 直達 ₩13,000、機場巴士 ₩17,000、計程車定額 ₩75,000–95,000，每人與同行合計一次看懂。",
       "og": "仁川機場到飯店的交通費：AREX・機場巴士・計程車（2026）", "locale": "zh_TW"},
"cn": {"title": "仁川机场到明洞怎么走？AREX・大巴・出租车多少钱",
       "desc": "仁川机场到明洞、弘大、江南等 9 个住宿区：AREX 直达 ₩13,000、机场大巴 ₩17,000、出租车定额 ₩75,000–95,000，每人票价与同行合计一次看清。",
       "og": "仁川机场到酒店的交通费：AREX・机场大巴・出租车（2026）", "locale": "zh_CN"},
"es": {"title": "Cómo ir de Incheon a Seúl: AREX, bus o taxi (2026)",
       "desc": "Del aeropuerto de Incheon a Myeongdong, Hongdae, Gangnam y 6 zonas más: AREX ₩13.000, bus ₩17.000, taxi fijo ₩75.000–95.000. Por persona y para el grupo.",
       "og": "Del aeropuerto de Incheon a tu hotel: AREX, bus y taxi en 2026", "locale": "es_ES"},
}


def meter_range(km, night, taxi):
    t = taxi["mid"]
    if night == "n2":
        base, unit = t["night2_base"], t["night2_per_won"]
    elif night == "n1":
        base, unit = t["night1_base"], t["night1_per_won"]
    else:
        base, unit = t["base"], t["per_won"]
    dist = max(0.0, km * 1000 - t["base_km"] * 1000)
    dist_fare = int(-(-dist // t["per_m"])) * unit
    lo = base + dist_fare + int(taxi["slow_min_low"] * 60 / t["time_sec"]) * unit
    hi = base + dist_fare + int(taxi["slow_min_high"] * 60 / t["time_sec"]) * unit
    return int(round(lo, -3)), int(round(hi, -3))


def n(v):
    return "{:,}".format(v)


def area_payload(data):
    out = []
    for a in data["areas"]:
        lo, hi = meter_range(a["km"], "day", data["taxi"])
        out.append({
            "id": a["id"], "zone": a["zone"], "km": a["km"], "drive": a["drive_min"],
            "arex": a["arex"], "bus": a["bus"], "tip": a["tip"],
            "fixMid": data["taxi"]["zones"][a["zone"]]["mid"],
            "fixDlx": data["taxi"]["zones"][a["zone"]]["deluxe"],
            "meterDay": [lo, hi],
        })
    return out


CSS = """
:root{--ink:#2b2620;--ink2:#5c5348;--line:#ece3d7;--bg:#fcfaf7;--card:#fff;--brand:#3f6b55;--gold:#a9791c;--night:#3a3550}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-size:16px;line-height:1.55;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Hiragino Sans","PingFang SC","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased}
.wrap{max-width:760px;margin:0 auto;padding:18px 14px 40px}
header .kicker{font-size:12px;letter-spacing:.04em;color:var(--ink2);text-transform:uppercase}
h1{font-size:1.42rem;line-height:1.3;margin:.35em 0 .4em;letter-spacing:-.01em}
.sub{color:var(--ink2);font-size:.94rem;margin:0 0 16px}
.langs{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 14px}
.langs button{font:inherit;font-size:12.5px;padding:4px 10px;border:1px solid var(--line);background:#fff;color:var(--ink2);border-radius:999px;cursor:pointer}
.langs button[aria-pressed=true]{background:var(--brand);border-color:var(--brand);color:#fff;font-weight:700}
.panel{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 14px 16px;margin:0 0 14px}
.panel h2{font-size:1rem;margin:0 0 10px}
.lbl{display:block;font-size:.8rem;font-weight:700;color:var(--ink2);margin:12px 0 6px}
.seg{display:flex;gap:6px;flex-wrap:wrap}
.seg button{flex:1 1 auto;min-width:90px;font:inherit;font-size:.85rem;padding:8px 6px;border:1px solid var(--line);background:#fff;border-radius:10px;cursor:pointer;color:var(--ink)}
.seg button[aria-pressed=true]{border-color:var(--brand);background:#eef4f0;font-weight:700;box-shadow:inset 0 0 0 1px var(--brand)}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
.grid button{font:inherit;font-size:.8rem;line-height:1.25;padding:9px 4px;border:1px solid var(--line);background:#fff;border-radius:10px;cursor:pointer;color:var(--ink);text-align:center}
.grid button[aria-pressed=true]{border-color:var(--brand);background:#eef4f0;font-weight:700;box-shadow:inset 0 0 0 1px var(--brand)}
.step{display:flex;align-items:center;gap:10px}
.step button{width:38px;height:38px;border-radius:10px;border:1px solid var(--line);background:#fff;font-size:1.2rem;cursor:pointer}
.step .val{font-weight:800;font-size:1.1rem;min-width:2ch;text-align:center}
.big{background:linear-gradient(135deg,#3f6b55,#2f5343);color:#fff;border-radius:16px;padding:16px;margin:0 0 14px}
.big .k{font-size:.75rem;letter-spacing:.05em;text-transform:uppercase;opacity:.85}
.big .v{font-size:2rem;font-weight:800;letter-spacing:-.02em;margin:2px 0}
.big .n{font-size:.92rem;opacity:.95}
.big .two{display:flex;gap:14px;flex-wrap:wrap;margin-top:10px;border-top:1px solid rgba(255,255,255,.25);padding-top:10px}
.big .two div{font-size:.82rem;opacity:.95}
.big .two b{display:block;font-size:1.05rem}
.modes{display:grid;grid-template-columns:1fr;gap:8px}
.mode{border:1px solid var(--line);border-radius:12px;padding:11px 12px;background:#fff}
.mode.best{border-color:var(--brand);box-shadow:inset 0 0 0 1px var(--brand)}
.mode .top{display:flex;justify-content:space-between;gap:10px;align-items:baseline}
.mode .nm{font-weight:800;font-size:.95rem}
.mode .nm small{display:block;font-weight:400;color:var(--ink2);font-size:.76rem;line-height:1.3;margin-top:2px}
.mode .pr{text-align:right;font-weight:800;white-space:nowrap}
.mode .pr small{display:block;font-weight:400;color:var(--ink2);font-size:.72rem}
.mode .meta{display:flex;gap:12px;flex-wrap:wrap;font-size:.78rem;color:var(--ink2);margin-top:6px}
.badge{display:inline-block;font-size:.66rem;font-weight:800;letter-spacing:.03em;text-transform:uppercase;background:#f6efd9;color:var(--gold);border-radius:999px;padding:2px 7px;margin-right:5px}
.tip{background:#f7f4ee;border-left:3px solid var(--gold);border-radius:0 10px 10px 0;padding:10px 12px;font-size:.88rem;margin:10px 0 0}
.kv{display:grid;grid-template-columns:88px 1fr;gap:4px 10px;font-size:.85rem;margin:8px 0 0}
.kv b{color:var(--ink2);font-size:.78rem;font-weight:700}
ul.calc{margin:0;padding-left:18px;font-size:.84rem;color:var(--ink2)}
ul.calc li{margin:0 0 7px}
.nightbox{border:1px solid #cfc9dd;background:#f3f1f8;border-radius:12px;padding:12px;font-size:.86rem}
.nightbox b{color:var(--night)}
textarea{width:100%;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11.5px;line-height:1.45;border:1px solid var(--line);border-radius:10px;padding:10px;background:#faf8f5;color:#3c3730;resize:vertical}
.copy{margin-top:8px;font:inherit;font-size:.85rem;font-weight:700;padding:9px 14px;border-radius:10px;border:0;background:var(--brand);color:#fff;cursor:pointer}
.small{font-size:.78rem;color:var(--ink2)}
a{color:#2f5d8a}
.rel{font-size:.86rem;line-height:1.9}
footer{margin-top:22px;font-size:.76rem;color:var(--ink2);border-top:1px solid var(--line);padding-top:12px}
@media(min-width:640px){.grid{grid-template-columns:repeat(5,1fr)}.modes{grid-template-columns:1fr 1fr}}
"""


def js_bundle(data, lang):
    payload = {
        "areas": area_payload(data),
        "arex": data["arex"], "lim": data["limousine"], "subway": data["subway"], "taxi": data["taxi"],
        "names": {a["id"]: {L: AREA_NAMES[a["id"]][i] for i, L in enumerate(["en", "ja", "tw", "cn", "es"])} for a in data["areas"]},
        "tips": {a["id"]: {L: AREA_TIP[a["id"]][i] for i, L in enumerate(["en", "ja", "tw", "cn", "es"])} for a in data["areas"]},
    }
    return json.dumps(payload, ensure_ascii=False)


def tool_page(data, lang="en"):
    D = js_bundle(data, lang)
    Tj = json.dumps({k: v for k, v in T.items()}, ensure_ascii=False)
    Mj = json.dumps(META, ensure_ascii=False)
    areas_html = "".join(
        '<button type="button" data-a="%s">%s</button>' % (a["id"], AREA_NAMES[a["id"]][0]) for a in data["areas"])
    e = T["en"]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebApplication",
             "name": "Incheon Airport to hotel transfer cost calculator (2026)",
             "url": BASE + TOOL,
             "description": "Compares the AREX Express (₩13,000), the AREX all-stop train (₩4,750 from T1, ₩5,350 from T2), the airport limousine (₩17,000–18,000) and the taxi (fixed zone fares ₩75,000–95,000 for these nine areas, ₩70,000 in the Gangseo zone, or the official meter) for nine Seoul hotel areas, per person and for the group. Fares are the operators' 2026 prices; the taxi meter range is computed from the Seoul tariff and a TMAP road distance.",
             "applicationCategory": "TravelApplication", "operatingSystem": "Any (web browser)",
             "inLanguage": ["en", "ja", "tw", "cn", "es"], "isAccessibleForFree": True,
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"},
             "featureList": ["AREX Express, AREX all-stop, airport limousine and taxi side by side",
                            "Nine hotel areas: Myeongdong, Seoul Station, Hongdae, Gwanghwamun, Dongdaemun, Gangnam, Jamsil, Itaewon, Yeouido",
                            "Per-person and group totals, day and night taxi meter",
                            "A free iframe widget for blogs",
                            "English, Japanese, Chinese (traditional and simplified) and Spanish, no login"]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Korea Travel Bible", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Free travel tools", "item": BASE + "/tools/"},
                {"@type": "ListItem", "position": 3, "name": "Airport to hotel transfer cost", "item": BASE + TOOL}]},
            {"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": "How much is a taxi from Incheon Airport to Myeongdong?",
                 "acceptedAnswer": {"@type": "Answer", "text": "A fixed-fare taxi between Incheon Airport and Seoul's zone C (Myeongdong, Seoul Station, Jongno, Yongsan) is ₩85,000 for a mid-size taxi and ₩120,000 for a deluxe taxi, tolls included. On the meter the same trip is roughly ₩56,000–63,000 plus toll, more at night: +20% between 22–23 and 02–04, +40% between 23–02."}},
                {"@type": "Question", "name": "What is the cheapest way from Incheon Airport to Hongdae?",
                 "acceptedAnswer": {"@type": "Answer", "text": "The AREX all-stop train: ₩4,650 from Terminal 1 and ₩5,250 from Terminal 2, with no transfer because the train stops at Hongik University Station. The airport limousine 6002 costs ₩17,000 and the fixed taxi fare is ₩75,000 for a mid-size car."}},
                {"@type": "Question", "name": "Do I need a transfer from the AREX to my hotel?",
                 "acceptedAnswer": {"@type": "Answer", "text": "Only if your hotel is not at Seoul Station or Hongdae. The Express train ends at Seoul Station; from there Myeongdong is two subway stops, Dongdaemun about 12 minutes and Gangnam about 30 minutes. The page adds the ₩1,550 subway base fare only where a transfer is needed."}},
                {"@type": "Question", "name": "Does the airport limousine take T-money?",
                 "acceptedAnswer": {"@type": "Answer", "text": "Yes — the airport limousine takes T-money and cash, but not the Climate Card. A foreign credit card cannot be used on the bus. On the way into Seoul from Terminal 1, routes 6001, 6002 and 6015 also take walk-up passengers when seats are free."}}]},
        ]}
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<!-- Google tag (gtag.js) — GA4 stream "Korea Travel Bible (koreatravelbible.com)" -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-LZJCQWM2YS"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  if (!/[?&]qa=1(?:&|$)/.test(location.search)) gtag('config', 'G-LZJCQWM2YS');
</script>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#fcfaf7">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>{META["en"]["title"]}</title>
<meta name="description" content="{META["en"]["desc"]}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/icons/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">
<link rel="manifest" href="/manifest.json">
<link rel="canonical" id="canonical" href="{BASE}{TOOL}">
<link rel="alternate" hreflang="en" href="{BASE}{TOOL}">
<link rel="alternate" hreflang="ja" href="{BASE}/ja{TOOL}">
<link rel="alternate" hreflang="zh-Hant" href="{BASE}/tw{TOOL}">
<link rel="alternate" hreflang="es" href="{BASE}/es{TOOL}">
<link rel="alternate" hreflang="zh-Hans" href="{CN_BASE}{CNPAGE}">
<link rel="alternate" hreflang="x-default" href="{BASE}{TOOL}">
<meta property="og:title" content="{META["en"]["og"]}">
<meta property="og:description" content="{META["en"]["desc"]}">
<meta property="og:type" content="website">
<meta property="og:url" content="{BASE}{TOOL}">
<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-en-1200x630.png">
<meta property="og:site_name" content="Korea Travel Bible">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="ja_JP">
<meta property="og:locale:alternate" content="zh_TW">
<meta property="og:locale:alternate" content="es_ES">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{META["en"]["og"]}">
<meta name="twitter:description" content="{META["en"]["desc"]}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
<link rel="stylesheet" href="/assets/ktb-chat.css?v=20261217a">
<link rel="stylesheet" href="/assets/ktb-tabbar.css?v=20261217a">
<meta name="apple-mobile-web-app-title" content="Korea 109"><link rel="stylesheet" href="/assets/ktb-install.css?v=20261217a"></head>
<body>
<div class="wrap">
<header>
  <div class="kicker" data-i18n="kicker">{e["kicker"]}</div>
  <h1 data-i18n="h1">{e["h1"]}</h1>
  <p class="sub" data-i18n="sub">{e["sub"]}</p>
  <p class="note" style="font-size:.82rem;line-height:1.6;color:var(--ink2);margin:6px 0 0">The fare is the one for the <b>area</b> you pick, not a quote for one building: the last few minutes from the station or the bus stop to your door are walked, not paid for, and a metered taxi is a range rather than a fixed price. This page compares the operators' published 2026 fares — it does not look up your hotel.</p>
</header>
<div class="langs" id="langs" role="group" aria-label="Language"></div>

<section class="panel">
  <h2 data-i18n="lblAreaPick">{e["lblAreaPick"]}</h2>
  <div class="grid" id="areas" role="group">{areas_html}</div>
  <span class="lbl" data-i18n="lTerminal">{e["lTerminal"]}</span>
  <div class="seg" id="term" role="group">
    <button type="button" data-t="T1" aria-pressed="true">Incheon T1</button>
    <button type="button" data-t="T2" aria-pressed="false">Incheon T2</button>
  </div>
  <span class="lbl" data-i18n="lPeople">{e["lPeople"]}</span>
  <div class="step"><button type="button" id="minus" aria-label="minus">−</button><span class="val" id="paxV">2</span><button type="button" id="plus" aria-label="plus">+</button></div>
  <span class="lbl" data-i18n="lTime">{e["lTime"]}</span>
  <div class="seg" id="time" role="group">
    <button type="button" data-n="day" aria-pressed="true" data-i18n="tm1">{e["tm1"]}</button>
    <button type="button" data-n="n1" aria-pressed="false" data-i18n="tm2">{e["tm2"]}</button>
    <button type="button" data-n="n2" aria-pressed="false" data-i18n="tm3">{e["tm3"]}</button>
  </div>
</section>

<div class="big" id="verdict">
  <div class="k" data-i18n="cheapestEach">{e["cheapestEach"]}</div>
  <div class="v" id="bigVal">—</div>
  <div class="n" id="bigName">—</div>
  <div class="two">
    <div><span data-i18n="thGroup">{e["thGroup"]}</span> <b id="bigGroup">—</b></div>
    <div><span data-i18n="cheapestGroup">{e["cheapestGroup"]}</span> <b id="bigGroupName">—</b></div>
  </div>
</div>

<section class="panel">
  <div class="modes" id="modes"></div>
</section>

<section class="panel" id="book">
  <h2 data-i18n="bookH">Book the airport leg ahead</h2>
  <p class="small" data-i18n="bookP">The fares above are what you pay at the counter. Both links below book the same leg in advance on Trip.com — the train as a ticket you show at the gate, the car at a price fixed at booking.</p>
  <div style="display:grid;gap:7px;margin:9px 0 0">
    <a data-ktb-partner="trip" href="https://www.dpbolvw.net/click-101945522-15735051?sid=ktb-tool-pickup&amp;url=https%3A%2F%2Fwww.trip.com%2Fairport-transfers%2Fairport-icn%2F" target="_blank" rel="sponsored noopener" style="display:block;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:#fff;text-decoration:none;color:var(--brand);font-weight:800;font-size:.9rem;line-height:1.35" data-i18n="book1">Incheon Airport → your hotel, car — Trip.com</a>
    <a data-ktb-partner="trip" href="https://www.jdoqocy.com/click-101945522-15735051?sid=ktb-tool-arex&amp;url=https%3A%2F%2Fwww.trip.com%2Fthings-to-do%2Fdetail%2F50095890%2F" target="_blank" rel="sponsored noopener" style="display:block;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:#fff;text-decoration:none;color:var(--brand);font-weight:800;font-size:.9rem;line-height:1.35" data-i18n="book2">AREX Express ticket, bought ahead — Trip.com</a>
  </div>

  <p class="small" data-i18n="bookRef">Affiliate links (Trip.com): the price you pay is the same.</p>
</section>

<section class="panel" id="areaCard">
  <h2 id="areaH">—</h2>
  <div class="kv" id="areaKv"></div>
  <p class="tip" id="areaTip"></p>
</section>

<section class="panel">
  <h2 data-i18n="calcH">{e["calcH"]}</h2>
  <ul class="calc">
    <li data-i18n="calc1">{e["calc1"]}</li>
    <li data-i18n="calc2">{e["calc2"]}</li>
    <li data-i18n="calc3">{e["calc3"]}</li>
    <li data-i18n="calc4" id="calc4">{e["calc4"]}</li>
    <li data-i18n="calc5">{e["calc5"]}</li>
    <li data-i18n="calc6">{e["calc6"]}</li>
  </ul>
</section>

<section class="panel nightbox">
  <h2 data-i18n="nightH">{e["nightH"]}</h2>
  <p data-i18n="nightBody" style="margin:0">{e["nightBody"]}</p>
</section>

<section class="panel" id="embedBox">
  <h2 data-i18n="embedH">{e["embedH"]}</h2>
  <p class="small" data-i18n="embedP">{e["embedP"]}</p>
  <textarea id="embedCode" rows="4" readonly aria-label="iframe code">&lt;iframe src="{BASE}{EMBED}?area=myeongdong&amp;lang=en" width="100%" height="380" style="border:0;max-width:560px" title="Incheon Airport to hotel fare calculator — Korea Travel Bible" loading="lazy"&gt;&lt;/iframe&gt;</textarea>
  <button class="copy" id="copyBtn" type="button" data-i18n="copy">{e["copy"]}</button>
</section>

<section class="panel">
  <h2 data-i18n="srcH">{e["srcH"]}</h2>
  <ul class="calc">
    <li><a href="https://www.airportrailroad.com/train/express/introduce" rel="noopener">AREX — Express and all-stop fares</a></li>
    <li><a href="https://airportlimousine.co.kr/sub/sub02_01.php" rel="noopener">Airport Limousine — fare table</a></li>
    <li><a href="https://news.seoul.go.kr/traffic/archives/1659" rel="noopener">Seoul Metropolitan Government — taxi tariff and airport zone fares</a></li>
    <li><a href="https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200023" rel="noopener">Seoul price information — taxi</a></li>
  </ul>
  <p class="rel" style="margin-top:10px"><b data-i18n="relH">{e["relH"]}</b><br>
    <a href="/tools/subway-cost-calc/" data-i18n="relTransit">{e["relTransit"]}</a><br>
    <a href="/hub/around/" data-i18n="relAround">{e["relAround"]}</a><br>
    <a href="/hub/nearby/" data-i18n="relNear">{e["relNear"]}</a>
    <br><a href="/tools/night-arrival/" data-i18n="relNight">Landing after the last train? Night buses, taxi and the 05:08 train</a>
  </p>
</section>

<footer data-i18n="foot">{e["foot"]}</footer>
</div>
<script>
var D={D}, T={Tj}, META={Mj};
var lang="en";
try{{var q=(location.search.match(/[?&]lang=(en|ja|tw|cn|es)\\b/)||[])[1]||(function(){{try{{var s=(localStorage.getItem('ktb.lang')||localStorage.getItem('ktbhub.lang.v1')||'').toLowerCase();if(s==='zh'||s==='zh-hant'||s==='zh-tw')s='tw';if(s==='zh-hans'||s==='zh-cn')s='cn';return /^(en|ja|tw|cn|es)$/.test(s)?s:'';}}catch(e){{return '';}}}})();
var nl=(navigator.language||"").toLowerCase();
if(q)lang=q;else if(nl.indexOf("ja")===0)lang="ja";
else if(nl.indexOf("zh")===0)lang=(nl.indexOf("tw")>0||nl.indexOf("hk")>0||nl.indexOf("hant")>0)?"tw":"cn";
else if(nl.indexOf("es")===0)lang="es";}}catch(e){{}}
var state={{area:"myeongdong",t:"T1",n:2,night:"day"}};
function t(k){{return (T[lang]&&T[lang][k])||T.en[k]||"";}}
function rep(s,o){{return s.replace(/\\{{(\\w+)\\}}/g,function(m,k){{return o[k]!==undefined?o[k]:m;}});}}
function won(v){{return "₩"+v.toLocaleString(lang==="es"?"es-ES":"en-US");}}
function area(){{for(var i=0;i<D.areas.length;i++)if(D.areas[i].id===state.area)return D.areas[i];return D.areas[0];}}
function cars(){{return Math.ceil(state.n/4);}}
function meter(km,night){{
  var x=D.taxi.mid, base=x.base, unit=x.per_won;
  if(night==="n2"){{base=x.night2_base;unit=x.night2_per_won;}}
  else if(night==="n1"){{base=x.night1_base;unit=x.night1_per_won;}}
  var dist=Math.max(0,km*1000-x.base_km*1000);
  var df=Math.ceil(dist/x.per_m)*unit;
  var lo=base+df+Math.floor(D.taxi.slow_min_low*60/x.time_sec)*unit;
  var hi=base+df+Math.floor(D.taxi.slow_min_high*60/x.time_sec)*unit;
  return [Math.round(lo,-3),Math.round(hi,-3)];
}}
function build(){{
  var a=area(), T1=state.t==="T1", z=a.zone;
  var expToStation=(a.arex.station==="Seoul Station");
  var expExtra=expToStation?a.arex.extra:D.subway.base;
  var expExtraMin=expToStation?a.arex.extra_min:20;
  var expFare=D.arex.express.adult+expExtra;
  var expMin=(T1?D.arex.express.t1_min:D.arex.express.t2_min)+expExtraMin;
  var allFare, allMin;
  if(a.arex.station==="Hongik University Station"){{
    allFare=(T1?D.arex.allstop.t1_hongdae:D.arex.allstop.t2_hongdae)+a.arex.extra;
    allMin=(T1?47:54)+a.arex.extra_min;
  }}else{{
    allFare=(T1?D.arex.allstop.t1_seoul:D.arex.allstop.t2_seoul)+a.arex.extra;
    allMin=(T1?D.arex.allstop.t1_min:D.arex.allstop.t2_min)+a.arex.extra_min;
  }}
  var bus=a.bus.slice().sort(function(p,q){{return p.fare-q.fare||p.min-q.min;}})[0];
  var m=meter(a.km,state.night);
  var carN=cars();
  var rows=[
    {{id:"exp",k:"mExp",ks:"mExpS",each:expFare,total:expFare*state.n,time:"≈"+expMin+"′",door:"Seoul Station "+(expToStation?(a.arex.extra?rep(t("plusSubway"),{{p:won(a.arex.extra)}}):" · "+t("noTransfer")):rep(t("plusSubway"),{{p:won(expExtra)}})),sub:""}},
    {{id:"all",k:"mAll",ks:"mAllS",each:allFare,total:allFare*state.n,time:"≈"+allMin+"′",door:a.arex.station+(a.arex.extra?rep(t("plusSubway"),{{p:won(a.arex.extra)}}):" · "+t("noTransfer")),sub:a.arex.extra?'<span class="tiny">'+rep(t("plusSubway"),{{p:won(a.arex.extra)}})+'</span>':""}},
    {{id:"bus",k:"mLim",ks:"mLimS",each:bus.fare,total:bus.fare*state.n,time:"≈"+bus.min+"′",door:bus.stop+" · "+bus.no,sub:""}},
    {{id:"fix",k:"mFix",ks:"mFixS",each:D.taxi.zones[z].mid,total:D.taxi.zones[z].mid*carN,time:"≈"+a.drive+"′",door:t("perCar")+(carN>1?" · "+rep(t("cars"),{{n:carN}}):""),sub:""}},
    {{id:"meter",k:"mMeter",ks:"mMeterS",each:m[0]+"–"+m[1],total:"",time:"≈"+a.drive+"′",door:t("perCar")+(carN>1?" · "+rep(t("cars"),{{n:carN}}):""),sub:""}}
  ];
  // per-person and group totals (the meter uses the midpoint of its range)
  var per=rows.map(function(r){{return r.id==="meter"?(m[0]+m[1])/2*carN/state.n:(r.id==="fix"?D.taxi.zones[z].mid*carN/state.n:r.total/state.n);}});
  var minPer=Math.min.apply(null,per);
  var minGroup=Math.min.apply(null,rows.map(function(r,i){{return r.id==="meter"?(m[0]+m[1])/2*carN:(r.id==="fix"?D.taxi.zones[z].mid*carN:r.total);}}));
  var html="";
  rows.forEach(function(r,i){{
    var isBestEach=(per[i]===minPer);
    var groupTotal=(r.id==="meter")?(won(m[0]*carN)+"–"+won(m[1]*carN)):(r.id==="fix"?won(D.taxi.zones[z].mid*carN):won(r.total));
    html+='<div class="mode'+(isBestEach?" best":"")+'"><div class="top"><div class="nm">'+(isBestEach?'<span class="badge">'+t("cheapestEach")+'</span>':"")+t(r.k)+"<small>"+t(r.ks)+"</small></div><div class=\\"pr\\">"+(typeof r.each==="number"?won(r.each):won(m[0])+"–"+won(m[1]))+(r.id==="fix"?'<small>'+t("perCar")+'</small>':'')+"</div></div>"+
      '<div class="meta"><span>'+t("thGroup")+": <b>"+groupTotal+"</b></span><span>'+t("thTime")+": "+r.time+"</span><span>"+t("thDoor")+": "+r.door+"</span></div></div>";
  }});
  document.getElementById("modes").innerHTML=html;
  // verdict: cheapest per person
  var best=rows[per.indexOf(minPer)];
  document.getElementById("bigVal").textContent=(best.id==="meter")?won(m[0])+"–"+won(m[1]):won(best.each);
  document.getElementById("bigName").textContent=t(best.k)+" · "+t(best.ks);
  document.getElementById("bigGroup").textContent=(best.id==="meter")?won(Math.round(m[0]*carN))+"–"+won(Math.round(m[1]*carN)):(best.id==="fix"?won(D.taxi.zones[z].mid*carN):won(best.total));
  var gIdx=0, gMin=1e18;
  rows.forEach(function(r,i){{var v=(r.id==="meter")?(m[0]+m[1])/2*carN:(r.id==="fix"?D.taxi.zones[z].mid*carN:r.total);if(v<gMin){{gMin=v;gIdx=i;}}}});
  document.getElementById("bigGroupName").textContent=t(rows[gIdx].k);
  var two=document.querySelectorAll("#verdict .two div span");
  if(two.length===2){{two[0].textContent=t("thGroup")+" · "+rep(t("paxN"),{{n:state.n}});two[1].textContent=t("cheapestGroup");}}
  // area card
  document.getElementById("areaH").textContent=rep(t("areaH"),{{a:D.names[a.id][lang]}});
  var kv="";
  kv+='<b>'+t("areaBusH")+'</b><span>'+a.bus.map(function(b){{return b.no+" · "+won(b.fare)+" · "+b.stop;}}).join("<br>")+'</span>';
  kv+='<b>'+t("areaArexH")+'</b><span>'+a.arex.station+(a.arex.extra?" · "+rep(t("plusSubway"),{{p:won(a.arex.extra)}}):" · "+t("noTransfer"))+'</span>';
  kv+='<b>'+t("areaTaxiH")+'</b><span>'+rep(t("taxiZone"),{{z:z,mid:won(D.taxi.zones[z].mid),dlx:won(D.taxi.zones[z].deluxe),lo:won(m[0]),hi:won(m[1])}})+'</span>';
  document.getElementById("areaKv").innerHTML=kv;
  document.getElementById("areaTip").textContent=D.tips[a.id][lang];
  var c4=document.getElementById("calc4");
  if(T[lang]&&T[lang].calc4)c4.textContent=rep(T[lang].calc4,{{km:a.km}});
  var eb=document.getElementById("embedCode");
  if(eb)eb.value='<iframe src="{BASE}{EMBED}?area='+a.id+'&lang='+lang+'" width="100%" height="380" style="border:0;max-width:560px" title="Incheon Airport to hotel fare calculator — Korea Travel Bible" loading="lazy"></iframe>';
  var ls=document.querySelectorAll("#areas button");
  for(var i=0;i<ls.length;i++)ls[i].setAttribute("aria-pressed",ls[i].getAttribute("data-a")===state.area?"true":"false");
}}
function paint(){{
  document.documentElement.lang=lang;
  var m=META[lang]||META.en;
  document.title=m.title;
  var d=document.querySelector('meta[name="description"]');if(d)d.setAttribute("content",m.desc);
  var ot=document.querySelector('meta[property="og:title"]');if(ot)ot.setAttribute("content",m.og);
  var od=document.querySelector('meta[property="og:description"]');if(od)od.setAttribute("content",m.desc);
  var tt=document.querySelector('meta[name="twitter:title"]');if(tt)tt.setAttribute("content",m.og);
  var td=document.querySelector('meta[name="twitter:description"]');if(td)td.setAttribute("content",m.desc);
  var ol=document.querySelector('meta[property="og:locale"]');if(ol)ol.setAttribute("content",m.locale);
  var els=document.querySelectorAll("[data-i18n]");
  for(var i=0;i<els.length;i++){{var k=els[i].getAttribute("data-i18n");if(T[lang]&&T[lang][k]!=null)els[i].textContent=T[lang][k];}}
  var lb=document.getElementById("langs").children;
  for(var j=0;j<lb.length;j++)lb[j].setAttribute("aria-pressed",lb[j].getAttribute("data-l")===lang?"true":"false");
  var ab=document.querySelectorAll("#areas button");
  for(var q2=0;q2<ab.length;q2++){{var aid=ab[q2].getAttribute("data-a");if(D.names[aid])ab[q2].textContent=D.names[aid][lang];}}
  build();
}}
(function(){{
  /* 2026-12-15 (P1-1): the language switch writes ?lang= too — the bottom bar reads
   that parameter first, so without this it stays in the previous language and a
   shared link opens the old one. */
function ktbSyncLangURL(L){{
  try{{
    if(window.KTB_TABBAR&&window.KTB_TABBAR.setLang){{window.KTB_TABBAR.setLang(L);return;}}
    var keep=(location.search||"").replace(/^\?/,"").split("&").filter(function(p){{
      return p&&!/^lang=(en|ja|tw|cn|es)$/.test(p);
    }});
    if(L&&L!=="en")keep.push("lang="+L);
    history.replaceState(null,"",location.pathname+(keep.length?"?"+keep.join("&"):"")+location.hash);
  }}catch(e){{}}
}}

var box=document.getElementById("langs");
  [["en","EN"],["ja","日本語"],["tw","繁中"],["cn","简中"],["es","ES"]].forEach(function(p){{
    var b=document.createElement("button");b.type="button";b.textContent=p[1];b.setAttribute("data-l",p[0]);
    b.addEventListener("click",function(){{lang=p[0];paint();ktbSyncLangURL(lang);}});box.appendChild(b);
  }});
}})();
document.getElementById("areas").addEventListener("click",function(e){{var b=e.target.closest("button");if(!b)return;state.area=b.getAttribute("data-a");build();}});
document.getElementById("term").addEventListener("click",function(e){{var b=e.target.closest("button");if(!b)return;state.t=b.getAttribute("data-t");build();
  var bs=this.querySelectorAll("button");for(var i=0;i<bs.length;i++)bs[i].setAttribute("aria-pressed",bs[i]===b?"true":"false");}});
document.getElementById("time").addEventListener("click",function(e){{var b=e.target.closest("button");if(!b)return;state.night=b.getAttribute("data-n");build();
  var bs=this.querySelectorAll("button");for(var i=0;i<bs.length;i++)bs[i].setAttribute("aria-pressed",bs[i]===b?"true":"false");}});
document.getElementById("minus").addEventListener("click",function(){{state.n=Math.max(1,state.n-1);document.getElementById("paxV").textContent=state.n;build();}});
document.getElementById("plus").addEventListener("click",function(){{state.n=Math.min(8,state.n+1);document.getElementById("paxV").textContent=state.n;build();}});
document.getElementById("copyBtn").addEventListener("click",function(){{var b=this,ta=document.getElementById("embedCode");ta.select();try{{document.execCommand("copy");}}catch(e){{}}b.textContent=t("copied");setTimeout(function(){{b.textContent=t("copy");}},1600);}});
document.getElementById("paxV").textContent=state.n;
/* KTB-BOOKPANEL — Trip.com (CJ Affiliate) strings for the #book panel, added 2026-12-11 */
(function(){{var add={{en:{{bookH:'Book the airport leg ahead',bookP:'The fares above are what you pay at the counter. Both links below book the same leg in advance on Trip.com — the train as a ticket you show at the gate, the car at a price fixed at booking.',book1:'Incheon Airport → your hotel, car — Trip.com',book2:'AREX Express ticket, bought ahead — Trip.com',bookRef:'Affiliate links (Trip.com): the price you pay is the same.'}},ja:{{bookH:'空港までの移動を先に予約',bookP:'上の運賃は窓口で払う金額です。下の2つは同じ区間をTrip.comで事前に予約するもので、列車は改札で見せるチケット、車は予約時に確定した料金になります。',book1:'仁川空港→ホテルまで車で — Trip.com',book2:'AREX直通チケットを事前購入 — Trip.com',bookRef:'アフィリエイトリンク（Trip.com）：支払額は変わりません。'}},tw:{{bookH:'機場交通先訂好',bookP:'上面的票價是現場窗口付的金額。下面兩個是把同一段路在 Trip.com 先訂好：列車是閘口出示的車票，接送是預訂時就固定的價格。',book1:'仁川機場→飯店，專車接送 — Trip.com',book2:'AREX 直達車票，先買好 — Trip.com',bookRef:'聯盟連結（Trip.com）：你付的價格不變。'}},cn:{{bookH:'机场交通先订好',bookP:'上面的票价是现场窗口付的金额。下面两个是把同一段路在 Trip.com 先订好：列车是闸口出示的车票，接送是预订时就固定的价格。',book1:'仁川机场→酒店，专车接送 — Trip.com',book2:'AREX 直达车票，先买好 — Trip.com',bookRef:'联盟链接（Trip.com）：你付的价格不变。'}},es:{{bookH:'Reserva el trayecto al aeropuerto con antelación',bookP:'Las tarifas de arriba son las que se pagan en la taquilla. Los dos enlaces reservan el mismo trayecto por adelantado en Trip.com: el tren como billete que muestras en el torno y el coche con el precio fijado al reservar.',book1:'Aeropuerto de Incheon → tu hotel, en coche — Trip.com',book2:'Billete del AREX Express, comprado antes — Trip.com',bookRef:'Enlaces de afiliado (Trip.com): pagas el mismo precio.'}}}};for(var l in add){{if(T[l]){{for(var k in add[l])T[l][k]=add[l][k];}}}}}})();
paint();
</script>
<script src="/assets/ktb-pass-config.js?v=20261217a" defer></script>
<script src="/assets/ktb-chat.js?v=20261217a" defer></script>
<script src="/assets/ktb-tabbar.js?v=20261217a" defer></script>
<script src="/assets/ktb-static-i18n.js?v=20261217a" defer></script>
<!-- 2026-12-15 (P0-1): this page keeps one address, so no link to it carries ?lang=
     any more (robots.txt disallows the query). The language the reader last read is
     remembered in this browser by assets/ktb-lang-link.js, and the tool reads it
     between ?lang= and navigator.language — so a reader who came from /ja/ still
     lands on Japanese, and a first visit still follows the browser. -->
<script src="/assets/ktb-lang-link.js?v=20261217a" defer></script>
<script src="/assets/ktb-install.js?v=20261226a" defer></script></body>
</html>
"""


def embed_page(data):
    D = js_bundle(data, "en")
    Tj = json.dumps(T, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<title>Incheon Airport to hotel fare — embeddable — Korea Travel Bible</title>
<meta name="description" content="Incheon Airport to hotel fare — embeddable — Korea Travel Bible">
<meta property="og:title" content="Incheon Airport to hotel fare — embeddable — Korea Travel Bible">
<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-en-1200x630.png">
<meta property="og:description" content="Incheon Airport to hotel fare — embeddable — Korea Travel Bible">
<meta property="og:type" content="website">
<link rel="canonical" href="{BASE}{EMBED}">
<style>
:root{{--ink:#2b2620;--ink2:#5c5348;--line:#ece3d7;--bg:#fffdfa;--brand:#3f6b55}}
*{{box-sizing:border-box}}html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:var(--bg);color:var(--ink);font:14px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Hiragino Sans","PingFang SC","Microsoft YaHei",sans-serif}}
.w{{padding:10px 11px 8px}}
.h{{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px}}
.h b{{font-size:.86rem}}
.h select{{font:inherit;font-size:.8rem;padding:4px 6px;border:1px solid var(--line);border-radius:8px;background:#fff;max-width:52%}}
.ts{{display:flex;gap:5px;margin:0 0 7px}}
.ts button{{flex:1;font:inherit;font-size:.76rem;padding:4px 3px;border:1px solid var(--line);border-radius:8px;background:#fff;cursor:pointer}}
.ts button[aria-pressed=true]{{border-color:var(--brand);background:#eef4f0;font-weight:700}}
table{{width:100%;border-collapse:collapse;font-size:.78rem}}
td{{padding:5px 2px;border-bottom:1px solid var(--line);vertical-align:top}}
td.pr{{text-align:right;font-weight:800;white-space:nowrap}}
tr.best td{{background:#f2f7f4}}
small{{color:var(--ink2);display:block;font-size:.68rem;font-weight:400;line-height:1.3}}
.f{{display:flex;justify-content:space-between;gap:8px;align-items:center;margin-top:7px;font-size:.68rem;color:var(--ink2)}}
.f a{{color:var(--brand);font-weight:700;text-decoration:none}}
</style>
</head>
<body>
<div class="w">
  <div class="h"><b id="ttl">Incheon Airport → your hotel</b>
    <select id="sel" aria-label="Hotel area"></select></div>
  <div class="ts" id="ts"><button type="button" data-t="T1" aria-pressed="true">T1</button><button type="button" data-t="T2" aria-pressed="false">T2</button><button type="button" data-n="day" aria-pressed="true" id="dayb">Day</button><button type="button" data-n="n2" aria-pressed="false" id="nb">Night</button></div>
  <table><tbody id="rows"></tbody></table>
  <div class="f"><span id="checked">Checked 2026-12-09 · adult fares</span><a id="back" href="{BASE}{TOOL}?utm_source=ktb_embed&amp;utm_medium=widget" target="_blank" rel="noopener">Powered by Korea Travel Bible ↗</a></div>
</div>
<script>
var D={D},T={Tj};
var q=location.search, st={{area:(q.match(/[?&]area=([a-z-]+)/)||[])[1]||"myeongdong",t:((q.match(/[?&]t=(T1|T2)/)||[])[1])||"T1",night:((q.match(/[?&]night=(day|n2)/)||[])[1])||"day"}};
var lang=((q.match(/[?&]lang=(en|ja|tw|cn|es)/)||[])[1])||"en";
function t(k){{return (T[lang]&&T[lang][k])||T.en[k]||"";}}
function won(v){{return "₩"+v.toLocaleString("en-US");}}
function area(){{for(var i=0;i<D.areas.length;i++)if(D.areas[i].id===st.area)return D.areas[i];return D.areas[0];}}
function meter(km,night){{var x=D.taxi.mid,base=x.base,unit=x.per_won;if(night==="n2"){{base=x.night2_base;unit=x.night2_per_won;}}
 var dist=Math.max(0,km*1000-x.base_km*1000),df=Math.ceil(dist/x.per_m)*unit;
 return [Math.round(base+df+Math.floor(D.taxi.slow_min_low*60/x.time_sec)*unit,-3),Math.round(base+df+Math.floor(D.taxi.slow_min_high*60/x.time_sec)*unit,-3)];}}
function draw(){{
  var a=area(),T1=st.t==="T1",z=a.zone,m=meter(a.km,st.night);
  var ef=D.arex.express.adult+(a.arex.station==="Seoul Station"?a.arex.extra:D.subway.base);
  var af=(a.arex.station==="Hongik University Station")?(T1?D.arex.allstop.t1_hongdae:D.arex.allstop.t2_hongdae):(T1?D.arex.allstop.t1_seoul:D.arex.allstop.t2_seoul);
  af+=a.arex.extra;
  var bus=a.bus.slice().sort(function(p,q){{return p.fare-q.fare;}})[0];
  var rows=[["AREX Express",ef,"to Seoul Station"+(a.arex.station==="Seoul Station"?"":" + subway")],["AREX all-stop",af,"to "+a.arex.station],["Limousine "+bus.no,bus.fare,bus.stop],["Taxi fixed ("+z+")",D.taxi.zones[z].mid,"per car · tolls incl."],["Taxi meter",null,"per car · tolls extra"]];
  var minp=Math.min(ef,af,bus.fare,D.taxi.zones[z].mid);
  var h="";
  rows.forEach(function(r){{var v=r[1]===null?won(m[0])+"–"+won(m[1]):won(r[1]);h+='<tr'+(r[1]===minp?' class="best"':'')+'><td>'+r[0]+'<small>'+r[2]+'</small></td><td class="pr">'+v+'</td></tr>';}});
  document.getElementById("rows").innerHTML=h;
  document.getElementById("ttl").textContent=(lang==="en"?(a.id==="seoul-station"?"Incheon → Seoul Station":"Incheon → "+D.names[a.id].en):D.names[a.id][lang]);
  document.getElementById("sel").value=a.id;
  var bs=document.querySelectorAll("#ts button");
  for(var i=0;i<bs.length;i++){{var b=bs[i];var on=(b.getAttribute("data-t")&&b.getAttribute("data-t")===st.t)||(b.getAttribute("data-n")&&b.getAttribute("data-n")===st.night);b.setAttribute("aria-pressed",on?"true":"false");}}
}}
var sel=document.getElementById("sel");
D.areas.forEach(function(a){{var o=document.createElement("option");o.value=a.id;o.textContent=D.names[a.id][lang];sel.appendChild(o);}});
sel.addEventListener("change",function(){{st.area=this.value;draw();}});
document.getElementById("ts").addEventListener("click",function(e){{var b=e.target.closest("button");if(!b)return;
  if(b.getAttribute("data-t"))st.t=b.getAttribute("data-t");if(b.getAttribute("data-n"))st.night=b.getAttribute("data-n");draw();}});
document.getElementById("dayb").textContent=t("dayLbl");
document.getElementById("nb").textContent=t("nightLbl");
document.getElementById("back").href="{BASE}{TOOL}?area="+st.area+"&amp;lang="+lang+"&amp;utm_source=ktb_embed&amp;utm_medium=widget";
draw();
</script>
</body>
</html>
"""


# 2027-01-02 (GEO-First P0 #2): the zh-Hans static page had no FAQ and no JSON-LD.
# Four questions answered from the page's own table (same figures as the cards:
# Myeongdong meter ₩56,000–₩63,000, fixed zone C ₩85,000/₩120,000, Hongdae all-stop
# ₩4,650 T1 / ₩5,250 T2, limousine ₩17,000, subway base ₩1,550), shown on the page
# and emitted as FAQPage next to a WebPage + BreadcrumbList for its canonical.
CN_FAQ = [
    ("从仁川机场到明洞坐出租车多少钱？",
     "机场↔首尔 C 区（明洞、首尔站、钟路、龙山）的定额出租车，中型 ₩85,000、大型・模范 ₩120,000，含通行费。打表约 ₩56,000–₩63,000，另加通行费；夜间 22–23、02–04 加 20%，23–02 加 40%。"),
    ("从仁川机场到弘大最便宜怎么走？",
     "AREX 普通车：T1 ₩4,650、T2 ₩5,250，列车停弘大入口站，不用换乘。机场大巴 6002 是 ₩17,000，出租车定额中型 ₩75,000。"),
    ("坐 AREX 直达还要换乘吗？",
     "只有酒店不在首尔站或弘大时才需要。直达列车终点在首尔站；从首尔站到明洞是地铁 4 号线两站，东大门约 12 分钟，江南约 30 分钟。需要换乘的区域，表里才加上地铁基本票价 ₩1,550。"),
    ("机场大巴能刷 T-money 吗？",
     "可以。机场大巴收 T-money 和现金，但不能用气候同行卡；外国信用卡不能在大巴上刷。从 T1 进首尔时，6001、6002、6015 在有空位时也接受现场上车。"),
]


def cn_page(data):
    def won(v):
        return "₩{:,}".format(v)
    cards = []
    for a in data["areas"]:
        lo, hi = meter_range(a["km"], "day", data["taxi"])
        exp = data["arex"]["express"]["adult"] + (a["arex"]["extra"] if a["arex"]["station"] == "Seoul Station" else data["subway"]["base"])
        allf = ((data["arex"]["allstop"]["t1_hongdae"] if a["arex"]["station"].startswith("Hongik")
                 else data["arex"]["allstop"]["t1_seoul"]) + a["arex"]["extra"])
        bus = sorted(a["bus"], key=lambda b: b["fare"])[0]
        cards.append(
            '<div class="ac"><div class="ach"><b>%s</b><small>地铁 %s 区</small></div><dl>'
            '<div><dt>AREX 直达</dt><dd>%s</dd></div>'
            '<div><dt>AREX 普通车</dt><dd>%s</dd></div>'
            '<div><dt>机场大巴</dt><dd>%s<small>%s</small></dd></div>'
            '<div><dt>出租车定额</dt><dd>%s<small>含通行费</small></dd></div>'
            '<div><dt>出租车打表</dt><dd>%s–%s<small>+通行费</small></dd></div>'
            '</dl></div>'
            % (AREA_NAMES[a["id"]][3], a["zone"], won(exp), won(allf), won(bus["fare"]),
               bus["no"] + " · " + bus["stop"], won(data["taxi"]["zones"][a["zone"]]["mid"]), won(lo), won(hi)))
    zones = []
    for z in "ABCDE":
        zz = data["taxi"]["zones"][z]
        zones.append('<div class="zr"><b>%s 区</b><span>%s</span><span>中型 %s</span><span>大型 %s</span></div>'
                     % (z, zz["districts"], won(zz["mid"]), won(zz["deluxe"])))
    faq_html = "\n".join("<li><b>%s</b><br>%s</li>" % (q, a) for q, a in CN_FAQ)
    cn_ld = cn_tool_schema.script_tag(
        canon=CN_BASE + CNPAGE,
        name="仁川机场到酒店：每种交通到底多少钱",
        desc="仁川机场到明洞、首尔站、弘大、江南等 9 个住宿区的交通费静态对照：AREX 直达 ₩13,000、普通车 ₩4,750、机场大巴 ₩17,000、出租车定额 ₩75,000–95,000，含计算方式。",
        faqs=CN_FAQ,
        crumbs=[("首尔攻略", CN_BASE + "/"), ("免费工具", CN_BASE + "/tools/"),
                ("仁川机场到酒店交通费", CN_BASE + CNPAGE)])
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>仁川机场到明洞怎么走？AREX・大巴・出租车多少钱</title>
<meta name="description" content="仁川机场到明洞、首尔站、弘大、江南等 9 个住宿区的交通费静态对照：AREX 直达 ₩13,000、普通车 ₩4,750、机场大巴 ₩17,000、出租车定额 ₩75,000–95,000，含计算方式。">
<link rel="canonical" href="{CN_BASE}{CNPAGE}">
<link rel="alternate" hreflang="en" href="{BASE}{TOOL}">
<link rel="alternate" hreflang="ja" href="{BASE}/ja{TOOL}">
<link rel="alternate" hreflang="zh-Hant" href="{BASE}/tw{TOOL}">
<link rel="alternate" hreflang="es" href="{BASE}/es{TOOL}">
<link rel="alternate" hreflang="zh-Hans" href="{CN_BASE}{CNPAGE}">
<link rel="alternate" hreflang="x-default" href="{BASE}{TOOL}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Korea Travel Bible">
<meta property="og:title" content="仁川机场到酒店 交通费对照（2026）">
<meta property="og:description" content="9 个住宿区 × AREX・机场大巴・出租车，票价来自运营方 2026 年公布价格，另附计算方式。">
<meta property="og:url" content="{CN_BASE}{CNPAGE}">
<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-cn-1200x630.png">
<meta property="og:locale" content="zh_CN">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="仁川机场到酒店 交通费对照（2026）">
<meta name="twitter:description" content="9 个住宿区 × AREX・机场大巴・出租车，票价来自运营方 2026 年公布价格，另附计算方式。">
{cn_ld}
<style>
:root{{--ink:#2b2620;--ink2:#5c5348;--line:#ece3d7;--bg:#fcfaf7;--card:#fff;--brand:#3f6b55;--gold:#a9791c}}
*{{box-sizing:border-box}}html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif}}
.wrap{{max-width:760px;margin:0 auto;padding:18px 14px 40px}}
.kicker{{font-size:12px;letter-spacing:.04em;color:var(--ink2)}}
h1{{font-size:1.4rem;line-height:1.3;margin:.35em 0 .4em}}
.sub{{color:var(--ink2);font-size:.94rem;margin:0 0 16px}}
.panel{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;margin:0 0 14px}}
h2{{font-size:1rem;margin:0 0 10px}}
.acgrid{{display:grid;grid-template-columns:1fr;gap:8px}}
.ac{{border:1px solid var(--line);border-radius:12px;padding:10px 11px}}
.ach{{display:flex;justify-content:space-between;align-items:baseline;gap:8px;margin-bottom:6px}}
.ach small{{color:var(--ink2);font-size:.72rem}}
dl{{margin:0}}
dl div{{display:flex;justify-content:space-between;gap:10px;padding:3px 0;border-bottom:1px dashed var(--line)}}
dl div:last-child{{border-bottom:0}}
dt{{font-size:.78rem;color:var(--ink2)}}
dd{{margin:0;text-align:right;font-weight:700;font-size:.84rem}}
dd small{{display:block;font-weight:400;color:var(--ink2);font-size:.68rem;line-height:1.3}}
.zr{{display:grid;grid-template-columns:52px 1fr;gap:2px 8px;font-size:.8rem;padding:7px 0;border-bottom:1px dashed var(--line)}}
.zr span{{color:var(--ink2);font-size:.75rem}}
.zr span:nth-of-type(2),.zr span:nth-of-type(3){{color:var(--ink);font-weight:700;font-size:.8rem}}
.tip{{background:#f7f4ee;border-left:3px solid var(--gold);border-radius:0 10px 10px 0;padding:10px 12px;font-size:.86rem}}
ul.calc{{margin:0;padding-left:18px;font-size:.86rem;color:var(--ink2)}}
ul.calc li{{margin:0 0 8px}}
a{{color:#2f5d8a}}
.cta{{display:block;background:var(--brand);color:#fff;text-decoration:none;text-align:center;font-weight:700;border-radius:12px;padding:12px;margin:12px 0 0}}
footer{{margin-top:22px;font-size:.76rem;color:var(--ink2);border-top:1px solid var(--line);padding-top:12px}}
@media(min-width:620px){{.acgrid{{grid-template-columns:1fr 1fr}}}}
</style>
<link rel="manifest" href="/cn/manifest-cn.json"><link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png"><meta name="apple-mobile-web-app-title" content="首尔攻略"><meta name="mobile-web-app-capable" content="yes"><link rel="stylesheet" href="/assets/ktb-install.css?v={VER}"><script defer src="/assets/ktb-analytics.js?v={VER}"></script></head>
<body>
<div class="wrap">
<div class="kicker">仁川机场 → 酒店 · 2026 年票价 · 2026 年 12 月 9 日核对 · 简体中文静态版</div>
<h1>仁川机场到酒店：每种交通到底多少钱</h1>
<p class="sub">下表是静态对照：9 个住宿区 × AREX 直达、AREX 普通车、机场大巴、出租车定额与打表。票价来自各运营方 2026 年公布价格；需要按人数、航站楼和到达时间实时计算，请打开互动版。</p>

<div class="panel">
<div class="acgrid">
{''.join(cards)}
</div>
<p class="tip">注：AREX・大巴为每人票价（上表按 T1 计，T2 普通车加 ₩600）；出租车为每车价格，中型车为 5 人座，最多 4 位乘客；4 个大行李箱时 2 辆更轻松，国际出租车定额商品以 3 人为限。出租车定额含通行费，打表另加通行费；夜间（22–23、02–04）加 20%，23–02 加 40%。</p>
<a class="cta" href="{BASE}{TOOL}">按人数和到达时间计算 → 互动版</a>
</div>

<div class="panel">
<h2>这些数字怎么算的</h2>
<ul class="calc">
<li><b>AREX</b>：运营方公布票价。直达 ₩13,000（原价 T1 ₩18,500／T2 ₩19,100），43 分钟（T2 51 分钟）到首尔站；普通车到首尔站 T1 ₩4,750、T2 ₩5,350，到弘大 ₩4,650／₩5,250。单程票卡加 ₩100。</li>
<li><b>机场大巴</b>：首尔直通的一般线路成人 ₩17,000（6001、6002、6006、6007、6015 等），K 大巴 ₩18,000（6701、6702、6703、6705），儿童 ₩12,000。</li>
<li><b>出租车定额</b>：首尔市机场↔首尔区间表，中型 A 区 ₩70,000 至 E 区 ₩95,000，大型・模范 ₩100,000–140,000，含通行费。</li>
<li><b>出租车打表</b>：1.6 公里内 ₩4,800，之后每 131 米 ₩100，时速低于 15.72 公里时每 30 秒 ₩100。表中范围按 TMAP 道路距离（如明洞 63 公里）加上 20–55 分钟慢速行驶计算；通行费另计。</li>
<li><b>地铁</b>：只有 AREX 未直达的区域，才加上成人基本票价 ₩1,550；T-money 换乘优惠可能让这一段更便宜。</li>
<li>没有其他费用：不收订位费，也不用给小费。票价会调整，最终以运营方页面为准。</li>
</ul>
</div>

<div class="panel">
<h2>出租车定额：机场 ↔ 首尔（含通行费）</h2>
{''.join(zones)}
</div>

<div class="panel">
<h2>末班车之后抵达</h2>
<p style="margin:0">AREX 直达末班：T1 22:48、T2 22:40；去首尔站的普通车末班：T1 23:38、T2 23:32。之后可坐深夜大巴 N6002、N6701（₩17,000–18,000），或打表加夜间加成的出租车。</p>
</div>

<div class="panel">
<h2>常见问题</h2>
<ul class="calc">
{faq_html}
</ul>
</div>

<div class="panel">
<h2>资料来源（全部于 2026 年 12 月 9 日核对）</h2>
<ul class="calc">
<li>AREX（机场铁路）票价与时刻：airportrailroad.com</li>
<li>机场大巴票价：airportlimousine.co.kr（首尔直通 ₩17,000 / 儿童 ₩12,000）</li>
<li>线路与停靠站：仁川机场巴士公开数据（2026-12-08）</li>
<li>出租车费率与机场区间表：首尔市交通（news.seoul.go.kr/traffic/archives/1659）、首尔市物价信息</li>
<li>道路距离：TMAP 驾车路线（自仁川 T1，2026-12-09 测定）</li>
</ul>
<p style="margin:10px 0 0"><a href="https://cn.koreatravelbible.com/hub/nearby/cn/">今天酒店附近开着的地方</a> · <a href="https://cn.koreatravelbible.com/night-arrival/">末班车之后到达：深夜大巴・出租车・空档</a> · <a href="https://koreatravelbible.com/tools/subway-cost-calc/">整趟行程的交通费（气候卡 vs T-money）</a> · <a href="https://cn.koreatravelbible.com/">简体中文首页</a></p>
</div>

<footer>Korea Travel Bible・独立媒体，与任何运营商或政府机关无关。票价为各运营方公布的成人价格（2026 年 12 月 9 日核对）。票价会变动，最终以运营方页面为准。</footer>
</div>
<script src="/assets/ktb-install.js?v=20261226a" defer></script></body>
</html>
"""


def check_meta():
    for lang, m in META.items():
        tb = len(m["title"].encode("utf-8"))
        assert tb <= 70, (lang, "title", tb)
        assert len(m["desc"]) <= 160, (lang, "desc", len(m["desc"]))
    cn_title = "仁川机场到明洞怎么走？AREX・大巴・出租车多少钱"
    assert len(cn_title.encode("utf-8")) <= 70, len(cn_title.encode("utf-8"))


def sanitize_inline_js(html):
    """Remove backslashes that survived templating in front of a quote inside
    the inline <script> block (the JSON-LD keeps its own escaping)."""
    i = html.rfind("<script>")
    j = html.find("</script>", i)
    if i < 0 or j < 0:
        return html
    js = html[i:j].replace('class="pr"', 'class=pr')
    js = js.replace('</b></span><span>\'+t("thTime")', '</b></span><span>"+t("thTime")')
    return html[:i] + js + html[j:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    data = json.load(open(DATA, encoding="utf-8"))
    check_meta()
    files = [
        (os.path.join(ROOT, "tools", "airport-transfer", "index.html"),
         fill_airport_blocks(sanitize_inline_js(tool_page(data)), "en")),
        (os.path.join(ROOT, "embed", "airport-transfer", "index.html"), sanitize_inline_js(embed_page(data))),
        (os.path.join(ROOT, "cn", "airport-transfer", "index.html"), cn_page(data)),
    ]
    for path, html in files:
        rel = os.path.relpath(path, ROOT)
        if a.dry_run:
            print("dry-run:", rel, len(html), "bytes")
            continue
        os.makedirs(os.path.dirname(path), exist_ok=True)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if old != html:
            open(path, "w", encoding="utf-8").write(html)
            print("written:", rel, len(html), "bytes")
        else:
            print("unchanged:", rel)
    if not a.dry_run:
        for a2 in data["areas"]:
            lo, hi = meter_range(a2["km"], "day", data["taxi"])
            print(a2["id"], "meter", lo, hi, "fixed", data["taxi"]["zones"][a2["zone"]]["mid"])


if __name__ == "__main__":
    main()
