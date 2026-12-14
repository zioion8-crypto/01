#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Stage 3 · /hub/booking/ — the affiliate hub the tab bar's Booking tab points at
(3_design_system §2.9, 2_subpages §8).

Until today that tab scrolled the home page to #trip-prep: there was no page of
its own. This builds one:

  * five situations in the order a trip happens (before you fly · landing at
    Incheon · data at the gate · between cities · in Seoul), each a list of
    partner cards in the design system's affiliate shape (§1.5⑦): the 제휴 label,
    the operator, what it actually costs, the date the price was read, and one
    coral button that goes to the partner;
  * the same disclosure on every card and once at the top: the price you pay is
    the partner's price, we may earn a small commission, and nothing here is a
    pop-up, a pass or a sign-up;
  * five interface languages through ?lang=, like every other tool page, and
    the tab bar on the bottom so Booking stays reachable from Booking.

Every number on the page is one the site already publishes (the home's #trip-prep
rows and the AREX pages): nothing here is estimated for the sake of a card.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "hub" / "booking" / "index.html"

T = {
    "en": {
        "kicker": "Korea Travel Bible · booking",
        "h1": "Book the flight, the bed and the ride from the gate",
        "sub": "The same five steps the trip happens in, with the partner's price written on the card. No pass, no sign-up, no pop-up — you finish on the partner's own page.",
        "free": "Free to use",
        "pill": "the price you pay is the partner's price",
        "affTop": "Partner cards: we may earn a small commission, and the price you pay stays the same as on the partner's site.",
        "s1": "Before you fly", "s1s": "The two costs that decide everything else.",
        "s2": "Landing at Incheon", "s2s": "From the gate to your bed — the train, the car, the ticket you show.",
        "s3": "Data before you leave the gate", "s3s": "No SIM shop, no queue: order it at home, install it on wifi.",
        "s4": "Between cities", "s4s": "Seoul to Busan is 2h 40m on the KTX, and the ticket is an e-ticket.",
        "s5": "In Seoul", "s5s": "Tables, towers, beauty counters and a locker for the last afternoon.",
        "aff": "Partner",
        "read": "price read 4 Dec 2026",
        "live": "price on your dates",
        "go": "Book",
        "note": "How this page stays free: the partner links carry a small commission when you book through them, and nothing is added to your price. No advertising network runs here, no pop-up asks for your email, and the 109 checked places, the 39 Korean lines and every tool are free without an account.",
        "tools": "All free tools", "places": "The 109 places — free", "home": "Korea Travel Bible",
        "back": "Not ready to book? Start with the free part:",
        "legal": "Korea Travel Bible · independent page, not an agency: the booking is made with the partner named on each card, under that partner's terms and refund rules. Prices are read from the partner on the date stamped on the card and can move with the season. Google Analytics 4 counts visits anonymously; a partner-link script reports clicks on the links we write by hand."
    },
    "es": {
        "kicker": "Korea Travel Bible · reservas",
        "h1": "Reserva el vuelo, la cama y el trayecto desde la puerta de llegada",
        "sub": "Los mismos cinco pasos en que ocurre el viaje, con el precio del socio escrito en la tarjeta. Sin pase, sin registro, sin ventanas: terminas en la página del socio.",
        "free": "Uso gratis",
        "pill": "el precio que pagas es el del socio",
        "affTop": "Tarjetas de socios: podemos ganar una pequeña comisión y el precio que pagas sigue siendo el mismo que en la web del socio.",
        "s1": "Antes de volar", "s1s": "Los dos costes que deciden todo lo demás.",
        "s2": "Aterrizar en Incheon", "s2s": "De la puerta a tu cama: el tren, el coche y el billete que enseñas.",
        "s3": "Datos antes de salir de la puerta", "s3s": "Sin tienda de SIM y sin cola: lo pides en casa y lo instalas con wifi.",
        "s4": "Entre ciudades", "s4s": "De Seúl a Busan son 2 h 40 min en KTX, y el billete es electrónico.",
        "s5": "En Seúl", "s5s": "Mesas, torres, mostradores de belleza y una taquilla para la última tarde.",
        "aff": "Socio",
        "read": "precio leído el 2026-12-04",
        "live": "precio para tus fechas",
        "go": "Reservar",
        "note": "Cómo se mantiene gratis esta página: los enlaces de socio llevan una pequeña comisión cuando reservas desde ellos y a tu precio no se le suma nada. Aquí no hay red publicitaria, ninguna ventana pide tu correo, y los 109 lugares comprobados, las 39 frases en coreano y todas las herramientas son gratis y sin cuenta.",
        "tools": "Todas las herramientas gratis", "places": "Los 109 lugares — gratis", "home": "Korea Travel Bible",
        "back": "¿Todavía no vas a reservar? Empieza por lo gratis:",
        "legal": "Korea Travel Bible · página independiente, no es una agencia: la reserva se hace con el socio que figura en cada tarjeta, con sus condiciones y su política de reembolso. Los precios se leen del socio en la fecha marcada en la tarjeta y cambian con la temporada. Google Analytics 4 cuenta las visitas de forma anónima; un script de socio informa de los clics en los enlaces que escribimos a mano."
    },
    "ja": {
        "kicker": "Korea Travel Bible · 予約",
        "h1": "航空券・宿・到着ロビーからの移動を予約する",
        "sub": "旅と同じ順番の5場面に、提携先の価格をカードに書いて並べました。パスも登録もポップアップもなく、最後は提携先のページで完結します。",
        "free": "利用は無料",
        "pill": "支払う価格は提携先の価格のまま",
        "affTop": "提携カード：予約が成立すると少額の手数料を受け取ることがあります。支払う価格は提携先のサイトと同じです。",
        "s1": "飛行機の前に", "s1s": "他のすべてを決める2つの費用。",
        "s2": "仁川に着いたら", "s2s": "到着口からベッドまで：電車、車、そして見せるチケット。",
        "s3": "到着口を出る前にデータを", "s3s": "SIMショップも列もなし。自宅で注文し、wifiで設定。",
        "s4": "都市のあいだ", "s4s": "ソウルから釜山はKTXで2時間40分、チケットは電子チケット。",
        "s5": "ソウル市内", "s5s": "席、展望台、コスメカウンター、最後の午後のロッカー。",
        "aff": "提携",
        "read": "価格確認 2026-12-04",
        "live": "価格は日付ごと",
        "go": "予約する",
        "note": "このページが無料で続く理由：提携リンクから予約すると少額の手数料が入り、あなたの支払う価格には何も足されません。広告ネットワークはなく、メールを求めるポップアップもありません。109か所・韓国語39フレーズ・全ツールはアカウントなしで無料です。",
        "tools": "無料ツール一覧", "places": "109か所 — 無料", "home": "Korea Travel Bible",
        "back": "まだ予約しない？ まずは無料のほうから：",
        "legal": "Korea Travel Bible · 独立したページで、旅行代理店ではありません。予約は各カードに記載の提携先との契約で、その提携先の条件と返金規定に従います。価格はカードに記載の日付に提携先から読み取ったもので、季節により変動します。Google Analytics 4 は訪問を匿名で集計し、提携スクリプトは手書きのリンクのクリックを記録します。"
    },
    "tw": {
        "kicker": "Korea Travel Bible · 預訂",
        "h1": "訂機票、訂房、訂落地後的車",
        "sub": "照著旅行發生的五個狀況排好，卡片上寫著合作方的價格。免通行證、免登錄、沒有彈窗，最後在合作方網站完成。",
        "free": "使用免費",
        "pill": "你付的價格就是合作方的價格",
        "affTop": "合作卡片：透過連結完成預訂，我們可能獲得少量佣金，你付的價格與合作方網站相同。",
        "s1": "搭機前", "s1s": "決定其他一切費用的兩個數字。",
        "s2": "抵達仁川", "s2s": "從入境門到房間：電車、車，還有要出示的票。",
        "s3": "出關前先處理網路", "s3s": "不用找 SIM 卡店、不用排隊：在家訂好，用 wifi 安裝。",
        "s4": "城市之間", "s4s": "首爾到釜山 KTX 2 小時 40 分，票是電子票。",
        "s5": "首爾市內", "s5s": "訂位、觀景台、美妝櫃位，還有最後一個下午的置物櫃。",
        "aff": "合作",
        "read": "價格核對 2026-12-04",
        "live": "價格依日期",
        "go": "前往預訂",
        "note": "這個頁面能免費的原因：從合作連結完成預訂時我們會收到少量佣金，你的價格不會多一毛。本站沒有廣告聯播網、沒有要求信箱的彈窗，109 處景點、39 句韓語與全部工具都免帳號免費。",
        "tools": "全部免費工具", "places": "109 處 — 免費", "home": "Korea Travel Bible",
        "back": "還沒要預訂？先從免費的開始：",
        "legal": "Korea Travel Bible · 獨立頁面，不是旅行社：預訂是和卡片上標示的合作方成立，依該合作方的條款與退款規定辦理。價格為卡片標示日期自合作方讀取，會隨季節變動。Google Analytics 4 匿名統計流量，合作腳本記錄我們手寫連結的點擊。"
    },
    "cn": {
        "kicker": "Korea Travel Bible · 预订",
        "h1": "订机票、订房、订落地后的车",
        "sub": "按旅行发生的五个状况排好，卡片上写着合作方的价格。免通行证、免登录、没有弹窗，最后在合作方网站完成。",
        "free": "使用免费",
        "pill": "你付的价格就是合作方的价格",
        "affTop": "合作卡片：通过链接完成预订，我们可能获得少量佣金，你付的价格与合作方网站相同。",
        "s1": "登机前", "s1s": "决定其他一切费用的两个数字。",
        "s2": "抵达仁川", "s2s": "从入境门到房间：地铁、车，还有要出示的票。",
        "s3": "出关前先弄好网络", "s3s": "不用找 SIM 卡店、不用排队：在家下单，用 wifi 安装。",
        "s4": "城市之间", "s4s": "首尔到釜山 KTX 2 小时 40 分，票是电子票。",
        "s5": "首尔市内", "s5s": "订位、观景台、美妆柜台，还有最后一个下午的储物柜。",
        "aff": "合作",
        "read": "价格核对 2026-12-04",
        "live": "价格按日期",
        "go": "前往预订",
        "note": "这个页面能免费的原因：从合作链接完成预订时我们会收到少量佣金，你的价格不会多一分。本站没有广告网络、没有索要邮箱的弹窗，109 处地点、39 句韩语和全部工具都免账号免费。",
        "tools": "全部免费工具", "places": "109 处 — 免费", "home": "Korea Travel Bible",
        "back": "还没要预订？先从免费的开始：",
        "legal": "Korea Travel Bible · 独立页面，不是旅行社：预订与卡片上标示的合作方成立，按其条款与退款规则办理。价格为卡片标示日期从合作方读取，会随季节变动。Google Analytics 4 匿名统计流量，合作脚本记录我们手写链接的点击。"
    },
}

