/* Korea Travel Bible — short link helper (instruction 798 stage 2 follow-up, 2027-01-02).
 * The long share link stays the default everywhere. This module is only called
 * after the reader explicitly taps the "Short link" option in ktb-share.js or
 * ktb-route-share.js. It posts the share target to POST /s/api/create
 * (Worker ktb-shortlink-og, route koreatravelbible.com/s/*) and returns
 * https://koreatravelbible.com/s/{7-char id}.
 * Only the route data already in the link (path, hash, language, counts) is
 * sent — no personal info — and the Worker keeps it in KV for up to 180 days.
 * Main host only: the Worker route is koreatravelbible.com/s/* and it sends no
 * CORS headers, so cn.koreatravelbible.com cannot call it (the cn host has its
 * own Worker that answers /s/* with its 404 page). */
(function () {
  'use strict';
  if (window.ktbShortLink) return;
  var HOST = 'koreatravelbible.com';
  var TIMEOUT_MS = 8000;

  function normLang(l) {
    return (l === 'en' || l === 'ja' || l === 'tw' || l === 'cn' || l === 'es') ? l : 'en';
  }
  function mainHost() { return location.hostname === HOST; }

  /* Best-effort stop count from a #r=1. route hash (worker caps at 84). */
  function countStops(hash) {
    try {
      var m = String(hash).match(/^#r=1\.(.+)$/);
      if (!m) return 0;
      var s = m[1].replace(/-/g, '+').replace(/_/g, '/');
      while (s.length % 4) s += '=';
      var o = JSON.parse(decodeURIComponent(escape(atob(s))));
      if (!o || !Array.isArray(o.d)) return 0;
      var n = 0;
      o.d.forEach(function (day) { if (Array.isArray(day)) n += day.length; });
      return Math.min(84, n);
    } catch (e) { return 0; }
  }

  /* A share URL -> POST /s/api/create payload (see validateRecord in worker.js).
     Returns null when the URL is not one of the four types the Worker accepts
     (day-route, order-card, transit-calc, near) — the caller then keeps the
     long link. `/open-today/` is in the Worker's PATH_RE but has no matching
     OG type, so it is deliberately not offered here. */
  function payloadFromUrl(rawUrl, langHint) {
    if (!mainHost()) return null;
    var u;
    try { u = new URL(rawUrl, location.origin); } catch (e) { return null; }
    if (u.protocol !== 'https:' || u.hostname !== HOST) return null;
    var path = u.pathname, m;
    m = path.match(/^\/(?:(ja|tw|es)\/)?tools\/day-route\/$/);
    if (m) {
      var h = u.hash || '';
      if (!/^#r=1\.[A-Za-z0-9_-]{1,1800}$/.test(h)) return null;
      var p = { type: 'day-route', targetPath: path, host: 'main', hash: h, lang: m[1] || normLang(langHint) };
      var n = countStops(h);
      if (n) p.spotsCount = n;
      return p;
    }
    m = path.match(/^\/(?:(ja|tw|es)\/)?tools\/order-card\/$/);
    if (m) {
      var hc = u.hash || '';
      var mc = hc.match(/^#card=([a-z]{1,24})$/);
      if (!mc) return null;
      return { type: 'order-card', targetPath: path, host: 'main', hash: hc, cardNo: mc[1], lang: m[1] || normLang(langHint) };
    }
    m = path.match(/^\/(?:(ja|tw|es)\/)?tools\/subway-cost-calc\/$/);
    if (m) {
      var q = {}, d = u.searchParams.get('days'), r = u.searchParams.get('rides');
      if (d && /^\d{1,3}$/.test(d)) q.days = d;
      if (r && /^\d{1,3}$/.test(r)) q.rides = r;
      return { type: 'transit-calc', targetPath: path, host: 'main', hash: '', query: q, lang: m[1] || normLang(langHint) };
    }
    m = path.match(/^\/(?:(ja|tw|es)\/)?near\/((?:[a-z0-9-]+\/){0,3})$/);
    if (m) {
      var segs = (m[2] || '').split('/').filter(Boolean);
      var last = segs.length ? segs[segs.length - 1] : '';
      var area = last.replace(/-/g, ' ').replace(/(^|\s)[a-z]/g, function (c) { return c.toUpperCase(); });
      return { type: 'near', targetPath: path, host: 'main', hash: '', area: area, lang: m[1] || normLang(langHint) };
    }
    return null;
  }

  /* POST /s/api/create -> {id, shortUrl, targetUrl}. Rejects on 4xx/5xx,
     network error or timeout (caller falls back to the long link). */
  function create(payload) {
    return new Promise(function (resolve, reject) {
      var settled = false, timer = null;
      function finish(ok, v) {
        if (settled) return;
        settled = true;
        clearTimeout(timer);
        if (ok) resolve(v); else reject(v);
      }
      var ctrl = typeof AbortController === 'function' ? new AbortController() : null;
      timer = setTimeout(function () {
        if (ctrl) { try { ctrl.abort(); } catch (e) {} }
        finish(false, new Error('timeout'));
      }, TIMEOUT_MS);
      var opts = {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
        credentials: 'omit'
      };
      if (ctrl) opts.signal = ctrl.signal;
      try {
        fetch('/s/api/create', opts).then(function (res) {
          if (!res.ok) throw new Error('http_' + res.status);
          return res.json();
        }).then(function (j) {
          if (!j || typeof j.shortUrl !== 'string' ||
              !/^https:\/\/koreatravelbible\.com\/s\/[A-Za-z0-9]{7}$/.test(j.shortUrl)) {
            throw new Error('bad_response');
          }
          finish(true, j);
        }).catch(function (err) { finish(false, err); });
      } catch (e) { finish(false, e); }
    });
  }

  function copyText(text) {
    return new Promise(function (resolve) {
      function legacy() {
        try {
          var ta = document.createElement('textarea');
          ta.value = text; ta.setAttribute('readonly', '');
          ta.style.cssText = 'position:fixed;top:-1000px;left:0;opacity:0';
          document.body.appendChild(ta); ta.select();
          var ok = document.execCommand('copy'); ta.remove();
          resolve(!!ok);
        } catch (e) { resolve(false); }
      }
      try {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(function () { resolve(true); }, legacy);
          return;
        }
      } catch (e) {}
      legacy();
    });
  }

  window.ktbShortLink = {
    payloadFromUrl: payloadFromUrl,
    create: create,
    copyText: copyText,
    eligibleHost: mainHost
  };
})();
