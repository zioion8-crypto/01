#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Stage 2 (#112016 · 3_design_system.md §2.5) · /tools/day-route/

* the pitch-coral system: the DS sheet, `body.ds-page ds-tool ds-route`, the
  asteroid/peach background, coral actions;
* the one Primary on the page — "build today's route from your saved places",
  shown only when ktbhub.favs.v1 has something in it, at the very top;
* the area picker becomes photo cards with "N open now / N solo OK" badges,
  computed on the phone in Seoul time from the operator hours;
* the result is a timeline: each stop a shrunken Checked Card (thumb · state ·
  hours/price line · heart) and the move between stops as a segment;
* the bottom of the page stops printing English on the ja / tw / es screens
  (house banner · legal footer · checklist form).

Run from the repo root: python3 2116_p2_ds_stage2/patch_day_route.py
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import strings_stage2 as S  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
PAGE = ROOT / "tools" / "day-route" / "index.html"

EXTRA = {
    "en": {
        "savedCta": "Build today's route from your {n} saved places",
        "savedCta0": "Build today's route from your saved places",
        "savedCta1": "Build today's route from your saved place",
        "savedCtaSub": "Grouped by area, nearest first — the hearts you tapped, in one walk.",
        "savedNeed2": "Save one more place and the route can start.",
        "areaPlaces": "{n} places", "areaOpen": "{n} open now", "areaSolo": "{n} solo OK",
        "stOpen": "Open now", "stOpens": "Opens {t}", "stClosed": "Closed now", "stUnk": "Check hours",
        "tlSave": "Save {name}",
        "planFoldT": "Plan several days from your saved places",
        "planFoldS": "1, 3 or 7 days — the saved places grouped by area, with the airport and your bed.",
    },
    "ja": {
        "savedCta": "保存した{n}か所で今日の動線を作る",
        "savedCta0": "保存した場所で今日の動線を作る",
        "savedCta1": "保存した場所で今日の動線を作る",
        "savedCtaSub": "エリアごとにまとめ、近い順に並べます。ハートを押した場所がそのまま一つの散歩に。",
        "savedNeed2": "あと1か所保存すると動線が作れます。",
        "areaPlaces": "{n}か所", "areaOpen": "今 {n} か所営業中", "areaSolo": "お一人様 {n}",
        "stOpen": "営業中", "stOpens": "{t} 開店", "stClosed": "営業時間外", "stUnk": "営業時間を確認",
        "tlSave": "{name} を保存",
        "planFoldT": "保存した場所で数日分の動線を作る",
        "planFoldS": "1日・3日・7日。保存した場所をエリアごとにまとめ、空港と宿も入れます。",
    },
    "tw": {
        "savedCta": "用收藏的 {n} 個地方排今天的動線",
        "savedCta0": "用收藏的地方排今天的動線",
        "savedCta1": "用收藏的地方排今天的動線",
        "savedCtaSub": "依區域分組、由近到遠，把按過愛心的地點排成一段散步。",
        "savedNeed2": "再收藏 1 個地方就能排動線。",
        "areaPlaces": "{n} 處", "areaOpen": "現在 {n} 處營業中", "areaSolo": "一人也可 {n}",
        "stOpen": "營業中", "stOpens": "{t} 開門", "stClosed": "目前休息", "stUnk": "請確認營業時間",
        "tlSave": "收藏 {name}",
        "planFoldT": "用收藏的地方排好幾天的動線",
        "planFoldS": "1 天、3 天、7 天——把收藏的地點依區域分組，加上機場與住宿。",
    },
    "cn": {
        "savedCta": "用收藏的 {n} 个地方排今天的动线",
        "savedCta0": "用收藏的地方排今天的动线",
        "savedCta1": "用收藏的地方排今天的动线",
        "savedCtaSub": "按区域分组、由近到远，把点过爱心的地方排成一段散步。",
        "savedNeed2": "再收藏 1 个地方就能排动线。",
        "areaPlaces": "{n} 处", "areaOpen": "现在 {n} 处营业中", "areaSolo": "一人也能吃 {n}",
        "stOpen": "营业中", "stOpens": "{t} 开门", "stClosed": "现在休息", "stUnk": "请确认营业时间",
        "tlSave": "收藏 {name}",
        "planFoldT": "用收藏的地方排好几天的动线",
        "planFoldS": "1 天、3 天、7 天——把收藏的地点按区域分组，加上机场与住宿。",
    },
    "es": {
        "savedCta": "Arma la ruta de hoy con tus {n} lugares guardados",
        "savedCta0": "Arma la ruta de hoy con tus lugares guardados",
        "savedCta1": "Arma la ruta de hoy con el lugar que guardaste",
        "savedCtaSub": "Agrupados por zona y de más cerca a más lejos: los corazones que tocaste, en un solo paseo.",
        "savedNeed2": "Guarda un lugar más y la ruta puede empezar.",
        "areaPlaces": "{n} lugares", "areaOpen": "{n} abiertos ahora", "areaSolo": "{n} para uno",
        "stOpen": "Abierto ahora", "stOpens": "Abre {t}", "stClosed": "Cerrado ahora", "stUnk": "Mira el horario",
        "tlSave": "Guardar {name}",
        "planFoldT": "Planifica varios días con tus lugares guardados",
        "planFoldS": "1, 3 o 7 días: los lugares guardados por zona, con el aeropuerto y tu cama.",
    },
}