META = {
    "en": {"title": "Book Korea 2026: flights, hotels, AREX, eSIM — partner prices",
           "desc": "The five booking steps of a Korea trip in one place: flights and Seoul hotels, the AREX Express, an Incheon pickup, an eSIM and the KTX — with the partner's price and the date it was read.",
           "locale": "en_US", "html": "en"},
    "es": {"title": "Reservar Corea 2026: vuelos, hoteles, AREX y eSIM",
           "desc": "Los cinco pasos de reserva de un viaje a Corea en un solo sitio: vuelos y hoteles en Seúl, AREX Express, recogida en Incheon, eSIM y KTX, con el precio del socio y la fecha de lectura.",
           "locale": "es_ES", "html": "es"},
    "ja": {"title": "韓国 2026 予約：航空券・ホテル・AREX・eSIM の提携価格",
           "desc": "韓国旅行の予約5ステップを1か所に：航空券とソウルのホテル、AREX エクスプレス、仁川の送迎、eSIM、KTX。提携先の価格と確認日つき。",
           "locale": "ja_JP", "html": "ja"},
    "tw": {"title": "韓國 2026 預訂：機票・飯店・AREX・eSIM 合作價格",
           "desc": "韓國旅行的五個預訂步驟集中在一頁：機票與首爾住宿、AREX 直達車、仁川接送、eSIM、KTX，附合作方價格與核對日期。",
           "locale": "zh_TW", "html": "zh-Hant"},
    "cn": {"title": "韩国 2026 预订：机票・酒店・AREX・eSIM 合作价格",
           "desc": "韩国旅行的五个预订步骤集中在一页：机票与首尔住宿、AREX 直达车、仁川接送、eSIM、KTX，附合作方价格与核对日期。",
           "locale": "zh_CN", "html": "zh-Hans"},
}

