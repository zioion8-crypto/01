/* Korea Travel Bible common share module (instruction 798 stage 1, item A).
 * 1-tap share: navigator.share first, clipboard copy fallback, manual prompt last.
 * Every shared URL carries utm_source=share for GA4 source separation.
 * Events: share_click on tap, share_complete on success (method param).
 * Usage: <button data-ktb-share data-placement="near" data-area="hongdae-mapo">…</button>
 * Optional: data-share-url, data-share-title, data-share-text, data-medium, data-campaign.
 * Auto-injects a share button on /near/ pages and KML download points when
 * the page has none, so generated pages need only this script tag. */
(function () {
  'use strict';
  if (window.__ktbShare) return;
  window.__ktbShare = 1;

  var path = location.pathname;
  var isCnHost = location.hostname === 'cn.koreatravelbible.com';
  var lang = isCnHost || /\/cn\//.test(path) || /^zh-(cn|hans)/i.test(document.documentElement.lang || '') ? 'cn'
    : /\/ja\//.test(path) ? 'ja' : /\/tw\//.test(path) ? 'tw' : /\/es\//.test(path) ? 'es' : 'en';

  var L = {
    en: { send: 'Send to a friend', copied: 'Link copied', brand: 'Korea Travel Bible' },
    ja: { send: '友だちに送る', copied: 'リンクをコピーしました', brand: 'ソウル攻略 · Korea Travel Bible' },
    tw: { send: '傳給朋友', copied: '已複製連結', brand: '首爾攻略 · Korea Travel Bible' },
    cn: { send: '发给朋友', copied: '链接已复制', brand: '首尔攻略 · Korea Travel Bible' },
    es: { send: 'Enviar a un amigo', copied: 'Enlace copiado', brand: 'Korea Travel Bible' }
  };
  var t = L[lang] || L.en;

  function track(name, p) {
    p = p || {};
    try {
      if (/[?&]qa=1(?:&|$)/.test(location.search) || window.__KTB_QA_BLOCKED) return;
      /* 2026-12-27: ktb-analytics.js exposes window.ktbTrack(name, params), which
         sends the event to GA4 (non-CN) and to the first-party /__ktb/e beacon.
         Use it when present so share_click/share_complete reach D1 and survive the
         CN gtag stub; fall back to gtag() only without ktbTrack, so GA4 never gets
         the same event twice (ktbTrack calls gtag itself). */
      if (typeof window.ktbTrack === 'function') { window.ktbTrack(name, p); return; }
      if (typeof window.gtag === 'function') window.gtag('event', name, p);
    } catch (e) {}
  }

  function withUtm(rawUrl, medium, campaign) {
    try {
      var u = new URL(rawUrl, location.origin);
      if (!u.searchParams.get('utm_source')) u.searchParams.set('utm_source', 'share');
      if (!u.searchParams.get('utm_medium')) u.searchParams.set('utm_medium', medium || 'web_share');
      if (!u.searchParams.get('utm_campaign')) u.searchParams.set('utm_campaign', campaign || 'share_798');
      return u.toString();
    } catch (e) { return rawUrl; }
  }

  function toast(msg) {
    var el = document.createElement('div');
    el.textContent = msg;
    el.setAttribute('role', 'status');
    el.style.cssText = 'position:fixed;left:50%;top:10px;transform:translateX(-50%);z-index:9999;pointer-events:none;' +
      'height:32px;line-height:32px;background:#2b2118;color:#fff;padding:0 16px;border-radius:999px;font-size:13px;box-shadow:0 4px 16px rgba(0,0,0,.25)';
    document.body.appendChild(el);
    setTimeout(function () { el.remove(); }, 2400);
  }

  function share(opts) {
    opts = opts || {};
    var placement = opts.placement || 'page';
    var url = withUtm(opts.url || location.href, opts.medium, opts.campaign);
    var title = opts.title || document.title;
    var text = opts.text || (title + ' — ' + t.brand);
    /* 830: optional content/tool/method params; absent on legacy calls. */
    var extra = {};
    if (opts.content) extra.content = opts.content;
    if (opts.tool) extra.tool = opts.tool;
    if (opts.method) extra.method = opts.method;
    track('share_click', Object.assign({ placement: placement, area: opts.area || '', lang: lang, page_path: path }, extra));
    function done(method) {
      track('share_complete', Object.assign({ placement: placement, method: method, area: opts.area || '', lang: lang, page_path: path }, extra));
    }
    if (opts.trackOnly) return; /* 830: event only (e.g. card PNG download) */
    if (opts.copyOnly) { /* 830: Copy link — URL only to clipboard */
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url)
          .then(function () { done('clipboard'); toast(t.copied); })
          .catch(function () { prompt(t.send, url); done('manual'); });
      } else { prompt(t.send, url); done('manual'); }
      return;
    }
    if (navigator.share) {
      navigator.share({ title: title, text: text, url: url })
        .then(function () { done('web_share'); })
        .catch(function () { /* user cancelled: no event, no fallback nag */ });
    } else if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text + '\n' + url)
        .then(function () { done('clipboard'); toast(t.copied); })
        .catch(function () { prompt(t.send, url); done('manual'); });
    } else {
      prompt(t.send, url);
      done('manual');
    }
  }
  window.ktbShare = share;

  function makeButton(placement, area) {
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'ktb-share-btn';
    b.textContent = '↗ ' + t.send;
    b.setAttribute('data-ktb-share', '');
    b.setAttribute('data-placement', placement);
    if (area) b.setAttribute('data-area', area);
    if (placement === 'near') {
      /* 800 P1: compact inline share so the first affiliate card stays above the fold */
      b.style.cssText = 'display:flex;width:fit-content;align-items:center;gap:4px;margin:6px 0 6px auto;padding:0 12px;' +
        'border:1px solid #f0643c;border-radius:999px;background:#fff;color:#c2410c;font-weight:700;font-size:13px;cursor:pointer;height:36px;min-height:36px';
    } else {
      b.style.cssText = 'display:inline-flex;align-items:center;gap:6px;margin:10px 0;padding:12px 20px;' +
        'border:0;border-radius:999px;background:#f0643c;color:#fff;font-weight:700;font-size:15px;cursor:pointer;min-height:44px';
    }
    return b;
  }

  function bind(root) {
    (root || document).querySelectorAll('[data-ktb-share]').forEach(function (el) {
      if (el.__ktbShareBound) return;
      el.__ktbShareBound = 1;
      el.addEventListener('click', function () {
        share({
          placement: el.getAttribute('data-placement') || 'page',
          area: el.getAttribute('data-area') || '',
          url: el.getAttribute('data-share-url') || undefined,
          title: el.getAttribute('data-share-title') || undefined,
          text: el.getAttribute('data-share-text') || undefined,
          medium: el.getAttribute('data-medium') || undefined,
          campaign: el.getAttribute('data-campaign') || undefined
        });
      });
    });
  }

  function autoInject() {
    /* B0: open-today / alerts — these surfaces carry no ktb-install loader,
       so they load this module directly; one share button under the heading. */
    if (/\/(open-today|alerts)\//.test(path) && !document.querySelector('[data-ktb-share]')) {
      var hh = document.querySelector('h1');
      if (hh) {
        var placement = /\/open-today\//.test(path) ? 'open_today' : 'alerts';
        hh.parentNode.insertBefore(makeButton(placement, ''), hh.nextSibling);
      }
    }
    /* B: /near/ 280 surfaces — one share button under the first heading. */
    if (/\/near\//.test(path) && !document.querySelector('[data-ktb-share]')) {
      var h = document.querySelector('h1');
      if (h) {
        var seg = path.replace(/\/$/, '').split('/');
        var btn = makeButton('near', seg[seg.length - 1] || '');
        h.parentNode.insertBefore(btn, h.nextSibling);
      }
    }
    /* F: KML download points — share button right after each KML link. */
    document.querySelectorAll('a[href$=".kml"]').forEach(function (a) {
      if (a.__ktbKmlShare) return;
      a.__ktbKmlShare = 1;
      var b = makeButton('kml', '');
      b.setAttribute('data-share-url', location.origin + '/free/');
      b.setAttribute('data-medium', 'kml');
      b.setAttribute('data-campaign', 'kml_share');
      a.parentNode.insertBefore(b, a.nextSibling);
      a.addEventListener('click', function () {
        track('kml_download', { page_path: path, lang: lang });
      });
    });

    /* B2: /near/ internal-link block (open-today + order card + near index). */
    if (/\/near\//.test(path) && !document.querySelector('.ktb-near-links')) {
      var lp = lang === 'en' || lang === 'cn' ? '' : '/' + lang;
      var nav = document.createElement('nav');
      nav.className = 'ktb-near-links';
      nav.style.cssText = 'display:flex;flex-wrap:wrap;gap:8px;margin:18px 0';
      nav.innerHTML = '<a href="' + lp + '/open-today/">109 · open today</a>' +
        '<a href="' + lp + '/tools/order-card/">Order card</a>' +
        '<a href="' + lp + '/near/">All areas</a>';
      nav.querySelectorAll('a').forEach(function (a) {
        a.style.cssText = 'padding:10px 16px;border:1px solid #f0643c;border-radius:999px;color:#c2410c;text-decoration:none;font-weight:700;font-size:14px';
      });
      document.body.appendChild(nav);
    }
    /* C1: order-card share (deep link #card=<tab>, landing opens that tab). */
    if (/\/tools\/order-card\//.test(path)) {
      var m = location.hash.match(/#card=([a-z]+)/);
      if (m) { var tab = document.getElementById('tab-' + m[1]); if (tab) tab.click(); }
      if (!document.querySelector('[data-placement="order_card"]')) {
        var ob = makeButton('order_card', '');
        ob.addEventListener('click', function () {
          var active = document.querySelector('.ds-sit[aria-selected="true"]');
          var card = active ? (active.getAttribute('data-tab') || '') : '';
          share({ placement: 'order_card', area: card, url: location.origin + path + (card ? '#card=' + card : ''), medium: 'order_card', campaign: 'order_card_share' });
        }, true);
        var anchor = document.getElementById('btnCopy');
        if (anchor && anchor.parentNode) anchor.parentNode.appendChild(ob); else document.body.appendChild(ob);
      }
    }
    /* C2: subway calc share (inputs encoded in query). */
    if (/\/tools\/subway-cost-calc\//.test(path) && !document.querySelector('[data-placement="calc"]')) {
      var cb = makeButton('calc', '');
      cb.addEventListener('click', function () {
        var d = (document.getElementById('daysV') || {}).textContent || '';
        var r = (document.getElementById('ridesV') || {}).textContent || '';
        share({ placement: 'calc', url: location.origin + path + '?days=' + encodeURIComponent(d) + '&rides=' + encodeURIComponent(r), medium: 'calc', campaign: 'calc_share' });
      }, true);
      var verdict = document.getElementById('verdict');
      if (verdict && verdict.parentNode) verdict.parentNode.insertBefore(cb, verdict.nextSibling); else document.body.appendChild(cb);
    }
    /* 800 P1/P2: booking/shop share stays Secondary so affiliate CTAs keep
       the Primary fill; shop keeps bottom clearance for the last card. */
    if (/\/hub\/(booking|shop)\//.test(path)) {
      document.querySelectorAll('[data-ktb-share]').forEach(function (el) {
        el.style.background = '#fff';
        el.style.color = '#c2410c';
        el.style.border = '1px solid #f0643c';
        el.style.boxShadow = 'none';
      });
      if (/\/hub\/shop\//.test(path)) document.body.style.paddingBottom = '72px';
    }
    bind(document);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', autoInject);
  else autoInject();
})();
