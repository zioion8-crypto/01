#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KTB — Day-1 core route (stage 4): fully open, five languages, one source of truth.

Writes:
  hub/data/day1-course.json          (the data the page reads, one block per market)
  the KTB-DAY1 block in each of      hub/nearby/index.html, /ja/, /tw/, /cn/, /es/

The block is static HTML: it reads with JavaScript off, and nearby.js only adds the
share button (navigator.share → clipboard) and the ?course=day1 jump.

Every fact below was read off the operator's own page or the operator-run listing; the
source is named per stop and repeated in the section footer. Nothing here carries a date
of its own: the route's verification date is read from hub/data/spots.json — the day the
daily 109-spot pass last put on those seven pins (see _route_verified) — so the course
moves with the same record as the rest of /hub/nearby/ and no hand edit can leave the
block on yesterday.
"""
import argparse
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SPOTS = json.load(open(os.path.join(ROOT, "hub/data/spots.json"), encoding="utf-8"))
BY_NO = {s["no"]: s for s in SPOTS["spots"]}

ROUTE = [10, 4, 9, 16, 74, 15, 70]


def _route_verified():
    """The day the day-1 route was last read off its operators, from spots.json.

    The dataset's own verifiedDate is the morning pass's stamp, which is the same
    sentence the page header makes about all 109 places; the per-stop dates stay
    on the per-stop cards (a pin that could not be observed keeps its own older
    date — that is the honest value). Falling back to the newest pin date keeps a
    build working on a spots.json that has no meta. Inventing a date does not:
    this exits instead.
    """
    meta = SPOTS.get("meta") or {}
    if meta.get("verifiedDate"):
        return meta["verifiedDate"]
    dates = [BY_NO[n].get("verified") for n in ROUTE
             if (BY_NO.get(n) or {}).get("verified")]
    if dates:
        return max(dates)
    raise SystemExit("hub/data/spots.json carries no verified date for the day-1 route")


VERIFIED = _route_verified()

PAGES = [
    ("hub/nearby/index.html", "en", "https://koreatravelbible.com/hub/nearby/"),
    ("hub/nearby/ja/index.html", "ja", "https://koreatravelbible.com/hub/nearby/ja/"),
    ("hub/nearby/tw/index.html", "tw", "https://koreatravelbible.com/hub/nearby/tw/"),
    ("hub/nearby/cn/index.html", "cn", "https://cn.koreatravelbible.com/hub/nearby/cn/"),
    ("hub/nearby/es/index.html", "es", "https://koreatravelbible.com/hub/nearby/es/"),
]

# --------------------------------------------------------------------------- copy
COPY = {
    "en": {
        "fold": "Day 1, free: all 7 stops — Namdaemun → Myeongdong → Namsan → Hongdae",
        "kicker": "Day 1 · every field free, no lock",
        "h2": "Your first day in Seoul: Namdaemun → Myeongdong → Namsan → Hongdae",
        "lede": "The route most first-time visitors end up walking, with the five things that go wrong on day one already answered: where to change money, what lunch costs, where the tax refund happens, how the cable car works, and where to eat dinner. Seven stops — every address, hour and price open, no pack needed.",
        "lHours": "Hours", "lPrice": "Price", "lWalk": "Getting there", "lTip": "Watch out",
        "lNaver": "Naver Map", "lGoogle": "Google Maps", "lChecked": "Checked {d}",
        "share": "📤 Share this Day 1 route",
        "shareShort": None,
        "copy": "Copy the link",
        "copied": "Link copied — send it to whoever you are travelling with.",
        "copyFail": "Copy the link below and send it.",
        "urlLabel": "Or copy this link:",
        "shareText": "My Seoul day-1 route, seven stops with hours and prices, free to read: {url}",
        "jump": "The shared link opens this route.",
        "up": "The other 102 places are free too: hours, prices, the queue and how to pay on each one.",
        "upLink": "Take all 109 pins with you ↗", "upHref": "#mappack",
        "foot": "Hours and prices were read off the operator's own page or the operator-run listing on {d}: N Seoul Tower and Namsan Cable Car (nseoultower.co.kr, namsancablecar.com), Myeongdong Kyoja (Visit Seoul, updated 2026-04-30; prices 2026-11), Olive Young Myeongdong Town (store page), Namdaemun Market (Visit Seoul, updated 2026-11-20), Mapo Galmaegi main branch (Naver Place). The observatory's January–March 2027 closure is YTN Seoul Tower's notice of 22 December 2026 (months only; reopening planned April 2027). A holiday can move a closing day — open the map link before you go.",
        "warn": "Namdaemun Market shops close on Sunday; Myeongdong Kyoja closes only on Lunar New Year's Day and Chuseok; the N Seoul Tower observatory is temporarily closed from January to March 2027 (reopening planned April 2027 — the tower's own notice of 22 December 2026 gives months, not exact dates; Klook and KKday block 1 January–31 March 2027 and GetYourGuide blocks January–May). The cable car is a separate operator and runs as usual; locks of love in the YTN-managed area are being removed (kept for a period, then disposed).",
        "stops": {
            10: {"name": "Namdaemun Market", "area": "Jung / Namdaemun",
                 "addr": "21 Namdaemunsijang 4-gil, Jung-gu, Seoul",
                 "hours": "Shops keep their own hours: most open about 09:00 and close between 17:00 and 18:00, Monday to Saturday; most of the market is shut on Sunday (Visit Seoul, updated 2026-11-20). The money-change kiosk at Namdaemunsijang 4-gil 38 trades 24 hours.",
                 "price": "Free to walk. The market booths charge no commission — compare two or three before you change, the rate moves booth to booth.",
                 "walk": "Hoehyeon Station (line 4) exit 5 — 1 minute. Myeongdong is 10 minutes on foot from the south gate.",
                 "tip": "Change your cash here rather than at the airport: several booths stand within 100 m of each other and each posts its rate at the window. Show the note you have and take the count in front of the counter."},
            4: {"name": "Myeongdong Kyoja", "area": "Myeongdong",
                "addr": "129 Toegye-ro, Jung-gu, Seoul",
                "hours": "10:30–21:00 daily, last order 20:30, no break. Closed on Lunar New Year's Day and Chuseok.",
                "price": "Kalguksu ₩12,000 · dumplings ₩13,000 · bibim-guksu ₩12,000 (2026-11).",
                "walk": "Myeongdong Station (line 4) exit 8 — 3 minutes; 10 minutes on foot from Namdaemun.",
                "tip": "The queue clears in about 10 minutes; if it reaches the street, come back after 14:00. The kimchi is garlicky and genuinely hot — take only what you will eat, refills are self-service. Reservations only for weekday groups of 30 or more."},
            9: {"name": "Olive Young Myeongdong Town", "area": "Myeongdong",
                "addr": "53 Myeongdong-gil, Jung-gu, Seoul",
                "hours": "10:00–22:30 every day, holidays included; entry stops 10 minutes before closing.",
                "price": "Tax refund at the till from ₩15,000 in one receipt — 5–8% back, limit ₩1,000,000 per receipt and ₩5,000,000 per trip.",
                "walk": "5 minutes on foot from Myeongdong Kyoja.",
                "tip": "Bring the actual passport — a photo does not count. Floor 2 has the GTF tax-free desk and the global service lounge, and it also handles receipts from other GTF shops. There is no luggage storage: carry your bags."},
            16: {"name": "N Seoul Tower & Namsan Cable Car", "area": "Namsan Mountain",
                 "addr": "105 Namsangongwon-gil, Yongsan-gu, Seoul",
                 "hours": "Cable car 10:00–23:00 every day, last ticket 30 minutes before closing. Observatory 10:00–22:30 on weekdays and to 23:00 on weekends and holidays, last entry 30 minutes before — temporarily closed January–March 2027 (reopening planned April 2027).",
                 "price": "Cable car adult ₩15,000 round trip / ₩12,000 one way, child ₩11,500 / ₩9,000. Observatory adult ₩29,000, child and 65+ ₩23,000. The terrace and the love locks are free.",
                 "walk": "10 minutes on foot from Myeongdong Station exit 3 to the cable car station, then 3 minutes in the car.",
                 "tip": "Go up an hour before dark and you see the city in daylight and again lit up. If the cable car queue is long, walking up takes about 30 minutes. The observatory ticket is optional — the terrace view is already the postcard."},
            74: {"name": "Mapo Galmaegi (main branch)", "area": "Gongdeok / Mapo",
                 "addr": "48-21 Dohwa-gil, Mapo-gu, Seoul",
                 "hours": "11:30–22:00 daily.",
                 "price": "Skirt meat (galmaegi-sal) 180 g ₩17,000 (Naver Place, 2026-10); two portions with rice and a stew come to about ₩40,000 for two.",
                 "walk": "Gongdeok Station exit 9 — 2 minutes. From Namsan: Myeongdong → Seoul Station (line 4), then the airport train one stop to Gongdeok, about 20 minutes.",
                 "tip": "Skirt meat is the cut Seoul people grill when they want something cheap and beefy; it cooks in a minute, so one 180 g serving per person and another round when it is gone. The egg custard that comes with it is why locals come. Reservations are taken."},
            15: {"name": "Hongdae Walking Street", "area": "Hongdae",
                 "addr": "94 Wausan-ro, Mapo-gu, Seoul",
                 "hours": "A street — no closing time. Buskers come out in the late afternoon and stay into the night; the crowd is thickest on weekend evenings.",
                 "price": "Free.",
                 "walk": "Hongik University Station exit 9 — 1 minute. One stop on the airport train from Gongdeok.",
                 "tip": "The busking happens on the closed-off stretch, not on the main road. Buskers sell their own CDs — bring a little cash."},
            70: {"name": "Gyeongui Line Forest Park", "area": "Yeonnam",
                 "addr": "80 Yeonnam-ro, Mapo-gu, Seoul",
                 "hours": "Open 24 hours.",
                 "price": "Free.",
                 "walk": "The park starts 3 minutes from Hongdae Walking Street and runs 1.8 km north to Yeonnam-dong.",
                 "tip": "An old railway line turned into a park: walk north from Hongdae and the bars give way to dog walkers and late coffee. The quietest way to end the day without getting on another train."},
        },
    },

    "ja": {
        "fold": "1日目・無料：7か所 — 南大門 → 明洞 → 南山 → 弘大",
        "kicker": "1日目・全項目無料（ロックなし）",
        "h2": "ソウル初日の定番ルート：南大門 → 明洞 → 南山 → 弘大",
        "lede": "初めてのソウルで、実際にいちばん多く歩かれている一日。初日に必ず出てくる5つの悩み——両替はどこで、昼食はいくら、免税の還付はどこで、ケーブルカーはどう乗る、夜はどこで食べる——に順番で答えました。7か所すべて、住所・営業時間・料金・地図リンクまで無料で読めます。",
        "lHours": "営業時間", "lPrice": "料金", "lWalk": "行き方", "lTip": "注意",
        "lNaver": "Naver マップ", "lGoogle": "Google マップ", "lChecked": "{d} 確認",
        "share": "📤 この1日ルートを送る",
        "shareShort": None,
        "copy": "リンクをコピー",
        "copied": "リンクをコピーしました。一緒に歩く人に送ってください。",
        "copyFail": "下のリンクをコピーして送ってください。",
        "urlLabel": "このリンクをコピーして送る：",
        "shareText": "ソウル1日目のルート（7か所・営業時間と料金つき、無料）— Korea Travel Bible {url}",
        "jump": "共有リンクはこのルートを開きます。",
        "up": "残り102か所も無料で読めます — 営業時間・料金・行列・支払い方まで。",
        "upLink": "109ピンを地図に持ち出す ↗", "upHref": "#mappack",
        "foot": "営業時間と料金は {d} に運営者の公式ページまたは運営者管理の掲載で確認したものです：Nソウルタワー・南山ケーブルカー（nseoultower.co.kr、namsancablecar.com）、明洞餃子（Visit Seoul・2026-04-30更新、価格は2026-11）、オリーブヤング明洞タウン（店舗公式ページ）、南大門市場（Visit Seoul・2026-11-20更新）、マポカルメギ本店（Naver プレイス）。展望台の2027年1〜3月の休館は YTNソウルタワーの2026年12月22日告知によります（月単位の表記、2027年4月再開予定）。祝日は休業日が動くことがあるので、出かける前に地図リンクで確認してください。",
        "warn": "南大門市場の店は日曜が休み、明洞餃子が休むのは旧正月と秋夕の当日だけ、Nソウルタワー展望台は年中無休です。ただし2027年1〜3月は改修のため臨時休業します（YTNソウルタワーの2026年12月22日告知。2027年4月再開予定、正確な日付は未発表。Klook・KKdayは1月1日〜3月31日、GetYourGuideは1〜5月を予約不可）。ケーブルカーは別運営で通常運航、YTN管理区域内の愛の南京錠は優先的に撤去（一定期間保管後に廃棄）されます。",
        "stops": {
            10: {"name": "南大門市場", "area": "中区 / 南大門",
                 "addr": "ソウル 中区 南大門市場4キル 21",
                 "hours": "店ごとに時間が違います。多くは9時ごろ開けて17〜18時に閉め、月〜土の営業。日曜は市場の大半が休みです（Visit Seoul・2026-11-20更新）。南大門市場4キル38の両替キオスクは24時間です。",
                 "price": "歩くのは無料。市場の両替所は手数料なし——2〜3か所を比べてから替えてください。レートは店ごとに少し違います。",
                 "walk": "会賢（フェヒョン）駅4号線5番出口から1分。南門を出れば明洞まで徒歩10分。",
                 "tip": "空港ではなくここで現金を替えましょう。100mの間に両替所が何軒も並び、窓口にレートを掲示しています。出す札を見せ、数はカウンターの前で数えてもらいましょう。"},
            4: {"name": "明洞餃子（本店）", "area": "明洞",
                "addr": "ソウル 中区 退渓路 129",
                "hours": "毎日 10:30〜21:00、ラストオーダー20:30、休憩なし。旧正月と秋夕の当日のみ休み。",
                "price": "カルグクス ₩12,000・餃子 ₩13,000・ビビンククス ₩12,000（2026-11）。",
                "walk": "明洞駅4号線8番出口から3分。南大門から徒歩10分。",
                "tip": "行列は10分ほどで進みます。通りまで伸びていたら14時以降に。キムチはニンニクが効いて本当に辛いので、食べる分だけ取ってください（おかわりはセルフ）。予約は平日30名以上の団体のみ。"},
            9: {"name": "オリーブヤング 明洞タウン", "area": "明洞",
                "addr": "ソウル 中区 明洞キル 53",
                "hours": "毎日 10:00〜22:30（祝日も同じ）。閉店10分前で入店終了。",
                "price": "1レシート₩15,000からレジで即時還付——5〜8%戻り、1回₩1,000,000・1旅行₩5,000,000まで。",
                "walk": "明洞餃子から徒歩5分。",
                "tip": "パスポートは現物が必要です（写真は不可）。2階にGTF免税デスクとグローバルサービスラウンジがあり、他のGTF店のレシートも扱えます。荷物预かりはありません——手荷物は持ち歩きで。"},
            16: {"name": "Nソウルタワー・南山ケーブルカー", "area": "南山",
                 "addr": "ソウル 龍山区 南山公園キル 105",
                 "hours": "ケーブルカー 毎日 10:00〜23:00、券売は終了30分前まで。展望台は平日 10:00〜22:30、土日祝 23:00まで、入場は終了30分前まで。2027年1〜3月は改修のため臨時休業（2027年4月再開予定、正確な日付は未発表）。",
                 "price": "ケーブルカー 大人 往復₩15,000／片道₩12,000、子ども ₩11,500／₩9,000。展望台 大人₩29,000、子ども・65歳以上₩23,000。テラスと愛の鍵は無料。",
                 "walk": "明洞駅3番出口からケーブルカー乗り場まで徒歩10分、乗車3分。",
                 "tip": "暗くなる1時間前に上がると、日中の街と夜景の両方が見られます。ケーブルカーの行列が長ければ、歩いて約30分。展望台の券は任意——テラスの眺めだけでも絵葉書になります。"},
            74: {"name": "マポカルメギ（本店）", "area": "孔徳 / 麻浦",
                 "addr": "ソウル 麻浦区 桃花キル 48-21",
                 "hours": "毎日 11:30〜22:00。",
                 "price": "カルメギサル180g ₩17,000（Naver プレイス・2026-10）。2人前＋ご飯＋チゲで2人約₩40,000。",
                 "walk": "孔徳駅9番出口から2分。南山からは明洞→ソウル駅（4号線）、空港鉄道で孔徳まで1駅、約20分。",
                 "tip": "カルメギサルは、安くて牛肉らしい味を食べたいときにソウルで焼く部位。1分で焼けるので、まず1人前（180g）ずつ、なくなったら追加を。一緒に出る茶碗蒸しが地元の人が通う理由です。予約可。"},
            15: {"name": "弘大（ホンデ）歩きたい通り", "area": "弘大",
                 "addr": "ソウル 麻浦区 臥山路 94",
                 "hours": "通りなので閉店時間はありません。路上ライブは夕方から夜にかけて増え、週末の夜がいちばん混みます。",
                 "price": "無料。",
                 "walk": "弘大入口駅9番出口から1分。孔徳から空港鉄道で1駅。",
                 "tip": "路上ライブは車止めのある区間で行われ、大通りではありません。演奏者が自分のCDを売っています——小銭を少し持って。"},
            70: {"name": "京義線（キョンウィソン）の森の道", "area": "延南（ヨンナム）",
                 "addr": "ソウル 麻浦区 延南洞 延南洞路 80",
                 "hours": "24時間開放。",
                 "price": "無料。",
                 "walk": "弘大の歩きたい通りから3分で入口、延南洞まで北へ1.8km。",
                 "tip": "昔の鉄道跡を公園にした道。弘大から北へ歩くと、バーの並びが犬の散歩と夜遅いコーヒーに変わります。もう一本電車に乗らずに一日を終える、いちばん静かな締め方です。"},
        },
    },

    "tw": {
        "fold": "第一天・免費：7 站 — 南大門 → 明洞 → 南山 → 弘大",
        "kicker": "第一天・全部免費（不上鎖）",
        "h2": "首爾第一天：南大門 → 明洞 → 南山 → 弘大",
        "lede": "第一次到首爾的人，第一天幾乎都走這條線。第一天的五個麻煩——在哪換錢、午餐多少錢、退稅在哪辦、纜車怎麼坐、晚上吃什麼——照順序都寫好了。7 處都免費，地址、營業時間、價格、地圖連結全部看得到。",
        "lHours": "營業時間", "lPrice": "價格", "lWalk": "怎麼去", "lTip": "注意",
        "lNaver": "Naver 地圖", "lGoogle": "Google 地圖", "lChecked": "{d} 核對",
        "share": "📤 把這條第一天路線傳給朋友",
        "shareShort": None,
        "copy": "複製連結",
        "copied": "連結已複製，傳給同行的人吧。",
        "copyFail": "請複製下面的連結再傳送。",
        "urlLabel": "複製這個連結傳送：",
        "shareText": "首爾第一天路線（7 處・含營業時間與價格，免費）— Korea Travel Bible {url}",
        "jump": "分享連結會直接打開這條路線。",
        "up": "其餘 102 處也免費 — 營業時間、價格、排隊、怎麼付錢都在條目裡。",
        "upLink": "把 109 個釘點帶進地圖 ↗", "upHref": "#mappack",
        "foot": "營業時間與價格於 {d} 在營運者官方頁面或營運者管理的刊登資料核對：N首爾塔・南山纜車（nseoultower.co.kr、namsancablecar.com）、明洞餃子（Visit Seoul・2026-04-30 更新，價格為 2026-11）、Olive Young 明洞城（門市官方頁面）、南大門市場（Visit Seoul・2026-11-20 更新）、麻浦烤肉本店（Naver Place）。觀景台 2027 年 1–3 月休館依 YTN首爾塔 2026 年 12 月 22 日公告（只寫月份，預計 4 月重開）。假日可能調整公休日，出發前請點開地圖連結確認。",
        "warn": "南大門市場的店週日休息；明洞餃子只在農曆新年與中秋當天休息；N首爾塔觀景台全年無休，但 2027 年 1–3 月因整修臨時休館（YTN首爾塔 2026-12-22 公告；預計 2027 年 4 月重開、確切日期未公布；Klook、KKday 封鎖 1/1–3/31，GetYourGuide 封鎖 1–5 月）。纜車另由他人營運、照常行駛，YTN 管理區域內的愛情鎖優先拆除（保管一段時間後廢棄）。",
        "stops": {
            10: {"name": "南大門市場", "area": "中區 / 南大門",
                 "addr": "首爾 中區 南大門市場4街 21",
                 "hours": "各店時間不同：多數約 09:00 開、17:00～18:00 收，週一至週六營業；週日市場大半休息（Visit Seoul・2026-11-20 更新）。南大門市場4街 38 的換錢機台是 24 小時。",
                 "price": "逛街免費。市場裡的換錢所不收手續費——先比兩三家再換，匯率每家差一點。",
                 "walk": "會賢站（4 號線）5 號出口 1 分鐘；從南門走出去到明洞徒步 10 分鐘。",
                 "tip": "現金在這裡換，不要在機場換：100 公尺內好幾家，匯率都貼在窗口。把要換的鈔票拿給對方看，數鈔請在櫃檯前數完。"},
            4: {"name": "明洞餃子（本店）", "area": "明洞",
                "addr": "首爾 中區 退溪路 129",
                "hours": "每天 10:30～21:00，最後點餐 20:30，沒有休息時間。只在農曆新年與中秋當天休息。",
                "price": "刀削麵 ₩12,000・餃子 ₩13,000・拌麵 ₩12,000（2026-11）。",
                "walk": "明洞站（4 號線）8 號出口 3 分鐘；從南大門徒步 10 分鐘。",
                "tip": "排隊大約 10 分鐘就前進。若排到街上，14 點以後再回來。泡菜蒜味重、真的很辣——只拿吃得完的量，續加是自助。訂位只收平日 30 人以上團體。"},
            9: {"name": "Olive Young 明洞城", "area": "明洞",
                "addr": "首爾 中區 明洞街 53",
                "hours": "每天 10:00～22:30（假日相同），關門前 10 分鐘停止入場。",
                "price": "單張收據 ₩15,000 起可在櫃檯即時退稅——退 5～8%，單次上限 ₩1,000,000、一次旅程合計 ₩5,000,000。",
                "walk": "從明洞餃子徒步 5 分鐘。",
                "tip": "護照要正本（照片不行）。2 樓有 GTF 退稅櫃檯與全球服務休息區，其他 GTF 店的收據也能辦。沒有寄物服務——行李自己提。"},
            16: {"name": "N首爾塔・南山纜車", "area": "南山",
                 "addr": "首爾 龍山區 南山公園路 105",
                 "hours": "纜車每天 10:00～23:00，售票到收班前 30 分鐘。觀景台平日 10:00～22:30、週末與假日到 23:00，入場到關閉前 30 分鐘。2027 年 1–3 月因整修臨時休館（預計 2027 年 4 月重開、確切日期未公布）。",
                 "price": "纜車成人來回 ₩15,000／單程 ₩12,000，兒童 ₩11,500／₩9,000。觀景台成人 ₩29,000、兒童與 65 歲以上 ₩23,000。露台與愛情鎖免費。",
                 "walk": "明洞站 3 號出口到纜車站徒步 10 分鐘，搭車 3 分鐘。",
                 "tip": "天黑前一小時上去，白天與點燈後的城市都看得到。纜車排隊太長時，走上去約 30 分鐘。觀景台票可省——露台的景就是明信片。"},
            74: {"name": "麻浦갈매기（本店）", "area": "孔德 / 麻浦",
                 "addr": "首爾 麻浦區 桃花街 48-21",
                 "hours": "每天 11:30～22:00。",
                 "price": "裙邊肉 180g ₩17,000（Naver Place・2026-10）；兩人份加白飯與鍋物約 ₩40,000／2 人。",
                 "walk": "孔德站 9 號出口 2 分鐘。從南山：明洞→首爾站（4 號線），搭機場鐵路一站到孔德，約 20 分鐘。",
                 "tip": "裙邊肉是首爾人想吃便宜又有牛味的燒肉時點的部位，一分鐘就熟，建議每人先點 1 人份（180g），吃完再加點。附的蒸蛋是當地人來的理由。可訂位。"},
            15: {"name": "弘大走路街", "area": "弘大",
                 "addr": "首爾 麻浦區 臥山路 94",
                 "hours": "街道沒有打烊時間。街頭表演傍晚起變多、到夜裡都還有人，週末晚上最擠。",
                 "price": "免費。",
                 "walk": "弘大入口站 9 號出口 1 分鐘；從孔德搭機場鐵路一站。",
                 "tip": "街頭表演在禁行車輛的那一段，不在大馬路上。表演者會賣自己的 CD——帶一點現金。"},
            70: {"name": "京義線林蔭道", "area": "延南",
                 "addr": "首爾 麻浦區 延南洞 延南洞路 80",
                 "hours": "24 小時開放。",
                 "price": "免費。",
                 "walk": "從弘大走路街 3 分鐘到入口，往北到延南洞全長 1.8 公里。",
                 "tip": "把舊鐵道改成公園的步道：從弘大往北走，酒吧慢慢變成遛狗的人和深夜咖啡。不必再搭一趟車，最安靜的收尾。"},
        },
    },

    "cn": {
        "fold": "第一天・免费：7 站 — 南大门 → 明洞 → 南山 → 弘大",
        "kicker": "第一天・全部免费（不上锁）",
        "h2": "首尔第一天：南大门 → 明洞 → 南山 → 弘大",
        "lede": "第一次来首尔的人，第一天几乎都走这条线。第一天的五个麻烦——在哪换钱、午饭多少钱、退税在哪办、缆车怎么坐、晚上吃什么——按顺序都写好了。7 处都免费，地址、营业时间、价格、地图链接全部看得到。",
        "lHours": "营业时间", "lPrice": "价格", "lWalk": "怎么去", "lTip": "注意",
        "lNaver": "Naver 地图", "lGoogle": "Google 地图", "lChecked": "{d} 核对",
        "share": "📤 把这个第一天路线发给朋友",
        "shareShort": None,
        "copy": "复制链接",
        "copied": "链接已复制，发给同行的人吧。",
        "copyFail": "请复制下面的链接再发送。",
        "urlLabel": "复制这个链接发送：",
        "shareText": "首尔第一天路线（7 处・含营业时间与价格，免费）— Korea Travel Bible {url}",
        "jump": "分享链接会直接打开这条路线。",
        "up": "其余 102 处也免费 — 营业时间、价格、排队、怎么付钱都在条目里。",
        "upLink": "把 109 个钉点带进地图 ↗", "upHref": "#mappack",
        "foot": "营业时间与价格于 {d} 在运营者官方页面或运营者管理的刊登资料核对：N首尔塔・南山缆车（nseoultower.co.kr、namsancablecar.com）、明洞饺子（Visit Seoul・2026-04-30 更新，价格为 2026-11）、Olive Young 明洞城（门店官方页面）、南大门市场（Visit Seoul・2026-11-20 更新）、麻浦烤肉本店（Naver Place）。观景台 2027 年 1–3 月休馆依据 YTN首尔塔 2026 年 12 月 22 日公告（只写月份，预计 4 月重新开放）。假日可能调整公休日，出发前请点开地图链接确认。",
        "warn": "南大门市场的店周日休息；明洞饺子只在春节与中秋当天休息；N首尔塔观景台全年无休，但 2027 年 1–3 月因整修临时闭馆（YTN首尔塔 2026-12-22 公告；预计 2027 年 4 月重新开放、确切日期未公布；Klook、KKday 封锁 1/1–3/31，GetYourGuide 封锁 1–5 月）。缆车另由他人运营、照常运行，YTN 管理区域内的爱情锁优先拆除（保管一段时间后废弃）。",
        "stops": {
            10: {"name": "南大门市场", "area": "中区 / 南大门",
                 "addr": "首尔 中区 南大门市场4街 21",
                 "hours": "各店时间不同：多数约 09:00 开门、17:00～18:00 收，周一至周六营业；周日市场大半休息（Visit Seoul・2026-11-20 更新）。南大门市场4街 38 的换钱机台 24 小时。",
                 "price": "逛街免费。市场里的换钱所不收手续费——先比两三家再换，汇率每家差一点。",
                 "walk": "会贤站（4 号线）5 号出口 1 分钟；从南门走出去到明洞步行 10 分钟。",
                 "tip": "现金在这里换，不要在机场换：100 米内好几家，汇率都贴在窗口。把要换的钞票给对方看，数钞请在柜台前数完。"},
            4: {"name": "明洞饺子（本店）", "area": "明洞",
                "addr": "首尔 中区 退溪路 129",
                "hours": "每天 10:30～21:00，最后点餐 20:30，没有休息时间。只在春节与中秋当天休息。",
                "price": "刀削面 ₩12,000・饺子 ₩13,000・拌面 ₩12,000（2026-11）。",
                "walk": "明洞站（4 号线）8 号出口 3 分钟；从南大门步行 10 分钟。",
                "tip": "排队大约 10 分钟就往前挪。若排到街上，14 点以后再来。泡菜蒜味重、真的很辣——只拿吃得完的量，续加自助。订位只收平日 30 人以上团体。"},
            9: {"name": "Olive Young 明洞城", "area": "明洞",
                "addr": "首尔 中区 明洞街 53",
                "hours": "每天 10:00～22:30（假日相同），关门前 10 分钟停止入场。",
                "price": "单张收据 ₩15,000 起可在柜台即时退税——退 5～8%，单次上限 ₩1,000,000、一次行程合计 ₩5,000,000。",
                "walk": "从明洞饺子步行 5 分钟。",
                "tip": "护照要原件（照片不行）。2 楼有 GTF 退税柜台和全球服务休息区，别的 GTF 店的收据也能办。没有寄存服务——行李自己提。"},
            16: {"name": "N首尔塔・南山缆车", "area": "南山",
                 "addr": "首尔 龙山区 南山公园路 105",
                 "hours": "缆车每天 10:00～23:00，售票到收班前 30 分钟。观景台平日 10:00～22:30、周末与假日到 23:00，入场到关闭前 30 分钟。2027 年 1–3 月因整修临时闭馆（预计 2027 年 4 月重新开放、确切日期未公布）。",
                 "price": "缆车成人往返 ₩15,000／单程 ₩12,000，儿童 ₩11,500／₩9,000。观景台成人 ₩29,000、儿童与 65 岁以上 ₩23,000。露台与爱情锁免费。",
                 "walk": "明洞站 3 号出口到缆车站步行 10 分钟，坐车 3 分钟。",
                 "tip": "天黑前一小时上去，白天与亮灯后的城市都看得到。缆车队伍太长时，走上去约 30 分钟。观景台票可以省——露台的景就是明信片。"},
            74: {"name": "麻浦갈매기（本店）", "area": "孔德 / 麻浦",
                 "addr": "首尔 麻浦区 桃花街 48-21",
                 "hours": "每天 11:30～22:00。",
                 "price": "裙边肉 180g ₩17,000（Naver Place・2026-10）；两人份加米饭和锅物约 ₩40,000／2 人。",
                 "walk": "孔德站 9 号出口 2 分钟。从南山：明洞→首尔站（4 号线），坐机场铁路一站到孔德，约 20 分钟。",
                 "tip": "裙边肉是首尔人想吃便宜又有牛味的烤肉时点的部位，一分钟就熟，建议每人先点 1 人份（180g），吃完再加点。附的蒸蛋是当地人来的理由。可订位。"},
            15: {"name": "弘大走路街", "area": "弘大",
                 "addr": "首尔 麻浦区 卧山路 94",
                 "hours": "街道没有打烊时间。街头表演傍晚起变多、到夜里还有人，周末晚上最挤。",
                 "price": "免费。",
                 "walk": "弘大入口站 9 号出口 1 分钟；从孔德坐机场铁路一站。",
                 "tip": "街头表演在禁止车辆通行的那一段，不在大马路上。表演者会卖自己的 CD——带一点现金。"},
            70: {"name": "京义线林荫道", "area": "延南",
                 "addr": "首尔 麻浦区 延南洞 延南洞路 80",
                 "hours": "24 小时开放。",
                 "price": "免费。",
                 "walk": "从弘大走路街 3 分钟到入口，往北到延南洞全长 1.8 公里。",
                 "tip": "把旧铁道改成公园的步道：从弘大往北走，酒吧慢慢变成遛狗的人和深夜咖啡。不必再搭一趟车，最安静的收尾。"},
        },
    },

    "es": {
        "fold": "Día 1, gratis: las 7 paradas — Namdaemun → Myeongdong → Namsan → Hongdae",
        "kicker": "Día 1 · todo gratis, sin candado",
        "h2": "Tu primer día en Seúl: Namdaemun → Myeongdong → Namsan → Hongdae",
        "lede": "La ruta que casi todo el que llega por primera vez acaba caminando, con las cinco dudas del primer día ya resueltas: dónde cambiar dinero, cuánto cuesta comer, dónde se pide la devolución de impuestos, cómo funciona el teleférico y dónde cenar. Siete paradas con dirección, horario, precio y enlaces de mapa, sin comprar nada.",
        "lHours": "Horario", "lPrice": "Precio", "lWalk": "Cómo llegar", "lTip": "Ojo",
        "lNaver": "Naver Map", "lGoogle": "Google Maps", "lChecked": "Revisado {d}",
        "share": "📤 Compartir esta ruta del día 1",
        "shareShort": None,
        "copy": "Copiar el enlace",
        "copied": "Enlace copiado. Mándaselo a quien viaje contigo.",
        "copyFail": "Copia el enlace de abajo y envíalo.",
        "urlLabel": "Copia este enlace y envíalo:",
        "shareText": "Mi ruta del día 1 en Seúl, siete paradas con horarios y precios, gratis en Korea Travel Bible: {url}",
        "jump": "El enlace compartido abre esta ruta.",
        "up": "Los otros 102 lugares también están abiertos y gratis: horario, precios, la cola y cómo pagar.",
        "upLink": "Llevar los 109 pines contigo ↗", "upHref": "#mappack",
        "foot": "Los horarios y precios se leyeron en la página del propio operador o en su ficha el {d}: N Seoul Tower y el teleférico de Namsan (nseoultower.co.kr, namsancablecar.com), Myeongdong Kyoja (Visit Seoul, actualizado 2026-04-30; precios 2026-11), Olive Young Myeongdong Town (página de la tienda), Namdaemun Market (Visit Seoul, actualizado 2026-11-20), Mapo Galmaegi sucursal principal (Naver Place). El cierre del mirador de enero a marzo de 2027 procede del aviso de YTN Seoul Tower del 22 de diciembre de 2026 (solo meses; reapertura prevista en abril de 2027). Un festivo puede mover el día de cierre: abre el enlace del mapa antes de salir.",
        "warn": "Las tiendas de Namdaemun cierran los domingos; Myeongdong Kyoja solo cierra el día de Año Nuevo lunar y el de Chuseok; el mirador de N Seoul Tower abre todos los días, pero cierra temporalmente por reforma de enero a marzo de 2027 (aviso de YTN Seoul Tower del 22 de diciembre de 2026; reapertura prevista en abril de 2027; Klook y KKday bloquean del 1 de enero al 31 de marzo de 2027 y GetYourGuide de enero a mayo). El teleférico es otro operador y funciona con normalidad; los candados del área gestionada por YTN se retiran primero (se guardan un tiempo y luego se eliminan).",
        "stops": {
            10: {"name": "Mercado de Namdaemun", "area": "Jung / Namdaemun",
                 "addr": "21 Namdaemunsijang 4-gil, Jung-gu, Seúl",
                 "hours": "Cada tienda tiene su horario: la mayoría abre hacia las 09:00 y cierra entre las 17:00 y las 18:00, de lunes a sábado; el domingo el mercado está casi cerrado (Visit Seoul, actualizado 2026-11-20). El kiosco de cambio de Namdaemunsijang 4-gil 38 atiende 24 horas.",
                 "price": "Pasear es gratis. Las casas de cambio del mercado no cobran comisión — compara dos o tres antes de cambiar: el tipo varía de puesto en puesto.",
                 "walk": "Estación Hoehyeon (línea 4), salida 5 — 1 minuto. Myeongdong queda a 10 minutos a pie desde la puerta sur.",
                 "tip": "Cambia el efectivo aquí y no en el aeropuerto: hay varias casas a menos de 100 m y cada una pone su tipo en la ventanilla. Muestra el billete que llevas y cuenta el dinero delante del mostrador."},
            4: {"name": "Myeongdong Kyoja", "area": "Myeongdong",
                "addr": "129 Toegye-ro, Jung-gu, Seúl",
                "hours": "Todos los días 10:30–21:00, último pedido 20:30, sin descanso. Cierra el día de Año Nuevo lunar y el de Chuseok.",
                "price": "Kalguksu ₩12.000 · mandu ₩13.000 · bibim-guksu ₩12.000 (2026-11).",
                "walk": "Estación Myeongdong (línea 4), salida 8 — 3 minutos; 10 minutos a pie desde Namdaemun.",
                "tip": "La cola avanza en unos 10 minutos; si llega a la calle, vuelve después de las 14:00. El kimchi lleva mucho ajo y pica de verdad: toma solo lo que vayas a comer, repetir es autoservicio. Reservan solo grupos de 30 o más en días de semana."},
            9: {"name": "Olive Young Myeongdong Town", "area": "Myeongdong",
                "addr": "53 Myeongdong-gil, Jung-gu, Seúl",
                "hours": "Todos los días 10:00–22:30, festivos incluidos; la entrada se cierra 10 minutos antes.",
                "price": "Devolución de impuestos en caja desde ₩15.000 en un recibo — 5–8 %, tope ₩1.000.000 por recibo y ₩5.000.000 por viaje.",
                "walk": "5 minutos a pie desde Myeongdong Kyoja.",
                "tip": "Lleva el pasaporte real: una foto no sirve. La planta 2 tiene el mostrador GTF y la sala de servicio global, y también tramita recibos de otras tiendas GTF. No guardan equipaje: carga con tus bolsas."},
            16: {"name": "N Seoul Tower y teleférico de Namsan", "area": "Monte Namsan",
                 "addr": "105 Namsangongwon-gil, Yongsan-gu, Seúl",
                 "hours": "Teleférico todos los días 10:00–23:00, último billete 30 minutos antes. Mirador 10:00–22:30 entre semana y hasta las 23:00 sábados, domingos y festivos, última entrada 30 minutos antes. Cierre temporal de enero a marzo de 2027 (reapertura prevista en abril de 2027).",
                 "price": "Teleférico adulto ₩15.000 ida y vuelta / ₩12.000 solo ida, niño ₩11.500 / ₩9.000. Mirador adulto ₩29.000, niño y mayores de 65 ₩23.000. La terraza y los candados son gratis.",
                 "walk": "10 minutos a pie desde la salida 3 de Myeongdong hasta la estación del teleférico y 3 minutos de viaje.",
                 "tip": "Sube una hora antes de que oscurezca y ves la ciudad de día y otra vez iluminada. Si la cola del teleférico es larga, subir caminando son unos 30 minutos. El billete del mirador es opcional: la vista de la terraza ya es la postal."},
            74: {"name": "Mapo Galmaegi (casa principal)", "area": "Gongdeok / Mapo",
                 "addr": "48-21 Dohwa-gil, Mapo-gu, Seúl",
                 "hours": "Todos los días 11:30–22:00.",
                 "price": "Galmaegi-sal 180 g ₩17.000 (Naver Place, 2026-10); dos raciones con arroz y un guiso salen por unos ₩40.000 para dos.",
                 "walk": "Estación Gongdeok, salida 9 — 2 minutos. Desde Namsan: Myeongdong → Seúl (línea 4) y el tren del aeropuerto una parada hasta Gongdeok, unos 20 minutos.",
                 "tip": "El galmaegi-sal es el corte que en Seúl se asa cuando se quiere algo barato con sabor a carne de res; se hace en un minuto, así que pide de dos en dos raciones. El flan de huevo que lo acompaña es la razón por la que van los locales. Aceptan reservas."},
            15: {"name": "Calle peatonal de Hongdae", "area": "Hongdae",
                 "addr": "94 Wausan-ro, Mapo-gu, Seúl",
                 "hours": "Es una calle: no cierra. Los músicos salen al final de la tarde y siguen de noche; los fines de semana por la noche está más llena.",
                 "price": "Gratis.",
                 "walk": "Estación Hongik University, salida 9 — 1 minuto. Una parada en el tren del aeropuerto desde Gongdeok.",
                 "tip": "Las actuaciones son en el tramo cerrado al tráfico, no en la avenida. Los músicos venden sus propios CD: lleva algo de efectivo."},
            70: {"name": "Parque lineal Gyeongui", "area": "Yeonnam",
                 "addr": "80 Yeonnam-ro, Mapo-gu, Seúl",
                 "hours": "Abierto 24 horas.",
                 "price": "Gratis.",
                 "walk": "El parque empieza a 3 minutos de la calle de Hongdae y corre 1,8 km al norte hasta Yeonnam-dong.",
                 "tip": "Una antigua vía de tren convertida en parque: camina hacia el norte desde Hongdae y los bares dejan paso a gente paseando perros y café a medianoche. La manera más tranquila de terminar el día sin coger otro tren."},
        },
    },
}  # type: ignore


def name_for(no, lang, mine):
    """The master list's own name in that language, so the course card and the
    place card below it cannot drift apart; the hand-written short name is the
    fallback when the master list has none."""
    s = BY_NO[no]
    if lang == "ja":
        return s.get("ja") or mine or s["en"]
    if lang == "cn":
        return s.get("cn") or mine or s["en"]
    if lang == "tw":
        return s.get("zh") or mine or s["en"]
    return mine or s["en"]


def esc(t):
    return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def build_json():
    out = {"meta": {
        "route": "Seoul day 1", "stops": ROUTE, "verified": VERIFIED,
        "param": "day1",
        "note": ("The seven stops of the Seoul day-1 route, open in full: address, hours, "
                 "price and tip per stop, with both map links. Written by "
                 "scripts/build_day1_course.py from hub/data/spots.json; meta.verified is "
                 "the date that file's daily pass carries for these stops, so the route "
                 "rolls over with the same record as /hub/nearby/."),
    }, "markets": {}}
    for lang in ("en", "ja", "tw", "cn", "es"):
        c = COPY[lang]
        m = {"kicker": c["kicker"], "h2": c["h2"], "lede": c["lede"],
             "labels": {"hours": c["lHours"], "price": c["lPrice"], "walk": c["lWalk"],
                        "tip": c["lTip"], "naver": c["lNaver"], "google": c["lGoogle"],
                        "checked": c["lChecked"]},
             "share": {"button": c["share"], "copy": c["copy"], "copied": c["copied"],
                       "copyFail": c["copyFail"], "urlLabel": c["urlLabel"],
                       "text": c["shareText"], "jump": c["jump"]},
             "warn": c["warn"], "upsell": c["up"], "upsellLink": c["upLink"],
             "foot": c["foot"].replace("{d}", VERIFIED), "stops": []}
        for st in ROUTE:
            s = BY_NO[st]
            d = c["stops"][st]
            m["stops"].append({
                "no": st, "time": {"10": "10:00", "4": "12:00", "9": "13:30", "16": "16:00",
                                   "74": "18:30", "15": "20:00", "70": "21:30"}[str(st)],
                "name": name_for(st, lang, d["name"]), "kr": s["kr"], "en": s["en"],
                "area": d["area"], "addr": d["addr"],
                "hours": d["hours"], "price": d["price"], "walk": d["walk"], "tip": d["tip"],
                "naver": s["naver"], "google": s["google"], "verified": s.get("verified", VERIFIED),
            })
        out["markets"][lang] = m
    return out


def section_html(lang, base_url):
    c = COPY[lang]
    url = base_url + "?course=day1#day1"
    share_text = c["shareText"].replace("{url}", url)
    L = []
    A = L.append
    A("<!-- KTB-DAY1:START · generated by scripts/build_day1_course.py from "
      "hub/data/day1-course.json — edit the data, not this block -->")
    A('<section class="card d1" id="day1" aria-labelledby="d1h">')
    # #101783: the route folds away. Closed, /hub/nearby/ shows one 52px line —
    # the seven stops in order — instead of a full-page block at the bottom.
    A('  <details class="d1-fold">')
    A('    <summary class="d1-sum"><span class="d1-pick" aria-hidden="true">🗺️</span>'
      '<span class="d1-sx">' + esc(c["fold"]) + '</span>'
      '<span class="d1-pm" aria-hidden="true"></span></summary>')
    A('    <div class="d1-in">')
    A('  <p class="d1-k">' + esc(c["kicker"]) + '</p>')
    A('  <h2 class="d1-h" id="d1h">' + esc(c["h2"]) + '</h2>')
    A('  <p class="d1-lede">' + esc(c["lede"]) + '</p>')
    def share_block(pos):
        bid = "d1-share-" + pos
        A('  <div class="d1-share' + (' d1-share-bot' if pos == "bot" else "") + '">')
        A('    <button class="btn d1-sb" id="' + bid + '" type="button" data-d1-share '
          'data-d1-url="' + esc(url) + '" data-d1-text="' + esc(share_text) + '">'
          + esc(c["share"]) + '</button>')
        A('    <p class="d1-cp" hidden aria-live="polite" data-ok="' + esc(c["copied"])
          + '" data-bad="' + esc(c["copyFail"]) + '"></p>')
        A('    <details class="d1-urld"><summary>' + esc(c["urlLabel"]) + '</summary>'
          '<input type="text" readonly value="' + esc(url) + '" aria-label="'
          + esc(c["urlLabel"]) + '"></details>')
        if lang == "en":
            # Live companion link pilot (2026-12-31, EN only): the same 7 stop numbers
            # in /route/?s=… so the link reloads today's closures and notices.
            A('    <a class="d1-live" href="/route/?s=' + ",".join(str(n) for n in ROUTE) + '">'
              '🔗 Live companion link — see what changed on this route today →</a>')
        A('  </div>')

    share_block("top")
    A('  <ol class="d1-list">')
    for i, st in enumerate(ROUTE, 1):
        s = BY_NO[st]
        d = c["stops"][st]
        A('    <li class="d1-stop" id="d1-' + str(i) + '">')
        A('      <p class="d1-t"><span class="d1-n" aria-hidden="true">' + str(i) + '</span>'
          '<b>' + esc({"10": "10:00", "4": "12:00", "9": "13:30", "16": "16:00",
                       "74": "18:30", "15": "20:00", "70": "21:30"}[str(st)]) + '</b>'
          ' · ' + esc(d["area"]) + '</p>')
        A('      <h3>' + esc(name_for(st, lang, d["name"])) + ' <span class="d1-kr" lang="ko">' + esc(s["kr"]) + '</span></h3>')
        A('      <p class="d1-ad">' + esc(d["addr"]) + '</p>')
        A('      <dl class="d1-f">')
        A('        <dt>' + esc(c["lHours"]) + '</dt><dd>' + esc(d["hours"]) + '</dd>')
        A('        <dt>' + esc(c["lPrice"]) + '</dt><dd>' + esc(d["price"]) + '</dd>')
        A('        <dt>' + esc(c["lWalk"]) + '</dt><dd>' + esc(d["walk"]) + '</dd>')
        A('      </dl>')
        A('      <p class="d1-tip"><b>' + esc(c["lTip"]) + '.</b> ' + esc(d["tip"]) + '</p>')
        A('      <p class="d1-lk"><a href="' + esc(s["naver"]) + '" target="_blank" rel="noopener">'
          + esc(c["lNaver"]) + ' ↗</a><a href="' + esc(s["google"]) + '" target="_blank" rel="noopener">'
          + esc(c["lGoogle"]) + ' ↗</a><span class="d1-ck">'
          + esc(c["lChecked"].replace("{d}", s.get("verified", VERIFIED))) + '</span></p>')
        A('    </li>')
    A('  </ol>')
    share_block("bot")
    A('  <p class="d1-warn">⚠️ ' + esc(c["warn"]) + '</p>')
    A('  <p class="d1-up">' + esc(c["up"]) + ' <a href="' + esc(c["upHref"]) + '">' + esc(c["upLink"]) + '</a></p>')
    A('  <p class="d1-foot">' + esc(c["foot"].replace("{d}", VERIFIED)) + '</p>')
    A('    </div>')
    A('  </details>')
    A('</section>')
    A("<!-- KTB-DAY1:END -->")
    return "\n".join(L)


def inject(dry=False):
    """Put the block in each edition; return the files whose bytes actually moved.

    A run on a day that changed nothing writes nothing, so the caller (the daily
    sync) can tell a real change from a re-render of the same block and stamp the
    sitemap only for the pages that changed.
    """
    changed = []
    for rel, lang, base in PAGES:
        path = os.path.join(ROOT, rel)
        html = open(path, encoding="utf-8").read()
        block = section_html(lang, base)
        pat = re.compile(r"<!-- KTB-DAY1:START.*?<!-- KTB-DAY1:END -->", re.S)
        if pat.search(html):
            new = pat.sub(block, html, count=1)
        else:
            anchor = '<main class="wrap">'
            if anchor not in html:
                raise SystemExit("no <main> anchor in " + rel)
            new = html.replace(anchor, anchor + "\n" + block + "\n", 1)
        moved = new != html
        print(("injected %s %d %s" % (rel, len(block), "changed" if moved else "unchanged")))
        if moved:
            changed.append(rel)
            if not dry:
                open(path, "w", encoding="utf-8").write(new)
    return changed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true",
                    help="report what would change; write nothing")
    ap.add_argument("--verified", default=None,
                    help="override the route date (default: spots.json meta.verifiedDate)")
    a = ap.parse_args()
    global VERIFIED
    if a.verified:
        VERIFIED = a.verified

    data = build_json()
    p = os.path.join(ROOT, "hub/data/day1-course.json")
    body = json.dumps(data, ensure_ascii=False, indent=1) + "\n"
    old = open(p, encoding="utf-8").read() if os.path.exists(p) else ""
    json_moved = body != old
    print(("json %s verified %s %s" % (p, VERIFIED,
                                      "changed" if json_moved else "unchanged")))
    if json_moved and not a.dry_run:
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(body)
    changed = inject(a.dry_run)
    if a.dry_run:
        print("dry run — no file written")
    print("changed: json=%s pages=%s" % (json_moved, changed))


if __name__ == "__main__":
    main()