# id, section, title key, fact key, operator, url, price-kind (read|live), lang
CARDS = [
    ("flights", 1, "tF", "fF", "Trip.com",
     "https://www.anrdoezrs.net/click-101945522-15735051?sid=ktb-flights&url=https%3A%2F%2Fwww.trip.com%2Fflights%2F", "live"),
    ("hotels", 1, "tH", "fH", "Trip.com",
     "https://www.kqzyfj.com/click-101945522-15735051?sid=ktb-seoul-hotels&url=https%3A%2F%2Fwww.trip.com%2Fhotels%2Flist%3Fcity%3D274", "live"),
    ("arex-klook", 2, "tAk", "fAk", "Klook", "https://klook.tp.st/Sk58hvPT", "read"),
    ("arex-kkday", 2, "tAd", "fAd", "KKday", "https://kkday.tp.st/AIDiHV68", "read"),
    ("arex-trip", 2, "tAt", "fAt", "Trip.com",
     "https://www.dpbolvw.net/click-101945522-15735051?sid=ktb-arex-ticket&url=https%3A%2F%2Fwww.trip.com%2Fthings-to-do%2Fdetail%2F50095890%2F", "read"),
    ("pickup-trip", 2, "tPt", "fPt", "Trip.com",
     "https://www.dpbolvw.net/click-101945522-15735051?sid=ktb-icn-pickup&url=https%3A%2F%2Fwww.trip.com%2Fairport-transfers%2Fairport-icn%2F", "live"),
    ("pickup-welcome", 2, "tPw", "fPw", "Welcome Pickups", "https://tp.st/UGLqaGLU", "live"),
    ("esim-klook", 3, "tEk", "fEk", "Klook", "https://klook.tp.st/6tnZ3KWJ", "read"),
    ("esim-kkday", 3, "tEd", "fEd", "KKday", "https://kkday.tp.st/q4JXjrY0", "read"),
    ("esim-airalo", 3, "tEa", "fEa", "Airalo", "https://airalo.tp.st/xsyqoCch", "live"),
    ("ktx", 4, "tK", "fK", "Trip.com",
     "https://www.anrdoezrs.net/click-101945522-15735051?sid=ktb-ktx-sb&url=https%3A%2F%2Fwww.trip.com%2Ftrains%2Ftt-common%2Fttlist%3Fdeparturecitycode%3DKR0001%26arrivalcitycode%3DKR0020", "read"),
    ("experiences", 5, "tX", "fX", "Trip.com",
     "https://www.anrdoezrs.net/click-101945522-15735051?sid=ktb-seoul-todo&url=https%3A%2F%2Fwww.trip.com%2Fthings-to-do%2Fexperiences%2Fseoul%2F", "live"),
    ("tower", 5, "tT", "fT", "GetYourGuide",
     "https://www.getyourguide.com/seoul-l197/seoul-n-seoul-tower-observatory-ticket-t1210829/?partner_id=LG89NEJ&utm_medium=online_publisher", "live"),
    ("beauty", 5, "tB", "fB", "Creatrip",
     "https://creatrip.com/en/k-beauty?utm_source=AFF-2yll1an&aff_id=AFF-2yll1an", "live"),
    ("locker", 5, "tL", "fL", "Radical Storage", "https://radicalstorage.tp.st/t9WlSEgQ", "live"),
]

