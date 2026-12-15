/* KTB — the reader's language, carried without ?lang= in any link (2026-12-15).

   Until today every in-site link to a one-address tool was written with the
   language stuck on the end (/tools/order-card/?lang=ja), while robots.txt
   disallows /*?lang= — so the site's own navigation pointed crawlers at URLs it
   had just told them not to fetch (Red Team audit 2026-12-15, P0-1).

   The link now carries the clean address and a data-lang label, and this file
   remembers the label when it is tapped:

     <a href="/tools/order-card/" data-lang="ja">注文カード</a>

   A page that is prerendered in one language names it by its address
   (/ja/, /hub/nearby/ja/, the language lock on <html>) and that is remembered on
   arrival, so the reader does not have to say it twice. A tool that switches
   language in place (the EN / 日本語 / 繁體 / 简体 buttons) is followed too: the
   <html lang> it writes is remembered.

   The tool pages read the stored value between ?lang= and navigator.language, so
   an old ?lang= link still wins, and a first visit with no choice behind it still
   follows the browser. Storage is this browser only — nothing leaves the device.

   Key: ktb.lang, a plain string (the tools read it that way). The hub screens keep
   their own memory in ktbhub.lang.v1, which hub.js reads with JSON.parse — so that
   key is written JSON-encoded here, exactly as hub.js writes it. Until 2026-12-15
   this file stored a bare "ja" in it, JSON.parse threw, and every arrival from
   /ja/, /es/, /tw/ or /cn/ landed on /hub/speak/, /hub/around/ and the tools in
   English. */
(function () {
  if (window.KTB_LANG) return;

  var KEY = 'ktb.lang';
  var LEGACY = 'ktbhub.lang.v1';
  var OK = /^(en|ja|tw|cn|es)$/;

  function norm(v) {
    v = String(v || '').toLowerCase().replace(/["']/g, '').replace(/_/g, '-');
    if (v === 'zh' || v === 'zh-hant' || v === 'zh-tw' || v === 'zh-hk') return 'tw';
    if (v === 'zh-hans' || v === 'zh-cn' || v === 'zh-sg') return 'cn';
    return OK.test(v) ? v : '';
  }

  /* get() → the stored language, or '' ; get(['en','es']) → only from that list */
  function get(allowed) {
    var v = '';
    try {
      v = norm(localStorage.getItem(KEY)) || norm(localStorage.getItem(LEGACY));
    } catch (e) {}
    if (!v) return '';
    if (allowed && allowed.indexOf(v) === -1) return '';
    return v;
  }

  function set(l) {
    l = norm(l);
    if (!l) return;
    try {
      localStorage.setItem(KEY, l);
      /* hub.js: JSON.parse of ktbhub.lang.v1, and its "Traditional" code is 'zh' */
      localStorage.setItem(LEGACY, JSON.stringify(l === 'tw' ? 'zh' : l));
    } catch (e) {}
  }

  /* The language named by the address: ?lang= first (an old link or an explicit
     choice), then a language segment (/ja/, /hub/booking/es/), then the cn. host,
     then the page's own lock or <html lang>. */
  function fromQuery() {
    return norm((location.search.match(/[?&]lang=([A-Za-z_-]+)/) || [])[1]);
  }
  function fromPath() {
    if (location.hostname.indexOf('cn.') === 0) return 'cn';
    var segs = location.pathname.split('/');
    for (var i = segs.length - 1; i > 0; i--) {
      var s = norm(segs[i]);
      if (s) return s;
    }
    return '';
  }
  function fromPage() {
    var lock = document.documentElement.getAttribute('data-lang-lock');
    return norm(lock) || norm(document.documentElement.getAttribute('lang'));
  }

  /* 1) an address that names a language is a choice, and is remembered */
  var q = fromQuery();
  if (q) set(q);
  else {
    /* 2) a page prerendered in one language (path or lock) names it too. A plain
       English page without a lock says nothing: the reader may have chosen
       Japanese on the previous screen and the next tool should still open so. */
    var path = fromPath();
    var lock = norm(document.documentElement.getAttribute('data-lang-lock'));
    if (path || lock) set(path || lock);
  }

  /* 3) a link that names its language is remembered on the tap, before the page
     it opens reads it. The click is only read — nothing is cancelled. */
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[data-lang]') : null;
    if (!a) return;
    set(a.getAttribute('data-lang'));
  }, true);

  /* 4) a tool that switches language in place writes <html lang>; follow it, so the
     next page opens in the language the reader last read. */
  try {
    if (window.MutationObserver) {
      new MutationObserver(function () {
        var l = norm(document.documentElement.getAttribute('lang'));
        if (l) set(l);
      }).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
    }
  } catch (e) {}

  window.KTB_LANG = { get: get, set: set, page: fromQuery() || fromPath() || fromPage() };
})();
