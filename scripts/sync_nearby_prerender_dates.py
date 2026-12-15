#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Keep the static (no-JS) place list of /hub/nearby/{ja,tw,es,cn}/ in step with the data.

The first cards of each nearby page are prerendered into the HTML — the `Checked …`
line on each is the spot's own verification date from hub/data/spots.json. That block
was written once by a browser script (work/regenerate_nearby_prerender.py: load the
page, read the twelve cards the page's own JS paints, write them back). It is not part
of any build, so on 2026-12-16 the four pages still carried `2026-12-12` on all seven
prerendered cards while the live JS — which reads spots.public.json — showed
`2026-12-16`. The Chinese edition is the one QA sees first (P3-CN-PRERENDER-DATE) and
it is served by the cn worker straight from this HTML, so a stale fallback is what a
no-JS reader and a crawler get.

This script patches only the date token inside `<span class="v">…</span>` for a
`<li class="spot" data-no="N">`, with N's own `verified` value from spots.json. The
label stays as the page has it (Checked / 確認日 / 核對日 / 核对日 / Comprobado). It does
not touch names, links or order: regenerating the whole block would change what the
page's JS paints, and that is a different job.

    python3 scripts/sync_nearby_prerender_dates.py            # write
    python3 scripts/sync_nearby_prerender_dates.py --check    # exit 1 if anything is stale
    python3 scripts/sync_nearby_prerender_dates.py --dry-run  # report, write nothing

Run it in the same morning pass as sync_home_feed_dates.py (after hub/data/spots.json
is stamped) and commit if it reports changes.
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, 'hub', 'data', 'spots.json')
LANGS = ['ja', 'tw', 'es', 'cn']

LIST_RE = re.compile(r'(<ul class="spots" id="list"[^>]*>)(.*?)(</ul>)', re.S)
LI_RE = re.compile(r'<li class="spot">.*?</li>', re.S)
NO_RE = re.compile(r'data-no="(\d+)"')
V_RE = re.compile(r'(<span class="v">)([^<]*?)(\d{4}-\d{2}-\d{2})(</span>)')


def load_spots():
    with open(DATA, encoding='utf-8') as f:
        data = json.load(f)
    return {int(s['no']): s for s in data['spots']}, data['meta'].get('verifiedDate')


def patch_list(block, spots, problems, page):
    def one(m):
        li = m.group(0)
        n = NO_RE.search(li)
        if not n:
            problems.append('%s: a card with no data-no' % page)
            return li
        no = int(n.group(1))
        spot = spots.get(no)
        if not spot:
            problems.append('%s: #%d is not in spots.json' % (page, no))
            return li
        want = spot.get('verified')
        v = V_RE.search(li)
        if not v:
            problems.append('%s: #%d has no checked-date span' % (page, no))
            return li
        if not want:
            problems.append('%s: #%d has no verified date in spots.json' % (page, no))
            return li
        return li[:v.start(3)] + want + li[v.end(3):]

    return LI_RE.sub(one, block)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='write nothing; exit 1 if a date is stale')
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()

    spots, verified_date = load_spots()
    report = {'spotsVerified': verified_date, 'pages': [], 'problems': []}
    changed = 0
    for lang in LANGS:
        rel = 'hub/nearby/%s/index.html' % lang
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            report['problems'].append('%s: missing' % rel)
            continue
        with open(path, encoding='utf-8') as f:
            html = f.read()
        m = LIST_RE.search(html)
        if not m:
            report['problems'].append('%s: no static place list' % rel)
            continue
        new_block = patch_list(m.group(2), spots, report['problems'], rel)
        new_html = html[:m.start(2)] + new_block + html[m.end(2):]
        cards = len(LI_RE.findall(new_block))
        did = new_html != html
        report['pages'].append({'file': rel, 'cards': cards, 'changed': did})
        if not did:
            continue
        changed += 1
        if not (args.check or args.dry_run):
            with open(path, 'w', encoding='utf-8') as f:
                f.write(new_html)

    report['changedPages'] = changed
    print(json.dumps(report, ensure_ascii=False))
    if report['problems']:
        return 2
    if args.check and changed:
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