COPY = {
    "en": {
        "tF": "A flight that lands before noon", "fF": "every airline in one search",
        "tH": "A bed a short walk from line 2 or 4", "fH": "price and map on one screen · Seoul",
        "tAk": "AREX Express — Seoul Station in 43 min", "fAk": "from $8.69 · the same ₩13,000 ride · 4.8★",
        "tAd": "The same AREX ticket on KKday", "fAd": "from $8.60 · 4.8★",
        "tAt": "The same AREX ticket on Trip.com", "fAt": "from $8.63 · 4.8★",
        "tPt": "Incheon Airport → your hotel, door to door", "fPt": "the price is fixed when you book · the flight is tracked",
        "tPw": "A pre-booked pickup at the taxi-line price", "fPw": "flat prepaid fare · English-speaking driver",
        "tEk": "Data on before you leave the gate", "fEk": "from $1.59 · data only",
        "tEd": "SKT eSIM with a Korean 010 number", "fEd": "data from $4.19 · 010 number from $7.73 (2 days or longer)",
        "tEa": "Unlimited data eSIM", "fEa": "3 to 30 days · one price",
        "tK": "Seoul ↔ Busan on the KTX", "fK": "2h 40m · e-ticket",
        "tX": "Tours and tickets by area", "fX": "filter by the neighbourhood you are staying in",
        "tT": "N Seoul Tower observatory", "fT": "a timed ticket, no queue at the booth",
        "tB": "Beauty bookings with prices in won", "fB": "hair, skin, makeup — English names on each",
        "tL": "A locker for the last afternoon", "fL": "by the hour · near the station",
    },
    "es": {
        "tF": "Un vuelo que aterrice antes del mediodía", "fF": "todas las aerolíneas en una búsqueda",
        "tH": "Una cama a dos pasos de la línea 2 o 4", "fH": "precio y mapa en una pantalla · Seúl",
        "tAk": "AREX Express — estación de Seúl en 43 min", "fAk": "desde $8.69 · el mismo trayecto de ₩13.000 · 4,8★",
        "tAd": "El mismo billete del AREX en KKday", "fAd": "desde $8.60 · 4,8★",
        "tAt": "El mismo billete del AREX en Trip.com", "fAt": "desde $8.63 · 4,8★",
        "tPt": "Aeropuerto de Incheon → tu hotel, puerta a puerta", "fPt": "el precio se fija al reservar · el vuelo se sigue",
        "tPw": "Recogida reservada al precio de la cola de taxis", "fPw": "tarifa plana prepagada · conductor que habla inglés",
        "tEk": "Datos antes de salir de la puerta", "fEk": "desde $1.59 · solo datos",
        "tEd": "eSIM SKT con número coreano 010", "fEd": "datos desde $4.19 · número 010 desde $7.73 (2 días o más)",
        "tEa": "eSIM de datos ilimitados", "fEa": "de 3 a 30 días · un solo precio",
        "tK": "Seúl ↔ Busan en KTX", "fK": "2 h 40 min · billete electrónico",
        "tX": "Tours y entradas por zona", "fX": "filtra por el barrio donde te alojas",
        "tT": "Observatorio de N Seoul Tower", "fT": "entrada con hora, sin cola en la taquilla",
        "tB": "Reservas de belleza con precios en wones", "fB": "pelo, piel, maquillaje — nombres en inglés",
        "tL": "Una taquilla para la última tarde", "fL": "por horas · junto a la estación",
    },
    "ja": {
        "tF": "昼前に着く飛行機", "fF": "全航空会社を一度に検索",
        "tH": "2号線か4号線から歩ける宿", "fH": "価格と地図が1画面に · ソウル",
        "tAk": "AREX エクスプレス — ソウル駅まで43分", "fAk": "$8.69から · 同じ ₩13,000 の乗車 · 4.8★",
        "tAd": "同じAREXチケットをKKdayで", "fAd": "$8.60から · 4.8★",
        "tAt": "同じAREXチケットをTrip.comで", "fAt": "$8.63から · 4.8★",
        "tPt": "仁川空港 → ホテルまでドアツードア", "fPt": "予約時に価格が確定 · フライトを追跡",
        "tPw": "タクシー乗り場と同じ価格の事前予約送迎", "fPw": "定額前払い · 英語対応のドライバー",
        "tEk": "到着口を出る前にデータを", "fEk": "$1.59から · データのみ",
        "tEd": "韓国010番号つき SKT eSIM", "fEd": "データ $4.19から · 010番号 $7.73から（2日以上）",
        "tEa": "無制限データのeSIM", "fEa": "3〜30日 · 一律価格",
        "tK": "ソウル ↔ 釜山をKTXで", "fK": "2時間40分 · 電子チケット",
        "tX": "エリア別のツアーとチケット", "fX": "滞在する街で絞り込み",
        "tT": "Nソウルタワー展望台", "fT": "時間指定チケット、窓口の列なし",
        "tB": "韓国ウォン表示の美容予約", "fB": "ヘア・肌・メイク — 英語名つき",
        "tL": "最後の午後のためのロッカー", "fL": "時間単位 · 駅の近く",
    },
    "tw": {
        "tF": "中午前就落地的班機", "fF": "所有航空公司一次搜尋",
        "tH": "走得到 2 號或 4 號線的住宿", "fH": "價格與地圖在同一畫面 · 首爾",
        "tAk": "AREX 直達車 — 43 分到首爾站", "fAk": "$8.69 起 · 同樣 ₩13,000 的車程 · 4.8★",
        "tAd": "同一張 AREX 票在 KKday", "fAd": "$8.60 起 · 4.8★",
        "tAt": "同一張 AREX 票在 Trip.com", "fAt": "$8.63 起 · 4.8★",
        "tPt": "仁川機場 → 飯店，門到門", "fPt": "預訂時價格固定 · 追蹤航班",
        "tPw": "計程車排隊價的預約接送", "fPw": "定額預付 · 英語司機",
        "tEk": "出關前先把網路用好", "fEk": "$1.59 起 · 純數據",
        "tEd": "含韓國 010 號碼的 SKT eSIM", "fEd": "數據 $4.19 起 · 010 號碼 $7.73 起（2 天以上）",
        "tEa": "不限流量 eSIM", "fEa": "3 到 30 天 · 單一價格",
        "tK": "首爾 ↔ 釜山 KTX", "fK": "2 小時 40 分 · 電子票",
        "tX": "分區的行程與門票", "fX": "用你住的區域篩選",
        "tT": "N 首爾塔觀景台", "fT": "指定時間票，窗口不用排",
        "tB": "以韓元標價的美容預約", "fB": "髮型、肌膚、彩妝 — 都有英文名稱",
        "tL": "最後一個下午的置物櫃", "fL": "按小時 · 車站附近",
    },
    "cn": {
        "tF": "中午前就落地的航班", "fF": "所有航空公司一次搜索",
        "tH": "走得到 2 号或 4 号线的住宿", "fH": "价格与地图在同一屏 · 首尔",
        "tAk": "AREX 直达车 — 43 分到首尔站", "fAk": "$8.69 起 · 同样 ₩13,000 的车程 · 4.8★",
        "tAd": "同一张 AREX 票在 KKday", "fAd": "$8.60 起 · 4.8★",
        "tAt": "同一张 AREX 票在 Trip.com", "fAt": "$8.63 起 · 4.8★",
        "tPt": "仁川机场 → 酒店，门到门", "fPt": "预订时价格固定 · 追踪航班",
        "tPw": "出租车排队价的预约接送", "fPw": "定额预付 · 英语司机",
        "tEk": "出关前先把网络弄好", "fEk": "$1.59 起 · 纯流量",
        "tEd": "含韩国 010 号码的 SKT eSIM", "fEd": "流量 $4.19 起 · 010 号码 $7.73 起（2 天以上）",
        "tEa": "不限流量 eSIM", "fEa": "3 到 30 天 · 单一价格",
        "tK": "首尔 ↔ 釜山 KTX", "fK": "2 小时 40 分 · 电子票",
        "tX": "分区的行程与门票", "fX": "按你住的区域筛选",
        "tT": "N 首尔塔观景台", "fT": "指定时间票，窗口不用排",
        "tB": "以韩元标价的美容预约", "fB": "发型、肌肤、彩妆 — 都有英文名称",
        "tL": "最后一个下午的储物柜", "fL": "按小时 · 车站附近",
    },
}


