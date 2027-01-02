#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds /tools/locker-fit/ (five languages in one page) and the script-free
Simplified Chinese mirror /cn/locker-fit/.

    python3 scripts/build_locker_fit.py

English is written into the HTML so the page says something without JavaScript;
the ja/tw/cn/es editions are swapped in by the page script from the same copy
table, the way /tools/night-arrival/ does it.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from locker_data import (  # noqa: E402
    LOCKERS, FEES, BASE_HOURS, STEP_MIN, CAP_HOURS, TL_BASE_HOURS, INCHES,
    TLUGGAGE, TL_EXTRA, STATIONS,
    fits, judge, smallest, blocked_by, fee, tl_size_for_inch,
    tl_size_for_length, tl_fee, verdict_code, won,
)
from locker_text_en import TEXT as EN  # noqa: E402
from locker_text_ja_tw_cn_es import TEXT as OTHER  # noqa: E402
import cn_tool_schema  # noqa: E402  (GEO-First P0 #2: zh-Hans JSON-LD)

T = {"en": EN["en"]}
T.update(OTHER)
LANGS = ["en", "ja", "tw", "cn", "es"]
STATION_KEYS = ["st1", "st2", "st3", "st4", "st5", "st6"]


def money(n, lang):
    """2,000 for most languages; Spanish writes the thousands point: 2.000."""
    txt = format(n, ",d")
    return "\u20a9" + (txt.replace(",", ".") if lang == "es" else txt)


def cap_note(lang):
    """The 1-day cap line (12-24 h) with the figures from FEES."""
    d = {"csw": money(FEES["S"]["cap_weekday"], lang), "cse": money(FEES["S"]["cap_weekend"], lang),
         "cmw": money(FEES["M"]["cap_weekday"], lang), "cme": money(FEES["M"]["cap_weekend"], lang),
         "clw": money(FEES["L"]["cap_weekday"], lang), "cle": money(FEES["L"]["cap_weekend"], lang)}
    return T[lang]["cap_note"].format(**d)


def inch_rows():
    """(inch, h, w, d, verdict code) for the static table"""
    rows = []
    for inch, h, w, d in INCHES:
        code, how, tight = smallest((w, d, h))
        rows.append((inch, h, w, d, verdict_code(code, tight, h)))
    return rows


