# -*- coding: utf-8 -*-
"""Stage 2 (#112016 · 3_design_system.md §2.6) · /tools/order-card/

* the pitch-coral system, and the four situation buttons as the first screen
  (food · taxi · bus · pharmacy, with Olive Young as a wide fifth);
* the card itself stays white with charcoal type at 28 px — the biggest text on
  the site, because it is read from a step away at a counter;
* a heart on every phrase chip (ktb.order.favs.v1), the last-used lines pinned
  above the pickers (ktb.order.recent.v1), the allergy card one tap away, and the
  offline badge the FAQ already promised;
* /tools/order-card/?spot=N&name=… — the door the place sheet opens: the Korean
  name lands in the taxi field and the note says which place these lines are for;
* the house banner and the legal footer stop printing English on ja / tw / es,
  and the Spanish body is complete (JQ retest 2026-12-15, items 1–2).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import strings_stage2 as S  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
PAGE = ROOT / "tools" / "order-card" / "index.html"

ORDER = {
    "en": {
        "sitFoodS": "order · allergy", "sitTaxiS": "address · stop here",
        "sitBusS": "does this bus go…", "sitPharmS": "a symptom, at the counter",
        "sitShopS": "products · tax refund",
        "favT": "Your saved lines", "recT": "Used a moment ago",
        "allergyB": "Allergy card", "allergyS": "One tap · show it before you order",
        "offB": "Works offline once loaded", "favAdd": "Save this line",
        "spotN": "{name} — this is the line to show here.",
    },
    "ja": {
        "sitFoodS": "注文・アレルギー", "sitTaxiS": "住所・ここで停車",
        "sitBusS": "このバスは…", "sitPharmS": "症状をカウンターで", "sitShopS": "商品・免税",
        "favT": "保存したフレーズ", "recT": "最近使ったフレーズ",
        "allergyB": "アレルギーカード", "allergyS": "1タップ・注文前に見せる",
        "offB": "一度開けばオフラインでも使えます", "favAdd": "このフレーズを保存",
        "spotN": "{name} — ここで見せるフレーズです。",
    },
    "tw": {
        "sitFoodS": "點餐・過敏", "sitTaxiS": "地址・在這裡停",
        "sitBusS": "這班車到…嗎", "sitPharmS": "症狀・櫃檯", "sitShopS": "商品・退稅",
        "favT": "收藏的句子", "recT": "最近使用",
        "allergyB": "過敏卡", "allergyS": "1 鍵・點餐前先給對方看",
        "offB": "開過一次就能離線使用", "favAdd": "收藏這句",
        "spotN": "{name} — 在這裡要給對方看的句子。",
    },
    "cn": {
        "sitFoodS": "点餐・过敏", "sitTaxiS": "地址・在这里停",
        "sitBusS": "这趟车到…吗", "sitPharmS": "症状・柜台", "sitShopS": "商品・退税",
        "favT": "收藏的句子", "recT": "最近使用",
        "allergyB": "过敏卡", "allergyS": "1 键・点餐前先给对方看",
        "offB": "打开过一次就能离线使用", "favAdd": "收藏这句",
        "spotN": "{name} — 在这里要给对方看的句子。",
    },
    "es": {
        "sitFoodS": "pedir · alergia", "sitTaxiS": "dirección · pare aquí",
        "sitBusS": "¿este bus va a…?", "sitPharmS": "un síntoma, en el mostrador",
        "sitShopS": "productos · devolución de IVA",
        "favT": "Tus frases guardadas", "recT": "Usadas hace poco",
        "allergyB": "Tarjeta de alergia", "allergyS": "Un toque · enséñala antes de pedir",
        "offB": "Funciona sin conexión una vez cargada", "favAdd": "Guardar esta frase",
        "spotN": "{name} — estas son las frases que se enseñan aquí.",
    },
}

HEART = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 20.3c-.3 0-.58-.1-.8-.3'
         'C7.2 16.7 3.4 13.5 3.4 9.7c0-2.6 2-4.6 4.5-4.6 1.4 0 2.8.7 3.7 1.9 1.1-1.2 2.4-1.9 3.8-1.9 '
         '2.5 0 4.5 2 4.5 4.6 0 3.8-3.8 7-7.8 10.3-.22.2-.5.3-.8.3z"/></svg>')

SITS = """<div class="tabwrap">
  <nav class="ds-sits" id="tabs" role="tablist" aria-label="Card type">
    <button type="button" role="tab" class="ds-sit" id="tab-food" data-tab="food" aria-selected="true" aria-controls="panel-food"><em aria-hidden="true">🍜</em><b data-i18n="tabFood">Food</b><small data-i18n="sitFoodS">order · allergy</small></button>
    <button type="button" role="tab" class="ds-sit" id="tab-taxi" data-tab="taxi" aria-selected="false" aria-controls="panel-taxi"><em aria-hidden="true">🚕</em><b data-i18n="tabTaxi">Taxi</b><small data-i18n="sitTaxiS">address · stop here</small></button>
    <button type="button" role="tab" class="ds-sit" id="tab-bus" data-tab="bus" aria-selected="false" aria-controls="panel-bus"><em aria-hidden="true">🚌</em><b data-i18n="tabBus">Bus</b><small data-i18n="sitBusS">does this bus go…</small></button>
    <button type="button" role="tab" class="ds-sit" id="tab-pharm" data-tab="pharm" aria-selected="false" aria-controls="panel-pharm"><em aria-hidden="true">💊</em><b data-i18n="tabPharm">Pharmacy</b><small data-i18n="sitPharmS">a symptom, at the counter</small></button>
    <button type="button" role="tab" class="ds-sit ds-sit--wide" id="tab-shop" data-tab="shop" aria-selected="false" aria-controls="panel-shop"><em aria-hidden="true">🛍️</em><b data-i18n="tabShop">Olive Young</b><small data-i18n="sitShopS">products · tax refund</small></button>
  </nav>
