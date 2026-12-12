/* KTB pass spots list (2094 G12): the 102 unlocked places, rendered
   only while a pass is active. Mount: <div data-ktb-pass-spots></div>
   Locked/expired/off states never call /pass/spots and never put a
   locked name, address or map link in the DOM. lat/lng are never
   printed. Load after ktb-pass-api.js and ktb-pass-ui.js. */
(function () {
  if (window.KTBPassSpots) return;
  var api = window.KTBPassApi;
  if (!api) return;

  var S = {
    en: { head: '{n} places unlocked with your pass', all: 'All', map: 'Map' },
    ja: { head: 'パスで{n}か所が解放中', all: 'すべて', map: '地図' },
    tw: { head: '通行證已解鎖 {n} 個地點', all: '全部', map: '地圖' },
    cn: { head: '通行证已解锁 {n} 个地点', all: '全部', map: '地图' },
    es: { head: '{n} lugares desbloqueados con tu pase', all: 'Todo', map: 'Mapa' }
  };
  var NAME_KEY = { en: 'en', ja: 'ja', tw: 'zh', cn: 'cn', es: 'en' };

  function lang() {
    return (window.KTBPassUi && window.KTBPassUi.lang) ? window.KTBPassUi.lang() : 'en';
  }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function lockedHtml() {
    return (window.KTBPassUi && window.KTBPassUi.lockedCard)
      ? window.KTBPassUi.lockedCard({}) : '';
  }

  function renderList(el, spots, L) {
    var s = S[L] || S.en;
    var cities = [];
    spots.forEach(function (p) {
      if (p.city && cities.indexOf(p.city) < 0) cities.push(p.city);
    });
    var filter = '';
    function draw() {
      var rows = spots.filter(function (p) { return !filter || p.city === filter; });
      var html = '<h2>' + esc(s.head.replace('{n}', spots.length)) + '</h2>' +
        '<div class="ktb-ps-chips" role="group">' +
        '<button type="button" class="ktb-ps-chip" data-city="" aria-pressed="' +
        (!filter) + '">' + esc(s.all) + '</button>';
      cities.forEach(function (city) {
        html += '<button type="button" class="ktb-ps-chip" data-city="' + esc(city) +
          '" aria-pressed="' + (filter === city) + '">' + esc(city) + '</button>';
      });
      html += '</div><ul class="ktb-ps-list">';
      rows.forEach(function (p) {
        var name = p[NAME_KEY[L] || 'en'] || p.en || p.kr || '';
        var meta = [p.area, p.cat].filter(Boolean).join(' · ');
        html += '<li class="ktb-ps-item"><p class="ktb-ps-name">' + esc(name) +
          (p.verified ? ' <span aria-label="verified">✓</span>' : '') + '</p>' +
          (meta ? '<p class="ktb-ps-meta">' + esc(meta) + '</p>' : '') +
          (p.addr ? '<p class="ktb-ps-meta">' + esc(p.addr) + '</p>' : '') +
          (p.notice ? '<p class="ktb-ps-meta">' + esc(p.notice) + '</p>' : '') +
          '<p class="ktb-ps-links">' +
          (p.naver ? '<a href="' + esc(p.naver) + '" target="_blank" rel="noopener">Naver ' +
            esc(s.map) + '</a>' : '') +
          (p.google ? '<a href="' + esc(p.google) + '" target="_blank" rel="noopener">Google ' +
            esc(s.map) + '</a>' : '') +
          '</p></li>';
      });
      html += '</ul>';
      el.innerHTML = html;
      el.querySelectorAll('.ktb-ps-chip').forEach(function (btn) {
        btn.addEventListener('click', function () {
          filter = btn.getAttribute('data-city') || '';
          draw();
        });
      });
    }
    draw();
  }

  /* state comes from the banner's verify result when available, so the
     list and banner never disagree; without it we verify ourselves. */
  function refresh(state) {
    var mounts = document.querySelectorAll('[data-ktb-pass-spots]');
    if (!mounts.length || api.config().mode === 'off') return Promise.resolve(null);
    function apply(res) {
      var open = res && (res.state === 'active' || res.state === 'expiring' ||
                         res.state === 'lifetime');
      if (!open) {
        mounts.forEach(function (el) {
          el.classList.add('ktb-pass');
          el.innerHTML = lockedHtml(); /* list node emptied: no names left */
        });
        return null;
      }
      return api.spots().then(function (data) {
        var list = Array.isArray(data) ? data
          : (data && Array.isArray(data.spots) ? data.spots : null);
        mounts.forEach(function (el) {
          el.classList.add('ktb-pass');
          if (list) renderList(el, list, lang());
          else el.innerHTML = lockedHtml(); /* 401/403/network: quiet fallback */
        });
        return list;
      });
    }
    if (state) return Promise.resolve(apply(state));
    return api.verify().then(apply);
  }

  window.KTBPassSpots = { refresh: refresh };
})();
