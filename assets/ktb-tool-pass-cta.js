/* KTB — the free block under a tool's result (2026-12-14 P1, #111224).

   Until 2026-12-14 this file sold the three time passes under a finished tool
   (jije's conversion audit §3). The chairman ended the paywall, so the same slot
   now points at the thing that is actually free and directly useful at that
   moment: the 109 checked places around the result, and the 109-pin map file.

   What this file does:
     * renders one block into <section data-ktb-cta="day-route|subway-cost-calc|
       locker-fit|night-arrival"> — the page keeps the placeholder, this keeps the
       copy and the two links in one place;
     * the map file is a plain same-origin <a download> to the file in this tree —
       no token, no email, no Worker (see free/Korea_Local_Guide_Spots_109.kml);
     * measures one event per tap: free_cta_click {tool, placement, lang, page_path};
     * follows the language switch: every tool page sets documentElement.lang, so a
       MutationObserver repaints the block in ja/tw/cn/es without the page passing
       anything.

   The four script-free copies of /cn/locker-fit/ and /cn/night-arrival/ carry a
   hand-written static block instead — see the KTB-TOOLCTA comment in each file.

   Pages call window.KTB_TOOL_CTA.update({...}) after their own render():
     day-route        {n: 3}                        number of stops picked
     subway-cost-calc {plan: 'Climate Card · 5 days', total: '₩24,800'}
     locker-fit       {box: 'L', price: '₩4,000', hours: 3}
     night-arrival    {area: 'Myeongdong · Euljiro'}
   A value that is not supplied drops the sentence that needed it, never a word
   from the middle of one.
*/
(function () {
  'use strict';
  if (window.KTB_TOOL_CTA) return;

  var KML = '/free/Korea_Local_Guide_Spots_109.kml';
  /* 2026-12-15 (P3-CROSSLINK): this block is painted in the reader's language, but
     its 109-places button always opened the English list — a Spanish reader who
     tapped "Abrir los 109" landed on the English page. Every language has its own
     static list, so the href follows the same language as the label. */
  var LISTS = {
    en: '/hub/nearby/', ja: '/hub/nearby/ja/', tw: '/hub/nearby/tw/',
    cn: '/hub/nearby/cn/', es: '/hub/nearby/es/'
  };
  function listHref() { return LISTS[lang()] || LISTS.en; }

  var L = {
    en: {
      listBtn: 'Open the 109 places — free',
      listNote: 'Hours, the queue, the photo spot, how to pay',
      kmlBtn: 'Download the 109-pin map file (.kml)',
      kmlNote: 'Google Maps or Google Earth · no sign-up',
      foot: 'All 109 places, the 39 Korean phrases and every tool are free — no account, no payment.'
    },
    ja: {
      listBtn: '109か所を開く — 無料',
      listNote: '営業時間・行列・写真スポット・支払い方',
      kmlBtn: '109ピン地図ファイル（.kml）をダウンロード',
      kmlNote: 'GoogleマップかGoogle Earth · 登録不要',
      foot: '109か所・韓国語39フレーズ・全ツールが無料 — アカウントも支払いも不要。'
    },
    tw: {
      listBtn: '打開 109 處 — 免費',
      listNote: '營業時間、排隊、拍照點、怎麼付錢',
      kmlBtn: '下載 109 釘點地圖檔（.kml）',
      kmlNote: 'Google 地圖或 Google Earth · 免註冊',
      foot: '109 處地點、39 句韓語、全部工具都免費 — 免帳號、免付費。'
    },
    cn: {
      listBtn: '打开 109 处 — 免费',
      listNote: '营业时间、排队、拍照点、怎么付钱',
      kmlBtn: '下载 109 钉点地图文件（.kml）',
      kmlNote: 'Google 地图或 Google Earth · 免注册',
      foot: '109 处地点、39 句韩语、全部工具都免费 — 免账号、免付费。'
    },
    es: {
      listBtn: 'Abrir los 109 lugares — gratis',
      listNote: 'Horario, la cola, el punto de la foto, cómo pagar',
      kmlBtn: 'Descargar el archivo de mapa (.kml)',
      kmlNote: 'Google Maps o Google Earth · sin registro',
      foot: 'Los 109 lugares, las 39 frases y todas las herramientas son gratis: sin cuenta y sin pago.'
    }
  };

  /* Headline is fixed per tool (no number that can go stale); s1 carries the one
     value the tool just computed. */
  var TOOL = {
    'day-route': {
      en: {h: 'Your route is ready. The places around it are open too.',
           s1: 'You picked {n} stops.',
           s2: 'Every place near them is free to open — hours, the queue, the photo spot, how to pay. Your route stays right here.'},
      ja: {h: '順路ができました。その周りの場所も開いています。',
           s1: '{n}か所を選びましたね。',
           s2: '近くの109か所はすべて無料で開きます — 営業時間・行列・写真スポット・支払い方。順路はここに残ります。'},
      tw: {h: '路線排好了，周邊的地點也都開著。',
           s1: '選了 {n} 個地方。',
           s2: '附近 109 處全部免費打開 — 營業時間、排隊、拍照點、怎麼付錢。路線會留在這裡。'},
      cn: {h: '路线排好了，周边的地点也都开着。',
           s1: '选了 {n} 个地方。',
           s2: '附近 109 处全部免费打开 — 营业时间、排队、拍照点、怎么付钱。路线会留在这里。'},
      es: {h: 'Tu ruta ya está. Los sitios de alrededor también están abiertos.',
           s1: 'Elegiste {n} paradas.',
           s2: 'Todos los lugares de alrededor son gratis de abrir: horario, la cola, el punto de la foto, cómo pagar. Tu ruta se queda aquí.'}
    },
    'subway-cost-calc': {
      en: {h: 'The cheapest plan is on screen. What you pass on the way is free to read.',
           s1: '{plan}, {total} — already the lowest of the three.',
           s2: 'The 109 places along your route open free, with the hours checked this morning.'},
      ja: {h: '一番安い組み合わせが出ました。途中で通る場所も無料で読めます。',
           s1: '{plan}で{total}。3案のうちすでに一番安い計算です。',
           s2: '動線上にある109か所は、今朝確認した営業時間つきで無料で開きます。'},
      tw: {h: '最省的組合算出來了，路上經過的地點也免費。',
           s1: '{plan}，{total}，三種方案裡已經最便宜。',
           s2: '動線上的 109 處，附今早查核的營業時間，全部免費打開。'},
      cn: {h: '最省的组合算出来了，路上经过的地点也免费。',
           s1: '{plan}，{total}，三种方案里已经最便宜。',
           s2: '动线上的 109 处，附今早核验的营业时间，全部免费打开。'},
      es: {h: 'El plan más barato ya está. Lo que pasas por el camino es gratis de leer.',
           s1: '{plan}, {total}: ya es el más bajo de los tres.',
           s2: 'Los 109 lugares de tu ruta se abren gratis, con el horario comprobado esta mañana.'}
    },
    'locker-fit': {
      en: {h: 'The box is decided. The hours around it are free to plan.',
           s1: '{box} box, {price} for {hours} h — bag stored, hands free.',
           s2: 'The 109 places within a walk of the station are open free, including which of them are open right now.'},
      ja: {h: '箱は決まりました。その周りの時間も無料で組めます。',
           s1: '{box}の箱、{hours}時間で{price}。荷物を預けたら手ぶらです。',
           s2: '駅から歩ける109か所は無料で開きます。いま開いているかどうかも分かります。'},
      tw: {h: '櫃子決定了，櫃子外面的時間也能免費安排。',
           s1: '{box} 櫃，{hours} 小時 {price}，行李放好就空手。',
           s2: '車站周邊走路可到的 109 處全部免費，連現在開不開都看得到。'},
      cn: {h: '柜子定下来了，柜子外面的时间也能免费安排。',
           s1: '{box} 柜，{hours} 小时 {price}，行李放好就空手。',
           s2: '车站周边走路可到的 109 处全部免费，连现在开不开都看得到。'},
      es: {h: 'La taquilla ya está decidida. Las horas alrededor son gratis de planear.',
           s1: 'Taquilla {box}, {price} por {hours} h: maleta guardada y manos libres.',
           s2: 'Los 109 lugares a un paseo de la estación están abiertos y gratis, con cuáles están abiertos ahora mismo.'}
    },
    'order-card': {
      en: {h: 'The Korean line is on screen. Everything around it is free too.',
           s2: 'All 109 checked places open free — hours, the queue, how to pay — with the 39 Korean phrases and the 109-pin map file.'},
      ja: {h: '韓国語の一文ができました。その周りも、すべて無料です。',
           s2: '109か所はすべて無料で開きます — 営業時間・行列・支払い方。韓国語39フレーズと109ピン地図ファイルも。'},
      tw: {h: '韓語那句已經出來了，周邊也全部免費。',
           s2: '109 處全部免費打開 — 營業時間、排隊、怎麼付錢；39 句韓語與 109 釘點地圖檔也免費。'},
      cn: {h: '韩语那句已经出来了，周边也全部免费。',
           s2: '109 处全部免费打开 — 营业时间、排队、怎么付钱；39 句韩语与 109 钉点地图文件也免费。'},
      es: {h: 'La frase en coreano ya está. Lo de alrededor también es gratis.',
           s2: 'Los 109 lugares verificados se abren gratis: horario, la cola y cómo pagar, con las 39 frases y el archivo de mapa.'}
    },
    'arrival-checklist': {
      en: {h: 'Your arrival is checked. The places are open too.',
           s2: 'All 109 checked places are free — hours, prices, the queue and how to pay — and the 109-pin map file downloads in one tap.'},
      ja: {h: '入国の確認はできました。行き先も開いています。',
           s2: '109か所はすべて無料 — 営業時間・料金・行列・支払い方。109ピン地図ファイルも1タップで。'},
      tw: {h: '入境該看的都確認好了，地點也都開著。',
           s2: '109 處全部免費 — 營業時間、價格、排隊、怎麼付錢；109 釘點地圖檔一點就下載。'},
      cn: {h: '入境该看的都确认好了，地点也都开着。',
           s2: '109 处全部免费 — 营业时间、价格、排队、怎么付钱；109 钉点地图文件一点就下载。'},
      es: {h: 'Tu llegada está resuelta. Los lugares también.',
           s2: 'Los 109 lugares son gratis — horario, precios, la cola y cómo pagar — y el archivo de mapa se descarga con un toque.'}
    },
    'seoul-transit-map': {
      en: {h: 'The map stays open. So does everything else.',
           s2: 'All 109 checked places open free with hours, prices and both map links.'},
      ja: {h: '地図はそのまま。ほかのページも開いています。',
           s2: '109か所はすべて無料で、営業時間・料金・2つの地図リンクつき。'},
      tw: {h: '地圖留著，其他也都開著。',
           s2: '109 處全部免費，含營業時間、價格與兩個地圖連結。'},
      cn: {h: '地图留着，其他也都开着。',
           s2: '109 处全部免费，含营业时间、价格和两个地图链接。'},
      es: {h: 'El mapa se queda. Y todo lo demás está abierto.',
           s2: 'Los 109 lugares, gratis, con horario, precios y los dos enlaces de mapa.'}
    },
    'tools-index': {
      en: {h: 'Every tool, and every place — free.',
           s2: 'All 109 checked places, the 39 Korean phrases and the 109-pin map file: no account, no payment.'},
      ja: {h: '全ツール、全地点 — 無料です。',
           s2: '109か所・韓国語39フレーズ・109ピン地図ファイル — 登録も支払いも不要。'},
      tw: {h: '全部工具、全部地點 — 免費。',
           s2: '109 處、39 句韓語、109 釘點地圖檔 — 免註冊、免付費。'},
      cn: {h: '全部工具、全部地点 — 免费。',
           s2: '109 处、39 句韩语、109 钉点地图文件 — 免注册、免付费。'},
      es: {h: 'Todas las herramientas y todos los lugares: gratis.',
           s2: 'Los 109 lugares, las 39 frases y el archivo de mapa, sin cuenta y sin pago.'}
    },
    'night-arrival': {
      en: {h: 'Your last connection is on screen. The evening around it is free.',
           s1: 'Whatever you catch, you sleep around {area}.',
           s2: 'The 109 places with hours checked this morning are open free — including the ones still open when you drop the bag.'},
      ja: {h: '最後の手段は出ました。その夜の中身も無料です。',
           s1: '何で市内に出ても、泊まるのは{area}あたり。',
           s2: '今朝確認した109か所の営業時間が無料で開きます。荷物を置いたあとにまだ開いている店も分かります。'},
      tw: {h: '最後一班車算出來了，那一晚也免費。',
           s1: '搭上哪一種，睡的地方都在{area}一帶。',
           s2: '今早查核過的 109 處營業時間全部免費，放下行李後還開著的店也看得到。'},
      cn: {h: '最后一班车算出来了，那一晚也免费。',
           s1: '搭上哪一种，住的地方都在{area}一带。',
           s2: '今早核验过的 109 处营业时间全部免费，放下行李后还开着的店也看得到。'},
      es: {h: 'Tu última conexión ya está. La noche alrededor es gratis.',
           s1: 'Llegues como llegues, dormirás por {area}.',
           s2: 'Los 109 lugares con el horario comprobado esta mañana están abiertos y gratis, incluidos los que siguen abiertos cuando dejes la maleta.'}
    }
  };

  var CSS = '' +
    '.ktpc{margin:18px 0 8px;padding:13px 12px 11px;border:1px solid #cfe0d6;border-radius:16px;' +
    'background:linear-gradient(180deg,#f7fbf8 0%,#f1f7f3 100%)}' +
    '.ktpc-h{margin:0 0 6px;font-size:15.5px;line-height:1.35;font-weight:800;color:#2b2620;letter-spacing:-.01em}' +
    '.ktpc-s{margin:0 0 11px;font-size:12.8px;line-height:1.5;color:#4d5a52}' +
    '.ktpc-t{display:grid;gap:7px}' +
    '.ktpc-b{display:block;padding:10px 12px;border-radius:12px;border:1px solid #cfe0d6;background:#fff;' +
    'text-decoration:none;color:#2b2620;min-height:54px;-webkit-tap-highlight-color:transparent}' +
    '.ktpc-b:active{transform:scale(.997)}' +
    '.ktpc-b.rec{background:#3f6b55;border-color:#3f6b55;color:#fff}' +
    '.ktpc-b b{display:block;font-size:14.6px;line-height:1.3;font-weight:800}' +
    '.ktpc-b small{display:block;font-size:11.5px;line-height:1.4;color:#6f7c72;margin-top:3px}' +
    '.ktpc-b.rec small{color:#cfe2d6}' +
    '.ktpc-f{margin:10px 0 0;font-size:11.3px;line-height:1.55;color:#7a8a7f}' +
    '@media (max-width:340px){.ktpc-h{font-size:14.8px}.ktpc-b b{font-size:13.8px}}';

  /* ---------------------------------------------------------------- helpers */
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) {
      return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c];
    });
  }
  function fill(tpl, ctx) {
    var missing = false;
    var out = String(tpl).replace(/\{(\w+)\}/g, function (m, k) {
      var v = ctx[k];
      if (v === undefined || v === null || v === '') { missing = true; return m; }
      return String(v);
    });
    return missing ? null : out;
  }
  function lang() {
    var q = (location.search.match(/[?&]lang=(en|ja|tw|cn|es)\b/) || [])[1];
    if (q) return q;
    var l = (document.documentElement.getAttribute('lang') || 'en').toLowerCase();
    if (l.indexOf('ja') === 0) return 'ja';
    if (l.indexOf('zh-tw') === 0 || l.indexOf('zh-hant') === 0) return 'tw';
    if (l.indexOf('zh') === 0) return 'cn';
    if (l.indexOf('es') === 0) return 'es';
    return 'en';
  }
  function track(a) {
    var d = {
      tool: a.getAttribute('data-ktb-tool') || '',
      placement: a.getAttribute('data-ktb-placement') || '',
      lang: lang(),
      page_path: location.pathname
    };
    try {
      if (typeof window.gtag === 'function' && !/[?&]qa=1(?:&|$)/.test(location.search)) {
        window.gtag('event', 'free_cta_click', d);
      }
    } catch (e) {}
  }

  /* ---------------------------------------------------------------- render */
  var boxes = [];
  var ctx = {};

  function paint() {
    for (var b = 0; b < boxes.length; b++) {
      var box = boxes[b];
      var tool = box.getAttribute('data-ktb-cta');
      var c = TOOL[tool];
      if (!c) continue;
      var lg = lang();
      var t = c[lg] || c.en;
      var g = L[lg] || L.en;
      var s1 = t.s1 ? fill(t.s1, ctx) : null;
      var sub = (s1 ? s1 + ' ' : '') + t.s2;

      box.innerHTML = '<div class="ktpc">' +
        '<p class="ktpc-h">' + esc(t.h) + '</p>' +
        '<p class="ktpc-s">' + esc(sub) + '</p>' +
        '<div class="ktpc-t">' +
        '<a class="ktpc-b rec" href="' + listHref() + '" data-ktb-tool="' + esc(tool) +
        '" data-ktb-placement="tool-' + esc(tool) + '-free-list"><b>' + esc(g.listBtn) +
        '</b><small>' + esc(g.listNote) + '</small></a>' +
        '<a class="ktpc-b" href="' + KML + '" download="Korea_Local_Guide_Spots_109.kml"' +
        ' data-ktb-tool="' + esc(tool) + '" data-ktb-placement="tool-' + esc(tool) + '-free-kml">' +
        '<b>' + esc(g.kmlBtn) + '</b><small>' + esc(g.kmlNote) + '</small></a>' +
        '</div>' +
        '<p class="ktpc-f">' + esc(g.foot) + '</p>' +
        '</div>';
      box.hidden = false;
      box.className = 'ktb-tpc';
    }
  }

  function init() {
    var style = document.createElement('style');
    style.textContent = CSS;
    document.head.appendChild(style);

    var found = document.querySelectorAll('[data-ktb-cta]');
    for (var i = 0; i < found.length; i++) boxes.push(found[i]);

    document.addEventListener('click', function (ev) {
      var a = ev.target;
      while (a && a.nodeType === 1 && a.tagName !== 'A') a = a.parentNode;
      if (!a || !a.getAttribute) return;
      var p = a.getAttribute('data-ktb-placement') || '';
      if (p.indexOf('tool-') !== 0) return;
      track(a);
    }, true);

    /* every tool sets documentElement.lang when the language changes */
    try {
      new MutationObserver(paint).observe(document.documentElement,
        {attributes: true, attributeFilter: ['lang']});
    } catch (e) {}

    paint();
    try { window.dispatchEvent(new Event('ktbcta:ready')); } catch (e) {}
  }

  window.KTB_TOOL_CTA = {
    update: function (next) {
      if (next) for (var k in next) ctx[k] = next[k];
      paint();
    }
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
