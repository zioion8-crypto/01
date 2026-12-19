/* KTB saved-place change alerts (B2, 2026-12-19).
   Local only: no account, no push, no location. Compares today's
   /hub/data/spot-status.json against the last status this browser saw for
   each saved place (ktbhub.favs.v1). Only real transitions alert:
   open->closed_today, open->notice, closed_today->open, notice->open.
   unknown and verified-date refreshes never alert. A spot-status snapshot
   whose meta.updated is not today (KST) never alerts either, so a stale
   deploy cannot announce yesterday's changes as today's. Snapshots older
   than 48h hide the UI. The chatbot badge is NOT touched (separate meaning). */
(function () {
  'use strict';
  if (window.KTBSavedAlerts) return;
  var FAV = 'ktbhub.favs.v1', SNAP = 'ktb.saved.snapshot.v1', SEEN = 'ktb.saved.alertSeen.v1';
  var TRANS = { 'open>closed_today': 'open_to_closed', 'open>notice': 'open_to_notice',
                'closed_today>open': 'closed_to_open', 'notice>open': 'notice_to_open' };
  var T = {
    en: { closed: 'is closed today', notice: 'has a notice today', reopened: 'is open again today',
          alt: 'Open instead', dismiss: 'Dismiss', changed: 'saved place(s) changed today',
          chipClosed: 'Closed today', chipNotice: 'Notice', chipOpen: 'Open again' },
    ja: { closed: 'は今日休みです', notice: 'に今日のお知らせがあります', reopened: 'は今日また開いています',
          alt: '代わりに開いている場所', dismiss: '閉じる', changed: '件の保存場所に今日の変更',
          chipClosed: '今日休み', chipNotice: 'お知らせ', chipOpen: '再開' },
    tw: { closed: '今天休息', notice: '今天有公告', reopened: '今天重新開放',
          alt: '改去這裡（今天有開）', dismiss: '關閉', changed: '個收藏地點今天有變化',
          chipClosed: '今天休息', chipNotice: '公告', chipOpen: '重新開放' },
    cn: { closed: '今天休息', notice: '今天有公告', reopened: '今天重新开放',
          alt: '改去这里（今天开门）', dismiss: '关闭', changed: '个收藏地点今天有变化',
          chipClosed: '今天休息', chipNotice: '公告', chipOpen: '重新开放' },
    es: { closed: 'cierra hoy', notice: 'tiene un aviso hoy', reopened: 'abre de nuevo hoy',
          alt: 'Abierto en su lugar', dismiss: 'Cerrar', changed: 'lugar(es) guardado(s) cambiaron hoy',
          chipClosed: 'Cerrado hoy', chipNotice: 'Aviso', chipOpen: 'Abre de nuevo' }
  };
  function lang() {
    var h = location.hostname || '', p = location.pathname;
    if (h.indexOf('cn.') === 0) return 'cn';
    var m = p.match(/^\/(ja|tw|cn|es)\//); return m ? m[1] : 'en';
  }
  var L = lang(), tx = T[L] || T.en;
  function get(k, d) { try { var v = JSON.parse(localStorage.getItem(k) || 'null'); return v == null ? d : v; } catch (e) { return d; } }
  function set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function favs() { var a = get(FAV, []); return Array.isArray(a) ? a.map(Number).filter(Boolean) : []; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) {
    return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function track(name, p) {
    if (/[?&]qa=1/.test(location.search)) return;
    try { if (typeof window.gtag === 'function') window.gtag('event', name, p || {});
      else { window.dataLayer = window.dataLayer || []; window.dataLayer.push(Object.assign({ event: name }, p || {})); } } catch (e) {}
  }
  function todayKST() {
    return new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Seoul' }).format(new Date());
  }
  function nearbyHref(no) {
    var base = L === 'en' ? '/hub/nearby/' : '/hub/nearby/' + L + '/';
    return base + '#spot-' + no;
  }
  function nameOf(e) { return (e && e.name && (e.name[L] || e.name.en)) || ''; }

  var state = { changes: [], spots: {}, updated: '' };

  function alternative(entry, exclude) {
    var best = null;
    Object.keys(state.spots).forEach(function (k) {
      var e = state.spots[k], no = Number(k);
      if (no === exclude || e.status !== 'open') return;
      var score = (e.grp === entry.grp ? 2 : 0) + (e.city === entry.city ? 1 : 0);
      if (score && (!best || score > best.score)) best = { no: no, e: e, score: score };
    });
    return best;
  }

  function acknowledge() {
    var snap = get(SNAP, {}), today = todayKST();
    state.changes.forEach(function (c) { snap[c.no] = { status: c.to, seen: today }; });
    set(SNAP, snap);
    var seen = get(SEEN, {});
    if (seen.date !== today) seen = { date: today, ids: [] };
    state.changes.forEach(function (c) {
      var id = c.no + ':' + c.to + ':' + state.updated;
      if (seen.ids.indexOf(id) < 0) seen.ids.push(id);
    });
    set(SEEN, seen);
  }

  function renderStrip() {
    if (!state.changes.length) return;
    if (document.getElementById('ktb-saved-strip')) return;
    var anchor = document.getElementById('ktb-ext-trending') ||
                 document.querySelector('.ktb-feed');
    if (!anchor || !anchor.parentNode) return;
    var c = state.changes[0], e = state.spots[c.no] || {};
    var verb = c.to === 'closed_today' ? tx.closed : (c.to === 'notice' ? tx.notice : tx.reopened);
    var alt = c.to === 'closed_today' ? alternative(e, c.no) : null;
    var more = state.changes.length > 1 ? ' (+' + (state.changes.length - 1) + ')' : '';
    var div = document.createElement('div');
    div.id = 'ktb-saved-strip'; div.setAttribute('role', 'status');
    div.style.cssText = 'max-width:1100px;margin:14px auto 0;padding:0 16px;box-sizing:border-box';
    div.innerHTML = '<div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap;' +
      'border:1px solid #f0c9b8;background:#fff7f2;border-radius:14px;padding:10px 14px;' +
      'font-size:14px;line-height:1.45;color:#2e2a26">' +
      '<a href="' + nearbyHref(c.no) + '" data-saved-change="' + c.no + '" ' +
      'style="color:inherit;text-decoration:none;min-height:44px;display:flex;align-items:center">' +
      '<b>' + esc(nameOf(e)) + '</b>&nbsp;' + esc(verb) + more + '</a>' +
      (alt ? '<a href="' + nearbyHref(alt.no) + '" data-saved-alt="' + alt.no + '" ' +
        'style="min-height:44px;display:flex;align-items:center;color:#d93b28;font-weight:600">' +
        esc(tx.alt) + ': ' + esc(nameOf(alt.e)) + '</a>' : '') +
      '<button type="button" data-saved-dismiss aria-label="' + esc(tx.dismiss) + '" ' +
      'style="margin-left:auto;min-width:44px;min-height:44px;border:0;background:none;font-size:16px;cursor:pointer">✕</button></div>';
    anchor.parentNode.insertBefore(div, anchor);
    try {
      if (!sessionStorage.getItem('ktb.saved.imp')) {
        sessionStorage.setItem('ktb.saved.imp', '1');
        track('saved_change_impression', { lang: L, change_count: state.changes.length,
          transition: TRANS[c.from + '>' + c.to] || '' });
      }
    } catch (e2) {}
    div.querySelector('[data-saved-change]').addEventListener('click', function () {
      track('saved_change_click', { spot_no: c.no, transition: TRANS[c.from + '>' + c.to] || '',
        placement: 'home_strip', has_alternative: alt ? 'yes' : 'no' });
      acknowledge();
    });
    var altEl = div.querySelector('[data-saved-alt]');
    if (altEl) altEl.addEventListener('click', function () {
      track('saved_change_click', { spot_no: alt.no, transition: TRANS[c.from + '>' + c.to] || '',
        placement: 'home_strip_alt', has_alternative: 'yes' });
      acknowledge();
    });
    div.querySelector('[data-saved-dismiss]').addEventListener('click', function () {
      track('saved_change_dismiss', { lang: L, change_count: state.changes.length });
      acknowledge(); div.remove();
    });
  }

  function renderNearby() {
    var btn = document.getElementById('btnSaved');
    if (btn && state.changes.length && !btn.querySelector('.ktb-saved-badge')) {
      var b = document.createElement('span');
      b.className = 'ktb-saved-badge'; b.textContent = ' · ' + state.changes.length + ' ' + tx.changed;
      btn.appendChild(b);
    }
    state.changes.forEach(function (c) {
      document.querySelectorAll('.spot[data-no="' + c.no + '"]').forEach(function (card) {
        if (card.querySelector('.ktb-saved-chip')) return;
        var chip = document.createElement('span');
        chip.className = 'ktb-saved-chip';
        chip.textContent = c.to === 'closed_today' ? tx.chipClosed
          : (c.to === 'notice' ? tx.chipNotice : tx.chipOpen);
        chip.style.cssText = 'display:inline-block;margin:6px 0;padding:2px 8px;border-radius:999px;' +
          'background:#ffe9e1;color:#d93b28;font-size:12px;font-weight:700';
        var body = card.querySelector('.ds-card-body') || card;
        body.insertBefore(chip, body.firstChild);
      });
    });
  }

  function savedReturn(snap) {
    var f = favs(); if (!f.length) return;
    try {
      if (sessionStorage.getItem('ktb.saved.ret')) return;
      sessionStorage.setItem('ktb.saved.ret', '1');
    } catch (e) { return; }
    var earliest = null;
    f.forEach(function (no) { var s = snap[no]; if (s && s.seen && (!earliest || s.seen < earliest)) earliest = s.seen; });
    var days = earliest ? Math.max(0, Math.round((Date.parse(todayKST()) - Date.parse(earliest)) / 864e5)) : 0;
    var bucket = days === 0 ? '0' : days === 1 ? '1' : days <= 3 ? '2-3' : days <= 7 ? '4-7' : '8+';
    track('saved_return', { lang: L, days_since_save_bucket: bucket, saved_count: f.length });
  }

  function run(doc) {
    if (!doc || !doc.meta || !doc.spots) return;
    var updated = doc.meta.updated || '', today = todayKST();
    state.spots = doc.spots; state.updated = updated;
    if (updated !== today) { // not today's snapshot: suppress change alerts
      window.__ktbSavedChanges = [];
      return;
    }
    if (Date.now() - Date.parse(updated + 'T04:10:00+09:00') > 48 * 3600 * 1000) return; // stale: hide
    var snap = get(SNAP, {}), seen = get(SEEN, {});
    var seenIds = seen.date === today ? (seen.ids || []) : [];
    var changed = false;
    favs().forEach(function (no) {
      var e = doc.spots[String(no)]; if (!e || e.status === 'unknown') return;
      var prev = snap[no];
      if (!prev) { snap[no] = { status: e.status, seen: today }; changed = true; return; }
      var tr = TRANS[prev.status + '>' + e.status];
      if (tr && seenIds.indexOf(no + ':' + e.status + ':' + updated) < 0) {
        state.changes.push({ no: no, from: prev.status, to: e.status });
      } else if (prev.status !== e.status && !tr) {
        snap[no] = { status: e.status, seen: today }; changed = true;
      }
    });
    /* drop snapshots for places no longer saved */
    Object.keys(snap).forEach(function (k) {
      if (favs().indexOf(Number(k)) < 0) { delete snap[k]; changed = true; }
    });
    if (changed) set(SNAP, snap);
    window.__ktbSavedChanges = state.changes.map(function (c) { return c.no; });
    savedReturn(snap);
    renderStrip(); renderNearby();
    if (document.getElementById('btnSaved')) {
      new MutationObserver(function () { renderNearby(); })
        .observe(document.body, { childList: true, subtree: true });
    }
  }

  /* spot_save / spot_unsave from any save toggle (home feed, nearby, detail) */
  document.addEventListener('click', function (ev) {
    var btn = ev.target.closest && ev.target.closest('.ktb-fsave,.fav,[data-fav]');
    if (!btn) return;
    var no = Number(btn.getAttribute('data-no') || btn.getAttribute('data-fav'));
    if (!no) return;
    var before = favs().indexOf(no) >= 0;
    setTimeout(function () {
      var after = favs().indexOf(no) >= 0;
      if (before === after) return;
      var p = location.pathname;
      var placement = p.indexOf('/hub/nearby') === 0 ? 'nearby'
        : (document.querySelector('.ktb-feed') && btn.closest('.ktb-feed') ? 'home' : 'detail');
      track(after ? 'spot_save' : 'spot_unsave',
        { spot_no: no, lang: L, placement: placement, saved_count: favs().length });
      if (!after) { var snap = get(SNAP, {}); delete snap[no]; set(SNAP, snap); }
    }, 0);
  }, true);

  function init() {
    if (navigator.connection && navigator.connection.saveData) return;
    fetch('/hub/data/spot-status.json?d=' + todayKST())
      .then(function (r) { return r.json(); }).then(run).catch(function () {});
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else if (window.requestIdleCallback) requestIdleCallback(init, { timeout: 2000 });
  else setTimeout(init, 300);

  window.KTBSavedAlerts = { changes: function () { return state.changes.slice(); },
    _run: run, _transitions: TRANS };
})();
