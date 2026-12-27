#!/usr/bin/env python3
"""KTB — the 2026-12-15 persona pass: five small, high-yield edits on the six homes.

2030-female-solo personas read the six home pages (/, /en/, /es/, /ja/, /tw/, /cn/)
and the five things they all asked for are added here without turning any page into
a longer read:

  1. departure-region flight lines + the multi-day route line, at the end of Moment 1
     (US non-stops / Europe non-stops or one stop / South America via the US, where a
     connection is an entry so an ESTA or a C-1/B visa is needed; then /tools/day-route/
     and /free/ for the 3–5 day trip)
  2. one-line share bar on every home (/ and /cn/ had none): navigator.share first, then
     the region's own buttons — TW LINE·Dcard, CN 小红书·微信 (copy only: the /cn/ page and
     the cn. mirror stay free of external scripts), JA LINE·X, EN·ES WhatsApp·copy
  3. /cn/: one line under the LG U+ eSIM card explaining why its price is not the EN
     page's data-eSIM range (a different product: LG U+ unlimited, 010 number at the airport counter)
  4. /cn/: one line at the .kml download saying mainland China cannot open Google Maps,
     so save the file first and use Naver Map (Chinese UI) or Amap on the ground
  5. a one-line, solo-female context under Welcome Pickups, Radical Storage and Creatrip

Everything is written between markers (KTB-P5:*, KTB-SHARE) so re-running replaces
its own output and changes nothing else.  None of these regions is produced by the
build scripts (build_home_2026 / build_home_open / build_home_p2 write other markers),
so this pass is safe to re-run after any of them.

Usage:  python scripts/patch_persona5_20261215.py [--root .] [--dry-run]
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from urllib.parse import quote

# --------------------------------------------------------------------------- content

DEP = {
    "en": (
        '<p><b>Flying from the US?</b> Non-stop to Incheon from Los Angeles, San Francisco, '
        'Seattle, New York, Atlanta and Dallas — 11 to 15 hours.</p>\n'
        '  <p><b>From Europe?</b> Non-stop from London, Paris, Frankfurt and Amsterdam, or one '
        'stop via Istanbul or a Gulf hub.</p>\n'
        '  <p><b>From South America?</b> No non-stop exists, so most routings connect in the US, '
        'Europe or the Gulf. Changing planes in the US means entering it: an ESTA or a C-1/B '
        'visa is required even for a connection.</p>\n'
        '  <p class="more">Here 3–5 days? <a href="/tools/day-route/">Build the route day by day</a> — '
        'Seoul, then Busan or Jeju by KTX, flight or ferry — and both cities read in '
        '<a href="/free/">the same 109 places</a>.</p>'
    ),
    "es": (
        '<p><b>¿Vuelas desde EE. UU.?</b> Directos a Incheon desde Los Ángeles, San Francisco, '
        'Seattle, Nueva York, Atlanta y Dallas: 11 a 15 horas.</p>\n'
        '  <p><b>¿Desde Europa?</b> Directos desde Londres, París, Fráncfort y Ámsterdam, o una '
        'escala en Estambul o en el Golfo.</p>\n'
        '  <p><b>¿Desde Sudamérica?</b> No hay vuelo directo: casi todo pasa por EE. UU., Europa o '
        'el Golfo. La escala en EE. UU. cuenta como entrada al país, así que hace falta ESTA o '
        'visado C-1/B aunque solo cambies de avión.</p>\n'
        '  <p class="more">¿Vienes 3–5 días? <a href="/es/tools/day-route/">Arma la ruta día por día</a> — '
        'Seúl y luego Busan o Jeju en KTX, avión o ferry — y las dos ciudades están en '
        '<a href="/free/">los mismos 109 lugares</a>.</p>'
    ),
    "ja": (
        '<p><b>日本から</b> 東京・大阪・名古屋・福岡・札幌から仁川へ直行（約2〜2.5時間）。</p>\n'
        '  <p><b>アメリカから</b> ロサンゼルス・サンフランシスコ・シアトル・ニューヨーク・アトランタ・'
        'ダラスから直行（11〜15時間）。<b>ヨーロッパから</b> ロンドン・パリ・フランクフルト・'
        'アムステルダムから直行、またはイスタンブール・湾岸ハブで1回乗り継ぎ。</p>\n'
        '  <p><b>南米から</b> 直行便はありません。多くはアメリカ・ヨーロッパ・湾岸で乗り継ぎ。'
        'アメリカでの乗り継ぎは入国扱いなので、乗り継ぎだけでも ESTA か C-1/B ビザが必要です。</p>\n'
        '  <p class="more">3〜5日の旅なら <a href="/tools/day-route/">日ごとのルートを組む</a> — '
        'ソウルのあと釜山・済州へ KTX・飛行機・フェリーで。どちらの街も'
        '<a href="/free/">同じ109か所</a>に入っています。</p>'
    ),
    "tw": (
        '<p><b>從台灣出發</b> 台北・高雄直飛仁川，約 2.5 小時。</p>\n'
        '  <p><b>從美國出發</b> 洛杉磯・舊金山・西雅圖・紐約・亞特蘭大・達拉斯直飛（11～15 小時）。'
        '<b>從歐洲出發</b> 倫敦・巴黎・法蘭克福・阿姆斯特丹直飛，或在伊斯坦堡・海灣轉機一次。</p>\n'
        '  <p><b>從中南美出發</b> 沒有直飛，多半經美國、歐洲或海灣轉機。在美國轉機視同入境，'
        '就算只是轉機也要 ESTA 或 C-1/B 簽證。</p>\n'
        '  <p class="more">玩 3～5 天？<a href="/tools/day-route/">按天排路線</a> — 首爾之後搭 '
        'KTX・飛機・渡輪去釜山或濟州；兩座城市都在<a href="/free/">同一份 109 處</a>裡。</p>'
    ),
    "cn": (
        '<p><b>从中国出发</b> 北京・上海・青岛・广州・深圳直飞仁川，约 2 小时。</p>\n'
        '  <p><b>从美国出发</b> 洛杉矶・旧金山・西雅图・纽约・亚特兰大・达拉斯直飞（11～15 小时）。'
        '<b>从欧洲出发</b> 伦敦・巴黎・法兰克福・阿姆斯特丹直飞，或在伊斯坦布尔・海湾转机一次。</p>\n'
        '  <p><b>从南美出发</b> 没有直飞，多数经美国、欧洲或海湾转机。在美国转机也要先入境，'
        '需要 ESTA 或 C-1/B 签证。</p>\n'
        '  <p class="more">玩 3～5 天？<a href="/tools/day-route/">按天排路线</a> — 首尔之后坐 '
        'KTX・飞机・渡轮去釜山或济州；两座城市都在<a href="/free/">同一份 109 处</a>里。</p>'
    ),
}

SF = {
    # key -> lang -> one line
    "pickups": {
        "en": "Solo female friendly — booked in your name before you land, and you walk out to a "
              "sign instead of the midnight taxi line.",
        "es": "Apto para quien viaja sola: reservado a tu nombre antes de aterrizar y sales a un "
              "cartel, sin cola de taxis a medianoche.",
        "ja": "女性ひとりでも安心 — 到着前に名前で予約でき、深夜のタクシー乗り場ではなく名前の看板へ。",
        "tw": "一個人旅行也安心 — 落地前就用名字預約好，出關直接找名字牌，不用在深夜排計程車。",
        "cn": "一个人旅行也安心 — 落地前就用名字订好，出关直接找名字牌，不用在深夜排出租车。",
    },
    "storage": {
        "en": "Solo female friendly — leave the bag at a shop counter and walk out hands-free "
              "after checkout.",
        "es": "Apto para quien viaja sola: dejas la maleta en el mostrador de una tienda y sales "
              "sin peso tras el check-out.",
        "ja": "女性ひとりでも安心 — チェックアウト後は店のカウンターに荷物を預けて身軽に動けます。",
        "tw": "一個人旅行也安心 — 退房後把行李寄放在店家櫃檯，空手繼續走。",
        "cn": "一个人旅行也安心 — 退房后把行李寄放在店家柜台，空手继续走。",
    },
    "creatrip": {
        "en": "Solo female friendly — the salon and the price are booked before you go, so no "
              "walk-in haggling.",
        "es": "Apto para quien viaja sola: salón y precio reservados antes de ir, sin regatear "
              "en la puerta.",
        "ja": "女性ひとりでも安心 — 行く前に店と料金を予約できるので、飛び込みで交渉しなくて大丈夫。",
        "tw": "一個人旅行也安心 — 出發前就訂好店家與價格，不用到現場臨時比價。",
        "cn": "一个人旅行也安心 — 出发前就订好店家与价格，不用到现场临时比价。",
    },
}

SF_SHORT = {
    # the partner list row is narrow: one clause, not the whole sentence
    "storage": {
        "en": "Solo female friendly — bag kept at a shop counter",
        "es": "Apto para quien viaja sola",
        "ja": "女性ひとりでも安心（チェックアウト後は店に預ける）",
        "tw": "一個人旅行也安心（退房後寄放）",
        "cn": "一个人旅行也安心（退房后寄放）",
    },
}

SHARE = {
    # lang: (url, message, [(class, label, kind, payload)], copy-toast, extra-toast map)
    "en": ("https://koreatravelbible.com/en/",
           "Free Korea travel web app from Korea Travel Bible — 109 checked places, transit, maps "
           "and the 39 Korean phrases: ",
           [("pm", "📤 Share", "native", ""),
            ("wa", "WhatsApp", "wa", ""),
            ("cp", "🔗 Copy link", "copy", "")],
           "Link copied — paste it to your buddy", {}),
    "root": ("https://koreatravelbible.com/",
             "Free Korea travel web app from Korea Travel Bible — 109 checked places, transit, maps "
             "and the 39 Korean phrases: ",
             [("pm", "📤 Share", "native", ""),
              ("wa", "WhatsApp", "wa", ""),
              ("cp", "🔗 Copy link", "copy", "")],
             "Link copied — paste it to your buddy", {}),
    "es": ("https://koreatravelbible.com/es/",
           "Web app gratis de Corea de Korea Travel Bible: 109 lugares verificados, transporte, "
           "mapas y las 39 frases en coreano: ",
           [("pm", "📤 Compartir", "native", ""),
            ("wa", "WhatsApp", "wa", ""),
            ("cp", "🔗 Copiar enlace", "copy", "")],
           "Enlace copiado", {}),
    "ja": ("https://koreatravelbible.com/ja/",
           "韓国旅行の無料ウェブアプリ（Korea Travel Bible）。109か所・交通・地図・韓国語39フレーズ: ",
           [("pm", "📤 共有", "native", ""),
            ("li", "LINE", "line", ""),
            ("x", "X で共有", "x", ""),
            ("cp", "🔗 コピー", "copy", "")],
           "リンクをコピーしました", {}),
    "tw": ("https://koreatravelbible.com/tw/",
           "免費韓國旅行網頁 App（Korea Travel Bible）：109 處實地核對・交通・地圖・韓語 39 句: ",
           [("pm", "📤 分享", "native", ""),
            ("li", "LINE", "line", ""),
            ("dc", "Dcard 分享", "copy", "連結已複製，貼到 Dcard 就能分享"),
            ("cp", "🔗 複製連結", "copy", "")],
           "連結已複製", {}),
    "cn": ("https://cn.koreatravelbible.com/",
           "免费的韩国旅行网页 App（Korea Travel Bible）：109 处实地核对・交通・地图・韩语 39 句: ",
           [("pm", "📤 分享", "native", ""),
            ("xhs", "小红书", "copy", "链接已复制，打开小红书粘贴即可"),
            ("wx", "微信", "copy", "链接已复制，打开微信粘贴即可"),
            ("cp", "🔗 复制链接", "copy", "")],
           "链接已复制", {}),
}

CSS = """<style id="ktbP5Css">
/* KTB-P5 (2026-12-15) — departure-region lines, the 3–5 day route line and the
   one-line solo-female note under three partner cards. Small type on purpose:
   four short rows instead of a new section. */
