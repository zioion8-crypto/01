#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds /tools/night-arrival/ (five languages in one page) and the script-free
Simplified Chinese mirror /cn/night-arrival/.

    python3 scripts/build_night_arrival.py

English is written into the HTML so the page says something without JavaScript;
the ja/tw/cn/es editions are swapped in by the page script from the same copy
table, the way /tools/airport-transfer/ does it.
"""
import datetime
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from night_arrival_data import (  # noqa: E402
    AREX, NIGHT, ZONES, SUBWAY_FARE, t2m, m2t, gap,
)
from night_arrival_text_en import TEXT as EN  # noqa: E402
from night_arrival_text_ja_tw_cn_es import TEXT as OTHER  # noqa: E402
import cn_tool_schema  # noqa: E402  (GEO-First P0 #2: zh-Hans JSON-LD)

T = {"en": EN["en"]}
T.update(OTHER)
LANGS = ["en", "ja", "tw", "cn", "es"]

# date-derived browser cache stamp, same rule as the other tool generators
# (ASSET_VER = <run date>a).  The daily rollover bumps older stamps to the day's.
VER = datetime.date.today().strftime("%Y%m%d") + "a"
# 816: the transit-fare banner reads window.KTB_TRANSIT_DATA; both appends were
# made to the live pages by hand and are kept here so a rebuild does not drop them.
TRANSIT_JS = ('<script>window.KTB_TRANSIT_DATA={"baseFare":1550,"climate1Day":5000,'
              '"breakEvenRides":4,"asOf":"2026-12-25",'
              '"source":"official fare notice (check before travel)"};</script>')
TOOL_TOP_JS = '<script src="/assets/ktb-tool-top.js?v=%s" defer></script>' % VER
ANALYTICS_JS = '<script defer src="/assets/ktb-analytics.js?v=%s"></script>' % VER

STOP = {
    "en": {"mapo": "Mapo Station", "seoul": "Seoul Station", "euljiro": "Euljiro 1-ga",
           "ddp": "Dongdaemun DDP", "hongdae": "Hongdae", "gwanghwamun": "Gwanghwamun (Four Seasons)",
           "heungin": "Heunginjimun", "cheongnyangni": "Cheongnyangni", "seorae": "Seorae Village",
           "coex": "COEX", "jamsil": "Jamsil Lotte World", "gangbyeon": "Gangbyeon Station",
           "gwangnaru": "Gwangnaru Station", "songjeong": "Songjeong Station", "yeomchang": "Yeomchang Station",
           "gangnamterm": "Gangnam Express Bus Terminal"},
    "ja": {"mapo": "麻浦駅", "seoul": "ソウル駅", "euljiro": "乙支路入口",
           "ddp": "東大門DDP", "hongdae": "弘大入口", "gwanghwamun": "光化門（フォーシーズンズ）",
           "heungin": "興仁之門", "cheongnyangni": "清涼里", "seorae": "ソレマウル",
           "coex": "COEX", "jamsil": "蚕室ロッテワールド", "gangbyeon": "江辺駅",
           "gwangnaru": "広ナル駅", "songjeong": "松汀駅", "yeomchang": "塩倉駅",
           "gangnamterm": "江南高速バスターミナル"},
    "tw": {"mapo": "麻浦站", "seoul": "首爾站", "euljiro": "乙支路入口",
           "ddp": "東大門DDP", "hongdae": "弘大入口", "gwanghwamun": "光化門（四季酒店）",
           "heungin": "興仁之門", "cheongnyangni": "清涼里", "seorae": "瑞草村",
           "coex": "COEX", "jamsil": "蠶室樂天世界", "gangbyeon": "江邊站",
           "gwangnaru": "廣渡口站", "songjeong": "松汀站", "yeomchang": "鹽倉站",
           "gangnamterm": "江南高速巴士客運站"},
    "cn": {"mapo": "麻浦站", "seoul": "首尔站", "euljiro": "乙支路入口",
           "ddp": "东大门DDP", "hongdae": "弘大入口", "gwanghwamun": "光化门（四季酒店）",
           "heungin": "兴仁之门", "cheongnyangni": "清凉里", "seorae": "瑞草村",
           "coex": "COEX", "jamsil": "蚕室乐天世界", "gangbyeon": "江边站",
           "gwangnaru": "广渡口站", "songjeong": "松汀站", "yeomchang": "盐仓站",
           "gangnamterm": "江南高速巴士客运站"},
    "es": {"mapo": "Mapo", "seoul": "Estación de Seúl", "euljiro": "Euljiro 1-ga",
           "ddp": "Dongdaemun DDP", "hongdae": "Hongdae", "gwanghwamun": "Gwanghwamun (Four Seasons)",
           "heungin": "Heunginjimun", "cheongnyangni": "Cheongnyangni", "seorae": "Seorae Village",
           "coex": "COEX", "jamsil": "Jamsil Lotte World", "gangbyeon": "Gangbyeon",
           "gwangnaru": "Gwangnaru", "songjeong": "Songjeong", "yeomchang": "Yeomchang",
           "gangnamterm": "Terminal de autobuses de Gangnam"},
}
STOP_KEY = {v_en: k for k, v_en in STOP["en"].items()}
ROUTE_TERMINUS = {"N6701": "ddp", "N6002": "cheongnyangni", "N6703": "gwangnaru", "N6000": "gangnamterm"}
# minutes the all-stop train needs from each terminal before Seoul Station
STOP_OFFSET = {"hongdae": 8, "mapo": 4}


def won(n):
    return "\u20a9" + format(n, ",")


def gap_of(route, term):
    """(last departure before the empty window, first one after it)"""
    mins = [t2m(x) for x in route[term]]
    for a, b in zip(mins, mins[1:]):
        if b - a >= 90:
            return m2t(a), m2t(b)
    return mins[-1], mins[-1]


DEAD = {}
for term in ("t1", "t2"):
    lasts = [t2m(gap_of(r, term)[0]) for r in NIGHT]
    firsts = [t2m(gap_of(r, term)[1]) for r in NIGHT]
    DEAD[term] = (m2t(max(lasts)), m2t(min(firsts)))


def zone_stop(z):
    """stop key and minutes from T1 for the zone's night-bus stop"""
    if not z["stop"]:
        return None, None
    key = STOP_KEY[z["stop"]]
    for r in NIGHT:
        if r["no"] != z["bus"]:
            continue
        for name, mins in r["stops"]:
            if name == z["stop"]:
                return key, mins
    return key, None


