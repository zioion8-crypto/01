/* KTB place detail sheet (2104, #102709) — the place itself opens when a card is
   tapped: the whole checked pack (hours, prices, payment, tips, history, photos,
   etiquette, walking route, sources) in the reader's language.
   Data: whatever the caller hands over (rich-v2 record). Null fields are never
   rendered — no empty "none" rows. Labels: en / ja / tw (zh-Hant) / cn / es.
   Use: KTBSpotDetail.open(spot, {lang, lookup, onFav, onLocked, setHash}).
   No network calls of its own; never prints coordinates. */
(function () {
  if (window.KTBSpotDetail) return;

  var L = {
    en: {
      close: 'Close', checked: 'Checked {d}', naver: 'Naver Map', google: 'Google Maps',
      save: 'Save', saved: 'Saved', tip1: 'In one line', payHow: 'How to pay', brk: 'Break & last order',
      hours: 'Hours', closed: 'Closed', price: 'Price', subway: 'Subway',
      origin: 'Operator wording (Korean) shown as published.',
      payment: 'Payment', solo: 'Eating alone', peak: 'Busy times', photo: 'Photo spot',
      hi: 'Highlights', how: 'How to enjoy', local: 'Local tip', wait: 'Waiting', uniq: 'Only here',
      hist: 'History', kcult: 'K-culture', good: 'Good to know', walk: 'Walk-on route',
      near: 'Nearby in this guide', disc: 'Fact check', src: 'Sources',
      bestTime: 'Best light', tripod: 'Tripod', tripodOk: 'Allowed', tripodNo: 'Not allowed',
      soloOk: 'Fine for one', soloNo: 'Tricky alone', soloMin: 'Minimum order',
      peakPeak: 'Busiest', peakBest: 'Quietest',
      fac: 'Restrooms & facilities', lock: 'Luggage', souv: 'Souvenirs', etiq: 'Etiquette',
      payCard: 'Foreign card', payCash: 'Cash', payTmoney: 'T-money', payWow: 'WOWPASS', payApple: 'Apple Pay',
      open: 'Open', needPass: 'Pass only', foot: 'Korea Travel Bible · checked {d}'
    },
    ja: {
      close: '閉じる', checked: '確認済み {d}', naver: 'ネイバーマップ', google: 'Googleマップ',
      save: '保存', saved: '保存済み', tip1: 'ひとことで', payHow: '支払い方法', brk: '休憩・ラストオーダー',
      hours: '営業時間', closed: '休み', price: '価格', subway: '地下鉄',
      origin: '掲載元の韓国語原文をそのまま表示しています。',
      payment: '支払い', solo: 'おひとり様', peak: '混雑', photo: '撮影スポット',
      hi: 'ハイライト', how: '楽しみ方', local: '地元のコツ', wait: '待ち時間', uniq: 'ここだけ',
      hist: '歴史・由来', kcult: 'Kカルチャー', good: '知っておきたい', walk: '徒歩ルート',
      near: '近くの場所', disc: 'ファクトチェック', src: '出典',
      bestTime: '狙い目', tripod: '三脚', tripodOk: '可', tripodNo: '不可',
      soloOk: '一人でもOK', soloNo: '一人だと難しい', soloMin: '最低注文',
      peakPeak: '最も混む', peakBest: '空く時間',
      fac: 'トイレ・設備', lock: '荷物', souv: 'お土産', etiq: 'マナー',
      payCard: '海外カード', payCash: '現金', payTmoney: 'Tマネー', payWow: 'WOWPASS', payApple: 'Apple Pay',
      open: '開く', needPass: 'パス限定', foot: 'Korea Travel Bible · {d} 確認'
    },
    zh: {
      close: '關閉', checked: '已確認 {d}', naver: 'Naver 地圖', google: 'Google 地圖',
      save: '收藏', saved: '已收藏', tip1: '一句話', payHow: '付款方式', brk: '休息・最後點餐',
      hours: '營業時間', closed: '公休', price: '價格', subway: '地鐵',
      origin: '以下為業者公布的韓文原文，照原樣呈現。',
      payment: '付款', solo: '一人用餐', peak: '人潮', photo: '拍照點',
      hi: '亮點', how: '這樣玩', local: '在地訣竅', wait: '候位', uniq: '只有這裡',
      hist: '歷史由來', kcult: 'K-文化', good: '實用資訊', walk: '步行路線',
      near: '附近順遊', disc: '查證筆記', src: '資料來源',
      bestTime: '最佳時段', tripod: '腳架', tripodOk: '可', tripodNo: '不可',
      soloOk: '一人也OK', soloNo: '一人較難', soloMin: '低消',
      peakPeak: '最擁擠', peakBest: '較空',
      fac: '洗手間・設施', lock: '寄物', souv: '伴手禮', etiq: '禮儀',
      payCard: '海外卡', payCash: '現金', payTmoney: 'T-money', payWow: 'WOWPASS', payApple: 'Apple Pay',
      open: '開啟', needPass: '需要通行證', foot: 'Korea Travel Bible · {d} 查核'
    },
    cn: {
      close: '关闭', checked: '已核实 {d}', naver: 'Naver 地图', google: 'Google 地图',
      save: '收藏', saved: '已收藏', tip1: '一句话', payHow: '付款方式',
      hours: '营业时间', closed: '休息日', price: '价格', subway: '地铁',
      origin: '以下为商家公布的韩文原文，按原样呈现。',
      brk: '休息・最后点餐',
      payment: '付款', solo: '一人用餐', peak: '人潮', photo: '拍照点',
      hi: '亮点', how: '这样玩', local: '本地窍门', wait: '等位', uniq: '只有这里有',
      hist: '历史渊源', kcult: 'K-文化', good: '实用信息', walk: '步行路线',
      near: '附近顺游', disc: '核实笔记', src: '资料来源',
      bestTime: '最佳时段', tripod: '三脚架', tripodOk: '可', tripodNo: '不可',
      soloOk: '一人也OK', soloNo: '一人较难', soloMin: '最低消费',
      peakPeak: '最拥挤', peakBest: '较空',
      fac: '洗手间·设施', lock: '寄存', souv: '伴手礼', etiq: '礼仪',
      payCard: '海外卡', payCash: '现金', payTmoney: 'T-money', payWow: 'WOWPASS', payApple: 'Apple Pay',
      open: '打开', needPass: '需要通行证', foot: 'Korea Travel Bible · {d} 核实'
    },
    es: {
      close: 'Cerrar', checked: 'Verificado {d}', naver: 'Mapa Naver', google: 'Google Maps',
      save: 'Guardar', saved: 'Guardado', tip1: 'En una línea', payHow: 'Cómo pagar', brk: 'Pausa y último pedido',
      hours: 'Horario', closed: 'Cierra', price: 'Precio', subway: 'Metro',
      origin: 'Texto del operador en coreano, tal como se publica.',
      payment: 'Pago', solo: 'Comer solo', peak: 'Afluencia', photo: 'Foto',
      hi: 'Lo mejor', how: 'Cómo disfrutarlo', local: 'Consejo local', wait: 'Espera', uniq: 'Solo aquí',
      hist: 'Historia', kcult: 'K-cultura', good: 'Bueno saber', walk: 'Ruta a pie',
      near: 'Cerca en esta guía', disc: 'Verificación', src: 'Fuentes',
      bestTime: 'Mejor luz', tripod: 'Trípode', tripodOk: 'Permitido', tripodNo: 'No permitido',
      soloOk: 'Bien para uno', soloNo: 'Mejor en grupo', soloMin: 'Mínimo',
      peakPeak: 'Más lleno', peakBest: 'Más tranquilo',
      fac: 'Baños e instalaciones', lock: 'Equipaje', souv: 'Recuerdos', etiq: 'Etiqueta',
      payCard: 'Tarjeta extranjera', payCash: 'Efectivo', payTmoney: 'T-money', payWow: 'WOWPASS', payApple: 'Apple Pay',
      open: 'Abrir', needPass: 'Solo con pase', foot: 'Korea Travel Bible · verificado {d}'
    }
  };
  var CAT = {
    en: { food: 'Eat & Drink', cafe: 'Cafe', market: 'Market', culture: 'Culture', indoor: 'Indoor', beauty: 'Beauty', kpop: 'K-Pop', transit: 'Transit' },
    ja: { food: 'グルメ', cafe: 'カフェ', market: '市場', culture: '文化', indoor: '屋内', beauty: 'ビューティー', kpop: 'K-POP', transit: '交通' },
    zh: { food: '美食', cafe: '咖啡', market: '市場', culture: '文化', indoor: '室內', beauty: '美妝', kpop: 'K-POP', transit: '交通' },
    cn: { food: '美食', cafe: '咖啡', market: '市场', culture: '文化', indoor: '室内', beauty: '美妆', kpop: 'K-POP', transit: '交通' },
    es: { food: 'Comida', cafe: 'Café', market: 'Mercado', culture: 'Cultura', indoor: 'Interior', beauty: 'Belleza', kpop: 'K-Pop', transit: 'Transporte' }
  };
  var CITY = {
    en: { Seoul: 'Seoul', Busan: 'Busan', Jeju: 'Jeju' },
    ja: { Seoul: 'ソウル', Busan: '釜山', Jeju: '済州' },
    zh: { Seoul: '首爾', Busan: '釜山', Jeju: '濟州' },
    cn: { Seoul: '首尔', Busan: '釜山', Jeju: '济州' },
    es: { Seoul: 'Seúl', Busan: 'Busán', Jeju: 'Jeju' }
  };
  /* 2105 rich-v3: the same slots can hold one string (operator wording) or a
     {ko,en,ja,tw,cn,es} dictionary (translated). A place name uses zh for
     traditional Chinese and kr for Korean; a rich field uses tw and ko. The
     reader's key is tried first, then the nearest fallback, so both shapes
     render without a branch at every call site. */
  var NAME_KEY = { en: ['en'], ja: ['ja'], zh: ['zh', 'tw'], cn: ['cn'], es: ['es', 'en'] };
  var PAY_TAGS = [['overseasCard', 'payCard'], ['cash', 'payCash'], ['tmoney', 'payTmoney'], ['wowpass', 'payWow'], ['applePay', 'payApple']];
  var HANGUL = /[\u3131-\u318e\uac00-\ud7a3]/;

  var back = null, sheet = null, scroll = null, lastFocus = null, cur = null, curOpts = {};

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function lang() {
    var l = curOpts.lang || (window.HUB && window.HUB.lang ? window.HUB.lang() : 'en');
    return L[l] ? l : 'en';
  }
  function T(k, v) {
    var d = L[lang()] || L.en, s = d[k] != null ? d[k] : L.en[k];
    if (s == null) s = k;
    if (v) Object.keys(v).forEach(function (n) { s = s.replace('{' + n + '}', v[n]); });
    return s;
  }
  function pick(v) {
    if (v == null) return '';
    if (typeof v === 'string') return v;
    if (typeof v !== 'object') return String(v);
    var ks = (NAME_KEY[lang()] || NAME_KEY.en).concat(['en', 'ko', 'kr']);
    for (var i = 0; i < ks.length; i++) {
      var s = v[ks[i]];
      if (s != null && String(s).trim()) return String(s);
    }
    return '';
  }
  /* true when what the reader sees came from a translated slot — then the KR
     mark and the "operator wording" caption would be wrong. */
  function translated(v) {
    if (!v || typeof v !== 'object') return false;
    var ks = NAME_KEY[lang()] || NAME_KEY.en;
    for (var i = 0; i < ks.length; i++) {
      var s = v[ks[i]];
      if (s != null && String(s).trim()) return true;
    }
    return false;
  }
  function firstOf() {
    for (var i = 0; i < arguments.length; i++) {
      var v = arguments[i];
      if (v && typeof v === 'string' && v.trim()) return v.trim();
      if (v && typeof v === 'object') { var s = pick(v); if (s) return s; }
    }
    return '';
  }
  function nameOfSpot(s) {
    if (!s) return '';
    if (s.name && typeof s.name === 'object') return pick(s.name);
    var k = NAME_KEY[lang()] || 'en';
    if (lang() === 'zh' && s.zh) return s.zh;
    if (lang() === 'cn' && s.cn) return s.cn;
    if (lang() === 'ja' && s.ja) return s.ja;
    return s.en || s.kr || '';
  }
  function krName(s) {
    if (!s) return '';
    return (s.name && s.name.kr) || s.kr || '';
  }
  function addrOf(s) {
    if (lang() === 'cn') return s.addrCn || s.addr || '';
    if (lang() === 'zh') return s.addrZh || s.addr || '';
    if (lang() === 'ja') return s.addrJa || s.addr || '';
    return s.addr || '';
  }
  function catName(c) {
    /* the list's filter chip calls 'indoor' "Rain-proof" — true for a filter, wrong
       as the name of a place, so the sheet keeps its own category words. */
    return (CAT[lang()] || CAT.en)[c] || c;
  }
  function cityName(c) {
    return (CITY[lang()] || CITY.en)[c] || c;
  }
  function favs() {
    try { var a = JSON.parse(localStorage.getItem('ktbhub.favs.v1') || '[]'); return Array.isArray(a) ? a : []; }
    catch (e) { return []; }
  }
  function setFav(no, on) {
    var a = favs().filter(function (n) { return Number(n) !== Number(no); });
    if (on) a.push(Number(no));
    try { localStorage.setItem('ktbhub.favs.v1', JSON.stringify(a)); } catch (e) {}
    if (typeof curOpts.onFav === 'function') curOpts.onFav(Number(no), on);
  }

  /* ---------- small builders ---------- */
  function sec(title, body, raws) {
    if (!body) return '';
    /* a body that still holds Hangul is the operator's own Korean wording; the
       reader's language gets a small KR mark instead of a silent mix-up. A body
       whose every value came from a translated slot carries no mark (2105); a
       slot that is still a plain string keeps the old behaviour exactly. */
    var kr = '';
    if (lang() !== 'ko' && HANGUL.test(String(body).replace(/<[^>]*>/g, ''))) {
      /* a translated slot is never marked, even when a proper noun stays in
         Hangul; a plain string that holds Hangul is the operator's wording. */
      var plainKo = false, anyVal = false;
      if (raws) for (var i = 0; i < raws.length; i++) {
        var v = raws[i];
        if (v == null || (typeof v === 'string' && !v.trim())) continue;
        anyVal = true;
        if (typeof v === 'string' && HANGUL.test(v)) plainKo = true;
      }
      if (!raws || plainKo) kr = ' <span class="ktb-sd-krtag" title="Korean">KR</span>';
    }
    return '<section class="ktb-sd-sec"><h3>' + title + kr + '</h3>' + body + '</section>';
  }
  function para(t, cls) {
    t = String(t || '').trim();
    if (!t) return '';
    return '<p' + (cls ? ' class="' + cls + '"' : '') + '>' + esc(t) + '</p>';
  }
  function sub(label, t) {
    t = String(t || '').trim();
    if (!t) return '';
    return '<div class="sub"><b>' + esc(label) + '</b>' + esc(t) + '</div>';
  }
  function row(label, value) {
    value = pick(value).trim();
    if (!value) return '';
    return '<div class="ktb-sd-row"><span class="rk">' + esc(label) + '</span><span class="rv">' + esc(value) + '</span></div>';
  }
  function fact(icon, label, value, wide) {
    value = pick(value).trim();
    if (!value) return '';
    return '<div class="ktb-sd-fact' + (wide ? ' fw' : '') + '"><p class="k"><span aria-hidden="true">' + icon + '</span>' + esc(label) +
      '</p><p class="v">' + esc(value) + '</p></div>';
  }
  function hostOf(u) {
    try { return String(u).replace(/^https?:\/\//, '').replace(/^www\./, '').split('/')[0]; } catch (e) { return u; }
  }

  /* ---------- the sheet ---------- */
  function build(s) {
    var lg = lang();
    var out = '';
    var nm = nameOfSpot(s), kr = krName(s), addr = addrOf(s);
    var d = s.verified || s.checkedAt || '';

    /* top */
    out += '<div class="ktb-sd-head">';
    out += '<div class="ktb-sd-badges"><span class="ktb-sd-cat">' + esc(catName(s.cat)) + '</span>';
    if (d) out += '<span class="ktb-sd-check">✓ ' + esc(T('checked', { d: d })) + '</span>';
    out += '</div>';
    out += '<h2 id="ktb-sd-title">' + esc(nm) + '</h2>';
    if (kr && kr !== nm) out += '<p class="ktb-sd-kr" lang="ko">' + esc(kr) + '</p>';
    var where = [];
    if (curOpts.groupName) where.push(curOpts.groupName);
    else if (s.grp) where.push(s.grp);
    if (s.city) where.push(cityName(s.city));
    if (where.length) out += '<p class="ktb-sd-where">' + esc(where.join(' · ')) + '</p>';
    if (addr) out += '<p class="ktb-sd-addr">' + esc(addr) + '</p>';
    out += '<div class="ktb-sd-acts">';
    if (s.naver) out += '<a href="' + esc(s.naver) + '" target="_blank" rel="noopener" data-sd-ext>📍 ' + esc(T('naver')) + ' ↗</a>';
    if (s.google) out += '<a href="' + esc(s.google) + '" target="_blank" rel="noopener" data-sd-ext>🧭 ' + esc(T('google')) + ' ↗</a>';
    var on = favs().indexOf(Number(s.no)) >= 0;
    out += '<button type="button" class="ktb-sd-fav" aria-pressed="' + on + '" aria-label="' + esc(T(on ? 'saved' : 'save')) + '">' +
      (on ? '♥' : '♡') + '</button>';
    out += '</div></div>';

    /* one line */
    var tip1 = firstOf(s.tip);
    if (tip1) out += '<div class="ktb-sd-oneline"><b>' + esc(T('tip1')) + '</b>' + esc(tip1) + '</div>';

    /* quick facts — an odd one out takes the full width, so the grid never
       leaves a hole beside it */
    var FQ = [['🕒', 'hours', s.hours], ['📅', 'closed', s.closed], ['💰', 'price', s.priceRange],
              ['🚇', 'subway', s.subway], ['⏸️', 'brk', s.break]];
    var fl = [], anyHangul = false;
    FQ.forEach(function (x) {
      var v = pick(x[2]);
      if (!v.trim()) return;
      fl.push([x[0], T(x[1]), v]);
      if (typeof x[2] === 'string' && HANGUL.test(x[2])) anyHangul = true;
    });
    var facts = '';
    fl.forEach(function (x, i) { facts += fact(x[0], x[1], x[2], fl.length % 2 === 1 && i === fl.length - 1); });
    if (facts) out += '<div class="ktb-sd-facts">' + facts + '</div>';
    if (anyHangul && lg !== 'ko') out += '<p class="ktb-sd-orig">' + esc(T('origin')) + '</p>';

    /* payment */
    var p = s.payment || {};
    var pc = '';
    PAY_TAGS.forEach(function (t) {
      var v = p[t[0]];
      if (v === 'ok' || v === 'no') {
        pc += '<span class="ktb-sd-paychip' + (v === 'no' ? ' no' : '') + '"><span class="m">' + (v === 'ok' ? '✓' : '✕') + '</span>' + esc(T(t[1])) + '</span>';
      }
    });
    var pbody = '';
    if (pc) pbody += '<div class="ktb-sd-paychips">' + pc + '</div>';
    pbody += para(firstOf(p.note));
    var other = pick(p.other).trim(), raw = pick(p.raw).trim();
    if (other) pbody += '<p class="sub"><b>' + esc(T('payHow')) + '</b>' + esc(other) + '</p>';
    else if (raw) pbody += '<p class="sub"><b>' + esc(T('payHow')) + '</b>' + esc(raw) + '</p>';
    if (pbody) out += sec('💳 ' + esc(T('payment')), pbody, [p.other, p.raw, p.note]);

    /* eating alone */
    var sd = s.soloDining;
    if (sd && (sd.ok === true || sd.ok === false || sd.minOrder || (sd.note && pick(sd.note)))) {
      var b = '';
      if (sd.ok === true) b += '<span class="ktb-sd-tag">✓ ' + esc(T('soloOk')) + '</span>';
      if (sd.ok === false) b += '<span class="ktb-sd-tag warn">' + esc(T('soloNo')) + '</span>';
      var rows = row(T('soloMin'), sd.minOrder);
      if (rows) b += '<div class="ktb-sd-rows">' + rows + '</div>';
      b += para(firstOf(sd.note));
      out += sec('🍜 ' + esc(T('solo')), b, [sd.minOrder, sd.note]);
    }

    /* busy times */
    var ph = s.peakHours;
    if (ph && (ph.peak || ph.best || (ph.note && pick(ph.note)))) {
      var rows2 = row(T('peakPeak'), ph.peak) + row(T('peakBest'), ph.best);
      var b2 = rows2 ? '<div class="ktb-sd-rows">' + rows2 + '</div>' : '';
      b2 += para(firstOf(ph.note));
      out += sec('⏰ ' + esc(T('peak')), b2, [ph.peak, ph.best, ph.note]);
    }

    /* photo */
    var ps = firstOf(s.photoSpot), pt = s.photoTip || {};
    if (ps || pt.bestTime || (pt.note && pick(pt.note)) || pt.tripod === 'ok' || pt.tripod === 'no') {
      var b3 = para(ps);
      var rows3 = '';
      if (pt.bestTime) rows3 += row(T('bestTime'), pt.bestTime);
      if (pt.tripod === 'ok') rows3 += row(T('tripod'), T('tripodOk'));
      if (pt.tripod === 'no') rows3 += row(T('tripod'), T('tripodNo'));
      if (rows3) b3 += '<div class="ktb-sd-rows">' + rows3 + '</div>';
      b3 += para(firstOf(pt.note));
      if (s.photoUrl) b3 = '<p style="margin:0 0 7px"><img src="' + esc(s.photoUrl) + '" alt="' + esc(nm) +
        '" loading="lazy" style="width:100%;border-radius:12px"></p>' + b3;
      out += sec('📸 ' + esc(T('photo')), b3, [s.photoSpot, pt.bestTime, pt.note]);
    }

    /* the encyclopedic body */
    out += sec('🌟 ' + esc(T('hi')), para(firstOf(s.highlights)), [s.highlights]);
    out += sec('🧭 ' + esc(T('how')), para(firstOf(s.howToEnjoy)), [s.howToEnjoy]);
    out += sec('💡 ' + esc(T('local')), para(firstOf(s.localTip)), [s.localTip]);
    out += sec('⏳ ' + esc(T('wait')), para(firstOf(s.waitTip)), [s.waitTip]);
    out += sec('🔎 ' + esc(T('uniq')), para(firstOf(s.uniqueInsight)), [s.uniqueInsight]);
    out += sec('📜 ' + esc(T('hist')), para(firstOf(s.history)), [s.history]);
    out += sec('🎬 ' + esc(T('kcult')), para(firstOf(s.kCulture)), [s.kCulture]);

    /* good to know */
    var good = '';
    good += sub(T('fac'), firstOf(s.facilities));
    good += sub(T('lock'), firstOf(s.lockers));
    good += sub(T('souv'), firstOf(s.souvenir));
    good += sub(T('etiq'), firstOf(s.etiquette));
    out += sec('🧳 ' + esc(T('good')), good, [s.facilities, s.lockers, s.souvenir, s.etiquette]);

    /* walk-on + nearby */
    out += sec('🚶 ' + esc(T('walk')), para(firstOf(s.walkCourse)), [s.walkCourse]);
    var nn = (s.nearbyNos || []).filter(function (n) { return Number(n) > 0; });
    if (nn.length) {
      var chips = '';
      nn.forEach(function (no) {
        var rec = (typeof curOpts.lookup === 'function') ? curOpts.lookup(Number(no)) : null;
        /* 2026-12-14: nothing is locked any more, so a neighbour always reads as
           its own name; only a place the list does not know keeps a number. */
        var label = rec ? nameOfSpot(rec) : '#' + no;
        chips += '<button type="button" class="" data-sd-near="' + no + '">' +
          esc(label) + '</button>';
      });
      out += sec('📍 ' + esc(T('near')), '<div class="ktb-sd-near">' + chips + '</div>', []);
    }

    /* fact check + sources */
    out += sec('⚠️ ' + esc(T('disc')), para(pick(s.discrepancy).trim()), [s.discrepancy]);
    var urls = [];
    (s.sourceUrls || []).concat(s.sourceUrl ? [s.sourceUrl] : []).forEach(function (u) {
      if (u && /^https?:\/\//i.test(u) && urls.indexOf(u) < 0) urls.push(u);
    });
    if (urls.length) {
      var li = urls.slice(0, 8).map(function (u) {
        var show = u;
        try { show = decodeURIComponent(u); } catch (e) { show = u; }
        show = show.replace(/^https?:\/\/(www\.)?/, '');
        if (show.length > 62) show = show.slice(0, 61) + '…';
        return '<li><a href="' + esc(u) + '" target="_blank" rel="noopener" data-sd-ext><span class="dom">' +
          esc(hostOf(u)) + '</span> · ' + esc(show) + '</a></li>';
      }).join('');
      out += sec('🔗 ' + esc(T('src')), '<ul class="ktb-sd-src">' + li + '</ul>');
    }

    if (d) out += '<p class="ktb-sd-foot">' + esc(T('foot', { d: d })) + '</p>';
    return out;
  }

  function wire(body) {
    body.querySelectorAll('[data-sd-near]').forEach(function (b) {
      b.addEventListener('click', function () {
        var no = Number(b.getAttribute('data-sd-near'));
        var rec = (typeof curOpts.lookup === 'function') ? curOpts.lookup(no) : null;
        if (rec) { open(rec, curOpts); return; }
        close();
        if (typeof curOpts.onMissing === 'function') curOpts.onMissing(no);
        else location.hash = '#spot-' + no;
      });
    });
    var f = body.querySelector('.ktb-sd-fav');
    if (f) {
      f.addEventListener('click', function (e) {
        e.stopPropagation();
        var on = f.getAttribute('aria-pressed') !== 'true';
        f.setAttribute('aria-pressed', on);
        f.textContent = on ? '♥' : '♡';
        f.setAttribute('aria-label', T(on ? 'saved' : 'save'));
        setFav(cur.no, on);
      });
    }
    body.querySelectorAll('[data-sd-ext]').forEach(function (a) {
      a.addEventListener('click', function (e) { e.stopPropagation(); });
    });
  }

  function ensure() {
    if (back) return;
    back = document.createElement('div');
    back.className = 'ktb-sd-back';
    back.hidden = true;
    back.innerHTML = '<div class="ktb-sd-sheet" role="dialog" aria-modal="true" aria-labelledby="ktb-sd-title" tabindex="-1">' +
      '<div class="ktb-sd-bar"><span class="ktb-sd-grip" aria-hidden="true"></span><span class="ktb-sd-sp"></span>' +
      '<button type="button" class="ktb-sd-x" aria-label="Close">✕</button></div>' +
      '<div class="ktb-sd-scroll"></div></div>';
    document.body.appendChild(back);
    sheet = back.querySelector('.ktb-sd-sheet');
    scroll = back.querySelector('.ktb-sd-scroll');
    back.addEventListener('click', function (e) { if (e.target === back) close(); });
    back.querySelector('.ktb-sd-x').addEventListener('click', close);
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !back.hidden) close();
    });
  }

  /* 2026-12-14 P1 (#111224): every place is free, so the sheet must be able to
     open all 109. The card list carries the index record only; the body (hours,
     price, tips, sources, in five languages) comes from one small file per place,
     fetched the first time that place is opened — a 14 KB request instead of a
     1.7 MB bundle on a phone. The sheet paints at once with what it has and
     upgrades in place when the body arrives; a failed fetch leaves the index
     record on screen, never an error. */
  var richCache = {};
  function loadRich(spot, opts) {
    if (!spot || spot.__rich) return;
    var no = Number(spot.no);
    if (!no) return;
    var fn = opts && opts.loadRich;
    if (typeof fn !== 'function') return;
    var done = richCache[no];
    if (done === 'pending' || done === 'failed') { if (done === 'pending') waitFor(no, spot); return; }
    richCache[no] = 'pending';
    Promise.resolve(fn(no)).then(function (rich) {
      if (!rich || typeof rich !== 'object') { richCache[no] = 'failed'; return; }
      Object.keys(rich).forEach(function (k) { spot[k] = rich[k]; });
      spot.__rich = true;
      richCache[no] = true;
      if (cur && Number(cur.no) === no && back && !back.hidden) {
        scroll.innerHTML = build(cur);
        wire(scroll);
      }
    }).catch(function () { richCache[no] = 'failed'; });
  }
  /* a second tap while the first request is still out: re-render when it lands
     (the promise above already refreshes the open sheet, so this is a no-op
     that keeps a chip tap from being dropped) */
  function waitFor(no, spot) { if (cur && Number(cur.no) === Number(spot.no)) { /* refreshed by the pending call */ } }

  function open(spot, opts) {
    if (!spot) return;
    curOpts = opts || {};
    if (!curOpts.lang) curOpts.lang = (window.HUB && window.HUB.lang ? window.HUB.lang() : 'en');
    cur = spot;
    ensure();
    loadRich(spot, curOpts);
    lastFocus = document.activeElement;
    scroll.innerHTML = build(spot);
    wire(scroll);
    back.hidden = false;
    document.body.classList.add('ktb-sd-open');
    scroll.scrollTop = 0;
    var x = back.querySelector('.ktb-sd-x');
    x.setAttribute('aria-label', T('close'));
    /* focus the dialog itself (a screen reader reads the sheet from the top);
       the close button keeps a visible ring only for keyboard focus */
    try { sheet.focus({ preventScroll: true }); } catch (e) { sheet.focus(); }
    if (curOpts.setHash !== false) {
      try { history.replaceState(null, '', '#spot-' + spot.no); } catch (e) {}
    }
    if (window.HUB && window.HUB.track) {
      try { window.HUB.track('spot_detail_open', { no: String(spot.no), cat: spot.cat || '' }); } catch (e) {}
    }
  }

  function close() {
    if (!back || back.hidden) return;
    back.hidden = true;
    document.body.classList.remove('ktb-sd-open');
    scroll.innerHTML = '';
    cur = null;
    try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
    if (lastFocus && lastFocus.focus) { try { lastFocus.focus({ preventScroll: true }); } catch (e) { lastFocus.focus(); } }
  }

  window.KTBSpotDetail = { open: open, close: close, isOpen: function () { return !!(back && !back.hidden); } };
})();