</div>"""

QUICK = """<div class="ds-quick" id="quickFav" hidden>
    <p class="ds-quick-h" data-i18n="favT">Your saved lines</p>
    <div class="ds-railp" id="quickFavRail"></div>
  </div>
  <div class="ds-quick" id="quickRecent" hidden>
    <p class="ds-quick-h" data-i18n="recT">Used a moment ago</p>
    <div class="ds-railp" id="quickRecentRail"></div>
  </div>
  <button type="button" class="ds-allergy" id="allergyBtn">
    <em aria-hidden="true">⚠️</em>
    <span><b data-i18n="allergyB">Allergy card</b><small data-i18n="allergyS">One tap · show it before you order</small></span>
    <i aria-hidden="true">→</i>
  </button>
  <p class="ds-spotnote" id="spotNote" hidden></p>
"""

NEW_JS = "var HEART_SVG = '" + HEART + "';\n" + r"""
/* ---- stage 2 (#112016 §2.6): saved lines, recent lines, the allergy door ---- */
var KFAV = "ktb.order.favs.v1", KREC = "ktb.order.recent.v1";
function store(k){
  try { var a = JSON.parse(localStorage.getItem(k) || "[]"); return Array.isArray(a) ? a : []; } catch (e) { return []; }
}
function storeSet(k, v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
function isFav(id){ return store(KFAV).indexOf(id) > -1; }
function toggleFavPhrase(id){
  var a = store(KFAV), i = a.indexOf(id);
  if (i > -1) a.splice(i, 1); else a.push(id);
  storeSet(KFAV, a);
  paintFavChips();
  paintQuick();
}
function markUsed(id){
  var a = store(KREC).filter(function(x){ return x !== id; });
  a.unshift(id);
  storeSet(KREC, a.slice(0, 8));
  paintQuick();
}
function paintFavChips(){
  document.querySelectorAll(".ds-favchip").forEach(function(h){
    var on = isFav(h.getAttribute("data-fav-id"));
    h.setAttribute("aria-pressed", on ? "true" : "false");
  });
}
function railHTML(ids){
  var out = "";
  ids.forEach(function(id){
    var p = byId(id);
    if (!p) return;
    out += '<button type="button" class="chip" data-rail="' + p.id + '">' + esc(p.ko) + "</button>";
  });
  return out;
}
function paintQuick(){
  var fv = store(KFAV).filter(byId), rc = store(KREC).filter(byId);
  var fb = document.getElementById("quickFav"), rb = document.getElementById("quickRecent");
  if (fb) { fb.hidden = !fv.length; var fr = document.getElementById("quickFavRail"); if (fr) fr.innerHTML = railHTML(fv); }
  if (rb) { rb.hidden = !rc.length; var rr = document.getElementById("quickRecentRail"); if (rr) rr.innerHTML = railHTML(rc); }
}
/* a saved or recent line taps straight into its own tab and onto the card */
function pickPhrase(id){
  var p = byId(id);
  if (!p) return;
  var tb = TAB_OF[p.g] || "food";
  if (tb !== tab) setTab(tb, {});
  sel[p.id] = true;
  var b = document.querySelector('.chip[data-id="' + p.id + '"]');
  if (b) b.setAttribute("aria-pressed", "true");
  ga("order_card_select", {item_id: p.id, group: p.g, tab: tb, picked: true, from: "rail"});
  render();
  var card = document.querySelector("main .card");
  if (card) { try { card.scrollIntoView({block: "start", behavior: "smooth"}); } catch (e) {} }
}
/* the allergy card, one tap from anywhere on the page */
function openAllergy(){
  if (tab !== "food") setTab("food", {});
  var head = document.querySelector("h2.hot");
  if (!head) return;
  try { head.scrollIntoView({block: "center", behavior: "smooth"}); } catch (e) {}
  head.setAttribute("data-hit", "1");
  setTimeout(function(){ head.removeAttribute("data-hit"); }, 2200);
  var first = document.querySelector("#g-allergy .chip");
  if (first) { try { first.focus({preventScroll: true}); } catch (e) {} }
}
/* ?spot=N&name=… — the place sheet's "order card" action */
function spotDeepLink(){
  try {
    var q = new URLSearchParams(location.search);
    var no = parseInt(q.get("spot") || "", 10);
    var nm = q.get("name") || "";
    var tb = q.get("tab") || "";
    if (!no && !nm) return;
    if (tb && TABS.indexOf(tb) > -1 && tb !== tab) setTab(tb, {});
    if (nm && destEl) destEl.value = nm;
    var note = document.getElementById("spotNote");
    function show(label){
      if (!note || !label) return;
      note.hidden = false;
      note.innerHTML = "📍 <b>" + esc(label) + "</b> " + esc(t("spotN").replace("{name}", "").trim());
      render();
    }
    if (nm) { show(nm); return; }
    fetch("/hub/data/spots.json")
      .then(function(r){ return r.json(); })
      .then(function(d){
        var s = (d.spots || []).filter(function(x){ return x.no === no; })[0];
        if (!s) return;
        var kr = s.kr || "";
        if (kr && destEl && !destEl.value) destEl.value = kr;
        show(kr || nm);
        paintQuick();
      })
      .catch(function(){});
  } catch (e) {}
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

    # 1 · the system sheet
    rep('<link rel="manifest" href="../../manifest.json">',
        '<link rel="manifest" href="../../manifest.json">\n'
        '<link rel="stylesheet" href="/assets/ktb-ds.css?v=20261215c">')

    # 2 · body
    rep("<body>", '<body class="ds-page ds-tool ds-cards">')

    # 3 · the offline badge, under the lede
    rep("""    <p data-i18n="sub">Tap what you need and hold up the phone. The Korean line is large enough for the driver, the pharmacist or the counter to read from a step away.</p>""",
        """    <p data-i18n="sub">Tap what you need and hold up the phone. The Korean line is large enough for the driver, the pharmacist or the counter to read from a step away.</p>
    <p class="ds-off"><span aria-hidden="true">✓</span> <span data-i18n="offB">Works offline once loaded</span></p>""")

    # 4 · the four situation buttons replace the five small tabs
    rep("""<div class="tabwrap">
  <nav class="tabs wrap" id="tabs" role="tablist" aria-label="Card type">
    <button type="button" role="tab" id="tab-food" data-tab="food" aria-selected="true" aria-controls="panel-food" data-i18n="tabFood">Food</button>
    <button type="button" role="tab" id="tab-taxi" data-tab="taxi" aria-selected="false" aria-controls="panel-taxi" data-i18n="tabTaxi">Taxi</button>
    <button type="button" role="tab" id="tab-bus" data-tab="bus" aria-selected="false" aria-controls="panel-bus" data-i18n="tabBus">Bus</button>
    <button type="button" role="tab" id="tab-pharm" data-tab="pharm" aria-selected="false" aria-controls="panel-pharm" data-i18n="tabPharm">Pharmacy</button>
    <button type="button" role="tab" id="tab-shop" data-tab="shop" aria-selected="false" aria-controls="panel-shop" data-i18n="tabShop">Olive Young</button>
  </nav>
</div>""", SITS)

    # 5 · the allergy door and the saved/recent rows, pinned above the buttons
    rep("""<div class="tabwrap">
  <nav class="ds-sits" id="tabs" role="tablist" aria-label="Card type">""",
        '<div class="wrap">' + QUICK + '</div>\n' + """<div class="tabwrap">
  <nav class="ds-sits" id="tabs" role="tablist" aria-label="Card type">""")

    # 6 · the helpers
    rep("function buildChips(){", NEW_JS + "\nfunction buildChips(){")

    # 7 · a heart inside every phrase chip (the chip stays a button, the heart is its sibling)
    rep("""    b.addEventListener("click",function(){
      if(!sel[p.id]&&SINGLE[p.g]){
        var sibs=document.getElementById(GROUPS[p.g]).children;
        for(var si=0;si<sibs.length;si++){
          var sid=sibs[si].getAttribute("data-id");
          if(sid!==p.id&&sel[sid]){delete sel[sid];sibs[si].setAttribute("aria-pressed","false");}
        }
      }""",
        """    b.addEventListener("click",function(){
      if(!sel[p.id]&&SINGLE[p.g]){
        var sibs=[].map.call(document.getElementById(GROUPS[p.g]).querySelectorAll(".chip"),
                             function(c){ return c; });
        for(var si=0;si<sibs.length;si++){
          var sid=sibs[si].getAttribute("data-id");
          if(sid!==p.id&&sel[sid]){delete sel[sid];sibs[si].setAttribute("aria-pressed","false");}
        }
      }""")

    rep("""    host.appendChild(b);
  });
}""",
        """    var wrap=document.createElement("div");
    wrap.className="ds-pick";
    var hb=document.createElement("button");
    hb.type="button";hb.className="ds-favchip";
    hb.setAttribute("data-fav-id",p.id);
    hb.setAttribute("aria-pressed",isFav(p.id)?"true":"false");
    hb.setAttribute("aria-label",t("favAdd"));
    hb.innerHTML=HEART_SVG;
    hb.addEventListener("click",function(e){
      e.preventDefault();e.stopPropagation();
      toggleFavPhrase(p.id);markUsed(p.id);
    });
    wrap.appendChild(b);wrap.appendChild(hb);
    host.appendChild(wrap);
  });
}""")

    # 8 · a copied or spoken line counts as used, and sits at the top next time
    rep("""function copyText(txt){
  if(navigator.clipboard&&navigator.clipboard.writeText){
    navigator.clipboard.writeText(txt).then(function(){flash(btnCopy,"✓");},function(){legacyCopy(txt);});""",
        """function copyText(txt){
  if(navigator.clipboard&&navigator.clipboard.writeText){
    navigator.clipboard.writeText(txt).then(function(){flash(btnCopy,"✓");},function(){legacyCopy(txt);});
    markUsedList();""")

    rep("""function legacyCopy(txt){""",
        """function markUsedList(){
  var l=selectedList();if(!l.length)return;
  l.forEach(function(p){markUsed(p.id);});
}
function legacyCopy(txt){""")

    # 10 · wiring, appended before the boot call
    rep("""function paintI18n(){""",
        """function wireStage2(){
  var ab=document.getElementById("allergyBtn");
  if(ab)ab.addEventListener("click",openAllergy);
  ["quickFavRail","quickRecentRail"].forEach(function(id){
    var box=document.getElementById(id);
    if(!box)return;
    box.addEventListener("click",function(e){
      var b=e.target.closest("button[data-rail]");
      if(!b)return;
      pickPhrase(b.getAttribute("data-rail"));
    });
  });
}
function paintI18n(){""")

    rep("""  syncTabs();
  exitLinks();
}""",
        """  syncTabs();
  exitLinks();
  paintQuick();
  paintFavChips();
}""")

    # 11 · the stage-2 strings (data-i18n falls back to them)
    rep("var T={",
        "/* stage 2 (#112016): the situation buttons, the saved/recent rows, the allergy\n"
        "   door and the offline badge. Kept apart from T so the existing copy stays. */\n"
        + S.js_dict("EXTRA3", ORDER) + "\nvar T = {")

    rep("""  var els=document.querySelectorAll("[data-i18n]");
  for(var i=0;i<els.length;i++){
    var k=els[i].getAttribute("data-i18n");
    if(T[lang]&&T[lang][k]!=null)els[i].textContent=T[lang][k];
  }""",
        """  var els=document.querySelectorAll("[data-i18n]");
  for(var i=0;i<els.length;i++){
    var k=els[i].getAttribute("data-i18n");
    if(T[lang]&&T[lang][k]!=null)els[i].textContent=T[lang][k];
    else if(EXTRA3[lang]&&EXTRA3[lang][k]!=null)els[i].textContent=EXTRA3[lang][k];
    else if(EXTRA3.en[k]!=null)els[i].textContent=EXTRA3.en[k];
  }""")

    # 12 · t() reads the stage-2 strings too
    rep("""function t(k){return (T[lang]&&T[lang][k])||T.en[k]||"";}""",
        """function t(k){
  if (T[lang] && T[lang][k]) return T[lang][k];
  if (EXTRA3[lang] && EXTRA3[lang][k]) return EXTRA3[lang][k];
  if (EXTRA4[lang] && EXTRA4[lang][k]) return EXTRA4[lang][k];
  if (EXTRA3.en[k]) return EXTRA3.en[k];
  if (EXTRA4.en[k]) return EXTRA4.en[k];
  return T.en[k] || "";
}""")

    # 13 · after the tab is chosen from the URL: the rails, the hearts, a ?spot= link
    rep("""(function(){
  var hp=(location.hash||"").replace("#","");
  var qp=(location.search.match(/[?&]tab=(food|taxi|bus|pharm|shop)\\b/)||[])[1];
  setTab(TABS.indexOf(hp)>-1?hp:(qp||"food"));
})();""",
        """(function(){
  var hp=(location.hash||"").replace("#","");
  var qp=(location.search.match(/[?&]tab=(food|taxi|bus|pharm|shop)\\b/)||[])[1];
  setTab(TABS.indexOf(hp)>-1?hp:(qp||"food"));
})();
paintQuick();
paintFavChips();
wireStage2();
spotDeepLink();""")

    # 14 · the banner and the legal footer, per language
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
      <span class="ktb-hb-k" data-i18n="hbK">109 places · 39 lines · all free</span>
      <b class="ktb-hb-t" data-i18n="hbT">Seoul, Busan, Jeju — every place open, no sign-up</b>
      <span class="ktb-hb-s" data-i18n="hbS">No pass · no account · the 109-pin map file (.kml) is free too</span>
    </span>
    <span class="ktb-hb-go" data-i18n="hbGo">Open the 109 →</span>
  </span>
</a>""")

    rep("""<footer class="ktb-legal">
  <nav aria-label="Site information"><a href="/privacy.html">Privacy Policy</a> · <a href="/terms.html">Terms</a> · <a href="/about.html">About</a> · <a href="/contact.html">Contact</a></nav>
  <p><b>Affiliate disclosure:</b> some booking links on this page (Klook, KKday, Trip.com, GetYourGuide, Creatrip, Rakuten Advertising) are affiliate links — if you book through one, we may earn a small commission and the price you pay stays the same. Digital guides are sold through Creem; all 109 places, the 39 Korean lines and the map file are free.</p>
  <p><b>No ad scripts:</b> this site carries no advertising network and writes no ad cookie — no page loads an ad script. It stays free through the affiliate links, each marked as sponsored where it appears. Details in the <a href="/privacy.html">Privacy Policy</a>.</p>
</footer>""",
        """<footer class="ktb-legal">
  <nav aria-label="Site information"><a href="/privacy.html" data-i18n="lfPriv">Privacy Policy</a> · <a href="/terms.html" data-i18n="lfTerms">Terms</a> · <a href="/about.html" data-i18n="lfAbout">About</a> · <a href="/contact.html" data-i18n="lfContact">Contact</a></nav>
  <p><b data-i18n="lfAffT">Affiliate disclosure:</b> <span data-i18n="lfAff">some booking links on this page (Klook, KKday, Trip.com, GetYourGuide, Creatrip, Rakuten Advertising) are affiliate links — if you book through one, we may earn a small commission and the price you pay stays the same. All 109 places, the 39 Korean lines and the map file are free.</span></p>
  <p><b data-i18n="lfAdsT">No ad scripts:</b> <span data-i18n="lfAds">this site carries no advertising network and writes no ad cookie — no page loads an ad script. It stays free through the affiliate links, each marked as sponsored where it appears. Details in the</span> <a href="/privacy.html" data-i18n="lfPrivL">Privacy Policy</a>.</p>
</footer>""")

    # 15 · those strings
    rep("var META={",
        S.js_dict("EXTRA4", {
            "en": {**S.HB["en"], **S.LEGAL["en"]},
            "ja": {**S.HB["ja"], **S.LEGAL["ja"]},
            "tw": {**S.HB["tw"], **S.LEGAL["tw"]},
            "cn": {**S.HB["cn"], **S.LEGAL["cn"]},
            "es": {**S.HB["es"], **S.LEGAL["es"]},
        }) + "\nvar META = {")

    rep("""    else if(EXTRA3[lang]&&EXTRA3[lang][k]!=null)els[i].textContent=EXTRA3[lang][k];
    else if(EXTRA3.en[k]!=null)els[i].textContent=EXTRA3.en[k];""",
        """    else if(EXTRA3[lang]&&EXTRA3[lang][k]!=null)els[i].textContent=EXTRA3[lang][k];
    else if(EXTRA4[lang]&&EXTRA4[lang][k]!=null)els[i].textContent=EXTRA4[lang][k];
    else if(EXTRA3.en[k]!=null)els[i].textContent=EXTRA3.en[k];
    else if(EXTRA4.en[k]!=null)els[i].textContent=EXTRA4.en[k];""")

    # 16 · the house banner and the legal footer sit BELOW this script, so the first
    # paint met only the HTML above it — the reason those blocks stayed English on the
    # ja / tw / es screens (JQ retest 2026-12-15 §1). Repaint when the document is done.
    rep("""})();

paintI18n();
buildChips();""",
        """})();

paintI18n();
buildChips();
/* the bottom of the page (house banner · legal footer) is below this script, so the
   first paint met only the HTML above it; paint those strings once it is complete */
function repaintBottom(){
  try { paintI18n(); paintQuick(); paintFavChips(); } catch (e) {}
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', repaintBottom);
else repaintBottom();""")

    PAGE.write_text(s, encoding="utf-8")
    print("patched", PAGE.relative_to(ROOT), len(s) - len(orig), "chars added")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