.ktb-dep{margin:12px 0 0;padding:10px 12px;border:1px solid #e6d9c6;border-radius:12px;
  background:#fffdf9;color:#4e423c;font-size:12.2px;line-height:1.52;overflow-wrap:anywhere}
.ktb-dep p{margin:0 0 4px}
.ktb-dep p:last-child{margin-bottom:0}
.ktb-dep b{color:#2b2620;font-weight:800}
.ktb-dep .more{font-size:11.8px;color:#5c5348}
.ktb-dep .more a{color:#3f6b55;font-weight:800;text-decoration:underline;text-underline-offset:2px}
.ktb-sf{margin:5px 0 0;font-size:11.6px;line-height:1.45;color:#3f6b55;font-weight:700}
.kpi-tx .kpi-sf{display:block;margin-top:2px;font-size:11.2px;line-height:1.4;color:#3f6b55;font-weight:700}
.deal .ktb-sf{margin-top:5px}
@media (prefers-color-scheme:dark){
  .ktb-dep{background:#201c17;border-color:#463a2c;color:#ddd3c6}
  .ktb-dep b{color:#f3ece3}
  .ktb-dep .more{color:#c2b8a8}
  .ktb-dep .more a{color:#7fd0a5}
  .ktb-sf,.kpi-tx .kpi-sf{color:#7fd0a5}
}
</style>"""

SHARE_CSS = """<style id="ktbShareCss">
/* KTB-SHARE (2026-12-15) — one row, no heading: the native share sheet first, then
   the buttons that region actually uses. Inline only: no SDK, no external script,
   so the /cn/ page and the cn. mirror keep their zero-external-request promise. */
.kts{margin:12px 14px 14px;padding:7px 8px;border:1px solid #d7e0ea;border-radius:12px;background:#eef2f7}
.kts-row{display:flex;gap:6px}
.kts-b{flex:1 1 0;min-width:0;display:flex;align-items:center;justify-content:center;gap:3px;
  font-family:inherit;font-size:12px;font-weight:800;line-height:1.15;padding:9px 4px;border-radius:9px;
  border:1px solid #cfdae5;background:#fff;color:#33475b;text-decoration:none;cursor:pointer;
  white-space:nowrap;overflow:hidden}
.kts-b:active{transform:scale(.98)}
.kts-b.pm{background:#3f6b55;border-color:#3f6b55;color:#fff}
.kts-b.cp{background:#33475b;border-color:#33475b;color:#fff}
.kts-b.wa{background:#e8f8ee;border-color:#a8e0bd;color:#14663a}
.kts-b.li{background:#e9f9ee;border-color:#a9e6bf;color:#0f6b3d}
.kts-b.x{background:#eef0f3;border-color:#cdd3da;color:#1c2430}
.kts-b.dc{background:#eef4ff;border-color:#b9cdf5;color:#1f4f9c}
.kts-b.xhs{background:#ffeef1;border-color:#f6c2cb;color:#a3122f}
.kts-b.wx{background:#e6f8ef;border-color:#a5e3c4;color:#0b6b3a}
.kts-toast{position:fixed;left:50%;bottom:22px;transform:translate(-50%,10px);background:#2b2620;color:#fff;
  font-size:12.5px;font-weight:700;padding:9px 14px;border-radius:100px;opacity:0;pointer-events:none;
  transition:opacity .18s ease,transform .18s ease;z-index:999;max-width:88vw;text-align:center}
.kts-toast.on{opacity:1;transform:translate(-50%,0)}
@media(max-width:430px){.kts-b{font-size:11.6px;padding:9px 3px;gap:2px}}
@media (prefers-color-scheme:dark){.kts{background:#1b2027;border-color:#39424d}}
</style>"""

SHARE_JS = """<script>/*KTB-SHARE*/(function(){
function toast(t){var el=document.getElementById('ktsToast');if(!el)return;if(t)el.textContent=t;
  el.classList.add('on');clearTimeout(el.__h);el.__h=setTimeout(function(){el.classList.remove('on');},2400);}
function legacy(text){var ta=document.createElement('textarea');ta.value=text;ta.setAttribute('readonly','');
  ta.style.cssText='position:fixed;left:-9999px;top:0';document.body.appendChild(ta);ta.select();
  try{document.execCommand('copy');}catch(e){}document.body.removeChild(ta);}
/* 2026-12-27: the home share bar reports through ktb-analytics.js (window.ktbTrack ->
   GA4 on global + first-party /__ktb/e on every edition, CN included); gtag() is only the fallback. */
function ktrk(ev,p){try{if(/[?&]qa=1(?:&|$)/.test(location.search))return;
  if(typeof window.ktbTrack==='function'){window.ktbTrack(ev,p);return;}
  if(typeof window.gtag==='function')window.gtag('event',ev,Object.assign({lang:document.documentElement.getAttribute('lang')||'',page_path:location.pathname},p));}catch(e){}}
function kch(b){return b.classList.contains('wa')?'whatsapp':b.classList.contains('li')?'line':b.classList.contains('x')?'x':b.classList.contains('pm')?'native':b.classList.contains('dc')?'dcard':b.classList.contains('xhs')?'xiaohongshu':b.classList.contains('wx')?'wechat':'copy';}
function copy(text,ok,ch){function done(){if(ok)toast(ok);ktrk('share_complete',{placement:'home_sharebar',channel:ch||'copy',method:'clipboard'});}
  if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(text).then(done,function(){legacy(text);done();});}
  else{legacy(text);done();}}
function msg(el){var n=el;while(n&&!(n.getAttribute&&n.getAttribute('data-kts-msg'))){n=n.parentNode;}return (n&&n.getAttribute('data-kts-msg'))||'';}
window.ktsCopy=function(el){copy(msg(el),el.getAttribute('data-ok'),kch(el));};
window.ktsShare=function(el){var m=msg(el);
  if(navigator.share){navigator.share({title:document.title,text:m}).then(function(){ktrk('share_complete',{placement:'home_sharebar',channel:'native',method:'web_share'});}).catch(function(){copy(m,el.getAttribute('data-ok'),'native');});}
  else{copy(m,el.getAttribute('data-ok'),'native');}};
var bar=document.getElementById('ktbShare');
if(bar)bar.addEventListener('click',function(e){var b=e.target&&e.target.closest?e.target.closest('.kts-b'):null;if(!b)return;
  ktrk('share_click',{placement:'home_sharebar',channel:kch(b)});},true);
})();</script>"""


def share_block(lang: str) -> str:
    url, text, buttons, default_ok, _ = SHARE[lang]
    msg = text + url
    q = quote(msg, safe="")
    # the native button asks the sheet first; a copy button names its own toast
    row = []
    for cls, label, kind, own_ok in buttons:
        ok = own_ok or default_ok
        if kind == "native":
            row.append('<button class="kts-b %s" type="button" data-ok="%s" onclick="ktsShare(this)">%s</button>'
                       % (cls, _esc(ok), label))
        elif kind == "copy":
            row.append('<button class="kts-b %s" type="button" data-ok="%s" onclick="ktsCopy(this)">%s</button>'
                       % (cls, _esc(ok), label))
        elif kind == "wa":
            row.append('<a class="kts-b %s" href="https://wa.me/?text=%s" target="_blank" rel="noopener">%s</a>'
                       % (cls, q, label))
        elif kind == "line":
            row.append('<a class="kts-b %s" href="https://line.me/R/msg/text/?%s" target="_blank" rel="noopener">%s</a>'
                       % (cls, q, label))
        elif kind == "x":
            row.append('<a class="kts-b %s" href="https://x.com/intent/post?text=%s" target="_blank" rel="noopener">%s</a>'
                       % (cls, q, label))
        else:  # pragma: no cover
            raise SystemExit("unknown share kind " + kind)
    return (
        "<!-- KTB-SHARE:START -->\n" + SHARE_CSS + "\n"
        '<div class="kts" id="ktbShare" role="group" aria-label="Share this page">\n'
        '  <div class="kts-row" data-kts-msg="%s">\n    %s\n  </div>\n'
        '  <span class="kts-toast" id="ktsToast" role="status" aria-live="polite">%s</span>\n'
        "</div>\n" % (_esc(msg), "\n    ".join(row), _esc(default_ok))
        + SHARE_JS + "\n<!-- KTB-SHARE:END -->"
    )


def dep_block(lang: str) -> str:
    key = "en" if lang == "root" else lang
    return (
        "<!-- KTB-P5:DEP:START -->\n" + CSS + "\n"
        '      <div class="ktb-dep">\n  ' + DEP[key] + "\n      </div>\n"
        "      <!-- KTB-P5:DEP:END -->"
    )


def _esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace('"', "&quot;")
             .replace("<", "&lt;").replace(">", "&gt;"))


# --------------------------------------------------------------------------- patching

DEP_ANCHOR = '    </li>\n\n    <li class="ktb-jn-stage">'
DEP_MARK = "<!-- KTB-P5:DEP:START -->"
SHARE_MARK = "<!-- KTB-SHARE:START -->"
SHARE_END = "<!-- KTB-SHARE:END -->"


def put_block(s: str, start: str, end: str, block: str, anchor: str, name: str) -> str:
    """Replace [start..end] when it exists, else insert `block` before `anchor`."""
    if start in s:
        i = s.index(start)
        j = s.index(end, i) + len(end)
        return s[:i] + block + s[j:]
    if anchor not in s:
        raise SystemExit("%s: anchor not found (%r)" % (name, anchor[:60]))
    return s.replace(anchor, block + "\n" + anchor, 1)


def insert_once(s: str, anchor: str, addition: str, key: str, name: str) -> str:
    """Insert `addition` after `anchor` once; a P5-SF marker keeps it idempotent."""
    mark = "<!--P5-SF:%s-->" % key
    if mark in s:
        i = s.index(mark)
        j = s.index("<!--/P5-SF:%s-->" % key, i) + len("<!--/P5-SF:%s-->" % key)
        return s[:i] + mark + addition + "<!--/P5-SF:%s-->" % key + s[j:]
    if anchor not in s:
        raise SystemExit("%s: anchor not found (%r)" % (name, anchor[:70]))
    if s.count(anchor) != 1:
        raise SystemExit("%s: anchor is not unique (%r)" % (name, anchor[:70]))
    return s.replace(anchor, anchor + "\n" + mark + addition + "<!--/P5-SF:%s-->" % key, 1)


def drop_marker(s: str, key: str) -> str:
    """Remove a marker-wrapped line (and the newline + indent in front of it)."""
    return re.sub(r"\n[ \t]*<!--P5-SF:%s-->.*?<!--/P5-SF:%s-->" % (key, key), "", s, flags=re.S)


# --- per-page configuration ---------------------------------------------------------

# The share bar sits right under the first screen (hero · search · chips), where a
# reader decides to send the page on. It cannot live in the long-form body: every
# home keeps that body inside closed <details> folds, so a bar put there is never
# rendered (the 12-15 pass found the old KTB-SHARE block hidden that way).
SHARE_ANCHOR = "<!-- KTB-P2:HOME-END -->"

PAGES = {
    # lang: (file, unused legacy anchor slot)
    "root": ("index.html", SHARE_ANCHOR),
    "en": ("en/index.html", SHARE_ANCHOR),
    "es": ("es/index.html", SHARE_ANCHOR),
    "ja": ("ja/index.html", SHARE_ANCHOR),
    "tw": ("tw/index.html", SHARE_ANCHOR),
    "cn": ("cn/index.html", SHARE_ANCHOR),
}

# how each language spells "Solo female friendly" heading in the line: the line is
# already the whole sentence, so nothing extra is prepended.


def sf_line(key: str, lang: str, cls: str = "ktb-sf") -> str:
    tag = "small" if cls.endswith("kpi-sf") else "p"
    lg = "en" if lang == "root" else lang
    return '          <%s class="%s">%s</%s>' % (tag, cls, _esc(SF[key][lg]), tag)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    root = Path(a.root)
    changed = []

    for lang, (rel, share_anchor) in PAGES.items():
        sfl = "en" if lang == "root" else lang
        p = root / rel
        s0 = s = p.read_text(encoding="utf-8")

        # 1 — departure lines at the end of Moment 1
        s = put_block(s, DEP_MARK, "<!-- KTB-P5:DEP:END -->", dep_block(lang),
                      DEP_ANCHOR, rel)

        # 2 — the one-line share bar, under the first screen. An older placement
        #     (the pre-12-15 block, or a previous run of this pass) is removed
        #     first, so the bar ends up in exactly one visible place.
        if SHARE_MARK in s:
            i = s.index(SHARE_MARK)
            j = s.index(SHARE_END, i) + len(SHARE_END)
            s = s[:i] + s[j:]
            s = re.sub(r"\n{3,}", "\n\n", s)
        if s.count(share_anchor) != 1:
            raise SystemExit("%s: share anchor not unique (%r)" % (rel, share_anchor))
        s = s.replace(share_anchor, share_anchor + "\n" + share_block(lang), 1)

        # 5 — Welcome Pickups (Moment 2) — the anchor line carries the partner marker
        m = re.search(r'^.*data-ktb-partner="welcome-pickups".*$', s, re.M)
        if not m:
            raise SystemExit("%s: welcome-pickups line not found" % rel)
        s = insert_once(s, m.group(0), "\n" + sf_line("pickups", lang), "pickups", rel)

        # 5 — Radical Storage (a kpi row on five homes, a deal card on /en/)
        m = re.search(r'^.*<span class="kpi-tx"><b>.*Radical Storage.*</small></span>.*$', s, re.M)
        if m:
            row = m.group(0)
            short = _esc(SF_SHORT["storage"][sfl])
            if 'class="kpi-sf"' in row:
                row2 = re.sub(r'<small class="kpi-sf">.*?</small>',
                              '<small class="kpi-sf">%s</small>' % short, row, flags=re.S)
            else:
                row2 = row.replace("</small></span>",
                                   '</small><small class="kpi-sf">%s</small></span>' % short, 1)
            s = s.replace(row, row2, 1)
        else:
            # the /en/ deal card: insert after its own closing <div class="p">
            m = re.search(r'(<a class="deal" href="https://radicalstorage\.tp\.st/t9WlSEgQ".*?'
                          r'<div class="p">[^<]*</div>)', s, re.S)
            if not m:
                raise SystemExit("%s: radicalstorage card not found" % rel)
            if "<!--P5-SF:storage-->" in s:
                s = drop_marker(s, "storage")
                m = re.search(r'(<a class="deal" href="https://radicalstorage\.tp\.st/t9WlSEgQ".*?'
                              r'<div class="p">[^<]*</div>)', s, re.S)
            s = (s[:m.end(1)] + '\n      <!--P5-SF:storage--><div class="ktb-sf">%s</div>'
                 '<!--/P5-SF:storage-->' % _esc(SF["storage"][sfl]) + s[m.end(1):])

        # 5 — Creatrip (the K-beauty / booking card in Moment 3): after its button row
        m = re.search(r'(<a class="ktb-jn-b" href="https://creatrip\.com/[^"]*/spot/list[^>]*>.*?</a>\n)'
                      r'(\s*)</div>', s, re.S)
        if not m:
            raise SystemExit("%s: creatrip card not found" % rel)
        if "<!--P5-SF:creatrip-->" in s:
            s = drop_marker(s, "creatrip")
            m = re.search(r'(<a class="ktb-jn-b" href="https://creatrip\.com/[^"]*/spot/list[^>]*>.*?</a>\n)'
                          r'(\s*)</div>', s, re.S)
        s = (s[:m.end()] + "\n" + m.group(2) + "<!--P5-SF:creatrip-->"
             + sf_line("creatrip", lang) + "<!--/P5-SF:creatrip-->" + s[m.end():])

        if s != s0:
            changed.append(rel)
            if not a.dry_run:
                p.write_text(s, encoding="utf-8")

    # 3 + 4 — the two /cn/ lines
    cn = root / "cn/index.html"
    s0 = s = cn.read_text(encoding="utf-8")

    esim_line = (
        '<p class="ktb-jn-fine"><b>为什么价格和英文版写的区间不一样？</b> 不是同一件商品：'
        '英文版那档是 Klook 的纯流量卡（不含韩国号码，价格随天数与流量变，约 $3–5）；'
        '这里标的是 LG U+ 无限流量 eSIM，约 $4 起、扫 QR 码开通，含 010 号码的方案要在 '
        'LG U+ 机场柜台领取、约 $11–14 起。中国购买的 iPhone 不支持 eSIM（港澳版只有 '
        'iPhone 12 mini／SE2／XS 支持），'
        'Pixel・OPPO 也不行，买前先确认机型。</p>'
    )
    m = re.search(r'(<a class="ktb-jn-b" href="https://airalo\.tp\.st/xsyqoCch"[^\n]*</a>\n)(\s*)</div>', s)
    if not m:
        raise SystemExit("cn: eSIM card not found")
    if "<!--P5-SF:esim-->" in s:
        s = drop_marker(s, "esim")
        m = re.search(r'(<a class="ktb-jn-b" href="https://airalo\.tp\.st/xsyqoCch"[^\n]*</a>\n)(\s*)</div>', s)
        if not m:
            raise SystemExit("cn: eSIM card not found after replace")
    s = (s[:m.end()] + "\n" + m.group(2) + "<!--P5-SF:esim-->" + esim_line
         + "<!--/P5-SF:esim-->" + s[m.end():])

    # 2026-12-15: the card and the explainer both read as ranges now — the old
    # "$13.59 vs $13.58" correction has nothing left to correct
    s = s.replace("原价 $13.59，85 折 $11.55 起", "折后约 $11–14 起")

    kml_line = (
        '<p class="fo-kml-n" style="margin-top:5px"><b>在中国大陆先存好：</b>不挂 VPN 打不开 Google 地图，'
        '所以在国内先把 .kml 存到手机，落地韩国后再用 Google 地图（我的地图）或 Organic Maps 打开；'
        '在韩国看路用 Naver 地图（可设简体中文）或高德地图，Google 地图在韩国的步行／驾车导航并不完整。</p>'
    )
    m = re.search(r'(<p class="fo-kml-n">[^<]*</p>)', s)
    if not m:
        raise SystemExit("cn: fo-kml-n not found")
    if "<!--P5-SF:kml-->" in s:
        s = drop_marker(s, "kml")
        m = re.search(r'(<p class="fo-kml-n">[^<]*</p>)', s)
        if not m:
            raise SystemExit("cn: fo-kml-n not found after replace")
    s = s[:m.end(1)] + "\n  <!--P5-SF:kml-->" + kml_line + "<!--/P5-SF:kml-->" + s[m.end(1):]

    if s != s0:
        changed.append("cn/index.html (eSIM + .kml lines)")
        if not a.dry_run:
            cn.write_text(s, encoding="utf-8")

    print(("would change: " if a.dry_run else "changed: ") + ", ".join(changed))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
