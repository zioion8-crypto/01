/* KTB home 3-phase reorganization (2094 C).
   2026-12-14 P1 (#111224): this block used to render only while the pass was on,
   because its first row was a "Get the pass" link. Every place is free now, so the
   three phases render always and the pass row is a free link to the 109 places.
   Phases: before departure -> just landed -> in the city, max 3 actions
   per phase (2091 A-5). Copy swap replaces the old free/paid wording
   (old free/locked counts and prices) with the pass wording
   in the DOM text only. */
(function () {
  'use strict';

  var lang = (document.documentElement.lang || 'en').toLowerCase();
  if (lang.indexOf('ja') === 0) lang = 'ja';
  else if (lang.indexOf('zh-tw') === 0 || lang.indexOf('zh-hant') === 0) lang = 'tw';
  else if (lang.indexOf('zh') === 0) lang = 'cn';
  else if (lang.indexOf('es') === 0) lang = 'es';
  else lang = 'en';
  var L = lang === 'en' ? '' : '/' + lang;

  /* 2026-12-15 — two fixes in the phase rows:
     · the arrival checklist was linked as L + '/tools/arrival-checklist/', and
       /ja/tools/· /tw/tools/· /cn/tools/ do not exist (404). The tool has one
       address; a reader on /ja/ or /tw/ now gets their own arrival page (in their
       language) and a Chinese reader the tool itself, in Simplified Chinese.
     · every free-work row names its language on the anchor (data-lang), which is
       what assets/ktb-lang-link.js remembers when it is tapped. */
  var T = {
    en: { phases: ['Before you fly', 'Just landed', 'In the city'],
      items: [
        [['Arrival checklist', '/tools/arrival-checklist/'], ['109 places — free', '#free-guides']],
        [['Airport transfer', '/tools/airport-transfer/'], ['Subway cost calculator', '/tools/subway-cost-calc/'], ['Live alerts', '/alerts/']],
        [['109 verified places', '/hub/nearby/'], ['Day route builder', '/tools/day-route/'], ['Korean phrases', '/hub/speak/']]] },
    ja: { phases: ['出発前', '到着直後', 'ソウル市内'],
      items: [
        [['到着チェックリスト', '/ja/arrival/'], ['109か所 — 無料', '#free-guides']],
        [['空港からの移動', '/tools/airport-transfer/'], ['地下鉄料金計算', '/tools/subway-cost-calc/'], ['リアルタイム情報', '/alerts/']],
        [['検証済み109スポット', '/hub/nearby/'], ['1日ルート作成', '/tools/day-route/'], ['韓国語フレーズ', '/hub/speak/']]] },
    tw: { phases: ['出發前', '抵達後', '首爾市區'],
      items: [
        [['抵達清單', '/tw/arrival/'], ['109 處 — 免費', '#free-guides']],
        [['機場交通', '/tools/airport-transfer/'], ['地鐵費用計算', '/tools/subway-cost-calc/'], ['即時通知', '/alerts/']],
        [['109個驗證地點', '/hub/nearby/'], ['一日路線規劃', '/tools/day-route/'], ['韓語會話', '/hub/speak/']]] },
    cn: { phases: ['出发前', '抵达后', '首尔市区'],
      items: [
        [['抵达清单', '/tools/arrival-checklist/', 'cn'], ['109 处 — 免费', '#free-guides']],
        [['机场交通', '/tools/airport-transfer/'], ['地铁费用计算', '/tools/subway-cost-calc/'], ['实时提醒', '/alerts/']],
        [['109个验证地点', '/hub/nearby/'], ['一日路线规划', '/tools/day-route/'], ['韩语会话', '/hub/speak/']]] },
    es: { phases: ['Antes de volar', 'Al aterrizar', 'En la ciudad'],
      items: [
        [['Lista de llegada', '/tools/arrival-checklist/', 'es'], ['109 lugares — gratis', '#free-guides']],
        [['Traslado del aeropuerto', '/tools/airport-transfer/'], ['Calculadora del metro', '/tools/subway-cost-calc/'], ['Alertas en vivo', '/alerts/']],
        [['109 lugares verificados', '/hub/nearby/'], ['Ruta de un día', '/tools/day-route/'], ['Frases en coreano', '/hub/speak/']]] }
  }[lang];

  function build() {
    var host = document.querySelector('[data-ktb-home-phases]');
    if (!host) return;
    var html = '<div class="ktb-phases" role="tablist">';
    T.phases.forEach(function (p, i) {
      html += '<button type="button" role="tab" class="ktb-phase-tab' + (i === 0 ? ' on' : '') +
        '" aria-selected="' + (i === 0) + '" data-phase="' + i + '">' + p + '</button>';
    });
    html += '</div>';
    T.items.forEach(function (items, i) {
      html += '<div class="ktb-phase-panel" data-panel="' + i + '"' + (i === 0 ? '' : ' hidden') + '>';
      items.forEach(function (it) {
        html += '<a class="ktb-phase-item" href="' + it[1] + '"' +
          (it[2] ? ' data-lang="' + it[2] + '"' : '') + '>' + it[0] + '</a>';
      });
      html += '</div>';
    });
    host.innerHTML = html;
    dedupe(host);
    /* a later script (or a stale cached copy of an older build) can append a row;
       one sweep after it settles keeps the list at one row per link (#102044). */
    setTimeout(function () { dedupe(host); }, 1200);
    host.addEventListener('click', function (e) {
      var tab = e.target.closest('.ktb-phase-tab');
      if (!tab) return;
      var i = tab.getAttribute('data-phase');
      host.querySelectorAll('.ktb-phase-tab').forEach(function (t) {
        var on = t === tab;
        t.classList.toggle('on', on);
        t.setAttribute('aria-selected', on);
      });
      host.querySelectorAll('.ktb-phase-panel').forEach(function (p) {
        p.hidden = p.getAttribute('data-panel') !== i;
      });
      dedupe(host);
    });
  }

  /* #102044 ⑥ — the home showed "Get the pass" twice in a row inside START HERE.
     Whatever puts the second row there, a reader gets one row per link. */
  function dedupe(host) {
    host.querySelectorAll('.ktb-phase-panel').forEach(function (panel) {
      var seen = {};
      panel.querySelectorAll('.ktb-phase-item').forEach(function (a) {
        var key = (a.getAttribute('href') || '') + '|' + (a.textContent || '').trim();
        if (seen[key]) { a.parentNode.removeChild(a); return; }
        seen[key] = 1;
      });
    });
  }

  /* Runtime copy swaps are no longer needed: the page text was rewritten in 2096
     and again for the free release on 2026-12-14. */
  var SWAPS = [];
  function swapCopy(root) {
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) {
        var p = n.parentElement;
        if (!p || /^(SCRIPT|STYLE)$/.test(p.tagName)) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      }
    });
    var nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(function (n) {
      var v = n.nodeValue, orig = v;
      SWAPS.forEach(function (s) { v = v.replace(s[0], s[1]); });
      if (v !== orig) n.nodeValue = v;
    });
  }

  function init() { build(); swapCopy(document.body); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
