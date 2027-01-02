#!/usr/bin/env python3
"""759 H3: post-deploy self-check (run within 30 min of a deploy).

Static checks on the repo tree; --live also fetches the public URLs.
Exit 1 on any failure so a scheduler/CI step can alert.
390px overflow needs a real browser and is reported as SKIP here.
"""
import ast, json, re, sys, urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
KST = timezone(timedelta(hours=9))
fails = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" {detail}" if detail else ""))
    if not ok: fails.append(name)
today = datetime.now(KST).date().isoformat()
status = json.loads((ROOT/"hub/data/spot-status.json").read_text())
check("spot-status today", status["meta"]["updated"] == today, status["meta"]["updated"])
# 2027-01-02 (지하 1528행): a place whose own verified date is 7+ days behind the
# stamp must show its last-checked date and elapsed days on /open-today/ — never a
# bare status — and spots.json must carry the lag (weekly.behindDays).
_sp_doc = json.loads((ROOT/"hub/data/spots.json").read_text())
_sp = {s["no"]: s for s in _sp_doc["spots"]}
_stamp = status["meta"]["updated"]
_stale = [n for n, s in _sp.items() if s.get("verified")
          and (date.fromisoformat(_stamp) - date.fromisoformat(s["verified"])).days >= 7]
for f in ["open-today/index.html","ja/open-today/index.html","tw/open-today/index.html",
          "es/open-today/index.html","cn/open-today/index.html"]:
    t = (ROOT/f).read_text()
    _miss = []
    for n in _stale:
        row = re.search(r'<tr id="spot-%d".*?</tr>' % n, t, re.S)
        if not row or 'ktb-ot-stale' not in row.group(0):
            _miss.append(str(n))
    check(f + " stale rows carry days-ago", not _miss, ",".join(_miss[:5]))
_wk = ((_sp_doc.get("meta") or {}).get("verifiedCoverage") or {}).get("weekly") or {}
_want = max([(date.fromisoformat(_stamp) - date.fromisoformat(_sp[n]["verified"])).days
             for n in _stale] or [0])
check("spots.json weekly.behindDays matches verified dates", _wk.get("behindDays") == _want,
      f"behindDays={_wk.get('behindDays')} want={_want}")
check("spots.json meta.fields not overstated", "same fields for all 109" not in str((_sp_doc.get("meta") or {}).get("fields", "")),
      "")
for f in ["open-today/index.html","ja/open-today/index.html","tw/open-today/index.html",
          "es/open-today/index.html","cn/open-today/index.html"]:
    t = (ROOT/f).read_text()
    check(f+" hreflang6", t.count("hreflang=") == 6)
    check(f+" ld+json", "application/ld+json" in t and "FAQPage" in t)
    check(f+" booking>=2 tools>=1", t.count("/hub/booking/") >= 2 and t.count("/tools/") >= 1)
    check(f+" no double-escape", "&amp;amp;" not in t)
    m = re.search(r'<link rel="canonical" href="([^"]+)">', t)
    check(f+" canonical", bool(m), m.group(1) if m else "")
cn = re.sub(r"<!--.*?-->|<script.*?</script>|<style.*?</style>", "",
            (ROOT/"cn/index.html").read_text(), flags=re.S)
check("cn home visible KTB=0", "KTB" not in cn)
trend = json.loads((ROOT/"hub/data/external-trending.json").read_text())
check("trending asOf today", trend["meta"].get("asOf") == today, str(trend["meta"].get("updatedAt")))
for mk, v in trend["markets"].items():
    check(f"trending {mk} spots>=5", len(v.get("spots", [])) >= 5, str(len(v.get("spots", []))))
for f in ["index.html","ja/index.html","tw/index.html","es/index.html","cn/index.html"]:
    t = (ROOT/f).read_text()
    check(f+" no #paid-packs", "#paid-packs" not in t)
    check(f+" no old price", not re.search(r"\$(1\.99|2\.99|4\.99|12\.99|14\.99)", t))
