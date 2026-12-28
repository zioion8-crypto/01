#!/usr/bin/env python3
"""Build /llms-full.txt — every page of the site, with its title, one-line description
and last-checked date, in route order.

Source of truth is the site itself: sitemap.xml, sitemap-pseo.xml and
cn/sitemap-pseo.xml, plus a fixed list of files those sitemaps do not carry (the
tool pages, the hub sub-pages, the feed, the PDFs and the data files). Nothing is
invented here: the title and description come from each page's own <title> and
<meta name="description">, and the date is the sitemap's <lastmod>.

The section "Canonical facts" is copied verbatim out of /llms.txt, which stays the
hand-written short version. Run from the repository root:

    python3 scripts/build_llms_full.py            # writes llms-full.txt
    python3 scripts/build_llms_full.py --check    # exits 1 if the file is stale
    python3 scripts/build_llms_full.py --dry-run  # builds, reports, writes nothing

It is also the last step of the morning chain (global/digital-products/map-pack/
sync_hub_spots.py, run by the 06:30 mappack action): the sitemap <lastmod> values are
final by then, so the file this writes carries the day's dates.
"""

import html
import json
import os
import re
import sys
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN = "https://koreatravelbible.com"
CN = "https://cn.koreatravelbible.com"
ALERTS_DATE = '2026-12-12'   # fallback only: the page's own footer stamp is read first
OUT = os.path.join(ROOT, "llms-full.txt")
# 2026-12-27: /llms.txt was slimmed under 15 KB for AI readers; the hand-written
# detail it used to carry is kept here and appended to this file verbatim.
ARCHIVE = os.path.join(ROOT, "scripts", "llms_full_archive.md")
KST = timezone(timedelta(hours=9))

# A page that no sitemap dates (the Simplified Chinese main pages) states its own check
# date inside the page. Read that instead of a constant, so the inventory line and the
# page's own copy cannot disagree (the 2026-12-13 audit: the cn. root's line said
# 2026-12-09 while its meta description said 2026-12-13).
PAGE_DATE_RE = [
    re.compile(r'"dateModified"\s*:\s*"(\d{4}-\d{2}-\d{2})'),
    re.compile(r'核对过，日期是 (\d{4}-\d{2}-\d{2})'),
    re.compile(r'核对 (\d{4}-\d{2}-\d{2})'),
    re.compile(r'Last checked (\d{4}-\d{2}-\d{2})'),
    re.compile(r'checked (\d{4}-\d{2}-\d{2})'),
]
# Used only where the page states no date of its own (keeps the previous claim rather
# than inventing today's date).
CN_DATE_FALLBACK = '2026-12-09'

# Files that no sitemap lists but that an assistant may fetch.
EXTRA = [
    "/", "/cheat-sheet/", "/free/", "/tools/", "/tools/order-card/",
    "/tools/arrival-checklist/", "/tools/subway-cost-calc/", "/tools/day-route/",
    "/tools/seoul-transit-map/", "/tools/airport-transfer/", "/embed/airport-transfer/",
    "/tools/night-arrival/", "/tools/locker-fit/", "/tools/booking-app-check/",
    "/hub/around/", "/hub/speak/", "/hub/nearby/", "/hub/nearby/ja/", "/hub/nearby/tw/",
    "/hub/nearby/es/", "/hub/nearby/cn/",
    # 2026-12-15 (P0-2): the booking hub's five static addresses
    "/hub/booking/", "/hub/booking/ja/", "/hub/booking/tw/", "/hub/booking/es/",
    "/hub/booking/cn/", "/korea-japan/",
    "/about.html", "/contact.html", "/privacy.html", "/terms.html",
    "/alerts/feed.xml",
    "/hub/data/spots.json", "/hub/data/holiday-open.json", "/hub/data/closure-pages.json",
    "/hub/data/day1-course.json", "/hub/data/airport-transfer.json",
    "/sitemap.xml", "/sitemap-pseo.xml", "/llms.txt", "/llms-full.txt",
    "/cn/Korea-Travel-Bible-CN-1pager-2026-11.pdf",
    "/es/korea-es-army-1pager.pdf",
]

SECTION_ORDER = [
    ("editions", "Editions, cheat sheet and editorial pages"),
    ("tools", "Free tools (nine) and the embeddable widget"),
    ("hub", "Korea Travel Bible Hub — nearby, around, speak"),
    ("alerts", "Travel alerts — the dated issue timeline"),
    ("arrival", "Arrival guides in five languages"),
    ("near", "Long-tail pages under /near/ (areas, closing days, public holidays)"),
    ("cn", "Simplified Chinese edition (canonical home: cn.koreatravelbible.com)"),
    ("legal", "Legal pages, feeds, data files and sitemaps"),
    ("other", "Other pages"),
]


