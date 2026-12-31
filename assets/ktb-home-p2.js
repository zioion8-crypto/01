/* KTB · P2 home — the live half of "travel's Pinterest · Xiaohongshu".
   2026-12-14 (회장님 #111566 · #111583, 시안 B).

   The page is complete without this file: the cards, the photos, the tags and the
   chip rail are HTML, and every link works. What this adds:
     1. the live open state — one badge on each photo and "N places open right now",
        read from hub/data/home-open.json (built by scripts/build_home_open.py out
        of the operator-checked hours), in Seoul time;
     2. the 혼밥 OK switch — shows only the places where one person can order;
     3. saved → tonight's route: the hearts already write ktbhub.favs.v1 (the same
        key /hub/nearby/ and the saved chip read), so the floating bar counts them
        and the sheet turns them into a walkable list with the Naver Map link, the
        phrase book and the order card, plus a share link that carries the list.

   Nothing leaves the phone: no request except the one JSON the home already
   serves, and the share link carries place numbers, not a location. */
(function () {
  'use strict';
  var body = document.body;
  if (!body || !body.classList.contains('p2-home')) return;

  var FAV = 'ktbhub.favs.v1';
  var SOLO_KEY = 'ktb.p2.solo';
  var DATA = '/hub/data/home-open.json?v=20261231a';

  /* ---------- language ---------- */
  function lang() {
    var l = (body.getAttribute('data-p2-lang') || document.documentElement.lang || 'en').toLowerCase();
    if (l.indexOf('zh-hant') === 0 || l === 'tw' || l === 'zh-tw') return 'tw';
    if (l.indexOf('zh') === 0 || l === 'cn' || l === 'zh-hans') return 'cn';
    if (l === 'ja' || l === 'es' || l === 'en') return l;
    return 'en';
  }
  var LG = lang();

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
        month: 'numeric', day: 'numeric', hour: '2-digit', minute: '2-digit', year: 'numeric'
      }).formatToParts(d).reduce(function (o, x) { o[x.type] = x.value; return o; }, {});
      var wd = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 }[p.weekday];
      /* 2026-12-15 (home 52 vs nearby 51) — the year belongs in here: noticeToday()
         reads now.year, and without it the date string it builds never compared true,
         so a place inside its operator's dated closure counted as open on the home
         while /hub/nearby/ (which asks seoulYmd()) had it shut. Darangswi Oreum on
         15 December was that one place: 52 here, 51 there. */
      return {
        year: parseInt(p.year, 10),
        month: parseInt(p.month, 10), day: parseInt(p.day, 10), wd: wd,
        mins: (parseInt(p.hour, 10) % 24) * 60 + parseInt(p.minute, 10), date: d
      };
    } catch (e) {
      return { year: d.getFullYear(), month: d.getMonth() + 1, day: d.getDate(), wd: d.getDay(), mins: d.getHours() * 60 + d.getMinutes(), date: d };
    }
  }

  /* ---------- the open state of one place ---------- */
  function nthOf(day, wd) { return Math.ceil(day / 7); }

  /* 2026-12-15 — an operator's dated closure (home-open.json nf/nt), the same
     window /hub/nearby/ and the /near/ cards already respect. Without it Darangswi
     Oreum read OPEN on a day its own card said entry was banned. */
  function noticeToday(s, now) {
    if (!s || !s.nf) return false;
    var ds = now.year + '-' + ('0' + now.month).slice(-2) + '-' + ('0' + now.day).slice(-2);
    return ds >= s.nf && ds <= (s.nt || s.nf);
  }

  function stateOf(s, now) {
    if (!s || s.st === 'varies') return { st: 'varies' };
    if (noticeToday(s, now)) return { st: 'closed', notice: true };
    var closed = false, i;
    if (s.x && s.x.length && s.x.indexOf(now.wd) > -1) closed = true;
    if (!closed && s.xm && s.xm.length) {
      for (i = 0; i < s.xm.length; i++) {
        var m = s.xm[i];
        if (m[1] !== now.wd) continue;
        if (m[2] && m[2].indexOf(now.month) === -1) continue;
        if (m[0].indexOf(nthOf(now.day, now.wd)) > -1) { closed = true; break; }
      }
    }
    if (closed) return { st: 'closed' };
    if (s.st === 'always') return { st: 'open', till: null };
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

  /* strings the page did not ship (only the runtime needs them) */
  var T = {
    en: { open: 'OPEN', opens: 'Opens {t}', closed: 'Closed now', solo: '1인 OK', soloTag: 'Solo OK',
          notice: 'CLOSED \u00b7 NOTICE',
          photo: 'Photo spot', night: 'Night OK', rain: 'Rain proof',
          route: 'Make tonight\'s route', savedOne: '{n} saved', savedMany: '{n} saved',
          title: 'Tonight\'s route', naver: 'Naver Map', copy: 'Copy share link', copied: 'Link copied',
          nearby: 'Open in the map list', empty: 'Tap the heart on a place and it lands here.',
          nav: 'Opens a Naver Map search result — start walking directions with the Directions button inside the Naver Map app.',
          openN: '{n} of 109', soloN: '{n} solo-friendly', all: 'All 109 places' },
    ja: { open: '営業中', opens: '{t} 開店', closed: '営業時間外', soloTag: 'お一人様OK',
          notice: '休み・告知',
          photo: 'フォトスポット', night: '夜も安心', rain: '雨でもOK',
          route: '今夜のルートを作る', savedOne: '{n}件保存', savedMany: '{n}件保存',
          title: '今夜のルート', naver: 'Naverマップ', copy: '共有リンクをコピー', copied: 'リンクをコピーしました',
          nearby: '地図リストで開く', empty: '行きたい場所のハートを押すと、ここに集まります。',
          nav: 'Naverマップの検索結果が開きます。実際の経路案内はNaverマップアプリの「ルート」から開始してください。',
          openN: '109か所中 {n}', soloN: 'お一人様OK {n}か所', all: '109か所すべて' },
    tw: { open: '營業中', opens: '{t} 開始營業', closed: '目前休息', soloTag: '一人也可',
          notice: '休息・公告',
          photo: '拍照點', night: '晚上安心', rain: '雨天可',
          route: '排今晚的路線', savedOne: '已存 {n} 處', savedMany: '已存 {n} 處',
          title: '今晚路線', naver: 'Naver 地圖', copy: '複製分享連結', copied: '已複製連結',
          nearby: '在地點列表開啟', empty: '按一下地點的愛心，就會集中在這裡。',
          nav: '開啟 Naver 地圖的搜尋結果；實際導航請在 Naver 地圖 App 按「路線」開始。',
          openN: '109 處中 {n} 處', soloN: '一人也可 {n} 處', all: '109 處全部' },
    cn: { open: '营业中', opens: '{t} 开门', closed: '现在休息', soloTag: '一人也能吃',
          notice: '休息・公告',
          photo: '拍照点', night: '晚上安心', rain: '雨天可',
          route: '排今晚的路线', savedOne: '已存 {n} 处', savedMany: '已存 {n} 处',
          title: '今晚路线', naver: 'Naver 地图', copy: '复制分享链接', copied: '已复制链接',
          nearby: '在地点列表打开', empty: '点一下地点的爱心，就会集中到这里。',
          nav: '打开 Naver 地图的搜索结果；实际导航请在 Naver 地图 App 点「路线」开始。',
          openN: '109 处中 {n} 处', soloN: '一人也能吃 {n} 处', all: '109 处全部' },
    es: { open: 'ABIERTO', opens: 'Abre {t}', closed: 'Cerrado ahora', soloTag: 'Para uno',
          notice: 'CERRADO · AVISO',
          photo: 'Para fotos', night: 'De noche también', rain: 'A prueba de lluvia',
          route: 'Armar la ruta de esta noche', savedOne: '{n} guardado', savedMany: '{n} guardados',
          title: 'Ruta de esta noche', naver: 'Naver Map', copy: 'Copiar enlace', copied: 'Enlace copiado',
          nearby: 'Abrir en la lista del mapa', empty: 'Toca el corazón de un lugar y aparecerá aquí.',
          nav: 'Abre un resultado de búsqueda de Naver Map; para caminar, inicia la ruta con el botón «Ruta» dentro de la app Naver Map.',
          openN: '{n} de 109', soloN: '{n} para uno', all: 'Los 109 lugares' }
  };
  var t = T[LG] || T.en;

  var SPOT = {};          /* no -> data row */
  var ready = false;
  var cards = [];
  var pendingRoute = null;
  var soloOnly = get(SOLO_KEY, false) === true;

  /* ---------- 1 · live open state ---------- */
  function paintOpen() {
    if (!ready) return;
    var now = seoulNow(), open = 0, openInFeed = 0, solo = 0;
    cards.forEach(function (c) {
      var no = Number(c.getAttribute('data-no'));
      var s = SPOT[no];
      var badge = c.querySelector('.p2-st');
      var st = stateOf(s, now);
      c.setAttribute('data-open', st.st === 'open' ? '1' : '0');
      if (s && s.solo) solo++;
      if (st.st === 'open') { openInFeed++; }
      if (!badge) return;
      if (st.st === 'closed' && st.notice) {
        badge.setAttribute('data-st', 'closed');
        badge.textContent = t.notice;
        return;
      }
      if (st.st === 'open') {
        badge.setAttribute('data-st', 'open');
        badge.textContent = '● ' + t.open;
      } else if (st.st === 'opens') {
        badge.setAttribute('data-st', 'opens');
        badge.textContent = t.opens.replace('{t}', hhmm(st.at));
      } else if (st.st === 'closed') {
        badge.setAttribute('data-st', 'closed');
        badge.textContent = t.closed;
      } else {
        badge.removeAttribute('data-st');
        badge.textContent = '';
      }
    });
    Object.keys(SPOT).forEach(function (k) {
      if (stateOf(SPOT[k], now).st === 'open') open++;
    });
    var h1 = document.querySelector('[data-p2-h1]');
    if (h1) {
      var tpl = h1.getAttribute('data-p2-h1tpl') || h1.textContent;
      h1.innerHTML = tpl.replace('{n}', '<em>' + open + '</em>');
    }
    var tile = document.querySelector('[data-p2-opentile]');
    if (tile) tile.textContent = t.openN.replace('{n}', String(open));
    var sub = document.querySelector('[data-p2-soloN]');
    if (sub) sub.textContent = t.soloN.replace('{n}', String(solo));
    /* 2026-12-15 — the "open now" count states its basis: the clock it was read at.
       Without the time the badge reads as a shop's own sign, not our arithmetic. */
    var ck = document.querySelector('[data-p2-clock]');
    if (ck) ck.textContent = ('0' + Math.floor(now.mins / 60)).slice(-2) + ':' + ('0' + (now.mins % 60)).slice(-2);
    /* 2026-12-15 — the sentence is whole without JS ("Times are Seoul time.") and the
       read-at clock is hidden until there is a real time to put in it; the static page
       used to show "at — Seoul time" beside its own open-now count. */
    var ckw = document.querySelector('[data-p2-clockwrap]');
    if (ckw) ckw.hidden = false;
    var dt = document.querySelector('[data-p2-date]');
    if (dt) {
      try {
        var loc = LG === 'tw' ? 'zh-Hant' : (LG === 'cn' ? 'zh-Hans' : LG);
        var p = new Intl.DateTimeFormat(loc === 'zh-Hant' || loc === 'zh-Hans' ? 'zh-Hans' : loc, {
          timeZone: 'Asia/Seoul', weekday: 'short', month: 'short', day: 'numeric'
        }).formatToParts(now.date).reduce(function (o, x) { o[x.type] = x.value; return o; }, {});
        dt.textContent = (LG === 'en' || LG === 'es')
          ? (p.weekday + ' ' + p.day + ' ' + p.month).toUpperCase()
          : new Intl.DateTimeFormat(loc, { timeZone: 'Asia/Seoul', month: 'numeric', day: 'numeric', weekday: 'short' }).format(now.date);
      } catch (e) {}
    }
    paintSolo();
    /* open places come first: the head says "open now", so the first card a
       thumb lands on is one that is actually open (order inside each group is
       the editorial one the page shipped with) */
    if (!paintOpen.done) {
      paintOpen.done = true;
      var grid = document.querySelector('.ktb-feed-grid');
      if (grid) {
        cards.slice().sort(function (a, b) {
          return (b.getAttribute('data-open') === '1' ? 1 : 0) - (a.getAttribute('data-open') === '1' ? 1 : 0);
        }).forEach(function (c) { grid.appendChild(c); });
      }
    }
  }

  /* ---------- 2 · 혼밥 OK ---------- */
  function paintSolo() {
    var sw = document.querySelector('[data-p2-solo]');
    if (sw) sw.setAttribute('aria-checked', soloOnly ? 'true' : 'false');
    cards.forEach(function (c) {
      var on = !soloOnly || c.getAttribute('data-solo') === '1';
      c.classList.toggle('p2-off', !on);
    });
    var note = document.querySelector('[data-p2-solonote]');
    if (note) note.hidden = !soloOnly;
  }

  /* ---------- 3 · saved → tonight's route ---------- */
  function saved() { return favs(); }

  function paintSaved() {
    var n = saved().length;
    Array.prototype.forEach.call(document.querySelectorAll('[data-p2-savedn]'), function (e) {
      e.textContent = String(n);
    });
    var bar = document.getElementById('p2-routebar');
    if (bar) bar.hidden = n === 0;
    body.classList.toggle('p2-saved', n > 0);
    var chip = document.getElementById('ktbSavedChip');
    if (chip) {
      chip.classList.toggle('has', n > 0);
      var kb = chip.querySelector('.kb-n');
      if (kb) kb.textContent = String(n);
    }
  }

  function stopRow(no, idx) {
    var s = SPOT[no] || {};
    var li = document.createElement('li');
    var name = s[LG] || s.en || ('#' + no);
    var area = s.area || '';
    li.innerHTML =
      '<span class="p2-stop-n">' + (idx + 1) + '</span>' +
      '<span class="p2-stop-b"><b></b><span></span></span>' +
      (s.naver ? '<a class="p2-stop-a" target="_blank" rel="noopener sponsored"></a>' : '');
    li.querySelector('.p2-stop-b b').textContent = name;
    li.querySelector('.p2-stop-b span').textContent = area;
    var a = li.querySelector('.p2-stop-a');
    if (a) {
      a.href = s.naver;
      a.textContent = t.naver + ' ↗';
      a.setAttribute('aria-label', name + ' — ' + t.naver);
    }
    return li;
  }

  function openSheet(list, shared) {
    var sheet = document.getElementById('p2-sheet');
    var ol = sheet && sheet.querySelector('[data-p2-stops]');
    if (!sheet || !ol) return;
    ol.innerHTML = '';
    var nums = list.filter(function (n) { return SPOT[n]; });
    if (!nums.length) {
      var p = document.createElement('p');
      p.className = 'p2-sheet-empty';
      p.textContent = t.empty;
      ol.appendChild(p);
    } else {
      nums.forEach(function (no, i) { ol.appendChild(stopRow(no, i)); });
    }
    var note = sheet.querySelector('.p2-nav-note');
    if (note) note.textContent = t.nav;
    var h = sheet.querySelector('.p2-sheet-hd h2');
    if (h) h.textContent = shared ? (t.title + ' · ' + nums.length) : t.title;
    var copy = sheet.querySelector('[data-p2-share]');
    if (copy) copy.textContent = t.copy;
    /* Live companion link (2026-12-31): the saved numbers go into /route/?s=… so
       the link reloads today's closures and notices each time it opens. */
    var live = sheet.querySelector('[data-p2-live]');
    if (live) live.href = '/route/?s=' + nums.join(',');
    var nb = sheet.querySelector('[data-p2-nearby]');
    if (nb) nb.textContent = t.nearby;
    sheet.hidden = false;
    body.classList.add('p2-sheet-open');
    var x = sheet.querySelector('[data-p2-close]');
    if (x) x.focus({ preventScroll: true });
  }

  function closeSheet() {
    var sheet = document.getElementById('p2-sheet');
    if (sheet) sheet.hidden = true;
    body.classList.remove('p2-sheet-open');
  }

  function toast(msg) {
    var el = document.querySelector('.p2-toast');
    if (!el) {
      el = document.createElement('div');
      el.className = 'p2-toast';
      el.setAttribute('role', 'status');
      el.setAttribute('aria-live', 'polite');
      body.appendChild(el);
    }
    el.textContent = msg;
    el.classList.add('show');
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { el.classList.remove('show'); }, 2600);
  }

  function shareUrl(nums) {
    var u = location.origin + location.pathname.replace(/index\.html$/, '');
    return u + '?route=' + nums.join(',') + '#p2-route';
  }

  function share(nums) {
    var url = shareUrl(nums);
    var data = { title: t.title, text: t.title + ' — Korea Travel Bible', url: url };
    if (navigator.share) {
      navigator.share(data).catch(function () { copy(url); });
      return;
    }
    copy(url);
  }

  function copy(url) {
    function done() { toast(t.copied); }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(url).then(done, function () { legacyCopy(url, done); });
      return;
    }
    legacyCopy(url, done);
  }
  function legacyCopy(url, done) {
    var i = document.createElement('textarea');
    i.value = url;
    i.setAttribute('readonly', '');
    i.style.cssText = 'position:fixed;top:-1000px;left:0;opacity:0';
    body.appendChild(i);
    i.select();
    try { document.execCommand('copy'); done(); } catch (e) {}
    body.removeChild(i);
  }

  /* ---------- wiring ---------- */
  function wire() {
    var sw = document.querySelector('[data-p2-solo]');
    if (sw) {
      sw.addEventListener('click', function () {
        soloOnly = !soloOnly;
        set(SOLO_KEY, soloOnly);
        paintSolo();
      });
    }
    var tileOpen = document.querySelector('[data-p2-open-tile]');
    if (tileOpen) {
      tileOpen.addEventListener('click', function (e) {
        var feed = document.querySelector('.ktb-feed');
        if (!feed) return;
        e.preventDefault();
        feed.scrollIntoView({ block: 'start', behavior: 'smooth' });
      });
    }
    var bar = document.getElementById('p2-routebar');
    if (bar) {
      bar.addEventListener('click', function (e) {
        if (e.target.closest('[data-p2-route]')) { openSheet(saved(), false); }
      });
    }
    var heart = document.getElementById('p2-savedbtn');
    if (heart) {
      heart.addEventListener('click', function (e) {
        e.preventDefault();
        var n = saved();
        if (n.length) openSheet(n, false);
        else { var f = document.querySelector('.ktb-feed'); if (f) f.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
      });
    }
    var sheet = document.getElementById('p2-sheet');
    if (sheet) {
      sheet.addEventListener('click', function (e) {
        if (e.target === sheet || e.target.closest('[data-p2-close]')) { closeSheet(); return; }
        if (e.target.closest('[data-p2-share]')) {
          var shared = new URLSearchParams(location.search).get('route');
          share(shared ? shared.split(',').map(Number) : saved());
        }
      });
    }
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') closeSheet();
    });
    /* every heart click updates the bar: the feed script owns the write, this
       only re-reads the one key after it has run */
    document.addEventListener('click', function (e) {
      if (e.target.closest('.ktb-fsave')) setTimeout(paintSaved, 0);
    }, true);
    window.addEventListener('storage', function (e) { if (e.key === FAV) paintSaved(); });
    window.addEventListener('pageshow', paintSaved);
    /* a link with ?route=… opens the shared list without touching the phone's own saves */
    var param = new URLSearchParams(location.search).get('route');
    if (param) {
      pendingRoute = param.split(',').map(Number).filter(function (n) { return !isNaN(n); });
    }
  }

  /* ---------- boot ---------- */
  /* one card per place, whatever the page shipped: the pre-P2 feed listed
     Euljiro twice (해피 QA 2026-12-14 P2-HOME-DUP), so a repeat is dropped here
     as well as in the build — the first card of that place stays, later twins
     leave the grid, and the saved/route counts never double. */
  function dedupe() {
    var seen = {}, drop = 0;
    Array.prototype.slice.call(document.querySelectorAll('.ktb-fcard[data-no]')).forEach(function (c) {
      var no = c.getAttribute('data-no');
      if (seen[no]) { c.parentNode.removeChild(c); drop++; return; }
      seen[no] = 1;
    });
    return drop;
  }

  function boot() {
    dedupe();
    cards = Array.prototype.slice.call(document.querySelectorAll('.ktb-fcard[data-no]'));
    paintSaved();
    paintSolo();
    wire();
    fetch(DATA, { credentials: 'same-origin' })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (j) {
        if (!j || !j.spots) return;
        j.spots.forEach(function (s) { SPOT[s.no] = s; });
        ready = true;
        paintOpen();
        if (pendingRoute && pendingRoute.length) openSheet(pendingRoute, true);
      })
      .catch(function () {});
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
