/* KTB photo postcard (P1, 2026-12-15) — the "I was here" card off a place detail.

   Opened from the place sheet's action bar (/assets/ktb-spot-detail.js), so every
   one of the 109 places and all five languages reach it with one hook.
   Use: KTBPostcard.open({spot, lang})   ·   close()

   Spec (#114811 · #114840 · #114851 · #114862):
     * default card = peach cream #FFF7F2, rounded photo, and under it only
       region · place (reader's language / Korean) · date · koreatravelbible.com.
       No certificate wording, no "CERT. NO", no thick border, no Taegukgi in the
       default band (it is a sticker).
     * 19 one-tap stickers from a horizontally scrolling tray: Taegukgi, the Seori
       character, five Korean word badges, three city passport stamps, five Korean
       illustrations, four transport icons. Tap on / tap off, up to 4 at once, each
       landing in a fixed corner slot that keeps the face clear.
     * 3:4 (1080×1440) and 9:16 (1080×1920), all composited on the device in
       Canvas: the photo is cover-cropped and re-encoded, so the EXIF block (GPS,
       camera, time) does not survive. Nothing is uploaded; no network call.
     * PNG download + Web Share + an <img> the reader can long-press in WeChat,
       Xiaohongshu and Instagram, where a file download does not work.
*/
(function () {
  'use strict';
  if (window.KTBPostcard) return;

  var C = {
    coral: '#f0643c', deep: '#d93b28', soft: '#ffe9e1',
    cream: '#fff7f2', ink: '#2e2a26', ink2: '#7a6e68', sand: '#c4ac9d'
  };
  /* The card is drawn with the phone's own fonts (no webfont download), so the
     stack carries the CJK faces of every language the site serves. */
  var FONT = '"Apple SD Gothic Neo","Noto Sans KR","Noto Sans CJK KR","Hiragino Sans",' +
    '"Yu Gothic","PingFang SC","PingFang TC","Microsoft YaHei","Malgun Gothic",' +
    '-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif';

  var L = {
    en: {
      title: 'I was here · Photo postcard', sub: 'Made on your phone · nothing is uploaded',
      cam: 'Camera', gal: 'Gallery', useplace: 'Use the place photo',
      r34: '3:4 feed', r916: '9:16 story', stick: 'Stickers', cap: 'up to 4',
      save: 'Save image', share: 'Share', copy: 'Copy link',
      note: 'In WeChat, Xiaohongshu or Instagram: press the picture and choose Save image.',
      noteMax: 'Up to 4 stickers — tap one off to add another.',
      noteSaved: 'Saved to your phone.', noteCopied: 'Link copied.',
      noteFail: 'Could not read that photo. Try another one.',
      prevAlt: 'Your postcard preview',
      close: 'Close',
      skins: 'Special designs', skinClassic: 'Classic', skinFilm: 'Vintage film',
      skinGold: 'Gold city stamp', skinHangul: 'Hangul calligraphy',
      skinsHintLocked: '\uD83D\uDD12 Share once to unlock', skinsHintOpen: 'Unlocked \u2713',
      noteLocked: 'Save or share once to unlock the 3 special designs.',
      noteUnlocked: '3 special designs unlocked \u2014 pick one!', nextCard: 'Make the next card: {name}', checkedOn: 'KTB checked {d}',
      s_flag: 'Taegukgi', s_seori: 'Seori',
      s_namsan: 'N Seoul Tower', s_hanok: 'Hanok roof', s_tteok: 'Tteokbokki',
      s_cafe: 'Seoul cafe', s_2026: '2026',
      s_subway: 'Subway', s_flight: 'Flight', s_bus: 'Bus', s_walk: 'Walk'
    },
    ja: {
      title: '来たよ · 写真ポストカード', sub: 'スマホの中で作製 · 送信はしません',
      cam: 'カメラ', gal: 'アルバム', useplace: '場所の写真を使う',
      r34: '3:4 フィード', r916: '9:16 ストーリー', stick: 'ステッカー', cap: '4個まで',
      save: '画像を保存', share: 'シェア', copy: 'リンクをコピー',
      note: 'WeChat・小紅書・Instagramでは、画像を長押しして「画像を保存」を選んでください。',
      noteMax: 'ステッカーは4個まで。1つ外すと追加できます。',
      noteSaved: 'スマホに保存しました。', noteCopied: 'リンクをコピーしました。',
      noteFail: 'この写真を読み込めませんでした。別の写真をお試しください。',
      prevAlt: 'ポストカードのプレビュー',
      close: '閉じる',
      skins: 'スペシャルデザイン', skinClassic: 'クラシック', skinFilm: 'ヴィンテージフィルム',
      skinGold: '金の街スタンプ', skinHangul: 'ハングル書道',
      skinsHintLocked: '\uD83D\uDD12 1回シェアで解放', skinsHintOpen: '解放済み \u2713',
      noteLocked: '保存かシェアを1回すると、スペシャルデザイン3種が解放されます。',
      noteUnlocked: 'スペシャルデザイン3種を解放しました！', nextCard: '次のカードを作る: {name}', checkedOn: 'KTB確認日 {d}',
      s_flag: '太極旗', s_seori: 'ソリ',
      s_namsan: 'Nソウルタワー', s_hanok: '韓屋の瓦', s_tteok: 'トッポッキ',
      s_cafe: 'ソウルカフェ', s_2026: '2026',
      s_subway: '地下鉄', s_flight: '飛行機', s_bus: 'バス', s_walk: '徒歩'
    },
    zh: {
      title: '我來過 · 照片明信片', sub: '在手機裡完成 · 不會上傳',
      cam: '拍照', gal: '相簿', useplace: '用地點照片',
      r34: '3:4 貼文', r916: '9:16 限動', stick: '貼紙', cap: '最多 4 個',
      save: '儲存圖片', share: '分享', copy: '複製連結',
      note: '在微信、小紅書、Instagram 請長按圖片，選「儲存圖片」。',
      noteMax: '貼紙最多 4 個，取消一個就能再加。',
      noteSaved: '已存到手機。', noteCopied: '已複製連結。',
      noteFail: '讀不到這張照片，請換一張。',
      prevAlt: '明信片預覽',
      close: '關閉',
      skins: '特別設計', skinClassic: '經典', skinFilm: '復古底片',
      skinGold: '金色城市章', skinHangul: '韓文書法',
      skinsHintLocked: '\uD83D\uDD12 分享一次解鎖', skinsHintOpen: '已解鎖 \u2713',
      noteLocked: '儲存或分享一次，即可解鎖3款特別設計。',
      noteUnlocked: '已解鎖3款特別設計，選一款試試！', nextCard: '做下一張卡: {name}', checkedOn: 'KTB確認日 {d}',
      s_flag: '太極旗', s_seori: '서리',
      s_namsan: '南山塔', s_hanok: '韓屋屋瓦', s_tteok: '辣炒年糕',
      s_cafe: '首爾咖啡', s_2026: '2026',
      s_subway: '地鐵', s_flight: '飛機', s_bus: '公車', s_walk: '步行'
    },
    cn: {
      title: '我来过 · 照片明信片', sub: '在手机里完成 · 不会上传',
      cam: '拍照', gal: '相册', useplace: '用地点照片',
      r34: '3:4 图文', r916: '9:16 故事', stick: '贴纸', cap: '最多 4 个',
      save: '保存图片', share: '分享', copy: '复制链接',
      note: '在微信、小红书、Instagram 请长按图片，选“保存图片”。',
      noteMax: '贴纸最多 4 个，取消一个就能再加。',
      noteSaved: '已保存到手机。', noteCopied: '已复制链接。',
      noteFail: '读不到这张照片，请换一张。',
      prevAlt: '明信片预览',
      close: '关闭',
      skins: '特别设计', skinClassic: '经典', skinFilm: '复古胶片',
      skinGold: '金色城市章', skinHangul: '韩文书法',
      skinsHintLocked: '\uD83D\uDD12 分享一次解锁', skinsHintOpen: '已解锁 \u2713',
      noteLocked: '保存或分享一次，即可解锁3款特别设计。',
      noteUnlocked: '已解锁3款特别设计，选一款试试！', nextCard: '做下一张卡: {name}', checkedOn: 'KTB确认日 {d}',
      s_flag: '太极旗', s_seori: '서리',
      s_namsan: '南山塔', s_hanok: '韩屋屋瓦', s_tteok: '辣炒年糕',
      s_cafe: '首尔咖啡', s_2026: '2026',
      s_subway: '地铁', s_flight: '飞机', s_bus: '公交', s_walk: '步行'
    },
    es: {
      title: 'Estuve aquí · Postal de la foto', sub: 'Hecha en tu móvil · no se sube nada',
      cam: 'Cámara', gal: 'Galería', useplace: 'Usar la foto del lugar',
      r34: '3:4 feed', r916: '9:16 historia', stick: 'Pegatinas', cap: 'hasta 4',
      save: 'Guardar imagen', share: 'Compartir', copy: 'Copiar enlace',
      note: 'En WeChat, Xiaohongshu o Instagram: mantén pulsada la imagen y elige Guardar imagen.',
      noteMax: 'Hasta 4 pegatinas: quita una para añadir otra.',
      noteSaved: 'Guardada en tu móvil.', noteCopied: 'Enlace copiado.',
      noteFail: 'No se pudo leer esa foto. Prueba con otra.',
      prevAlt: 'Vista previa de tu postal',
      close: 'Cerrar',
      skins: 'Diseños especiales', skinClassic: 'Clásico', skinFilm: 'Cinta vintage',
      skinGold: 'Sello dorado', skinHangul: 'Caligrafía hangul',
      skinsHintLocked: '\uD83D\uDD12 Comparte 1 vez', skinsHintOpen: 'Desbloqueado \u2713',
      noteLocked: 'Guarda o comparte una vez para desbloquear los 3 diseños especiales.',
      noteUnlocked: '¡3 diseños especiales desbloqueados! Elige uno.', nextCard: 'Haz la siguiente postal: {name}', checkedOn: 'KTB comprobado el {d}',
      s_flag: 'Taegukgi', s_seori: 'Seori',
      s_namsan: 'Torre N', s_hanok: 'Tejado hanok', s_tteok: 'Tteokbokki',
      s_cafe: 'Café de Seúl', s_2026: '2026',
      s_subway: 'Metro', s_flight: 'Vuelo', s_bus: 'Bus', s_walk: 'A pie'
    }
  };

  /* The region line and the stamp use the reader's spelling of the city; the
     stamp itself stays in Latin capitals, the way a passport stamp is. */
  var CITY = {
    en: { Seoul: 'Seoul', Busan: 'Busan', Jeju: 'Jeju' },
    ja: { Seoul: 'ソウル', Busan: '釜山', Jeju: '済州' },
    zh: { Seoul: '首爾', Busan: '釜山', Jeju: '濟州' },
    cn: { Seoul: '首尔', Busan: '釜山', Jeju: '济州' },
    es: { Seoul: 'Seúl', Busan: 'Busán', Jeju: 'Jeju' }
  };
  var CODE = { Seoul: 'SEOUL', Busan: 'BUSAN', Jeju: 'JEJU' };
  var MAX_ST = 4;
  /* four corner slots, filled in the order the stickers are switched on */
  var SLOTS = [
    { x: 0.945, y: 0.925, rot: 8 },    /* bottom-right: the stamp's usual corner */
    { x: 0.085, y: 0.098, rot: -7 },   /* top-left */
    { x: 0.915, y: 0.098, rot: 7 },    /* top-right */
    { x: 0.088, y: 0.922, rot: -6 }    /* bottom-left */
  ];

  /* 2026-12-17 — one-share reward (#116719). The first save/share unlocks the
     three special design skins for good (this browser only, localStorage; no
     server, no account). Before that they show as previews with a lock. */
  var KEY_REWARD = 'ktb.postcard.reward.v1';
  var SKINS = [
    { id: 'classic', lk: 'skinClassic' },
    { id: 'film', lk: 'skinFilm' },
    { id: 'gold', lk: 'skinGold' },
    { id: 'hangul', lk: 'skinHangul' }
  ];
  function skinsUnlocked() {
    try { return localStorage.getItem(KEY_REWARD) === '1'; } catch (e) { return false; }
  }

  var state = {
    open: false, lang: 'en', ratio: '3x4', type: 'place_b', spot: null,
    photo: null, placeImg: null, active: [], seq: 0, skin: 'classic'
  };
  var cvs = null, ctx = null, el = null, objUrl = null, lastBlob = null,
    seoriImg = null, renderT = null, genKey = '', genCount = 0,
    shareBusy = false, lastFocus = null;

  /* ---------------------------------------------------------------- helpers */
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function t(k, v) {
    var d = L[state.lang] || L.en;
    var s = d[k] != null ? d[k] : (L.en[k] != null ? L.en[k] : k);
    if (v) Object.keys(v).forEach(function (n) { s = s.replace('{' + n + '}', v[n]); });
    return s;
  }
  function normLang(l) { return l === 'zh' ? 'zh' : (L[l] ? l : 'en'); }
  function track(name, params) {
    try {
      var p = params || {};
      if (typeof window.gtag === 'function') window.gtag('event', name, p);
      else { window.dataLayer = window.dataLayer || []; window.dataLayer.push(Object.assign({ event: name }, p)); }
    } catch (e) {}
  }
  function spotName() {
    var s = state.spot || {};
    var key = state.lang === 'zh' ? 'zh' : (state.lang === 'en' || state.lang === 'es' ? 'en' : state.lang);
    return String(s[key] || s.en || s.kr || '');
  }
  function cityOf() { return (state.spot && state.spot.city) || 'Seoul'; }
  function cityName() {
    var m = CITY[state.lang] || CITY.en;
    return m[cityOf()] || cityOf();
  }
  function cityCode() { return CODE[cityOf()] || CODE.Seoul; }
  function today() {
    var d = new Date(), p = function (n) { return (n < 10 ? '0' : '') + n; };
    return d.getFullYear() + '.' + p(d.getMonth() + 1) + '.' + p(d.getDate());
  }
  function isIAB() {
    return /MicroMessenger|XHS|Xiaohongshu|Instagram|FBAN|FBAV|Messenger|Line\/|KAKAOTALK|NAVER\(inapp|Snapchat|Twitter/i
      .test(navigator.userAgent || '');
  }

  /* ------------------------------------------------------------- canvas bits */
  function rr(g, x, y, w, h, r) {
    r = Math.max(0, Math.min(r == null ? 0 : r, Math.min(w, h) / 2));
    g.beginPath();
    g.moveTo(x + r, y);
    g.lineTo(x + w - r, y); g.arcTo(x + w, y, x + w, y + r, r);
    g.lineTo(x + w, y + h - r); g.arcTo(x + w, y + h, x + w - r, y + h, r);
    g.lineTo(x + r, y + h); g.arcTo(x, y + h, x, y + h - r, r);
    g.lineTo(x, y + r); g.arcTo(x, y, x + r, y, r);
    g.closePath();
  }
  function shadow(g, blur, dy, a) {
    g.shadowColor = 'rgba(46,42,38,' + (a == null ? 0.18 : a) + ')';
    g.shadowBlur = blur; g.shadowOffsetY = dy;
  }
  function noShadow(g) { g.shadowColor = 'transparent'; g.shadowBlur = 0; g.shadowOffsetY = 0; }
  function star4(g, cx, cy, r, fill) {
    g.beginPath();
    g.moveTo(cx, cy - r);
    g.quadraticCurveTo(cx + r * 0.18, cy - r * 0.18, cx + r, cy);
    g.quadraticCurveTo(cx + r * 0.18, cy + r * 0.18, cx, cy + r);
    g.quadraticCurveTo(cx - r * 0.18, cy + r * 0.18, cx - r, cy);
    g.quadraticCurveTo(cx - r * 0.18, cy - r * 0.18, cx, cy - r);
    g.closePath();
    g.fillStyle = fill || C.coral; g.fill();
  }
  function spaced(g, text, cx, cy, sp) {
    var ch = String(text).split(''), i, ws = [], total = 0;
    for (i = 0; i < ch.length; i++) { ws.push(g.measureText(ch[i]).width); total += ws[i]; }
    total += sp * (ch.length - 1);
    var x = cx - total / 2;
    for (i = 0; i < ch.length; i++) { g.fillText(ch[i], x + ws[i] / 2, cy); x += ws[i] + sp; }
  }
  function whiteBadge(g, x, y, w, h, rad) {
    g.save(); shadow(g, h * 0.10, h * 0.03, 0.20);
    rr(g, x, y, w, h, rad == null ? w * 0.24 : rad); g.fillStyle = '#fff'; g.fill();
    g.restore();
  }

  /* ---- the Taegukgi, drawn to the construction in 국기법 (2026-12-16 #115006) ----
     Flag 3:2; the taegeuk's diameter is half the height and its axis sits at
     atan(2/3) = 33.69°, red above the axis, blue below, the S made of two
     semicircles of radius R/2 meeting at the centre. Trigrams, from the official
     figure: 건 upper-left (three solid), 감 upper-right (broken-solid-broken),
     리 lower-left (solid-broken-solid), 곤 lower-right (three broken). An emoji
     would break on half the phones, so this is drawn.
     Geometry is in the official 144 x 96 unit space, scaled to the badge. */
  var TG_AX = Math.atan2(2, 3); /* 33.69006752598 deg */

  function tgTaeguk(g, R) {
    /* red disc, then the blue as ONE closed path — bottom arc, the right
       semicircle up, the left semicircle down — so no straight chord is ever
       filled and no hairline shows across the disc */
    g.beginPath(); g.arc(0, 0, R, 0, Math.PI * 2);
    g.fillStyle = '#cd2e3a'; g.fill();
    g.beginPath();
    g.arc(0, 0, R, Math.PI, 0, true);
    g.arc(R / 2, 0, R / 2, 0, -Math.PI, true);
    g.arc(-R / 2, 0, R / 2, 0, Math.PI, false);
    g.closePath(); g.fillStyle = '#0047a0'; g.fill();
  }

  /* three bars of the 144 x 96 space: 24 long, 4 thick, 6 apart, i.e. 2 between */
  function tgBars(g, x0, pattern) {
    g.lineWidth = 4; g.lineCap = 'butt'; g.strokeStyle = '#0f0f0f';
    for (var i = 0; i < 3; i++) {
      var x = x0 + i * 6;
      g.beginPath();
      if (pattern[i]) { g.moveTo(x, -12); g.lineTo(x, 12); g.stroke(); }
      else {
        g.moveTo(x, -12); g.lineTo(x, -1); g.stroke();
        g.beginPath(); g.moveTo(x, 1); g.lineTo(x, 12); g.stroke();
      }
    }
  }

  function tgTrigram(g, x0, rot, pattern) {
    g.save(); g.rotate(rot); tgBars(g, x0, pattern); g.restore();
  }

  /* the flag field, centred on (cx, cy), 3:2, height h in pixels */
  function drawTaegeukgi(g, cx, cy, h) {
    var s = h / 96;
    g.save();
    g.translate(cx, cy); g.scale(s, s);
    g.fillStyle = '#fff'; g.fillRect(-72, -48, 144, 96);
    g.save(); g.rotate(TG_AX); tgTaeguk(g, 24); g.restore();
    tgTrigram(g, -50, TG_AX, [1, 1, 1]);    /* 건 upper-left  */
    tgTrigram(g, 38, TG_AX, [0, 0, 0]);     /* 곤 lower-right */
    tgTrigram(g, -50, -TG_AX, [1, 0, 1]);   /* 리 lower-left  */
    tgTrigram(g, 38, -TG_AX, [0, 1, 0]);    /* 감 upper-right */
    g.restore();
  }

  function drawFlag(g, x, y, w, h) {
    var rad = Math.min(w, h) * 0.13;
    whiteBadge(g, x, y, w, h, rad);
    g.save(); rr(g, x, y, w, h, rad); g.clip();
    var fh = h - Math.min(w, h) * 0.17;
    if (fh * 1.5 > w - Math.min(w, h) * 0.17) fh = (w - Math.min(w, h) * 0.17) / 1.5;
    var fw = fh * 1.5;
    drawTaegeukgi(g, x + w / 2, y + h / 2, fh);
    /* the field is white on a white badge: a hairline keeps its edge readable */
    rr(g, x + w / 2 - fw / 2, y + h / 2 - fh / 2, fw, fh, fh * 0.045);
    g.strokeStyle = 'rgba(46,42,38,.12)'; g.lineWidth = Math.max(1, h * 0.006); g.stroke();
    g.restore();
  }

  function drawSeori(g, x, y, w, h) {
    var cx = x + w / 2, cy = y + h / 2, R = Math.min(w, h) / 2;
    g.save(); shadow(g, R * 0.22, R * 0.06, 0.24);
    g.beginPath(); g.arc(cx, cy, R * 0.97, 0, Math.PI * 2); g.fillStyle = '#fff'; g.fill();
    g.restore();
    g.save(); g.beginPath(); g.arc(cx, cy, R * 0.86, 0, Math.PI * 2); g.clip();
    if (seoriImg) g.drawImage(seoriImg, cx - R * 0.86, cy - R * 0.86, R * 1.72, R * 1.72);
    else {
      g.fillStyle = C.soft; g.fillRect(cx - R, cy - R, R * 2, R * 2);
      g.fillStyle = C.coral; g.font = '800 ' + Math.round(R * 0.7) + 'px ' + FONT;
      g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('서리', cx, cy);
    }
    g.restore();
    g.beginPath(); g.arc(cx, cy, R * 0.86, 0, Math.PI * 2);
    g.strokeStyle = 'rgba(240,100,60,.92)'; g.lineWidth = Math.max(2, R * 0.055); g.stroke();
  }

  /* a Korean word, worn like a hand-pressed badge */
  function wordBadge(text, bg, fg, ring) {
    return function (g, x, y, w, h) {
      var r = h / 2;
      g.save(); shadow(g, h * 0.14, h * 0.04, 0.20);
      rr(g, x, y, w, h, r); g.fillStyle = bg; g.fill(); g.restore();
      if (ring) {
        rr(g, x + 3, y + 3, w - 6, h - 6, Math.max(2, r - 3));
        g.strokeStyle = ring; g.lineWidth = Math.max(1.4, h * 0.06); g.stroke();
      }
      g.fillStyle = fg; g.font = '800 ' + Math.round(h * 0.60) + 'px ' + FONT;
      g.textAlign = 'center'; g.textBaseline = 'middle';
      g.fillText(text, x + w / 2, y + h / 2 + h * 0.02);
    };
  }

  function drawStamp(code) {
    return function (g, x, y, w, h) {
      var cx = x + w / 2, cy = y + h / 2, R = Math.min(w, h) / 2;
      g.save(); shadow(g, R * 0.18, R * 0.05, 0.26);
      g.beginPath(); g.arc(cx, cy, R * 0.97, 0, Math.PI * 2);
      g.fillStyle = 'rgba(255,255,255,.97)'; g.fill(); g.restore();
      g.beginPath(); g.arc(cx, cy, R * 0.90, 0, Math.PI * 2);
      g.strokeStyle = C.deep; g.lineWidth = R * 0.10; g.stroke();
      g.beginPath(); g.arc(cx, cy, R * 0.735, 0, Math.PI * 2);
      g.strokeStyle = C.deep; g.lineWidth = R * 0.042; g.stroke();
      star4(g, cx - R * 0.818, cy, R * 0.072, C.deep);
      star4(g, cx + R * 0.818, cy, R * 0.072, C.deep);
      var size = R * 0.40;
      g.font = '800 ' + Math.round(size) + 'px ' + FONT;
      while (g.measureText(code).width > R * 1.22 && size > R * 0.16) {
        size -= 1; g.font = '800 ' + Math.round(size) + 'px ' + FONT;
      }
      g.fillStyle = C.deep; g.textAlign = 'center'; g.textBaseline = 'middle';
      g.fillText(code, cx, cy - R * 0.14);
      g.font = '800 ' + Math.round(R * 0.155) + 'px ' + FONT;
      spaced(g, 'KOREA', cx, cy + R * 0.40, R * 0.045);
    };
  }

  function artBoard(g, x, y, w, h) {
    whiteBadge(g, x, y, w, h, w * 0.24);
    g.save(); rr(g, x, y, w, h, w * 0.24); g.clip();
    var sk = g.createLinearGradient(x, y, x, y + h);
    sk.addColorStop(0, '#fff6ee'); sk.addColorStop(1, '#ffe4d4');
    g.fillStyle = sk; g.fillRect(x, y, w, h);
  }

  function drawNamsan(g, x, y, w, h) {
    artBoard(g, x, y, w, h);
    var cx = x + w * 0.5;
    g.beginPath(); g.ellipse(cx, y + h * 0.93, w * 0.62, h * 0.20, 0, 0, Math.PI * 2);
    g.fillStyle = '#f7c7ae'; g.fill();
    g.fillStyle = '#3b3230';
    g.beginPath();
    g.moveTo(cx - w * 0.052, y + h * 0.31); g.lineTo(cx + w * 0.052, y + h * 0.31);
    g.lineTo(cx + w * 0.086, y + h * 0.80); g.lineTo(cx - w * 0.086, y + h * 0.80);
    g.closePath(); g.fill();
    rr(g, cx - w * 0.135, y + h * 0.285, w * 0.27, h * 0.075, w * 0.02); g.fill();
    g.beginPath();
    g.moveTo(cx, y + h * 0.085); g.lineTo(cx + w * 0.024, y + h * 0.285);
    g.lineTo(cx - w * 0.024, y + h * 0.285); g.closePath(); g.fill();
    g.beginPath(); g.arc(cx, y + h * 0.082, w * 0.024, 0, Math.PI * 2);
    g.fillStyle = C.coral; g.fill();
    g.fillStyle = 'rgba(255,247,242,.8)';
    g.fillRect(cx - w * 0.10, y + h * 0.306, w * 0.20, h * 0.020);
    g.fillRect(cx - w * 0.055, y + h * 0.40, w * 0.11, h * 0.020);
    g.restore();
  }

  function drawHanok(g, x, y, w, h) {
    artBoard(g, x, y, w, h);
    var ry = y + h * 0.40;
    g.beginPath(); g.ellipse(x + w * 0.5, y + h * 0.95, w * 0.60, h * 0.16, 0, 0, Math.PI * 2);
    g.fillStyle = '#f6d9c4'; g.fill();
    g.fillStyle = '#f1e2d2'; g.fillRect(x + w * 0.19, ry + h * 0.14, w * 0.62, h * 0.34);
    g.fillStyle = '#3b3230';
    g.beginPath();
    g.moveTo(x + w * 0.08, ry + h * 0.12);
    g.quadraticCurveTo(x + w * 0.50, ry - h * 0.19, x + w * 0.92, ry + h * 0.12);
    g.lineTo(x + w * 0.85, ry + h * 0.225);
    g.quadraticCurveTo(x + w * 0.50, ry - h * 0.03, x + w * 0.15, ry + h * 0.225);
    g.closePath(); g.fill();
    g.fillStyle = '#8a5b45';
    g.fillRect(x + w * 0.28, ry + h * 0.19, w * 0.055, h * 0.29);
    g.fillRect(x + w * 0.665, ry + h * 0.19, w * 0.055, h * 0.29);
    g.fillStyle = '#c9a68f';
    g.fillRect(x + w * 0.415, ry + h * 0.21, w * 0.17, h * 0.27);
    g.strokeStyle = '#8a5b45'; g.lineWidth = Math.max(1.2, w * 0.012);
    g.beginPath(); g.moveTo(x + w * 0.5, ry + h * 0.21); g.lineTo(x + w * 0.5, ry + h * 0.48); g.stroke();
    g.restore();
  }

  function drawTteok(g, x, y, w, h) {
    artBoard(g, x, y, w, h);
    /* steam */
    g.strokeStyle = 'rgba(201,166,143,.85)'; g.lineWidth = Math.max(1.6, w * 0.022);
    g.lineCap = 'round';
    [[0.34, -1], [0.5, 0], [0.66, 1]].forEach(function (p) {
      g.beginPath();
      g.moveTo(x + w * p[0], y + h * 0.30);
      g.bezierCurveTo(x + w * (p[0] + 0.06), y + h * 0.22, x + w * (p[0] - 0.06), y + h * 0.17,
        x + w * p[0], y + h * 0.11);
      g.stroke();
    });
    /* bowl */
    g.beginPath();
    g.moveTo(x + w * 0.17, y + h * 0.52);
    g.quadraticCurveTo(x + w * 0.5, y + h * 0.95, x + w * 0.83, y + h * 0.52);
    g.closePath();
    g.fillStyle = '#3b3230'; g.fill();
    g.beginPath();
    g.ellipse(x + w * 0.5, y + h * 0.52, w * 0.33, h * 0.09, 0, 0, Math.PI * 2);
    g.fillStyle = '#e4462e'; g.fill();
    /* rice cakes poking out */
    [[0.40, -0.06], [0.52, 0.02], [0.62, -0.05]].forEach(function (p, i) {
      g.save();
      g.translate(x + w * p[0], y + h * (0.48 + p[1]));
      g.rotate((i - 1) * 0.22);
      rr(g, -w * 0.045, -h * 0.13, w * 0.09, h * 0.19, w * 0.045);
      g.fillStyle = '#fff2e2'; g.fill();
      g.strokeStyle = 'rgba(228,70,46,.5)'; g.lineWidth = Math.max(1, w * 0.012); g.stroke();
      g.restore();
    });
    g.restore();
  }

  function drawCafe(g, x, y, w, h) {
    artBoard(g, x, y, w, h);
    g.strokeStyle = 'rgba(201,166,143,.85)'; g.lineWidth = Math.max(1.6, w * 0.022);
    g.lineCap = 'round';
    [[0.42, 0], [0.58, 1]].forEach(function (p) {
      g.beginPath();
      g.moveTo(x + w * p[0], y + h * 0.34);
      g.bezierCurveTo(x + w * (p[0] + 0.07), y + h * 0.26, x + w * (p[0] - 0.07), y + h * 0.19,
        x + w * p[0], y + h * 0.12);
      g.stroke();
    });
    g.beginPath(); g.ellipse(x + w * 0.5, y + h * 0.83, w * 0.34, h * 0.055, 0, 0, Math.PI * 2);
    g.fillStyle = '#efd9c8'; g.fill();
    g.beginPath();
    g.moveTo(x + w * 0.28, y + h * 0.40);
    g.lineTo(x + w * 0.72, y + h * 0.40);
    g.quadraticCurveTo(x + w * 0.70, y + h * 0.79, x + w * 0.5, y + h * 0.80);
    g.quadraticCurveTo(x + w * 0.30, y + h * 0.79, x + w * 0.28, y + h * 0.40);
    g.closePath();
    g.fillStyle = '#fff'; g.fill();
    g.strokeStyle = '#e0c6b3'; g.lineWidth = Math.max(1.2, w * 0.014); g.stroke();
    g.beginPath(); g.arc(x + w * 0.73, y + h * 0.53, w * 0.085, -Math.PI * 0.45, Math.PI * 0.45);
    g.strokeStyle = '#e0c6b3'; g.lineWidth = Math.max(2, w * 0.026); g.stroke();
    g.beginPath();
    g.moveTo(x + w * 0.28, y + h * 0.465); g.lineTo(x + w * 0.72, y + h * 0.465);
    g.strokeStyle = C.coral; g.lineWidth = Math.max(3, w * 0.055); g.stroke();
    g.restore();
  }

  function drawSparkle2026(g, x, y, w, h) {
    var r = h / 2;
    g.save(); shadow(g, h * 0.14, h * 0.04, 0.20);
    rr(g, x, y, w, h, r); g.fillStyle = '#fff7f2'; g.fill(); g.restore();
    rr(g, x + 2, y + 2, w - 4, h - 4, Math.max(2, r - 2));
    g.strokeStyle = C.coral; g.lineWidth = Math.max(2, h * 0.06); g.stroke();
    g.fillStyle = C.deep; g.font = '800 ' + Math.round(h * 0.52) + 'px ' + FONT;
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('2026', x + w * 0.46, y + h / 2 + h * 0.02);
    star4(g, x + w * 0.85, y + h * 0.36, h * 0.155, C.coral);
    star4(g, x + w * 0.90, y + h * 0.66, h * 0.095, C.coral);
  }

  /* transport: one tinted disc, a vector icon, and the word underneath */
  function transport(label, icon) {
    return function (g, x, y, w, h) {
      whiteBadge(g, x, y, w, h, w * 0.24);
      g.save(); rr(g, x, y, w, h, w * 0.24); g.clip();
      g.beginPath(); g.arc(x + w * 0.5, y + h * 0.42, w * 0.31, 0, Math.PI * 2);
      g.fillStyle = C.soft; g.fill();
      icon(g, x + w * 0.19, y + h * 0.20, w * 0.62, h * 0.45);
      g.fillStyle = '#4a3f39';
      g.font = '800 ' + Math.round(w * 0.105) + 'px ' + FONT;
      g.textAlign = 'center'; g.textBaseline = 'middle';
      spaced(g, label, x + w * 0.5, y + h * 0.855, w * 0.012);
      g.restore();
    };
  }
  function iconSubway(g, x, y, w, h) {          /* a train front on its rails */
    var bx = x + w * 0.24, bw = w * 0.52, by = y + h * 0.05, bh = h * 0.66;
    rr(g, bx, by, bw, bh, Math.min(bw, bh) * 0.22); g.fillStyle = '#3b3230'; g.fill();
    rr(g, bx + bw * 0.12, by + bh * 0.12, bw * 0.76, bh * 0.30, bh * 0.10);
    g.fillStyle = '#fff7f2'; g.fill();
    g.fillStyle = C.coral;
    g.beginPath(); g.arc(bx + bw * 0.30, by + bh * 0.60, bw * 0.075, 0, Math.PI * 2); g.fill();
    g.beginPath(); g.arc(bx + bw * 0.70, by + bh * 0.60, bw * 0.075, 0, Math.PI * 2); g.fill();
    g.fillStyle = '#3b3230';
    g.fillRect(bx + bw * 0.10, by + bh * 0.86, bw * 0.80, Math.max(1.5, h * 0.06));
    g.save(); g.translate(bx + bw * 0.30, by + bh * 0.99); g.rotate(0.35);
    g.fillRect(-w * 0.03, 0, w * 0.06, h * 0.10); g.restore();
    g.save(); g.translate(bx + bw * 0.70, by + bh * 0.99); g.rotate(-0.35);
    g.fillRect(-w * 0.03, 0, w * 0.06, h * 0.10); g.restore();
  }
  function iconFlight(g, x, y, w, h) {          /* nose forward, banked a little */
    g.save(); g.translate(x + w * 0.5, y + h * 0.5); g.rotate(0.38);
    var S = Math.min(w, h);
    g.fillStyle = '#3b3230';
    g.beginPath();
    g.moveTo(0, -S * 0.52);
    g.quadraticCurveTo(S * 0.10, -S * 0.30, S * 0.075, -S * 0.02);
    g.lineTo(S * 0.44, S * 0.16); g.lineTo(S * 0.44, S * 0.27);
    g.lineTo(S * 0.075, S * 0.16);
    g.lineTo(S * 0.075, S * 0.34); g.lineTo(S * 0.20, S * 0.45);
    g.lineTo(S * 0.20, S * 0.52); g.lineTo(0, S * 0.46);
    g.lineTo(-S * 0.20, S * 0.52); g.lineTo(-S * 0.20, S * 0.45);
    g.lineTo(-S * 0.075, S * 0.34); g.lineTo(-S * 0.075, S * 0.16);
    g.lineTo(-S * 0.44, S * 0.27); g.lineTo(-S * 0.44, S * 0.16);
    g.lineTo(-S * 0.075, -S * 0.02);
    g.quadraticCurveTo(-S * 0.10, -S * 0.30, 0, -S * 0.52);
    g.closePath(); g.fill();
    g.restore();
  }
  function iconBus(g, x, y, w, h) {             /* a bus seen from the side */
    var bx = x + w * 0.16, by = y + h * 0.10, bw = w * 0.68, bh = h * 0.56;
    rr(g, bx, by, bw, bh, Math.min(bw, bh) * 0.20); g.fillStyle = '#3b3230'; g.fill();
    g.fillStyle = '#fff7f2';
    var rows = [0.16, 0.50];
    rows.forEach(function (rx) {
      rr(g, bx + bw * rx, by + bh * 0.14, bw * 0.32, bh * 0.34, bh * 0.08); g.fill();
    });
    g.fillStyle = C.coral;
    g.fillRect(bx + bw * 0.06, by + bh * 0.62, bw * 0.88, Math.max(1.5, bh * 0.10));
    g.fillStyle = '#3b3230';
    g.beginPath(); g.arc(bx + bw * 0.22, by + bh * 0.94, bw * 0.09, 0, Math.PI * 2); g.fill();
    g.beginPath(); g.arc(bx + bw * 0.78, by + bh * 0.94, bw * 0.09, 0, Math.PI * 2); g.fill();
  }
  function iconWalk(g, x, y, w, h) {            /* two footprints */
    g.fillStyle = '#3b3230';
    [[0.36, 0.44, -0.20], [0.62, 0.56, 0.16]].forEach(function (p) {
      g.save();
      g.translate(x + w * p[0], y + h * p[1]); g.rotate(p[2]);
      var fw = w * 0.20, fh = h * 0.34;
      g.beginPath(); g.ellipse(0, fh * 0.12, fw * 0.52, fh * 0.52, 0, 0, Math.PI * 2); g.fill();
      g.beginPath(); g.ellipse(-fw * 0.05, -fh * 0.46, fw * 0.44, fh * 0.26, 0, 0, Math.PI * 2); g.fill();
      for (var i = 0; i < 3; i++) {
        g.beginPath();
        g.arc(-fw * 0.30 + i * fw * 0.30, -fh * 0.74, fw * 0.13, 0, Math.PI * 2); g.fill();
      }
      g.restore();
    });
  }

  /* ---------------------------------------------------------------- stickers */
  var STICKERS = [
    { id: 'flag', lk: 's_flag', art: drawFlag, wf: function () { return [1.18, 0.80]; } },
    { id: 'seori', lk: 's_seori', art: drawSeori, wf: function () { return [1.0, 1.0]; } },
    { id: 'w_seoul', text: '서울', art: wordBadge('서울', C.coral, '#fff', 'rgba(255,255,255,.75)') },
    { id: 'w_trip', text: '한국여행', art: wordBadge('한국여행', C.deep, '#fff', 'rgba(255,255,255,.7)') },
    { id: 'w_eat', text: '맛집', art: wordBadge('맛집', '#ffffff', C.deep, C.coral) },
    { id: 'w_best', text: '최고!', art: wordBadge('최고!', C.coral, '#fff', 'rgba(255,255,255,.75)') },
    { id: 'w_today', text: '오늘', art: wordBadge('오늘', '#fff7f2', C.coral, C.coral) },
    { id: 'city_seoul', city: 'SEOUL', art: drawStamp('SEOUL'), wf: function () { return [1.0, 1.0]; } },
    { id: 'city_busan', city: 'BUSAN', art: drawStamp('BUSAN'), wf: function () { return [1.0, 1.0]; } },
    { id: 'city_jeju', city: 'JEJU', art: drawStamp('JEJU'), wf: function () { return [1.0, 1.0]; } },
    { id: 'a_namsan', lk: 's_namsan', art: drawNamsan, wf: function () { return [0.98, 0.98]; } },
    { id: 'a_hanok', lk: 's_hanok', art: drawHanok, wf: function () { return [0.98, 0.98]; } },
    { id: 'a_tteok', lk: 's_tteok', art: drawTteok, wf: function () { return [0.98, 0.98]; } },
    { id: 'a_cafe', lk: 's_cafe', art: drawCafe, wf: function () { return [0.98, 0.98]; } },
    { id: 'a_2026', lk: 's_2026', art: drawSparkle2026 },
    { id: 't_subway', lk: 's_subway', art: transport('SUBWAY', iconSubway), wf: function () { return [1.0, 1.0]; } },
    { id: 't_flight', lk: 's_flight', art: transport('FLIGHT', iconFlight), wf: function () { return [1.0, 1.0]; } },
    { id: 't_bus', lk: 's_bus', art: transport('BUS', iconBus), wf: function () { return [1.0, 1.0]; } },
    { id: 't_walk', lk: 's_walk', art: transport('WALK', iconWalk), wf: function () { return [1.0, 1.0]; } }
  ];

  function stickerById(id) {
    for (var i = 0; i < STICKERS.length; i++) if (STICKERS[i].id === id) return STICKERS[i];
    return null;
  }
  function stickerOrder() {
    var cur = cityCode(), out = [], cities = [];
    STICKERS.forEach(function (s) { if (s.city) cities.push(s); else out.push(s); });
    var first = null;
    cities.forEach(function (s) { if (s.city === cur) first = s; });
    var ordered = first ? [first].concat(cities.filter(function (s) { return s !== first; })) : cities;
    /* the current city's stamp is the first one under the thumb */
    return out.concat(ordered);
  }
  function labelOf(st) {
    if (st.text) return st.text;
    if (st.city) return st.city;
    return t(st.lk || 's_flag');
  }
  function stickerBox(g, st, u) {
    if (st.wf) { var m = st.wf(); return [m[0] * u, m[1] * u]; }
    var fs = Math.round(u * 0.44);
    g.font = '800 ' + fs + 'px ' + FONT;
    var tw = g.measureText(st.text || '').width;
    return [tw + u * 0.46, u * 0.66];
  }

  /* --------------------------------------------------------------- card draw */
  function layout(W, H) {
    var m = Math.round(W * 0.054);
    var bottom = Math.round(H * (H === 1920 ? 0.68 : 0.72));
    return { W: W, H: H, m: m, x: m, y: m, w: W - 2 * m, h: bottom - m, bottom: bottom };
  }

  /* the photo (or the peach gradient when there is none) cover-cropped into a
     rectangle; shared by the classic card and the three special design skins */
  function drawPhotoInto(g, x, y, w, h, img) {
    if (img) {
      var iw = img.naturalWidth || img.width, ih = img.naturalHeight || img.height;
      if (iw && ih) {
        var s = Math.max(w / iw, h / ih);
        var dw = iw * s, dh = ih * s;
        var dx = x + (w - dw) / 2;
        /* a face sits a little above the middle, so the crop leans that way */
        var dy = y + (h - dh) * 0.42;
        if (dy > y) dy = y;
        if (dy + dh < y + h) dy = y + h - dh;
        g.drawImage(img, dx, dy, dw, dh);
      }
    } else {
      var gr = g.createLinearGradient(x, y, x + w, y + h);
      gr.addColorStop(0, '#ffe9dc'); gr.addColorStop(0.55, '#ffd5c0'); gr.addColorStop(1, '#f9b79c');
      g.fillStyle = gr; g.fillRect(x, y, w, h);
      g.beginPath(); g.arc(x + w * 0.74, y + h * 0.22, w * 0.30, 0, Math.PI * 2);
      g.fillStyle = 'rgba(255,255,255,.34)'; g.fill();
      g.beginPath(); g.arc(x + w * 0.18, y + h * 0.88, w * 0.34, 0, Math.PI * 2);
      g.fillStyle = 'rgba(255,255,255,.16)'; g.fill();
    }
  }

  function drawPhoto(g, L) {
    var r = Math.round(L.w * 0.035);
    g.save();
    rr(g, L.x, L.y, L.w, L.h, r); g.clip();
    drawPhotoInto(g, L.x, L.y, L.w, L.h, state.photo || state.placeImg);
    g.restore();
  }

  function drawStickers(g, L) {
    if (!state.active.length) return;
    var u = Math.round(Math.min(L.w, L.h) * 0.18);
    state.active.forEach(function (id, i) {
      var st = stickerById(id), slot = SLOTS[i % SLOTS.length];
      if (!st) return;
      var b = stickerBox(g, st, u);
      /* a long Korean word would run off a corner: shrink it to the slot and keep
         the whole sticker on the card, whatever the word and the ratio */
      var k = Math.min(1, (L.w * 0.36) / b[0], (L.h * 0.26) / b[1]);
      if (k < 1) b = [b[0] * k, b[1] * k];
      var cx = L.x + L.w * slot.x, cy = L.y + L.h * slot.y;
      cx = Math.min(Math.max(cx, L.x + b[0] / 2), L.W - 6 - b[0] / 2);
      cy = Math.min(Math.max(cy, L.y + b[1] / 2), L.H - 40 - b[1] / 2);
      g.save();
      g.translate(cx, cy);
      g.rotate((slot.rot || 0) * Math.PI / 180);
      st.art(g, -b[0] / 2, -b[1] / 2, b[0], b[1], u);
      g.restore();
    });
  }

  function drawBand(g, L) {
    var name = spotName(), kr = String((state.spot && state.spot.kr) || '');
    var date = today();
    var domY = L.H - (L.H === 1920 ? 96 : 56);
    var base = 46, small = 25, meta = 27;
    var size = base;
    g.font = '800 ' + size + 'px ' + FONT;
    while (g.measureText(name).width > L.w && size > 28) {
      size -= 2; g.font = '800 ' + size + 'px ' + FONT;
    }
    var nameH = Math.round(size * 1.18);
    var hasKr = !!kr && kr !== name;
    var krH = hasKr ? Math.round(small * 1.28) + 4 : 0;
    var metaH = Math.round(meta * 1.26);
    var blockH = nameH + krH + 16 + metaH;
    var room = (domY - 26) - L.bottom;
    var y0 = L.bottom + Math.max(30, Math.round((room - blockH) * 0.48));

    g.textAlign = 'left'; g.textBaseline = 'top';
    g.fillStyle = C.ink;
    g.font = '800 ' + size + 'px ' + FONT;
    g.fillText(name, L.x, y0);
    var y = y0 + nameH;
    if (hasKr) {
      y += 3;
      g.font = '700 ' + small + 'px ' + FONT;
      g.fillStyle = '#a08c7e';
      g.fillText(kr, L.x, y);
      y += krH - 3;
    }
    y += 16;
    g.font = '700 ' + meta + 'px ' + FONT;
    g.fillStyle = C.ink2;
    g.fillText(cityName() + '   ·   ' + date, L.x, y);

    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.font = '700 21px ' + FONT;
    g.fillStyle = C.sand;
    spaced(g, 'koreatravelbible.com', L.W / 2, domY, 1.7);
  }

  /* ------------------------------------------------------ special design skins
     2026-12-17 (#116719): three designs unlocked by the first share. Design
     skins, not character art — a vintage film print, a gold city stamp and a
     Korean calligraphy stamp — so they read well to a first-time visitor who
     does not know Seori yet. Each still carries the photo, the place, the
     city, the date and koreatravelbible.com. */
  function goldFill(g, x0, y0, x1, y1) {
    var gr = g.createLinearGradient(x0, y0, x1, y1);
    gr.addColorStop(0, '#f9e9b4'); gr.addColorStop(0.3, '#d8b157');
    gr.addColorStop(0.52, '#fdf1c6'); gr.addColorStop(0.76, '#c99c3d'); gr.addColorStop(1, '#ecd48a');
    return gr;
  }

  function drawFilmCard(g, W, H) {
    var bg = g.createLinearGradient(0, 0, 0, H);
    bg.addColorStop(0, '#f6eee0'); bg.addColorStop(1, '#ece0cb');
    g.fillStyle = bg; g.fillRect(0, 0, W, H);
    g.fillStyle = 'rgba(110,88,62,.07)';
    for (var i = 0; i < 260; i++) g.fillRect((i * 197) % W, (i * 389) % H, 2, 2);
    /* the paper print */
    var fx = 44, fy = 42, fw = W - 88, fh = H - 88;
    g.save(); shadow(g, 34, 14, 0.22); rr(g, fx, fy, fw, fh, 24); g.fillStyle = '#fffdf7'; g.fill(); g.restore();
    /* the film gate with its sprocket holes */
    var pad = 38, px = fx + pad, py = fy + pad, pw = fw - pad * 2;
    var capH = H === 1920 ? 480 : 370;
    var ph = fh - pad * 2 - capH;
    g.save(); shadow(g, 16, 7, 0.28); rr(g, px, py, pw, ph, 16); g.fillStyle = '#211b17'; g.fill(); g.restore();
    g.fillStyle = '#f6eee0';
    for (var hy = py + 28; hy < py + ph - 34; hy += 48) {
      rr(g, px + 8, hy, 13, 25, 4); g.fill();
      rr(g, px + pw - 21, hy, 13, 25, 4); g.fill();
    }
    var border = 32, ix = px + border, iy = py + 20, iw = pw - border * 2, ih = ph - 40;
    g.save(); rr(g, ix, iy, iw, ih, 8); g.clip();
    drawPhotoInto(g, ix, iy, iw, ih, state.photo || state.placeImg);
    g.fillStyle = 'rgba(213,162,106,.16)'; g.fillRect(ix, iy, iw, ih);
    var vg = g.createRadialGradient(ix + iw * 0.5, iy + ih * 0.46, iw * 0.24, ix + iw * 0.5, iy + ih * 0.5, iw * 0.8);
    vg.addColorStop(0, 'rgba(38,22,8,0)'); vg.addColorStop(1, 'rgba(38,22,8,.34)');
    g.fillStyle = vg; g.fillRect(ix, iy, iw, ih);
    /* the orange film date stamp, bottom-right of the frame */
    var stamp = today().slice(2).replace(/\./g, ' ');
    g.font = '700 ' + Math.round(iw * 0.045) + 'px "Courier New", Courier, monospace';
    g.textAlign = 'right'; g.textBaseline = 'bottom';
    g.fillStyle = 'rgba(255,132,52,.92)';
    g.fillText(stamp, ix + iw - 22, iy + ih - 18);
    g.restore();
    drawStickers(g, { W: W, H: H, x: ix, y: iy, w: iw, h: ih, bottom: iy + ih });
    /* caption on the polaroid margin */
    var name = spotName(), kr = String((state.spot && state.spot.kr) || '');
    var hasKr = !!kr && kr !== name;
    var size = 56;
    g.textAlign = 'left'; g.textBaseline = 'top';
    g.font = '700 ' + size + 'px "Courier New", Courier, monospace, ' + FONT;
    while (g.measureText(name).width > pw && size > 28) {
      size -= 2; g.font = '700 ' + size + 'px "Courier New", Courier, monospace, ' + FONT;
    }
    var inkH = Math.round(size * 1.2) + (hasKr ? 36 : 0) + 52;
    var y0 = py + ph + Math.max(34, Math.round((capH - inkH) * 0.34));
    g.fillStyle = '#2e2a26'; g.fillText(name, px, y0);
    var yy = y0 + Math.round(size * 1.2) + 4;
    if (hasKr) { g.font = '700 26px ' + FONT; g.fillStyle = '#9b8671'; g.fillText(kr, px, yy); yy += 34; }
    g.font = 'italic 700 31px "Bradley Hand", "Segoe Print", "Comic Sans MS", cursive, ' + FONT;
    g.fillStyle = '#8a735d'; g.fillText(cityName() + '  \u00b7  ' + today(), px, yy + 10);
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.font = '700 21px "Courier New", Courier, monospace';
    g.fillStyle = '#b29a7f';
    spaced(g, 'koreatravelbible.com', W / 2, fy + fh - 42, 2);
  }

  function drawGoldStamp(g, cx, cy, d, code) {
    var R = d / 2;
    g.save(); g.translate(cx, cy); g.rotate(-8 * Math.PI / 180);
    g.shadowColor = 'rgba(245,214,120,.4)'; g.shadowBlur = R * 0.28;
    g.beginPath(); g.arc(0, 0, R * 0.96, 0, Math.PI * 2);
    g.fillStyle = 'rgba(20,16,12,.88)'; g.fill();
    g.shadowColor = 'transparent'; g.shadowBlur = 0;
    var gg = goldFill(g, -R, -R, R, R);
    g.strokeStyle = gg; g.lineWidth = R * 0.07;
    g.beginPath(); g.arc(0, 0, R * 0.90, 0, Math.PI * 2); g.stroke();
    g.lineWidth = R * 0.03;
    g.beginPath(); g.arc(0, 0, R * 0.745, 0, Math.PI * 2); g.stroke();
    star4(g, -R * 0.815, 0, R * 0.062, gg);
    star4(g, R * 0.815, 0, R * 0.062, gg);
    var size = R * 0.40;
    g.font = '800 ' + Math.round(size) + 'px ' + FONT;
    while (g.measureText(code).width > R * 1.22 && size > R * 0.16) {
      size -= 1; g.font = '800 ' + Math.round(size) + 'px ' + FONT;
    }
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillStyle = gg;
    g.fillText(code, 0, -R * 0.14);
    g.font = '800 ' + Math.round(R * 0.15) + 'px ' + FONT;
    spaced(g, 'KOREA', 0, R * 0.40, R * 0.045);
    g.restore();
  }

  function drawGoldCard(g, W, H) {
    var bg = g.createLinearGradient(0, 0, W, H);
    bg.addColorStop(0, '#1a1512'); bg.addColorStop(0.5, '#2a2118'); bg.addColorStop(1, '#15110e');
    g.fillStyle = bg; g.fillRect(0, 0, W, H);
    var rg = g.createRadialGradient(W * 0.5, H * 0.3, 40, W * 0.5, H * 0.3, W * 0.78);
    rg.addColorStop(0, 'rgba(222,182,96,.16)'); rg.addColorStop(1, 'rgba(222,182,96,0)');
    g.fillStyle = rg; g.fillRect(0, 0, W, H);
    g.strokeStyle = goldFill(g, 0, 0, W, H); g.lineWidth = 4;
    rr(g, 36, 36, W - 72, H - 72, 26); g.stroke();
    g.lineWidth = 1.6; rr(g, 52, 52, W - 104, H - 104, 18); g.stroke();
    var px = 84, py = 88, pw = W - 168;
    var bottom = Math.round(H * (H === 1920 ? 0.675 : 0.71));
    var ph = bottom - py;
    g.save(); shadow(g, 26, 12, 0.45); rr(g, px, py, pw, ph, 18); g.fillStyle = '#0f0c0a'; g.fill(); g.restore();
    g.save(); rr(g, px, py, pw, ph, 18); g.clip();
    drawPhotoInto(g, px, py, pw, ph, state.photo || state.placeImg);
    g.fillStyle = 'rgba(212,166,80,.10)'; g.fillRect(px, py, pw, ph);
    var vg = g.createRadialGradient(px + pw / 2, py + ph * 0.45, pw * 0.26, px + pw / 2, py + ph * 0.5, pw * 0.78);
    vg.addColorStop(0, 'rgba(15,10,4,0)'); vg.addColorStop(1, 'rgba(15,10,4,.32)');
    g.fillStyle = vg; g.fillRect(px, py, pw, ph);
    g.restore();
    g.strokeStyle = goldFill(g, px, py, px + pw, py + ph); g.lineWidth = 3;
    rr(g, px + 1.5, py + 1.5, pw - 3, ph - 3, 18); g.stroke();
    drawStickers(g, { W: W, H: H, x: px, y: py, w: pw, h: ph, bottom: py + ph });
    /* the city stamp sits right of the band */
    var sr = H === 1920 ? 142 : 132;
    var sx = px + pw - sr - 10, sy = bottom + (H === 1920 ? 250 : 208);
    drawGoldStamp(g, sx, sy, sr * 2, cityCode());
    var maxW = pw - sr * 2 - 34;
    var name = spotName(), kr = String((state.spot && state.spot.kr) || '');
    var size = 54;
    g.textAlign = 'left'; g.textBaseline = 'top';
    g.font = '800 ' + size + 'px ' + FONT;
    while (g.measureText(name).width > maxW && size > 26) { size -= 2; g.font = '800 ' + size + 'px ' + FONT; }
    var y0 = bottom + (H === 1920 ? 84 : 60);
    g.fillStyle = goldFill(g, px, y0, px + maxW, y0 + size);
    g.fillText(name, px, y0);
    var y = y0 + Math.round(size * 1.18) + 10;
    if (kr && kr !== name) {
      g.font = '700 24px ' + FONT;
      g.fillStyle = 'rgba(218,196,144,.86)';
      g.fillText(kr, px, y);
      y += 34;
    }
    g.font = '700 28px ' + FONT;
    g.fillStyle = 'rgba(228,206,156,.94)';
    g.fillText(cityName() + '   \u00b7   ' + today(), px, y + 6);
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.font = '700 21px ' + FONT;
    g.fillStyle = 'rgba(208,180,118,.80)';
    spaced(g, 'koreatravelbible.com', W / 2, H - 62, 2);
  }

  function drawHangulCard(g, W, H) {
    g.fillStyle = '#faf4e8'; g.fillRect(0, 0, W, H);
    /* hanji fibres */
    g.strokeStyle = 'rgba(166,132,88,.11)'; g.lineWidth = 2;
    for (var i = 0; i < 44; i++) {
      var yy = (i * 137 + 19) % H;
      g.beginPath(); g.moveTo(0, yy);
      g.bezierCurveTo(W * 0.3, yy + 9, W * 0.7, yy - 9, W, yy + 4); g.stroke();
    }
    var L = layout(W, H);
    var rad = Math.round(L.w * 0.035);
    g.save(); shadow(g, 22, 10, 0.14); rr(g, L.x, L.y, L.w, L.h, rad); g.fillStyle = '#fff'; g.fill(); g.restore();
    g.save(); rr(g, L.x, L.y, L.w, L.h, rad); g.clip();
    drawPhotoInto(g, L.x, L.y, L.w, L.h, state.photo || state.placeImg);
    g.fillStyle = 'rgba(244,226,196,.08)'; g.fillRect(L.x, L.y, L.w, L.h);
    g.restore();
    g.strokeStyle = 'rgba(46,38,30,.22)'; g.lineWidth = 3;
    rr(g, L.x, L.y, L.w, L.h, rad); g.stroke();
    drawStickers(g, L);
    /* the calligraphy stamp: city + 여행, written down the right of the band */
    var words = { Seoul: '\uC11C\uC6B8\uC5EC\uD589', Busan: '\uBD80\uC0B0\uC5EC\uD589', Jeju: '\uC81C\uC8FC\uC5EC\uD589' };
    var word = words[cityOf()] || '\uD55C\uAD6D\uC5EC\uD589';
    var chars = word.split('');
    var domY = H - (H === 1920 ? 96 : 56);
    var room = domY - 30 - L.bottom;
    var cs = Math.min(96, Math.max(54, Math.floor((room - 26) / chars.length / 0.96)));
    var step = Math.round(cs * 0.96);
    var totalH = step * chars.length;
    var cy0 = L.bottom + Math.max(26, Math.round((room - totalH) / 2));
    var cx = L.x + L.w - cs * 0.72;
    g.save();
    g.translate(cx, cy0); g.rotate(-0.03);
    g.textAlign = 'center'; g.textBaseline = 'top';
    g.font = '900 ' + cs + 'px "Nanum Brush Script", "Nanum Myeongjo", "Noto Serif KR", "Noto Serif CJK KR", "Batang", "AppleMyungjo", serif';
    g.fillStyle = '#231a14';
    for (var c = 0; c < chars.length; c++) {
      g.save();
      g.translate((c % 2 ? 4 : -3), 0); g.rotate(c % 2 ? -0.035 : 0.03);
      g.fillText(chars[c], 0, c * step);
      g.restore();
    }
    /* ink splashes around the brush work */
    var spl = [[-cs * 0.56, -6, 0.045], [cs * 0.54, totalH * 0.18, 0.03],
      [-cs * 0.48, totalH * 0.64, 0.028], [cs * 0.56, totalH * 0.92, 0.05]];
    g.fillStyle = 'rgba(35,26,20,.66)';
    spl.forEach(function (sp) { g.beginPath(); g.arc(sp[0], sp[1], cs * sp[2], 0, Math.PI * 2); g.fill(); });
    g.restore();
    /* the red seal, stamped over the foot of the writing */
    var ss = Math.round(cs * 0.60);
    var sealCX = cx + cs * 0.80, sealCY = cy0 + totalH - cs * 0.08;
    g.save(); g.translate(sealCX, sealCY); g.rotate(0.06);
    rr(g, -ss / 2, -ss / 2, ss, ss, Math.round(ss * 0.14)); g.fillStyle = '#be382a'; g.fill();
    g.fillStyle = '#fff3ea'; g.font = '900 ' + Math.round(ss * 0.42) + 'px ' + FONT;
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('\uD55C', 0, -ss * 0.20); g.fillText('\uAD6D', 0, ss * 0.22);
    g.restore();
    /* place name, left of the calligraphy */
    var name = spotName(), kr = String((state.spot && state.spot.kr) || '');
    var hasKr = !!kr && kr !== name;
    var maxW = L.w - cs * 1.45 - 8;
    var nsize = 52;
    g.textAlign = 'left'; g.textBaseline = 'top';
    g.font = '800 ' + nsize + 'px ' + FONT;
    while (g.measureText(name).width > maxW && nsize > 26) { nsize -= 2; g.font = '800 ' + nsize + 'px ' + FONT; }
    var blockH = Math.round(nsize * 1.18) + (hasKr ? 36 : 0) + 52;
    var y0 = L.bottom + Math.max(26, Math.round((room - blockH) * 0.42));
    g.fillStyle = C.ink; g.fillText(name, L.x, y0);
    var y = y0 + Math.round(nsize * 1.18) + 2;
    if (hasKr) { g.font = '700 24px ' + FONT; g.fillStyle = '#9a8674'; g.fillText(kr, L.x, y); y += 34; }
    g.font = '700 27px ' + FONT; g.fillStyle = C.ink2;
    g.fillText(cityName() + '   \u00b7   ' + today(), L.x, y + 12);
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.font = '700 21px ' + FONT;
    g.fillStyle = C.sand;
    spaced(g, 'koreatravelbible.com', W / 2, domY, 1.7);
  }

  function renderCard() {
    var H = state.ratio === '9x16' ? 1920 : 1440, W = 1080;
    if (!cvs) { cvs = document.createElement('canvas'); ctx = cvs.getContext('2d'); }
    cvs.width = W; cvs.height = H;
    var g = ctx;
    g.setTransform(1, 0, 0, 1, 0, 0);
    g.clearRect(0, 0, W, H);
    if (state.skin === 'film') { drawFilmCard(g, W, H); return cvs; }
    if (state.skin === 'gold') { drawGoldCard(g, W, H); return cvs; }
    if (state.skin === 'hangul') { drawHangulCard(g, W, H); return cvs; }
    g.fillStyle = C.cream; g.fillRect(0, 0, W, H);
    var L = layout(W, H);
    g.save();
    drawPhoto(g, L);
    g.restore();
    g.save();
    drawStickers(g, L);
    g.restore();
    g.save();
    drawBand(g, L);
    g.restore();
    return cvs;
  }

  /* ------------------------------------------------------------- sheet markup */
  function ensure() {
    if (el) return;
    var back = document.createElement('div');
    back.className = 'ktb-pc-back';
    back.hidden = true;
    back.setAttribute('data-ktb-postcard', '1');
    back.innerHTML =
      '<div class="ktb-pc-sheet" role="dialog" aria-modal="true" aria-labelledby="ktb-pc-title" tabindex="-1">' +
      '<div class="ktb-pc-head"><b id="ktb-pc-title"><span data-pc="title"></span>' +
      '<span class="ktb-pc-sub" data-pc="sub"></span></b>' +
      '<button type="button" class="ktb-pc-x" aria-label="Close">✕</button></div>' +
      '<div class="ktb-pc-body">' +
      '<div class="ktb-pc-prev"></div>' +
      '<div class="ktb-pc-row ktb-pc-row--2">' +
      '<label class="ktb-pc-btn"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8.6A2.6 2.6 0 0 1 5.6 6h1.1l1-1.6h5.6L14.4 6h4A2.6 2.6 0 0 1 21 8.6v7.8A2.6 2.6 0 0 1 18.4 19H5.6A2.6 2.6 0 0 1 3 16.4z"/><circle cx="12" cy="12.4" r="3.3"/></svg>' +
      '<span data-pc="cam"></span><input type="file" accept="image/*" capture="user" data-pc="camIn"></label>' +
      '<label class="ktb-pc-btn"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.6"/><circle cx="8.4" cy="10" r="1.5"/><path d="M4.6 17.6l5.1-5 3.4 3.2 3-2.7 3.3 3.1"/></svg>' +
      '<span data-pc="gal"></span><input type="file" accept="image/*" data-pc="galIn"></label>' +
      '</div>' +
      '<div class="ktb-pc-row" data-pc="useWrap" hidden><button type="button" class="ktb-pc-btn" data-pc="use"><span data-pc="useplace"></span></button></div>' +
      '<div class="ktb-pc-ratio"><button type="button" data-r="3x4" aria-pressed="true" data-pc="r34"></button>' +
      '<button type="button" data-r="9x16" aria-pressed="false" data-pc="r916"></button></div>' +
      '<div class="ktb-pc-skins-h"><b data-pc="skins"></b><span data-pc="skinsHint"></span></div>' +
      '<div class="ktb-pc-skins"><div class="ktb-pc-skins-in" data-pc="skinsTray"></div></div>' +
      '<div class="ktb-pc-tray-h"><b data-pc="stick"></b><span data-pc="cap"></span></div>' +
      '<div class="ktb-pc-tray"><div class="ktb-pc-tray-in" data-pc="tray"></div></div>' +
      '<div class="ktb-pc-acts">' +
      '<button type="button" class="ktb-pc-btn ktb-pc-save" data-pc="save"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v10"/><path d="M8.2 10.6 12 14.6l3.8-4"/><path d="M4.6 17.4v1.2A1.6 1.6 0 0 0 6.2 20h11.6a1.6 1.6 0 0 0 1.6-1.4v-1.2"/></svg><span data-pc="saveLb"></span></button>' +
      '<button type="button" class="ktb-pc-btn" data-pc="share"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 16.4V4.8"/><path d="M8.2 8.6 12 4.8l3.8 3.8"/><path d="M4.8 13v4.6A1.6 1.6 0 0 0 6.4 19.2h11.2a1.6 1.6 0 0 0 1.6-1.6V13"/></svg><span data-pc="shareLb"></span></button>' +
      '</div>' +
      '<p class="ktb-pc-note" data-pc="note"></p>' +
      '<p class="ktb-pc-copy"><button type="button" data-pc="copy"></button></p>' +
      '<p class="ktb-pc-live" data-pc="live" aria-live="polite"></p>' +
      '</div></div>';
    document.body.appendChild(back);

    el = {
      back: back,
      sheet: back.querySelector('.ktb-pc-sheet'),
      prev: back.querySelector('.ktb-pc-prev'),
      tray: back.querySelector('[data-pc="tray"]'),
      skinsTray: back.querySelector('[data-pc="skinsTray"]'),
      skinsHint: back.querySelector('[data-pc="skinsHint"]'),
      useWrap: back.querySelector('[data-pc="useWrap"]'),
      note: back.querySelector('[data-pc="note"]'),
      live: back.querySelector('[data-pc="live"]'),
      camIn: back.querySelector('[data-pc="camIn"]'),
      galIn: back.querySelector('[data-pc="galIn"]')
    };
    back.querySelector('.ktb-pc-x').addEventListener('click', close);
    back.addEventListener('click', function (e) { if (e.target === back) close(); });
    el.camIn.addEventListener('change', onFile);
    el.galIn.addEventListener('change', onFile);
    back.querySelector('[data-pc="use"]').addEventListener('click', function () {
      state.photo = null; state.type = 'place_b';
      syncSrc(); renderNow();
    });
    back.querySelectorAll('.ktb-pc-ratio button').forEach(function (b) {
      b.addEventListener('click', function () {
        var r = b.getAttribute('data-r');
        if (r === state.ratio) return;
        state.ratio = r;
        back.querySelectorAll('.ktb-pc-ratio button').forEach(function (o) {
          o.setAttribute('aria-pressed', o.getAttribute('data-r') === r ? 'true' : 'false');
        });
        renderNow();
      });
    });
    back.querySelector('[data-pc="save"]').addEventListener('click', save);
    back.querySelector('[data-pc="share"]').addEventListener('click', share);
    back.querySelector('[data-pc="copy"]').addEventListener('click', function () { copy('copy_button'); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !back.hidden) close();
    });
  }

  function paintLabels() {
    el.back.querySelectorAll('[data-pc]').forEach(function (n) {
      var k = n.getAttribute('data-pc');
      if (k === 'title' || k === 'sub' || k === 'cam' || k === 'gal' || k === 'useplace' ||
        k === 'r34' || k === 'r916' || k === 'stick' || k === 'cap' || k === 'saveLb' ||
        k === 'shareLb' || k === 'copy' || k === 'skins') {
        n.textContent = t({ title: 'title', sub: 'sub', cam: 'cam', gal: 'gal', useplace: 'useplace', r34: 'r34', r916: 'r916', stick: 'stick', cap: 'cap', saveLb: 'save', shareLb: 'share', copy: 'copy', skins: 'skins' }[k]);
      }
    });
    el.back.querySelector('.ktb-pc-x').setAttribute('aria-label', t('close'));
  }

  /* --------------------------------------------------------------- tray build */
  function buildTray() {
    var box = el.tray;
    box.innerHTML = '';
    stickerOrder().forEach(function (st) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'ktb-pc-st';
      b.setAttribute('data-sid', st.id);
      b.setAttribute('aria-pressed', state.active.indexOf(st.id) >= 0 ? 'true' : 'false');
      var bx = document.createElement('span'); bx.className = 'ktb-pc-st-bx';
      var c = document.createElement('canvas'); c.width = 100; c.height = 100;
      bx.appendChild(c);
      var lb = document.createElement('span'); lb.className = 'ktb-pc-st-lb';
      lb.textContent = labelOf(st);
      b.appendChild(bx); b.appendChild(lb);
      box.appendChild(b);
      drawThumb(c, st);
      b.addEventListener('click', function () { toggleSticker(st.id); });
    });
  }
  function drawThumb(c, st) {
    var g = c.getContext('2d');
    g.setTransform(1, 0, 0, 1, 0, 0);
    g.clearRect(0, 0, c.width, c.height);
    var u = 66, b = stickerBox(g, st, u);
    var s = Math.min((c.width - 14) / b[0], (c.height - 14) / b[1]);
    g.save();
    g.translate(c.width / 2, c.height / 2);
    g.scale(s, s);
    st.art(g, -b[0] / 2, -b[1] / 2, b[0], b[1], u);
    g.restore();
  }

  /* ------------------------------------------------------- the reward shelf */
  function unlockSkins(trigger) {
    if (skinsUnlocked()) return false;
    try { localStorage.setItem(KEY_REWARD, '1'); } catch (e) {}
    buildSkins();
    track('postcard_reward_unlock',
      Object.assign(evParams(), { trigger: trigger || 'unknown' }));
    return true;
  }
  function buildSkins() {
    var box = el && el.skinsTray;
    if (!box) return;
    var open = skinsUnlocked();
    box.innerHTML = '';
    SKINS.forEach(function (sk) {
      var locked = !open && sk.id !== 'classic';
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'ktb-pc-sk' + (sk.id === 'classic' ? '' : ' ktb-pc-sk--special') +
        (locked ? ' is-locked' : '') + (state.skin === sk.id ? ' is-on' : '');
      b.setAttribute('data-sk', sk.id);
      b.setAttribute('aria-pressed', state.skin === sk.id ? 'true' : 'false');
      if (locked) b.setAttribute('aria-label', t(sk.lk) + ' \u00b7 ' + t('skinsHintLocked'));
      var c = document.createElement('canvas');
      c.width = 132; c.height = 176; c.className = 'ktb-pc-sk-cv';
      drawSkinThumb(c, sk.id);
      b.appendChild(c);
      var lb = document.createElement('span'); lb.className = 'ktb-pc-sk-lb';
      lb.textContent = t(sk.lk);
      b.appendChild(lb);
      if (locked) {
        var lk = document.createElement('span'); lk.className = 'ktb-pc-sk-lock'; lk.setAttribute('aria-hidden', 'true');
        lk.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="2.4"/><path d="M8.2 10.5V8a3.8 3.8 0 0 1 7.6 0v2.5"/></svg>';
        b.appendChild(lk);
      }
      b.addEventListener('click', function () {
        if (!skinsUnlocked() && sk.id !== 'classic') { say(t('noteLocked'), true); return; }
        if (state.skin === sk.id) return;
        state.skin = sk.id;
        buildSkins();
        say('', false);
        renderNow(true);
        track('postcard_skin', evParams());
      });
      box.appendChild(b);
    });
    if (el.skinsHint) el.skinsHint.textContent = open ? t('skinsHintOpen') : t('skinsHintLocked');
  }
  /* small preview of each design for the shelf: the same motifs, reduced */
  function drawSkinThumb(c, id) {
    var g = c.getContext('2d'), W = c.width, H = c.height;
    g.setTransform(1, 0, 0, 1, 0, 0);
    g.clearRect(0, 0, W, H);
    function photo(x, y, w, h) {
      var gr = g.createLinearGradient(x, y, x + w, y + h);
      gr.addColorStop(0, '#ffe6d8'); gr.addColorStop(1, '#f6ad92');
      g.fillStyle = gr; g.fillRect(x, y, w, h);
    }
    if (id === 'classic') {
      g.fillStyle = '#fff7f2'; g.fillRect(0, 0, W, H);
      g.save(); rr(g, 10, 10, W - 20, H * 0.64, 7); g.clip(); photo(10, 10, W - 20, H * 0.64); g.restore();
      g.fillStyle = '#2e2a26'; g.fillRect(12, H * 0.73, W * 0.60, 9);
      g.fillStyle = '#7a6e68'; g.fillRect(12, H * 0.82, W * 0.40, 6);
      g.fillStyle = '#c4ac9d'; g.fillRect(W * 0.3, H - 14, W * 0.4, 4);
    } else if (id === 'film') {
      g.fillStyle = '#f2e9d9'; g.fillRect(0, 0, W, H);
      g.fillStyle = '#fffdf7'; rr(g, 7, 7, W - 14, H - 14, 7); g.fill();
      g.fillStyle = '#211b17'; rr(g, 17, 17, W - 34, H * 0.60, 5); g.fill();
      g.fillStyle = '#fffdf7';
      for (var y = 22; y < 17 + H * 0.60 - 9; y += 13) { g.fillRect(21, y, 5, 7); g.fillRect(W - 26, y, 5, 7); }
      photo(28, 24, W - 56, H * 0.60 - 14);
      g.fillStyle = '#8a735d'; g.font = 'italic 700 13px "Courier New", monospace';
      g.fillText('Seoul 26', 18, H - 16);
    } else if (id === 'gold') {
      g.fillStyle = '#1c1612'; g.fillRect(0, 0, W, H);
      g.strokeStyle = goldFill(g, 0, 0, W, H); g.lineWidth = 3;
      rr(g, 7, 7, W - 14, H - 14, 7); g.stroke();
      photo(18, 18, W - 36, H * 0.55);
      g.strokeStyle = goldFill(g, 0, 0, W, H); g.lineWidth = 1.6; g.strokeRect(18, 18, W - 36, H * 0.55);
      g.beginPath(); g.arc(W - 32, H - 46, 20, 0, Math.PI * 2);
      g.strokeStyle = goldFill(g, W - 52, H - 66, W - 12, H - 26); g.lineWidth = 3; g.stroke();
      g.beginPath(); g.arc(W - 32, H - 46, 13, 0, Math.PI * 2); g.lineWidth = 1.2; g.stroke();
      g.fillStyle = goldFill(g, 14, H - 46, W * 0.55, H - 24); g.fillRect(16, H - 46, 38, 7);
    } else if (id === 'hangul') {
      g.fillStyle = '#faf4e8'; g.fillRect(0, 0, W, H);
      g.save(); rr(g, 10, 10, W - 20, H * 0.60, 7); g.clip(); photo(10, 10, W - 20, H * 0.60); g.restore();
      g.fillStyle = '#231a14';
      g.font = '900 27px "Nanum Brush Script", "Nanum Myeongjo", "Noto Serif KR", "Batang", serif';
      g.textAlign = 'center'; g.textBaseline = 'top';
      g.fillText('\uC11C', W - 32, H * 0.63);
      g.fillText('\uC6B8', W - 32, H * 0.63 + 26);
      g.fillStyle = '#be382a'; rr(g, W - 47, H - 32, 20, 20, 3); g.fill();
      g.fillStyle = '#fff3ea'; g.font = '900 10px ' + FONT; g.textBaseline = 'middle'; g.fillText('\uD55C', W - 37, H - 22);
      g.fillStyle = '#2e2a26'; g.fillRect(12, H * 0.74, W * 0.42, 7);
    }
  }

  function toggleSticker(id) {
    var i = state.active.indexOf(id);
    if (i >= 0) state.active.splice(i, 1);
    else {
      if (state.active.length >= MAX_ST) { say(t('noteMax'), true); return; }
      state.active.push(id);
    }
    el.tray.querySelectorAll('.ktb-pc-st').forEach(function (b) {
      b.setAttribute('aria-pressed', state.active.indexOf(b.getAttribute('data-sid')) >= 0 ? 'true' : 'false');
    });
    say('', false);
    renderNow();
  }

  /* ------------------------------------------------------------------ preview */
  function say(msg, warn) {
    if (!el) return;
    el.note.textContent = msg || '';
    el.note.className = 'ktb-pc-note' + (warn ? ' is-warn' : '');
    el.live.textContent = msg || '';
  }
  function renderNow(now) {
    clearTimeout(renderT);
    renderT = setTimeout(paint, now ? 0 : 110);
  }
  function paint() {
    if (!el || el.back.hidden) return;
    var cv = renderCard();
    var key = state.seq + '|' + state.type + '|' + state.ratio + '|' +
      (state.skin || 'classic');
    if (genKey !== key) {
      genKey = key; genCount++;
      track('postcard_generate', Object.assign(evParams(), {
        generate_index: genCount,
        first_generate: genCount === 1 ? 'yes' : 'no'
      }));
    }
    if (cv.toBlob) {
      cv.toBlob(function (b) {
        if (b) setPreview(b);
        else setPreviewData(cv.toDataURL('image/png'));
      }, 'image/png');
    } else setPreviewData(cv.toDataURL('image/png'));
  }
  function setPreview(blob) {
    lastBlob = blob;
    if (objUrl) URL.revokeObjectURL(objUrl);
    objUrl = URL.createObjectURL(blob);
    var im = document.createElement('img');
    im.src = objUrl; im.alt = t('prevAlt');
    el.prev.innerHTML = ''; el.prev.appendChild(im);
    el.prev.classList.remove('is-empty');
  }
  function setPreviewData(url) {
    lastBlob = null;
    var im = document.createElement('img');
    im.src = url; im.alt = t('prevAlt');
    el.prev.innerHTML = ''; el.prev.appendChild(im);
    el.prev.classList.remove('is-empty');
  }
  /* one parameter set on every postcard event, so generate / save / share
     can be divided by the same denominator and split by language and place */
  function evParams() {
    return {
      card_type: state.type, ratio: state.ratio, skin: state.skin || 'classic',
      lang: state.lang,
      spot_no: state.spot && state.spot.no ? state.spot.no : '',
      city: cityOf(),
      sticker_used: state.active.length ? 'yes' : 'no',
      stickers: state.active.join(',')
    };
  }

  /* --------------------------------------------------------------- the photo */
  function onFile(e) {
    var inp = e.currentTarget, f = inp.files && inp.files[0];
    try { inp.value = ''; } catch (err) {}
    if (!f) return;
    var url = URL.createObjectURL(f);
    var im = new Image();
    im.decoding = 'async';
    im.onload = function () {
      URL.revokeObjectURL(url);
      state.photo = shrink(im);
      state.type = 'selfie_dc';
      syncSrc();
      renderNow();
    };
    im.onerror = function () {
      URL.revokeObjectURL(url);
      say(t('noteFail'), true);
    };
    im.src = url;
  }
  /* a 12 MP selfie is more than a 1080 px card needs, and a phone has little room:
     anything above 2600 px on its long side comes down once, before compositing */
  function shrink(img) {
    var iw = img.naturalWidth || img.width, ih = img.naturalHeight || img.height;
    var max = 2600;
    if (Math.max(iw, ih) <= max) return img;
    var s = max / Math.max(iw, ih);
    var c = document.createElement('canvas');
    c.width = Math.round(iw * s); c.height = Math.round(ih * s);
    c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
    return c;
  }
  function syncSrc() {
    if (!el) return;
    el.useWrap.hidden = !state.photo;
  }
  function loadPlacePhoto(s) {
    state.placeImg = null;
    var url = (s && s.photoUrl) || '';
    if (!url) return;
    /* a photo served from the main host onto the cn host would taint the canvas;
       the same file lives under the host the reader is on */
    try {
      var u = new URL(url, location.href);
      if (u.host !== location.host) { u.protocol = location.protocol; u.host = location.host; }
      url = u.href;
    } catch (err) {}
    var im = new Image();
    im.decoding = 'async';
    im.onload = function () { if (state.spot === s) { state.placeImg = im; renderNow(); } };
    im.src = url;
  }
  function loadSeori() {
    var im = new Image();
    im.onload = function () {
      seoriImg = im;
      if (el) buildTray();
      if (state.active.indexOf('seori') >= 0) renderNow();
    };
    im.src = '/assets/seori-logo.png';
  }

  /* ------------------------------------------------------------ save + share */
  function fileName() {
    return 'koreatravelbible-' + cityCode().toLowerCase() + '-' + today().replace(/\./g, '') + '.png';
  }
  function save() {
    if (!lastBlob) {
      track('postcard_save', Object.assign(evParams(),
        { method: 'none', result: 'no_image' }));
      say(t('noteFail'), true); return;
    }
    var just = unlockSkins('save');
    if (!isIAB()) {
      var a = document.createElement('a');
      a.href = objUrl; a.download = fileName(); a.rel = 'noopener';
      document.body.appendChild(a); a.click(); a.remove();
      track('postcard_save', Object.assign(evParams(),
        { method: 'download', result: 'download_started' }));
    } else {
      /* in-app browser: no download is triggered, the reader long-presses
         the preview — count it apart from a real download */
      track('postcard_save', Object.assign(evParams(),
        { method: 'iab', result: 'longpress_needed' }));
    }
    say(just ? t('noteUnlocked') : t('note'), false);
    el.prev.scrollIntoView({ block: 'center', behavior: 'smooth' });
  }
  function shareText() {
    var u = location.origin + '/hub/nearby/?utm_source=passport_card' +
      '&utm_medium=share&utm_campaign=postcard&utm_content=' +
      state.type + '#spot-' + (state.spot && state.spot.no ? state.spot.no : '');
    var vd = state.spot && state.spot.verified;
    return spotName() + ' · ' + cityName() + (vd ? '\n' + t('checkedOn', { d: vd }) : '') + '\n' + u;
  }
  /* postcard_share_click = the attempt; postcard_share = the outcome, with
     method (webshare|copy) and result, so a cancelled share sheet or a
     failed copy is never counted as a share. The skins unlock on a
     completed share/copy, not on the click. */

  /* B3: after a completed share, suggest the next card — a saved place in
     the same city first (local favs only), else any open place there.
     Reads spot-status.json for names; failure is silent. */
  function suggestNext() {
    try {
      fetch('/hub/data/spot-status.json').then(function (r) { return r.json(); })
      .then(function (doc) {
        var favs = [];
        try { favs = JSON.parse(localStorage.getItem('ktbhub.favs.v1') || '[]'); } catch (e) {}
        var cur = state.spot && state.spot.no, city = cityOf(), best = null;
        Object.keys(doc.spots || {}).forEach(function (k) {
          var e = doc.spots[k], no = Number(k);
          if (no === cur || e.city !== city || e.status === 'closed_today' || e.status === 'unknown') return;
          var score = (favs.indexOf(no) >= 0 ? 2 : 0) + (e.grp === (state.spot && state.spot.grp) ? 1 : 0);
          if (!best || score > best.score) best = { no: no, e: e, score: score };
        });
        if (!best || !el) return;
        var nm = (best.e.name && (best.e.name[state.lang === 'zh' ? 'zh' : state.lang] || best.e.name.en)) || '';
        var a = document.createElement('a');
        a.href = '/hub/nearby/#spot-' + best.no;
        a.textContent = t('nextCard', { name: nm });
        a.style.cssText = 'display:inline-flex;min-height:44px;align-items:center;margin-top:6px;' +
          'padding:0 14px;border-radius:999px;background:#ffe9e1;color:#d93b28;font-weight:700;text-decoration:none';
        a.addEventListener('click', function () {
          track('postcard_next_suggest_click', Object.assign(evParams(), { next_spot_no: best.no }));
        });
        el.live.appendChild(document.createElement('br')); el.live.appendChild(a);
      }).catch(function () {});
    } catch (e) {}
  }
  function share() {
    if (shareBusy) return;
    /* unlock stays on the click, as shipped: measurement splits click from
       completion, but the reward rule itself is unchanged */
    var just = unlockSkins('share');
    if (just) say(t('noteUnlocked'), false);
    var text = shareText();
    if (isIAB() || typeof navigator.share !== 'function') {
      track('postcard_share_click', Object.assign(evParams(),
        { method: 'copy', entry: 'share_button' }));
      copy('share_button');
      return;
    }
    shareBusy = true;
    track('postcard_share_click', Object.assign(evParams(),
      { method: 'webshare', entry: 'share_button' }));
    var file = null;
    try { if (lastBlob) file = new File([lastBlob], fileName(), { type: 'image/png' }); } catch (e) {}
    var withFile = !!(file && navigator.canShare && navigator.canShare({ files: [file] }));
    var payload = withFile ? { files: [file], text: text }
      : { title: 'Korea Travel Bible', text: text };
    navigator.share(payload).then(function () {
      shareBusy = false;
      track('postcard_share', Object.assign(evParams(),
        { method: 'webshare', entry: 'share_button',
          result: 'success', with_file: withFile ? 'yes' : 'no' }));
      suggestNext();
    }, function (err) {
      shareBusy = false;
      track('postcard_share', Object.assign(evParams(),
        { method: 'webshare', entry: 'share_button',
          result: err && err.name === 'AbortError' ? 'cancel' : 'error',
          with_file: withFile ? 'yes' : 'no' }));
    });
  }
  function copy(entry) {
    entry = entry || 'copy_button';
    if (entry === 'copy_button') {
      track('postcard_share_click', Object.assign(evParams(),
        { method: 'copy', entry: entry }));
      if (unlockSkins('copy')) say(t('noteUnlocked'), false);
    }
    var text = shareText();
    var done = function (ok) {
      track('postcard_share', Object.assign(evParams(),
        { method: 'copy', entry: entry,
          result: ok ? 'copy_success' : 'copy_fail' }));
      say(ok ? t('noteCopied') : t('noteFail'), !ok);
      if (ok) suggestNext();
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(
        function () { done(true); },
        function () { done(legacyCopy(text)); });
    } else { done(legacyCopy(text)); }
  }
  function legacyCopy(text) {
    try {
      var ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', '');
      ta.style.cssText = 'position:fixed;top:-1000px;left:0;opacity:0';
      document.body.appendChild(ta); ta.select();
      var ok = document.execCommand('copy'); ta.remove();
      return !!ok;
    } catch (e) { return false; }
  }

  /* --------------------------------------------------------------- open/close */
  function open(opts) {
    var s = opts && opts.spot;
    if (!s) return;
    ensure();
    state.spot = s;
    state.lang = normLang(opts.lang || (window.HUB && window.HUB.lang ? window.HUB.lang() : 'en'));
    state.ratio = '3x4';
    state.type = 'place_b';
    state.skin = 'classic';
    state.photo = null;
    state.active = [];
    state.seq++;
    genKey = ''; genCount = 0; shareBusy = false;
    lastFocus = document.activeElement;
    if (!seoriImg) loadSeori();
    paintLabels();
    buildSkins();
    buildTray();
    el.prev.innerHTML = '<span class="ktb-pc-st-lb">' + esc(t('title')) + '</span>';
    el.prev.classList.add('is-empty');
    el.useWrap.hidden = true;
    el.back.querySelectorAll('.ktb-pc-ratio button').forEach(function (o) {
      o.setAttribute('aria-pressed', o.getAttribute('data-r') === '3x4' ? 'true' : 'false');
    });
    say(isIAB() ? t('note') : '', false);
    el.back.hidden = false;
    state.open = true;
    document.documentElement.style.overflow = 'hidden';
    try { el.sheet.focus({ preventScroll: true }); } catch (e) {}
    /* open before the first paint, so the funnel order is open -> generate */
    track('postcard_open', evParams());
    loadPlacePhoto(s);
    renderNow(true);
    /* a deep link that asks for the card opens it with the first paint */
    try { window.dispatchEvent(new CustomEvent('ktb:postcard-open', { detail: { no: s.no } })); } catch (e) {}
  }
  function close() {
    if (!el || el.back.hidden) return;
    el.back.hidden = true;
    state.open = false;
    document.documentElement.style.overflow = '';
    if (objUrl) { URL.revokeObjectURL(objUrl); objUrl = null; }
    if (lastFocus && lastFocus.focus) { try { lastFocus.focus({ preventScroll: true }); } catch (e) {} }
    lastFocus = null;
  }

  window.KTBPostcard = {
    open: open, close: close,
    isOpen: function () { return !!(el && !el.back.hidden); },
    _render: renderCard,
    _taegeukgi: drawTaegeukgi,
    _skinsUnlocked: skinsUnlocked
  };
})();
