#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds /tools/booking-app-check/ (five languages in one page) and the
script-free Simplified Chinese mirror /cn/booking-app-check/.

    python3 scripts/build_booking_app_check.py

English is written into the HTML so the page says something without JavaScript;
the ja/tw/cn/es editions are swapped in by the page script from the same copy
table, the way /tools/locker-fit/ does it.
"""
import datetime
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from booking_app_data import (  # noqa: E402
    CHANNELS, OPTION_KEYS, RULES, STEPS_FOR,
)
from booking_app_text_en import TEXT as EN  # noqa: E402
from booking_app_text_ja_tw_cn_es import TEXT as OTHER  # noqa: E402
import cn_tool_schema  # noqa: E402  (GEO-First P0 #2: zh-Hans JSON-LD)
VER = datetime.date.today().strftime("%Y%m%d") + "a"

T = {"en": EN["en"]}
T.update(OTHER)
LANGS = ["en", "ja", "tw", "cn", "es"]

# Title 60 characters, description 155 — the 18:00 QA failure mode of 9 December.
TITLE_MAX = 60
DESC_MAX = 155


def check_copy():
    keys = set(T["en"].keys())
    bad = []
    for lg in LANGS[1:]:
        missing = keys - set(T[lg].keys())
        extra = set(T[lg].keys()) - keys
        if missing or extra:
            bad.append("%s: missing %s extra %s" % (lg, sorted(missing), sorted(extra)))
    for lg in LANGS:
        t, d = T[lg]["title"], T[lg]["desc"]
        if len(t) > TITLE_MAX:
            bad.append("%s title %d > %d: %s" % (lg, len(t), TITLE_MAX, t))
        if len(d) > DESC_MAX:
            bad.append("%s desc %d > %d: %s" % (lg, len(d), DESC_MAX, d))
    if bad:
        raise SystemExit("\n".join(bad))
    for lg in LANGS:
        print("%s meta: title %d, desc %d" % (lg, len(T[lg]["title"]), len(T[lg]["desc"])))


# ---------------------------------------------------------------------------
def body_en():
    t = T["en"]
    P = []

    # the three-line answer
    P.append('<section class="panel" id="answer">')
    P.append('<h2 data-k="sum_h">%s</h2>' % t["sum_h"])
    P.append('<div class="bands">')
    for i in (1, 2, 3):
        P.append('<div class="band b%d"><div class="bt" data-k="s%dt">%s</div>'
                 '<p data-k="s%db">%s</p></div>' % (i, i, t["s%dt" % i], i, t["s%db" % i]))
    P.append('<p class="jump"><a href="#check" data-k="chk_h">%s</a></p>' % t["chk_h"])
    P.append("</div></section>")

    # the four apps
    P.append('<section class="panel" id="table">')
    P.append('<h2 data-k="tab_h">%s</h2><p class="lead" data-k="tab_lead">%s</p>'
             % (t["tab_h"], t["tab_lead"]))
    P.append('<table class="mt"><thead><tr><th data-k="th_app">%s</th><th data-k="th_num">%s</th>'
             '<th data-k="th_card">%s</th><th data-k="th_dep">%s</th></tr></thead><tbody>'
             % (t["th_app"], t["th_num"], t["th_card"], t["th_dep"]))
    for i in range(1, 7):
        P.append('<tr><td><b data-k="n%d">%s</b><span class="dim" data-k="g%d">%s</span>'
                 '<span class="dim2"><span data-k="l%d">%s</span> · <span data-k="b%d">%s</span></span></td>'
                 '<td data-k="k%d">%s</td><td data-k="c%d">%s</td><td data-k="d%d">%s</td></tr>'
                 % (i, t["n%d" % i], i, t["g%d" % i], i, t["l%d" % i], i, t["b%d" % i],
                    i, t["k%d" % i], i, t["c%d" % i], i, t["d%d" % i]))
    P.append("</tbody></table>")
    P.append('<p class="note" data-k="tab_note">%s</p>' % t["tab_note"])
    P.append("</section>")

    # the checker
    P.append('<section class="panel calc" id="check">')
    P.append('<h2 data-k="chk_h">%s</h2><p class="lead" data-k="chk_lead">%s</p>'
             % (t["chk_h"], t["chk_lead"]))
    P.append('<span class="lbl" data-k="cq1">%s</span>' % t["cq1"])
    P.append('<div class="chips" id="channel" role="group">')
    for ch, ok in zip(CHANNELS, OPTION_KEYS):
        P.append('<button type="button" data-ch="%s"%s data-k="%s">%s</button>'
                 % (ch, ' aria-pressed="true"' if ch == "catchtable" else ' aria-pressed="false"',
                    ok, t[ok]))
    P.append("</div>")
    P.append('<span class="lbl" data-k="cq2">%s</span>' % t["cq2"])
    P.append('<div class="seg" id="kr" role="group">'
             '<button type="button" data-kr="1" aria-pressed="false" data-k="yn_yes">%s</button>'
             '<button type="button" data-kr="0" aria-pressed="true" data-k="yn_no">%s</button></div>'
             % (t["yn_yes"], t["yn_no"]))
    P.append('<span class="lbl" data-k="cq3">%s</span>' % t["cq3"])
    P.append('<div class="seg" id="card" role="group">'
             '<button type="button" data-card="1" aria-pressed="true" data-k="yn_yes">%s</button>'
             '<button type="button" data-card="0" aria-pressed="false" data-k="yn_no">%s</button></div>'
             % (t["yn_yes"], t["yn_no"]))
    P.append('<div class="out" id="out" aria-live="polite"></div>')
    P.append("</section>")

    # what the deposit costs
    P.append('<section class="panel" id="deposit">')
    P.append('<h2 data-k="dep_h">%s</h2><p class="lead" data-k="dep_lead">%s</p>'
             % (t["dep_h"], t["dep_lead"]))
    P.append('<ul class="bul">')
    for i in range(1, 7):
        P.append('<li data-k="dep%d">%s</li>' % (i, t["dep%d" % i]))
    P.append("</ul></section>")

    # checklist
    P.append('<section class="panel" id="checklist">')
    P.append('<h2 data-k="cl_h">%s</h2><p class="lead" data-k="cl_lead">%s</p>'
             % (t["cl_h"], t["cl_lead"]))
    P.append('<div class="chk">')
    for i in range(1, 7):
        P.append('<div class="ci"><div class="cn">%d</div><div><p data-k="cl%d">%s</p></div></div>'
                 % (i, i, t["cl%d" % i]))
    P.append("</div></section>")

    # calling
    P.append('<section class="panel" id="ask">')
    P.append('<h2 data-k="ask_h">%s</h2><ul class="bul">' % t["ask_h"])
    for i in range(1, 6):
        P.append('<li data-k="ask%d">%s</li>' % (i, t["ask%d" % i]))
    P.append("</ul></section>")

    # faq
    P.append('<section class="panel" id="faq">')
    P.append('<h2 data-k="faq_h">%s</h2>' % t["faq_h"])
    for i in range(1, 6):
        P.append('<details><summary data-k="fq%d">%s</summary><p data-k="fa%d">%s</p></details>'
                 % (i, t["fq%d" % i], i, t["fa%d" % i]))
    P.append("</section>")

    # sources
    P.append('<section class="panel" id="sources">')
    P.append('<h2 data-k="src_h">%s</h2><ul class="bul small">' % t["src_h"])
    for i in range(1, 8):
        P.append('<li data-k="src%d">%s</li>' % (i, t["src%d" % i]))
    P.append('</ul>')
    P.append('<p class="note src-links"><b data-k="src_links">Official pages:</b> '
             '<a href="https://apps.apple.com/us/app/catchtable-book-restaurants/id1639046576" target="_blank" rel="noopener">CATCHTABLE (App Store)</a> · '
             '<a href="https://www.catchtable.net/legal/terms" target="_blank" rel="noopener">CatchTable terms</a> · '
             '<a href="https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=205615" target="_blank" rel="noopener">VisitKorea</a> · '
             '<a href="https://help.naver.com/service/5640/contents/25234" target="_blank" rel="noopener">Naver passport verification</a> · '
             '<a href="https://docs.channel.io/tabling/ko/" target="_blank" rel="noopener">Tabling help</a></p>')
    P.append('<p class="note" data-k="src_note">%s</p></section>' % t["src_note"])

    # related
    P.append('<section class="panel" id="related">')
    P.append('<h2 data-k="rel_h">%s</h2><div class="rel">' % t["rel_h"])
    P.append('<a href="/tools/order-card/" data-k="rel1">%s</a>' % t["rel1"])
    P.append('<a href="/near/seoul/myeongdong-namdaemun/" data-lh="near" data-k="rel2">%s</a>' % t["rel2"])
    P.append('<a href="/tools/day-route/" data-k="rel3">%s</a>' % t["rel3"])
    P.append('<a href="/tools/night-arrival/" data-k="rel4">%s</a>' % t["rel4"])
    P.append('<a href="/hub/nearby/" data-lh="hub" data-k="rel5">%s</a>' % t["rel5"])
    P.append('<a href="/tools/" data-k="rel6">%s</a>' % t["rel6"])
    P.append("</div></section>")

    # one CTA, and it is the free internal one: no affiliate link on this page
    P.append('<section class="panel gap" id="next">')
    P.append('<div class="cta"><div class="lab" data-k="cta_label">%s</div>'
             '<a class="cta-a" href="/hub/nearby/">'
             '<b data-k="cta_b">%s</b><span data-k="cta_s">%s</span></a>'
             '<p data-k="cta_p">%s</p></div>'
             % (t["cta_label"], t["cta_b"], t["cta_s"], t["cta_p"]))
    P.append("</section>")
    return "\n".join(P)


CSS = """
:root{--ink:#2b2620;--ink2:#5c5348;--line:#ece3d7;--bg:#fcfaf7;--card:#fff;--brand:#3f6b55;--gold:#a9791c;--warn:#a9512c;--warnbg:#fbeee6;--ok:#2f5544;--okbg:#e4efe7}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-size:16px;line-height:1.55;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Hiragino Sans","PingFang SC","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased}
.wrap{max-width:760px;margin:0 auto;padding:16px 14px 40px}
.kicker{font-size:11.5px;letter-spacing:.04em;color:var(--ink2);line-height:1.45}
h1{font-size:1.4rem;line-height:1.28;margin:.35em 0 .4em;letter-spacing:-.01em}
.sub{color:var(--ink2);font-size:.93rem;margin:0 0 14px}
h2{font-size:1.02rem;margin:0 0 8px;line-height:1.35}
.lead{font-size:.84rem;color:var(--ink2);margin:0 0 10px}
.langs{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 14px}
.langs button{font:inherit;font-size:12px;padding:4px 10px;border:1px solid var(--line);background:#fff;color:var(--ink2);border-radius:999px;cursor:pointer}
.langs button[aria-pressed=true]{background:var(--brand);border-color:var(--brand);color:#fff;font-weight:700}
.panel{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 13px 15px;margin:0 0 13px}
.bands{display:grid;gap:8px}
.jump{margin:10px 0 0}
.jump a{display:inline-block;font-size:.84rem;font-weight:700;color:var(--brand);text-decoration:none;border:1px solid var(--line);border-radius:10px;padding:8px 11px;background:#fffdfa}
.band{border:1px solid var(--line);border-radius:11px;padding:10px 11px;background:#fffdfa}
.band .bt{font-weight:800;font-size:.92rem;color:var(--brand);line-height:1.35}
.band.b3 .bt{color:var(--warn)}
.band p{margin:3px 0 0;font-size:.82rem;color:var(--ink2)}
.lbl{display:block;font-size:.78rem;font-weight:700;color:var(--ink2);margin:14px 0 6px}
.chips{display:flex;gap:6px;flex-wrap:wrap}
.chips button{font:inherit;font-size:.8rem;font-weight:700;padding:7px 10px;border:1px solid var(--line);background:#fff;border-radius:999px;cursor:pointer;color:var(--ink);text-align:left;line-height:1.3}
.chips button[aria-pressed=true]{border-color:var(--brand);background:#eef4f0;box-shadow:inset 0 0 0 1px var(--brand)}
.seg{display:flex;gap:6px}
.seg button{flex:1;font:inherit;font-size:.85rem;padding:9px 4px;border:1px solid var(--line);background:#fff;border-radius:10px;cursor:pointer;color:var(--ink)}
.seg button[aria-pressed=true]{border-color:var(--brand);background:#eef4f0;font-weight:700;box-shadow:inset 0 0 0 1px var(--brand)}
.out{margin:16px 0 0}
.best{background:linear-gradient(135deg,#3f6b55,#2f5343);color:#fff;border-radius:13px;padding:12px 13px;margin:0 0 8px}
.best .k{font-size:.7rem;letter-spacing:.05em;text-transform:uppercase;opacity:.85}
.best .v{font-size:1.05rem;font-weight:800;line-height:1.3;margin:2px 0 0}
.how{font-size:.84rem;color:var(--ink2);margin:0 0 6px}
ol.steps{margin:4px 0 0;padding-left:20px;font-size:.82rem;color:var(--ink)}
ol.steps li{margin:5px 0}
.note{font-size:.74rem;color:var(--ink2);margin:10px 0 0;line-height:1.5}
table.mt{width:100%;border-collapse:collapse;font-size:.76rem}
table.mt th,table.mt td{text-align:left;padding:7px 5px;border-bottom:1px solid var(--line);vertical-align:top}
table.mt th{background:#f8f2e7;color:var(--ink2);font-size:.7rem;font-weight:700}
table.mt td b{display:block;font-size:.78rem}
table.mt td .dim{display:block;color:var(--ink2);font-size:.7rem;line-height:1.4;margin-top:2px}
table.mt td .dim2{display:block;color:#8a7f70;font-size:.66rem;line-height:1.4;margin-top:1px}
.bul{margin:6px 0 0;padding-left:18px;font-size:.85rem}
.bul li{margin:6px 0}
.bul.small{font-size:.79rem}
.chk{display:grid;gap:9px;margin-top:4px}
.ci{display:flex;gap:9px}
.ci .cn{flex:0 0 22px;height:22px;border-radius:50%;background:var(--brand);color:#fff;font-size:.75rem;font-weight:800;display:flex;align-items:center;justify-content:center}
.ci p{margin:1px 0 0;font-size:.83rem;color:var(--ink2)}
.ci p b{color:var(--ink)}
details{border-bottom:1px solid var(--line);padding:8px 0}
details:last-child{border-bottom:0}
summary{font-size:.87rem;font-weight:700;cursor:pointer;line-height:1.4}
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
 table.mt{font-size:.73rem}
 table.mt th,table.mt td{padding:6px 4px}
}
"""

JS = r"""
(function(){
var I18N=__I18N__, META=__META__, RULES=__RULES__, STEPSFOR=__STEPSFOR__;
var LANG='en', st={ch:'catchtable', kr:0, card:1};
function T(k){var d=I18N[LANG]||{};return d[k]!==undefined?d[k]:(I18N.en[k]!==undefined?I18N.en[k]:k);}
function ans(ch,kr,card){
  for(var i=0;i<RULES.length;i++){var r=RULES[i];
    if(r[0]===ch&&r[1]===kr&&r[2]===card)return r[3];}
  return 'unknown';
}
function render(){
  var out=document.getElementById('out');if(!out)return;
  var key=ans(st.ch,st.kr,st.card), sk=STEPSFOR[st.ch]||'catch', h='';
  h+='<div class="best"><div class="k">'+T('res_k')+'</div><div class="v">'+T('rt_'+key)+'</div></div>';
  h+='<p class="how">'+T('rb_'+key)+'</p>';
  h+='<p class="lbl">'+T('sh_'+sk)+'</p><ol class="steps">';
  for(var i=1;i<=3;i++)h+='<li>'+T('st_'+sk+i)+'</li>';
  h+='</ol>';
  out.innerHTML=h;
}
function paint(){
  document.documentElement.lang=(LANG==='tw')?'zh-Hant':(LANG==='cn'?'zh-Hans':LANG);
  var nodes=document.querySelectorAll('[data-k]');
  for(var i=0;i<nodes.length;i++){
    var el=nodes[i],k=el.getAttribute('data-k'),v=(I18N[LANG]&&I18N[LANG][k]!==undefined)?I18N[LANG][k]:null;
    if(v===null)continue;
    el.innerHTML=v;
  }
  var LH={near:{en:'/near/seoul/myeongdong-namdaemun/',ja:'/ja/near/seoul/myeongdong-namdaemun/',tw:'/tw/near/seoul/myeongdong-namdaemun/',cn:'https://cn.koreatravelbible.com/near/seoul/myeongdong-namdaemun/',es:'/es/near/seoul/myeongdong-namdaemun/'},
          hub:{en:'/hub/nearby/',ja:'/hub/nearby/ja/',tw:'/hub/nearby/tw/',cn:'https://cn.koreatravelbible.com/hub/nearby/cn/',es:'/hub/nearby/es/'}};
  var lh=document.querySelectorAll('[data-lh]');
  for(var h=0;h<lh.length;h++){var set=LH[lh[h].getAttribute('data-lh')];if(set&&set[LANG])lh[h].setAttribute('href',set[LANG]);}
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
function group(id,attr,setter){
  var bs=document.querySelectorAll('#'+id+' button');
  for(var i=0;i<bs.length;i++)bs[i].addEventListener('click',function(){
    setter(this.getAttribute(attr));
    for(var k=0;k<bs.length;k++)bs[k].setAttribute('aria-pressed',bs[k]===this?'true':'false');
    render();
  });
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
  group('kr','data-kr',function(v){st.kr=+v;});
  group('card','data-card',function(v){st.card=+v;});
  group('channel','data-ch',function(v){st.ch=v;});
  var bs=document.querySelectorAll('.langs button');
  for(var l=0;l<bs.length;l++)bs[l].addEventListener('click',function(){
    LANG=this.getAttribute('data-lang');paint();
    try{var u=new URL(location.href);u.searchParams.set('lang',LANG);history.replaceState(null,'',u);}catch(e){}
  });
  paint();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
"""


def build_global():
    i18n = {lg: {k: v for k, v in T[lg].items() if k not in ("title", "desc", "og")} for lg in LANGS}
    meta = {lg: {"title": T[lg]["title"], "desc": T[lg]["desc"], "og": T[lg]["og"],
                 "locale": {"en": "en_US", "ja": "ja_JP", "tw": "zh_TW", "cn": "zh_CN", "es": "es_ES"}[lg]}
            for lg in LANGS}
    js = (JS.replace("__I18N__", json.dumps(i18n, ensure_ascii=False))
            .replace("__META__", json.dumps(meta, ensure_ascii=False))
            .replace("__RULES__", json.dumps([list(r) for r in RULES], ensure_ascii=False))
            .replace("__STEPSFOR__", json.dumps(STEPS_FOR)))

    t = T["en"]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebApplication",
             "name": "Which Korean restaurant booking app works without a Korean phone number?",
             "url": "https://koreatravelbible.com/tools/booking-app-check/",
             "description": "Pick the app the restaurant uses and whether you have a Korean number and a card issued abroad; "
                            "the page says whether CATCHTABLE Global, Naver Map, the Korean CatchTable or Tabling lets you "
                            "book, queue or only walk in, and what the deposit can cost.",
             "applicationCategory": "TravelApplication",
             "operatingSystem": "Any (web browser)",
             "inLanguage": ["en", "ja", "tw", "cn", "es"],
             "isAccessibleForFree": True,
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"},
             "featureList": ["Which of the four apps takes a booking without a Korean number",
                             "The sign-up wall of CATCHTABLE Global, Naver Map, the Korean CatchTable and Tabling",
                             "Deposit, cancellation and no-show rules, with the legal ceiling",
                             "What still works when the restaurant only takes phone calls"]},
            {"@type": "BreadcrumbList",
             "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Korea Travel Bible",
                  "item": "https://koreatravelbible.com/"},
                 {"@type": "ListItem", "position": 2, "name": "Free travel tools",
                  "item": "https://koreatravelbible.com/tools/"},
                 {"@type": "ListItem", "position": 3, "name": "Korean restaurant booking app check",
                  "item": "https://koreatravelbible.com/tools/booking-app-check/"}]},
            {"@type": "FAQPage",
             "mainEntity": [{"@type": "Question", "name": t["fq%d" % i],
                             "acceptedAnswer": {"@type": "Answer", "text": t["fa%d" % i]}}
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
<link rel="canonical" id="canonical" href="https://koreatravelbible.com/tools/booking-app-check/">
<link rel="alternate" hreflang="en" href="https://koreatravelbible.com/tools/booking-app-check/">
<link rel="alternate" hreflang="ja" href="https://koreatravelbible.com/ja/tools/booking-app-check/">
<link rel="alternate" hreflang="zh-Hant" href="https://koreatravelbible.com/tw/tools/booking-app-check/">
<link rel="alternate" hreflang="es" href="https://koreatravelbible.com/es/tools/booking-app-check/">
<link rel="alternate" hreflang="zh-Hans" href="https://cn.koreatravelbible.com/booking-app-check/">
<link rel="alternate" hreflang="x-default" href="https://koreatravelbible.com/tools/booking-app-check/">
<meta property="og:title" content="{t["og"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://koreatravelbible.com/tools/booking-app-check/">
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
{body_en()}
<footer data-k="foot">{t["foot"]}</footer>
</div>
<script src="/assets/ktb-pass-config.js?v=20261217a"></script>
<script src="/assets/ktb-pdf-track.js?v=20261217a"></script>
<script src="/assets/ktb-track.js?v=20261217a" defer></script>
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
    path = os.path.join(ROOT, "tools", "booking-app-check", "index.html")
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
    for i in range(1, 7):
        rows.append('<tr><td><b>%s</b><span class="dim">%s</span><span class="dim2">%s · %s</span></td>'
                    '<td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (c["n%d" % i], c["g%d" % i], c["l%d" % i], c["b%d" % i],
                       c["k%d" % i], c["c%d" % i], c["d%d" % i]))
    route_rows = [
        ("CATCHTABLE（国际版）", "有 CATCHTABLE 标志",
         "自己订得到", "装 CATCHTABLE: Book Restaurants（开发者 WAD Corp）或开 catchtable.net，用 Google／Apple／LINE／邮箱注册，订金用海外卡付。没有海外卡就挑只排队、不收订金的店。"),
        ("Naver Map", "店家有 Naver 订位",
         "护照认证后可订", "在 Naver 用护照照片加人脸识别认证一次，之后在 Naver Map 里订位、点单、付款。姓名和出生日期要与账号一致。"),
        ("Tabling", "门口有候位平板",
         "手机排不了，到店登记", "Tabling 的App要韩国号码加 PASS／KCB 认证。到店用门口平板或请店员手动登记，有些平板收外国号码。开店时或午后去。"),
        ("KakaoTalk・KakaoMap", "店家页有订位按钮",
         "免费订位可行", "付款走 KakaoPay，需要韩国账户和卡。要收订金的，问店家能否换方式，或改用 CATCHTABLE Global。"),
        ("电话・Instagram 私信", "没有以上任何入口",
         "打电话最稳", "政府调查中 95% 的餐厅用电话接订位。14:00–17:00 打，依序说日期、时间、人数。私信只作书面记录。"),
    ]
    route_html = "\n".join('<tr><td><b>%s</b><span class="v-ok">%s</span><span class="dim">%s</span></td><td>%s</td></tr>'
                           % (a, d, b, e) for a, b, d, e in route_rows)
    dep_items = "\n".join("<li>%s</li>" % c["dep%d" % i] for i in range(1, 7))
    cl_items = "\n".join("<li>%s</li>" % c["cl%d" % i] for i in range(1, 7))
    ask_items = "\n".join("<li>%s</li>" % c["ask%d" % i] for i in range(1, 6))
    faq_items = "\n".join("<li><b>%s</b><br>%s</li>" % (c["fq%d" % i], c["fa%d" % i]) for i in range(1, 6))
    src_items = "\n".join("<li>%s</li>" % c["src%d" % i] for i in range(1, 8))
    # 2027-01-02 (GEO-First P0 #2): the page's own five FAQ pairs become FAQPage
    # JSON-LD next to a WebPage + BreadcrumbList for its cn. canonical.
    cn_ld = cn_tool_schema.script_tag(
        canon="https://cn.koreatravelbible.com/booking-app-check/",
        name=c["title"], desc=c["desc"],
        faqs=[(c["fq%d" % i], c["fa%d" % i]) for i in range(1, 6)],
        crumbs=[("首尔攻略", "https://cn.koreatravelbible.com/"),
                ("免费工具", "https://cn.koreatravelbible.com/tools/"),
                ("韩国餐厅订位App", "https://cn.koreatravelbible.com/booking-app-check/")])

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>{c["title"]}</title>
<meta name="description" content="{c["desc"]}">
<meta name="keywords" content="首尔攻略, 韩国自由行, 韩国餐厅预约, 没有韩国电话号码, CatchTable 外国人, CATCHTABLE Global 中文, 韩国 排队 餐厅, 首尔 订位">
<link rel="canonical" href="https://cn.koreatravelbible.com/booking-app-check/">
<link rel="alternate" hreflang="en" href="https://koreatravelbible.com/tools/booking-app-check/">
<link rel="alternate" hreflang="ja" href="https://koreatravelbible.com/ja/tools/booking-app-check/">
<link rel="alternate" hreflang="zh-Hant" href="https://koreatravelbible.com/tw/tools/booking-app-check/">
<link rel="alternate" hreflang="es" href="https://koreatravelbible.com/es/tools/booking-app-check/">
<link rel="alternate" hreflang="zh-Hans" href="https://cn.koreatravelbible.com/booking-app-check/">
<link rel="alternate" hreflang="x-default" href="https://koreatravelbible.com/tools/booking-app-check/">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Korea Travel Bible · 首尔攻略">
<meta property="og:title" content="{c["og"]}">
<meta property="og:description" content="{c["desc"]}">
<meta property="og:url" content="https://cn.koreatravelbible.com/booking-app-check/">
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
h1{{font-size:1.36rem;line-height:1.3;margin:.35em 0 .4em}}
.sub{{color:var(--ink2);font-size:.93rem;margin:0 0 14px}}
.panel{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 13px;margin:0 0 13px}}
h2{{font-size:1rem;margin:0 0 8px}}
p.lead{{font-size:.84rem;color:var(--ink2);margin:0 0 9px}}
table{{width:100%;border-collapse:collapse;font-size:.76rem;margin:4px 0 0;table-layout:fixed}}
th,td{{text-align:left;padding:7px 5px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{background:#f8f2e7;color:var(--ink2);font-size:.7rem;font-weight:700}}
td b{{color:var(--brand);display:block;font-size:.78rem}}
td .dim{{display:block;color:var(--ink2);font-size:.7rem;line-height:1.4;margin-top:2px}}
td .dim2{{display:block;color:#8a7f70;font-size:.66rem;line-height:1.4;margin-top:1px}}
td.v-ok, span.v-ok{{color:var(--ok);font-weight:700}}
td span.v-ok{{display:block;font-size:.74rem;margin-top:2px}}
td span.dim{{display:block;color:var(--ink2);font-size:.7rem;line-height:1.4;margin-top:2px}}
.band{{border:1px solid var(--line);border-radius:11px;padding:10px;margin:0 0 8px;background:#fffdfa}}
.band .bt{{font-weight:800;font-size:.9rem;color:var(--brand)}}
.band p{{margin:3px 0 0;font-size:.82rem;color:var(--ink2)}}
.band.warnb{{border-color:#f0d3c2;background:var(--warnbg)}}
.band.warnb .bt{{color:var(--warn)}}
ul{{margin:6px 0 0;padding-left:18px;font-size:.85rem}}
li{{margin:6px 0}}
.tip{{font-size:.74rem;color:var(--ink2);margin:9px 0 0;line-height:1.5}}
.cta{{display:block;text-decoration:none;background:var(--brand);color:#fff;border-radius:10px;padding:11px 13px;margin:10px 0 0}}
.cta b{{display:block;font-size:.95rem}}
.cta span{{display:block;font-size:.75rem;opacity:.93;margin-top:3px}}
.rel a{{display:inline-block;margin:4px 10px 0 0;font-size:.82rem;color:var(--brand)}}
footer{{font-size:.74rem;color:var(--ink2);line-height:1.55}}
</style>
<link rel="manifest" href="/cn/manifest-cn.json"><link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png"><meta name="apple-mobile-web-app-title" content="首尔攻略"><meta name="mobile-web-app-capable" content="yes"><link rel="stylesheet" href="/assets/ktb-install.css?v={VER}"><meta name="twitter:card" content="summary_large_image"><script defer src="/assets/ktb-analytics.js?v={VER}"></script></head>
<body>
<div class="wrap">
<div class="kicker">{c["kick"]}</div>
<h1>{c["h1"]}</h1>
<p class="sub">{c["sub"]}</p>

<div class="panel">
<h2>先看三行</h2>
<div class="band"><div class="bt">{c["s1t"]}</div><p>{c["s1b"]}</p></div>
<div class="band"><div class="bt">{c["s2t"]}</div><p>{c["s2b"]}</p></div>
<div class="band warnb"><div class="bt">{c["s3t"]}</div><p>{c["s3b"]}</p></div>
</div>

<div class="panel">
<h2>{c["tab_h"]}</h2>
<p class="lead">{c["tab_lead"]}</p>
<table>
<colgroup><col style="width:40%"><col style="width:17%"><col style="width:21%"><col style="width:22%"></colgroup>
<thead><tr><th>{c["th_app"]}</th><th>{c["th_num"]}</th><th>{c["th_card"]}</th><th>{c["th_dep"]}</th></tr></thead>
<tbody>
{''.join(rows)}
</tbody>
</table>
<p class="tip">{c["tab_note"]}</p>
</div>

<div class="panel">
<h2>你的餐厅用哪个入口（本页没有脚本，下表是固定对照）</h2>
<p class="lead">在门口看到的标识或按钮，决定你能不能自己订。</p>
<table>
<colgroup><col style="width:40%"><col style="width:60%"></colgroup>
<thead><tr><th>入口</th><th>怎么做</th></tr></thead>
<tbody>
{route_html}
</tbody>
</table>
</div>

<div class="panel">
<h2>{c["dep_h"]}</h2>
<p class="lead">{c["dep_lead"]}</p>
<ul>
{dep_items}
</ul>
</div>

<div class="panel">
<h2>{c["cl_h"]}</h2>
<p class="lead">{c["cl_lead"]}</p>
<ul>
{cl_items}
</ul>
</div>

<div class="panel">
<h2>{c["ask_h"]}</h2>
<ul>
{ask_items}
</ul>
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

<div class="panel">
<h2>{c["cta_label"]}</h2>
<a class="cta" href="/hub/nearby/cn/"><b>免费：附近 109 处核实地点（第一天路线 7 处免费）</b><span>营业时间与价格一起看，不用邮箱、不用注册。</span></a>
<p class="tip">在地图上一点就到，不用下载任何文件。</p>
</div>

<div class="panel rel">
<h2>{c["rel_h"]}</h2>
<a href="https://koreatravelbible.com/tools/order-card/">{c["rel1"]}</a>
<a href="https://cn.koreatravelbible.com/near/seoul/myeongdong-namdaemun/">{c["rel2"]}</a>
<a href="https://cn.koreatravelbible.com/hub/nearby/">109 个地点的地图</a>
<a href="https://koreatravelbible.com/tools/booking-app-check/">互动版（按你的条件判断）</a>
</div>

<footer>{c["foot"]}</footer>
</div>
<script src="/assets/ktb-install.js?v=20261226a" defer></script></body>
</html>
"""
    path = os.path.join(ROOT, "cn", "booking-app-check", "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("wrote", path, len(html), "bytes")


if __name__ == "__main__":
    check_copy()
    build_global()
    build_cn()
