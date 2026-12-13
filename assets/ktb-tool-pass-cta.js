/* KTB — the three-tier pass CTA under a free tool's result (2026-12-13).
   Jije's conversion audit §3: a tool that finishes its job is the one screen
   where a visitor already has a reason to pay, and the four tools had 0–2 pass
   links that led back to /#ktb-pass, which throws a client-side route away.

   What this file does:
     * renders one block into <section data-ktb-cta="day-route|subway-cost-calc|
       locker-fit|night-arrival"> — the page keeps the placeholder, this keeps the
       copy, the four live prices and the Creem links in one place;
     * reads the live checkout URLs from assets/ktb-pass-config.js (the only place
       the switch lives), so a price change never needs a page edit;
     * the anchors are plain <a target="_blank" rel="noopener"> to creem.io — the
       visitor's tool state stays on screen behind the tab;
     * measures one event per tap: pass_cta_click {tool, tier, placement, value}
       and stores the same click in localStorage for /thanks/ attribution;
     * follows the language switch: every tool page sets documentElement.lang, so
       a MutationObserver repaints the block in ja/tw/cn/es without the page
       passing anything.

   The four copies of /cn/locker-fit/ and /cn/night-arrival/ are script-free by
   design (Baidu, no third-party script), so those two carry a hand-written
   static block instead — see the KTB-TOOLCTA comment in each file.

   Pages call window.KTB_TOOL_CTA.update({...}) after their own render():
     day-route        {n: 3}                        number of stops picked
     subway-cost-calc {plan: 'Climate Card · 5 days', total: '₩24,800'}
     locker-fit       {box: 'L', price: '₩4,400', hours: 4}
     night-arrival    {area: 'Myeongdong · Euljiro'}
   A value that is not supplied drops the sentence that needed it, never a word
   from the middle of one.
*/
(function () {
  'use strict';
  if (window.KTB_TOOL_CTA) return;

  var TIERS = [
    {key: '24h', cls: '', price: '$2.99', list: 2.99, rec: false},
    {key: '72h', cls: ' rec', price: '$4.99', list: 4.99, rec: true},
    {key: '7d', cls: '', price: '$6.99', list: 6.99, rec: false}
  ];
  var LIFETIME = {key: 'lifetime', price: '$19.99', list: 19.99};

  /* Same four URLs as ktb-pass-config.js checkoutUrls, used only if that file
     did not load (it is deferred and this runs after it). */
  var FALLBACK = {
    '24h': 'https://www.creem.io/payment/prod_4DZZvoY3E5cIU5RdQCbFaV',
    '72h': 'https://www.creem.io/payment/prod_2oLSTfGdGMXq5vryOHTvOo',
    '7d': 'https://www.creem.io/payment/prod_2HXqrS7CNPesKZrEXefVbn',
    lifetime: 'https://www.creem.io/payment/prod_5eun75wtZuDTFXnUTBqepg'
  };

  /* ---------------------------------------------------------------- copy */
  var L = {
    en: {
      label24: 'One day', label72: 'Best for a weekend', label7: 'A week',
      btn24: 'Open all 100 — $2.99', btn72: 'Take all 3 days — $4.99', btn7: '7 days — $6.99',
      note24: 'Today only. Starts when you tap.',
      note72: 'Three days, every place, weather included.',
      note7: 'A week: weather and KTX legs too.',
      foot: 'No account · tax included · Visa, Apple Pay, Google Pay, Alipay',
      lifetime: 'Lifetime $19.99'
    },
    ja: {
      label24: '1日', label72: '週末に最適', label7: '1週間',
      btn24: '100か所すべて — $2.99', btn72: '3日間すべて — $4.99', btn7: '7日間 — $6.99',
      note24: '今日だけ。タップした時から。',
      note72: '3日間、全地点、天気つき。',
      note7: '1週間。天気とKTX移動も。',
      foot: '登録不要 · 税込 · Visa・Apple Pay・Google Pay・Alipay',
      lifetime: 'ライフタイム $19.99'
    },
    tw: {
      label24: '1 天', label72: '週末最適合', label7: '1 週',
      btn24: '100 處全開 — $2.99', btn72: '三天全包 — $4.99', btn7: '七天 — $6.99',
      note24: '只有今天，點下即開始。',
      note72: '三天、所有地點、含天氣。',
      note7: '一週，天氣與 KTX 路段也有。',
      foot: '免註冊 · 含稅 · Visa・Apple Pay・Google Pay・Alipay',
      lifetime: '終身 $19.99'
    },
    cn: {
      label24: '1 天', label72: '周末最合适', label7: '1 周',
      btn24: '100 处全开 — $2.99', btn72: '三天全包 — $4.99', btn7: '七天 — $6.99',
      note24: '只有今天，点下即开始。',
      note72: '三天、所有地点、含天气。',
      note7: '一周，天气与 KTX 路段也有。',
      foot: '免注册 · 含税 · Visa・Apple Pay・Google Pay・Alipay',
      lifetime: '终身 $19.99'
    },
    es: {
      label24: 'Un día', label72: 'Mejor para un fin de semana', label7: 'Una semana',
      btn24: 'Abrir los 100 — $2.99', btn72: 'Los 3 días — $4.99', btn7: '7 días — $6.99',
      note24: 'Solo hoy. Empieza cuando tocas.',
      note72: 'Tres días, todos los sitios, con el tiempo.',
      note7: 'Una semana: también el tiempo y los trayectos en KTX.',
      foot: 'Sin cuenta · impuestos incluidos · Visa, Apple Pay, Google Pay, Alipay',
      lifetime: 'De por vida $19.99'
    }
  };

  /* Headline is fixed per tool (no number that can go stale); s1 carries the one
     value the tool just computed, s2 is the offer. */
  var TOOL = {
    'day-route': {
      en: {h: 'Your route is ready. The places around it are not.',
           s1: 'You picked {n} stops.',
           s2: 'The 100 locked places near them — hours, the queue, the photo spot, how to pay — open in this browser with a pass. Your route stays right here.'},
      ja: {h: '順路はできました。その周りの場所は、まだです。',
           s1: '{n}か所を選びましたね。',
           s2: 'その近くの鍵のかかった100か所（営業時間・行列・写真スポット・支払い方）は、パスでこの画面のまま開きます。順路はここに残ります。'},
      tw: {h: '路線排好了，周邊的地點還沒。',
           s1: '選了 {n} 個地方。',
           s2: '附近 100 處上鎖的地點（營業時間、排隊、拍照點、怎麼付錢），買通行證就在這個頁面打開。路線會留在這裡。'},
      cn: {h: '路线排好了，周边的地点还没。',
           s1: '选了 {n} 个地方。',
           s2: '附近 100 处上锁的地点（营业时间、排队、拍照点、怎么付钱），买通行证就在这个页面打开。路线会留在这里。'},
      es: {h: 'Tu ruta ya está. Los sitios de alrededor, no.',
           s1: 'Elegiste {n} paradas.',
           s2: 'Los 100 lugares cerrados que hay cerca —horarios, la cola, el punto de foto, cómo pagar— se abren en este navegador con un pase. Tu ruta se queda aquí.'}
    },
    'subway-cost-calc': {
      en: {h: 'The cheapest plan is on screen. The day it covers is not.',
           s1: '{plan}, {total} — already the lowest of the three.',
           s2: 'A pass costs less than one taxi flagfall and opens the 100 locked places you will pass today.'},
      ja: {h: '一番安い組み合わせは出ました。その1日の中身は、まだです。',
           s1: '{plan}で{total}。3案のうちすでに一番安い計算です。',
           s2: 'パスはタクシーの初乗りより安く、今日通る鍵のかかった100か所が開きます。'},
      tw: {h: '最省的組合算出來了，那一整天還沒。',
           s1: '{plan}，{total}，三種方案裡已經最便宜。',
           s2: '通行證比一趟計程車起跳價還低，今天會經過的 100 處上鎖地點全部打開。'},
      cn: {h: '最省的组合算出来了，那一整天还没。',
           s1: '{plan}，{total}，三种方案里已经最便宜。',
           s2: '通行证比一趟出租车起步价还低，今天会经过的 100 处上锁地点全部打开。'},
      es: {h: 'El plan más barato ya está. El día que cubre, no.',
           s1: '{plan}, {total}: ya es el más bajo de los tres.',
           s2: 'Un pase cuesta menos que bajarse de un taxi y abre los 100 lugares cerrados por los que pasarás hoy.'}
    },
    'locker-fit': {
      en: {h: 'The box is decided. The hours around it are not.',
           s1: '{box} box, {price} for {hours} h — bag stored, hands free.',
           s2: 'The 100 locked places within a walk of the station are $2.99 for 24 hours, including which of them are open right now.'},
      ja: {h: '箱は決まりました。その周りの時間は、まだです。',
           s1: '{box}の箱、{hours}時間で{price}。荷物を預けたら手ぶらです。',
           s2: '駅から歩ける範囲の鍵のかかった100か所は24時間$2.99。いま開いているかどうかも分かります。'},
      tw: {h: '櫃子決定了，櫃子外面的時間還沒。',
           s1: '{box} 櫃，{hours} 小時 {price}，行李放好就空手。',
           s2: '車站周邊走路可到的 100 處上鎖地點，24 小時 $2.99，連現在開不開都看得到。'},
      cn: {h: '柜子定下来了，柜子外面的时间还没。',
           s1: '{box} 柜，{hours} 小时 {price}，行李放好就空手。',
           s2: '车站周边走路可到的 100 处上锁地点，24 小时 $2.99，连现在开不开都看得到。'},
      es: {h: 'La taquilla ya está decidida. Las horas a su alrededor, no.',
           s1: 'Taquilla {box}, {price} por {hours} h: maleta guardada y manos libres.',
           s2: 'Los 100 lugares cerrados a un paseo de la estación son $2.99 por 24 horas, con cuáles están abiertos ahora mismo.'}
    },
    'night-arrival': {
      en: {h: 'Your last connection is on screen. The evening around it is not.',
           s1: 'Whatever you catch, you sleep around {area}.',
           s2: 'A 24-hour pass opens the 100 places whose hours were checked this morning — including the ones still open when you drop the bag.'},
      ja: {h: '最後の手段は出ました。その夜の中身は、まだです。',
           s1: '何で市内に出ても、泊まるのは{area}あたり。',
           s2: '24時間パスなら、今朝確認した100か所の営業時間が開きます。荷物を置いたあとにまだ開いている店も分かります。'},
      tw: {h: '最後一班車算出來了，那一晚還沒。',
           s1: '搭上哪一種，睡的地方都在{area}一帶。',
           s2: '24 小時通行證會打開今早核對過的 100 處營業時間，放下行李後還開著的店也看得到。'},
      cn: {h: '最后一班车算出来了，那一晚还没。',
           s1: '搭上哪一种，住的地方都在{area}一带。',
           s2: '24 小时通行证会打开今早核对过的 100 处营业时间，放下行李后还开着的店也看得到。'},
      es: {h: 'Tu última conexión ya está. La noche a su alrededor, no.',
           s1: 'Llegues como llegues, dormirás por {area}.',
           s2: 'Un pase de 24 horas abre los 100 lugares cuyas horas se comprobaron esta mañana, incluidos los que siguen abiertos cuando dejes la maleta.'}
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
    '.ktpc-l{display:block;font-size:10.6px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#7a8a7f}' +
    '.ktpc-b.rec .ktpc-l{color:#d6e7dc}' +
    '.ktpc-b b{display:block;font-size:14.6px;line-height:1.3;font-weight:800;margin-top:3px}' +
    '.ktpc-b small{display:block;font-size:11.5px;line-height:1.4;color:#6f7c72;margin-top:3px}' +
    '.ktpc-b.rec small{color:#cfe2d6}' +
    '.ktpc-f{margin:10px 0 0;font-size:11.3px;line-height:1.55;color:#7a8a7f}' +
    '.ktpc-f a{color:#3f6b55;font-weight:800;text-decoration:none;white-space:nowrap}' +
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
  function urls() {
    var cfg = (window.KTB_PASS && window.KTB_PASS.checkoutUrls) || {};
    var out = {};
    for (var k in FALLBACK) out[k] = cfg[k] || FALLBACK[k];
    return out;
  }
  function track(a, tier) {
    var id = (String(a.href).match(/prod_[A-Za-z0-9]+/) || [])[0] || '';
    var d = {
      tool: a.getAttribute('data-ktb-tool') || '',
      tier: tier,
      placement: a.getAttribute('data-ktb-placement') || '',
      product_id: id,
      value: tier === 'lifetime' ? LIFETIME.list : ({'24h': 2.99, '72h': 4.99, '7d': 6.99}[tier] || 0),
      currency: 'USD',
      lang: lang(),
      page_path: location.pathname
    };
    try {
      localStorage.setItem('ktb_last_click', JSON.stringify(Object.assign({ts: Date.now()}, d)));
    } catch (e) {}
    try {
      if (typeof window.gtag === 'function' && !/[?&]qa=1(?:&|$)/.test(location.search)) {
        window.gtag('event', 'pass_cta_click', d);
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
      var u = urls();
      var s1 = fill(t.s1, ctx);
      var sub = (s1 ? s1 + ' ' : '') + t.s2;

      var cards = '';
      for (var i = 0; i < TIERS.length; i++) {
        var tier = TIERS[i];
        cards += '<a class="ktpc-b' + tier.cls + '" href="' + esc(u[tier.key]) + '"' +
          ' target="_blank" rel="noopener"' +
          ' data-ktb-tool="' + esc(tool) + '"' +
          ' data-ktb-placement="tool-' + esc(tool) + '-' + tier.key + '">' +
          '<span class="ktpc-l">' + esc(g['label' + (tier.key === '72h' ? '72' : (tier.key === '7d' ? '7' : '24'))]) + '</span>' +
          '<b>' + esc(g['btn' + (tier.key === '72h' ? '72' : (tier.key === '7d' ? '7' : '24'))]) + '</b>' +
          '<small>' + esc(g['note' + (tier.key === '72h' ? '72' : (tier.key === '7d' ? '7' : '24'))]) + '</small></a>';
      }

      box.innerHTML = '<div class="ktpc">' +
        '<p class="ktpc-h">' + esc(t.h) + '</p>' +
        '<p class="ktpc-s">' + esc(sub) + '</p>' +
        '<div class="ktpc-t">' + cards + '</div>' +
        '<p class="ktpc-f">' + esc(g.foot) + ' · <a href="' + esc(u.lifetime) + '"' +
        ' target="_blank" rel="noopener"' +
        ' data-ktb-tool="' + esc(tool) + '" data-ktb-placement="tool-' + esc(tool) + '-lifetime"' +
        ' data-ktb-tier="lifetime">' + esc(g.lifetime) + ' →</a></p>' +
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
      if (!a || !a.getAttribute || a.href.indexOf('creem.io') === -1) return;
      var p = a.getAttribute('data-ktb-placement') || '';
      if (p.indexOf('tool-') !== 0) return;
      var tier = a.getAttribute('data-ktb-tier') ||
        (p.match(/-(24h|72h|7d|lifetime)$/) || [])[1] || '';
      track(a, tier);
    }, true);

    /* every tool sets documentElement.lang when the language changes */
    try {
      new MutationObserver(paint).observe(document.documentElement,
        {attributes: true, attributeFilter: ['lang']});
    } catch (e) {}

    paint();
    /* the page rendered its result before this file ran (defer): ask it once for
       the numbers the copy quotes, then keep asking on every later render. */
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