def card_html(c, en):
    cid, sec, tk, fk, op, url, kind = c
    price = T["en"]["read"] if kind == "read" else T["en"]["live"]
    return f'''      <li class="ds-bk-c" data-sec="{sec}">
        <div class="ds-bk-top"><span class="ds-bk-aff" data-i18n="aff">Partner</span><span class="ds-bk-op">{op}</span><span class="ds-bk-chk" data-i18n="{"read" if kind == "read" else "live"}">{price}</span></div>
        <p class="ds-bk-t" data-i18n="{tk}">{en[tk]}</p>
        <p class="ds-bk-s" data-i18n="{fk}">{en[fk]}</p>
        <a class="ds-bk-go" href="{url}" target="_blank" rel="sponsored noopener" data-i18n="go">Book</a>
      </li>'''


en = COPY["en"]
sections = ""
for n, (h, s) in enumerate([("s1", "s1s"), ("s2", "s2s"), ("s3", "s3s"), ("s4", "s4s"), ("s5", "s5s")], 1):
    cards = "\n".join(card_html(c, en) for c in CARDS if c[1] == n)
    sections += f'''  <section class="ds-bk-sec" id="s{n}">
    <h2 class="ds-bk-sec-h" data-i18n="{h}">{T["en"][h]}</h2>
    <p class="ds-bk-sec-s" data-i18n="{s}">{T["en"][s]}</p>
    <ul class="ds-bk-list">
{cards}
    </ul>
  </section>
'''

