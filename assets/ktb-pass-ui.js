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

  /* 2026-12-12 — the 72h pill says why the tier suits a trip, not that it sold most:
     with no sales behind it, "Most chosen" would be an unsupported advertising claim.
     Best for a weekend / 週末にぴったり / 適合週末短旅 / 适合周末游 / Ideal para el finde. */
  var S = {
    en: { title: 'Korea Travel Bible Pass', most: 'Best for a weekend', buy: 'Get this pass', trialLink: 'Try 24h free',
      soon: 'Checkout opens soon', start: 'Start using', extend: 'Extend', restart: 'Start again',
      cancel: 'Cancel', revert: 'Undo start', support: 'Contact support',
      desc: { '24h': 'One day — every entry + the map file', '72h': 'A long weekend: 3-day route',
              '7d': 'A week: the 7-day route and the weather', lifetime: 'Every trip back, all of it' },
      incl: ['<b>109 places, each a full entry</b> — can you eat alone, when the queue peaks, opening-run timing, the photo spot, overseas card · WOWPASS, re-checked three ways every day',
             '<b>A 1/3/7-day route from the places you saved</b> — weather, what to wear, and how each leg runs: Seoul ↔ Busan by KTX (rail), Jeju by flight or ferry',
             '<b>The 109-pin map file (.kml) and the 39 Korean emergency cards</b>'],
      kmlTitle: 'The 109-pin map file',
      kmlBody: 'One file: all 109 places with their hours, the Korean name and both map links. Import it into Google Maps (My Maps) or Google Earth and the pins sit on the map on your phone.',
      kmlNote: 'Apple Maps cannot open .kml — use Google Maps or a KML viewer. The file is part of your pass; please do not repost it.',
      kmlBtn: 'Download the 109-pin map file (.kml)',
      kmlOpen: 'Opening your file…', kmlFail: 'Could not fetch the file. Refresh, or try again from the thanks page.',
      kmlTrial: 'The map file comes with a paid pass — the free 24-hour trial does not include it.',
      time: { '24h': '24 hours', '72h': '72 hours', '7d': '7 days', lifetime: 'Lifetime', trial_24h: '24h Free Trial' },
      notStarted: '{t} pass · not started yet',
      active: '{t} pass · {left} left · ends {end}', expiring: '⏳ {left} left',
      expired: '🔒 Pass expired ({end})', lifetime: '♾️ Lifetime pass active',
      purchaseExpired: '🔒 This pass can no longer be started (365 days passed)',
      modalTitle: 'Your {t} starts now',
      modalBody: 'We recommend pressing this on your first travel day. You can undo within 10 minutes of starting.',
      locked: 'The full entry for this place — hours, the queue, the photo spot, how to pay — is in the pass.',
      viewPass: 'See the pass', trialTitle: 'Try 24 hours free by email',
      trialBtn: 'Start free 24h', trialNote: 'One free trial per email.',
      trialHint: 'No card. Opens in this browser in about 10 seconds.',
      checking: 'Checking your payment…',
      checkFailed: 'Payment done, but still confirming. Refresh in 1–2 minutes.',
      trialOk: 'Your 24h free trial has started · until {end}',
      trialUsedLeft: 'This email is already on a free trial · {left} left',
      trialUsed: 'This email has already used its free trial',
      trialBadEmail: 'Check the email address',
      trialDown: "Can't start the trial right now. Try again in a moment.",
      revertShort: 'Undo', upgrade: 'Upgrade',
      leftH: '{h}h {m}m', leftD: '{d}d {h}h' },
    ja: { title: 'Korea Travel Bible パス', most: '週末にぴったり', buy: 'このパスを購入', trialLink: '24時間を無料で試す',
      soon: '購入はまもなく開始', start: '使用を開始', extend: '延長', restart: 'もう一度開始',
      cancel: 'キャンセル', revert: '開始を取り消す', support: 'サポートに連絡',
      desc: { '24h': '1日 — 全地点の記事＋地図ファイル', '72h': '長い週末 — 3日動線',
              '7d': '1週間 — 7日動線と天気', lifetime: '次の旅行でもずっと' },
      incl: ['<b>109か所を1件ずつ記事に</b> — 一人で入れるか、行列のピーク、オープンラン、写真スポット、海外カード・WOWPASS、毎日3系統で再確認',
             '<b>保存した場所から1・3・7日の動線</b> — 天気と服装、区間ごとの移動：ソウル↔釜山はKTX（鉄道）、済州へは航空便かフェリー',
             '<b>109ピンの地図ファイル（.kml）と、非常時の韓国語カード39枚</b>'],
      kmlTitle: '109ピンの地図ファイル',
      kmlBody: '109か所ぶんの営業時間・韓国語名・2つの地図リンクを1ファイルに。Googleマップ（マイマップ）かGoogle Earthに読み込めば、スマホの地図にピンが残ります。',
      kmlNote: 'Appleマップは.kmlを開けません（GoogleマップかKMLビューアで）。このファイルはパスの一部です。再配布はご遠慮ください。',
      kmlBtn: '109ピンの地図ファイル（.kml）をダウンロード',
      kmlOpen: 'ファイルを開いています…', kmlFail: 'ファイルを取得できませんでした。再読み込みするか、購入完了ページからお試しください。',
      kmlTrial: '地図ファイルは有料パスに含まれます（無料24時間体験には含まれません）。',
      time: { '24h': '24時間', '72h': '72時間', '7d': '7日間', lifetime: '無期限', trial_24h: '24時間 無料体験' },
      notStarted: '{t}パス · まだ開始していません',
      active: '{t}パス · 残り{left} · {end}まで', expiring: '⏳ 残り{left}',
      expired: '🔒 パスは期限切れです（{end}）', lifetime: '♾️ 無期限パス利用中',
      purchaseExpired: '🔒 このパスは開始できません（365日経過）',
      modalTitle: '今から{t}が始まります',
      modalBody: '旅行の初日に押すのがおすすめです。開始後10分以内なら取り消せます。',
      locked: 'この場所の記事 — 営業時間・行列・写真スポット・支払い方 — はパスにあります。',
      viewPass: 'パスを見る', trialTitle: 'メールで24時間無料体験',
      trialBtn: '無料24時間を開始', trialNote: '無料体験はメールごとに1回まで。',
      trialHint: 'カードは不要。このブラウザで約10秒で開きます。',
      checking: '決済を確認中…',
      checkFailed: '決済は完了していますが、まだ確認中です。1〜2分後に再読み込みしてください。',
      trialOk: '24時間無料体験が始まりました · {end}まで',
      trialUsedLeft: 'このメールは無料体験中です · 残り{left}',
      trialUsed: 'このメールは無料体験を使用済みです',
      trialBadEmail: 'メールアドレスを確認してください',
      trialDown: '今は体験を開始できません。少し待ってからもう一度お試しください。',
      revertShort: '取り消す', upgrade: 'アップグレード',
      leftH: '{h}時間{m}分', leftD: '{d}日{h}時間' },
    tw: { title: 'Korea Travel Bible 通行證', most: '適合週末短旅', buy: '購買此通行證', trialLink: '免費試用 24 小時',
      soon: '結帳即將開放', start: '開始使用', extend: '延長', restart: '重新開始',
      cancel: '取消', revert: '撤銷開始', support: '聯絡客服',
      desc: { '24h': '一天 — 完整條目＋地圖檔', '72h': '長週末：3 天動線',
              '7d': '一週：7 天動線與天氣', lifetime: '每次回來都能用' },
      incl: ['<b>109 處，每一處都是完整條目</b> — 能不能一個人吃、排隊高峰、開門第一波、拍照點、海外卡・WOWPASS，每天三種來源重新核對',
             '<b>用你收藏的地點排出 1／3／7 天動線</b> — 天氣與穿著，每一段的交通：首爾↔釜山是 KTX（鐵道），濟州搭飛機或渡輪',
             '<b>109 釘點地圖檔（.kml）與 39 張緊急韓語卡</b>'],
      kmlTitle: '109 釘點地圖檔',
      kmlBody: '109 處的營業時間、韓文名與兩個地圖連結都在一個檔案裡。匯入 Google 地圖（我的地圖）或 Google Earth，手機地圖上就有這些釘點。',
      kmlNote: 'Apple 地圖不能開 .kml（請用 Google 地圖或 KML 檢視器）。這個檔案屬於你的通行證，請不要轉貼。',
      kmlBtn: '下載 109 釘點地圖檔（.kml）',
      kmlOpen: '正在開啟檔案…', kmlFail: '抓不到檔案。請重新整理，或從購買完成頁再試。',
      kmlTrial: '地圖檔要有付費通行證（免費 24 小時體驗不含）。',
      time: { '24h': '24 小時', '72h': '72 小時', '7d': '7 天', lifetime: '無期限', trial_24h: '24 小時免費體驗' },
      notStarted: '{t}通行證 · 尚未開始',
      active: '{t}通行證 · 剩 {left} · 至 {end}', expiring: '⏳ 剩 {left}',
      expired: '🔒 通行證已到期（{end}）', lifetime: '♾️ 無期限通行證使用中',
      purchaseExpired: '🔒 此通行證已無法開始（超過 365 天）',
      modalTitle: '你的{t}從現在開始',
      modalBody: '建議在旅行第一天再按下。開始後 10 分鐘內可以撤銷。',
      locked: '這一處的完整條目 — 營業時間、排隊、拍照點、怎麼付錢 — 都在通行證裡。',
      viewPass: '查看通行證', trialTitle: '用電子郵件免費試用 24 小時',
      trialBtn: '開始免費 24 小時', trialNote: '每個電子郵件限免費試用一次。',
      trialHint: '不需信用卡，約 10 秒就在這個瀏覽器開啟。',
      checking: '正在確認付款…',
      checkFailed: '付款已完成，但仍在確認中。請在 1–2 分鐘後重新整理。',
      trialOk: '24 小時免費體驗已開始 · 至 {end}',
      trialUsedLeft: '此電子郵件已在免費體驗中 · 剩 {left}',
      trialUsed: '此電子郵件已使用過免費體驗',
      trialBadEmail: '請檢查電子郵件地址',
      trialDown: '目前無法開始體驗，請稍後再試。',
      revertShort: '取消', upgrade: '升級',
      leftH: '{h} 小時 {m} 分', leftD: '{d} 天 {h} 小時' },
    cn: { title: 'Korea Travel Bible 通行证', most: '适合周末游', buy: '购买此通行证', trialLink: '免费试用 24 小时',
      soon: '结账即将开放', start: '开始使用', extend: '延长', restart: '重新开始',
      cancel: '取消', revert: '撤销开始', support: '联系客服',
      desc: { '24h': '一天 — 完整条目＋地图文件', '72h': '长周末：3 天动线',
              '7d': '一周：7 天动线与天气', lifetime: '每次回来都能用' },
      incl: ['<b>109 处，每一处都是完整条目</b> — 能不能一个人吃、排队高峰、开门第一波、拍照点、境外卡・WOWPASS，每天三种来源重新核对',
             '<b>用你收藏的地点排出 1／3／7 天动线</b> — 天气与穿着，每一段的交通：首尔↔釜山坐 KTX（铁路），济州坐飞机或轮渡',
             '<b>109 钉点地图文件（.kml）和 39 张紧急韩语卡</b>'],
      kmlTitle: '109 钉点地图文件',
      kmlBody: '109 处的营业时间、韩文名和两个地图链接都在一个文件里。导入 Google 地图（我的地图）或 Google Earth，手机地图上就有这些钉点。',
      kmlNote: 'Apple 地图打不开 .kml（请用 Google 地图或 KML 查看器）。这个文件属于你的通行证，请不要转发。',
      kmlBtn: '下载 109 钉点地图文件（.kml）',
      kmlOpen: '正在打开文件…', kmlFail: '拿不到文件。请刷新，或从购买完成页再试。',
      kmlTrial: '地图文件需要付费通行证（免费 24 小时体验不含）。',
      time: { '24h': '24 小时', '72h': '72 小时', '7d': '7 天', lifetime: '无期限', trial_24h: '24 小时免费体验' },
      notStarted: '{t}通行证 · 尚未开始',
      active: '{t}通行证 · 剩 {left} · 至 {end}', expiring: '⏳ 剩 {left}',
      expired: '🔒 通行证已到期（{end}）', lifetime: '♾️ 无期限通行证使用中',
      purchaseExpired: '🔒 此通行证已无法开始（超过 365 天）',
      modalTitle: '你的{t}从现在开始',
      modalBody: '建议在旅行第一天再按下。开始后 10 分钟内可以撤销。',
      locked: '这一处的完整条目 — 营业时间、排队、拍照点、怎么付钱 — 都在通行证里。',
      viewPass: '查看通行证', trialTitle: '用电子邮件免费试用 24 小时',
      trialBtn: '开始免费 24 小时', trialNote: '每个电子邮件限免费试用一次。',
      trialHint: '不需信用卡，约 10 秒就在这个浏览器开启。',
      checking: '正在确认付款…',
      checkFailed: '付款已完成，但仍在确认中。请在 1–2 分钟后刷新。',
      trialOk: '24 小时免费体验已开始 · 至 {end}',
      trialUsedLeft: '此电子邮件已在免费体验中 · 剩 {left}',
      trialUsed: '此电子邮件已使用过免费体验',
      trialBadEmail: '请检查电子邮件地址',
      trialDown: '目前无法开始体验，请稍后再试。',
      revertShort: '取消', upgrade: '升级',
      leftH: '{h} 小时 {m} 分', leftD: '{d} 天 {h} 小时' },
    es: { title: 'Pase Korea Travel Bible', most: 'Ideal para el finde', buy: 'Comprar este pase', trialLink: 'Prueba 24 h gratis',
      soon: 'La compra abre pronto', start: 'Empezar a usar', extend: 'Ampliar', restart: 'Empezar de nuevo',
      cancel: 'Cancelar', revert: 'Deshacer inicio', support: 'Contactar soporte',
      desc: { '24h': 'Un día: fichas + mapa', '72h': 'Fin de semana: ruta de 3 días',
              '7d': 'Una semana: ruta y clima', lifetime: 'En cada viaje de vuelta' },
      incl: ['<b>109 lugares, cada uno con su ficha completa</b> — si puedes comer solo, cuándo se llena, la primera hora, el punto de la foto, tarjeta extranjera · WOWPASS, revisado por tres vías cada día',
             '<b>Una ruta de 1, 3 o 7 días con los lugares que guardaste</b> — clima, qué ponerte y cómo se mueve cada tramo: Seúl ↔ Busan en KTX (tren), Jeju en avión o ferry',
             '<b>El archivo de mapa con los 109 pines (.kml) y las 39 tarjetas de coreano</b>'],
      kmlTitle: 'El archivo de mapa con los 109 pines',
      kmlBody: 'Un solo archivo con los 109 lugares, su horario, el nombre en coreano y los dos enlaces de mapa. Impórtalo en Google Maps (My Maps) o Google Earth y los pines quedan en el mapa de tu móvil.',
      kmlNote: 'Apple Maps no abre .kml (usa Google Maps o un visor de KML). El archivo es parte de tu pase: no lo republiques.',
      kmlBtn: 'Descargar el archivo de mapa con los 109 pines (.kml)',
      kmlOpen: 'Abriendo el archivo…', kmlFail: 'No se pudo obtener el archivo. Actualiza la página o inténtalo desde la página de compra.',
      kmlTrial: 'El archivo de mapa viene con un pase de pago; la prueba gratis de 24 h no lo incluye.',
      time: { '24h': '24 horas', '72h': '72 horas', '7d': '7 días', lifetime: 'De por vida', trial_24h: 'Prueba gratis 24 h' },
      notStarted: 'Pase de {t} · aún sin empezar',
      active: 'Pase de {t} · quedan {left} · termina {end}', expiring: '⏳ Quedan {left}',
      expired: '🔒 El pase venció ({end})', lifetime: '♾️ Pase de por vida activo',
      purchaseExpired: '🔒 Este pase ya no puede empezarse (pasaron 365 días)',
      modalTitle: 'Tus {t} empiezan ahora',
      modalBody: 'Te recomendamos pulsarlo el primer día de viaje. Puedes deshacerlo en los 10 minutos siguientes.',
      locked: 'La ficha completa de este lugar — horario, cola, el punto de la foto, cómo pagar — está en el pase.',
      viewPass: 'Ver el pase', trialTitle: 'Prueba 24 horas gratis por correo',
      trialBtn: 'Empezar 24 h gratis', trialNote: 'Una prueba gratuita por correo.',
      trialHint: 'Sin tarjeta. Se abre en este navegador en unos 10 segundos.',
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

  /* What a pass actually opens, in the reader's own words (2099 copy pass:
     the tier cards only say how long, these three lines say what for). */
  function inclList(s) {
    if (!s.incl || !s.incl.length) return '';
    return '<ul class="ktb-pass-incl">' + s.incl.map(function (t) {
      return '<li>' + t + '</li>';
    }).join('') + '</ul>';
  }

  /* ---------------- the 109-pin map file (.kml) --------------------------- */
  /* The file itself never sits in the site tree; the Worker hands it over only
     to a running paid pass (or a paid order id right after checkout). */
  var KML_NAME = 'Korea_Local_Guide_Spots_109.kml';
  function kmlAllowed(res) {
    if (!res || !res.ok) return false;
    if (res.tier === 'trial_24h') return false;
    return res.state === 'active' || res.state === 'lifetime' || res.state === 'expiring' || res.state === 'purchased';
  }
  function downloadKml(btn, statusEl) {
    var s = S[lang()] || S.en;
    if (btn) { btn.disabled = true; }
    if (statusEl) { statusEl.textContent = s.kmlOpen || ''; }
    api.kml().then(function (r) {
      if (btn) btn.disabled = false;
      if (r && r.ok && r.blob) {
        var url = URL.createObjectURL(r.blob);
        var a = document.createElement('a');
        a.href = url; a.download = KML_NAME; a.rel = 'noopener';
        document.body.appendChild(a); a.click(); a.remove();
        setTimeout(function () { URL.revokeObjectURL(url); }, 5000);
        if (statusEl) statusEl.textContent = '';
        track('pass_kml', '', 'download');
        return;
      }
      if (statusEl) {
        statusEl.textContent = (r && r.code === 'paid_pass_required') ? (s.kmlTrial || '')
          : (s.kmlFail || '');
      }
    });
  }
  function kmlButton(s, cls, label) {
    return '<button type="button" class="' + cls + '" data-act="kml">' +
      esc(label || s.kmlBtn || 'Download the 109-pin map file (.kml)') + '</button>';
  }
  /* A page mount: <div data-ktb-pass-kml></div>. Drawn once the pass is paid
     for — the buyer can take the file home before pressing “Start using”. */
  function paintKml(el, res) {
    var L = lang(), s = S[L] || S.en;
    el.classList.add('ktb-pass');
    if (!kmlAllowed(res)) { el.innerHTML = ''; return; }
    /* 2026-12-13 #107292: the full map-file card is 200px of the first screen on the
       home and the nearby list, and the banner already carries a ⬇ .kml button. It is
       folded to one line here; the /thanks/ page asks for it open with
       <div data-ktb-pass-kml="open"> because taking the file home is that page's job. */
    var open = el.getAttribute('data-ktb-pass-kml') === 'open';
    el.innerHTML = '<details class="ktb-pkml" lang="' + L + '"' + (open ? ' open' : '') + '>' +
      '<summary class="ktb-pkml-sum">🗺️ ' + esc(s.kmlTitle || '') + '</summary>' +
      '<div class="ktb-pkml-in">' +
      '<p class="ktb-pkml-b">' + esc(s.kmlBody || '') + '</p>' +
      '<div class="ktb-pkml-act">' + kmlButton(s, 'ktb-pass-primary') + '</div>' +
      '<p class="ktb-pkml-n">' + esc(s.kmlNote || '') + '</p>' +
      '<p class="ktb-pkml-status" role="status" aria-live="polite"></p></div></details>';
    var btn = el.querySelector('[data-act="kml"]');
    var status = el.querySelector('.ktb-pkml-status');
    btn.addEventListener('click', function () { downloadKml(btn, status); });
  }
  function renderKmlMounts(res) {
    document.querySelectorAll('[data-ktb-pass-kml]').forEach(function (el) { paintKml(el, res); });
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
    html += '</div>' + inclList(s) +
      '<button type="button" class="ktb-pass-primary" data-act="buy">' +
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
    /* 2026-12-13 #107292: /activate answers a lifetime pass with state 'active' and
       endsAt null, so the timed line printed "Lifetime pass · 0h 0m left · ends" with
       an Extend button. A lifetime pass never ends: one line, and the map file. */
    var life = res.tier === 'lifetime' &&
      (res.state === 'active' || res.state === 'lifetime' || res.state === 'expiring');
    var text = '', action = '';
    if (res.state === 'purchased') {
      text = '🟡 ' + fill(s.notStarted, { t: t });
      action = '<button type="button" data-act="start">' + esc(s.start) + '</button>';
    } else if (life) {
      text = s.lifetime;
      var undo = api.toMs(res.revertAllowedUntil);
      if (undo !== null && undo > Date.now()) {
        action = '<button type="button" data-act="revert" aria-label="' + esc(s.revert) +
          '">' + esc(s.revertShort || s.revert) + '</button>';
      }
      action += '<button type="button" class="ktb-pb-kml" data-act="kml" aria-label="' +
        esc(s.kmlBtn || '') + '">⬇ .kml</button>';
    } else if (res.state === 'active') {
      text = '🟢 ' + fill(s.active, { t: t, end: end, left: left });
      var until = api.toMs(res.revertAllowedUntil);
      if (until !== null && until > Date.now()) {
        action = '<button type="button" data-act="revert" aria-label="' + esc(s.revert) +
          '">' + esc(s.revertShort || s.revert) + '</button>';
      }
      action += '<a href="#free-guides" data-act="extend">' +
        esc(res.tier === 'trial_24h' ? (s.upgrade || s.extend) : s.extend) + '</a>';
      if (res.tier !== 'trial_24h') {
        action += '<button type="button" class="ktb-pb-kml" data-act="kml" aria-label="' +
          esc(s.kmlBtn || '') + '">⬇ .kml</button>';
      }
    } else if (res.state === 'expiring') {
      text = fill(s.expiring, { left: left });
      action = '<a href="#free-guides" data-act="extend">' + esc(s.extend) + '</a>';
    } else if (res.state === 'expired') {
      text = fill(s.expired, { end: end });
      action = '<a href="#free-guides" data-act="restart">' + esc(s.restart) + '</a>';
    } else if (res.state === 'lifetime') {
      text = s.lifetime;
      if (res.tier !== 'trial_24h') {
        action += '<button type="button" class="ktb-pb-kml" data-act="kml" aria-label="' +
          esc(s.kmlBtn || '') + '">⬇ .kml</button>';
      }
    } else if (res.state === 'purchaseExpired') {
      text = s.purchaseExpired;
      if (c.supportUrl) action = '<a href="' + esc(c.supportUrl) + '">' + esc(s.support) + '</a>';
    } else {
      return '';
    }
    return '<div class="ktb-pass-banner' + (res.state === 'expiring' ? ' is-expiring' : '') +
      (life ? ' is-life' : '') +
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
    var kml = el.querySelector('[data-act="kml"]');
    if (kml) kml.addEventListener('click', function () { downloadKml(kml, null); });
    var extend = el.querySelector('[data-act="extend"]');
    if (extend) extend.addEventListener('click', function () {
      track('pass_extend', res.tier, res.state);
    });
    if (res.state === 'expired' && expiredReportedFor !== res.endsAt) {
      expiredReportedFor = res.endsAt;
      track('pass_expire', res.tier, res.state);
    }
  }
  /* ---------------- a running pass and the offer around it ----------------- */
  /* 2026-12-13 #107298: with a pass running the page kept selling it — the picker
     ("Get this pass"), the trial form, the 24-hour house banner and, on the home
     feed, three "Pass-only place" placeholders. A running pass hides the offer
     and opens those placeholders with real entries from GET /pass/spots. */
  function passRunning(res) {
    return !!res && res.ok && (res.state === 'active' || res.state === 'expiring' ||
      res.state === 'lifetime');
  }
  var CAT_EMOJI = { food: '🍜', cafe: '☕', market: '🧺', culture: '🏛️', indoor: '🏠',
                    beauty: '💄', kpop: '🎤', transit: '🚇' };
  var NAME_KEY = { en: 'en', ja: 'ja', tw: 'zh', cn: 'cn', es: 'en' };
  function feedDate(v) {
    var s = String(v == null ? '' : v).trim();
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s);
    if (m) return Number(m[3]) + ' ' + ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul',
      'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][Number(m[2]) - 1];
    return s;
  }
  function unlockFeedCards(res) {
    var cards = [].slice.call(document.querySelectorAll('.ktb-fcard--locked'));
    if (!cards.length) return;
    function drop(from) {
      cards.slice(from || 0).forEach(function (c) { if (c.parentNode) c.parentNode.removeChild(c); });
    }
    api.spots().then(function (data) {
      var list = Array.isArray(data) ? data
        : (data && Array.isArray(data.spots) ? data.spots : []);
      if (!list.length) { drop(0); return; }
      var L = lang(), picked = list.slice(0, cards.length), used = 0;
      picked.forEach(function (p, i) {
        var c = cards[i];
        var name = p[NAME_KEY[L] || 'en'] || p.en || p.kr || p.name || '';
        if (!name) return; /* an entry without a name keeps its card; it is dropped below */
        used = i + 1;
        var area = p.area || '';
        var d = feedDate(p.verified || p.checkedDate);
        c.className = 'ktb-fcard ktb-fcard--unlocked';
        c.innerHTML = '<div class="ktb-fcard-media" style="background:linear-gradient(150deg,#FFE3D3,#FFC9AE)">' +
          '<span aria-hidden="true">' + (CAT_EMOJI[p.cat] || '📍') + '</span></div>' +
          '<div class="ktb-fcard-body"><div class="ktb-fcard-name">' + esc(name) + '</div>' +
          '<div class="ktb-fcard-status">✓' + (d ? ' ' + esc(d) : '') + '</div>' +
          (area ? '<span class="ktb-fcard-tag">#' + esc(area) + '</span>' : '') + '</div>' +
          '<a class="ktb-fcard-link" href="/hub/nearby/#spot-' + esc(p.no) + '" aria-label="' +
          esc(name) + '"></a>';
      });
      drop(used);
    }).catch(function () { drop(0); });
  }
  function syncPaidUi(res) {
    var on = passRunning(res);
    if (!on) return;
    /* A lifetime pass has nothing left to sell: no picker, no trial form, no 24-hour
       house banner. A timed pass keeps the picker, because the banner's Extend and
       Upgrade links land on it. */
    var life = res.tier === 'lifetime';
    if (life) {
      document.querySelectorAll('[data-ktb-pass-picker]').forEach(function (el) { el.hidden = true; });
      document.querySelectorAll('[data-ktb-pass-trial]').forEach(function (el) { el.hidden = true; });
      document.querySelectorAll('#mappack .paid').forEach(function (el) { el.hidden = true; });
    }
    document.querySelectorAll('.ktb-hb').forEach(function (el) { el.hidden = true; });
    unlockFeedCards(res);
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
      renderKmlMounts(res);
      syncPaidUi(res);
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
      /* 2026-12-13 (jije audit B): one line under the native button says what it costs
         and how fast it opens — the Google-Form checklist no longer promises a trial. */
      (s.trialHint ? '<p class="ktb-pass-hint">' + esc(s.trialHint) + '</p>' : '') +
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
      '<a class="ktb-pass-secondary" href="#free-guides">' + esc(s.viewPass) + '</a></div>';
  }

  /* 2026-12-13: the /near/ pages link straight to #ktb-pass-trial. The block is
     folded by default, so a link that promises the free trial would otherwise land
     on a closed box; the hash opens it, and the picker link shows as expanded. */
  function openTrialFromHash() {
    if (location.hash !== '#ktb-pass-trial') return;
    var box = document.getElementById('ktb-pass-trial');
    if (!box || !box.hidden) return;
    box.hidden = false;
    var link = document.querySelector('.ktb-pass-trial-link');
    if (link) link.setAttribute('aria-expanded', 'true');
  }

  function init() {
    api.captureOrder(); /* G2: local only, safe in every mode */
    if (api.config().mode === 'off') return; /* mounts stay empty, no fetch */
    document.querySelectorAll('[data-ktb-pass-picker]').forEach(renderPicker);
    document.querySelectorAll('[data-ktb-pass-trial]').forEach(renderTrial);
    document.querySelectorAll('[data-ktb-pass-kml]').forEach(function (el) { paintKml(el, null); });
    wireTrialToggle();
    openTrialFromHash();
    window.addEventListener('hashchange', openTrialFromHash);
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
                       lockedCard: lockedCard, lang: lang,
                       downloadKml: downloadKml };
})();