# ---------------------------------------------------------------------------
# static English body
# ---------------------------------------------------------------------------
def master_rows():
    """(kind, label key, sub key, T1 cell, T2 cell, fare, time cell html, attrs)"""
    rows = []
    rows.append(("express", "m_exp", "m_exp_s",
                 AREX["express"]["t1"]["last"], AREX["express"]["t2"]["last"],
                 won(AREX["express"]["adult"]),
                 '<span data-stop="seoul">Seoul Station</span> \u00b7 43 <span data-k="min">min</span> / 51 <span data-k="min">min</span>', {}))
    rows.append(("allstop", "m_all", "m_all_s",
                 AREX["allstop"]["t1"]["last_seoul"], AREX["allstop"]["t2"]["last_seoul"],
                 "%s / %s" % (won(AREX["allstop"]["fare"]["t1"]), won(AREX["allstop"]["fare"]["t2"])),
                 '<span data-stop="seoul">Seoul Station</span> \u00b7 59 / 66 <span data-k="min">min</span>', {}))
    rows.append(("dmc", "m_dmc", "m_dmc_s",
                 AREX["allstop"]["t1"]["last_any"], AREX["allstop"]["t2"]["last_any"],
                 "%s / %s" % (won(AREX["allstop"]["fare"]["t1"]), won(AREX["allstop"]["fare"]["t2"])),
                 'Digital Media City', {}))
    for r in NIGHT:
        a, b = gap_of(r, "t1")
        a2, b2 = gap_of(r, "t2")
        parts = []
        for name, mins in r["stops"][:2]:
            parts.append('<span data-stop="%s">%s</span> %d' % (STOP_KEY[name], name, mins))
        rows.append(("bus", "n_bus", None, "%s \u2192 %s" % (a, b), "%s \u2192 %s" % (a2, b2),
                     won(r["fare"]), " \u00b7 ".join(parts) + ' <span data-k="min">min</span>',
                     {"no": r["no"]}))
    rows.append(("taxifix", "m_taxi_fix", None, "24 h", "24 h",
                 "%s\u2013%s" % (won(75000), won(95000)), "40\u201370 <span data-k=\"min\">min</span>", {}))
    rows.append(("taximeter", "m_taxi_meter", None, "24 h", "24 h",
                 "+20% / +40%", "40\u201370 <span data-k=\"min\">min</span>", {}))
    return rows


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

    # master table
    P.append('<section class="panel" id="table">')
    P.append('<h2 data-k="tab_h">%s</h2>' % t["tab_h"])
    P.append('<div class="tscroll"><table class="mt"><thead><tr>'
             '<th data-k="th_mode">%s</th><th data-k="th_t1">%s</th><th data-k="th_t2">%s</th>'
             '<th data-k="th_fare">%s</th><th data-k="th_to">%s</th></tr></thead><tbody>'
             % (t["th_mode"], t["th_t1"], t["th_t2"], t["th_fare"], t["th_to"]))
    for kind, namek, subk, t1, t2, fare, to, attrs in master_rows():
        no = attrs.get("no", "")
        b = '<b data-k="%s"%s>%s</b>' % (namek, (' data-no="%s"' % no) if no else "",
                                         t[namek].replace("{no}", no))
        small = ('<small data-k="%s">%s</small>' % (subk, t[subk])) if subk else ""
        P.append('<tr class="k-%s"><td data-lk="th_mode" data-l="%s"><span class="v">%s%s</span></td>'
                 '<td data-lk="th_t1" data-l="%s"><span class="v">%s</span></td>'
                 '<td data-lk="th_t2" data-l="%s"><span class="v">%s</span></td>'
                 '<td data-lk="th_fare" data-l="%s"><span class="v">%s</span></td>'
                 '<td data-lk="th_to" data-l="%s"><span class="v">%s</span></td></tr>'
                 % (kind, t["th_mode"], b, small, t["th_t1"], t1, t["th_t2"], t2,
                    t["th_fare"], fare, t["th_to"], to))
    P.append("</tbody></table></div>")
    P.append('<p class="foot" data-k="tab_note">%s</p>' % t["tab_note"])
    P.append("</section>")

    # checklist
    P.append('<section class="panel" id="checklist">')
    P.append('<h2 data-k="chk_h">%s</h2><div class="chk">' % t["chk_h"])
    for i in range(1, 6):
        P.append('<div class="ci"><div class="cn">%d</div><div><b data-k="chk%dt">%s</b>'
                 '<p data-k="chk%db">%s</p></div></div>'
                 % (i, i, t["chk%dt" % i], i, t["chk%db" % i]))
    P.append("</div></section>")

    # calculator
    P.append('<section class="panel calc" id="calc">')
    P.append('<h2 data-k="calc_h">%s</h2><p class="lead" data-k="calc_note">%s</p>'
             % (t["calc_h"], t["calc_note"]))
    P.append('<span class="lbl" data-k="l_term">%s</span>' % t["l_term"])
    P.append('<div class="seg" id="term" role="group">'
             '<button type="button" data-term="t1" aria-pressed="true">Incheon T1</button>'
             '<button type="button" data-term="t2" aria-pressed="false">Incheon T2</button></div>')
    P.append('<div class="two">')
    P.append('<div><label class="lbl" for="land" data-k="l_land">%s</label>'
             '<input id="land" type="time" value="22:30" step="300"></div>' % t["l_land"])
    P.append('<div><label class="lbl" for="clear" data-k="l_clear">%s</label>'
             '<select id="clear"><option value="30" data-k="c30">%s</option>'
             '<option value="45" selected data-k="c45">%s</option>'
             '<option value="60" data-k="c60">%s</option></select></div>'
             % (t["l_clear"], t["c30"], t["c45"], t["c60"]))
    P.append("</div>")
    P.append('<label class="lbl" for="dest" data-k="l_dest">%s</label>' % t["l_dest"])
    opts = "".join('<option value="%s"%s>%s</option>'
                   % (z["id"], " selected" if z["id"] == "myeongdong" else "", t["z_" + z["id"]])
                   for z in ZONES)
    P.append('<select id="dest">%s</select>' % opts)
    P.append('<div class="out" id="out" aria-live="polite"></div>')
    P.append('<!-- KTB-TOOLCTA (2026-12-13, Jije audit §3): the tool had no pass link at all.\n     The three tiers that used to live here opened a Creem checkout; since 2026-12-14\n     the slot is a free card (assets/ktb-tool-pass-cta.js). -->\n<section id="ktbToolCta" data-ktb-cta="night-arrival" hidden></section>')
    P.append('<p class="foot" data-k="calc_foot">%s</p>' % t["calc_foot"])
    P.append("</section>")

    # per terminal
    for term in ("t1", "t2"):
        P.append('<section class="panel" id="%s">' % ("terminal-1" if term == "t1" else "terminal-2"))
        P.append('<h2 data-k="%s_h">%s</h2><ul class="bul">' % (term, t[term + "_h"]))
        for i in (1, 2, 3):
            P.append('<li data-k="%s_b%d">%s</li>' % (term, i, t[term + "_b%d" % i]))
        P.append("</ul></section>")

    # night bus cards
    P.append('<section class="panel" id="night-bus">')
    P.append('<h2 data-k="bus_h">%s</h2><p class="lead" data-k="bus_p">%s</p>'
             % (t["bus_h"], t["bus_p"]))
    P.append('<h3 data-k="tb_h">%s</h3>' % t["tb_h"])
    P.append('<p class="lead" data-k="tb_note">%s</p>' % t["tb_note"])
    P.append('<div class="routes">')
    for r in NIGHT:
        stops = " \u00b7 ".join('<span data-stop="%s">%s</span> %d' % (STOP_KEY[n], n, m)
                                for n, m in r["stops"])
        P.append('<div class="route"><div class="rh"><b>%s</b>'
                 '<span><span data-stop="%s">%s</span></span><i>%s</i></div>'
                 '<div class="rl"><span>T1</span><b>%s</b></div>'
                 '<div class="rl"><span>T2</span><b>%s</b></div>'
                 '<div class="rs">%s <small data-k="min">min</small></div></div>'
                 % (r["no"], ROUTE_TERMINUS[r["no"]], STOP["en"][ROUTE_TERMINUS[r["no"]]],
                    won(r["fare"]),
                    " \u00b7 ".join(r["t1"]), " \u00b7 ".join(r["t2"]), stops))
    P.append("</div>")
    P.append('<h3 data-k="bus_buy_h">%s</h3><ul class="bul">' % t["bus_buy_h"])
    for i in (1, 2, 3, 4):
        P.append('<li data-k="bus_b%d">%s</li>' % (i, t["bus_b%d" % i]))
    P.append("</ul>")
    P.append('<div class="warn"><b style="display:block;margin-bottom:3px" data-k="myeongdong_h">%s</b>'
             '<span data-k="myeongdong_p">%s</span></div>'
             % (t["myeongdong_h"], t["myeongdong_p"]))
    # a landing just past midnight belongs to the previous night's room; the
    # written hold request sits next to the night bus guidance.
    P.append('<div class="warn"><b style="display:block;margin-bottom:3px" data-k="midnight_h">%s</b>'
             '<span data-k="midnight_p">%s</span></div>'
             % (t["midnight_h"], t["midnight_p"]))
    P.append('<div class="warn hold" data-k="hold_line">%s</div>' % t["hold_line"])
    P.append("</section>")

    # gap + affiliate CTA
    P.append('<section class="panel gap" id="gap">')
    P.append('<h2 data-k="gap_h">%s</h2><p class="lead" data-k="gap_p">%s</p>'
             % (t["gap_h"], t["gap_p"]))
    P.append('<div class="two-col">')
    P.append('<div class="opt"><h3 data-k="gapa_h">%s</h3><p data-k="gapa_p">%s</p></div>'
             % (t["gapa_h"], t["gapa_p"]))
    P.append('<div class="opt"><h3 data-k="gapb_h">%s</h3><p data-k="gapb_p">%s</p></div>'
             % (t["gapb_h"], t["gapb_p"]))
    P.append("</div>")
    P.append('<div class="cta"><div class="lab" data-k="cta_label">%s</div>'
             '<a class="cta-a" href="https://tp.st/UGLqaGLU" target="_blank" rel="noopener sponsored" '
             'data-ktb-partner="welcome-pickups"><b data-k="cta_title">%s</b>'
             '<span data-k="cta_sub">%s</span></a>'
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
    for i in range(1, 6):
        P.append('<li data-k="src%d">%s</li>' % (i, t["src%d" % i]))
    P.append('</ul><p class="foot" data-k="src_note">%s</p></section>' % t["src_note"])

    # related
    P.append('<section class="panel" id="related">')
    P.append('<h2 data-k="rel_h">%s</h2><div class="rel">' % t["rel_h"])
    P.append('<a href="/tools/airport-transfer/" data-k="rel1">%s</a>' % t["rel1"])
    P.append('<a href="/en/arrival/" data-lh="arrival" data-k="rel2">%s</a>' % t["rel2"])
    P.append('<a href="/alerts/" data-k="rel3">%s</a>' % t["rel3"])
    P.append('<a href="/near/seoul/euljiro/" data-lh="near" data-k="rel4">%s</a>' % t["rel4"])
    P.append('<a href="/hub/nearby/" data-k="rel5">%s</a>' % t["rel5"])
    P.append('<a href="/tools/locker-fit/" data-k="rel6">%s</a>' % t["rel6"])
    P.append("</div></section>")
    return "\n".join(P)


CSS = """
:root{--ink:#2b2620;--ink2:#5c5348;--line:#ece3d7;--bg:#fcfaf7;--card:#fff;--brand:#3f6b55;--gold:#a9791c;--warn:#a9512c;--warnbg:#fbeee6}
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
.seg{display:flex;gap:6px}
.seg button{flex:1;font:inherit;font-size:.85rem;padding:9px 4px;border:1px solid var(--line);background:#fff;border-radius:10px;cursor:pointer;color:var(--ink)}
.seg button[aria-pressed=true]{border-color:var(--brand);background:#eef4f0;font-weight:700;box-shadow:inset 0 0 0 1px var(--brand)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:8px}
select,input[type=time]{width:100%;font:inherit;font-size:.9rem;padding:9px 8px;border:1px solid var(--line);border-radius:10px;background:#fff;color:var(--ink)}
.out{margin:14px 0 0}
.ready{font-size:.82rem;color:var(--ink2);margin:0 0 8px}
.best{background:linear-gradient(135deg,#3f6b55,#2f5343);color:#fff;border-radius:13px;padding:12px 13px;margin:0 0 10px}
.best .k{font-size:.7rem;letter-spacing:.05em;text-transform:uppercase;opacity:.85}
.best .v{font-size:1.08rem;font-weight:800;line-height:1.3;margin:2px 0 0}
.rows{display:grid;gap:7px}
.row{border:1px solid var(--line);border-radius:11px;padding:9px 10px;background:#fff}
.row.ok{border-color:#cfe0d4}
.row.missed{opacity:.72}
.row .rh{display:flex;justify-content:space-between;gap:8px;align-items:baseline}
.row .nm{font-weight:800;font-size:.88rem}
.row .pill{font-size:.66rem;font-weight:800;border-radius:999px;padding:2px 7px;background:#f1ece4;color:var(--ink2);white-space:nowrap}
.row.ok .pill{background:#e4efe7;color:#2f5544}
.row.tight .pill{background:#fbf0d8;color:var(--gold)}
.row.gap .pill{background:#fbeee6;color:var(--warn)}
.row.always .pill{background:#f1ece4;color:var(--ink2)}
.row .meta{display:flex;gap:10px;flex-wrap:wrap;font-size:.76rem;color:var(--ink2);margin-top:3px}
.row .meta b{color:var(--ink)}
.foot{font-size:.74rem;color:var(--ink2);margin:10px 0 0;line-height:1.5}
.tscroll{margin:0 -13px;padding:0 13px;overflow-x:auto;-webkit-overflow-scrolling:touch}
table.mt{width:100%;border-collapse:collapse;font-size:.78rem;min-width:520px}
table.mt th,table.mt td{text-align:left;padding:7px 6px;border-bottom:1px solid var(--line);vertical-align:top}
table.mt th{background:#f8f2e7;color:var(--ink2);font-size:.72rem;font-weight:700;white-space:nowrap}
table.mt td small{display:block;color:var(--ink2);font-size:.7rem;font-weight:400;line-height:1.3}
table.mt td .v{display:block}
table.mt tr.k-bus td:first-child b{color:var(--brand)}
.bul{margin:6px 0 0;padding-left:18px;font-size:.85rem}
.bul li{margin:5px 0}
.bul.small{font-size:.79rem}
.routes{display:grid;gap:8px}
.route{border:1px solid var(--line);border-radius:11px;padding:10px;background:#fffdfa}
.route .rh{display:flex;gap:8px;align-items:baseline;flex-wrap:wrap;margin-bottom:5px}
.route .rh b{font-size:.95rem;color:var(--brand)}
.route .rh span{font-size:.76rem;color:var(--ink2)}
.route .rh i{margin-left:auto;font-style:normal;font-weight:800;font-size:.82rem}
.route .rl{display:flex;gap:8px;font-size:.8rem;padding:2px 0}
.route .rl span{width:22px;color:var(--ink2);font-weight:700;flex:0 0 auto}
.route .rl b{font-weight:600;letter-spacing:.01em}
.route .rs{font-size:.74rem;color:var(--ink2);margin-top:5px;border-top:1px dashed var(--line);padding-top:5px}
.warn{background:var(--warnbg);border:1px solid #f0d3c2;border-radius:10px;padding:10px;font-size:.82rem;color:#6d2f10;margin:11px 0 0}
.warn.hold{margin-top:7px;border-left:4px solid var(--warn);padding:8px 10px;background:#fdf7f2}
.two-col{display:grid;gap:8px}
.opt{border:1px solid var(--line);border-radius:11px;padding:10px 11px;background:#fffdfa}
.opt h3{margin:0 0 4px}
.opt p{margin:0;font-size:.82rem;color:var(--ink2)}
.cta{margin:12px 0 0;border:1px solid var(--line);border-left:5px solid var(--brand);border-radius:12px;padding:11px 12px;background:#fff}
.cta .lab{font-size:.68rem;font-weight:800;letter-spacing:.06em;color:var(--brand);text-transform:uppercase}
.cta-a{display:block;text-decoration:none;background:var(--brand);color:#fff;border-radius:10px;padding:11px 13px;margin:6px 0 0}
.cta-a b{display:block;font-size:.95rem;line-height:1.3}
.cta-a span{display:block;font-size:.75rem;opacity:.93;margin-top:3px}
.cta p{margin:7px 0 0;font-size:.74rem;color:var(--ink2)}
.chk{display:grid;gap:9px}
.ci{display:flex;gap:9px}
.ci .cn{flex:0 0 22px;height:22px;border-radius:50%;background:var(--brand);color:#fff;font-size:.75rem;font-weight:800;display:flex;align-items:center;justify-content:center}
.ci b{font-size:.87rem}
.ci p{margin:2px 0 0;font-size:.8rem;color:var(--ink2)}
details{border-bottom:1px solid var(--line);padding:8px 0}
details:last-child{border-bottom:0}
summary{font-size:.87rem;font-weight:700;cursor:pointer}
details p{margin:6px 0 0;font-size:.82rem;color:var(--ink2)}
.rel{display:grid;gap:7px}
.rel a{display:block;text-decoration:none;color:var(--brand);font-size:.85rem;font-weight:600;border:1px solid var(--line);border-radius:10px;padding:9px 11px;background:#fffdfa}
footer{font-size:.74rem;color:var(--ink2);line-height:1.55;padding:4px 2px 0}
@media (max-width:560px){
 table.mt{min-width:0}
 table.mt thead{display:none}
 table.mt tbody{display:block}
 table.mt tr{display:block;border:1px solid var(--line);border-radius:11px;padding:8px 9px;margin:0 0 8px;background:#fffdfa}
 table.mt td{display:grid;grid-template-columns:84px 1fr;gap:8px;border:0;padding:2px 0;font-size:.8rem;text-align:left}
 table.mt td:first-child{padding:0 0 5px;border-bottom:1px dashed var(--line);margin-bottom:5px;display:block}
 table.mt td::before{content:attr(data-l);color:var(--ink2);font-size:.72rem;line-height:1.4}
 .tscroll{margin:0;padding:0;overflow:visible}
}
"""

JS = r"""
(function(){
var AREX=__AREX__, NIGHT=__NIGHT__, ZONES=__ZONES__, SUB=__SUB__, STOP=__STOP__,
    I18N=__I18N__, META=__META__;
var LANG='en';
function T(k){var d=I18N[LANG]||{};return d[k]!==undefined?d[k]:(I18N.en[k]!==undefined?I18N.en[k]:k);}
function rep(s,o){return String(s).replace(/\{(\w+)\}/g,function(m,k){return o[k]!==undefined?o[k]:m;});}
function t2m(s){var a=String(s).split(':'),h=+a[0];h=(h>=12)?h-12:h+12;return h*60+(+a[1]||0);}
function fmt(v){v=((Math.round(v)%1440)+1440)%1440;var h=Math.floor(v/60),m=v%60;h=(h<12)?h+12:h-12;
  return (h<10?'0':'')+h+':'+(m<10?'0':'')+m;}
function won(n){return '\u20a9'+Number(n).toLocaleString(LANG==='es'?'es-ES':'en-US');}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');}
var st={term:'t1',land:'22:30',clear:45,zone:'myeongdong'};
function zone(id){for(var i=0;i<ZONES.length;i++)if(ZONES[i].id===id)return ZONES[i];return ZONES[0];}
/* the timetable repeats every day: pick the candidate with the shortest wait,
   which is the next departure even when the list crosses midnight */
function nextDep(list,ready){var bw=null,bv=null;
  for(var i=0;i<list.length;i++){var v=t2m(list[i]);var w=((v-ready)%1440+1440)%1440;
    if(bw===null||w<bw){bw=w;bv=v;}}
  return bw===null?null:{v:bv,wait:bw};}

function screen(){
  var z=zone(st.zone), term=st.term, ready=t2m(st.land)+st.clear, rows=[], best=null, nextAny=null;
  var exp=AREX.express[term], all=AREX.allstop[term], lastSeoul=t2m(all.last_seoul);
  var firstAll=t2m(all.first), subFare=z.subway?SUB:0;
  if(z.arex==='seoul'){
    var ex=nextDep(AREX.express.list[term],ready+5);
    var okE=ex!==null&&ex.wait<=240;
    var ea=okE?ex.v+exp.dur+z.subway:null;
    rows.push({k:'m_exp',status:!okE?'missed':(ex.wait<=15?'tight':(ex.wait>90?'gap':'ok')),
      dep:okE?fmt(ex.v):exp.last, arr:ea===null?null:fmt(ea), fare:won(AREX.express.adult+subFare)});
    if(okE&&ex.wait<=60&&(best===null||ea<best.at))best={at:ea,k:'m_exp',t:fmt(ex.v),name:T('m_exp')};
    if(okE&&ex.wait>60&&(nextAny===null||ex.wait<nextAny.w))nextAny={w:ex.wait,t:fmt(ex.v)};
  }
  if(z.arex){
    var off=(z.arex==='hongdae')?8:4;
    var af=(z.arex==='hongdae'?AREX.allstop.fare_hongdae[term]:AREX.allstop.fare[term])+subFare;
    if(ready+5<=lastSeoul){
      var dep1=ready+7;
      var arr=dep1+(all.dur_seoul-off)+z.subway;
      rows.push({k:'m_all',status:((ready+5)>lastSeoul-15?'tight':'ok'),
        dep:'~'+fmt(dep1), arr:fmt(arr), fare:won(af)});
      if(best===null||arr<best.at)best={at:arr,k:'m_all',t:'~'+fmt(dep1),name:T('m_all')};
    }else if(ready>=firstAll-5){
      /* morning: the all-stop runs every 5-10 minutes from the first train */
      var dep2=Math.max(ready+5,firstAll), arr2=dep2+(all.dur_seoul-off)+z.subway;
      rows.push({k:'m_all',status:'ok',dep:'~'+fmt(dep2),arr:fmt(arr2),fare:won(af)});
      if(best===null||arr2<best.at)best={at:arr2,k:'m_all',t:fmt(dep2),name:T('m_all')};
    }else{
      rows.push({k:'m_all',status:'missed',dep:fmt(lastSeoul),arr:null,fare:won(af)});
    }
  }
  if(z.bus&&z.stopKey){
    for(var i=0;i<NIGHT.length;i++){
      if(NIGHT[i].no!==z.bus)continue;
      var r=NIGHT[i];
      var dur=z.stopMin+(term==='t2'?20:0);
      var nd=nextDep(r[term],ready+5);
      var stt,wait=null;
      if(nd===null||nd.wait>300){stt='missed';}
      else{wait=nd.wait;stt=(wait>60)?'gap':((wait<=10)?'tight':'ok');}
      var lastBus=r[term][r[term].length-1];
      rows.push({k:'n_bus',no:r.no,status:stt,dep:(nd===null||stt==='missed')?lastBus:fmt(nd.v),
        arr:(nd===null||stt==='missed')?null:fmt(nd.v+dur),fare:won(r.fare),
        wait:wait===null?null:Math.max(0,Math.round(wait/5)*5),stop:STOP[LANG][z.stopKey],dur:dur});
      if(nd!==null&&(stt==='ok'||stt==='tight')&&(best===null||nd.v+dur<best.at))
        best={at:nd.v+dur,k:'n_bus',t:fmt(nd.v),name:T('n_bus').replace('{no}',r.no)};
      if(stt==='gap'&&(nextAny===null||wait<nextAny.w))nextAny={w:wait,t:fmt(nd.v)};
    }
  }
  rows.push({k:'m_taxi',status:'always',fare:rep(T('taxi_fare'),{fix:won(z.fix),dlx:won(z.dlx)}),drive:z.drive});
  if(ready>lastSeoul&&ready<firstAll){
    rows.push({k:'m_first',status:'ok',dep:all.first,first:[all.first,exp.first],
      arr:fmt(firstAll+(all.dur_seoul-(z.arex==='hongdae'?8:0))+(z.subway||0)),
      fare:won((z.arex==='hongdae'?AREX.allstop.fare_hongdae[term]:AREX.allstop.fare[term]))});
  }
  return {rows:rows,best:best,ready:ready,z:z,nextAny:nextAny};
}

function render(){
  var r=screen(), out=document.getElementById('out');
  if(!out)return;
  var h='<p class="ready">'+rep(T('res_ready'),{t:fmt(r.ready)})+'</p>';
  if(r.best){
    h+='<div class="best"><div class="k">'+T('res_h')+'</div><div class="v">'
      +r.best.name+' \u00b7 '+rep(T('row_leave'),{t:r.best.t})+'</div></div>';
  }else if(r.nextAny){
    h+='<div class="best"><div class="k">'+T('res_h')+'</div><div class="v">'
      +rep(T('res_wait'),{t:r.nextAny.t})+'</div></div>';
  }else{
    h+='<div class="best"><div class="k">'+T('res_h')+'</div><div class="v">'
      +rep(T('res_none'),{z:esc(T('z_'+r.z.id))})+'</div></div>';
  }
  h+='<div class="rows">';
  for(var i=0;i<r.rows.length;i++){
    var row=r.rows[i], meta='', nm;
    if(row.k==='n_bus'){
      nm=T('n_bus').replace('{no}',row.no)+' \u2192 '+row.stop;
      if(row.dep)meta+='<span>'+rep(T('row_leave'),{t:row.dep})+'</span>';
      if(row.arr)meta+='<span>'+rep(T('row_arr'),{t:row.arr})+'</span>';
      if(row.wait)meta+='<span>'+rep(T('row_wait'),{n:row.wait})+'</span>';
      meta+='<span>'+T('fare')+' <b>'+row.fare+'</b></span>';
    }else if(row.k==='m_exp'||row.k==='m_all'){
      nm=T(row.k);
      meta+='<span>'+rep(T('row_leave'),{t:row.dep})+'</span>';
      if(row.arr)meta+='<span>'+rep(T('row_arr'),{t:row.arr})+'</span>';
      meta+='<span>'+T('fare')+' <b>'+row.fare+'</b></span>';
    }else if(row.k==='m_taxi'){
      nm=T('m_taxi');
      meta+='<span>'+row.fare+'</span><span>'+T('m_taxi_s')+'</span>';
    }else{
      nm=T('m_first');
      meta+='<span>'+T('m_first_s').replace('{a}',row.first[0]).replace('{e}',row.first[1])+'</span>';
      if(row.arr)meta+='<span>'+rep(T('row_arr'),{t:row.arr})+'</span>';
      meta+='<span>'+T('fare')+' <b>'+row.fare+'</b></span>';
    }
    h+='<div class="row '+row.status+'"><div class="rh"><span class="nm">'+nm+'</span>'
      +'<span class="pill">'+T('st_'+row.status)+'</span></div><div class="meta">'+meta+'</div></div>';
  }
  out.innerHTML=h+'</div>';
  /* the pass CTA under the last connection quotes the area being slept in */
  try{ if(window.KTB_TOOL_CTA) window.KTB_TOOL_CTA.update({area:T('z_'+r.z.id)}); }catch(e){}
}

function paint(){
  document.documentElement.lang=(LANG==='tw')?'zh-Hant':(LANG==='cn'?'zh-Hans':LANG);
  var nodes=document.querySelectorAll('[data-k]');
  for(var i=0;i<nodes.length;i++){
    var el=nodes[i],k=el.getAttribute('data-k');
    var v=(I18N[LANG]&&I18N[LANG][k]!==undefined)?I18N[LANG][k]:null;
    if(v===null)continue;
    var no=el.getAttribute('data-no');
    if(no)v=v.replace('{no}',no);
    el.innerHTML=v;
  }
  var stops=document.querySelectorAll('[data-stop]');
  for(var s=0;s<stops.length;s++){
    var key=stops[s].getAttribute('data-stop');
    if(STOP[LANG]&&STOP[LANG][key])stops[s].textContent=STOP[LANG][key];
  }
  var labs=document.querySelectorAll('[data-lk]');
  for(var j=0;j<labs.length;j++){
    var e2=labs[j],k2=e2.getAttribute('data-lk');
    var v2=(I18N[LANG]&&I18N[LANG][k2]!==undefined)?I18N[LANG][k2]:null;
    if(v2!==null)e2.setAttribute('data-l',v2.replace(/<[^>]+>/g,''));
  }
  /* the destination list carries proper nouns too */
  var dest=document.getElementById('dest');
  if(dest){for(var d=0;d<dest.options.length;d++){dest.options[d].text=T('z_'+dest.options[d].value);}dest.value=st.zone;}
  /* the related pages exist in every edition: point the link at this language */
  var LH={arrival:{en:'/en/arrival/',ja:'/ja/arrival/',tw:'/tw/arrival/',cn:'https://cn.koreatravelbible.com/arrival/',es:'/es/arrival/'},
          near:{en:'/near/seoul/euljiro/',ja:'/ja/near/seoul/euljiro/',tw:'/tw/near/seoul/euljiro/',cn:'https://cn.koreatravelbible.com/near/seoul/euljiro/',es:'/es/near/seoul/euljiro/'}};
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
/* assets/ktb-tool-pass-cta.js loads after this block: repaint once it is ready so
   the CTA below quotes the area on screen. */
window.addEventListener('ktbcta:ready',function(){try{render();}catch(e){}});

function init(){
  try{
    var q=(location.search.match(/[?&]lang=(en|ja|tw|cn|es)\b/)||[])[1]||(function(){try{var s=(localStorage.getItem('ktb.lang')||localStorage.getItem('ktbhub.lang.v1')||'').toLowerCase();if(s==='zh'||s==='zh-hant'||s==='zh-tw')s='tw';if(s==='zh-hans'||s==='zh-cn')s='cn';return /^(en|ja|tw|cn|es)$/.test(s)?s:'';}catch(e){return '';}})();
    var nl=(navigator.language||'').toLowerCase();
    if(q)LANG=q;
    else if(nl.indexOf('ja')===0)LANG='ja';
    else if(nl.indexOf('zh')===0)LANG=(nl.indexOf('tw')>0||nl.indexOf('hk')>0||nl.indexOf('hant')>0)?'tw':'cn';
    else if(nl.indexOf('es')===0)LANG='es';
  }catch(e){}
  var tb=document.querySelectorAll('#term button');
  for(var i=0;i<tb.length;i++)tb[i].addEventListener('click',function(){
    st.term=this.getAttribute('data-term');
    for(var k=0;k<tb.length;k++)tb[k].setAttribute('aria-pressed',tb[k]===this?'true':'false');
    render();
  });
  var lb=document.querySelectorAll('.langs button');
  for(var j=0;j<lb.length;j++)lb[j].addEventListener('click',function(){
    LANG=this.getAttribute('data-lang');paint();
    try{var u=new URL(location.href);u.searchParams.set('lang',LANG);history.replaceState(null,'',u);}catch(e){}
  });
  var land=document.getElementById('land'), clr=document.getElementById('clear'), dsel=document.getElementById('dest');
  if(land)land.addEventListener('input',function(){st.land=this.value||'22:30';render();});
  if(clr)clr.addEventListener('change',function(){st.clear=+this.value||45;render();});
  if(dsel)dsel.addEventListener('change',function(){st.zone=this.value;render();});
  paint();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
"""


def js_data():
    express_list_t2 = ["05:16", "06:00", "06:30", "07:05", "08:10", "08:47", "09:20", "10:00", "10:30",
                       "11:05", "11:40", "12:20", "12:50", "13:25", "14:00", "14:40", "15:15", "15:45",
                       "16:20", "17:00", "17:36", "18:10", "18:49", "19:25", "20:11", "20:55", "21:50", "22:40"]
    arex = {
        "express": {
            "t1": {"first": AREX["express"]["t1"]["first"], "last": AREX["express"]["t1"]["last"], "dur": 43},
            "t2": {"first": AREX["express"]["t2"]["first"], "last": AREX["express"]["t2"]["last"], "dur": 51},
            "adult": AREX["express"]["adult"],
            "list": {"t2": express_list_t2, "t1": [m2t(t2m(x) + 8) for x in express_list_t2]},
        },
        "allstop": {
            "t1": {"first": AREX["allstop"]["t1"]["first"], "last_seoul": AREX["allstop"]["t1"]["last_seoul"],
                   "last_any": AREX["allstop"]["t1"]["last_any"], "dur_seoul": 59},
            "t2": {"first": AREX["allstop"]["t2"]["first"], "last_seoul": AREX["allstop"]["t2"]["last_seoul"],
                   "last_any": AREX["allstop"]["t2"]["last_any"], "dur_seoul": 66},
            "fare": AREX["allstop"]["fare"],
            "fare_hongdae": AREX["allstop"]["fare_hongdae"],
        },
    }
    night = [{"no": r["no"], "fare": r["fare"], "t1": r["t1"], "t2": r["t2"]} for r in NIGHT]
    zones = []
    for z in ZONES:
        key, mins = zone_stop(z)
        zones.append({"id": z["id"], "zone": z["zone"], "fix": z["fix"], "dlx": z["dlx"],
                      "arex": z["arex"], "subway": z["subway"], "bus": z["bus"],
                      "stopKey": key, "stopMin": mins, "drive": z["drive"]})
    return arex, night, zones


def build_global():
    arex, night, zones = js_data()
    i18n = {lg: {k: v for k, v in T[lg].items() if k not in ("title", "desc", "og")} for lg in LANGS[1:]}
    i18n["en"] = T["en"]
    meta = {lg: {"title": T[lg]["title"], "desc": T[lg]["desc"], "og": T[lg]["og"],
                 "locale": {"en": "en_US", "ja": "ja_JP", "tw": "zh_TW", "cn": "zh_CN", "es": "es_ES"}[lg]}
            for lg in LANGS}
    js = (JS.replace("__AREX__", json.dumps(arex, ensure_ascii=False))
            .replace("__NIGHT__", json.dumps(night, ensure_ascii=False))
            .replace("__ZONES__", json.dumps(zones, ensure_ascii=False))
            .replace("__SUB__", str(SUBWAY_FARE))
            .replace("__STOP__", json.dumps(STOP, ensure_ascii=False))
            .replace("__I18N__", json.dumps(i18n, ensure_ascii=False))
            .replace("__META__", json.dumps(meta, ensure_ascii=False)))

    t = T["en"]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebApplication",
             "name": "Incheon Airport after the last train: night bus, taxi and first train calculator (2026)",
             "url": "https://koreatravelbible.com/tools/night-arrival/",
             "description": "Enter the terminal, the landing time and the area of Seoul: the page returns the last AREX train, night bus and taxi you can still take, with the operators' 2026 times and fares. AREX Express last 22:48 (T1) / 22:40 (T2); all-stop to Seoul Station 23:38 / 23:32; night buses N6701, N6002, N6703 and N6000 until 02:10 (T1) / 01:50 (T2), then a gap until 03:40 (T1) / 03:20 (T2).",
             "applicationCategory": "TravelApplication",
             "operatingSystem": "Any (web browser)",
             "inLanguage": ["en", "ja", "tw", "cn", "es"],
             "isAccessibleForFree": True,
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"},
             "featureList": ["Landing time to last departure, per terminal",
                             "Night buses N6701, N6002, N6703 and N6000 with every departure",
                             "The 02:10-03:40 (T1) / 01:50-03:20 (T2) gap, and what to do in it",
                             "Fixed taxi zone fares and the night meter"]},
            {"@type": "BreadcrumbList",
             "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Korea Travel Bible",
                  "item": "https://koreatravelbible.com/"},
                 {"@type": "ListItem", "position": 2, "name": "Free travel tools",
                  "item": "https://koreatravelbible.com/tools/"},
                 {"@type": "ListItem", "position": 3, "name": "Incheon Airport after the last train",
                  "item": "https://koreatravelbible.com/tools/night-arrival/"}]},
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
<link rel="canonical" id="canonical" href="https://koreatravelbible.com/tools/night-arrival/">
<link rel="alternate" hreflang="en" href="https://koreatravelbible.com/tools/night-arrival/">
<link rel="alternate" hreflang="ja" href="https://koreatravelbible.com/ja/tools/night-arrival/">
<link rel="alternate" hreflang="zh-Hant" href="https://koreatravelbible.com/tw/tools/night-arrival/">
<link rel="alternate" hreflang="es" href="https://koreatravelbible.com/es/tools/night-arrival/">
<link rel="alternate" hreflang="zh-Hans" href="https://cn.koreatravelbible.com/night-arrival/">
<link rel="alternate" hreflang="x-default" href="https://koreatravelbible.com/tools/night-arrival/">
<meta property="og:title" content="{t["og"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://koreatravelbible.com/tools/night-arrival/">
<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-en-1200x630.png">
<meta property="og:site_name" content="Korea Travel Bible">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="ja_JP">
<meta property="og:locale:alternate" content="zh_TW">
<meta property="og:locale:alternate" content="zh_CN">
<meta property="og:locale:alternate" content="es_ES">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
<link rel="stylesheet" href="/assets/ktb-tabbar.css?v={VER}">
<meta name="apple-mobile-web-app-title" content="Korea 109"><link rel="stylesheet" href="/assets/ktb-install.css?v={VER}"><meta name="twitter:card" content="summary_large_image"></head>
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
<script src="/assets/ktb-pdf-track.js?v={VER}"></script>
<script src="/assets/ktb-pass-config.js?v={VER}"></script>
<script src="/assets/ktb-tool-pass-cta.js?v={VER}"></script>
<script>{js}</script>
<script src="/assets/ktb-tabbar.js?v={VER}" defer></script>
<script src="/assets/ktb-static-i18n.js?v={VER}" defer></script>
<!-- 2026-12-15 (P0-1): this page keeps one address, so no link to it carries ?lang=
     any more (robots.txt disallows the query). The language the reader last read is
     remembered in this browser by assets/ktb-lang-link.js, and the tool reads it
     between ?lang= and navigator.language — so a reader who came from /ja/ still
     lands on Japanese, and a first visit still follows the browser. -->
