/* KTB — "add to home screen" pill at the top of the first screen.
 *
 * One button, four behaviours:
 *   - Chromium with a captured beforeinstallprompt → the system install sheet.
 *   - iPhone / iPad Safari (or Chrome on iOS) → three numbered steps
 *     (Share ⤴ → Add to Home Screen → Add), because there is no prompt to fire.
 *   - Android without a captured prompt → the ⋮ menu in two steps.
 *   - Opened inside another app's browser (Instagram, TikTok, Facebook, LINE,
 *     KakaoTalk, NAVER, WeChat, Xiaohongshu, Bilibili, Zhihu, Pinterest) → no
 *     install path exists in there at all, so the pill first gets the reader out
 *     to Safari / Chrome, then add it there. YouTube and some others ship a
 *     stock browser string we cannot see, so every set of steps also carries a
 *     one-line fallback for that case.
 * Already installed, or running from the home screen (standalone) → no button.
 *
 * A page can hand the pill a place and its own words:
 *   <div id="ktb-install-slot" data-label="…" data-force="1"></div>
 * data-label replaces the default label, data-force keeps the pill on screen even
 * where no install path exists (the arrival page's above-the-fold button).
 * In a slot the page prints its own three steps, so the pill points at them and
 * highlights them instead of printing a second copy.
 *
 * The label follows the page language, and re-renders when hub.js swaps
 * <html lang> from the language pills.
 *
 * Two events, so the funnel can be read per environment:
 *   add_to_home_click    {prompt_available, env, placement}
 *   install_howto_shown  {env, prompt_available}
 */
