/* KTB — starter_click for the $1.99 Starter Map (prod_Mb7RZtXxGHncjGZPhhvjf).
   2026-12-05, from Hark's 407 baseline: the starter had 0 clicks on every landing.
   Loaded by the five GA4 landings only (/, /en/, /ja/, /tw/, /es/); /cn/ keeps its
   no-external-script budget for the mainland.

   It sends one event and gets out of the way — the click is recorded in the
   capture phase, nothing is cancelled, delayed or redirected.

     starter_click { lang, placement, product_id, price }
     placement = data-ktb-placement on the anchor: hero | card | footer

   Without gtag (blocked, or AdBlock) the listener does nothing. */
(function () {
  if (window.__ktbStarterTrack) return;
  window.__ktbStarterTrack = true;

  var PRODUCT = 'prod_Mb7RZtXxGHncjGZPhhvjf';
  var PRICE = 1.99;
  /* <html lang> → the short code the site uses for each edition. hub.js rewrites
     lang on the root when a reader picks a language, so read it at click time. */
  var LANGS = {
    en: 'en', ja: 'ja', es: 'es', ko: 'ko',
    'zh-hant': 'tw', 'zh-tw': 'tw', 'zh-hans': 'cn', 'zh-cn': 'cn'
  };

  function up(el, sel) {
    while (el && el.nodeType === 1) {
      if (el.matches ? el.matches(sel) : false) return el;
      el = el.parentElement;
    }
    return null;
  }

  function lang() {
    var l = (document.documentElement.getAttribute('lang') || '').toLowerCase();
    return LANGS[l] || l.split('-')[0] || 'en';
  }

  function placement(a) {
    var p = a.getAttribute('data-ktb-placement');
    if (p) return p;
    if (up(a, '.ktb-plus')) return 'hero';
    if (up(a, '.ktb-jn-b')) return 'card';
    if (up(a, '.ktb-ps-a') || up(a, 'footer')) return 'footer';
    return 'card';
  }

  document.addEventListener('click', function (ev) {
    var a = up(ev.target, 'a[href]');
    if (!a || a.href.indexOf(PRODUCT) === -1) return;
    if (!window.gtag) return;
    try {
      gtag('event', 'starter_click', {
        lang: lang(),
        placement: placement(a),
        product_id: PRODUCT,
        price: PRICE
      });
    } catch (e) {}
  }, true);
})();
