/* KTB — fixed bottom app bar for phones (≤768px). Five tabs, the five things
   a traveller reaches for: home, booking, the nearby map, the fare
   calculator, the order card. Labels follow the page language; hub.js
   switching <html lang> re-renders the bar. Desktop never shows it, and the
   tab for the page you are on carries aria-current="page". */
(function () {
  if (window.__ktbTabbar) return;
  window.__ktbTabbar = true;

  var LANGS = {
    en: 'en', ja: 'ja', ko: 'en', es: 'es',
    'zh-hant': 'tw', 'zh-tw': 'tw', 'zh-hans': 'cn', 'zh-cn': 'cn'
  };

  /* icon, short label, full name (screen readers + tooltip) */
  var TABS = {
    en: [
      ['🏠', 'Home', 'Korea Travel Bible home'],
      ['✈️', 'Booking', 'Book the flight, the bed, the table'],
      ['📍', 'Map', 'All 109 places — free, no sign-up'],
      ['🚇', 'Fares', 'Airport and subway fare calculator'],
      ['🗣️', 'Order', 'Korean order card to show the staff']
    ],
    ja: [
      ['🏠', 'ホーム', 'Korea Travel Bible ホーム'],
      ['✈️', '予約', '航空券・宿・席の予約'],
      ['📍', '地図', '109か所すべて無料・登録不要'],
      ['🚇', '運賃計算', '空港・地下鉄の運賃計算'],
      ['🗣️', '注文', '見せる韓国語オーダーカード']
    ],
    tw: [
      ['🏠', '首頁', 'Korea Travel Bible 首頁'],
      ['✈️', '預約', '機票・住宿・候位'],
      ['📍', '地圖', '109 處全部免費・免註冊'],
      ['🚇', '票價計算', '機場・地鐵票價計算'],
      ['🗣️', '點餐', '給店員看的韓語點餐卡']
    ],
    cn: [
      ['🏠', '首页', 'Korea Travel Bible 首页'],
      ['✈️', '预订', '机票・住宿・候位'],
      ['📍', '地图', '109 处全部免费・免注册'],
      ['🚇', '票价计算', '机场・地铁票价计算'],
      ['🗣️', '点餐', '给店员看的韩语点餐卡']
    ],
    es: [
      ['🏠', 'Inicio', 'Inicio de Korea Travel Bible'],
      ['✈️', 'Reservas', 'Vuelo, hotel y mesa'],
      ['📍', 'Mapa', 'Los 109 lugares, gratis y sin registro'],
      ['🚇', 'Tarifas', 'Calculadora de tarifas de aeropuerto y metro'],
      ['🗣️', 'Pedir', 'Tarjeta coreana para pedir']
    ]
  };

  var ARIA = {
    en: 'Korea Travel Bible quick links', ja: 'Korea Travel Bible クイックリンク',
    tw: 'Korea Travel Bible 快速連結', cn: 'Korea Travel Bible 快速链接', es: 'Accesos rápidos de Korea Travel Bible'
  };

  /* 2093: with the pass switched on (mock/live) the bar shrinks to four
     tabs — home, map, tools, pass — and booking/fares/order live under
     tools. With mode 'off' (or no config loaded) the five tabs above
     render exactly as today and the pass tab never appears. */
  /* 2026-12-15 (P3-1): the fourth tab pointed at the paid Pass that ended on 2026-12-14.
     The same slot now names the free set (#free-guides is the "everything is free" block on
     the home page). The four-tab layout is only used while a pass mode is on, so this
     text is the last place the word Pass could still reach a screen. */
  var TABS4 = {
    en: [['🏠', 'Home', 'Korea Travel Bible home'],
         ['📍', 'Map', 'The 109-place map'],
         ['🧰', 'Tools', 'Booking, fares, order card and more'],
         ['🎁', 'Free', 'All 109 places and every tool — free']],
    ja: [['🏠', 'ホーム', 'Korea Travel Bible ホーム'],
         ['📍', '地図', '109か所の地図'],
         ['🧰', 'ツール', '予約・運賃・注文カードなど'],
         ['🎁', '無料', '109か所と全ツールが無料']],
    tw: [['🏠', '首頁', 'Korea Travel Bible 首頁'],
         ['📍', '地圖', '109 處地圖'],
         ['🧰', '工具', '預約、票價、點餐卡等'],
         ['🎁', '免費', '109 處與全部工具免費']],
    cn: [['🏠', '首页', 'Korea Travel Bible 首页'],
         ['📍', '地图', '109 处地图'],
         ['🧰', '工具', '预订、票价、点餐卡等'],
         ['🎁', '免费', '109 处与全部工具免费']],
    es: [['🏠', 'Inicio', 'Inicio de Korea Travel Bible'],
         ['📍', 'Mapa', 'Los 109 lugares, gratis'],
         ['🧰', 'Herramientas', 'Reservas, tarifas, tarjeta para pedir y más'],
         ['🎁', 'Gratis', 'Los 109 lugares y todas las herramientas, gratis']]
  };
  function passOn() {
    var c = window.KTB_PASS || {};
    return c.mode === 'mock' || c.mode === 'live';
  }

  var PATHS = {
    map: '/hub/nearby/',
    fare: '/tools/subway-cost-calc/',
    order: '/tools/order-card/',
    /* 2026-12-15 (stage 3, §2.9): the Booking tab used to scroll the home page to
       #trip-prep because no booking page existed. It has one now — /hub/booking/ —
       so the tab lands on a page with its own address, its own cards and the
       language already chosen. */
    booking: '/hub/booking/'
  };

  var nav = null;

  function lang() {
    /* ?lang= on the URL wins (the hub screens keep the Spanish link language there
       while showing their English text), then <html lang>, then the path. */
    var q = (document.location.search.match(/[?&]lang=(en|ja|tw|cn|es)\b/) || [])[1];
    if (q) return q.toLowerCase();
    var l = (document.documentElement.getAttribute('lang') || '').toLowerCase();
    if (LANGS[l]) return LANGS[l];
    var m = document.location.pathname.match(/^\/(en|ja|tw|cn|es)(?:\/|$)/i);
    return m ? m[1].toLowerCase() : 'en';
  }

  function hrefs(L) {
    var p = document.location.pathname.replace(/\/index\.html$/, '/');
    var onHub = (p === '/' || p === '/hub/' || /^\/hub\/(around|speak)\/$/.test(p));
    /* 2026-12-15 (P0-1): no tab carries ?lang= any more — robots.txt disallows it, so
       the bar was pointing at URLs the site had told crawlers not to fetch.
       A screen with one address per language (the map, the booking hub) is linked by
       that address; a tool that keeps a single address is linked clean and labelled
       data-lang, and this bar — it sits on nearly every page — stores the label on
       the tap, so the tool opens in the language of the page it was tapped from. */
    function toolHref(path) {
      return [path, ['ja', 'tw', 'cn', 'es'].indexOf(L) === -1 ? 'en' : L];
    }
    function langPath(base) {
      if (['ja', 'tw', 'cn', 'es'].indexOf(L) === -1) return [base, null];
      return [base + L + '/', null];
    }
    var mapHref = function () { return langPath(PATHS.map); };
    if (passOn()) {
      return [['/', null], mapHref(),
              toolHref('/tools/'), ['/#free-guides', null]];
    }
    return [
      ['/', null],
      langPath(PATHS.booking),
      mapHref(),
      toolHref(PATHS.fare),
      toolHref(PATHS.order)
    ];
  }

  function render() {
    var L = lang();
    var tabs = passOn() ? (TABS4[L] || TABS4.en) : (TABS[L] || TABS.en);
    var links = hrefs(L);
    if (!nav) {
      nav = document.createElement('nav');
      nav.className = 'ktb-tabbar';
      document.body.appendChild(nav);
    }
    nav.classList.toggle('ktb-tabbar-4', passOn());
    nav.setAttribute('aria-label', ARIA[L] || ARIA.en);
    var html = '';
    for (var i = 0; i < tabs.length; i++) {
      var lk = links[i] || ['/', null];
      html += '<a href="' + lk[0] + '"' +
        (lk[1] ? ' data-lang="' + lk[1] + '"' : '') +
        ' title="' + tabs[i][2] + '" aria-label="' + tabs[i][2] + '">' +
        '<span class="ktb-tb-i" aria-hidden="true">' + tabs[i][0] + '</span>' +
        '<span class="ktb-tb-l">' + tabs[i][1] + '</span></a>';
    }
    nav.innerHTML = html;
    mark();
  }

  /* The label on a tab is the reader's choice: store it before the page it opens
     reads it. assets/ktb-lang-link.js does the same for ordinary links; the bar
     writes the key itself because it is the one script on nearly every page.
     2026-12-15 — ktbhub.lang.v1 is hub.js's key and hub.js reads it with
     JSON.parse (and calls Traditional 'zh'), so it is written that way here too;
     a bare "ja" made hub.js fall back to English. */
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[data-lang]') : null;
    if (!a) return;
    var l = a.getAttribute('data-lang');
    try {
      localStorage.setItem('ktb.lang', l);
      localStorage.setItem('ktbhub.lang.v1', JSON.stringify(l === 'tw' ? 'zh' : l));
    } catch (err) { }
  }, true);

  function mark() {
    if (!nav) return;
    var p = document.location.pathname.replace(/\/index\.html$/, '/');
    /* 2097: /en/, /ja/, /tw/ and /es/ mirror the root pages, so the tab that
       matches is read from the path without the language prefix. */
    var q = p.replace(/^\/(en|ja|tw|cn|es)(\/|$)/, '/');
    var near = /^\/hub\/nearby(\/(cn|ja|tw|es))?\/?$/.test(q);
    var tools = q.indexOf('/tools/') === 0;
    var booking = /^\/hub\/booking(\/(cn|ja|tw|es))?\/?$/.test(q);
    var h = document.location.hash;
    var idx = -1;
    if (passOn()) {
      if (h === '#free-guides' || h === '#ktb-pass') idx = 3;
      else if (near) idx = 1;
      else if (tools) idx = 2;
      else if (q === '/') idx = 0;
    } else if (q === '/') idx = 0;
    else if (near) idx = 2;
    else if (q === '/tools/subway-cost-calc/') idx = 3;
    else if (q === '/tools/order-card/') idx = 4;
    else if (booking) idx = 1;

    var as = nav.getElementsByTagName('a');
    for (var i = 0; i < as.length; i++) {
      if (i === idx) as[i].setAttribute('aria-current', 'page');
      else as[i].removeAttribute('aria-current');
    }
  }

  /* 2026-12-15 (P1-1): a header language button repainted the page but left the
     address alone, and lang() reads ?lang= before <html lang> — so the bar came
     back in the language the URL still named. A tool's language button now calls
     this once and all three move together: the address, <html lang> (the page
     sets it), and this bar. English drops the parameter instead of writing
     ?lang=en, so a shared link stays the plain address. */
  function setLang(L) {
    L = (L || '').toLowerCase();
    if (["en", "ja", "tw", "cn", "es"].indexOf(L) === -1) L = "en";
    try {
      var keep = (document.location.search || '').replace(/^\?/, '').split('&').filter(function (p) {
        return p && !/^lang=(en|ja|tw|cn|es)$/.test(p);
      });
      if (L !== 'en') keep.push('lang=' + L);
      history.replaceState(null, '', document.location.pathname +
        (keep.length ? '?' + keep.join('&') : '') + document.location.hash);
    } catch (e) { }
    render();
  }

  function boot() {
    render();
    window.addEventListener('hashchange', mark);
    window.addEventListener('pageshow', mark);
    window.addEventListener('popstate', render);
    if (window.MutationObserver) {
      new MutationObserver(function () { render(); })
        .observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }

  window.KTB_TABBAR = { render: render, mark: mark, setLang: setLang };
})();
