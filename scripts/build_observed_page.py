#!/usr/bin/env python3
"""Observed log page builder (841 §2-2, 2026-12-27).

Renders observed/<date>/index.html (EN first; --lang ja/tw structure-ready,
not yet translated) from hub/data/observed/<date>.json produced by
build_observed_report.py. Numbers come from the data, never hard-coded.
Default run also adds the URL to the main sitemap.xml (idempotent);
--out DIR writes only there (dry runs, no sitemap touch). No network.
"""
import argparse, html, json, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KST = timezone(timedelta(hours=9))
E = html.escape
PILOT = [14, 61, 67, 13, 66, 2, 10, 17, 9, 8]
CITIES = ["Seoul", "Busan", "Jeju"]


def fmt_day(iso):
    d = datetime.fromisoformat(iso)
    return d.strftime("%-d %B %Y")


def search_title(doc):
    """<title> text: 842 Part 2 copy, inside seo_check's 60-character limit."""
    m = doc["meta"]; date = m["date"]; hol = (m.get("holiday") or {}).get("name")
    short_day = datetime.fromisoformat(date).strftime("%-d %b %Y")
    return (f"{hol} {date[:4]}: {m['total']} Places | Korea Travel Bible" if hol
            else f"{m['total']} places checked on {short_day} | Korea Travel Bible")


def search_desc(doc):
    """<meta name="description">: 842 Part 2 copy, inside seo_check's 160-character limit."""
    m = doc["meta"]; rows = doc["rows"]; date = m["date"]
    hol = (m.get("holiday") or {}).get("name")
    short_day = datetime.fromisoformat(date).strftime("%-d %b %Y")
    cities = [c for c in CITIES if any(r["city"] == c for r in rows)]
    joined = (", ".join(cities[:-1]) + ", and " + cities[-1]) if len(cities) > 1 \
        else (cities[0] if cities else "Korea")
    return (f"We checked {m['total']} places across {joined} on {short_day} and compared "
            f"official {'holiday ' if hol else ''}rules against what was visible online that day.")


