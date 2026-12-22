/* Korea Travel Bible analytics repair (2026-12-22, chairman approved).
 * GA4 minimal repair + Cloudflare Web Analytics in parallel.
 * - Loads GA4 G-LZJCQWM2YS only when the page has no gtag yet (no duplicates).
 * - Loads the Cloudflare Web Analytics beacon (free plan, zone already
 *   registered with auto-install, but auto-injection does not reach these
 *   pages, so the beacon is installed explicitly).
 * - Unified events: cta_click, affiliate_click, save_spot, open_today_view.
 * UTM parameters are left in the URL for GA4 source/medium/campaign capture. */
(function () {
  if (window.__ktbAnalytics) return;
  window.__ktbAnalytics = 1;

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
    try { window.gtag('event', name, params || {}); } catch (e) {}
  }
  window.ktbTrack = send;

  if (/\/open-today\//.test(location.pathname)) {
    send('open_today_view', { page_path: location.pathname });
  }

  document.addEventListener('click', function (ev) {
    var a = ev.target.closest ? ev.target.closest('a,button') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    if (a.hasAttribute('data-save-no') || a.classList.contains('ds-heart')) {
      send('save_spot', { spot_no: a.getAttribute('data-save-no') || '', page_path: location.pathname });
      return;
    }
    if (/klook\.com|kkday\.com|getyourguide\.|trip\.com|booking\.com|agoda\.|tp\.st|travelpayouts/.test(href)) {
      send('affiliate_click', { link_url: href.slice(0, 200), page_path: location.pathname });
      return;
    }
    if (a.closest('.ktb-cta-v2') || /open-today|utm_campaign=/.test(href)) {
      send('cta_click', { link_url: href.slice(0, 200), page_path: location.pathname });
    }
  }, true);
})();
