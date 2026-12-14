#!/usr/bin/env python3
"""2026-12-14 P1 (#111224) — the English home page (/ and /en/) in free terms.

Everything the page promised about a pass — nine free places, "109 in the packs",
four passes with prices, the paid-preview FAQ, the locked feed cards — is replaced
by what is true now: all 109 places open, the 39 lines open, the .kml free, and the
honest check rhythm (101 daily + 8 weekly).
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PAIRS = [
 # ---- <head>: title, description, og, twitter, JSON-LD --------------------
 ("<title>Korea Travel Bible: 109 verified places, free previews</title>",
  "<title>Korea Travel Bible: 109 places in Korea, all free</title>"),
 ('<meta name="description" content="Free Korea travel guide 2026: 9 places in Seoul, Busan and Jeju open free — the day-1 route plus Busan·Jeju — 109 verified spots, 2026 fares, Korean lines.">',
  '<meta name="description" content="Korea travel guide 2026, free: all 109 places in Seoul, Busan and Jeju open in full — hours, prices, map links — plus 2026 fares and 39 Korean lines. No sign-up.">'),
 ('<meta property="og:image:alt" content="Korea Travel Bible — Seoul, Busan and Jeju: 109 verified places, 9 free">',
  '<meta property="og:image:alt" content="Korea Travel Bible — Seoul, Busan and Jeju: 109 verified places, all free">'),
 ('content="Seoul, Busan and Jeju: 9 checked places free — the day-1 route plus two city samples — 109 in the packs, 2026 fares and Korean lines.">',
  'content="Seoul, Busan and Jeju: all 109 checked places free — hours, prices, map links — plus 2026 fares and 39 Korean lines.">'),
 ('"description": "A free preview of every Korea tool — an arrival check, the transit calculator, one verified place per area and six Korean lines — plus the full 109 verified spots and phrase set in the packs. No sign-up.",',
  '"description": "Every Korea tool, free: all 109 verified places in Seoul, Busan and Jeju with hours, prices and map links, the transit calculator, the arrival check and 39 Korean lines. No account, no payment.",'),
 ('"Find nearby: 9 free places — the day-1 route, plus Busan and Jeju — of 109 verified spots with category, area and distance filters",',
  '"Find nearby: all 109 verified places, free — Seoul 66, Busan 20, Jeju 23 — with category, area and distance filters and a full entry for each",'),
 ('"Speak & show: Korean lines in full-screen large type",',
  '"Speak & show: all 39 Korean lines in full-screen large type",'),

 # ---- hero / feed ---------------------------------------------------------
 ('<p>109 places · 9 open free</p>', '<p>109 places · all open free</p>'),
 ('<p class="fs-lead">Start here · free previews + Plus</p>',
  '<p class="fs-lead">Start here · everything free, no sign-up</p>'),
 ('<span class="td" data-i18n="home.t1d">109 checked places · 9 open free</span>',
  '<span class="td" data-i18n="home.t1d">109 places · all free</span>'),
 ('<span class="kfr-tx"><b>Free preview map</b><small>9 places free — the day-1 route + Busan·Jeju · all 109 open with a pass</small></span>',
  '<span class="kfr-tx"><b>The 109-pin map file</b><small>All 109 places · .kml for Google Maps · free, no sign-up</small></span>'),
 ('<a class="kfr" href="/free/">', '<a class="kfr" href="/free/Korea_Local_Guide_Spots_109.kml" download="Korea_Local_Guide_Spots_109.kml">'),

 # ---- the "once you are in Seoul" card -----------------------------------
 ("Tonight's dinner only? The free map tool below opens one checked place per area (9 of the 109: the day-1 route, Busan and Jeju) by food, cafés, markets and area — no sign-up. The paid pack takes all 109 pins into the map app you already use.",
  "Tonight's dinner only? The map tool opens all 109 checked places — Seoul, Busan and Jeju — by food, cafés, markets and area, with the hours, the queue and how to pay on each one. No sign-up, and the 109-pin map file takes the whole list into the map app you already use."),
 ('<b class="ktb-jn-l">9 free places — day-1 route + Busan · Jeju&nbsp;↗</b><span class="ktb-jn-v">109 in the packs · checked 2026-12-14</span>',
  '<b class="ktb-jn-l">All 109 places — open now&nbsp;↗</b><span class="ktb-jn-v">free · checked 2026-12-14</span>'),
 ('<p class="ktb-jn-more"><b>Four passes, all optional:</b> 24 hours <b>$2.99</b> · 72 hours <b>$4.99</b> · 7 days <b>$6.99</b> · lifetime <b>$19.99</b> — all 109 places, with the hours, the prices and both map links. <a href="#paid-packs">The real pages and how paying works</a>.</p>',
  '<p class="ktb-jn-more"><b>Free, and nothing to buy:</b> the whole list — hours, prices, the Korean name and both map links — plus the 109-pin map file (.kml) for Google Maps. <a href="#ktb-pass">Take the map file</a>.</p>'),
 ('<p class="ktb-jn-fine">Digital passes through Creem, tax included; no refund once the pass is used — a duplicated charge or a broken file is fixed or refunded within 7 days.</p>',
  '<p class="ktb-jn-fine">No account and no payment anywhere on this page; the affiliate links are marked, and the price you pay stays the same.</p>'),

 # ---- dropdown / footer / noscript --------------------------------------
 ('<span class="ktb-dd-name">Free preview map</span><span class="ktb-dd-desc">The day-1 route plus a Busan and a Jeju place, 9 in all, free to open — the other 100 pins come with the pass.</span><span class="ktb-dd-tag">Free preview&nbsp;↗</span>',
  '<span class="ktb-dd-name">All 109 places</span><span class="ktb-dd-desc">Seoul 66 · Busan 20 · Jeju 23, each with hours, prices and both map links — all open, free.</span><span class="ktb-dd-tag">Free&nbsp;↗</span>'),
 ('<h2>Korea Travel Bible Hub — free previews, paid packs</h2>',
  '<h2>Korea Travel Bible Hub — 109 places and every tool, free</h2>'),
 ('<p>Korea Travel Bible Hub opens a free preview of every tool: an arrival check, the transit calculator, one checked place per area and six Korean lines. The full verified spot list, the phrase set and the saved maps unlock with a pack. 109 places, last checked 2026-12-14. No sign-up; your location is read only when you press the button.</p>',
  '<p>Korea Travel Bible Hub is free in full: all 109 verified places with hours, prices and map links, the transit calculator, the arrival check and 39 Korean lines. Last checked 2026-12-14 (101 places daily, the other 8 weekly). No account and no payment; your location is read only when you press the button.</p>'),
 ('<li><a href="/hub/nearby/?lang=en">Find nearby</a> — 9 places free, the day-1 route plus a Busan and a Jeju place; 109 in the packs, filtered by food, cafés, markets and area</li>',
  '<li><a href="/hub/nearby/?lang=en">Find nearby</a> — all 109 places, free, filtered by food, cafés, markets and area, each opening its full entry</li>'),
 ('<li><a href="/hub/speak/?lang=en">Speak &amp; Show</a> — 6 checked Korean lines free in large type, 39 with the pack</li>',
  '<li><a href="/hub/speak/?lang=en">Speak &amp; Show</a> — all 39 checked Korean lines in large type, free</li>'),
 ('<li><a href="/free/">Free preview map</a> · <a href="/en/">The English Korea travel guide</a>',
  '<li><a href="/hub/nearby/">All 109 places</a> · <a href="/en/">The English Korea travel guide</a>'),
 ('the winter hours in the packs follow that pass.',
  'the winter hours, prices and tips on each place follow that check.'),
 ('<p data-i18n="home.f3">More from Korea Travel Bible: <a href="/near/">Area guides — 49 verified lists</a> · <a href="../free/">Free preview map</a>',
  '<p data-i18n="home.f3">More from Korea Travel Bible: <a href="/near/">Area guides — 49 verified lists</a> · <a href="../hub/nearby/">All 109 places</a>'),
 ('<a href="/#ktb-pass">The 109-pin map file (KML)</a>', '<a href="/#ktb-pass">The 109-pin map file (.kml, free)</a>'),

 # ---- the three locked feed cards become real places -------------------
 ('<article class="ktb-fcard ktb-fcard--locked"><div class="ktb-fcard-media" style="background:linear-gradient(150deg,#FFE3D3,#FFC9AE)"><span aria-hidden="true">🍜</span><span class="ktb-fcard-lock" aria-hidden="true">🔒</span></div><div class="ktb-fcard-body"><div class="ktb-fcard-name">Pass-only place</div><div class="ktb-fcard-status">Unlock with a pass</div></div><a class="ktb-fcard-link" href="#ktb-pass" aria-label="See the passes that unlock the other 100 places"></a></article>',
  '<article class="ktb-fcard"><div class="ktb-fcard-media" style="background:linear-gradient(150deg,#FFE3D3,#FFC9AE)" data-photo-slot="spot-1"><img class="ktb-fcard-photo" src="/img/ktb/spot-01-euljiro-samgyeopsal-alley.webp" alt="Euljiro pork belly alley in the evening" width="720" height="900" loading="lazy" decoding="async"><span aria-hidden="true">🍜</span></div><div class="ktb-fcard-body"><div class="ktb-fcard-name">Euljiro Golden Pork Belly Alley</div><div class="ktb-fcard-status">✓ Checked 14 Dec</div><span class="ktb-fcard-tag">#Euljiro</span></div><a class="ktb-fcard-link" href="/hub/nearby/#spot-1" aria-label="Open Euljiro Golden Pork Belly Alley in the nearby list"></a></article>'),
 ('<article class="ktb-fcard ktb-fcard--locked"><div class="ktb-fcard-media" style="background:linear-gradient(150deg,#FFE3D3,#FFC9AE)"><span aria-hidden="true">🍜</span><span class="ktb-fcard-lock" aria-hidden="true">🔒</span></div><div class="ktb-fcard-body"><div class="ktb-fcard-name">Pass-only place</div><div class="ktb-fcard-status">Unlock with a pass</div></div><a class="ktb-fcard-link" href="#ktb-pass" aria-label="See the passes that unlock the other 100 places"></a></article>',
  '<article class="ktb-fcard"><div class="ktb-fcard-media" style="background:linear-gradient(150deg,#FFE3D3,#FFC9AE)" data-photo-slot="spot-62"><img class="ktb-fcard-photo" src="/img/ktb/spot-62-tongin-market.webp" alt="Tongin Market lunchbox café street in Seochon" width="720" height="900" loading="lazy" decoding="async"><span aria-hidden="true">🧺</span></div><div class="ktb-fcard-body"><div class="ktb-fcard-name">Tongin Market (Coin Lunchbox)</div><div class="ktb-fcard-status">✓ Checked 14 Dec</div><span class="ktb-fcard-tag">#Seochon</span></div><a class="ktb-fcard-link" href="/hub/nearby/#spot-62" aria-label="Open Tongin Market in the nearby list"></a></article>'),
 ('<article class="ktb-fcard ktb-fcard--locked"><div class="ktb-fcard-media" style="background:linear-gradient(150deg,#FFE3D3,#FFC9AE)"><span aria-hidden="true">☕</span><span class="ktb-fcard-lock" aria-hidden="true">🔒</span></div><div class="ktb-fcard-body"><div class="ktb-fcard-name">Pass-only place</div><div class="ktb-fcard-status">Unlock with a pass</div></div><a class="ktb-fcard-link" href="#ktb-pass" aria-label="See the passes that unlock the other 100 places"></a></article>',
  '<article class="ktb-fcard"><div class="ktb-fcard-media" style="background:linear-gradient(150deg,#FFE3D3,#FFC9AE)"><span aria-hidden="true">🏛️</span></div><div class="ktb-fcard-body"><div class="ktb-fcard-name">Gyeongbokgung Palace</div><div class="ktb-fcard-status">✓ Checked 14 Dec</div><span class="ktb-fcard-tag">#Jongno</span></div><a class="ktb-fcard-link" href="/hub/nearby/#spot-7" aria-label="Open Gyeongbokgung Palace in the nearby list"></a></article>'),
]


def main() -> int:
    for rel in ("index.html", "en/index.html"):
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        miss = []
        for a, b in PAIRS:
            if a in s:
                s = s.replace(a, b)
            else:
                miss.append(a[:70])
        p.write_text(s, encoding="utf-8")
        print(rel, "unmatched:", len(miss))
        for m in miss:
            print("   ", m)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