HTML = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-LZJCQWM2YS"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  if (!/[?&]qa=1(?:&|$)/.test(location.search)) gtag('config', 'G-LZJCQWM2YS');
</script>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#fff7f2">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>{META["en"]["title"]}</title>
<meta name="description" content="{META["en"]["desc"]}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/icons/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">
<link rel="manifest" href="/manifest.json">
<link rel="canonical" id="canonical" href="https://koreatravelbible.com/hub/booking/">
<link rel="alternate" hreflang="en" href="https://koreatravelbible.com/hub/booking/">
<link rel="alternate" hreflang="x-default" href="https://koreatravelbible.com/hub/booking/">
<meta property="og:title" content="{META["en"]["title"]}">
<meta property="og:description" content="{META["en"]["desc"]}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://koreatravelbible.com/hub/booking/">
<meta property="og:locale" content="en_US">
<meta property="og:site_name" content="Korea Travel Bible">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{META["en"]["title"]}">
<meta name="twitter:description" content="{META["en"]["desc"]}">
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "WebPage",
  "name": "Book a Korea trip 2026 — flights, hotels, AREX, eSIM",
  "url": "https://koreatravelbible.com/hub/booking/",
  "description": "The five booking steps of a Korea trip in one page, each partner card carrying its price and the date the price was read.",
  "inLanguage": ["en", "es", "ja", "zh-Hant", "zh-Hans"],
  "isAccessibleForFree": true,
  "isPartOf": {{"@type": "WebSite", "name": "Korea Travel Bible", "url": "https://koreatravelbible.com/"}},
  "publisher": {{"@type": "Organization", "name": "Korea Travel Bible"}}
}}
</script>
<link rel="stylesheet" href="/assets/ktb-ds.css?v=20261215e">
<link rel="stylesheet" href="/assets/ktb-tabbar.css?v=20261215e">
<link rel="stylesheet" href="/assets/ktb-seori.css?v=20261214a">
<link rel="stylesheet" href="/assets/ktb-house-banner.css?v=20261214a">
<!-- Travelpayouts Drive (affiliate link automation, account 613450) -->
<script nowprocket data-noptimize="1" data-cfasync="false" data-wpfc-render="false" seraph-accel-crit="1" data-no-defer="1" data-cmp-ab="2"> (function () {{ var script = document.createElement("script"); script.async = 1; script.setAttribute("data-cmp-ab","2"); script.src = 'https://tp-em.com/NjEzNDUw.js?t=613450'; document.head.appendChild(script); }})(); </script>
</head>
<body class="ds-page ds-hub">
<header class="ds-top">
  <div class="ds-wrap ds-top-in">
    <a class="ds-brand" href="/" aria-label="Korea Travel Bible — home"><img src="/assets/seori-logo.png" alt="Seori — Korea Travel Bible" width="28" height="28" decoding="async"><b>Korea Travel Bible</b></a>
    <div class="ds-lang" id="langs" role="group" aria-label="Interface language"></div>
  </div>
