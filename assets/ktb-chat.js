/* KTB — "Ask Korea Travel Bible": the instant Q&A widget.
   2026-12-11 — the brief: no API, no model, no bill. A question is matched in
   the browser against two things and answered in the same frame:

     1. the checked library below (fares, the airport, restaurants without a
        Korean number, entry papers, where to stay) — 5 languages, each answer
        carrying the day that fact was last read;
     2. the daily files the 06:30 pass rewrites — /hub/data/spots.json,
        spot-closures.json and today-alerts.json — so a place, a closure and
        "what is on today" answer with the date the site itself shows, and the
        widget needs no edit when those files change.

   The live files are prefetched when the browser is idle, so the first open is
   already warm; nothing is fetched on a data-saver connection until the reader
   opens the panel. Nothing leaves the browser except the GA4 events at the
   bottom of this file (ktb_chat_open / ktb_chat_ask / ktb_chat_cta /
   ktb_chat_live) — the question text is capped at 80 characters and no field
   of the widget asks for personal data.

   Loaded by 15 pages: the six homes (/, /en/, /ja/, /tw/, /cn/, /es/), the five
   /hub/nearby/ entries, and /tools/airport-transfer/, /tools/subway-cost-calc/,
   /tools/day-route/, /tools/arrival-checklist/. Markup and styles: ktb-chat.css.

   2026-12-11 (later) — a visitor typed 'card' and 'order card' and got the
   fallback, so the short query is now the case the matcher is built around: one
   word typed lowers the keyword bar, 'card' / 'order card' have their own cards,
   a category and a place kind are answers of their own, and anything left over
   gets one-tap follow-up chips instead of a dead end. */
