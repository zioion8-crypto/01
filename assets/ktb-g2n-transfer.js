/* Korea Travel Bible G2N Transfer (818): Takeout CSV / paste bulk converter.
   100% browser-side. No server upload, no paid API, no scraping.
   Place names only in localStorage; notes and file contents are never stored. */
(function () {
  'use strict';
  var path = location.pathname;
  var lang = location.hostname.indexOf('cn.') === 0 || path.indexOf('/cn/') === 0 ? 'cn'
    : path.indexOf('/ja/') === 0 ? 'ja' : path.indexOf('/tw/') === 0 ? 'tw'
    : path.indexOf('/es/') === 0 ? 'es' : 'en';
  var L = {
    en: { moved: 'moved', open: 'Open today', closed: 'Closed today', notice: 'Notice today', unknown: 'Not confirmed', detail: 'Spot details', done: 'Saved ✓', cap200: 'Showing the first 200 places only.', cap30: 'Only the first 30 places fit in the share link.', badHash: 'That share link could not be read — paste your list instead.', tooBig: 'File is over 2MB — please use a smaller CSV.', empty: 'Add a CSV file or paste place names first.', savedList: 'Saved to My Seoul List', myList: 'My Seoul List', remove: 'Remove', clearAll: 'Clear all', confirmClear: 'Clear the whole list?', confirmReset: 'Reset progress?', shareText: function (d, t) { return 'G2N Transfer · ' + d + ' / ' + t + ' Seoul spots moved from Google Maps to Naver in 1 min — free & zero upload!'; }, copied: 'Link copied' },
    ja: { moved: '件完了', open: '本日営業', closed: '本日休み', notice: '本日お知らせ', unknown: '未確認', detail: 'スポット詳細', done: '保存済み ✓', cap200: '最初の200件だけ表示しています。', cap30: '共有リンクには最初の30件だけ入りました。', badHash: '共有リンクを読み取れませんでした。リストを貼り付けてください。', tooBig: '2MBを超えています。小さいCSVを使ってください。', empty: 'CSVファイルを追加するか、場所名を貼り付けてください。', savedList: 'My Seoul Listに保存しました', myList: 'My Seoul List', remove: '削除', clearAll: '全部消す', confirmClear: 'リストを全部消しますか？', confirmReset: '進み具合をリセットしますか？', shareText: function (d, t) { return 'G2N Transfer · GoogleマップからNaverへ ' + d + ' / ' + t + ' 件を1分で転送 — 無料・送信ゼロ！'; }, copied: 'リンクをコピーしました' },
    tw: { moved: '已完成', open: '今日營業', closed: '今日休息', notice: '今日公告', unknown: '未確認', detail: '地點詳情', done: '已儲存 ✓', cap200: '只顯示前 200 個地點。', cap30: '分享連結只放得下前 30 個地點。', badHash: '無法讀取該分享連結，請改貼上你的清單。', tooBig: '檔案超過 2MB，請使用較小的 CSV。', empty: '請先加入 CSV 檔案或貼上地點名稱。', savedList: '已存到 My Seoul List', myList: 'My Seoul List', remove: '刪除', clearAll: '全部清除', confirmClear: '要清除整個清單嗎？', confirmReset: '要重設進度嗎？', shareText: function (d, t) { return 'G2N Transfer · 已把 ' + d + ' / ' + t + ' 個首爾地點從 Google地圖 轉到 Naver — 免費・零上傳！'; }, copied: '連結已複製' },
    cn: { moved: '已完成', open: '今日营业', closed: '今日休息', notice: '今日公告', unknown: '未确认', detail: '地点详情', done: '已保存 ✓', cap200: '只显示前 200 个地点。', cap30: '分享链接只放得下前 30 个地点。', badHash: '无法读取该分享链接，请改贴上你的清单。', tooBig: '文件超过 2MB，请使用较小的 CSV。', empty: '请先添加 CSV 文件或贴上地点名称。', savedList: '已存到 My Seoul List', myList: 'My Seoul List', remove: '删除', clearAll: '全部清除', confirmClear: '要清除整个清单吗？', confirmReset: '要重置进度吗？', shareText: function (d, t) { return '小红书清单 → 高德/百度 一键转入 · 已把 ' + d + ' / ' + t + ' 个首尔地点转到高德/百度/Naver — 免费・零上传！'; }, copied: '链接已复制' },
    es: { moved: 'listos', open: 'Abierto hoy', closed: 'Cerrado hoy', notice: 'Aviso hoy', unknown: 'Sin confirmar', detail: 'Ver detalle', done: 'Guardado ✓', cap200: 'Mostrando solo los primeros 200 lugares.', cap30: 'Solo los primeros 30 lugares caben en el enlace.', badHash: 'No se pudo leer ese enlace — pega tu lista.', tooBig: 'El archivo supera 2MB — usa un CSV más pequeño.', empty: 'Añade un CSV o pega nombres de lugares primero.', savedList: 'Guardado en My Seoul List', myList: 'My Seoul List', remove: 'Quitar', clearAll: 'Borrar todo', confirmClear: '¿Borrar toda la lista?', confirmReset: '¿Reiniciar el progreso?', shareText: function (d, t) { return 'G2N Transfer · ' + d + ' / ' + t + ' lugares de Seúl de Google Maps a Naver en 1 min — gratis y sin subir nada!'; }, copied: 'Enlace copiado' }
  };
  var t = L[lang];
  var pilot = lang === 'en' || lang === 'tw'; /* 830 Make Yours pilot; JA/ES/CN switch off */
  var sharedCount = 0, makeYoursTracked = false;
  var $ = function (id) { return document.getElementById(id); };
  var spots = null, status = null, statusDate = '';
  var items = []; // {name, note, spot}
  function track(name, p) {
    try {
      if (/[?&]qa=1(?:&|$)/.test(location.search)) return;
      if (window.gtag) { p = p || {}; p.lang = lang; p.page_path = path; gtag('event', name, p); }
    } catch (e) {}
  }
  var inputSeen = {};
  function g2nInput(method) {
    if (inputSeen[method]) return;
    inputSeen[method] = 1;
    track('g2n_input', { method: method });
  }
  function g2nConvert(count, matched, method) {
    track('g2n_convert', { count: Math.min(count, 200), matched_109: Math.min(matched, 109), method: method });
  }
  function norm(s) { return String(s || '').toLowerCase().replace(/[\s\p{P}\p{S}]/gu, ''); }
  function enc(s) { return encodeURIComponent(s || ''); }
  function loadJSON(key, fallback) {
    try { var v = JSON.parse(localStorage.getItem(key) || 'null'); return v == null ? fallback : v; }
    catch (e) { return fallback; }
  }
  function doneSet() { return loadJSON('ktb_map_transfer_v1', { done: [] }).done || []; }
  function setDone(list) { try { localStorage.setItem('ktb_map_transfer_v1', JSON.stringify({ done: list })); } catch (e) {} }
  function msg(s) { var m = $('g2n-msg'); if (m) m.textContent = s || ''; }

  function matchSpot(name) {
    if (!spots) return null;
    var n = norm(name); if (!n) return null;
    var fields = ['kr', 'en', 'cn', 'zh', 'ja', 'es'];
    var exact = spots.filter(function (s) {
      return fields.some(function (f) { return s[f] && norm(s[f]) === n; });
    });
    if (exact.length === 1) return exact[0];
    if (exact.length > 1) return null;
    var partial = spots.filter(function (s) {
      return fields.some(function (f) {
        if (!s[f]) return false;
        var v = norm(s[f]);
        return v.length >= 4 && (n.indexOf(v) > -1 || v.indexOf(n) > -1);
      });
    });
    return partial.length === 1 ? partial[0] : null;
  }
  function badgeFor(spot) {
    if (!spot || !status || !status[String(spot.no)]) return null;
    var st = status[String(spot.no)].status;
    var label = st === 'open' ? t.open : st === 'closed_today' ? t.closed
      : st === 'notice' ? t.notice : t.unknown;
    return { st: st, label: label + (statusDate ? ' · ' + statusDate : '') };
  }
  function detailUrl(spot) {
    var pre = lang === 'en' ? '' : lang === 'cn' ? 'https://cn.koreatravelbible.com' : '/' + lang;
    return pre + '/open-today/#spot-' + spot.no;
  }
  function mapLinks(item) {
    var name = item.spot ? (item.spot.kr || item.name) : item.name;
    return [
      ['Naver', 'https://map.naver.com/p/search/' + enc(name), 'naver'],
      ['Kakao', 'https://map.kakao.com/?q=' + enc(name), 'kakao'],
      ['高德', 'https://uri.amap.com/search?keyword=' + enc(name) + '&src=koreatravelbible', 'amap'],
      ['百度', 'https://map.baidu.com/search/' + enc(name), 'baidu']
    ];
  }
  function render() {
    var box = $('g2n-results'); if (!box) return;
    box.setAttribute('data-clarity-mask', 'true');
    box.textContent = '';
    var done = doneSet();
    items.forEach(function (item) {
      var row = document.createElement('div');
      row.className = 'g2n-row' + (done.indexOf(item.name) > -1 ? ' is-done' : '');
      var head = document.createElement('div'); head.className = 'g2n-row-head';
      var title = document.createElement('strong'); title.textContent = item.name;
      head.appendChild(title);
      if (item.spot) {
        var sub = document.createElement('span'); sub.className = 'g2n-sub';
        sub.textContent = '#' + item.spot.no + ' ' + (item.spot.kr || '') +
          (item.spot.addrKo || item.spot.addr ? ' · ' + (item.spot.addrKo || item.spot.addr) : '');
        head.appendChild(sub);
        var b = badgeFor(item.spot);
        if (b) {
          var badge = document.createElement('span');
          badge.className = 'g2n-badge g2n-badge-' + b.st; badge.textContent = b.label;
          head.appendChild(badge);
        }
      }
      if (item.note) {
        var note = document.createElement('span'); note.className = 'g2n-note';
        note.textContent = item.note; head.appendChild(note);
      }
      row.appendChild(head);
      var btns = document.createElement('div'); btns.className = 'g2n-btns';
      mapLinks(item).forEach(function (pair, i) {
        var a = document.createElement('a');
        a.href = pair[1]; a.target = '_blank'; a.rel = 'noopener';
        a.textContent = pair[0]; a.className = 'g2n-btn' + (i === 0 ? ' g2n-btn-main' : '');
        a.addEventListener('click', function () {
          track('cta_click', { placement: 'takeout_bridge', destination: pair[2] });
          var op = { target: pair[2] };
          if (item.spot) op.spotNo = item.spot.no;
          track('g2n_open_map', op);
        });
        btns.appendChild(a);
      });
      var toggle = document.createElement('button');
      toggle.type = 'button'; toggle.className = 'g2n-btn g2n-btn-done';
      toggle.textContent = t.done;
      toggle.setAttribute('aria-pressed', done.indexOf(item.name) > -1 ? 'true' : 'false');
      toggle.addEventListener('click', function () {
        var list = doneSet(), idx = list.indexOf(item.name);
        if (idx > -1) list.splice(idx, 1); else list.push(item.name);
        setDone(list);
        track('cta_click', { placement: 'takeout_bridge', destination: 'saved' });
        render();
      });
      btns.appendChild(toggle);
      if (item.spot) {
        var d = document.createElement('a');
        d.href = detailUrl(item.spot); d.className = 'g2n-btn'; d.textContent = t.detail;
        d.addEventListener('click', function () {
          track('cta_click', { placement: 'takeout_bridge', destination: 'detail' });
        });
        btns.appendChild(d);
      }
      if (item.spot && item.spot.addrKo) {
        var cp = document.createElement('button');
        cp.type = 'button'; cp.className = 'g2n-btn';
        cp.textContent = item.spot.addrKo;
        cp.setAttribute('data-addr-copy', 'map_bridge');
        cp.setAttribute('data-spot-no', item.spot.no);
        cp.addEventListener('click', function () {
          track('addr_copy', { spotNo: item.spot.no, surface: 'map_bridge' });
          if (navigator.clipboard && navigator.clipboard.writeText)
            navigator.clipboard.writeText(item.spot.addrKo).then(function () { msg(t.copied); }, function () {});
        });
        btns.appendChild(cp);
      }
      row.appendChild(btns);
      box.appendChild(row);
    });
    updateProgress();
    var actions = $('g2n-actions');
    if (actions) actions.hidden = items.length === 0;
    updateCard();
  }
  function cardCounts() {
    var matched = items.filter(function (i) { return !!i.spot; });
    var open = matched.filter(function (i) {
      return status && status[String(i.spot.no)] && status[String(i.spot.no)].status === 'open';
    }).length;
    return { n: items.length, k: matched.length, o: open };
  }
  function cardData() {
    var sec = $('g2n-result-card');
    if (!sec) return null;
    var c = cardCounts();
    var fill = function (tpl) {
      return tpl.replace('{n}', c.n).replace('{k}', c.k).replace('{o}', c.o)
        .replace('{date}', statusDate || '');
    };
    var q = function (sel) { var el = sec.querySelector(sel); return el ? el.textContent.trim() : ''; };
    return {
      badge: q('.my-badge'), headline: q('h2'),
      result: fill(sec.getAttribute('data-result-template') || ''),
      trust: q('.my-trust'), watermark: q('.my-watermark'),
      checked: statusDate ? fill(sec.getAttribute('data-checked-template') || '') : ''
    };
  }
  function updateCard() {
    if (!pilot) return;
    var sec = $('g2n-result-card');
    if (!sec) return;
    sec.hidden = items.length === 0;
    if (sec.hidden) return;
    var d = cardData();
    var r = $('g2n-card-result'); if (r) r.textContent = d.result;
    var ch = $('g2n-card-checked'); if (ch) ch.textContent = d.checked;
    var sc = $('g2n-share-card');
    if (sc) sc.hidden = !(navigator.share && navigator.canShare);
  }
  function updateProgress() {
    var done = doneSet().filter(function (n) {
      return items.some(function (i) { return i.name === n; });
    }).length;
    var c = $('g2n-count');
    if (c) c.textContent = items.length ? done + ' / ' + items.length + ' ' + t.moved : '';
    var bar = $('g2n-progress-bar');
    if (bar) bar.style.width = items.length ? Math.round(done * 100 / items.length) + '%' : '0%';
    return done;
  }
  function setItems(names, bucket) {
    var seen = {}, out = [], capped = false;
    names.forEach(function (entry) {
      var name = (entry.name || '').trim(); if (!name) return;
      var key = norm(name); if (!key || seen[key]) return;
      seen[key] = 1;
      if (out.length >= 200) { capped = true; return; }
      out.push({ name: name, note: entry.note || '', spot: matchSpot(name) });
    });
    items = out;
    msg(capped ? t.cap200 : '');
    render();
    var n = items.length;
    g2nConvert(n, items.filter(function (i) { return !!i.spot; }).length, bucket);
    track('tool_result', {
      tool_id: 'g2n_transfer', placement: 'takeout_bridge', bucket: bucket,
      count_bucket: n <= 5 ? '1-5' : n <= 20 ? '6-20' : n <= 50 ? '21-50' : '51+',
      saved_to_list: false
    });
  }
  function parseCsv(text) {
    var rows = [], row = [], field = '', inQ = false, i, ch;
    text = text.replace(/^\uFEFF/, '');
    for (i = 0; i < text.length; i++) {
      ch = text[i];
      if (inQ) {
        if (ch === '"') {
          if (text[i + 1] === '"') { field += '"'; i++; } else inQ = false;
        } else field += ch;
      } else if (ch === '"') inQ = true;
      else if (ch === ',') { row.push(field); field = ''; }
      else if (ch === '\n' || ch === '\r') {
        if (ch === '\r' && text[i + 1] === '\n') i++;
        row.push(field); field = ''; rows.push(row); row = [];
      } else field += ch;
    }
    if (field || row.length) { row.push(field); rows.push(row); }
    if (!rows.length) return [];
    var head = rows[0].map(function (h) { return h.replace(/^\uFEFF/, '').trim().toLowerCase(); });
    var ti = head.indexOf('title'), ni = head.indexOf('note'), ui = head.indexOf('url');
    var start = ti > -1 || ni > -1 || ui > -1 ? 1 : 0;
    if (ti < 0) ti = 0;
    var out = [];
    for (i = start; i < rows.length; i++) {
      var name = (rows[i][ti] || '').trim();
      var url = ui > -1 ? (rows[i][ui] || '') : '';
      if (!name && url) name = nameFromUrl(url);
      if (name) out.push({ name: name, note: ni > -1 ? (rows[i][ni] || '').trim() : '' });
    }
    return out;
  }
  function nameFromUrl(s) {
    var m = s.match(/[?&]q=([^&]+)/) || s.match(/\/place\/([^/]+)/) || s.match(/query=([^&]+)/);
    if (!m) return '';
    try { return decodeURIComponent(m[1].replace(/\+/g, ' ')).trim(); } catch (e) { return m[1]; }
  }
  function parsePaste(text) {
    return text.split(/\r?\n/).map(function (line) {
      var s = line.trim(); if (!s) return null;
      if (/maps\.app\.goo\.gl/.test(s)) return null;
      var fromUrl = nameFromUrl(s);
      if (fromUrl) return { name: fromUrl };
      if (/^https?:\/\//.test(s)) return null;
      return { name: s };
    }).filter(Boolean);
  }
  function handleFile(file) {
    if (!file) return;
    g2nInput('csv');
    if (file.size > 2 * 1024 * 1024) { msg(t.tooBig); g2nConvert(0, 0, 'csv'); return; }
    var reader = new FileReader();
    reader.onload = function () { setItems(parseCsv(String(reader.result || '')), 'csv'); };
    reader.readAsText(file, 'UTF-8');
  }
  function b64urlEncode(obj) {
    var bytes = new TextEncoder().encode(JSON.stringify(obj));
    var bin = '';
    bytes.forEach(function (b) { bin += String.fromCharCode(b); });
    return btoa(bin).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  }
  function b64urlDecode(s) {
    s = s.replace(/-/g, '+').replace(/_/g, '/');
    while (s.length % 4) s += '=';
    var bin = atob(s), bytes = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    return JSON.parse(new TextDecoder().decode(bytes));
  }
  function shareUrl(names, query) {
    var capped = names.slice(0, 30);
    var base = location.origin + location.pathname + (query || '') + '#m=';
    var url = base + b64urlEncode({ v: 1, lang: lang, names: capped });
    while (url.length > 1800 && capped.length > 1) {
      capped.pop();
      url = base + b64urlEncode({ v: 1, lang: lang, names: capped });
    }
    if (capped.length < names.length) msg(t.cap30);
    return url;
  }
  function doShare(url, text, destination) {
    track('cta_click', { placement: 'takeout_bridge', destination: destination });
    if (window.ktbShare) {
      window.ktbShare({ placement: 'takeout_bridge', medium: 'tool_result', campaign: 'takeout_bridge', text: text, url: url });
    } else if (navigator.share) {
      navigator.share({ text: text, url: url }).catch(function () {});
    } else if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text + '\n' + url).then(function () { msg(t.copied); });
    }
  }
  function renderMyList() {
    var wrap = $('g2n-my-list-wrap'), box = $('g2n-my-list');
    if (!wrap || !box) return;
    wrap.setAttribute('data-clarity-mask', 'true');
    var list = loadJSON('ktb_my_seoul_list_v1', []);
    wrap.hidden = !list.length;
    box.textContent = '';
    var head = $('g2n-my-list-count');
    if (head) head.textContent = t.myList + ' (' + list.length + ')';
    list.forEach(function (entry) {
      var spot = entry.no && spots ? spots.filter(function (s) { return s.no === entry.no; })[0] : matchSpot(entry.name);
      var row = document.createElement('div'); row.className = 'g2n-row';
      var title = document.createElement('strong'); title.textContent = entry.name;
      row.appendChild(title);
      if (spot) {
        var sub = document.createElement('span'); sub.className = 'g2n-sub';
        sub.textContent = ' #' + spot.no + ' ' + (spot.kr || '');
        row.appendChild(sub);
        var b = badgeFor(spot);
        if (b) {
          var badge = document.createElement('span');
          badge.className = 'g2n-badge g2n-badge-' + b.st; badge.textContent = b.label;
          row.appendChild(badge);
        }
        var d = document.createElement('a');
        d.href = detailUrl(spot); d.className = 'g2n-btn'; d.textContent = t.detail;
        row.appendChild(d);
      }
      var rm = document.createElement('button');
      rm.type = 'button'; rm.className = 'g2n-btn'; rm.textContent = t.remove;
      rm.addEventListener('click', function () {
        var cur = loadJSON('ktb_my_seoul_list_v1', [])
          .filter(function (e) { return norm(e.name) !== norm(entry.name); });
        try { localStorage.setItem('ktb_my_seoul_list_v1', JSON.stringify(cur)); } catch (e) {}
        renderMyList();
      });
      row.appendChild(rm);
      box.appendChild(row);
    });
  }
  function init() {
    var file = $('g2n-file'), drop = $('g2n-drop'), paste = $('g2n-paste');
    if (file) file.addEventListener('change', function () { handleFile(file.files[0]); });
    if (drop) {
      ['dragover', 'dragenter'].forEach(function (ev) {
        drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.add('is-over'); });
      });
      ['dragleave', 'drop'].forEach(function (ev) {
        drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.remove('is-over'); });
      });
      drop.addEventListener('drop', function (e) {
        if (e.dataTransfer && e.dataTransfer.files.length) handleFile(e.dataTransfer.files[0]);
      });
    }
    var convert = $('g2n-convert');
    if (convert) convert.addEventListener('click', function () {
      g2nInput('paste');
      var names = paste ? parsePaste(paste.value) : [];
      if (!names.length) { msg(t.empty); g2nConvert(0, 0, 'paste'); return; }
      setItems(names, 'paste');
    });
    var demo = $('g2n-demo');
    if (demo) demo.addEventListener('click', function () {
      g2nInput('demo');
      track('cta_click', { placement: 'takeout_bridge', destination: 'demo' });
      var picks = [4, 45, 15, 44, 5];
      var names = picks.map(function (no) {
        var s = spots && spots.filter(function (x) { return x.no === no; })[0];
        return { name: s ? (s.en || s.kr) : '' };
      }).filter(function (e) { return e.name; });
      if (names.length) setItems(names, 'demo');
    });
    var reset = $('g2n-reset');
    if (reset) reset.addEventListener('click', function () {
      if (!window.confirm(t.confirmReset)) return;
      try { localStorage.removeItem('ktb_map_transfer_v1'); } catch (e) {}
      render();
    });
    var share = $('g2n-share');
    if (share) share.addEventListener('click', function () {
      var done = updateProgress();
      doShare(location.origin + location.pathname, t.shareText(done, items.length), 'share');
    });
    var shareList = $('g2n-share-list');
    if (shareList) shareList.addEventListener('click', function () {
      track('g2n_share_hash', { count: Math.min(items.length, 30) });
      var done = updateProgress();
      doShare(shareUrl(items.map(function (i) { return i.name; })), t.shareText(done, items.length), 'share_list');
    });
    if (pilot) {
      var copyLink = $('g2n-copy-link');
      if (copyLink) copyLink.addEventListener('click', function () {
        track('g2n_share_hash', { count: Math.min(items.length, 30) });
        var url = shareUrl(items.map(function (i) { return i.name; }),
          '?utm_source=share&utm_medium=map_bridge&utm_campaign=make_yours');
        if (window.ktbShare) {
          window.ktbShare({ placement: 'map_bridge_result', content: 'list_link', tool: 'map_bridge',
            medium: 'map_bridge', campaign: 'make_yours', url: url, copyOnly: true });
        } else if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(url).then(function () { msg(t.copied); });
        }
      });
      var dl = $('g2n-download-card');
      if (dl) dl.addEventListener('click', function () {
        if (window.ktbShare) window.ktbShare({ placement: 'map_bridge_result', content: 'card_png',
          tool: 'map_bridge', method: 'download', trackOnly: true });
        if (window.ktbShareCard) window.ktbShareCard.download(cardData(), 'seoul-map-bridge-109.png');
      });
      var scBtn = $('g2n-share-card');
      if (scBtn) scBtn.addEventListener('click', function () {
        var data = cardData();
        var done = function (method) {
          if (window.ktbShare) window.ktbShare({ placement: 'map_bridge_result', content: 'card_share',
            tool: 'map_bridge', method: method, trackOnly: true });
        };
        if (window.ktbShareCard) {
          window.ktbShareCard.share(data, 'seoul-map-bridge-109.png').then(function (ok) {
            if (ok) done('web_share');
            else { window.ktbShareCard.download(data, 'seoul-map-bridge-109.png'); done('download_fallback'); }
          });
        }
      });
      var cta = $('g2n-make-yours-cta');
      if (cta) cta.addEventListener('click', function () {
        if (!makeYoursTracked) {
          makeYoursTracked = true;
          track('make_yours_click', { n_places: Math.min(sharedCount, 30) });
        }
        var target = $('g2n-paste') || $('g2n-drop');
        if (target) {
          target.scrollIntoView({ behavior: 'smooth', block: 'center' });
          if (target.focus) setTimeout(function () { target.focus({ preventScroll: true }); }, 350);
        }
      });
      var closeBtn = $('g2n-make-yours-close');
      if (closeBtn) closeBtn.addEventListener('click', function () {
        var b = $('g2n-make-yours'); if (b) b.hidden = true;
      });
    }
    var saveList = $('g2n-save-list');
    if (saveList) saveList.addEventListener('click', function () {
      var cur = loadJSON('ktb_my_seoul_list_v1', []);
      var keys = {};
      cur.forEach(function (e) { keys[norm(e.name)] = 1; });
      items.forEach(function (item) {
        if (keys[norm(item.name)]) return;
        keys[norm(item.name)] = 1;
        cur.push({ name: item.name, no: item.spot ? item.spot.no : null });
      });
      try { localStorage.setItem('ktb_my_seoul_list_v1', JSON.stringify(cur)); } catch (e) {}
      track('g2n_save_my_list', { count: items.length });
      track('cta_click', { placement: 'takeout_bridge', destination: 'save_trip_list' });
      track('tool_result', { tool_id: 'g2n_transfer', placement: 'takeout_bridge', bucket: 'save_list', count_bucket: items.length <= 5 ? '1-5' : items.length <= 20 ? '6-20' : items.length <= 50 ? '21-50' : '51+', saved_to_list: true });
      msg(t.savedList);
      renderMyList();
    });
    var clear = $('g2n-clear-list');
    if (clear) clear.addEventListener('click', function () {
      if (!window.confirm(t.confirmClear)) return;
      try { localStorage.removeItem('ktb_my_seoul_list_v1'); } catch (e) {}
      renderMyList();
    });
    Promise.all([
      fetch('/hub/data/spots.json').then(function (r) { return r.json(); }).catch(function () { return null; }),
      fetch('/hub/data/spot-status.json').then(function (r) { return r.json(); }).catch(function () { return null; })
    ]).then(function (res) {
      if (res[0] && res[0].spots) spots = res[0].spots;
      if (res[1] && res[1].spots) { status = res[1].spots; statusDate = (res[1].meta && res[1].meta.updated) || ''; }
      if (items.length && location.hash.indexOf('#m=') !== 0) render();
      if (location.hash.indexOf('#m=') === 0) {
        try {
          var data = b64urlDecode(location.hash.slice(3));
          if (data && data.names && data.names.length) {
            setItems(data.names.slice(0, 200).map(function (n) { return { name: String(n) }; }), 'paste');
            if (pilot) {
              sharedCount = Math.min(data.names.length, 30);
              track('list_open_shared', { n_places: sharedCount });
              var banner = $('g2n-make-yours');
              if (banner) banner.hidden = false;
            }
          } else msg(t.badHash);
        } catch (e) { msg(t.badHash); }
      }
      renderMyList();
    });
    renderMyList();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
