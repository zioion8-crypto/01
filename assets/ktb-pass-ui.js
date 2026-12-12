/* KTB pass UI (2093 A-2): picker, start modal, utilisation banner,
   expired state and the locked card, in en/ja/tw/cn/es.
   Mount points (all optional, any page):
     <div data-ktb-pass-picker></div>   tier cards + main button
     <div data-ktb-pass-banner></div>   44px state banner
     <div data-ktb-pass-trial></div>    24h email trial (same form and
                                        collection path as the 2090 lead
                                        magnet — mount once, never twice)
   With mode 'off' every mount stays empty and nothing is fetched.
   Locked cards carry area/category/distance only; a locked place's
   name, address and map links are never written into the DOM. */
(function () {
  if (window.KTBPassUi) return;
  var api = window.KTBPassApi;
  if (!api) return;

  var S = {
    en: { title: 'Korea Travel Bible Pass', most: 'Most chosen', buy: 'Get this pass', trialLink: 'Try 24h free',
      soon: 'Checkout opens soon', start: 'Start using', extend: 'Extend', restart: 'Start again',
      cancel: 'Cancel', revert: 'Undo start', support: 'Contact support',
      desc: { '24h': 'One full day in the city', '72h': 'A long weekend, covered',
              '7d': 'A whole week, no clock-watching', lifetime: 'Yours for every trip back' },
      time: { '24h': '24 hours', '72h': '72 hours', '7d': '7 days', lifetime: 'Lifetime', trial_24h: '24h Free Trial' },
      notStarted: '{t} pass · not started yet',
      active: '{t} pass · {left} left · ends {end}', expiring: '⏳ {left} left',
      expired: '🔒 Pass expired ({end})', lifetime: '♾️ Lifetime pass active',
      purchaseExpired: '🔒 This pass can no longer be started (365 days passed)',
      modalTitle: 'Your {t} starts now',
      modalBody: 'We recommend pressing this on your first travel day. You can undo within 10 minutes of starting.',
      locked: 'Today’s hours, prices and local tips are in the pass.',
      viewPass: 'See the pass', trialTitle: 'Try 24 hours free by email',
      trialBtn: 'Start free 24h', trialNote: 'One free trial per email.',
      checking: 'Checking your payment…',
      checkFailed: 'Payment done, but still confirming. Refresh in 1–2 minutes.',
      trialOk: 'Your 24h free trial has started · until {end}',
      trialUsedLeft: 'This email is already on a free trial · {left} left',
      trialUsed: 'This email has already used its free trial',
      trialBadEmail: 'Check the email address',
      trialDown: "Can't start the trial right now. Try again in a moment.",
      revertShort: 'Undo', upgrade: 'Upgrade',
      leftH: '{h}h {m}m', leftD: '{d}d {h}h' },
    ja: { title: 'Korea Travel Bible パス', most: '一番人気', buy: 'このパスを購入', trialLink: '24時間を無料で試す',
      soon: '購入はまもなく開始', start: '使用を開始', extend: '延長', restart: 'もう一度開始',
      cancel: 'キャンセル', revert: '開始を取り消す', support: 'サポートに連絡',
      desc: { '24h': '街で過ごす丸1日', '72h': '長い週末をまるごと', '7d': '時間を気にせず1週間',
              lifetime: '次の旅行でもずっと使える' },
      time: { '24h': '24時間', '72h': '72時間', '7d': '7日間', lifetime: '無期限', trial_24h: '24時間 無料体験' },
      notStarted: '{t}パス · まだ開始していません',
      active: '{t}パス · 残り{left} · {end}まで', expiring: '⏳ 残り{left}',
      expired: '🔒 パスは期限切れです（{end}）', lifetime: '♾️ 無期限パス利用中',
      purchaseExpired: '🔒 このパスは開始できません（365日経過）',
      modalTitle: '今から{t}が始まります',
      modalBody: '旅行の初日に押すのがおすすめです。開始後10分以内なら取り消せます。',
      locked: '今日の営業時間・価格・地元のヒントはパスで。',
      viewPass: 'パスを見る', trialTitle: 'メールで24時間無料体験',
      trialBtn: '無料24時間を開始', trialNote: '無料体験はメールごとに1回まで。',
      checking: '決済を確認中…',
      checkFailed: '決済は完了していますが、まだ確認中です。1〜2分後に再読み込みしてください。',
      trialOk: '24時間無料体験が始まりました · {end}まで',
      trialUsedLeft: 'このメールは無料体験中です · 残り{left}',
      trialUsed: 'このメールは無料体験を使用済みです',
      trialBadEmail: 'メールアドレスを確認してください',
      trialDown: '今は体験を開始できません。少し待ってからもう一度お試しください。',
      revertShort: '取り消す', upgrade: 'アップグレード',
      leftH: '{h}時間{m}分', leftD: '{d}日{h}時間' },
    tw: { title: 'Korea Travel Bible 通行證', most: '最多人選', buy: '購買此通行證', trialLink: '免費試用 24 小時',
      soon: '結帳即將開放', start: '開始使用', extend: '延長', restart: '重新開始',
      cancel: '取消', revert: '撤銷開始', support: '聯絡客服',
      desc: { '24h': '在城市完整的一天', '72h': '長週末一次搞定', '7d': '一整週不用看時鐘',
              lifetime: '每次回來都能用' },
      time: { '24h': '24 小時', '72h': '72 小時', '7d': '7 天', lifetime: '無期限', trial_24h: '24 小時免費體驗' },
      notStarted: '{t}通行證 · 尚未開始',
      active: '{t}通行證 · 剩 {left} · 至 {end}', expiring: '⏳ 剩 {left}',
      expired: '🔒 通行證已到期（{end}）', lifetime: '♾️ 無期限通行證使用中',
      purchaseExpired: '🔒 此通行證已無法開始（超過 365 天）',
      modalTitle: '你的{t}從現在開始',
      modalBody: '建議在旅行第一天再按下。開始後 10 分鐘內可以撤銷。',
      locked: '今日營業時間、價格與在地提示都在通行證裡。',
      viewPass: '查看通行證', trialTitle: '用電子郵件免費試用 24 小時',
      trialBtn: '開始免費 24 小時', trialNote: '每個電子郵件限免費試用一次。',
      checking: '正在確認付款…',
      checkFailed: '付款已完成，但仍在確認中。請在 1–2 分鐘後重新整理。',
      trialOk: '24 小時免費體驗已開始 · 至 {end}',
      trialUsedLeft: '此電子郵件已在免費體驗中 · 剩 {left}',
      trialUsed: '此電子郵件已使用過免費體驗',
      trialBadEmail: '請檢查電子郵件地址',
      trialDown: '目前無法開始體驗，請稍後再試。',
      revertShort: '取消', upgrade: '升級',
      leftH: '{h} 小時 {m} 分', leftD: '{d} 天 {h} 小時' },
    cn: { title: 'Korea Travel Bible 通行证', most: '最多人选', buy: '购买此通行证', trialLink: '免费试用 24 小时',
      soon: '结账即将开放', start: '开始使用', extend: '延长', restart: '重新开始',
      cancel: '取消', revert: '撤销开始', support: '联系客服',
      desc: { '24h': '在城市完整的一天', '72h': '长周末一次搞定', '7d': '一整周不用看时钟',
              lifetime: '每次回来都能用' },
      time: { '24h': '24 小时', '72h': '72 小时', '7d': '7 天', lifetime: '无期限', trial_24h: '24 小时免费体验' },
      notStarted: '{t}通行证 · 尚未开始',
      active: '{t}通行证 · 剩 {left} · 至 {end}', expiring: '⏳ 剩 {left}',
      expired: '🔒 通行证已到期（{end}）', lifetime: '♾️ 无期限通行证使用中',
      purchaseExpired: '🔒 此通行证已无法开始（超过 365 天）',
      modalTitle: '你的{t}从现在开始',
      modalBody: '建议在旅行第一天再按下。开始后 10 分钟内可以撤销。',
      locked: '今日营业时间、价格与本地提示都在通行证里。',
      viewPass: '查看通行证', trialTitle: '用电子邮件免费试用 24 小时',
      trialBtn: '开始免费 24 小时', trialNote: '每个电子邮件限免费试用一次。',
      checking: '正在确认付款…',
      checkFailed: '付款已完成，但仍在确认中。请在 1–2 分钟后刷新。',
      trialOk: '24 小时免费体验已开始 · 至 {end}',
      trialUsedLeft: '此电子邮件已在免费体验中 · 剩 {left}',
      trialUsed: '此电子邮件已使用过免费体验',
      trialBadEmail: '请检查电子邮件地址',
      trialDown: '目前无法开始体验，请稍后再试。',
      revertShort: '取消', upgrade: '升级',
      leftH: '{h} 小时 {m} 分', leftD: '{d} 天 {h} 小时' },
    es: { title: 'Pase Korea Travel Bible', most: 'El más elegido', buy: 'Comprar este pase', trialLink: 'Prueba 24 h gratis',
      soon: 'La compra abre pronto', start: 'Empezar a usar', extend: 'Ampliar', restart: 'Empezar de nuevo',
      cancel: 'Cancelar', revert: 'Deshacer inicio', support: 'Contactar soporte',
      desc: { '24h': 'Un día completo en la ciudad', '72h': 'Un fin de semana largo, cubierto',
              '7d': 'Una semana entera sin mirar el reloj', lifetime: 'Tuyo en cada viaje de vuelta' },
      time: { '24h': '24 horas', '72h': '72 horas', '7d': '7 días', lifetime: 'De por vida', trial_24h: 'Prueba gratis 24 h' },
      notStarted: 'Pase de {t} · aún sin empezar',
      active: 'Pase de {t} · quedan {left} · termina {end}', expiring: '⏳ Quedan {left}',
      expired: '🔒 El pase venció ({end})', lifetime: '♾️ Pase de por vida activo',
      purchaseExpired: '🔒 Este pase ya no puede empezarse (pasaron 365 días)',
      modalTitle: 'Tus {t} empiezan ahora',
      modalBody: 'Te recomendamos pulsarlo el primer día de viaje. Puedes deshacerlo en los 10 minutos siguientes.',
      locked: 'El horario de hoy, los precios y los consejos locales están en el pase.',
      viewPass: 'Ver el pase', trialTitle: 'Prueba 24 horas gratis por correo',
      trialBtn: 'Empezar 24 h gratis', trialNote: 'Una prueba gratuita por correo.',
      checking: 'Comprobando tu pago…',
      checkFailed: 'Pago hecho, pero aún confirmando. Actualiza en 1–2 minutos.',
      trialOk: 'Tu prueba gratis de 24 h ha empezado · hasta {end}',
      trialUsedLeft: 'Este correo ya está en prueba gratuita · quedan {left}',
      trialUsed: 'Este correo ya usó su prueba gratuita',
      trialBadEmail: 'Revisa la dirección de correo',
      trialDown: 'No se puede empezar la prueba ahora. Inténtalo en un momento.',
      revertShort: 'Deshacer', upgrade: 'Mejorar',
      leftH: '{h} h {m} min', leftD: '{d} d {h} h' }
  };
  var LOCALES = { en: 'en-US', ja: 'ja-JP', tw: 'zh-TW', cn: 'zh-CN', es: 'es-ES' };

  function lang() {
    var q = (location.search.match(/[?&]lang=(en|ja|tw|cn|es)\b/) || [])[1];
    if (q) return q;
    var l = (document.documentElement.getAttribute('lang') || '').toLowerCase();
    if (l.indexOf('ja') === 0) return 'ja';
    if (l === 'zh-hant' || l === 'zh-tw') return 'tw';
    if (l.indexOf('zh') === 0) return 'cn';
    if (l.indexOf('es') === 0) return 'es';
    var m = location.pathname.match(/^\/(en|ja|tw|cn|es)(?:\/|$)/i);
    return m ? m[1].toLowerCase() : 'en';
  }
  function fill(tpl, vars) {
    return tpl.replace(/\{(\w+)\}/g, function (_, k) {
      return vars[k] === undefined ? '' : vars[k];
    });
  }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  /* GA4 (2093 A-6): new pass_* events only; existing names untouched.
     Never send the token, an email or an order number. */
  function track(name, tierId, state) {
    if (/[?&]qa=1(?:&|$)/.test(location.search)) return;
    if (!window.gtag) return;
    window.gtag('event', name, { lang: lang(), tier: tierId || '', state: state || '' });
  }
  function fmtEnd(v, L) {
    var ms = api.toMs(v);
    if (ms === null) return '';
    try {
      return new Intl.DateTimeFormat(LOCALES[L] || 'en-US', {
        timeZone: 'Asia/Seoul', month: 'short', day: 'numeric',
        hour: '2-digit', minute: '2-digit', hour12: false
      }).format(new Date(ms)) + ' KST';
    } catch (e) { return ''; }
  }
  function fmtLeft(ms, L) {
    var s = S[L] || S.en;
    var mins = Math.max(0, Math.floor(ms / 60000));
    var h = Math.floor(mins / 60), m = mins % 60, d = Math.floor(h / 24);
    return d > 0 ? fill(s.leftD, { d: d, h: h % 24 }) : fill(s.leftH, { h: h, m: m });
  }

  var lastVerify = null;
  var expiredReportedFor = null;

  /* ---------------- start modal (no path starts a pass without it) ------- */
  function openStartModal(tierId, onDone) {
    var L = lang(), s = S[L] || S.en;
    var back = document.createElement('div');
    back.className = 'ktb-pass-modal-back';
    back.innerHTML =
      '<div class="ktb-pass-modal" role="dialog" aria-modal="true" aria-labelledby="ktb-pm-t">' +
      '<h2 id="ktb-pm-t">' + esc(fill(s.modalTitle, { t: s.time[tierId] || '' })) + '</h2>' +
      '<p>' + esc(s.modalBody) + '</p>' +
      '<div class="ktb-pm-row">' +
      '<button type="button" class="ktb-pass-secondary" data-act="cancel">' + esc(s.cancel) + '</button>' +
      '<button type="button" class="ktb-pass-primary" data-act="start">' + esc(s.start) + '</button>' +
      '</div></div>';
    var prevFocus = document.activeElement;
    document.body.appendChild(back);
    var cancelBtn = back.querySelector('[data-act="cancel"]');
    var startBtn = back.querySelector('[data-act="start"]');
    cancelBtn.focus(); /* cancel is the default focus, start sits right */
    function close() {
      document.removeEventListener('keydown', onKey, true);
      back.remove();
      if (prevFocus && prevFocus.focus) prevFocus.focus();
    }
    function onKey(ev) {
      if (ev.key === 'Escape') { ev.preventDefault(); close(); }
      if (ev.key === 'Tab') { /* focus trap: two buttons only */
        ev.preventDefault();
        (document.activeElement === cancelBtn ? startBtn : cancelBtn).focus();
      }
    }
    document.addEventListener('keydown', onKey, true);
    back.addEventListener('click', function (ev) { if (ev.target === back) close(); });
    cancelBtn.addEventListener('click', close);
    startBtn.addEventListener('click', function () {
      startBtn.disabled = true;
      api.activate().then(function (res) {
        close();
        if (res && res.ok) track('pass_activate', tierId, res.state);
        if (onDone) onDone(res);
        refreshBanners();
      });
    });
  }

  /* ---------------- picker ----------------------------------------------- */
  function renderPicker(el) {
    var L = lang(), s = S[L] || S.en, c = api.config();
    var selected = '72h';
    el.classList.add('ktb-pass');
    el.id = el.id || 'ktb-pass';
    var html = '<h2>' + esc(s.title) + '</h2><div class="ktb-pass-tiers" role="radiogroup" aria-label="' +
      esc(s.title) + '">';
    api.TIERS.forEach(function (t) {
      html += '<button type="button" class="ktb-pass-tier" role="radio" data-tier="' + t.id +
        '" aria-checked="' + (t.id === selected) + '">' +
        '<span><span class="ktb-pt-time">' + esc(s.time[t.id]) + '</span>' +
        (t.recommended ? '<span class="ktb-pt-badge">' + esc(s.most) + '</span>' : '') +
        '<span class="ktb-pt-desc">' + esc(s.desc[t.id]) + '</span></span>' +
        '<span class="ktb-pt-price">' + esc(t.price) + '</span></button>';
    });
    /* #102044: the trial form starts folded, so this link is the only thing under the
       buy button — the one email field on the first screen is the checklist's. */
    html += '</div><button type="button" class="ktb-pass-primary" data-act="buy">' +
      esc(s.buy) + '</button>' +
      (document.getElementById('ktb-pass-trial')
        ? '<a class="ktb-pass-trial-link" href="#ktb-pass-trial" role="button" aria-controls="ktb-pass-trial" aria-expanded="false">' + esc(s.trialLink || 'Try 24h free') + '</a>'
        : '') +
      '<p class="ktb-pass-note" data-note hidden></p>';
    el.innerHTML = html;
    track('pass_view', selected, c.mode);
    var buyBtn = el.querySelector('[data-act="buy"]');
    var note = el.querySelector('[data-note]');
    function syncBuy() {
      if (c.mode === 'live' && !(c.checkoutUrls || {})[selected]) {
        buyBtn.disabled = true; note.hidden = false; note.textContent = s.soon;
      } else { buyBtn.disabled = false; note.hidden = true; }
    }
    el.querySelectorAll('.ktb-pass-tier').forEach(function (btn) {
      btn.addEventListener('click', function () {
        selected = btn.getAttribute('data-tier');
        el.querySelectorAll('.ktb-pass-tier').forEach(function (b) {
          b.setAttribute('aria-checked', String(b === btn));
        });
        syncBuy();
      });
    });
    buyBtn.addEventListener('click', function () {
      if (c.mode === 'mock') {
        api.mockPurchase(selected);
        refreshBanners();
        openStartModal(selected);
      } else if (c.mode === 'live' && (c.checkoutUrls || {})[selected]) {
        location.href = c.checkoutUrls[selected]; /* no discount_code, ever */
      }
    });
    syncBuy();
  }

  /* ---------------- banner / state line ----------------------------------- */
  function bannerHtml(res, L) {
    var s = S[L] || S.en, c = api.config();
    var t = s.time[res.tier] || ''; /* never print a raw tier id (G9) */
    var end = fmtEnd(res.endsAt, L);
    var endsMs = api.toMs(res.endsAt);
    var leftMs = res.remainingMs != null ? res.remainingMs
      : (endsMs !== null ? endsMs - Date.now() : 0);
    var left = fmtLeft(leftMs || 0, L);
    var text = '', action = '';
    if (res.state === 'purchased') {
      text = '🟡 ' + fill(s.notStarted, { t: t });
      action = '<button type="button" data-act="start">' + esc(s.start) + '</button>';
    } else if (res.state === 'active') {
      text = '🟢 ' + fill(s.active, { t: t, end: end, left: left });
      var until = api.toMs(res.revertAllowedUntil);
      if (until !== null && until > Date.now()) {
        action = '<button type="button" data-act="revert" aria-label="' + esc(s.revert) +
          '">' + esc(s.revertShort || s.revert) + '</button>';
      }
      action += '<a href="#ktb-pass" data-act="extend">' +
        esc(res.tier === 'trial_24h' ? (s.upgrade || s.extend) : s.extend) + '</a>';
    } else if (res.state === 'expiring') {
      text = fill(s.expiring, { left: left });
      action = '<a href="#ktb-pass" data-act="extend">' + esc(s.extend) + '</a>';
    } else if (res.state === 'expired') {
      text = fill(s.expired, { end: end });
      action = '<a href="#ktb-pass" data-act="restart">' + esc(s.restart) + '</a>';
    } else if (res.state === 'lifetime') {
      text = s.lifetime;
    } else if (res.state === 'purchaseExpired') {
      text = s.purchaseExpired;
      if (c.supportUrl) action = '<a href="' + esc(c.supportUrl) + '">' + esc(s.support) + '</a>';
    } else {
      return '';
    }
    return '<div class="ktb-pass-banner' + (res.state === 'expiring' ? ' is-expiring' : '') +
      '" lang="' + L + '" role="status"><span class="ktb-pb-text">' + esc(text) +
      '</span>' + action + '</div>';
  }
  function renderBanner(el, res) {
    el.classList.add('ktb-pass');
    var s = S[lang()] || S.en, c = api.config();
    if (res && res.checking) {
      el.innerHTML = '<div class="ktb-pass-banner" role="status">' +
        '<span class="ktb-pb-text">' + esc(s.checking) + '</span></div>';
    } else if (res && res.pendingOrder) {
      el.innerHTML = '<div class="ktb-pass-banner" role="status">' +
        '<span class="ktb-pb-text">' + esc(s.checkFailed) + '</span>' +
        (c.supportUrl ? '<a href="' + esc(c.supportUrl) + '">' + esc(s.support) + '</a>' : '') +
        '</div>';
    } else if (!res || !res.ok || !res.state) {
      el.innerHTML = ''; /* free-mode fallback */
    }
    var bannerEl = el.querySelector('.ktb-pass-banner');
    if (bannerEl) {
      document.documentElement.style.setProperty(
        '--ktb-pass-banner-h', bannerEl.offsetHeight + 'px');
    }
    if (!res || !res.ok || !res.state) return;
    el.innerHTML = bannerHtml(res, lang());
    var start = el.querySelector('[data-act="start"]');
    if (start) start.addEventListener('click', function () { openStartModal(res.tier); });
    var revert = el.querySelector('[data-act="revert"]');
    if (revert) revert.addEventListener('click', function () {
      api.revert().then(function (r) {
        if (r && r.missing) { revert.remove(); return; } /* route absent: hide, never break */
        if (r && r.ok) track('pass_revert', res.tier, r.state);
        refreshBanners();
      });
    });
    var extend = el.querySelector('[data-act="extend"]');
    if (extend) extend.addEventListener('click', function () {
      track('pass_extend', res.tier, res.state);
    });
    if (res.state === 'expired' && expiredReportedFor !== res.endsAt) {
      expiredReportedFor = res.endsAt;
      track('pass_expire', res.tier, res.state);
    }
  }
  function refreshBanners() {
    var mounts = document.querySelectorAll('[data-ktb-pass-banner]');
    if (api.config().mode === 'off') return Promise.resolve(null);
    api.captureOrder();
    if (mounts.length && api.config().mode === 'live' && api.order() && !api.token()) {
      mounts.forEach(function (el) { renderBanner(el, { checking: true }); });
    }
    return api.verify().then(function (res) {
      lastVerify = res;
      mounts.forEach(function (el) { renderBanner(el, res); });
      if (window.KTBPassSpots) window.KTBPassSpots.refresh(res);
      return res;
    });
  }

  /* ---------------- trial -------------------------------------------------- */
  /* The picker's "Try 24h free" opens or closes the folded trial block in place
     (#102044) — no jump, and no second email field on load. */
  function wireTrialToggle() {
    var box = document.getElementById('ktb-pass-trial');
    var link = document.querySelector('.ktb-pass-trial-link');
    if (!box || !link) return;
    link.setAttribute('role', 'button');
    link.setAttribute('aria-controls', 'ktb-pass-trial');
    link.setAttribute('aria-expanded', box.hidden ? 'false' : 'true');
    link.addEventListener('click', function (ev) {
      ev.preventDefault();
      var open = box.hidden;
      box.hidden = !open;
      link.setAttribute('aria-expanded', String(open));
      if (!open) return;
      if (box.scrollIntoView) box.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
      setTimeout(function () {
        var input = box.querySelector('input[type="email"]');
        if (input) { try { input.focus({ preventScroll: true }); } catch (e) { input.focus(); } }
      }, 90);
    });
  }

  function renderTrial(el) {
    var L = lang(), s = S[L] || S.en;
    el.classList.add('ktb-pass');
    /* #102044 — the "Try 24h free" link in the picker opens this block.
       Folded by default, so the checklist form right under it is the only email
       field the reader meets on the first screen. A page with a trial mount but
       no picker link keeps the form wide open. */
    el.hidden = !!document.querySelector('.ktb-pass-trial-link');
    el.innerHTML = '<h2>' + esc(s.trialTitle) + '</h2>' +
      '<form class="ktb-pass-trial"><input type="email" required autocomplete="email" ' +
      'aria-label="email" placeholder="you@example.com">' +
      '<button type="submit" class="ktb-pass-primary">' + esc(s.trialBtn) + '</button></form>' +
      '<p class="ktb-pass-note">' + esc(s.trialNote) + '</p>';
    el.querySelector('form').addEventListener('submit', function (ev) {
      ev.preventDefault();
      var email = el.querySelector('input[type="email"]').value.trim();
      if (!email) return;
      api.trial(email).then(function (res) {
        if (res && res.missing) { el.innerHTML = ''; return; } /* route absent: hide */
        var msg = '';
        if (res && res.ok) {
          track('pass_trial_start', 'trial_24h', res.state);
          msg = fill(s.trialOk, { end: fmtEnd(res.endsAt, L) });
          refreshBanners();
        } else if (res && res.status === 409 && res.code === 'trial_already_used') {
          var b = res.body || {};
          msg = b.expired ? s.trialUsed
            : fill(s.trialUsedLeft, { left: fmtLeft(b.remainingMs || 0, L) });
        } else if (res && res.status === 400) {
          msg = s.trialBadEmail;
        } else {
          msg = s.trialDown; /* network / 5xx / timeout */
        }
        el.innerHTML = '<p class="ktb-pass-trial-status" role="status" ' +
          'aria-live="polite">' + esc(msg) + '</p>';
      });
    });
  }

  /* ---------------- locked card -------------------------------------------- */
  /* meta: {area, category, distance} — display strings only. The caller
     must never pass a locked place's name, address or map link here. */
  function lockedCard(meta) {
    var L = lang(), s = S[L] || S.en;
    var parts = [meta && meta.area, meta && meta.category, meta && meta.distance]
      .filter(Boolean).map(esc).join(' · ');
    return '<div class="ktb-pass ktb-pass-locked">' +
      (parts ? '<p class="ktb-pl-meta">🔒 ' + parts + '</p>' : '') +
      '<p class="ktb-pl-line">' + esc(s.locked) + '</p>' +
      '<a class="ktb-pass-secondary" href="#ktb-pass">' + esc(s.viewPass) + '</a></div>';
  }

  function init() {
    api.captureOrder(); /* G2: local only, safe in every mode */
    if (api.config().mode === 'off') return; /* mounts stay empty, no fetch */
    document.querySelectorAll('[data-ktb-pass-picker]').forEach(renderPicker);
    document.querySelectorAll('[data-ktb-pass-trial]').forEach(renderTrial);
    wireTrialToggle();
    refreshBanners();
    /* one-minute tick for the remaining time; seconds are never shown */
    setInterval(function () {
      if (!lastVerify || !lastVerify.ok) return;
      var endsMs = api.toMs(lastVerify.endsAt);
      var left = endsMs !== null ? endsMs - Date.now() : null;
      if (left !== null && left <= 0 && lastVerify.state !== 'expired') { refreshBanners(); return; }
      document.querySelectorAll('[data-ktb-pass-banner]').forEach(function (el) {
        renderBanner(el, lastVerify);
      });
    }, 60000);
    document.addEventListener('visibilitychange', function () {
      if (!document.hidden) refreshBanners(); /* server is the source of truth */
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();

  window.KTBPassUi = { renderPicker: renderPicker, renderTrial: renderTrial,
                       refreshBanners: refreshBanners, openStartModal: openStartModal,
                       lockedCard: lockedCard, lang: lang };
})();
