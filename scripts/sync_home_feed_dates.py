#!/usr/bin/env python3
"""Roll the home-feed card dates and free counts forward from the spot data.

The six home pages (/, /en/, /ja/, /tw/, /cn/, /es/) print one row of photo
cards for the places and a header line carrying the count. Every card carries
the day the place was checked and the header carries "109 places · all open
free"; both were typed into the HTML, so a morning data refresh left
yesterday's date and yesterday's count on the busiest pages (QA 2026-12-13,
P2-HOME-DATE).

2026-12-15: the P2 first screen replaced the old feed markup — the status line
is now "✨ Checked 14 Dec" (the ✓ mark and the locked-card row are gone, since
2026-12-14 every one of the 109 places is open and free), and the header reads
"109 places · all open free". A card is therefore recognised by the check date
it carries, not by the glyph in front of it, so a redesign cannot make the
whole page invisible to this script again (`--dry-run` exited 1 with "no checked
card found" on all six homes under the P2 markup until this fix).

This script is the rule that keeps them in step: it reads hub/data/spots.json
(meta.verifiedDate, meta.freeOpen.count, day1.stops) — falling back to
spots.public.json when the public build has already written it — and rewrites
only the numbers, never the copy:

  * the card status line  "✨ Checked 12 Dec"  ->  the verified date, in the
    page's own date format (en "13 Dec", ja/tw/cn "12月13日", es "13 dic")
  * the feed header       "109 places · all open free" -> the place count
  * the locked-card aria  "the other 102 places" -> the locked count (kept for a
    page that still renders a locked row; today all six show 109 free)

It also rolls the day stamps that live outside the feed cards, which sat a day
behind on the AI-facing files (QA 2026-12-13, P2-LLMS-DATE): the "Last verified"
line and the "place data behind this page" date in /llms.txt, the same lines in
/cn/llms.txt, the /hub/nearby/ coverage date (covDate) in all five editions, and
the check date in the /cn/ home page's meta description. /llms-full.txt is not
touched here — build_llms_full.py generates it from /llms.txt and runs after
this script in the morning chain, so it inherits the same date. See DATE_RULES:
each rule rewrites one date token and nothing else.

Idempotent: running it twice changes nothing the second time. Exit 0 = every
home page now states the data's own numbers, 1 = a page could not be rewritten
(so a half-updated set is never reported as clean).

2026-12-16: the coverage sentence itself — "105 re-checked on 2026-12-16, the other
4 street-level anchors weekly" — was the last surface no rule owned. The date rule
rolled <b id="covDate"> and the per-card dates came from sync_nearby_prerender_dates.py,
but the same sentence a few lines below (the "what is free" note) and the copy in
hub/lang.js that repaints it stayed behind, so the 繁/簡/ES hubs showed 12-15 under a
12-16 header. COV_SENTENCE_RULES now rewrites the date and both counts in every
place the sentence appears, in each language's own wording.

Usage: python3 scripts/sync_home_feed_dates.py [--dry-run]
"""
import argparse
import datetime
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent

HOMES = [
    ("index.html", "en"),
    # 2027-01-01: /en/ merged into / (noindex redirect stub) — no feed cards to roll
    ("ja/index.html", "ja"),
    ("tw/index.html", "tw"),
    ("cn/index.html", "cn"),
    ("es/index.html", "es"),
]

MONTHS = {
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
           "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "es": ["ene", "feb", "mar", "abr", "may", "jun",
           "jul", "ago", "sep", "oct", "nov", "dic"],
}

# header sentence per language, built from the number (since 2026-12-14 every place
# is free, so there is no second number to print — the six homes already say this)
FEED = {
    "en": "{n} places · all open free",
    "ja": "{n}か所 · すべて無料",
    "tw": "{n} 處 · 全部免費",
    "cn": "{n} 处 · 全部免费",
    "es": "{n} lugares · todo gratis",
}
# locked-card aria sentence per language ("the other 102 places")
LOCKED_RE = {
    "en": (r"the other \d+ places", "the other {n} places"),
    "ja": (r"残り\d+か所", "残り{n}か所"),
    "tw": (r"其餘\d+處", "其餘{n}處"),
    "cn": (r"其余\d+处", "其余{n}处"),
    "es": (r"los otros \d+ lugares", "los otros {n} lugares"),
}
DATE_RE = {
    "en": re.compile(r"\d{1,2} (?:%s)" % "|".join(MONTHS["en"])),
    "es": re.compile(r"\d{1,2} (?:%s)" % "|".join(MONTHS["es"])),
    "ja": re.compile(r"\d{1,2}月\d{1,2}日"),
    "tw": re.compile(r"\d{1,2}月\d{1,2}日"),
    "cn": re.compile(r"\d{1,2}月\d{1,2}日"),
}
# P2 markup wraps the head over several lines, and the <p> is followed by the
# solo-filter <span> that stays: only the text node before the next tag is rewritten.
CARD_RE = re.compile(r'(ktb-fcard-status">)([^<]*)(<)')
HEAD_RE = re.compile(r'(class="ktb-feed-head">\s*<div>\s*<h2>[^<]*</h2>\s*<p>)([^<]*)(<)')

