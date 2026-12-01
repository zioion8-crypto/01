/* KTB — "add to home screen" pill at the top of the first screen.
 *
 * One button, three behaviours:
 *   - Chromium with a captured beforeinstallprompt → the system install sheet.
 *   - iPhone / iPad Safari → one line: Share ⤴ → Add to Home Screen.
 *   - Android without a captured prompt → one line: ⋮ → Add to Home screen.
 * Already installed, or running from the home screen (standalone) → no button.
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
      ios: 'Tap <b>Share ⤴</b> at the bottom, then <b>Add to Home Screen</b>.',
      and: 'Tap <b>⋮</b> at the top right, then <b>Add to Home screen</b>.',
      desktop: 'Click the <b>install icon</b> in the address bar.'
    },
    ja: {
      label: 'ホーム画面に追加',
      ios: '<b>共有 ⤴</b> をタップして、<b>ホーム画面に追加</b>を選びます。',
      and: '右上の <b>⋮</b> をタップして、<b>ホーム画面に追加</b>を選びます。',
      desktop: 'アドレスバーの<b>インストールアイコン</b>をクリックします。'
    },
    tw: {
      label: '加到主畫面',
      ios: '點下方 <b>分享 ⤴</b>，再選 <b>加入主畫面</b>。',
      and: '點右上角 <b>⋮</b>，再選 <b>加到主畫面</b>。',
      desktop: '點網址列的<b>安裝圖示</b>。'
    },
    cn: {
      label: '添加到主屏幕',
      ios: '点下方<b>分享 ⤴</b>，再选<b>添加到主屏幕</b>。',
      and: '点右上角 <b>⋮</b>，再选<b>添加到主屏幕</b>。',
      desktop: '点地址栏的<b>安装图标</b>。'
    },
    es: {
      label: 'Añadir a inicio',
      ios: 'Toca <b>Compartir ⤴</b> abajo y luego <b>Añadir a inicio</b>.',
      and: 'Toca <b>⋮</b> arriba a la derecha y luego <b>Añadir a pantalla de inicio</b>.',
      desktop: 'Haz clic en el <b>icono de instalar</b> de la barra de direcciones.'
    }
  };

  var ua = navigator.userAgent || '';
  var deferred = null;
  var installed = false;
  var box = null, btn = null, lab = null, hint = null;

  function lang() {
    var l = (document.documentElement.getAttribute('lang') || '').toLowerCase();
    if (LANGS[l]) return LANGS[l];
    var m = document.location.pathname.match(/^\/(en|ja|tw|cn|es)(?:\/|$)/i);
    return m ? m[1].toLowerCase() : 'en';
  }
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
     right under the page header, so there the pill goes after the header. */
  function place() {
    var lead = document.querySelector('.fs-lead');
    if (lead && lead.parentNode) { lead.parentNode.insertBefore(box, lead); return; }
    var main = document.querySelector('main');
    if (main) { main.insertBefore(box, main.firstChild); return; }
    var hero = document.querySelector('header');
    if (hero && hero.parentNode) { hero.parentNode.insertBefore(box, hero.nextSibling); return; }
    if (document.body) document.body.insertBefore(box, document.body.firstChild);
  }

  function build() {
    var t = T[lang()] || T.en;
    box = document.createElement('div');
    box.className = 'ktb-install';
    box.setAttribute('hidden', '');
    box.innerHTML =
      '<button type="button" class="ktb-install-b">' +
        '<span class="ktb-install-i" aria-hidden="true">📲</span>' +
        '<span class="ktb-install-t"></span>' +
      '</button>' +
      '<p class="ktb-install-h" role="status" aria-live="polite" hidden></p>';
    btn = box.querySelector('.ktb-install-b');
    lab = box.querySelector('.ktb-install-t');
    hint = box.querySelector('.ktb-install-h');
    lab.textContent = t.label;
    btn.setAttribute('aria-label', t.label);
    btn.addEventListener('click', tap);
    if (!document.body) return;
    place();
    paint();
  }

  function paint() {
    if (!box) return;
    var t = T[lang()] || T.en;
    lab.textContent = t.label;
    btn.setAttribute('aria-label', t.label);
    if (capable()) box.removeAttribute('hidden');
    else box.setAttribute('hidden', '');
  }

  function tap() {
    var t = T[lang()] || T.en;
    track('install_button_tap', { prompt_available: !!deferred });
    if (deferred && deferred.prompt) {
      var d = deferred;
      deferred = null;
      try { d.prompt(); } catch (e) {
        showHint(isIOS() ? t.ios : t.and);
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
    showHint(isIOS() ? t.ios : (isAndroid() ? t.and : t.desktop));
  }

  function showHint(html) {
    hint.innerHTML = html;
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
