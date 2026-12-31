/* Korea Travel Bible — fact-type 1-tap pilot (2026-12-31; 1332·1336·1337·1338).
 * Mount:  <div data-ktb-fact-vote="alerts-today"></div>  on /alerts/ x4
 *         <div data-ktb-fact-vote="open-today"></div>    on /open-today/ x4
 * Endpoint: GET/POST /__ktb/report on the ktb-measure Worker (same route as the
 * 841 place-report pilot, extended with fact votes; see _measure-worker/worker.js).
 * Rule: the server sends NO numbers while the 48 h total is below 5 (never 0/0);
 * a voter only sees a thank-you line until the sample passes 5.
 * No login, no free text, no cookies. The tap is remembered in localStorage only
 * to stop a second tap in this browser; the server also keeps one vote per
 * rotating daily hash. */
(function () {
  'use strict';
  /* ?qa=1 — a test load must never send a vote or lock this browser. */
  var QA = /[?&]qa=1(?:&|$)/.test(location.search);
  var L = {
    en: {
      alert: "Today's alert — did it match what you saw?",
      table: 'Open-status table — did it match what you saw at the place?',
      match: 'Matched', diff: 'Different',
      thanks: 'Thanks — your tap helps the next traveler.',
      fail: 'Could not send your tap — please try again.',
      counts: function (m, d) { return 'Last 48 h: matched ' + m + ' · different ' + d; },
      note: 'Anonymous one tap · no login · counts appear once 5 answers arrive in 48 h.'
    },
    ja: {
      alert: '本日の情報は、実際に見た状況と合っていましたか？',
      table: '営業状況の表は、実際に現地で見た状況と合っていましたか？',
      match: '合っていた', diff: '違っていた',
      thanks: 'ありがとうございます — 次の旅行者の助けになります。',
      fail: '送信できませんでした。もう一度お試しください。',
      counts: function (m, d) { return '直近48時間：合っていた ' + m + '・違っていた ' + d; },
      note: '匿名ワンタップ・ログイン不要・48時間に5票以上で件数を表示。'
    },
    tw: {
      alert: '今天這則資訊和你實際看到的一致嗎？',
      table: '營業狀態表和你實際在現場看到的一致嗎？',
      match: '一致', diff: '不一致',
      thanks: '謝謝 — 你的點擊能幫助下一位旅客。',
      fail: '傳送失敗，請再試一次。',
      counts: function (m, d) { return '近 48 小時：一致 ' + m + '・不一致 ' + d; },
      note: '匿名一鍵・免登入・48 小時內滿 5 票才顯示件數。'
    },
    es: {
      alert: '¿La información de hoy coincide con lo que viste?',
      table: '¿La tabla de apertura coincide con lo que viste en el lugar?',
      match: 'Coincide', diff: 'No coincide',
      thanks: 'Gracias — tu toque ayuda al próximo viajero.',
      fail: 'No se pudo enviar — inténtalo de nuevo.',
      counts: function (m, d) { return 'Últimas 48 h: coincide ' + m + ' · no coincide ' + d; },
      note: 'Un toque anónimo · sin inicio de sesión · el conteo aparece con 5 respuestas en 48 h.'
    }
  };
  function lang() {
    var h = (document.documentElement.lang || '').toLowerCase();
    if (h.indexOf('ja') === 0) return 'ja';
    if (h.indexOf('zh-hant') === 0 || h === 'zh-tw') return 'tw';
    if (h.indexOf('es') === 0) return 'es';
    var p = location.pathname;
    if (p.indexOf('/ja/') === 0) return 'ja';
    if (p.indexOf('/tw/') === 0) return 'tw';
    if (p.indexOf('/es/') === 0) return 'es';
    return 'en';
  }
  function kstToday() {
    var k = new Date(Date.now() + 9 * 3600 * 1000);
    var p = function (n) { return String(n).padStart(2, '0'); };
    return k.getUTCFullYear() + '-' + p(k.getUTCMonth() + 1) + '-' + p(k.getUTCDate());
  }
  function endpoint() {
    var h = location.hostname;
    return (h === 'koreatravelbible.com' || h === 'www.koreatravelbible.com')
      ? '/__ktb/report' : 'https://koreatravelbible.com/__ktb/report';
  }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function render(host) {
    var topic = host.getAttribute('data-ktb-fact-vote');
    if (topic !== 'alerts-today' && topic !== 'open-today') return;
    if (host.querySelector('[data-ktb-fv]')) return;
    var t = L[lang()] || L.en;
    var q = topic === 'alerts-today' ? t.alert : t.table;
    var key = 'ktb-fact-vote-v1:' + topic + ':' + kstToday();
    var voted = null;
    try { voted = localStorage.getItem(key); } catch (e) {}
    var wrap = document.createElement('section');
    wrap.setAttribute('data-ktb-fv', topic);
    wrap.setAttribute('aria-label', q);
    wrap.style.cssText = 'margin:14px 0;padding:12px 14px;border:1px solid #cfe3d6;border-radius:12px;background:#f6faf7;max-width:100%;box-sizing:border-box';
    wrap.innerHTML =
      '<p style="margin:0 0 8px;font-weight:700;font-size:14.5px;line-height:1.45">' + esc(q) + '</p>' +
      '<div role="group" aria-label="' + esc(q) + '" style="display:flex;gap:8px;flex-wrap:wrap">' +
      '<button type="button" data-fv="match" style="flex:1 1 40%;min-height:44px;border-radius:10px;border:1px solid #9cc3ab;background:#fff;color:#14563a;font-weight:700;font-size:14px;cursor:pointer">' + esc(t.match) + '</button>' +
      '<button type="button" data-fv="diff" style="flex:1 1 40%;min-height:44px;border-radius:10px;border:1px solid #e0b7a8;background:#fff;color:#8f2c1e;font-weight:700;font-size:14px;cursor:pointer">' + esc(t.diff) + '</button>' +
      '</div>' +
      '<p class="ktb-fv-status" role="status" aria-live="polite" style="margin:8px 0 0;font-size:12.8px;color:#4b4136"></p>' +
      '<p style="margin:4px 0 0;font-size:11.5px;color:#7a6a54">' + esc(t.note) + '</p>';
    host.innerHTML = '';
    host.appendChild(wrap);
    var status = wrap.querySelector('.ktb-fv-status');
    var btns = wrap.querySelectorAll('button[data-fv]');
    function lock() {
      btns.forEach(function (b) {
        b.disabled = true;
        b.style.opacity = '0.55';
        b.style.cursor = 'default';
      });
    }
    function unlock() {
      btns.forEach(function (b) {
        b.disabled = false;
        b.style.opacity = '';
        b.style.cursor = 'pointer';
      });
    }
    var sending = false;
    function showCounts(c) {
      if (!c || c.hidden !== false || typeof c.total !== 'number' || c.total < 5) return false;
      status.textContent = t.counts(c.match, c.diff);
      return true;
    }
    if (voted) { lock(); status.textContent = t.thanks; }
    else {
      fetch(endpoint() + '?topic=' + encodeURIComponent(topic), { cache: 'no-store' })
        .then(function (r) { return r.ok ? r.json() : null; })
        .then(function (c) { if (c) showCounts(c); })
        .catch(function () {});
    }
    wrap.addEventListener('click', function (ev) {
      var btn = ev.target.closest ? ev.target.closest('button[data-fv]') : null;
      if (!btn || voted || btn.disabled || sending) return;
      if (QA) return;
      var answer = btn.getAttribute('data-fv');
      /* 2026-12-31: lock and remember only after the server accepts the tap;
       * a failed POST restores the buttons so the vote is not lost. */
      sending = true;
      lock();
      fetch(endpoint(), {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ topic: topic, answer: answer, webdriver: navigator.webdriver ? 1 : 0 }),
        keepalive: true
      }).then(function (r) {
        if (!r.ok) throw new Error('HTTP ' + r.status);
        return r.json();
      }).then(function (c) {
        sending = false;
        voted = answer;
        try { localStorage.setItem(key, answer); } catch (e) {}
        status.textContent = t.thanks;
        if (c) showCounts(c);
      }).catch(function () {
        sending = false;
        unlock();
        status.textContent = t.fail;
      });
    });
  }
  function scan() {
    document.querySelectorAll('[data-ktb-fact-vote]').forEach(render);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', scan);
  else scan();
})();