HEART = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 20.3c-.3 0-.58-.1-.8-.3'
         'C7.2 16.7 3.4 13.5 3.4 9.7c0-2.6 2-4.6 4.5-4.6 1.4 0 2.8.7 3.7 1.9 1.1-1.2 2.4-1.9 3.8-1.9 '
         '2.5 0 4.5 2 4.5 4.6 0 3.8-3.8 7-7.8 10.3-.22.2-.5.3-.8.3z"/></svg>')

NEW_JS = r"""
/* ---- stage 2 (#112016 §2.5): saved places, area cards, the stop's own state ---- */
var FAVK = 'ktbhub.favs.v1';
var HEART_SVG = '""" + HEART + """';
function savedNos(){
  try {
    var a = JSON.parse(localStorage.getItem(FAVK) || '[]');
    if (!Array.isArray(a)) return [];
    return a.map(Number).filter(function(n){ return n > 0 && !isNaN(n); });
  } catch (e) { return []; }
}
/* the saved places as the areas they sit in: the area with most saves first */
function savedAreas(){
  var C = window.KTB_ROUTE_CARDS, n = savedNos(), seen = {}, order = [];
  if (!C || !C.byNo) return [];
  n.forEach(function(no){
    var a = C.byNo[String(no)];
    if (!a) return;
    if (seen[a]) { seen[a]++; return; }
    seen[a] = 1; order.push(a);
  });
  order.sort(function(x, y){ return seen[y] - seen[x]; });
  return order;
}
function paintSavedCta(){
  var btn = $('#savedCta');
  if (!btn) return;
  var n = savedNos().length, an = savedAreas();
  var tEl = $('#savedCtaT'), sEl = $('#savedCtaS');
  if (!n || !an.length) {
    btn.hidden = true;
    /* the hidden button is still in the DOM: its words follow the page's language
       so nothing English is left behind for a screen reader or a crawler */
    if (tEl) tEl.textContent = t('savedCta0');
    if (sEl) sEl.textContent = t('savedCtaSub');
    return;
  }
  btn.hidden = false;
  if (tEl) tEl.textContent = n === 1 ? t('savedCta1') : fill(t('savedCta'), {n: n});
  if (sEl) sEl.textContent = t('savedCtaSub');
}
function useSaved(){
  var an = savedAreas();
  if (an.length < 2) { toast(t('savedNeed2')); return false; }
  S.sel = an.slice(0, 5);
  S.pickOpen = false; S.open = null; S.opt = {};
  paintPrep(); render();
  var res = $('#result');
  if (res && !res.hidden) { try { res.scrollIntoView({block: 'start', behavior: 'smooth'}); } catch (e) {} }
  return true;
}

/* Seoul time, and one place's state from the rules the area cards carry */
function seoulNow(){
  try {
    var p = new Intl.DateTimeFormat('en-US', {timeZone: 'Asia/Seoul', hour12: false, weekday: 'short',
      month: 'numeric', day: 'numeric', hour: '2-digit', minute: '2-digit'})
      .formatToParts(new Date()).reduce(function(o, x){ o[x.type] = x.value; return o; }, {});
    return {month: parseInt(p.month, 10), day: parseInt(p.day, 10),
            wd: {Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6}[p.weekday],
            mins: (parseInt(p.hour, 10) % 24) * 60 + parseInt(p.minute, 10)};
  } catch (e) {
    var d = new Date();
    return {month: d.getMonth() + 1, day: d.getDate(), wd: d.getDay(),
            mins: d.getHours() * 60 + d.getMinutes()};
  }
}
function stateOfRules(x, now){
  if (!x) return {st: 'unk'};
  var i;
  if (x.x && x.x.length && x.x.indexOf(now.wd) > -1) return {st: 'closed'};
  if (x.xm && x.xm.length) {
    for (i = 0; i < x.xm.length; i++) {
      var m = x.xm[i];
      if (m[1] !== now.wd) continue;
      if (m[2] && m[2].indexOf(now.month) === -1) continue;
      if (m[0].indexOf(Math.ceil(now.day / 7)) > -1) return {st: 'closed'};
    }
  }
  if (x.a) return {st: 'open'};
  var isOpen = false, later = null;
  for (i = 0; i < (x.rule || []).length; i++) {
    var r = x.rule[i];
    if (r.m && r.m.indexOf(now.month) === -1) continue;
    if (r.d && r.d.indexOf(now.wd) === -1) continue;
    for (var j = 0; j < r.r.length; j++) {
      var a = r.r[j][0], b = r.r[j][1];
      if (a <= now.mins && now.mins < b) isOpen = true;
      else if (a > now.mins && (later === null || a < later)) later = a;
    }
  }
  if (isOpen) return {st: 'open'};
  if (later !== null) return {st: 'opens', at: later};
  return {st: 'closed'};
}
var RULES = null;
function rulesOf(no){
  var C = window.KTB_ROUTE_CARDS;
  if (!C) return null;
  if (!RULES) {
    RULES = {};
    Object.keys(C.anchors).forEach(function(a){
      (C.anchors[a].nos || []).forEach(function(x){ RULES[x.no] = x; });
    });
  }
  return RULES[no] || null;
}
function stateBadge(st, now){
  if (!st) return '';
  if (st.st === 'open') return '<span class="ds-tl-st">● ' + esc(t('stOpen')) + '</span>';
  if (st.st === 'opens') {
    var m = Number(st.at) || 0, h = Math.floor(m / 60), mi = m % 60;
    return '<span class="ds-tl-st ds-tl-st--opens">' + esc(fill(t('stOpens'), {t: (h < 10 ? '0' : '') + h + ':' + (mi < 10 ? '0' : '') + mi})) + '</span>';
  }
  if (st.st === 'closed') return '<span class="ds-tl-st ds-tl-st--closed">' + esc(t('stClosed')) + '</span>';
  return '';
}
function areaCardHTML(a){
  var C = window.KTB_ROUTE_CARDS && window.KTB_ROUTE_CARDS.anchors[a.id];
  if (!C) return chipHTML(a);
  var on = S.sel.indexOf(a.id) > -1, now = seoulNow(), openN = 0, soloN = 0;
  (C.nos || []).forEach(function(x){
    if (x.solo) soloN++;
    if (stateOfRules(x, now).st === 'open') openN++;
  });
  var ph = C.img
    ? '<img src="' + esc(C.img) + '" alt="" width="260" height="195" loading="lazy" decoding="async">'
    : '<span class="ds-area-face">' + esc(nmShort(a.id)) + '</span>';
  return '<button type="button" class="ds-area" data-id="' + a.id + '" aria-pressed="' + (on ? 'true' : 'false') + '">' +
    '<span class="ds-area-media">' + ph +
    '<span class="ds-area-em" aria-hidden="true">' + a.em + '</span>' +
    '<span class="ds-area-ck" aria-hidden="true">✓</span></span>' +
    '<span class="ds-area-body"><span class="ds-area-name">' + esc(nmShort(a.id)) + '</span>' +
    '<span class="ds-area-badges">' +
    '<span class="ds-area-b">' + esc(fill(t('areaPlaces'), {n: C.n})) + '</span>' +
    (C.n ? '<span class="ds-area-b ds-area-b--open">' + esc(fill(t('areaOpen'), {n: openN})) + '</span>' : '') +
    (soloN ? '<span class="ds-area-b ds-area-b--solo">' + esc(fill(t('areaSolo'), {n: soloN})) + '</span>' : '') +
    '</span></span></button>';
}
"""


