/* Korea Travel Bible Hub — shared engine: language, paid/free module, storage, distance.
   No external requests of its own and no storage beyond this browser; the
   site-wide Google Analytics 4 tag in <head> counts visits in aggregate. */
(function () {
  'use strict';

  var I18N = window.KTB_I18N || { en: {} };
  var KEY_LANG = 'ktbhub.lang.v1';

  /* dormant — 전면 무료, 미사용 (mode:'off', 2026-12-14 전면 무료 전환). 아래 가격·링크는 롤백용으로만 남긴다.
     The three confirmed Creem products; each dynamic paid module stays after the free tool content. */
  /* Time passes (2026-12-12): 24h $2.99 · 72h $4.99 · 7d $6.99 · lifetime $19.99,
     tax included, no discount code; each opens all 109 places. */
  var PRODUCTS = {
    starter: { price: '$2.99', url: '/#ktb-pass' },
    map: { price: '$4.99', was: '$4.99', url: '/#ktb-pass' },
    /* 2026-12-12 — the 7-day pass opens all three locks
       (nearby 109 · speak 39 · around the 72-hour route), so every locked card on
       every screen shows it, marked. */
    kit: { price: '$6.99', was: '$6.99', rec: true, url: '/#ktb-pass' },
  };

  var FREE = {
    nearby: { url: 'https://koreatravelbible.com/free/' },
    around: { url: 'https://koreatravelbible.com/tools/subway-cost-calc/' },
    speak: { url: 'https://koreatravelbible.com/tools/order-card/' }
  };

  var HUB = window.HUB = {
    _lang: 'en',

    /* ---------- language ---------- */
    lang: function () { return this._lang; },

    t: function (key, vars) {
      var tab = I18N[this._lang] || I18N.en || {};
      var s = tab[key];
      if (s == null) s = (I18N.en || {})[key];
      if (s == null) s = '';
      if (vars) {
        Object.keys(vars).forEach(function (k) {
          s = s.split('{' + k + '}').join(String(vars[k]));
        });
      }
      return s;
    },

    setLang: function (l) {
      /* Every screen has Spanish strings of its own since 2026-12-15 (es: in
         lang.js), so es now renders like the other four; the guard stays for a
         language that has no table yet. */
      if (!I18N[l] && l !== 'es') l = 'en';
      this._lang = l;
      this.set(KEY_LANG, l);
      /* 2026-12-15 — the tools and the hub screens learn the choice the other way
         round too: a reader who switches language here and then opens a tool keeps
         it. The tools' key is a plain string, and their Traditional code is 'tw'. */
      try { localStorage.setItem('ktb.lang', l === 'zh' ? 'tw' : l); } catch (e) {}
      this.applyLang();
      if (typeof this.onLangChange === 'function') this.onLangChange();
    },

    applyLang: function () {
      var l = this._lang;
      var self = this;
      document.documentElement.lang = (l === 'zh' ? 'zh-Hant' : (l === 'cn' ? 'zh-Hans'
        : (l === 'ja' ? 'ja' : (l === 'es' ? 'es' : 'en'))));

      var nodes = document.querySelectorAll('[data-i18n]');
      for (var i = 0; i < nodes.length; i++) {
        var el = nodes[i];
        var v = self.t(el.getAttribute('data-i18n'));
        if (!v) continue;
        if (el.tagName === 'OPTION') el.textContent = v.replace(/<[^>]+>/g, '');
        else el.innerHTML = v;
      }
      var ph = document.querySelectorAll('[data-i18n-ph]');
      for (var j = 0; j < ph.length; j++) {
        ph[j].setAttribute('placeholder', self.t(ph[j].getAttribute('data-i18n-ph')));
      }
      var ar = document.querySelectorAll('[data-i18n-aria]');
      for (var k = 0; k < ar.length; k++) {
        ar[k].setAttribute('aria-label', self.t(ar[k].getAttribute('data-i18n-aria')));
      }
      var al = document.querySelectorAll('[data-i18n-alt]');
      for (var ai = 0; ai < al.length; ai++) {
        al[ai].setAttribute('alt', self.t(al[ai].getAttribute('data-i18n-alt')));
      }

      var lo = document.querySelectorAll('[data-lang-only]');
      for (var q = 0; q < lo.length; q++) {
        lo[q].hidden = lo[q].getAttribute('data-lang-only').split(/\s+/).indexOf(l) === -1;
      }

      /* 2026-11-29 — KKday links and QR codes on the hub follow the chosen language:
         /en/, /ja/, /zh-tw/, /zh-cn/. The Simplified Chinese eSIM is product 116704;
         the others share 931247. No other component of the page is touched. */
      var KK_LOC = { en: 'en', ja: 'ja', zh: 'zh-tw', cn: 'zh-cn' };
      var KK_ID = {
        arex: '2878',
        esim: { en: '931247', ja: '931247', zh: '931247', cn: '116704' },
        tower: '2768-n-seoul-tower-observatory-ticket-south-korea'
      };
      var KK_IMG = { arex: 'arex', esim: 'esim', tower: 'n-seoul-tower' };
      var kkLoc = KK_LOC[l] || 'en';
      function kkUrl(prod) {
        var id = KK_ID[prod];
        if (id && typeof id === 'object') id = id[l] || id.en;
        return id ? 'https://www.kkday.com/' + kkLoc + '/product/' + id + '?cid=28329' : null;
      }
      var kkA = document.querySelectorAll('a[data-kkday]');
      for (var ka = 0; ka < kkA.length; ka++) {
        var kkU = kkUrl(kkA[ka].getAttribute('data-kkday'));
        if (kkU) kkA[ka].setAttribute('href', kkU);
      }
      var kkQ = document.querySelectorAll('a[data-kkday-qr]');
      for (var kq = 0; kq < kkQ.length; kq++) {
        var kkProd = kkQ[kq].getAttribute('data-kkday-qr');
        var kkQU = kkUrl(kkProd);
        if (!kkQU) continue;
        kkQ[kq].setAttribute('href', kkQU);
        var kkImg = kkQ[kq].querySelector('img');
        if (kkImg && KK_IMG[kkProd]) {
          kkImg.setAttribute('src', 'assets/affiliate-qr/' + (
            l === 'cn' ? '2026-11-29_affiliateQR_kkday-' + KK_IMG[kkProd] + '-cn.png' :
            l === 'ja' ? '2026-11-28_affiliateQR_kkday-' + KK_IMG[kkProd] + '-ja.png' :
            l === 'zh' ? '2026-11-26_affiliateQR_kkday-' + KK_IMG[kkProd] + '.png' :
                         '2026-11-29_affiliateQR_kkday-' + KK_IMG[kkProd] + '-en.png'));
        }
      }

      var tk = document.documentElement.getAttribute('data-title-key');
      if (tk) document.title = self.t(tk);

      var lb = document.querySelectorAll('[data-langbar] button');
      for (var b = 0; b < lb.length; b++) {
        lb[b].setAttribute('aria-pressed', lb[b].getAttribute('data-lang') === l ? 'true' : 'false');
      }
      var lbl = document.querySelectorAll('[data-langbar]');
      for (var c = 0; c < lbl.length; c++) lbl[c].setAttribute('aria-label', self.t('c.langLabel'));

      this.linkLang();
    },

    /* ---------- language inheritance ----------
       2026-11-30 — a tool opened from /ja/ must open in Japanese, not in whatever
       language this browser picked on another screen.
       2026-12-15 (P0-1) — the language rides on the anchor, not in the address.
       robots.txt disallows /*?lang=, so every link this screen wrote with ?lang= was
       a link to a URL the site itself asked crawlers not to fetch. The clean address
       is written instead, with data-lang="ja" as the label; assets/ktb-lang-link.js
       (and the tab bar) stores that label when the link is tapped, and the tool reads
       it between ?lang= and navigator.language. */
    linkLang: function () {
      var l = this._lang;
      var code = l === 'zh' ? 'tw' : l;
      var links = document.querySelectorAll('a[href]');
      for (var i = 0; i < links.length; i++) {
        var a = links[i];
        var href = a.getAttribute('href');
        if (!href || href.charAt(0) === '#') continue;
        /* a language-bar link already names its language in the path
           (/hub/nearby/cn/), so ?lang= would only make a second URL */
        if (a.getAttribute('data-nolang') !== null) continue;
        if (a.closest && a.closest('[data-langbar]')) continue;
        var u;
        try { u = new URL(href, location.href); } catch (e) { continue; }
        if (u.origin !== location.origin) continue;
        if (!/^\/(hub|tools|cheat-sheet|free)\//.test(u.pathname)) continue;
        if (u.pathname === '/hub/') continue;
        /* 2026-12-15 (P2-7): the map and the booking hub have one address per
           language and only redirect ?lang= there, so a link to them is written as
           that address directly. */
        if (/^\/hub\/(nearby|booking)\/(ja|tw|es|cn)\/$/.test(u.pathname)) {
          u.searchParams.delete('lang');
          a.setAttribute('href', u.pathname + u.search + u.hash);
          continue;
        }
        if (u.pathname === '/hub/nearby/' || u.pathname === '/hub/booking/') {
          u.searchParams.delete('lang');
          a.setAttribute('href', u.pathname + (code === 'en' ? '' : code + '/') + u.search + u.hash);
          continue;
        }
        u.searchParams.delete('lang');
        a.setAttribute('href', u.pathname + u.search + u.hash);
        a.setAttribute('data-lang', code);
      }
    },

    langBar: function () {
      var bars = document.querySelectorAll('[data-langbar]');
      for (var i = 0; i < bars.length; i++) {
        /* A screen that is one language only (the site root since 2026-11-30) gets
           links to the language editions instead of in-place buttons; the others
           keep the four buttons and the Spanish link. */
        if (bars[i].getAttribute('data-langbar-mode') === 'links') {
          var cur = this._lang;
          var eds = [
            ['en', '/', 'EN'],
            ['ja', '/ja/', '日本語'],
            ['zh-Hant', '/tw/', '繁體'],
            ['zh-Hans', '/cn/', '简体'],
            ['es', '/es/', 'Español']
          ];
          var html = '';
          for (var e = 0; e < eds.length; e++) {
            html += '<a href="' + eds[e][1] + '" hreflang="' + eds[e][0] + '" lang="' + eds[e][0] + '"' +
              (cur === 'en' && eds[e][0] === 'en' ? ' aria-current="page"' : '') + '>' + eds[e][2] + '</a>';
          }
          bars[i].innerHTML = html;
          continue;
        }
        /* A screen that has its own address per language (/hub/nearby/) links to
           the sibling paths instead of switching in place, so each language has
           one indexable URL with its own canonical. */
        if (bars[i].getAttribute('data-langbar-mode') === 'paths') {
          var cur2 = this._lang;
          var base = bars[i].getAttribute('data-path-base') || '/hub/nearby/';
          var edsP = [
            ['en', base, 'EN', 'en'],
            ['ja', base + 'ja/', '日本語', 'ja'],
            ['zh', base + 'tw/', '繁體', 'zh-Hant'],
            ['cn', base + 'cn/', '简体', 'zh-Hans'],
            ['es', base + 'es/', 'Español', 'es']
          ];
          var htmlP = '';
          for (var ep = 0; ep < edsP.length; ep++) {
            htmlP += '<a href="' + edsP[ep][1] + '" hreflang="' + edsP[ep][3] + '" lang="' + edsP[ep][3] + '"' +
              (cur2 === edsP[ep][0] ? ' aria-current="page"' : '') + ' data-nolang data-lang="' + (edsP[ep][0] === 'zh' ? 'tw' : edsP[ep][0]) + '">' + edsP[ep][2] + '</a>'; /* 776 P2-3: clicking EN overwrites stored language, ending the switch loop */
          }
          bars[i].innerHTML = htmlP;
          continue;
        }
        /* All five switch this screen in place. Español used to be a link to the
           /es/ edition, which left a Spanish reader on /hub/nearby/ with no way to
           pick Spanish there (the picks are already Spanish), so it is a button now
           and shows as the current language like the others. */
        bars[i].innerHTML =
          '<button type="button" data-lang="en">EN</button>' +
          '<button type="button" data-lang="ja" lang="ja">日本語</button>' +
          '<button type="button" data-lang="zh" lang="zh-Hant">繁體</button>' +
          '<button type="button" data-lang="cn" lang="zh-Hans">简体</button>' +
          '<button type="button" data-lang="es" lang="es">Español</button>';
        bars[i].addEventListener('click', function (e) {
          var b = e.target.closest('button[data-lang]');
          if (!b) return;
          HUB.setLang(b.getAttribute('data-lang'));
        });
      }
    },

    /* ---------- free module (2026-12-14 P1 #111224) ----------
       This block used to sell the passes beside the free sample. Every place, line
       and tool is free now, so it says what is open and links to it — no price, no
       checkout, no Creem card. The dormant PRODUCTS table below is kept only so a
       rollback is a copy-paste, and nothing renders it. */
    money: function (host, kind, order) {
      if (!host) return;
      var self = this;
      var f = FREE[kind] || {};

      /* 2026-12-12 — the free-tool button is the one link a reader presses to leave
         this screen, and it is absolute, so linkLang() never reached it: from
         /hub/around/?lang=ja the calculator opened in English.
         2026-12-15 (P0-1): it is now a clean address with data-lang, like every other
         tool link — /free/ was outside linkLang's regex, which is why it carried
         ?lang= by hand. */
      var freeUrl = f.url || '';

      var html = '<div class="money is-free">' +
        '<p class="diff"><span aria-hidden="true">✅</span> ' + self.t('m.diff.' + kind) + '</p>' +
        '<div class="free">' +
        '<p class="lb">' + self.t('c.freeLb') + '</p>' +
        '<h3>' + self.t('free.' + kind + '.name') + '</h3>' +
        '<p>' + self.t('free.' + kind + '.sub') + '</p>' +
        '<a class="big" data-lang="' + (self._lang === 'zh' ? 'tw' : self._lang) + '" href="' + freeUrl + '">' + self.t('free.' + kind + '.btn') +
        '<span>' + self.t('c.freeBtnNote') + '</span></a>' +
        '</div></div>';
      host.innerHTML = html;
      self.linkLang();
    },

    /* ---------- locked preview (2026-12-05) ----------
       The free side of every tool is a taste: one place per area on /hub/nearby/,
       six lines on /hub/speak/, two trains and the A→B tool on /hub/around/. The
       rest of each screen is rendered as a 🔒 card that opens this panel instead of
       the place or the line. One renderer keeps the three screens, the five
       languages and the Creem prices in one place; the 09:05 price restore only
       has to touch PRODUCTS. */
    unlock: function (kind, o) {
      o = o || {};
      var self = this;
      var sets = {
        /* 2026-12-12 — a reader who only wanted the 109 pins can now take the kit
           from this panel too: it is the one purchase that opens all three locks. */
        nearby: o.city === 'Seoul' ? ['starter', 'map', 'kit'] : ['map', 'kit'],
        speak: ['kit'],
        around: ['map', 'kit']
      };
      /* the recommended product leads the panel, whatever order the set lists it in */
      var keys = (sets[kind] || ['map']).slice().sort(function (a, b) {
        return ((PRODUCTS[b] || {}).rec ? 1 : 0) - ((PRODUCTS[a] || {}).rec ? 1 : 0);
      });
      var titleKey = kind === 'speak' ? 'lk.speakTitle' : (kind === 'around' ? 'lk.aroundTitle' : 'lk.nearbyTitle');
      var bodyKey = kind === 'speak' ? 'lk.speakBody' : (kind === 'around' ? 'lk.aroundBody' : 'lk.nearbyBody');
      var vars = {
        n: o.n || 0, a: self.esc(o.area || ''), f: o.free || '', t: o.total || '', d: o.d || ''
      };

      var html = '<div class="lk" role="region" aria-label="' + self.esc(self.t('lk.k')) + '">' +
        '<p class="lk-k"><span aria-hidden="true">🔒</span> ' + self.t('lk.k') + '</p>' +
        '<h4 class="lk-h">' + self.t(titleKey, vars) + '</h4>' +
        '<p class="lk-b">' + self.t(bodyKey, vars) + '</p>' +
        '<div class="lk-cards">';
      keys.forEach(function (key) {
        var p = PRODUCTS[key];
        if (!p) return;
        html += '<a class="lk-card' + (p.rec ? ' rec' : '') + '" href="' + p.url + '" target="_blank" rel="noopener sponsored">' +
          (p.rec ? '<span class="lk-rec">★ ' + self.t('c.rec') + '</span>' : '') +
          '<span class="lk-nm">' + self.t('p.' + key + '.name') + '</span>' +
          '<span class="lk-pr">' + (p.was ? '<s>' + p.was + '</s> ' : '') + p.price + '</span>' +
          '<span class="lk-go">' + self.t('c.buy') + '</span></a>';
      });
      html += '</div><p class="lk-f">' + self.t('lk.note') + ' ' + self.t('c.noRefund') + '</p></div>';
      return html;
    },

    /* One GA4 event per unlock panel opening: which tool, which area, which side
       of the lock the visitor pressed. Silent when the tag is blocked. */
    track: function (name, params) {
      try {
        /* a QA load (?qa=1) or a page that opted out must not reach GA4 */
        if (window.__KTB_NOGA) return;
        if (/(?:^|[?&])qa=1(?:&|$)/.test(location.search)) return;
        if (typeof window.gtag === 'function') window.gtag('event', name, params || {});
      } catch (e) {}
    },

    /* The paid cards appear once the free results have been read or the page has been used. */
    gate: function (host, sentinel, extraUnlock) {
      if (!host || host.__gated) return;
      host.__gated = true;
      function unlock() {
        if (host.__unlocked) return;
        host.__unlocked = true;
        var paid = host.querySelector('.paid');
        if (paid) paid.classList.add('on');
      }
      (extraUnlock || []).forEach(function (el) {
        if (!el) return;
        ['click', 'input', 'change', 'keydown'].forEach(function (t) {
          el.addEventListener(t, unlock, { passive: true });
        });
      });
      if ('IntersectionObserver' in window && sentinel) {
        new IntersectionObserver(function (es) {
          es.forEach(function (e) { if (e.isIntersecting) unlock(); });
        }, { rootMargin: '0px 0px -10% 0px' }).observe(sentinel);
      } else {
        unlock();
      }
      window.addEventListener('scroll', function () {
        if (window.innerHeight + window.scrollY > document.body.scrollHeight - 240) unlock();
      }, { passive: true });
    },

    /* ---------- location-safety note (one wording for / and /hub/nearby/) ---------- */
    safety: function (host) {
      if (!host || host.__done) return;
      host.__done = true;
      host.innerHTML =
        '<div class="safe" role="note">' +
        '<p class="sh"><span class="ic" aria-hidden="true">🔒</span>' +
        '<span data-i18n="safe.t">No location sharing needed</span></p>' +
        '<p class="sb" data-i18n="safe.b">Pick your neighbourhood or station and the list opens at once.</p>' +
        '</div>';
    },

    /* ---------- storage: favourites + filters only ---------- */
    get: function (k, d) {
      try {
        var v = localStorage.getItem(k);
        if (v === null) return d;
        try { return JSON.parse(v); } catch (e) { return v; }
      } catch (e) { return d; }
    },
    set: function (k, v) {
      try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {}
    },
    del: function (k) {
      try { localStorage.removeItem(k); } catch (e) {}
    },

    /* ---------- distance ---------- */
    km: function (aLat, aLng, bLat, bLng) {
      var R = 6371000, rad = Math.PI / 180;
      var dLat = (bLat - aLat) * rad, dLng = (bLng - aLng) * rad;
      var s = Math.sin(dLat / 2), t = Math.sin(dLng / 2);
      var h = s * s + Math.cos(aLat * rad) * Math.cos(bLat * rad) * t * t;
      return 2 * R * Math.asin(Math.min(1, Math.sqrt(h)));
    },
    dist: function (m) {
      if (m < 1000) return '~' + (Math.round(m / 10) * 10) + ' m';
      return '~' + (Math.round(m / 100) / 10).toFixed(1) + ' km';
    },

    qs: function (s, r) { return (r || document).querySelector(s); },
    qsa: function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); },

    esc: function (s) {
      return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
        return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c];
      });
    }
  };

  /* ---------- boot ---------- */
  /* ?lang= accepts BCP 47 with a dash or an underscore (zh_cn, zh_tw come from older links,
   the cheat sheet and the Blogger hub), plus the plain codes. */
  var qp = (new URLSearchParams(location.search).get('lang') || '').toLowerCase().replace(/_/g, '-');
  if (qp === 'zh-hans' || qp === 'zh-cn' || qp === 'zh-sg' || qp === 'cn') qp = 'cn';
  if (qp === 'zh-hant' || qp === 'zh-tw' || qp === 'zh-hk' || qp === 'tw' || qp === 'zh') qp = 'zh';

  /* Since 2026-11-30 the site root is the English hub and no longer switches
     language in place. Old inbound links (?lang=cn and friends, /hub/?lang=ja)
     are sent to the edition that now holds that language, so no arrival is lost. */
  /* A language path (/hub/nearby/cn/) is one language only: the URL says which,
     and the page around the app is prerendered in it, so the path wins over both
     ?lang= and the language this browser picked earlier. */
  var lock = document.documentElement.getAttribute('data-lang-lock');
  var fixed = document.documentElement.getAttribute('data-lang-fixed');
  if (lock && qp && qp !== 'en' && /^\/hub\/(booking|nearby)\/$/.test(location.pathname)) {
    /* 776 P2-4: ?lang=cn|ja|tw|es on the EN-locked booking hub goes to that language path */
    var qpath = qp === 'zh' ? 'tw' : qp;
    try { var kq = new URLSearchParams(location.search); kq.delete('lang'); var rq = kq.toString();
      location.replace(location.pathname + qpath + '/' + (rq ? '?' + rq : '') + location.hash); return; } catch (e) {}
  }
  if (lock) {
    var lk = lock.toLowerCase().replace(/_/g, '-');
    if (lk === 'zh-hant' || lk === 'tw' || lk === 'zh') lk = 'zh';
    if (lk === 'zh-hans' || lk === 'cn') lk = 'cn';
    if (I18N[lk] || lk === 'es') { HUB._lang = lk; }
  } else if (fixed) {
    var edition = { ja: '/ja/', zh: '/tw/', cn: '/cn/', es: '/es/' }[qp];
    if (edition) {
      /* same hop as the branch in the <head> of the root page: only 'lang' is taken
         out, so an inbound ?utm_… keeps its campaign (2026-12-16). */
      try {
        var keepQ = new URLSearchParams(location.search);
        keepQ.delete('lang');
        var restQ = keepQ.toString();
        location.replace(edition + (restQ ? '?' + restQ : '') + location.hash);
        return;
      } catch (e) {}
      location.replace(edition);
      return;
    }
    HUB._lang = fixed;
  } else if (qp) {
    /* ?lang= wins over the language this browser picked earlier (a link from /ja/
       opens in Japanese even if 繁體 was chosen on another screen). An unknown
       code falls back to English; 'es' is kept so tool links still carry Spanish
       to the pages that have it, while these screens show their English text. */
    HUB._lang = (I18N[qp] || qp === 'es') ? qp : 'en';
  } else {
    HUB._lang = HUB.get(KEY_LANG, 'en');
  }
  if (!I18N[HUB._lang] && HUB._lang !== 'es') HUB._lang = 'en';

  /* 2026-12-12 — a screen that keeps one address per language (/hub/nearby/)
     sends a non-English arrival to that address. Without this, ?lang=es (or a
     Spanish choice stored on another screen) swapped the interface strings but
     left the prerendered day-1 route in English: a Spanish reader saw “Your first
     day in Seoul” and “Hours / Price / Getting there” under a Spanish header. The
     address wins over in-place switching, so the whole page arrives in one language. */
  if (!lock) {
    var pb = document.querySelector('[data-langbar-mode="paths"]');
    var pbBase = pb && pb.getAttribute('data-path-base');
    var pbLang = HUB._lang === 'zh' ? 'tw' : HUB._lang;
    if (pbBase && pbLang !== 'en') {
      try {
        var keep = new URLSearchParams(location.search);
        keep.delete('lang');
        var rest = keep.toString();
        location.replace(pbBase + pbLang + '/' + (rest ? '?' + rest : '') + location.hash);
        return;
      } catch (e) {}
    }
  }
  HUB.langBar();
  HUB.safety(document.getElementById('locSafe'));
  HUB.applyLang();
  /* 2026-12-14: this file loads in the middle of the page, before the footer that
     sits under the app, so a language arrival painted the chrome and left the
     footer (and anything else below the script) in English. Repaint once the
     document is complete; applyLang is idempotent. */
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () { HUB.applyLang(); });
  } else {
    HUB.applyLang();
  }
})();
