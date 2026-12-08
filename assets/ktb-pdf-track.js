/* KTB — shared click measures for the static pages (GA4 events:
   free_pdf_download, affiliate_click).

   This file never loads a tag and never sends anything by itself. The site
   tag (gtag.js, G-LZJCQWM2YS) in each page <head> has already sent the
   page_view and owns the cookie; this script only passes events to it.
   Nothing here cancels, delays or redirects a click: the listener runs in the
   capture phase, records, and gets out of the way.

     free_pdf_download — a click on a same-site .pdf download
     affiliate_click   — a click on a partner booking link
                         (Klook, KKday, Trip.com, GetYourGuide, CatchTable, Creatrip)

   Creem links are NOT measured here (2026-12-06): the same click was landing
   twice, as begin_checkout from this file and as starter_click /
   paid_pack_click from ktb-track.js. ktb-track.js is now the one listener for
   Creem, so one click sends exactly one event, with placement, tool and
   product_id attached.

   Event params: partner, section (id of the block the link sits in), lang,
                 link_url (absolute target).

   If no gtag is present the event is queued in window.dataLayer only when
   that array already exists. */
(function () {
  if (window.__ktbEventTrack) return;
  window.__ktbEventTrack = true;

  /* Partner hosts → the name reported in GA4. First match wins. */
  var PARTNERS = [
    ['klook.com', 'klook'],
    ['kkday.com', 'kkday'],
    ['trip.com', 'trip'],
    ['getyourguide.com', 'getyourguide'],
    ['catchtable.net', 'catchtable'],
    ['creatrip.com', 'creatrip']
  ];

  /* 2026-12-08: Klook and KKday now go out as Travelpayouts tracking links
     (<brand>.tp.st), so the click's host is no longer the partner's own
     domain. The sub-domain of a *.tp.st link names the brand; a bare tp.st
     link carries data-ktb-partner on the anchor instead. */
  var TPST = {
    klook: 'klook', kkday: 'kkday', airalo: 'airalo', saily: 'saily',
    yesim: 'yesim', gigsky: 'gigsky', tiqets: 'tiqets', gocity: 'go-city',
    radicalstorage: 'radical-storage', welcomepickups: 'welcome-pickups',
    gettransfer: 'gettransfer', kiwitaxi: 'kiwitaxi', intui: 'intui',
    wegotrip: 'wegotrip', aviasales: 'aviasales', kiwi: 'kiwi'
  };

  /* <html lang> → the short code the site uses for each edition. */
  var LANGS = {
    en: 'en', ja: 'ja', ko: 'ko', es: 'es',
    'zh-hant': 'tw', 'zh-tw': 'tw', 'zh-hans': 'cn', 'zh-cn': 'cn'
  };

  function anchorFrom(ev) {
    var el = ev.target;
    while (el && el !== document && !(el.tagName && el.tagName.toLowerCase() === 'a')) {
      el = el.parentNode;
    }
    if (!el || el === document || !el.getAttribute) return null;
    return el;
  }

  function absolute(a) {
    try { return new URL(a.getAttribute('href') || '', document.location.href).href; }
    catch (e) { return ''; }
  }

  function hostOf(a) {
    try { return new URL(a.href || a.getAttribute('href') || '', document.location.href).hostname.toLowerCase(); }
    catch (e) { return ''; }
  }

  function partnerOf(a, host) {
    var explicit = (a && a.getAttribute && (a.getAttribute('data-ktb-partner') || '')) || '';
    if (explicit) return explicit;
    if (!host) return '';
    if (host === 'tp.st' || host.slice(-6) === '.tp.st') {
      var label = host === 'tp.st' ? '' : host.slice(0, -6);
      return TPST[label] || label;
    }
    for (var i = 0; i < PARTNERS.length; i++) {
      var d = PARTNERS[i][0];
      if (host === d || host.slice(-(d.length + 1)) === '.' + d) return PARTNERS[i][1];
    }
    return '';
  }

  function langOf() {
    var l = (document.documentElement.getAttribute('lang') || '').toLowerCase();
    if (LANGS[l]) return LANGS[l];
    var m = document.location.pathname.match(/^\/(en|ja|tw|cn|es|ko)(?:\/|$)/i);
    if (m) return m[1].toLowerCase();
    return l || 'unknown';
  }

  /* The nearest <section id> the clicked link sits in; failing that the
     nearest element with an id. GA4 reads this as "which block was clicked". */
  function sectionOf(a) {
    var n = a.parentNode;
    var anyId = '';
    while (n && n !== document) {
      if (n.id) {
        if (n.tagName && n.tagName.toLowerCase() === 'section') return n.id;
        if (!anyId) anyId = n.id;
      }
      n = n.parentNode;
    }
    return anyId || 'page';
  }

  function send(name, params) {
    if (typeof window.gtag === 'function') {
      window.gtag('event', name, params);
      return;
    }
    if (Object.prototype.toString.call(window.dataLayer) === '[object Array]') {
      var row = { event: name };
      for (var k in params) {
        if (Object.prototype.hasOwnProperty.call(params, k)) row[k] = params[k];
      }
      window.dataLayer.push(row);
    }
  }

  function fileName(href) {
    try {
      var u = new URL(href, document.location.href);
      if (u.origin !== document.location.origin) return '';
      var n = (u.pathname.split('/').pop() || '');
      return decodeURIComponent(n);
    } catch (e) {
      return '';
    }
  }

  document.addEventListener('click', function (ev) {
    try {
      var a = anchorFrom(ev);
      if (!a) return;
      var raw = a.getAttribute('href') || '';
      if (!raw || raw.charAt(0) === '#') return;

      var path = document.location.pathname;

      /* 1. Free PDF on this site. */
      if (/\.pdf(?:[?#]|$)/i.test(raw)) {
        var name = fileName(a.href || raw);
        if (!name) return;
        send('free_pdf_download', {
          file_name: name,
          page_path: path,
          content_language: document.documentElement.lang || ''
        });
        return;
      }

      /* 2. Partner booking link. (Creem is measured in ktb-track.js.) */
      var partner = partnerOf(a, hostOf(a));
      if (!partner) return;
      send('affiliate_click', {
        partner: partner,
        section: sectionOf(a),
        lang: langOf(),
        link_url: absolute(a)
      });
    } catch (e) {
      /* A measure must never break the page. */
    }
  }, true);
})();
