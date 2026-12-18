#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Keep the /free/ card dates in step with hub/data/spots.json.

/free/index.html prints one card per area (20 cards) and each card carries a
hard-coded `<b>Checked</b> YYYY-MM-DD` token. No morning script owned those
tokens, so on 2026-12-18 four cards (#2, #22, #23, #29) disagreed with the
spots.json `verified` value for the same place. Street-level anchors are
checked weekly, so a card date behind the page date is correct — but only
when it equals that spot's own `verified` date. Never roll a card up to the
page date: a date the data does not hold is a false claim.

This script patches only the date token inside each
`<li class="spot" id="sN">…</li>` card, with N's own `verified` value. It
does not touch names, order, links or counts. A card whose number is absent
from spots.json, or whose spot has no `verified` date, is a problem: nothing
is written and the exit code is 1.

    python3 scripts/sync_free_card_dates.py            # write
    python3 scripts/sync_free_card_dates.py --check    # exit 1 if stale, write nothing
    python3 scripts/sync_free_card_dates.py --dry-run  # report, write nothing

Morning chain: run after sync_home_feed_dates.py (i.e. after
hub/data/spots.json is stamped), alongside sync_nearby_prerender_dates.py,
and run `--check` again in the QA step so a skipped sync still fails loudly.
Idempotent: a second run changes nothing.
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, 'hub', 'data', 'spots.json')
PAGE = os.path.join(ROOT, 'free', 'index.html')
REL = 'free/index.html'

LI_RE = re.compile(r'<li class="spot" id="s(\d+)">.*?</li>', re.S)
DATE_RE = re.compile(r'(<b>Checked</b> )(\d{4}-\d{2}-\d{2})')


def load_spots():
    with open(DATA, encoding='utf-8') as f:
        data = json.load(f)
    return {int(s['no']): s for s in data['spots']}, data['meta'].get('verifiedDate')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='write nothing; exit 1 if a date is stale')
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()

    spots, verified_date = load_spots()
    report = {'spotsVerified': verified_date, 'file': REL, 'cards': 0,
              'changed': [], 'problems': []}
    if not os.path.exists(PAGE):
        report['problems'].append('%s: missing' % REL)
        print(json.dumps(report, ensure_ascii=False))
        return 1
    with open(PAGE, encoding='utf-8') as f:
        html = f.read()

    def one(m):
        li, no = m.group(0), int(m.group(1))
        report['cards'] += 1
        spot = spots.get(no)
        if not spot:
            report['problems'].append('%s: #%d is not in spots.json' % (REL, no))
            return li
        want = spot.get('verified')
        if not want:
            report['problems'].append('%s: #%d has no verified date in spots.json' % (REL, no))
            return li
        d = DATE_RE.search(li)
        if not d:
            report['problems'].append('%s: #%d has no Checked date token' % (REL, no))
            return li
        if d.group(2) != want:
            report['changed'].append({'no': no, 'from': d.group(2), 'to': want})
            return li[:d.start(2)] + want + li[d.end(2):]
        return li

    new_html = LI_RE.sub(one, html)
    if report['cards'] == 0:
        report['problems'].append('%s: no spot cards found' % REL)
    print(json.dumps(report, ensure_ascii=False))
    if report['problems']:
        return 1
    if args.check:
        return 1 if report['changed'] else 0
    if report['changed'] and not args.dry_run:
        with open(PAGE, 'w', encoding='utf-8') as f:
            f.write(new_html)
    return 0


if __name__ == '__main__':
    sys.exit(main())