# ---------------------------------------------------------------------------
# static English body
# ---------------------------------------------------------------------------
def body_en():
    t = T["en"]
    P = []
    P.append('<section class="panel" id="answer">')
    P.append('<h2 data-k="sum_h">%s</h2>' % t["sum_h"])
    P.append('<div class="bands">')
    for i in (1, 2, 3):
        P.append('<div class="band b%d"><div class="bt" data-k="s%dt">%s</div>'
                 '<p data-k="s%db">%s</p></div>' % (i, i, t["s%dt" % i], i, t["s%db" % i]))
    P.append('<p class="jump"><a href="#calc" data-k="calc_h">%s</a></p>' % t["calc_h"])
    P.append("</div></section>")

    # the three boxes and their prices
    P.append('<section class="panel" id="table">')
    P.append('<h2 data-k="tab_h">%s</h2>' % t["tab_h"])
    P.append('<table class="mt"><thead><tr><th data-k="th_size">%s</th><th data-k="th_dim">%s</th>'
             '<th data-k="th_wd">%s</th><th data-k="th_we">%s</th><th data-k="th_add">%s</th></tr></thead><tbody>'
             % (t["th_size"], t["th_dim"], t["th_wd"], t["th_we"], t["th_add"]))
    for code, w, d, h in LOCKERS:
        f = FEES[code]
        P.append('<tr><td><b>%s</b></td><td class="dim">%d × %d × %d cm</td>'
                 '<td>%s</td><td>%s</td><td>+%s</td></tr>'
                 % (code, w, d, h, won(f["weekday"]), won(f["weekend"]), won(f["extra"])))
    P.append("</tbody></table>")
    P.append('<p class="note" data-k="tab_note">%s</p>' % t["tab_note"])
    P.append('<p class="note" data-k="cap_note">%s</p>' % cap_note("en"))
    P.append('<div class="tip"><b data-k="dims_note">%s</b></div>' % t["dims_note"])
    P.append("</section>")

    # by suitcase size
    P.append('<section class="panel" id="inch">')
    P.append('<h2 data-k="inch_h">%s</h2><p class="lead" data-k="inch_note">%s</p>'
             % (t["inch_h"], t["inch_note"]))
    P.append('<table class="mt"><thead><tr><th data-k="th_inch">%s</th><th data-k="th_case">%s</th>'
             '<th data-k="th_verdict">%s</th></tr></thead><tbody>' % (t["th_inch"], t["th_case"], t["th_verdict"]))
    for inch, h, w, d, vc in inch_rows():
        P.append('<tr><td><b>%d″</b></td><td class="dim">%d × %d × %d cm</td>'
                 '<td class="v-%s" data-k="v%d">%s</td></tr>' % (inch, h, w, d, vc, inch, t["v%d" % inch]))
    P.append("</tbody></table></section>")

    # the checker
    P.append('<section class="panel calc" id="calc">')
    P.append('<h2 data-k="calc_h">%s</h2><p class="lead" data-k="calc_note">%s</p>'
             % (t["calc_h"], t["calc_note"]))
    P.append('<span class="lbl" data-k="l_preset">%s</span>' % t["l_preset"])
    P.append('<div class="chips" id="presets" role="group">')
    for inch, h, w, d in INCHES:
        P.append('<button type="button" data-inch="%d" data-h="%d" data-w="%d" data-d="%d">%d″</button>'
                 % (inch, h, w, d, inch))
    P.append("</div>")
    P.append('<div class="three">')
    P.append('<div><label class="lbl" for="w" data-k="l_w">%s</label>'
             '<input id="w" type="number" inputmode="numeric" min="10" max="120" value="42"></div>' % t["l_w"])
    P.append('<div><label class="lbl" for="d" data-k="l_d">%s</label>'
             '<input id="d" type="number" inputmode="numeric" min="5" max="70" value="27"></div>' % t["l_d"])
    P.append('<div><label class="lbl" for="h" data-k="l_h">%s</label>'
             '<input id="h" type="number" inputmode="numeric" min="20" max="120" value="65"></div>' % t["l_h"])
    P.append("</div>")
    P.append('<span class="lbl" data-k="l_when">%s</span>' % t["l_when"])
    P.append('<div class="seg" id="when" role="group">'
             '<button type="button" data-we="0" aria-pressed="true" data-k="wd_weekday">%s</button>'
             '<button type="button" data-we="1" aria-pressed="false" data-k="wd_weekend">%s</button></div>'
             % (t["wd_weekday"], t["wd_weekend"]))
    P.append('<div class="pair">')
    P.append('<div><label class="lbl" for="hours" data-k="l_hours">%s</label>' % t["l_hours"])
    P.append('<select id="hours">')
    for hv in (3, 4, 5, 6, 8, 12, 24):
        P.append('<option value="%d"%s data-k="h%d">%s</option>'
                 % (hv, " selected" if hv == BASE_HOURS else "", hv, t["h%d" % hv]))
    P.append("</select></div>")
    P.append('<div><label class="lbl" for="mins" data-k="l_mins">%s</label>' % t["l_mins"])
    P.append('<select id="mins">')
    for mv in (0, 10, 20, 30, 40, 50):
        P.append('<option value="%d"%s data-k="m%d">%s</option>'
                 % (mv, " selected" if mv == 0 else "", mv, t["m%d" % mv]))
    P.append("</select></div>")
    P.append("</div>")
    P.append('<div class="out" id="out" aria-live="polite"></div>')
    P.append('<!-- KTB-TOOLCTA (2026-12-13, Jije audit §3): the tool had no pass link at all.\n     The three tiers that used to live here opened a Creem checkout; since 2026-12-14\n     the slot is a free card (assets/ktb-tool-pass-cta.js). -->\n<section id="ktbToolCta" data-ktb-cta="locker-fit" hidden></section>')
    P.append("</section>")

    # staffed counter
    P.append('<section class="panel" id="counter">')
    P.append('<h2 data-k="tl_h">%s</h2><p class="lead" data-k="tl_note">%s</p>' % (t["tl_h"], t["tl_note"]))
    P.append('<table class="mt"><thead><tr><th data-k="tl_th_size">%s</th><th data-k="tl_th_inch">%s</th>'
             '<th data-k="tl_th_wd">%s</th><th data-k="tl_th_we">%s</th><th data-k="tl_th_add">%s</th></tr></thead><tbody>'
             % (t["tl_th_size"], t["tl_th_inch"], t["tl_th_wd"], t["tl_th_we"], t["tl_th_add"]))
    for code, inch, wd, we in TLUGGAGE:
        P.append('<tr><td><b>%s</b></td><td>%s in</td><td>%s</td><td>%s</td><td>+%s</td></tr>'
                 % (code, inch, won(wd), won(we), won(TL_EXTRA)))
    P.append("</tbody></table>")
    P.append('<p class="note" data-k="tl_fee_note">%s</p>' % t["tl_fee_note"])
    P.append('<h3 data-k="tl_loc_h">%s</h3><ul class="bul small">' % t["tl_loc_h"])
    for i in range(1, 7):
        P.append('<li data-k="loc%d">%s</li>' % (i, t["loc%d" % i]))
    P.append("</ul>")
    P.append('<p class="note" data-k="tl_loc_note">%s</p>' % t["tl_loc_note"])
    P.append("</section>")

    # stations
    P.append('<section class="panel" id="stations">')
    P.append('<h2 data-k="st_h">%s</h2><p class="lead" data-k="st_note">%s</p>' % (t["st_h"], t["st_note"]))
    P.append('<table class="mt"><thead><tr><th data-k="th_st">%s</th><th data-k="th_banks">%s</th>'
             '<th data-k="th_large">%s</th><th data-k="th_where">%s</th></tr></thead><tbody>'
             % (t["th_st"], t["th_banks"], t["th_large"], t["th_where"]))
    for (name, banks, large), key in zip(STATIONS, STATION_KEYS):
        P.append('<tr><td><b>%s</b></td><td>%d</td><td>%d</td>'
                 '<td data-k="%s">%s</td></tr>' % (name, banks, large, key, t[key]))
    P.append("</tbody></table></section>")

    # checklist
    P.append('<section class="panel" id="checklist">')
    P.append('<h2 data-k="chk_h">%s</h2><div class="chk">' % t["chk_h"])
    for i in range(1, 7):
        P.append('<div class="ci"><div class="cn">%d</div><div><b data-k="chk%dt">%s</b>'
                 '<p data-k="chk%db">%s</p></div></div>'
                 % (i, i, t["chk%dt" % i], i, t["chk%db" % i]))
    P.append("</div></section>")

    # affiliate CTA
    P.append('<section class="panel gap" id="gap">')
    P.append('<div class="cta"><div class="lab" data-k="cta_label">%s</div>'
             '<a class="cta-a" href="https://radicalstorage.tp.st/t9WlSEgQ" target="_blank" '
             'rel="noopener sponsored" data-ktb-partner="radical-storage">'
             '<b data-k="cta_title">%s</b><span data-k="cta_sub">%s</span></a>'
             '<p data-k="cta_note">%s</p></div>'
             % (t["cta_label"], t["cta_title"], t["cta_sub"], t["cta_note"]))
    P.append("</section>")

    # faq
    P.append('<section class="panel" id="faq">')
    P.append('<h2 data-k="faq_h">%s</h2>' % t["faq_h"])
    for i in range(1, 6):
        P.append('<details><summary data-k="q%d">%s</summary><p data-k="a%d">%s</p></details>'
                 % (i, t["q%d" % i], i, t["a%d" % i]))
    P.append("</section>")

    # sources
    P.append('<section class="panel" id="sources">')
    P.append('<h2 data-k="src_h">%s</h2><ul class="bul small">' % t["src_h"])
    for i in range(1, 7):
        P.append('<li data-k="src%d">%s</li>' % (i, t["src%d" % i]))
    P.append('</ul><p class="note" data-k="src_note">%s</p></section>' % t["src_note"])

    # related
    P.append('<section class="panel" id="related">')
    P.append('<h2 data-k="rel_h">%s</h2><div class="rel">' % t["rel_h"])
    P.append('<a href="/tools/airport-transfer/" data-k="rel1">%s</a>' % t["rel1"])
    P.append('<a href="/tools/night-arrival/" data-k="rel2">%s</a>' % t["rel2"])
    P.append('<a href="/tools/subway-cost-calc/#night" data-k="rel3">%s</a>' % t["rel3"])
    P.append('<a href="/near/seoul/euljiro/" data-lh="near" data-k="rel4">%s</a>' % t["rel4"])
    P.append('<a href="/hub/nearby/" data-lh="hub" data-k="rel5">%s</a>' % t["rel5"])
    P.append('<a href="/tools/arrival-checklist/" data-k="rel6">%s</a>' % t["rel6"])
    P.append("</div></section>")
    return "\n".join(P)


