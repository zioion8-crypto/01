/* Korea Travel Bible analytics (820, 2026-12-25 chairman: full-funnel sensors).
 * GA4 G-LZJCQWM2YS + Cloudflare Web Analytics. Zero PII: only anonymous
 * codes/numbers/internal paths are sent — never pasted text, search terms,
 * emails, free-input addresses, filenames, CSV contents, hash list contents,
 * map URLs or clipboard contents.
 * Microsoft Clarity: global edition only (project zz01yoxh4v, 2026-12-26).
 * CN host / /cn/ path never loads it; inputs/results stay masked.
 * ?qa=1 disables every event. */
(function () {
  if (window.__ktbAnalytics) return;
  window.__ktbAnalytics = 1;
  var QA = /[?&]qa=1(?:&|$)/.test(location.search);
  window.__KTB_CLARITY_ID = window.__KTB_CLARITY_ID || 'zz01yoxh4v';
  var CLARITY_ID = window.__KTB_CLARITY_ID;
  var path = location.pathname;
  var lang = location.hostname.indexOf('cn.') === 0 || path.indexOf('/cn/') === 0 ? 'cn'
    : path.indexOf('/ja/') === 0 ? 'ja' : path.indexOf('/tw/') === 0 ? 'tw'
    : path.indexOf('/es/') === 0 ? 'es' : 'en';
  function pageType() {
    if (path.indexOf('/open-today') > -1) return 'open_today';
    if (path.indexOf('/alerts') > -1) return 'alerts';
    if (path.indexOf('/hub/shop') > -1) return 'shop';
    if (path.indexOf('/arrival') > -1) return 'arrival';
    if (path.indexOf('/near') > -1) return 'near';
    if (path.indexOf('/tools') > -1 || path.indexOf('/cheat-sheet') > -1) return 'tool';
    if (path.indexOf('/hub') > -1 || path === '/' || /^\/(en|ja|tw|es|cn)\/$/.test(path)) return 'hub';
    return 'other';
  }
  if (QA) { window.ktbTrack = function () {}; return; }

  var GA_ID = 'G-LZJCQWM2YS';
  window.dataLayer = window.dataLayer || [];
  if (typeof window.gtag !== 'function') {
    window.gtag = function () { window.dataLayer.push(arguments); };
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
    window.gtag('js', new Date());
    window.gtag('config', GA_ID);
  }
  if (!document.querySelector('script[src*="cloudflareinsights.com/beacon"]')) {
    var b = document.createElement('script');
    b.defer = true;
    b.src = 'https://static.cloudflareinsights.com/beacon.min.js';
    b.setAttribute('data-cf-beacon', '{"token":"e37e870e7f4849959b4c45f89248b903"}');
    document.head.appendChild(b);
  }
  function send(name, params) {
    params = params || {};
    if (!params.lang) params.lang = lang;
    if (!params.page_path) params.page_path = path;
    try { window.gtag('event', name, params); } catch (e) {}
  }
  window.ktbTrack = send;

  /* Clarity masking: every input/textarea + user-list containers. */
  function maskAll(root) {
    var els = (root || document).querySelectorAll ?
      (root || document).querySelectorAll('textarea,input,#g2n-results,#g2n-my-list-wrap') : [];
    for (var i = 0; i < els.length; i++) els[i].setAttribute('data-clarity-mask', 'true');
    if (root && root.setAttribute && /^(TEXTAREA|INPUT)$/.test(root.tagName || ''))
      root.setAttribute('data-clarity-mask', 'true');
  }
  function startMasking() {
    maskAll(document);
    if (window.MutationObserver && document.body) {
      new MutationObserver(function (muts) {
        muts.forEach(function (m) {
          m.addedNodes.forEach(function (n) { if (n.nodeType === 1) maskAll(n); });
        });
      }).observe(document.body, { childList: true, subtree: true });
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', startMasking);
  else startMasking();

  /* Clarity loader: global edition only, never CN, never with empty ID. */
  if (CLARITY_ID && location.hostname.indexOf('cn.') !== 0 && path.indexOf('/cn/') !== 0) {
    (function (c, l, a, r, i) {
      c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
      var t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i;
      var y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
    })(window, document, 'clarity', 'script', CLARITY_ID);
  }

  if (path.indexOf('/open-today') > -1) send('open_today_view', {});

  /* scroll_depth 25/50/75/90, once each per page. */
  var fired = {}, ticking = false;
  function checkScroll() {
    ticking = false;
    var doc = document.documentElement;
    var total = Math.max(doc.scrollHeight, document.body ? document.body.scrollHeight : 0);
    if (!total) return;
    var pct = (window.scrollY + window.innerHeight) / total * 100;
    [25, 50, 75, 90].forEach(function (step) {
      if (!fired[step] && pct >= step) {
        fired[step] = 1;
        send('scroll_depth', { percent: step, page_type: pageType() });
      }
    });
  }
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; setTimeout(checkScroll, 200); }
  }, { passive: true });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', checkScroll);
  else checkScroll();

  /* map_bridge_open: folded map sheet expansion. */
  document.addEventListener('toggle', function (ev) {
    var d = ev.target;
    if (d && d.hasAttribute && d.hasAttribute('data-map-bridge-sheet') && d.open) {
      var p = { surface: pageType() === 'near' ? 'near' : pageType() === 'open_today' ? 'open_today' : 'detail' };
      var no = d.getAttribute('data-spot-no');
      if (no) p.spotNo = parseInt(no, 10);
      send('map_bridge_open', p);
    }
  }, true);

  var PARTNERS = [
    ['agoda', /(^|\.)(agoda\.com|anrdoezrs\.net|dpbolvw\.net|kqzyfj\.com|jdoqocy\.com|tkqlhce\.com)$/],
    ['klook', /(^|\.)(klook\.tp\.st|klook\.com)$/],
    ['kkday', /(^|\.)(kkday\.tp\.st|kkday\.com)$/],
    ['getyourguide', /(^|\.)getyourguide\.com$/],
    ['trip', /(^|\.)trip\.com$/],
    ['booking', /(^|\.)booking\.com$/],
    ['airalo', /(^|\.)airalo\.tp\.st$/],
    ['radicalstorage', /(^|\.)radicalstorage\.tp\.st$/],
    ['creatrip', /(^|\.)creatrip\.com$/]
  ];
  function partnerOf(href) {
    var host = '';
    try { host = new URL(href, location.href).hostname; } catch (e) { return null; }
    for (var i = 0; i < PARTNERS.length; i++) if (PARTNERS[i][1].test(host)) return PARTNERS[i][0];
    if (/(^|\.)(tp\.st|tp\.media|travelpayouts\.com)$/.test(host)) return 'other';
    return null;
  }
  function cleanUrl(href) {
    try { var u = new URL(href, location.href); return (u.hostname + u.pathname).slice(0, 100); }
    catch (e) { return ''; }
  }
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest ? ev.target.closest('a,button') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    if (a.hasAttribute('data-addr-copy')) {
      var p = { surface: a.getAttribute('data-addr-copy') || 'detail' };
      var no = a.getAttribute('data-spot-no');
      if (no) p.spotNo = parseInt(no, 10);
      send('addr_copy', p);
      return;
    }
    if (a.hasAttribute('data-save-no') || a.classList.contains('ds-heart')) {
      send('save_spot', { spot_no: a.getAttribute('data-save-no') || '' });
      return;
    }
    if (href.indexOf('/tools/order-card/') > -1) {
      var q = {};
      try { new URL(href, location.href).searchParams.forEach(function (v, k) { q[k] = v; }); } catch (e) {}
      var op = {};
      if (q.spot) op.spotNo = parseInt(q.spot, 10);
      if (q.tab && /^(food|shop|taxi)$/.test(q.tab)) op.tab = q.tab;
      send('order_card_open', op);
      return;
    }
    var partner = href ? partnerOf(href) : null;
    if (partner) { send('outbound_affiliate', { partner: partner, surface: pageType() }); return; }
    if (a.closest('.ktb-cta-v2') || href.indexOf('open-today') > -1 || href.indexOf('utm_campaign=') > -1) {
      send('cta_click', { link_url: cleanUrl(href) });
    }
  }, true);
})();