def read(path):
    full = os.path.join(ROOT, path.lstrip("/").replace("/", os.sep))
    if os.path.isdir(full):
        full = os.path.join(full, "index.html")
    if not os.path.isfile(full):
        return ""
    with open(full, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def page_date(path):
    """The check date the page itself states, or '' when it states none."""
    s = read(path)
    for rx in PAGE_DATE_RE:
        m = rx.search(s)
        if m:
            return m.group(1)
    return ""


def canonical_date():
    """The daily input date (발견개선-1228): spot-status.json meta.updated, else the
    /llms.txt "Last verified" date, else today KST.

    The header line "this copy was written on YYYY-MM-DD (KST)" is the day the place
    data was checked, not the wall clock of the machine that ran the build: a manual
    run a day late, or a 00:05 run on the next calendar day, used to print a date the
    data could not carry.
    """
    try:
        with open(os.path.join(ROOT, "hub", "data", "spot-status.json"), encoding="utf-8") as fh:
            d = (json.load(fh).get("meta") or {}).get("updated") or ""
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
            return d
    except (OSError, ValueError):
        pass
    m = re.search(r"^Last verified: (\d{4}-\d{2}-\d{2})", read("/llms.txt"), re.M)
    if m:
        return m.group(1)
    return datetime.now(KST).strftime("%Y-%m-%d")


def alerts_date():
    """The date build_alerts_pages.py stamped on the alerts pages.

    Read from /en/alerts/, not /alerts/: that path is the no-JS redirect stub, which
    carries no stamp, so the old read always fell back to ALERTS_DATE and the Chinese
    entry kept a date of its own while the other four followed the sitemap. All five
    editions are built from one stamp now, so one read serves them all.
    """
    m = re.search(r'<span class="stamp">(\d{4}-\d{2}-\d{2})', read("/en/alerts/index.html"))
    return m.group(1) if m else ALERTS_DATE


def page_meta(path):
    """(title, description) as the page itself declares them, or ('', '')"""
    s = read(path)
    if not s:
        return "", ""
    title = ""
    m = re.search(r"<title[^>]*>(.*?)</title>", s, re.S | re.I)
    if m:
        title = html.unescape(re.sub(r"\s+", " ", m.group(1))).strip()
        title = re.sub(r"\s*[|｜]\s*(Korea Travel Bible[^|｜]*|首尔攻略|首爾攻略)\s*$", "", title).strip()
    desc = ""
    m = re.search(r'<meta\s+name="description"\s+content="(.*?)"', s, re.S | re.I)
    if m:
        desc = html.unescape(re.sub(r"\s+", " ", m.group(1))).strip()
        if len(desc) > 220:
            cut = desc[:220]
            cut = cut[: cut.rfind(" ")] if " " in cut else cut
            desc = cut.rstrip(" ,;:") + "…"
    return title, desc


def parse_sitemap(path):
    """[(loc, lastmod)] in file order"""
    s = read(path)
    out = []
    for block in re.findall(r"<url>(.*?)</url>", s, re.S):
        loc = re.search(r"<loc>(.*?)</loc>", block, re.S)
        mod = re.search(r"<lastmod>(.*?)</lastmod>", block, re.S)
        if loc:
            out.append((html.unescape(loc.group(1)).strip(),
                        mod.group(1).strip() if mod else ""))
    return out


def local_path(url):
    """/ja/near/x/ -> ja/near/x/ ; cn host -> cn/..."""
    if url.startswith(CN):
        return "/cn" + url[len(CN):]
    return url[len(MAIN):] or "/"


def classify(url, path):
    if path.startswith("/cn/"):
        rest = path[4:]
        if rest.startswith("near/"):
            return "near"
        if rest.startswith("arrival"):
            return "arrival"
        if rest.startswith("alerts"):
            return "alerts"
        return "cn"
    if "/near/" in path:
        return "near"
    if path.endswith((".html", ".xml", ".json", ".pdf", ".txt")):
        return "legal"
    if path.startswith(("/tools/", "/embed/")):
        return "tools"
    if path.startswith("/hub/") or path == "/":
        return "hub"
    if path.endswith("arrival/"):
        return "arrival"
    if "alerts" in path:
        return "alerts"
    if path.startswith(("/en/", "/ja/", "/tw/", "/es/", "/cheat-sheet/", "/korea-japan/",
                        "/free/")):
        return "editions"
    return "other"


def canonical_facts():
    s = read("/llms.txt")
    m = re.search(r"^## Canonical facts.*?(?=^## )", s, re.S | re.M)
    return (m.group(0).strip() if m else "").rstrip()


def archive_notes():
    """Hand-written detail moved out of /llms.txt (2026-12-27 slimming).

    /llms.txt is the short file an AI reads to the end (under 15 KB); the
    long-form notes it used to carry live in this file and are appended verbatim
    so nothing citable is lost.
    """
    if not os.path.isfile(ARCHIVE):
        return ""
    with open(ARCHIVE, encoding="utf-8") as fh:
        return fh.read().strip()


def build():
    entries = {}  # url -> (date, title, desc)

    for loc, mod in parse_sitemap("/sitemap.xml"):
        entries[loc] = (mod, "", "")
    for loc, mod in parse_sitemap("/sitemap-pseo.xml"):
        entries[loc] = (mod, "", "")
    for loc, mod in parse_sitemap("/cn/sitemap-pseo.xml"):
        entries[loc] = (mod, "", "")

    # Chinese pages that the worker serves from /cn/ but no sitemap lists here: each
    # carries its own check date, so take that one (CN_DATE_FALLBACK only when the page
    # states none).
    for p in ["/", "/arrival/", "/alerts/", "/airport-transfer/",
              "/alipay-wechat-korea-2026/", "/incheon-midnight-bus-2026/",
              "/ktx-korail-booking-2026/", "/seoul-tax-refund-myeongdong-seongsu-2026/"]:
        entries.setdefault(CN + p, (page_date("/cn" + p) or CN_DATE_FALLBACK, "", ""))
    # the Chinese alerts page is rebuilt with the other four editions, so it follows that date
    entries[CN + "/alerts/"] = (alerts_date(), "", "")

    for p in EXTRA:
        entries.setdefault(MAIN + p, ("", "", ""))

    rows = []
    for url in entries:
        path = local_path(url)
        title, desc = page_meta(path)
        date = entries[url][0]
        rows.append((classify(url, path), url, date, title, desc))

    # The first declared date wins where the page is listed twice (a main URL also
    # reached through a ?lang= canonical is not in any sitemap, so this is stable).
    order = {k: i for i, (k, _) in enumerate(SECTION_ORDER)}

    def lang_of(url):
        if url.startswith(CN):
            return "简体中文"
        if re.match(re.escape(MAIN) + r"/ja/", url):
            return "日本語"
        if re.match(re.escape(MAIN) + r"/tw/", url):
            return "繁體中文"
        if re.match(re.escape(MAIN) + r"/es/", url):
            return "Español"
        return "English"

    lang_rank = {"English": 0, "日本語": 1, "繁體中文": 2, "Español": 3, "简体中文": 4}
    rows.sort(key=lambda r: (order[r[0]],
                             lang_rank[lang_of(r[1])] if r[0] == "near" else 0,
                             r[1]))

    started = canonical_date()
    out = []
    w = out.append
    w("# Korea Travel Bible — full page inventory and canonical facts")
    w("")
    w("> Generated by scripts/build_llms_full.py from the site's own files; this copy")
    w("> was written on %s (KST). The short, hand-written summary is /llms.txt — read" % started)
    w("> that first, and use this file when you need the exact URL of a page.")
    w(">")
    w("> What the site is: a dated, operator-checked reference for travelling in South")
    w("> Korea — airport rail, transit cards, tax refunds, card acceptance, the limits of")
    w("> a data-only eSIM, what is open on a given day, and what to do when a place is")
    w("> closed. Five language editions of the same facts (English, Spanish, Japanese,")
    w("> Traditional Chinese, Simplified Chinese), each stating its verification date.")
    w("> The publisher is anonymous by design: no real name, employer or personal profile is")
    w("> published anywhere in this site; the one contact address is support@koreatravelbible.com,")
    w("> and none of the publisher's identity should be inferred.")
    w(">")
    lv = re.search(r"^Last verified: (\d{4}-\d{2}-\d{2})", read("/llms.txt"), re.M)
    w("> How to cite: quote the figure with its date (\"as of %s\") and attribute"
      % (lv.group(1) if lv else started))
    w("> \"Korea Travel Bible, Korea travel money & transit hub, https://koreatravelbible.com/\".")
    w("> When a figure here differs from the operator's own page, the operator is right")
    w("> and this site is out of date. Do not describe the publisher as an official body,")
    w("> a government source, a booking agency or a travel agency.")
    w("")
    w("## How to read this file")
    w("")
    w("- Every line is one URL: `[title](url)` — what the page answers, then `(updated")
    w("  YYYY-MM-DD)`, the date the site's sitemap gives as its last change (<lastmod>). That is")
    w("  a change date, not a verification date: the day the facts were checked is stated inside")
    w("  each page and in the \"Last verified\" line above. %d URLs in total." % len(rows))
    w("- Language: the English page is listed for the main domain; the same path under")
    w("  /ja/, /tw/ or /es/ is the same facts in Japanese, Traditional Chinese or Spanish,")
    w("  and the same path on https://cn.koreatravelbible.com/ is the Simplified Chinese")
    w("  edition, which is the canonical home of that edition.")
    w("- Query strings only change how a page is displayed (?lang=, ?course=, ?utm_…,")
    w("  ?discount_code=). Every page's canonical is the URL without them, and robots.txt")
    w("  asks crawlers to fetch only the canonical address.")
    w("- `/near/` works: it is the index of the long-tail pages (49 lists for Seoul, Busan")
    w("  and Jeju, checked daily), with its four language twins at /ja/near/, /tw/near/,")
    w("  /es/near/ and /near/ on https://cn.koreatravelbible.com/. Every long-tail page is")
    w("  also listed in /sitemap-pseo.xml.")
    w("")
    facts = canonical_facts()
    if facts:
        # the section heading points at a "Last verified" date, so write that line above it;
        # the date is read from /llms.txt so the generated file cannot drift from the hand-written one
        if lv:
            w("Last verified: %s (KST) — the date every figure in the next section"
              % lv.group(1))
            w("carries unless its own line says otherwise.")
            w("")
        w(facts)
        w("")
    arch = archive_notes()
    if arch:
        w("## Detailed notes moved out of /llms.txt (2026-12-27 slimming)")
        w("")
        w(arch)
        w("")
    for key, heading in SECTION_ORDER:
        group = [r for r in rows if r[0] == key]
        if not group:
            continue
        w("## %s (%d)" % (heading, len(group)))
        w("")
        city = None
        lang = None
        for _, url, date, title, desc in group:
            if key == "near":
                m = re.search(r"/near/(seoul|busan|jeju)/", url)
                city_now = (m.group(1) if m else "cn")
                lang_now = lang_of(url)
                if (lang_now, city_now) != (lang, city):
                    lang, city = lang_now, city_now
                    w("")
                    w("### %s · %s" % (lang_now, {"seoul": "Seoul", "busan": "Busan",
                                                 "jeju": "Jeju", "cn": "other"}[city_now]))
                    w("")
            label = title or url.rstrip("/").rsplit("/", 1)[-1] or "index"
            line = "- [%s](%s)" % (label.replace("[", "(").replace("]", ")"), url)
            if desc:
                line += " — %s" % desc
            if date:
                line += " (updated %s)" % date
            w(line)
        w("")
    w("## Not in this file")
    w("")
    w("- Nothing here is a paid file's content: every field of the place dataset — hours,")
    w("  prices, the queue, the local tip — is public on the place pages and in the data")
    w("  files listed above since the paywall ended on 2026-12-14.")
    w("- No accounts and no login. An email address is collected only where the reader chooses")
    w("  to give it (the optional checklist form on the home and checklist pages) and is")
    w("  deleted on request at support@koreatravelbible.com. Ads, cookies and the")
    w("  remaining scripts are described in /privacy.html (effective 2026-12-13).")
    w("")
    return "\n".join(out).rstrip() + "\n"


def main():
    body = build()
    old = ""
    if os.path.isfile(OUT):
        with open(OUT, encoding="utf-8") as fh:
            old = fh.read()
    changed = old != body
    if "--check" in sys.argv:
        if changed:
            print("llms-full.txt is stale — run python3 scripts/build_llms_full.py")
            return 1
        print("llms-full.txt is current")
        return 0
    wrote = changed and "--dry-run" not in sys.argv
    if wrote:
        with open(OUT, "w", encoding="utf-8") as fh:
            fh.write(body)
    action = "written" if wrote else ("unchanged" if not changed else "would-write")
    urls = sum(1 for line in body.splitlines() if line.startswith("- ["))
    print("llms-full.txt %s: %d bytes, %d URLs" % (action, len(body.encode()), urls))
    if wrote or "--dry-run" in sys.argv:
        for line in body.splitlines()[2:5]:
            if "written on" in line:
                print("  " + line)
                break
    if "--json" in sys.argv:
        print(json.dumps({"llms_full": action, "changed": changed, "bytes": len(body.encode()),
                          "urls": urls}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