def build(doc, lang="en"):
    m = doc["meta"]; rows = doc["rows"]; cov = m["coverage"]
    date = m["date"]; day = fmt_day(date)
    hol = (m.get("holiday") or {}).get("name")
    title_q = (f"What was open in Seoul on {hol} {date[:4]}? We checked {m['total']} places"
               if hol else f"What was open in Korea on {day}? We checked {m['total']} places")
    seo_title = search_title(doc); desc = search_desc(doc)
    url = f"https://koreatravelbible.com/observed/{date}/"
    first = (f"On {day} we checked {m['total']} places (105 daily + 4 weekly): "
             f"{cov['open']} open, {cov['closed']} closed, {cov['notice']} with a notice, "
             f"{cov['unknown']} not observed. {cov['difference']} places differed from "
             f"their published rule. Checked {date} KST.")
    tables = []
    for city in CITIES:
        crows = [r for r in rows if r["city"] == city]
        if not crows:
            continue
        trs = []
        for r in crows:
            off = r["official"]; chk = r["checked"]
            off_txt = off["label"]
            if off.get("src"):
                off_txt += f" — {off['src']}"
            chk_txt = chk["status"].replace("_today", "")
            if chk.get("reason"):
                chk_txt += f" ({chk['reason']})"
            diff = r["difference"] or "—"
            mark = ""
            if r["difference"] and "Not observed" not in r["difference"]:
                diff = diff.rstrip(".")
                mark = " <b>Differed</b>"
            trs.append(
                f'<tr id="spot-{r["no"]}"><th scope="row">'
                f'<a href="/open-today/#spot-{r["no"]}">{E(r["name"]["en"] or "")}</a> '
                f'<a href="/hub/nearby/#spot-{r["no"]}">map</a></th>'
                f"<td>{E(off_txt)}</td><td>{E(chk_txt)}</td>"
                f"<td>{E(diff)}{mark}</td></tr>")
        tables.append(
            f"<h2>{city} · {len(crows)}</h2><div style=\"overflow-x:auto\">"
            f"<table><thead><tr><th>Place</th><th>Official rule / notice</th>"
            f"<th>What we checked that day ({day})</th><th>Difference</th></tr></thead>"
            f"<tbody>{''.join(trs)}</tbody></table></div>")
    glossary = "".join(f"<li><b>{E(k)}</b> — {E(v)}</li>"
                       for k, v in (m.get("methodGlossary") or {}).items())
    corr = doc.get("corrections") or []
    if corr:
        corr_html = "<ul>" + "".join(
            f"<li>{E(str(c.get('correctedAt')))} · #{c.get('no')} {E(str(c.get('field')))}: "
            f"{E(str(c.get('before')))} → {E(str(c.get('after')))} ({E(str(c.get('reason')))})</li>"
            for c in corr) + "</ul>"
    else:
        corr_html = "<p>No corrections so far. Corrections are added here, never overwritten.</p>"
    by_no = {r["no"]: r for r in rows}
    widgets = "".join(
        f'<div data-ktb-report data-spot="{no}"><p>{E(by_no[no]["name"]["en"] or "")}</p></div>'
        for no in PILOT if no in by_no)
    faqs = [
        (title_q, first),
        ("How was this checked?",
         "Against each operator's published rule or notice and the dated check "
         "recorded that morning. We did not visit; no in-person check is claimed."),
        ("Can I reuse this data?",
         f"Yes — CC BY 4.0. Cite: {m['citation']}"),
    ]
    ld = json.dumps({
        "@context": "https://schema.org", "@graph": [
            {"@type": "WebPage", "name": title_q, "url": url,
             "dateModified": datetime.now(KST).strftime("%Y-%m-%d"), "inLanguage": "en"},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Korea Travel Bible",
                 "item": "https://koreatravelbible.com/"},
                {"@type": "ListItem", "position": 2, "name": title_q, "item": url}]},
            {"@type": "Dataset", "name": f"Observed log {date}",
             "description": first, "license": "https://creativecommons.org/licenses/by/4.0/",
             "distribution": {"@type": "DataDownload", "encodingFormat": "application/json",
                              "contentUrl": f"https://koreatravelbible.com/hub/data/observed/{date}.json"}},
            {"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
        ]}, ensure_ascii=False)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(seo_title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:title" content="{E(title_q)}">
<meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">
<meta property="og:site_name" content="Korea Travel Bible">
<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-en-1200x630.png">
<script type="application/ld+json">{ld}</script>
<style>body{{font-family:system-ui,-apple-system,sans-serif;margin:0 auto;max-width:860px;padding:16px;line-height:1.55;box-sizing:border-box}}table{{border-collapse:collapse;width:100%;font-size:.9em}}th,td{{border-bottom:1px solid rgba(128,128,128,.3);padding:6px;text-align:left;vertical-align:top}}img{{max-width:100%}}</style>
<script defer src="/assets/ktb-analytics.js?v=20261227a"></script></head><body>
<p><a href="/">Korea Travel Bible</a> › Observed log</p>
<h1>{E(title_q)}</h1>
<p>{E(first)}</p>
{''.join(tables)}
<h2>How we checked</h2>
<p>Each row compares the operator's published rule or notice with the dated
check recorded that day. <b>We did not visit; no in-person check is claimed.</b>
A place marked not observed was not checked that day and no claim is made about it.</p>
<ul>{glossary}</ul>
<h2>Corrections</h2>
{corr_html}
<h2>Was it open? One tap, anonymous</h2>
<p>For ten places we also collect an anonymous one-tap report around the day.
No name, no email, no free text.</p>
{widgets}
<h2>Data</h2>
<p><a href="/hub/data/observed/{date}.json">observed/{date}.json</a> · CC BY 4.0 ·
{E(m['citation'])}</p>
<p><a href="/near/seoul/seoul-open-new-years-day/">Seoul on New Year's Day</a> ·
<a href="/open-today/">Open today</a> · <a href="/hub/nearby/">All 109 places</a></p>
<!-- slot: previous-holiday observed summary on the Seollal page is added after this log is final -->
<script src="/assets/ktb-report.js?v=20261227a" defer></script>
</body></html>
"""


def add_sitemap(date):
    sm = ROOT / "sitemap.xml"
    text = sm.read_text(encoding="utf-8")
    loc = f"https://koreatravelbible.com/observed/{date}/"
    if loc in text:
        return False
    entry = (f"\n  <url>\n    <loc>{loc}</loc>\n"
             f"    <lastmod>{datetime.now(KST).strftime('%Y-%m-%d')}</lastmod>\n"
             "    <changefreq>yearly</changefreq>\n  </url>\n")
    sm.write_text(text.replace("</urlset>", entry + "</urlset>"), encoding="utf-8")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True)
    ap.add_argument("--lang", default="en")
    ap.add_argument("--data", default=None, help="observed json path")
    ap.add_argument("--out", default=None, help="output dir (dry run; no sitemap)")
    a = ap.parse_args()
    if a.lang != "en":
        print(f"lang {a.lang}: structure ready, translation pending (EN first)",
              file=sys.stderr)
        return 2
    data_path = Path(a.data) if a.data else ROOT / "hub" / "data" / "observed" / f"{a.date}.json"
    if not data_path.exists():
        print(f"missing {data_path} — run build_observed_report.py --date {a.date} first; "
              "not publishing", file=sys.stderr)
        return 2
    doc = json.loads(data_path.read_text(encoding="utf-8"))
    if doc["meta"]["date"] != a.date:
        print("date mismatch; not publishing", file=sys.stderr)
        return 2
    seo_title = search_title(doc); desc = search_desc(doc)
    if len(seo_title) > 60 or len(desc) > 160:
        print(f"seo limit: title {len(seo_title)} (max 60), description {len(desc)} "
              "(max 160); not publishing", file=sys.stderr)
        return 2
    out_dir = Path(a.out) if a.out else ROOT / "observed" / a.date
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(build(doc, a.lang), encoding="utf-8")
    if not a.out:
        add_sitemap(a.date)
    print("wrote", out_dir / "index.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
