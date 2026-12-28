/* Korea Travel Bible — landing bundle save (2026-12-28, chairman A안).
 * One tap saves today's OPEN places from the landing judgment into the
 * existing device list (ktbhub.favs.v1, same key as hearts/home/nearby).
 * Surfaces: open-today (en/ja/tw/es/cn) + /near/ area landing pages.
 * Closed / notice / unknown spots are excluded and the exclusion is stated.
 * No PII, no server write: list stays in localStorage. Undo restores the
 * exact previous list. Events: save_bundle_click / save_bundle_complete /
 * save_bundle_undo via window.ktbTrack (GA4 + first-party beacon);
 * save_spot definition is untouched so the save-rate series does not break. */
(function () {
  if (window.__ktbSaveBundle) return;
  var path = location.pathname;
  var isOpenToday = /\/open-today\/?$/.test(path);
  var isNear = /^(\/(ja|tw|es|cn))?\/near\//.test(path) || /^\/near\/?$/.test(path);
  if (!isOpenToday && !isNear) return;
  /* Holiday/closure landing pages are judgment pages for a future date;
     bundle-saving "today open" there would mislead. Skip them. */
  if (/-(christmas|new-years-day|seollal)\/?$/.test(path) || /-closed-(monday|tuesday|sunday)\/?$/.test(path)) return;
  window.__ktbSaveBundle = 1;

  var lang = location.hostname.indexOf('cn.') === 0 || /(^|\/)cn(\/|$)/.test(path) ? 'cn'
    : path.indexOf('/ja/') === 0 ? 'ja' : path.indexOf('/tw/') === 0 ? 'tw'
    : path.indexOf('/es/') === 0 ? 'es' : 'en';
  var surface = isOpenToday ? 'open_today' : 'near';
  var T = {
    en: { btn: 'Save {n} open today to my list', excl: '{c} closed · {n} notice · {u} not confirmed — excluded', done: 'Saved {n} places to my list.', undo: 'Undo', view: 'View my list', already: 'Already in your list', free: 'Free · saved on this device only' },
    ja: { btn: '今日営業中の{n}か所をマイリストに保存', excl: '休み{c}か所・告知{n}か所・未確認{u}か所は除外', done: '{n}か所をマイリストに保存しました。', undo: '取り消す', view: 'マイリストを見る', already: 'すでに保存済みです', free: '無料 · この端末にのみ保存' },
    tw: { btn: '把今天營業中的{n}處存到我的清單', excl: '休息{c}處・公告{n}處・未確認{u}處已排除', done: '已把{n}處存到我的清單。', undo: '復原', view: '查看我的清單', already: '已在你的清單中', free: '免費 · 只存在這台裝置' },
    es: { btn: 'Guardar {n} lugares abiertos hoy en mi lista', excl: '{c} cerrados · {n} avisos · {u} sin confirmar — excluidos', done: 'Guardados {n} lugares en mi lista.', undo: 'Deshacer', view: 'Ver mi lista', already: 'Ya está en tu lista', free: 'Gratis · solo en este dispositivo' },
    cn: { btn: '把今天营业中的{n}处存到我的清单', excl: '休息{c}处・公告{n}处・未确认{u}处已排除', done: '已把{n}处存到我的清单。', undo: '撤销', view: '查看我的清单', already: '已在你的清单中', free: '免费 · 只存在这台设备' }
  }[lang];
  var FAV = 'ktbhub.favs.v1';
  function favs() { try { var a = JSON.parse(localStorage.getItem(FAV) || '[]'); return Array.isArray(a) ? a.map(Number).filter(function (n) { return n > 0; }) : []; } catch (e) { return []; } }
  function track(name, p) { try { if (window.ktbTrack) window.ktbTrack(name, p || {}); } catch (e) {} }
  function fill(s, o) { return s.replace(/\{(\w)\}/g, function (_, k) { return o[k]; }); }

  function pageSpotNos() {
    var seen = {}, out = [];
    var els = document.querySelectorAll('[data-save-no]');
    for (var i = 0; i < els.length; i++) {
      var n = parseInt(els[i].getAttribute('data-save-no'), 10);
      if (n > 0 && !seen[n]) { seen[n] = 1; out.push(n); }
    }
    return out;
  }

  function render(openNos, closedN, noticeN, unknownN) {
    if (!openNos.length) return;
    var host = document.querySelector('h1');
    if (!host || !host.parentNode) return;
    var box = document.createElement('div');
    box.className = 'ktb-save-bundle';
    box.setAttribute('data-clarity-mask', 'true');
    box.style.cssText = 'margin:14px 0;padding:14px;border:1px solid #f0c9bd;border-radius:14px;background:#fff7f3';
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.style.cssText = 'display:block;width:100%;min-height:48px;border:0;border-radius:12px;background:#ff6b4a;color:#fff;font-size:16px;font-weight:700;cursor:pointer;padding:12px';
    var note = document.createElement('p');
    note.style.cssText = 'margin:8px 2px 0;font-size:13px;color:#6b5a52';
    var cur = favs();
    var fresh = openNos.filter(function (n) { return cur.indexOf(n) < 0; });
    btn.textContent = fresh.length ? fill(T.btn, { n: openNos.length }) : T.already;
    btn.disabled = !fresh.length;
    if (!fresh.length) btn.style.opacity = '.55';
    note.textContent = fill(T.excl, { c: closedN, n: noticeN, u: unknownN }) + ' · ' + T.free;
    box.appendChild(btn); box.appendChild(note);
    host.parentNode.insertBefore(box, host.nextSibling);

    btn.addEventListener('click', function () {
      track('save_bundle_click', { surface: surface, bundle_size: openNos.length });
      var before = favs();
      var added = openNos.filter(function (n) { return before.indexOf(n) < 0; });
      var after = before.concat(added);
      try { localStorage.setItem(FAV, JSON.stringify(after)); } catch (e) {}
      track('save_bundle_complete', { surface: surface, bundle_size: openNos.length, added_count: added.length });
      box.innerHTML = '';
      var msg = document.createElement('p');
      msg.style.cssText = 'margin:0 0 10px;font-size:15px;font-weight:700;color:#3d2c25';
      msg.textContent = fill(T.done, { n: added.length });
      var view = document.createElement('a');
      /* The saved list lives at /hub/nearby/ (en) and /hub/nearby/{ja,tw,es,cn}/;
         ?saved=1 is what nearby.js reads to show only the saved places (2026-12-28). */
      view.href = (lang === 'en' ? '/hub/nearby/' : '/hub/nearby/' + lang + '/') + '?saved=1';
      view.textContent = T.view;
      view.style.cssText = 'display:inline-block;margin-right:10px;padding:10px 16px;border-radius:10px;background:#ff6b4a;color:#fff;font-weight:700;text-decoration:none';
      var undo = document.createElement('button');
      undo.type = 'button'; undo.textContent = T.undo;
      undo.style.cssText = 'padding:10px 16px;border-radius:10px;border:1px solid #d8c4bb;background:#fff;font-weight:700;cursor:pointer';
      undo.addEventListener('click', function () {
        try { localStorage.setItem(FAV, JSON.stringify(before)); } catch (e) {}
        track('save_bundle_undo', { surface: surface, bundle_size: openNos.length });
        box.innerHTML = '';
        var p = document.createElement('p');
        p.style.cssText = 'margin:0;font-size:14px;color:#6b5a52';
        p.textContent = T.undo + ' ✓';
        box.appendChild(p);
      });
      box.appendChild(msg); box.appendChild(view); box.appendChild(undo);
    });
  }

  function start() {
    fetch('/hub/data/spot-status.json', { credentials: 'same-origin' })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (data) {
        if (!data || !data.spots) return;
        var scope = isOpenToday ? null : pageSpotNos();
        if (scope && !scope.length) return;
        var open = [], closed = 0, notice = 0, unknown = 0;
        var nos = scope || Object.keys(data.spots).map(Number);
        nos.forEach(function (n) {
          var s = data.spots[String(n)];
          if (!s) { unknown++; return; }
          if (s.status === 'open') open.push(n);
          else if (s.status === 'unknown') unknown++;
          else if (s.status === 'notice') notice++; /* excluded from the bundle, but never counted as closed */
          else closed++; /* closed_today: excluded, never shown as open */
        });
        render(open, closed, notice, unknown);
      })
      .catch(function () { /* fail silent: judgment page must never break */ });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
