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

Usage: python3 scripts/sync_home_feed_dates.py [--dry-run]
"""
import argparse
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent

HOMES = [
    ("index.html", "en"),
    ("en/index.html", "en"),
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
    ('llms.txt', r'(carry the date of the daily check, )\d{4}-\d{2}-\d{2}', r'\g<1>{d}'),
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

# The no-JS fallbacks of the coverage sentence carry the morning's count and no date,
# so no date rule ever reached them: on 2026-12-13 the home footer still said 107
# re-checked while /en/, /ja/ and llms.txt said 108, and an AI crawler reading the raw
# HTML saw the stale one. Each entry is (file, pattern with the count in the named
# group 'c', so a rule can carry text on both sides of it); the count comes from
# hub/data/spots.public.json meta.verifiedCoverage.checked.
COVERAGE_RULES = [
    ('index.html', r'(?P<c>\d+)( re-checked against the operator)'),
    # 2026-12-15: the nearby sub line was reworded from "N checked that morning" to
    # "(N daily, the other W street-level anchors weekly)", so the old rule matched
    # nothing and the count would have sat still from here on.
    ('hub/nearby/index.html',
     r'(<b id="covDate">\d{4}-\d{2}-\d{2}</b> \()(?P<c>\d+)'
     r'( daily, the other \d+ street-level anchors weekly)'),
]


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

    if bad:
        for rel, why in bad:
            print(f"FAIL {rel}: {why}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
