/* Find nearby — filters, sorting and one-time location read. Coordinates never leave memory. */
(function () {
  'use strict';
  var H = window.HUB, $ = H.qs;
  /* The data files sit beside this script (hub/data/), whatever depth the page
     serves from — /hub/nearby/ today, /hub/nearby/cn/ for the language entries. */
  var SELF = (document.currentScript && document.currentScript.src) || '';
  var DATA = /nearby\.js/.test(SELF) ? SELF.replace(/nearby\.js(\?.*)?$/, '../data/') : '../data/';
  /* the save mark: one inline SVG heart, the same on every OS (2026-12-12 #100714).
     The emoji drew as a red tag on Android and a bookmark on iOS. */
  var HEART = '<span class="fav-g" aria-hidden="true"><svg class="ic-heart" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 20.3c-.3 0-.58-.1-.8-.3C7.2 16.7 3.4 13.5 3.4 9.7c0-2.6 2-4.6 4.5-4.6 1.4 0 2.8.7 3.7 1.9 1.1-1.2 2.4-1.9 3.8-1.9 2.5 0 4.5 2 4.5 4.6 0 3.8-3.8 7-7.8 10.3-.22.2-.5.3-.8.3z"/></svg></span>';
  var KEY_FAV = 'ktbhub.favs.v1';
  var KEY_FIL = 'ktbhub.filters.nearby.v1';
  var KEY_DAY = 'ktbhub.day.nearby.v1';

  var CATORDER = ['food', 'cafe', 'market', 'culture', 'indoor', 'beauty', 'kpop', 'transit'];
  var CITYORDER = { Seoul: 1, Busan: 2, Jeju: 3 };

  var st = {
    all: [], groups: {}, gcn: {}, gzh: {}, gja: {}, favs: {},
    city: '', grp: '', cat: '', q: '', flag: '',
    sort: 'market', savedOnly: false, shown: 12,
    dist: null, ready: false, located: false,
    picks: null, market: null, pickIdx: {}, pickBy: {}, steadyOpen: false, winterOpen: false,
    badgeC: '', badgeL: '', msg: null, cov: null,
    /* 2026-12-07 — the closing-day filter. "clos" is the operator-checked file
       (hub/data/spot-closures.json); "day" is the date the reader picked (YYYY-MM-DD)
       or null for "any day". Nothing is dimmed until a date is chosen. */
    clos: null, day: null, closedN: 0, pickOpen: false,
    /* 2026-12-05 — one place per area is free to open; the rest render as a 🔒
       card that shows the area, the category and the day it was checked, and
       opens the unlock panel instead of the place. The free set lives in
       spots.json meta.freePreview so the data and the page cannot drift. */
    free: {}, freeN: 0, lockedN: 0, lockOpen: null
  };

  /* which market the visitor belongs to: cn / tw / ja / en / es */
  function marketKey() {
    var l = H.lang();
    if (l === 'zh') return 'tw';
    if (l === 'cn' || l === 'ja' || l === 'es') return l;
    return 'en';
  }

  var el = {
    list: $('#list'), count: $('#count'), sorted: $('#sorted'), empty: $('#empty'),
    more: $('#btnMore'), q: $('#q'), chips: $('#catChips'), city: $('#selCity'), lockNote: $('#lockNote'),
    area: $('#selArea'), sort: $('#selSort'), saved: $('#btnSaved'), clear: $('#btnClear'),
    locate: $('#btnLocate'), areaBtn: $('#btnArea'),
    msgOk: $('#msgOk'), msgWarn: $('#msgWarn'), msgInfo: $('#msgInfo'),
    dayChips: $('#dayChips'), dayInput: $('#dayInput'), daySum: $('#daySum'), dayNote: $('#dayNote'),
    picks: $('#picks'), pkKicker: $('#pkKicker'), pkH: $('#picksH'), pkLede: $('#pkLede'),
    optMarket: $('#optMarket'),
    stLabel: $('#pkSteadyLabel'), stSub: $('#pkSteadySub'), stNote: $('#pkSteadyNote'),
    stSrc: $('#pkSteadySrc'), stList: $('#pkSteadyList'), stMore: $('#pkSteadyMore'),
    stLegend: $('#pkSteadyLegend'), stFoot: $('#pkSteadyFoot'),
    wLabel: $('#pkWinterLabel'), wSub: $('#pkWinterSub'), wNote: $('#pkWinterNote'),
    wSrc: $('#pkWinterSrc'), wList: $('#pkWinterList'), wMore: $('#pkWinterMore'),
    wLegend: $('#pkWinterLegend'), wIndep: $('#pkWinterIndep'), wFoot: $('#pkWinterFoot')
  };

  function T(k, v) { return H.t(k, v); }
  function catName(c) { return T('cat.' + c); }
  function cityName(c) { return T('city.' + c); }

  /* ---------- place names by market: cn (简体) / zh (繁體) / ja (日本語)
     The list, the filters and the pick cards must read in the screen's language;
     English stays only where the master list has no name in that language. ---------- */
  function chinese() {
    var l = H.lang();
    return l === 'cn' ? 'cn' : (l === 'zh' ? 'zh' : null);
  }
  function sortName(s) { return String(nameOf(s) || ''); }
  function grpOf(s) { return String(s.grp || ''); }
  function nameOf(s) {
    var l = H.lang();
    if (l === 'cn') return s.cn || s.en;
    if (l === 'zh') return s.zh || s.en;
    if (l === 'ja') return s.ja || s.en;
    return s.en;
  }
  function addrOf(s) {
    var l = H.lang();
    if (l === 'cn') return s.addrCn || s.addr;
    if (l === 'zh') return s.addrZh || s.addr;
    if (l === 'ja') return s.addrJa || s.addr;
    return s.addr;
  }
  /* A dated alert on the place (a closure, a suspended service, a season that has
     ended) reads in the screen's language, and stays out of the card when the data
     file has none. The record itself lives in spots.json under "notice". */
  function noticeOf(s) {
    var n = s.notice;
    if (!n) return '';
    var l = H.lang();
    if (l === 'cn') return n.cn || n.en;
    if (l === 'zh') return n.zh || n.en;
    if (l === 'ja') return n.ja || n.en;
    if (l === 'es') return n.es || n.en;
    return n.en;
  }
  function grpName(g) {
    var l = H.lang();
    var tab = l === 'cn' ? st.gcn : (l === 'zh' ? st.gzh : (l === 'ja' ? st.gja : null));
    if (!tab) return g;
    for (var c in tab) { if (tab[c] && tab[c][g]) return tab[c][g]; }
    return g;
  }

  /* ---------- Day-1 route: share sheet + deep link (stage 4, 2026-12-07) ----------
     The section itself is static HTML (scripts/build_day1_course.py), so it reads with
     JavaScript off. Here: navigator.share when the phone has it, the clipboard when it
     does not, and the URL box under the button as the last fallback (it is selectable
     with no script at all). One GA4 event per share, never in a QA run. */
  (function initDay1() {
    var sec = $('#day1');
    if (!sec) return;

    function track(method) {
      try {
        if (window.__KTB_NOGA) return;
        /* a QA pass must not arrive in GA4 as a real share */
        if (/(?:^|[?&])qa=1(?:&|$)/.test(location.search)) return;
        if (typeof window.gtag === 'function') {
          window.gtag('event', 'course_share_click', {
            course: 'day1', method: method, lang: H.lang(), page_path: location.pathname
          });
        }
      } catch (e) {}
    }

    function note(btn, bad) {
      var box = btn.parentNode.querySelector('.d1-cp');
      if (!box) return;
      box.hidden = false;
      box.className = 'd1-cp' + (bad ? ' bad' : '');
      box.textContent = bad ? (box.getAttribute('data-bad') || '') : (box.getAttribute('data-ok') || '');
    }

    function copyFallback(btn, url) {
      var box = btn.parentNode.querySelector('.d1-urld');
      var input = btn.parentNode.querySelector('.d1-urld input');
      var done = false;
      try {
        if (box && !box.open) box.open = true;   /* show the link the reader has to copy */
        if (input) {
          input.focus();
          input.select();
          input.setSelectionRange(0, url.length);
        }
        done = document.execCommand && document.execCommand('copy');
      } catch (e) { done = false; }
      note(btn, !done);
      track(done ? 'copy' : 'copy_manual');
    }

    function share(btn) {
      var url = btn.getAttribute('data-d1-url') || location.href;
      var text = btn.getAttribute('data-d1-text') || url;
      if (navigator.share) {
        navigator.share({ title: document.title, text: text, url: url }).then(function () {
          track('share_sheet');
        }).catch(function (err) {
          if (err && err.name === 'AbortError') return;   /* the reader closed the sheet */
          copyFallback(btn, url);
        });
        return;
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(function () {
          note(btn); track('clipboard');
        }).catch(function () { copyFallback(btn, url); });
        return;
      }
      copyFallback(btn, url);
    }

    var btns = sec.querySelectorAll('[data-d1-share]');
    for (var i = 0; i < btns.length; i++) {
      btns[i].addEventListener('click', function () { share(this); });
    }
    var boxes = sec.querySelectorAll('.d1-urld input');
    for (var j = 0; j < boxes.length; j++) {
      boxes[j].addEventListener('focus', function () { this.select(); });
      boxes[j].addEventListener('click', function () { this.select(); });
    }

    /* ?course=day1 (the link the share button hands out) opens this route; a #d1-N
       fragment highlights the one stop somebody sent you. */
    function jump() {
      var fold = sec.querySelector('.d1-fold');
      if (/[?&]course=day1(?:&|$)/.test(location.search)) {
        if (fold) fold.open = true;   /* the shared link opens the folded route */
        setTimeout(function () { sec.scrollIntoView({ block: 'start' }); }, 60);
        return;
      }
      var m = /^#d1-(\d+)$/.exec(location.hash || '');
      if (m) {
        var stop = document.getElementById('d1-' + m[1]);
        if (stop) { if (fold) fold.open = true; stop.classList.add('d1-hi'); setTimeout(function () { stop.classList.remove('d1-hi'); }, 2600); }
      }
    }
    jump();
    window.addEventListener('hashchange', jump);
  })();

  /* ---------- boot ---------- */
  loadFavs();
  H.onLangChange = onLangChange;
  paintLocate();
  loadPicks();
  loadClosures();
  restoreDay();
  /* The version keeps a stale copy of the place data out of the browser cache after a deploy
     (force-cache used to hand back the previous spots.json for hours). */
  fetch(DATA + ((window.KTB_PASS && (window.KTB_PASS.mode === 'mock' || window.KTB_PASS.mode === 'live'))
      ? 'spots.public.json?v=20261214d' : 'spots.json?v=20261214d'))
    .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
    .then(function (data) {
      /* 2094 C: spots.public.json splits free(9, full) / locked(100, meta
         only). Normalize to the spots.json shape; locked rows carry no
         name/address/map link, so locked cards stay name-free in the DOM. */
      if (!data.spots && (data.free || data.locked)) {
        data.spots = (data.free || []).concat(data.locked || []);
        data.meta = data.meta || {};
        data.meta.freePreview = { free: (data.free || []).map(function (x) { return x.no; }),
          count: (data.free || []).length };
      }
      st.all = data.spots || [];
      st.groups = data.groups || {};
      st.gcn = data.groupsCn || {};
      st.gzh = data.groupsZh || {};
      st.gja = data.groupsJa || {};
      st.cov = (data.meta && data.meta.verifiedCoverage) ||
        (data.meta && data.meta.verifiedDate ? { date: data.meta.verifiedDate } : null);
      var fp = (data.meta && data.meta.freePreview) || null;
      if (fp && fp.free) {
        st.free = {};
        fp.free.forEach(function (n) { st.free[n] = true; });
        st.freeN = fp.count || fp.free.length;
        st.lockedN = (data.spots || []).length - fp.free.length;
      }
      st.ready = true;
      buildChips();
      buildAreas();
      restoreFilters();
      applyUrlParams();
      bind();
      if (st.picks) paintPicks();
      el.sort.value = st.sort;
      paintCoverage();
      H.money($('#moneyHost'), 'nearby', ['map', 'kit']);
      H.gate($('#moneyHost'), $('#ctaSentinel'), [el.locate, el.areaBtn, el.q, el.city, el.area, el.sort, el.saved, el.list]);
      render();
      window.addEventListener('hashchange', jumpSpot);
      syncPass();
    })
    .catch(function () {
      /* The data file did not arrive (a blocked request, an offline moment, an in-app
         browser that stops async loading). Never show the raw error: say what happened
         and point at the free sample, which carries the same kind of places. */
      if (el.list && el.list.children.length) return;   /* prerendered cards stay readable */
      el.list.innerHTML = '<li class="empty">' + H.t('nb.loadFail') + '</li>';
      if (el.count) el.count.textContent = '';
      if (el.more) el.more.hidden = true;
    });

  /* ---------- closing days: the operator-checked file behind the date filter ----------
     Only a day an operator writes down lives in hub/data/spot-closures.json. A place
     without an entry is left unmarked: the card says nothing rather than guess, and the
     note under the filter says how many of the 109 carry a checked closing day. */
  function loadClosures() {
    fetch(DATA + 'spot-closures.json?v=20261214d')
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .then(function (d) {
        st.clos = d || null;
        paintDay();
        if (st.ready) render();
      })
      .catch(function () {
        /* No closing-day file: the list works as it did before, and the filter card
           says so instead of marking anything. */
        st.clos = null;
        if (el.dayChips) el.dayChips.hidden = true;
        if (el.dayNote) { el.dayNote.textContent = T('nb.dayNone'); el.dayNote.hidden = false; }
        if (st.ready) render();
      });
  }

  /* ---------- per-market picks (self-market guide/community + Korean local, mixed) ---------- */
  function loadPicks() {
    fetch(DATA + 'regional-picks.json?v=20261214d')
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .then(function (d) {
        st.picks = d && d.markets ? d.markets : null;
        paintPicks();
        if (st.ready) render();
      })
      .catch(function () {
        /* no picks file: the page still works, and the sort falls back to city & area.
           A language entry (/hub/nearby/cn/) already carries this block in its HTML,
           so it stays as it was prerendered instead of disappearing. */
        st.picks = null;
        if (st.sort === 'market') st.sort = 'area';
        if (el.optMarket) el.optMarket.hidden = true;
        if (!el.stList || !el.stList.children.length) el.picks.hidden = true;
        if (st.ready) render();
      });
  }

  /* Two groups inside the block: the all-season list, and the winter list.
     A winter card either points at one of the 109 spots ("no") or carries its own
     name / place / hours, so a place outside the 109 renders as a plain card
     instead of breaking the list. */
  function paintPicks() {
    var m = st.picks && st.picks[marketKey()];
    var steady = m && m.steady, winter = m && m.winter;
    var hasSteady = !!(steady && steady.picks && steady.picks.length);
    var hasWinter = !!(winter && winter.sets && winter.sets.length);
    st.market = m || null;
    st.pickBy = {};
    st.pickIdx = {};
    if (!m || (!hasSteady && !hasWinter)) {
      el.picks.hidden = true;
      if (el.optMarket) el.optMarket.hidden = true;
      if (st.sort === 'market') st.sort = 'area';
      return;
    }
    st.badgeC = (steady && steady.badgeC) || '';
    st.badgeL = (steady && steady.badgeL) || '';
    el.pkKicker.textContent = m.kicker || '';
    el.pkH.textContent = m.h2 || '';
    el.pkLede.textContent = m.lede || '';
    if (hasSteady) {
      steady.picks.forEach(function (p, i) { if (p.no) { st.pickBy[p.no] = p.kind; st.pickIdx[p.no] = i; } });
      el.stLabel.textContent = steady.label || '';
      el.stSub.textContent = steady.sub || '';
      el.stNote.textContent = steady.note || '';
      el.stSrc.textContent = steady.srcLine || '';
      el.stLegend.textContent = steady.legend || '';
      el.stFoot.textContent = steady.foot || '';
    }
    if (hasWinter) {
      if (winter.badgeC) st.badgeCW = winter.badgeC;
      el.wLabel.textContent = winter.label || '';
      el.wSub.textContent = winter.sub || '';
      el.wNote.textContent = winter.note || '';
      el.wSrc.textContent = winter.srcLine || '';
      el.wLegend.textContent = winter.legend || '';
      el.wIndep.textContent = winter.independence || '';
      el.wFoot.textContent = winter.foot || '';
    }
    $('#pkSteady').hidden = !hasSteady;
    $('#pkWinter').hidden = !hasWinter;
    paintSteadyList();
    paintWinterList();
    if (el.optMarket) {
      el.optMarket.hidden = !hasSteady || !m.sortLabel;
      el.optMarket.textContent = m.sortLabel || '';
    }
    el.picks.hidden = false;
  }

  /* ---------- all-season cards ---------- */
  var PK_SHOW = 3;
  function paintSteadyList() {
    var m = st.market, g = m && m.steady;
    if (!g || !g.picks) { el.stList.innerHTML = ''; return; }
    var items = st.steadyOpen ? g.picks : g.picks.slice(0, PK_SHOW);
    el.stList.innerHTML = items.map(function (p) {
      var s = byNo(p.no);
      if (!s) return '';
      var local = p.kind === 'l';
      return '<li class="pk ' + (local ? 'local' : 'comm') + '">' +
        '<span class="pk-b">' + H.esc(local ? g.badgeL : g.badgeC) + '</span>' +
        '<h3><a href="' + H.esc(s.google) + '" target="_blank" rel="noopener">' + H.esc(nameOf(s)) + '</a> ' +
        '<span class="pk-kr" lang="ko">' + H.esc(s.kr) + '</span></h3>' +
        '<p class="pk-why">' + H.esc(p.why) + '</p>' +
        (p.src ? '<p class="pk-ref">' + H.esc(p.src) + '</p>' : '') + '</li>';
    }).join('');
    more(el.stMore, g.picks.length, PK_SHOW, g, st.steadyOpen);
  }

  /* ---------- winter cards, grouped by set ---------- */
  var WINTER_SHOW = 2;
  function paintWinterList() {
    var g = st.market && st.market.winter;
    if (!g || !g.sets) { el.wList.innerHTML = ''; return; }
    var sets = st.winterOpen ? g.sets : g.sets.slice(0, WINTER_SHOW);
    el.wList.innerHTML = sets.map(function (set) {
      var cards = (set.picks || []).map(function (p) {
        return winterCard(p, g);
      }).join('');
      return '<li class="pkset">' +
        (set.theme ? '<p class="pkst">' + H.esc(set.theme) + '</p>' : '') +
        '<ol class="pk-sub">' + cards + '</ol></li>';
    }).join('');
    var shown = sets.reduce(function (n, s) { return n + (s.picks || []).length; }, 0);
    var total = g.sets.reduce(function (n, s) { return n + (s.picks || []).length; }, 0);
    more(el.wMore, total, shown, g, st.winterOpen);
  }

  function winterCard(p, g) {
    var s = p.no ? byNo(p.no) : null;
    if (p.no && !s) return '';
    var local = p.kind === 'l';
    var name = s ? nameOf(s) : (p.name || '');
    var kr = s ? s.kr : (p.kr || '');
    if (!name) return '';
    var href = s ? s.google : mapSearch(p.addr || p.loc || name);
    var loc = p.loc || (s ? (grpName(s.grp) + ' · ' + cityName(s.city)) : '');
    var addr = p.addr || (s ? addrOf(s) : '');
    return '<li class="pk ' + (local ? 'local' : 'comm') + '">' +
      '<span class="pk-b">' + H.esc(local ? (g.badgeL || '') : (g.badgeC || '')) + '</span>' +
      '<h3><a href="' + H.esc(href) + '" target="_blank" rel="noopener">' + H.esc(name) + '</a> ' +
      (kr ? '<span class="pk-kr" lang="ko">' + H.esc(kr) + '</span>' : '') + '</h3>' +
      (loc ? '<p class="pk-loc">' + H.esc(loc) + '</p>' : '') +
      (addr ? '<p class="pk-addr">' + H.esc(addr) + '</p>' : '') +
      (p.hours ? '<p class="pk-hours">' + H.esc(p.hours) + '</p>' : '') +
      '<p class="pk-why">' + H.esc(p.why) + '</p>' +
      (p.src ? '<p class="pk-ref">' + H.esc(p.src) + '</p>' : '') + '</li>';
  }

  function mapSearch(q) {
    return 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(q || '');
  }

  function more(btn, total, shownCount, g, open) {
    var left = total - shownCount;
    btn.hidden = left <= 0;
    if (left <= 0) return;
    btn.textContent = open ? (g.showLess || 'Show less')
      : (g.showAll || 'Show {n} more').replace('{n}', left);
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  }

  function byNo(no) {
    for (var i = 0; i < st.all.length; i++) { if (st.all[i].no === no) return st.all[i]; }
    return null;
  }

  /* ---------- favourites (ids only) ---------- */
  function loadFavs() {
    var a = H.get(KEY_FAV, []);
    if (Object.prototype.toString.call(a) !== '[object Array]') a = [];
    st.favs = {};
    a.forEach(function (n) { st.favs[n] = true; });
    paintSaved();
  }
  function saveFavs() {
    H.set(KEY_FAV, Object.keys(st.favs).map(Number));
    paintSaved();
  }
  function paintSaved() {
    var n = Object.keys(st.favs).length;
    el.saved.textContent = T('nb.savedN', { n: n });
    el.saved.setAttribute('aria-pressed', st.savedOnly ? 'true' : 'false');
    el.saved.classList.toggle('on', st.savedOnly);
  }

  /* ---------- chips ---------- */
  function buildChips() {
    var counts = {};
    st.all.forEach(function (s) { counts[s.cat] = (counts[s.cat] || 0) + 1; });
    var on = st.cat === '';
    var html = '<button class="chip' + (on ? ' on' : '') + '" type="button" data-cat="" aria-pressed="' + on + '">' +
      T('cat.all') + ' <span class="n">' + st.all.length + '</span></button>';
    CATORDER.forEach(function (c) {
      if (!counts[c]) return;
      var sel = st.cat === c;
      html += '<button class="chip' + (sel ? ' on' : '') + '" type="button" data-cat="' + c + '" aria-pressed="' + sel + '">' +
        catName(c) + ' <span class="n">' + counts[c] + '</span></button>';
    });
    el.chips.innerHTML = html;
  }

  function buildAreas() {
    var html = '<option value="">' + T('nb.allAreas') + '</option>';
    var cities = Object.keys(st.groups).sort(function (a, b) { return CITYORDER[a] - CITYORDER[b]; });
    if (st.city) {
      var g = st.groups[st.city] || {};
      Object.keys(g).sort().forEach(function (name) {
        html += '<option value="' + H.esc(name) + '">' + H.esc(grpName(name)) + ' (' + g[name] + ')</option>';
      });
    } else {
      cities.forEach(function (c) {
        html += '<optgroup label="' + H.esc(cityName(c)) + '">';
        Object.keys(st.groups[c]).sort().forEach(function (name) {
          html += '<option value="' + H.esc(name) + '">' + H.esc(grpName(name)) + ' (' + st.groups[c][name] + ')</option>';
        });
        html += '</optgroup>';
      });
    }
    el.area.innerHTML = html;
    el.area.value = st.grp || '';
    /* city labels follow the interface language */
    H.qsa('#selCity option[value]').forEach(function (o) {
      var v = o.value;
      if (v) o.textContent = cityName(v);
      else o.textContent = T('nb.allCities');
    });
  }

  /* ---------- saved filters (city/area/category only) ---------- */
  function restoreFilters() {
    var f = H.get(KEY_FIL, null);
    if (!f || typeof f !== 'object') return;
    if (f.city && st.groups[f.city]) { st.city = f.city; el.city.value = f.city; }
    buildAreas();
    if (f.grp && st.groups[st.city] && st.groups[st.city][f.grp]) { st.grp = f.grp; el.area.value = f.grp; }
    if (f.cat) st.cat = f.cat;
    buildChips();
    if (f.q) { st.q = String(f.q); el.q.value = st.q; }
  }
  function saveFilters() {
    H.set(KEY_FIL, { city: st.city, grp: st.grp, cat: st.cat, q: st.q });
  }

  /* 2097 C: home search bar / situation chips land here with URL params.
     They win over the saved filters for this one visit; touching a filter
     afterwards saves as usual. The URL is left intact (share/back). */
  function applyUrlParams() {
    var p;
    try { p = new URLSearchParams(location.search); } catch (e) { return; }
    var cat = p.get('cat');
    if (cat && CATORDER.indexOf(cat) !== -1) { st.cat = cat; buildChips(); }
    var flag = p.get('flag');
    if (flag === 'rain' || flag === 'night') st.flag = flag;
    if (p.get('saved') === '1') { st.savedOnly = true; paintSaved(); }
    var q = p.get('q');
    if (q) { st.q = q.trim().toLowerCase(); el.q.value = q; }
    paintFlag();
  }
  /* the active flag filter, named and removable (44px) */
  function paintFlag() {
    var host = document.getElementById('flagChip');
    if (!host) {
      host = document.createElement('div');
      host.id = 'flagChip';
      host.className = 'ktb-flagchip';
      if (el.chips && el.chips.parentNode) el.chips.parentNode.insertBefore(host, el.chips.nextSibling);
    }
    if (!st.flag) { host.hidden = true; host.innerHTML = ''; return; }
    host.hidden = false;
    host.innerHTML = '<span class="ktb-flagchip-label">' +
      H.esc(T(st.flag === 'rain' ? 'nb.flagRain' : 'nb.flagNight')) + '</span>' +
      '<button type="button" id="flagClear" aria-label="' + H.esc(T('nb.clear')) + '">✕</button>';
    document.getElementById('flagClear').addEventListener('click', function () {
      st.flag = ''; st.shown = 12; paintFlag(); render();
    });
  }

  /* ---------- events ---------- */
  /* ---------- the place itself (2104 #102709) ----------
     The card and the #spot-N deep link open the full checked pack through the
     sheet in /assets/ktb-spot-detail.js. Locked rows never reach it. */
  function openDetail(s) {
    if (!s) return;
    if (!window.KTBSpotDetail) { jumpTo(s.no); return; }
    window.KTBSpotDetail.open(s, {
      lang: H.lang() === 'zh' ? 'zh' : H.lang(),
      groupName: grpName(s.grp),
      lookup: byNo,
      onFav: function (no, on) {
        if (on) st.favs[no] = true; else delete st.favs[no];
        var b = el.list && el.list.querySelector('.fav[data-no="' + no + '"]');
        if (b) b.setAttribute('aria-pressed', on ? 'true' : 'false');
        saveFavs();
        if (st.savedOnly) render();
      },
      onLocked: function (no) {
        var li = el.list && el.list.querySelector('li.spot[data-no="' + no + '"]');
        var rec = byNo(no);
        if (li && rec) { li.scrollIntoView({ block: 'center' }); toggleUnlock(li, rec); }
      }
    });
  }
  function jumpTo(no) {
    var li = el.list && el.list.querySelector('li.spot[data-no="' + no + '"]');
    if (li) li.scrollIntoView({ block: 'center' });
  }
  function toggleUnlock(li, s) {
    if (!li || !s) return;
    var open = li.querySelector('.lk');
    if (open) { open.parentNode.removeChild(open); return; }
    H.qsa('.lk', el.list).forEach(function (n) { n.parentNode.removeChild(n); });
    li.insertAdjacentHTML('beforeend', unlockPanel(s));
    H.track('lock_open', { tool: 'nearby', city: s.city, area: s.grp });
  }

  /* ---------- an active pass unlocks all 109 (2104 §3) ----------
     spots.public.json carries the nine free places in full and the rest as area
     metadata only, so a locked name never reaches the DOM. When the pass token is
     valid the Worker's /pass/spots (KV, the 100 in full) is merged in here: the
     same cards then render as places, and every card opens its detail sheet. */
  function syncPass() {
    var api = window.KTBPassApi;
    if (!api || !api.config || api.config().mode === 'off') return;
    api.verify({ retries: false }).then(function (res) {
      var open = res && (res.state === 'active' || res.state === 'expiring' || res.state === 'lifetime');
      if (!open) return null;
      return api.spots().then(function (data) {
        var list = Array.isArray(data) ? data : (data && Array.isArray(data.spots) ? data.spots : null);
        if (!list || !list.length) return null;
        mergePass(list);
        return null;
      });
    }).catch(function () { /* a locked or offline pass leaves the free preview as it is */ });
  }
  function mergePass(list) {
    var idx = {};
    st.all.forEach(function (x, i) { idx[x.no] = i; });
    var merged = 0;
    list.forEach(function (p) {
      if (!p || typeof p.no !== 'number' || idx[p.no] == null) return;
      var base0 = st.all[idx[p.no]];
      var rec = {};
      for (var k in base0) rec[k] = base0[k];
      for (var k2 in p) rec[k2] = p[k2];
      if (p.name && typeof p.name === 'object') {
        ['en', 'cn', 'zh', 'ja', 'kr'].forEach(function (l) { if (p.name[l]) rec[l] = p.name[l]; });
      }
      /* the public row said locked; this one came through a valid pass */
      delete rec.locked;
      st.all[idx[p.no]] = rec;
      merged++;
    });
    if (!merged) return;
    st.free = {};
    st.all.forEach(function (x) { st.free[x.no] = true; });
    st.freeN = 0; st.lockedN = 0;
    if (el.lockNote) el.lockNote.hidden = true;
    render();
  }

  function bind() {
    el.chips.addEventListener('click', function (e) {
      var b = e.target.closest('.chip');
      if (!b) return;
      st.cat = b.getAttribute('data-cat') || '';
      st.shown = 12;
      buildChips(); saveFilters(); render();
    });

    el.city.addEventListener('change', function () {
      st.city = el.city.value;
      st.grp = '';
      buildAreas();
      st.shown = 12; saveFilters(); render();
    });

    el.area.addEventListener('change', function () {
      st.grp = el.area.value;
      if (!st.city && st.grp) {
        var found = '';
        Object.keys(st.groups).forEach(function (c) { if (st.groups[c][st.grp]) found = c; });
        if (found) { st.city = found; el.city.value = found; buildAreas(); el.area.value = st.grp; }
      }
      st.shown = 12; saveFilters(); render();
    });

    var t;
    el.q.addEventListener('input', function () {
      clearTimeout(t);
      t = setTimeout(function () {
        st.q = el.q.value.trim().toLowerCase();
        st.shown = 12; saveFilters(); render();
      }, 120);
    });

    el.sort.addEventListener('change', function () {
      if (el.sort.value === 'near' && !st.dist) { el.sort.value = st.sort; return; }
      st.sort = el.sort.value;
      st.shown = 12; render();
    });

    el.saved.addEventListener('click', function () {
      st.savedOnly = !st.savedOnly;
      st.shown = 12;
      paintSaved(); render();
    });

    el.more.addEventListener('click', function () { st.shown += 12; render(); });
    /* A photo that does not arrive (a renamed file, a blocked request) drops its frame
       and the card falls back to the text-only layout instead of showing a broken image.
       error does not bubble, so the listener sits in the capture phase on the list. */
    el.list.addEventListener('error', function (e) {
      var im = e.target;
      if (!im || im.tagName !== 'IMG' || !im.classList.contains('th-img')) return;
      var box = im.parentNode, li = box && box.parentNode;
      if (box && box.classList.contains('th') && box.parentNode) box.parentNode.removeChild(box);
      if (li && li.classList && li.classList.contains('has-ph')) li.classList.remove('has-ph');
    }, true);
    if (el.stMore) el.stMore.addEventListener('click', function () {
      st.steadyOpen = !st.steadyOpen;
      paintSteadyList();
    });
    if (el.wMore) el.wMore.addEventListener('click', function () {
      st.winterOpen = !st.winterOpen;
      paintWinterList();
    });
    /* date filter: today / tomorrow / a picked day; pressing the active chip again clears it */
    if (el.dayChips) {
      el.dayChips.addEventListener('click', function (e) {
        var b = e.target.closest('button[data-day]');
        if (!b) return;
        var v = b.getAttribute('data-day');
        if (v === 'pick') {
          if (st.pickOpen) { setDay('clear'); return; }
          st.pickOpen = true;
          paintDay();
          try { if (el.dayInput.showPicker) el.dayInput.showPicker(); } catch (err) {}
          el.dayInput.focus();
          return;
        }
        var t1 = ymd(today()), t2 = ymd(shiftDay(today(), 1));
        var already = (v === 'today' && st.day === t1) || (v === 'tomorrow' && st.day === t2);
        setDay(already ? 'clear' : v);
      });
      if (el.dayInput) {
        el.dayInput.addEventListener('change', function () {
          var v = el.dayInput.value;
          if (!parseYmd(v)) return;
          st.day = clampDay(v);
          H.set(KEY_DAY, st.day);
          st.shown = 12;
          paintDay();
          render();
          H.track('day_filter', { day: st.day, lang: H.lang(), page_path: location.pathname });
        });
      }
    }

    el.locate.addEventListener('click', locate);
    el.areaBtn.addEventListener('click', function () {
      el.city.focus();
      el.city.scrollIntoView({ block: 'center', behavior: 'smooth' });
      setMsg('info', 'nb.chooseInfo');
    });

    el.clear.addEventListener('click', function () {
      H.del(KEY_FAV); H.del(KEY_FIL);
      st.favs = {}; st.city = ''; st.grp = ''; st.cat = ''; st.q = ''; st.flag = ''; paintFlag();
      el.q.value = ''; el.city.value = '';
      buildAreas(); buildChips(); paintSaved();
      st.savedOnly = false; st.shown = 12;
      setMsg('info', 'nb.cleared');
      render();
    });

    el.list.addEventListener('click', function (e) {
      var lock = e.target.closest('[data-lk]');
      if (lock) {
        var li0 = lock.closest('li.spot');
        var s0 = byNo(Number(lock.getAttribute('data-lk')));
        if (!s0) return;
        toggleUnlock(li0, s0);
        return;
      }
      var fav = e.target.closest('.fav');
      if (fav) {
        var no = Number(fav.getAttribute('data-no'));
        if (st.favs[no]) { delete st.favs[no]; fav.setAttribute('aria-pressed', 'false'); }
        else { st.favs[no] = true; fav.setAttribute('aria-pressed', 'true'); }
        saveFavs();
        if (st.savedOnly) render();
        return;
      }
      /* 2104 #102709: the card itself opens the place. The map links, the save
         heart and the pick badges keep their own job; a locked card opens the pass
         note it already carries instead of a place it must not show. */
      if (e.target.closest('a')) return;
      var li = e.target.closest('li.spot');
      if (!li) return;
      var n = Number(li.getAttribute('data-no'));
      var sp = byNo(n);
      if (!sp) return;
      if (li.classList.contains('locked') || (st.freeN && !st.free[n])) { toggleUnlock(li, sp); return; }
      openDetail(sp);
    });
  }

  /* ---------- location: one read, on tap only, then dropped ---------- */
  function locate() {
    if (!navigator.geolocation) {
      paintLocate();
      setMsg('warn', 'nb.msgNoGeo');
      el.city.focus();
      return;
    }
    el.locate.classList.add('is-off');
    el.locate.textContent = T('nb.locating');
    clearMsg();
    try {
      navigator.geolocation.getCurrentPosition(onFix, onFail, {
        enableHighAccuracy: false, timeout: 9000, maximumAge: 0
      });
    } catch (e) {
      onFail(e);
    }
  }

  function onFix(p) {
    /* coordinates live in these locals only — nothing reaches localStorage, the URL or the DOM */
    var lat = p.coords.latitude, lng = p.coords.longitude;
    var d = {};
    st.all.forEach(function (s) { if (s.lat != null && s.lng != null) d[s.no] = H.km(lat, lng, s.lat, s.lng); });
    lat = null; lng = null; p = null;
    st.dist = d;
    st.located = true;
    st.sort = 'near';
    var o = el.sort.querySelector('option[value="near"]');
    o.disabled = false;
    el.sort.value = 'near';
    st.shown = 12;
    paintLocate();
    setMsg('ok', 'nb.msgOk');
    render();
  }

  function onFail(err) {
    paintLocate();
    var code = err && err.code;
    setMsg('warn', code === 1 ? 'nb.msgDenied' : (code === 3 ? 'nb.msgTimeout' : 'nb.msgOther'));
    el.city.focus();
  }

  function paintLocate() {
    el.locate.classList.remove('is-off');
    el.locate.textContent = T(st.dist ? 'nb.locateAgain' : 'nb.locate');
  }

  /* ---------- messages ---------- */
  function setMsg(kind, key) {
    st.msg = { kind: kind, key: key };
    paintMsg();
  }
  function clearMsg() {
    st.msg = null;
    paintMsg();
  }
  function paintMsg() {
    [el.msgOk, el.msgWarn, el.msgInfo].forEach(function (n) { n.hidden = true; n.textContent = ''; });
    if (!st.msg) return;
    var node = st.msg.kind === 'ok' ? el.msgOk : (st.msg.kind === 'warn' ? el.msgWarn : el.msgInfo);
    node.textContent = T(st.msg.key);
    node.hidden = false;
  }

  /* ---------- language change ---------- */
  function onLangChange() {
    paintLocate();
    paintSaved();
    paintMsg();
    paintCoverage();
    paintDay();
    if (st.picks) paintPicks();
    if (!st.ready) return;
    buildChips();
    buildAreas();
    el.sort.value = st.sort;
    render();
    H.money($('#moneyHost'), 'nearby', ['map', 'kit']);
  }

  /* ---------- verification coverage: the sub line reads from the data ----------
     spots.json carries meta.verifiedCoverage (how many of the 109 were re-checked that
     morning and which pins are on the weekly pass). The header sentence is written from
     that record instead of a hand-typed count, so the page cannot say 103 while the
     cards say something else. Called after the data loads and after each language
     change, because a language change rewrites the whole sub line from nb.sub. */
  function paintCoverage() {
    var c = st.cov;
    if (!c) return;
    var d = $('#covDate'), n = $('#covNote');
    if (d && c.checkedDate) d.textContent = c.checkedDate;
    /* A record that carries only verifiedDate (or a count-less one) must not paint
       "undefined of undefined": the hand-written sentence in nb.sub stays as it is. */
    if (!n || c.checked == null || c.total == null) return;
    /* The weekly anchors are part of the coverage record, but only the ones this pass
       did not open are still owed: an anchor observed that morning is already inside
       `checked`, and counting it here too read as 101 + 9 = 110 (P3-COV-SUM). A record
       written before 2026-12-14 has no `behind`, so its count is used as it was. */
    var wk = c.weekly || {};
    var w = wk.behind ? wk.behind.length : (wk.count || 0);
    /* 'daily' is the morning pass without the weekly anchors. Data without it keeps
       the old meaning of 'checked'. */
    var c1 = (c.daily != null ? c.daily : c.checked);
    n.textContent = (w > 0)
      ? T('nb.cov', { c: c1, t: c.total, w: w })
      : T('nb.covAll', { c: c1, t: c.total });
  }

  /* ---------- the closing-day filter (2026-12-07) ----------
     Today / tomorrow / a picked date. A place the operator closes on that date is
     dimmed and badged; everything else reads as usual. Palaces follow their own rule —
     a closing day that lands on a public holiday opens the palace and moves the
     closure to the next non-holiday — so a holiday Monday at Deoksugung reads as open. */
  function p2(n) { return (n < 10 ? '0' : '') + n; }
  function ymd(d) { return d.getFullYear() + '-' + p2(d.getMonth() + 1) + '-' + p2(d.getDate()); }
  function shiftDay(d, n) { return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n); }
  function parseYmd(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || '');
    return m ? new Date(+m[1], +m[2] - 1, +m[3]) : null;
  }
  function today() { var n = new Date(); return new Date(n.getFullYear(), n.getMonth(), n.getDate()); }
  function nthOfMonth(d) { return Math.floor((d.getDate() - 1) / 7) + 1; }

  function holidayOf(s) {
    var a = (st.clos && st.clos.holidays) || [];
    for (var i = 0; i < a.length; i++) { if (a[i].date === s) return a[i]; }
    return null;
  }
  function holidayName(h) { var l = H.lang(); return (h && h.n && (h.n[l] || h.n.en)) || ''; }
  function holMatch(list, h) {
    if (!list || !h) return false;
    for (var i = 0; i < list.length; i++) {
      var k = list[i];
      if (k === 'ph') return true;
      if (k === 'lunar' && h.kind.indexOf('lunar') === 0) return true;
      if (k === h.kind) return true;
    }
    return false;
  }
  function spotClos(s) { return (st.clos && st.clos.spots && st.clos.spots[s.no]) || null; }

  /* a closure the operator announced for exact dates (spots.json "notice") */
  function noticeClosed(s, ds) {
    var n = s.notice;
    return !!(n && n.kind === 'closure' && n.from && ds >= n.from && (!n.to || ds <= n.to));
  }

  /* was a palace's closing day pushed onto this date by a public holiday? */
  function shiftedTo(c, d) {
    if (!c.w) return false;
    for (var k = 1; k <= 6; k++) {
      var h = shiftDay(d, -k);
      if (!holidayOf(ymd(h))) continue;
      if (c.w.indexOf(h.getDay()) === -1) continue;
      var all = true;
      for (var j = 1; j < k; j++) { if (!holidayOf(ymd(shiftDay(d, -j)))) { all = false; break; } }
      return all;
    }
    return false;
  }

  /* null when the place is open — or when nothing is known — else why it is shut */
  function closureOf(s, ds) {
    if (noticeClosed(s, ds)) return { k: 'notice' };
    var c = spotClos(s);
    if (!c) return null;
    var d = parseYmd(ds);
    if (!d) return null;
    var wd = d.getDay(), h = holidayOf(ds);
    if (h && holMatch(c.hol, h)) return { k: 'hol', h: h };
    if (c.w && c.w.indexOf(wd) !== -1 && (!c.nth || c.nth.indexOf(nthOfMonth(d)) !== -1)) {
      if (c.shift && h) return null;   /* the palace rule: open on the holiday */
      return { k: 'wk', wd: wd };
    }
    if (c.shift && !h && shiftedTo(c, d)) return { k: 'wk', wd: wd, moved: true };
    return null;
  }

  function wdName(i) { return T('wd.' + i); }
  function nthList(arr) {
    var l = H.lang();
    return arr.map(function (n) {
      if (l === 'ja' || l === 'cn' || l === 'zh') return '第' + n;
      if (l === 'es') return n + '.º';
      return n + (n === 1 ? 'st' : n === 2 ? 'nd' : n === 3 ? 'rd' : 'th');
    }).join(T('nb.and'));
  }
  /* the closing day a card carries even before a date is picked */
  function weeklyHint(s) {
    var c = spotClos(s);
    if (!c) return '';
    if (c.w && c.w.length) {
      var d = c.w.map(wdName).join(T('nb.and'));
      return c.nth ? T('nb.hintNth', { n: nthList(c.nth), d: d }) : T('nb.hintWk', { d: d });
    }
    if (c.hol) return T('nb.hintHol');
    return '';
  }
  function closureLabel(cl) {
    if (!cl) return '';
    if (cl.k === 'notice') return T('nb.closedNotice');
    if (cl.k === 'hol') return T('nb.closedHol', { h: holidayName(cl.h) });
    return T('nb.closedWk', { d: wdName(cl.wd) });
  }
  function dayLocale() {
    var l = H.lang();
    return l === 'ja' ? 'ja-JP' : l === 'cn' ? 'zh-Hans-CN' : l === 'zh' ? 'zh-Hant-TW' : l === 'es' ? 'es-ES' : 'en-GB';
  }
  function fmtDay(ds) {
    var d = parseYmd(ds);
    if (!d) return '';
    try { return d.toLocaleDateString(dayLocale(), { weekday: 'short', day: 'numeric', month: 'short' }); }
    catch (e) { return ds; }
  }

  /* A saved day below the input's min (yesterday's "tomorrow", or a pick from a day
     ago) would come back as the chosen day while the picker cannot offer it: the chip
     says "pick", the cards are dimmed by a day that has passed, and nothing tells the
     reader why. Clamp the restored value to the range the picker offers (today ..
     today+90) and write the corrected day back (P3-NB-DATE-RESTORE, 2026-12-14). */
  function clampDay(v) {
    var t1 = ymd(today()), t2 = ymd(shiftDay(today(), 90));
    if (v < t1) return t1;
    if (v > t2) return t2;
    return v;
  }

  function restoreDay() {
    var v = H.get(KEY_DAY, null);
    if (typeof v === 'string' && parseYmd(v)) st.day = v;
    if (st.day) {
      var c = clampDay(st.day);
      if (c !== st.day) { st.day = c; H.set(KEY_DAY, c); }
    }
    paintDay();
  }

  function setDay(mode) {
    if (mode === 'today') st.day = ymd(today());
    else if (mode === 'tomorrow') st.day = ymd(shiftDay(today(), 1));
    else if (mode === 'clear') st.day = null;
    if (mode === 'clear' || mode === 'today' || mode === 'tomorrow') st.pickOpen = false;
    if (st.day) H.set(KEY_DAY, st.day); else H.del(KEY_DAY);
    st.shown = 12;
    paintDay();
    render();
    H.track('day_filter', { day: st.day || 'any', lang: H.lang(), page_path: location.pathname });
  }

  function paintDay() {
    if (!el.dayChips) return;
    var t1 = ymd(today()), t2 = ymd(shiftDay(today(), 1));
    var mode = !st.day ? 'any' : st.day === t1 ? 'today' : st.day === t2 ? 'tomorrow' : 'pick';
    H.qsa('button[data-day]', el.dayChips).forEach(function (b) {
      var v = b.getAttribute('data-day');
      var on = v === mode || (v === 'pick' && st.pickOpen);
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.classList.toggle('on', on);
    });
    if (el.dayInput) {
      el.dayInput.min = t1;
      el.dayInput.max = ymd(shiftDay(today(), 90));
      el.dayInput.value = st.day || '';
      el.dayInput.hidden = !(mode === 'pick' || st.pickOpen);
      el.dayInput.setAttribute('aria-label', T('nb.dayPick'));
    }
    if (el.dayNote && st.clos) {
      el.dayNote.textContent = T('nb.dayNote', { c: Object.keys((st.clos && st.clos.spots) || {}).length });
    }
  }

  /* ---------- render ---------- */
  function render() {
    var q = st.q;
    var rows = st.all.filter(function (s) {
      if (st.city && s.city !== st.city) return false;
      if (st.grp && s.grp !== st.grp) return false;
      if (st.cat && s.cat !== st.cat) return false;
      if (st.flag && !s[st.flag]) return false;
      if (st.savedOnly && !st.favs[s.no]) return false;
      if (q) {
        var hay = [s.en, s.kr, s.area, s.grp, grpName(s.grp), cityName(s.city), s.addr,
          s.cn, s.zh, s.ja, s.addrCn, s.addrZh, s.addrJa, catName(s.cat)]
          .map(function (x) { return String(x || ''); }).join(' ').toLowerCase();
        if (hay.indexOf(q) === -1) return false;
      }
      return true;
    });

    if (st.sort === 'near' && st.dist) {
      rows.sort(function (a, b) { var da = st.dist[a.no], db = st.dist[b.no];
        return ((da == null ? Infinity : da) - (db == null ? Infinity : db)) || (a.no - b.no); });
    } else if (st.sort === 'market' && st.market) {
      /* this market's mixed picks first (in pick order), then everything else by city & area */
      rows.sort(function (a, b) {
        var ia = st.pickIdx.hasOwnProperty(a.no) ? st.pickIdx[a.no] : 9999;
        var ib = st.pickIdx.hasOwnProperty(b.no) ? st.pickIdx[b.no] : 9999;
        if (ia !== ib) return ia - ib;
        return ((CITYORDER[a.city] || 99) - (CITYORDER[b.city] || 99)) || grpOf(a).localeCompare(grpOf(b)) || sortName(a).localeCompare(sortName(b)) || (a.no - b.no);
      });
    } else if (st.sort === 'az') {
      var loc = H.lang() === 'cn' ? 'zh-Hans' : (H.lang() === 'zh' ? 'zh-Hant'
        : (H.lang() === 'ja' ? 'ja' : 'en'));
      rows.sort(function (a, b) { var na = sortName(a), nb = sortName(b);
        if (!na && !nb) return a.no - b.no;
        if (!na) return 1;
        if (!nb) return -1;
        return na.localeCompare(nb, loc) || (a.no - b.no); });
    } else {
      rows.sort(function (a, b) {
        return ((CITYORDER[a.city] || 99) - (CITYORDER[b.city] || 99)) || grpOf(a).localeCompare(grpOf(b)) || sortName(a).localeCompare(sortName(b)) || (a.no - b.no);
      });
    }

    /* The free preview leads the default order (2097 D). The market sort puts the
       guide-route picks first, and almost all of those picks sit behind the lock, so
       the first screen used to be twelve locked cards and the seven open places fell
       to slots 28–48. Until a pass opens everything (freeN === all), the seven open
       places take the first block in the course order they already had, and the
       locked cards follow. The reader picks A–Z or nearest on purpose, so those two
       sorts are left alone. */
    if (st.freeN && st.freeN < st.all.length && (st.sort === 'market' || st.sort === 'area')) {
      var open = [], rest = [];
      rows.forEach(function (s) { (st.free[s.no] ? open : rest).push(s); });
      rows = open.concat(rest);
    }

    /* with a date chosen, the shut places come first: the line under the filter then
       counts exactly what the reader sees at the top of the list */
    if (st.day) {
      rows = rows.map(function (s, i) { return { s: s, i: i, shut: closureOf(s, st.day) ? 0 : 1 }; })
        .sort(function (a, b) { return a.shut - b.shut || a.i - b.i; })
        .map(function (x) { return x.s; });
    }

    el.count.innerHTML = T(rows.length === 1 ? 'nb.countOne' : 'nb.count', { n: rows.length }) +
      (rows.length !== st.all.length ? T('nb.countOf', { t: st.all.length }) : '');

    /* the date filter's line: how many places the operator shuts on that day */
    var shut = 0;
    if (st.day) {
      rows.forEach(function (s) { if (closureOf(s, st.day)) shut++; });
    }
    st.closedN = shut;
    if (el.daySum) {
      if (!st.day) { el.daySum.hidden = true; el.daySum.textContent = ''; }
      else {
        el.daySum.hidden = false;
        var hol = holidayOf(st.day);
        el.daySum.innerHTML = T(shut ? (shut === 1 ? 'nb.daySumOne' : 'nb.daySum') : 'nb.daySumNone', { d: H.esc(fmtDay(st.day)), n: shut }) +
          (hol ? ' <span class="day-hol">' + H.esc(T('nb.dayHol', { h: holidayName(hol) })) + '</span>' : '');
      }
    }
    if (el.lockNote && st.freeN) {
      el.lockNote.textContent = T('nb.lockNote', { f: st.freeN, t: st.all.length });
    }
    el.sorted.textContent = st.sort === 'near' ? T('nb.sortedNear')
      : (st.sort === 'az' ? T('nb.sortedAz')
      : (st.sort === 'market' && st.market ? (st.market.sortLabel || T('nb.sortedArea')) : T('nb.sortedArea')));

    /* the pick block is a recommendation, not a filter result: hide it while a filter is on */
    if (el.picks) {
      var filtering = !!(st.city || st.grp || st.cat || st.q || st.savedOnly || st.flag);
      /* a language entry keeps its prerendered cards even if the picks file is
         the one request that failed; the base page has none to keep */
      var keep = !!(el.stList && el.stList.children.length);
      el.picks.hidden = filtering || (!st.market && !keep);
    }

    el.list.innerHTML = rows.slice(0, st.shown).map(card).join('');
    el.empty.hidden = rows.length !== 0;
    el.more.hidden = rows.length <= st.shown;
    if (!el.more.hidden) {
      el.more.textContent = T('nb.more', { n: Math.min(12, rows.length - st.shown), left: rows.length - st.shown });
    }
    paintSaved();
    jumpSpot();
  }

  /* ---------- the locked card ----------
     Area, category, distance and the verification date stay readable: that is the
     preview. The name, the Korean name, the address and both map links are what
     the packs carry, so they never reach the DOM here. */
  function lockedCard(s) {
    var d = st.dist && st.dist[s.no];
    /* the lock hides the name, not the fact that its gate is shut on the chosen day */
    var cl = st.day ? closureOf(s, st.day) : null;
    return '<li class="spot locked' + (cl ? ' shut' : '') + '" data-no="' + s.no + '">' +
      '<div class="top">' +
      '<span class="cat">' + H.esc(catName(s.cat)) + '</span>' +
      (cl ? '<span class="cl-badge">' + H.esc(closureLabel(cl)) + '</span>' : '') +
      '<span class="lk-badge" aria-hidden="true">🔒</span>' +
      '' +
      '</div>' +
      '<h3 class="lk-name">' + H.esc(grpName(s.grp)) + '</h3>' +
      '<p class="lk-hint">' + T('lk.hint', { a: H.esc(grpName(s.grp)), c: H.esc(catName(s.cat)), d: H.esc(s.verified || (st.cov && (st.cov.date || st.cov.checkedDate)) || '') }) + '</p>' +
      /* a dated operational notice stays visible as a hint — season over, service
         suspended — without the name it belongs to: travellers should not walk to a
         place whose fountain or shuttle stopped for the winter. */
      (s.notice ? '<p class="lk-ntc">' + T(noticeHintKey(s.notice)) + '</p>' : '') +
      '<p class="lk-open"><button class="btn ghost small lkbtn" type="button" data-lk="' + s.no + '">' +
      T('nb.lockBtn') + '</button></p>' +
      '</li>';
  }

  function noticeHintKey(n) {
    if (n.kind === 'season-ended') return 'ntc.season';
    /* an event the place hosts is neither a warning nor a service change: it gets
       its own line in all five languages — it is on, so check the hours. The line
       used to carry one event's clock (Seoul Light Gwanghwamun 18:00–23:00), which
       no other festival shares. */
    if (n.kind === 'event') return 'ntc.event';
    /* a closure is not a service change: nothing runs in its place, so the hint
       says the place is shut on that date rather than 'a substitute runs'. */
    if (n.kind === 'closure') return 'ntc.closure';
    if (n.kind === 'service-change') return 'ntc.service';
    return 'ntc.generic';
  }

  function unlockPanel(s) {
    var n = 0;
    st.all.forEach(function (x) { if (x.grp === s.grp && !st.free[x.no]) n++; });
    return H.unlock('nearby', {
      city: s.city, area: grpName(s.grp), n: n,
      free: st.freeN, total: st.all.length, d: s.verified || (st.cov && (st.cov.date || st.cov.checkedDate)) || ''
    });
  }

  /* 2026-12-12 #100825: the home card feed links a place as /hub/nearby/#spot-4.
     The first twelve cards hold the free seven, so the target is already painted; put it
     in the middle of the screen and ring it for a moment so the jump lands on something
     the reader can see. */
  function jumpSpot() {
    var m = /^#spot-(\d+)$/.exec(location.hash || '');
    if (!m) return;
    var no = Number(m[1]);
    var li = el.list && el.list.querySelector('li.spot[data-no="' + m[1] + '"]');
    if (!li) {
      /* a linked place that sits past the first twelve cards: show the whole list
         once so the jump lands on it (a locked one then opens its pass note). */
      if (st.sdExpandFor !== m[1]) {
        st.sdExpandFor = m[1];
        if (st.shown < st.all.length) { st.shown = st.all.length; render(); }
      }
      return;
    }
    /* the picks file arrives after the places and repaints the list, so render() calls
       this again; only the first call moves the page, every call re-rings the card. */
    if (st.jumped !== m[1]) { st.jumped = m[1]; li.scrollIntoView({ block: 'center' }); }
    li.classList.add('hl');
    clearTimeout(st.hlT);
    st.hlT = setTimeout(function () { li.classList.remove('hl'); }, 3400);
    /* 2104 #102709: a home card links here, and the reader came for the place, not the
       list. Open the detail sheet once per link — a locked place opens its pass note. */
    var s = byNo(no);
    if (!s) return;
    if (li.classList.contains('locked') || (st.freeN && !st.free[no])) {
      /* the lock note can be wiped by a later repaint (closures, picks); put it back */
      if (st.sdJumped === no && li.querySelector('.lk')) return;
      st.sdJumped = no;
      toggleUnlock(li, s);
      return;
    }
    if (st.sdJumped === no) return;
    st.sdJumped = no;
    openDetail(s);
  }

  function card(s) {
    /* the lock owns the DOM of every unpaid row: no photo, no name, no address.
       Only a card the reader may open carries the owner photo (2026-12-13 #107227). */
    if (st.freeN && !st.free[s.no]) return lockedCard(s);
    var d = st.dist && st.dist[s.no];
    var pk = st.pickBy[s.no];
    var pkTag = '';
    if (pk) {
      pkTag = '<span class="pk-flag ' + (pk === 'l' ? 'local' : 'comm') + '">' +
        H.esc(pk === 'l' ? st.badgeL : st.badgeC) + '</span>';
    }
    /* shut on the chosen date → dimmed, badged, still readable and saveable */
    var cl = st.day ? closureOf(s, st.day) : null;
    var hint = (!st.day && !cl) ? weeklyHint(s) : '';
    /* the photo leads the card, the text keeps the shape it had without one; a place
       with no photo simply starts at the badge row (no empty box). The alt carries the
       place name so the thumbnail also lands in image search. */
    var ph = s.photoUrl ? '<div class="th"><img class="th-img" src="' + H.esc(s.photoUrl) + '" alt="' +
      H.esc(nameOf(s)) + '" loading="lazy" decoding="async" width="352" height="220"></div>' : '';
    return '<li class="spot' + (cl ? ' shut' : '') + (ph ? ' has-ph' : '') + '" data-no="' + s.no + '">' +
      ph +
      '<div class="top">' +
      '<span class="cat">' + H.esc(catName(s.cat)) + '</span>' +
      pkTag +
      (cl ? '<span class="cl-badge">' + H.esc(closureLabel(cl)) + '</span>' : '') +
      (d != null && isFinite(d) ? '<span class="dist" title="' + H.esc(T('nb.straight')) + '">' + H.dist(d) + '</span>' : '') +
      '<button class="fav" type="button" data-no="' + s.no + '" aria-pressed="' + (st.favs[s.no] ? 'true' : 'false') +
      '" aria-label="' + H.esc(T('nb.save', { name: nameOf(s) })) + '">' + HEART + '</button>' +
      '</div>' +
      '<h3><button type="button" class="topen" data-open="' + s.no + '">' + H.esc(nameOf(s)) + '</button></h3>' +
      '<p class="kr" lang="ko">' + H.esc(s.kr) + '</p>' +
      '<p class="meta">' + H.esc(grpName(s.grp)) + ' · ' + H.esc(cityName(s.city)) +
        (hint ? ' · <span class="cl-hint">' + H.esc(hint) + '</span>' : '') + '</p>' +
      '<p class="addr">' + H.esc(addrOf(s)) + '</p>' +
      (s.notice ? '<p class="ntc">' + H.esc(noticeOf(s)) + '</p>' : '') +
      '<p class="links">' +
      '<a href="' + H.esc(s.naver) + '" target="_blank" rel="noopener">' + T('nb.naver') + '</a>' +
      '<a href="' + H.esc(s.google) + '" target="_blank" rel="noopener">' + T('nb.google') + '</a>' +
      '<span class="v">' + H.esc(T('nb.checked', { d: s.verified })) + '</span>' +
      '</p></li>';
  }
})();