CSS = """
:root{--ink:#2b2620;--ink2:#5c5348;--line:#ece3d7;--bg:#fcfaf7;--card:#fff;--brand:#3f6b55;--gold:#a9791c;--warn:#a9512c;--warnbg:#fbeee6;--ok:#2f5544;--okbg:#e4efe7}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-size:16px;line-height:1.55;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Hiragino Sans","PingFang SC","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased}
.wrap{max-width:760px;margin:0 auto;padding:16px 14px 40px}
.kicker{font-size:11.5px;letter-spacing:.04em;color:var(--ink2);line-height:1.45}
h1{font-size:1.42rem;line-height:1.28;margin:.35em 0 .4em;letter-spacing:-.01em}
.sub{color:var(--ink2);font-size:.93rem;margin:0 0 14px}
h2{font-size:1.02rem;margin:0 0 8px;line-height:1.35}
h3{font-size:.9rem;margin:14px 0 6px;color:var(--brand)}
.lead{font-size:.84rem;color:var(--ink2);margin:0 0 10px}
.langs{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 14px}
.langs button{font:inherit;font-size:12px;padding:4px 10px;border:1px solid var(--line);background:#fff;color:var(--ink2);border-radius:999px;cursor:pointer}
.langs button[aria-pressed=true]{background:var(--brand);border-color:var(--brand);color:#fff;font-weight:700}
.panel{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 13px 15px;margin:0 0 13px}
.bands{display:grid;gap:8px}
.jump{margin:10px 0 0}
.jump a{display:inline-block;font-size:.84rem;font-weight:700;color:var(--brand);text-decoration:none;border:1px solid var(--line);border-radius:10px;padding:8px 11px;background:#fffdfa}
.band{border:1px solid var(--line);border-radius:11px;padding:10px 11px;background:#fffdfa}
.band .bt{font-weight:800;font-size:.92rem;color:var(--brand)}
.band.b3 .bt{color:var(--warn)}
.band p{margin:3px 0 0;font-size:.82rem;color:var(--ink2)}
.lbl{display:block;font-size:.76rem;font-weight:700;color:var(--ink2);margin:12px 0 5px}
.chips{display:flex;gap:6px;flex-wrap:wrap}
.chips button{font:inherit;font-size:.82rem;font-weight:700;padding:7px 10px;border:1px solid var(--line);background:#fff;border-radius:999px;cursor:pointer;color:var(--ink)}
.chips button[aria-pressed=true]{border-color:var(--brand);background:#eef4f0;box-shadow:inset 0 0 0 1px var(--brand)}
.seg{display:flex;gap:6px}
.seg button{flex:1;font:inherit;font-size:.85rem;padding:9px 4px;border:1px solid var(--line);background:#fff;border-radius:10px;cursor:pointer;color:var(--ink)}
.seg button[aria-pressed=true]{border-color:var(--brand);background:#eef4f0;font-weight:700;box-shadow:inset 0 0 0 1px var(--brand)}
.three{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:8px}
select,input[type=number]{width:100%;font:inherit;font-size:.9rem;padding:9px 8px;border:1px solid var(--line);border-radius:10px;background:#fff;color:var(--ink)}
.out{margin:14px 0 0}
.best{background:linear-gradient(135deg,#3f6b55,#2f5343);color:#fff;border-radius:13px;padding:12px 13px;margin:0 0 8px}
.best .k{font-size:.7rem;letter-spacing:.05em;text-transform:uppercase;opacity:.85}
.best .v{font-size:1.08rem;font-weight:800;line-height:1.3;margin:2px 0 0}
.best .s{font-size:.78rem;opacity:.93;margin-top:3px}
.price{font-size:.88rem;font-weight:700;margin:0 0 4px}
.how{font-size:.82rem;color:var(--ink2);margin:0 0 8px}
.rows{display:grid;gap:6px;margin:8px 0 0}
.row{display:flex;gap:8px;align-items:baseline;border:1px solid var(--line);border-radius:10px;padding:7px 9px;background:#fff;font-size:.8rem}
.row.ok{border-color:#cfe0d4;background:var(--okbg)}
.row.no{opacity:.72}
.row b{min-width:16px}
.row .dim{color:var(--ink2);font-size:.76rem}
.row .st{margin-left:auto;font-weight:700;font-size:.75rem;color:var(--ink2)}
.row.ok .st{color:var(--ok)}
.note{font-size:.74rem;color:var(--ink2);margin:10px 0 0;line-height:1.5}
.tip{background:#f8f2e7;border-radius:10px;padding:9px 10px;margin:10px 0 0;font-size:.79rem;line-height:1.5}
table.mt{width:100%;border-collapse:collapse;font-size:.78rem}
table.mt th,table.mt td{text-align:left;padding:7px 5px;border-bottom:1px solid var(--line);vertical-align:top}
table.mt th{background:#f8f2e7;color:var(--ink2);font-size:.72rem;font-weight:700}
table.mt td.dim{white-space:nowrap;color:var(--ink2)}
table.mt td.v-s{color:var(--ok);font-weight:700}
table.mt td.v-m{color:var(--ok);font-weight:700}
table.mt td.v-l{color:var(--brand);font-weight:700}
table.mt td.v-ltight,table.mt td.v-lbig{color:var(--gold);font-weight:700}
table.mt td.v-none{color:var(--warn);font-weight:700}
.bul{margin:6px 0 0;padding-left:18px;font-size:.85rem}
.bul li{margin:5px 0}
.bul.small{font-size:.79rem}
.chk{display:grid;gap:9px}
.ci{display:flex;gap:9px}
.ci .cn{flex:0 0 22px;height:22px;border-radius:50%;background:var(--brand);color:#fff;font-size:.75rem;font-weight:800;display:flex;align-items:center;justify-content:center}
.ci b{font-size:.87rem}
.ci p{margin:2px 0 0;font-size:.8rem;color:var(--ink2)}
details{border-bottom:1px solid var(--line);padding:8px 0}
details:last-child{border-bottom:0}
summary{font-size:.87rem;font-weight:700;cursor:pointer}
details p{margin:6px 0 0;font-size:.82rem;color:var(--ink2)}
.cta{margin:0;border:1px solid var(--line);border-left:5px solid var(--brand);border-radius:12px;padding:11px 12px;background:#fff}
.cta .lab{font-size:.68rem;font-weight:800;letter-spacing:.06em;color:var(--brand);text-transform:uppercase}
.cta-a{display:block;text-decoration:none;background:var(--brand);color:#fff;border-radius:10px;padding:11px 13px;margin:6px 0 0}
.cta-a b{display:block;font-size:.95rem;line-height:1.3}
.cta-a span{display:block;font-size:.75rem;opacity:.93;margin-top:3px}
.cta p{margin:7px 0 0;font-size:.74rem;color:var(--ink2)}
.rel{display:grid;gap:7px}
.rel a{display:block;text-decoration:none;color:var(--brand);font-size:.85rem;font-weight:600;border:1px solid var(--line);border-radius:10px;padding:9px 11px;background:#fffdfa}
footer{font-size:.74rem;color:var(--ink2);line-height:1.55;padding:4px 2px 0}
@media (max-width:560px){
 table.mt{font-size:.75rem}
 table.mt th,table.mt td{padding:6px 4px}
 table.mt td.dim{white-space:normal}
}
"""