def main() -> int:
    s = PAGE.read_text(encoding="utf-8")
    orig = s

    def rep(old: str, new: str, count: int = 1) -> None:
        nonlocal s
        n = s.count(old)
        assert n == count, f"expected {count} of {old[:70]!r}, found {n}"
        s = s.replace(old, new)

    # 1 · the system sheet, and the area cards' data
    rep('<link rel="manifest" href="../../manifest.json">',
        '<link rel="manifest" href="../../manifest.json">\n'
        '<link rel="stylesheet" href="/assets/ktb-ds.css?v=20261215c">')

    # 2 · the page is a page in the system
    rep("<body>", '<body class="ds-page ds-tool ds-route">')

    # 3 · the one Primary, above everything
    rep('<main class="wrap">\n\n  <!-- KTB-DAYPLAN',
        '<main class="wrap">\n\n'
        '  <!-- KTB-SAVEDCTA · stage 2 (#112016 §2.5): once a heart is on a place, the\n'
        '       shortest way into a route is that heart list — so it is the one Primary\n'
        '       on this page, and it only appears when there is something saved. -->\n'
        '  <button type="button" class="ds-saved" id="savedCta" hidden>\n'
        "    <b id=\"savedCtaT\">Build today's route from your saved places</b>\n"
        '    <span id="savedCtaS">Grouped by area, nearest first.</span>\n'
        '  </button>\n\n'
        '  <!-- KTB-DAYPLAN')

    # 4 · the picker container: photo cards, not text chips
    rep('<div class="chips" id="chips"></div>', '<div class="ds-areas" id="chips"></div>')

    # 5 · the area cards (chips stay as the fallback when the data file is missing)
    rep("""    $('#chips').innerHTML = D.anchors.map(chipHTML).join('');""",
        """    var chipsBox = $('#chips');
    var hasCards = !!(window.KTB_ROUTE_CARDS && window.KTB_ROUTE_CARDS.anchors);
    if (chipsBox) chipsBox.className = hasCards ? 'ds-areas' : 'chips';
    chipsBox.innerHTML = D.anchors.map(hasCards ? areaCardHTML : chipHTML).join('');""")

    # 6 · the helpers
    rep("function paintPick(){", NEW_JS + "\nfunction paintPick(){")

    # 7 · the timeline's stop card: thumb · state · heart
    rep("""    var meta = r.pick ? rideSummary(r.pick) : t('start');
    if (free && free !== nm(r.id)) meta += ' · ' + free;   /* no name twice in one line */
    var open2 = S.open === idx;
    html += '<li><span class="dot" aria-hidden="true">' + (r.i + 1) + '</span><span class="bar" aria-hidden="true"></span>' +
      '<div class="card"><button type="button" class="head" data-i="' + idx + '" aria-expanded="' + (open2 ? 'true' : 'false') + '">' +
      '<span class="t"><b>' + esc(nm(r.id)) + '</b><small>' + esc(meta) + '</small></span>' +
      '<span class="chev" aria-hidden="true">▾</span></button>' +""",
        """    var meta = r.pick ? rideSummary(r.pick) : t('start');
    if (free && free !== nm(r.id)) meta += ' · ' + free;   /* no name twice in one line */
    var open2 = S.open === idx;
    /* stage 2: the stop is a shrunken Checked Card — the photo of the free place the
       stop leads with, its state in Seoul time, and the same heart the list uses */
    var thumb = (freeS && freeS.img) ? freeS.img : '';
    var stB = freeS ? stateBadge(stateOfRules(rulesOf(freeS.n), seoulNow())) : '';
    html += '<li><span class="dot" aria-hidden="true">' + (r.i + 1) + '</span><span class="bar" aria-hidden="true"></span>' +
      '<div class="card' + (freeS ? ' has-heart' : '') + '">' +
      '<button type="button" class="head" data-i="' + idx + '" aria-expanded="' + (open2 ? 'true' : 'false') + '">' +
      (thumb ? '<img class="ds-tl-thumb" src="' + esc(thumb) + '" alt="" width="58" height="72" loading="lazy" decoding="async">' : '') +
      '<span class="t"><b>' + esc(nm(r.id)) + '</b>' +
      (stB ? '<span class="ds-tl-row">' + stB + '</span>' : '') +
      '<small>' + esc(meta) + '</small></span>' +
      '<span class="chev" aria-hidden="true">▾</span></button>' +
      (freeS ? '<button type="button" class="ds-tl-heart" data-save-no="' + freeS.n + '" data-label="' +
        esc(spotName(freeS)) + '" aria-pressed="false" aria-label="' +
        esc(fill(t('tlSave'), {name: spotName(freeS)})) + '">' + HEART_SVG + '</button>' : '') +""")

    # 8 · the saved-places CTA repaints with every render, and fills on demand
    rep("""  $('#cnt').textContent = S.sel.length + '/5';""",
        """  paintSavedCta();
  $('#cnt').textContent = S.sel.length + '/5';""")

    rep("""$('#doneBtn').addEventListener('click',""",
        """$('#savedCta').addEventListener('click', function(){ useSaved(); });
$('#doneBtn').addEventListener('click',""")

    # 9 · the photos the timeline needs
    rep("""        return {n: s.no, en: s.en, cn: s.cn, zh: s.zh, ja: s.ja, kr: s.kr,
                lat: s.lat, lng: s.lng, naver: s.naver, rain: s.rain ? 1 : 0, cat: s.cat};""",
        """        return {n: s.no, en: s.en, cn: s.cn, zh: s.zh, ja: s.ja, kr: s.kr,
                lat: s.lat, lng: s.lng, naver: s.naver, rain: s.rain ? 1 : 0, cat: s.cat,
                img: s.photoUrl || ''};""")

    # 10 · the area-card data loads with the route data
    rep('<script src="route-data.js?v=20261214a"></script>',
        '<script src="route-data.js?v=20261214a"></script>\n'
        '<script src="route-cards.js?v=20261215a"></script>')

    # 11 · the hearts need the shared live half
    rep('<script src="/assets/ktb-tabbar.js?v=20261214a" defer></script>',
        '<script src="/assets/ktb-ds.js?v=20261215c" defer></script>\n'
        '<script src="/assets/ktb-tabbar.js?v=20261214a" defer></script>')

    # 12 · ?saved=1 — the door the place sheet opens
    rep("""function boot(){
  setLangButtons();
  paintAll();""",
        """function boot(){
  setLangButtons();
  paintAll();
  /* /hub/nearby/ 의 장소 상세에서 "동선에 추가"를 누르면 ?saved=1 로 들어온다:
     저장된 곳이 2개 이상이면 그 자리에서 동선을 만든다 */
  if (/[?&]saved=1(?:&|$)/.test(location.search)) { try { useSaved(); } catch (e) {} }""")

    # 13 · t() reads the stage-2 strings too
    rep("""function t(k){ return (T[lang] && T[lang][k] != null) ? T[lang][k] : (T.en[k] || ''); }""",
        """function t(k){
  if (T[lang] && T[lang][k] != null) return T[lang][k];
  if (EXTRA[lang] && EXTRA[lang][k] != null) return EXTRA[lang][k];
  if (EXTRA.en[k] != null) return EXTRA.en[k];
  return T.en[k] || '';
}""")

    # 14 · the strings themselves, and the static paint that applies them
    rep("var T = {",
        "/* stage 2 (#112016): the saved-places CTA, the area badges and the stop's state.\n"
        "   Kept beside T so the existing per-language copy stays as it was. */\n"
        + S.js_dict("EXTRA", {lg: EXTRA[lg] for lg in EXTRA}) + "\nvar T = {")

    rep("""    if (T[lang] && T[lang][k] != null) els[i].textContent = T[lang][k];""",
        """    if (t(k)) els[i].textContent = t(k);""")

    # 15 · the three blocks that stayed English at the bottom
    rep("""<section class="ktb-lead-inline"><h2>Free Korea trip checklist</h2><p>Get the free checklist by email — one page for the last days before you fly. One email, no spam, delete on request.</p><form class="ktb-lead" data-ktb-lead data-lang="en" data-source="day_route" data-form-url="https://docs.google.com/forms/d/e/1FAIpQLSc3NbemYvs4oG5bzvqFNlpZLbuSsyHwe9itAVM5fRjaI7xfAg/viewform">
<label class="ktb-lead-email"><span>Your email address</span><input type="email" name="email" required autocomplete="email" inputmode="email" placeholder="you@example.com"></label>
<label class="ktb-lead-consent"><input type="checkbox" name="consent" required><span>I agree Korea Travel Bible may store my email to send the checklist and occasional Korea travel tips. I can withdraw or ask for deletion any time. <a href="/privacy.html">Privacy policy</a></span></label>
<button type="submit">Email me the free checklist</button>
<p class="ktb-lead-note">Final step opens our secure Google Form to confirm — your email is only stored after you submit there.</p>
</form></section>""",
        """<section class="ktb-lead-inline"><h2 data-t="leadT">Free Korea trip checklist</h2><p data-t="leadP">Get the free checklist by email — one page for the last days before you fly. One email, no spam, delete on request.</p><form class="ktb-lead" data-ktb-lead data-lang="en" data-source="day_route" data-form-url="https://docs.google.com/forms/d/e/1FAIpQLSc3NbemYvs4oG5bzvqFNlpZLbuSsyHwe9itAVM5fRjaI7xfAg/viewform">
<label class="ktb-lead-email"><span data-t="leadL">Your email address</span><input type="email" name="email" required autocomplete="email" inputmode="email" placeholder="you@example.com"></label>
<label class="ktb-lead-consent"><input type="checkbox" name="consent" required><span><i data-t="leadConsent">I agree Korea Travel Bible may store my email to send the checklist and occasional Korea travel tips. I can withdraw or ask for deletion any time.</i> <a href="/privacy.html" data-t="leadPriv">Privacy policy</a></span></label>
<button type="submit" data-t="leadBtn">Email me the free checklist</button>
<p class="ktb-lead-note" data-t="leadNote">Final step opens our secure Google Form to confirm — your email is only stored after you submit there.</p>
</form></section>""")

    rep("""<a class="ktb-hb" data-ktb-placement="free-109" href="/hub/nearby/">
  <span class="ktb-hb-top">
    <span class="ktb-hb-txt">
      <span class="ktb-hb-k">109 places · 39 lines · all free</span>
      <b class="ktb-hb-t">Seoul, Busan, Jeju — every place open, no sign-up</b>
      <span class="ktb-hb-s">No pass · no account · the 109-pin map file (.kml) is free too</span>
    </span>
    <span class="ktb-hb-go">Open the 109 →</span>
  </span>
</a>""",
        """<a class="ktb-hb" data-ktb-placement="free-109" href="/hub/nearby/">
  <span class="ktb-hb-top">
    <span class="ktb-hb-txt">
      <span class="ktb-hb-k" data-t="hbK">109 places · 39 lines · all free</span>
      <b class="ktb-hb-t" data-t="hbT">Seoul, Busan, Jeju — every place open, no sign-up</b>
      <span class="ktb-hb-s" data-t="hbS">No pass · no account · the 109-pin map file (.kml) is free too</span>
    </span>
    <span class="ktb-hb-go" data-t="hbGo">Open the 109 →</span>
  </span>
</a>""")

    rep("""<footer class="ktb-legal">
  <nav aria-label="Site information"><a href="/privacy.html">Privacy Policy</a> · <a href="/terms.html">Terms</a> · <a href="/about.html">About</a> · <a href="/contact.html">Contact</a></nav>
  <p><b>Affiliate disclosure:</b> some booking links on this page (Klook, KKday, Trip.com, GetYourGuide, Creatrip, Rakuten Advertising) are affiliate links — if you book through one, we may earn a small commission and the price you pay stays the same. Digital guides are sold through Creem; all 109 places, the 39 Korean lines and the map file are free.</p>
  <p><b>No ad scripts:</b> this site carries no advertising network and writes no ad cookie — no page loads an ad script. It stays free through the affiliate links, each marked as sponsored where it appears. Details in the <a href="/privacy.html">Privacy Policy</a>.</p>
</footer>""",
        """<footer class="ktb-legal">
  <nav aria-label="Site information"><a href="/privacy.html" data-t="lfPriv">Privacy Policy</a> · <a href="/terms.html" data-t="lfTerms">Terms</a> · <a href="/about.html" data-t="lfAbout">About</a> · <a href="/contact.html" data-t="lfContact">Contact</a></nav>
  <p><b data-t="lfAffT">Affiliate disclosure:</b> <span data-t="lfAff">some booking links on this page (Klook, KKday, Trip.com, GetYourGuide, Creatrip, Rakuten Advertising) are affiliate links — if you book through one, we may earn a small commission and the price you pay stays the same. All 109 places, the 39 Korean lines and the map file are free.</span></p>
  <p><b data-t="lfAdsT">No ad scripts:</b> <span data-t="lfAds">this site carries no advertising network and writes no ad cookie — no page loads an ad script. It stays free through the affiliate links, each marked as sponsored where it appears. Details in the</span> <a href="/privacy.html" data-t="lfPrivL">Privacy Policy</a>.</p>
</footer>""")

    # 16 · the strings for those blocks
    rep("var META = {",
        S.js_dict("EXTRA2", {
            "en": {**S.HB["en"], **S.LEGAL["en"], **S.LEAD["en"]},
            "ja": {**S.HB["ja"], **S.LEGAL["ja"], **S.LEAD["ja"]},
            "tw": {**S.HB["tw"], **S.LEGAL["tw"], **S.LEAD["tw"]},
            "cn": {**S.HB["cn"], **S.LEGAL["cn"], **S.LEAD["cn"]},
            "es": {**S.HB["es"], **S.LEGAL["es"], **S.LEAD["es"]},
        }) + "\nvar META = {")

    # 16b · the N-day plan folds to one line, so the area cards own the first screen
    rep('''  <!-- KTB-DAYPLAN · 찜한 곳 → N일 동선 (#101076). 비어 있으면 스크립트가 채운다. -->
  <section id="ktbDayPlan" aria-label="My saved places, an N-day route"></section>''',
        '''  <!-- KTB-DAYPLAN · 찜한 곳 → N일 동선 (#101076). 비어 있으면 스크립트가 채운다.
       Stage 2 (#112016 §2.5): folded to one line. The saved-places Primary above is
       today's single-day route; this is the multi-day plan, and it opens by itself
       when the home's "Saved (N)" chip sends mode=saved. -->
  <details class="ds-planfold" id="dayPlanFold">
    <summary><span class="pf-em" aria-hidden="true">🗓️</span>
      <span class="pf-t"><b data-t="planFoldT">Plan several days from your saved places</b>
      <span data-t="planFoldS">1, 3 or 7 days — the saved places grouped by area, with the airport and your bed.</span></span>
    </summary>
    <section id="ktbDayPlan" aria-label="My saved places, an N-day route"></section>
  </details>''')

    # 16c · mode=saved opens that fold
    rep('''  if (/[?&]saved=1(?:&|$)/.test(location.search)) { try { useSaved(); } catch (e) {} }''',
        '''  if (/[?&]saved=1(?:&|$)/.test(location.search)) { try { useSaved(); } catch (e) {} }
  if (/[?&]mode=saved(?:&|$)/.test(location.search)) {
    var pf = $('#dayPlanFold'); if (pf) pf.open = true;
  }''')

    # 17 · t() reads those too — one lookup for both extra tables
    rep("""  if (T[lang] && T[lang][k] != null) return T[lang][k];
  if (EXTRA[lang] && EXTRA[lang][k] != null) return EXTRA[lang][k];
  if (EXTRA.en[k] != null) return EXTRA.en[k];
  return T.en[k] || '';""",
        """  if (T[lang] && T[lang][k] != null) return T[lang][k];
  if (EXTRA[lang] && EXTRA[lang][k] != null) return EXTRA[lang][k];
  if (EXTRA2[lang] && EXTRA2[lang][k] != null) return EXTRA2[lang][k];
  if (EXTRA.en[k] != null) return EXTRA.en[k];
  if (EXTRA2.en[k] != null) return EXTRA2.en[k];
  return T.en[k] || '';""")

    # 18 · the checklist form reports the language it was filled in
    rep("""  $('#fine').textContent = fill(t('note'), {date: D.spotsVerified || '2026-12-08'});""",
        """  var lf = document.querySelector('form[data-ktb-lead]');
  if (lf) lf.setAttribute('data-lang', lang);
  $('#fine').textContent = fill(t('note'), {date: D.spotsVerified || '2026-12-08'});""")

    # 19 · the checklist form, the house banner and the legal footer sit BELOW this
    # script in the document, so the first paint only met the markup above it — and
    # that is why those three blocks stayed English on the ja / tw / es screens.
    # Paint the strings once more when the document is complete.
    rep("""boot();
})();""",
        """boot();
/* the bottom of the page (checklist form · house banner · legal footer) is below
   this script, so the first paint met only the HTML above it; repaint once the
   document is complete (#112016, JQ retest 2026-12-15 §1) */
function repaintBottom(){
  try { paintStatic(); paintSavedCta(); } catch (e) {}
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', repaintBottom);
else repaintBottom();
})();""")

    PAGE.write_text(s, encoding="utf-8")
    print("patched", PAGE.relative_to(ROOT), len(s) - len(orig), "chars added")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
