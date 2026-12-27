/* KTB — the two English blocks every page carries, in the reader's language.

   The house banner (.ktb-hb) and the legal footer (footer.ktb-legal) ship as
   plain HTML, identically, on every page. That is the right way for a crawler
   and for the script-free Chinese copies — but on a /ja/, /tw/, /cn/ or /es/
   screen they were the last English left, which two persona tests in a row
   pointed at.

   This file paints those two blocks from the page's own <html lang> (or ?lang=),
   once at load and again whenever a tool switches the language. It writes only
   into .ktb-hb-* and footer.ktb-legal nav/p; nothing else on the page is touched,
   and every page it is added to is already a script page.

   The four footer links keep their hrefs: the label is looked up by address, so
   adding a link later leaves it alone instead of mislabelling it.
*/
(function () {
  if (window.__ktbStaticI18n) return;
  window.__ktbStaticI18n = true;

  var S = {
    en: {
      hbK: '109 places · 39 lines · all free',
      hbT: 'Seoul, Busan, Jeju — every place free, no sign-up',
      hbS: 'No pass · no account · the 109-pin map file (.kml) is free too',
      hbGo: 'Open the 109 →',
      privacy: 'Privacy Policy', terms: 'Terms', about: 'About', contact: 'Contact',
      navA: 'Site information',
      sitB: 'Booking — flight, bed, ride', sitP: 'The 109 places', sitT: 'All free tools',
      aff: '<b>Affiliate disclosure:</b> some booking links on this page (Klook, KKday, Trip.com, GetYourGuide, Creatrip, Rakuten Advertising) are affiliate links — if you book through one, we may earn a small commission and the price you pay stays the same. Everything is free: all 109 places, the 39 Korean phrases, the map file and every tool — no pass, no account, no payment. The site runs on these affiliate links.',
      ads: '<b>No ad scripts:</b> this site carries no advertising network and writes no ad cookie — no page loads an ad script. It stays free through the affiliate links, each marked as sponsored where it appears. Details in the <a href="/privacy.html">Privacy Policy</a>.'
    },
    es: {
      hbK: '109 lugares · 39 frases · todo gratis',
      hbT: 'Seúl, Busan, Jeju: todos los lugares, gratis, sin registro',
      hbS: 'Sin pase · sin cuenta · el mapa de 109 puntos (.kml) también es gratis',
      hbGo: 'Abrir los 109 →',
      privacy: 'Privacidad', terms: 'Condiciones', about: 'Quiénes somos', contact: 'Contacto',
      navA: 'Información del sitio',
      sitB: 'Reservas: vuelo, hotel, transporte', sitP: 'Los 109 lugares', sitT: 'Todas las herramientas gratis',
      aff: '<b>Aviso de afiliación:</b> algunos enlaces de reserva de esta página (Klook, KKday, Trip.com, GetYourGuide, Creatrip, Rakuten Advertising) son enlaces de afiliado: si reservas desde uno, podemos ganar una pequeña comisión y el precio que pagas sigue siendo el mismo. Todo es gratis: los 109 lugares, las 39 frases en coreano, el archivo de mapa y todas las herramientas — sin pase, sin cuenta y sin pago. El sitio funciona con estos enlaces de afiliado.',
      ads: '<b>Sin scripts de publicidad:</b> este sitio no tiene red publicitaria ni escribe cookies de anuncios; ninguna página carga un script de anuncios. Se mantiene gratis con los enlaces de afiliado, marcados como patrocinados donde aparecen. Detalles en la <a href="/privacy.html">política de privacidad</a>.'
    },
    ja: {
      hbK: '109か所 · 39フレーズ · すべて無料',
      hbT: 'ソウル・釜山・済州 — どの場所も無料、登録不要',
      hbS: 'パス不要 · アカウント不要 · 109ピンの地図ファイル（.kml）も無料',
      hbGo: '109か所を開く →',
      privacy: 'プライバシーポリシー', terms: '利用規約', about: '運営について', contact: 'お問い合わせ',
      navA: 'サイト情報',
      sitB: '予約（航空券・宿・交通）', sitP: '109か所のリスト', sitT: '無料ツール一覧',
      aff: '<b>アフィリエイト表記：</b>このページの一部の予約リンク（Klook・KKday・Trip.com・GetYourGuide・Creatrip・Rakuten Advertising）はアフィリエイトリンクです。そこから予約すると当サイトに少額の手数料が入り、あなたの支払う価格は変わりません。すべて無料です。109か所、韓国語39フレーズ、地図ファイル、すべてのツール——パス不要・アカウント不要・支払い不要。運営はこのアフィリエイトリンクで成り立っています。',
      ads: '<b>広告スクリプトなし：</b>当サイトは広告ネットワークを持たず、広告Cookieも書きません。広告スクリプトを読み込むページはありません。アフィリエイトリンクで無料を続けており、各リンクにはスポンサー表示があります。詳細は<a href="/privacy.html">プライバシーポリシー</a>へ。'
    },
    tw: {
      hbK: '109 處 · 39 句 · 全部免費',
      hbT: '首爾、釜山、濟州 — 每一處都免費，免註冊',
      hbS: '免通行證 · 免帳號 · 109 釘點地圖檔（.kml）也免費',
      hbGo: '打開 109 處 →',
      privacy: '隱私權政策', terms: '服務條款', about: '關於本站', contact: '聯絡我們',
      navA: '網站資訊',
      sitB: '預訂（機票・住宿・交通）', sitP: '109 處地點', sitT: '全部免費工具',
      aff: '<b>聯盟連結說明：</b>本頁部分預訂連結（Klook、KKday、Trip.com、GetYourGuide、Creatrip、Rakuten Advertising）為聯盟連結，透過它們預訂時本站可能獲得少量佣金，你付的價格不變。全部免費：109 處、39 句韓語、地圖檔與所有工具——免通行證、免帳號、免付款。本站靠這些聯盟連結維持運作。',
      ads: '<b>沒有廣告腳本：</b>本站沒有廣告聯播網，也不寫廣告 Cookie，沒有任何頁面載入廣告腳本。網站靠聯盟連結維持免費，每個連結都標示為贊助。詳見<a href="/privacy.html">隱私權政策</a>。'
    },
    cn: {
      hbK: '109 处 · 39 句 · 全部免费',
      hbT: '首尔、釜山、济州 — 每一处都免费，免注册',
      hbS: '免通行证 · 免账号 · 109 钉点地图文件（.kml）也免费',
      hbGo: '打开 109 处 →',
      privacy: '隐私政策', terms: '服务条款', about: '关于本站', contact: '联系我们',
      navA: '网站信息',
      sitB: '预订（机票・住宿・交通）', sitP: '109 处地点', sitT: '全部免费工具',
      aff: '<b>联盟链接说明：</b>本页部分预订链接（Klook、KKday、Trip.com、GetYourGuide、Creatrip、Rakuten Advertising）为联盟链接，通过这些链接预订时本站可能获得少量佣金，你付的价格不变。全部免费：109 处、39 句韩语、地图文件与所有工具——免通行证、免账号、免付款。本站依靠这些联盟链接维持运营。',
      ads: '<b>没有广告脚本：</b>本站没有广告网络，也不写广告 Cookie，没有任何页面加载广告脚本。网站依靠联盟链接维持免费，每个链接都标注为赞助。详见<a href="/privacy.html">隐私政策</a>。'
    }
  };

  var LANGS = { en: 'en', ko: 'en', ja: 'ja', es: 'es', tw: 'tw', 'zh-hant': 'tw', 'zh-tw': 'tw', cn: 'cn', 'zh-hans': 'cn', 'zh-cn': 'cn', zh: 'cn' };

  function lang() {
    var q = (location.search.match(/[?&]lang=(en|ja|tw|cn|es)\b/) || [])[1];
    if (q) return q;
    var l = (document.documentElement.getAttribute('lang') || '').toLowerCase();
    if (LANGS[l]) return LANGS[l];
    var m = location.pathname.match(/^\/(en|ja|tw|cn|es)(?:\/|$)/);
    if (m) return m[1];
    if (location.hostname.indexOf('cn.') === 0) return 'cn';
    return 'en';
  }

  /* A hub screen switches language in place and never touches the address, so ?lang=
     in the URL is only the first guess: after a switch the <html lang> the page sets
     is the live answer. Reading the address forever would paint the banner and the
     footer in the language the page was opened in (2026-12-15). */
  var live = null;
  function current() { return live || lang(); }

  /* The two blocks as the page shipped them: switching back to English puts them back,
     so ES → EN does not leave the Spanish banner and footer painted over the English
     ones (2026-12-15). A page that is opened in a non-English language is captured with
     an empty snapshot — its markup is not the English one any more — so English is
     then painted from S.en instead of restored. */
  var original = null;
  function capture() {
    if (original) return;
    if (current() !== 'en') { original = { hb: null, hbHref: null, foot: null, navA: null }; return; }
    var hb = document.querySelector('.ktb-hb');
    var foot = document.querySelector('footer.ktb-legal');
    var nav = foot ? foot.querySelector('nav') : null;
    original = {
      hb: hb ? hb.innerHTML : null,
      hbHref: hb ? hb.getAttribute('href') : null,
      foot: foot ? foot.innerHTML : null,
      navA: nav ? nav.getAttribute('aria-label') : null
    };
  }
  function restore() {
    var hb = document.querySelector('.ktb-hb');
    var foot = document.querySelector('footer.ktb-legal');
    if (hb && original.hb != null) {
      hb.innerHTML = original.hb;
      /* the banner's href sits on the <a> itself, so putting the markup back does
         not put the address back — ES → EN has to undo that one by hand. */
      if (original.hbHref != null) hb.setAttribute('href', original.hbHref);
    }
    if (foot && original.foot != null) {
      foot.innerHTML = original.foot;
      var nav = foot.querySelector('nav');
      if (nav && original.navA != null) nav.setAttribute('aria-label', original.navA);
    }
  }

  /* 2026-12-15 (P3-CROSSLINK): the banner and the footer row were painted in the
     reader's language while their hrefs stayed English, so a reader on /tools/?lang=cn
     who tapped 「109 处地点」 landed on the English list. The two hubs that keep a
     static page per language now follow the language of the label. /tools/ has one
     address (?lang= is disallowed in robots.txt), so it keeps its href.
     Matched by path, so a link added later is left alone. */
  function localizeHref(a, L) {
    var href = a.getAttribute('href');
    if (!href) return;
    var m = String(href).match(/^(\/hub\/(?:nearby|booking)\/)(?:(?:en|ja|tw|cn|es)\/)?$/);
    if (!m) return;
    a.setAttribute('href', L === 'en' ? m[1] : m[1] + L + '/');
  }
  /* run on every paint, at both exits: the banner anchor survives a footer restore
     (its href is on the <a> itself, not inside the markup being put back), so the
     address has to be set from the language each time rather than trusted to be
     whatever the previous language left there. */
  function localizeAll(L) {
    var hb = document.querySelector('.ktb-hb');
    if (hb) localizeHref(hb, L);
    var as = document.querySelectorAll('footer.ktb-legal p.ktb-sitenav a');
    for (var i = 0; i < as.length; i++) localizeHref(as[i], L);
  }

  function paint() {
    var L = current(), s = S[L] || S.en;
    capture();
    if (L === 'en') { restore(); if (original.foot != null) { localizeAll(L); return; } }

    var hb = document.querySelector('.ktb-hb');
    if (hb) {
      var k = hb.querySelector('.ktb-hb-k'), t = hb.querySelector('.ktb-hb-t'),
          d = hb.querySelector('.ktb-hb-s'), go = hb.querySelector('.ktb-hb-go');
      if (k) k.textContent = s.hbK;
      if (t) t.textContent = s.hbT;
      if (d) d.textContent = s.hbS;
      if (go) go.textContent = s.hbGo;
      var ks = hb.querySelectorAll('.ktb-hb-k'), ts = hb.querySelectorAll('.ktb-hb-t'),
          ds = hb.querySelectorAll('.ktb-hb-s'), gos = hb.querySelectorAll('.ktb-hb-go');
      for (var i = 0; i < ks.length; i++) ks[i].textContent = s.hbK;
      for (var j = 0; j < ts.length; j++) ts[j].textContent = s.hbT;
      for (var m = 0; m < ds.length; m++) ds[m].textContent = s.hbS;
      for (var n = 0; n < gos.length; n++) gos[n].textContent = s.hbGo;
    }

    var foot = document.querySelector('footer.ktb-legal');
    if (foot) {
      /* P2-1 (2026-12-15): the nav carried aria-label="Site information" in English on
         every page, so a screen reader announced the footer in a language the page was
         not in. */
      var nav = foot.querySelector('nav');
      if (nav && s.navA) nav.setAttribute('aria-label', s.navA);
      var map = { '/privacy.html': 'privacy', '/terms.html': 'terms', '/about.html': 'about', '/contact.html': 'contact' };
      var as = foot.querySelectorAll('nav a');
      for (var a = 0; a < as.length; a++) {
        var key = map[as[a].getAttribute('href')];
        if (key) as[a].textContent = s[key];
      }
      /* 2026-12-15 — the row under the legal text (Booking · The 109 places · All
         free tools) is a third <p> that nothing painted, so it stayed English on
         /tools/ and the other script screens in all five languages. Labelled by
         href, like the four links above, so a new href is left alone. */
      var smap = { '/hub/booking/': 'sitB', '/hub/nearby/': 'sitP', '/tools/': 'sitT' };
      var sl = foot.querySelectorAll('p.ktb-sitenav a');
      for (var q = 0; q < sl.length; q++) {
        /* the label is looked up by the address, and the address now changes with the
           language, so strip a language segment first — otherwise a second switch
           (ES → CN) finds no key and leaves the Spanish label in place. */
        var raw = sl[q].getAttribute('href') || '';
        var base = raw.replace(/\/(?:en|ja|tw|cn|es)\/$/, '/');
        var sk = smap[raw] || smap[base];
        if (sk && s[sk]) sl[q].textContent = s[sk];
      }
      var ps = foot.querySelectorAll('p');
      if (ps.length) ps[0].innerHTML = s.aff;
      if (ps.length > 1) ps[1].innerHTML = s.ads;
    }
    localizeAll(L);
  }

  function boot() {
    live = lang();
    paint();
    if (window.MutationObserver) {
      new MutationObserver(function () {
        var l = (document.documentElement.getAttribute('lang') || '').toLowerCase();
        if (LANGS[l]) live = LANGS[l];
        paint();
      }).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
    }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', paint);
  }
  boot();
})();
