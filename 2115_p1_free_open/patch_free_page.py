#!/usr/bin/env python3
"""2026-12-14 P1 (#111224) — /free/ stops being a nine-place sampler for a paywall.

The page was the free taste of the paywalled set: a badge counting "9 of 109 open
free", a 7-day-pass panel with a refund line, three price cards, and a Creem QR code.
All 109 places are free now, so the page keeps its nine checked cards (one per area,
useful in itself) and leads with the whole set and the free map file instead.
"""
import re
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "free" / "index.html"
KML = "/free/Korea_Local_Guide_Spots_109.kml"

PAIRS = [
 ("<title>Free Seoul map 2026: 9 verified places, day-1 + Busan·Jeju</title>",
  "<title>Free Korea map 2026: all 109 verified places, one per area here</title>"),
 ('<meta name="description" content="9 verified Korea spots free — the Seoul day-1 route plus one Busan and one Jeju place — with the Korean name and a Naver link. 9 of the 109 places open free.">',
  '<meta name="description" content="All 109 verified Korea places are free — Seoul 66, Busan 20, Jeju 23 — with hours, prices, the Korean name and a Naver link. One checked card per area on this page, and the 109-pin map file is a free download.">'),
 ('<meta property="og:title" content="Free Preview Map — 9 Places, day-1 + Busan·Jeju">',
  '<meta property="og:title" content="Free Korea map — all 109 places, one card per area">'),
 ('<meta property="og:description" content="9 verified spots free on this page — the Seoul day-1 route, Busan and Jeju — with Korean names and Naver links; 9 of the 109 places open free.">',
  '<meta property="og:description" content="All 109 verified places are free — one checked card per area here, the whole set on the interactive map, and the 109-pin map file as a one-tap download.">'),
 ('<meta name="twitter:title" content="Free Preview Map — 9 Places, day-1 + Busan·Jeju">',
  '<meta name="twitter:title" content="Free Korea map — all 109 places, one card per area">'),
 ('<meta name="twitter:description" content="9 verified spots free on this page — the Seoul day-1 route, Busan and Jeju — with Korean names and Naver links; 9 of the 109 places open free.">',
  '<meta name="twitter:description" content="All 109 verified places are free — one checked card per area here, the whole set on the interactive map, and the 109-pin map file free to download.">'),
 ('Korea Travel Bible · free sampler of the 109-pin Korea 1-Tap 72-hour pass',
  'Korea Travel Bible · one checked card per area, and all 109 places free'),
 ('<div class="badge">Free preview · 9 of 109 spots open free</div>',
  '<div class="badge">All 109 places · free · no sign-up</div>'),
 ('<h1>Free Preview Map — One Place per Area</h1>',
  '<h1>One Checked Place per Area — and All 109 Open Free</h1>'),
 ('<p class="note">A time pass opens all 109 places — full entries + the 109-pin map file. Here, every card opens straight in NAVER Map with the Korean name already searched.</p>',
  '<p class="note">Every one of the 109 places opens in full — hours, prices, the queue, how to pay — and the 109-pin map file (.kml) is a free download. Here, every card opens straight in NAVER Map with the Korean name already searched.</p>'),
 ('<a class="btn ghost" href="https://koreatravelbible.com/hub/nearby/?lang=en">All 109 checked places — Korea Travel Bible Hub →</a>',
  '<a class="btn ghost" href="' + KML + '" download="Korea_Local_Guide_Spots_109.kml">Download the 109-pin map file (.kml) — free →</a>'),
]


def main() -> int:
    s = P.read_text(encoding="utf-8")
    for a, b in PAIRS:
        if a in s:
            s = s.replace(a, b)
        else:
            print("MISS", a[:70])

    # the 7-day-pass panel
    s = re.sub(r'\s*<section id="ktb-week20".*?</section>', '', s, flags=re.S)
    # the three price cards + the Creem QR code in the "Going further" box
    s = re.sub(r'\s*<div class="upsell">.*?</div>\s*(?=<div style="display:flex;gap:12px)', '', s, flags=re.S)
    s = re.sub(r'\s*<div style="display:flex;gap:12px;align-items:center;margin-top:12px;padding:11px 12px;border:1px solid #e3ded6;border-radius:12px;background:#fff">.*?</div>\s*(?=</div>)', '', s, flags=re.S)
    # the "Going further" paragraph that still counts nine free places
    s = re.sub(r'(<p class="lead">)This page is the free preview:.*?(</p>)',
               lambda m: m.group(1) + "One checked card per area, with the Korean name and both map links — nine here, and all 109 places open in full on the interactive map (hours, prices, the queue, how to pay). The 109-pin map file (.kml) is free: take it to Google Maps or Google Earth before you leave the hotel." + m.group(2),
               s, flags=re.S)
    # the footer's "free preview" framing and the paid link inside it
    s = s.replace("The cards below are the free preview of the 109 places:",
                  "The cards below are one checked card per area, drawn from the 109 places:")
    s = s.replace("The full set opens with the paid <a data-ktb-placement=\"inline\" href=\"/#ktb-pass\" data-ktb-legacy=\"https://www.creem.io/product/prod_ZWD2PZT3J2OKTTsO6ba7t\" target=\"_blank\" rel=\"noopener\">72-hour pass</a>.",
                  "All 109 places, the 39 lines and the map file are free: <a href=\"/hub/nearby/\">the full list</a> · <a href=\"" + KML + "\" download=\"Korea_Local_Guide_Spots_109.kml\">the .kml</a>.")
    P.write_text(s, encoding="utf-8")
    left = len(re.findall(r"9 of the 109|\$2\.99|\$4\.99|\$6\.99|creem\.io", s))
    print("paid artefacts left:", left)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
