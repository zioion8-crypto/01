/* KTB design system · the live half (2026-12-15, stage 1).
   Loaded by /hub/nearby/ and by the /near/ pages on the four script-enabled
   hosts. Every page it touches is complete without it: the photo, the badge,
   the hours line, the price, the tags, the map link and the words all ship as
   HTML. What this adds, and nothing else:

     1. the heart — ktbhub.favs.v1, the same key the home, /hub/nearby/ and the
        saved chip read, so a place saved here is saved everywhere;
     2. the live open state — one badge per card and the hero's "N open now",
        computed on the phone from the operator hours the page carries in
        data-rules (the same rules hub/data/home-open.json is built from), in
        Seoul time. Nothing is fetched and nothing leaves the phone;
     3. the 혼밥 OK switch — hides the cards where one person cannot order.

   No request, no cookie, no third-party script. */
(function () {
  'use strict';
  if (window.__ktbDS) return;
  window.__ktbDS = true;

  var FAV = 'ktbhub.favs.v1';
  var SOLO = 'ktb.ds.solo';
  var body = document.body;

  function lang() {
    var l = (document.documentElement.lang || 'en').toLowerCase();
    if (l.indexOf('zh-hant') === 0 || l === 'tw' || l === 'zh-tw') return 'tw';
    if (l.indexOf('zh') === 0 || l === 'cn' || l === 'zh-hans') return 'cn';
    if (l === 'ja' || l === 'es' || l === 'en') return l;
    return 'en';
  }
  var LG = lang();

  var T = {
    en: { open: '● Open now', opens: 'Opens {t}', closed: 'Closed now', unk: 'Check hours',
          notice: '\u26d4 Closed \u00b7 notice', closedH: '{h} \u2014 closed today by the operator\u2019s notice',
          soloTag: 'Solo OK', saved: 'Saved', save: 'Save', openN: '{n} open right now',
          feedAll: 'All {n} places', feedSolo: 'Solo OK · {n} places', feedOpen: 'Open now · {n}' },
    ja: { open: '● 営業中', opens: '{t} 開店', closed: '営業時間外', unk: '営業時間を確認',
          notice: '\u26d4 \u4f11\u307f\u30fb\u544a\u77e5', closedH: '{h} \u2014 \u672c\u65e5\u306f\u904b\u55b6\u8005\u306e\u544a\u77e5\u3067\u4f11\u307f',
          soloTag: 'お一人様OK', saved: '保存済み', save: '保存', openN: '今 {n} か所が営業中',
          feedAll: '全 {n} か所', feedSolo: 'お一人様OK · {n} か所', feedOpen: '営業中 · {n}' },
    tw: { open: '● 營業中', opens: '{t} 開門', closed: '目前休息', unk: '請確認營業時間',
          notice: '\u26d4 \u4f11\u606f\u30fb\u516c\u544a', closedH: '{h} \u2014 \u4eca\u5929\u4f9d\u71df\u904b\u8005\u516c\u544a\u4f11\u5712',
          soloTag: '一人也可', saved: '已存', save: '儲存', openN: '現在 {n} 處營業中',
          feedAll: '全部 {n} 處', feedSolo: '一人也可 · {n} 處', feedOpen: '營業中 · {n}' },
    cn: { open: '● 营业中', opens: '{t} 开门', closed: '现在休息', unk: '请确认营业时间',
          notice: '\u26d4 \u4f11\u606f\u30fb\u516c\u544a', closedH: '{h} \u2014 \u4eca\u5929\u4f9d\u8fd0\u8425\u65b9\u516c\u544a\u5173\u95ed',
          soloTag: '一人也能吃', saved: '已存', save: '保存', openN: '现在 {n} 处营业中',
          feedAll: '全部 {n} 处', feedSolo: '一人也能吃 · {n} 处', feedOpen: '营业中 · {n}' },
    es: { open: '● Abierto', opens: 'Abre {t}', closed: 'Cerrado ahora', unk: 'Mira el horario',
          notice: '\u26d4 Cerrado \u00b7 aviso', closedH: '{h} \u2014 hoy cerrado por aviso del operador',
          soloTag: 'Para uno', saved: 'Guardado', save: 'Guardar', openN: 'Ahora {n} abiertos',
          feedAll: 'Los {n} lugares', feedSolo: 'Para uno · {n} lugares', feedOpen: 'Abiertos · {n}' }
  };
  var t = T[LG] || T.en;

  function get(k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }
  function set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function favs() {
    var a = get(FAV, []);
    if (!Array.isArray(a)) a = [];
    return a.map(Number).filter(function (n) { return !isNaN(n); });
  }

  /* ---------- Seoul clock ---------- */
  function seoulNow() {
    var d = new Date();
    try {
      var p = new Intl.DateTimeFormat('en-US', {
        timeZone: 'Asia/Seoul', hour12: false, weekday: 'short',
        month: 'numeric', day: 'numeric', hour: '2-digit', minute: '2-digit',
        year: 'numeric'
      }).formatToParts(d).reduce(function (o, x) { o[x.type] = x.value; return o; }, {});
      var wd = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 }[p.weekday];
      return { year: parseInt(p.year, 10), month: parseInt(p.month, 10), day: parseInt(p.day, 10), wd: wd,
               mins: (parseInt(p.hour, 10) % 24) * 60 + parseInt(p.minute, 10) };
    } catch (e) {
      return { year: d.getFullYear(), month: d.getMonth() + 1, day: d.getDate(), wd: d.getDay(),
               mins: d.getHours() * 60 + d.getMinutes() };
    }
  }
  function nthOf(day) { return Math.ceil(day / 7); }
  /* 2026-12-15 — a dated closure notice the operator published (the card carries
     data-notice-from / data-notice-to from gen_pages.py). While today is inside it
     the card is shut, even when its weekly rule says "always open": Darangswi
     Oreum's fire-watch ban ran to 15 December and the badge still said 営業中. */
  function noticeShut(card, now) {
    var from = card.getAttribute('data-notice-from');
    if (!from) return false;
    var to = card.getAttribute('data-notice-to') || from;
    var ds = now.year + '-' + (now.month < 10 ? '0' : '') + now.month + '-' + (now.day < 10 ? '0' : '') + now.day;
    return ds >= from && ds <= to;
  }
  function hhmm(m) {
    var h = Math.floor(m / 60), mi = m % 60;
    return (h < 10 ? '0' : '') + h + ':' + (mi < 10 ? '0' : '') + mi;
  }

  /* ---------- one card's open state ---------- */
  function readRules(card) {
    if (card.__rules !== undefined) return card.__rules;
    var raw = card.getAttribute('data-rules');
    var o = null;
    if (raw) {
      try { o = JSON.parse(raw); } catch (e) { o = null; }
    }
    /* 2026-12-15 — scripts/gen_pages.py ships the rule list itself in data-rules
       ([{d,m,r},…]) while this file expected an object with a .rule member, so
       every hour-based card on the /near/ pages read "Closed now" all day and only
       the always-open ones looked right. Both shapes are accepted now. */
    if (Array.isArray(o)) o = { rule: o };
    if (!o) { card.__rules = null; return null; }
    o.always = card.getAttribute('data-always') === '1';
    o.x = (card.getAttribute('data-x') || '').split(',').filter(function (s) { return s !== ''; }).map(Number);
    var xm = card.getAttribute('data-xm');
    o.xm = null;
    if (xm) { try { o.xm = JSON.parse(xm); } catch (e) { o.xm = null; } }
    card.__rules = o;
    return o;
  }

  function stateOf(card, now) {
    var s = readRules(card);
    if (noticeShut(card, now)) return { st: 'closed', notice: true };
    if (!s) return { st: 'unk' };
    var i;
    if (s.x && s.x.length && s.x.indexOf(now.wd) > -1) return { st: 'closed' };
    /* a closure that repeats on the nth weekday of the month ("2nd and 4th
       Tuesday"): [nth list, weekday, months or null] */
    if (s.xm && s.xm.length) {
      for (i = 0; i < s.xm.length; i++) {
        var m = s.xm[i];
        if (m[1] !== now.wd) continue;
        if (m[2] && m[2].indexOf(now.month) === -1) continue;
        if (m[0].indexOf(nthOf(now.day)) > -1) return { st: 'closed' };
      }
    }
    if (s.always) return { st: 'open' };
    var isOpen = false, later = null;
    for (i = 0; i < (s.rule || []).length; i++) {
      var r = s.rule[i];
      if (r.m && r.m.indexOf(now.month) === -1) continue;
      if (r.d && r.d.indexOf(now.wd) === -1) continue;
      for (var j = 0; j < r.r.length; j++) {
        var a = r.r[j][0], b = r.r[j][1];
        if (a <= now.mins && now.mins < b) isOpen = true;
        else if (a > now.mins && (later === null || a < later)) later = a;
      }
    }
    if (isOpen) return { st: 'open' };
    if (later !== null) return { st: 'opens', at: later };
    return { st: 'closed' };
  }

  /* ---------- 1 · the heart ---------- */
  function paintFavs() {
    var f = favs(), seen = {};
    f.forEach(function (n) { seen[n] = 1; });
    Array.prototype.forEach.call(document.querySelectorAll('[data-save-no]'), function (el) {
      var on = !!seen[Number(el.getAttribute('data-save-no'))];
      el.setAttribute('aria-pressed', on ? 'true' : 'false');
      var lbl = el.getAttribute('data-label');
      if (lbl) el.setAttribute('aria-label', (on ? t.saved : t.save) + ': ' + lbl);
    });
    Array.prototype.forEach.call(document.querySelectorAll('[data-ds-savedn]'), function (el) {
      el.textContent = String(f.length);
    });
  }

  function toggleFav(no) {
    var f = favs(), i = f.indexOf(no);
    if (i > -1) f.splice(i, 1); else f.push(no);
    set(FAV, f);
    paintFavs();
    try { window.dispatchEvent(new Event('ktb:favs')); } catch (e) {}
  }

  /* ---------- 2 · the open state ---------- */
  function cards() {
    return Array.prototype.slice.call(document.querySelectorAll('.ds-card[data-no]'));
  }

  function paintOpen() {
    var now = seoulNow(), open = 0, total = 0;
    cards().forEach(function (c) {
      var st = stateOf(c, now);
      total++;
      var badge = c.querySelector('.ds-st');
      var hrs = c.getAttribute('data-hours') || '';
      c.setAttribute('data-open', st.st === 'open' ? '1' : '0');
      if (st.st === 'open') open++;
      if (!badge) return;
      badge.classList.remove('ds-st--opens', 'ds-st--closed', 'ds-st--unknown');
      if (st.st === 'open') { badge.textContent = t.open; }
      else if (st.st === 'opens') { badge.textContent = t.opens.replace('{t}', hhmm(st.at)); badge.classList.add('ds-st--opens'); }
      else if (st.st === 'closed') {
        /* 2026-12-15 — a dated closure notice is not "closed now": the card's hours
           line may say "24 hours". The badge names the notice and the hours line
           says it is today's exception, so the two no longer contradict. */
        badge.textContent = st.notice ? t.notice : (hrs ? t.closed : t.unk);
        badge.classList.add('ds-st--closed');
      }
      else { badge.textContent = t.unk; badge.classList.add('ds-st--unknown'); }
      if (st.notice && hrs) {
        var hEl = c.querySelector('.ds-card-hours');
        if (hEl && !hEl.getAttribute('data-notice-set')) {
          hEl.setAttribute('data-notice-set', '1');
          hEl.textContent = t.closedH.replace('{h}', hEl.textContent);
        }
      }
    });
    Array.prototype.forEach.call(document.querySelectorAll('[data-ds-open-n]'), function (el) {
      el.textContent = String(open);
    });
    Array.prototype.forEach.call(document.querySelectorAll('[data-ds-openwrap], [data-ds-openstat]'), function (el) {
      el.hidden = false;
    });
    Array.prototype.forEach.call(document.querySelectorAll('[data-ds-openline]'), function (el) {
      el.textContent = t.openN.replace('{n}', String(open));
    });
    /* open places first: the head promises "open now", so the first card a thumb
       lands on is one that is open. The editorial order holds inside each group. */
    var grid = document.querySelector('[data-ds-grid]');
    if (grid && !grid.__sorted && total > 1) {
      grid.__sorted = true;
      cards().sort(function (a, b) {
        return (b.getAttribute('data-open') === '1' ? 1 : 0) - (a.getAttribute('data-open') === '1' ? 1 : 0);
      }).forEach(function (c) { grid.appendChild(c); });
    }
    paintFeedCount();
  }

  /* ---------- 3 · the 혼밥 OK switch ---------- */
  var soloOn = get(SOLO, false) === true;

  function paintSolo() {
    var sw = document.querySelector('[data-ds-solo]');
    if (sw) sw.setAttribute('aria-checked', soloOn ? 'true' : 'false');
    cards().forEach(function (c) {
      c.hidden = soloOn && c.getAttribute('data-solo') !== '1';
    });
    paintFeedCount();
  }

  function paintFeedCount() {
    var shown = cards().filter(function (c) { return !c.hidden; }).length;
    Array.prototype.forEach.call(document.querySelectorAll('[data-ds-feedn]'), function (el) {
      el.textContent = String(shown);
    });
    Array.prototype.forEach.call(document.querySelectorAll('[data-ds-feedempty]'), function (el) {
      el.hidden = shown !== 0;
    });
  }

  /* ---------- wiring ---------- */
  function wire() {
    document.addEventListener('click', function (e) {
      var h = e.target.closest && e.target.closest('[data-save-no]');
      if (!h) return;
      /* a heart that is also a link only saves here; the place itself is one tap
         away in the list, and the card keeps its own tap target */
      e.preventDefault();
      e.stopPropagation();
      toggleFav(Number(h.getAttribute('data-save-no')));
    }, true);

    var sw = document.querySelector('[data-ds-solo]');
    if (sw) {
      sw.addEventListener('click', function () {
        soloOn = !soloOn;
        set(SOLO, soloOn);
        paintSolo();
      });
    }
    window.addEventListener('storage', function (e) { if (e.key === FAV) paintFavs(); });
  }

  function boot() {
    wire();
    paintFavs();
    paintOpen();
    paintSolo();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
