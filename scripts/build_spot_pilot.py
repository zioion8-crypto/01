#!/usr/bin/env python3
"""838 P2: /spot/{slug}/ pilot pages for 10 places (EN first).

Facts come only from hub/data/spots.json + hub/data/rich/{no}.json +
hub/data/spot-status.json.  The status sentence is dated from
spot-status.json meta.updated (the daily check date, KST) — the same
canonical date build_open_today.py uses — so the page never claims a
stale "today": the old hardcoded 2026-12-27 date left all 10 pages a
day behind on 2026-12-28 (Deoksugung answered "Yes — open" on its
Monday closure, Namdaemun "No — closed").  Live status stays on
/open-today/#spot-N.  Expansion beyond these 10 waits for the 4-week
SoA comparison.

Run from the repo root (after build_spot_status.py has written today's
spot-status.json):
  python3 scripts/build_spot_pilot.py [--date YYYY-MM-DD]

The date gate refuses to build when spot-status.json's meta.updated is
not the target day (KST today, or --date), so a page can never be
re-stamped with a date the data was not checked for.
"""
import argparse
import html
import json
import os
import re
import sys
from datetime import date, datetime, timedelta, timezone

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PILOT = [14, 16, 67, 10, 61, 26, 28, 31, 35, 96]
KST = timezone(timedelta(hours=9))


def slugify(name):
    name = re.sub(r"\(.*?\)", "", name)
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def en(v):
    if isinstance(v, dict):
        return v.get("en") or ""
    return str(v or "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help="target KST date YYYY-MM-DD (default: today KST)")
    ap.add_argument("--check", action="store_true",
                    help="verify the 10 pages + sitemap match spot-status; write nothing")
    args = ap.parse_args()

    status_doc = json.load(open(os.path.join(ROOT, "hub/data/spot-status.json"),
                                encoding="utf-8"))
    checked = status_doc["meta"]["updated"]
    want = args.date or os.environ.get("KTB_OPEN_TODAY_DATE") or \
        datetime.now(KST).date().isoformat()
    if checked != want:
        print("BUILD GATE FAILED: spot-status meta.updated=%s != target=%s; "
              "run build_spot_status.py --date %s first" % (checked, want, want),
              file=sys.stderr)
        sys.exit(2)
    day = date.fromisoformat(checked)
    day_phrase = "%s %d %s %d" % (day.strftime("%A"), day.day,
                                  day.strftime("%B"), day.year)
    ver = checked.replace("-", "") + "a"

    spots = {s["no"]: s for s in json.load(
        open(os.path.join(ROOT, "hub/data/spots.json"), encoding="utf-8"))["spots"]}
    status = status_doc["spots"]
    if args.check:
        sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
        bad = []
        for no in PILOT:
            slug = slugify(spots[no]["en"])
            p = os.path.join(ROOT, "spot", slug, "index.html")
            if not os.path.exists(p):
                bad.append(slug + " missing")
                continue
            body = open(p, encoding="utf-8").read()
            if ('"dateModified": "%s"' % checked) not in body:
                bad.append(slug + " dateModified")
            if ("Checked %s KST" % checked) not in body:
                bad.append(slug + " checked date")
            if ("on %s" % day_phrase) not in body:
                bad.append(slug + " answer day")
            pat = re.compile(r"(<url>\s*<loc>https://koreatravelbible\.com/spot/" +
                             re.escape(slug) + r"/</loc>\s*<lastmod>)([^<]*)(</lastmod>)")
            m = pat.search(sm)
            if not m or m.group(2) != checked:
                bad.append(slug + " sitemap lastmod")
        if bad:
            print("CHECK FAIL: " + ", ".join(bad), file=sys.stderr)
            sys.exit(1)
        print("CHECK PASS: 10 /spot/ pages + sitemap lastmod = %s" % checked)
        return
    made = []
    for no in PILOT:
        s = spots[no]
        rich = json.load(open(os.path.join(ROOT, "hub/data/rich/%d.json" % no),
                              encoding="utf-8"))["rich"]
        name = re.sub(r"\s*\(.*?\)\s*", "", s["en"]).strip()
        # alias (2026-12-31, jiha 1365 · YTN Seoul Tower): the operator's new
        # official name next to the old one, so "YTN Seoul Tower open" queries
        # land on the same page. Spot 16 only.
        alias = (s.get("alias") or {}).get("en") or ""
        if alias:
            head, sep, tail = name.partition(" & ")
            name = ("%s (%s)%s%s" % (head, alias, sep, tail)) if sep else ("%s (%s)" % (name, alias))
        slug = slugify(s["en"])
        st = status[str(no)]["status"]
        base_answer = {
            "open": "Yes — %s was open on %s." % (name, day_phrase),
            "closed_today": "No — %s was closed on %s (regular closing day)." % (name, day_phrase),
            "notice": "%s was open with a notice on %s." % (name, day_phrase),
            "unknown": "%s was not confirmed for %s; it is never shown as open without observation." % (name, day_phrase),
        }[st]
        # 2026-12-31 (jiha 1365 · 2027-01-01 observatory closure): a notice that
        # is active today or starts within 14 days adds one "heads-up" sentence
        # to the answer, the FAQPage answer and the page body — the first
        # sentence a search snippet or AI overview quotes. Texts come from
        # spots.json notice.headsup (never written here); no notice, no change.
        notice = s.get("notice") or {}
        heads_up = ""
        n_from, n_to = notice.get("from"), notice.get("to")
        if notice and (n_from or n_to):
            try:
                d_from = date.fromisoformat(n_from) if n_from else None
                d_to = date.fromisoformat(n_to) if n_to else None
            except ValueError:
                d_from = d_to = None
            live_now = (d_from is None or day >= d_from) and (d_to is None or day <= d_to)
            soon = d_from is not None and 0 <= (d_from - day).days <= 14
            if (live_now or soon) and not (d_to is not None and day > d_to):
                heads_up = en(notice.get("headsup") or {})
        answer = ("%s %s" % (base_answer, heads_up)).strip() if heads_up else base_answer
        facts = []
        for label, key in (("Hours", "hours"), ("Closed", "closed"),
                           ("Price", "priceRange"), ("Nearest station", "subway")):
            v = en(rich.get(key))
            if v:
                facts.append((label, v))
        facts.append(("Address", s["addr"]))
        assert len(facts) >= 3 and rich.get("sourceUrl"), no
        title = "Is %s open today?" % name
        if len(title) > 60:
            # keep the whole name + alias; drop "today" before cutting mid-word
            short_title = "Is %s open?" % name
            title = short_title if len(short_title) <= 60 else title[:57].rstrip() + "?"
        desc = ("%s Hours, closing days and price, checked %s KST — "
                "with the official source." % (answer, checked))
        if len(desc) > 160:
            # a heads-up answer is too long for 160 characters: use the base
            # answer plus the notice's one-line short form and the check stamp.
            desc_short = ""
            if heads_up:
                desc_short = ("%s %s Checked %s KST." % (
                    base_answer, en(notice.get("headsupShort") or {}), checked)).strip()
            if desc_short and len(desc_short) <= 160:
                desc = desc_short
            else:
                cut = desc[:160]
                desc = (cut[:cut.rfind(" ")].rstrip(" ,;—-") + "…") if " " in cut else cut
        url = "https://koreatravelbible.com/spot/%s/" % slug
        faq_q = "Is %s open today?" % name
        faq_a = "%s Checked %s KST. Live status: https://koreatravelbible.com/open-today/#spot-%d" % (
            answer, checked, no)
        ld = json.dumps({"@context": "https://schema.org", "@graph": [
            {"@type": "WebPage", "name": title, "url": url,
             "dateModified": checked, "inLanguage": "en"},
            {"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": faq_q,
                 "acceptedAnswer": {"@type": "Answer", "text": faq_a}}]},
        ]}, ensure_ascii=False)
        rows = "".join("<dt>%s</dt><dd>%s</dd>" % (html.escape(k), html.escape(v))
                       for k, v in facts)
        page = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<meta property="og:type" content="article">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:site_name" content="Korea Travel Bible">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">%s</script>