</header>
<main class="ds-wrap">
  <section class="ds-hero ds-bk-hero">
    <span class="ds-hero-k" data-i18n="kicker">Korea Travel Bible · booking</span>
    <h1 class="ds-hero-h" data-i18n="h1">Book the flight, the bed and the ride from the gate</h1>
    <p class="ds-hero-sub" data-i18n="sub">The same five steps the trip happens in, with the partner's price written on the card.</p>
    <span class="ds-pill"><b data-i18n="free">Free to use</b> · <span data-i18n="pill">the price you pay is the partner's price</span></span>
  </section>

  <p class="ds-bk-note" data-i18n="affTop">Partner cards: we may earn a small commission, and the price you pay stays the same as on the partner's site.</p>

{sections}
  <p class="ds-bk-note" data-i18n="note">How this page stays free: the partner links carry a small commission when you book through them, and nothing is added to your price.</p>

  <div class="ds-feed-h" style="margin-top:18px"><h2 data-i18n="back">Not ready to book? Start with the free part:</h2></div>
  <a class="ds-saved" href="/hub/nearby/" id="placesLink" style="margin-top:8px">
    <b data-i18n="places">The 109 places — free</b>
    <span>109 · 39 · 0</span>
  </a>

  <footer class="ds-foot">
    <div class="links">
      <a href="/tools/" data-i18n="tools">All free tools</a>
      <a href="/hub/nearby/" data-i18n="places">The 109 places — free</a>
      <a href="/" rel="noopener" data-i18n="home">Korea Travel Bible</a>
    </div>
    <p data-i18n="legal">Korea Travel Bible · independent page, not an agency.</p>
  </footer>
</main>

<a class="ktb-hb" data-ktb-placement="booking" href="/hub/nearby/">
  <span class="ktb-hb-top">
    <span class="ktb-hb-txt">
      <span class="ktb-hb-k">109 places · 39 lines · all free</span>
      <b class="ktb-hb-t">Seoul, Busan, Jeju — every place open, no sign-up</b>
      <span class="ktb-hb-s">No pass · no account · the 109-pin map file (.kml) is free too</span>
    </span>
    <span class="ktb-hb-go">Open the 109 →</span>
  </span>
</a>

<style>
  footer.ktb-legal{{max-width:760px;margin:34px auto 6px;padding:16px 20px 4px;border-top:1px solid rgba(128,128,128,.35);color:inherit;opacity:.92;font-size:.82rem;line-height:1.62;text-align:left;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"PingFang SC","Hiragino Sans","Malgun Gothic",sans-serif;letter-spacing:0}}
  footer.ktb-legal nav{{display:flex;flex-wrap:wrap;gap:4px 14px;margin:0 0 8px;font-size:.84rem;font-weight:700}}
  footer.ktb-legal a{{color:inherit;text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:.5px}}
  footer.ktb-legal p{{margin:0 0 7px;font-size:.82rem;line-height:1.62;color:inherit}}
