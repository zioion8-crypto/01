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
    clos: null, day: null, closedN: 0, pickOpen: false, pick100: {},
    /* 2026-12-05 — one place per area used to be free and the rest rendered as a 🔒
       card with an unlock panel. Since 2026-12-14 P1 (#111224) every place is free:
       the list carries no free set at all, so nothing here can lock a row again. */
    free: {}, freeN: 0, lockedN: 0, lockOpen: null
  };

  /* 2026-12-15 (stage 1, #112016): the three situation filters and the live
     open state. st.open holds the operator hours rows (hub/data/home-open.json),
     the same table the home and the /near/ cards read. */
  st.open = {};
  st.openOnly = false;
  st.solo = false;
  st.photo = false;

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
    /* hide expired notices (season-ended stays: it explains the winter state) */
    if (n.kind !== 'season-ended' && n.to) {
      var now = new Date(), iso = now.getFullYear() + '-' +
        ('0' + (now.getMonth() + 1)).slice(-2) + '-' + ('0' + now.getDate()).slice(-2);
      if (iso > n.to) return '';
    }
    var l = H.lang();
    if (l === 'cn') return n.cn || n.en;
    if (l === 'zh') return n.zh || n.en;
    if (l === 'ja') return n.ja || n.en;
    if (l === 'es') return n.es || n.en;
    return n.en;
  }
  /* 2026-12-16 idol-story tag (A-grade 8 places, starter pack section 3).
     2026-12-17: the story and its unofficial note now read in all five
     languages. spots.json holds tw for Traditional (H.lang() is 'zh'). */
  function narrativeKey() {
    var l = H.lang();
    return l === 'zh' ? 'tw' : (l === 'ja' || l === 'cn' || l === 'es' ? l : 'en');
  }
  function narrativeText(v, k) {
    if (!v) return '';
    if (typeof v === 'string') return v;
    return v[k] || v.en || '';
  }
  /* 2026-12-17 — 100x100 public-vote selection tag (exact matches only,
     hub/data/spot100x100.json). A selection fact with its source and year,
     never an official-certification claim. */
  var PICK100_LABEL = {
    en: 'Koreans\u2019 vote \u00b7 100\u00d7100 place (2026)',
    ja: '\u97d3\u56fd\u4eba\u6295\u7968 \u00b7 100\u00d7100\u540d\u6240\u9078\u51fa (2026)',
    tw: '\u97d3\u570b\u4eba\u6295\u7968 \u00b7 100\u00d7100\u540d\u6240\u9078\u51fa (2026)',
    cn: '\u97e9\u56fd\u4eba\u6295\u7968 \u00b7 100\u00d7100\u540d\u6240\u5165\u9009 (2026)',
    es: 'Voto coreano \u00b7 lugar 100\u00d7100 (2026)'
  };
  var PICK100_BANNER = {
    en: '72 of our 109 places were picked in Korea\u2019s 100\u00d7100 public vote (2026) \u2014 see which ones are open today \u2192',
    ja: '109\u304b\u6240\u306e\u3046\u306172\u304b\u6240\u304c\u97d3\u56fd\u306e100\u00d7100\u56fd\u6c11\u6295\u7968 (2026) \u3067\u9078\u3070\u308c\u307e\u3057\u305f \u2014 \u4eca\u65e5\u958b\u3044\u3066\u3044\u308b\u5834\u6240\u3092\u898b\u308b \u2192',
    tw: '109\u8655\u4e2d\u670972\u8655\u7372\u97d3\u570b100\u00d7100\u570b\u6c11\u6295\u7968 (2026) \u9078\u51fa \u2014 \u770b\u4eca\u5929\u54ea\u4e9b\u6709\u958b \u2192',
    cn: '109\u5904\u4e2d\u670972\u5904\u5165\u9009\u97e9\u56fd100\u00d7100\u56fd\u6c11\u6295\u7968 (2026) \u2014 \u67e5\u770b\u4eca\u5929\u54ea\u4e9b\u5f00\u653e \u2192',
    es: '72 de nuestros 109 lugares salieron en la votaci\u00f3n p\u00fablica coreana 100\u00d7100 (2026) \u2014 mira cu\u00e1les abren hoy \u2192'
  };
  function pick100Label() { return PICK100_LABEL[narrativeKey()] || PICK100_LABEL.en; }
  function loadPick100() {
    fetch(DATA + 'spot100x100.json?v=20270102a')
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .then(function (d) {
        st.pick100 = {};
        (d.spots || []).forEach(function (no) { st.pick100[no] = 1; });
        paintPick100Banner();
        if (st.ready) render();
      })
      .catch(function () { st.pick100 = {}; });
  }
  function paintPick100Banner() {
    if (!el.list || document.getElementById('pick100Banner')) return;
    var a = document.createElement('a');
    a.id = 'pick100Banner';
    a.href = '/picks/koreans-100x100/?utm_source=webapp&utm_medium=nearby&utm_campaign=100x100';
    a.textContent = PICK100_BANNER[narrativeKey()] || PICK100_BANNER.en;
    a.style.cssText = 'display:block;margin:0 0 12px;padding:12px 14px;border-radius:14px;' +
      'background:#fff3e8;color:#8a3b12;font-weight:700;font-size:.92rem;line-height:1.45;text-decoration:none';
    el.list.parentNode.insertBefore(a, el.list);
  }
  function narrativeOf(s) {
    var n = s && s.narrative;
    if (!n) return null;
    var k = narrativeKey();
    var text = narrativeText(n, k);
    if (!text) return null;
    return { text: text, note: narrativeText(n.note, k), short: narrativeText(n.noteShort, k) };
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
  bindPostcardGuide();
  loadPicks();
  loadPick100();
  loadClosures();
  loadOpenNow();
  restoreDay();
  /* The version keeps a stale copy of the place data out of the browser cache after a deploy
     (force-cache used to hand back the previous spots.json for hours).
     2026-12-14 P1 (#111224): all 109 places are free, so the page always reads the full
     index (spots.json). The split file that carried nine full records and 100 area-only
     rows is gone from this path; a pass token no longer changes what is listed. */
  fetch(DATA + 'spots.json?v=20270102a')
    .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
    .then(function (data) {
      st.all = data.spots || [];
      st.groups = data.groups || {};
      st.gcn = data.groupsCn || {};
      st.gzh = data.groupsZh || {};
      st.gja = data.groupsJa || {};
      st.cov = (data.meta && data.meta.verifiedCoverage) ||
        (data.meta && data.meta.verifiedDate ? { date: data.meta.verifiedDate } : null);
      /* no freePreview: every place in the list is open to everyone (2026-12-14 P1) */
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
      /* the one-line guide from the home lands on ?postcard=1: open the card
         once the list is on screen so it has a place to stand on */
      if (/[?&]postcard=1(?:&|$)/.test(location.search)) setTimeout(openGuidePostcard, 80);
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
    fetch(DATA + 'spot-closures.json?v=20270102a')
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

  /* ---------- the live open state (2026-12-15, stage 1) ------------------
     The card badge and the "N open right now" line are computed on the phone
     from the operator's hours, in Seoul time — the same rules the home reads.
     Until the file arrives (or if it never does) every card keeps the checked
     date it shipped with, so nothing on the page claims a state it cannot know. */
  function loadOpenNow() {
    fetch(DATA + 'home-open.json?v=20270102a')
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .then(function (d) {
        st.open = {};
        (d.spots || []).forEach(function (row) { st.open[row.no] = row; });
        if (st.ready) render();
      })
      .catch(function () { st.open = {}; });
  }

  function seoulNow() {
    var d = new Date();
    try {
      var p = new Intl.DateTimeFormat('en-US', {
        timeZone: 'Asia/Seoul', hour12: false, weekday: 'short',
        month: 'numeric', day: 'numeric', hour: '2-digit', minute: '2-digit'
      }).formatToParts(d).reduce(function (o, x) { o[x.type] = x.value; return o; }, {});
      var wd = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 }[p.weekday];
      return { month: parseInt(p.month, 10), day: parseInt(p.day, 10), wd: wd,
               mins: (parseInt(p.hour, 10) % 24) * 60 + parseInt(p.minute, 10) };
    } catch (e) {
      return { month: d.getMonth() + 1, day: d.getDate(), wd: d.getDay(),
               mins: d.getHours() * 60 + d.getMinutes() };
    }
  }

  function openState(no, now) {
    var s = st.open[no];
    /* 2026-12-15 — an operator's dated closure notice that covers today wins over
       the weekly hours rule. Darangswi Oreum is "always open" with an entry ban
       to 15 December and Jagalchi is shut on the 15th: without this the card's
       own why-line said "closed today" while its badge said "Open now". */
    var sp0 = byNo(no);
    if (sp0 && noticeClosed(sp0, seoulYmd())) return { st: 'closed', notice: true };
    if (!s || s.st === 'varies') return { st: 'unk' };
    var i;
    if (s.x && s.x.length && s.x.indexOf(now.wd) > -1) return { st: 'closed' };
    if (s.xm && s.xm.length) {
      for (i = 0; i < s.xm.length; i++) {
        var m = s.xm[i];
        if (m[1] !== now.wd) continue;
        if (m[2] && m[2].indexOf(now.month) === -1) continue;
        if (m[0].indexOf(Math.ceil(now.day / 7)) > -1) return { st: 'closed' };
      }
    }
    if (s.st === 'always') return { st: 'open' };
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

  function hhmm(m) {
    var h = Math.floor(m / 60), mi = m % 60;
    return (h < 10 ? '0' : '') + h + ':' + (mi < 10 ? '0' : '') + mi;
  }

  /* the hours line a card can show without opening the place: the operator ranges
     the open state is computed from, in the reader's clock format */
  function hoursText(row) {
    if (!row) return '';
    if (row.st === 'always') return T('nb.ds.allday');
    var out = [], seen = {};
    for (var i = 0; i < (row.rule || []).length; i++) {
      for (var j = 0; j < (row.rule[i].r || []).length; j++) {
        var r = row.rule[i].r[j];
        var k = r[0] + '-' + r[1];
        if (seen[k]) continue;
        seen[k] = 1;
        out.push(hhmm(r[0]) + '\u2013' + hhmm(r[1]));
      }
    }
    return out.slice(0, 2).join(' \u00b7 ');
  }

  function paintHero(now) {
    var host = document.querySelector('[data-nb-openline]');
    if (!host) return;
    /* 2026-12-15 — with a date picked this line is not about now any more: the
       reader asked about that day, the line under the filter counts it, and a
       live "open right now" count above it read as the answer to their date. */
    if (st.day) { host.style.display = 'none'; return; }
    host.style.display = '';
    var open = 0;
    st.all.forEach(function (s) { if (openState(s.no, now).st === 'open') open++; });
    var tpl = host.getAttribute('data-tpl') || '{n}';
    host.innerHTML = H.esc(tpl.replace('{n}', '\u0001')).replace('\u0001', '<em>' + open + '</em>');
  }

  /* ---------- per-market picks (self-market guide/community + Korean local, mixed) ---------- */
  function loadPicks() {
    fetch(DATA + 'regional-picks.json?v=20270102a')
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
        '<h3><a href="' + H.esc(H.lang()==='zh'?(s.amap||s.baidu||s.naver||s.google):s.google) + '" target="_blank" rel="noopener">' + H.esc(nameOf(s)) + '</a> ' +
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
    var href = s ? (H.lang()==='zh'?(s.amap||s.baidu||s.naver||s.google):s.google) : mapSearch(p.addr || p.loc || name);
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
    if (H.lang() === 'zh') return 'https://uri.amap.com/search?keyword=' + encodeURIComponent(q || '') + '&src=koreatravelbible';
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
    /* 2027-01-02: the home city chips land here — ?city=seoul|busan|jeju wins over
       the saved city filter for this visit (same pattern as cat/flag/q). */
    var cityParam = (p.get('city') || '').toLowerCase();
    var CITY_BY_KEY = { seoul: 'Seoul', busan: 'Busan', jeju: 'Jeju' };
    if (cityParam && CITY_BY_KEY[cityParam] && st.groups[CITY_BY_KEY[cityParam]]) {
      st.city = CITY_BY_KEY[cityParam]; el.city.value = st.city; st.grp = ''; st.shown = 12; buildAreas();
    }
    var grp = p.get('grp');
    if (grp) {
      var foundCity = '';
      Object.keys(st.groups).forEach(function (c) { if (st.groups[c][grp]) foundCity = c; });
      if (foundCity) { st.city = foundCity; el.city.value = foundCity; st.grp = grp; buildAreas(); el.area.value = grp; }
    }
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
    /* stage 2 (#112016): the sheet leads with today's state, and closes with the
       same-neighbourhood feed — both are computed here, where the hours file and
       the place list already live, and handed over as plain data. */
    var areaNos = st.all.filter(function (x) { return x.grp === s.grp; })
      .map(function (x) { return x.no; });
    window.KTBSpotDetail.open(s, {
      lang: H.lang() === 'zh' ? 'zh' : H.lang(),
      groupName: grpName(s.grp),
      lookup: byNo,
      loadRich: loadRich,
      state: openState(s.no, seoulNow()),
      sameArea: areaNos,
      areaHref: location.pathname + '?grp=' + encodeURIComponent(s.grp),
      onFav: function (no, on) {
        if (on) st.favs[no] = true; else delete st.favs[no];
        var b = el.list && el.list.querySelector('.fav[data-no="' + no + '"]');
        if (b) b.setAttribute('aria-pressed', on ? 'true' : 'false');
        saveFavs();
        if (st.savedOnly) render();
      }
    });
  }
  function jumpTo(no) {
    var li = el.list && el.list.querySelector('li.spot[data-no="' + no + '"]');
    if (li) li.scrollIntoView({ block: 'center' });
  }
  function toggleUnlock(li, s) {
    /* kept only so a stale deep link cannot throw: nothing is locked any more. */
    if (!li || !s) return;
  }

  /* ---------- the place detail body (2026-12-14 P1) ----------
     The list index carries name, area, address and map links; the checked body —
     hours, price, solo dining, tips, sources, in en/ja/tw/cn/es — is one small file
     per place under hub/data/rich/. It is fetched the first time the reader opens
     that place, so a phone downloads 14 KB for the place it is actually looking at
     instead of a 1.7 MB bundle. A failed request leaves the index record readable. */
  var richCache = {};
  function loadRich(no) {
    if (richCache[no]) return Promise.resolve(richCache[no]);
    return fetch(DATA + 'rich/' + no + '.json?v=20270102a')
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .then(function (d) {
        var rich = (d && d.rich) || null;
        if (rich) richCache[no] = rich;
        return rich;
      })
      .catch(function () { return null; });
  }

  /* ---------- the situation rails (stage 1) ---------- */
  function paintSit() {
    H.qsa('[data-nb-sit]', document).forEach(function (b) {
      var k = b.getAttribute('data-nb-sit');
      var on = (k === 'open' && st.openOnly) || (k === 'photo' && st.photo) ||
               ((k === 'rain' || k === 'night') && st.flag === k);
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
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
      H.del(KEY_FAV); H.del(KEY_FIL); H.del('ktb.saved.snapshot.v1'); H.del('ktb.saved.alertSeen.v1');
      st.favs = {}; st.city = ''; st.grp = ''; st.cat = ''; st.q = ''; st.flag = ''; paintFlag();
      el.q.value = ''; el.city.value = '';
      buildAreas(); buildChips(); paintSaved();
      st.savedOnly = false; st.shown = 12;
      setMsg('info', 'nb.cleared');
      render();
    });

    /* stage 1 · the 혼밥 OK switch and the situation rails */
    var sw = document.querySelector('[data-nb-solo]');
    if (sw) {
      sw.setAttribute('aria-checked', st.solo ? 'true' : 'false');
      sw.addEventListener('click', function () {
        st.solo = !st.solo;
        sw.setAttribute('aria-checked', st.solo ? 'true' : 'false');
        st.shown = 12;
        render();
      });
    }
    H.qsa('[data-nb-sit]', document).forEach(function (b) {
      b.addEventListener('click', function () {
        var k = b.getAttribute('data-nb-sit');
        if (k === 'open') st.openOnly = !st.openOnly;
        else if (k === 'photo') st.photo = !st.photo;
        else if (k === 'rain' || k === 'night') st.flag = (st.flag === k) ? '' : k;
        paintSit();
        st.shown = 12;
        render();
      });
    });
    paintSit();

    el.list.addEventListener('click', function (e) {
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
  /* the Seou-date 'YYYY-MM-DD', so a closure notice is compared with the airport's
     clock and not with whatever timezone the reader's phone is set to. */
  function seoulYmd() {
    try {
      var p = new Intl.DateTimeFormat('en-US', { timeZone: 'Asia/Seoul', year: 'numeric', month: '2-digit', day: '2-digit' })
        .formatToParts(new Date()).reduce(function (o, x) { o[x.type] = x.value; return o; }, {});
      return p.year + '-' + p.month + '-' + p.day;
    } catch (e) { return ymd(today()); }
  }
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
      if (c.nth && c.nth.indexOf(nthOfMonth(h)) === -1) continue;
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
    var now = seoulNow();
    var rows = st.all.filter(function (s) {
      if (st.city && s.city !== st.city) return false;
      if (st.grp && s.grp !== st.grp) return false;
      if (st.cat && s.cat !== st.cat) return false;
      if (st.flag && !s[st.flag]) return false;
      if (st.savedOnly && !st.favs[s.no]) return false;
      /* stage 1 · the situation rails */
      if (st.solo && !(st.open[s.no] && st.open[s.no].solo)) return false;
      if (st.photo && !s.photoTip) return false;
      if (st.openOnly && openState(s.no, now).st !== 'open') return false;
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

    /* The free preview led the default order (2097 D) back when nine places were open.
       Since 2026-12-14 every place is free, so the market and area sorts run straight
       down their own course order with nothing pulled to the front. */

    /* with a date chosen, the shut places come first: the line under the filter then
       counts exactly what the reader sees at the top of the list */
    if (st.day) {
      rows = rows.map(function (s, i) { return { s: s, i: i, shut: closureOf(s, st.day) ? 0 : 1 }; })
        .sort(function (a, b) { return a.shut - b.shut || a.i - b.i; })
        .map(function (x) { return x.s; });
    } else {
      /* stage 1: the head promises "open right now", so an open place is never
         behind a shut one. The reader's own sort holds inside each group. */
      rows = rows.map(function (s, i) { return { s: s, i: i, o: openState(s.no, now).st === 'open' ? 0 : 1 }; })
        .sort(function (a, b) { return a.o - b.o || a.i - b.i; })
        .map(function (x) { return x.s; });
    }
    /* B2: in Saved-only view, places whose status changed today lead */
    if (st.savedOnly && window.__ktbSavedChanges && window.__ktbSavedChanges.length) {
      var chg = {}; window.__ktbSavedChanges.forEach(function (n) { chg[n] = 1; });
      rows = rows.map(function (s2, i) { return { s: s2, i: i, c: chg[s2.no] ? 0 : 1 }; })
        .sort(function (a, b) { return a.c - b.c || a.i - b.i; })
        .map(function (x) { return x.s; });
    }
    paintHero(now);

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
    /* 2026-12-15 — the saved filter with nothing saved yet showed the generic
       "no place matches these filters", which read as if the filters were wrong.
       The reason is that no heart has been tapped, so the empty line says that
       instead and points at the heart on a card. */
    if (el.empty) {
      el.empty.textContent = (st.savedOnly && !Object.keys(st.favs).length)
        ? T('nb.emptySaved') : T('nb.empty');
    }
    el.more.hidden = rows.length <= st.shown;
    if (!el.more.hidden) {
      el.more.textContent = T('nb.more', { n: Math.min(12, rows.length - st.shown), left: rows.length - st.shown });
    }
    paintSaved();
    jumpSpot();
  }

  /* a dated operational notice, as a hint key on the card */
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

  /* 2026-12-12 #100825: the home card feed links a place as /hub/nearby/#spot-4.
     2026-12-15 stage 2 (#112016 §2.4): the same place also has a query deep link,
     /hub/nearby/?spot=4 — cleaner to paste into a blog post or a Xiaohongshu note,
     and it survives the language switch (?lang=…). Both open the same sheet.
     Put the target in the middle of the screen and ring it for a moment so the jump
     lands on something the reader can see. */
  function spotDeepLink() {
    var m = /^#spot-(\d+)$/.exec(location.hash || '');
    if (m) return m[1];
    m = /[?&]spot=(\d+)(?:&|$)/.exec(location.search || '');
    return m ? m[1] : '';
  }
  function jumpSpot() {
    var id = spotDeepLink();
    if (!id) return;
    var no = Number(id);
    var li = el.list && el.list.querySelector('li.spot[data-no="' + id + '"]');
    if (!li) {
      /* a linked place that sits past the first twelve cards: show the whole list
         once so the jump lands on it */
      if (st.sdExpandFor !== id) {
        st.sdExpandFor = id;
        if (st.shown < st.all.length) { st.shown = st.all.length; render(); }
      }
      return;
    }
    /* the picks file arrives after the places and repaints the list, so render() calls
       this again; only the first call moves the page, every call re-rings the card. */
    if (st.jumped !== id) { st.jumped = id; li.scrollIntoView({ block: 'center' }); }
    li.classList.add('hl');
    clearTimeout(st.hlT);
    st.hlT = setTimeout(function () { li.classList.remove('hl'); }, 3400);
    /* 2104 #102709: a home card links here, and the reader came for the place, not the
       list. Open the detail sheet once per link. */
    var s = byNo(no);
    if (!s) return;
    if (st.sdJumped === no) return;
    st.sdJumped = no;
    openDetail(s);
  }

  /* ---------- the postcard guide (2026-12-17) ----------
     One line at the top of this page and the home. The link carries
     ?postcard=1, so a tap from the home opens the same sheet here; on this
     page the tap is taken in place, for the place the reader is looking at
     (the deep-linked spot, else the first card on screen). */
  function guidePostcardSpot() {
    var id = spotDeepLink();
    if (id) { var s0 = byNo(Number(id)); if (s0) return s0; }
    var first = el.list && el.list.querySelector('li.spot');
    if (first) { var s1 = byNo(Number(first.getAttribute('data-no'))); if (s1) return s1; }
    return st.all.length ? st.all[0] : null;
  }
  function openGuidePostcard() {
    if (!window.KTBPostcard) return false;
    var s = guidePostcardSpot();
    if (!s) return false;
    window.KTBPostcard.open({ spot: s, lang: H.lang() === 'zh' ? 'zh' : H.lang() });
    try {
      var u = new URL(location.href);
      if (u.searchParams.has('postcard')) {
        u.searchParams.delete('postcard');
        history.replaceState(null, '', u.pathname + (u.search ? '?' + u.searchParams.toString() : '') + u.hash);
      }
    } catch (e) {}
    return true;
  }
  function bindPostcardGuide() {
    H.qsa('[data-pc-guide]', document).forEach(function (a) {
      a.addEventListener('click', function (e) {
        if (st.ready && openGuidePostcard()) e.preventDefault();
      });
    });
  }

  /* ---------- the place card (stage 1, 2026-12-15) ----------
     One Checked Card, the same object /near/ and the home draw: the photo with
     the operator's state on it, the heart, the hours line the state is computed
     from, the price, the tags, the checked date and the map button. Everything
     is in the DOM; the badge is the only part that needs the hours file, and
     until it arrives the card shows the checked date instead of a guess. */
  /* the short label a card carries over a picture that is not a photo of that
     exact shop; the full sentence stays in the place's own sheet */
  function photoNoteOf(s) {
    return (s.photoKind && s.photoKind !== 'photo') ? T('nb.ds.img') : '';
  }

  function card(s) {
    var now = seoulNow();
    var d = st.dist && st.dist[s.no];
    var pk = st.pickBy[s.no];
    var cl = st.day ? closureOf(s, st.day) : null;
    var hint = (!st.day && !cl) ? weeklyHint(s) : '';
    var row = st.open[s.no] || null;
    var os = cl ? null : openState(s.no, now);
    var solo = (row && row.solo) ? 1 : 0;
    var openNow = os && os.st === 'open' ? '1' : '0';

    var badge;
    if (cl) {
      badge = '<span class="ds-st ds-st--closed">' + H.esc(closureLabel(cl)) + '</span>';
    } else if (st.day) {
      /* the date view says who the operator shuts on that day and nothing about
         this minute — an "Open now" badge beside a Christmas filter was the
         contradiction the retest found. The checked date is the honest badge. */
      badge = '<span class="ds-st">\u2713 ' + H.esc(s.verified || '') + '</span>';
    } else if (os && os.st === 'open') {
      badge = '<span class="ds-st">' + T('nb.ds.open') + '</span>';
    } else if (os && os.st === 'opens') {
      badge = '<span class="ds-st ds-st--opens">' +
        H.esc(T('nb.ds.opens').replace('{t}', hhmm(os.at))) + '</span>';
    } else if (os && os.st === 'closed') {
      /* 2026-12-15 — a dated operator notice is not "closed now": the badge names
         the notice, and below the hours line says it is today's exception, so a
         card that also says "24 hours" no longer reads as a contradiction. */
      badge = '<span class="ds-st ds-st--closed">' + T(os.notice ? 'nb.ds.notice' : 'nb.ds.closed') + '</span>';
    } else {
      badge = '<span class="ds-st">\u2713 ' + H.esc(s.verified || '') + '</span>';
    }

    var name = nameOf(s);
    var ph = s.photoUrl
      ? '<img class="ds-card-photo" src="' + H.esc(s.photoUrl) + '" alt="' + H.esc(name) +
        '" width="352" height="440" loading="lazy" decoding="async">'
      : '<span class="ds-card-face">' + H.esc(name) + '</span>';
    var credit = (s.photoKind && s.photoKind !== 'photo' && photoNoteOf(s))
      ? '<span class="ds-card-photo-note">' + H.esc(photoNoteOf(s)) + '</span>' : '';

    var tags = '';
    if (solo) tags += '<span class="ds-tag ds-tag--solo">' + T('nb.ds.solo') + '</span>';
    if (s.photoTip) tags += '<span class="ds-tag">' + T('nb.ds.photo') + '</span>';
    if (pk) tags += '<span class="ds-tag">' + H.esc(pk === 'l' ? st.badgeL : st.badgeC) + '</span>';
    if (st.pick100[s.no]) tags += '<span class="ds-tag">\uD83C\uDFC5 ' + H.esc(pick100Label()) + '</span>';
    if (d != null && isFinite(d)) tags += '<span class="ds-tag">' + H.esc(H.dist(d)) + '</span>';

    var hrs = hoursText(row);
    if (hrs && os && os.st === 'closed' && os.notice) hrs = T('nb.ds.closedH', { h: hrs });
    var meta = grpName(s.grp) + ' \u00b7 ' + cityName(s.city) + (hint ? ' \u00b7 ' + hint : '');
    var narr = narrativeOf(s);

    return '<li class="spot ds-card' + (cl ? ' shut ds-card--shut' : '') + '" data-no="' + s.no +
      '" data-solo="' + solo + '" data-open="' + openNow + '">' +
      '<div class="ds-card-media">' + ph + credit + badge +
      '<button class="fav ds-heart" type="button" data-no="' + s.no + '" aria-pressed="' +
      (st.favs[s.no] ? 'true' : 'false') + '" aria-label="' +
      H.esc(T('nb.save', { name: name })) + '">' + HEART + '</button></div>' +
      '<div class="ds-card-body">' +
      '<h3 class="ds-card-name"><button type="button" class="topen" data-open="' + s.no + '">' +
      H.esc(name) + '</button>' +
      (s.kr ? '<span class="ds-card-kr" lang="ko">' + H.esc(s.kr) + '</span>' : '') + '</h3>' +
      (hrs ? '<p class="ds-card-hours">' + H.esc(hrs) + '</p>' : '') +
      '<p class="ds-card-meta">' + H.esc(meta) + '</p>' +
      '<p class="ds-card-meta">' + H.esc(addrOf(s)) + '</p>' +
      (noticeOf(s) ? '<p class="ds-card-why">' + H.esc(noticeOf(s)) + '</p>' : '') +
      (narr ? '<p class="ds-card-why ds-card-narrative">' + H.esc(narr.text) + '</p>' +
        (narr.short ? '<p class="ds-card-disclaim">' + H.esc(narr.short) + '</p>' : '') : '') +
      (tags ? '<p class="ds-tags">' + tags + '</p>' : '') +
      '<p class="ds-card-check">\u2728 ' + H.esc(T('nb.checked', { d: s.verified })) + '</p>' +
      '<a class="ds-card-map" href="' + H.esc(s.naver) + '" target="_blank" rel="noopener">' +
      '\uD83D\uDCCD ' + T('nb.ds.maplbl') + '</a>' +
      '</div></li>';
  }
})();