JS = r"""
(function(){
var LOCKERS=__LOCKERS__, FEES=__FEES__, BASE=__BASE__, STEP=__STEP__, CAP=__CAP__,
    INCHES=__INCHES__, TL=__TL__, TLEXTRA=__TLEXTRA__, TLBASE=__TLBASE__,
    I18N=__I18N__, META=__META__;
var LANG='en', st={w:42,d:27,h:65,weekend:0,hours:3,mins:0};
function T(k){var d=I18N[LANG]||{};return d[k]!==undefined?d[k]:(I18N.en[k]!==undefined?I18N.en[k]:k);}
function rep(s,o){return String(s).replace(/\{(\w+)\}/g,function(m,k){return o[k]!==undefined?o[k]:m;});}
function won(n){var s=String(Math.round(Number(n))),d=LANG==='es'?'.':',';return '\u20a9'+s.replace(/\B(?=(\d{3})+(?!\d))/g,d);}
function sorted(a){return a.slice().sort(function(x,y){return x-y;});}
function judge(box,l){var w=box[0],d=box[1],h=box[2],W=l[1],D=l[2],H=l[3],b,c,m=0,i;
  if(w<=W&&d<=D&&h<=H)return {ok:1,how:'how_stand',t:Math.max(w/W,d/D,h/H)};
  if(w<=W&&h<=D&&d<=H)return {ok:1,how:'how_lie',t:Math.max(w/W,h/D,d/H)};
  b=sorted(box);c=sorted([W,D,H]);
  if(b[0]<=c[0]&&b[1]<=c[1]&&b[2]<=c[2]){for(i=0;i<3;i++)m=Math.max(m,b[i]/c[i]);
    return {ok:1,how:'how_side',t:m};}
  return {ok:0};}
function fits(box,l){return judge(box,l).ok===1;}
function smallestBox(box){for(var i=0;i<LOCKERS.length;i++){var j=judge(box,LOCKERS[i]);
  if(j.ok)return {l:LOCKERS[i],t:j.t,how:j.how};}return null;}
function blocked(box,l){var b=sorted(box),d=sorted([l[1],l[2],l[3]]);
  for(var i=0;i<3;i++)if(b[i]>d[i])return [b[i],d[i]];return null;}
function feeOf(code,weekend,hours,mins){
  var f=FEES[code],base=weekend?f.weekend:f.weekday,cap=weekend?f.cap_weekend:f.cap_weekday;
  var totalMin=(+hours||0)*60+(+mins||0),over=Math.max(0,totalMin-BASE*60);
  var steps=Math.ceil(over/STEP),raw=base+steps*f.extra,capped=totalMin>=CAP*60;
  return {base:base,extra:f.extra,cap:cap,capw:f.cap_weekday,cape:f.cap_weekend,
          steps:steps,capped:capped,total:capped?Math.min(raw,cap):raw};}
function durStr(h,m){return m?rep(T('dur_hm'),{h:h,m:m}):rep(T('dur_h'),{h:h});}
function tlSize(inch){return inch<=20?'S':(inch<=23?'M':(inch<=27?'L':'XL'));}
function tlFee(size,weekend,hours){
  var row=null;for(var i=0;i<TL.length;i++)if(TL[i][0]===size)row=TL[i];
  var base=weekend?row[3]:row[2];return {base:base,total:base+Math.max(0,hours-TLBASE)*TLEXTRA};}

function render(){
  var out=document.getElementById('out');if(!out)return;
  var box=[+st.w||0,+st.d||0,+st.h||0];
  var best=smallestBox(box), h='';
  if(best){
    var code=best.l[0], f=feeOf(code,st.weekend,st.hours,st.mins), hw=best.how, dur=durStr(st.hours,st.mins);
    h+='<div class="best"><div class="k">'+T('res_k')+'</div><div class="v">'
      +rep(T('res_fit'),{size:code})+'</div>'
      +(code!=='S'?'<div class="s">'+rep(T('res_fit_alt'),{size:code})+'</div>':'')+'</div>';
    h+='<p class="price">'+(f.capped
      ?rep(T('res_total_cap'),{total:won(f.total),dur:dur,base:won(f.base),steps:f.steps})
      :(f.steps>0
        ?rep(T('res_total'),{total:won(f.total),dur:dur,base:won(f.base),extra:won(f.extra),steps:f.steps})
        :rep(T('res_total_s'),{total:won(f.total),dur:dur})))+'</p>';
    h+='<p class="how">'+rep(T('res_cap'),{w:won(f.capw),e:won(f.cape)})+'</p>';
    h+='<p class="how">'+rep(T('res_how'),{how:T(hw)})+'</p>';
    if(best.t>=0.995)h+='<p class="how">'+T('res_tight')+'</p>';
    if(code==='L'&&Math.max(box[0],box[1],box[2])>=78)h+='<p class="how">'+T('res_big')+'</p>';
    if(code==='L')h+='<p class="how">'+T('res_l')+'</p>';
    if(st.hours>=24)h+='<p class="how">'+T('res_hours')+'</p>';
    h+='<p class="lbl">'+T('check_h')+'</p><div class="rows">';
    for(var i=0;i<LOCKERS.length;i++){
      var l=LOCKERS[i], ok=judge(box,l).ok===1, bl=blocked(box,l);
      h+='<div class="row '+(ok?'ok':'no')+'"><b>'+l[0]+'</b><span class="dim">'+l[1]+' × '+l[2]+' × '+l[3]+'</span>'
        +'<span class="st">'+(ok?T('chk_ok'):rep(T('chk_no'),{dim:T('dim_h'),d:bl[0],l:bl[1]}))+'</span></div>';
    }
    h+='</div>';
  }else{
    var len=Math.max(box[0],box[1],box[2]);
    var size=len<=56?'S':(len<=62?'M':(len<=72?'L':'XL'));
    var tf=tlFee(size,st.weekend,st.hours);
    h+='<div class="best"><div class="k">'+T('res_k')+'</div><div class="v">'+T('res_none')+'</div>'
      +'<div class="s">'+T('res_none_sub')+'</div></div>';
    h+='<p class="price">'+(size==='XL'?T('res_tl_none'):rep(T('res_tl'),{size:size,fee:won(tf.total)}))+'</p>';
    h+='<p class="lbl">'+T('check_h')+'</p><div class="rows">';
    for(var j=0;j<LOCKERS.length;j++){
      var l2=LOCKERS[j], bl2=blocked(box,l2);
      h+='<div class="row no"><b>'+l2[0]+'</b><span class="dim">'+l2[1]+' × '+l2[2]+' × '+l2[3]+'</span>'
        +'<span class="st">'+rep(T('chk_no'),{dim:T('dim_h'),d:bl2[0],l:bl2[1]})+'</span></div>';
    }
    h+='</div>';
  }
  out.innerHTML=h;
  /* the pass CTA under the box quotes the box and the price just computed */
  try{
    if(window.KTB_TOOL_CTA){
      if(best) window.KTB_TOOL_CTA.update({box:best.l[0], price:won(feeOf(best.l[0],st.weekend,st.hours,st.mins).total), hours:st.mins?Math.round((st.hours+st.mins/60)*100)/100:st.hours});
      else window.KTB_TOOL_CTA.update({box:'', price:'', hours:st.hours});
    }
  }catch(e){}
}

function paint(){
  document.documentElement.lang=(LANG==='tw')?'zh-Hant':(LANG==='cn'?'zh-Hans':LANG);
  var nodes=document.querySelectorAll('[data-k]');
  for(var i=0;i<nodes.length;i++){
    var el=nodes[i],k=el.getAttribute('data-k');
    var v=(I18N[LANG]&&I18N[LANG][k]!==undefined)?I18N[LANG][k]:null;
    if(v===null)continue;
    el.innerHTML=v;
  }
  var LH={near:{en:'/near/seoul/euljiro/',ja:'/ja/near/seoul/euljiro/',tw:'/tw/near/seoul/euljiro/',cn:'https://cn.koreatravelbible.com/near/seoul/euljiro/',es:'/es/near/seoul/euljiro/'},
          hub:{en:'/hub/nearby/',ja:'/hub/nearby/ja/',tw:'/hub/nearby/tw/',cn:'https://cn.koreatravelbible.com/hub/nearby/cn/',es:'/hub/nearby/es/'}};
  var lh=document.querySelectorAll('[data-lh]');
  for(var h=0;h<lh.length;h++){
    var set=LH[lh[h].getAttribute('data-lh')];
    if(set&&set[LANG])lh[h].setAttribute('href',set[LANG]);
  }
  var m=META[LANG]||META.en;
  document.title=m.title;
  var d1=document.querySelector('meta[name=description]');if(d1)d1.setAttribute('content',m.desc);
  var ot=document.querySelector('meta[property="og:title"]');if(ot)ot.setAttribute('content',m.og);
  var od=document.querySelector('meta[property="og:description"]');if(od)od.setAttribute('content',m.desc);
  var ol=document.querySelector('meta[property="og:locale"]');if(ol)ol.setAttribute('content',m.locale);
  var bs=document.querySelectorAll('.langs button');
  for(var x=0;x<bs.length;x++)bs[x].setAttribute('aria-pressed',bs[x].getAttribute('data-lang')===LANG?'true':'false');
  render();
}

function init(){
  try{
    var q=(location.search.match(/[?&]lang=(en|ja|tw|cn|es)\b/)||[])[1]||(function(){try{var s=(localStorage.getItem('ktb.lang')||localStorage.getItem('ktbhub.lang.v1')||'').toLowerCase();if(s==='zh'||s==='zh-hant'||s==='zh-tw')s='tw';if(s==='zh-hans'||s==='zh-cn')s='cn';return /^(en|ja|tw|cn|es)$/.test(s)?s:'';}catch(e){return '';}})();
    var nl=(navigator.language||'').toLowerCase();
    if(q)LANG=q;
    else if(nl.indexOf('ja')===0)LANG='ja';
    else if(nl.indexOf('zh')===0)LANG=(nl.indexOf('tw')>0||nl.indexOf('hk')>0||nl.indexOf('hant')>0)?'tw':'cn';
    else if(nl.indexOf('es')===0)LANG='es';
  }catch(e){}
  var chip=document.querySelectorAll('#presets button');
  for(var i=0;i<chip.length;i++)chip[i].addEventListener('click',function(){
    st.h=+this.getAttribute('data-h');st.w=+this.getAttribute('data-w');st.d=+this.getAttribute('data-d');
    document.getElementById('h').value=st.h;document.getElementById('w').value=st.w;document.getElementById('d').value=st.d;
    for(var k=0;k<chip.length;k++)chip[k].setAttribute('aria-pressed',chip[k]===this?'true':'false');
    render();
  });
  ['w','d','h'].forEach(function(id){
    var el=document.getElementById(id);
    if(el)el.addEventListener('input',function(){st[id]=+this.value||0;
      for(var k=0;k<chip.length;k++)chip[k].setAttribute('aria-pressed','false');render();});
  });
  var wb=document.querySelectorAll('#when button');
  for(var j=0;j<wb.length;j++)wb[j].addEventListener('click',function(){
    st.weekend=+this.getAttribute('data-we');
    for(var k=0;k<wb.length;k++)wb[k].setAttribute('aria-pressed',wb[k]===this?'true':'false');
    render();
  });
  var hs=document.getElementById('hours');
  if(hs)hs.addEventListener('change',function(){st.hours=+this.value||BASE;render();});
  var ms=document.getElementById('mins');
  if(ms)ms.addEventListener('change',function(){st.mins=+this.value||0;render();});
  var lb=document.querySelectorAll('.langs button');
  for(var l=0;l<lb.length;l++)lb[l].addEventListener('click',function(){
    LANG=this.getAttribute('data-lang');paint();
    try{var u=new URL(location.href);u.searchParams.set('lang',LANG);history.replaceState(null,'',u);}catch(e){}
  });
  paint();
}
/* assets/ktb-tool-pass-cta.js loads after this block: repaint once it is ready so
   the CTA below quotes the box and price on screen. */
window.addEventListener('ktbcta:ready',function(){try{render();}catch(e){}});
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
"""


