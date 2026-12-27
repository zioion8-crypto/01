/* Anonymous one-tap field report pilot (841 §4, 2026-12-27).
 * No name, no email, no free text, no login: three buttons and a date.
 * Active only 2026-12-31 00:00 - 2027-01-02 23:59 KST; outside that window
 * the widget renders nothing. Pilot places only. First-party script. */
(function () {
  'use strict';
  var PILOT = [14, 61, 67, 13, 66, 2, 10, 17, 9, 8];
  var REPORT_DATE = '2027-01-01';
  var L = {
    en: { q: 'Was it open on 1 Jan 2027?', open: 'Open', closed: 'Closed', different: 'Different',
          date: '1 Jan 2027 KST', thanks: 'Thanks — recorded. No name, no email.',
          fail: 'Could not record — try again later.',
          note: 'Anonymous one tap. Only the place, your tap and the date are stored.' },
    ja: { q: '2027年1月1日、開いていましたか？', open: '開いていた', closed: '閉まっていた', different: '違った',
          date: '2027年1月1日 KST', thanks: 'ありがとうございます — 記録しました。名前・メール不要です。',
          fail: '記録できませんでした — 後でもう一度お試しください。',
          note: '匿名ワンタップ。場所・タップ・日付だけを保存します。' },
    tw: { q: '2027年1月1日有開嗎？', open: '有開', closed: '沒開', different: '不一樣',
          date: '2027 年 1 月 1 日 KST', thanks: '謝謝 — 已記錄。不用姓名、不用信箱。',
          fail: '無法記錄 — 請稍後再試。',
          note: '匿名一鍵。只儲存地點、你的選擇與日期。' },
    cn: { q: '2027年1月1日开门了吗？', open: '开门', closed: '没开', different: '不一样',
          date: '2027 年 1 月 1 日 KST', thanks: '谢谢 — 已记录。不用姓名、不用邮箱。',
          fail: '无法记录 — 请稍后再试。',
          note: '匿名一键。只存储地点、你的选择与日期。' },
    es: { q: '¿Estaba abierto el 1 ene 2027?', open: 'Abierto', closed: 'Cerrado', different: 'Distinto',
          date: '1 ene 2027 KST', thanks: 'Gracias — registrado. Sin nombre ni correo.',
          fail: 'No se pudo registrar — inténtalo más tarde.',
          note: 'Un toque anónimo. Solo se guarda el lugar, tu toque y la fecha.' }
  };
  function lang() {
    var h = (document.documentElement.lang || '').toLowerCase();
    if (h.indexOf('ja') === 0) return 'ja';
    if (h.indexOf('zh-hant') === 0 || h === 'zh-tw') return 'tw';
    if (h.indexOf('zh') === 0) return 'cn';
    if (h.indexOf('es') === 0) return 'es';
    var p = location.pathname;
    if (p.indexOf('/ja/') >= 0) return 'ja';
    if (p.indexOf('/tw/') >= 0) return 'tw';
    if (p.indexOf('/es/') >= 0) return 'es';
    if (location.hostname.indexOf('cn.') === 0) return 'cn';
    return 'en';
  }
  function kstToday() {
    var k = new Date(Date.now() + 9 * 3600 * 1000);
    var p = function (n) { return String(n).padStart(2, '0'); };
    return k.getUTCFullYear() + '-' + p(k.getUTCMonth() + 1) + '-' + p(k.getUTCDate());
  }
  function active() {
    var t = kstToday();
    return t >= '2026-12-31' && t <= '2027-01-02';
  }
  function endpoint() {
    return location.hostname === 'koreatravelbible.com'
      ? '/__ktb/report' : 'https://koreatravelbible.com/__ktb/report';
  }
  function render(box, spot) {
    if (!active() || PILOT.indexOf(spot) < 0) return;
    if (box.querySelector('[data-ktb-report-widget]')) return;
    var t = L[lang()];
    var wrap = document.createElement('section');
    wrap.setAttribute('data-ktb-report-widget', String(spot));
    wrap.setAttribute('aria-label', t.q);
    wrap.style.cssText = 'margin:16px 0;padding:14px;border:1px solid rgba(128,128,128,.35);border-radius:12px;max-width:100%;box-sizing:border-box';
    var saved = null;
    try { saved = localStorage.getItem('ktb-report-' + REPORT_DATE + '-' + spot); } catch (e) {}
    wrap.innerHTML =
      '<p style="margin:0 0 4px;font-weight:700">' + t.q + '</p>' +
      '<p style="margin:0 0 10px;font-size:.85em;opacity:.85">' + t.date + ' · ' + t.note + '</p>' +
      '<div role="group" aria-label="' + t.q + '" style="display:flex;gap:8px;flex-wrap:wrap">' +
      ['open', 'closed', 'different'].map(function (a) {
        return '<button type="button" data-spot="' + spot + '" data-answer="' + a + '" aria-pressed="' +
          (saved === a ? 'true' : 'false') + '" style="flex:1 1 30%;min-height:44px;border-radius:10px;cursor:pointer">' +
          t[a] + '</button>';
      }).join('') + '</div>' +
      '<p aria-live="polite" style="margin:10px 0 0;font-size:.9em">' + (saved ? t.thanks : '') + '</p>';
    box.appendChild(wrap);
    var status = wrap.querySelector('[aria-live]');
    wrap.querySelectorAll('button[data-answer]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var answer = btn.getAttribute('data-answer');
        fetch(endpoint(), {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ spot: spot, answer: answer, date: REPORT_DATE })
        }).then(function (r) {
          if (!r.ok) throw new Error('HTTP ' + r.status);
          try { localStorage.setItem('ktb-report-' + REPORT_DATE + '-' + spot, answer); } catch (e) {}
          wrap.querySelectorAll('button[data-answer]').forEach(function (b) {
            b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
          });
          status.textContent = t.thanks;
        }).catch(function () { status.textContent = t.fail; });
      });
    });
  }
  function scan() {
    if (!active()) return;
    document.querySelectorAll('[data-ktb-report]').forEach(function (box) {
      render(box, Number(box.getAttribute('data-spot')));
    });
    // /hub/nearby/ detail sheet: spot number rides on the address-copy button
    var scroll = document.querySelector('.ktb-sd-scroll');
    if (scroll) {
      var marker = scroll.querySelector('[data-addr-copy][data-spot-no]');
      if (marker) render(scroll, Number(marker.getAttribute('data-spot-no')));
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', scan);
  else scan();
  if (window.MutationObserver) {
    new MutationObserver(function () { scan(); })
      .observe(document.body, { childList: true, subtree: true });
  }
})();
