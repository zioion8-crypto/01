/* Korea Travel Bible — 1-card group-chat share card (2027-01-01).
   One warm 1080x1350 PNG (Seori + the live numbers + the 3 CJU steps) that a
   reader can drop straight into KakaoTalk / WeChat / a story — no link needed.

   Loaded only on the pages that carry the Jeju cancellation card
   (#cju-cancel-3step: the four non-cn /alerts/ editions and /near/jeju/ hubs).
   The cn. edition is script-free and links a pre-rendered static PNG instead.

   Source of the numbers: /hub/data/today-alerts.json (the same file the page
   is built from) — read at tap time, so the card carries the latest board
   reading. If the fetch fails the card still draws without the stat box.

   API: window.ktbOneCard = { version, lang, data(), draw(data), share() }
   100% client-side. No upload, no sign-up, no account. */
(function () {
  'use strict';
  if (window.ktbOneCard) return;

  var path = location.pathname || '';
  var hlang = (document.documentElement.lang || '').toLowerCase();
  var lang = /^\/ja\//.test(path) ? 'ja' : /^\/tw\//.test(path) ? 'tw' : /^\/es\//.test(path) ? 'es'
    : hlang.indexOf('ja') === 0 ? 'ja' : hlang.indexOf('zh-hant') === 0 || hlang.indexOf('zh-tw') === 0 ? 'tw'
    : hlang.indexOf('es') === 0 ? 'es' : 'en';

  var FONT = '"Noto Sans JP", "Noto Sans TC", "Noto Sans SC", "Noto Sans KR", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif';

  var L = {
    en: {
      btn: 'Save 1-card summary for group chat',
      busy: 'Making the card…',
      done: 'Saved — check your downloads',
      cancelled: 'flights cancelled',
      delayed: 'delayed',
      board: 'KAC board',
      tip: 'Tip · Ask the airline for a Flight Cancellation Certificate (결항확인서) — hotels and travel insurance ask for it.',
      url: 'koreatravelbible.com/alerts/',
      ai: 'AI-assisted summary checked against official notices · checked {t}',
      fname: 'ktb-jeju-airport-cancel-en.png',
      shareText: 'Jeju Airport (CJU) flight cancelled? 3 steps — koreatravelbible.com/alerts/'
    },
    ja: {
      btn: 'グループチャット用に1枚まとめカードを保存',
      busy: 'カードを作成中…',
      done: '保存しました — ダウンロードをご確認ください',
      cancelled: '便欠航',
      delayed: '便遅延',
      board: 'KACボード',
      tip: 'ポイント：航空会社に欠航証明書（결항확인서）を依頼。ホテルの延泊・旅行保険の請求で求められます。',
      url: 'koreatravelbible.com/ja/alerts/',
      ai: 'AI補助で整理・公式発表と照合 · {t} 確認',
      fname: 'ktb-jeju-airport-cancel-ja.png',
      shareText: '済州空港（CJU）欠航時の3ステップ — koreatravelbible.com/ja/alerts/'
    },
    tw: {
      btn: '儲存一圖版摘要 · 傳到群組',
      busy: '正在製作卡片…',
      done: '已儲存 — 請看下載檔案',
      cancelled: '班取消',
      delayed: '班延誤',
      board: 'KAC看板',
      tip: '提醒：向航空公司索取航班取消證明（결항확인서）。飯店延住、旅遊保險理賠時都用得到。',
      url: 'koreatravelbible.com/tw/alerts/',
      ai: 'AI 輔助整理・已核對官方公告 · {t} 核對',
      fname: 'ktb-jeju-airport-cancel-tw.png',
      shareText: '濟州機場（CJU）航班取消時的3個步驟 — koreatravelbible.com/tw/alerts/'
    },
    es: {
      btn: 'Guardar tarjeta resumen para el chat del grupo',
      busy: 'Creando la tarjeta…',
      done: 'Guardada — revisa tus descargas',
      cancelled: 'vuelos cancelados',
      delayed: 'con retraso',
      board: 'panel KAC',
      tip: 'Consejo · Pide a la aerolínea un certificado de cancelación de vuelo (결항확인서): lo piden el hotel y el seguro de viaje.',
      url: 'koreatravelbible.com/es/alerts/',
      ai: 'Resumen asistido por IA · contrastado con avisos oficiales · {t}',
      fname: 'ktb-jeju-airport-cancel-es.png',
      shareText: '¿Cancelaron tu vuelo en Jeju (CJU)? 3 pasos — koreatravelbible.com/es/alerts/'
    }
  };

  /* ---------- canvas helpers ---------- */
  function rr(g, x, y, w, h, r) {
    g.beginPath();
    g.moveTo(x + r, y);
    g.arcTo(x + w, y, x + w, y + h, r);
    g.arcTo(x + w, y + h, x, y + h, r);
    g.arcTo(x, y + h, x, y, r);
    g.arcTo(x, y, x + w, y, r);
    g.closePath();
  }
  function wrap(g, text, maxW) {
    var out = [], line = '';
    String(text || '').split(/\s+/).filter(Boolean).forEach(function (w) {
      var trial = line ? line + ' ' + w : w;
      if (g.measureText(trial).width <= maxW) { line = trial; return; }
      if (line) { out.push(line); line = ''; }
      /* CJK runs have no spaces: break a long word per character */
      while (g.measureText(w).width > maxW && w.length > 1) {
        var cut = w.length - 1;
        while (cut > 1 && g.measureText(w.slice(0, cut)).width > maxW) cut--;
        out.push(w.slice(0, cut));
        w = w.slice(cut);
      }
      line = w;
    });
    if (line) out.push(line);
    return out;
  }
  function fit(g, text, maxW, size, weight) {
    g.font = weight + ' ' + size + 'px ' + FONT;
    if (g.measureText(text).width <= maxW) return size;
    return Math.max(18, Math.floor(size * maxW / g.measureText(text).width));
  }

  var logo = new Image();
  var logoOk = false;
  logo.onload = function () { logoOk = true; };
  logo.onerror = function () { logoOk = false; };
  try { logo.src = '/assets/seori-logo.png'; } catch (e) {}

  /* ---------- the card (1080 x 1350) ---------- */
  function draw(d) {
    d = d || {};
    var t = L[d.lang] || L.en;
    var W = 1080, H = 1350;
    var c = document.createElement('canvas');
    c.width = W; c.height = H;
    var g = c.getContext('2d');
    var X = 94, CW = 892;

    g.fillStyle = '#FFE9DA'; g.fillRect(0, 0, W, H);
    var PX = 30, PY = 30, PW = 1020, PH = 1290, PR = 52;
    var pg = g.createLinearGradient(0, PY, 0, PY + PH);
    pg.addColorStop(0, '#FFFCF9'); pg.addColorStop(1, '#FFF5EC');
    rr(g, PX, PY, PW, PH, PR); g.fillStyle = pg; g.fill();
    g.strokeStyle = '#F5CFBA'; g.lineWidth = 2; g.stroke();
    g.save(); rr(g, PX, PY, PW, PH, PR); g.clip();
    var ag = g.createLinearGradient(PX, 0, PX + PW, 0);
    ag.addColorStop(0, '#F0643C'); ag.addColorStop(.55, '#FF9A6B'); ag.addColorStop(1, '#FFC7A6');
    g.fillStyle = ag; g.fillRect(PX, PY, PW, 14);
    g.restore();

    g.textAlign = 'left'; g.textBaseline = 'alphabetic';

    /* header: Seori + wordmark + the day pill */
    var hy = 88;
    if (logoOk) {
      g.save(); g.beginPath(); g.arc(X + 46, hy + 46, 46, 0, Math.PI * 2); g.clip();
      g.drawImage(logo, X, hy, 92, 92); g.restore();
      g.beginPath(); g.arc(X + 46, hy + 46, 46, 0, Math.PI * 2);
      g.strokeStyle = '#ffffff'; g.lineWidth = 4; g.stroke();
    }
    g.fillStyle = '#2B211B'; g.font = '700 36px ' + FONT;
    g.fillText('Korea Travel Bible', X + 112, hy + 42);
    g.fillStyle = '#8C6F5C'; g.font = '400 21px ' + FONT;
    g.fillText('koreatravelbible.com', X + 112, hy + 73);

    if (d.pill) {
      g.font = '700 26px ' + FONT;
      var pw = Math.min(g.measureText(d.pill).width + 48, 300), ph = 54;
      rr(g, X + CW - pw, hy + 18, pw, ph, 27);
      g.fillStyle = '#FFFFFF'; g.fill(); g.strokeStyle = '#F5CFBA'; g.lineWidth = 2; g.stroke();
      g.fillStyle = '#C6431B'; g.textAlign = 'center';
      g.fillText(d.pill, X + CW - pw / 2, hy + 18 + 37, pw - 30);
      g.textAlign = 'left';
    }

    /* kicker */
    var y = 268;
    var ks = fit(g, d.kicker || '', CW, 29, '700');
    g.font = '700 ' + ks + 'px ' + FONT; g.fillStyle = '#C6431B';
    g.fillText(d.kicker || '', X, y);

    /* headline */
    y += 86;
    g.fillStyle = '#2B211B';
    g.font = '700 74px ' + FONT;
    var hl = wrap(g, d.headline || '', CW).slice(0, 3);
    hl.forEach(function (ln) { g.fillText(ln, X, y, CW); y += 84; });
    y -= 84;

    /* live stat box */
    if (d.stats) {
      var by = y + 38, bh = 196;
      rr(g, X, by, CW, bh, 32); g.fillStyle = '#FFF7F1'; g.fill();
      g.strokeStyle = '#F3C9B2'; g.lineWidth = 2; g.stroke();
      var colW = CW / 3;
      g.strokeStyle = '#F3C9B2'; g.lineWidth = 2;
      [1, 2].forEach(function (i) {
        g.beginPath(); g.moveTo(X + colW * i, by + 30); g.lineTo(X + colW * i, by + bh - 30); g.stroke();
      });
      var cols = [
        { v: d.stats.cancelled, l: t.cancelled, vs: 100, c: '#D9481F' },
        { v: d.stats.delayed, l: t.delayed, vs: 100, c: '#D9481F' },
        { v: d.stats.time, l: t.board, vs: 62, c: '#2B211B' }
      ];
      cols.forEach(function (col, i) {
        var cx = X + colW * i + 30;
        g.fillStyle = col.v ? col.c : '#B9A797';
        g.font = '700 ' + col.vs + 'px ' + FONT;
        g.fillText(col.v ? String(col.v) : '–', cx, by + (col.vs > 70 ? 112 : 104));
        g.fillStyle = '#5B4A3F'; g.font = '400 25px ' + FONT;
        g.fillText(col.l, cx, by + 158, colW - 44);
      });
      y = by + bh;
    }

    /* 3 steps */
    var sy = y + 36;
    (d.steps || []).slice(0, 3).forEach(function (st, i) {
      g.beginPath(); g.arc(X + 27, sy + 28, 27, 0, Math.PI * 2);
      g.fillStyle = '#F0643C'; g.fill();
      g.fillStyle = '#FFFFFF'; g.font = '700 30px ' + FONT; g.textAlign = 'center';
      g.fillText(String(i + 1), X + 27, sy + 39);
      g.textAlign = 'left';
      g.fillStyle = '#2B211B'; g.font = '700 34px ' + FONT;
      var sl = wrap(g, st, CW - 76).slice(0, 2);
      sl.forEach(function (ln, li) { g.fillText(ln, X + 76, sy + 42 + li * 44, CW - 76); });
      sy += Math.max(1, sl.length) * 44 + 22;
    });

    /* tip strip */
    if (d.tip) {
      var ty = sy + 8;
      g.font = '400 27px ' + FONT;
      var tl = wrap(g, d.tip, CW - 56).slice(0, 3);
      var th = tl.length * 39 + 36;
      rr(g, X, ty, CW, th, 24); g.fillStyle = '#FFF1E6'; g.fill();
      g.strokeStyle = '#F7CDB5'; g.lineWidth = 2; g.stroke();
      g.fillStyle = '#B3401A'; g.font = '400 27px ' + FONT;
      tl.forEach(function (ln, li) { g.fillText(ln, X + 28, ty + 46 + li * 39, CW - 56); });
    }

    /* footer: URL + the one-line AI note */
    g.strokeStyle = '#F5D4BF'; g.lineWidth = 2;
    g.beginPath(); g.moveTo(X, 1188); g.lineTo(X + CW, 1188); g.stroke();
    g.fillStyle = '#C2410C'; g.font = '700 34px ' + FONT;
    g.fillText(t.url, X, 1242, CW);
    g.fillStyle = '#8D7869'; g.font = '400 20.5px ' + FONT;
    g.fillText(d.ai || '', X, 1284, CW);

    return c;
  }

  /* ---------- data: DOM copy + today-alerts.json numbers ---------- */
  function section() { return document.getElementById('cju-cancel-3step'); }
  function clean(s) { return String(s || '').replace(/\s+/g, ' ').trim(); }

  function baseData() {
    var sec = section(), t = L[lang] || L.en;
    var kicker = '', headline = '', steps = [];
    if (sec) {
      var k = sec.querySelector('.cju3-k'), h = sec.querySelector('.cju3-h');
      kicker = clean(k && k.textContent);
      headline = clean(h && h.textContent).replace(/^[\u2708\uFE0F\s]+/, '');
      steps = Array.prototype.map.call(sec.querySelectorAll('.cju3-t'), function (e) { return clean(e.textContent); });
    }
    return { lang: lang, kicker: kicker, headline: headline, steps: steps, stats: null,
             pill: 'CJU', tip: t.tip, ai: '' };
  }

  function parseStats(json) {
    var list = (json && json.alerts) || [];
    var a = null;
    for (var i = 0; i < list.length; i++) {
      if (/^jeju-airport/.test(list[i].id || '')) { a = list[i]; break; }
    }
    if (!a) return null;
    var brief = (a.brief && (a.brief[lang] || a.brief.en)) || '';
    var mt = brief.match(/KAC\s*(\d{1,2}:\d{2})\s*KST/);
    var mc = brief.match(/(\d+)\s*(?:flights? cancelled|便欠航|班取消|班延误|vuelos cancelados)/i);
    var md = brief.match(/(\d+)\s*(?:flights? delayed|delayed|便遅延|班延誤|班延误|con retraso)/i);
    var when = (a.when && (a.when[lang] || a.when.en)) || '';
    var checked = (json.meta && (json.meta.issueChecked || json.meta.checkedBy)) || '';
    if (json.meta && json.meta.issueChecked) {
      var m = String(json.meta.issueChecked).match(/^\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}\s+KST/);
      if (m) checked = m[0];
    }
    return {
      stats: { cancelled: mc ? mc[1] : '', delayed: md ? md[1] : '', time: mt ? mt[1] : '' },
      pill: when, checked: checked
    };
  }

  function withChecked(d, checked) {
    var t = L[lang] || L.en;
    d.ai = checked ? t.ai.replace('{t}', checked) : t.ai.replace(/\s*·\s*\{t\}/, '');
    return d;
  }

  /* Resolve {lang, kicker, ..., stats, ai} — fetch the live numbers when possible. */
  function collect() {
    var d = baseData();
    return fetch('/hub/data/today-alerts.json', { cache: 'no-store' })
      .then(function (r) { return r.ok ? r.json() : null; })
      .catch(function () { return null; })
      .then(function (j) {
        var p = j ? parseStats(j) : null;
        if (p) { d.stats = p.stats.cancelled || p.stats.time ? p.stats : null; if (p.pill) d.pill = p.pill; }
        return withChecked(d, p ? p.checked : '');
      });
  }

  /* ---------- save / share ---------- */
  function track(name, p) {
    try {
      if (/[?&]qa=1(?:&|$)/.test(location.search) || window.__KTB_QA_BLOCKED) return;
      if (typeof window.ktbTrack === 'function') { window.ktbTrack(name, p || {}); return; }
      if (typeof window.gtag === 'function') window.gtag('event', name, p || {});
    } catch (e) {}
  }
  function anchorDownload(canvas, filename) {
    var a = document.createElement('a');
    a.download = filename;
    a.href = canvas.toDataURL('image/png');
    document.body.appendChild(a); a.click(); a.remove();
  }
  function deliver(canvas, filename, text) {
    var t = L[lang] || L.en;
    return new Promise(function (resolve) {
      if (typeof canvas.toBlob !== 'function') {
        anchorDownload(canvas, filename); resolve('download'); return;
      }
      canvas.toBlob(function (blob) {
        if (!blob) { anchorDownload(canvas, filename); resolve('download'); return; }
        var file = null;
        try { file = new File([blob], filename, { type: 'image/png' }); } catch (e) {}
        if (file && navigator.share && navigator.canShare && navigator.canShare({ files: [file] })) {
          var payload = { files: [file], text: text };
          if (!navigator.canShare(payload)) payload = { files: [file] };
          navigator.share(payload).then(function () { resolve('share'); })
            .catch(function (err) {
              if (err && err.name === 'AbortError') { resolve('cancel'); return; }
              anchorDownload(canvas, filename); resolve('download');
            });
        } else {
          anchorDownload(canvas, filename); resolve('download');
        }
      }, 'image/png');
    });
  }

  /* ---------- button ---------- */
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }
  function injectStyle() {
    if (document.getElementById('ktb-1c-css')) return;
    var st = document.createElement('style');
    st.id = 'ktb-1c-css';
    st.textContent =
      '.ktb-1c-wrap{margin:-4px 0 14px;display:flex;flex-wrap:wrap;align-items:center;gap:8px}' +
      '.ktb-1c-btn{display:inline-flex;align-items:center;gap:7px;max-width:100%;padding:9px 15px;border-radius:16px;' +
      'border:1.5px solid #f0a984;background:#fff;color:#b3401a;font-family:inherit;font-weight:800;font-size:13.4px;' +
      'line-height:1.4;text-align:left;cursor:pointer;-webkit-tap-highlight-color:transparent}' +
      '.ktb-1c-btn:hover{background:#fff3ea}.ktb-1c-btn:active{transform:scale(.985)}' +
      '.ktb-1c-btn[disabled]{opacity:.6}' +
      '.ktb-1c-st{font-size:12px;font-weight:700;color:#14563a}' +
      '@media(prefers-color-scheme:dark){.ktb-1c-btn{background:#2a211c;border-color:#8a5a3d;color:#ffb893}' +
      '.ktb-1c-btn:hover{background:#352922}.ktb-1c-st{color:#8fd0a8}}';
    document.head.appendChild(st);
  }
  function onClick(ev) {
    var btn = ev.currentTarget;
    var t = L[lang] || L.en;
    if (btn.disabled) return;
    btn.disabled = true;
    var old = btn.innerHTML;
    btn.innerHTML = '<span aria-hidden="true">🖼️</span> ' + esc(t.busy);
    collect().then(function (d) {
      var cv = draw(d);
      return deliver(cv, t.fname, t.shareText).then(function (method) {
        track('onecard_share', { lang: lang, method: method, cancelled: (d.stats && d.stats.cancelled) || '' });
        return method;
      });
    }).then(function (method) {
      btn.disabled = false; btn.innerHTML = old;
      var st = btn.parentNode && btn.parentNode.querySelector('.ktb-1c-st');
      if (st && method !== 'cancel') { st.textContent = t.done; setTimeout(function () { st.textContent = ''; }, 5000); }
    }).catch(function () {
      btn.disabled = false; btn.innerHTML = old;
    });
  }
  function mount() {
    var sec = section();
    if (!sec || !sec.parentNode || document.getElementById('ktb-1c-btn')) return;
    var t = L[lang] || L.en;
    injectStyle();
    var wrap = document.createElement('p');
    wrap.className = 'ktb-1c-wrap';
    var btn = document.createElement('button');
    btn.type = 'button'; btn.id = 'ktb-1c-btn'; btn.className = 'ktb-1c-btn';
    btn.setAttribute('data-ktb-onecard', lang);
    btn.innerHTML = '<span aria-hidden="true">🖼️</span> ' + esc(t.btn);
    btn.addEventListener('click', onClick);
    var st = document.createElement('span');
    st.className = 'ktb-1c-st'; st.setAttribute('role', 'status'); st.setAttribute('aria-live', 'polite');
    wrap.appendChild(btn); wrap.appendChild(st);
    sec.parentNode.insertBefore(wrap, sec.nextSibling);
  }

  window.ktbOneCard = {
    version: 1, lang: lang, data: collect, draw: draw,
    share: function () { var btn = document.getElementById('ktb-1c-btn'); if (btn) btn.click(); }
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount);
  else mount();
})();