</style>
<footer class="ktb-legal">
  <nav aria-label="Site information"><a href="/privacy.html">Privacy Policy</a> · <a href="/terms.html">Terms</a> · <a href="/about.html">About</a> · <a href="/contact.html">Contact</a></nav>
  <p><b>Affiliate disclosure:</b> the partner links on this page (Trip.com, Klook, KKday, Airalo, Welcome Pickups, GetYourGuide, Creatrip, Radical Storage, Rakuten Advertising) are affiliate links — if you book through one, we may earn a small commission and the price you pay stays the same. All 109 places, the 39 Korean lines and the map file are free.</p>
  <p><b>No ad scripts:</b> this site carries no advertising network and writes no ad cookie. Details in the <a href="/privacy.html">Privacy Policy</a>.</p>
</footer>
<script src="/assets/ktb-pass-config.js?v=20261214a" defer></script>
<script src="/assets/ktb-track.js?v=20261214a" defer></script>
<script src="/assets/ktb-tabbar.js?v=20261215e" defer></script>
<script src="/assets/ktb-static-i18n.js?v=20261215e" defer></script>
<script>
(function(){{
"use strict";
var T={json.dumps(T, ensure_ascii=False)};
var C={json.dumps(COPY, ensure_ascii=False)};
var META={json.dumps(META, ensure_ascii=False)};
var lang="en";
try{{var q=(location.search.match(/[?&]lang=(en|es|ja|tw|cn)\\b/)||[])[1];
if(q)lang=q;else{{var nl=(navigator.language||"").toLowerCase();
if(nl.indexOf("ja")===0)lang="ja";else if(nl.indexOf("zh")===0)lang=(nl.indexOf("tw")>-1||nl.indexOf("hant")>-1)?"tw":"cn";else if(nl.indexOf("es")===0)lang="es";}}}}catch(e){{}}
function t(k){{return (T[lang]&&T[lang][k]!=null)?T[lang][k]:(T.en[k]!=null?T.en[k]:"");}}
function c(k){{return (C[lang]&&C[lang][k]!=null)?C[lang][k]:(C.en[k]!=null?C.en[k]:"");}}
function paint(){{
  var m=META[lang]||META.en;
  document.documentElement.lang=m.html;
  document.title=m.title;
  function set(sel,attr,val){{var e=document.querySelector(sel);if(e)e.setAttribute(attr,val);}}
  set('meta[name="description"]',"content",m.desc);
  set('meta[property="og:title"]',"content",m.title);
  set('meta[property="og:description"]',"content",m.desc);
  set('meta[property="og:locale"]',"content",m.locale);
  set('meta[name="twitter:title"]',"content",m.title);
  set('meta[name="twitter:description"]',"content",m.desc);
  set('link[rel="canonical"]',"href","https://koreatravelbible.com/hub/booking/");
  var els=document.querySelectorAll("[data-i18n]");
  for(var i=0;i<els.length;i++){{
    var k=els[i].getAttribute("data-i18n");
    if(C[lang]&&C[lang][k]!=null){{els[i].textContent=C[lang][k];continue;}}
    if(T[lang]&&T[lang][k]!=null)els[i].textContent=T[lang][k];
  }}
  var ls=document.getElementById("langs").children;
  for(var j=0;j<ls.length;j++)ls[j].setAttribute("aria-pressed",ls[j].getAttribute("data-l")===lang?"true":"false");
  var pl=document.getElementById("placesLink");
  if(pl)pl.setAttribute("href","/hub/nearby/"+(lang==="en"?"":(lang==="cn"?"cn/":lang+"/")));
}}
var box=document.getElementById("langs");
[["en","EN"],["es","ES"],["ja","日本語"],["tw","繁中"],["cn","简体"]].forEach(function(p){{
  var b=document.createElement("button");b.type="button";b.textContent=p[1];b.setAttribute("data-l",p[0]);
  b.addEventListener("click",function(){{lang=p[0];paint();}});
  box.appendChild(b);
}});
/* one event per tap on a partner card: which situation, which partner — never who */
document.addEventListener("click",function(e){{
  var a=e.target.closest&&e.target.closest("a.ds-bk-go");if(!a)return;
  if(!window.gtag)return;
  var li=a.closest(".ds-bk-c");
  try{{gtag("event","affiliate_click",{{partner:a.hostname.replace(/^www\\./,""),section:li?li.getAttribute("data-sec"):"",lang:lang,page_path:location.pathname}});}}catch(err){{}}
}},true);
paint();
}})();
</script>
</body>
</html>
'''

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(HTML)
print("hub/booking/index.html", len(HTML.splitlines()), "lines,", len(CARDS), "cards")
