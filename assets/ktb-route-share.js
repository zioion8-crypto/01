/* KTB 767 P1+내앱저장 A안 — 동선·구매·도구 공유(#r=1.) + 원클릭 복제 + 패키지 배지 (2026-12-20 회장님 승인)
   100% 무료·무가입·서버 전송 없음. 해시는 서버로 가지 않는다.
   기존 ?spots= 링크와 day_route_share 이벤트는 그대로 둔다(하위호환).
   798 2단계(2026-12-28): 동행자 수정·재전송(fork) + 동선 카드 PNG(1080x1350/1080x1920, 5개 언어). */
(function () {
  'use strict';
  var FAV='ktbhub.favs.v1',PLAN='ktb.dayPlan.v1',KIT='ktb.routeKit.v1',UNDO='ktb.routeKit.undo.v1',BUY='ktb.myapp.buy.v1',TOOLS='ktb.tools.recent.v1';
  var BUYL={esim:'eSIM',arex:'AREX',pickup:'Airport pickup',luggage:'Luggage storage',tickets:'Tickets',tower:'N Seoul Tower ticket',climate:'Climate Card',locker:'Locker'};
  var TOOLSL={tmoney:'T-money calc',speak:'39 phrases',order:'Order card',night:'Night arrival',rain:'Rain plan',arrival:'Arrival checklist',subway:'Subway fare'};
  var AFF = { /* assets/ktb-day-plan.js 검증 링크 재사용 */
    esim: 'https://airalo.tp.st/xsyqoCch', pickup: 'https://tp.st/UGLqaGLU',
    arex: 'https://klook.tp.st/Sk58hvPT', luggage: 'https://radicalstorage.tp.st/t9WlSEgQ',
    towerKlook: 'https://klook.tp.st/FrECEveT', towerKkday: 'https://kkday.tp.st/WRTFqVzn',
    todo: 'https://www.anrdoezrs.net/click-101945522-15735051?sid=ktb-dayplan-todo&url=https%3A%2F%2Fwww.trip.com%2Fthings-to-do%2Fexperiences%2Fseoul%2F'
  };
  var path = location.pathname;
  var isCnHost = location.hostname === 'cn.koreatravelbible.com';
  var lang = isCnHost || /\/cn\//.test(path) || /^zh-(cn|hans)/i.test(document.documentElement.lang || '') ? 'cn' : /\/ja\//.test(path) ? 'ja' : /\/tw\//.test(path) ? 'tw' : /\/es\//.test(path) ? 'es' : 'en';
  var lp = lang === 'en' || lang === 'cn' ? '' : '/' + lang;
  var toolBase = lang === 'cn' ? 'https://cn.koreatravelbible.com' : lp;
  var L = {
    en: { title: 'My 3-Day Seoul Trip', shared: 'Route sent by your travel buddy', days: '{d} days · {n} places', clone: 'Save & apply to my plan', merge: 'Add & merge', fresh: 'Start fresh with this route', cur: 'You have {a} saved · {o} overlap → merge {m} / fresh {f}', done: 'Saved to your plan.', undo: 'Undo', share: 'Share this route', copied: 'Link copied', bad: 'This link could not be read.', board: 'See the 109-place live board', closed: 'Closed today in this route: {list}', src: 'Source: {src}', kit: 'Tools & kit that travel with this route', shareMine: 'Share my saved route', day: 'Day {n}' },
    ja: { title: '私のソウル3日間コース', shared: '同行者が送ったコース', days: '{d}日間 · {n}か所', clone: '自分の予定に保存・適用', merge: '追加して合体', fresh: 'このコースで新規開始', cur: '保存済み{a}か所 · 重複{o} → 合体{m} / 新規{f}', done: '予定に保存しました。', undo: '元に戻す', share: 'このコースを共有', copied: 'リンクをコピーしました', bad: 'このリンクは読み取れませんでした。', board: '109か所ライブ表を見る', closed: 'このコースで本日休業：{list}', src: '出典：{src}', kit: 'このコースについてくる道具・準備物', shareMine: '保存したコースを共有', day: 'Day {n}' },
    tw: { title: '我的首爾3天2夜路線', shared: '同行者傳來的路線', days: '{d} 天 · {n} 處', clone: '儲存並套用到我的行程', merge: '加入合併', fresh: '用這條路線重新開始', cur: '已儲存 {a} 處 · 重疊 {o} → 合併 {m} / 重新 {f}', done: '已儲存到你的行程。', undo: '復原', share: '分享這條路線', copied: '已複製連結', bad: '無法讀取這個連結。', board: '看109處即時表', closed: '這條路線今天休息：{list}', src: '來源：{src}', kit: '跟著這條路線走的工具與準備物', shareMine: '分享我儲存的路線', day: 'Day {n}' },
    cn: { title: '我的首尔3天2夜路线', shared: '同行者发来的路线', days: '{d} 天 · {n} 处', clone: '保存并应用到我的行程', merge: '加入合并', fresh: '用这条路线重新开始', cur: '已保存 {a} 处 · 重叠 {o} → 合并 {m} / 重新 {f}', done: '已保存到你的行程。', undo: '撤销', share: '分享这条路线', copied: '已复制链接', bad: '无法读取这个链接。', board: '看109处实时表', closed: '这条路线今天休息：{list}', src: '来源：{src}', kit: '跟着这条路线走的工具与准备物', shareMine: '分享我保存的路线', day: 'Day {n}' },
    es: { title: 'Mi viaje de 3 días a Seúl', shared: 'Ruta enviada por tu acompañante', days: '{d} días · {n} lugares', clone: 'Guardar y aplicar a mi plan', merge: 'Añadir y fusionar', fresh: 'Empezar de nuevo con esta ruta', cur: 'Tienes {a} guardados · {o} repetidos → fusionar {m} / nuevo {f}', done: 'Guardado en tu plan.', undo: 'Deshacer', share: 'Compartir esta ruta', copied: 'Enlace copiado', bad: 'No se pudo leer este enlace.', board: 'Ver el tablero en vivo de 109 lugares', closed: 'Cerrado hoy en esta ruta: {list}', src: 'Fuente: {src}', kit: 'Herramientas y kit que viajan con esta ruta', shareMine: 'Compartir mi ruta guardada', day: 'Día {n}' }
  };
  var BX={en:['Buy & prep','Went to book','Bought ✓ (self-checked)','Prep item','Tools used on this route','Save to my app'],ja:['購入・準備','予約しに行った項目','購入完了 ✓（自己チェック）','準備物','このコースで使った道具','自分のアプリに保存'],tw:['購買·準備','去預訂的項目','已購買 ✓（自行勾選）','準備物','這條路線用過的工具','儲存到我的App'],cn:['购买·准备','去预订的项目','已购买 ✓（自行勾选）','准备物','这条路线用过的工具','保存到我的App'],es:['Compra y preparación','Fuiste a reservar','Comprado ✓ (marcado por ti)','Para preparar','Herramientas usadas en esta ruta','Guardar en mi app']};
  var KITL = {
    esim: ['eSIM', AFF.esim], arex: ['AREX', AFF.arex], pickup: ['Airport pickup', AFF.pickup],
    luggage: ['Luggage storage', AFF.luggage], tickets: ['Tickets', AFF.todo],
    tmoney: ['T-money calc', toolBase + '/tools/subway-cost-calc/'],
    speak: ['39 phrases', '/hub/speak/'],
    order: ['Order card', toolBase + '/tools/order-card/'],
    night: ['Night arrival', '/tools/night-arrival/'], rain: ['Rain plan', toolBase + '/tools/day-route/?rain=1']
  };

  /* 798 stage 2 copy: fork editor + route card. */
  var FL = {
    en: { fork:'Edit & resend', forkShare:'Share my version', forkNote:'Your edit makes a new link. The original stays as sent.', remove:'Remove', up:'Up', down:'Down', addSaved:'Add from my saved places', card45:'Route card 4:5', card916:'Route card 9:16', badge:'Korea Travel Bible', head:'{d}-day Korea route · {n} places', trust:'109 places checked daily (105) + weekly (4). Free, no sign-up.', more:'+{n} more places', checked:'Checked {date} KST', short:'Short link', shortNote:'A short link keeps only the route info on our server for up to 180 days. No personal info, no account.', shortCopied:'Short link copied · saved up to 180 days (route only, no personal info)', shortFallback:'Short link unavailable — copied the full route link instead' },
    ja: { fork:'直して送り直す', forkShare:'私の版を共有', forkNote:'編集すると新しいリンクになります。元のリンクはそのままです。', remove:'外す', up:'上へ', down:'下へ', addSaved:'保存した場所から追加', card45:'ルートカード 4:5', card916:'ルートカード 9:16', badge:'Korea Travel Bible', head:'韓国{d}日間ルート · {n}か所', trust:'109か所を毎日105・毎週4確認。無料・登録不要。', more:'ほか{n}か所', checked:'{date} KST 確認', short:'短いリンク', shortNote:'短いリンクはルート情報のみサーバーに最大180日保存します。個人情報・アカウントはありません。', shortCopied:'短いリンクをコピーしました · 最大180日保存（ルート情報のみ・個人情報なし）', shortFallback:'短いリンクを利用できません — 通常のルートリンクをコピーしました' },
    tw: { fork:'改一改再傳', forkShare:'分享我的版本', forkNote:'修改後會產生新連結，原連結不變。', remove:'移除', up:'上移', down:'下移', addSaved:'從我儲存的地點加入', card45:'路線卡 4:5', card916:'路線卡 9:16', badge:'Korea Travel Bible', head:'韓國{d}天路線 · {n}處', trust:'109處每日核對105・每週4。免費免註冊。', more:'還有{n}處', checked:'{date} KST 核對', short:'短連結', shortNote:'短連結只會把路線資料保存在伺服器最多180天，不含個人資訊，也免帳號。', shortCopied:'已複製短連結 · 最多保存180天（僅路線資料，無個人資訊）', shortFallback:'短連結暫時無法使用 — 已改為複製完整路線連結' },
    cn: { fork:'改一改再发', forkShare:'分享我的版本', forkNote:'修改后会生成新链接，原链接不变。', remove:'移除', up:'上移', down:'下移', addSaved:'从我保存的地点加入', card45:'路线卡 4:5', card916:'路线卡 9:16', badge:'首尔攻略 · Korea Travel Bible', head:'韩国{d}天路线 · {n}处', trust:'109处每日核对105·每周4。免费免注册。', more:'还有{n}处', checked:'{date} KST 核对', short:'短链接', shortNote:'短链接只把路线信息保存在服务器最多180天，不含个人信息，也无需账号。', shortCopied:'已复制短链接 · 最多保存180天（仅路线信息，无个人信息）', shortFallback:'短链接暂时不可用 — 已改为复制完整路线链接' },
    es: { fork:'Editar y reenviar', forkShare:'Compartir mi versión', forkNote:'Tu edición crea un enlace nuevo. El original queda como se envió.', remove:'Quitar', up:'Subir', down:'Bajar', addSaved:'Añadir de mis guardados', card45:'Tarjeta 4:5', card916:'Tarjeta 9:16', badge:'Korea Travel Bible', head:'Ruta de {d} días · {n} lugares', trust:'109 lugares: 105 revisados a diario y 4 cada semana. Gratis, sin registro.', more:'+{n} lugares más', checked:'Revisado {date} KST', short:'Enlace corto', shortNote:'El enlace corto guarda solo los datos de la ruta en el servidor hasta 180 días. Sin datos personales ni cuenta.', shortCopied:'Enlace corto copiado · se guarda hasta 180 días (solo la ruta, sin datos personales)', shortFallback:'Enlace corto no disponible: se copió el enlace completo de la ruta' }
  };
  function ft(k, o) { var v = (FL[lang] && FL[lang][k]) || FL.en[k] || k; if (o) for (var i in o) v = v.replace('{' + i + '}', o[i]); return v; }
  var SPOTS = {}, CHECKED = '';
  function ensureSpots() {
    if (Object.keys(SPOTS).length) return Promise.resolve(SPOTS);
    return fetch('/hub/data/spots.json').then(function (r) { return r.json(); }).then(function (d) {
      (d.spots || []).forEach(function (sp) { SPOTS[sp.no] = sp; });
      return SPOTS;
    }).catch(function () { return SPOTS; });
  }
  function ensureCardModule() {
    if (window.ktbShareCard) return Promise.resolve(true);
    return new Promise(function (resolve) {
      var sc = document.createElement('script');
      sc.src = '/assets/ktb-share-card.js?v=20270102a';
      sc.onload = function () { resolve(!!window.ktbShareCard); };
      sc.onerror = function () { resolve(false); };
      document.head.appendChild(sc);
    });
  }
  function routeCard(p, size) {
    return Promise.all([ensureSpots(), ensureCardModule()]).then(function (res) {
      if (!res[1]) return false;
      var stops = p.d.reduce(function (a, d) { return a + d.length; }, 0);
      var data = {
        size: size,
        badge: ft('badge'),
        headline: p.t || ft('head', { d: p.d.length, n: stops }),
        days: p.d.map(function (day, i) {
          return { label: t('day', { n: i + 1 }), stops: day.map(function (n) { return nameOf(SPOTS, n); }) };
        }),
        trust: ft('trust'),
        moreLabel: ft('more'),
        checked: CHECKED ? ft('checked', { date: CHECKED }) : '',
        url: 'koreatravelbible.com',
        watermark: 'Korea Travel Bible'
      };
      var fname = 'korea-route-' + size.replace(':', 'x') + '.png';
      track('route_card_png', { size: size, days: p.d.length, stops: stops, lang: lang, src: p.src || '' });
      return window.ktbShareCard.share(data, fname, data.headline, shareLink(p)).then(function (ok) {
        if (!ok) window.ktbShareCard.download(data, fname);
        return true;
      });
    });
  }
  function t(k, o) { var s = (L[lang] && L[lang][k]) || L.en[k] || k; if (o) for (var i in o) s = s.replace('{' + i + '}', o[i]); return s; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function track(name, p) { try { if (/[?&]qa=1(?:&|$)/.test(location.search) || window.__KTB_QA_BLOCKED) return; if (typeof window.ktbTrack === 'function') { window.ktbTrack(name, p || {}); return; } if (typeof window.gtag === 'function') window.gtag('event', name, p || {}); } catch (e) {} }
  function b64uEnc(o) { return btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
  function b64uDec(s) { s = s.replace(/-/g, '+').replace(/_/g, '/'); while (s.length % 4) s += '='; return JSON.parse(decodeURIComponent(escape(atob(s)))); }
  function favs() { try { var a = JSON.parse(localStorage.getItem(FAV) || '[]'); return Array.isArray(a) ? a.map(Number).filter(function (n) { return n > 0; }) : []; } catch (e) { return []; } }
  function parse() {
    var m = location.hash.match(/#r=([^&]+)/); if (!m) return null;
    if (m[1].indexOf('1.') !== 0) return { bad: true };
    try {
      var p = b64uDec(m[1].slice(2));
      if (!p || !Array.isArray(p.d)) return { bad: true };
      p.d = p.d.slice(0, 7).map(function (day) { return (Array.isArray(day) ? day : []).map(Number).filter(function (n) { return n >= 1 && n <= 109; }).slice(0, 12); }).filter(function (day) { return day.length; });
      if (!p.d.length) return { bad: true };
      p.k = (Array.isArray(p.k) ? p.k : []).filter(function (k) { return KITL[k]; }).slice(0, 10);
      p.b=(Array.isArray(p.b)?p.b:[]).filter(function(x){return Array.isArray(x)&&BUYL[x[0]];}).map(function(x){return [x[0],Math.min(2,Math.max(0,Number(x[1])||0))];}).slice(0,12);
      p.u=(Array.isArray(p.u)?p.u:[]).filter(function(x){return TOOLSL[x];}).slice(0,10);
      p.t = String(p.t || '').slice(0, 40); p.src = String(p.src || 'shared').slice(0, 40);
      return p;
    } catch (e) { return { bad: true }; }
  }
  function shareLink(p) { p.l = lang; return (lang === 'cn' ? 'https://cn.koreatravelbible.com' : location.origin + lp) + '/tools/day-route/?utm_source=share&utm_medium=route&utm_campaign=route_share#r=1.' + b64uEnc(p); }
  function doShare(p) {
    var url = shareLink(p), stops = p.d.reduce(function (a, d) { return a + d.length; }, 0);
    function ok(method) { track('route_share', { method: method, days: p.d.length, stops: stops, lang: lang, src: p.src || '' }); }
    if (navigator.share) navigator.share({ title: p.t || t('title'), url: url }).then(function () { ok('web_share'); }).catch(function () {});
    else if (navigator.clipboard) navigator.clipboard.writeText(url).then(function () { ok('clipboard'); alert(t('copied')); });
    else { prompt(t('share'), url); ok('manual'); }
  }
  /* 2027-01-02: /s/ short link option (instruction 798 stage 2 follow-up).
     Only a tap on .rs-short calls /s/api/create; the long route link above
     (shareLink / doShare / route cards) is untouched. Main host only — the cn
     host cannot reach the Worker (no CORS headers on /s/api/create). */
  var shortQ = null;
  function withShortLink(cb) {
    if (window.ktbShortLink) { cb(window.ktbShortLink); return; }
    if (!shortQ) {
      shortQ = [];
      var s = document.createElement('script');
      s.src = '/assets/ktb-shortlink.js?v=20270102b';
      s.async = true;
      s.onload = function () { var q = shortQ; shortQ = null; (q || []).forEach(function (f) { try { f(window.ktbShortLink || null); } catch (e) {} }); };
      s.onerror = function () { var q = shortQ; shortQ = null; (q || []).forEach(function (f) { try { f(null); } catch (e) {} }); };
      document.head.appendChild(s);
    }
    if (shortQ) shortQ.push(cb); else cb(window.ktbShortLink || null);
  }
  function shortEligible() { return location.hostname === 'koreatravelbible.com' && lang !== 'cn'; }
  function shortPayloadFor(p) {
    if (!shortEligible()) return null;
    var hash = '#r=1.' + b64uEnc(p);
    if (!/^#r=1\.[A-Za-z0-9_-]{1,1800}$/.test(hash)) return null;
    var stops = 0; p.d.forEach(function (d) { stops += d.length; });
    return { type: 'day-route', targetPath: lp + '/tools/day-route/', host: 'main', hash: hash, lang: lang, spotsCount: Math.min(84, stops), query: {} };
  }
  function copyRaw(text, cb) {
    function legacy() {
      try {
        var ta = document.createElement('textarea');
        ta.value = text; ta.setAttribute('readonly', '');
        ta.style.cssText = 'position:fixed;top:-1000px;left:0;opacity:0';
        document.body.appendChild(ta); ta.select();
        var ok = document.execCommand('copy'); ta.remove(); cb(!!ok);
      } catch (e) { cb(false); }
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () { cb(true); }, legacy);
    } else legacy();
  }
  function loadArr(k){try{var a=JSON.parse(localStorage.getItem(k)||'[]');return Array.isArray(a)?a:[];}catch(e){return[];}}
  function recordBuy(code){if(!BUYL[code])return;var a=loadArr(BUY).filter(function(x){return x&&x[0]!==code;});var old=loadArr(BUY).filter(function(x){return x&&x[0]===code;})[0];a.push([code,old&&old[1]===2?2:1]);try{localStorage.setItem(BUY,JSON.stringify(a.slice(-12)));}catch(e){}}
  function apply(p, mode) {
    var before = favs(), flat = []; p.d.forEach(function (d) { d.forEach(function (n) { if (flat.indexOf(n) < 0) flat.push(n); }); });
    try { localStorage.setItem(UNDO, JSON.stringify({ favs: before, kit: localStorage.getItem(KIT), buy: localStorage.getItem(BUY), tools: localStorage.getItem(TOOLS) })); } catch (e) {}
    var after = mode === 'merge' ? before.concat(flat.filter(function (n) { return before.indexOf(n) < 0; })) : flat.slice();
    try {
      localStorage.setItem(FAV, JSON.stringify(after));
      var plan = {}; try { plan = JSON.parse(localStorage.getItem(PLAN) || '{}') || {}; } catch (e) {}
      plan.days = p.d.length <= 1 ? 1 : (p.d.length <= 3 ? 3 : 7);
      localStorage.setItem(PLAN, JSON.stringify(plan));
      var buy=mode==='merge'?loadArr(BUY):[];(p.b||[]).forEach(function(x){var old=buy.filter(function(y){return y[0]===x[0];})[0];if(old)old[1]=Math.max(Number(old[1])||0,Number(x[1])||0);else buy.push([x[0],x[1]]);});localStorage.setItem(BUY,JSON.stringify(buy.slice(-12)));
      var tools=mode==='merge'?loadArr(TOOLS):[];(p.u||[]).forEach(function(x){if(tools.indexOf(x)<0)tools.push(x);});localStorage.setItem(TOOLS,JSON.stringify(tools.slice(-10)));
      localStorage.setItem(KIT, JSON.stringify({ k: p.k, src: p.src, l: p.l || lang, days: p.d.length, stops: flat.length, appliedAt: new Date().toISOString() }));
    } catch (e) {}
    track('route_clone_apply', { mode: before.length ? mode : 'empty', places_before: before.length, places_after: after.length, days: p.d.length, buy_count:(p.b||[]).length, tools_count:(p.u||[]).length, lang: lang, src: p.src || '' });
    return after.length;
  }
  var css = '#ktbRouteShare{max-width:720px;margin:12px auto;padding:16px;border:2px solid #f0643c;border-radius:18px;background:#fff7f2;color:#2b2118;font-family:inherit}' +
    '#ktbRouteShare h2{margin:4px 0;font-size:22px}#ktbRouteShare .rs-day{margin:8px 0;font-size:15px;line-height:1.5}' +
    '#ktbRouteShare .rs-kit a{display:inline-block;margin:3px;padding:6px 10px;border:1px solid #f0643c;border-radius:999px;color:#c2410c;text-decoration:none;font-size:13px;background:#fff}' +
    '#ktbRouteShare button{margin:6px 6px 0 0;padding:12px 16px;border:0;border-radius:999px;background:#f0643c;color:#fff;font-weight:700;cursor:pointer}' +
    '#ktbRouteShare button.rs-sub{background:#fff;color:#c2410c;border:1px solid #f0643c}' +
    '#ktbRouteShare .rs-warn{background:#fff1f2;border-radius:10px;padding:8px 10px;margin:8px 0}' +
    '#ktbRouteShare .rs-editor{margin:10px 0;padding:10px;border:1px dashed #f0643c;border-radius:12px}' +
    '#ktbRouteShare .rs-chip{display:flex;align-items:center;gap:6px;margin:6px 0;font-size:15px}' +
    '#ktbRouteShare .rs-chip span{flex:1}' +
    '#ktbRouteShare .rs-chip button{margin:0;padding:6px 10px;font-size:13px}' +
    '#ktbRouteShare select{max-width:100%;padding:10px;border-radius:10px;margin:6px 0}' +
    '#ktbRouteShare .rs-shortrow{margin:4px 0 0;display:flex;flex-wrap:wrap;align-items:center;gap:8px}' +
    '#ktbRouteShare .rs-snote{margin:0;font-size:12px;line-height:1.45;color:#8a5a36;flex:1 1 220px}';
  function mount(html) {
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    var box = document.createElement('section'); box.id = 'ktbRouteShare'; box.innerHTML = html;
    document.body.insertBefore(box, document.body.firstChild);
    return box;
  }
  function nameOf(spots, no) { var s = spots[no]; if (!s) return '#' + no; return s[lang] || (lang === 'tw' ? s.zh : '') || s.en || ('#' + no); }
  function render(p) {
    var flat = []; p.d.forEach(function (d) { d.forEach(function (n) { flat.push(n); }); });
    var box = mount('<div>' + esc(t('shared')) + ' · ' + esc(t('days', { d: p.d.length, n: flat.length })) + '</div>' +
      '<h2>' + esc(p.t || t('title')) + '</h2><div class="rs-days"></div><div class="rs-warn" hidden></div>' +
      ((p.b&&p.b.length)?'<div><strong>'+esc(BX[lang][0])+' ('+p.b.length+')</strong><div class="rs-kit">'+p.b.map(function(x){return '<span>'+esc(BUYL[x[0]])+' · '+esc(BX[lang][x[1]===2?2:x[1]===1?1:3])+'</span>';}).join(' ')+'</div></div>':'')+
      ((p.u&&p.u.length)?'<div><strong>'+esc(BX[lang][4])+' ('+p.u.length+')</strong><div class="rs-kit">'+p.u.map(function(x){return '<span>'+esc(TOOLSL[x])+'</span>';}).join(' ')+'</div></div>':'')+
      (p.k.length ? '<div><strong>' + esc(t('kit')) + '</strong><div class="rs-kit">' + p.k.map(function (k) {
        return '<a href="' + esc(KITL[k][1]) + '" data-kit="' + k + '" target="_blank" rel="noopener">' + esc(KITL[k][0]) + '</a>';
      }).join('') + '</div></div>' : '') +
      '<div class="rs-act"><button type="button" class="rs-clone">' + esc(BX[lang][5]) + '</button>' +
      '<button type="button" class="rs-sub rs-share">' + esc(t('share')) + '</button>' +
      '<button type="button" class="rs-sub rs-share-day">Day 1</button>' +
      '<button type="button" class="rs-sub rs-share-spot">1 spot</button>' +
      '<button type="button" class="rs-sub rs-fork">' + esc(ft('fork')) + '</button>' +
      '<button type="button" class="rs-sub rs-card45">' + esc(ft('card45')) + '</button>' +
      '<button type="button" class="rs-sub rs-card916">' + esc(ft('card916')) + '</button></div>' +
      (shortEligible() ? '<div class="rs-shortrow"><button type="button" class="rs-sub rs-short">' + esc(ft('short')) + '</button><p class="rs-snote">' + esc(ft('shortNote')) + '</p></div>' : '') +
      '<div class="rs-editor" hidden></div>' +
      '<div class="rs-msg" role="status"></div><small>' + esc(t('src', { src: p.src })) + '</small>');
    box.querySelectorAll('[data-kit]').forEach(function (a) {
      a.addEventListener('click', function () { recordBuy(a.getAttribute('data-kit')); track('route_kit_affiliate_click', { item: a.getAttribute('data-kit'), lang: lang, src: p.src || '' }); });
    });
    box.querySelector('.rs-share').addEventListener('click', function () { doShare(p); });
    box.querySelector('.rs-share-day').addEventListener('click', function () { doShare({ d: [p.d[0]], k: p.k, b: p.b, u: p.u, t: p.t, src: p.src }); });
    box.querySelector('.rs-share-spot').addEventListener('click', function () { doShare({ d: [[p.d[0][0]]], k: [], b: [], u: [], t: p.t, src: p.src }); });
    var shortBtn = box.querySelector('.rs-short');
    if (shortBtn) {
      shortBtn.setAttribute('title', ft('shortNote'));
      shortBtn.addEventListener('click', function () {
        var longUrl = shareLink(p);
        var stops = p.d.reduce(function (a, d) { return a + d.length; }, 0);
        var msgEl = box.querySelector('.rs-msg');
        function say(m) { if (msgEl) msgEl.textContent = m; }
        function fb() {
          copyRaw(longUrl, function (ok) { if (!ok) { try { prompt(ft('short'), longUrl); } catch (e) {} } });
          say(ft('shortFallback'));
          track('share_complete', { placement: 'day_route', method: 'shortlink_fallback', lang: lang, page_path: path, stops: stops });
          track('route_share', { method: 'shortlink_fallback', days: p.d.length, stops: stops, lang: lang, src: p.src || '' });
        }
        track('share_click', { placement: 'day_route', method: 'shortlink', lang: lang, page_path: path, stops: stops });
        var payload = shortPayloadFor(p);
        if (!payload) { fb(); return; }
        shortBtn.disabled = true;
        withShortLink(function (SL) {
          if (!SL) { shortBtn.disabled = false; fb(); return; }
          SL.create(payload).then(function (res) {
            shortBtn.disabled = false;
            SL.copyText(res.shortUrl).then(function (ok) {
              if (!ok) { try { prompt(ft('short'), res.shortUrl); } catch (e) {} }
            });
            say(ft('shortCopied'));
            track('share_complete', { placement: 'day_route', method: 'shortlink', lang: lang, page_path: path, stops: stops });
            track('route_share', { method: 'shortlink', days: p.d.length, stops: stops, lang: lang, src: p.src || '' });
          }, function () {
            shortBtn.disabled = false;
            fb();
          });
        });
      });
      withShortLink(function () {});
    }

    box.querySelector('.rs-card45').addEventListener('click', function () { routeCard(p, '4:5'); });
    box.querySelector('.rs-card916').addEventListener('click', function () { routeCard(p, '9:16'); });
    box.querySelector('.rs-fork').addEventListener('click', function () {
      var ed = box.querySelector('.rs-editor');
      if (!ed.hidden) { ed.hidden = true; return; }
      ensureSpots().then(function () {
        var draft = p.d.map(function (day) { return day.slice(); });
        var stats = { removed: 0, added: 0, moved: 0 };
        function paint() {
          var inRoute = {};
          draft.forEach(function (day) { day.forEach(function (n) { inRoute[n] = 1; }); });
          var addable = favs().filter(function (n) { return !inRoute[n] && SPOTS[n]; });
          ed.innerHTML = '<p>' + esc(ft('forkNote')) + '</p>' + draft.map(function (day, di) {
            return '<div><strong>' + esc(t('day', { n: di + 1 })) + '</strong>' + day.map(function (n, si) {
              return '<div class="rs-chip"><span>' + esc(nameOf(SPOTS, n)) + '</span>' +
                '<button type="button" class="rs-sub" data-act="up" data-d="' + di + '" data-i="' + si + '" aria-label="' + esc(ft('up')) + '">↑</button>' +
                '<button type="button" class="rs-sub" data-act="down" data-d="' + di + '" data-i="' + si + '" aria-label="' + esc(ft('down')) + '">↓</button>' +
                '<button type="button" class="rs-sub" data-act="del" data-d="' + di + '" data-i="' + si + '">' + esc(ft('remove')) + '</button></div>';
            }).join('') + '</div>';
          }).join('') +
          (addable.length ? '<label>' + esc(ft('addSaved')) + '<br><select class="rs-add"><option value="">—</option>' +
            addable.map(function (n) { return '<option value="' + n + '">' + esc(nameOf(SPOTS, n)) + '</option>'; }).join('') +
            '</select></label>' : '') +
          '<div><button type="button" class="rs-fork-share">' + esc(ft('forkShare')) + '</button></div>';
          ed.querySelectorAll('[data-act]').forEach(function (b) {
            b.addEventListener('click', function () {
              var di = Number(b.getAttribute('data-d')), si = Number(b.getAttribute('data-i')), act = b.getAttribute('data-act');
              if (act === 'del' && draft[di].length > 1) { draft[di].splice(si, 1); stats.removed++; }
              if (act === 'up' && si > 0) { var a = draft[di][si - 1]; draft[di][si - 1] = draft[di][si]; draft[di][si] = a; stats.moved++; }
              if (act === 'down' && si < draft[di].length - 1) { var c = draft[di][si + 1]; draft[di][si + 1] = draft[di][si]; draft[di][si] = c; stats.moved++; }
              paint();
            });
          });
          var sel = ed.querySelector('.rs-add');
          if (sel) sel.addEventListener('change', function () {
            var n = Number(sel.value);
            if (n && draft[draft.length - 1].length < 12) { draft[draft.length - 1].push(n); stats.added++; paint(); }
          });
          ed.querySelector('.rs-fork-share').addEventListener('click', function () {
            track('route_fork_share', { removed: stats.removed, added: stats.added, moved: stats.moved, days: draft.length, lang: lang, src: p.src || '' });
            doShare({ d: draft, k: p.k, b: p.b, u: p.u, t: p.t, src: 'fork_' + lang });
          });
        }
        paint();
        ed.hidden = false;
      });
    });
    box.querySelector('.rs-clone').addEventListener('click', function () {
      var cur = favs(), uniq = []; flat.forEach(function (n) { if (uniq.indexOf(n) < 0) uniq.push(n); });
      var overlap = uniq.filter(function (n) { return cur.indexOf(n) >= 0; }).length;
      var act = box.querySelector('.rs-act'), msg = box.querySelector('.rs-msg');
      if (!cur.length) { apply(p, 'overwrite'); msg.textContent = t('done'); act.innerHTML = undoBtn(); bindUndo(box); return; }
      act.innerHTML = '<p>' + esc(t('cur', { a: cur.length, o: overlap, m: cur.length + uniq.length - overlap, f: uniq.length })) + '</p>' +
        '<button type="button" class="rs-merge">' + esc(t('merge')) + '</button><button type="button" class="rs-sub rs-fresh">' + esc(t('fresh')) + '</button>';
      act.querySelector('.rs-merge').addEventListener('click', function () { apply(p, 'merge'); msg.textContent = t('done'); act.innerHTML = undoBtn(); bindUndo(box); });
      act.querySelector('.rs-fresh').addEventListener('click', function () { apply(p, 'overwrite'); msg.textContent = t('done'); act.innerHTML = undoBtn(); bindUndo(box); });
    });
    function undoBtn() { return '<button type="button" class="rs-sub rs-undo">' + esc(t('undo')) + '</button>'; }
    function bindUndo(b) { var u = b.querySelector('.rs-undo'); if (u) u.addEventListener('click', function () {
      try { var s = JSON.parse(localStorage.getItem(UNDO) || 'null'); if (s) { localStorage.setItem(FAV, JSON.stringify(s.favs || [])); if(s.kit)localStorage.setItem(KIT,s.kit);else localStorage.removeItem(KIT); if(s.buy)localStorage.setItem(BUY,s.buy);else localStorage.removeItem(BUY); if(s.tools)localStorage.setItem(TOOLS,s.tools);else localStorage.removeItem(TOOLS); } } catch (e) {}
      b.querySelector('.rs-msg').textContent = t('undo'); u.remove();
    }); }
    fetch('/hub/data/spots.json').then(function (r) { return r.json(); }).then(function (d) {
      var spots = {}; (d.spots || []).forEach(function (s) { spots[s.no] = s; }); SPOTS = spots;
      box.querySelector('.rs-days').innerHTML = p.d.map(function (day, i) {
        return '<div class="rs-day"><strong>' + esc(t('day', { n: i + 1 })) + '</strong> ' + day.map(function (n) { return esc(nameOf(spots, n)); }).join(' → ') + '</div>';
      }).join('');
      return fetch('/hub/data/spot-status.json').then(function (r) { return r.json(); }).then(function (st) {
        CHECKED = String((st.meta && (st.meta.updated || st.meta.checkedAt)) || st.date || st.updatedAt || '').slice(0, 10);
        var closed = flat.filter(function (n) { return st.spots && st.spots[n] && st.spots[n].status === 'closed_today'; });
        if (closed.length) { var w = box.querySelector('.rs-warn'); w.hidden = false; w.textContent = t('closed', { list: closed.map(function (n) { return nameOf(spots, n); }).join(', ') }); }
      });
    }).catch(function () {
      box.querySelector('.rs-days').innerHTML = p.d.map(function (day, i) { return '<div class="rs-day"><strong>' + esc(t('day', { n: i + 1 })) + '</strong> ' + day.map(function (n) { return '#' + n; }).join(' → ') + '</div>'; }).join('');
    });
  }
  function init() {
    var p = parse();
    if (p && p.bad) { mount('<h2>' + esc(t('bad')) + '</h2><p><a href="' + (lp || '') + '/open-today/">' + esc(t('board')) + '</a></p>'); return; }
    if (p) { render(p); return; }
    var saved = favs();
    if (saved.length >= 2) {
      var box = mount('<button type="button" class="rs-mine">' + esc(t('shareMine')) + ' (' + saved.length + ')</button>');
      box.querySelector('.rs-mine').addEventListener('click', function () {
        doShare({ d:[saved.slice(0,12)], k:['esim','arex','tmoney','speak','order'], b:loadArr(BUY), u:loadArr(TOOLS), l:lang, src:'shared_'+lang });
      });
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