# 763: sitemap lastmod regression guard. Partial builds must not rewrite
# sitemap.xml from an older copy (759 a4f1d8d regressed 16 lastmods).
import subprocess
_sm = (ROOT/"sitemap.xml").read_text()
_entries = dict(re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", _sm))
check("sitemap entries>=1", len(_entries) >= 1, str(len(_entries)))
check("sitemap no /cn/open-today/ in main", "https://koreatravelbible.com/cn/open-today/" not in _entries)
for _p in ["/open-today/","/ja/open-today/","/tw/open-today/","/es/open-today/"]:
    _loc = "https://koreatravelbible.com" + _p
    check("sitemap "+_p+" lastmod>=spot-status date",
          _entries.get(_loc, "") >= status["meta"]["updated"], _entries.get(_loc, "missing"))
try:
    _prev = subprocess.run(["git","show","HEAD~1:sitemap.xml"], cwd=ROOT,
                           capture_output=True, text=True, timeout=20)
    if _prev.returncode == 0 and _prev.stdout:
        _old = dict(re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", _prev.stdout))
        _regressed = [u for u, d in _old.items() if u in _entries and _entries[u] < d]
        check("sitemap lastmod regression 0 vs HEAD~1", not _regressed, ",".join(_regressed[:5]))
        _removed = [u for u in _old if u not in _entries
                    and u not in {"https://koreatravelbible.com/cn/open-today/",
                                  "https://koreatravelbible.com/en/"}]  # 2027-01-01: /en/ merged into /
        check("sitemap URL removal only intentional", not _removed, ",".join(_removed[:5]))
    else:
        print("SKIP sitemap HEAD~1 comparison (git history unavailable)")
except Exception as _e:
    print("SKIP sitemap HEAD~1 comparison", _e)

# 762: rich notice copies must match spots.json canonical (sync_rich_notices.py)
_spots = {s["no"]: s for s in json.loads((ROOT/"hub/data/spots.json").read_text())["spots"]}
_mismatch = []
for _no, _s in _spots.items():
    _r = json.loads((ROOT/f"hub/data/rich/{_no}.json").read_text())["rich"]
    if _r.get("notice") != _s.get("notice"): _mismatch.append(str(_no))
check("rich notice sync with spots.json", not _mismatch, ",".join(_mismatch[:5]))
# 769: cn tool redirects + home visible KTB + Dataset license
for _slug in ["airport-transfer","arrival-checklist","booking-app-check","day-route","locker-fit","night-arrival","order-card","seoul-transit-map","subway-cost-calc"]:
    check(f"cn/tools/{_slug} redirect", (ROOT/f"cn/tools/{_slug}/index.html").exists())
check("Dataset license CC BY 4.0", "creativecommons.org/licenses/by/4.0" in (ROOT/"stats/index.html").read_text())

# ── 1229 pre-deploy guards ─────────────────────────────────────────────────
# (1) airline flight code ↔ multilingual airline name. On 12-29 Air Seoul (RS)
# was written as 易斯达 (Eastar, ZE) and Juneyao (HO) as China Eastern (MU).
_AIRLINE_ALIASES = {
    "RS": ["Air Seoul", "에어서울", "エアソウル", "首爾航空", "首尔航空"],
    "ZE": ["Eastar Jet", "Eastar", "이스타항공", "イースター航空", "イースター", "易斯達航空", "易斯达航空", "易斯達", "易斯达"],
    "HO": ["Juneyao Air", "Juneyao", "吉祥航空"],
    "MU": ["China Eastern", "中國東方航空", "中国東方航空", "東方航空", "东方航空"],
    "KE": ["Korean Air", "大韓航空", "大韩航空"],
    "OZ": ["Asiana Airlines", "Asiana", "アシアナ航空", "アシアナ", "韓亞航空", "韩亚航空"],
    "7C": ["Jeju Air", "チェジュ航空", "濟州航空", "济州航空"],
    "TW": ["T'way Air", "T'way", "Tway Air", "Tway", "ティーウェイ航空", "ティーウェイ", "德威航空"],
    "LJ": ["Jin Air", "ジンエアー", "真航空"],
}
_ALIAS_LIST = sorted([(a, c) for c, arr in _AIRLINE_ALIASES.items() for a in arr],
                     key=lambda x: -len(x[0]))
_AIR_NAME_RE = re.compile("|".join(re.escape(a) for a, _ in _ALIAS_LIST), re.I)
_AIR_ALIAS_CODE = {a.lower(): c for a, c in _ALIAS_LIST}
_AIR_CODE_RE = re.compile(r"(?<![A-Za-z0-9])(RS|ZE|HO|MU|KE|OZ|7C|TW|LJ)\s?(\d{2,4})(?![0-9])")

def _air_segments(text):
    """Split into sentence / parenthesis clauses (full-width punctuation normalised)."""
    text = text.translate(str.maketrans({"（": "(", "）": ")", "；": ";", "．": ".", "！": "!", "？": "?"}))
    out = []
    for part in re.split(r"[。！？!?;；\n]|(?<=\.)(?=\s|$)", text):
        buf, cur, depth = "", "", 0
        for ch in part:
            if ch == "(":
                out.append(buf); buf, cur, depth = "", "", depth + 1
            elif ch == ")" and depth > 0:
                out.append(cur); cur, depth = "", depth - 1
            elif depth > 0:
                cur += ch
            else:
                buf += ch
        out.append(cur if depth > 0 else buf)
    return out

def _airline_mismatch(label, text):
    bad = []
    for seg in _air_segments(text):
        codes = {m.group(1) for m in _AIR_CODE_RE.finditer(seg)}
        names = {_AIR_ALIAS_CODE[m.group(0).lower()] for m in _AIR_NAME_RE.finditer(seg)}
        if codes and names and codes != names:
            bad.append(f"{label} codes={sorted(codes)} names={sorted(names)} «{seg.strip()[:110]}»")
    return bad

_alert_srcs, _air_docs = [], []
_ta = json.loads((ROOT/"hub/data/today-alerts.json").read_text())
def _walk_alerts(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): _walk_alerts(v, f"{p}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): _walk_alerts(v, f"{p}[{i}]")
    elif isinstance(o, str):
        _alert_srcs.append((f"today-alerts.json{p}", o))
_walk_alerts(_ta)
_air_docs.append(("today-alerts.json", json.dumps(_ta, ensure_ascii=False)))
# build script: AST string constants (implicit '...' '...' concatenations are merged)
_py_strs = [n.value for n in ast.walk(ast.parse((ROOT/"scripts/build_alerts_pages.py").read_text()))
            if isinstance(n, ast.Constant) and isinstance(n.value, str)]
for _i, _ps in enumerate(_py_strs):
    _alert_srcs.append((f"build_alerts_pages.py#{_i}", _ps))
_air_docs.append(("build_alerts_pages.py", "\n".join(_py_strs)))
def _html_text(t):
    t = re.sub(r"<!--.*?-->|<script.*?</script>|<style.*?</style>", " ", t, flags=re.S)
    return re.sub(r"<[^>]+>", " ", t)
for _lf in ["en/alerts/index.html", "ja/alerts/index.html", "tw/alerts/index.html",
            "cn/alerts/index.html", "es/alerts/index.html"]:
    _lt2 = _html_text((ROOT/_lf).read_text())
    _alert_srcs.append((_lf, _lt2)); _air_docs.append((_lf, _lt2))
# P1-ALERTS-TIME-LITERAL (2026-12-31): a copy placeholder ({time}, {en_day} …) left
# unfilled in the visible text means the daily copy used a STAMP placeholder the
# renderer never filled (34a90614 shipped {time} on all five /alerts/ pages).
for _lf in ["en/alerts/index.html", "ja/alerts/index.html", "tw/alerts/index.html",
            "cn/alerts/index.html", "es/alerts/index.html"]:
    _ph = sorted(set(re.findall(r"\{[a-z_]+\}", _html_text((ROOT/_lf).read_text()))))
    check(_lf + " no unfilled copy placeholder", not _ph, ",".join(_ph[:5]))
for _hf in ["index.html", "ja/index.html", "tw/index.html",
            "cn/index.html", "es/index.html"]:  # 2027-01-01: /en/ is a redirect stub, no longer a home
    _ht = (ROOT/_hf).read_text()
    _hm = re.search(r"<!-- KTB-ALERTS:START.*?<!-- KTB-ALERTS:END.*?-->", _ht, re.S)
    if not _hm:
        check(f"{_hf} KTB-ALERTS block present", False)
        continue
    _bt = _html_text(_hm.group(0))
    _alert_srcs.append((_hf + " KTB-ALERTS", _bt)); _air_docs.append((_hf + " KTB-ALERTS", _bt))
_air_bad, _air_codes = [], 0
for _lbl, _txt in _alert_srcs:
    _air_codes += len(_AIR_CODE_RE.findall(_txt))
    _air_bad += _airline_mismatch(_lbl, _txt)
    if _lbl.rsplit(".", 1)[-1] in ("cn", "tw"):  # today-alerts.json cn/tw fields
        if re.search(r"(Air Seoul|首尔航空|首爾航空|에어서울|RS\s?\d)", _txt) and re.search(r"易斯达|易斯達", _txt):
            _air_bad.append(_lbl + ": Air Seoul context mixed with 易斯达/易斯達")
        if re.search(r"(Juneyao|吉祥航空|HO\s?\d)", _txt) and re.search(r"东方航空|東方航空", _txt):
            _air_bad.append(_lbl + ": Juneyao/HO context mixed with 东方航空/東方航空")
# document level: RS/ZE/HO/MU names (the four coded airlines in the alert set)
# may appear only where that airline's flight code also appears in the document.
for _lbl, _dt in _air_docs:
    _dc = {m.group(1) for m in _AIR_CODE_RE.finditer(_dt)}
    _dn = {_AIR_ALIAS_CODE[m.group(0).lower()] for m in _AIR_NAME_RE.finditer(_dt)}
    for _a in sorted((_dn & {"RS", "ZE", "HO", "MU"}) - _dc):
        _air_bad.append(f"{_lbl}: {_a} name present with no {_a} flight code in the document")
check("airline code↔name consistency (alerts json/script/5 pages/6 homes)",
      not _air_bad, f"{len(_alert_srcs)} sources, {_air_codes} flight-code tokens" if not _air_bad
      else " | ".join(_air_bad[:3]))

# (2) localized pages: <title>+<h1> must carry the page's own language script.
# Known pre-existing exceptions (cn. Worker relays the shared /tools/ pages with
# an English static head) are allowlisted as WARN; any new page is FAIL.
_LOCALE_RE = {"ja": re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]"),
              "tw": re.compile(r"[\u4e00-\u9fff]"),
              "cn": re.compile(r"[\u4e00-\u9fff]")}
_ES_ACCENT = re.compile(r"[áéíóúñü¿¡]")
_ES_WORDS = set("de la el en y los las del al para con por qué cómo cuándo gratis hoy guía viaje seúl corea un una es son a su sus más o lugares comida cerca".split())
_LANG_ALLOW = {
    "cn/tools/arrival-checklist/index.html",
    "cn/tools/day-route/index.html",
    "cn/tools/order-card/index.html",
    "cn/tools/seoul-transit-map/index.html",
    "cn/tools/subway-cost-calc/index.html",
}
_lang_pages, _lang_new, _lang_known = 0, [], []
for _d in ("ja", "tw", "cn", "es"):
    for _p in sorted((ROOT/_d).rglob("*.html")):
        _lang_pages += 1
        _lt = _p.read_text(errors="ignore")
        _tm = re.search(r"<title[^>]*>(.*?)</title>", _lt, re.S | re.I)
        _h1m = re.search(r"<h1[^>]*>(.*?)</h1>", _lt, re.S | re.I)
        _head = re.sub(r"<[^>]+>", " ", ((_tm.group(1) if _tm else "") + " " + (_h1m.group(1) if _h1m else ""))).strip()
        if _d == "es":
            _hl = _head.lower()
            _ok = bool(_ES_ACCENT.search(_hl)) or bool(set(re.findall(r"[a-z]+", _hl)) & _ES_WORDS)
        else:
            _ok = bool(_LOCALE_RE[_d].search(_head))
        if not _ok:
            _rel = _p.relative_to(ROOT).as_posix()
            if _rel in _LANG_ALLOW: _lang_known.append(_rel)
            else: _lang_new.append(_rel + " :: " + re.sub(r"\s+", " ", _head)[:70])
print(f"INFO locale title/h1 scan: {_lang_pages} pages · allowlisted WARN {len(_lang_known)} · new {len(_lang_new)}")
for _w in _lang_known: print("WARN locale title/h1 known limitation:", _w)
check("locale title/h1 language (ja/tw/cn/es, new inflow only)", not _lang_new,
      f"{_lang_pages} pages · known WARN {len(_lang_known)}" if not _lang_new else " | ".join(_lang_new[:5]))

# (3a) arrival-checklist link cards must not carry a stale single-year 2026
# label (2026–2027 range labels such as locker-fit are period labels, allowed).
_OLD_2026 = re.compile(r"(?<![\d–—-])2026(?!\s*[–—-]\s*2027|\d)")
_ARR_A = re.compile(r'<a\b([^>]*href=["\'][^"\']*arrival-checklist[^"\']*["\'][^>]*)>(.*?)</a>', re.S | re.I)
_label_bad, _anchor_n = [], 0
for _p in sorted(ROOT.rglob("*.html")):
    if ".git" in _p.parts: continue
    _t = _p.read_text(errors="ignore")
    for _m in _ARR_A.finditer(_t):
        _anchor_n += 1
        _inner = re.sub(r"<[^>]+>", " ", _m.group(2))
        _attrs = " ".join(re.findall(r'(?:title|aria-label)=["\']([^"\']*)["\']', _m.group(1), re.I))
        _txt = re.sub(r"\s+", " ", _inner + " " + _attrs).strip()
        if _OLD_2026.search(_txt):
            _label_bad.append(_p.relative_to(ROOT).as_posix() + " :: " + _txt[:90])
check("arrival-checklist card label no stale 2026", not _label_bad,
      f"{_anchor_n} anchors" if not _label_bad else " | ".join(_label_bad[:5]))

# (3b) sitemap lastmod for the 10 spot pages must not lag spot-status meta.updated
# (open-today 4 locales are already checked above; 1752c19 fixed a stale one).
_spot_slugs = sorted(_d.name for _d in (ROOT/"spot").iterdir() if _d.is_dir())
_spot_stale = [s + "=" + _entries.get("https://koreatravelbible.com/spot/" + s + "/", "missing")
               for s in _spot_slugs
               if _entries.get("https://koreatravelbible.com/spot/" + s + "/", "") < status["meta"]["updated"]]
check("sitemap spot(10) lastmod>=spot-status date",
      len(_spot_slugs) == 10 and not _spot_stale,
      f"{len(_spot_slugs)} spot pages, updated={status['meta']['updated']}" if not _spot_stale
      else ",".join(_spot_stale[:5]))
print("SKIP 390px overflow (needs browser; run check_pages_390.py)")

# ── 2027-01-01 index optimisation step 1 guards ─────────────────────────────
# / is the English canonical home (6 hreflang links, x-default /); /en/ is a
# noindex redirect stub to / (GitHub Pages cannot send a 301) and left the
# sitemap; the /en/ long-form FAQ guide now lives on / inside #ktb-faq-guide.
_home_txt = (ROOT / "index.html").read_text(encoding="utf-8")
_alts = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', _home_txt))
_want_alts = {"en": "https://koreatravelbible.com/", "ja": "https://koreatravelbible.com/ja/",
              "zh-Hant": "https://koreatravelbible.com/tw/", "zh-Hans": "https://cn.koreatravelbible.com/",
              "es": "https://koreatravelbible.com/es/", "x-default": "https://koreatravelbible.com/"}
check("/ hreflang 6 (en root, x-default /)", _alts == _want_alts, str(_alts))
check("sitemap no longer lists /en/", "https://koreatravelbible.com/en/" not in _entries)
for _lf in ("ja/index.html", "tw/index.html", "es/index.html", "cn/index.html"):
    _lt = (ROOT / _lf).read_text(encoding="utf-8")
    check(_lf + " hreflang en+x-default -> /",
          '<link rel="alternate" hreflang="en" href="https://koreatravelbible.com/">' in _lt
          and '<link rel="alternate" hreflang="x-default" href="https://koreatravelbible.com/">' in _lt)
_en_stub = (ROOT / "en/index.html").read_text(encoding="utf-8")
check("/en/ stub noindex + canonical / + refresh -> /",
      'content="noindex,follow"' in _en_stub
      and '<link rel="canonical" href="https://koreatravelbible.com/">' in _en_stub
      and 'url=https://koreatravelbible.com/' in _en_stub
      and len(_en_stub) < 4000, f"{len(_en_stub)} chars")
# 2027-01-02 (Cue live check, ledger 1513): /shop/ returned 404 — the shop page lives
# at /hub/shop/. The doorway stub is noindex, canonical /hub/shop/, refresh to it.
_shop_stub_p = ROOT / "shop/index.html"
_shop_stub = _shop_stub_p.read_text(encoding="utf-8") if _shop_stub_p.exists() else ""
check("/shop/ stub noindex + canonical /hub/shop/ + refresh -> /hub/shop/",
      'content="noindex,follow"' in _shop_stub
      and '<link rel="canonical" href="https://koreatravelbible.com/hub/shop/">' in _shop_stub
      and 'content="0;url=https://koreatravelbible.com/hub/shop/"' in _shop_stub
      and 'location.replace("https://koreatravelbible.com/hub/shop/"+location.search+location.hash)' in _shop_stub
      and len(_shop_stub) < 4000, f"{len(_shop_stub)} chars")
_faq_ids = ("answer", "airport", "cards", "refund", "fail", "esim", "maps", "book", "winter")
check("/ keeps the 9 FAQ answers + #ktb-faq-guide",
      'id="ktb-faq-guide"' in _home_txt and all(f'<section id="{i}">' in _home_txt for i in _faq_ids))

# robots.txt 2027-01-01: the query-param Disallows stop the CSA crawl waste
# (237 ?spot=/?cat=… URLs) and must not block a normal HTML page for any of
# Googlebot / Bingbot / * (they must still fetch /, /en/alerts/, the tools…).
# The site's own CSS/JS carry ?v= too, so ?v= is scoped to /hub/data/*?v=.
_rob = (ROOT / "robots.txt").read_text(encoding="utf-8")

def _rob_groups(text):
    groups, cur = [], None
    for ln in text.splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        if ln.lower().startswith("user-agent:"):
            if cur is None or cur["rules"]:
                cur = {"ua": [], "rules": []}; groups.append(cur)
            cur["ua"].append(ln.split(":", 1)[1].strip())
        elif cur is not None and ":" in ln:
            k, v = ln.split(":", 1); cur["rules"].append((k.strip().lower(), v.strip()))
    return groups

def _rob_match(pat, path):
    if pat.endswith("$"):
        rx = "^" + re.escape(pat[:-1]).replace(r"\*", ".*") + "$"
    else:
        rx = "^" + re.escape(pat).replace(r"\*", ".*") 
    return re.match(rx, path) is not None

def _rob_ok(ua, path, groups):
    sel = [g for g in groups if any(a == "*" or a.lower() in ua.lower() for a in g["ua"])]
    best = (0, None)
    for g in sel:
        for k, v in g["rules"]:
            if v and _rob_match(v, path):
                n = len(v.replace("*", ""))
                if n > best[0] or (n == best[0] and k == "allow" and best[1] != "allow"):
                    best = (n, k)
    return best[1] != "disallow"

_rg = _rob_groups(_rob)
_rob_allow = ["/", "/en/alerts/", "/ja/alerts/", "/tw/alerts/", "/es/alerts/", "/tools/ktx-open/",
              "/ja/tools/ktx-open/", "/en/help/", "/ja/help/", "/open-today/", "/wire/", "/ja/", "/tw/",
              "/es/", "/cn/", "/hub/nearby/", "/near/seoul/seoul-open-seollal/",
              "/tw/near/seoul/seoul-open-seollal/", "/assets/ktb-home-p2.css?v=20270101a",
              "/hub/hub.css?v=20270101a", "/hub/data/spots.json"]
_rob_deny = ["/hub/nearby/?spot=12", "/hub/nearby/?cat=food", "/hub/nearby/?flag=rain",
             "/tools/order-card/?spot=35&tab=taxi&name=x", "/tools/day-route/?mode=saved&days=3",
             "/hub/nearby/?saved=1", "/tools/airport-transfer/?area=myeongdong",
             "/hub/data/home-open.json?v=20261220a"]
_rb = [f"{ua}:{p}" for ua in ("*", "Googlebot", "Bingbot", "GPTBot") for p in _rob_allow
       if not _rob_ok(ua, p, _rg)]
check("robots allows normal HTML pages (Googlebot/Bingbot/*)", not _rb, ",".join(_rb[:5]))
_rn = [f"{ua}:{p}" for ua in ("*", "Googlebot", "Bingbot", "GPTBot") for p in _rob_deny
       if _rob_ok(ua, p, _rg)]
check("robots blocks ?spot=/?cat=/?flag=/?tab=/?mode=/?days=/?saved=/?area=/?v=", not _rn,
      ",".join(_rn[:5]))
# ── 2027-01-02: /s/ short-link client wiring (798 stage 2 follow-up) ───────
# The long share link is the default; only the explicit "Short link" chip / panel
# button posts to /s/api/create, via assets/ktb-shortlink.js. A regression that
# drops the helper, the hooks, or the long-share path is caught here.
_sl_helper = ROOT / "assets/ktb-shortlink.js"
_sl_share = (ROOT / "assets/ktb-share.js").read_text(encoding="utf-8")
_sl_route = (ROOT / "assets/ktb-route-share.js").read_text(encoding="utf-8")
check("shortlink client: helper + share/route hooks present",
      _sl_helper.exists()
      and "/s/api/create" in _sl_helper.read_text(encoding="utf-8")
      and "ktb-shortlink.js" in _sl_share and "data-ktb-short" in _sl_share
      and "ktb-shortlink.js" in _sl_route and "rs-short" in _sl_route)
_sl_share_nc = re.sub(r"/\*.*?\*/", "", _sl_share, flags=re.S)
_sl_route_nc = re.sub(r"/\*.*?\*/", "", _sl_route, flags=re.S)
check("shortlink client: API only via explicit short option, long share intact",
      _sl_share_nc.count("/s/api/create") == 0 and _sl_route_nc.count("/s/api/create") == 0
      and "navigator.share({ title: title, text: text, url: url })" in _sl_share
      and "function doShare(p)" in _sl_route
      and "'#r=1.' + b64uEnc(p)" in _sl_route)

if "--live" in sys.argv:
    for url in ["https://koreatravelbible.com/open-today/",
                "https://cn.koreatravelbible.com/open-today/",
                "https://koreatravelbible.com/hub/data/spot-status.json"]:
        try:
            with urllib.request.urlopen(url, timeout=15) as r:
                body = r.read().decode("utf-8", "ignore")
            check("live "+url, r.status == 200 and (today in body or "open-today" in url))
        except Exception as e:
            check("live "+url, False, str(e))
print("RESULT", "FAIL "+",".join(fails) if fails else "ALL PASS")
sys.exit(1 if fails else 0)
