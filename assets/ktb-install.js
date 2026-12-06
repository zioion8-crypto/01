/* KTB — "add to home screen" pill at the top of the first screen.
 *
 * One button, three behaviours:
 *   - Chromium with a captured beforeinstallprompt → the system install sheet.
 *   - iPhone / iPad Safari → three numbered steps (Share ⤴ → Add to Home Screen → Add),
 *     because there is no prompt to fire and one line of text was not enough.
 *   - Android without a captured prompt → the ⋮ menu in two steps.
 * Already installed, or running from the home screen (standalone) → no button.
 *
 * A page can hand the pill a place and its own words:
 *   <div id="ktb-install-slot" data-label="…" data-force="1"></div>
 * data-label replaces the default label, data-force keeps the pill on screen even
 * where no install path exists (the arrival page's above-the-fold button).
 *
 * The label follows the page language, and re-renders when hub.js swaps
 * <html lang> from the language pills.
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
      lead: 'iPhone / iPad · Safari',
      steps: [
        ['⤴', 'Tap <b>Share</b> in the bar at the bottom of Safari.'],
        ['⬇', 'Scroll down the list and tap <b>Add to Home Screen</b>.'],
        ['⊕', 'Tap <b>Add</b>. The icon lands next to your apps.']
      ],
      and: ['⋮', 'Open the <b>⋮</b> menu in Chrome, then <b>Add to Home screen</b> → <b>Add</b>.'],
      desktop: 'Click the <b>install icon</b> at the right of the address bar.'
    },
    ja: {
      label: 'ホーム画面に追加',
      lead: 'iPhone / iPad · Safari',
      steps: [
        ['⤴', 'Safari の下のバーで<b>共有</b>をタップ。'],
        ['⬇', '一覧を下にスクロールして<b>ホーム画面に追加</b>をタップ。'],
        ['⊕', '<b>追加</b>をタップ。アプリの並びにアイコンが入ります。']
      ],
      and: ['⋮', 'Chrome の <b>⋮</b> メニューから<b>ホーム画面に追加</b>→<b>追加</b>。'],
      desktop: 'アドレスバー右の<b>インストールアイコン</b>をクリック。'
    },
    tw: {
      label: '加到主畫面',
      lead: 'iPhone / iPad · Safari',
      steps: [
        ['⤴', '點 Safari 下方的<b>分享</b>。'],
        ['⬇', '把清單往下滑，選<b>加入主畫面</b>。'],
        ['⊕', '點<b>加入</b>，圖示就會出現在 App 旁邊。']
      ],
      and: ['⋮', 'Chrome 右上 <b>⋮</b> →<b>加到主畫面</b>→<b>新增</b>。'],
      desktop: '點網址列右側的<b>安裝圖示</b>。'
    },
    cn: {
      label: '添加到主屏幕',
      lead: 'iPhone / iPad · Safari',
      steps: [
        ['⤴', '点 Safari 下方的<b>分享</b>。'],
        ['⬇', '把列表往下滑，选<b>添加到主屏幕</b>。'],
        ['⊕', '点<b>添加</b>，图标就会出现在 App 旁边。']
      ],
      and: ['⋮', 'Chrome 右上 <b>⋮</b> →<b>添加到主屏幕</b>→<b>添加</b>。'],
      desktop: '点地址栏右侧的<b>安装图标</b>。'
    },
    es: {
      label: 'Añadir a inicio',
      lead: 'iPhone / iPad · Safari',
      steps: [
        ['⤴', 'Toca <b>Compartir</b> en la barra de abajo de Safari.'],
        ['⬇', 'Baja por la lista y toca <b>Añadir a inicio</b>.'],
        ['⊕', 'Toca <b>Añadir</b>. El icono queda junto a tus apps.']
      ],
      and: ['⋮', 'Abre el menú <b>⋮</b> de Chrome y elige <b>Añadir a pantalla de inicio</b> → <b>Añadir</b>.'],
      desktop: 'Haz clic en el <b>icono de instalar</b> a la derecha de la barra de direcciones.'
    }
  };

  var ua = navigator.userAgent || '';
  var deferred = null;
  var installed = false;
  var box = null, btn = null, lab = null, hint = null, slot = null, force = false, custom = '';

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
  function capable() { return !installed && !isStandalone() && (!!deferred || isIOS() || isAndroid()); }
  function track(name, extra) {
    if (window.gtag) {
      var p = { language: (document.documentElement.getAttribute('lang') || lang()) };
      if (extra) for (var k in extra) p[k] = extra[k];
      gtag('event', name, p);
    }
  }

  /* First screen, directly above the three free tools ("Start here · three free
     tools" / "1·2·3 도구"). The hub keeps the tools inside <main>, so the pill
     opens main; /en/, /cn/, /ja/, /tw/ and /es/ have no <main> and the tools sit
     right under the page header, so there the pill goes after the header.
     A page with its own #ktb-install-slot puts the pill exactly there. */
  function place() {
    if (slot) { slot.appendChild(box); return; }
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
      '<div class="ktb-install-h" role="status" aria-live="polite" hidden></div>';
    btn = box.querySelector('.ktb-install-b');
    lab = box.querySelector('.ktb-install-t');
    hint = box.querySelector('.ktb-install-h');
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
    if (force ? !installed && !isStandalone() : capable()) box.removeAttribute('hidden');
    else box.setAttribute('hidden', '');
  }

  function tap() {
    track('install_button_tap', { prompt_available: !!deferred });
    if (deferred && deferred.prompt) {
      var d = deferred;
      deferred = null;
      try { d.prompt(); } catch (e) {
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

  function showSteps(kind) {
    /* A page with its own slot already prints the three steps next to the button
       (the arrival page does), so the pill adds no second copy of them. */
    if (slot) return;
    var L = t();
    if (kind === 'ios') {
      var html = '<p class="ktb-install-l">' + L.lead + '</p><ol class="ktb-steps">';
      for (var i = 0; i < L.steps.length; i++) {
        html += '<li class="ktb-step"><span class="ktb-step-n" aria-hidden="true">' +
          (i + 1) + '</span><span class="ktb-step-i" aria-hidden="true">' +
          L.steps[i][0] + '</span><span class="ktb-step-t">' + L.steps[i][1] + '</span></li>';
      }
      hint.innerHTML = html + '</ol>';
    } else if (kind === 'android') {
      hint.innerHTML = '<ol class="ktb-steps one"><li class="ktb-step">' +
        '<span class="ktb-step-i" aria-hidden="true">' + L.and[0] + '</span>' +
        '<span class="ktb-step-t">' + L.and[1] + '</span></li></ol>';
    } else {
      hint.innerHTML = '<p class="ktb-install-l">' + L.desktop + '</p>';
    }
    hint.removeAttribute('hidden');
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
    slot = document.getElementById('ktb-install-slot');
    if (slot) {
      custom = slot.getAttribute('data-label') || '';
      force = slot.getAttribute('data-force') === '1';
    }
    build();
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
