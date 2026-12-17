/* KTB — one click listener for every Creem link on the site.
   2026-12-06, from Jiha's GA4 spec (starter_click · paid_pack_click · purchase_complete).

   Sends one event per click and gets out of the way: the click is read in the
   capture phase, nothing is cancelled, delayed or redirected.

     starter_click    $2.99 24-hour pass   (prod_4DZZvoY3E5cIU5RdQCbFaV, live since
                      2026-12-12; the retired prod_Mb7RZtXxGHncjGZPhhvjf still counts)
     free_pager_click the $0 one-page guide by email (prod_1ltGybaOzA2WB4Ci7QuL5y)
                      measured apart from the paid packs so the email list has its own number
     paid_pack_click  $4.99 72-hour pass, $6.99 guide+map, any other pack id
     ktb_standalone_open  the page was opened from the home screen (once per session)

     params: lang, page_path, placement, tool, product_id, value, currency
     placement = data-ktb-placement on the anchor: hero | card | inline | footer | tool_result
                 (unset falls back to the container it sits in)
     tool      = order-card | subway-cost-calc | nearby | none (from the path)

   The same click is kept in localStorage (ktb_last_click, 24h) so /thanks/ can
   attribute the purchase to the page, placement and tool that produced it.

   Without gtag (blocked, or AdBlock) the listener does nothing. */
(function () {
  if (/[?&]qa=1(?:&|$)/.test(location.search)) return; /* 2090 QA guard */
  if (window.__ktbTrack) return;
  window.__ktbTrack = true;

  /* dormant — 전면 무료, 미사용. 아래 가격 상수는 롤백용으로만 남긴다.
     list price, and the price a discount link shows at checkout.
     2026-12-13: the four live Creem tiers (assets/ktb-pass-config.js, live since
     2026-12-12) join the map. Until now a click on one of them was dropped here —
     the check below returns early on an unknown product — so the pass CTAs and the
     new house banner measured nothing in GA4. */
  var P = {
    prod_Mb7RZtXxGHncjGZPhhvjf: { list: 1.99 },
    prod_ZWD2PZT3J2OKTTsO6ba7t: { list: 4.99, disc: 4.00 },
    prod_6Djyg7VKiPQwMbplXauout: { list: 12.99, disc: 10.40 },
    prod_7c1BYTueW3C6459n4Tb92v: { list: 14.99 },
    prod_1ltGybaOzA2WB4Ci7QuL5y: { list: 0 },
    prod_4DZZvoY3E5cIU5RdQCbFaV: { list: 2.99 },
    prod_2oLSTfGdGMXq5vryOHTvOo: { list: 4.99 },
    prod_2HXqrS7CNPesKZrEXefVbn: { list: 6.99 },
    prod_5eun75wtZuDTFXnUTBqepg: { list: 19.99 }
  };
  /* starter_click is the 24-hour product, old id and live id alike */
  var STARTER = { prod_Mb7RZtXxGHncjGZPhhvjf: 1, prod_4DZZvoY3E5cIU5RdQCbFaV: 1 };
  var FREE_PAGER = 'prod_1ltGybaOzA2WB4Ci7QuL5y';

  function tool() {
    var p = location.pathname;
    if (p.indexOf('/tools/order-card') === 0) return 'order-card';
    if (p.indexOf('/tools/subway-cost-calc') === 0) return 'subway-cost-calc';
    if (p.indexOf('/hub/nearby') === 0) return 'nearby';
    return 'none';
  }

  function up(el, sel) {
    while (el && el.nodeType === 1) {
      if (el.matches ? el.matches(sel) : false) return el;
      el = el.parentElement;
    }
    return null;
  }

  function placement(a) {
    var p = a.getAttribute('data-ktb-placement');
    if (p) return p;
    if (up(a, '.ktb-plus-rows') || up(a, '.ktb-plus')) return 'hero';
    if (up(a, '.exitb') || up(a, '.ktb-exit')) return 'tool_result';
    if (up(a, '.ktb-ps-a') || up(a, 'footer')) return 'footer';
    if (up(a, '.ktb-jn-b') || up(a, '.pcard') || up(a, '.deal') || up(a, '.upc') || up(a, '.mp-btn')) return 'card';
    return 'inline';
  }

  document.addEventListener('click', function (ev) {
    var a = up(ev.target, 'a[href]');
    if (!a || a.href.indexOf('creem.io') === -1) return;
    var m = a.href.match(/prod_[A-Za-z0-9]+/);
    if (!m) return;
    var id = m[0];
    var price = P[id];
    if (!price) return;
    if (!window.gtag) return;
    var d = {
      lang: document.documentElement.getAttribute('lang') || 'unknown',
      page_path: location.pathname,
      placement: placement(a),
      tool: tool(),
      product_id: id,
      value: (price.disc && /discount_code=/.test(a.href)) ? price.disc : price.list,
      currency: 'USD'
    };
    /* A $0 download must not overwrite the click that /thanks/ attributes a paid
       purchase to, so the free guide is measured but not stored. */
    if (id !== FREE_PAGER) {
      try { localStorage.setItem('ktb_last_click', JSON.stringify(Object.assign({ ts: Date.now() }, d))); } catch (e) {}
    }
    try { gtag('event', STARTER[id] ? 'starter_click' : (id === FREE_PAGER ? 'free_pager_click' : 'paid_pack_click'), d); } catch (e) {}
  }, true);

  /* ktb_standalone_open — the page is running from the home screen, not from a tab.
     That is the one number the install button is judged by: prompt taps say how many
     tried, this says how many came back through the icon. Once per session, so a
     reader who moves between pages is not counted twice; first_open marks the first
     time this browser ever opened standalone. */
  (function () {
    var standalone = (window.matchMedia && matchMedia('(display-mode: standalone)').matches) ||
      navigator.standalone === true;
    if (!standalone) return;
    var first = false;
    try {
      if (sessionStorage.getItem('ktb_standalone_seen')) return;
      sessionStorage.setItem('ktb_standalone_seen', '1');
      var n = Number(localStorage.getItem('ktb_standalone_opens') || 0) + 1;
      localStorage.setItem('ktb_standalone_opens', String(n));
      first = n === 1;
    } catch (e) {}
    if (!window.gtag) return;
    try {
      gtag('event', 'ktb_standalone_open', {
        lang: document.documentElement.getAttribute('lang') || 'unknown',
        page_path: location.pathname,
        first_open: first
      });
    } catch (e) {}
  })();
})();
