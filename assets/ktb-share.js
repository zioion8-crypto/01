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
    en: { send: 'Send to a friend', copied: 'Link copied', brand: 'Korea Travel Bible',
      short: 'Short link', shortOk: 'Copy short link', shortCancel: 'Cancel',
      shortNote: 'A short link keeps only the route data on our server for up to 180 days. No personal info, no account.',
      shortCopied: 'Short link copied · saved up to 180 days (route only, no personal info)',
      shortFallback: 'Short link unavailable — copied the full link instead' },
    ja: { send: '友だちに送る', copied: 'リンクをコピーしました', brand: 'ソウル攻略 · Korea Travel Bible',
      short: '短いリンク', shortOk: '短いリンクをコピー', shortCancel: 'キャンセル',
      shortNote: '短いリンクはルート情報のみサーバーに最大180日保存します。個人情報・アカウントはありません。',
      shortCopied: '短いリンクをコピーしました · 最大180日保存（ルート情報のみ・個人情報なし）',
      shortFallback: '短いリンクを利用できません — 通常のリンクをコピーしました' },
    tw: { send: '傳給朋友', copied: '已複製連結', brand: '首爾攻略 · Korea Travel Bible',
      short: '短連結', shortOk: '複製短連結', shortCancel: '取消',
      shortNote: '短連結只會把路線資料保存在伺服器最多180天，不含個人資訊，也免帳號。',
      shortCopied: '已複製短連結 · 最多保存180天（僅路線，無個人資訊）',
      shortFallback: '短連結暫時無法使用 — 已複製完整連結' },
    cn: { send: '发给朋友', copied: '链接已复制', brand: '首尔攻略 · Korea Travel Bible',
      short: '短链接', shortOk: '复制短链接', shortCancel: '取消',
      shortNote: '短链接只把路线信息保存在服务器最多180天，不含个人信息，也无需账号。',
      shortCopied: '已复制短链接 · 最多保存180天（仅路线，无个人信息）',
      shortFallback: '短链接暂时不可用 — 已复制完整链接' },
    es: { send: 'Enviar a un amigo', copied: 'Enlace copiado', brand: 'Korea Travel Bible',
      short: 'Enlace corto', shortOk: 'Copiar enlace corto', shortCancel: 'Cancelar',
      shortNote: 'El enlace corto guarda solo los datos de la ruta en el servidor hasta 180 días. Sin datos personales ni cuenta.',
      shortCopied: 'Enlace corto copiado · se guarda hasta 180 días (solo la ruta, sin datos personales)',
      shortFallback: 'Enlace corto no disponible: se copió el enlace completo' }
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

  function toast(msg, ms) {
    var el = document.createElement('div');
    el.textContent = msg;
    el.setAttribute('role', 'status');
    el.style.cssText = 'position:fixed;left:50%;top:10px;transform:translateX(-50%);z-index:9999;pointer-events:none;' +
      'min-height:32px;line-height:1.35;background:#2b2118;color:#fff;padding:7px 14px;border-radius:16px;font-size:13px;' +
      'max-width:calc(100vw - 24px);box-sizing:border-box;text-align:center;box-shadow:0 4px 16px rgba(0,0,0,.25)';
    document.body.appendChild(el);
    setTimeout(function () { el.remove(); }, ms || 2400);
  }

  /* ── 2027-01-02: /s/ short link (instruction 798 stage 2 follow-up) ──────
     The default share above (long link) is untouched. A short link is only
     created when the reader taps the separate "Short link" chip and confirms
     the notice sheet (no personal info, route data kept up to 180 days in KV).
     Any failure copies the long link instead and says so — never a silent
     error. Main host only; see ktb-shortlink.js. */
  var shortQ = null;
  function withShort(cb) {
    if (window.ktbShortLink) { cb(window.ktbShortLink); return; }
    if (!shortQ) {
      shortQ = [];
      var s = document.createElement('script');
      s.src = '/assets/ktb-shortlink.js?v=20270102b';
      s.async = true;
      s.onload = function () { var q = shortQ; shortQ = null; (q || []).forEach(function (f) { try { f(window.ktbShortLink || null); } catch (e) {} }); };
      s.onerror = function () { var q = shortQ; shortQ = null; (q || []).forEach(function (f) { try { f(null); } catch (e) {} }); };
      document.head.appendChild(s);
    }
    if (shortQ) shortQ.push(cb); else cb(window.ktbShortLink || null);
  }

  /* Same URL rules the Worker accepts (PATH_RE / HASH_RE in worker.js). */
  function eligibleShortUrl(rawUrl) {
    if (location.origin !== 'https://koreatravelbible.com') return false;
    try {
      var u = new URL(rawUrl, location.origin);
      if (u.protocol !== 'https:' || u.hostname !== 'koreatravelbible.com') return false;
      var p = u.pathname;
      if (/^\/(?:(?:ja|tw|es)\/)?tools\/day-route\/$/.test(p)) return /^#r=1\.[A-Za-z0-9_-]{1,1800}$/.test(u.hash);
      if (/^\/(?:(?:ja|tw|es)\/)?tools\/order-card\/$/.test(p)) return /^#card=[a-z]{1,24}$/.test(u.hash);
      if (/^\/(?:(?:ja|tw|es)\/)?tools\/subway-cost-calc\/$/.test(p)) return true;
      if (/^\/(?:(?:ja|tw|es)\/)?near\/(?:[a-z0-9-]+\/){0,3}$/.test(p)) return true;
    } catch (e) {}
    return false;
  }

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function copyRaw(text, cb) {
    function legacy() {
      try {
        var ta = document.createElement('textarea');
        ta.value = text; ta.setAttribute('readonly', '');
        ta.style.cssText = 'position:fixed;top:-1000px;left:0;opacity:0';
        document.body.appendChild(ta); ta.select();
        var ok = document.execCommand('copy'); ta.remove(); cb(!!ok);
      } catch (e) { cb(false); }
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () { cb(true); }, legacy);
    } else legacy();
  }

  function askShortNotice() {
    return new Promise(function (resolve) {
      var back = document.createElement('div');
      back.setAttribute('role', 'dialog');
      back.setAttribute('aria-modal', 'true');
      back.setAttribute('aria-labelledby', 'ktb-sl-title');
      back.setAttribute('data-ktb-short-sheet', '1');
      back.style.cssText = 'position:fixed;inset:0;z-index:10000;background:rgba(43,33,24,.45);display:flex;align-items:flex-end;justify-content:center';
      back.innerHTML = '<div style="background:#fff;border-radius:18px 18px 0 0;width:100%;max-width:420px;padding:18px 18px 22px;box-sizing:border-box;color:#2b2118;font-family:inherit;text-align:left">' +
        '<b id="ktb-sl-title" style="font-size:17px;display:block">' + esc(t.short) + '</b>' +
        '<p style="margin:8px 0 14px;font-size:14px;line-height:1.55;color:#5c4a3a">' + esc(t.shortNote) + '</p>' +
        '<div style="display:flex;gap:8px">' +
        '<button type="button" data-ktb-sl-cancel style="flex:0 0 auto;min-height:44px;padding:0 16px;border:1px solid #d9c8b8;border-radius:999px;background:#fff;color:#5c4a3a;font-weight:700;font-size:14px;cursor:pointer">' + esc(t.shortCancel) + '</button>' +
        '<button type="button" data-ktb-sl-ok style="flex:1;min-height:44px;padding:0 16px;border:0;border-radius:999px;background:#f0643c;color:#fff;font-weight:700;font-size:15px;cursor:pointer">' + esc(t.shortOk) + '</button>' +
        '</div></div>';
      function close(v) {
        document.removeEventListener('keydown', onKey);
        if (back.parentNode) back.parentNode.removeChild(back);
        resolve(v);
      }
      function onKey(e) { if (e.key === 'Escape') close(false); }
      back.addEventListener('click', function (e) { if (e.target === back) close(false); });
      back.querySelector('[data-ktb-sl-cancel]').addEventListener('click', function () { close(false); });
      back.querySelector('[data-ktb-sl-ok]').addEventListener('click', function () { close(true); });
      document.addEventListener('keydown', onKey);
      document.body.appendChild(back);
      try { back.querySelector('[data-ktb-sl-ok]').focus(); } catch (e) {}
    });
  }

  function shareShort(opts, btn, confirmed) {
    opts = opts || {};
    var placement = opts.placement || 'page';
    var longUrl = withUtm(opts.url || location.href, opts.medium, opts.campaign);
    var base = { placement: placement, area: opts.area || '', lang: lang, page_path: path };
    if (opts.content) base.content = opts.content;
    if (opts.tool) base.tool = opts.tool;
    function fallback() {
      copyRaw(longUrl, function (ok) {
        if (!ok) { try { prompt(t.short, longUrl); } catch (e) {} }
        toast(t.shortFallback, 3600);
        track('share_complete', Object.assign({}, base, { method: 'shortlink_fallback' }));
      });
    }
    function go() {
      track('share_click', Object.assign({}, base, { method: 'shortlink' }));
      if (btn) { btn.disabled = true; btn.setAttribute('aria-busy', 'true'); }
      withShort(function (SL) {
        var payload = SL ? SL.payloadFromUrl(longUrl, lang) : null;
        if (!payload) {
          if (btn) { btn.disabled = false; btn.removeAttribute('aria-busy'); }
          fallback();
          return;
        }
        SL.create(payload).then(function (res) {
          if (btn) { btn.disabled = false; btn.removeAttribute('aria-busy'); }
          copyRaw(res.shortUrl, function (ok) {
            if (!ok) { try { prompt(t.short, res.shortUrl); } catch (e) {} }
            toast(t.shortCopied, 4200);
            track('share_complete', Object.assign({}, base, { method: 'shortlink' }));
          });
        }, function () {
          if (btn) { btn.disabled = false; btn.removeAttribute('aria-busy'); }
          fallback();
        });
      });
    }
    if (confirmed) { go(); return; }
    askShortNotice().then(function (yes) { if (yes) go(); });
  }

  function makeShortButton(optsFn, placement) {
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'ktb-short-btn';
    b.textContent = t.short;
    b.setAttribute('data-ktb-short', placement || '');
    b.setAttribute('title', t.shortNote);
    b.setAttribute('aria-label', t.short + ' — ' + t.shortNote);
    if (placement === 'near') {
      b.style.cssText = 'display:inline-flex;align-items:center;gap:4px;padding:0 12px;' +
        'border:1px dashed #f0643c;border-radius:999px;background:#fff7f2;color:#c2410c;font-weight:700;font-size:12.5px;cursor:pointer;height:32px;min-height:32px;white-space:nowrap';
    } else {
      b.style.cssText = 'display:inline-flex;align-items:center;gap:6px;margin:6px 8px 6px 0;padding:10px 14px;' +
        'border:1px dashed #f0643c;border-radius:999px;background:#fff7f2;color:#c2410c;font-weight:700;font-size:13px;cursor:pointer;min-height:38px;white-space:nowrap';
    }
    b.addEventListener('click', function (e) {
      e.preventDefault();
      shareShort(optsFn(), b);
    });
    withShort(function () {}); /* warm the helper as soon as the chip exists */
    return b;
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

  function optsOf(el) {
    return {
      placement: el.getAttribute('data-placement') || 'page',
      area: el.getAttribute('data-area') || '',
      url: el.getAttribute('data-share-url') || undefined,
      title: el.getAttribute('data-share-title') || undefined,
      text: el.getAttribute('data-share-text') || undefined,
      medium: el.getAttribute('data-medium') || undefined,
      campaign: el.getAttribute('data-campaign') || undefined
    };
  }

  function bind(root) {
    (root || document).querySelectorAll('[data-ktb-share]').forEach(function (el) {
      if (el.__ktbShareBound) return;
      el.__ktbShareBound = 1;
      el.addEventListener('click', function () {
        share(optsOf(el));
      });
      /* 2027-01-02: an eligible button gets the separate short-link chip.
         It never runs by itself — only a tap on the chip calls /s/api/create. */
      if (!el.__ktbShortPaired) {
        var o = optsOf(el);
        if (eligibleShortUrl(withUtm(o.url || location.href, o.medium, o.campaign))) {
          el.parentNode.insertBefore(makeShortButton(function () { return optsOf(el); }, o.placement), el.nextSibling);
          el.__ktbShortPaired = 1;
        }
      }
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
        var nearArea = seg[seg.length - 1] || '';
        var btn = makeButton('near', nearArea);
        h.parentNode.insertBefore(btn, h.nextSibling);
        /* 2027-01-02: the short-link chip shares the same row as the compact
           share button, so the hero keeps its exact height (800 P1). */
        if (eligibleShortUrl(location.href)) {
          var srow = document.createElement('div');
          srow.style.cssText = 'display:flex;justify-content:flex-end;align-items:center;gap:6px;margin:6px 0;flex-wrap:wrap';
          btn.parentNode.insertBefore(srow, btn);
          btn.style.margin = '0';
          var nearSb = makeShortButton(function () { return { placement: 'near', area: nearArea }; }, 'near');
          srow.appendChild(nearSb);
          srow.appendChild(btn);
          btn.__ktbShortPaired = 1;
        }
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
        var orderOpts = function () {
          var active = document.querySelector('.ds-sit[aria-selected="true"]');
          var card = active ? (active.getAttribute('data-tab') || '') : '';
          return { placement: 'order_card', area: card, url: location.origin + path + (card ? '#card=' + card : ''), medium: 'order_card', campaign: 'order_card_share' };
        };
        ob.addEventListener('click', function () { share(orderOpts()); }, true);
        /* Own click handler only: without this bind() would add a second,
           generic share(location.href) call that drops #card (and double-counts). */
        ob.__ktbShareBound = 1;
        var anchor = document.getElementById('btnCopy');
        if (anchor && anchor.parentNode) anchor.parentNode.appendChild(ob); else document.body.appendChild(ob);
        if (eligibleShortUrl(location.origin + path + '#card=x')) {
          var osb = makeShortButton(function () { return orderOpts(); }, 'order_card');
          osb.style.margin = '0'; /* sits as a 5th chip in the .cardbtns row */
          ob.parentNode.insertBefore(osb, ob.nextSibling);
          ob.__ktbShortPaired = 1;
        }
      }
    }
    /* C2: subway calc share (inputs encoded in query). */
    if (/\/tools\/subway-cost-calc\//.test(path) && !document.querySelector('[data-placement="calc"]')) {
      var cb = makeButton('calc', '');
      var calcOpts = function () {
        var d = (document.getElementById('daysV') || {}).textContent || '';
        var r = (document.getElementById('ridesV') || {}).textContent || '';
        return { placement: 'calc', url: location.origin + path + '?days=' + encodeURIComponent(d) + '&rides=' + encodeURIComponent(r), medium: 'calc', campaign: 'calc_share' };
      };
      cb.addEventListener('click', function () { share(calcOpts()); }, true);
      cb.__ktbShareBound = 1; /* own handler only — see order_card note */
      var verdict = document.getElementById('verdict');
      if (verdict && verdict.parentNode) verdict.parentNode.insertBefore(cb, verdict.nextSibling); else document.body.appendChild(cb);
      if (eligibleShortUrl(location.origin + path)) {
        var csb = makeShortButton(function () { return calcOpts(); }, 'calc');
        cb.parentNode.insertBefore(csb, cb.nextSibling);
        cb.__ktbShortPaired = 1;
      }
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