def build_global():
    i18n = {}
    for lg in LANGS:
        i18n[lg] = {k: v for k, v in T[lg].items() if k not in ("title", "desc", "og")}
        i18n[lg]["cap_note"] = cap_note(lg)
    meta = {lg: {"title": T[lg]["title"], "desc": T[lg]["desc"], "og": T[lg]["og"],
                 "locale": {"en": "en_US", "ja": "ja_JP", "tw": "zh_TW", "cn": "zh_CN", "es": "es_ES"}[lg]}
            for lg in LANGS}
    js = (JS.replace("__LOCKERS__", json.dumps(LOCKERS, ensure_ascii=False))
            .replace("__FEES__", json.dumps(FEES))
            .replace("__BASE__", str(BASE_HOURS))
            .replace("__STEP__", str(STEP_MIN))
            .replace("__CAP__", str(CAP_HOURS))
            .replace("__TLBASE__", str(TL_BASE_HOURS))
            .replace("__INCHES__", json.dumps(INCHES))
            .replace("__TL__", json.dumps(TLUGGAGE))
            .replace("__TLEXTRA__", str(TL_EXTRA))
            .replace("__I18N__", json.dumps(i18n, ensure_ascii=False))
            .replace("__META__", json.dumps(meta, ensure_ascii=False)))

    t = T["en"]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebApplication",
             "name": "Seoul subway locker size check: does your suitcase fit? (2026)",
             "url": "https://koreatravelbible.com/tools/locker-fit/",
             "description": "Enter the width, depth and height of a suitcase and the page says which Seoul Metro T-Locker box takes it "
                            "(S 50x30x60, M 50x45x60, L 50x90x60 cm), how it goes in, the fare since 1 December 2026 "
                            "(first 3 hours, each extra 10 minutes, the 12-24 h cap), "
                            "and when the staffed T-Luggage counter or a luggage shop is the better answer.",
             "applicationCategory": "TravelApplication",
             "operatingSystem": "Any (web browser)",
             "inLanguage": ["en", "ja", "tw", "cn", "es"],
             "isAccessibleForFree": True,
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"},
             "featureList": ["Which T-Locker box takes a 20, 24, 28 or 32-inch suitcase",
                             "The way in (upright or on its back) for each box",
                             "The fee for the first 3 hours, weekday or weekend, each extra 10 minutes and the 12-24 h cap",
                             "When the staffed T-Luggage counter or a luggage shop is the answer"]},
            {"@type": "BreadcrumbList",
             "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Korea Travel Bible",
                  "item": "https://koreatravelbible.com/"},
                 {"@type": "ListItem", "position": 2, "name": "Free travel tools",
                  "item": "https://koreatravelbible.com/tools/"},
                 {"@type": "ListItem", "position": 3, "name": "Seoul subway locker size check",
                  "item": "https://koreatravelbible.com/tools/locker-fit/"}]},
            {"@type": "FAQPage",
             "mainEntity": [{"@type": "Question", "name": t["q%d" % i],
                             "acceptedAnswer": {"@type": "Answer", "text": t["a%d" % i]}}
                            for i in range(1, 6)]},
        ],
    }

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<!-- Google tag (gtag.js) - GA4 stream "Korea Travel Bible (koreatravelbible.com)" -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-LZJCQWM2YS"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  if (!/[?&]qa=1(?:&|$)/.test(location.search)) gtag('config', 'G-LZJCQWM2YS');
</script>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#fcfaf7">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/icons/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">
<link rel="manifest" href="/manifest.json">
<link rel="canonical" id="canonical" href="https://koreatravelbible.com/tools/locker-fit/">
<link rel="alternate" hreflang="en" href="https://koreatravelbible.com/tools/locker-fit/">
<link rel="alternate" hreflang="ja" href="https://koreatravelbible.com/ja/tools/locker-fit/">
<link rel="alternate" hreflang="zh-Hant" href="https://koreatravelbible.com/tw/tools/locker-fit/">
<link rel="alternate" hreflang="es" href="https://koreatravelbible.com/es/tools/locker-fit/">
<link rel="alternate" hreflang="zh-Hans" href="https://cn.koreatravelbible.com/locker-fit/">
<link rel="alternate" hreflang="x-default" href="https://koreatravelbible.com/tools/locker-fit/">
<meta name="twitter:card" content="summary">
<meta property="og:title" content="{t["og"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://koreatravelbible.com/tools/locker-fit/">
<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-en-1200x630.png">
<meta property="og:site_name" content="Korea Travel Bible">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="ja_JP">
<meta property="og:locale:alternate" content="zh_TW">
<meta property="og:locale:alternate" content="zh_CN">
<meta property="og:locale:alternate" content="es_ES">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
<link rel="stylesheet" href="/assets/ktb-tabbar.css?v=20261217a">
<meta name="apple-mobile-web-app-title" content="Korea 109"><link rel="stylesheet" href="/assets/ktb-install.css?v=20261217a"></head>
<body>
<div class="wrap">
<div class="kicker" data-k="kick">{t["kick"]}</div>
<h1 data-k="h1">{t["h1"]}</h1>
<p class="sub" data-k="sub">{t["sub"]}</p>
<div class="langs" role="group" aria-label="Language">
<button type="button" data-lang="en" aria-pressed="true">EN</button>
<button type="button" data-lang="ja" aria-pressed="false">日本語</button>
<button type="button" data-lang="tw" aria-pressed="false">繁中</button>
<button type="button" data-lang="cn" aria-pressed="false">简中</button>
<button type="button" data-lang="es" aria-pressed="false">Español</button>
</div>
<div class="share-row" style="margin:0 0 14px"><button type="button" class="ktb-share-btn" data-ktb-share data-placement="locker_fit" data-k="share" style="display:inline-flex;align-items:center;gap:6px;margin:0;padding:10px 18px;border:0;border-radius:999px;background:#f0643c;color:#fff;font-weight:700;font-size:14px;cursor:pointer;min-height:44px">{t["share"]}</button></div>
{body_en()}
<footer data-k="foot">{t["foot"]}</footer>
</div>
<script src="/assets/ktb-pdf-track.js?v=20261217a"></script>
<script src="/assets/ktb-pass-config.js?v=20261217a"></script>
<script src="/assets/ktb-tool-pass-cta.js?v=20261217a"></script>
<script>{js}</script>
<script src="/assets/ktb-tabbar.js?v=20261217a" defer></script>
<script src="/assets/ktb-static-i18n.js?v=20261217a" defer></script>
<!-- 2026-12-15 (P0-1): this page keeps one address, so no link to it carries ?lang=
     any more (robots.txt disallows the query). The language the reader last read is
     remembered in this browser by assets/ktb-lang-link.js, and the tool reads it
     between ?lang= and navigator.language — so a reader who came from /ja/ still
     lands on Japanese, and a first visit still follows the browser. -->
