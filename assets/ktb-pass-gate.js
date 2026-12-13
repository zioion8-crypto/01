/* Pass boundary for speak / day-route (2094 C, 2091 A-3).
   Free minimum: speak 6 phrases, day-route 3 stops. Applies ONLY in
   mock/live mode and only when no pass token is stored; mode 'off'
   leaves both pages exactly as today. Affiliate/share links are never
   touched. The notice links to the pass picker on the home page.
   2026-12-12 — the speak page is no longer count-gated here. speak.js already
   keeps the six lines marked free: 1 open and renders the other 33 as 🔒 cards
   with the unlock panel, and the page's title, intro and locked-card subtext all
   say "6 free". Counting the first three cards on top of that hid four of the six
   (the allergy, taxi, payment, help and police lines) and left 2 locked cards
   above the notice, so a reader was promised 6 and shown 1. The list now keeps
   speak.js's own 6-free boundary; only the day-route stops are count-gated. */
(function () {
  'use strict';
  var cfg = window.KTB_PASS || {};
  if (cfg.mode !== 'mock' && cfg.mode !== 'live') return;
  var hasToken = false;
  try { hasToken = !!localStorage.getItem('ktb_pass_token'); } catch (e) {}
  if (cfg.mode === 'mock') {
    try {
      var m = JSON.parse(localStorage.getItem('ktb_pass_mock') || 'null');
      if (m && (m.state === 'active' || m.state === 'expiring' || m.state === 'lifetime')) hasToken = true;
    } catch (e) {}
  }
  if (hasToken) return;

  var lang = (document.documentElement.lang || 'en').toLowerCase();
  var NOTICE = {
    en: 'Free preview ends here. A pass unlocks the rest.',
    ja: '無料プレビューはここまでです。パスで残りが開きます。',
    tw: '免費預覽到此為止，通行證可解鎖其餘內容。',
    cn: '免费预览到此为止，通行证可解锁其余内容。',
    es: 'La vista gratuita termina aquí. El pase desbloquea el resto.'
  };
  var key = lang.indexOf('ja') === 0 ? 'ja'
    : (lang.indexOf('zh-tw') === 0 || lang.indexOf('zh-hant') === 0) ? 'tw'
    : lang.indexOf('zh') === 0 ? 'cn'
    : lang.indexOf('es') === 0 ? 'es' : 'en';

  function gate(selector, keep) {
    var items = document.querySelectorAll(selector);
    if (items.length <= keep) return false;
    var firstHidden = null;
    items.forEach(function (el, i) {
      if (i >= keep) { el.style.display = 'none'; el.setAttribute('data-ktb-gated', '1'); if (!firstHidden) firstHidden = el; }
    });
    if (document.querySelector('.ktb-pass-gate-note')) return true;
    var note = document.createElement('p');
    note.className = 'ktb-pass-gate-note';
    note.setAttribute('role', 'status');
    note.style.cssText = 'font-size:16px;line-height:1.5;padding:16px;border:1px solid #e6e0d2;border-radius:16px;background:#fffdf7';
    var a = document.createElement('a');
    /* 2026-12-13 — on day-route the gate used to send the visitor to /#ktb-pass, which
       throws away the route they just built (the stops live in the page, not in the home
       page's URL). There the live $2.99 checkout opens in its own tab instead. speak keeps
       the pass picker: its list is static, so nothing is lost by leaving the page. */
    if (location.pathname.indexOf('/tools/day-route') === 0) {
      a.href = (window.KTB_PASS && window.KTB_PASS.checkoutUrls && window.KTB_PASS.checkoutUrls['24h'])
        || 'https://www.creem.io/payment/prod_4DZZvoY3E5cIU5RdQCbFaV';
      a.target = '_blank';
      a.rel = 'noopener';
      a.setAttribute('data-ktb-placement', 'tool-day-route-24h');
    } else {
      a.href = '/#ktb-pass';
    }
    a.textContent = NOTICE[key];
    note.appendChild(a);
    firstHidden.parentNode.insertBefore(note, firstHidden);
    return true;
  }

  function apply() {
    /* day-route stop cards; speak.js enforces its own six free lines.
       Day-route cards are generated after input, so this re-runs on DOM
       changes (2096 P1-5); affiliate/share links are never touched. */
    gate('.card', 3);
  }
  function init() {
    apply();
    var timer = null;
    var obs = new MutationObserver(function () {
      if (timer) return;
      timer = setTimeout(function () { timer = null; apply(); }, 150);
    });
    obs.observe(document.body, { childList: true, subtree: true });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
