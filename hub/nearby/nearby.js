/* Find nearby — filters, sorting and one-time location read. Coordinates never leave memory. */
(function () {
  'use strict';
  var H = window.HUB, $ = H.qs;
  /* The data files sit beside this script (hub/data/), whatever depth the page
     serves from — /hub/nearby/ today, /hub/nearby/cn/ for the language entries. */
  var SELF = (document.currentScript && document.currentScript.src) || '';
  var DATA = /nearby\.js/.test(SELF) ? SELF.replace(/nearby\.js(\?.*)?$/, '../data/') : '../data/';
  var KEY_FAV = 'ktbhub.favs.v1';
  var KEY_FIL = 'ktbhub.filters.nearby.v1';

  var CATORDER = ['food', 'cafe', 'market', 'culture', 'indoor', 'beauty', 'kpop', 'transit'];
  var CITYORDER = { Seoul: 1, Busan: 2, Jeju: 3 };

  var st = {
    all: [], groups: {}, gcn: {}, gzh: {}, gja: {}, favs: {},
    city: '', grp: '', cat: '', q: '',
    sort: 'market', savedOnly: false, shown: 12,
    dist: null, ready: false, located: false,
    picks: null, market: null, pickIdx: {}, pickBy: {}, steadyOpen: false, winterOpen: false,
    badgeC: '', badgeL: '', msg: null, cov: null,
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
  function nameOf(s) {
    var l = H.lang();
    if (l === 'cn') return s.cn || s.en;
    if (l === 'zh') return s.zh || s.en;
    if (l === 'ja') return s.ja || s.en;
    return s.en;
  }
  function addrOf(s) {
    var l = chinese();
    if (l === 'cn') return s.addrCn || s.addr;
    if (l === 'zh') return s.addrZh || s.addr;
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
      if (/[?&]course=day1(?:&|$)/.test(location.search)) {
        setTimeout(function () { sec.scrollIntoView({ block: 'start' }); }, 60);
        return;
      }
      var m = /^#d1-(\d+)$/.exec(location.hash || '');
      if (m) {
        var stop = document.getElementById('d1-' + m[1]);
        if (stop) { stop.classList.add('d1-hi'); setTimeout(function () { stop.classList.remove('d1-hi'); }, 2600); }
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
  /* The version keeps a stale copy of the place data out of the browser cache after a deploy
     (force-cache used to hand back the previous spots.json for hours). */
  fetch(DATA + 'spots.json?v=20261206d')
    .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
    .then(function (data) {
      st.all = data.spots || [];
      st.groups = data.groups || {};
      st.gcn = data.groupsCn || {};
      st.gzh = data.groupsZh || {};
      st.gja = data.groupsJa || {};
      st.cov = (data.meta && data.meta.verifiedCoverage) || null;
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
      bind();
      if (st.picks) paintPicks();
      el.sort.value = st.sort;
      paintCoverage();
      H.money($('#moneyHost'), 'nearby', ['map', 'kit']);
      H.gate($('#moneyHost'), $('#ctaSentinel'), [el.locate, el.areaBtn, el.q, el.city, el.area, el.sort, el.saved, el.list]);
      render();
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

  /* ---------- per-market picks (self-market guide/community + Korean local, mixed) ---------- */
  function loadPicks() {
    fetch(DATA + 'regional-picks.json?v=20261206f')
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

  /* ---------- events ---------- */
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
    if (el.stMore) el.stMore.addEventListener('click', function () {
      st.steadyOpen = !st.steadyOpen;
      paintSteadyList();
    });
    if (el.wMore) el.wMore.addEventListener('click', function () {
      st.winterOpen = !st.winterOpen;
      paintWinterList();
    });
    el.locate.addEventListener('click', locate);
    el.areaBtn.addEventListener('click', function () {
      el.city.focus();
      el.city.scrollIntoView({ block: 'center', behavior: 'smooth' });
      setMsg('info', 'nb.chooseInfo');
    });

    el.clear.addEventListener('click', function () {
      H.del(KEY_FAV); H.del(KEY_FIL);
      st.favs = {}; st.city = ''; st.grp = ''; st.cat = ''; st.q = '';
      el.q.value = ''; el.city.value = '';
      buildAreas(); buildChips(); paintSaved();
      st.savedOnly = false; st.shown = 12;
      setMsg('info', 'nb.cleared');
      render();
    });

    el.list.addEventListener('click', function (e) {
      var lock = e.target.closest('[data-lk]');
      if (lock) {
        var li = lock.closest('li.spot');
        var s = byNo(Number(lock.getAttribute('data-lk')));
        if (!s) return;
        var open = li.querySelector('.lk');
        if (open) { open.parentNode.removeChild(open); return; }
        H.qsa('.lk', el.list).forEach(function (n) { n.parentNode.removeChild(n); });
        li.insertAdjacentHTML('beforeend', unlockPanel(s));
        H.track('lock_open', { tool: 'nearby', city: s.city, area: s.grp });
        return;
      }
      var fav = e.target.closest('.fav');
      if (!fav) return;
      var no = Number(fav.getAttribute('data-no'));
      if (st.favs[no]) { delete st.favs[no]; fav.setAttribute('aria-pressed', 'false'); }
      else { st.favs[no] = true; fav.setAttribute('aria-pressed', 'true'); }
      saveFavs();
      if (st.savedOnly) render();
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
    st.all.forEach(function (s) { d[s.no] = H.km(lat, lng, s.lat, s.lng); });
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
    if (n) {
      var w = (c.weekly && c.weekly.count) || 0;
      n.textContent = (w > 0)
        ? T('nb.cov', { c: c.checked, t: c.total, w: w })
        : T('nb.covAll', { c: c.checked, t: c.total });
    }
  }

  /* ---------- render ---------- */
  function render() {
    var q = st.q;
    var rows = st.all.filter(function (s) {
      if (st.city && s.city !== st.city) return false;
      if (st.grp && s.grp !== st.grp) return false;
      if (st.cat && s.cat !== st.cat) return false;
      if (st.savedOnly && !st.favs[s.no]) return false;
      if (q) {
        var hay = (s.en + ' ' + s.kr + ' ' + s.area + ' ' + s.grp + ' ' + grpName(s.grp) + ' ' +
          cityName(s.city) + ' ' + s.addr + ' ' + (s.cn || '') + ' ' + (s.zh || '') + ' ' + (s.ja || '') + ' ' +
          (s.addrCn || '') + ' ' + (s.addrZh || '') + ' ' + catName(s.cat)).toLowerCase();
        if (hay.indexOf(q) === -1) return false;
      }
      return true;
    });

    if (st.sort === 'near' && st.dist) {
      rows.sort(function (a, b) { return st.dist[a.no] - st.dist[b.no]; });
    } else if (st.sort === 'market' && st.market) {
      /* this market's mixed picks first (in pick order), then everything else by city & area */
      rows.sort(function (a, b) {
        var ia = st.pickIdx.hasOwnProperty(a.no) ? st.pickIdx[a.no] : 9999;
        var ib = st.pickIdx.hasOwnProperty(b.no) ? st.pickIdx[b.no] : 9999;
        if (ia !== ib) return ia - ib;
        return (CITYORDER[a.city] - CITYORDER[b.city]) || a.grp.localeCompare(b.grp) || a.en.localeCompare(b.en);
      });
    } else if (st.sort === 'az') {
      var loc = H.lang() === 'cn' ? 'zh-Hans' : (H.lang() === 'zh' ? 'zh-Hant'
        : (H.lang() === 'ja' ? 'ja' : 'en'));
      rows.sort(function (a, b) { return nameOf(a).localeCompare(nameOf(b), loc); });
    } else {
      rows.sort(function (a, b) {
        return (CITYORDER[a.city] - CITYORDER[b.city]) || a.grp.localeCompare(b.grp) || a.en.localeCompare(b.en);
      });
    }

    el.count.innerHTML = T(rows.length === 1 ? 'nb.countOne' : 'nb.count', { n: rows.length }) +
      (rows.length !== st.all.length ? T('nb.countOf', { t: st.all.length }) : '');
    if (el.lockNote && st.freeN) {
      el.lockNote.textContent = T('nb.lockNote', { f: st.freeN, t: st.all.length });
    }
    el.sorted.textContent = st.sort === 'near' ? T('nb.sortedNear')
      : (st.sort === 'az' ? T('nb.sortedAz')
      : (st.sort === 'market' && st.market ? (st.market.sortLabel || T('nb.sortedArea')) : T('nb.sortedArea')));

    /* the pick block is a recommendation, not a filter result: hide it while a filter is on */
    if (el.picks) {
      var filtering = !!(st.city || st.grp || st.cat || st.q || st.savedOnly);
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
  }

  /* ---------- the locked card ----------
     Area, category, distance and the verification date stay readable: that is the
     preview. The name, the Korean name, the address and both map links are what
     the packs carry, so they never reach the DOM here. */
  function lockedCard(s) {
    var d = st.dist && st.dist[s.no];
    return '<li class="spot locked" data-no="' + s.no + '">' +
      '<div class="top">' +
      '<span class="cat">' + H.esc(catName(s.cat)) + '</span>' +
      '<span class="lk-badge" aria-hidden="true">🔒</span>' +
      (d != null ? '<span class="dist" title="' + H.esc(T('nb.straight')) + '">' + H.dist(d) + '</span>' : '') +
      '</div>' +
      '<h3 class="lk-name">' + H.esc(grpName(s.grp)) + '</h3>' +
      '<p class="lk-hint">' + T('lk.hint', { a: H.esc(grpName(s.grp)), c: H.esc(catName(s.cat)), d: H.esc(s.verified) }) + '</p>' +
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
      free: st.freeN, total: st.all.length, d: s.verified
    });
  }

  function card(s) {
    if (st.freeN && !st.free[s.no]) return lockedCard(s);
    var d = st.dist && st.dist[s.no];
    var pk = st.pickBy[s.no];
    var pkTag = '';
    if (pk) {
      pkTag = '<span class="pk-flag ' + (pk === 'l' ? 'local' : 'comm') + '">' +
        H.esc(pk === 'l' ? st.badgeL : st.badgeC) + '</span>';
    }
    return '<li class="spot">' +
      '<div class="top">' +
      '<span class="cat">' + H.esc(catName(s.cat)) + '</span>' +
      pkTag +
      (d != null ? '<span class="dist" title="' + H.esc(T('nb.straight')) + '">' + H.dist(d) + '</span>' : '') +
      '<button class="fav" type="button" data-no="' + s.no + '" aria-pressed="' + (st.favs[s.no] ? 'true' : 'false') +
      '" aria-label="' + H.esc(T('nb.save', { name: nameOf(s) })) + '">★</button>' +
      '</div>' +
      '<h3>' + H.esc(nameOf(s)) + '</h3>' +
      '<p class="kr" lang="ko">' + H.esc(s.kr) + '</p>' +
      '<p class="meta">' + H.esc(grpName(s.grp)) + ' · ' + H.esc(cityName(s.city)) + '</p>' +
      '<p class="addr">' + H.esc(addrOf(s)) + '</p>' +
      (s.notice ? '<p class="ntc">' + H.esc(noticeOf(s)) + '</p>' : '') +
      '<p class="links">' +
      '<a href="' + H.esc(s.naver) + '" target="_blank" rel="noopener">' + T('nb.naver') + '</a>' +
      '<a href="' + H.esc(s.google) + '" target="_blank" rel="noopener">' + T('nb.google') + '</a>' +
      '<span class="v">' + H.esc(T('nb.checked', { d: s.verified })) + '</span>' +
      '</p></li>';
  }
})();
