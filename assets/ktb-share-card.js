/* Korea Travel Bible share-card module (instruction 830, Make Yours pilot).
   Data -> 1080x1350 (4:5) Canvas PNG, zero dependencies, browser-side only.
   Reusable by 798 stage 2 surfaces (day-route, order card, calc, /near/):
   window.ktbShareCard.draw(data) -> canvas
   window.ktbShareCard.download(data, filename) -> true
   window.ktbShareCard.share(data, filename) -> Promise<boolean> (false = unsupported/refused)
   data: {badge, headline, result, trust, watermark, checked} — plain text only,
   no personal list contents, no server upload. */
(function () {
  'use strict';
  if (window.ktbShareCard) return;

  var W = 1080, H = 1350;
  var FONT = 'system-ui, -apple-system, "Noto Sans TC", "Noto Sans", sans-serif';

  function wrap(ctx, text, maxWidth) {
    var words = String(text || '').split(/\s+/).filter(Boolean);
    var lines = [], line = '';
    words.forEach(function (w) {
      var trial = line ? line + ' ' + w : w;
      if (ctx.measureText(trial).width > maxWidth && line) { lines.push(line); line = w; }
      else line = trial;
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
    var canvas = document.createElement('canvas');
    canvas.width = W; canvas.height = H;
    var ctx = canvas.getContext('2d');
    ctx.fillStyle = '#FAF7F2'; ctx.fillRect(0, 0, W, H);
    ctx.strokeStyle = '#3f6b55'; ctx.lineWidth = 6;
    roundRect(ctx, 36, 36, W - 72, H - 72, 48); ctx.stroke();

    var x = 110, maxW = W - 220, y = 150;
    if (data.badge) {
      ctx.font = '700 44px ' + FONT;
      var bw = ctx.measureText(data.badge).width + 64;
      ctx.fillStyle = '#3f6b55';
      roundRect(ctx, x, y - 58, bw, 84, 42); ctx.fill();
      ctx.fillStyle = '#ffffff'; ctx.textBaseline = 'middle';
      ctx.fillText(data.badge, x + 32, y - 14);
      y += 110;
    }
    ctx.textBaseline = 'alphabetic';
    ctx.fillStyle = '#241d16';
    ctx.font = '800 84px ' + FONT;
    wrap(ctx, data.headline, maxW).forEach(function (ln) { ctx.fillText(ln, x, y + 84); y += 104; });
    y += 56;
    ctx.fillStyle = '#a9512c';
    ctx.font = '700 56px ' + FONT;
    wrap(ctx, data.result, maxW).forEach(function (ln) { ctx.fillText(ln, x, y + 56); y += 78; });
    y += 48;
    ctx.fillStyle = '#3f6b55';
    ctx.font = '600 46px ' + FONT;
    wrap(ctx, data.trust, maxW).forEach(function (ln) { ctx.fillText(ln, x, y + 46); y += 64; });

    ctx.fillStyle = '#6b5d4f';
    ctx.font = '600 42px ' + FONT;
    if (data.checked) ctx.fillText(data.checked, x, H - 190);
    ctx.fillStyle = '#241d16';
    ctx.font = '800 48px ' + FONT;
    wrap(ctx, data.watermark, maxW).forEach(function (ln, i) { ctx.fillText(ln, x, H - 110 + i * 58); });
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
    a.download = filename || 'seoul-map-bridge-109.png';
    a.href = canvas.toDataURL('image/png');
    document.body.appendChild(a); a.click(); a.remove();
    return true;
  }
  function share(data, filename) {
    filename = filename || 'seoul-map-bridge-109.png';
    if (!navigator.share || !navigator.canShare) return Promise.resolve(false);
    return toBlob(draw(data)).then(function (blob) {
      if (!blob) return false;
      var file = new File([blob], filename, { type: 'image/png' });
      if (!navigator.canShare({ files: [file] })) return false;
      return navigator.share({ files: [file] }).then(function () { return true; })
        .catch(function () { return false; });
    }).catch(function () { return false; });
  }

  window.ktbShareCard = { draw: draw, download: download, share: share, width: W, height: H };
})();
