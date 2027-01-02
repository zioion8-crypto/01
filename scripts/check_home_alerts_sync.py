#!/usr/bin/env python3
"""Guard: six home KTB-ALERTS tickers stay in sync with hub/data/today-alerts.json.

Run after the 04:10 KST daily pass, before deploy. Fails (exit 1) when:
- root (/) and /en/ alerts blocks differ (they must be byte-identical),
- any home footer date does not match today-alerts meta.updated,
- an alert whose window has ended is still in the data file,
- the summary line does not carry the three most urgent live briefs.
"""
import json
import os
import re
import sys
from datetime import date

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
HOMES = {'index.html': 'en', 'ja/index.html': 'ja',
         'tw/index.html': 'tw', 'cn/index.html': 'cn', 'es/index.html': 'es'}
MONTHS = {'Jan': 1, 'Feb': 2, 'Mar': 3, 'Apr': 4, 'May': 5, 'Jun': 6, 'Jul': 7,
          'Aug': 8, 'Sep': 9, 'Oct': 10, 'Nov': 11, 'Dec': 12,
          'ene': 1, 'feb': 2, 'mar': 3, 'abr': 4, 'may': 5, 'jun': 6,
          'jul': 7, 'ago': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dic': 12}

# 2027-01-02: the home banner drops the weather office's internal notice numbers
# (12-355, 01-61 …) — the same scrub sync_today_alerts.py applies before rendering
# (global/digital-products/map-pack/sync_today_alerts.py · strip_notice_numbers).
# The data keeps its numbers; the banner compares against the scrubbed brief.
NOTICE_NO_RE = re.compile(r'(?<![\d\-])\d{1,2}-\d{1,3}(?![\d\-])')
NOTICE_KO_RE = re.compile(r'第\s*\d{1,2}-\d{1,3}\s*[号號]')


def strip_notice_numbers(s):
    s = NOTICE_KO_RE.sub('', s)
    s = NOTICE_NO_RE.sub('', s)
    s = re.sub(r'[（(]\s*[、,;·・/，；：]?\s*[)）]', '', s)
    s = re.sub(r'([（(])\s*[,;·、，；：]\s*', r'\1', s)
    s = re.sub(r'([（(])\s+', r'\1', s)
    s = re.sub(r'\s+(?=[)）])', '', s)
    s = re.sub(r'[,;·、，；：]\s*(?=[)）])', '', s)
    s = re.sub(r'\s+(?=[,.;:!?。、，；：])', '', s)
    s = re.sub(r'([,;·、，；：])(?:\s*[,;·、，；：])+', r'\1', s)
    s = re.sub(r'[;·、，；：]\s*(?=[.。])', '', s)
    s = re.sub(r'\s{2,}', ' ', s)
    return s.strip()


def block(path):
    s = open(os.path.join(ROOT, path), encoding='utf-8').read()
    m = re.search(r'KTB-ALERTS:START(.*?)KTB-ALERTS:END', s, re.S)
    return m.group(1) if m else ''


def footer_date(blk):
    m = re.search(r'ka-f">[^<]*?(\d{4})[^\d<]*(\d{1,2})[^\d<]*(\d{1,2})', blk)
    if m:
        return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = re.search(r'ka-f">[^<]*?(\d{1,2}) ([A-Za-z]{3}) (\d{4})', blk)
    if m and m.group(2) in MONTHS:
        return date(int(m.group(3)), MONTHS[m.group(2)], int(m.group(1)))
    m = re.search(r'ka-f">[^<]*?(\d{1,2}) ([a-z]{3}) (\d{4})', blk)
    if m and m.group(2) in MONTHS:
        return date(int(m.group(3)), MONTHS[m.group(2)], int(m.group(1)))
    return None


def main():
    data = json.load(open(os.path.join(ROOT, 'hub/data/today-alerts.json'), encoding='utf-8'))
    updated = date.fromisoformat(data['meta']['updated'])
    errors = []
    blocks = {p: block(p) for p in HOMES}
    # 2027-01-01: /en/ was merged into / and is a redirect stub — it no longer carries
    # a KTB-ALERTS block, so there is no root-vs-/en/ pair to compare any more.
    for path, blk in blocks.items():
        if not blk:
            errors.append(f'{path}: no KTB-ALERTS block')
            continue
        fd = footer_date(blk)
        if fd != updated:
            errors.append(f'{path}: footer date {fd} != today-alerts updated {updated}')
    live = []
    for a in data['alerts']:
        if date.fromisoformat(a['to']) < updated:
            errors.append(f"expired alert still in data: {a['id']} (to {a['to']})")
        elif date.fromisoformat(a['from']) <= updated:
            live.append(a)
    top3 = sorted(live, key=lambda a: a['priority'])[:3]
    for path, lang in HOMES.items():
        for a in top3:
            if strip_notice_numbers(a['brief'][lang]) not in blocks[path]:
                errors.append(f"{path}: summary missing top-3 brief {a['id']}")
    if errors:
        print('HOME ALERTS SYNC FAIL')
        for e in errors:
            print(' -', e)
        return 1
    print(f'home alerts sync OK: {len(HOMES)} homes, footer {updated}, top-3 '
          + ', '.join(a['id'] for a in top3))
    return 0


if __name__ == '__main__':
    sys.exit(main())