<script src="/assets/ktb-lang-link.js?v=20261217a" defer></script>
<script src="/assets/ktb-install.js?v=20261226a" defer></script></body>
</html>
"""
    path = os.path.join(ROOT, "tools", "locker-fit", "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("wrote", path, len(html), "bytes")


# ---------------------------------------------------------------------------
# script-free Simplified Chinese mirror
# ---------------------------------------------------------------------------
def build_cn():
    c = T["cn"]
    rows = []
    for code, w, d, h in LOCKERS:
        f = FEES[code]
        rows.append('<tr><td><b>%s</b></td><td>%d × %d × %d 厘米</td><td>%s</td><td>%s</td><td>+%s</td></tr>'
                    % (code, w, d, h, won(f["weekday"]), won(f["weekend"]), won(f["extra"])))
    inch_rows_html = []
    for inch, h, w, d, vc in inch_rows():
        inch_rows_html.append('<tr><td><b>%d 寸</b></td><td>%d × %d × %d 厘米</td><td class="v-%s">%s</td></tr>'
                              % (inch, h, w, d, vc, c["v%d" % inch]))
    tl_rows = "\n".join('<tr><td><b>%s</b></td><td>%s 寸</td><td>%s</td><td>%s</td><td>+%s</td></tr>'
                        % (code, inch, won(wd), won(we), won(TL_EXTRA)) for code, inch, wd, we in TLUGGAGE)
    loc_items = "\n".join("<li>%s</li>" % c["loc%d" % i] for i in range(1, 7))
    st_rows = "\n".join('<tr><td><b>%s</b></td><td>%d</td><td>%d</td><td>%s</td></tr>'
                        % (name, banks, large, c[key])
                        for (name, banks, large), key in zip(STATIONS, STATION_KEYS))
    chk_items = "\n".join("<li><b>%s</b> — %s</li>" % (c["chk%dt" % i], c["chk%db" % i]) for i in range(1, 7))
    faq_items = "\n".join("<li><b>%s</b><br>%s</li>" % (c["q%d" % i], c["a%d" % i]) for i in range(1, 6))
    src_items = "\n".join("<li>%s</li>" % c["src%d" % i] for i in range(1, 7))
    # 2027-01-02 (GEO-First P0 #2): the page's own five FAQ pairs become FAQPage
    # JSON-LD next to a WebPage + BreadcrumbList for its cn. canonical.
    cn_ld = cn_tool_schema.script_tag(
        canon="https://cn.koreatravelbible.com/locker-fit/",
        name=c["title"], desc=c["desc"],
        faqs=[(c["q%d" % i], c["a%d" % i]) for i in range(1, 6)],
        crumbs=[("首尔攻略", "https://cn.koreatravelbible.com/"),
                ("免费工具", "https://cn.koreatravelbible.com/tools/"),
                ("首尔地铁储物柜", "https://cn.koreatravelbible.com/locker-fit/")])

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>{c["title"]}</title>
<meta name="description" content="{c["desc"]}">
<meta name="keywords" content="首尔攻略, 韩国自由行, 首尔地铁储物柜, 行李箱寄存, 首尔站储物柜, 明洞储物柜, 弘大储物柜, T-Locker 尺寸, 首尔 行李寄存 多少钱">
<link rel="canonical" href="https://cn.koreatravelbible.com/locker-fit/">
<link rel="alternate" hreflang="en" href="https://koreatravelbible.com/tools/locker-fit/">
<link rel="alternate" hreflang="ja" href="https://koreatravelbible.com/ja/tools/locker-fit/">
<link rel="alternate" hreflang="zh-Hant" href="https://koreatravelbible.com/tw/tools/locker-fit/">
<link rel="alternate" hreflang="es" href="https://koreatravelbible.com/es/tools/locker-fit/">
<link rel="alternate" hreflang="zh-Hans" href="https://cn.koreatravelbible.com/locker-fit/">
<link rel="alternate" hreflang="x-default" href="https://koreatravelbible.com/tools/locker-fit/">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Korea Travel Bible · 首尔攻略">
<meta name="twitter:card" content="summary">
<meta property="og:title" content="{c["og"]}">
<meta property="og:description" content="S／M／L 尺寸、2026年12月1日起平日3小时₩2,000／3,000／4,000、每10分钟追加与1日上限、24寸放不放得下（2026年12月27日核对）">
<meta property="og:url" content="https://cn.koreatravelbible.com/locker-fit/">
<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-cn-1200x630.png">
<meta property="og:locale" content="zh_CN">
{cn_ld}
<style>
:root{{--ink:#2b2620;--ink2:#5c5348;--line:#ece3d7;--bg:#fcfaf7;--card:#fff;--brand:#3f6b55;--gold:#a9791c;--warn:#a9512c;--warnbg:#fbeee6;--ok:#2f5544;--okbg:#e4efe7}}
*{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif}}
.wrap{{max-width:760px;margin:0 auto;padding:18px 14px 40px}}
.kicker{{font-size:12px;letter-spacing:.04em;color:var(--ink2);line-height:1.45}}
h1{{font-size:1.38rem;line-height:1.3;margin:.35em 0 .4em}}
.sub{{color:var(--ink2);font-size:.93rem;margin:0 0 14px}}
.panel{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 13px;margin:0 0 13px}}
h2{{font-size:1rem;margin:0 0 8px}}
p.lead{{font-size:.84rem;color:var(--ink2);margin:0 0 9px}}
table{{width:100%;border-collapse:collapse;font-size:.78rem;margin:4px 0 0}}
th,td{{text-align:left;padding:7px 5px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{background:#f8f2e7;color:var(--ink2);font-size:.72rem;font-weight:700}}
td b{{color:var(--brand)}}
td.v-s,td.v-m{{color:var(--ok);font-weight:700}}
td.v-l{{color:var(--brand);font-weight:700}}
td.v-ltight,td.v-lbig{{color:var(--gold);font-weight:700}}
td.v-none{{color:var(--warn);font-weight:700}}
.band{{border:1px solid var(--line);border-radius:11px;padding:10px;margin:0 0 8px;background:#fffdfa}}
.band .bt{{font-weight:800;font-size:.9rem;color:var(--brand)}}
.band p{{margin:3px 0 0;font-size:.82rem;color:var(--ink2)}}
.band.warnb{{border-color:#f0d3c2;background:var(--warnbg)}}
.band.warnb .bt{{color:var(--warn)}}
ul{{margin:6px 0 0;padding-left:18px;font-size:.85rem}}
li{{margin:5px 0}}
.warn{{background:var(--warnbg);border:1px solid #f0d3c2;border-radius:10px;padding:10px;font-size:.82rem;color:#6d2f10;margin:10px 0 0}}
.cta{{display:block;text-decoration:none;background:var(--brand);color:#fff;border-radius:10px;padding:11px 13px;margin:10px 0 0}}
.cta b{{display:block;font-size:.95rem}}
.cta span{{display:block;font-size:.75rem;opacity:.93;margin-top:3px}}
.cta.alt{{background:#fff;color:var(--brand);border:1px solid var(--brand)}}
.cta.alt span{{color:var(--ink2);opacity:1}}
.tpc .cta+.cta{{margin-top:8px}}
.tpc .tip a{{color:var(--brand);font-weight:700}}
.tip{{font-size:.74rem;color:var(--ink2);margin:9px 0 0;line-height:1.5}}
.rel a{{display:inline-block;margin:4px 10px 0 0;font-size:.82rem;color:var(--brand)}}
footer{{font-size:.74rem;color:var(--ink2);line-height:1.55}}
</style>
<link rel="manifest" href="/cn/manifest-cn.json"><link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png"><meta name="apple-mobile-web-app-title" content="首尔攻略"><meta name="mobile-web-app-capable" content="yes"><link rel="stylesheet" href="/assets/ktb-install.css?v=20261217a"></head>
<body>
<div class="wrap">
<div class="kicker">{c["kick"]}</div>
<h1>{c["h1"]}</h1>
<p class="sub">{c["sub"]}</p>
<div class="share-row" style="margin:0 0 12px"><button type="button" class="ktb-share-btn" data-ktb-share data-placement="locker_fit" data-share-url="https://cn.koreatravelbible.com/locker-fit/" style="display:inline-flex;align-items:center;gap:6px;margin:0;padding:10px 18px;border:0;border-radius:999px;background:#f0643c;color:#fff;font-weight:700;font-size:14px;cursor:pointer;min-height:44px">{c["share"]}</button></div>

<div class="panel">
<h2>先看三行</h2>
<div class="band"><div class="bt">{c["s1t"]}</div><p>{c["s1b"]}</p></div>
<div class="band"><div class="bt">{c["s2t"]}</div><p>{c["s2b"]}</p></div>
<div class="band warnb"><div class="bt">{c["s3t"]}</div><p>{c["s3b"]}</p></div>
</div>

<div class="panel">
<h2>三种柜子与费用</h2>
<table>
<thead><tr><th>柜子</th><th>内尺寸（宽×深×高）</th><th>{c["th_wd"]}</th><th>{c["th_we"]}</th><th>{c["th_add"]}</th></tr></thead>
<tbody>
{''.join(rows)}
</tbody>
</table>
<p class="tip">{c["tab_note"]}</p>
<p class="tip">{cap_note("cn")}</p>
<p class="tip">{c["dims_note"]}</p>
</div>

<div class="panel">
<h2>按行李箱尺寸判断（本页没有脚本，下表是固定对照）</h2>
<p class="lead">{c["inch_note"]}</p>
<table>
<thead><tr><th>行李箱</th><th>一般尺寸（高×宽×深）</th><th>柜子</th></tr></thead>
<tbody>
{''.join(inch_rows_html)}
</tbody>
</table>
<p class="tip">{c["calc_note"]}</p>
</div>

<!-- KTB-TOOLCTA · 静态三档（2026-12-13）：本页没有脚本（百度端无第三方脚本），
     所以直接指向免费页面（2026-12-14 起全站免费，Creem 结账已下线）。 -->
<div class="panel tpc">
<h2>柜子定下来了，柜子外面的时间也免费</h2>
<p class="lead">行李放好就空手。车站周边走路可到的 109 处全部免费，连现在开不开都看得到。</p>
<a class="cta" href="/hub/nearby/cn/"><b>打开 109 处地点</b><span>免注册 · 免付费 · 不含广告</span></a>
<a class="cta alt" href="/free/Korea_Local_Guide_Spots_109.kml" download="Korea_Local_Guide_Spots_109.kml"><b>109 钉点地图文件（.kml）</b><span>导入 Google 地图或 Google Earth</span></a>
<p class="tip">109 处地点 · 39 句韩语 · 全部工具，全部免费。</p>
</div>

<div class="panel">
<h2>{c["tl_h"]}</h2>
<p class="lead">{c["tl_note"]}</p>
<table>
<thead><tr><th>尺寸</th><th>行李箱</th><th>{c["tl_th_wd"]}</th><th>{c["tl_th_we"]}</th><th>{c["tl_th_add"]}</th></tr></thead>
<tbody>
{tl_rows}
</tbody>
</table>
<p class="tip">{c["tl_fee_note"]}</p>
<h3 style="font-size:.92rem;margin:14px 0 4px;color:var(--brand)">{c["tl_loc_h"]}</h3>
<ul>
{loc_items}
</ul>
<p class="tip">{c["tl_loc_note"]}</p>
</div>

<div class="panel">
<h2>{c["st_h"]}</h2>
<p class="lead">{c["st_note"]}</p>
<table>
<thead><tr><th>车站</th><th>组数</th><th>大柜</th><th>车站位置</th></tr></thead>
<tbody>
{st_rows}
</tbody>
</table>
</div>

<div class="panel">
<h2>{c["chk_h"]}</h2>
<ul>
{chk_items}
</ul>
</div>

<div class="panel">
<h2>{c["cta_label"]}</h2>
<a class="cta" href="https://radicalstorage.tp.st/t9WlSEgQ" target="_blank" rel="noopener sponsored" data-ktb-partner="radical-storage"><b>{c["cta_title"]}</b><span>{c["cta_sub"]}</span></a>
<p class="tip">{c["cta_note"]}</p>
</div>

<div class="panel">
<h2>{c["faq_h"]}</h2>
<ul>
{faq_items}
</ul>
</div>

<div class="panel">
<h2>{c["src_h"]}</h2>
<ul>
{src_items}
</ul>
<p class="tip">{c["src_note"]}</p>
</div>

<div class="panel rel">
<h2>{c["rel_h"]}</h2>
<a href="https://cn.koreatravelbible.com/airport-transfer/">{c["rel1"]}</a>
<a href="https://cn.koreatravelbible.com/night-arrival/">{c["rel2"]}</a>
<a href="https://koreatravelbible.com/tools/subway-cost-calc/#night">{c["rel3"]}</a>
<a href="https://cn.koreatravelbible.com/near/seoul/euljiro/">{c["rel4"]}</a>
<a href="https://cn.koreatravelbible.com/hub/nearby/cn/">{c["rel5"]}</a>
<a href="https://koreatravelbible.com/tools/locker-fit/">互动版（量好尺寸自动判断）</a>
</div>

<footer>{c["foot"]}</footer>
</div>
<script src="/assets/ktb-install.js?v=20261226a" defer></script></body>
</html>
"""
    path = os.path.join(ROOT, "cn", "locker-fit", "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("wrote", path, len(html), "bytes")


if __name__ == "__main__":
    build_global()
    build_cn()
