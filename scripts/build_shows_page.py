#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build /shows/ — the Korea Now · Shows fact board (English pilot, 2026-12-31).

Input : hub/data/shows.json   (dates, venues, prices read from official pages)
Output: shows/index.html      (static, no third-party requests except GA4)

Everything on the page is rendered from the JSON, so a fact is corrected in one
place. The Seori check badge comes from scripts/seori_stamp.py (the same badge
/alerts/, /open-today/ and /changelog/ use), and the JSON-LD Event entries are
built only from records that carry an official start/end date and venue.

    python3 scripts/build_shows_page.py
"""

from __future__ import annotations

import html
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import seori_stamp  # noqa: E402

KST = timezone(timedelta(hours=9))
SITE = "https://koreatravelbible.com"
PAGE_URL = SITE + "/shows/"
OG_IMAGE = SITE + "/assets/og/ktb-og-en-1200x630.png"
OUT = ROOT / "shows" / "index.html"

TITLE = "Seoul shows Jan 2027: Hamilton, Phantom, K-pop — Korea Now"
DESC = ("Checked 1 Jan 2027: Hamilton from Jan 21 at Sejong Center, Phantom's "
        "₩15,000 caption glasses, six K-pop concerts. Official links, free.")


def esc(value) -> str:
    return html.escape(str(value if value is not None else ""), quote=True)


def pence(n) -> str:
    return f"₩{int(n):,}"


# schema.org place type by venue (지하 2026-12-31 실측 처방 R2): theatres are
# PerformingArtsTheater, the two arenas are StadiumOrArena — not MusicVenue.
VENUE_TYPES = {
    "Gocheok Sky Dome": "StadiumOrArena",
    "KSPO DOME (Olympic Gymnastics Arena)": "StadiumOrArena",
}


def venue_type(venue: str) -> str:
    return VENUE_TYPES.get(venue, "PerformingArtsTheater")


def event_language(ev: dict):
    """The language of the performance itself (not the page).

    R1 (2026-12-31): the page is English, but Event.inLanguage is the show's own
    language — Hamilton is performed in English, the nine Korean musicals are in
    Korean, and the K-pop concerts have no confirmed language, so the field is
    left out for them.
    """
    lang = (ev.get("language") or "").strip().lower()
    if lang.startswith("korean"):
        return "ko"
    if lang.startswith("english"):
        return "en"
    return None


def event_jsonld(ev: dict, kind: str) -> dict:
    node = {
        "@type": "TheaterEvent" if kind == "musical" else "MusicEvent",
        "name": ev["title"],
        "startDate": ev["start"],
        "endDate": ev["end"],
        "eventStatus": "https://schema.org/EventScheduled",
        "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
        "location": {
            "@type": venue_type(ev["venue"]),
            "name": ev["venue"],
            "address": {
                "@type": "PostalAddress",
                "streetAddress": ev["address"],
                "addressLocality": "Seoul",
                "addressCountry": "KR",
            },
        },
        "url": PAGE_URL + "#" + ev["id"],
        "description": f"{ev['dates']} at {ev['venue']}. "
                       f"Age: {ev['age']}. Tickets: {ev['prices']}.",
        "isAccessibleForFree": False,
        # GSC 2027-01-02 recommended fields: image is the site's own OG asset
        # (HTTP 200 live), never a hotlinked or invented poster.
        "image": OG_IMAGE,
    }
    lang = event_language(ev)
    if lang:
        node["inLanguage"] = lang
    # organizer / performer / offers.validFrom / offers.availability come from
    # each show's official venue or booking page (stored in hub/data/shows.json).
    # A show whose official page names no fixed performer (cast announced on the
    # day, e.g. Hamilton) leaves the field out on purpose.
    organizers = ev.get("organizers") or []
    if len(organizers) == 1:
        node["organizer"] = {"@type": "Organization", "name": organizers[0]}
    elif organizers:
        node["organizer"] = [{"@type": "Organization", "name": n} for n in organizers]
    performer = (ev.get("performer") or "").strip()
    if performer:
        node["performer"] = {"@type": "PerformingGroup", "name": performer}
    low, high = ev.get("low"), ev.get("high")
    if low and high and ev.get("booking"):
        offers = {
            "@type": "AggregateOffer",
            "priceCurrency": "KRW",
            "lowPrice": low,
            "highPrice": high,
            "url": ev["booking"][0]["url"],
        }
        if ev.get("availability"):
            offers["availability"] = ev["availability"]
        if ev.get("validFrom"):
            offers["validFrom"] = ev["validFrom"]
        node["offers"] = offers
    return node


def row(label: str, value_html: str) -> str:
    return (f'<div class="frow"><dt>{esc(label)}</dt>'
            f'<dd>{value_html}</dd></div>')


def booking_links(ev: dict) -> str:
    out = []
    first = True
    for b in ev.get("booking", []):
        cls = "btn" if first else "btn btn--ghost"
        if ev.get("track") == "concert" and first:
            cls = "btn btn--blue"
        out.append(f'<a class="{cls}" href="{esc(b["url"])}" rel="noopener">'
                   f'{esc(b["label"])} ↗</a>')
        first = False
    return '<div class="clinks">' + "".join(out) + "</div>"


def show_card(ev: dict) -> str:
    kind = ev.get("track", "musical")
    chip = "Musical" if kind == "musical" else "Concert"
    facts = [
        row("Venue", f'<strong>{esc(ev["venue"])}</strong>'
                     f'<span class="muted">{esc(ev["address"])}</span>'
                     f'<span class="muted">{esc(ev["station"])}</span>'),
        row("Showtimes", esc(ev["times"])),
    ]
    if kind == "musical":
        facts.append(row("Language", esc(ev.get("language", ""))))
        if ev.get("subtitles"):
            facts.append(row("Subtitles", esc(ev["subtitles"])))
        facts.append(row("Age · run time", f'{esc(ev["age"])} · {esc(ev["runtime"])}'))
    else:
        facts.append(row("Age", esc(ev["age"])))
    facts.append(row("Tickets", esc(ev["prices"])))
    sub = f'<p class="csub">{esc(ev["sub"])}</p>' if ev.get("sub") else ""
    near = ev.get("near")
    near_html = (f'<p class="cnear"><a class="lnk" href="{esc(near["url"])}">'
                 f'{esc(near["label"])} ↗</a></p>') if near else ""
    return (
        f'<article class="card card--{kind}" id="{esc(ev["id"])}">'
        f'<div class="ctop"><span class="chip">{chip}</span>'
        f'<span class="date">{esc(ev["dates"])}</span></div>'
        f'<h3>{esc(ev["title"])}</h3>{sub}'
        f'<dl class="facts">{"".join(facts)}</dl>'
        + booking_links(ev) + near_html + "</article>"
    )


def build(now: datetime | None = None) -> str:
    data = json.loads((ROOT / "hub" / "data" / "shows.json").read_text(encoding="utf-8"))
    meta = data["meta"]
    musicals = data["musicals"]
    long_runs = data["longRuns"]
    concerts = data["concerts"]
    captions = data["captions"]
    venues = data["venues"]
    tools = data["tools"]
    total = len(musicals) + len(long_runs) + len(concerts)

    now = now or datetime.now(KST)
    today = now.date().isoformat()
    checked_iso = meta["checkedISO"]
    state = seori_stamp.resolve("checked", checked_iso, today)
    if checked_iso == today:
        stamp_date, stamp_time = today, now.strftime("%H:%M")
    else:
        stamp_date = checked_iso
        stamp_time = meta.get("checkedTime") or ""
        if not stamp_time:
            _mk = re.search(r"(\d{2}:\d{2})", meta.get("checkedKst", ""))
            stamp_time = _mk.group(1) if _mk else ""
    stamp = f"{stamp_date} {stamp_time} KST" if stamp_time else f"{stamp_date} KST"
    # 지하 §1.5: one check time for the visible stamp, dateModified and lastReviewed
    # — W3C datetime with the KST offset, never a bare date.
    checked_at = f"{stamp_date}T{stamp_time or '00:00'}:00+09:00"
    badge = seori_stamp.render("en", state, stamp_date, stamp_time or None,
                               sub=f"{total} runs · official pages only")

    # ── JSON-LD: WebPage + BreadcrumbList + one Event per verified run ─────
    official_sources = []
    for ev in musicals + long_runs + concerts:
        for s in ev.get("sources", []):
            if s["url"] not in official_sources:
                official_sources.append(s["url"])
    for c in captions["items"]:
        if c["url"] not in official_sources:
            official_sources.append(c["url"])
    graph = [
        {
            "@type": "WebPage",
            "@id": PAGE_URL + "#page",
            "url": PAGE_URL,
            "name": TITLE,
            "description": DESC,
            "inLanguage": "en",
            "dateModified": checked_at,
            "lastReviewed": checked_at,
            "creditText": "Korea Travel Bible — Korea Now: Seoul shows",
            "isBasedOn": official_sources,
            "isPartOf": {"@type": "WebSite", "name": "Korea Travel Bible", "url": SITE + "/"},
            "publisher": {"@type": "Organization", "name": "Korea Travel Bible", "url": SITE + "/"},
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Korea Travel Bible", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Korea Now · Shows", "item": PAGE_URL},
            ],
        },
    ]
    for ev in musicals + long_runs:
        graph.append(event_jsonld(ev, "musical"))
    for ev in concerts:
        graph.append(event_jsonld(ev, "concert"))
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph},
                    ensure_ascii=False, separators=(", ", ": "))
    ld = ld.replace("</", "<\\/")

    # ── sections ───────────────────────────────────────────────────────────
    brief = [
        ("Hamilton starts Jan 21 at the Sejong Center — the only production performed in English "
         "among these ten musicals. Korean subtitles are not listed on the official page, so "
         "English speakers can follow it without help."),
        ("Phantom of the Opera (to Feb 28) and Rebecca (to Mar 14) rent AI caption glasses for "
         "₩15,000. Mozart!, Wuthering Heights, Along with the Gods and Extraordinary Attorney Woo "
         "list no caption help."),
        ("Six K-pop concerts play Gocheok Sky Dome and KSPO DOME between Jan 1 and Jan 31. "
         "Guil (Line 1) and Olympic Park (Lines 5, 9) are the stations — book through the official "
         "page and check the last train before the encore."),
    ]
    brief_html = "".join(f"<li>{esc(b)}</li>" for b in brief)

    cards_musical = "".join(show_card(s) for s in musicals)
    cards_long = "".join(show_card(s) for s in long_runs)
    cards_concert = "".join(show_card(s) for s in concerts)

    cap_cards = []
    for c in captions["items"]:
        cap_cards.append(
            f'<article class="card card--teal" id="{esc(c["id"])}">'
            f'<div class="ctop"><span class="chip chip--teal">Caption glasses</span>'
            f'<span class="date">{esc(c["dates"])}</span></div>'
            f'<h3>{esc(c["show"])} — AI caption glasses</h3>'
            f'<dl class="facts">'
            + row("Theatre", esc(c["theatre"]))
            + row("Price", f'<strong>{esc(c["price"])}</strong> per pair, booked separately from the show ticket')
            + row("Product", esc(c["product"]))
            + "</dl>"
            f'<div class="clinks"><a class="btn btn--teal" href="{esc(c["url"])}" rel="noopener">'
            f'Book caption glasses ↗</a></div></article>'
        )
    cap_cards = "".join(cap_cards)

    v_cards = []
    for v in venues:
        v_cards.append(
            f'<article class="card vcard" id="{esc(v["id"])}">'
            f'<div class="ctop"><span class="chip chip--ink">Venue</span>'
            f'<span class="date">{esc(v["line"])}</span></div>'
            f'<h3>{esc(v["name"])}</h3>'
            f'<dl class="facts">'
            + row("Getting in", esc(v["access"]))
            + row("After the show", esc(v["returns"]))
            + "</dl>"
            f'<p class="vlk"><a class="lnk" href="/tools/locker-fit/">Luggage lockers near Seoul stations — will your bag fit? →</a></p>'
            f'<p class="vsrc muted">Source: <a class="lnk" href="{esc(v["source"]["url"])}" rel="noopener">'
            f'{esc(v["source"]["label"])} ↗</a></p></article>'
        )
    v_cards = "".join(v_cards)

    tool_html = "".join(
        f'<a class="tool" href="{esc(t["url"])}"><b>{esc(t["label"])} ↗</b>'
        f'<span>{esc(t["note"])}</span></a>' for t in tools
    )

    # Sources box: every official page linked from the JSON, de-duplicated.
    src_groups = []
    seen = set()
    for group, label in ((musicals, "Musicals"), (long_runs, "Still running"),
                         (concerts, "K-pop concerts")):
        for ev in group:
            items = []
            for s in ev.get("sources", []):
                key = (s["url"], s["label"])
                if key in seen:
                    continue
                seen.add(key)
                items.append(f'<li><a class="lnk" href="{esc(s["url"])}" rel="noopener">'
                             f'{esc(s["label"])} ↗</a></li>')
            if items:
                src_groups.append(f'<h4>{esc(ev["title"])}</h4><ul class="srclist">'
                                  + "".join(items) + "</ul>")
    for c in captions["items"]:
        items = []
        pub = next((ev for ev in musicals + long_runs
                    if c["show"].lower() in ev["title"].lower()), None)
        if pub:
            for s in pub.get("sources", []):
                key = (s["url"], s["label"])
                if key in seen:
                    continue
                seen.add(key)
                items.append(f'<li><a class="lnk" href="{esc(s["url"])}" rel="noopener">'
                             f'{esc(s["label"])} ↗</a></li>')
        if items:
            src_groups.append(f'<h4>{esc(c["show"])} — caption glasses</h4>'
                              + '<ul class="srclist">' + "".join(items) + "</ul>")
    src_html = "".join(src_groups)
    src_count = len(seen)

    toc = [
        ("#musicals", "Musicals"),
        ("#long-runs", "Still running"),
        ("#captions", "Caption glasses"),
        ("#concerts", "K-pop"),
        ("#getting-home", "Getting home"),
        ("#sources", "Sources"),
    ]
    toc_html = "".join(f'<a href="{h}">{esc(t)}</a>' for h, t in toc)

    page = f"""<!DOCTYPE html>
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
<script defer src="/assets/ktb-analytics.js?v=20270102a"></script>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#f7f4ee">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>{esc(TITLE)}</title>
<meta name="description" content="{esc(DESC)}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/icons/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">
<link rel="manifest" href="/manifest.json">
<link rel="canonical" id="canonical" href="{PAGE_URL}">
<meta property="og:title" content="{esc(TITLE)}">
<meta property="og:description" content="{esc(DESC)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{PAGE_URL}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:site_name" content="Korea Travel Bible">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{esc(TITLE)}">
<meta name="twitter:description" content="{esc(DESC)}">
<script type="application/ld+json">{ld}</script>
<style>
:root{{--paper:#f7f4ee;--ink:#161513;--ink2:#514c45;--muted:#7b756b;--rule2:#e4ddcf;--card:#fffdf8;--accent:#b23a24;--blue:#1f4c78;--teal:#1f6a5a;--amberbg:#fbf3df;--amberline:#e8d39c}}
*{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:var(--paper);color:var(--ink);font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased}}
a{{color:inherit}}
.wrap{{max-width:760px;margin:0 auto;padding:0 14px}}
.mast{{border-top:5px solid var(--ink);background:var(--paper)}}
.topline{{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:11px 0 8px}}
.brand{{display:inline-flex;align-items:center;gap:8px;text-decoration:none;font-size:12px;font-weight:700;letter-spacing:.02em;color:var(--ink2);min-width:0}}
.brand img{{display:block;border-radius:7px;flex:0 0 auto}}
.brandmark{{font-family:Georgia,"Times New Roman",serif;font-weight:700;font-size:15px;letter-spacing:.13em;color:var(--ink);white-space:nowrap}}
.mrule{{height:2px;background:var(--ink)}}
.mrule--thin{{height:1px;margin-top:2px}}
.dateline{{font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;padding-top:8px;color:#6b655b;font-weight:700}}
h1{{font-family:Georgia,"Times New Roman",serif;font-size:clamp(25px,7.2vw,38px);line-height:1.13;letter-spacing:-.01em;margin:8px 0 10px;overflow-wrap:anywhere}}
.dek{{font-size:15px;color:#39352f;margin:0 0 12px;line-height:1.55}}
.ktb-sr{{margin-bottom:10px}}
.stampline{{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;margin:0 0 6px}}
.stamp{{display:inline-flex;align-items:center;gap:6px;font-size:11px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;background:var(--ink);color:#fff;padding:5px 9px;border-radius:4px;white-space:nowrap}}
.stampnote{{font-size:11.5px;color:var(--ink2);font-weight:700}}
.toc{{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0 0}}
.toc a{{display:inline-block;font-size:12px;font-weight:800;text-decoration:none;padding:6px 10px;border:1.5px solid var(--ink);border-radius:999px;background:#fff;color:var(--ink)}}
main{{padding-bottom:8px}}
section{{margin-top:26px}}
.sech{{display:flex;align-items:baseline;gap:8px;border-top:3px solid var(--ink);padding-top:9px;margin:0 0 6px}}
.secnum{{font-size:11px;font-weight:900;letter-spacing:.1em;color:var(--accent)}}
h2{{font-family:Georgia,"Times New Roman",serif;font-size:22px;line-height:1.2;margin:0;letter-spacing:-.01em;overflow-wrap:anywhere}}
.secd{{font-size:13.5px;color:var(--ink2);margin:0 0 2px;line-height:1.5}}
.three{{list-style:none;margin:10px 0 0;padding:0;display:grid;gap:8px}}
.three li{{background:#fff;border:1px solid var(--rule2);border-left:4px solid var(--accent);border-radius:6px;padding:10px 12px;font-size:14px;line-height:1.5}}
.card{{background:var(--card);border:1px solid var(--rule2);border-radius:10px;padding:13px 14px 13px;margin:11px 0 0}}
.card--musical{{border-top:3px solid var(--accent)}}
.card--concert{{border-top:3px solid var(--blue)}}
.card--teal{{border-top:3px solid var(--teal)}}
.ctop{{display:flex;flex-wrap:wrap;gap:6px 8px;align-items:center}}
.chip{{font-size:10.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;padding:3px 7px;border-radius:3px;background:var(--accent);color:#fff}}
.card--concert .chip{{background:var(--blue)}}
.chip--teal{{background:var(--teal)}}
.chip--ink{{background:var(--ink)}}
.date{{font-size:12.5px;font-weight:800;color:var(--ink)}}
.card h3{{font-family:Georgia,"Times New Roman",serif;font-size:19.5px;line-height:1.22;margin:8px 0 2px;letter-spacing:-.01em;overflow-wrap:anywhere}}
.csub{{margin:0 0 6px;font-size:12.5px;color:var(--ink2)}}
.facts{{margin:0;padding:0}}
.frow{{display:grid;grid-template-columns:82px minmax(0,1fr);gap:0 10px;padding:7px 0;border-top:1px solid var(--rule2)}}
.frow dt{{font-size:10px;font-weight:800;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);padding-top:3px}}
.frow dd{{margin:0;font-size:14px;line-height:1.45;overflow-wrap:anywhere}}
.frow dd strong{{font-weight:800}}
.muted{{display:block;color:var(--ink2);font-size:12.5px;line-height:1.4;margin-top:2px}}
.clinks{{display:flex;flex-wrap:wrap;gap:8px;margin-top:11px}}
.cnear{{margin:9px 0 0;font-size:13px;line-height:1.4}}
.btn{{display:inline-block;font-size:13px;font-weight:800;text-decoration:none;padding:8px 11px;border-radius:8px;background:var(--ink);color:#fff;line-height:1.2;max-width:100%;overflow-wrap:anywhere}}
.btn--ghost{{background:#fff;color:var(--ink);border:1.5px solid var(--ink)}}
.btn--blue{{background:var(--blue)}}
.btn--teal{{background:var(--teal)}}
.caution{{background:var(--amberbg);border:1px solid var(--amberline);border-radius:10px;padding:12px 14px;margin-top:12px;font-size:13.5px;line-height:1.5}}
.caution h3{{font-size:14px;margin:0 0 4px;letter-spacing:.02em}}
.caution ul{{margin:0;padding-left:18px}}
.caution li{{margin:4px 0}}
.lnk{{color:var(--accent);font-weight:700;overflow-wrap:anywhere}}
.vcard .vsrc{{margin:9px 0 0}}
.vcard .vlk{{margin:9px 0 0;font-size:13px;line-height:1.45;overflow-wrap:anywhere}}
.toolgrid{{display:grid;grid-template-columns:1fr;gap:8px;margin-top:11px}}
.tool{{display:block;text-decoration:none;background:#fff;border:1px solid var(--rule2);border-left:4px solid var(--teal);padding:10px 12px;border-radius:6px}}
.tool b{{display:block;font-size:14px;line-height:1.3}}
.tool span{{display:block;font-size:12.5px;color:var(--ink2);line-height:1.4;margin-top:2px}}
details.srcbox{{margin-top:10px;background:#fff;border:1px solid var(--rule2);border-radius:10px;padding:10px 13px}}
details.srcbox summary{{cursor:pointer;font-size:13.5px;font-weight:800}}
details.srcbox h4{{margin:12px 0 4px;font-size:12.5px;letter-spacing:.01em}}
.srclist{{margin:0;padding-left:18px}}
.srclist li{{margin:5px 0;font-size:12.5px;line-height:1.4}}
.foot{{margin:28px 0 40px;padding-top:12px;border-top:2px solid var(--ink);font-size:12px;color:var(--ink2);line-height:1.55}}
.foot a{{font-weight:700}}
@media (min-width:560px){{.toolgrid{{grid-template-columns:1fr 1fr}}}}
@media (max-width:359px){{.frow{{grid-template-columns:74px minmax(0,1fr);gap:0 8px}}.brandmark{{font-size:13.5px;letter-spacing:.1em}}}}
@media (prefers-color-scheme:dark){{
:root{{--paper:#151412;--ink:#f2ede3;--ink2:#bcb5aa;--muted:#948d82;--rule2:#33302b;--card:#1d1b18;--amberbg:#2a2317;--amberline:#4d4024}}
.card,.three li,.tool,details.srcbox,.toc a{{background:var(--card)}}
.btn--ghost{{background:var(--card);color:var(--ink);border-color:var(--ink)}}
.stamp{{background:var(--ink);color:#151412}}
}}
{seori_stamp.CSS}
</style>
</head>
<body>
<header class="mast">
  <div class="wrap">
    <div class="topline">
      <a class="brand" href="/" aria-label="Korea Travel Bible"><img src="/assets/seori-logo.png" alt="" width="30" height="30" decoding="async"><span>Korea Travel Bible</span></a>
      <span class="brandmark">KOREA NOW</span>
    </div>
    <div class="mrule"></div><div class="mrule mrule--thin"></div>
    <div class="dateline">Shows · Seoul · checked {esc(stamp)}</div>
    <h1>Seoul's January 2027 stage: Hamilton opens Jan 21, and the Korean musicals you can follow in English</h1>
    <p class="dek">A fact board for the month's big-ticket shows in Seoul — dates, theatres, the nearest station, prices in won, and which shows rent AI caption glasses. Every line below was read on the official venue or booking page on 31 December 2026.</p>
    {badge}
    <div class="stampline"><span class="stamp">Checked {esc(stamp)}</span><span class="stampnote">{total} runs · official pages only · English pilot</span></div>
    <nav class="toc" aria-label="On this page">{toc_html}</nav>
  </div>
</header>
<main class="wrap">
  <section id="short">
    <div class="sech"><span class="secnum">00</span><h2>The short version</h2></div>
    <ol class="three">{brief_html}</ol>
  </section>

  <section id="musicals">
    <div class="sech"><span class="secnum">01</span><h2>Musicals at the big houses</h2></div>
    <p class="secd">Six productions whose January is either a premiere or a long run-in. Dates, times and prices come from each show's own venue or booking page; "none listed" means the official page showed no caption product.</p>
    {cards_musical}
  </section>

  <section id="long-runs">
    <div class="sech"><span class="secnum">02</span><h2>Still running into January</h2></div>
    <p class="secd">Four musicals already open whose runs reach through January and beyond. Frozen closes on Mar 1; Chicago and Rebecca on Mar 14; Sweeney Todd on May 2.</p>
    {cards_long}
  </section>

  <section id="captions">
    <div class="sech"><span class="secnum">03</span><h2>AI caption glasses — what the official pages show</h2></div>
    <p class="secd">{esc(captions["intro"])}</p>
    {cap_cards}
    <div class="caution"><h3>Not confirmed on an official page</h3><ul><li>{esc(captions["tip"])}</li></ul></div>
  </section>

  <section id="concerts">
    <div class="sech"><span class="secnum">04</span><h2>K-pop concerts in January</h2></div>
    <p class="secd">Six stadium and arena shows between Jan 1 and Jan 31, at Gocheok Sky Dome and KSPO DOME (Olympic Park). Prices are from the official booking pages; live seat availability needs a login, so check the seat map there.</p>
    {cards_concert}
  </section>

  <section id="getting-home">
    <div class="sech"><span class="secnum">05</span><h2>After the show: getting home</h2></div>
    <p class="secd">Seoul's last trains leave central stations at about midnight, and the exact minute differs by line, direction and day of the week. The station and exit for each venue are below — check your last train before the show, and leave a bag in a locker if you are heading on straight after.</p>
    <p class="secd">After the encore: <a class="lnk" href="/near/seoul/night/">late-night places still open in Seoul ↗</a></p>
    {v_cards}
    <div class="toolgrid">{tool_html}</div>
  </section>

  <section id="sources">
    <div class="sech"><span class="secnum">06</span><h2>Sources and what we could not confirm</h2></div>
    <p class="secd">Every date, venue, price and product below was read on the official page on 31 December 2026 (KST). {esc(meta["aiDisclosure"])} Corrections are logged with their time in the <a class="lnk" href="/changelog/">changelog — what changed &amp; corrections ↗</a></p>
    <div class="caution">
      <h3>Left open on purpose</h3>
      <ul>
        <li>Live seat availability — the booking pages need a login; the official seat map is the final word.</li>
        <li>Korean subtitles for Hamilton — not listed on the official booking page; do not count on them.</li>
        <li>Caption glasses languages, pairs per show and pick-up rules — not shown on the NOL World product pages checked; the secondary-source details are marked above.</li>
        <li>Inspire Arena shuttle times are from the arena and resort notices read on 31 December 2026 — confirm them on your event notice.</li>
      </ul>
    </div>
    <details class="srcbox"><summary>Official sources — {src_count} links, checked 1 January 2027</summary>{src_html}</details>
  </section>

  <footer class="foot">
    <p><strong>Korea Travel Bible</strong> · Korea Now — Shows (English pilot). Free to read, no login, no ads. Written and checked on 1 January 2027 (KST). Times, prices and line-ups change by announcement — the official booking page is the final word.</p>
    <p><a href="/">Korea Travel Bible home</a> · <a href="/tools/">Free travel tools</a> · <a href="/en/alerts/">Today's travel alerts</a> · <a href="/changelog/">Changelog &amp; corrections</a></p>
  </footer>
</main>
</body>
</html>
"""
    return page


def main() -> int:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--now", help="pin the check time (ISO, e.g. 2027-01-01T10:50:00+09:00)")
    args = ap.parse_args()
    now = datetime.fromisoformat(args.now) if args.now else None
    page = build(now)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} — {len(page.encode('utf-8')):,} bytes")
    print(f"title {len(TITLE)} chars · description {len(DESC)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