# The day stamps the feed cards do not carry: (file, pattern, template), where the
# pattern's group 1 is the text before the YYYY-MM-DD and {d} is the verified date.
# Only the date is rewritten; the wording stays hand-written. A pattern that matches
# nothing is reported rather than failing the run (an edition may reword a sentence),
# but nothing is ever invented: {d} is the verifiedDate from the spot data.
DATE_RULES = [
    # /llms.txt — the line the audit caught, plus the lines that quote the same date
    ('llms.txt', r'^(Last verified: )\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    ('llms.txt', r'(the place data behind this page is )\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    ('llms.txt', r'(each carries the daily check date, )\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    # 2027-01-02: the long-tail line is worded "each with the daily check date YYYY-MM-DD"
    # (no comma), so the rule above never matched and the date sat at 2026-12-31.
    ('llms.txt', r'(each with the daily check date )\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    ('llms.txt', r'(public fields, verifiedDate )\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    ('llms.txt', r'(open in full with no pass? \()\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    ('llms.txt', r'(与关键数字，核对日 )\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    # /cn/llms.txt — its own header, facts heading and citation line
    ('cn/llms.txt', r'(本文件核对日期：)\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    ('cn/llms.txt', r'^(Last verified: )\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    ('cn/llms.txt', r'(## 关键数字（核对 )\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    ('cn/llms.txt', r'(「截至 )\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    # /hub/nearby/ — the coverage date in all five editions. The numbers beside it are
    # sync_hub_spots.py's record; this rewrite is the date only.
    ('hub/nearby/index.html', r'(<b id="covDate">)\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    ('hub/nearby/ja/index.html', r'(<b id="covDate">)\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    ('hub/nearby/tw/index.html', r'(<b id="covDate">)\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    ('hub/nearby/cn/index.html', r'(<b id="covDate">)\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    ('hub/nearby/es/index.html', r'(<b id="covDate">)\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
    # /cn/ home — the check date at the end of its meta description
    ('cn/index.html', r'(核对 )\d{4}-\d{2}-\d{2}(。)', r'\g<1>{d}\g<2>'),
]

# ------------------------------------------------------------------ 2026-12-28
# llms daily check-date injection (발견개선-1228). The date tokens below were typed by
# hand each morning: the open-today bullet and the stats bullet in /llms.txt, the quote
# example under "How to cite", and the two facts-footer lines in /cn/llms.txt (that one
# drifted — it still said 2026-12-27 on the morning of 2026-12-28). They all state one
# fact: the day the place data was checked. That day is the daily input date, recorded
# by hub/data/spot-status.json meta.updated (apply_daily_input -> spots.json
# verifiedDate -> spots.public.json), and the counts are verifiedCoverage — so they roll
# here from the canonical data, never from a hand edit.
#
# Each entry is (file, pattern, dsrc). Every named group in the match is rewritten in
# place (d = the check date, c/t = checked/total, w/wd = street-level anchors and their
# own last-checked date); dsrc 'stats' takes the date from the stats page's own
# "Checked YYYY-MM-DD" because its figures are editorial and the llms line must not run
# ahead of the page it quotes.
LLMS_DAILY_RULES = [
    # "109 of 109 places verified (105 re-checked that day; 4 street-level
    #  anchors last checked 2026-12-13)" (the heading date is DATE_RULES' job)
    ('llms.txt', r'\((?P<c>\d+) re-checked that day; (?P<w>\d+) street-level\s+'
                 r'anchors last checked (?P<wd>\d{4}-\d{2}-\d{2})\)', 'daily'),
    # open-today bullet: "checked D (105/109 re-checked that day)" and "(checked D KST)"
    ('llms.txt', r'checked (?P<d>\d{4}-\d{2}-\d{2}) \((?P<c>\d+)/(?P<t>\d+) re-checked that day\)', 'daily'),
    ('llms.txt', r'109 places open today \(checked (?P<d>\d{4}-\d{2}-\d{2}) KST\)', 'daily'),
    # stats bullet — date from the stats page itself
    ('llms.txt', r'Busan \(20\); checked (?P<d>\d{4}-\d{2}-\d{2})\.', 'stats'),
    # the quote example under "How to cite"
    ('llms.txt', r'Quote the figure with its date, e\.g\. "as of (?P<d>\d{4}-\d{2}-\d{2})"', 'daily'),
    # /cn/llms.txt — the open-today data line and the facts footer
    ('cn/llms.txt', r'核对日期 (?P<d>\d{4}-\d{2}-\d{2}) KST', 'daily'),
    ('cn/llms.txt', r'（(?P<d>\d{4}-\d{2}-\d{2})：当天上午核对 (?P<c>\d+) 处，其余 (?P<w>\d+) 处'
                   r'街区型地点最后核对于 (?P<wd>\d{4}-\d{2}-\d{2})）', 'daily'),
]


def canonical_iso(fallback):
    """The daily input date as spot-status.json records it, else the fallback."""
    p = REPO / "hub" / "data" / "spot-status.json"
    if p.exists():
        try:
            d = (json.loads(p.read_text(encoding="utf-8")).get("meta") or {}).get("updated") or ""
        except ValueError:
            d = ""
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
            return d
    return fallback


def stats_checked_date():
    """The stats page's own \"Checked YYYY-MM-DD\" (meta description), or ''."""
    p = REPO / "stats" / "index.html"
    if not p.exists():
        return ""
    m = re.search(r'<meta name="description" content="[^"]*Checked (\d{4}-\d{2}-\d{2})',
                  p.read_text(encoding="utf-8"))
    return m.group(1) if m else ""


def sync_llms_daily(iso, dry=False):
    """Roll the daily-check date tokens in /llms.txt and /cn/llms.txt. Returns misses."""
    data = json.loads((REPO / "hub" / "data" / "spots.public.json").read_text(encoding="utf-8"))
    cov = (data.get("meta") or {}).get("verifiedCoverage") or {}
    behind = (cov.get("weekly") or {}).get("behind") or []
    day = canonical_iso(iso)
    stats_d = stats_checked_date() or day
    base = {'d': day, 'c': cov.get('checked') or cov.get('daily') or 0,
            't': cov.get('total') or 109, 'w': len(behind),
            'wd': weekly_date(data) or day}
    miss = []
    for rel, pat, dsrc in LLMS_DAILY_RULES:
        p = REPO / rel
        if not p.exists():
            miss.append((rel, 'MISSING'))
            continue
        text = p.read_text(encoding="utf-8")

        def repl(m):
            vals = {k: v for k, v in base.items() if m.groupdict().get(k) is not None}
            if dsrc == 'stats' and 'd' in vals:
                vals['d'] = stats_d
            return _rewrite_named(m, vals)

        new, n = re.subn(pat, repl, text, flags=re.S)
        if n == 0:
            miss.append((rel, pat[:44]))
            continue
        if new == text:
            print(f"  {rel}: {n} llms daily token(s) already current")
            continue
        if not dry:
            p.write_text(new, encoding="utf-8")
        print(f"  {rel}: {n} llms daily token(s) -> {day}")
    return miss


# The no-JS fallbacks of the coverage sentence carry the morning's count and no date,
# so no date rule ever reached them: on 2026-12-13 the home footer still said 107
# re-checked while /en/, /ja/ and llms.txt said 108, and an AI crawler reading the raw
# HTML saw the stale one. Each entry is (file, pattern with the count in the named
# group 'c', so a rule can carry text on both sides of it); the count comes from
# hub/data/spots.public.json meta.verifiedCoverage.checked.
COVERAGE_RULES = [
    ('index.html', r'(?P<c>\d+)( re-checked against the operator)'),
    # 2026-12-16: the /hub/nearby/ entry that used to live here was written for the
    # "(N daily, the other W street-level anchors weekly)" wording, which the page no
    # longer has — it had been matching nothing while the in-sentence date drifted.
    # That page is now covered by COV_SENTENCE_RULES below, date and counts together.
]

# ------------------------------------------------------------------ 2026-12-15
# The 15 December date pass found the spot data on 2026-12-15 while six more
# surfaces still said 14 December: the /hub/nearby/ link card in each of the six
# homes ("free · checked 2026-12-14"), the footer line under each home ("101
# re-checked daily, the other 4 street-level anchors last checked 13 Dec 2026 (last 14 Dec 2026)" —
# a count and a date that no script owned), the no-JS first-screen date chip, the
# five /hub/nearby/ hero lines ("CHECKED 14 DEC 2026"), and the Spanish ARMY route
# card. They are the same fact the feed cards already roll, so they roll here too.
#
# Each entry is (file, pattern, replacement function). The function receives the
# match and a context dict (iso, daily, weekly) and returns the whole match back;
# the count is verifiedCoverage.checked (daily) and len(weekly.behind) (the
# street-level anchors whose own date sits behind the daily stamp).
NOTE_RULES = [
    # the footer note under each home — the 4 street-level anchors carry their own
    # last-checked date (the latest `verified` among verifiedCoverage.weekly.behind),
    # never the daily stamp: on 2026-12-27 the note said "(last 27 Dec 2026)" while
    # the same page's news line said the anchors were last checked on 13 Dec.
    ('index.html', r'(109 of 109 verified — )(\d+)( re-checked daily, the other )(\d+)'
                   r'( street-level anchors last checked )([^.<]+)(\.)', 'note_en'),
    ('ja/index.html', r'(\d+)(か所は毎日、残り)(\d+)(か所の路上アンカーは)'
                      r'(\d{4}年\d{2}月\d{2}日)(が直近の確認)', 'note_ja'),
    ('tw/index.html', r'(\d+)( 處每日、其餘 )(\d+)( 處街邊點位最後查核為 )'
                      r'(\d{4}年\d{2}月\d{2}日)(?:（\d+ ?天前）)?(。)', 'note_tw'),
    ('cn/index.html', r'(\d+)( 处每日、其余 )(\d+)( 处街边点位最后核对于 )'
                      r'(\d{4}年\d{2}月\d{2}日)(?:（\d+ ?天前）)?(。)', 'note_cn'),
    ('es/index.html', r'(\d+)( revisados a diario y los otros )(\d+)( puntos de calle, '
                      r'comprobados por última vez el )(\d{1,2} [a-z]{3} \d{4})(\.)', 'note_es'),
    # /en/ — "105 re-checked daily, the other 4 last checked 13 Dec 2026" (the numbers move with the pass;
    # the pair was 101 + 8 until 14 Dec 2026, and this line explains the pattern, not the values)
    # 2027-01-01: dropped — /en/ is a redirect stub now (the long-form FAQ lives on /)
    # / — its no-JS line repeats both numbers and the weekly anchors' own date
    ('index.html', r'(Last checked )(\d{4}-\d{2}-\d{2})( \()(\d+)( places daily, the other )'
                   r'(\d+)( last checked )([^)]+)(\))', 'meta_en'),
]

# ------------------------------------------------------------------ 2026-12-16
# The coverage sentence — "105 re-checked on 2026-12-16, the other 4 street-level
# anchors weekly" — is written by hand in four places per language (the hero sub
# line, the "what is free" note, the map-reference line, and the copy in hub/lang.js
# that repaints them on a language switch) and in the home subtitle. No rule owned it:
# DATE_RULES rolled only <b id="covDate">, sync_nearby_prerender_dates.py the per-card
# dates, so on 16 December the 繁/簡/ES hubs and the JA note still said 12-15 under a
# header that already said 12-16 (지큐 라이브정합성, 2026-12-16). Every entry is
# (file, pattern) with the three values in the named groups d (the date), c (the
# places re-checked that morning) and w (the street-level anchors behind the stamp),
# so a rule rewrites the numbers and never the wording.
COV_SENTENCE_RULES = [
    # /hub/nearby/ (English) — the sub line, the note and the map-reference line.
    # 2026-12-27: the "weekly" claim is gone — the 4 street-level anchors carry their
    # own last-checked date (wd, the latest `verified` among weekly.behind), so the
    # sentence states that date instead of a cadence the data does not keep.
    ('hub/nearby/index.html',
     r'\((?P<c>\d+) re-checked on (?P<d>\d{4}-\d{2}-\d{2}), the other (?P<w>\d+) street-level anchors last checked (?P<wd>\d{4}-\d{2}-\d{2})\)'),
    ('hub/nearby/index.html',
     r'(?P<c>\d+) re-checked on (?P<d>\d{4}-\d{2}-\d{2}), the other (?P<w>\d+) street-level anchors last checked (?P<wd>\d{4}-\d{2}-\d{2})'),
    ('hub/nearby/index.html',
     r'(?P<c>\d+) on (?P<d>\d{4}-\d{2}-\d{2}), the other (?P<w>\d+) street-level anchors last checked (?P<wd>\d{4}-\d{2}-\d{2})'),
    # /hub/nearby/ja/ — the sub line and the "すべて無料です" note
    ('hub/nearby/ja/index.html',
     r'（(?P<d>\d{4}-\d{2}-\d{2})に(?P<c>\d+)か所を再確認、残り(?P<w>\d+)か所は(?P<wd>\d{4}-\d{2}-\d{2})が直近の確認）'),
    ('hub/nearby/ja/index.html',
     r'(?P<d>\d{4}-\d{2}-\d{2})に(?P<c>\d+)か所を再確認、残り(?P<w>\d+)か所の路上アンカーは(?P<wd>\d{4}-\d{2}-\d{2})が直近の確認'),
    # /hub/nearby/tw/
    ('hub/nearby/tw/index.html',
     r'（(?P<d>\d{4}-\d{2}-\d{2}) 核對 (?P<c>\d+) 處，其餘 (?P<w>\d+) 處最後查核 (?P<wd>\d{4}-\d{2}-\d{2})）'),
    ('hub/nearby/tw/index.html',
     r'(?P<d>\d{4}-\d{2}-\d{2}) 核對 (?P<c>\d+) 處、其餘 (?P<w>\d+) 處街邊點位最後查核 (?P<wd>\d{4}-\d{2}-\d{2})'),
    # /hub/nearby/cn/
    ('hub/nearby/cn/index.html',
     r'（(?P<d>\d{4}-\d{2}-\d{2}) 核对 (?P<c>\d+) 处，其余 (?P<w>\d+) 处最后核对 (?P<wd>\d{4}-\d{2}-\d{2})）'),
    ('hub/nearby/cn/index.html',
     r'(?P<d>\d{4}-\d{2}-\d{2}) 核对 (?P<c>\d+) 处、其余 (?P<w>\d+) 处街边点位最后核对 (?P<wd>\d{4}-\d{2}-\d{2})'),
    # /hub/nearby/es/
    ('hub/nearby/es/index.html',
     r'\((?P<c>\d+) revisados el (?P<d>\d{4}-\d{2}-\d{2}); los otros (?P<w>\d+) puntos de calle, por última vez el (?P<wd>\d{4}-\d{2}-\d{2})\)'),
    ('hub/nearby/es/index.html',
     r'(?P<c>\d+) revisados el (?P<d>\d{4}-\d{2}-\d{2}) y los otros (?P<w>\d+) puntos de calle, por última vez el (?P<wd>\d{4}-\d{2}-\d{2})'),
    # the same sentences in hub/lang.js, which repaints them on a language switch
    ('hub/lang.js',
     r'（(?P<d>\d{4}-\d{2}-\d{2})に(?P<c>\d+)か所を再確認、残り(?P<w>\d+)か所は(?P<wd>\d{4}-\d{2}-\d{2})が直近の確認）'),
    ('hub/lang.js',
     r'(?P<d>\d{4}-\d{2}-\d{2})に(?P<c>\d+)か所を再確認、残り(?P<w>\d+)か所の路上アンカーは(?P<wd>\d{4}-\d{2}-\d{2})が直近の確認'),
    ('hub/lang.js',
     r'（(?P<d>\d{4}-\d{2}-\d{2}) 核對 (?P<c>\d+) 處，其餘 (?P<w>\d+) 處最後查核 (?P<wd>\d{4}-\d{2}-\d{2})）'),
    ('hub/lang.js',
     r'(?P<d>\d{4}-\d{2}-\d{2}) 核對 (?P<c>\d+) 處、其餘 (?P<w>\d+) 處街邊點位最後查核 (?P<wd>\d{4}-\d{2}-\d{2})'),
    ('hub/lang.js',
     r'（(?P<d>\d{4}-\d{2}-\d{2}) 核对 (?P<c>\d+) 处，其余 (?P<w>\d+) 处最后核对 (?P<wd>\d{4}-\d{2}-\d{2})）'),
    ('hub/lang.js',
     r'(?P<d>\d{4}-\d{2}-\d{2}) 核对 (?P<c>\d+) 处、其余 (?P<w>\d+) 处街边点位最后核对 (?P<wd>\d{4}-\d{2}-\d{2})'),
    ('hub/lang.js',
     r'\((?P<c>\d+) revisados el (?P<d>\d{4}-\d{2}-\d{2}); los otros (?P<w>\d+) puntos de calle, por última vez el (?P<wd>\d{4}-\d{2}-\d{2})\)'),
    ('hub/lang.js',
     r'(?P<c>\d+) revisados el (?P<d>\d{4}-\d{2}-\d{2}) y los otros (?P<w>\d+) puntos de calle, por última vez el (?P<wd>\d{4}-\d{2}-\d{2})'),
    # the home subtitle that quotes the same morning count
    ('hub/lang.js', r'(?P<d>\d{4}-\d{2}-\d{2})に(?P<c>\d+)か所を再確認した109か所（残り(?P<w>\d+)か所は(?P<wd>\d{4}-\d{2}-\d{2})が直近の確認）'),
]

MONTH_EN_SHORT = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                  'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
MONTH_ES_SHORT = ['ene', 'feb', 'mar', 'abr', 'may', 'jun',
                  'jul', 'ago', 'sep', 'oct', 'nov', 'dic']


def weekly_date(data):
    """The street-level anchors' own last-checked date (ISO): the latest `verified`
    among the spots listed in meta.verifiedCoverage.weekly.behind. None when the
    record carries no behind list or no date."""
    cov = (data.get("meta") or {}).get("verifiedCoverage") or {}
    behind = set((cov.get("weekly") or {}).get("behind") or [])
    vs = [s.get("verified") for s in (data.get("free") or [])
          if s.get("no") in behind and s.get("verified")]
    return max(vs) if vs else None


def note_repl(kind, m, ctx):
    """Rebuild one NOTE_RULES match from the verified date and its counts.

    The daily date is ctx['iso']; the street-level anchors' own date is ctx['wiso']
    (never the daily stamp — they are not re-checked every morning)."""
    iso = ctx['iso']
    wiso = ctx.get('wiso') or iso
    y, mo, d = (int(x) for x in iso.split('-'))
    wy, wmo, wd = (int(x) for x in wiso.split('-'))
    daily, weekly = ctx['daily'], ctx['weekly']
    if kind == 'iso':
        return m.group(1) + iso + (m.group(3) if m.lastindex and m.lastindex >= 3 else '')
    if kind == 'note_en':
        g = m.groups()
        return f'{g[0]}{daily}{g[2]}{weekly}{g[4]}{wd} {MONTH_EN_SHORT[wmo - 1]} {wy}{g[6]}'
    if kind == 'note_en_counts':
        g = m.groups()
        return f'{daily}{g[1]}{weekly}{g[3]}{wd} {MONTH_EN_SHORT[wmo - 1]} {wy}{g[5]}'
    if kind == 'meta_en':
        g = m.groups()
        return f'{g[0]}{iso}{g[2]}{daily}{g[4]}{weekly}{g[6]}{wd} {MONTH_EN_SHORT[wmo - 1]} {wy}{g[8]}'
    if kind in ('note_ja', 'note_tw', 'note_cn'):
        g = m.groups()
        return f'{daily}{g[1]}{weekly}{g[3]}{wy}年{wmo:02d}月{wd:02d}日{g[5]}'
    if kind == 'note_es':
        g = m.groups()
        return f'{daily}{g[1]}{weekly}{g[3]}{wd} {MONTH_ES_SHORT[wmo - 1]} {wy}{g[5]}'
    if kind in ('chip_en', 'chip_es'):
        mon = MONTH_EN_SHORT[mo - 1] if kind == 'chip_en' else MONTH_ES_SHORT[mo - 1]
        return f'{m.group(1)}{d} {mon.upper()}'
    if kind == 'chip_cjk':
        return f'{m.group(1)}{mo}月{d}日'
    if kind in ('hero_en', 'hero_es'):
        mon = MONTH_EN_SHORT[mo - 1] if kind == 'hero_en' else MONTH_ES_SHORT[mo - 1]
        return f'{m.group(1)}{d} {mon.upper()} {y}'
    if kind == 'hero_iso':
        return m.group(1) + iso
    raise SystemExit('REFUSED: unknown NOTE_RULES kind ' + kind)


def sync_notes(iso, dry=False, check=False):
    """Roll the dates and coverage counts that NOTE_RULES lists. Returns misses."""
    checked, _total = coverage_numbers()
    data = json.loads((REPO / "hub" / "data" / "spots.public.json").read_text(encoding="utf-8"))
    cov = (data.get("meta") or {}).get("verifiedCoverage") or {}
    behind = (cov.get("weekly") or {}).get("behind") or []
    ctx = {'iso': iso, 'wiso': weekly_date(data) or iso,
           'daily': checked or cov.get('daily') or 0, 'weekly': len(behind)}
    miss = []
    for rel, pat, kind in NOTE_RULES:
        p = REPO / rel
        if not p.exists():
            miss.append((rel, 'MISSING'))
            continue
        text = p.read_text(encoding="utf-8")
        new, n = re.subn(pat, lambda m: note_repl(kind, m, ctx), text)
        if n == 0:
            miss.append((rel, pat[:40]))
            continue
        if new == text:
            print(f"  {rel}: {n} note(s) already current")
            continue
        if not (dry or check):
            p.write_text(new, encoding="utf-8")
        print(f"  {rel}: {n} note(s) -> {iso} ({kind})")
    return miss



def _rewrite_named(m, values):
    """Rebuild a match, putting each named group's new value in its own place.

    Right to left, so an earlier replacement never shifts a later span.
    """
    s = m.group(0)
    spans = [(m.start(k) - m.start(0), m.end(k) - m.start(0), str(values[k]))
             for k in values if m.group(k) is not None]
    for a, b, v in sorted(spans, reverse=True):
        s = s[:a] + v + s[b:]
    return s


def sync_coverage_sentences(iso, dry=False):
    """Roll the coverage sentence in the four hubs and hub/lang.js. Returns misses."""
    checked, _total = coverage_numbers()
    data = json.loads((REPO / "hub" / "data" / "spots.public.json").read_text(encoding="utf-8"))
    cov = (data.get("meta") or {}).get("verifiedCoverage") or {}
    behind = (cov.get("weekly") or {}).get("behind") or []
    vals = {'d': iso, 'wd': weekly_date(data) or iso,
            'c': checked or cov.get('daily') or 0, 'w': len(behind)}
    miss = []
    for rel, pat in COV_SENTENCE_RULES:
        p = REPO / rel
        if not p.exists():
            miss.append((rel, 'MISSING'))
            continue
        text = p.read_text(encoding="utf-8")
        new, n = re.subn(pat, lambda m: _rewrite_named(m, vals), text)
        if n == 0:
            miss.append((rel, pat[:44]))
            continue
        if new == text:
            print(f"  {rel}: {n} coverage sentence(s) already {iso} / {vals['c']} + {vals['w']}")
            continue
        if not dry:
            p.write_text(new, encoding="utf-8")
        print(f"  {rel}: {n} coverage sentence(s) -> {iso} / {vals['c']} + {vals['w']}")
    return miss


# ------------------------------------------------------------------ 2026-12-28
# The P2 header date chip (<span class="p2-date" data-p2-date>) and the /hub/nearby/
# button's "checked" label (ktb-jn-v) are the last two hand-typed date stamps on the
# six homes. On 2026-12-28 both still read 27 Dec / 2026-12-27 while the same page's
# feed cards and footer already said 2026-12-28. ktb-home-p2.js repaints the chip for
# browsers, but crawlers and AI readers read the static HTML, so it rolls here from the
# same canonical date (spot-status.json meta.updated) as every other rule.
P2_DATE_RULES = [
    ('index.html', r'(data-p2-date>[^<]*·\s*)(?P<t>[^<]*)(</span>)', 'en'),
    ('ja/index.html', r'(data-p2-date>[^<]*·\s*)(?P<t>[^<]*)(</span>)', 'ja'),
    ('tw/index.html', r'(data-p2-date>[^<]*·\s*)(?P<t>[^<]*)(</span>)', 'tw'),
    ('cn/index.html', r'(data-p2-date>[^<]*·\s*)(?P<t>[^<]*)(</span>)', 'cn'),
    ('es/index.html', r'(data-p2-date>[^<]*·\s*)(?P<t>[^<]*)(</span>)', 'es'),
]
JN_CHECK_RULES = [
    ('index.html', r'(<span class="ktb-jn-v">free · checked )(?P<d>\d{4}-\d{2}-\d{2})'),
    ('ja/index.html', r'(<span class="ktb-jn-v">無料 · )(?P<d>\d{4}-\d{2}-\d{2})( 確認)'),
    ('tw/index.html', r'(<span class="ktb-jn-v">免費 · )(?P<d>\d{4}-\d{2}-\d{2})( 核對)'),
    ('cn/index.html', r'(<span class="ktb-jn-v">免费 · )(?P<d>\d{4}-\d{2}-\d{2})( 核对)'),
    ('es/index.html', r'(<span class="ktb-jn-v">gratis · revisado )(?P<d>\d{4}-\d{2}-\d{2})'),
]


def p2_date_text(lang, iso):
    """The date half of the p2 chip in the page's own format ("28 DEC", "12月28日")."""
    _y, m, d = (int(x) for x in iso.split('-'))
    if lang == 'en':
        return f'{d} {MONTH_EN_SHORT[m - 1].upper()}'
    if lang == 'es':
        return f'{d} {MONTH_ES_SHORT[m - 1].upper()}'
    return f'{m}月{d}日'


# ------------------------------------------------------------------ 2027-01-02
# 지하 1528행 (데이터 해자 정합성): the first-screen "Open now = …" basis line named
# the 4 street anchors' last-checked date but never how old it was. The date is
# still rolled from the anchors' own `verified` date and the age (days since) is
# written beside it in each page's wording. Idempotent: an existing age is
# replaced. The line lives inside build_home_p2.py's template too, so a future P2
# rebuild is picked up by the same rule on the next morning.
BASIS_RULES = [
    ('index.html', 'en', re.compile(r'(the 4 street anchors were last checked )([0-9]{1,2} [A-Z][a-z]{2} [0-9]{4})(?: \([0-9]+ days? ago\))?(\.)')),
    ('ja/index.html', 'ja', re.compile(r'(路上アンカー4か所は)(\d{4}年\d{1,2}月\d{1,2}日)(?:（\d+日前）)?(が直近の確認)')),
    ('tw/index.html', 'tw', re.compile(r'(街邊點位最後查核為 )(\d{4}年\d{1,2}月\d{1,2}日)(?:（\d+ ?天前）)?(。)')),
    ('cn/index.html', 'cn', re.compile(r'(街边点位最后核对[于为] )(\d{4}年\d{1,2}月\d{1,2}日)(?:（\d+ ?天前）)?(。)')),
    # es: anchored on "se releen cada mañana y" so the alerts ticker's same phrase is never touched
    ('es/index.html', 'es', re.compile(r'(se releen cada mañana y los otros 4 puntos de calle se comprobaron por última vez el )([0-9]{1,2} [a-z]{3} [0-9]{4})(?: \(hace [0-9]+ días?\))?(\.)')),
]


def basis_repl(lang, wiso, age):
    """(date text, age text) in the page's own wording."""
    y, m, d = (int(x) for x in wiso.split('-'))
    if lang == 'en':
        return (f'{d} {MONTH_EN_SHORT[m - 1]} {y}', f'{age} days ago' if age != 1 else '1 day ago')
    if lang == 'es':
        return (f'{d} {MONTH_ES_SHORT[m - 1]} {y}', f'hace {age} días' if age != 1 else 'hace 1 día')
    if lang == 'ja':
        return (f'{y}年{m:02d}月{d:02d}日', f'{age}日前')
    return (f'{y}年{m:02d}月{d:02d}日', f'{age} 天前')  # tw / cn


def sync_basis_age(iso, dry=False):
    """Write the anchors' date + days elapsed into the home first-screen basis line."""
    data = json.loads((REPO / 'hub' / 'data' / 'spots.public.json').read_text(encoding='utf-8'))
    wiso = weekly_date(data) or iso
    age = (datetime.date.fromisoformat(iso) - datetime.date.fromisoformat(wiso)).days
    miss = []
    for rel, lang, pat in BASIS_RULES:
        p = REPO / rel
        if not p.exists():
            miss.append((rel, 'MISSING'))
            continue
        text = p.read_text(encoding='utf-8')
        dt, at = basis_repl(lang, wiso, age)
        if lang in ('en', 'es'):
            new, n = pat.subn(lambda m: m.group(1) + dt + f' ({at})' + m.group(3), text)
        else:
            new, n = pat.subn(lambda m: m.group(1) + dt + f'（{at}）' + m.group(3), text)
        if n == 0:
            miss.append((rel, pat.pattern[:40]))
            continue
        if new == text:
            print(f"  {rel}: {n} basis age(s) already {wiso} / {age}d")
            continue
        if not dry:
            p.write_text(new, encoding='utf-8')
        print(f"  {rel}: {n} basis age(s) -> {wiso} ({age}d)")
    return miss


def sync_p2_dates(iso, dry=False):
    """Roll the p2 header date chip and the ktb-jn "checked" label. Returns misses."""
    miss = []
    for rel, pat, lang in P2_DATE_RULES:
        p = REPO / rel
        if not p.exists():
            miss.append((rel, 'MISSING'))
            continue
        text = p.read_text(encoding='utf-8')
        new, n = re.subn(pat, lambda m: _rewrite_named(m, {'t': p2_date_text(lang, iso)}), text)
        if n == 0:
            miss.append((rel, pat[:40]))
            continue
        if new == text:
            print(f"  {rel}: {n} p2 date chip(s) already {iso}")
            continue
        if not dry:
            p.write_text(new, encoding='utf-8')
        print(f"  {rel}: {n} p2 date chip(s) -> {p2_date_text(lang, iso)}")
    for rel, pat in JN_CHECK_RULES:
        p = REPO / rel
        if not p.exists():
            miss.append((rel, 'MISSING'))
            continue
        text = p.read_text(encoding='utf-8')
        new, n = re.subn(pat, lambda m: _rewrite_named(m, {'d': iso}), text)
        if n == 0:
            miss.append((rel, pat[:40]))
            continue
        if new == text:
            print(f"  {rel}: {n} checked label(s) already {iso}")
            continue
        if not dry:
            p.write_text(new, encoding='utf-8')
        print(f"  {rel}: {n} checked label(s) -> {iso}")
    return miss


def _set_count(m, n):
    """Rebuild a match with only its 'c' group replaced by n."""
    a, b = m.span('c')
    s, _ = m.span(0)
    return m.group(0)[:a - s] + str(n) + m.group(0)[b - s:]


def fmt_date(lang, iso):
    y, m, d = (int(x) for x in iso.split("-"))
    if lang in ("ja", "tw", "cn"):
        return "%d月%d日" % (m, d)
    return "%d %s" % (d, MONTHS[lang][m - 1])


def data_numbers():
    for name in ("spots.public.json", "spots.json"):
        p = REPO / "hub" / "data" / name
        if not p.exists():
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        meta = d.get("meta") or {}
        if name == "spots.public.json":
            if meta.get("freeCount") and meta.get("verifiedDate"):
                return (meta["count"], meta["freeCount"],
                        meta["lockedCount"], meta["verifiedDate"], name)
            continue
        fp = meta.get("freePreview") or {}
        if fp.get("count") and meta.get("verifiedDate"):
            return (meta.get("count"), fp["count"], fp.get("locked"),
                    meta["verifiedDate"], name)
    raise SystemExit("REFUSED: no spots data with a verifiedDate and a free count")


def coverage_numbers():
    """(checked, total) from the spot data's verifiedCoverage, or (None, None)."""
    for name in ("spots.public.json", "spots.json"):
        p = REPO / "hub" / "data" / name
        if not p.exists():
            continue
        cov = (json.loads(p.read_text(encoding="utf-8")).get("meta") or {}).get("verifiedCoverage") or {}
        if cov.get("checked") and cov.get("total"):
            return cov["checked"], cov["total"]
    return None, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    total, free, locked, iso, src = data_numbers()
    print(f"data: {src} — {total} places · {free} free · {locked} locked · checked {iso}")

    bad = []
    for rel, lang in HOMES:
        p = REPO / rel
        text = p.read_text(encoding="utf-8")
        before = text
        new_date = fmt_date(lang, iso)

        def card(m):
            body = m.group(2)
            if not DATE_RE[lang].search(body):
                return m.group(0)          # a locked card carries no check date
            return m.group(1) + DATE_RE[lang].sub(new_date, body) + m.group(3)

        text = CARD_RE.sub(card, text)
        text = HEAD_RE.sub(lambda m: m.group(1) + FEED[lang].format(n=total)
                           + m.group(3), text)
        if locked:
            pat, tpl = LOCKED_RE[lang]
            text = re.sub(pat, tpl.format(n=locked), text)

        cards = len([m for m in CARD_RE.finditer(text)
                     if DATE_RE[lang].search(m.group(2))])
        if cards == 0:
            bad.append((rel, "no checked card found"))
            continue
        if text == before:
            print(f"  {rel}: already current ({cards} cards)")
            continue
        if not args.dry_run:
            p.write_text(text, encoding="utf-8")
        print(f"  {rel}: {cards} cards -> {new_date}; header -> "
              f"{FEED[lang].format(n=total)}; locked -> {locked}")

    # the day stamps outside the feed cards (llms files, hub coverage date, /cn/ meta)
    for rel, pat, tpl in DATE_RULES:
        p = REPO / rel
        if not p.exists():
            print(f"  {rel}: MISSING (skipped)")
            continue
        text = p.read_text(encoding="utf-8")
        new, n = re.subn(pat, tpl.format(d=iso), text, flags=re.M)
        if n == 0:
            print(f"  {rel}: no stamp matched {pat[:34]}… (left as is)")
            continue
        if new == text:
            print(f"  {rel}: {n} stamp(s) already {iso}")
            continue
        if not args.dry_run:
            p.write_text(new, encoding="utf-8")
        print(f"  {rel}: {n} stamp(s) -> {iso}")

    # the coverage count in the no-JS fallbacks (see COVERAGE_RULES)
    checked = coverage_numbers()[0]
    if checked:
        for rel, pat in COVERAGE_RULES:
            p = REPO / rel
            if not p.exists():
                print(f"  {rel}: MISSING (skipped)")
                continue
            text = p.read_text(encoding="utf-8")
            new, n = re.subn(pat, lambda m: _set_count(m, checked), text)
            if n == 0:
                print(f"  {rel}: no coverage count matched (left as is)")
                continue
            if new == text:
                print(f"  {rel}: {n} coverage count(s) already {checked}")
                continue
            if not args.dry_run:
                p.write_text(new, encoding="utf-8")
            print(f"  {rel}: {n} coverage count(s) -> {checked}")

    # the dates and counts that no rule above owns (2026-12-15, see NOTE_RULES)
    for rel, why in sync_notes(iso, dry=args.dry_run):
        print(f"  {rel}: no note matched {why}", file=sys.stderr)

    # the daily-check date tokens in the llms files (2026-12-28, see LLMS_DAILY_RULES)
    for rel, why in sync_llms_daily(iso, dry=args.dry_run):
        print(f"  {rel}: no llms daily token matched {why}", file=sys.stderr)

    # the coverage sentence in the localized hubs and in hub/lang.js (2026-12-16)
    for rel, why in sync_coverage_sentences(iso, dry=args.dry_run):
        print(f"  {rel}: no coverage sentence matched {why}", file=sys.stderr)

    # the p2 header date chip and the ktb-jn "checked" label (2026-12-28)
    for rel, why in sync_p2_dates(iso, dry=args.dry_run):
        print(f"  {rel}: no p2 date/label matched {why}", file=sys.stderr)

    # the anchors' date + days elapsed in the home basis line (2027-01-02, 지하 1528행)
    for rel, why in sync_basis_age(iso, dry=args.dry_run):
        print(f"  {rel}: no basis age matched {why}", file=sys.stderr)

    if bad:
        for rel, why in bad:
            print(f"FAIL {rel}: {why}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