(function () {
  'use strict';
  if (window.__ktbChat) return;
  window.__ktbChat = true;

  var DATA = '/hub/data/';
  var LANGS = { en: 'en', ja: 'ja', es: 'es', 'zh-hant': 'tw', 'zh-tw': 'tw', 'zh-hans': 'cn', 'zh-cn': 'cn' };

  /* ---------- the page's language (same order as the bottom bar: ?lang=, <html lang>, path) ---------- */
  function lang() {
    var q = (location.search.match(/[?&]lang=(en|ja|tw|cn|es)\b/) || [])[1];
    if (q) return q.toLowerCase();
    var l = (document.documentElement.getAttribute('lang') || '').toLowerCase();
    if (LANGS[l]) return LANGS[l];
    var m = location.pathname.match(/^\/(en|ja|tw|cn|es)(?:\/|$)/i);
    return m ? m[1].toLowerCase() : 'en';
  }

  /* ---------- every word the widget itself says ---------- */
  var UI = {
    en: {
      name: 'Korea Travel Bible', sub: 'Seoul Q&A · checked every morning', badge: 'Daily verified',
      greet: 'Ask me anything about Seoul — a transit card, the airport at midnight, a table without a Korean number, what is on today. Every answer comes from the places and notices I checked this morning.',
      ph: 'Ask about Seoul…', send: 'Send', chips: 'Popular questions', close: 'Close',
      open: 'Open the Korea Travel Bible Q&A', loading: 'Checking today’s files…',
      liveoff: 'Today’s live file did not load just now, so this is the standing answer — /alerts/ carries today’s list.',
      fallback: 'I do not have that one yet — I only answer from facts checked for this site. Tap a question below, or ask with one word: card, airport, order, weather, refund.',
      foot: 'No AI, no account — the answer is matched in your browser. Partner links are marked ↗ and earn us a small commission; your price stays the same.',
      ok: 'Checked', wd: ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],
      today: 'Today in Seoul', place: 'Place', area: 'Area', shut: 'Closed today', openNow: 'Open today',
      noShut: 'No verified place is shut today.', items: 'live today', noneyet: 'Nothing dated is running today.',
      nextUp: 'Next up', noWeather: 'The weather file for today has not loaded.', more: 'Today’s page',
      placesN: 'places', freeOne: 'Free without the pack', addr: 'Address', maps: 'Maps'
    },
    ja: {
      name: 'Korea Travel Bible', sub: 'ソウルのQ&A・毎朝チェック', badge: '毎日確認',
      greet: 'ソウルについて何でも聞いてください。交通カード、深夜の空港、韓国の番号なしで入れる店、今日の催し。答えは今朝確認した場所とお知らせから出します。',
      ph: 'ソウルについて質問する…', send: '送信', chips: 'よくある質問', close: '閉じる',
      open: 'Korea Travel Bible のQ&Aを開く', loading: '今日のデータを確認しています…',
      liveoff: '今日の最新データが読み込めなかったため、通常の回答を表示しています。今日の一覧は /alerts/ にあります。',
      fallback: 'その質問はまだ持っていません。このサイトで確認した事実だけに答えます。下の質問をタップするか、「カード」「空港」「注文」「天気」のように一言で聞いてください。',
      foot: 'AIもアカウントも不要。答えはブラウザ内で照合します。提携リンクには印があり、少額の手数料が入りますが、支払額は変わりません。',
      ok: '確認', wd: ['日', '月', '火', '水', '木', '金', '土'],
      today: '今日のソウル', place: '場所', area: 'エリア', shut: '今日は休み', openNow: '今日は営業',
      noShut: '今日は休みの確認された場所はありません。', items: '件', noneyet: '今日は日付のある催しはありません。',
      nextUp: '次は', noWeather: '今日の天気データがまだ読み込まれていません。', more: '今日のページ',
      placesN: 'か所', freeOne: 'パックなしで見られる1か所', addr: '住所', maps: '地図'
    },
    tw: {
      name: 'Korea Travel Bible', sub: '首爾 Q&A・每天上午核對', badge: '每日核對',
      greet: '首爾的事都可以問：交通卡、深夜從機場進市區、沒有韓國號碼也能訂的餐廳、今天有什麼活動。答案都來自我今天上午核對過的地點與公告。',
      ph: '問首爾的事…', send: '送出', chips: '熱門問題', close: '關閉',
      open: '開啟 Korea Travel Bible 問答', loading: '正在核對今天的資料…',
      liveoff: '今天的即時資料剛剛沒載入，以下是固定答案；今天的最新清單在 /alerts/。',
      fallback: '這一題我還沒有。我只回答在本站核對過的事實——點下面的問題，或用一個詞問：交通卡、機場、點餐、天氣。',
      foot: '沒有 AI、不用帳號，答案在你的瀏覽器裡比對。合作連結有標示 ↗，我們會收到小額佣金，你付的價格不變。',
      ok: '核對', wd: ['週日', '週一', '週二', '週三', '週四', '週五', '週六'],
      today: '今天在首爾', place: '地點', area: '區域', shut: '今天公休', openNow: '今天營業',
      noShut: '今天沒有已核對的地點公休。', items: '則', noneyet: '今天沒有帶日期的活動。',
      nextUp: '接下來', noWeather: '今天的天氣資料還沒載入。', more: '今天的頁面',
      placesN: '處', freeOne: '不用組合包就能看', addr: '地址', maps: '地圖'
    },
    cn: {
      name: 'Korea Travel Bible', sub: '首尔 Q&A · 每天早上核对', badge: '每日核对',
      greet: '首尔的事都可以问：交通卡、深夜从机场进市区、没有韩国号码也能订的餐厅、今天有什么活动。答案都来自我今天上午核对过的地点和公告。',
      ph: '问首尔的事…', send: '发送', chips: '热门问题', close: '关闭',
      open: '打开 Korea Travel Bible 问答', loading: '正在核对今天的数据…',
      liveoff: '今天的实时数据刚刚没加载，以下是常规答案；今天的最新清单在 /alerts/。',
      fallback: '这个问题我还没有。我只回答在本站核对过的事实——点下面的问题，或用一个词问：交通卡、机场、点餐、天气。',
      foot: '没有 AI、不用账号，答案在你的浏览器里匹配。合作链接有标注 ↗，我们会收到小额佣金，你付的价格不变。',
      ok: '核对', wd: ['周日', '周一', '周二', '周三', '周四', '周五', '周六'],
      today: '今天在首尔', place: '地点', area: '区域', shut: '今天公休', openNow: '今天营业',
      noShut: '今天没有已核对的地点公休。', items: '条', noneyet: '今天没有带日期的活动。',
      nextUp: '接下来', noWeather: '今天的天气数据还没加载。', more: '今天的页面',
      placesN: '处', freeOne: '不用组合包就能看', addr: '地址', maps: '地图'
    },
    es: {
      name: 'Korea Travel Bible', sub: 'Preguntas sobre Seúl · revisadas cada mañana', badge: 'Verificado a diario',
      greet: 'Pregúntame por Seúl: la tarjeta de transporte, el aeropuerto de madrugada, una mesa sin número coreano, qué hay hoy. Las respuestas salen de los lugares y avisos que revisé esta mañana.',
      ph: 'Pregunta sobre Seúl…', send: 'Enviar', chips: 'Preguntas frecuentes', close: 'Cerrar',
      open: 'Abrir las preguntas de Korea Travel Bible', loading: 'Revisando los archivos de hoy…',
      liveoff: 'El archivo en vivo de hoy no cargó ahora mismo, así que esta es la respuesta permanente; /alerts/ tiene la lista de hoy.',
      fallback: 'Esa todavía no la tengo: solo respondo con hechos revisados para este sitio. Toca una pregunta abajo o pregunta con una palabra: tarjeta, aeropuerto, pedir, tiempo.',
      foot: 'Sin IA y sin cuenta: la respuesta se busca en tu navegador. Los enlaces de socio van marcados ↗ y nos dejan una comisión pequeña; tu precio no cambia.',
      ok: 'Revisado', wd: ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'],
      today: 'Hoy en Seúl', place: 'Lugar', area: 'Zona', shut: 'Hoy cerrado', openNow: 'Hoy abierto',
      noShut: 'Hoy no cierra ningún lugar verificado.', items: 'en vivo hoy', noneyet: 'Hoy no hay nada fechado en marcha.',
      nextUp: 'Lo siguiente', noWeather: 'El archivo del tiempo de hoy no ha cargado.', more: 'La página de hoy',
      placesN: 'lugares', freeOne: 'Gratis sin el pack', addr: 'Dirección', maps: 'Mapas'
    }
  };
  function L() { return lang(); }
  function t(k) { var s = UI[L()] || UI.en; return (s[k] !== undefined ? s[k] : UI.en[k]); }

  /* ---------- the five questions on the panel ---------- */
  var CHIPS = {
    en: [['tmoney', 'Top up T-money with my card?'], ['airport', 'Airport → Seoul at midnight'],
      ['climate', 'Is the Climate Card worth it?'], ['whatson', "What's on in Seoul today?"],
      ['stay', 'Which area should I stay in?']],
    ja: [['tmoney', 'T-moneyはカードでチャージできる？'], ['airport', '深夜に空港からソウルへ'],
      ['climate', '気候同行カードは得？'], ['whatson', '今日のソウルは？'],
      ['stay', '宿はどのエリアがいい？']],
    tw: [['tmoney', 'T-money 可以用信用卡加值嗎？'], ['airport', '深夜從機場到首爾'],
      ['climate', '氣候同行卡划算嗎？'], ['whatson', '首爾今天有什麼活動？'],
      ['stay', '住宿選哪一區好？']],
    cn: [['tmoney', 'T-money 能用信用卡充值吗？'], ['airport', '深夜从机场到首尔'],
      ['climate', '气候同行卡划算吗？'], ['whatson', '首尔今天有什么活动？'],
      ['stay', '住宿选哪个区好？']],
    es: [['tmoney', '¿Recargar T-money con tarjeta?'], ['airport', 'Del aeropuerto a Seúl de noche'],
      ['climate', '¿Vale la pena la Climate Card?'], ['whatson', '¿Qué hay hoy en Seúl?'],
      ['stay', '¿En qué zona me alojo?']]
  };

  /* ---------- one-tap follow-ups: the row inside an answer ----------
     A bare 'card' answers with the three cards and then offers the three things
     a reader most often wants next, each one a tap that asks it outright. */
  var FOLLOW = {
    tmoney: { en: 'T-money top-up', ja: 'T-moneyチャージ', tw: 'T-money 加值', cn: 'T-money 充值', es: 'Recargar T-money' },
    order: { en: 'Order cards', ja: '注文カード', tw: '點餐卡', cn: '点餐卡', es: 'Tarjetas para pedir' },
    climate: { en: 'Climate Card', ja: '気候同行カード', tw: '氣候同行卡', cn: '气候同行卡', es: 'Climate Card' }
  };

  /* ---------- the chips under a fallback: a one-tap way out ---------- */
  var FB = {
    en: [['cards', 'T-money & cards'], ['airport', 'Airport at midnight'], ['order', 'Order in Korean'],
      ['closed', 'Open today?'], ['taxrefund', 'Tax refund']],
    ja: [['cards', 'T-money・交通カード'], ['airport', '深夜の空港から'], ['order', '韓国語で注文'],
      ['closed', '今日は営業？'], ['taxrefund', '税金の還付']],
    tw: [['cards', 'T-money 與交通卡'], ['airport', '深夜從機場'], ['order', '用韓語點餐'],
      ['closed', '今天有開嗎？'], ['taxrefund', '退稅']],
    cn: [['cards', 'T-money 与交通卡'], ['airport', '深夜从机场'], ['order', '用韩语点餐'],
      ['closed', '今天开门吗？'], ['taxrefund', '退税']],
    es: [['cards', 'T-money y tarjetas'], ['airport', 'Del aeropuerto de noche'], ['order', 'Pedir en coreano'],
      ['closed', '¿Abre hoy?'], ['taxrefund', 'Devolución de IVA']]
  };

  /* a greeting is not a question, and it should not land on the fallback */
  var HELLO = ['hello', 'hi', 'hey', 'good morning', 'good evening',
    '안녕', '안녕하세요', 'こんにちは', 'ハロー', '你好', '您好', 'hola', 'buenas', 'buenos dias'];

  /* a word that names a kind of place rather than one of the 109 */
  var CATQ = {
    cafe: ['cafe', 'cafes', 'coffee', 'coffee shop', 'cafeteria', '카페', 'カフェ', '咖啡', 'cafeterias'],
    food: ['food', 'eat', 'eating', 'meal', 'lunch', 'dinner', '맛집', '食事', 'グルメ', '美食', '吃饭',
      'comer', 'comida', 'donde comer'],
    market: ['market', 'markets', '市場', '市场', 'mercado', 'mercados'],
    beauty: ['beauty', 'cosmetics', 'makeup', 'skincare', '美妝', '美妆', 'belleza', 'cosmeticos'],
    kpop: ['kpop', 'k-pop', 'k pop', '케이팝', 'K-POP'],
    culture: ['宮殿', '宫殿', '博物馆', '博物館', 'palacio', 'museo', 'templo', 'palaces']
  };

  /* ---------- partner links: the same tracked links the pages already use ---------- */
  var PART = {
    klookArex: {
      en: 'https://klook.tp.st/Sk58hvPT', es: 'https://klook.tp.st/Sk58hvPT',
      ja: 'https://klook.tp.st/dZosoqEC', tw: 'https://klook.tp.st/zzaH4nKj', cn: 'https://klook.tp.st/xpKoGyd4'
    },
    klookEsim: {
      en: 'https://klook.tp.st/6tnZ3KWJ', es: 'https://klook.tp.st/6tnZ3KWJ',
      ja: 'https://klook.tp.st/iPbZEc6y', tw: 'https://klook.tp.st/TdPfDgTi', cn: 'https://klook.tp.st/u8L6UsVN'
    },
    tripHotels: 'https://www.kqzyfj.com/click-101945522-15735051?sid=ktb-chat-hotels&url=https%3A%2F%2Fwww.trip.com%2Fhotels%2Flist%3Fcity%3D274',
    tripArex: 'https://www.dpbolvw.net/click-101945522-15735051?sid=ktb-chat-arex&url=https%3A%2F%2Fwww.trip.com%2Fthings-to-do%2Fdetail%2F50095890%2F',
    tripPickup: 'https://www.dpbolvw.net/click-101945522-15735051?sid=ktb-chat-pickup&url=https%3A%2F%2Fwww.trip.com%2Fairport-transfers%2Fairport-icn%2F'
  };
  function part(name, l) {
    var p = PART[name];
    return (typeof p === 'string') ? p : (p[l] || p.en);
  }

  /* internal links; {l} is the language, {lq} the ?lang= the page actually accepts */
  var B = {
    cards: { t: { en: 'Compare the transit cards', ja: '交通カードを比べる', tw: '比較交通卡', cn: '比较交通卡', es: 'Comparar las tarjetas' }, h: '/tools/subway-cost-calc/?lang={l}' },
    arrival: { t: { en: 'Arrival checklist', ja: '入国のチェックリスト', tw: '入境檢查清單', cn: '入境检查清单', es: 'Lista de llegada' }, h: '/tools/arrival-checklist/{lq}' },
    airport: { t: { en: 'Airport fares & times', ja: '空港の運賃と時間', tw: '機場票價與時間', cn: '机场票价与时间', es: 'Tarifas y tiempos' }, h: '/tools/airport-transfer/?lang={l}' },
    nightArrival: { t: { en: 'Airport after the last train', ja: '終電後の空港から', tw: '末班車後的機場', cn: '末班车后的机场', es: 'El aeropuerto tras el último tren' }, h: '/tools/night-arrival/?lang={l}' },
    around: { t: { en: 'Get around Korea', ja: '韓国での移動', tw: '韓國交通總覽', cn: '韩国交通总览', es: 'Moverse por Corea' }, h: '/hub/around/?lang={l}' },
    alerts: { t: { en: "Today's list", ja: '今日の一覧', tw: '今日清單', cn: '今日清单', es: 'La lista de hoy' },
      hm: { en: '/en/alerts/', ja: '/ja/alerts/', tw: '/tw/alerts/', cn: '/cn/alerts/', es: '/es/alerts/' } },
    restaurants: { t: { en: 'Which app books which table', ja: 'どのアプリで予約できるか', tw: '哪個 App 訂得到', cn: '哪个 App 能订到', es: 'Qué app reserva qué mesa' }, h: '/tools/booking-app-check/?lang={l}' },
    speak: { t: { en: 'Korean phrases to show', ja: '見せる韓国語', tw: '給店員看的韓語', cn: '给店员看的韩语', es: 'Frases coreanas para mostrar' }, h: '/hub/speak/?lang={l}' },
    orderCard: { t: { en: 'Build the order card', ja: '注文カードを作る', tw: '建立點餐卡', cn: '生成点餐卡', es: 'Crear la tarjeta de pedido' }, h: '/tools/order-card/?lang={l}' },
    taxrefund: { t: { en: 'The full refund page', ja: '還付の詳細', tw: '退稅全文', cn: '退税全文', es: 'La guía de reembolsos' },
      hm: { en: '/en/#refund', ja: '/ja/#refund', tw: '/tw/#refund', cn: '/cn/seoul-tax-refund-myeongdong-seongsu-2026/', es: '/es/' } },
    places: { t: { en: 'The 109 places by area', ja: '109か所をエリア別に', tw: '109 處依區域', cn: '109 处按区域', es: 'Los 109 lugares por zona' }, h: '/hub/nearby/?lang={l}' },
    day1: { t: { en: 'The day-1 route', ja: '初日のルート', tw: '第一天路線', cn: '第一天路线', es: 'La ruta del día 1' }, h: '/hub/nearby/?lang={l}&course=day1' },
    klookArex: { t: { en: 'AREX ticket — Klook', ja: 'AREX切符 — Klook', tw: 'AREX 車票 — Klook', cn: 'AREX 车票 — Klook', es: 'Billete AREX — Klook' }, p: 'klookArex', tag: 'Klook' },
    tripArex: { t: { en: 'AREX ticket — Trip.com', ja: 'AREX切符 — Trip.com', tw: 'AREX 車票 — Trip.com', cn: 'AREX 车票 — Trip.com', es: 'Billete AREX — Trip.com' }, p: 'tripArex', tag: 'Trip.com' },
    tripPickup: { t: { en: 'Door-to-door pickup — Trip.com', ja: 'ドアツードア送迎 — Trip.com', tw: '飯店接送 — Trip.com', cn: '门到门接送 — Trip.com', es: 'Traslado puerta a puerta — Trip.com' }, p: 'tripPickup', tag: 'Trip.com' },
    klookEsim: { t: { en: 'Data-only eSIM — Klook', ja: 'データ専用eSIM — Klook', tw: '純數據 eSIM — Klook', cn: '纯流量 eSIM — Klook', es: 'eSIM solo datos — Klook' }, p: 'klookEsim', tag: 'Klook' },
    tripHotels: { t: { en: 'Seoul hotels — Trip.com', ja: 'ソウルのホテル — Trip.com', tw: '首爾住宿 — Trip.com', cn: '首尔酒店 — Trip.com', es: 'Hoteles en Seúl — Trip.com' }, p: 'tripHotels', tag: 'Trip.com' }
  };
  function bhref(b, l) {
    if (b.p) return part(b.p, l);
    if (b.hm) return b.hm[l] || b.hm.en;
    return b.h.replace('{lq}', (l === 'es' ? '?lang=es' : '')).replace('{l}', l);
  }

  /* ---------- the checked library: 7 answers x 5 languages ----------
     Each entry carries the day its facts were last read off the operators (m),
     so a card never borrows today's date for an older fact. */
  var KB = [
    {
      id: 'tmoney', m: '2026-12-08',
      kw: {
        en: ['t-money', 'tmoney', 'top up', 'top-up', 'recharge', 'reload', 'charge the card', 'charge my card',
          'foreign card', 'overseas card', 'credit card', 'debit card', 'apple pay', 'wowpass', 'namane',
          'cash only', 'ticket machine', 'convenience store', '7 eleven', 'visa card', 'on the bus',
          'on the subway', 'pay with', 'pay by', 'tap', 'contactless'],
        ja: ['チャージ', 'tマネー', 't-money', 'tmoney', '交通カード', 'クレジットカード', '海外カード', '現金', 'コンビニ', 'アップルペイ',
          'wowpass', 'チャージ機', '入金', 'バス', '地下鉄', 'タッチ'],
        tw: ['加值', '儲值', 't-money', '交通卡', '信用卡', '海外卡', '現金', '便利商店', '蘋果pay', 'apple pay',
          'wowpass', '加值機', '公車', '地鐵', '刷卡'],
        cn: ['充值', '储值', 't-money', '交通卡', '信用卡', '海外卡', '现金', '便利店', '苹果pay', 'apple pay',
          'wowpass', '充值机', '公交', '地铁', '刷卡'],
        es: ['recargar', 'recarga', 'tarjeta de transporte', 'tarjeta extranjera', 'tarjeta de credito',
          'efectivo', 'tienda de conveniencia', 'apple pay', 'wowpass', 'maquina', 'en el bus',
          'en el metro', 'pagar con']
      },
      a: {
        en: 'Station recharge machines take cash only. Load T-money with won at a convenience-store counter, or use WOWPASS or T-money in Apple Wallet.',
        ja: '駅のチャージ機は現金のみ。T-moneyはコンビニのレジでウォン現金をチャージするか、WOWPASSかApple WalletのT-moneyを使ってください。',
        tw: '站內加值機只收現金。T-money 在便利商店櫃檯用韓元現金加值，或用 WOWPASS、Apple Wallet 的 T-money。',
        cn: '站内充值机只收现金。T-money 在便利店柜台用韩元现金充值，或用 WOWPASS、Apple Wallet 的 T-money。',
        es: 'Las máquinas de las estaciones solo aceptan efectivo. Recarga T-money con wones en la caja de una tienda de conveniencia, o usa WOWPASS o T-money en Apple Wallet.'
      },
      cta: ['cards', 'around']
    },
    {
      /* 'card' on its own: the three ways a visitor pays for the subway and the
         bus, then one-tap follow-ups to each of them. */
      id: 'cards', m: '2026-12-08',
      follow: ['tmoney', 'order', 'climate'],
      kw: {
        en: ['card', 'cards', 'transit card', 'transport card', 'transport', 'transit', 'subway', 'metro',
          'bus', 'buses', 'fare', 'fares', 'payment', 'pay', 'tap', 'ticket machine', 'single ticket',
          'how do i pay', 'pay for the subway'],
        ja: ['カード', '交通カード', '地下鉄', 'メトロ', 'バス', '運賃', '支払い', '支払', '切符', 'きっぷ',
          '乗り方', '乗車券'],
        tw: ['卡', '卡片', '交通卡', '地鐵', '捷運', '公車', '巴士', '票價', '付款', '車票', '怎麼付', '悠遊卡'],
        cn: ['卡', '卡片', '交通卡', '地铁', '公交', '巴士', '票价', '付款', '车票', '怎么付'],
        es: ['tarjeta', 'tarjetas', 'transporte', 'metro', 'subte', 'bus', 'autobus', 'tarifa', 'billete',
          'pagar', 'pago', 'como pago']
      },
      a: {
        en: 'A single ride is ₩1,550. T-money is the everyday card; the 3-day Climate Card (₩13,000 with the card) wins past 9 rides. Ticket machines on lines 1–8 take a foreign Visa or Mastercard with 3.7% added.',
        ja: '1回1,550ウォン。普段はT-money、3日で9回以上乗るなら気候同行カード（カード代込み13,000ウォン）が得です。1〜8号線の券売機は海外Visa・Mastercardが使え、3.7%が上乗せされます。',
        tw: '單程 1,550 韓元。平時用 T-money；三天內搭超過 9 趟就買氣候同行卡（含卡片 13,000 韓元）。1～8 號線售票機可用海外 Visa、Mastercard，加收 3.7%。',
        cn: '单程 1,550 韩元。平时用 T-money；三天内坐超过 9 趟就买气候同行卡（含卡 13,000 韩元）。1～8 号线售票机可用海外 Visa、Mastercard，加收 3.7%。',
        es: 'Un viaje son 1.550 wones. Para el día a día, T-money; si vas a hacer más de 9 viajes en tres días, la Climate Card (13.000 wones con tarjeta). Las máquinas de las líneas 1–8 aceptan Visa o Mastercard del exterior con un 3,7 % añadido.'
      },
      cta: ['cards', 'around']
    },
    {
      id: 'climate', m: '2026-12-04',
      kw: {
        en: ['climate card', 'climate pass', 'climate', 'day pass', 'travel pass', 'unlimited rides', 'unlimited',
          'break even', 'worth it', '3-day pass', 'three day pass', '7-day', 'subway pass', 'subway fare',
          'subway cost', 'single ride', 'fare', 'fares', 'how much', 'price', 'ticket price'],
        ja: ['気候同行', '気候同行カード', '気候', '1日券', 'フリーパス', '乗り放題', '元が取れる', '定期券', '地下鉄券',
          '運賃', 'いくら', '料金'],
        tw: ['氣候同行', '氣候卡', '氣候', '日票', '無限次', '回本', '划算', '地鐵券', '定期票', '票價', '多少錢', '費用'],
        cn: ['气候同行', '气候卡', '气候', '日票', '无限次', '回本', '划算', '地铁票', '定期票', '票价', '多少钱', '费用'],
        es: ['climate card', 'abono', 'pase', 'ilimitado', 'vale la pena', 'rentable', 'tarifa', 'precio',
          'cuanto cuesta', 'cuanto']
      },
      a: {
        en: 'The 3-day Climate Card is ₩10,000 plus ₩3,000 for the card: 9 rides at ₩1,550 break even. It covers Seoul subway and city buses only — not the airport line.',
        ja: '3日券は10,000ウォン＋カード代3,000ウォン。1回1,550ウォンなので9回で元が取れます。ソウル市内の地下鉄と市内バスだけで、空港への直通は対象外です。',
        tw: '3 日券 10,000 韓元＋卡片 3,000 韓元；單程 1,550 韓元，搭 9 趟回本。只含首爾市內地鐵與公車，不含往機場的直達車。',
        cn: '3 日券 10,000 韩元＋卡费 3,000 韩元；单程 1,550 韩元，坐 9 趟回本。只含首尔市内地铁和公交，不含去机场的直达列车。',
        es: 'La Climate Card de 3 días son 10.000 wones más 3.000 de la tarjeta: 9 viajes de 1.550 wones es el punto de equilibrio. Cubre solo metro y buses urbanos de Seúl, no el tren al aeropuerto.'
      },
      cta: ['cards']
    },
    {
      /* what a visitor says or shows: the order card and the reviewed lines */
      id: 'order', m: '2026-12-13',
      kw: {
        en: ['order', 'order card', 'order food', 'ordering', 'order in korean', 'menu', 'speak', 'say',
          'how do i say', 'korean line', 'korean phrase', 'phrase', 'phrases', 'point', 'point at',
          'waiter', 'waitress', 'staff', 'show the screen', 'show them', 'hold up', 'taxi', 'cab',
          'driver', 'taxi driver', 'bus driver', 'pharmacy', 'drugstore', 'olive young', 'allergy card',
          'not spicy', 'less spicy', 'no nuts', 'peanut', 'vegetarian', 'vegan', 'no english'],
        ja: ['注文', '注文する', 'オーダー', 'メニュー', '店員', '見せる', '指さす', '韓国語', '言い方',
          '伝える', 'タクシー', '運転手', '薬局', 'ドラッグストア', 'オリーブヤング', 'アレルギー', '辛くない'],
        tw: ['點餐', '點菜', '菜單', '店員', '給我看', '指', '韓語', '怎麼說', '計程車', '司機', '藥局',
          '藥妝', 'olive young', '過敏', '不要辣'],
        cn: ['点餐', '点菜', '菜单', '店员', '服务员', '指', '韩语', '怎么说', '出租车', '司机', '药房',
          '药店', 'olive young', '过敏', '不要辣'],
        es: ['pedir', 'pedir comida', 'ordenar', 'menu', 'carta', 'camarero', 'mostrar', 'senalar',
          'coreano', 'como se dice', 'taxi', 'conductor', 'farmacia', 'alergia', 'sin cacahuetes', 'picante']
      },
      a: {
        en: '39 reviewed Korean phrases you point at instead of saying. The order card builds the dish, the spice level and the allergy line — the first 6 lines are free.',
        ja: '声に出すかわりに指さす、確認済みの韓国語39文。注文カードは料理・辛さ・アレルギーの文を作ってくれ、最初の6文は無料です。',
        tw: '39 句已核對的韓語，用手指給對方看。點餐卡會組出料理、辣度與過敏句，前 6 句免費。',
        cn: '39 句已核对的韩语，用手指给对方看。点餐卡会组出菜、辣度与过敏句，前 6 句免费。',
        es: '39 frases de coreano revisadas para señalar en vez de decirlas. La tarjeta de pedido arma el plato, el picante y la línea de alergia: las 6 primeras son gratis.'
      },
      cta: ['speak', 'orderCard']
    },
    {
      id: 'airport', m: '2026-12-09',
      kw: {
        en: ['airport', 'arex', 'incheon', 'icn', 'late night', 'midnight', 'after midnight', 'airport bus',
          'limousine', 'pickup', 'pick up', 'transfer to seoul', 'last train', 'from the airport'],
        ja: ['空港', '仁川', '深夜', '終電', 'リムジン', '送迎', 'エアポート'],
        tw: ['機場', '仁川', '深夜', '末班', '機場巴士', '接送', 'airport'],
        cn: ['机场', '仁川', '深夜', '末班', '机场大巴', '接送', 'airport'],
        es: ['aeropuerto', 'incheon', 'medianoche', 'nocturno', 'autobus', 'traslado', 'estacion de seoul',
          'ultimo tren', 'arex']
      },
      a: {
        en: 'By day the AREX Express is 43 minutes to Seoul Station for ₩13,000. After midnight it stops: the late-night airport bus runs, or a door-to-door pickup.',
        ja: '日中ならAREX直通でソウル駅まで43分・13,000ウォン。深夜は直通が止まるので、深夜空港バスか送迎車になります。',
        tw: '白天 AREX 直達車到首爾站 43 分鐘、13,000 韓元。午夜後直達車停駛，得搭深夜機場巴士或接送專車。',
        cn: '白天 AREX 直达列车到首尔站 43 分钟、13,000 韩元。午夜后直达列车停运，只能坐深夜机场巴士或接送专车。',
        es: 'De día el AREX Express tarda 43 minutos a la estación de Seúl por 13.000 wones. Pasada la medianoche no circula: queda el bus nocturno o un traslado puerta a puerta.'
      },
      cta: ['airport', 'nightArrival', 'klookArex']
    },
    {
      id: 'booking', m: '2026-12-09',
      kw: {
        en: ['restaurant', 'restaurants', 'reservation', 'reserve a table', 'reserve', 'book a table',
          'table for two', 'catchtable', 'queue', 'waiting list', 'walk in', 'walk-in', 'allergy', 'allergies',
          'korean number', 'phone number', 'dining'],
        ja: ['レストラン', '予約', 'キャッチテーブル', '順番待ち', 'アレルギー', '韓国の番号', '電話番号', '並ぶ'],
        tw: ['餐廳', '訂位', '預約', '候位', '過敏', '韓國號碼', '電話號碼', '排隊'],
        cn: ['餐厅', '订位', '预约', '候位', '过敏', '韩国号码', '电话号码', '排队'],
        es: ['restaurante', 'reserva', 'reservar', 'mesa', 'cola', 'lista de espera', 'alergia',
          'numero coreano', 'telefono']
      },
      a: {
        en: 'CATCHTABLE Global reserves without a Korean number (email, Google or Apple sign-in). Everywhere else, walk in before 18:00 or after 20:30 and put your name at the door.',
        ja: '韓国の番号なしで予約できるのはCATCHTABLE Globalです。それ以外は18:00前か20:30以降に行き、入口のリストに名前を書きます。',
        tw: '沒有韓國號碼也能訂位的是 CATCHTABLE Global。其他店多直接走進去：18:00 前或 20:30 後到，在門口候位表寫名字。',
        cn: '没有韩国号码也能订位的是 CATCHTABLE Global。其他店多半直接进去：18:00 前或 20:30 后到，在门口候位表写名字。',
        es: 'CATCHTABLE Global reserva sin número coreano. En el resto, llega antes de las 18:00 o después de las 20:30 y apunta tu nombre en la puerta.'
      },
      cta: ['restaurants', 'speak']
    },
    {
      id: 'entry', m: '2026-11-24',
      kw: {
        en: ['k-eta', 'keta', 'e-arrival', 'arrival card', 'visa', 'esim', 'e-sim', 'sim card', 'sim', 'data only',
          'roaming', 'immigration', 'passport', 'customs', 'entry'],
        ja: ['k-eta', 'ビザ', '入国', 'esim', 'sim', 'データ', 'パスポート', '入管', '税関'],
        tw: ['k-eta', '簽證', '入境', 'esim', 'sim', 'sim 卡', '網路', '護照', '海關'],
        cn: ['k-eta', '签证', '入境', 'esim', 'sim', 'sim 卡', '上网', '护照', '海关'],
        es: ['k-eta', 'visado', 'visa', 'entrada', 'esim', 'sim', 'datos', 'pasaporte', 'aduana']
      },
      a: {
        en: 'No K-ETA for the 22 exempt countries until 31 December 2027. The e-Arrival Card is free at e-arrivalcard.go.kr and opens 3 days before you fly.',
        ja: '免除対象の22か国・地域は2027年12月31日までK-ETA不要。e-Arrival Cardはe-arrivalcard.go.krで無料、出発3日前から入力できます。',
        tw: '22 個豁免國家與地區到 2027 年 12 月 31 日都不用 K-ETA。e-Arrival Card 在 e-arrivalcard.go.kr 免費，出發前 3 天開放填寫。',
        cn: '22 个豁免国家与地区到 2027 年 12 月 31 日都不用 K-ETA。e-Arrival Card 在 e-arrivalcard.go.kr 免费，出发前 3 天开放填写。',
        es: 'Los 22 países exentos no necesitan K-ETA hasta el 31 de diciembre de 2027. La e-Arrival Card es gratis en e-arrivalcard.go.kr y se abre 3 días antes del vuelo.'
      },
      cta: ['arrival', 'klookEsim']
    },
    {
      id: 'taxrefund', m: '2026-11-28',
      kw: {
        en: ['tax refund', 'taxfree', 'tax free', 'refund', 'tax', 'vat', 'tax back', 'tax rebate',
          'refund desk', 'refund counter', 'refund kiosk'],
        ja: ['税金', '税', '還付', '返金', '払い戻し', '免税', '消費税', 'タックスリファンド'],
        tw: ['退稅', '稅', '免稅', '退稅窗口', 'tax refund'],
        cn: ['退税', '税', '免税', '退税窗口', 'tax refund'],
        es: ['impuestos', 'reembolso', 'devolucion', 'iva', 'tax free', 'devolucion de iva']
      },
      a: {
        en: 'The VAT comes back at the till: ₩15,000 minimum in one store, passport original, about 5–8% back. ₩74,000 returns ₩3,000 where ₩75,000 returns ₩5,000.',
        ja: '付加価値税はレジで戻ります。1店舗15,000ウォン以上、パスポート原本、実質5〜8%。74,000ウォンは3,000ウォン、75,000ウォンなら5,000ウォンです。',
        tw: '增值稅在櫃檯退：單店滿 15,000 韓元、護照正本，實退約 5～8%。74,000 韓元退 3,000，75,000 韓元退 5,000。',
        cn: '增值税在柜台退：单店满 15,000 韩元、护照原件，实退约 5～8%。74,000 韩元退 3,000，75,000 韩元退 5,000。',
        es: 'El IVA se devuelve en la caja: mínimo 15.000 wones en una tienda, pasaporte original y un 5–8 % de vuelta. 74.000 devuelven 3.000 y 75.000 devuelven 5.000.'
      },
      cta: ['taxrefund']
    },
    {
      id: 'stay', m: '',
      kw: {
        en: ['where to stay', 'which area', 'which neighborhood', 'neighborhood to stay', 'hotel', 'hostel',
          'accommodation', 'place to stay', 'best area', 'area to stay', 'stay in seoul'],
        ja: ['宿', 'ホテル', 'どのエリア', '泊まる', 'ホステル', '宿泊'],
        tw: ['住宿', '飯店', '住哪', '哪一區', '旅館', '住哪裡'],
        cn: ['住宿', '酒店', '住哪', '哪个区', '旅馆', '住哪里'],
        es: ['donde alojarse', 'que zona', 'zona para alojarse', 'hotel', 'hostal', 'alojamiento', 'donde dormir',
          'donde me alojo', 'alojarme', 'donde quedarme', 'me alojo']
      },
      a: {
        en: 'First trip: Myeongdong — walkable to the palaces and the markets, and every airport bus stops there. Hongdae for the night, Seongsu for cafés.',
        ja: '初めてなら明洞。宮殿や市場まで歩け、空港バスもすべて停まります。夜は弘大、カフェは聖水です。',
        tw: '第一次來選明洞：走到宮殿與市場都方便，機場巴士全停。夜生活去弘大，咖啡去聖水。',
        cn: '第一次来选明洞：步行可到宫殿和市场，机场巴士都停。夜生活去弘大，咖啡去圣水。',
        es: 'Primera vez: Myeongdong, a pie de palacios y mercados y con todos los buses del aeropuerto. Para la noche, Hongdae; para cafeterías, Seongsu.'
      },
      cta: ['places', 'tripHotels']
    },
    {
      id: 'whatson', m: '2026-12-13',
      kw: {
        en: ['what’s on', 'what is on', 'anything on', 'happening', 'festival', 'festivals', 'lights',
          'tonight in seoul', 'today in seoul', 'this weekend', 'christmas market', 'seoul light'],
        ja: ['イベント', '祭り', 'ライトアップ', '今夜のソウル', '週末', 'クリスマス', '催し'],
        tw: ['活動', '慶典', '燈光', '今晚', '週末', '聖誕市集', '燈節'],
        cn: ['活动', '庆典', '灯光', '今晚', '周末', '圣诞市集', '灯节'],
        es: ['que hay hoy', 'que hacer hoy', 'eventos', 'festival', 'luces', 'fin de semana',
          'mercado navideno']
      },
      a: {
        en: 'Seoul Light Gwanghwamun runs 18:00–23:00 every night to 10 January, free, with the Christmas market on the south side of the square until 22:00.',
        ja: 'ソウルライト光化門は1月10日まで毎晩18:00〜23:00で無料、広場の南側のクリスマスマーケットは22:00までです。',
        tw: '首爾光化門燈光節到 1/10，每晚 18:00–23:00 免費，廣場南側的聖誕市集到 22:00。',
        cn: '首尔光化门灯光节到 1/10，每晚 18:00–23:00 免费，广场南侧的圣诞市集到 22:00。',
        es: 'Seoul Light Gwanghwamun se enciende cada noche de 18:00 a 23:00 hasta el 10 de enero, gratis, con el mercado navideño al sur de la plaza hasta las 22:00.'
      },
      cta: ['alerts']
    }
  ];

  /* ---------- keyword sets for the live questions ---------- */
  var KW = {
    todayish: ['today', 'tonight', 'right now', '오늘', '지금', '今日', '今夜', '今天', '今晚', 'hoy', 'ahora'],
    weather: ['weather', 'rain', 'raining', 'snow', 'temperature', 'forecast', 'how cold', 'how hot',
      'air quality', 'fine dust', 'dust', 'pm2.5',
      '天気', '雨', '雪', '気温', '大気', '空気', '天气', '下雨', '下雪', '气温', '雾霾', '空气', '天氣', '氣溫', '空氣',
      'tiempo', 'clima', 'lluvia', 'nieve', 'temperatura', 'frio', 'calor', 'aire'],
    whatson: ['what’s on', 'what is on', 'anything on', 'happening', 'festival', 'festivals', 'lights',
      'tonight in seoul', 'today in seoul', 'this weekend', 'christmas market', 'seoul light',
      'today', 'tonight', 'event', 'events', 'what to do', 'things to do',
      'strike', 'walkout', 'train strike', 'delays', 'cancelled',
      'イベント', '祭り', 'ライトアップ', '今夜のソウル', '週末', 'クリスマス', 'ストライキ', '遅延', '運休',
      '今日', '今夜',
      '活動', '慶典', '燈光', '今晚', '週末', '聖誕市集', '罷工', '誤點', '停駛', '今天', '今日',
      '活动', '庆典', '灯光', '周末', '圣诞市集', '罢工', '晚点', '停运', '今天', '今日',
      'que hay hoy', 'que hacer hoy', 'eventos', 'luces', 'fin de semana', 'mercado navideno',
      'hoy', 'esta noche', 'que hacer',
      'huelga', 'retraso', 'cancelado'],
    closed: ['open today', 'open now', 'is it open', 'still open', 'opening hours', 'hours today',
      'closed', 'close today', 'closed today', 'shut', 'holiday', 'public holiday', 'open', 'opening',
      'hours',
      '今日は休み', '営業', '開いてる', '閉館', '休館', '祝日', '休み', '休業',
      '今天開', '今天开', '營業', '营业', '閉館', '闭馆', '公休', '休息日', '假日', '開嗎', '有開', '开门', '休息',
      'abierto', 'cerrado', 'abre hoy', 'cierra', 'festivo', 'abre'],
    fresh: ['verified', 'verification', 'how often', 'updated', 'up to date', 'up-to-date', 'the latest',
      'how fresh', 'when was this', 'last checked', 'how many places',
      '最新', '更新', '検証', '確認', '多久', '更新', '驗證', '验证', '多久更新',
      'actualizado', 'al dia', 'cuando se actualizo', 'cuantas veces'],
    /* 'is Seongsu worth it' names a place and asks what I think of it — that should
       land on the area or the spot, not on whichever fare card happens to share a word */
    opinion: ['worth it', 'worthwhile', 'worth', 'recommend', 'recommended', 'should i go', 'is it good',
      'good for', 'popular',
      'おすすめ', 'お勧め', '行く価値', '人気',
      '值得', '推薦', '推荐', '好玩', '必去', '熱門', '热门',
      'vale la pena', 'recomiendas', 'recomendable', 'merece la pena'],
    /* how much is the airport: the fare answer, not the transit-card comparison */
    airportish: ['airport', 'incheon', 'arex', 'aeropuerto', '空港', '仁川', '机场', '機場', '공항'],    money: ['cost', 'costs', 'price', 'prices', 'how much', 'fare', 'fares', 'ticket price',
      'cuanto', 'cuánto', 'cuesta', 'precio', 'tarifa',
      '料金', 'いくら', '運賃', '价格', '價格', '多少钱', '多少錢', '費用', '요금', '비용'],
    /* a location question about a named place */
    where: ['where', 'where is', 'how do i get to', 'directions', 'address of', 'which exit',
      'どこ', '行き方', '住所', '어디', '어떻게 가', '哪里', '在哪', '怎麼去', '怎么去', '地址',
      'donde', 'como llegar', 'direccion']
  };

  /* ---------- state ---------- */
  var S = { spots: null, alerts: null, clos: null, boot: null, loaded: false, failed: false,
    spotIdx: null, areaIdx: null, t0: 0 };

  /* ---------- small helpers ---------- */
  function norm(s) {
    s = (s || '').toString();
    try { s = s.normalize('NFKC'); } catch (e) {}
    s = s.toLowerCase();
    try { s = s.normalize('NFD').replace(/[\u0300-\u036f]/g, ''); } catch (e) {}
    s = s.replace(/[\u2018\u2019\u02bc\u00b4]/g, "'").replace(/[\u201c\u201d]/g, '"');
    s = s.replace(/[^0-9a-z\u00c0-\u024f\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af\u3131-\u318e' ]+/g, ' ');
    return s.replace(/'/g, '').replace(/\s+/g, ' ').trim();
  }
  /* Hangul joins the no-word-break scripts: '카드' has to fire inside '교통카드'. */
  var CJK = /[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]/;
  function weight(k) { return (CJK.test(k) ? 1.6 : 1) * Math.min(k.length, 8); }
  /* a Latin keyword matches whole words only — 'clima' must not fire on 'climate card';
     a CJK keyword matches anywhere, because those scripts have no word breaks.
     A Latin word also starts and ends where CJK starts: 'T-moneyはどこ' has no
     space to lean on, and this is how a Japanese or Chinese visitor types it. */
  function hasKw(q, k) {
    if (CJK.test(k)) return q.indexOf(k) !== -1;
    var i = q.indexOf(k);
    while (i !== -1) {
      var before = i === 0 ? ' ' : q.charAt(i - 1);
      var after = q.charAt(i + k.length) || ' ';
      if ((before === ' ' || CJK.test(before)) && (after === ' ' || CJK.test(after))) return true;
      i = q.indexOf(k, i + 1);
    }
    return false;
  }
  function score(q, list) {
    var s = 0;
    for (var i = 0; i < list.length; i++) {
      var k = norm(list[i]);
      if (k && hasKw(q, k)) s += weight(k);
    }
    return s;
  }
  function parts(iso) { var m = /^(\d{4})-(\d{2})-(\d{2})/.exec(iso || ''); return m ? [+m[1], +m[2], +m[3]] : null; }
  function fmtUTC(y, m, d) {
    var dt = new Date(Date.UTC(y, m - 1, d));
    y = dt.getUTCFullYear(); m = dt.getUTCMonth() + 1; d = dt.getUTCDate();
    return y + '-' + (m < 10 ? '0' : '') + m + '-' + (d < 10 ? '0' : '') + d;
  }
  function ymdShift(iso, n) { var p = parts(iso); return p ? fmtUTC(p[0], p[1], p[2] + n) : iso; }
  function dowOf(iso) { var p = parts(iso); return p ? new Date(Date.UTC(p[0], p[1] - 1, p[2])).getUTCDay() : 0; }
  function nthOf(iso) { var p = parts(iso); return p ? Math.floor((p[2] - 1) / 7) + 1 : 1; }
  function todayISO() {
    try {
      var d = new Date().toLocaleDateString('en-CA', { timeZone: 'Asia/Seoul' });
      if (/^\d{4}-\d{2}-\d{2}$/.test(d)) return d;
    } catch (e) {}
    var n = new Date();
    return fmtUTC(n.getFullYear(), n.getMonth() + 1, n.getDate());
  }
  var MON = { en: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
    es: ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic'] };
  function shortDate(iso) {
    var p = parts(iso); if (!p) return '';
    var l = L();
    if (l === 'ja' || l === 'tw' || l === 'cn') return p[1] + '/' + p[2];
    return p[2] + ' ' + (MON[l] || MON.en)[p[1] - 1];
  }
  function clockOf(isoTs) {
    var m = /^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})/.exec(isoTs || '');
    return m ? m[1] + '-' + m[2] + '-' + m[3] + ' ' + m[4] + ':' + m[5] : '';
  }
  function verifiedDate() { return (S.spots && S.spots.meta && S.spots.meta.verifiedDate) || ''; }
  function esc(s) { return (s || '').toString(); }

  function spotName(s) {
    var l = L();
    if (l === 'cn') return s.cn || s.en;
    if (l === 'tw') return s.zh || s.en;
    if (l === 'ja') return s.ja || s.en;
    return s.en;
  }
  function spotAddr(s) {
    var l = L();
    if (l === 'cn') return s.addrCn || s.addr;
    if (l === 'tw') return s.addrZh || s.addr;
    if (l === 'ja') return s.addrJa || s.addr;
    return s.addr;
  }
  function spotNotice(s) {
    var n = s.notice; if (!n) return '';
    var l = L();
    if (l === 'cn') return n.cn || n.en;
    if (l === 'tw') return n.zh || n.en;
    if (l === 'ja') return n.ja || n.en;
    if (l === 'es') return n.es || n.en;
    return n.en;
  }
  function grpName(city, g) {
    var d = S.spots || {}, l = L();
    var tab = l === 'cn' ? d.groupsCn : (l === 'tw' ? d.groupsZh : (l === 'ja' ? d.groupsJa : null));
    var v = tab && tab[city] && tab[city][g];
    return v || g;
  }
  /* the short category labels /hub/nearby/ shows, so a Chinese card never
     falls back to the English cats table in spots.json */
  var CAT = {
    food: { en: 'Eat & Drink', ja: '食事', tw: '餐飲', cn: '餐饮', es: 'Comer y beber' },
    cafe: { en: 'Cafes', ja: 'カフェ', tw: '咖啡', cn: '咖啡', es: 'Cafeterías' },
    market: { en: 'Markets', ja: '市場', tw: '市場', cn: '市场', es: 'Mercados' },
    culture: { en: 'Culture', ja: '文化', tw: '文化', cn: '文化', es: 'Cultura' },
    indoor: { en: 'Rain-proof', ja: '雨の日', tw: '雨天', cn: '雨天', es: 'Con lluvia' },
    beauty: { en: 'Beauty', ja: 'コスメ', tw: '美妝', cn: '美妆', es: 'Belleza' },
    kpop: { en: 'K-Pop', ja: 'K-POP', tw: 'K-POP', cn: 'K-POP', es: 'K-Pop' },
    transit: { en: 'Transit', ja: '交通', tw: '交通', cn: '交通', es: 'Transporte' }
  };
  function catName(c) {
    var l = L(), m = CAT[c];
    if (m) return m[l] || m.en;
    var cats = (S.spots && S.spots.cats) || {};
    return cats[c] || c;
  }
  function noticeLive(s, iso) {
    var n = s.notice; if (!n) return false;
    if (n.kind === 'season-ended') return true;
    if (n.kind === 'closure' || n.kind === 'event') return !!(n.from && iso >= n.from && (!n.to || iso <= n.to));
    return (n.from ? iso >= n.from : true) && (!n.to || iso <= n.to);
  }

  /* ---------- closures: the same rule the /hub/nearby/ date filter uses ---------- */
  function holidayOf(iso) {
    var a = (S.clos && S.clos.holidays) || [];
    for (var i = 0; i < a.length; i++) if (a[i].date === iso) return a[i];
    return null;
  }
  function holMatch(list, h) {
    if (!list || !h) return false;
    for (var i = 0; i < list.length; i++) {
      var k = list[i];
      if (k === 'ph') return true;
      if (k === 'lunar' && h.kind.indexOf('lunar') === 0) return true;
      if (k === h.kind) return true;
    }
    return false;
  }
  function shiftedTo(c, iso) {
    if (!c.w) return false;
    for (var k = 1; k <= 6; k++) {
      var h = ymdShift(iso, -k);
      if (!holidayOf(h)) continue;
      if (c.w.indexOf(dowOf(h)) === -1) continue;
      if (c.nth && c.nth.indexOf(nthOf(h)) === -1) continue;
      var all = true;
      for (var j = 1; j < k; j++) { if (!holidayOf(ymdShift(iso, -j))) { all = false; break; } }
      return all;
    }
    return false;
  }
  function closureOf(s, iso) {
    var n = s.notice;
    if (n && n.kind === 'closure' && n.from && iso >= n.from && (!n.to || iso <= n.to)) return { k: 'notice' };
    var c = S.clos && S.clos.spots && S.clos.spots[s.no];
    if (!c) return null;
    var wd = dowOf(iso), h = holidayOf(iso);
    if (h && holMatch(c.hol, h)) return { k: 'hol', h: h };
    if (c.w && c.w.indexOf(wd) !== -1 && (!c.nth || c.nth.indexOf(nthOf(iso)) !== -1)) {
      if (c.shift && h) return null;
      return { k: 'wk', wd: wd };
    }
    if (c.shift && !h && shiftedTo(c, iso)) return { k: 'wk', wd: wd, moved: true };
    return null;
  }

  /* ---------- the live files ---------- */
  function getJSON(url) {
    return fetch(url, { credentials: 'same-origin' })
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); });
  }
  function loadLive() {
    if (S.boot) return S.boot;
    if (!window.fetch) { S.failed = true; return Promise.resolve(); }
    var d = todayISO();
    S.t0 = Date.now();
    var jobs = [
      getJSON(DATA + 'spots.json?d=' + d).then(function (j) { S.spots = j; buildIndex(); }, function () { S.failed = true; }),
      getJSON(DATA + 'today-alerts.json?d=' + d).then(function (j) { S.alerts = j; }, function () { S.failed = true; }),
      getJSON(DATA + 'spot-closures.json?d=' + d).then(function (j) { S.clos = j; }, function () { S.failed = true; })
    ];
    S.boot = Promise.all(jobs).then(function () {
      S.loaded = true;
      paintBadge();
      liveEvent();
    });
    /* the panel never waits on a slow network for more than 4 seconds */
    return Promise.race([S.boot, new Promise(function (res) { setTimeout(res, 4000); })]);
  }
  function liveEvent() {
    track('ktb_chat_live', {
      language: L(), spots_verified: verifiedDate(),
      alerts_live: activeAlerts().length, load_ms: Date.now() - S.t0
    });
  }

  function buildIndex() {
    var spots = (S.spots && S.spots.spots) || [];
    var STOP = {};
    ('the and of park market museum station alley street palace temple tower cafe coffee hotel center centre ' +
      'square bridge village beach island hall garden store bookstore restaurant food house gate river ' +
      'mountain district seoul busan jeju incheon south north korea subway coin level ' +
      'floor free handmade best').split(' ').forEach(function (w) { STOP[w] = 1; });
    var idx = [];
    function push(tok, s) {
      tok = norm(tok);
      if (!tok || tok.length < 2) return;
      if (!CJK.test(tok) && tok.length < 4) return;
      if (STOP[tok]) return;
      idx.push({ t: tok, s: s });
    }
    for (var i = 0; i < spots.length; i++) {
      var s = spots[i];
      [s.en, s.cn, s.zh, s.ja].forEach(function (n) {
        if (!n) return;
        push(n, s);
        n.split(/[\s,&()\/\u00b7\u30fb\uff08\uff09\u3010\u3011\u300c\u300d\u3001\uff0c\u3002\uff0f\uff06]+/).forEach(function (w) { push(w, s); });
      });
    }
    S.spotIdx = idx;

    /* areas: the grp names in all four spellings, one entry per city+grp */
    var areas = [], groups = (S.spots && S.spots.groups) || {};
    var tabs = { en: null, cn: (S.spots || {}).groupsCn, tw: (S.spots || {}).groupsZh, ja: (S.spots || {}).groupsJa };
    Object.keys(groups).forEach(function (city) {
      Object.keys(groups[city]).forEach(function (g) {
        var names = [g];
        ['cn', 'tw', 'ja'].forEach(function (l) { var v = tabs[l] && tabs[l][city] && tabs[l][city][g]; if (v) names.push(v); });
        var toks = [];
        names.forEach(function (n) {
          toks.push(norm(n));
          norm(n).split(/[\s&\u00b7\u30fb\uff08\uff09\u3001\uff0c]+/).forEach(function (w) { if (w) toks.push(w); });
        });
        areas.push({ city: city, grp: g, toks: toks, n: groups[city][g] });
      });
    });
    S.areaIdx = areas;

    /* one-word place kinds — 'palace', 'tower', 'museum' — that appear inside a
       name but are not a name of their own */
    var hit = [];
    for (var j = 0; j < spots.length; j++) {
      var words = (spots[j].en || '').toLowerCase().split(/[^a-z0-9]+/), seen = {};
      for (var k = 0; k < words.length; k++) {
        var w = words[k];
        if (w.length < 5 || seen[w] || HITSTOP[w]) continue;
        seen[w] = 1;
        hit.push({ t: w, s: spots[j] });
      }
    }
    S.hitIdx = hit;
  }
  /* the three cities of the pack, in the five spellings a visitor may type */
  var CITY_TOK = {
    Seoul: ['seoul', 'soul', 'seul', '\u9996\u5c14', '\u9996\u723e', '\u30bd\u30a6\u30eb'],
    Busan: ['busan', 'pusan', '\u91dc\u5c71', '\u30d7\u30b5\u30f3'],
    Jeju: ['jeju', 'cheju', '\u6d4e\u5dde', '\u6fdf\u5dde', '\u6e08\u5dde', '\u30c1\u30a7\u30b8\u30e5']
  };
  var CITY_NAME = {
    Seoul: { en: 'Seoul', ja: '\u30bd\u30a6\u30eb', tw: '\u9996\u723e', cn: '\u9996\u5c14', es: 'Se\u00fal' },
    Busan: { en: 'Busan', ja: '\u30d7\u30b5\u30f3', tw: '\u91dc\u5c71', cn: '\u91dc\u5c71', es: 'Busan' },
    Jeju: { en: 'Jeju', ja: '\u6e08\u5dde', tw: '\u6fdf\u5dde', cn: '\u6d4e\u5dde', es: 'Jeju' }
  };
  var CITIES = ['seoul', 'busan', 'jeju', 'incheon', 'korea', 'seul', 'pusan', 'cheju',
    '\u9996\u5c14', '\u9996\u723e', '\u30bd\u30a6\u30eb', '\u91dc\u5c71', '\u30d7\u30b5\u30f3',
    '\u6d4e\u5dde', '\u6fdf\u5dde', '\u6e08\u5dde', '\u30c1\u30a7\u30b8\u30e5'];
  /* words that are a place kind rather than a name: 'palace' should find the two
     palaces, 'station' should not find every station in every name */
  var HITSTOP = {};
  ('seoul busan jeju incheon korea street station district center centre seouls main old').split(' ')
    .forEach(function (w) { HITSTOP[w] = 1; });
  function findCity(q) {
    var groups = (S.spots && S.spots.groups) || {};
    for (var c in CITY_TOK) {
      var toks = CITY_TOK[c];
      for (var i = 0; i < toks.length; i++) {
        if (!groups[c]) continue;
        if (hasKw(q, toks[i])) {
          var n = 0, areas = 0;
          for (var g in groups[c]) { n += groups[c][g]; areas++; }
          return { city: c, n: n, areas: areas };
        }
      }
    }
    return null;
  }

  function findSpot(q) {
    if (!S.spotIdx) return null;
    var best = null, bl = 0;
    for (var i = 0; i < S.spotIdx.length; i++) {
      var e = S.spotIdx[i];
      if (e.t.length <= bl) continue;
      if (hasKw(q, e.t)) { best = { s: e.s, len: e.t.length, tok: e.t }; bl = e.t.length; }
    }
    return best;
  }
  function findArea(q) {
    if (!S.areaIdx) return null;
    var best = null, bl = 0;
    for (var i = 0; i < S.areaIdx.length; i++) {
      var a = S.areaIdx[i];
      for (var j = 0; j < a.toks.length; j++) {
        var tok = a.toks[j];
        if (tok.length < 2) continue;
        if (!CJK.test(tok) && tok.length < 5) continue;  /* 'seoul'/'busan' are not areas */
        if (CITIES.indexOf(tok) !== -1) continue;
        if (tok.length > bl && hasKw(q, tok)) { best = { a: a, len: tok.length, tok: tok }; bl = tok.length; }
      }
    }
    return best;
  }
  /* a place kind typed as one word: 'palace' → the two palaces */
  function findHits(q) {
    if (!S.hitIdx) return null;
    var out = [], seen = {};
    for (var i = 0; i < S.hitIdx.length; i++) {
      var e = S.hitIdx[i];
      if (seen[e.s.no] || !hasKw(q, e.t)) continue;
      seen[e.s.no] = 1; out.push(e.s);
      if (out.length >= 4) break;
    }
    return out.length ? out : null;
  }
  /* 'cafe', 'food', 'market' — a category of the 109, not one of them */
  function findCat(q) {
    var best = null, bs = 0;
    Object.keys(CATQ).forEach(function (c) {
      var s = score(q, CATQ[c]);
      if (s > bs) { bs = s; best = c; }
    });
    return bs > 0 ? best : null;
  }
  function activeAlerts() {    if (!S.alerts || !S.alerts.alerts) return [];
    var d = todayISO(), out = [];
    for (var i = 0; i < S.alerts.alerts.length; i++) {
      var a = S.alerts.alerts[i];
      if (a.from && d < a.from) continue;
      if (a.to && d > a.to) continue;
      out.push(a);
    }
    out.sort(function (x, y) { var px = typeof x.priority === "number" ? x.priority : 9, py = typeof y.priority === "number" ? y.priority : 9; return px - py; });
    return out;
  }
  function alertText(a, k) {
    var l = L();
    return (a[k] && (a[k][l] || a[k].en)) || '';
  }
  function alertHref(a) {
    var l = L();
    var h = (a.href && (a.href[l] || a.href.en)) || '/alerts/';
    return h;
  }
  function weatherToday() {
    var w = S.alerts && S.alerts.weather;
    if (!w || !w.for || w.for !== todayISO()) return null;
    return w;
  }

  /* ---------- the answer: which one this question gets ----------
     Short queries are the normal case, not the exception: one word typed is read
     as a deliberate short question and the keyword bar falls, then a category, a
     place word and finally a greeting have their turn before the fallback. */
  function pick(q) {
    var n = norm(q);
    if (!n) return { k: 'none' };
    var one = n.indexOf(' ') === -1;
    var thr = one ? 1.5 : 3;
    if (score(n, KW.weather) >= thr) return { k: 'weather' };
    var asksClosed = score(n, KW.closed) >= thr;
    var sp = findSpot(n), ar = findArea(n);
    /* 'Gyeongbokgung today' is a question about that place today, not the city list;
       'today in Seoul' is about the city, so a city word switches this off */
    var cityWord = false;
    for (var ci = 0; ci < CITIES.length; ci++) { if (hasKw(n, CITIES[ci])) { cityWord = true; break; } }
    if (sp && !cityWord && score(n, KW.todayish) >= thr) return { k: 'spotopen', s: sp.s };
    if (asksClosed) return sp ? { k: 'spotopen', s: sp.s } : { k: 'closed' };
    if (score(n, KW.whatson) >= thr) return { k: 'whatson' };
    /* one word typed that names a kind of place: 'cafe' is the 15 cafés, not the
       one café whose name happens to contain the word */
    if (one) {
      var catOne = findCat(n);
      if (catOne && score(n, CATQ[catOne]) >= 3) return { k: 'cat', c: catOne };
    }
    /* an area or a place named together with an opinion word belongs to that place */
    if ((sp || ar) && score(n, KW.opinion) >= thr) {
      if (sp && ar) return (ar.a.toks.indexOf(sp.tok) !== -1) ? { k: 'area', a: ar.a } : { k: 'spot', s: sp.s };
      return sp ? { k: 'spot', s: sp.s } : { k: 'area', a: ar.a };
    }
    /* 'where is Olive Young' asks for the shop, not the phrase card that shares its name */
    if (sp && score(n, KW.where) >= thr) {
      if (!ar || ar.a.toks.indexOf(sp.tok) === -1) return { k: 'spot', s: sp.s };
    }
    /* 'how much is the airport' is the airport fare, not the Climate Card */
    if (KB_ID.airport && score(n, KW.airportish) >= thr && score(n, KW.money) >= thr) {
      return { k: 'kb', kb: KB_ID.airport };
    }
    var best = null, bs = 0, l = L();
    for (var i = 0; i < KB.length; i++) {
      var mine = score(n, KB[i].kw[l] || []);
      var other = 0;
      Object.keys(KB[i].kw).forEach(function (oL) { if (oL !== l) other += score(n, KB[i].kw[oL]); });
      var s2 = mine + other * 0.4;
      if (s2 > bs) { bs = s2; best = KB[i]; }
    }
    if (best && bs >= thr) return { k: 'kb', kb: best };
    /* 'Myeongdong' alone lists the district; 'Onion Seongsu' opens the place;
       '\u9996\u5c14\u7ad9\u50a8\u7269\u67dc' names the locker card, not the station area */
    if (sp && ar) return (ar.a.toks.indexOf(sp.tok) !== -1) ? { k: 'area', a: ar.a } : { k: 'spot', s: sp.s };
    if (sp) return { k: 'spot', s: sp.s };
    if (ar) return { k: 'area', a: ar.a };
    var ct = findCity(n);
    if (ct) return { k: 'city', c: ct };
    var cat = findCat(n);
    if (cat) return { k: 'cat', c: cat };
    if (score(n, KW.fresh) >= thr) return { k: 'fresh' };
    var hits = findHits(n);
    if (hits) return { k: 'hits', h: hits };
    if (score(n, HELLO) >= (one ? 1.5 : 3)) return { k: 'hello' };
    return { k: 'none' };
  }
  function allKw(kb) {
    var out = [];
    Object.keys(kb.kw).forEach(function (l) { out = out.concat(kb.kw[l]); });
    return out;
  }
  var KB_ID = {};
  for (var ki = 0; ki < KB.length; ki++) KB_ID[KB[ki].id] = KB[ki];

  /* ---------- cards ---------- */
  var el = {};
  function make(tag, cls) { var n = document.createElement(tag); if (cls) n.className = cls; return n; }

  function addBtns(box, btns) {
    if (!btns || !btns.length) return;
    var wrap = make('div', 'kc-btns');
    for (var i = 0; i < btns.length; i++) {
      var b = btns[i];
      var a = make('a', 'kc-b');
      a.href = b.href;
      if (b.partner) {
        a.setAttribute('data-ktb-partner', b.partner);
        a.rel = 'sponsored noopener';
        a.target = '_blank';
      }
      a.appendChild(document.createTextNode(b.label));
      /* ↗ is for a page that leaves the site; a page of ours gets a plain arrow */
      var ar = make('span', 'kc-ar');
      ar.textContent = (/^https?:/i.test(b.href) ? '↗' : '→');
      a.appendChild(ar);
      if (b.topic) a.setAttribute('data-topic', b.topic);
      wrap.appendChild(a);
    }
    box.appendChild(wrap);
  }
  /* the one-tap follow-ups inside an answer: a tap asks that question outright */
  function addFollow(box, items) {
    if (!items || !items.length) return;
    var wrap = make('div', 'kc-fw');
    for (var i = 0; i < items.length; i++) {
      var b = make('button', 'kc-f');
      b.type = 'button';
      b.textContent = items[i][1];
      b.setAttribute('data-topic', items[i][0]);
      (function (id, label) {
        b.addEventListener('click', function () { ask(label, id); });
      })(items[i][0], items[i][1]);
      wrap.appendChild(b);
    }
    box.appendChild(wrap);
  }
  function ctaButton(key, topic) {
    var b = B[key];
    var l = L();
    return {
      label: (b.t[l] || b.t.en), href: bhref(b, l),
      partner: b.p ? (b.p.indexOf('klook') === 0 ? 'klook' : 'trip') : '',
      tag: b.tag || '', topic: topic
    };
  }
  function maps(s) {
    var out = [];
    if (/^https:\/\//.test(s.naver || '')) out.push({ label: 'Naver Map', href: s.naver });
    if (/^https:\/\//.test(s.google || '')) out.push({ label: 'Google Maps', href: s.google });
    return out;
  }
  function card(opts) {
    var wrap = make('div', 'kc-a');
    if (opts.lede) { var ld = make('p', 'kc-lede'); ld.textContent = opts.lede; wrap.appendChild(ld); }
    if (opts.name) {
      var nm = make('p');
      var b = make('b'); b.textContent = opts.name; nm.appendChild(b);
      if (opts.nameSub) { var sm = make('span', 'kc-sub'); sm.textContent = opts.nameSub; nm.appendChild(sm); }
      wrap.appendChild(nm);
    }
    (opts.paras || []).forEach(function (txt) {
      var p = make('p'); p.textContent = txt; wrap.appendChild(p);
    });
    if (opts.note) { var nt = make('span', 'kc-nt'); nt.textContent = opts.note; wrap.appendChild(nt); }
    if (opts.meta) {
      var m = make('p', 'kc-m');
      var ok = make('span', 'kc-ok'); ok.textContent = '✓';
      m.appendChild(ok);
      m.appendChild(document.createTextNode(' ' + opts.meta));
      wrap.appendChild(m);
    }
    addBtns(wrap, opts.btns);
    addFollow(wrap, opts.follow);
    return wrap;
  }

  function scroll() {
    if (el.msgs) el.msgs.scrollTop = el.msgs.scrollHeight;
  }
  function pushUser(text) {
    var u = make('div', 'kc-u'); u.textContent = text; el.msgs.appendChild(u); scroll();
  }
  function pushNode(n) { el.msgs.appendChild(n); scroll(); }
  function typing() {
    var d = make('div', 'kc-a kc-typing');
    d.innerHTML = '<i></i><i></i><i></i>';
    return d;
  }

  /* ---------- the answers ---------- */
  function aWeather() {
    var w = weatherToday();
    if (!w) return card({ lede: t('today'), paras: [t('noWeather')], btns: [todayBtn()] });
    var l = L(), td = w.today, tm = w.tomorrow;
    var word = (td.word && (td.word[l] || td.word.en)) || td.condition || '';
    var paras = [td.icon + ' ' + word + ' · ' + td.low + '°–' + td.high + '°'];
    if (tm && tm.word) {
      var w2 = tm.word[l] || tm.word.en;
      paras.push(tm.icon + ' ' + w2 + ' · ' + tm.low + '°–' + tm.high + '°');
    }
    return card({ lede: t('today'), paras: paras, meta: t('ok') + ' ' + clockOf(w.fetched), btns: [todayBtn()] });
  }
  function todayBtn() {
    var l = L(), h = { en: '/en/alerts/', ja: '/ja/alerts/', tw: '/tw/alerts/', cn: '/cn/alerts/', es: '/es/alerts/' }[l] || '/alerts/';
    return { label: t('more'), href: h };
  }
  function aWhatson() {
    var l = L(), list = activeAlerts(), w = weatherToday();
    if (!S.alerts) {
      var kb = KB_ID.whatson;
      return card({ lede: t('today'), paras: [(kb.a[l] || kb.a.en), t('liveoff')], meta: t('ok') + ' ' + kb.m, btns: [todayBtn()] });
    }
    var paras = [];
    if (w && w.today) {
      var word = (w.today.word && (w.today.word[l] || w.today.word.en)) || '';
      paras.push(w.today.icon + ' ' + word + ' · ' + w.today.low + '°–' + w.today.high + '°');
    }
    if (!list.length) paras.push(t('noneyet'));
    for (var i = 0; i < list.length && i < 2; i++) {
      var a = list[i];
      var when = alertText(a, 'when'), brief = alertText(a, 'brief');
      paras.push('• ' + (when ? when + ' — ' : '') + brief);
    }
    var meta = t('ok') + ' ' + ((S.alerts.meta && S.alerts.meta.updated) || '') + ' · ' + list.length + ' ' + t('items');
    var btns = [], more = todayBtn();
    if (list[0]) {
      var lbl = alertText(list[0], 'linkText'), h = alertHref(list[0]);
      if (lbl && h !== more.href) btns.push({ label: lbl, href: h });
    }
    btns.push(more);
    return card({ lede: t('today'), paras: paras, meta: meta, btns: btns });
  }
  function holName(h) { var l = L(); return (h && h.n && (h.n[l] || h.n.en)) || ''; }
  /* what the closure file says about this spot, or null when the file has no entry */
  function closureKnown(s) { return !!(S.clos && S.clos.spots && S.clos.spots[s.no]); }
  function aClosed() {
    var iso = todayISO(), spots = (S.spots && S.spots.spots) || [];
    if (!S.spots) return card({ lede: t('today'), paras: [t('liveoff')], btns: [ctaButton('places', 'closed')] });
    var names = [];
    if (S.clos) {
      for (var i = 0; i < spots.length; i++) {
        var c = closureOf(spots[i], iso);
        if (c) names.push(spotName(spots[i]) + ' (' + (c.k === 'hol' ? holName(c.h) : t('wd')[c.wd]) + ')');
      }
    }
    var paras = names.length ? [t('shut') + ': ' + names.join(' · ')] : [t('noShut')];
    return card({ lede: t('today'), paras: paras,
      meta: t('ok') + ' ' + verifiedDate(), btns: [ctaButton('places', 'closed')] });
  }
  function aSpotOpen(s) {
    var iso = todayISO(), paras = [];
    if (closureKnown(s)) {
      var c = closureOf(s, iso);
      paras.push(c ? (t('shut') + ' · ' + (c.k === 'hol' ? holName(c.h) : t('wd')[c.wd])) : t('openNow'));
    }
    if (s.notice && noticeLive(s, iso)) paras.push(spotNotice(s));
    return card({ lede: t('place'), name: spotName(s), nameSub: grpName(s.city, s.grp) + ' · ' + catName(s.cat),
      paras: paras, meta: t('ok') + ' ' + (s.verified || verifiedDate()),
      btns: [ctaButton('places', 'spot')].concat(maps(s)) });
  }
  function aSpot(s) {
    var iso = todayISO(), paras = [];
    if (closureKnown(s)) {
      var c = closureOf(s, iso);
      if (c) paras.push(t('shut') + ' · ' + (c.k === 'hol' ? holName(c.h) : t('wd')[c.wd]));
    }
    if (s.notice && noticeLive(s, iso)) paras.push(spotNotice(s));
    var meta = t('ok') + ' ' + (s.verified || verifiedDate());
    return card({
      lede: t('place'), name: spotName(s),
      nameSub: grpName(s.city, s.grp) + ' · ' + catName(s.cat) + ' · ' + (spotAddr(s) || ''),
      paras: paras, meta: meta, btns: [ctaButton('places', 'spot')].concat(maps(s))
    });
  }
  function aArea(a) {
    var l = L(), spots = (S.spots && S.spots.spots) || [], names = [], free = null;
    var fp = (S.spots && S.spots.meta && S.spots.meta.freePreview) || null,
      freeSet = {};
    if (fp && fp.free) for (var k = 0; k < fp.free.length; k++) freeSet[fp.free[k]] = 1;
    for (var i = 0; i < spots.length; i++) {
      var s = spots[i];
      if (s.city !== a.city || s.grp !== a.grp) continue;
      names.push(spotName(s));
      if (freeSet[s.no] && !free) free = spotName(s);
    }
    var paras = [];
    if (names.length) paras.push(names.slice(0, 4).join(' · ') + (names.length > 4 ? ' …' : ''));
    if (free) paras.push(t('freeOne') + ': ' + free);
    return card({
      lede: t('area'), name: grpName(a.city, a.grp),
      nameSub: a.n + ' ' + t('placesN'), paras: paras,
      meta: t('ok') + ' ' + verifiedDate(), btns: [ctaButton('places', 'area')]
    });
  }
  function aCity(ct) {
    var groups = (S.spots && S.spots.groups) || {}, list = [], l = L();
    for (var g in groups[ct.city]) list.push([grpName(ct.city, g), groups[ct.city][g]]);
    list.sort(function (x, y) { return y[1] - x[1]; });
    var top = list.slice(0, 4).map(function (x) { return x[0] + ' (' + x[1] + ')'; }).join(' · ');
    return card({
      lede: t('area'), name: ((CITY_NAME[ct.city] || {})[l] || ct.city),
      nameSub: ct.n + ' ' + t('placesN'), paras: [top],
      meta: t('ok') + ' ' + verifiedDate(), btns: [ctaButton('places', 'city')]
    });
  }
  function aCat(c) {
    var l = L(), spots = (S.spots && S.spots.spots) || [];
    if (!S.spots) return card({ lede: t('place'), paras: [t('liveoff')], btns: [ctaButton('places', 'cat')] });
    var seoul = [], all = [], byCity = {};
    for (var i = 0; i < spots.length; i++) {
      if (spots[i].cat !== c) continue;
      all.push(spots[i]);
      byCity[spots[i].city] = (byCity[spots[i].city] || 0) + 1;
      if (spots[i].city === 'Seoul') seoul.push(spots[i]);
    }
    if (!all.length) return aNone();
    var list = (seoul.length ? seoul : all).slice(0, 4).map(spotName);
    var bits = ['Seoul', 'Busan', 'Jeju'].filter(function (ct) { return byCity[ct]; })
      .map(function (ct) { return byCity[ct] + ' ' + ((CITY_NAME[ct] || {})[l] || ct); });
    return card({
      lede: t('place'), name: catName(c),
      nameSub: all.length + ' ' + t('placesN') + ' · ' + bits.join(' · '),
      paras: [list.join(' · ')], meta: t('ok') + ' ' + verifiedDate(),
      btns: [ctaButton('places', 'cat')]
    });
  }
  function aHits(list) {
    return card({
      lede: t('place'), paras: [list.map(spotName).join(' · ')],
      meta: t('ok') + ' ' + verifiedDate(), btns: [ctaButton('places', 'hits')]
    });
  }
  function aHello() { return card({ paras: [t('greet')], follow: fbChips() }); }
  function fbChips() {
    var l = L();
    return (FB[l] || FB.en).map(function (x) { return [x[0], x[1]]; });
  }
  function aFresh() {
    var meta = (S.spots && S.spots.meta) || {}, cov = meta.verifiedCoverage || null;
    var paras = [];
    if (meta.verifiedDate) {
      paras.push(t('ok') + ' ' + meta.verifiedDate + (cov && cov.checked ? ' · ' + cov.checked + '/' + cov.total : ''));
    }
    var al = activeAlerts();
    if (S.alerts && S.alerts.meta) paras.push(t('today') + ': ' + (S.alerts.meta.updated || '') + ' · ' + al.length + ' ' + t('items'));
    if (!paras.length) paras.push(t('liveoff'));
    return card({ paras: paras, btns: [ctaButton('places', 'fresh'), todayBtn()] });
  }
  function aKb(kb) {
    var l = L();
    var btns = (kb.cta || []).map(function (k) { return ctaButton(k, kb.id); });
    var fl = (kb.follow || []).map(function (id) {
      return [id, (FOLLOW[id] || {})[l] || id];
    });
    return card({ paras: [kb.a[l] || kb.a.en], meta: (kb.m ? t('ok') + ' ' + kb.m : t('ok') + ' ' + verifiedDate()),
      btns: btns, follow: fl });
  }
  function aNone() {
    return card({ paras: [t('fallback')], meta: verifiedDate() ? t('ok') + ' ' + verifiedDate() : '',
      btns: [ctaButton('places', 'none')], follow: fbChips() });
  }

  /* turn a pick into a node, fetching the live files when the answer needs one */
  function render(choice) {
    var live = ['whatson', 'weather', 'closed', 'spotopen', 'spot', 'area', 'city', 'fresh', 'cat', 'hits']
      .indexOf(choice.k) !== -1;
    if (live && !S.loaded && !S.failed) {
      return { node: typing(), ready: loadLive().then(function () { return renderNow(choice); }) };
    }
    return { node: renderNow(choice) };
  }
  function renderNow(choice) {
    switch (choice.k) {
      case 'weather': return aWeather();
      case 'whatson': return aWhatson();
      case 'closed': return aClosed();
      case 'spotopen': return aSpotOpen(choice.s);
      case 'spot': return aSpot(choice.s);
      case 'area': return aArea(choice.a);
      case 'city': return aCity(choice.c);
      case 'fresh': return aFresh();
      case 'cat': return aCat(choice.c);
      case 'hits': return aHits(choice.h);
      case 'hello': return aHello();
      case 'kb': return aKb(choice.kb);
      default: return aNone();
    }
  }

  /* ---------- asking ---------- */
  function topicOf(choice) {
    switch (choice.k) {
      case 'kb': return choice.kb.id;
      case 'whatson': return 'whatson';
      case 'weather': return 'weather';
      case 'closed': return 'closed-today';
      case 'spotopen': return 'spot-open';
      case 'spot': return 'spot';
      case 'area': return 'area';
      case 'city': return 'city';
      case 'fresh': return 'freshness';
      case 'cat': return 'cat-' + choice.c;
      case 'hits': return 'name-hit';
      case 'hello': return 'hello';
      default: return 'none';
    }
  }
  function forcedChoice(f) {
    if (!f) return null;
    if (KB_ID[f]) return { k: 'kb', kb: KB_ID[f] };
    if (f === 'whatson' || f === 'weather' || f === 'closed' || f === 'fresh') return { k: f };
    return null;
  }
  function ask(text, forced) {
    var q = (text || '').trim();
    if (!q) return;
    if (el.chips) el.chips.hidden = true;
    el.input.value = '';
    pushUser(q);
    var choice = forcedChoice(forced) || pick(q);
    track('ktb_chat_ask', {
      question_text: q.slice(0, 80), matched_topic: topicOf(choice), language: L(),
      live: (choice.k !== 'kb') ? 1 : 0
    });
    var out = render(choice);
    pushNode(out.node);
    if (out.ready) {
      out.ready.then(function (node) {
        if (out.node && out.node.parentNode) out.node.parentNode.replaceChild(node, out.node);
        else pushNode(node);
        scroll();
      });
    }
  }

  /* ---------- GA4 ---------- */
  function track(name, params) {
    try { if (window.gtag) window.gtag('event', name, params); } catch (e) {}
  }

  /* ---------- the panel ---------- */
  var built = false;
  function build() {
    if (built) return;
    built = true;

    var fab = make('button', 'kc-fab');
    fab.type = 'button';
    fab.setAttribute('aria-label', t('open'));
    fab.setAttribute('aria-expanded', 'false');
    fab.setAttribute('aria-controls', 'kc-p');
    var fi = make('span', 'kc-fab-i'); fi.setAttribute('aria-hidden', 'true'); fi.textContent = '💬';
    fab.appendChild(fi);
    var fn = make('span', 'kc-fab-n'); fn.hidden = true; fab.appendChild(fn);
    fab.addEventListener('click', open);
    document.body.appendChild(fab);
    /* 2026-12-15 — a row whose right-hand link can scroll under the button keeps
       clear of that corner column: the pages' own CSS reads this class. */
    document.body.classList.add('kc-fab-on');

    var p = make('div', 'kc-p');
    p.id = 'kc-p';
    p.hidden = true;
    p.setAttribute('role', 'dialog');
    p.setAttribute('aria-label', t('name') + ' — ' + t('sub'));

    var h = make('div', 'kc-h');
    var img = make('img');
    img.src = '/icons/favicon-32x32.png';
    img.width = 30; img.height = 30; img.alt = '';
    var ht = make('div', 'kc-h-t');
    var hn = make('p', 'kc-h-n'); hn.textContent = t('name');
    var hs = make('p', 'kc-h-s'); hs.textContent = t('sub');
    var vf = make('span', 'kc-vf');
    var vfi = make('i'); vfi.textContent = '●';
    var vft = make('b'); vft.id = 'kc-vf-t'; vft.textContent = t('badge');
    vf.appendChild(vfi); vf.appendChild(vft);
    ht.appendChild(hn); ht.appendChild(hs); ht.appendChild(vf);
    var x = make('button', 'kc-x');
    x.type = 'button'; x.textContent = '✕'; x.setAttribute('aria-label', t('close'));
    x.addEventListener('click', close);
    h.appendChild(img); h.appendChild(ht); h.appendChild(x);

    var msgs = make('div', 'kc-msgs');
    msgs.setAttribute('aria-live', 'polite');

    var chips = make('div', 'kc-chips');
    chips.setAttribute('aria-label', t('chips'));

    var form = make('form', 'kc-in');
    var inp = make('input');
    inp.type = 'text';
    inp.id = 'kc-q';
    inp.setAttribute('autocomplete', 'off');
    inp.setAttribute('enterkeyhint', 'send');
    inp.setAttribute('aria-label', t('ph'));
    inp.placeholder = t('ph');
    inp.maxLength = 140;
    var send = make('button', 'kc-send');
    send.type = 'submit'; send.textContent = '↑'; send.setAttribute('aria-label', t('send'));
    form.appendChild(inp); form.appendChild(send);
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      ask(inp.value);
      inp.blur();
    });

    var foot = make('p', 'kc-foot');
    foot.textContent = t('foot');

    p.appendChild(h); p.appendChild(msgs); p.appendChild(chips); p.appendChild(form); p.appendChild(foot);
    document.body.appendChild(p);

    el.fab = fab; el.panel = p; el.msgs = msgs; el.chips = chips; el.input = inp; el.badge = fn;

    document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && !p.hidden) close();
    });
  }

  function chipsOut() {
    if (!el.chips) return;
    el.chips.innerHTML = '';
    var l = L();
    (CHIPS[l] || CHIPS.en).forEach(function (c) {
      var b = make('button', 'kc-chip');
      b.type = 'button';
      b.textContent = c[1];
      b.addEventListener('click', function () { ask(c[1], c[0]); });
      el.chips.appendChild(b);
    });
  }
  function greet() {
    if (!el.msgs) return;
    el.msgs.innerHTML = '';
    var c = card({ paras: [t('greet')] });
    el.msgs.appendChild(c);
  }
  /* 2026-12-16 — the badge counts only urgent alerts (priority 0 or
     below, or starting and ending today), not every live notice; and
     once the panel has been opened today it stays hidden for the day,
     so the number reads as "new urgent alerts", not an unread count
     that never clears. */
  function urgentAlerts() {
    var d = todayISO();
    return activeAlerts().filter(function (a) {
      var p = typeof a.priority === 'number' ? a.priority : 9;
      return p <= 0 || a.to === d; /* ending today = last chance, counts as urgent */
    });
  }
  function badgeSeenToday() {
    try { return window.localStorage.getItem('ktbChatSeen') === todayISO(); }
    catch (e) { return false; }
  }
  var ALERTS_TODAY = {
    en: function (n) { return n + (n === 1 ? ' urgent alert today' : ' urgent alerts today'); },
    ja: function (n) { return '今日の緊急アラート' + n + '件'; },
    tw: function (n) { return '今日緊急提醒 ' + n + ' 則'; },
    cn: function (n) { return '今日紧急提醒 ' + n + ' 条'; },
    es: function (n) { return n + (n === 1 ? ' aviso urgente hoy' : ' avisos urgentes hoy'); }
  };
  function paintBadge() {
    if (!el.badge) return;
    var n = S.spots ? urgentAlerts().length : 0;
    var show = n > 0 && !badgeSeenToday();
    el.badge.textContent = show ? String(n) : '';
    el.badge.hidden = !show;
    if (el.fab) {
      var label = t('open');
      if (show) label += ' — ' + (ALERTS_TODAY[L()] || ALERTS_TODAY.en)(n);
      el.fab.setAttribute('aria-label', label);
    }
    if (!S.spots) return;
    var vd = verifiedDate();
    var txt = el.panel.querySelector('#kc-vf-t');
    if (txt) txt.textContent = t('badge') + (vd ? ' · ' + shortDate(vd) : '');
  }
  function open() {
    build();
    try { window.localStorage.setItem('ktbChatSeen', todayISO()); } catch (e) {}
    el.panel.hidden = false;
    document.body.classList.add('kc-open');
    el.fab.setAttribute('aria-expanded', 'true');
    track('ktb_chat_open', { language: L() });
    paintBadge();
    if (!S.boot && !S.failed) loadLive();
    try { el.input.focus(); } catch (e) {}
    scroll();
  }
  function close() {
    if (!el.panel) return;
    el.panel.hidden = true;
    document.body.classList.remove('kc-open');
    if (el.fab) el.fab.setAttribute('aria-expanded', 'false');
  }

  /* ---------- boot ---------- */
  function repaint() {
    if (!built) return;
    el.fab.setAttribute('aria-label', t('open'));
    var hn = el.panel.querySelector('.kc-h-n'); if (hn) hn.textContent = t('name');
    var hs = el.panel.querySelector('.kc-h-s'); if (hs) hs.textContent = t('sub');
    el.input.placeholder = t('ph');
    el.input.setAttribute('aria-label', t('ph'));
    var send = el.panel.querySelector('.kc-send'); if (send) send.setAttribute('aria-label', t('send'));
    var x = el.panel.querySelector('.kc-x'); if (x) x.setAttribute('aria-label', t('close'));
    var foot = el.panel.querySelector('.kc-foot'); if (foot) foot.textContent = t('foot');
    chipsOut(); greet(); paintBadge();
  }
  function start() {
    build();
    greet();
    chipsOut();
    paintBadge();
    if (window.MutationObserver) {
      new MutationObserver(function () { repaint(); })
        .observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
    }
    /* warm the live files while the reader is doing something else; a
       data-saver connection waits for the panel to open */
    var conn = navigator.connection || {};
    if (conn.saveData) return;
    var warm = function () {
      if (('requestIdleCallback' in window)) requestIdleCallback(function () { loadLive(); }, { timeout: 3000 });
      else setTimeout(function () { loadLive(); }, 1600);
    };
    if (document.readyState === 'complete') warm();
    else window.addEventListener('load', warm);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();

  /* A small handle for the 390px checks and scheduled QA: ask a question without
     touching the screen, and read what the matcher would answer. Nothing on the
     page calls it. */
  window.__ktbChatAPI = {
    open: open, close: close,
    ask: function (q, forced) { open(); return ask(q, forced); },
    pick: function (q) { var c = pick(q); return { kind: c.k, topic: topicOf(c), spot: c.s ? c.s.no : null }; },
    state: function () {
      return { lang: L(), loaded: S.loaded, failed: S.failed, spots: !!S.spots, alerts: !!S.alerts,
        closures: !!S.clos, verified: verifiedDate(), live: activeAlerts().length };
    }
  };
})();
