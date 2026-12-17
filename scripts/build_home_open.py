#!/usr/bin/env python3
"""Build hub/data/home-open.json — the one file the home screen reads live.

The home's first screen says how many places are open *right now*, puts one
status badge on each photo and can show only the solo-friendly ones. All three
come from the operator-checked hours that already sit in hub/data/rich/<no>.json
(rich-v3), parsed once here instead of shipping 110 files to the phone.

Per spot the file carries:

  no     the place number (same as the map, the cards and ktbhub.favs.v1)
  st     "ok"      -> `rule` is complete enough to answer open/closed
         "always"  -> a street, park or beach that never closes
         "varies"  -> the hours are per shop/stall or unreadable; no badge, and
                      the place is never counted as "open right now"
  rule   [{m:[months]|null, d:[weekdays 0=Sun..6=Sat]|null, r:[[start,end]…]}]
         minutes after midnight, Seoul time
  mono   single venue or not (multi-venue strings keep the union of their parts)
  solo   1 when soloDining.ok — one person can order (the minimum itself varies, see minOrder)
  night  1 when the place is in the night set (same flag /hub/nearby/?flag=night reads)
  rain   1 when the place is rain-proof (flag=rain)
  cat    category key
  en ja tw cn es   names, for the saved-route sheet
  naver  the Naver Map search link, for the same sheet

Usage: python3 scripts/build_home_open.py [--check]
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RICH = ROOT / 'hub/data/rich'
SPOTS = ROOT / 'hub/data/spots.json'
OUT = ROOT / 'hub/data/home-open.json'

# 2026-12-15 — a pin that *is* the night market. The card's name, photo and tip all
# describe the evening lane, while the covered day market it sits in keeps its own
# 07:00-21:00. Reading the union of both windows made the badge say "open now" at
# 11:39 beside an hours line that says the night market starts at 18:00 (the 繁體
# retest flagged exactly that). The badge now answers for the night market, and the
# hours line names the day market separately.
NIGHT_PIN = {
    33: [{'m': [11, 12, 1, 2, 3, 4], 'd': None, 'r': [[1080, 1440]]},
         {'m': [5, 6, 7, 8, 9, 10], 'd': None, 'r': [[1140, 1440]]}],
}

DAYS = {'mon': 1, 'tue': 2, 'wed': 3, 'thu': 4, 'fri': 5, 'sat': 6, 'sun': 0}
# 2026-12-17 — a weekday word must be the whole word (plural allowed).
# The old `(mon|...)[a-z]*` also read "every month" / "monthly restrictions" as
# Monday, which marked #96 Manjanggul closed every Monday and #75's Apr–Sep rule
# Monday-only. Only the real weekday spellings are accepted here.
DOW = (r'(sun(?:day)?s?|mon(?:day)?s?|tue(?:sday)?s?|wed(?:nesday)?s?|'
       r'thu(?:rsday)?s?|fri(?:day)?s?|sat(?:urday)?s?)')
MONTHS = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6,
          'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
# "mar" must not fire inside "market", "may" must not fire inside "maybe"
MON = (r'(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|'
       r'aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)')
SEASON = {'summer': [6, 7, 8], 'winter': [12, 1, 2]}
# "spring" is left out on purpose: "carbonated hot spring" is a spa, not a month.

ALWAYS = re.compile(r'always open|open at all times|at all times|open 24 hours|'
                    r'\b24 hours\b|passable 24|open year-round 24|24h|always passable|street itself is always', re.I)
RANGE = re.compile(r'(\d{1,2}):(\d{2})\s*[-~]\s*(\d{1,2}):(\d{2})')


def norm(s: str) -> str:
    s = unicodedata.normalize('NFKC', s or '')
    s = s.replace('–', '-').replace('—', '-').replace('~', '-').replace('−', '-')
    s = s.replace('·', ' · ')
    return re.sub(r'\s+', ' ', s).strip()


def hm(h: str, m: str) -> int:
    return int(h) * 60 + int(m)


def day_tokens(text: str):
    """Weekday list a segment applies to, or None when it says nothing."""
    t = text.lower()
    days = set()
    # ranges: mon-sat, monday to saturday, tue-sun, sun-thu, fri-sun
    t = re.sub(r'\b' + DOW + r'\s+to\s+' + DOW + r'\b',
               lambda m: m.group(1)[:3] + '-' + m.group(2)[:3], t)
    for a, b in re.findall(r'\b' + DOW + r'\s*-\s*' + DOW + r'\b', t):
        i, j = DAYS[a[:3]], DAYS[b[:3]]
        k = i
        while True:
            days.add(k)
            if k == j:
                break
            k = (k + 1) % 7
        # a wrapped range (fri-sun) is fine; a same-day range adds one day
    for a in re.findall(r'\b' + DOW + r'\b', t):
        days.add(DAYS[a[:3]])
    if re.search(r'\bweekdays?\b', t) or 'monday to saturday' in t:
        if 'weekdays' in t:
            days |= {1, 2, 3, 4, 5}
    if re.search(r'\bweekends?\b', t):
        days |= {0, 6}
    if re.search(r'\bdaily\b|\bevery day\b|\byear-round\b|\ball days\b', t):
        days |= {0, 1, 2, 3, 4, 5, 6}
    return sorted(days) if days else None


def month_tokens(text: str):
    """Months a segment applies to, or None."""
    # clock times are not months ("05:00-21:00"); strip them before reading
    t = RANGE.sub(' ', text.lower())
    months = set()
    for a, b in re.findall(r'\b' + MON + r'\s*-\s*' + MON + r'\b', t):
        i, j = MONTHS[a], MONTHS[b]
        k = i
        while True:
            months.add(k)
            if k == j:
                break
            k = k % 12 + 1
    # "11-2 (Nov-Feb)", "12-2", "3-6 and 9-11"
    for a, b in re.findall(r'(?<![\d:/])(\d{1,2})\s*-\s*(\d{1,2})(?![\d:/])', t):
        i, j = int(a), int(b)
        if 1 <= i <= 12 and 1 <= j <= 12:
            k = i
            while True:
                months.add(k)
                if k == j:
                    break
                k = k % 12 + 1
    for a in re.findall(r'\b' + MON + r'\b', t):
        months.add(MONTHS[a[:3]])
    for w, ms in SEASON.items():
        if re.search(r'\b' + w + r'\b', t):
            months |= set(ms)
    return sorted(months) if months else None


def parse_rules(hours: str):
    """(status, rules, mono) for one English hours line."""
    h = norm(hours)
    if not h:
        return 'varies', None, True
    if ALWAYS.search(h):
        return 'always', [{'m': None, 'd': None, 'r': [[0, 1440]]}], True

    segments = [s.strip() for s in re.split(r'\s·\s', h) if s.strip()]
    # a segment with no clock time is the tail of the one before it
    # ("Mar · Apr · Sep · Oct 05:00-19:00" is one rule, not four)
    merged = []
    carry = ''
    for seg in segments:
        if not RANGE.search(seg):
            carry = (carry + ' ' + seg).strip()
            continue
        merged.append((carry + ' ' + seg).strip() if carry else seg)
        carry = ''
    segments = merged
    rules, seen_range = [], False
    multi = len(segments) > 1
    for seg in segments:
        ranges = [(hm(a, b), hm(c, d)) for a, b, c, d in RANGE.findall(seg)]
        if not ranges:
            continue
        # a range written as 24:00 closes at midnight
        ranges = [[s, 1440 if e == 0 and s > 0 else e] for s, e in ranges]
        # 2026-12-15 — an overnight range ("18:00-02:00", a bar or a night market)
        # ends on the next calendar day. It used to be dropped as "ends before it
        # starts", which made the place closed all evening; it is now the two
        # windows it really is: 18:00-24:00 today and 00:00-02:00 tomorrow.
        split = []
        for s, e in ranges:
            if e and e < s:
                split.append([s, 1440])
                split.append([0, e])
            else:
                split.append([s, e])
        ranges = split
        # "dinner last order 21:00" style noise is filtered by the day/month context:
        # only keep ranges that end after they start
        ranges = [r for r in ranges if r[1] > r[0] or r[1] == 1440]
        if not ranges:
            continue
        seen_range = True
        rules.append({'m': month_tokens(seg), 'd': day_tokens(seg), 'r': ranges})
    if not seen_range or not rules:
        return 'varies', None, multi
    # a month-scoped line has to answer for all twelve months, or the page would
    # call a summer-only reading of a year-round place "closed" in July
    months = set()
    for r in rules:
        if r['m']:
            months |= set(r['m'])
    # "Summer 07:00-21:00 · Winter 07:00-20:00": a two-season line reads as the
    # Korean summer (Apr-Oct) and winter (Nov-Mar) timetable, so it covers the year
    if months and len(months) == 6 and months <= {6, 7, 8, 12, 1, 2}:
        for r in rules:
            if r['m'] and set(r['m']) == {6, 7, 8}:
                r['m'] = [4, 5, 6, 7, 8, 9, 10]
            elif r['m'] and set(r['m']) == {12, 1, 2}:
                r['m'] = [11, 12, 1, 2, 3]
        months = set()
        for r in rules:
            months |= set(r['m'] or [])
    if months and len(months) < 12:
        # "Open at all times · Swimming 10:00-19:00 in summer" and the like: the
        # month only marks an extra seasonal facility, the base hours are the rule
        if len(rules) == 1 and tuple(sorted(months)) in ((6, 7, 8), (9, 10, 11), (3, 4, 5), (12, 1, 2)):
            rules[0]['m'] = None
        else:
            return 'varies', None, multi
    # a segment with times but no day spec only means "every day" when the line
    # opens with a bare range ("10:30-21:00 (daily)"); otherwise it is a second
    # venue or a footnote, and it keeps the days of the segment before it.
    for i, r in enumerate(rules):
        if r['d'] is None:
            r['d'] = None if i == 0 else (rules[i - 1]['d'] or None)
    # drop ranges that are clearly sub-venue footnotes ("Annex 08:00-16:00" keeps,
    # "last entry 1 h" has no range so it never reaches here)
    for r in rules:
        if r['d'] is None and r['m'] is None and len(rules) > 1:
            pass
    return 'ok', rules, not multi


def closed_days(text: str):
    """(weekly closed weekdays, nth-weekday-of-month closures) from the closed line.

    Only the shapes the operator data actually uses are read. Annual holidays
    (1 January, Seollal, Chuseok) are left out: the lunar dates move every year and
    a wrong "closed" is worse than no badge. A line whose first part says the place
    is open year-round leaves the closings of its sub-shops alone.
    """
    t = norm(text).lower()
    parts = [p.strip() for p in re.split(r'\s·\s', t)]
    if len(parts) > 1 and re.search(r'open year-round|no regular closing|open at all times|always open', parts[0]):
        return [], []
    weekly, monthly = set(), []
    for m in re.finditer(r'(?:every|closed(?:\s+on)?|regular closing day every)\s+'
                         + DOW + r'\b', t):
        weekly.add(DAYS[m.group(1)[:3]])
    m = re.match(r'^' + DOW + r'\s+and\s+holiday', t)
    if m:
        weekly.add(DAYS[m.group(1)[:3]])
    for m in re.finditer(r'((?:\d(?:st|nd|rd|th))(?:\s*,\s*\d(?:st|nd|rd|th))*(?:\s+and\s+\d(?:st|nd|rd|th))?)\s+'
                         + DOW + r'\s+of (?:each|every) month', t):
        nth = [int(x[:1]) for x in re.findall(r'\d(?:st|nd|rd|th)', m.group(1))]
        monthly.append([nth, DAYS[m.group(2)[:3]], None])
    for m in re.finditer(r'(first|second|third|fourth)\s+' + DOW + r'\s+of (?:each|every) month', t):
        monthly.append([[{'first': 1, 'second': 2, 'third': 3, 'fourth': 4}[m.group(1)]],
                        DAYS[m.group(2)[:3]], None])
    return sorted(weekly), monthly


def main() -> int:
    spots = {s['no']: s for s in json.loads(SPOTS.read_text(encoding='utf-8'))['spots']}
    out, stats, varies = [], {'ok': 0, 'always': 0, 'varies': 0}, []
    for f in sorted(RICH.glob('*.json'), key=lambda p: int(p.stem) if p.stem.isdigit() else 0):
        if not f.stem.isdigit():
            continue
        doc = json.loads(f.read_text(encoding='utf-8'))
        no = doc.get('no')
        if no is None or no not in spots:
            continue
        rich = doc.get('rich') or {}
        hours = ((rich.get('hours') or {}).get('en') or '')
        st, rules, mono = parse_rules(hours)
        if no in NIGHT_PIN:
            st, rules, mono = 'ok', NIGHT_PIN[no], True
        stats[st] += 1
        if st == 'varies':
            varies.append((no, hours))
        s = spots[no]
        x, xm = closed_days(((rich.get('closed') or {}).get('en') or ''))
        solo = 1 if ((rich.get('soloDining') or {}).get('ok') is True) else 0
        # 2026-12-15 — an operator's dated closure (spots.json "notice") travels with
        # the row, so the home's badge can be shut on the day the notice covers the
        # same way /hub/nearby/ already does. Without it Darangswi Oreum read "open"
        # on a day its own card said entry was banned.
        notice = s.get('notice') if isinstance(s.get('notice'), dict) else None
        nf = notice.get('from') if (notice and notice.get('kind') == 'closure') else None
        nt = (notice.get('to') or notice.get('from')) if nf else None
        out.append({
            'no': no, 'st': st, 'rule': rules, 'mono': 1 if mono else 0, 'x': x, 'xm': xm,
            'solo': solo, 'night': 1 if s.get('night') else 0, 'rain': 1 if s.get('rain') else 0,
            'nf': nf, 'nt': nt,
            'cat': s.get('cat') or '',
            'en': s.get('en') or '', 'ja': s.get('ja') or s.get('en') or '',
            'tw': s.get('zh') or s.get('en') or '', 'cn': s.get('cn') or s.get('en') or '',
            'es': s.get('en') or '', 'naver': s.get('naver') or '',
        })
    payload = {'meta': {'count': len(out), 'builtFrom': 'hub/data/rich (hours.en) + hub/data/spots.json',
                        'tz': 'Asia/Seoul', 'stats': stats}, 'spots': out}
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print(f'{len(out)} spots -> {OUT.relative_to(ROOT)}  {stats}')
    print(f'in-file size {OUT.stat().st_size / 1024:.1f} KB')
    if varies:
        print(f'\n"varies" ({len(varies)}) — no live badge, never counted as open:')
        for no, h in varies:
            print(f'  {no:>3}  {h}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
