/* Korea Travel Bible share-card module v2 (instruction 798 stage 2, 2026-12-28).
   Data -> Canvas PNG, zero dependencies, browser-side only, no server upload.
   Sizes: data.size '4:5' = 1080x1350 (default, 830 compatible),
          data.size '9:16' = 1080x1920 (stories/reels cover).
   window.ktbShareCard.draw(data) -> canvas
   window.ktbShareCard.download(data, filename) -> true
   window.ktbShareCard.share(data, filename, text, url) -> Promise<boolean>
   data: {size, badge, headline, result, trust, checked, watermark, url,
          days:[{label, stops:[name,...]}], moreLabel:'+{n} more'}
   Plain text only. Caller passes already-localized strings (5 languages:
   en/ja/tw/cn/es); this module holds no copy of its own. */
(function () {
  'use strict';
  if (window.ktbShareCard && window.ktbShareCard.version >= 2) return;

  var SIZES = { '4:5': [1080, 1350], '9:16': [1080, 1920] };
  var FONT = 'system-ui, -apple-system, "Noto Sans TC", "Noto Sans SC", "Noto Sans JP", "Noto Sans", sans-serif';

  function wrap(ctx, text, maxWidth) {
    var lines = [], line = '';
    /* Word wrap first; long unspaced runs (ja/cn headlines) fall back to
       per-character wrapping so nothing overflows the card edge. */
    String(text || '').split(/\s+/).filter(Boolean).forEach(function (w) {
      var trial = line ? line + ' ' + w : w;
      if (ctx.measureText(trial).width <= maxWidth) { line = trial; return; }
      if (line) { lines.push(line); line = ''; }
      while (ctx.measureText(w).width > maxWidth && w.length > 1) {
        var cut = w.length - 1;
        while (cut > 1 && ctx.measureText(w.slice(0, cut)).width > maxWidth) cut--;
        lines.push(w.slice(0, cut));
        w = w.slice(cut);
      }
      line = w;
    });
    if (line) lines.push(line);
    return lines;
  }
  function roundRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  function draw(data) {
    data = data || {};
    var dim = SIZES[data.size] || SIZES['4:5'];
    var W = dim[0], H = dim[1];
    var canvas = document.createElement('canvas');
    canvas.width = W; canvas.height = H;
    var ctx = canvas.getContext('2d');
    ctx.fillStyle = '#FAF7F2'; ctx.fillRect(0, 0, W, H);
    ctx.strokeStyle = '#3f6b55'; ctx.lineWidth = 6;
    roundRect(ctx, 36, 36, W - 72, H - 72, 48); ctx.stroke();

    var x = 110, maxW = W - 220, y = 150;
    var footTop = H - 300; /* reserved: checked + url + watermark */
    if (data.badge) {
      ctx.font = '700 44px ' + FONT;
      var bw = Math.min(ctx.measureText(data.badge).width + 64, maxW);
      ctx.fillStyle = '#3f6b55';
      roundRect(ctx, x, y - 58, bw, 84, 42); ctx.fill();
      ctx.fillStyle = '#ffffff'; ctx.textBaseline = 'middle';
      ctx.fillText(data.badge, x + 32, y - 14, bw - 56);
      y += 110;
    }
    ctx.textBaseline = 'alphabetic';
    ctx.fillStyle = '#241d16';
    ctx.font = '800 84px ' + FONT;
    wrap(ctx, data.headline, maxW).slice(0, 3).forEach(function (ln) { ctx.fillText(ln, x, y + 84); y += 104; });
    if (data.result) {
      y += 40;
      ctx.fillStyle = '#a9512c';
      ctx.font = '700 56px ' + FONT;
      wrap(ctx, data.result, maxW).slice(0, 3).forEach(function (ln) { ctx.fillText(ln, x, y + 56); y += 78; });
    }
    if (Array.isArray(data.days) && data.days.length) {
      y += 36;
      var flat = [];
      data.days.forEach(function (d, di) {
        (d.stops || []).forEach(function (s, si) { flat.push({ day: d.label || ('Day ' + (di + 1)), first: si === 0, name: s }); });
      });
      var shown = 0;
      for (var i = 0; i < flat.length; i++) {
        var it = flat[i];
        var need = (it.first && data.days.length > 1) ? 128 : 76;
        /* keep room for the '+N more' line when stops remain */
        if (y + need > footTop - (i < flat.length - 1 ? 70 : 0)) break;
        if (it.first && data.days.length > 1) {
          ctx.fillStyle = '#3f6b55';
          ctx.font = '800 44px ' + FONT;
          ctx.fillText(it.day, x, y + 52);
          y += 76;
        }
        ctx.fillStyle = '#f0643c';
        ctx.beginPath(); ctx.arc(x + 26, y + 30, 26, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = '#ffffff';
        ctx.font = '800 34px ' + FONT;
        ctx.textAlign = 'center';
        ctx.fillText(String(shown + 1), x + 26, y + 42);
        ctx.textAlign = 'left';
        ctx.fillStyle = '#241d16';
        ctx.font = '700 52px ' + FONT;
        ctx.fillText(it.name, x + 76, y + 48, maxW - 76);
        y += 76;
        shown++;
      }
      if (shown < flat.length) {
        ctx.fillStyle = '#6b5d4f';
        ctx.font = '600 44px ' + FONT;
        var more = String(data.moreLabel || '+{n} more').replace('{n}', String(flat.length - shown));
        if (y + 64 <= footTop) ctx.fillText(more, x + 76, y + 48);
        y += 64;
      }
    }
    if (data.trust && y + 120 <= footTop) {
      y += 36;
      ctx.fillStyle = '#3f6b55';
      ctx.font = '600 46px ' + FONT;
      wrap(ctx, data.trust, maxW).slice(0, 2).forEach(function (ln) { ctx.fillText(ln, x, y + 46); y += 64; });
    }
    ctx.fillStyle = '#6b5d4f';
    ctx.font = '600 42px ' + FONT;
    if (data.checked) ctx.fillText(data.checked, x, H - 250, maxW);
    if (data.url) {
      ctx.fillStyle = '#c2410c';
      ctx.font = '700 44px ' + FONT;
      ctx.fillText(data.url, x, H - 180, maxW);
    }
    ctx.fillStyle = '#241d16';
    ctx.font = '800 48px ' + FONT;
    wrap(ctx, data.watermark || 'koreatravelbible.com', maxW).slice(0, 1)
      .forEach(function (ln) { ctx.fillText(ln, x, H - 100); });
    return canvas;
  }

  function toBlob(canvas) {
    return new Promise(function (resolve) {
      if (canvas.toBlob) canvas.toBlob(resolve, 'image/png');
      else resolve(null);
    });
  }
  function download(data, filename) {
    var canvas = draw(data);
    var a = document.createElement('a');
    a.download = filename || 'korea-route-card.png';
    a.href = canvas.toDataURL('image/png');
    document.body.appendChild(a); a.click(); a.remove();
    return true;
  }
  function share(data, filename, text, url) {
    filename = filename || 'korea-route-card.png';
    if (!navigator.share || !navigator.canShare) return Promise.resolve(false);
    return toBlob(draw(data)).then(function (blob) {
      if (!blob) return false;
      var file = new File([blob], filename, { type: 'image/png' });
      var payload = { files: [file] };
      if (text) payload.text = text;
      if (url) payload.url = url;
      if (!navigator.canShare(payload)) {
        payload = { files: [file] };
        if (!navigator.canShare(payload)) return false;
      }
      return navigator.share(payload).then(function () { return true; })
        .catch(function () { return false; });
    }).catch(function () { return false; });
  }

  window.ktbShareCard = { version: 2, draw: draw, download: download, share: share, sizes: SIZES };
})();