<script src="/assets/ktb-lang-link.js?v={VER}" defer></script>
<script src="/assets/ktb-install.js?v={VER}" defer></script>{TRANSIT_JS}{TOOL_TOP_JS}</body>
</html>
"""
    path = os.path.join(ROOT, "tools", "night-arrival", "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("wrote", path, len(html), "bytes")


# ---------------------------------------------------------------------------
# script-free Simplified Chinese mirror
# ---------------------------------------------------------------------------
def cn_bands():
    return [
        ("~21:30", "AREX 直达（T1 22:48／T2 22:40）或普通车，都来得及", "直达 T1 22:48", "₩13,000"),
        ("21:30–22:10", "直达已经勉强，按普通车安排（往首尔站 T1 23:38／T2 23:32）", "普通车 T1 23:38", "₩4,750"),
        ("22:10–23:20", "普通车末班；赶不上就换深夜大巴 N6701／N6002", "N6701 T1 23:50", "₩18,000"),
        ("23:20–01:40", "4 条深夜大巴（01:40 之前都有班次）", "N6701 T1 01:40", "₩17,000–18,000"),
        ("01:40–%s" % DEAD["t1"][0], "只剩最后一两班（看线路）", "N6000 T1 %s" % DEAD["t1"][0], "₩17,000"),
        ("%s–%s" % DEAD["t1"], "空档：没有巴士也没有列车，只有出租车", "出租车 24 小时", "₩75,000–95,000"),
        ("%s–05:08" % DEAD["t1"][1], "深夜大巴恢复（N6000 %s），或等到首班" % DEAD["t1"][1], "N6000 T1 %s" % DEAD["t1"][1], "₩17,000"),
        ("05:08 之后", "AREX 首班（T2 05:08／T1 05:14；直达 05:16／05:24）", "—", "₩4,750–13,000"),
    ]


def build_cn():
    c = T["cn"]
    s = STOP["cn"]
    band_html = "\n".join(
        '<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in cn_bands())
    bus_html = []
    for r in NIGHT:
        stops = " · ".join("%s %d 分" % (s[STOP_KEY[n]], m) for n, m in r["stops"])
        bus_html.append(
            '<div class="route"><div class="rh"><b>%s</b><span>%s · 成人 %s · 儿童 %s</span></div>'
            '<div class="rl"><span>T1</span><b>%s</b></div>'
            '<div class="rl"><span>T2</span><b>%s</b></div><div class="rs">%s</div></div>'
            % (r["no"], s[ROUTE_TERMINUS[r["no"]]], won(r["fare"]), won(r["child"]),
               " · ".join(r["t1"]), " · ".join(r["t2"]), stops))
    # 2027-01-02 (GEO-First P0 #2): the FAQ this page renders is now also JSON-LD
    # (FAQPage + WebPage + BreadcrumbList for its cn. canonical) — it had none.
    cn_faqs = [(c["q%d" % i], c["a%d" % i]) for i in range(1, 6)]
    cn_ld = cn_tool_schema.script_tag(
        canon="https://cn.koreatravelbible.com/night-arrival/",
        name=c["title"], desc=c["desc"], faqs=cn_faqs,
        crumbs=[("首尔攻略", "https://cn.koreatravelbible.com/"),
                ("免费工具", "https://cn.koreatravelbible.com/tools/"),
                ("仁川机场末班车之后", "https://cn.koreatravelbible.com/night-arrival/")])
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>{c["title"]}</title>
<meta name="description" content="{c["desc"]}">
<meta name="keywords" content="首尔攻略, 韩国自由行, 仁川机场 深夜到达, 仁川机场 末班车, 深夜大巴 N6701, AREX 末班, 仁川机场 到 首尔 出租车">
<link rel="canonical" href="https://cn.koreatravelbible.com/night-arrival/">
<link rel="alternate" hreflang="en" href="https://koreatravelbible.com/tools/night-arrival/">
<link rel="alternate" hreflang="ja" href="https://koreatravelbible.com/ja/tools/night-arrival/">
<link rel="alternate" hreflang="zh-Hant" href="https://koreatravelbible.com/tw/tools/night-arrival/">
<link rel="alternate" hreflang="es" href="https://koreatravelbible.com/es/tools/night-arrival/">
<link rel="alternate" hreflang="zh-Hans" href="https://cn.koreatravelbible.com/night-arrival/">
<link rel="alternate" hreflang="x-default" href="https://koreatravelbible.com/tools/night-arrival/">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Korea Travel Bible · 首尔攻略">
<meta property="og:title" content="{c["og"]}">
<meta property="og:description" content="末班车几点、赶不上怎么办、4 条深夜大巴在哪买票、T1 02:10–03:40／T2 01:50–03:20 的空档怎么过（2026 年 12 月 9 日核对）">
<meta property="og:url" content="https://cn.koreatravelbible.com/night-arrival/">
<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-cn-1200x630.png">
<meta property="og:locale" content="zh_CN">
{cn_ld}
<style>
:root{{--ink:#2b2620;--ink2:#5c5348;--line:#ece3d7;--bg:#fcfaf7;--card:#fff;--brand:#3f6b55;--warn:#a9512c;--warnbg:#fbeee6}}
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
.band{{border:1px solid var(--line);border-radius:11px;padding:10px;margin:0 0 8px;background:#fffdfa}}
.band .bt{{font-weight:800;font-size:.9rem;color:var(--brand)}}
.band p{{margin:3px 0 0;font-size:.82rem;color:var(--ink2)}}
.band.warnb{{border-color:#f0d3c2;background:var(--warnbg)}}
.band.warnb .bt{{color:var(--warn)}}
.route{{border:1px solid var(--line);border-radius:11px;padding:10px;margin:0 0 8px;background:#fffdfa}}
.route .rh{{display:flex;gap:8px;align-items:baseline;flex-wrap:wrap}}
.route .rh b{{font-size:.95rem;color:var(--brand)}}
.route .rh span{{font-size:.76rem;color:var(--ink2)}}
.route .rl{{display:flex;gap:8px;font-size:.8rem;padding:2px 0}}
.route .rl span{{width:22px;color:var(--ink2);font-weight:700}}
.route .rs{{font-size:.74rem;color:var(--ink2);margin-top:5px;border-top:1px dashed var(--line);padding-top:5px}}
ul{{margin:6px 0 0;padding-left:18px;font-size:.85rem}}
li{{margin:5px 0}}
.warn{{background:var(--warnbg);border:1px solid #f0d3c2;border-radius:10px;padding:10px;font-size:.82rem;color:#6d2f10;margin:10px 0 0}}
.warn.hold{{margin-top:7px;border-left:4px solid var(--warn);padding:8px 10px}}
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
<link rel="manifest" href="/cn/manifest-cn.json"><link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png"><meta name="apple-mobile-web-app-title" content="首尔攻略"><meta name="mobile-web-app-capable" content="yes"><link rel="stylesheet" href="/assets/ktb-install.css?v={VER}"><meta name="twitter:card" content="summary_large_image">{ANALYTICS_JS}</head>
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
<h2>按落地时间查：还能坐什么</h2>
<p class="lead">下表是静态对照（本页没有脚本）。落地时间不等于上车时间：入境审查和行李一般要 40–60 分钟，所以 21:30–22:10 这一档要按普通车安排。</p>
<table>
<thead><tr><th>落地时间</th><th>还能用的方式</th><th>最后一班</th><th>票价</th></tr></thead>
<tbody>
{band_html}
</tbody>
</table>
<p class="tip">空档时间以 T1 为准：最后一班深夜大巴 {DEAD["t1"][0]}（N6000），空档后第一班 {DEAD["t1"][1]}（N6000）。T2 全程早约 20 分钟，空档是 {DEAD["t2"][0]}–{DEAD["t2"][1]}。</p>
</div>

<!-- KTB-TOOLCTA · 静态三档（2026-12-13）：本页没有脚本（百度端无第三方脚本），
     所以直接指向免费页面（2026-12-14 起全站免费，Creem 结账已下线）。 -->
<div class="panel tpc">
<h2>最后一班车算出来了，那一晚也免费</h2>
<p class="lead">今早核验过的 109 处营业时间全部免费，放下行李后还开着的店也看得到。</p>
<a class="cta" href="/hub/nearby/cn/"><b>打开 109 处地点</b><span>免注册 · 免付费 · 不含广告</span></a>
<a class="cta alt" href="/free/Korea_Local_Guide_Spots_109.kml" download="Korea_Local_Guide_Spots_109.kml"><b>109 钉点地图文件（.kml）</b><span>导入 Google 地图或 Google Earth</span></a>
<p class="tip">109 处地点 · 39 句韩语 · 全部工具，全部免费。</p>
</div>

<div class="panel">
<h2>末班车与首班车（2026 年 10 月 23 日／12 月 29 日时刻表）</h2>
<table>
<thead><tr><th>列车</th><th>T1 发</th><th>T2 发</th><th>到首尔站</th><th>票价</th></tr></thead>
<tbody>
<tr><td><b>AREX 直达</b></td><td>末班 22:48</td><td>末班 22:40</td><td>23:31</td><td>₩13,000</td></tr>
<tr><td><b>直达首班</b></td><td>05:24</td><td>05:16</td><td>06:07</td><td>₩13,000</td></tr>
<tr><td><b>普通车（到首尔站）</b></td><td>末班 23:38</td><td>末班 23:32</td><td>00:37／00:38</td><td>₩4,750／₩5,350</td></tr>
<tr><td><b>普通车（只到数码媒体城）</b></td><td>23:56</td><td>23:50</td><td>不到首尔站</td><td>同上</td></tr>
<tr><td><b>普通车首班</b></td><td>05:14</td><td>05:08</td><td>06:13 前后</td><td>₩4,750／₩5,350</td></tr>
</tbody>
</table>
<p class="tip">普通车 T1 59 分钟、T2 66 分钟，刷 T-money。直达是对号座、另购票（₩13,000），刷不了交通卡。</p>
</div>

<div class="panel">
<h2>深夜大巴：4 条线路的全部班次</h2>
<p class="lead">机场官方发车表（2026 年 12 月 9 日核对）。买票在入境层 1 层售票处或自助机；N6701、N6703 也能用 T-money GO App 买。</p>
{''.join(bus_html)}
<div class="warn"><b>N6001 已经停运。</b>去首尔站的 N6001 在 2025 年 8 月 1 日并入 N6002，改走弘大和光化门，不再经过明洞。去明洞请坐 N6701 到乙支路入口（65 分钟）再走 10 分钟，或打车。</div>
<div class="warn"><b>{c["midnight_h"]}</b><br>{c["midnight_p"]}</div>
<div class="warn hold">{c["hold_line"]}</div>
</div>

<div class="panel">
<h2>在哪里上车</h2>
<ul>
<li>T1：1 层 6A 出口坐 N6000、N6002；3B 出口坐 N6701、N6703。</li>
<li>T2：地下一层巴士站，N6701 18 号、N6703 19 号、N6002 24 号；N6000 自 2025 年 8 月起也到 T2（站台号看站牌）。</li>
<li>N6000、N6002 只能在售票处或自助机买；儿童票 ₩10,000。</li>
<li>气候同行卡在仁川机场不能用：T1、T2 只能下车，机场段请单独买票。</li>
</ul>
</div>

<div class="panel">
<h2>{c["gap_h"]}</h2>
<p class="lead">{c["gap_p"]}</p>
<div class="band"><div class="bt">{c["gapa_h"]}</div><p>{c["gapa_p"]}</p></div>
<div class="band"><div class="bt">{c["gapb_h"]}</div><p>{c["gapb_p"]}</p></div>
<a class="cta" href="https://tp.st/UGLqaGLU" target="_blank" rel="noopener sponsored"><b>{c["cta_title"]}</b><span>{c["cta_sub"]}</span></a>
<p class="tip">{c["cta_note"]}</p>
</div>

<div class="panel">
<h2>{c["chk_h"]}</h2>
<ul>
<li><b>{c["chk1t"]}</b> — {c["chk1b"]}</li>
<li><b>{c["chk2t"]}</b> — {c["chk2b"]}</li>
<li><b>{c["chk3t"]}</b> — {c["chk3b"]}</li>
<li><b>{c["chk4t"]}</b> — {c["chk4b"]}</li>
<li><b>{c["chk5t"]}</b> — {c["chk5b"]}</li>
</ul>
</div>

<div class="panel">
<h2>常见问题</h2>
<ul>
<li><b>{c["q1"]}</b><br>{c["a1"]}</li>
<li><b>{c["q2"]}</b><br>{c["a2"]}</li>
<li><b>{c["q3"]}</b><br>{c["a3"]}</li>
<li><b>{c["q4"]}</b><br>{c["a4"]}</li>
<li><b>{c["q5"]}</b><br>{c["a5"]}</li>
</ul>
</div>

<div class="panel">
<h2>{c["src_h"]}</h2>
<ul>
<li>{c["src1"]}</li>
<li>{c["src2"]}</li>
<li>{c["src3"]}</li>
<li>{c["src4"]}</li>
<li>{c["src5"]}</li>
</ul>
<p class="tip">{c["src_note"]}</p>
</div>

<div class="panel rel">
<h2>{c["rel_h"]}</h2>
<a href="https://koreatravelbible.com/tools/night-arrival/">互动版（按落地时间计算）</a>
<a href="https://cn.koreatravelbible.com/incheon-midnight-bus-2026/">{c["rel2"]}</a>
<a href="https://cn.koreatravelbible.com/airport-transfer/">{c["rel1"]}</a>
<a href="https://cn.koreatravelbible.com/hub/nearby/cn/">{c["rel5"]}</a>
<a href="https://cn.koreatravelbible.com/">简体中文首页</a>
</div>

<footer>{c["foot"]}</footer>
</div>
<script src="/assets/ktb-install.js?v={VER}" defer></script></body>
</html>
"""
    path = os.path.join(ROOT, "cn", "night-arrival", "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("wrote", path, len(html), "bytes")


if __name__ == "__main__":
    build_global()
    build_cn()
