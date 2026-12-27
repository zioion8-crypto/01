#!/usr/bin/env python3
"""838 P2: /spot/{slug}/ pilot pages for 10 places (EN first).

Facts come only from hub/data/spots.json + hub/data/rich/{no}.json +
hub/data/spot-status.json.  The status sentence is dated (checked
2026-12-27 KST) so the page never claims a stale "today"; live status
stays on /open-today/#spot-N.  Expansion beyond these 10 waits for the
4-week SoA comparison.
"""
import html
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PILOT = [14, 16, 67, 10, 61, 26, 28, 31, 35, 96]
CHECKED = "2026-12-27"


def slugify(name):
    name = re.sub(r"\(.*?\)", "", name)
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def en(v):
    if isinstance(v, dict):
        return v.get("en") or ""
    return str(v or "")


def main():
    spots = {s["no"]: s for s in json.load(
        open(os.path.join(ROOT, "hub/data/spots.json"), encoding="utf-8"))["spots"]}
    status = json.load(open(os.path.join(ROOT, "hub/data/spot-status.json"),
                            encoding="utf-8"))["spots"]
    made = []
    for no in PILOT:
        s = spots[no]
        rich = json.load(open(os.path.join(ROOT, "hub/data/rich/%d.json" % no),
                              encoding="utf-8"))["rich"]
        name = re.sub(r"\s*\(.*?\)\s*", "", s["en"]).strip()
        slug = slugify(s["en"])
        st = status[str(no)]["status"]
        answer = {
            "open": "Yes — %s was open on Sunday 27 December 2026." % name,
            "closed_today": "No — %s was closed on Sunday 27 December 2026 (regular closing day)." % name,
            "notice": "%s was open with a notice on Sunday 27 December 2026." % name,
            "unknown": "%s was not confirmed for Sunday 27 December 2026; it is never shown as open without observation." % name,
        }[st]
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
            title = title[:57].rstrip() + "?"
        desc = ("%s Hours, closing days and price, checked %s KST — "
                "with the official source." % (answer, CHECKED))[:160]
        url = "https://koreatravelbible.com/spot/%s/" % slug
        faq_q = "Is %s open today?" % name
        faq_a = "%s Checked %s KST. Live status: https://koreatravelbible.com/open-today/#spot-%d" % (
            answer, CHECKED, no)
        ld = json.dumps({"@context": "https://schema.org", "@graph": [
            {"@type": "WebPage", "name": title, "url": url,
             "dateModified": CHECKED, "inLanguage": "en"},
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
<script defer src="/assets/ktb-analytics.js?v=20261227a"></script>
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
       html.escape(desc), url, ld, html.escape(s["city"]),
       html.escape(faq_q), html.escape(answer), CHECKED, rows,
       html.escape(rich["sourceUrl"]), CHECKED, no, no)
        out = os.path.join(ROOT, "spot", slug, "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(page)
        made.append(url)
    # sitemap entries (idempotent)
    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    for url in made:
        if url not in sm:
            entry = ("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n"
                     "    <changefreq>weekly</changefreq>\n"
                     "    <priority>0.6</priority>\n  </url>\n" % (url, CHECKED))
            sm = sm.replace("</urlset>", entry + "</urlset>", 1)
    open(sm_path, "w", encoding="utf-8").write(sm)
    print("\n".join(made))


if __name__ == "__main__":
    main()
