/* KTB · 내 찜으로 N일 동선 (2026-12-12 회장님 지시 #101076·#101084·#101104·#101109·#101157·#101175)
   /tools/day-route/ 안에서만 산다. 홈의 "❤️ Saved (N)" 칩이 보내는 mode=saved 를 받아,
   ktbhub.favs.v1 에 저장된 장소를 권역(grp)으로 묶어 1일·3일·7일 동선을 만든다.

   규칙 (2026-12-14 P1 #111224 로 갱신):
   · 109곳 전부 무료 — 1일·3일·7일 동선이 모두 패스 없이 열린다. 무료/유료 구분을 두지 않는다.
   · 2일차 이후 잠금 분기는 남아 있지만 pass 가 항상 true 라 렌더되지 않는다.
   · 제휴 링크는 코드베이스에 이미 있던 검증된 URL 만 쓴다.
*/
(function () {
  'use strict';
  var host = document.getElementById('ktbDayPlan');
  if (!host) return;

  var FAV = 'ktbhub.favs.v1', STORE = 'ktb.dayPlan.v1';
  var FREE_FALLBACK = [4, 9, 10, 15, 16, 70, 74];
  var AFF = {
    esim: 'https://airalo.tp.st/xsyqoCch',
    pickup: 'https://tp.st/UGLqaGLU',
    arex: 'https://klook.tp.st/Sk58hvPT',
    arexTrip: 'https://www.dpbolvw.net/click-101945522-15735051?sid=ktb-dayplan-arex&url=https%3A%2F%2Fwww.trip.com%2Fthings-to-do%2Fdetail%2F50095890%2F',
    luggage: 'https://radicalstorage.tp.st/t9WlSEgQ',
    hotels: 'https://www.kqzyfj.com/click-101945522-15735051?sid=ktb-dayplan-hotel&url=https%3A%2F%2Fwww.trip.com%2Fhotels%2Flist%3Fcity%3D274',
    todo: 'https://www.anrdoezrs.net/click-101945522-15735051?sid=ktb-dayplan-todo&url=https%3A%2F%2Fwww.trip.com%2Fthings-to-do%2Fexperiences%2Fseoul%2F',
    ktx: 'https://www.anrdoezrs.net/click-101945522-15735051?sid=ktb-dayplan-ktx&url=https%3A%2F%2Fwww.trip.com%2Ftrains%2Ftt-common%2Fttlist%3Fdeparturecitycode%3DKR0001%26arrivalcitycode%3DKR0020',
    ktxSeoul: 'https://www.anrdoezrs.net/click-101945522-15735051?sid=ktb-dayplan-ktx-bs&url=https%3A%2F%2Fwww.trip.com%2Ftrains%2Ftt-common%2Fttlist%3Fdeparturecitycode%3DKR0020%26arrivalcitycode%3DKR0001',
    flights: 'https://www.anrdoezrs.net/click-101945522-15735051?sid=ktb-dayplan-flight&url=https%3A%2F%2Fwww.trip.com%2Fflights%2F',
    towerKlook: 'https://klook.tp.st/FrECEveT',
    towerKkday: 'https://kkday.tp.st/WRTFqVzn'
  };
  var CREATRIP_LOC = { en: 'en', ja: 'ja', tw: 'zh-TW', cn: 'zh-CN', es: 'es' };
  function creatrip() {
    return 'https://creatrip.com/' + (CREATRIP_LOC[lang] || 'en') +
      '/spot/list?page=1&category=352&middleCategory=3081&order=MOST_VIEWED_IN_A_MONTH&direction=DESC&utm_source=AFF-2yll1an&aff_id=AFF-2yll1an';
  }
  /* Klook·KKday 실물 티켓이 확인된 곳: 16 N서울타워. 나머지 티켓성 장소는 서울 전체
     예매(트립닷컴·크리에이트립)로 보낸다 — 상품을 지어내지 않는다. */
  var TICKET_SPOTS = { 16: 1 };
  var SEOUL_TICKETS = { 14: 1, 61: 1, 79: 1, 80: 1, 81: 1 };

  var L = {
    en: {
      kicker: 'From your saved places', h: 'Your saved places, in one N-day route',
      sub: 'Pick a day count. We group what you saved by area, put the nearest places together and add the airport and your bed.',
      tab1: '1 day', tab3: '3 days', tab7: '7 days',
      lFrom: 'Landing at', lTime: 'Time', lFlight: 'Flight (optional)', fPh: 'KE704',
      lTo: 'Flying out from', lOut: 'Time', lOutF: 'Flight (optional)',
      lStay: 'Where you sleep', stayPh: 'Hotel name or area (Myeongdong, Hongdae…)',
      any: 'Not set', gen: 'Build my route', savedN: '{n} saved', noSaved: 'No saved places yet',
      noSavedHint: 'Tap the heart on a place in the feed or the nearby list, then come back — the route builds itself.',
      goNearby: 'Browse the 109 places →',
      dayN: 'Day {n}', placesN: '{n} places', arrive: 'Land at {p}', toStay: 'Airport → {s}',
      checkin: 'Check in at {s}', luggageBefore: 'Bags at the desk before check-in', luggageAfter: 'Bags stored after check-out',
      leave: 'Leave {s}', back: 'Back to {s}', checkout: 'Check out of {s}', toAirport: '{s} → {p}',
      free: 'Free', passOnly: '{n} more saved places are pass-only — the names stay closed.',
      places1: '1 place', moreAreas: 'More areas, with a pass', startDay: 'Day 1 starts here',
      excLabel: 'Day trips — give a day to another city (optional)',
      wxCredit: 'Apple Weather', outfitCold: 'Below 0° at night: long padding, gloves, hand warmers.',
      freeDay: 'A free day — nothing saved for it yet', noRoom: 'Every day is a day trip, so the saved places have no day of their own. Clear one day trip, or pick 3 days.',
      outfitCool: '1–10°C: a thick coat over a knit — indoors is warm.', outfitMild: 'Above 10°C: a light jacket is enough.',
      outfitRain: ' A foldable umbrella.', outfitWind: ' A windbreaker for the night stops.',
      wxWet: 'Wet forecast — pick the indoor stops: {s}', wxWetPlain: 'Wet forecast — keep a few indoor stops in the day.',
      excHint: 'Type any city, or tap one. The other days keep your saved places.', excPh: 'e.g. Suwon, Gangneung…',
      excSokcho: 'Sokcho', excJeonju: 'Jeonju', excGyeongju: 'Gyeongju', excNami: 'Nami · DMZ',
      excCustomLbl: 'a day out', excTag: 'day trip', excFreeTime: 'your day here, then the bus or train back',
      excFrom: 'from {a}', exGo: '{a} → {b} · {m}', exBack: '{b} → {a} · {m}',
      hotel: 'your hotel', lastTrain: 'Last trains run to about 23:30–00:30.', depart: '{p} · departure',
      flightN: 'flight {f}', bagsHotel: 'Leave the bags at {s}', bagsHotelSub: 'Check out, leave the bags, come back for them',
      otherCities: 'The {n} places you saved in {c} continue on the 3-day or 7-day plan, by KTX or a short flight.',
      trSeoulBusan: 'Seoul → Busan by KTX', trSeoulBusanS: 'about 2 h 40 min · every 20–30 min from Seoul Station',
      trBusanSeoul: 'Busan → Seoul by KTX', trSeoulJeju: 'Seoul → Jeju, from Gimpo', trSeoulJejuS: 'about 1 h 10 min · a domestic hop',
      trJejuSeoul: 'Jeju → Seoul, into Gimpo', trBusanJeju: 'Busan → Jeju', trBusanJejuS: 'about 1 h by air',
      trJejuBusan: 'Jeju → Busan', bookKTX: 'KTX tickets · Trip.com', bookFlight: 'Flights · Trip.com',
      lockTitle: 'Days 2–{n} are on the pass', lockSub: 'Day 1 stays free. The 72-hour pass opens the rest of the route, all 109 places and the map.',
      cta72: 'Open with the 72-hour pass · $4.99', cta7: 'Open with the 7-day pass · $6.99',
      ctaAll: 'See every pass', est: 'about {m} on the way', mapLink: 'Map ↗',
      affEsim: 'eSIM before landing', affPickup: 'Airport pickup', affArex: 'AREX ticket', affLuggage: 'Luggage storage',
      affTickets: 'Seoul tickets', affCreatrip: 'Creatrip tours', affHotels: 'Hotels near these stops',
      noFlight: 'No flight in yet?', noFlightSub: 'You can still build Day 1 — add the airport later and the first line fills in.',
      noStay: 'No bed booked yet?', noStaySub: 'Set an area above and the route starts and ends there.',
      plan1: 'Your day, end to end', planN: 'Your {n}-day plan',
      affNote: 'Partner links: you pay the same price and we may earn a small commission.',
      addPaid: 'Adding a pass-only place to the route needs a pass.'
    },
    ja: {
      kicker: 'お気に入りから', h: 'お気に入りを{N}日ルートに',
      sub: '日数を選ぶだけ。保存した場所をエリアでまとめ、近い順につなぎ、空港と宿も入ります。',
      tab1: '1日', tab3: '3日', tab7: '7日',
      lFrom: '到着空港', lTime: '時刻', lFlight: '便名（任意）', fPh: 'KE704',
      lTo: '出発空港', lOut: '時刻', lOutF: '便名（任意）',
      lStay: '泊まる場所', stayPh: 'ホテル名かエリア（明洞・弘大…）',
      any: '未設定', gen: 'ルートを作る', savedN: '{n}件保存', noSaved: 'まだお気に入りがありません',
      noSavedHint: 'フィードや近くのリストでハートを押してから戻ってください。ルートは自動で組みます。',
      goNearby: '109か所を見る →',
      dayN: '{n}日目', placesN: '{n}か所', arrive: '{p}に到着', toStay: '空港 → {s}',
      checkin: '{s}にチェックイン', luggageBefore: 'チェックイン前に荷物を預ける', luggageAfter: 'チェックアウト後に荷物を預ける',
      leave: '{s}を出発', back: '{s}へ戻る', checkout: '{s}をチェックアウト', toAirport: '{s} → {p}',
      free: '無料', passOnly: '保存した{n}か所はパス限定です（名前は非公開）。',
      places1: '1か所', moreAreas: 'パスでさらに広がります', startDay: '1日目はここから',
      excLabel: '近郊・他都市の日（任意）',
      wxCredit: 'Apple Weather', outfitCold: '夜は0℃以下。ロングパディング・手袋・カイロを。',
      freeDay: 'フリーの日（まだ保存がありません）', noRoom: 'すべての日が日帰りなので、お気に入りの日がありません。1つ解除するか、3日を選んでください。',
      outfitCool: '1〜10℃。厚手コート＋ニットで。室内は暖かいです。', outfitMild: '10℃以上。軽い上着で十分です。',
      outfitRain: ' 折りたたみ傘を。', outfitWind: ' 夜のスポットには防風の上着を。',
      wxWet: '雨予報。屋内の候補：{s}', wxWetPlain: '雨予報。屋内のスポットを混ぜておくと安心です。',
      excHint: '都市名を入力するか、下の候補を押してください。ほかの日はお気に入りのままです。', excPh: '例：水原、江陵…',
      excSokcho: '束草', excJeonju: '全州', excGyeongju: '慶州', excNami: '南怡島・DMZ',
      excCustomLbl: 'お出かけ', excTag: '日帰り', excFreeTime: '現地で自由に、帰りのバス・列車へ',
      excFrom: '{a}から', exGo: '{a} → {b}・{m}', exBack: '{b} → {a}・{m}',
      hotel: '宿', lastTrain: '終電はおおよそ23:30〜00:30です。', depart: '{p}・出発',
      flightN: '便名 {f}', bagsHotel: '{s}に荷物を預ける', bagsHotelSub: 'チェックアウトして荷物を預け、あとで取りに戻ります',
      otherCities: '{c}で保存した{n}か所は、3日・7日プランでKTXか短距離便でつなぎます。',
      trSeoulBusan: 'ソウル→釜山（KTX）', trSeoulBusanS: '約2時間40分・ソウル駅から20〜30分間隔',
      trBusanSeoul: '釜山→ソウル（KTX）', trSeoulJeju: 'ソウル→済州（金浦発）', trSeoulJejuS: '約1時間10分・国内線',
      trJejuSeoul: '済州→ソウル（金浦着）', trBusanJeju: '釜山→済州', trBusanJejuS: '空路で約1時間',
      trJejuBusan: '済州→釜山', bookKTX: 'KTX きっぷ · Trip.com', bookFlight: '航空券 · Trip.com',
      lockTitle: '2日目以降はパスで開きます', lockSub: '1日目は無料のまま。72時間パスで残りの日程・109か所・マップが開きます。',
      cta72: '72時間パスで開く · $4.99', cta7: '7日パスで開く · $6.99',
      ctaAll: 'パスの種類を見る', est: '移動 約{m}', mapLink: '地図 ↗',
      affEsim: '到着前にeSIM', affPickup: '空港送迎', affArex: 'AREX 券', affLuggage: '荷物預かり',
      affTickets: 'ソウルのチケット', affCreatrip: 'Creatrip ツアー', affHotels: 'この辺りのホテル',
      noFlight: 'フライト未定ですか？', noFlightSub: '1日目は今すぐ組めます。空港を入れると最初の行が埋まります。',
      noStay: '宿がまだですか？', noStaySub: '上でエリアを選ぶと、ルートがそこから始まり、そこへ戻ります。',
      plan1: '1日の流れ', planN: '{n}日プラン',
      affNote: '提携リンク：料金は同じで、当方に手数料が入ることがあります。',
      addPaid: 'パス限定の場所をルートに入れるにはパスが必要です。'
    },
    tw: {
      kicker: '從收藏出發', h: '把收藏排成 {N} 天路線',
      sub: '選天數就好。我們把收藏依區域分組、近的排在一起，再把機場與住宿放進去。',
      tab1: '1 天', tab3: '3 天', tab7: '7 天',
      lFrom: '抵達機場', lTime: '時間', lFlight: '航班（選填）', fPh: 'KE704',
      lTo: '離境機場', lOut: '時間', lOutF: '航班（選填）',
      lStay: '住哪裡', stayPh: '飯店名或區域（明洞、弘大…）',
      any: '未設定', gen: '排出我的路線', savedN: '已收藏 {n}', noSaved: '還沒有收藏',
      noSavedHint: '在動態或附近清單按愛心，再回來這裡，路線就會自動排出。',
      goNearby: '看 109 個地點 →',
      dayN: '第 {n} 天', placesN: '{n} 個地點', arrive: '抵達 {p}', toStay: '機場 → {s}',
      checkin: '{s} 入住', luggageBefore: '入住前先寄放行李', luggageAfter: '退房後寄放行李',
      leave: '離開 {s}', back: '回到 {s}', checkout: '{s} 退房', toAirport: '{s} → {p}',
      free: '免費', passOnly: '另有 {n} 個收藏是通行證限定（名稱不公開）。',
      places1: '1 個地點', moreAreas: '通行證可去更多區域', startDay: '第 1 天從這裡開始',
      excLabel: '近郊・其他城市日（選填）',
      wxCredit: 'Apple Weather', outfitCold: '夜間 0°C 以下：長版羽絨、手套、暖暖包。',
      freeDay: '自由日（收藏還沒有排到這天）', noRoom: '每天都排了一日遊，收藏就沒有自己的天了。取消一天，或選 3 天。',
      outfitCool: '1–10°C：厚外套加針織，室內很暖。', outfitMild: '10°C 以上：薄外套就夠。',
      outfitRain: ' 帶把折傘。', outfitWind: ' 夜晚行程加件防風外套。',
      wxWet: '有雨：室內備案 {s}', wxWetPlain: '有雨：行程裡留幾個室內點比較安心。',
      excHint: '直接輸入城市名，或按下面的建議。其他天仍排你的收藏。', excPh: '例：水原、江陵…',
      excSokcho: '束草', excJeonju: '全州', excGyeongju: '慶州', excNami: '南怡島・DMZ',
      excCustomLbl: '一日遊', excTag: '一日遊', excFreeTime: '在當地自由安排，再搭車回去',
      excFrom: '從{a}', exGo: '{a} → {b}・{m}', exBack: '{b} → {a}・{m}',
      hotel: '住宿', lastTrain: '末班車約 23:30–00:30。', depart: '{p}・出發',
      flightN: '航班 {f}', bagsHotel: '行李寄放在 {s}', bagsHotelSub: '退房後寄放行李，之後再回來拿',
      otherCities: '你在{c}收藏的 {n} 個地點，會在 3 天或 7 天行程用 KTX 或短程航班接上。',
      trSeoulBusan: '首爾 → 釜山（KTX）', trSeoulBusanS: '約 2 小時 40 分・首爾站每 20–30 分一班',
      trBusanSeoul: '釜山 → 首爾（KTX）', trSeoulJeju: '首爾 → 濟州（金浦出發）', trSeoulJejuS: '約 1 小時 10 分・國內線',
      trJejuSeoul: '濟州 → 首爾（抵金浦）', trBusanJeju: '釜山 → 濟州', trBusanJejuS: '飛行約 1 小時',
      trJejuBusan: '濟州 → 釜山', bookKTX: 'KTX 車票 · Trip.com', bookFlight: '機票 · Trip.com',
      lockTitle: '第 2 天起需要通行證', lockSub: '第 1 天維持免費。72 小時通行證可打開其餘行程、109 個地點與地圖。',
      cta72: '用 72 小時通行證打開 · $4.99', cta7: '用 7 天通行證打開 · $6.99',
      ctaAll: '看所有通行證', est: '移動約 {m}', mapLink: '地圖 ↗',
      affEsim: '出發前 eSIM', affPickup: '機場接送', affArex: 'AREX 車票', affLuggage: '行李寄放',
      affTickets: '首爾票券', affCreatrip: 'Creatrip 行程', affHotels: '這附近飯店',
      noFlight: '還沒訂機票？', noFlightSub: '第 1 天現在就能排；補上機場後，第一行會自動填好。',
      noStay: '還沒訂住宿？', noStaySub: '在上面選區域，路線就從那裡出發、回到那裡。',
      plan1: '一天的流程', planN: '{n} 天計畫',
      affNote: '合作連結：價格相同，我們可能取得少許佣金。',
      addPaid: '要把通行證限定地點排進路線，需要通行證。'
    },
    cn: {
      kicker: '从收藏出发', h: '把收藏排成 {N} 天路线',
      sub: '选天数就好。我们把收藏按区域分组、近的排在一起，再把机场和住宿放进去。',
      tab1: '1 天', tab3: '3 天', tab7: '7 天',
      lFrom: '抵达机场', lTime: '时间', lFlight: '航班（选填）', fPh: 'KE704',
      lTo: '离境机场', lOut: '时间', lOutF: '航班（选填）',
      lStay: '住哪里', stayPh: '酒店名或区域（明洞、弘大…）',
      any: '未设置', gen: '排出我的路线', savedN: '已收藏 {n}', noSaved: '还没有收藏',
      noSavedHint: '在动态或附近列表点爱心，再回来这里，路线会自动排出。',
      goNearby: '看 109 个地点 →',
      dayN: '第 {n} 天', placesN: '{n} 个地点', arrive: '抵达 {p}', toStay: '机场 → {s}',
      checkin: '{s} 入住', luggageBefore: '入住前先寄放行李', luggageAfter: '退房后寄放行李',
      leave: '离开 {s}', back: '回到 {s}', checkout: '{s} 退房', toAirport: '{s} → {p}',
      free: '免费', passOnly: '另有 {n} 个收藏是通行证限定（名称不公开）。',
      places1: '1 个地点', moreAreas: '通行证可去更多区域', startDay: '第 1 天从这里开始',
      excLabel: '近郊・其他城市日（选填）',
      wxCredit: 'Apple Weather', outfitCold: '夜间 0°C 以下：长款羽绒服、手套、暖宝宝。',
      freeDay: '自由日（收藏还没有排到这天）', noRoom: '每天都排了一日游，收藏就没有自己的天了。取消一天，或选 3 天。',
      outfitCool: '1–10°C：厚外套加针织，室内很暖。', outfitMild: '10°C 以上：薄外套就够。',
      outfitRain: ' 带把折叠伞。', outfitWind: ' 夜晚行程加件防风外套。',
      wxWet: '有雨：室内备选 {s}', wxWetPlain: '有雨：行程里留几个室内点更稳妥。',
      excHint: '直接输入城市名，或按下面的建议。其他天仍排你的收藏。', excPh: '例：水原、江陵…',
      excSokcho: '束草', excJeonju: '全州', excGyeongju: '庆州', excNami: '南怡岛・DMZ',
      excCustomLbl: '一日游', excTag: '一日游', excFreeTime: '在当地自由安排，再坐车回去',
      excFrom: '从{a}', exGo: '{a} → {b}・{m}', exBack: '{b} → {a}・{m}',
      hotel: '住宿', lastTrain: '末班车约 23:30–00:30。', depart: '{p}・出发',
      flightN: '航班 {f}', bagsHotel: '行李寄存在 {s}', bagsHotelSub: '退房后寄存行李，之后再回来拿',
      otherCities: '你在{c}收藏的 {n} 个地点，会在 3 天或 7 天行程用 KTX 或短程航班接上。',
      trSeoulBusan: '首尔 → 釜山（KTX）', trSeoulBusanS: '约 2 小时 40 分・首尔站每 20–30 分钟一班',
      trBusanSeoul: '釜山 → 首尔（KTX）', trSeoulJeju: '首尔 → 济州（金浦出发）', trSeoulJejuS: '约 1 小时 10 分・国内线',
      trJejuSeoul: '济州 → 首尔（抵金浦）', trBusanJeju: '釜山 → 济州', trBusanJejuS: '飞行约 1 小时',
      trJejuBusan: '济州 → 釜山', bookKTX: 'KTX 车票 · Trip.com', bookFlight: '机票 · Trip.com',
      lockTitle: '第 2 天起需要通行证', lockSub: '第 1 天保持免费。72 小时通行证可打开其余行程、109 个地点与地图。',
      cta72: '用 72 小时通行证打开 · $4.99', cta7: '用 7 天通行证打开 · $6.99',
      ctaAll: '看所有通行证', est: '移动约 {m}', mapLink: '地图 ↗',
      affEsim: '出发前 eSIM', affPickup: '机场接送', affArex: 'AREX 车票', affLuggage: '行李寄存',
      affTickets: '首尔票券', affCreatrip: 'Creatrip 行程', affHotels: '这附近酒店',
      noFlight: '还没订机票？', noFlightSub: '第 1 天现在就能排；补上机场后，第一行会自动填好。',
      noStay: '还没订住宿？', noStaySub: '在上面选区域，路线就从那里出发、回到那里。',
      plan1: '一天的流程', planN: '{n} 天计划',
      affNote: '合作链接：价格相同，我们可能获得少量佣金。',
      addPaid: '要把通行证限定地点排进路线，需要通行证。'
    },
    es: {
      kicker: 'Desde tus guardados', h: 'Tus guardados, en una ruta de {N} días',
      sub: 'Elige cuántos días. Agrupamos lo guardado por zona, juntamos lo que está cerca y añadimos el aeropuerto y tu cama.',
      tab1: '1 día', tab3: '3 días', tab7: '7 días',
      lFrom: 'Aterrizas en', lTime: 'Hora', lFlight: 'Vuelo (opcional)', fPh: 'KE704',
      lTo: 'Sales desde', lOut: 'Hora', lOutF: 'Vuelo (opcional)',
      lStay: 'Dónde duermes', stayPh: 'Hotel o zona (Myeongdong, Hongdae…)',
      any: 'Sin definir', gen: 'Crear mi ruta', savedN: '{n} guardados', noSaved: 'Aún no hay guardados',
      noSavedHint: 'Toca el corazón en el feed o en la lista de cerca y vuelve: la ruta se arma sola.',
      goNearby: 'Ver los 109 lugares →',
      dayN: 'Día {n}', placesN: '{n} lugares', arrive: 'Llegada a {p}', toStay: 'Aeropuerto → {s}',
      checkin: 'Check-in en {s}', luggageBefore: 'Maletas en recepción antes del check-in', luggageAfter: 'Maletas guardadas tras el check-out',
      leave: 'Sal de {s}', back: 'Vuelta a {s}', checkout: 'Check-out en {s}', toAirport: '{s} → {p}',
      free: 'Gratis', passOnly: 'Otros {n} guardados son solo con pase (los nombres siguen cerrados).',
      places1: '1 lugar', moreAreas: 'Más zonas con el pase', startDay: 'El día 1 empieza aquí',
      excLabel: 'Escapadas: dedica un día a otra ciudad (opcional)',
      wxCredit: 'Apple Weather', outfitCold: 'Bajo 0 °C de noche: abrigo largo, guantes y calentadores.',
      freeDay: 'Día libre: aún no hay nada guardado para él', noRoom: 'Todos los días son escapada, así que los guardados no tienen día. Quita una escapada o elige 3 días.',
      outfitCool: '1–10 °C: abrigo grueso sobre un jersey; dentro hace calor.', outfitMild: 'Más de 10 °C: basta una chaqueta ligera.',
      outfitRain: ' Paraguas plegable.', outfitWind: ' Cortavientos para las paradas de noche.',
      wxWet: 'Lluvia prevista: elige las paradas de interior: {s}', wxWetPlain: 'Lluvia prevista: deja algunas paradas de interior.',
      excHint: 'Escribe cualquier ciudad o toca una. Los demás días conservan tus guardados.', excPh: 'p. ej. Suwon, Gangneung…',
      excSokcho: 'Sokcho', excJeonju: 'Jeonju', excGyeongju: 'Gyeongju', excNami: 'Nami · DMZ',
      excCustomLbl: 'una escapada', excTag: 'escapada', excFreeTime: 'tu día allí y la vuelta en bus o tren',
      excFrom: 'desde {a}', exGo: '{a} → {b} · {m}', exBack: '{b} → {a} · {m}',
      hotel: 'tu hotel', lastTrain: 'Los últimos trenes salen hacia las 23:30–00:30.', depart: '{p} · salida',
      flightN: 'vuelo {f}', bagsHotel: 'Deja las maletas en {s}', bagsHotelSub: 'Check-out, maletas guardadas y vuelta a por ellas',
      otherCities: 'Los {n} lugares guardados en {c} siguen en el plan de 3 o 7 días, en KTX o un vuelo corto.',
      trSeoulBusan: 'Seúl → Busán en KTX', trSeoulBusanS: 'unas 2 h 40 min · cada 20–30 min desde Seúl',
      trBusanSeoul: 'Busán → Seúl en KTX', trSeoulJeju: 'Seúl → Jeju, desde Gimpo', trSeoulJejuS: 'unas 1 h 10 min · vuelo doméstico',
      trJejuSeoul: 'Jeju → Seúl, a Gimpo', trBusanJeju: 'Busán → Jeju', trBusanJejuS: 'unas 1 h en avión',
      trJejuBusan: 'Jeju → Busán', bookKTX: 'Billetes KTX · Trip.com', bookFlight: 'Vuelos · Trip.com',
      lockTitle: 'Del día 2 en adelante hace falta el pase', lockSub: 'El día 1 sigue gratis. El pase de 72 horas abre el resto, los 109 lugares y el mapa.',
      cta72: 'Abrir con el pase de 72 h · $4,99', cta7: 'Abrir con el pase de 7 días · $6,99',
      ctaAll: 'Ver todos los pases', est: 'unos {m} de camino', mapLink: 'Mapa ↗',
      affEsim: 'eSIM antes de aterrizar', affPickup: 'Recogida en el aeropuerto', affArex: 'Billete AREX', affLuggage: 'Consigna',
      affTickets: 'Entradas de Seúl', affCreatrip: 'Tours en Creatrip', affHotels: 'Hoteles cerca de estas paradas',
      noFlight: '¿Aún sin vuelo?', noFlightSub: 'El día 1 se puede armar ya; cuando pongas el aeropuerto, la primera línea se rellena.',
      noStay: '¿Aún sin cama?', noStaySub: 'Elige una zona arriba y la ruta empieza y termina allí.',
      plan1: 'Tu día, de principio a fin', planN: 'Tu plan de {n} días',
      affNote: 'Enlaces de socio: pagas lo mismo y podemos recibir una pequeña comisión.',
      addPaid: 'Para meter un lugar solo con pase en la ruta hace falta el pase.'
    }
  };

  var lang = 'en';
  function readLang() {
    var a = (document.documentElement.lang || 'en').toLowerCase();
    return a.indexOf('ja') === 0 ? 'ja'
      : a.indexOf('zh-hant') === 0 ? 'tw'
      : a.indexOf('zh') === 0 ? 'cn'
      : a.indexOf('es') === 0 ? 'es' : 'en';
  }
  function t(k, o) {
    var s = (L[lang] && L[lang][k]) || L.en[k] || '';
    if (o) s = s.replace(/\{(\w+)\}/g, function (m, x) { return o[x] != null ? o[x] : m; });
    return s;
  }
  /* 2026-12-28: the saved-list link follows the page language (it was always the
     English /hub/nearby/?saved=1 on the ja/tw/es day-route pages). */
  function savedNearbyHref() {
    if (lang === 'ja') return '/hub/nearby/ja/?saved=1';
    if (lang === 'tw') return '/hub/nearby/tw/?saved=1';
    if (lang === 'es') return '/hub/nearby/es/?saved=1';
    if (lang === 'cn') return 'https://cn.koreatravelbible.com/hub/nearby/cn/?saved=1';
    return '/hub/nearby/?saved=1';
  }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }

  /* ---------------------------------------------------------------- data */
  var SPOTS = null, BYNO = {}, FREE = {}, GRP = {}, ready = false, WX = null;
  function kstToday() {
    try { return new Date(Date.now() + 9 * 3600 * 1000).toISOString().slice(0, 10); } catch (e) { return ''; }
  }
  function load() {
    var v = (window.KTB_ROUTE && window.KTB_ROUTE.v) || '1';
    var a = fetch('/hub/data/spots.json?v=' + v).then(function (r) { return r.json(); });
    /* 2026-12-14: the split public file (9 full + 100 area-only) is no longer read.
       Every place is free, so the route builder uses the one index for all 109. */
    var b = Promise.resolve(null);
    Promise.all([a, b]).then(function (res) {
      var d = res[0] || {}, pub = res[1];
      GRP = { ja: (d.groupsJa || {}), tw: (d.groupsZh || {}), cn: (d.groupsCn || {}) };
      SPOTS = (d.spots || []).map(function (s) {
        return { no: s.no, city: s.city, area: s.area, grp: s.grp, cat: s.cat, en: s.en, cn: s.cn, zh: s.zh,
          ja: s.ja, kr: s.kr, lat: s.lat, lng: s.lng, naver: s.naver, google: s.google, rain: s.rain ? 1 : 0, night: s.night ? 1 : 0 };
      });
      SPOTS.forEach(function (s) { BYNO[s.no] = s; });
      FREE = {};
      SPOTS.forEach(function (s) { FREE[s.no] = 1; });
      ready = true;
      paint();
    }).catch(function () { ready = true; paint(); });
    /* #101393·#101413: the same Apple Weather block the home banner draws, per city */
    fetch('/hub/data/today-alerts.json?d=' + kstToday())
      .then(function (r) { return r.json(); })
      .then(function (d) { WX = (d && d.weather) || null; paint(); })
      .catch(function () {});
  }

  /* ---------------------------------------------------------------- state */
  var S = { days: 3, from: 'ICN1', fromT: '', fromF: '', to: 'ICN1', toT: '', toF: '', stay: '', exc: {}, excu: {} };
  function loadState() {
    try {
      var o = JSON.parse(localStorage.getItem(STORE) || 'null');
      if (o && typeof o === 'object') for (var k in S) if (o[k] != null) S[k] = o[k];
    } catch (e) {}
    var q = location.search;
    var md = (q.match(/[?&]days=(1|3|7)\b/) || [])[1];
    if (md) S.days = Number(md);
    if (!/^(1|3|7)$/.test(String(S.days))) S.days = 3;
  }
  function saveState() { try { localStorage.setItem(STORE, JSON.stringify(S)); } catch (e) {} }
  function favs() {
    try {
      var a = JSON.parse(localStorage.getItem(FAV) || '[]');
      return Array.isArray(a) ? a.map(Number).filter(function (n) { return !isNaN(n); }) : [];
    } catch (e) { return []; }
  }
  function hasPass() {
    try {
      if (localStorage.getItem('ktb_pass_token')) return true;
      var m = JSON.parse(localStorage.getItem('ktb_pass_mock') || 'null');
      if (m && /^(active|expiring|lifetime|purchased)$/.test(m.state || '')) return true;
    } catch (e) {}
    return false;
  }
  /* #101345: the demand signal. A test load (?qa=1, or a harness flag) must never
     reach GA4, or the numbers that decide where travellers actually go get polluted. */
  function track(name, params) {
    try {
      if (/[?&]qa=1(?:&|$)/.test(location.search)) return;
      if (window.__KTB_QA_BLOCKED || window.KTB_QA) return;
      if (typeof window.gtag === 'function') window.gtag('event', name, params || {});
    } catch (e) {}
  }
  function checkout(tier) {
    var c = (window.KTB_PASS && window.KTB_PASS.checkoutUrls) || {};
    return c[tier] || '';
  }

  /* ---------------------------------------------------------------- geo */
  function km(a, b) {
    var R = 6371, dLat = (b.lat - a.lat) * Math.PI / 180, dLng = (b.lng - a.lng) * Math.PI / 180;
    var s1 = Math.sin(dLat / 2), s2 = Math.sin(dLng / 2);
    var h = s1 * s1 + Math.cos(a.lat * Math.PI / 180) * Math.cos(b.lat * Math.PI / 180) * s2 * s2;
    return 2 * R * Math.asin(Math.sqrt(h));
  }
  function minutes(d) { return d <= 0.9 ? Math.max(6, Math.round(d * 13)) : Math.round(9 + d * 2.7); }
  function mm(v) {
    var h = Math.floor(v / 60), m = v % 60;
    return (h < 10 ? '0' : '') + h + ':' + (m < 10 ? '0' : '') + m;
  }
  function dur(m) {
    var h = Math.floor(m / 60), r = m % 60;
    if (lang === 'en' || lang === 'es') return (h ? h + ' h ' : '') + r + ' min';
    return (h ? h + '時間' : '') + r + '分';
  }
  function toMin(s) {
    var m = /^(\d{1,2}):(\d{2})$/.exec((s || '').trim());
    if (!m) return null;
    var h = Number(m[1]), mi = Number(m[2]);
    if (h > 23 || mi > 59) return null;
    return h * 60 + mi;
  }
  function name(s) {
    if (!s) return '';
    if (lang === 'ja') return s.ja || s.en;
    if (lang === 'tw') return s.zh || s.cn || s.en;
    if (lang === 'cn') return s.cn || s.en;
    return s.en;
  }
  function grpName(g) {
    var m = GRP[lang] && GRP[lang][g.city || 'Seoul'];
    return (m && m[g.grp]) || g.grp;
  }
  function spotGrp(s) {
    var m = GRP[lang] && GRP[lang][s.city || 'Seoul'];
    return (m && m[s.grp]) || s.grp || s.area || '';
  }

  /* ---------------------------------------------------------------- plan */
  function groups(spots) {
    var m = {}, out = [];
    spots.forEach(function (s) {
      var k = (s.city || '') + '|' + (s.grp || s.area || '');
      if (!m[k]) { m[k] = { key: k, grp: s.grp || s.area || '', city: s.city, seoul: s.city === 'Seoul', spots: [], lat: 0, lng: 0 }; out.push(m[k]); }
      m[k].spots.push(s);
      m[k].lat += s.lat; m[k].lng += s.lng;
    });
    out.forEach(function (g) { g.lat /= g.spots.length; g.lng /= g.spots.length; });
    return out;
  }
  function orderGroups(gs, start) {
    var left = gs.slice(), path = [], cur = start;
    while (left.length) {
      var bi = 0, bd = Infinity;
      for (var i = 0; i < left.length; i++) {
        var d = cur ? km(cur, left[i]) : (left[i].seoul ? 0 : 9999);
        if (d < bd) { bd = d; bi = i; }
      }
      var g = left.splice(bi, 1)[0];
      path.push(g); cur = g;
    }
    return path;
  }
  function split(gpath, days) {
    var total = gpath.reduce(function (n, g) { return n + g.spots.length; }, 0);
    var per = Math.max(1, Math.ceil(total / days));
    var out = [], cur = [], n = 0;
    gpath.forEach(function (g) {
      if (out.length < days - 1 && n + g.spots.length > per && cur.length) { out.push(cur); cur = []; n = 0; }
      cur.push(g); n += g.spots.length;
    });
    if (cur.length) out.push(cur);
    while (out.length < days && gpath.length) out.push([]);
    return out;
  }
  function orderSpots(list, start) {
    var left = list.slice(), path = [], cur = start;
    while (left.length) {
      var bi = 0, bd = Infinity;
      for (var i = 0; i < left.length; i++) {
        var d = cur ? km(cur, left[i]) : i;
        if (d < bd) { bd = d; bi = i; }
      }
      var s = left.splice(bi, 1)[0];
      path.push(s); cur = s;
    }
    return path;
  }

  var AIR = {
    ICN1: { p: 'Incheon T1', ic: '✈️', icn: 1 },
    ICN2: { p: 'Incheon T2', ic: '✈️', icn: 1 },
    GMP: { p: 'Gimpo', ic: '✈️', icn: 0 }
  };
  /* P2-4 (2026-12-15): these three names were hard-coded Korean for every language
     that was not English, so a Japanese or Spanish reader picked 인천 T1 in a
     Japanese or Spanish screen. Incheon and Gimpo stay as they are written in
     Latin script in English and Spanish, and the Chinese and Japanese pages use
     the local spellings. */
  var AIRNAME = {
    en: { ICN1: 'Incheon T1', ICN2: 'Incheon T2', GMP: 'Gimpo' },
    ja: { ICN1: '仁川 T1', ICN2: '仁川 T2', GMP: '金浦' },
    tw: { ICN1: '仁川 T1', ICN2: '仁川 T2', GMP: '金浦' },
    cn: { ICN1: '仁川 T1', ICN2: '仁川 T2', GMP: '金浦' },
    es: { ICN1: 'Incheon T1', ICN2: 'Incheon T2', GMP: 'Gimpo' }
  };
  function airName(k) {
    var m = AIRNAME[lang] || AIRNAME.en;
    return m[k] || (AIR[k] || {}).p || '';
  }
  function transferTip(from, startMin, stay) {
    var g = (stay || '').toLowerCase();
    if (from === 'GMP') return { ic: '🚇', m: 40, txt: lang === 'en' ? 'Subway line 5 or 9 into the city, one T-money tap' : (lang === 'ja' ? '地下鉄5号線か9号線で市内へ、T-moneyで1回' : (lang === 'es' ? 'Metro línea 5 o 9 al centro, un pago con T-money' : '地铁5号线或9号线进城，T-money 刷一次')) };
    if (startMin != null && (startMin >= 22 * 60 + 30 || startMin < 4 * 60)) return { ic: '🌙', m: 75, txt: lang === 'en' ? 'After the last AREX: night bus N6002 / N6701, or a taxi' : 'Last train gone: night bus or taxi' };
    if (/hongdae|hongik|yeonnam|mapo|sinchon/.test(g)) return { ic: '🚆', m: 58, txt: lang === 'en' ? 'AREX all-stop to Hongik Univ. — no transfer, the cheapest way' : 'AREX 普通列车到弘大入口，免换乘最省' };
    if (/myeongdong|seoul station|jung|namdaemun|jongno|gwanghwamun|euljiro|insadong|bukchon/.test(g)) return { ic: '🚆', m: (from === 'ICN2' ? 51 : 43) + 15, txt: lang === 'en' ? 'AREX Express to Seoul Station (43–51 min), then a short taxi or subway ride' : 'AREX 直达到首尔站，再换短程出租车/地铁' };
    return { ic: '🚆', m: 70, txt: lang === 'en' ? 'AREX Express to Seoul Station, then subway or a taxi to the door' : 'AREX 直达到首尔站，再换地铁或出租车到门口' };
  }

  /* ---------------------------------------------------------------- render */
  function affRow(list) {
    if (!list || !list.length) return '';
    return '<div class="kdp-aff">' + list.map(function (a) {
      return '<a href="' + esc(a.u) + '" target="_blank" rel="noopener sponsored" data-ktb-partner="' + esc(a.p || '') + '">' + esc(a.l) + ' ↗</a>';
    }).join('') + '</div>';
  }
  function stepHTML(st) {
    return '<li class="kdp-step"><span class="kdp-t">' + esc(st.t || '') + '</span>' +
      '<span class="kdp-ic" aria-hidden="true">' + st.ic + '</span>' +
      '<div class="kdp-b"><b>' + st.ti + '</b>' + (st.sub ? '<small>' + st.sub + '</small>' : '') +
      (st.link ? '<a class="kdp-map" href="' + esc(st.link) + '" target="_blank" rel="noopener">' + esc(t('mapLink')) + '</a>' : '') +
      affRow(st.aff) + '</div></li>';
  }
  function spotStep(s, time, travel) {
    var aff = [];
    if (TICKET_SPOTS[s.no]) {
      aff.push({ l: 'N Seoul Tower · Klook', u: AFF.towerKlook, p: 'klook' });
      aff.push({ l: 'N Seoul Tower · KKday', u: AFF.towerKkday, p: 'kkday' });
    } else if (SEOUL_TICKETS[s.no]) {
      aff.push({ l: t('affTickets') + ' · Trip.com', u: AFF.todo, p: 'trip' });
      aff.push({ l: t('affCreatrip'), u: creatrip(), p: 'creatrip' });
    }
    var sub = '#' + esc(spotGrp(s)) + (travel ? ' · ' + esc(t('est', { m: dur(travel) })) : '') +
      '';
    return stepHTML({ t: mm(time), ic: '📍', ti: esc(name(s)), sub: sub, link: s.naver || s.google, aff: aff });
  }

  /* city names are proper nouns; only the CJK editions need their own spelling */
  var CITY = {
    Seoul: { ja: 'ソウル', tw: '首爾', cn: '首尔', es: 'Seúl' },
    Busan: { ja: '釜山', tw: '釜山', cn: '釜山', es: 'Busán' },
    Jeju: { ja: '済州', tw: '濟州', cn: '济州', es: 'Jeju' }
  };
  function cityName(c) { return (CITY[c] && CITY[c][lang]) || c; }
  var CITY_RANK = { Seoul: 0, Busan: 1, Jeju: 2 };
  /* between-city legs — fares and times from the operators' own 2026 pages */
  function transfer(fromCity, toCity) {
    var key = fromCity + '>' + toCity;
    var t2 = {
      'Seoul>Busan': { ic: '🚄', ti: t('trSeoulBusan'), sub: t('trSeoulBusanS'), aff: [{ l: t('bookKTX'), u: AFF.ktx, p: 'trip' }], m: 160 },
      'Busan>Seoul': { ic: '🚄', ti: t('trBusanSeoul'), sub: t('trSeoulBusanS'), aff: [{ l: t('bookKTX'), u: AFF.ktxSeoul, p: 'trip' }], m: 160 },
      'Seoul>Jeju': { ic: '✈️', ti: t('trSeoulJeju'), sub: t('trSeoulJejuS'), aff: [{ l: t('bookFlight'), u: AFF.flights, p: 'trip' }], m: 70 },
      'Jeju>Seoul': { ic: '✈️', ti: t('trJejuSeoul'), sub: t('trSeoulJejuS'), aff: [{ l: t('bookFlight'), u: AFF.flights, p: 'trip' }], m: 70 },
      'Busan>Jeju': { ic: '✈️', ti: t('trBusanJeju'), sub: t('trBusanJejuS'), aff: [{ l: t('bookFlight'), u: AFF.flights, p: 'trip' }], m: 60 },
      'Jeju>Busan': { ic: '✈️', ti: t('trJejuBusan'), sub: t('trBusanJejuS'), aff: [{ l: t('bookFlight'), u: AFF.flights, p: 'trip' }], m: 60 }
    };
    return t2[key] || { ic: '🚄', ti: cityName(fromCity) + ' → ' + cityName(toCity), sub: '', aff: [] };
  }

  /* ---- #101329: a day can be given to a day trip instead of the saved places ----
     Only the four places the client named, plus free text. The transport times are the
     operators' published ones; the tour buttons go to the general Seoul tours pages that
     the site already links (no product URL is invented for a specific DMZ/Nami product). */
  var EXC = {
    sokcho: { ic: '🚌', nm: { en: 'Sokcho', ja: '束草', tw: '束草', cn: '束草', es: 'Sokcho' },
      dur: { en: 'express bus, about 2 h 20 min', ja: '高速バス約2時間20分', tw: '高速巴士約 2 小時 20 分', cn: '高速大巴约 2 小时 20 分', es: 'autobús exprés, unas 2 h 20 min' }, m: 140 },
    jeonju: { ic: '🚄', nm: { en: 'Jeonju', ja: '全州', tw: '全州', cn: '全州', es: 'Jeonju' },
      dur: { en: 'KTX, about 1 h 40 min', ja: 'KTX約1時間40分', tw: 'KTX 約 1 小時 40 分', cn: 'KTX 约 1 小时 40 分', es: 'KTX, unas 1 h 40 min' }, m: 100 },
    gyeongju: { ic: '🚄', nm: { en: 'Gyeongju', ja: '慶州', tw: '慶州', cn: '庆州', es: 'Gyeongju' },
      dur: { en: 'KTX, about 2 h 20 min', ja: 'KTX約2時間20分', tw: 'KTX 約 2 小時 20 分', cn: 'KTX 约 2 小时 20 分', es: 'KTX, unas 2 h 20 min' }, m: 140 },
    nami: { ic: '🌲', nm: { en: 'Nami Island & the DMZ', ja: '南怡島・DMZ', tw: '南怡島・DMZ', cn: '南怡岛・DMZ', es: 'Nami y la DMZ' },
      dur: { en: 'guided coach, 9–10 hours', ja: 'ガイド付きバス 9〜10時間', tw: '導覽巴士 9–10 小時', cn: '导游大巴 9–10 小时', es: 'autobús guiado, 9–10 h' }, m: 0 }
  };
  function excName(code, day) {
    if (code === 'custom') return (S.excu && S.excu[day]) || t('excCustomLbl');
    var e = EXC[code];
    return e ? (e.nm[lang] || e.nm.en) : code;
  }
  function excDur(code) {
    var e = EXC[code];
    return e ? (e.dur[lang] || e.dur.en) : t('excCustomLbl');
  }

  /* #101393·#101413 — the plan's own weather line, from the block the home banner
     already draws. A block whose date is not today is not drawn (a frozen
     temperature would read as current), and Apple's attribution sits right under it. */
  function wxBand(usedCities, allSpots) {
    var w = WX && WX.cities;
    if (!w) return '';
    var today = kstToday(), parts = [], lows = [], wet = false, wetName = '';
    usedCities.forEach(function (c) {
      var x = w[c];
      if (!x || x.date !== today) return;
      parts.push('<span class="kdp-wxc">' + (x.icon || '') + ' ' + esc(cityName(c)) + ' <b>' + x.high + '°</b>/' + x.low + '°</span>');
      lows.push(x.low);
      var cond = (x.condition || '').toLowerCase();
      if (/rain|drizzle|snow|shower|thunder/.test(cond) || Number(x.rain) >= 60) wet = true;
    });
    if (!parts.length) return '';
    var low = Math.min.apply(null, lows);
    var line = low <= 0 ? t('outfitCold') : (low <= 10 ? t('outfitCool') : t('outfitMild'));
    if (wet) line += t('outfitRain');
    if (allSpots.some(function (x) { return x.night; })) line += t('outfitWind');
    var tip = '';
    if (wet) {
      var pick = allSpots.filter(function (x) { return x.rain; })[0];
      if (pick) wetName = name(pick);
      tip = '<span class="kdp-wxw">☔ ' + esc(wetName ? t('wxWet', { s: wetName }) : t('wxWetPlain')) + '</span>';
    }
    return '<div class="kdp-wx"><div class="kdp-wxl">' + parts.join('') +
      '<a class="kdp-wxa" href="https://developer.apple.com/weatherkit/data-source-attribution/" target="_blank" rel="noopener">' + esc(t('wxCredit')) + '</a></div>' +
      '<p class="kdp-wxo">🧥 ' + esc(line.trim()) + '</p>' + (tip ? '<p class="kdp-wxp">' + tip + '</p>' : '') + '</div>';
  }

  function build() {
    var saved = favs().filter(function (n) { return BYNO[n]; });
    var pass = true; /* 2026-12-14 P1: every place and every day is free */
    var freeSpots = saved.filter(function (n) { return FREE[n]; }).map(function (n) { return BYNO[n]; });
    var paidSpots = saved.filter(function (n) { return !FREE[n]; }).map(function (n) { return BYNO[n]; });
    var shown = pass ? freeSpots.concat(paidSpots) : freeSpots;
    var stay = (S.stay || '').trim();
    var days = S.days;
    var out = [];

    if (!shown.length) {
      out.push('<p class="kdp-empty">' + esc(t('noSaved')) + '</p><p class="kdp-hint">' + esc(t('noSavedHint')) + '</p>' +
        '<a class="kdp-cta ghost" href="' + savedNearbyHref() + '">' + esc(t('goNearby')) + '</a>');
      if (paidSpots.length && !pass) out.push('<p class="kdp-note">🔒 ' + esc(t('passOnly', { n: paidSpots.length })) + '</p>');
      return out.join('');
    }

    /* ---- #101310: a city is never split across the same day ---- */
    var byCity = {}, cities = [];
    shown.forEach(function (s) {
      var c = s.city || 'Seoul';
      if (!byCity[c]) { byCity[c] = []; cities.push(c); }
      byCity[c].push(s);
    });
    cities.sort(function (a, b) {
      var d = byCity[b].length - byCity[a].length;
      return d || ((CITY_RANK[a] || 9) - (CITY_RANK[b] || 9));
    });
    var mainCity = cities[0], others = cities.slice(1);
    function anchorIn(list) {
      if (!stay) return null;
      var gl = stay.toLowerCase(), hit = null;
      list.forEach(function (g) { if (!hit && gl.indexOf(g.grp.toLowerCase().split(' ')[0]) > -1) hit = g; });
      return hit;
    }

    /* ---- which city runs on which day ---- */
    var excOf = {};
    for (var ed = 1; ed <= days; ed++) {
      var ek = (S.exc && S.exc[ed]) || '';
      if (ek) excOf[ed] = ek;
    }
    var slots = [];
    for (var sd = 1; sd <= days; sd++) if (!excOf[sd]) slots.push(sd);
    var avail = slots.length;

    var cityDays = [];
    if (!pass) {
      cityDays.push({ city: mainCity, groups: orderGroups(groups(byCity[mainCity]), anchorIn(groups(byCity[mainCity]))) });
    } else if (avail <= 1) {
      var all = [];
      cities.forEach(function (c) { all = all.concat(orderGroups(groups(byCity[c]), anchorIn(groups(byCity[c])))); });
      cityDays.push({ city: cities.length === 1 ? cities[0] : null, groups: all });
    } else {
      var alloc = {}, used = 0;
      cities.forEach(function (c) { alloc[c] = 1; used++; });
      while (used < avail) {
        var best = cities[0], ratio = -1;
        cities.forEach(function (c) { var r = byCity[c].length / alloc[c]; if (r > ratio) { ratio = r; best = c; } });
        alloc[best]++; used++;
      }
      cities.forEach(function (c) {
        var gl = orderGroups(groups(byCity[c]), anchorIn(groups(byCity[c])));
        var chunks = alloc[c] === 1 ? [gl] : split(gl, alloc[c]);
        chunks.forEach(function (ch) { cityDays.push({ city: c, groups: ch }); });
      });
    }
    /* lay the city blocks on the free days, in order; anything left over joins the last */
    if (cityDays.length > avail && avail > 0) {
      var tail = cityDays.slice(avail - 1), gs2 = [];
      tail.forEach(function (x) { gs2 = gs2.concat(x.groups); });
      cityDays = cityDays.slice(0, avail - 1).concat([{ city: tail[0].city, groups: gs2 }]);
    }
    var dayPlan = [], ci = 0;
    for (var dd = 1; dd <= days; dd++) {
      if (excOf[dd]) { dayPlan.push({ day: dd, exc: excOf[dd] }); continue; }
      var blk = cityDays[ci++] || null;
      dayPlan.push({ day: dd, city: blk ? blk.city : null, groups: blk ? blk.groups : [] });
    }
    var multi = cities.length > 1;

    var from = S.from, to = S.to;
    var fromT = toMin(S.fromT), toT = toMin(S.toT);
    var usedCities = [];
    [mainCity].concat(others).forEach(function (c) { if (usedCities.indexOf(c) < 0 && byCity[c]) usedCities.push(c); });
    var band = wxBand(usedCities, shown);
    var day1Start = 10 * 60;
    if (fromT != null) {
      var tip0 = transferTip(from, fromT, stay);
      day1Start = Math.min(21 * 60, fromT + tip0.m + 45);
    }
    function count(n) { return t(n === 1 ? 'places1' : 'placesN', { n: n }); }
    function step(steps, o) { steps.push(stepHTML(o)); }

    /* without a pass the first day that carries free places is the free one */
    var freeIdx = -1;
    if (!pass) dayPlan.forEach(function (d, i) { if (freeIdx < 0 && !d.exc && d.groups && d.groups.length) freeIdx = i; });

    if (band) out.push(band);

    dayPlan.forEach(function (day, di) {
      var isFirst = di === 0, isLast = di === dayPlan.length - 1;
      var lastDay = isLast && toT != null;
      var lock = !pass && !day.exc && di > freeIdx;
      var city = day.city;

      if (day.exc) {
        /* the day trip is never behind the pass: it is a plan, not the paid list */
        var xs = [], xt = 7 * 60 + 30;
        var ex = EXC[day.exc] || { ic: '🧭', m: 0 };
        var xn = excName(day.exc, di + 1);
        var base = stay || cityName(mainCity);
        step(xs, {
          t: mm(xt), ic: ex.ic,
          ti: esc(t('exGo', { a: cityName(mainCity), b: xn, m: excDur(day.exc) })),
          sub: esc(t('excFrom', { a: cityName(mainCity) })),
          aff: [{ l: t('affTickets') + ' · Trip.com', u: AFF.todo, p: 'trip' }, { l: t('affCreatrip'), u: creatrip(), p: 'creatrip' }]
        });
        if (day.exc === 'nami') {
          step(xs, { t: '18:30', ic: '🚌', ti: esc(t('exBack', { b: xn, a: cityName(mainCity) })), sub: esc(excDur(day.exc)) });
        } else {
          step(xs, { t: mm(xt + ex.m), ic: '📍', ti: esc(xn), sub: esc(t('excFreeTime')) });
          step(xs, { t: mm(xt + ex.m + 300), ic: ex.ic, ti: esc(t('exBack', { b: xn, a: cityName(mainCity) })), sub: esc(excDur(day.exc)) });
        }
        if (stay) step(xs, { t: '21:00', ic: '🏨', ti: esc(t('back', { s: stay })), sub: '' });
        out.push('<section class="kdp-day kdp-day--exc"><div class="kdp-dh"><span class="kdp-dn">' + esc(t('dayN', { n: di + 1 })) + '</span>' +
          '<b>' + esc(xn) + '</b><span class="kdp-dc">' + esc(t('excTag')) + '</span></div>' +
          '<ol class="kdp-tl">' + xs.join('') + '</ol></section>');
        return;
      }
      var dlist = day.groups || [];
      var dspots = [];
      dlist.forEach(function (g) { dspots = dspots.concat(g.spots); });
      dspots = orderSpots(dspots, dlist[0] || null);
      var areas = dlist.length ? dlist.map(grpName).join(' · ') : (pass ? t('freeDay') : t('moreAreas'));
      var area = (city && (multi || city !== 'Seoul')) ? cityName(city) + ' · ' + areas : areas;
      var prevCity = null;
      for (var bk = di - 1; bk >= 0; bk--) { if (dayPlan[bk].city) { prevCity = dayPlan[bk].city; break; } }
      var hop = city && prevCity && prevCity !== city ? transfer(prevCity, city) : null;

      if (lock) {
        /* the pass boundary: area and count only, never the name of a paid place */
        var cta = days === 7 ? { l: t('cta7'), u: checkout('7d') } : { l: t('cta72'), u: checkout('72h') };
        out.push('<section class="kdp-day locked"><div class="kdp-dh"><span class="kdp-dn">' + esc(t('dayN', { n: di + 1 })) + '</span>' +
          '<b>' + esc(area) + '</b>' + (dspots.length ? '<span class="kdp-dc">' + esc(count(dspots.length)) + '</span>' : '') + '</div>' +
          '<p class="kdp-lockh">🔒 ' + esc(t('lockTitle', { n: days })) + '</p>' +
          '<p class="kdp-lockp">' + esc(t('lockSub')) + '</p>' +
          (cta.u ? '<a class="kdp-cta" data-ktb-placement="dayplan" href="' + esc(cta.u) + '" target="_blank" rel="noopener">' + esc(cta.l) + '</a>' : '') +
          '<a class="kdp-cta ghost" href="/#free-guides">' + esc(t('ctaAll')) + '</a></section>');
        return;
      }

      var steps = [];
      var tm = isFirst ? day1Start : (hop ? 8 * 60 + 30 : 9 * 60 + 30);
      var hotel = stay || t('hotel');

      if (hop) {
        /* the city changes on this day: the leg comes before anything else */
        step(steps, { t: mm(tm), ic: hop.ic, ti: esc(hop.ti), sub: esc(hop.sub), aff: hop.aff });
        tm += hop.m + 40;
      }

      if (isFirst) {
        var tip1 = transferTip(from, fromT, stay);
        if (fromT != null) {
          var fl = (S.fromF || '').trim();
          step(steps, {
            t: mm(fromT), ic: '✈️',
            ti: (fl ? '<span class="kdp-fl">' + esc(fl) + '</span> ' : '') + esc(t('arrive', { p: airName(from) })),
            sub: esc(airName(from)) + (fl ? '' : ''),
            aff: [
              { l: t('affEsim'), u: AFF.esim, p: 'airalo' },
              { l: t('affPickup'), u: AFF.pickup, p: 'welcome-pickups' },
              { l: t('affArex'), u: AFF.arex, p: 'klook' }
            ]
          });
          step(steps, {
            t: mm(fromT + 20), ic: tip1.ic,
            ti: esc(t('toStay', { s: hotel })),
            sub: esc(tip1.txt) + ' · ' + esc(t('est', { m: dur(tip1.m) }))
          });
          tm = fromT + tip1.m + 20;
        } else {
          step(steps, {
            t: mm(tm), ic: '🏨',
            ti: esc(stay ? t('leave', { s: stay }) : t('startDay')),
            sub: esc(t('noFlightSub'))
          });
        }
        if (stay) {
          var early = fromT != null && fromT < 15 * 60;
          step(steps, {
            t: mm(Math.min(21 * 60, tm + 10)), ic: '🏨',
            ti: esc(t('checkin', { s: stay })),
            sub: early ? esc(t('luggageBefore')) : '',
            aff: early ? [{ l: t('affLuggage'), u: AFF.luggage, p: 'radical-storage' }] : []
          });
          tm = Math.min(21 * 60, tm + 55);
        }
      } else {
        step(steps, {
          t: mm(tm), ic: '📦',
          ti: esc(hop ? t('bagsHotel', { s: hotel }) : (stay ? t('leave', { s: stay }) : t('dayN', { n: di + 1 }))),
          sub: esc(hop ? t('bagsHotelSub') : area),
          aff: hop ? [{ l: t('affLuggage'), u: AFF.luggage, p: 'radical-storage' }] : []
        });
        tm += 20;
      }

      var prev = null;
      dspots.forEach(function (s) {
        var tr = prev ? minutes(km(prev, s)) : 0;
        tm += tr + (prev ? 0 : 10);
        if (tm > 22 * 60) tm = 22 * 60;
        steps.push(spotStep(s, tm, tr));
        tm += 65;
        prev = s;
      });

      if (lastDay) {
        var leaveAt = Math.min(Math.max(tm + 30, toT - (to === 'GMP' ? 100 : 170)), toT - 60);
        step(steps, {
          t: mm(leaveAt), ic: '🧳',
          ti: esc(t('checkout', { s: hotel })),
          sub: esc(t('luggageAfter')),
          aff: [{ l: t('affLuggage'), u: AFF.luggage, p: 'radical-storage' }]
        });
        var ftip = transferTip(to, null, stay);
        step(steps, {
          t: mm(toT - (to === 'GMP' ? 95 : 165)), ic: '🚆',
          ti: esc(t('toAirport', { s: stay || hotel, p: airName(to) })),
          sub: esc(ftip.txt) + ' · ' + esc(t('est', { m: dur(ftip.m) })),
          aff: [{ l: t('affArex'), u: AFF.arexTrip, p: 'trip' }]
        });
        var ofl = (S.toF || '').trim();
        step(steps, {
          t: mm(toT), ic: '✈️',
          ti: (ofl ? '<span class="kdp-fl">' + esc(ofl) + '</span> ' : '') + esc(t('depart', { p: airName(to) })),
          sub: esc(ofl ? t('flightN', { f: ofl }) : airName(to))
        });
      } else if (stay) {
        step(steps, {
          t: mm(Math.min(22 * 60, tm + 15)), ic: '🏨',
          ti: esc(t('back', { s: stay })),
          sub: esc(t('lastTrain'))
        });
      }

      out.push('<section class="kdp-day"><div class="kdp-dh"><span class="kdp-dn">' + esc(t('dayN', { n: di + 1 })) + '</span>' +
        '<b>' + esc(area) + '</b><span class="kdp-dc">' + esc(count(dspots.length)) + '</span></div>' +
        '<ol class="kdp-tl">' + steps.join('') + '</ol></section>');
    });

    if (!avail && shown.length) {
      out.push('<p class="kdp-note">🗓️ ' + esc(t('noRoom')) + '</p>');
    }

    /* saved in another city but not shown on this tab: say where those places go.
       Counts only — a pass-only place is never named. */
    if (multi || Object.keys(S.exc || {}).length) {
      var restN = 0, restNames = [];
      cities.forEach(function (c) {
        if (c === mainCity) return;
        var n = byCity[c].length;
        if (n) { restN += n; restNames.push(cityName(c)); }
      });
      if (restN && !(pass && days > 1 && !Object.keys(S.exc || {}).length)) {
        out.push('<p class="kdp-note">🚄 ' + esc(t('otherCities', { n: restN, c: restNames.join(' · ') })) + '</p>');
      }
    }

    if (paidSpots.length && !pass) {
      out.push('<p class="kdp-note">🔒 ' + esc(t('passOnly', { n: paidSpots.length })) + ' ' + esc(t('addPaid')) + '</p>');
    }

    /* the un-booked fallbacks: no arrival, no bed — the affiliate exit, not an error */
    var miss = [];
    if (fromT == null) miss.push('<div class="kdp-miss"><b>' + esc(t('noFlight')) + '</b><p>' + esc(t('noFlightSub')) + '</p>' + affRow([
      { l: t('affArex'), u: AFF.arex, p: 'klook' }, { l: t('affPickup'), u: AFF.pickup, p: 'welcome-pickups' }, { l: t('affEsim'), u: AFF.esim, p: 'airalo' }
    ]) + '</div>');
    if (!stay) miss.push('<div class="kdp-miss"><b>' + esc(t('noStay')) + '</b><p>' + esc(t('noStaySub')) + '</p>' + affRow([
      { l: t('affHotels'), u: AFF.hotels, p: 'trip' }
    ]) + '</div>');
    if (miss.length) out.push(miss.join(''));
    out.push('<p class="kdp-affnote">' + esc(t('affNote')) + '</p>');
    return out.join('');
  }

  /* ---------------------------------------------------------------- inputs */
  function areaDatalist() {
    var seen = {}, out = [];
    (SPOTS || []).forEach(function (s) {
      if (s.city !== 'Seoul' || seen[s.grp]) return;
      seen[s.grp] = 1; out.push(s.grp);
    });
    return '<datalist id="kdpAreas">' + out.sort().map(function (a) { return '<option value="' + esc(a) + '"></option>'; }).join('') + '</datalist>';
  }
  function airportOpts(sel) {
    var o = [['ICN1', airName('ICN1')], ['ICN2', airName('ICN2')], ['GMP', airName('GMP')]];
    return o.map(function (p) {
      return '<option value="' + p[0] + '"' + (sel === p[0] ? ' selected' : '') + '>' + esc(p[1]) + '</option>';
    }).join('');
  }

  function excRows() {
    var out = '';
    for (var d = 1; d <= S.days; d++) {
      var code = (S.exc && S.exc[d]) || '';
      var val = code ? excName(code, d) : '';
      var chips = [['sokcho', 'excSokcho'], ['jeonju', 'excJeonju'], ['gyeongju', 'excGyeongju'], ['nami', 'excNami']];
      out += '<div class="kdp-excrow"><span class="kdp-exd">' + esc(t('dayN', { n: d })) + '</span>' +
        '<input type="text" class="kdp-exin" data-exc-in="' + d + '" value="' + esc(val) + '" placeholder="' + esc(t('excPh')) + '" maxlength="40" aria-label="' + esc(t('excPh')) + '">' +
        '<div class="kdp-exchips">' + chips.map(function (p) {
          return '<button type="button" class="kdp-exchip" data-exc-chip="' + d + '" data-exc-code="' + p[0] + '" aria-pressed="' + (code === p[0] ? 'true' : 'false') + '">' + esc(t(p[1])) + '</button>';
        }).join('') + '</div></div>';
    }
    return '<div class="kdp-f"><label>' + esc(t('excLabel')) + '</label><div class="kdp-exc">' + out + '</div>' +
      '<p class="kdp-exhint">' + esc(t('excHint')) + '</p></div>';
  }

  function paint() {
    var n = favs().length;
    var tabs = [[1, 'tab1'], [3, 'tab3'], [7, 'tab7']].map(function (p) {
      return '<button type="button" class="kdp-tab" data-days="' + p[0] + '" aria-pressed="' + (S.days === p[0] ? 'true' : 'false') + '">' + esc(t(p[1])) + '</button>';
    }).join('');
    host.innerHTML =
      '<div class="kdp-head"><span class="kdp-k">' + esc(t('kicker')) + '</span>' +
      '<h2>' + esc(t('h', { N: S.days })) + '</h2>' +
      '<p>' + esc(t('sub')) + '</p>' +
      '<div class="kdp-meta"><span class="kdp-savedn">❤️ ' + esc(t('savedN', { n: n })) + '</span>' +
      '<span class="kdp-tabs" role="group" aria-label="Days">' + tabs + '</span></div></div>' +
      '<div class="kdp-form">' +
      '<div class="kdp-f"><label for="kdpFrom">' + esc(t('lFrom')) + '</label><div class="kdp-row">' +
      '<select id="kdpFrom">' + airportOpts(S.from) + '</select>' +
      '<input id="kdpFromT" type="time" value="' + esc(S.fromT) + '" aria-label="' + esc(t('lTime')) + '">' +
      '<input id="kdpFromF" type="text" value="' + esc(S.fromF) + '" placeholder="' + esc(t('fPh')) + '" aria-label="' + esc(t('lFlight')) + '" maxlength="8" autocapitalize="characters"></div></div>' +
      '<div class="kdp-f"><label for="kdpTo">' + esc(t('lTo')) + '</label><div class="kdp-row">' +
      '<select id="kdpTo">' + airportOpts(S.to) + '</select>' +
      '<input id="kdpToT" type="time" value="' + esc(S.toT) + '" aria-label="' + esc(t('lOut')) + '">' +
      '<input id="kdpToF" type="text" value="' + esc(S.toF) + '" placeholder="' + esc(t('fPh')) + '" aria-label="' + esc(t('lOutF')) + '" maxlength="8" autocapitalize="characters"></div></div>' +
      '<div class="kdp-f"><label for="kdpStay">' + esc(t('lStay')) + '</label>' +
      '<input id="kdpStay" type="text" list="kdpAreas" value="' + esc(S.stay) + '" placeholder="' + esc(t('stayPh')) + '" maxlength="60"></div>' +
      excRows() +
      '<button type="button" class="kdp-go" id="kdpGen">' + esc(t('gen')) + '</button>' +
      '</div>' +
      '<div class="kdp-out" id="kdpOut" aria-live="polite">' + (ready ? build() : '<p class="kdp-hint">…</p>') + '</div>' +
      areaDatalist();

    host.querySelectorAll('.kdp-tab').forEach(function (b) {
      b.addEventListener('click', function () {
        S.days = Number(b.getAttribute('data-days')); saveState(); paint();
      });
    });
    /* typing only repaints the plan below, never the form (a repaint on blur would
       swap the button out from under the tap that caused the blur) */
    function refresh() {
      var o = document.getElementById('kdpOut');
      if (o) o.innerHTML = build();
    }
    ['kdpFrom', 'kdpTo'].forEach(function (id) {
      var el = document.getElementById(id);
      el.addEventListener('change', function () { S[id === 'kdpFrom' ? 'from' : 'to'] = el.value; saveState(); refresh(); });
    });
    [['kdpFromT', 'fromT'], ['kdpToT', 'toT'], ['kdpFromF', 'fromF'], ['kdpToF', 'toF'], ['kdpStay', 'stay']].forEach(function (p) {
      var el = document.getElementById(p[0]);
      if (!el) return;
      ['input', 'change'].forEach(function (ev) {
        el.addEventListener(ev, function () { S[p[1]] = el.value; saveState(); refresh(); });
      });
    });
    /* #101356: a free-text field is the default and the four cities are one-tap chips */
    host.querySelectorAll('[data-exc-chip]').forEach(function (b) {
      b.addEventListener('click', function () {
        var d = b.getAttribute('data-exc-chip'), code = b.getAttribute('data-exc-code');
        S.exc = S.exc || {}; S.excu = S.excu || {};
        if (S.exc[d] === code) { delete S.exc[d]; delete S.excu[d]; }
        else { S.exc[d] = code; S.excu[d] = excName(code, Number(d)); }
        saveState();
        var inp = host.querySelector('[data-exc-in="' + d + '"]');
        if (inp) inp.value = S.exc[d] ? excName(code, Number(d)) : '';
        host.querySelectorAll('[data-exc-chip="' + d + '"]').forEach(function (x) {
          x.setAttribute('aria-pressed', S.exc[d] === x.getAttribute('data-exc-code') ? 'true' : 'false');
        });
        refresh();
        if (S.exc[d]) track('route_custom_city', { city_name: S.excu[d], lang: lang, days: S.days });
      });
    });
    host.querySelectorAll('[data-exc-in]').forEach(function (inp) {
      function on() {
        var d = inp.getAttribute('data-exc-in'), v = inp.value.trim();
        S.exc = S.exc || {}; S.excu = S.excu || {};
        if (!v) { delete S.exc[d]; delete S.excu[d]; }
        else {
          var code = null;
          ['sokcho', 'jeonju', 'gyeongju', 'nami'].forEach(function (c) { if (!code && excName(c, d) === v) code = c; });
          S.exc[d] = code || 'custom'; S.excu[d] = v;
        }
        saveState();
        host.querySelectorAll('[data-exc-chip="' + d + '"]').forEach(function (x) {
          x.setAttribute('aria-pressed', S.exc[d] === x.getAttribute('data-exc-code') ? 'true' : 'false');
        });
        refresh();
        if (S.exc[d]) track('route_custom_city', { city_name: S.excu[d], lang: lang, days: S.days });
      }
      inp.addEventListener('input', function () { clearTimeout(inp.__t); inp.__t = setTimeout(on, 220); });
      inp.addEventListener('change', on);
      inp.addEventListener('blur', on);
    });
    var g = document.getElementById('kdpGen');
    if (g) g.addEventListener('click', function () {
      [['kdpStay', 'stay'], ['kdpFromT', 'fromT'], ['kdpToT', 'toT'], ['kdpFromF', 'fromF'], ['kdpToF', 'toF'], ['kdpFrom', 'from'], ['kdpTo', 'to']].forEach(function (p) {
        var el = document.getElementById(p[0]);
        if (el) S[p[1]] = el.value;
      });
      saveState(); refresh();
      track('route_build', {
        days: S.days, saved_count: favs().length,
        has_flight: !!((S.fromT || '').trim() || (S.fromF || '').trim()),
        has_hotel: !!((S.stay || '').trim()), lang: lang
      });
      Object.keys(S.exc || {}).forEach(function (d) {
        if (S.exc[d]) track('route_custom_city', { city_name: (S.excu && S.excu[d]) || S.exc[d], lang: lang, days: S.days });
      });
      var out = document.getElementById('kdpOut');
      if (out && out.scrollIntoView) out.scrollIntoView({ block: 'start', behavior: 'smooth' });
    });
  }

  /* language buttons live in the page's own header — repaint in the new language */
  function watchLang() {
    var box = document.getElementById('langs');
    if (!box) return;
    box.addEventListener('click', function () { setTimeout(function () { lang = readLang(); paint(); }, 0); });
  }

  loadState();
  lang = readLang();
  paint();
  watchLang();
  load();
  if (/[?&]mode=saved\b/.test(location.search)) {
    setTimeout(function () { if (host.scrollIntoView) host.scrollIntoView({ block: 'start' }); }, 300);
  }
})();