<script defer src="/assets/ktb-analytics.js?v=%s"></script>
</head>
<body>
<main>
<p><a href="https://koreatravelbible.com/">Korea Travel Bible</a> · %s</p>
<h1>%s</h1>
<p>%s Checked %s KST.</p>
<dl>%s</dl>
<p>Source: <a href="%s" rel="nofollow noopener">official page</a> — read %s.</p>
<p><a href="https://koreatravelbible.com/open-today/#spot-%d">Today's status for all 109 checked places</a> ·
<a href="https://koreatravelbible.com/hub/nearby/#spot-%d">Map, price and nearby places</a></p>
</main>
</body>
</html>
""" % (html.escape(title), html.escape(desc), url, html.escape(title),
       html.escape(desc), url, ld, ver, html.escape(s["city"]),
       html.escape(faq_q), html.escape(answer), checked, rows,
       html.escape(rich["sourceUrl"]), checked, no, no)
        out = os.path.join(ROOT, "spot", slug, "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(page)
        made.append(url)
    # sitemap entries: re-stamp lastmod of an existing /spot/ entry in place
    # (the old code only appended missing URLs, so lastmod froze at 2026-12-27).
    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    for url in made:
        pat = re.compile(r"(<url>\s*<loc>" + re.escape(url) +
                         r"</loc>\s*<lastmod>)([^<]*)(</lastmod>)")
        if pat.search(sm):
            sm = pat.sub(lambda m: m.group(1) + checked + m.group(3), sm)
        else:
            entry = ("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n"
                     "    <changefreq>weekly</changefreq>\n"
                     "    <priority>0.6</priority>\n  </url>\n" % (url, checked))
            sm = sm.replace("</urlset>", entry + "</urlset>", 1)
    open(sm_path, "w", encoding="utf-8").write(sm)
    print("\n".join(made))


if __name__ == "__main__":
    main()
