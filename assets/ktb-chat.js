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

   Loaded by 11 pages: the six homes (/, /en/, /ja/, /tw/, /cn/, /es/) and
   /hub/nearby/, /tools/airport-transfer/, /tools/subway-cost-calc/,
   /tools/day-route/, /tools/arrival-checklist/. Markup and styles: ktb-chat.css. */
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
      fallback: 'I do not have that one yet: I only answer from facts checked for this site. Try one of the questions above, or open the 109 places.',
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
      fallback: 'その質問はまだ持っていません。このサイトで確認した事実だけに答えます。上の質問か、109か所の一覧をお試しください。',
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
      fallback: '這一題我還沒有。我只回答在這個網站核對過的事實；試試上面的問題，或看 109 處清單。',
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
      fallback: '这个问题我还没有。我只回答在本站核对过的事实；试试上面的问题，或看 109 处清单。',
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
      fallback: 'Esa todavía no la tengo: solo respondo con hechos revisados para este sitio. Prueba una de las preguntas de arriba o abre los 109 lugares.',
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
    restaurants: { t: { en: 'Which app books which table', ja: 'どのアプリで予約できるか', tw: '哪個 App 訂得到', cn: '哪个 App 能订到', es: 'Qué app reserva qué mesa' }, h: '/tools/booking-app-check/?lang={l}' },
    speak: { t: { en: 'Korean lines to show', ja: '見せる韓国語', tw: '給店員看的韓語', cn: '给店员看的韩语', es: 'Frases coreanas para mostrar' }, h: '/hub/speak/?lang={l}' },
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
        ja: ['チャージ', 'tマネー', '交通カード', 'クレジットカード', '海外カード', '現金', 'コンビニ', 'アップルペイ',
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
        en: 'The unmanned recharge machines in stations take cash only — a foreign card will not work there. Top up with won at any convenience-store counter (most have an ATM that takes your card), use a WOWPASS machine at the airport or in Myeongdong (foreign passports only), or ride on an iPhone with T-money in Apple Wallet (Mastercard, Amex or UnionPay; Visa not yet).',
        ja: '駅の無人チャージ機は現金のみで、海外カードは使えません。コンビニのレジでウォン現金チャージ（多くは海外カード対応ATMあり）か、空港・明洞のWOWPASS端末（海外パスポートのみ）、iPhoneならApple WalletのT-money（Mastercard・Amex・UnionPay、Visaは未対応）を使ってください。',
        tw: '車站的無人加值機只收現金，海外卡片刷不過。改用在便利商店櫃檯以韓元現金加值（多數店內有可刷海外卡的 ATM）、機場或明洞的 WOWPASS 機台（僅限外國護照），或 iPhone 用 Apple Wallet 的 T-money（Mastercard、Amex、UnionPay；Visa 尚未支援）。',
        cn: '车站的无人充值机只收现金，海外卡片刷不了。改用在便利店柜台以韩元现金充值（多数店内有可刷海外卡的 ATM）、机场或明洞的 WOWPASS 机台（仅限外国护照），或 iPhone 用 Apple Wallet 的 T-money（Mastercard、Amex、UnionPay；Visa 暂不支持）。',
        es: 'Las máquinas de recarga sin personal solo aceptan efectivo: tu tarjeta extranjera no funciona ahí. Recarga en wones en la caja de cualquier tienda de conveniencia (casi todas tienen un cajero que acepta tu tarjeta), usa una máquina WOWPASS en el aeropuerto o en Myeongdong (solo pasaportes extranjeros) o un iPhone con T-money en Apple Wallet (Mastercard, Amex o UnionPay; Visa todavía no).'
      },
      cta: ['cards', 'arrival']
    },
    {
      id: 'climate', m: '2026-12-04',
      kw: {
        en: ['climate card', 'climate pass', 'day pass', 'travel pass', 'unlimited rides', 'unlimited',
          'break even', 'worth it', '3-day pass', 'three day pass', '7-day', 'subway pass', 'subway fare',
          'subway cost', 'single ride', 'fare', 'fares', 'how much', 'price', 'ticket price'],
        ja: ['気候同行', '気候同行カード', '1日券', 'フリーパス', '乗り放題', '元が取れる', '定期券', '地下鉄券',
          '運賃', 'いくら', '料金'],
        tw: ['氣候同行', '氣候卡', '日票', '無限次', '回本', '划算', '地鐵券', '定期票', '票價', '多少錢', '費用'],
        cn: ['气候同行', '气候卡', '日票', '无限次', '回本', '划算', '地铁票', '定期票', '票价', '多少钱', '费用'],
        es: ['climate card', 'abono', 'pase', 'ilimitado', 'vale la pena', 'rentable', 'tarifa', 'precio',
          'cuanto cuesta', 'cuanto']
      },
      a: {
        en: 'The 3-day Climate Card is ₩10,000 plus a ₩3,000 card, so 13,000 in total; a single subway ride is ₩1,550, which makes 9 rides the break-even. More than 9 rides in three days and the pass wins, fewer and T-money is cheaper. It covers subway and city buses inside Seoul only — not the airport line to Incheon.',
        ja: '3日券は10,000ウォン＋カード代3,000ウォンで合計13,000ウォン。地下鉄1回は1,550ウォンなので9回で元が取れます。3日で9回より多く乗るならパス、少なければT-moneyが安いです。ソウル市内の地下鉄と市内バスだけで、仁川空港への直通は対象外です。',
        tw: '3 日券是 10,000 韓元＋卡片 3,000 韓元，共 13,000 韓元；地鐵單程 1,550 韓元，所以 9 趟剛好回本。三天內搭超過 9 趟就划算，少於 9 趟用 T-money 更便宜。只含首爾市內地鐵與市內公車，不含開往仁川機場的直達車。',
        cn: '3 日券是 10,000 韩元＋卡片 3,000 韩元，共 13,000 韩元；地铁单程 1,550 韩元，所以 9 趟正好回本。三天内超过 9 趟就划算，少于 9 趟用 T-money 更便宜。只含首尔市内地铁与市内公交，不含开往仁川机场的直达列车。',
        es: 'El pase de 3 días cuesta 10.000 wones más 3.000 de la tarjeta: 13.000 en total. Un viaje de metro son 1.550 wones, así que 9 viajes es el punto de equilibrio: con más de 9 en tres días gana el pase, con menos sale mejor T-money. Cubre solo metro y buses urbanos dentro de Seúl, no el tren al aeropuerto de Incheon.'
      },
      cta: ['cards']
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
        en: 'By day the AREX Express is the easy one: 43 minutes from Terminal 1 to Seoul Station, ₩13,000 at the counter (about $8.60 booked ahead). After midnight it stops — the late-night airport buses keep running to the main districts, and a door-to-door pickup is the only option that ends at your hotel door.',
        ja: '日中ならAREX直通が一番簡単です。第1ターミナルからソウル駅まで43分、窓口で13,000ウォン（事前購入なら約8.60ドル）。深夜は直通が止まるので、深夜空港バスで主要エリアへ、ホテルのドアまで行くなら送迎車だけです。',
        tw: '白天最簡單的是 AREX 直達車：從第 1 航廈到首爾站 43 分鐘，窗口價 13,000 韓元（事先購買約 8.60 美元）。午夜後直達車停駛，深夜機場巴士仍開往主要區域，要直接到飯店門口只有接送專車。',
        cn: '白天最省事的是 AREX 直达列车：从第 1 航站楼到首尔站 43 分钟，窗口价 13,000 韩元（提前购买约 8.60 美元）。午夜后直达列车停运，深夜机场巴士仍开往主要区域，要直接到酒店门口只有接送专车。',
        es: 'De día lo más sencillo es el AREX Express: 43 minutos de la Terminal 1 a la estación de Seúl, 13.000 wones en taquilla (unos 8,60 dólares si lo compras antes). Pasada la medianoche el exprés no circula: los buses nocturnos siguen yendo a los distritos principales y para llegar a la puerta del hotel la única opción es un traslado puerta a puerta.'
      },
      cta: ['airport', 'klookArex']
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
        en: 'CATCHTABLE Global is the one that works without a Korean number: email, Google, Apple or LINE sign-in, about 8,000 restaurants, and you can join the remote queue. Everywhere else walk-in is normal — go before 18:00 or after 20:30 and put your name on the list at the door. For an allergy at the table, show a Korean line instead of saying it.',
        ja: '韓国の電話番号なしで使えるのはCATCHTABLE Globalです。メール・Google・Apple・LINEで登録でき、約8,000店、遠隔の順番待ちもできます。それ以外はウォークインが普通で、18:00前か20:30以降に行き、入口のリストに名前を書きます。アレルギーは口で言わず、韓国語のカードを見せるのが確実です。',
        tw: '沒有韓國手機號碼也能用的是 CATCHTABLE Global：可用電子郵件、Google、Apple 或 LINE 登入，約 8,000 家餐廳，也能遠端候位。其他店多半直接走進去：18:00 前或 20:30 後到，並在門口的候位表寫上名字。過敏問題不要用說的，直接出示韓語句子卡最保險。',
        cn: '没有韩国手机号也能用的是 CATCHTABLE Global：可用电子邮箱、Google、Apple 或 LINE 登录，约 8,000 家餐厅，也能远程候位。其他店多半直接进去：18:00 前或 20:30 后到，并在门口的候位表写上名字。过敏问题不要口说，直接出示韩语句子卡最稳妥。',
        es: 'CATCHTABLE Global es la que funciona sin número coreano: entras con correo, Google, Apple o LINE, unas 8.000 mesas y puedes apuntarte a la cola desde el móvil. En el resto lo normal es llegar sin reserva: antes de las 18:00 o después de las 20:30 y apuntar tu nombre en la lista de la puerta. Para preguntar por alergias, muestra una frase en coreano en vez de decirlo.'
      },
      cta: ['restaurants', 'speak']
    },
    {
      id: 'entry', m: '2026-11-24',
      kw: {
        en: ['k-eta', 'keta', 'e-arrival', 'arrival card', 'visa', 'esim', 'e-sim', 'sim card', 'data only',
          'roaming', 'immigration', 'passport', 'customs', 'entry'],
        ja: ['k-eta', 'ビザ', '入国', 'esim', 'sim', 'データ', 'パスポート', '入管', '税関'],
        tw: ['k-eta', '簽證', '入境', 'esim', 'sim 卡', '網路', '護照', '海關'],
        cn: ['k-eta', '签证', '入境', 'esim', 'sim 卡', '上网', '护照', '海关'],
        es: ['k-eta', 'visado', 'visa', 'entrada', 'esim', 'datos', 'pasaporte', 'aduana']
      },
      a: {
        en: 'If your passport is from one of the 22 exempt countries and regions, no K-ETA is needed — the temporary exemption was extended to 31 December 2027. The e-Arrival Card is free at e-arrivalcard.go.kr and opens 3 days before arrival; anything that charges for it is a lookalike. A data-only eSIM is enough: there is no Korean number to buy, and the airport wifi gets you online before you leave the gate.',
        ja: 'パスポートが免除対象の22か国・地域ならK-ETAは不要で、暫定免除は2027年12月31日まで延長されました。e-Arrival Cardはe-arrivalcard.go.krで無料、到着3日前から入力でき、料金を取るサイトは類似サイトです。データ専用のeSIMで十分で、韓国の番号を買う必要はなく、空港のWi-Fiで先につながります。',
        tw: '護照屬 22 個豁免國家或地區就不必辦 K-ETA，暫時豁免已延長到 2027 年 12 月 31 日。e-Arrival Card 在 e-arrivalcard.go.kr 免費填寫，抵達前 3 天開放；任何收費的都是仿冒網站。純數據 eSIM 就夠用，不必買韓國門號，出閘前先用機場 Wi-Fi 就能上網。',
        cn: '护照属于 22 个豁免国家或地区就不必办 K-ETA，临时豁免已延长到 2027 年 12 月 31 日。e-Arrival Card 在 e-arrivalcard.go.kr 免费填写，抵达前 3 天开放；任何收费的都是仿冒网站。纯流量 eSIM 就够用，不必买韩国号码，出闸前先用机场 Wi-Fi 就能上网。',
        es: 'Si tu pasaporte es de uno de los 22 países y regiones exentos, no necesitas K-ETA: la exención temporal se amplió hasta el 31 de diciembre de 2027. La e-Arrival Card es gratis en e-arrivalcard.go.kr y se abre 3 días antes de la llegada; cualquier sitio que cobre por ella es un imitador. Una eSIM solo de datos basta: no hay número coreano que comprar y el wifi del aeropuerto te conecta antes de salir.'
      },
      cta: ['arrival', 'klookEsim']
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
        en: 'First trip: Myeongdong — walkable to the palaces and the markets, and every airport bus stops there. Hongdae for the night and cheap food, Seongsu for cafés and photos, Hannam for a quiet design-led stay, Gangnam for shopping and the beauty clinics. Pick the area first, then a room with free cancellation; the 109 verified places are grouped by exactly these areas.',
        ja: '初めてなら明洞です。宮殿や市場まで歩け、空港バスもすべて停まります。弘大は夜と安い食事、聖水はカフェと写真、漢南は静かなデザイン系、江南は買い物と美容。まずエリアを決めて、無料キャンセルの部屋を。109か所はこのエリア単位で並んでいます。',
        tw: '第一次來選明洞：走到宮殿與市場都方便，機場巴士全停。弘大適合夜生活與平價美食，聖水是咖啡與拍照，漢南較安靜、設計感強，江南是購物與醫美。先定區域，再訂可免費取消的房；109 處已核對的地點就是照這些區域分類。',
        cn: '第一次来选明洞：步行可到宫殿和市场，机场巴士都停。弘大适合夜生活和平价美食，圣水是咖啡和拍照，汉南安静、设计感强，江南是购物和医美。先定区域，再订可免费取消的房；109 处已核对的地点就是按这些区域分类。',
        es: 'Primera vez: Myeongdong, a pie de palacios y mercados y con todos los buses del aeropuerto. Hongdae para la noche y comer barato, Seongsu para cafeterías y fotos, Hannam para una estancia tranquila y de diseño, Gangnam para compras y clínicas de belleza. Elige la zona primero y una habitación con cancelación gratuita; los 109 lugares verificados están agrupados por estas zonas.'
      },
      cta: ['places', 'tripHotels']
    },
    {
      id: 'whatson', m: '2026-12-11',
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
        en: 'Seoul Light Gwanghwamun runs every night 18:00–23:00 to 10 January, free and without a ticket, with the Christmas market on the south side of the square (until 22:00, 22:30 on Friday and Saturday); the city winter festival runs to 31 January. From 17 December the last buses on 87 routes run later for the year-end nights.',
        ja: 'ソウルライト光化門は1月10日まで毎晩18:00〜23:00、無料・チケット不要で、広場の南側にはクリスマスマーケット（22:00まで、金・土は22:30まで）。市のウィンターフェスティバルは1月31日までです。12月17日からは年末の夜に87系統の最終バスが延長されます。',
        tw: '首爾光化門燈光節到 1/10，每晚 18:00–23:00，免費免門票，廣場南側有聖誕市集（到 22:00，週五、六 22:30）；首爾冬季慶典到 1/31。12/17 起年末夜間 87 條路線的末班車延長。',
        cn: '首尔光化门灯光节到 1/10，每晚 18:00–23:00，免费免门票，广场南侧有圣诞市集（到 22:00，周五、六 22:30）；首尔冬季庆典到 1/31。12/17 起年末夜间 87 条线路的末班车延长。',
        es: 'Seoul Light Gwanghwamun se enciende cada noche de 18:00 a 23:00 hasta el 10 de enero, gratis y sin entrada, con el mercado navideño en el lado sur de la plaza (hasta las 22:00, 22:30 viernes y sábado); el festival de invierno de la ciudad va hasta el 31 de enero. Desde el 17 de diciembre los últimos buses de 87 rutas salen más tarde por las noches de fin de año.'
      },
      cta: ['arrival']
    }
  ];

  /* ---------- keyword sets for the live questions ---------- */
  var KW = {
    weather: ['weather', 'rain', 'raining', 'snow', 'temperature', 'forecast', 'how cold', 'how hot',
      'air quality', 'fine dust', 'dust', 'pm2.5',
      '天気', '雨', '雪', '気温', '大気', '空気', '天气', '下雨', '下雪', '气温', '雾霾', '空气', '天氣', '氣溫', '空氣',
      'tiempo', 'clima', 'lluvia', 'nieve', 'temperatura', 'frio', 'calor', 'aire'],
    whatson: ['what’s on', 'what is on', 'anything on', 'happening', 'festival', 'festivals', 'lights',
      'tonight in seoul', 'today in seoul', 'this weekend', 'christmas market', 'seoul light',
      'strike', 'walkout', 'train strike', 'delays', 'cancelled',
      'イベント', '祭り', 'ライトアップ', '今夜のソウル', '週末', 'クリスマス', 'ストライキ', '遅延', '運休',
      '活動', '慶典', '燈光', '今晚', '週末', '聖誕市集', '罷工', '誤點', '停駛',
      '活动', '庆典', '灯光', '周末', '圣诞市集', '罢工', '晚点', '停运',
      'que hay hoy', 'que hacer hoy', 'eventos', 'luces', 'fin de semana', 'mercado navideno',
      'huelga', 'retraso', 'cancelado'],
    closed: ['open today', 'open now', 'is it open', 'still open', 'opening hours', 'hours today',
      'closed', 'close today', 'closed today', 'shut', 'holiday', 'public holiday',
      '今日は休み', '営業', '開いてる', '閉館', '休館', '祝日', '休み', '休業',
      '今天開', '今天开', '營業', '营业', '閉館', '闭馆', '公休', '休息日', '假日',
      'abierto', 'cerrado', 'abre hoy', 'cierra', 'festivo'],
    fresh: ['verified', 'verification', 'how often', 'updated', 'up to date', 'up-to-date', 'the latest',
      'how fresh', 'when was this', 'last checked', 'how many places',
      '最新', '更新', '検証', '確認', '多久', '更新', '驗證', '验证', '多久更新',
      'actualizado', 'al dia', 'cuando se actualizo', 'cuantas veces']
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
    s = s.replace(/[^0-9a-z\u00c0-\u024f\u3040-\u30ff\u4e00-\u9fff' ]+/g, ' ');
    return s.replace(/'/g, '').replace(/\s+/g, ' ').trim();
  }
  var CJK = /[\u3040-\u30ff\u4e00-\u9fff]/;
  function weight(k) { return (CJK.test(k) ? 1.6 : 1) * Math.min(k.length, 8); }
  /* a Latin keyword matches whole words only — 'clima' must not fire on 'climate card';
     a CJK keyword matches anywhere, because those scripts have no word breaks. */
  function hasKw(q, k) {
    if (CJK.test(k)) return q.indexOf(k) !== -1;
    return (' ' + q + ' ').indexOf(' ' + k + ' ') !== -1;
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
  }
  /* the three cities of the pack, in the five spellings a visitor may type */
  var CITY_TOK = {
    Seoul: ['seoul', 'soul', 'seul', '\u9996\u5c14', '\u9996\u723e', '\u30bd\u30a6\u30eb'],
    Busan: ['busan', 'pusan', '\u65a7\u5c71', '\u30d7\u30b5\u30f3'],
    Jeju: ['jeju', 'cheju', '\u6d4e\u5dde', '\u6fdf\u5dde', '\u6e08\u5dde', '\u30c1\u30a7\u30b8\u30e5']
  };
  var CITY_NAME = {
    Seoul: { en: 'Seoul', ja: '\u30bd\u30a6\u30eb', tw: '\u9996\u723e', cn: '\u9996\u5c14', es: 'Se\u00fal' },
    Busan: { en: 'Busan', ja: '\u30d7\u30b5\u30f3', tw: '\u65a7\u5c71', cn: '\u65a7\u5c71', es: 'Busan' },
    Jeju: { en: 'Jeju', ja: '\u6e08\u5dde', tw: '\u6fdf\u5dde', cn: '\u6d4e\u5dde', es: 'Jeju' }
  };
  var CITIES = ['seoul', 'busan', 'jeju', 'incheon', 'korea', 'seul', 'pusan', 'cheju',
    '\u9996\u5c14', '\u9996\u723e', '\u30bd\u30a6\u30eb', '\u65a7\u5c71', '\u30d7\u30b5\u30f3',
    '\u6d4e\u5dde', '\u6fdf\u5dde', '\u6e08\u5dde', '\u30c1\u30a7\u30b8\u30e5'];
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
  function activeAlerts() {
    if (!S.alerts || !S.alerts.alerts) return [];
    var d = todayISO(), out = [];
    for (var i = 0; i < S.alerts.alerts.length; i++) {
      var a = S.alerts.alerts[i];
      if (a.from && d < a.from) continue;
      if (a.to && d > a.to) continue;
      out.push(a);
    }
    out.sort(function (x, y) { return (x.priority || 9) - (y.priority || 9); });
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

  /* ---------- the answer: which one this question gets ---------- */
  function pick(q) {
    var n = norm(q);
    if (!n) return { k: 'none' };
    if (score(n, KW.weather) >= 3) return { k: 'weather' };
    if (score(n, KW.whatson) >= 3) return { k: 'whatson' };
    var asksClosed = score(n, KW.closed) >= 3;
    var sp = findSpot(n), ar = findArea(n);
    if (asksClosed) return sp ? { k: 'spotopen', s: sp.s } : { k: 'closed' };
    var best = null, bs = 0, l = L();
    for (var i = 0; i < KB.length; i++) {
      var mine = score(n, KB[i].kw[l] || []);
      var other = 0;
      Object.keys(KB[i].kw).forEach(function (oL) { if (oL !== l) other += score(n, KB[i].kw[oL]); });
      var s2 = mine + other * 0.4;
      if (s2 > bs) { bs = s2; best = KB[i]; }
    }
    if (best && bs >= 3) return { k: 'kb', kb: best };
    /* 'Myeongdong' alone lists the district; 'Onion Seongsu' opens the place;
       '\u9996\u5c14\u7ad9\u50a8\u7269\u67dc' names the locker card, not the station area */
    if (sp && ar) return (ar.a.toks.indexOf(sp.tok) !== -1) ? { k: 'area', a: ar.a } : { k: 'spot', s: sp.s };
    if (sp) return { k: 'spot', s: sp.s };
    if (ar) return { k: 'area', a: ar.a };
    var ct = findCity(n);
    if (ct) return { k: 'city', c: ct };
    if (score(n, KW.fresh) >= 3) return { k: 'fresh' };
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
      var ar = make('span', 'kc-ar'); ar.textContent = '↗'; a.appendChild(ar);
      if (b.topic) a.setAttribute('data-topic', b.topic);
      wrap.appendChild(a);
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
    for (var i = 0; i < list.length && i < 3; i++) {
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
      paras: paras, meta: t('ok') + ' ' + (s.verified || verifiedDate()), btns: maps(s).concat([ctaButton('places', 'spot')]) });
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
      paras: paras, meta: meta, btns: maps(s).concat([ctaButton('places', 'spot')])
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
  function aFresh() {
    var meta = (S.spots && S.spots.meta) || {}, cov = meta.verifiedCoverage || null;
    var paras = [];
    if (meta.verifiedDate) {
      paras.push(t('ok') + ' ' + meta.verifiedDate + (cov && cov.checked ? ' · ' + cov.checked + '/' + cov.total : ''));
    }
    var al = activeAlerts();
    if (S.alerts && S.alerts.meta) paras.push(t('today') + ': ' + (S.alerts.meta.updated || '') + ' · ' + al.length + ' ' + t('items'));
    if (!paras.length) paras.push(t('liveoff'));
    return card({ lede: t('today'), paras: paras, btns: [ctaButton('places', 'fresh'), todayBtn()] });
  }
  function aKb(kb) {
    var l = L();
    var btns = (kb.cta || []).map(function (k) { return ctaButton(k, kb.id); });
    return card({ paras: [kb.a[l] || kb.a.en], meta: (kb.m ? t('ok') + ' ' + kb.m : t('ok') + ' ' + verifiedDate()), btns: btns });
  }
  function aNone(q) {
    return card({ paras: [t('fallback')], meta: verifiedDate() ? t('ok') + ' ' + verifiedDate() : '', btns: [ctaButton('places', 'none')] });
  }

  /* turn a pick into a node, fetching the live files when the answer needs one */
  function render(choice) {
    var live = ['whatson', 'weather', 'closed', 'spotopen', 'spot', 'area', 'city', 'fresh'].indexOf(choice.k) !== -1;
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
      default: return 'none';
    }
  }
  function ask(text, forced) {
    var q = (text || '').trim();
    if (!q) return;
    if (el.chips) el.chips.hidden = true;
    el.input.value = '';
    pushUser(q);
    var choice;
    if (forced === 'whatson') choice = { k: 'whatson' };
    else if (forced && KB_ID[forced]) choice = { k: 'kb', kb: KB_ID[forced] };
    else choice = pick(q);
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
  function paintBadge() {
    if (!el.badge) return;
    if (!S.spots) { el.badge.hidden = true; return; }
    var vd = verifiedDate();
    var txt = el.panel.querySelector('#kc-vf-t');
    if (txt) txt.textContent = t('badge') + (vd ? ' · ' + shortDate(vd) : '');
    var n = activeAlerts().length;
    el.badge.textContent = n > 0 ? String(n) : '';
    el.badge.hidden = n <= 0;
  }
  function open() {
    build();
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