(function () {
  if (window.__ktbInstall) return;
  window.__ktbInstall = true;

  var LANGS = {
    en: 'en', ja: 'ja', ko: 'en', es: 'es',
    'zh-hant': 'tw', 'zh-tw': 'tw', 'zh-hans': 'cn', 'zh-cn': 'cn'
  };

  var T = {
    en: {
      label: 'Add to Home Screen',
      value: '109 places with a checked date · today\'s closures · saved places → route · 39 Korean phrases to show',
      dismiss: 'Not now',
      lead: 'iPhone / iPad',
      steps: [
        ['⤴', 'Tap <b>Share</b> in the bottom bar of your browser.'],
        ['⬇', 'Scroll down the list and tap <b>Add to Home Screen</b>.'],
        ['⊕', 'Tap <b>Add</b>. The icon lands next to your apps.']
      ],
      and: ['⋮', 'Open the <b>⋮</b> menu in Chrome, then <b>Add to Home screen</b> → <b>Add</b>.'],
      desktop: 'Click the <b>install icon</b> at the right of the address bar.',
      inappLead: 'Opened inside another app',
      inapp: [
        ['↗', 'Tap <b>⋯</b> or the <b>share icon</b> at the top of this screen.'],
        ['🌐', 'Choose <b>Open in Safari</b> — on Android, <b>Open in Chrome</b>.'],
        ['⊕', 'On the page that opens, tap <b>Add to Home Screen</b> again.']
      ],
      foot: 'No <b>Add to Home Screen</b> in that menu? Open this page in Safari or Chrome first, then add it there.',
      slotIos: 'Three taps — the steps are just below.'
    },
    ja: {
      label: 'ホーム画面に追加',
      value: '確認日つき109か所 · 今日の休み · 保存した場所→ルート · 見せる韓国語39文',
      dismiss: '今はしない',
      lead: 'iPhone / iPad',
      steps: [
        ['⤴', 'ブラウザ下のバーで<b>共有</b>をタップ。'],
        ['⬇', '一覧を下にスクロールして<b>ホーム画面に追加</b>をタップ。'],
        ['⊕', '<b>追加</b>をタップ。アプリの並びにアイコンが入ります。']
      ],
      and: ['⋮', 'Chrome の <b>⋮</b> メニューから<b>ホーム画面に追加</b>→<b>追加</b>。'],
      desktop: 'アドレスバー右の<b>インストールアイコン</b>をクリック。',
      inappLead: 'アプリ内ブラウザで開いています',
      inapp: [
        ['↗', '画面上の<b>⋯</b>または<b>共有アイコン</b>をタップ。'],
        ['🌐', '<b>Safari で開く</b>を選択（Android は<b>Chrome で開く</b>）。'],
        ['⊕', '開いたページで<b>ホーム画面に追加</b>をもう一度タップ。']
      ],
      foot: 'メニューに<b>ホーム画面に追加</b>がないときは、Safari か Chrome でこのページを開いてから追加してください。',
      slotIos: '3タップで完了。手順はすぐ下にあります。'
    },
    tw: {
      label: '加到主畫面',
      value: '109 個地點附確認日期 · 今日公休 · 收藏→路線 · 39 句可出示的韓語',
      dismiss: '先不要',
      lead: 'iPhone / iPad',
      steps: [
        ['⤴', '點瀏覽器下方的<b>分享</b>。'],
        ['⬇', '把清單往下滑，選<b>加入主畫面</b>。'],
        ['⊕', '點<b>加入</b>，圖示就會出現在 App 旁邊。']
      ],
      and: ['⋮', 'Chrome 右上 <b>⋮</b> →<b>加到主畫面</b>→<b>新增</b>。'],
      desktop: '點網址列右側的<b>安裝圖示</b>。',
      inappLead: '在其他 App 的瀏覽器開啟',
      inapp: [
        ['↗', '點畫面右上角的 <b>⋯</b> 或<b>分享圖示</b>。'],
        ['🌐', '選<b>用 Safari 開啟</b>（Android 選<b>用 Chrome 開啟</b>）。'],
        ['⊕', '在新頁面再點一次<b>加入主畫面</b>。']
      ],
      foot: '選單裡沒有「加入主畫面」時，請先用 Safari 或 Chrome 開這個頁面再加入。',
      slotIos: 'iPhone 三步完成，步驟就在下方。'
    },
    cn: {
      label: '添加到主屏幕',
      value: '109 个地点附确认日期 · 今日休息 · 收藏→路线 · 39 句可出示的韩语',
      dismiss: '先不要',
      lead: 'iPhone / iPad',
      steps: [
        ['⤴', '点浏览器下方的<b>分享</b>。'],
        ['⬇', '把列表往下滑，选<b>添加到主屏幕</b>。'],
        ['⊕', '点<b>添加</b>，图标就会出现在 App 旁边。']
      ],
      and: ['⋮', 'Chrome 右上 <b>⋮</b> →<b>添加到主屏幕</b>→<b>添加</b>。'],
      desktop: '点地址栏右侧的<b>安装图标</b>。',
      inappLead: '在 App 内置浏览器中打开',
      inapp: [
        ['↗', '点右上角的 <b>⋯</b> 或<b>分享图标</b>。'],
        ['🌐', '选<b>用 Safari 打开</b>（Android 选<b>用 Chrome 打开</b>）。'],
        ['⊕', '在新页面再点一次<b>添加到主屏幕</b>。']
      ],
      foot: '菜单里没有“添加到主屏幕”时，请先用 Safari 或 Chrome 打开本页再添加。',
      slotIos: 'iPhone 三步完成，步骤就在下方。'
    },
    es: {
      label: 'Añadir a inicio',
      value: '109 lugares con fecha de revisión · cierres de hoy · guardados → ruta · 39 frases coreanas para mostrar',
      dismiss: 'Ahora no',
      lead: 'iPhone / iPad',
      steps: [
        ['⤴', 'Toca <b>Compartir</b> en la barra de abajo del navegador.'],
        ['⬇', 'Baja por la lista y toca <b>Añadir a inicio</b>.'],
        ['⊕', 'Toca <b>Añadir</b>. El icono queda junto a tus apps.']
      ],
      and: ['⋮', 'Abre el menú <b>⋮</b> de Chrome y elige <b>Añadir a pantalla de inicio</b> → <b>Añadir</b>.'],
      desktop: 'Haz clic en el <b>icono de instalar</b> a la derecha de la barra de direcciones.',
      inappLead: 'Abierto dentro de otra app',
      inapp: [
        ['↗', 'Toca <b>⋯</b> o el <b>icono de compartir</b> arriba en esta pantalla.'],
        ['🌐', 'Elige <b>Abrir en Safari</b> (en Android, <b>Abrir en Chrome</b>).'],
        ['⊕', 'En la página que se abre, toca <b>Añadir a inicio</b> otra vez.']
      ],
      foot: '¿No aparece «Añadir a inicio» en el menú? Abre esta página en Safari o Chrome y añádela allí.',
      slotIos: 'Tres toques en iPhone: los pasos están justo debajo.'
    }
  };

  /* Browsers that are really another app's webview: no way to install from them. */
  var INAPP = /Instagram|FBAN|FBAV|FB_IAB|FB4A|Line\/|KAKAOTALK|NAVER\(|TikTok|BytedanceWebview|musical_ly|XHS|xiaohongshu|BiliApp|bilibili|Zhihu|Mafengwo|Pinterest|MicroMessenger|WeChat|Snapchat|LinkedInApp|Twitter for/i;

  var ua = navigator.userAgent || '';
  var deferred = null;
  var installed = false;
  var box = null, btn = null, lab = null, hint = null, slot = null, force = false, custom = '';
  var valEl = null, xBtn = null;
  /* Article deep link: ?install=1 (or #install) lands with the pill forced
     visible, scrolled into view and the steps already open — the reader came
     from a "put it on your home screen" link, so do not make them hunt. */
  var deeplink = /[?&]install(=1|=true)?(&|$)/.test(location.search) || location.hash === '#install';
  var SNOOZE_KEY = 'ktb.install.snoozeUntil';
  function snoozed() {
    if (deeplink || force) return false;
    try { return Date.now() < (+localStorage.getItem(SNOOZE_KEY) || 0); } catch (e) { return false; }
  }

  function lang() {
    var l = (document.documentElement.getAttribute('lang') || '').toLowerCase();
    if (LANGS[l]) return LANGS[l];
    var m = document.location.pathname.match(/^\/(en|ja|tw|cn|es)(?:\/|$)/i);
    return m ? m[1].toLowerCase() : 'en';
  }
  function t() { return T[lang()] || T.en; }
  function isIOS() {
    return /iPad|iPhone|iPod/.test(ua) ||
      (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  }
  function isAndroid() { return /Android/i.test(ua); }
  function isStandalone() {
    return (window.matchMedia && matchMedia('(display-mode: standalone)').matches) ||
      navigator.standalone === true;
  }
  /* Where the reader actually is. The install path differs by all of these, and
     only some of them can finish the job at all. */
  function env() {
    if (INAPP.test(ua)) return isIOS() ? 'ios-inapp' : (isAndroid() ? 'android-inapp' : 'inapp');
    if (isIOS()) return 'ios';
    if (isAndroid()) return 'android';
    return 'desktop';
  }
  function capable() { return !installed && !isStandalone() && (!!deferred || isIOS() || isAndroid()); }
  function track(name, extra) {
    if (window.gtag) {
      var p = { language: (document.documentElement.getAttribute('lang') || lang()) };
      if (extra) for (var k in extra) p[k] = extra[k];
      gtag('event', name, p);
    }
  }

  /* First screen. A page with its own #ktb-install-slot puts the pill exactly
     there (the six homes and the arrival pages carry one). Without a slot: the
     home pages anchor under the P2 header (header.kh-top, see below); other pages
     go above the three free tools ("Start here · three free tools") when the
     .fs-lead line heads the first screen, else top of <main>, else under the
     first <header>. */
  function place() {
    if (slot) { slot.appendChild(box); return; }
    /* 2026-12-17 P3-INSTALL-PILL-POS: the six homes open with the P2 header
       (header.kh-top: date, "N places open now", solo switch, three tiles,
       search, chips). The "Start here" .fs-lead line that used to head the first
       screen now sits under the P2 feed, ~3,800px down the page, so anchoring
       the pill to it put the button off the first screen. On a home page the
       pill now goes right below kh-top — still inside the first screen (390x844)
       and before the share bar — and every other page keeps its old anchors. */
    var kh = document.querySelector('header.kh-top');
    if (kh && kh.parentNode) { kh.parentNode.insertBefore(box, kh.nextSibling); return; }
    var lead = document.querySelector('.fs-lead');
    if (lead && lead.parentNode) { lead.parentNode.insertBefore(box, lead); return; }
    var main = document.querySelector('main');
    if (main) { main.insertBefore(box, main.firstChild); return; }
    var hero = document.querySelector('header');
    if (hero && hero.parentNode) { hero.parentNode.insertBefore(box, hero.nextSibling); return; }
    if (document.body) document.body.insertBefore(box, document.body.firstChild);
  }

  function build() {
    box = document.createElement('div');
    box.className = 'ktb-install';
    box.setAttribute('hidden', '');
    box.innerHTML =
      '<button type="button" class="ktb-install-b">' +
        '<span class="ktb-install-i" aria-hidden="true">📲</span>' +
        '<span class="ktb-install-t"></span>' +
      '</button>' +
      '<button type="button" class="ktb-install-x" aria-label="">×</button>' +
      '<div class="ktb-install-v"></div>' +
      '<div class="ktb-install-h" role="status" aria-live="polite" hidden></div>';
    btn = box.querySelector('.ktb-install-b');
    lab = box.querySelector('.ktb-install-t');
    hint = box.querySelector('.ktb-install-h');
    valEl = box.querySelector('.ktb-install-v');
    xBtn = box.querySelector('.ktb-install-x');
    xBtn.addEventListener('click', function () {
      try { localStorage.setItem(SNOOZE_KEY, String(Date.now() + 14 * 864e5)); } catch (e) {}
      track('install_dismissed', { env: env() });
      box.setAttribute('hidden', '');
    });
    btn.addEventListener('click', tap);
    if (!document.body) return;
    place();
    paint();
  }

  function paint() {
    if (!box) return;
    var label = custom || t().label;
    lab.textContent = label;
    btn.setAttribute('aria-label', label);
    if (valEl) valEl.textContent = t().value || '';
    if (xBtn) { xBtn.setAttribute('aria-label', t().dismiss || 'Not now'); xBtn.hidden = deeplink || force; }
    if (snoozed()) { box.setAttribute('hidden', ''); return; }
    if ((force || deeplink) ? !installed && !isStandalone() : capable()) box.removeAttribute('hidden');
    else box.setAttribute('hidden', '');
  }

  function stepsHtml(list, one) {
    var html = '<ol class="ktb-steps' + (one ? ' one' : '') + '">';
    for (var i = 0; i < list.length; i++) {
      var n = one ? '<span class="ktb-step-i" aria-hidden="true">' + list[i][0] + '</span>'
                  : '<span class="ktb-step-n" aria-hidden="true">' + (i + 1) + '</span>' +
                    '<span class="ktb-step-i" aria-hidden="true">' + list[i][0] + '</span>';
      html += '<li class="ktb-step">' + n +
        '<span class="ktb-step-t">' + list[i][1] + '</span></li>';
    }
    return html + '</ol>';
  }

  function tap() {
    var e = env();
    track('add_to_home_click', {
      prompt_available: !!deferred,
      env: e,
      placement: slot ? 'slot' : 'pill'
    });
    if (deferred && deferred.prompt) {
      var d = deferred;
      deferred = null;
      try { d.prompt(); } catch (err) {
        showSteps(isIOS() ? 'ios' : (isAndroid() ? 'android' : 'desktop'));
        return;
      }
      if (d.userChoice && d.userChoice.then) {
        d.userChoice.then(function (c) {
          track('install_prompt_result', { outcome: (c && c.outcome) || 'unknown' });
          if (c && c.outcome === 'accepted') hide();
          else paint();
        });
      }
      return;
    }
    showSteps(isIOS() ? 'ios' : (isAndroid() ? 'android' : 'desktop'));
  }

  /* The tap must always answer with something the reader can act on. Inside a
     page's own slot the three steps are already printed next to the button, so
     there the pill highlights them rather than repeating them. */
  function showSteps(kind) {
    var L = t();
    var e = env();
    var html = '';
    if (e === 'ios-inapp' || e === 'android-inapp' || e === 'inapp') {
      html = '<p class="ktb-install-l">' + L.inappLead + '</p>' + stepsHtml(L.inapp) +
        '<p class="ktb-install-f">' + L.foot + '</p>';
    } else if (kind === 'ios') {
      if (slot && highlightStatic()) {
        html = '<p class="ktb-install-f">' + L.slotIos + '</p>';
      } else {
        html = '<p class="ktb-install-l">' + L.lead + '</p>' + stepsHtml(L.steps) +
          '<p class="ktb-install-f">' + L.foot + '</p>';
      }
    } else if (kind === 'android') {
      html = stepsHtml([L.and], true) + '<p class="ktb-install-f">' + L.foot + '</p>';
    } else {
      html = '<p class="ktb-install-l">' + L.desktop + '</p>';
    }
    hint.innerHTML = html;
    hint.removeAttribute('hidden');
    track('install_howto_shown', { env: e, prompt_available: !!deferred });
  }

  function highlightStatic() {
    var list = document.querySelector('.staticsteps');
    if (!list) return false;
    list.classList.remove('ktb-hl');
    void list.offsetWidth;
    list.classList.add('ktb-hl');
    setTimeout(function () { list.classList.remove('ktb-hl'); }, 3200);
    if (list.scrollIntoView) {
      try { list.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); } catch (err) { list.scrollIntoView(); }
    }
    return true;
  }

  function hide() {
    installed = true;
    if (box) box.setAttribute('hidden', '');
  }

  window.addEventListener('beforeinstallprompt', function (e) {
    if (e && e.preventDefault) e.preventDefault();
    deferred = e;
    paint();
  });
  window.addEventListener('appinstalled', function () {
    track('install_prompt_result', { outcome: 'appinstalled' });
    hide();
  });

  function boot() {
    /* Pages that carry the pill get the worker too, so installability does not
       depend on having visited a home page first. Passive worker, no cache. */
    if ('serviceWorker' in navigator) {
      try { navigator.serviceWorker.register('/sw.js').catch(function () {}); } catch (e) {}
    }
    slot = document.getElementById('ktb-install-slot');
    if (slot) {
      custom = slot.getAttribute('data-label') || '';
      force = slot.getAttribute('data-force') === '1';
    }
    build();
    if (deeplink && !isStandalone()) {
      track('install_deeplink_landing', { env: env(), prompt_available: !!deferred });
      if (box && box.scrollIntoView) {
        try { box.scrollIntoView({ block: 'center', behavior: 'smooth' }); } catch (e) { box.scrollIntoView(); }
      }
      /* No prompt can fire without a tap, so open the steps now; on Chromium
         the button above them fires the system sheet in one tap. */
      showSteps(isIOS() ? 'ios' : (isAndroid() ? 'android' : 'desktop'));
    }
    if (window.MutationObserver) {
      new MutationObserver(paint)
        .observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();

/* Analytics repair 2026-12-22: load GA4/CF beacon + unified events once. */
(function(){if(window.__ktbAnalytics)return;var s=document.createElement('script');s.defer=true;s.src='/assets/ktb-analytics.js?v=20261230a';document.head.appendChild(s);})();

(function(){if(window.__ktbShare)return;var s=document.createElement('script');s.defer=true;s.src='/assets/ktb-share.js?v=20261230a';document.head.appendChild(s);})();

;(function(){var s=document.createElement('script');s.src='/assets/ktb-map-bridge.js?v=20261230a';s.defer=true;document.head.appendChild(s);})();
