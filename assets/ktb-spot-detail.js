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
      save: 'Save', saved: 'Saved', tip1: 'In one line', story: 'Story', payHow: 'How to pay', brk: 'Break & last order',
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
      save: '保存', saved: '保存済み', tip1: 'ひとことで', story: 'ストーリー', payHow: '支払い方法', brk: '休憩・ラストオーダー',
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
      save: '收藏', saved: '已收藏', tip1: '一句話', story: '故事', payHow: '付款方式', brk: '休息・最後點餐',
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
      save: '收藏', saved: '已收藏', tip1: '一句话', story: '故事', payHow: '付款方式',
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
      save: 'Guardar', saved: 'Guardado', tip1: 'En una línea', story: 'Historia', payHow: 'Cómo pagar', brk: 'Pausa y último pedido',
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

  /* 2026-12-15 stage 2 (#112016 · 3_design_system.md §1.5⑥ · §2.4): the detail
     screen's own words — the state line, the four fixed actions, the report
     button, the contextual affiliate card and the same-neighbourhood feed.
     Kept beside L so the stage-1 labels stay as they were. */
  var L2 = {
    en: { open: '● Open now', opens: 'Opens {t}', closed: 'Closed now', notice: 'Closed · operator notice', unk: 'Hours not confirmed',
          closes: 'closes {t}', checkedBy: 'Checked {d}{src}', srcLbl: ' · operator page',
          affK: 'Affiliate',
          resv: 'Reservation', resvAsk: 'Ask at the door — no booking line published',
          soloLbl: 'Eating alone', minLbl: 'Minimum order', priceLbl: 'Price',
          barMap: 'Map', barSave: 'Save', barSaved: 'Saved', barOrder: 'Order card', barRoute: 'To my route', barSaveHint: 'If it changes, this device will tell you here.',
          barCard: 'I was here · Photo postcard',
          barRouteOn: "Saved · in today's route", barRouteGo: 'Open my route →',
          rep: "Something's wrong?", repSub: 'Hours, price, a closed day — tell us and we re-check it.',
          repMail: 'Email us about this place', repSubj: 'Place check: {n} (no.{no})',
          affT: 'A bed near these stops', affS: 'The price is the same as on their own site.',
          affR: 'Affiliate link (Trip.com) — you pay the same.',
          feedT: 'Same neighbourhood, also checked', feedAll: '{n} more in this area →',
          photoNote: 'Illustrative image · not a photo of this shop',
          hoursLbl: 'Hours', closedLbl: 'Closed', subLbl: 'Subway', brkLbl: 'Break & last order' },
    ja: { open: '● 営業中', opens: '{t} 開店', closed: '営業時間外', notice: '休み・告知', unk: '営業時間は未確認',
          closes: '{t} 閉店', checkedBy: '{d} 確認{src}', srcLbl: ' · 掲載元',
          affK: '提携',
          resv: '予約', resvAsk: '予約は店頭で — 予約窓口の記載なし',
          soloLbl: 'お一人様', minLbl: '最低注文', priceLbl: '価格',
          barMap: '地図', barSave: '保存', barSaved: '保存済み', barOrder: '注文カード', barRoute: '動線に入れる', barSaveHint: '変更があれば、この端末でここにお知らせします。',
          barCard: '来たよ · 写真ポストカード',
          barRouteOn: '保存しました · 今日の動線に追加', barRouteGo: '動線を見る →',
          rep: '情報が違う？', repSub: '営業時間・価格・休みの日、教えていただければ確認し直します。',
          repMail: 'この場所についてメールする', repSubj: '情報確認: {n} (no.{no})',
          affT: 'このあたりの宿', affS: 'サイトと同じ価格です。',
          affR: 'アフィリエイトリンク（Trip.com）— 支払う価格は同じです。',
          feedT: '同じエリアの確認済み', feedAll: 'このエリアの残り {n} か所 →',
          photoNote: 'イメージ画像 · この店の写真ではありません',
          hoursLbl: '営業時間', closedLbl: '休み', subLbl: '地下鉄', brkLbl: '休憩・ラストオーダー' },
    zh: { open: '● 營業中', opens: '{t} 開門', closed: '目前休息', notice: '休息・公告', unk: '營業時間未確認',
          closes: '{t} 打烊', checkedBy: '{d} 查核{src}', srcLbl: ' · 店家頁面',
          affK: '合作',
          resv: '訂位', resvAsk: '現場候位 — 未公布訂位方式',
          soloLbl: '一人用餐', minLbl: '低消', priceLbl: '價格',
          barMap: '地圖', barSave: '儲存', barSaved: '已存', barOrder: '點餐卡', barRoute: '加入動線', barSaveHint: '若有變化，會在這台裝置上於此提醒你。',
          barCard: '我來過 · 照片明信片',
          barRouteOn: '已存 · 已加入今日動線', barRouteGo: '看我的動線 →',
          rep: '資訊有誤？', repSub: '營業時間、價格、公休日，告訴我們就重新查核。',
          repMail: '寫信告訴我們', repSubj: '地點查核: {n} (no.{no})',
          affT: '這一帶的住宿', affS: '價格與官網相同。',
          affR: '聯盟連結（Trip.com），你付的價格不變。',
          feedT: '同一區的查核地點', feedAll: '這一區還有 {n} 處 →',
          photoNote: '示意圖 · 不是這家店的照片',
          hoursLbl: '營業時間', closedLbl: '公休', subLbl: '地鐵', brkLbl: '休息・最後點餐' },
    cn: { open: '● 营业中', opens: '{t} 开门', closed: '现在休息', notice: '休息・公告', unk: '营业时间未确认',
          closes: '{t} 打烊', checkedBy: '{d} 核实{src}', srcLbl: ' · 商家页面',
          affK: '合作',
          resv: '预订', resvAsk: '到店候位 — 未公布预订方式',
          soloLbl: '一人用餐', minLbl: '低消', priceLbl: '价格',
          barMap: '地图', barSave: '保存', barSaved: '已存', barOrder: '点餐卡', barRoute: '加入动线', barSaveHint: '若有变化，会在这台设备上于此提醒你。',
          barCard: '我来过 · 照片明信片',
          barRouteOn: '已保存 · 已加入今日动线', barRouteGo: '看我的动线 →',
          rep: '信息不对？', repSub: '营业时间、价格、休息日，告诉我们就会重新核实。',
          repMail: '写信告诉我们', repSubj: '地点核实: {n} (no.{no})',
          affT: '这一带的住宿', affS: '价格与官网相同。',
          affR: '联盟链接（Trip.com），你付的价格不变。',
          feedT: '同一区域的核实地点', feedAll: '这一区还有 {n} 处 →',
          photoNote: '示意图 · 不是这家店的照片',
          hoursLbl: '营业时间', closedLbl: '休息日', subLbl: '地铁', brkLbl: '休息・最后点餐' },
    es: { open: '● Abierto ahora', opens: 'Abre {t}', closed: 'Cerrado ahora', notice: 'Cerrado · aviso', unk: 'Horario sin confirmar',
          closes: 'cierra {t}', checkedBy: 'Verificado {d}{src}', srcLbl: ' · página del operador',
          affK: 'Afiliado',
          resv: 'Reserva', resvAsk: 'Se pregunta en la puerta — no publican reservas',
          soloLbl: 'Comer solo', minLbl: 'Mínimo', priceLbl: 'Precio',
          barMap: 'Mapa', barSave: 'Guardar', barSaved: 'Guardado', barOrder: 'Tarjeta de pedido', barRoute: 'A mi ruta', barSaveHint: 'Si cambia, este dispositivo te lo dirá aquí.',
          barCard: 'Estuve aquí · Postal',
          barRouteOn: 'Guardado · en la ruta de hoy', barRouteGo: 'Ver mi ruta →',
          rep: '¿Algo no cuadra?', repSub: 'Horario, precio o día de cierre: dínoslo y lo revisamos.',
          repMail: 'Escríbenos sobre este lugar', repSubj: 'Revisión: {n} (n.º {no})',
          affT: 'Una cama cerca de estas paradas', affS: 'El precio es el mismo que en su web.',
          affR: 'Enlace de afiliado (Trip.com): pagas lo mismo.',
          feedT: 'Mismo barrio, también verificado', feedAll: 'Ver {n} más de esta zona →',
          photoNote: 'Imagen ilustrativa · no es una foto de esta tienda',
          hoursLbl: 'Horario', closedLbl: 'Cierra', subLbl: 'Metro', brkLbl: 'Pausa y último pedido' }
  };

  var back = null, sheet = null, scroll = null, bar = null, lastFocus = null, cur = null, curOpts = {};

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
  /* 2026-12-28: the saved-route link follows the reader's language (it was
     hard-coded to the English /tools/day-route/?saved=1 on every edition). */
  function savedRouteHref() {
    var l = lang();
    if (l === 'ja') return '/ja/tools/day-route/?saved=1';
    if (l === 'zh') return '/tw/tools/day-route/?saved=1';
    if (l === 'es') return '/es/tools/day-route/?saved=1';
    if (l === 'cn') return 'https://cn.koreatravelbible.com/tools/day-route/?saved=1';
    return '/tools/day-route/?saved=1';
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
  /* a plain string, or a {en, ja, tw, cn, es} dictionary (spots.json narrative) */
  /* 2026-12-17 — 100x100 public-vote selection (exact matches only).
     Loaded once; the placeholder in the sheet fills when the file arrives. */
  var PICK100 = null, PICK100_LOADING = false;
  var PICK100_TEXT = {
    en: ['Picked by Koreans \u00b7 100\u00d7100 place (2026)',
         'Selected in the 2026 public vote of the 100\u00d7100 place project (Ministry of Culture, Sports and Tourism \u00b7 Korea Tourism Organization). A public-vote selection, not an official quality certification.', 'See the 72 places'],
    ja: ['\u97d3\u56fd\u4eba\u6295\u7968 \u00b7 100\u00d7100\u540d\u6240\u9078\u51fa (2026)',
         '100\u00d7100\u540d\u6240\u767a\u6398\u30d7\u30ed\u30b8\u30a7\u30af\u30c8 (\u6587\u5316\u4f53\u80b2\u89b3\u5149\u90e8\u00b7\u97d3\u56fd\u89b3\u5149\u516c\u793e) \u306e2026\u5e74\u56fd\u6c11\u6295\u7968\u3067\u9078\u3070\u308c\u307e\u3057\u305f\u3002\u516c\u5f0f\u8a8d\u8a3c\u3067\u306f\u3042\u308a\u307e\u305b\u3093\u3002', '72\u304b\u6240\u3092\u898b\u308b'],
    tw: ['\u97d3\u570b\u4eba\u6295\u7968 \u00b7 100\u00d7100\u540d\u6240\u9078\u51fa (2026)',
         '\u7372\u9078\u65bc100\u00d7100\u540d\u6240\u767c\u6398\u8a08\u756b (\u6587\u5316\u9ad4\u80b2\u89c0\u5149\u90e8\u00b7\u97d3\u570b\u89c0\u5149\u516c\u793e) 2026\u5e74\u570b\u6c11\u6295\u7968\u3002\u9019\u662f\u570b\u6c11\u6295\u7968\u9078\u51fa\uff0c\u4e0d\u662f\u5b98\u65b9\u54c1\u8cea\u8a8d\u8b49\u3002', '\u67e5\u770b\u9019\u500b72\u500b\u5730\u9ede'],
    cn: ['\u97e9\u56fd\u4eba\u6295\u7968 \u00b7 100\u00d7100\u540d\u6240\u5165\u9009 (2026)',
         '\u5165\u9009100\u00d7100\u540d\u6240\u53d1\u6398\u9879\u76ee (\u6587\u5316\u4f53\u80b2\u89c2\u5149\u90e8\u00b7\u97e9\u56fd\u89c2\u5149\u516c\u793e) 2026\u5e74\u56fd\u6c11\u6295\u7968\u3002\u8fd9\u662f\u56fd\u6c11\u6295\u7968\u5165\u9009\uff0c\u4e0d\u662f\u5b98\u65b9\u8d28\u91cf\u8ba4\u8bc1\u3002', '\u67e5\u770b\u8fd972\u4e2a\u5730\u70b9'],
    es: ['Voto coreano \u00b7 lugar 100\u00d7100 (2026)',
         'Seleccionado en la votaci\u00f3n p\u00fablica 2026 del proyecto de lugares 100\u00d7100 (Ministerio de Cultura, Deportes y Turismo \u00b7 Organizaci\u00f3n de Turismo de Corea). Una selecci\u00f3n por voto p\u00fablico, no una certificaci\u00f3n oficial de calidad.', 'Ver los 72 lugares']
  };
  function pick100Fill(no) {
    var host = document.getElementById('ktb-sd-100x100');
    if (!host || !PICK100 || !PICK100[no]) return;
    var k = lang() === 'zh' ? 'tw' : lang();
    var t = PICK100_TEXT[k] || PICK100_TEXT.en;
    host.innerHTML = '<b>' + esc(t[0]) + '</b>' + esc(t[1]) +
      ' <a href="https://spot100x100.kr" target="_blank" rel="noopener">spot100x100.kr</a>' +
      ' \u00b7 <a href="/picks/koreans-100x100/?utm_source=webapp&utm_medium=detail&utm_campaign=100x100">' +
      esc(t[2] || t[0]) + ' \u2192</a>';
    host.style.display = '';
  }
  function pick100Load(no) {
    if (PICK100) { pick100Fill(no); return; }
    if (PICK100_LOADING) return;
    PICK100_LOADING = true;
    fetch('/hub/data/spot100x100.json?v=20261231a')
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .then(function (d) {
        PICK100 = {};
        (d.spots || []).forEach(function (n) { PICK100[n] = 1; });
        pick100Fill(no);
      })
      .catch(function () { PICK100 = {}; });
  }
  function narrText(v, k) {
    if (!v) return '';
    if (typeof v === 'string') return v;
    return v[k] || v.en || '';
  }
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

  /* ---------- stage 2 pieces (2026-12-15 #112016) -------------------------
     §1.5⑥ fixes the order of this screen: the big 4:5 photo, today in one line,
     the checked date and its source, solo / minimum order / reservation, the
     price, the four fixed actions (a bar pinned to the bottom of the sheet), the
     affiliate card in context, the report button, then the same-neighbourhood
     feed. Everything below is HTML the page can print with JavaScript off — the
     bar's two buttons are the only parts that need it. */
  function T2(k, v) {
    var d = L2[lang()] || L2.en, s = d[k] != null ? d[k] : L2.en[k];
    if (s == null) s = k;
    if (v) Object.keys(v).forEach(function (n) { s = s.split('{' + n + '}').join(String(v[n])); });
    return s;
  }
  function hhmm(m) {
    m = Number(m) || 0;
    var h = Math.floor(m / 60), mi = m % 60;
    return (h < 10 ? '0' : '') + h + ':' + (mi < 10 ? '0' : '') + mi;
  }

  /* the 4:5 photo (or the apricot face a place with no photo keeps, §1.5①) */
  function photoHead(s, nm) {
    var out = '<figure class="ds-sd-hero">';
    if (s.photoUrl) {
      out += '<img src="' + esc(s.photoUrl) + '" alt="' + esc(nm) + '" width="720" height="900" decoding="async">';
    } else {
      out += '<span class="ds-sd-face">' + esc(nm) + '</span>';
    }
    var note = '';
    if (s.photoKind && s.photoKind !== 'photo') note = pick(s.photoNote) || T2('photoNote');
    else if (!s.photoUrl) note = pick(s.photoNote) || T2('photoNote');
    if (note) out += '<figcaption class="ds-sd-photonote">' + esc(note) + '</figcaption>';
    return out + '</figure>';
  }

  /* today, in one line — the caller hands the live state in opts.state */
  function stateLine(s) {
    var st = curOpts.state || null;
    var cls = 'ds-sd-state', txt;
    if (!st || !st.st || st.st === 'unk') { cls += ' is-unk'; txt = T2('unk'); }
    else if (st.st === 'open') { cls += ' is-open'; txt = T2('open'); }
    else if (st.st === 'opens') { cls += ' is-opens'; txt = T2('opens', { t: hhmm(st.at) }); }
    else { cls += ' is-closed'; txt = (st.notice && T2('notice')) || T2('closed'); }
    return '<p class="' + cls + '"><span class="ds-sd-dot" aria-hidden="true"></span>' + esc(txt) + '</p>';
  }

  /* the reservation line: the operator's own sentence when the guide carries one,
     otherwise the honest "ask at the door" — a booking line is never invented. */
  function resvOf(s) {
    var v = pick(s.reservation).trim();
    if (v) return v;
    var pool = [s.waitTip, s.etiquette, s.localTip, s.tip, s.howToEnjoy], RE = /예약|reserv|予約|訂位|预订|reserva/i;
    for (var i = 0; i < pool.length; i++) {
      var t = pick(pool[i]);
      if (!t) continue;
      var parts = String(t).match(/[^.!?。？！]+[.!?。？！]?/g) || [t];
      for (var j = 0; j < parts.length; j++) {
        if (parts[j] && RE.test(parts[j])) return parts[j].trim();
      }
    }
    return '';
  }

  function factRow(label, value, mod) {
    value = String(value || '').trim();
    if (!value) return '';
    return '<div class="ds-sd-fact' + (mod ? ' ' + mod : '') + '"><dt>' + esc(label) + '</dt><dd>' + esc(value) + '</dd></div>';
  }

  function factsBlock(s) {
    var rows = '', sd = s.soloDining || {};
    if (sd.ok === true) rows += factRow(T2('soloLbl'), T('soloOk'), 'is-ok');
    else if (sd.ok === false) rows += factRow(T2('soloLbl'), T('soloNo'), 'is-warn');
    rows += factRow(T2('minLbl'), pick(sd.minOrder));
    rows += factRow(T2('resv'), resvOf(s) || T2('resvAsk'));
    rows += factRow(T2('priceLbl'), pick(s.priceRange || s.price), 'is-price');
    return rows ? '<dl class="ds-sd-facts">' + rows + '</dl>' : '';
  }

  /* the affiliate card — in context, never a popup (§1.5⑦) */
  function affBlock(s) {
    var u = (s.city === 'Busan' || s.city === 'Jeju')
      ? 'https://www.kqzyfj.com/click-101945522-15735051?sid=ktb-spot-' + s.no + '&url=https%3A%2F%2Fwww.trip.com%2Fhotels%2Flist'
      : 'https://www.kqzyfj.com/click-101945522-15735051?sid=ktb-spot-' + s.no + '&url=https%3A%2F%2Fwww.trip.com%2Fhotels%2Flist%3Fcity%3D274';
    return '<div class="ds-sd-aff"><p class="k">' + esc(T2('affK')) + '</p>' +
      '<a href="' + esc(u) + '" target="_blank" rel="sponsored noopener"><b>' + esc(T2('affT')) + '</b>' +
      '<span>' + esc(T2('affS')) + '</span></a>' +
      '<p class="r">' + esc(T2('affR')) + '</p></div>';
  }

  function reportBlock(s) {
    var nm = nameOfSpot(s);
    var subj = T2('repSubj', { n: nm, no: s.no });
    var body = nm + ' (no.' + s.no + ')\n' + (typeof location !== 'undefined' ? location.href : '') + '\n\n';
    return '<div class="ds-sd-report"><p><b>' + esc(T2('rep')) + '</b> ' + esc(T2('repSub')) + '</p>' +
      '<a href="mailto:support@koreatravelbible.com?subject=' + encodeURIComponent(subj) +
      '&body=' + encodeURIComponent(body) + '">✉️ ' + esc(T2('repMail')) + '</a></div>';
  }

  /* the same-neighbourhood feed: the cards that keep a reader inside the area */
  function feedBlock(s) {
    var nos = (curOpts.sameArea || []).filter(function (n) { return Number(n) !== Number(s.no); });
    if (!nos.length || typeof curOpts.lookup !== 'function') return '';
    var cards = '', shown = 0;
    nos.slice(0, 8).forEach(function (no) {
      var rec = curOpts.lookup(Number(no));
      if (!rec) return;
      shown++;
      var n2 = nameOfSpot(rec);
      var ph = rec.photoUrl
        ? '<img src="' + esc(rec.photoUrl) + '" alt="' + esc(n2) + '" width="140" height="175" loading="lazy" decoding="async">'
        : '<span class="fc-face">' + esc(n2) + '</span>';
      var on = favs().indexOf(Number(no)) >= 0;
      cards += '<button type="button" class="fc" data-sd-near="' + no + '">' +
        '<span class="fc-media">' + ph + '</span>' +
        '<span class="fc-nm">' + esc(n2) + '</span>' +
        (on ? '<span class="fc-heart" aria-hidden="true">♥</span>' : '') + '</button>';
    });
    if (!shown) return '';
    var area = curOpts.groupName || s.grp || '';
    return '<section class="ds-sd-feedsec"><h3>' + esc(T2('feedT')) + '</h3>' +
      '<div class="ds-sd-feed">' + cards + '</div>' +
      (area ? '<a class="ds-sd-feedall" href="' + esc(curOpts.areaHref || '/hub/nearby/') + '">' + esc(T2('feedAll', { n: nos.length })) + '</a>' : '') +
      '</section>';
  }

  /* the four fixed actions (§2.4): map · save · order card · my route, under one
     full-width row that hands the reader their own postcard (#114811) */
  function orderTabOf(cat) {
    if (cat === 'food' || cat === 'cafe' || cat === 'market') return 'food';
    if (cat === 'beauty') return 'shop';
    return 'taxi';
  }
  function barHTML(s) {
    var on = favs().indexOf(Number(s.no)) >= 0;
    var kr = krName(s);
    /* 2026-12-15 — the taxi tab asks the driver to take you to "this address", so a
       place with a street address hands that address over; only a place without one
       falls back to the Korean name (and the card says "this place" there). */
    var tabOf = orderTabOf(s.cat);
    var street = (tabOf === 'taxi' && s.addrKo) ? s.addrKo : (addrOf(s) || '');
    if (tabOf === 'taxi' && !s.addrKo && !/^\d/.test(street)) street = '';
    var order = '/tools/order-card/?spot=' + s.no + '&tab=' + tabOf +
      (kr ? '&name=' + encodeURIComponent(kr) : '') +
      (tabOf === 'taxi' && street ? '&addr=' + encodeURIComponent(street) : '');
    var out = '<button type="button" class="ds-sd-card" data-sd-card="' + s.no + '">' +
      '<span aria-hidden="true">📸</span><b>' + esc(T2('barCard')) + '</b></button>';
    out += '<div class="ds-sd-bar">';
    if (s.naver) out += '<a class="ds-sd-act" href="' + esc(s.naver) + '" target="_blank" rel="noopener"><span aria-hidden="true">📍</span>' + esc(T2('barMap')) + '</a>';
    out += '<button type="button" class="ds-sd-act ds-sd-fav2" data-sd-fav2="' + s.no + '" aria-pressed="' + on + '">' +
      '<span aria-hidden="true">' + (on ? '♥' : '♡') + '</span><b>' + esc(on ? T2('barSaved') : T2('barSave')) + '</b></button>';
    out += '<a class="ds-sd-act" href="' + esc(order) + '"><span aria-hidden="true">🍜</span>' + esc(T2('barOrder')) + '</a>';
    out += '<button type="button" class="ds-sd-act ds-sd-rt" data-sd-route="' + s.no + '" aria-pressed="' + on + '">' +
      '<span aria-hidden="true">🧭</span>' + esc(T2('barRoute')) + '</button>';
    return out + '</div>';
  }

  /* ---------- longtail Q&A block (2026-12-18, W1) ----------
     Question-shaped headings built only from fields this place actually
     carries (hours / closed / soloDining / rain flag / nearbyNos), so a
     place never answers a question we have no checked fact for. The
     checked date rides on every block. New URL count: zero — the same
     detail sheet, in the reader's language. */
  var QA_TEXT = {
    en: { title: 'Questions, answered from the check',
          openQ: 'Is {n} open today?', openA: '{state} Hours: {hours}',
          openA2: '{state}',
          soloQ: 'Can one person order at {n}?',
          closedQ: 'Which day is {n} closed?',
          rainQ: 'Is {n} a good rainy-day stop?',
          rainA: 'Yes — it is one of the {total} checked places we flag for rainy days.',
          altQ: 'If {n} is closed, where else nearby?',
          altA: 'Checked places nearby: {list}.',
          checked: 'Checked {d}.' },
    ja: { title: '確認済み情報で答える質問',
          openQ: '{n}は今日開いていますか？', openA: '{state} 営業時間: {hours}',
          openA2: '{state}',
          soloQ: '{n}は一人でも注文できますか？',
          closedQ: '{n}の定休日はいつですか？',
          rainQ: '{n}は雨の日でも行けますか？',
          rainA: 'はい — 雨の日向けに確認している{total}か所のひとつです。',
          altQ: '{n}が休みだったら、近くではどこへ？',
          altA: '近くの確認済みスポット: {list}。',
          checked: '{d} 確認。' },
    zh: { title: '用查核資訊回答的問題',
          openQ: '{n}今天有開嗎？', openA: '{state} 營業時間：{hours}',
          openA2: '{state}',
          soloQ: '{n}一個人可以點餐嗎？',
          closedQ: '{n}星期幾公休？',
          rainQ: '{n}下雨天適合去嗎？',
          rainA: '適合 — 它是我們標記為雨天可去的{total}個查核地點之一。',
          altQ: '如果{n}休息，附近還能去哪？',
          altA: '附近的查核地點：{list}。',
          checked: '{d} 查核。' },
    cn: { title: '用核实信息回答的问题',
          openQ: '{n}今天开门吗？', openA: '{state} 营业时间：{hours}',
          openA2: '{state}',
          soloQ: '{n}一个人可以点餐吗？',
          closedQ: '{n}哪天休息？',
          rainQ: '{n}下雨天适合去吗？',
          rainA: '适合 — 它是我们标记为雨天可去的{total}个核实地点之一。',
          altQ: '如果{n}休息，附近还能去哪？',
          altA: '附近的核实地点：{list}。',
          checked: '{d} 核实。' },
    es: { title: 'Preguntas, respondidas con la verificación',
          openQ: '¿{n} abre hoy?', openA: '{state} Horario: {hours}',
          openA2: '{state}',
          soloQ: '¿Una persona puede pedir en {n}?',
          closedQ: '¿Qué día cierra {n}?',
          rainQ: '¿{n} es buen plan si llueve?',
          rainA: 'Sí: es uno de los {total} lugares verificados que marcamos para días de lluvia.',
          altQ: 'Si {n} está cerrado, ¿qué hay cerca?',
          altA: 'Lugares verificados cerca: {list}.',
          checked: 'Verificado {d}.' }
  };
  function qaFill(t, v) {
    return String(t).split('{n}').join(v.n || '')
      .split('{state}').join(v.state || '')
      .split('{hours}').join(v.hours || '')
      .split('{list}').join(v.list || '')
      .split('{total}').join(v.total || '')
      .split('{d}').join(v.d || '');
  }
  function qaStateText() {
    var st = curOpts.state || null;
    if (!st || !st.st || st.st === 'unk') return '';
    if (st.st === 'open') return T2('open');
    if (st.st === 'opens') return T2('opens', { t: hhmm(st.at) });
    return (st.notice && T2('notice')) || T2('closed');
  }
  function qaBlock(s, nm, d) {
    var q = QA_TEXT[lang()] || QA_TEXT.en;
    var items = [];
    var hours = pick(s.hours).trim();
    var state = qaStateText();
    if (state && hours) items.push([qaFill(q.openQ, { n: nm }), qaFill(q.openA, { state: state, hours: hours })]);
    else if (state) items.push([qaFill(q.openQ, { n: nm }), qaFill(q.openA2, { state: state })]);
    var sd = s.soloDining || {};
    var soloBits = [];
    if (sd.ok === true) soloBits.push(T('soloOk'));
    else if (sd.ok === false) soloBits.push(T('soloNo'));
    var minO = pick(sd.minOrder).trim();
    if (minO) soloBits.push(T('soloMin') + ': ' + minO);
    var soloNote = firstOf(sd.note);
    if (soloNote) soloBits.push(soloNote);
    if (soloBits.length) items.push([qaFill(q.soloQ, { n: nm }), soloBits.join(' · ')]);
    var closed = pick(s.closed).trim();
    if (closed) items.push([qaFill(q.closedQ, { n: nm }), closed]);
    if (s.rain === true) items.push([qaFill(q.rainQ, { n: nm }), qaFill(q.rainA, { total: '35' })]);
    var nn = (s.nearbyNos || []).filter(function (n) { return Number(n) > 0; });
    if (nn.length && typeof curOpts.lookup === 'function') {
      var names = [];
      nn.slice(0, 4).forEach(function (no) {
        var rec = curOpts.lookup(Number(no));
        if (rec) names.push(nameOfSpot(rec));
      });
      if (names.length) items.push([qaFill(q.altQ, { n: nm }), qaFill(q.altA, { list: names.join(' · ') })]);
    }
    if (!items.length) return '';
    var body = items.map(function (it) {
      return '<div class="sub"><b>' + esc(it[0]) + '</b>' + esc(it[1]) + '</div>';
    }).join('');
    if (d) body += '<p class="ktb-sd-orig">' + esc(qaFill(q.checked, { d: d })) + '</p>';
    return sec('❓ ' + esc(q.title), body, []);
  }


  /* ---------- the sheet ---------- */
  function build(s) {
    var lg = lang();
    var out = '';
    var nm = nameOfSpot(s), kr = krName(s), addr = addrOf(s);
    var d = s.verified || s.checkedAt || '';

    /* 1 · the big photo (4:5) */
    out += photoHead(s, nm);

    /* 2 · the name, and where it is */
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
    if (s.addrKo) {
      var copyLbl = { en: 'Copy Korean address', ja: '韓国語住所をコピー', tw: '複製韓文地址', cn: '复制韩文地址', es: 'Copiar dirección en coreano' }[lg] || 'Copy Korean address';
      out += '<p class="ktb-sd-addrko" lang="ko" style="display:flex;flex-wrap:wrap;gap:8px;align-items:center">' +
        '<span>' + esc(s.addrKo) + '</span>' +
        '<button type="button" data-addr-copy="detail" data-spot-no="' + s.no + '" data-addrko="' + esc(s.addrKo) + '" ' +
        'style="min-height:44px;padding:0 14px;border-radius:999px;border:1px solid #d8cfc4;background:transparent;color:inherit;cursor:pointer">' +
        esc(copyLbl) + '</button></p>';
      if (s.noteForTaxi) out += '<p class="ktb-sd-taxinote" lang="ko" style="margin:8px 0 0;line-height:1.55">🚕 ' + esc(s.noteForTaxi) + '</p>';
    }
    out += '</div>';

    /* 3 · today, in one line */
    out += stateLine(s);
    out += '<div id="ktb-sd-14day"></div>';
    setTimeout(function(){ if(window.KTB14) KTB14.load().then(function(){var h=document.getElementById('ktb-sd-14day'); if(h) h.innerHTML=KTB14.detailHTML(s.no,s.notice,lg);}); },0);

    /* 4 · the checked date, and the page it was read from */
    var srcHost = '';
    var srcList = (s.sourceUrls || []).concat(s.sourceUrl ? [s.sourceUrl] : []);
    for (var si = 0; si < srcList.length; si++) { if (srcList[si]) { srcHost = hostOf(srcList[si]); break; } }
    if (d) out += '<p class="ds-sd-ck">✨ ' + esc(T2('checkedBy', { d: d, src: srcHost ? T2('srcLbl') + ' · ' + srcHost : '' })) + '</p>';

    /* 5 · solo · minimum order · reservation · price */
    out += factsBlock(s);

    /* the affiliate card sits in context, right under the facts (§2.4) */
    out += affBlock(s);

    /* 2026-12-16 idol-story tag (A-grade 8 places): one factual line plus the
       unofficial note. 2026-12-17: the story and the note read in all five
       languages (spots.json stores Traditional under 'tw'; the sheet's lang()
       is 'zh' for it). */
    var nk = lg === 'zh' ? 'tw' : lg;
    var narr = s.narrative ? { text: narrText(s.narrative, nk), note: narrText(s.narrative.note, nk) } : null;
    if (narr && narr.text) {
      out += '<div class="ktb-sd-oneline"><b>' + esc(T('story')) + '</b>' + esc(narr.text) +
        (narr.note ? '<p class="ktb-sd-orig">' + esc(narr.note) + '</p>' : '') + '</div>';
    }

    /* 100x100 selection block (filled async, hidden until confirmed) */
    out += '<div class="ktb-sd-oneline" id="ktb-sd-100x100" style="display:none"></div>';
    setTimeout(function () { pick100Load(s.no); }, 0);

    /* one line */
    var tip1 = firstOf(s.tip);
    if (tip1) out += '<div class="ktb-sd-oneline"><b>' + esc(T('tip1')) + '</b>' + esc(tip1) + '</div>';

    /* quick facts — an odd one out takes the full width, so the grid never
       leaves a hole beside it */
    var FQ = [['🕒', 'hours', s.hours], ['📅', 'closed', s.closed],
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

    /* longtail Q&A (W1): question headings from checked fields only */
    out += qaBlock(s, nm, d);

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
      /* the tag and the minimum order are in the top facts block; this section keeps
         only the sentence that explains them */
      var b = para(firstOf(sd.note));
      out += sec('🍜 ' + esc(T('solo')), b, [sd.note]);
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

    /* the report button, then the same-neighbourhood feed (§2.4) */
    out += reportBlock(s);
    out += feedBlock(s);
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
    /* the old inline heart is gone (the bar carries it), so this only cleans up a
       cached older body that still prints one */
    var f = body.querySelector('.ktb-sd-fav');
    if (f) {
      f.addEventListener('click', function (e) {
        e.stopPropagation();
        var on = f.getAttribute('aria-pressed') !== 'true';
        f.setAttribute('aria-pressed', on);
        f.textContent = on ? '♥' : '♡';
        setFav(cur.no, on);
      });
    }
    body.querySelectorAll('[data-sd-ext]').forEach(function (a) {
      a.addEventListener('click', function (e) { e.stopPropagation(); });
    });
  }

  if (!window.__ktbAddrCopyWired) {
    window.__ktbAddrCopyWired = 1;
    document.addEventListener('click', function (ev) {
      var b = ev.target.closest ? ev.target.closest('[data-addrko]') : null;
      if (!b) return;
      var v = b.getAttribute('data-addrko') || '';
      function done() { b.textContent = '✓'; }
      if (navigator.clipboard && navigator.clipboard.writeText)
        navigator.clipboard.writeText(v).then(done, done);
      else {
        var ta = document.createElement('textarea');
        ta.value = v; ta.setAttribute('data-clarity-mask', 'true');
        document.body.appendChild(ta); ta.select();
        try { document.execCommand('copy'); } catch (e) {}
        ta.remove(); done();
      }
    });
  }
  /* the fixed bar under the sheet: map · save · order card · my route */
  function paintBar(spot) {
    if (!bar) return;
    bar.innerHTML = barHTML(spot);
    var hint = document.createElement('p');
    hint.className = 'ds-sd-savehint';
    hint.textContent = T2('barSaveHint');
    hint.style.cssText = 'margin:6px 2px 0;font-size:12px;color:#7a6e68';
    bar.parentNode.insertBefore(hint, bar.nextSibling);
    var cardBtn = bar.querySelector('[data-sd-card]');
    if (cardBtn) {
      /* the postcard is its own sheet; the place sheet stays behind it.
         No module loaded (an older cached HTML) — the row simply is not there. */
      if (!window.KTBPostcard) cardBtn.remove();
      else cardBtn.addEventListener('click', function () {
        window.KTBPostcard.open({ spot: spot, lang: lang() });
      });
    }
    var fv = bar.querySelector('[data-sd-fav2]');
    if (fv) fv.addEventListener('click', function () {
      var on = fv.getAttribute('aria-pressed') !== 'true';
      setFav(Number(spot.no), on);
      fv.setAttribute('aria-pressed', on ? 'true' : 'false');
      fv.querySelector('span').textContent = on ? '♥' : '♡';
      var lb = fv.querySelector('b');
      if (lb) lb.textContent = on ? T2('barSaved') : T2('barSave');
      var rt = bar.querySelector('[data-sd-route]');
      if (rt) rt.setAttribute('aria-pressed', on ? 'true' : 'false');
      try { window.dispatchEvent(new Event('ktb:favs')); } catch (e) {}
    });
    var rt = bar.querySelector('[data-sd-route]');
    if (rt) rt.addEventListener('click', function () {
      /* "add to my route" is a save plus the door to the route builder — the reader
         keeps the choice to walk into it, so nothing navigates by itself */
      setFav(Number(spot.no), true);
      rt.setAttribute('aria-pressed', 'true');
      var fv2 = bar.querySelector('[data-sd-fav2]');
      if (fv2) {
        fv2.setAttribute('aria-pressed', 'true');
        fv2.querySelector('span').textContent = '♥';
        var lb2 = fv2.querySelector('b');
        if (lb2) lb2.textContent = T2('barSaved');
      }
      var note = sheet.querySelector('.ds-sd-bartip');
      if (!note) {
        note = document.createElement('div');
        note.className = 'ds-sd-bartip';
        bar.parentNode.insertBefore(note, bar);
      }
      note.innerHTML = '<span>' + esc(T2('barRouteOn')) + '</span><a href="' + savedRouteHref() + '">' + esc(T2('barRouteGo')) + '</a>';
      try { window.dispatchEvent(new Event('ktb:favs')); } catch (e) {}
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
    /* the four fixed actions (§1.5⑥ · §2.4) live outside the scroll, so they stay
       under the thumb while the checked pack scrolls */
    bar = document.createElement('div');
    bar.className = 'ds-sd-barwrap';
    sheet.appendChild(bar);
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
      Object.keys(rich).forEach(function (k) { if (k !== 'notice') spot[k] = rich[k]; }); /* spots.json notice is canonical; rich notice can be stale (2026-12-17 audit) */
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
    paintBar(spot);
    var oldTip = sheet.querySelector('.ds-sd-bartip');
    if (oldTip) oldTip.parentNode.removeChild(oldTip);
    back.hidden = false;
    document.body.classList.add('ktb-sd-open');
    scroll.scrollTop = 0;
    var x = back.querySelector('.ktb-sd-x');
    x.setAttribute('aria-label', T('close'));
    /* focus the dialog itself (a screen reader reads the sheet from the top);
       the close button keeps a visible ring only for keyboard focus */
    try { sheet.focus({ preventScroll: true }); } catch (e) { sheet.focus(); }
    if (curOpts.setHash !== false) {
      try { history.replaceState(null, '', location.pathname + location.search + '#spot-' + spot.no); } catch (e) {}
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
    if (bar) bar.innerHTML = '';
    cur = null;
    /* the URL goes back to the list: neither #spot-N nor ?spot=N may outlive the
       sheet, or a reload would reopen a place the reader already closed */
    try {
      var q = location.search.replace(/([?&])spot=\d+(&|$)/, function (m, a, b) { return b ? a : ''; })
        .replace(/[?&]$/, '');
      history.replaceState(null, '', location.pathname + q);
    } catch (e) {}
    if (lastFocus && lastFocus.focus) { try { lastFocus.focus({ preventScroll: true }); } catch (e) { lastFocus.focus(); } }
  }

  window.KTBSpotDetail = { open: open, close: close, isOpen: function () { return !!(back && !back.hidden); } };
})();
