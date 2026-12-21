#!/usr/bin/env python3
"""759 H3: post-deploy self-check (run within 30 min of a deploy).

Static checks on the repo tree; --live also fetches the public URLs.
Exit 1 on any failure so a scheduler/CI step can alert.
390px overflow needs a real browser and is reported as SKIP here.
"""
import json, re, sys, urllib.request
from datetime import datetime, timedelta, timezone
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
                    and u != "https://koreatravelbible.com/cn/open-today/"]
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
print("SKIP 390px overflow (needs browser; run check_pages_390.py)")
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
