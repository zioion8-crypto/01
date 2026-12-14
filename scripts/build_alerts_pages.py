#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the issue-timeline alert pages: /en/alerts/, /ja/alerts/, /tw/alerts/,
/cn/alerts/ and /es/alerts/ — plus the /alerts/ entry redirect and /alerts/feed.xml.

Why this page exists: it is the one page a visitor opens to know what is
different about Korea today. On 9–10 December that was a KORAIL strike, which
was called off at 23:55 on 9 December. Since 11 December it is two dated things
that are on, not one night's opening: Seoul Light Gwanghwamun lights
Gwanghwamun Square every night to 10 January (free, 18:00–23:00), and the
city's year-end late-night plan runs alongside it, with temporary taxi stands
at four stations on set dates, 87 bus routes whose last bus moves to 01:00 from
17 December, and 28 more owl buses. The strike keeps one row in the status box
and one question in the FAQ, because a reader who comes for it still needs the
answer. Every date-bound line says its date rather than "tonight", so the page
stays true on the morning after the opening as well as on the evening itself.

The one editorial rule: this is a crisis page, so it carries NO affiliate link,
button or script — no Klook, KKday, Airalo, no Travelpayouts. It links only the
free tools and the verified place map.

Re-stamped on 14 December, against the city's own two releases of 10 December
(16:44 and 16:08), the festival's programme page, the Justice Ministry's K-ETA
notice of 23 November and KTO's airport-taxi promotion. Note the one
disagreement between the sources: the city release and the festival programme
page both give 18:00–23:00 for the lights, while the English winter-festival
summary page still shows 17:30–21:30 — the two primary sources win, and the
media-facade times (every 30 minutes from 18:00, last at 22:30) fit 18:00–23:00
and not the summary. A page that says "today" must say which day it was checked,
so every date-bound line carries one.

On 14 December, at 18:37, the user asked for the evening's Line 1 accident — a
ladder truck down on the overhead line between Banghak and Changdong, the seven
stations from Changdong to Uijeongbu suspended from 16:35 — to be carried here
at once. The page therefore led with the disruption. At 21:16 the same evening
KORAIL finished the repair and the line reopened at 21:11, and the user asked for
that to be carried as promptly: the page now leads with the reopening (calm
status box, "REOPENED 21:11"), the station-by-station block reads as the seven
stations' present state rather than an instruction for the night, the two FAQ
answers that said "not by line 1 tonight" and "KORAIL has not said" are gone,
and the 21:11 Newsis report joins the sources above the 16:35–18:33 ones. What
the day was is kept, because a reader who saw the closure needs to know it ended;
what a reader acts on is the present tense.

On 14 December the user found the page saying "Checked Sunday 13 December" while
the home banner above it said 14: it was a hand-edited stamp, and nothing rolled
it. The date is now computed once (set_stamp) and every surface reads it, so a
date can only be moved in one place; --check-fresh fails when the page on disk is
not today, which is the guard that would have caught this the same morning.

On 15 December the lead was still the 14 December line 1 accident — a reopening a
reader that morning no longer acts on — while the notices that did change the day
were in the place data: #22 Jagalchi market in Busan closes on the 1st, 3rd and
5th Tuesday and 15 December is the third, and #108 Darangswi Oreum on Jeju spends
its last day under the autumn forest-fire entry ban (1 Nov – 15 Dec). The issue
now leads with those two dated facts and Seoul's grey 8/3 °C day with rain on the
16th and 17th; the accident drops to one status row saying it is over, and the
winter calendar below (lights, market, rink, late buses, Asiana's move to Korean
Air, the K-ETA window) is unchanged. The Jagalchi closure is sourced to the Busan
Facilities Corporation's own market page and Visit Busan, the oreum ban to the
Korea Forest Service's 2026 notice (2026-418) and Visit Jeju. The two dated rows
that live in hub/data/today-alerts.json follow the page in the same pass, so the
home line and the page it links to say the same two things.

    python3 scripts/build_alerts_pages.py            # write the five pages + feed + redirect
    python3 scripts/build_alerts_pages.py --check    # verify the files on disk, write nothing
    python3 scripts/build_alerts_pages.py --check-fresh  # exit 3 if the page is not stamped today
    python3 scripts/build_alerts_pages.py --checked-at 2026-12-14T07:40+09:00  # pin the stamp

What the build refuses (exit 2): a <title> over 70 UTF-8 bytes, a meta
description over 160 characters, Hangul on a page whose <html lang> is not
Korean, and on the Chinese page any <script> at all or any external font/CDN.
"""
import argparse
import os
import re
import sys
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
BASE = 'https://koreatravelbible.com'
CN_HOST = 'https://cn.koreatravelbible.com'
KST = timezone(timedelta(hours=9))
# The URL first carried an alert on 10 December, when it was the rail-strike page.
# The subject changed on 11 December but the URL did not, so datePublished keeps the
# day the page appeared and dateModified moves with the stamp.
PUB_DATE = '2026-12-10'

# --------------------------------------------------------------- the check stamp
# One value, every surface. Until 14 December the date was four hand-edited
# constants (STAMP_DATE, STAMP_TIME, RSS_DATE and a per-language line of prose), so a
# pass that changed the words but forgot one constant shipped a page whose headline
# said one day and whose footer said another — and nothing in the build noticed. The
# home banner has its own daily sync (map-pack/sync_today_alerts.py), which is how the
# home said 14 December while the page it links to still said 13.
#
# Now the stamp is computed once, here, and every surface reads it: h1, the
# "Checked …" line, the footer, JSON-LD dateModified, the RSS dates, the sitemap
# lastmod. `ALERTS_CHECKED_AT` (or --checked-at) pins it for a reproducible run.
WEEKDAY_EN = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
MONTH_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
            'August', 'September', 'October', 'November', 'December']
MONTH_EN_SHORT = [m[:3] for m in MONTH_EN]
WEEKDAY_EN_SHORT = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
WEEKDAY_ES = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo']
MONTH_ES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio',
            'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
MONTH_ES_SHORT = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct',
                  'nov', 'dic']
STAMP = {}


def set_stamp(when=None):
    """Fill STAMP from a datetime, the ALERTS_CHECKED_AT env value, or now in KST."""
    global STAMP
    if when is None:
        raw = os.environ.get('ALERTS_CHECKED_AT', '').strip()
        if raw:
            when = datetime.fromisoformat(raw)
            if when.tzinfo is None:
                when = when.replace(tzinfo=KST)
        else:
            when = datetime.now(KST)
    when = when.astimezone(KST).replace(second=0, microsecond=0)
    d = when.date()
    m_idx = d.month - 1
    STAMP = {
        'dt': when,
        'date': d.isoformat(),
        'time': when.strftime('%H:%M'),
        'year': str(d.year),
        'en_day': '%d %s' % (d.day, MONTH_EN[m_idx]),            # 14 December
        'en_long': '%s %d %s %d' % (WEEKDAY_EN[d.weekday()], d.day, MONTH_EN[m_idx], d.year),
        'en_short': '%d %s' % (d.day, MONTH_EN_SHORT[m_idx]),     # 14 Dec
        'es_long': '%s %d de %s de %d' % (WEEKDAY_ES[d.weekday()], d.day,
                                          MONTH_ES[m_idx], d.year),
        'es_day': '%d de %s' % (d.day, MONTH_ES[m_idx]),
        'src_short': '%d %s' % (d.day, MONTH_EN_SHORT[m_idx]),       # 14 Dec
        'src_short_es': '%d %s' % (d.day, MONTH_ES_SHORT[m_idx]),    # 14 dic
        'cjk_day': '%d月%d日' % (d.month, d.day),                  # 12月14日
        'cjk_date': '%d年%d月%d日' % (d.year, d.month, d.day),
        'mon_day': '%d/%d' % (d.month, d.day),                    # 12/14
        'rss': '%s, %02d %s %d %s:00 +0900' % (WEEKDAY_EN_SHORT[d.weekday()], d.day,
                                               MONTH_EN_SHORT[m_idx], d.year, when.strftime('%H:%M')),
    }
    return STAMP


set_stamp()
STAMP_DATE = STAMP['date']
STAMP_TIME = STAMP['time']
RSS_DATE = STAMP['rss']

WX_ATTR = ('Forecast: Apple Weather — '
           '<a href="https://developer.apple.com/weatherkit/data-source-attribution/" '
           'rel="noopener">data sources</a>')

# ---------------------------------------------------------------- link helpers
def L(lang, kind):
    """One internal URL per language, following the site's existing path system."""
    if kind == 'dayroute':
        return {'en': '/tools/day-route/', 'ja': '/tools/day-route/?lang=ja',
                'tw': '/tools/day-route/?lang=tw', 'cn': '/tools/day-route/?lang=cn',
                'es': '/tools/day-route/?lang=es'}[lang]
    if kind == 'transit':
        return {'en': '/tools/seoul-transit-map/', 'ja': '/tools/seoul-transit-map/?lang=ja',
                'tw': '/tools/seoul-transit-map/?lang=tw', 'cn': '/tools/seoul-transit-map/?lang=cn',
                'es': '/tools/seoul-transit-map/?lang=es'}[lang]
    if kind == 'calc':
        return {'en': '/tools/subway-cost-calc/', 'ja': '/tools/subway-cost-calc/?lang=ja',
                'tw': '/tools/subway-cost-calc/?lang=tw', 'cn': '/tools/subway-cost-calc/?lang=cn',
                'es': '/tools/subway-cost-calc/?lang=es'}[lang]
    if kind == 'rain':
        return {'en': '/near/seoul/rainy-day/', 'ja': '/ja/near/seoul/rainy-day/',
                'tw': '/tw/near/seoul/rainy-day/', 'cn': '/cn/near/seoul/rainy-day/',
                'es': '/es/near/seoul/rainy-day/'}[lang]
    if kind == 'night':
        return {'en': '/near/seoul/night/', 'ja': '/ja/near/seoul/night/',
                'tw': '/tw/near/seoul/night/', 'cn': '/cn/near/seoul/night/',
                'es': '/es/near/seoul/night/'}[lang]
    if kind == 'nearby':
        return {'en': '/hub/nearby/', 'ja': '/hub/nearby/ja/', 'tw': '/hub/nearby/tw/',
                'cn': '/hub/nearby/cn/', 'es': '/hub/nearby/es/'}[lang]
    if kind == 'home':
        return {'en': '/en/', 'ja': '/ja/', 'tw': '/tw/', 'cn': '/cn/', 'es': '/es/'}[lang]
    raise KeyError(kind)


HREFLANG = [
    ('en', BASE + '/en/alerts/'),
    ('ja', BASE + '/ja/alerts/'),
    ('zh-Hant', BASE + '/tw/alerts/'),
    ('zh-Hans', CN_HOST + '/alerts/'),
    ('es', BASE + '/es/alerts/'),
    ('x-default', BASE + '/en/alerts/'),
]

# Two city releases on 10 December and the festival's own programme page: the
# late-night plan and the light festival are both 서울시 announcements, so the city's
# own media hub is the primary source and the festival site settles the hours.
SRC = {
    'seoul_light': 'https://mediahub.seoul.go.kr/archives/2020319',
    'seoul_night': 'https://mediahub.seoul.go.kr/archives/2020321',
    'festival': 'https://english.seoul.go.kr/2026-seoul-winter-festival/',
    'festival_prog': 'https://winterfestival.co.kr/en/program-festivals',
}

# ------------------------------------------------------------------- the copy
# Each page is written in its own language. No Korean text on a non-Korean page
# (the build fails on Hangul), which is why place and line names are given in the
# language of the page only.
#
# Re-stamped at 06:30 KST on 12 December 2026 for the day after the opening: the
# rail strike is off and stays off, and what changes a trip today is the light
# festival that has lit Gwanghwamun Square every night since 11 December, plus the
# city's year-end late-night plan, whose taxi stands run on 11, 17, 18 and 24
# December. The strike keeps one row in the status box and one question in the FAQ
# so a reader who came for it is not left without an answer.
PAGES = {}

PAGES['en'] = {
    'path': 'en/alerts/index.html', 'lang_attr': 'en', 'locale': 'en_US',
    'title': 'Jagalchi market shut today; Darangswi Oreum reopens tomorrow',
    'desc': (
    "Busan's Jagalchi market is shut today (15 Dec) and reopens 16 Dec at 05:00; "
    "Jeju's Darangswi Oreum opens tomorrow. Seoul: 8 °C, drizzle, rain Wednesday."
    ),
    'kicker': 'Korea Travel Bible · travel alerts',
    'h1': (
    'Seoul, {en_day}: the Busan fish market is shut, and the Jeju oreum opens '
    'tomorrow'
    ),
    'sub': (
    'Checked {en_long}, {time} KST. Two dated things decide a trip today. In Busan '
    'the Jagalchi fish market — the 1F seafood hall and the 2F sashimi centre — is '
    'closed for its regular day off, which falls on the 1st, 3rd and 5th Tuesday of '
    'the month, and reopens at 05:00 on Wednesday 16 December; the next closure is '
    '29 December, and the shops in the streets around the building keep their own '
    'hours. On Jeju, today is the last day of the autumn forest-fire watch: '
    'Darangswi Oreum has been closed to walkers since 1 November and opens again '
    'tomorrow, 16 December — confirm on Visit Jeju or with the Jeju tourist line '
    '(064-740-6000) before the drive out east. Seoul is grey and mild: 8 °C by '
    'afternoon, 3 °C at dawn, 5–6 °C through the evening, drizzle at times, and the '
    'first real rain comes on Wednesday (89%) and Thursday (91%). Sunset is 17:14, '
    'so the Gwanghwamun lights come on against a dark sky as usual.'
    ),
    'badge': 'TODAY — JAGALCHI SHUT · OREUM OPENS 16 DEC',
    'calm': True,
    'status_b': (
    'Two places are closed today, and both are open again tomorrow: Jagalchi market '
    'in Busan is shut for its regular day off and reopens at 05:00 on 16 December, '
    'and Darangswi Oreum on Jeju is on the last day of the autumn fire-watch '
    'restriction and opens on the 16th too. Everything the winter plan carries is on '
    'schedule — the Gwanghwamun lights and market every night to 10 January, the '
    'Seoul Plaza rink from 18 December, the late buses to 01:00 from 17 December. '
    'The line 1 accident at Banghak on 14 December is over: trains have run normally '
    'since 21:11 that night.'
    ),
    'status_rows': [
        (
            'Jagalchi, today',
            (
            'Shut all day — the 1F seafood hall and the 2F sashimi centre close on '
            'the 1st, 3rd and 5th Tuesday; back at 05:00 on 16 Dec, next closure 29 '
            'Dec'
            )
        ),
        (
            'Darangswi Oreum',
            (
            'Shut to walkers today, the last day of the autumn fire-watch period (1 '
            'Nov – 15 Dec); open again from 16 Dec'
            )
        ),
        (
            'Seoul today',
            (
            'Cloudy, 8 °C at its warmest and 3 °C at dawn, 5–6 °C in the evening, '
            'drizzle at times (35%); real rain on Wednesday (89%)'
            )
        ),
        (
            'Line 1',
            (
            'Back to normal since 21:11 on 14 Dec — the seven stations between '
            'Changdong and Uijeongbu all call again'
            )
        ),
        (
            '17 Dec Asiana',
            (
            'In two days OZ flight numbers become KE. Family mileage pooling and '
            'missing-mileage claims close 16 Dec 18:00, Star Alliance ends 23:59, '
            'and award tickets, upgrades, Cash & Miles and Asiana e-coupons freeze '
            '17 Dec 00:00 → 18 Dec 14:00 (38 hours).'
            )
        ),
        (
            '17 Dec Incheon T2',
            (
            'Jin Air check-in moves from row E to row J, and self bag drop from F to '
            'L.'
            )
        ),
        (
            '18 Dec Ice rink',
            (
            'Seoul Plaza opens at 10:00 on Friday 18 December, ₩1,000 with skates '
            'and helmet, and runs to 9 February.'
            )
        ),
        (
            '31 Dec Airport taxi',
            (
            '30% off app-booked rides from seven airports to 31 December: k.ride or '
            'GoHanpass, the code on the sign at the Ride App Pickup spot. Coupons '
            'can run out early.'
            )
        ),
        (
            'K-ETA',
            (
            'The temporary exemption now runs to 31 December 2027 (Justice Ministry, '
            '23 November). Entering without one still means an e-Arrival card in the '
            'three days before you land.'
            )
        ),
        ('Lights', '11 Dec – 10 Jan, every night 18:00–23:00, free'),
        (
            'Media facade',
            (
            'on the gate, every 30 min from 18:00, 10 shows, last 22:30 — to 3 Jan '
            'only'
            )
        ),
        ('Market', 'south side of the square, to 22:00 (Fri–Sat 22:30), to 10 Jan'),
        ('Free entry', 'no ticket, no booking, no app — the square is open to anyone'),
        (
            'Taxi stands',
            (
            '23:30–01:00 at Seoul Station, Yongsan, Gangnam, Suseo — 17, 18 and 24 '
            'Dec'
            )
        ),
        ('Last bus', '01:00 on 87 routes from 17 Dec — not Sundays or public holidays'),
        (
            'Rest of the network',
            'normal — the 10 Dec rail strike is still off, the union votes 21–23 Dec'
        ),
    ],
    'go_h': 'The two places today, and the days around them',
    'go_lead': (
    'Neither is in Seoul, and both are open again tomorrow. Everything else on the '
    'winter calendar runs as planned.'
    ),
    'go': [
        (
            'Jagalchi, Busan',
            (
            "The market building's 1F seafood hall and 2F sashimi centre close on "
            'the 1st, 3rd and 5th Tuesday of every month, and 15 December is the '
            'third. You can still eat: the streets around the building and the '
            'outdoor stalls keep their own hours, and most restaurants outside the '
            'market open. The market itself is back at 05:00 on the 16th, and the '
            'next closure is 29 December. Nampo station (line 1), exit 10, is about '
            '7 minutes on foot.'
            )
        ),
        (
            'Darangswi Oreum, Jeju',
            (
            'The crater above Sehwa-ri has been closed to walkers through the autumn '
            'fire-watch period (1 November – 15 December), which ends today. From 16 '
            'December the trail is open again — 40 minutes round the rim, with '
            'Hallasan and the east-coast oreums in view. Go early: the car park at '
            'the foot is small and weekends fill it by 09:00. Bus 711 reaches '
            'Sehwa-ri, then 20 minutes on foot.'
            )
        ),
        (
            'If you are in Seoul today',
            (
            'The square is unaffected: lights 18:00–23:00, market 17:30–22:00, the '
            'City Hall observatory open to 21:00 on a Tuesday. The drizzle is light '
            '— an umbrella for the afternoon, a warm layer for 5–6 °C after dark.'
            )
        ),
        (
            'Tomorrow, 16 December',
            (
            'Both places are open again, but Wednesday is the wet day (rain, 89%): a '
            'palace hall, a market, the observatory or a museum reads better than an '
            'oreum or a rooftop.'
            )
        ),
        (
            'From 17 December',
            (
            "The city's late-night plan starts — last bus 01:00 on 87 routes, 168 "
            'owl buses, temporary taxi stands on 17, 18 and 24 December — and Asiana '
            'becomes Korean Air the same day, so award tickets and upgrades freeze '
            'from 00:00 on the 17th to 14:00 on the 18th.'
            )
        ),
        (
            'The 14 December line 1 accident',
            (
            'Finished. The overhead line between Banghak and Changdong was repaired '
            'and trains ran again from 21:11 that night; nothing on this page asks '
            'you to avoid the line.'
            )
        ),
        (
            'Where to check',
            (
            "the operator's own page before you set out — Busan's market site for "
            'Jagalchi and Visit Jeju for the oreum, both linked under Check it '
            'yourself.'
            )
        ),
    ],
    'tl_h': 'The lights and the market, hour by hour',
    'tl': [
        ('17:14', 'Sunset. The market and the shop windows already light the square; the gate '
                  'lights at 18:00.'),
        ('17:30', 'The Gwanghwamun Market opens on the south side: the giant Christmas tree, '
                  'crafts and food. On Friday and Saturday it runs to 22:30.'),
        ('18:00', 'The lights come on: the first media-facade show on the gate, and the light '
                  'sculptures switch on.'),
        ('18:00–22:30', 'A show every 30 minutes, ten a night, the last starting 22:30. The '
                        'facade runs only to 3 January.'),
        ('21:00–22:00', 'The City Hall sky observatory, 8th and 9th floor: free, no booking, open '
                        'to 22:00 on Friday and Saturday, lift beside the robot cafe on the '
                        'ground floor.'),
        ('22:30', 'The last show starts and the market closes (Friday, Saturday).'),
        ('23:00', 'Lights off. The metro is still running; last trains are around midnight.'),
        ('23:30–01:00', 'Temporary taxi stands at Seoul Station, Yongsan, Gangnam and Suseo, with '
                        'staff on the spot — on 17, 18 and 24 December only.'),
        ('00:00–02:00', 'Owl buses (N routes, Tuesday to Saturday) run all night; from 17 December '
                        '28 more of them, in the 01:00–02:00 hour.'),
        ('17–31 Dec', 'Last city bus to 01:00 on 87 routes through 11 hubs, Sundays and public '
                      'holidays excepted.'),
    ],
    'aff_h': 'What is on, and where',
    'aff_lead': 'One festival, seven venues, 11 December to 31 January. These five are within a '
                '20-minute walk of the square.',
    'aff': [
        ('Seoul Light Gwanghwamun', 'Gwanghwamun gate and the north side of the square, 11 Dec – '
                                    '10 Jan, 18:00–23:00. Six media-facade works made for the '
                                    'gate\'s own roof and doors by Korean and international '
                                    'artists, plus a light sculpture exhibition. The theme is '
                                    '"Yunseul, the surface of time" — light on water.'),
        ('Gwanghwamun Market', 'The south side of the square and the Sejongno park strip, 11 Dec – '
                               '10 Jan, 17:30–22:00, to 22:30 on Friday and Saturday. A Santa '
                               'village round a giant Christmas tree: handmade crafts from small '
                               'makers, seasonal food, photo zones.'),
        ('City Hall sky observatory', '8th and 9th floor of City Hall, free and no booking: to '
                                      '21:00 Monday–Thursday, to 22:00 Friday–Saturday, and open '
                                      'on Sundays 10:00–21:00 until 9 February. The lights seen '
                                      'from above.'),
        ('Seoul Lantern Festival', 'Cheonggyecheon stream, 11 Dec – 31 Jan, 18:00–23:00, free. '
                                   'Hanji paper lanterns and light sculptures along the water, a '
                                   '10-minute walk east of the square.'),
        ('Seoul Plaza ice rink', 'Seoul Plaza, 18 December to 9 February, ₩1,000 with '
                                 'skates and helmet; 10:00–21:30 Sunday–Thursday, to 00:30 '
                                 'Friday–Saturday. It opens on Friday, a week after the lights.'),
    ],
    'ok_h': 'Getting home after 23:00',
    'ok': [
        ('Taxi stands', 'Seoul Station, Yongsan, Gangnam and Suseo stations, 23:30–01:00 on '
                        '17, 18 and 24 December. City and taxi staff keep the queue '
                                'moving, and the stands run in rain or snow.'),
        ('More taxis', 'The city adds 1,000 taxis for the year-end nights and lifts the Thursday '
                       'and Friday hourly average between 22:00 and 02:00 from 23,200 in November '
                       'to 24,200.'),
        ('Last bus 01:00', '87 city bus routes through 11 hubs — Hongdae, Gangnam Station, Jongno '
                           '2-ga, Yeongdeungpo, Sinchon, Yeoksam, Yeouido, Konkuk University '
                           'Station, Seoul Station, Myeongdong and Guro Station — from 17 to 31 '
                           'December. No extension on Sundays or public holidays.'),
        ('Owl buses', '14 night routes go from 140 buses a night to 168 on 17 December, Tuesday to '
                      'Saturday. The extra 28 run in the 01:00–02:00 hour, after the last normal '
                      'bus.'),
        ('Pay the meter', 'The city is cracking down on overcharging, refusals and roof lights '
                          'switched off to pick passengers, 15:00–01:00 through 26 December in 17 '
                          'spots across Myeongdong, Hongdae and Gangnam, Sundays excepted. Ask '
                          'for the receipt; 120, the city call centre, takes a report in English.'),
    ],
    'city_h': 'Before you go',
    'city_lead': 'Four things worth knowing about the square itself.',
    'city': [
        (
            'It is free',
            (
            'No ticket and no booking for the lights or the market. The ice rink is '
            'the only thing that costs money, ₩1,000 from 18 December.'
            )
        ),
        (
            'How to get there',
            (
            'Gwanghwamun Station (line 5): exit 9 comes up at the square and exit 7 '
            'at its south end, and the Haechi Madang passage runs under the road, '
            'which matters on a cold night. Gwanghwamun (line 3) and City Hall '
            '(lines 1 and 2) are one stop away. The 109 verified places around it '
            'are on one map.'
            )
        ),
        (
            'How busy',
            (
            'Weekend evenings are the busiest; weeknights after 20:00 are calmer. '
            'Seoul publishes live crowd levels for Gwanghwamun and Deoksugung on its '
            'data portal.'
            )
        ),
        (
            'What to wear',
            (
            '5–6 °C through the evening, dry after the afternoon drizzle. The square '
            'is open sky and the wind comes down Sejong-daero: a warm layer, gloves, '
            'and shoes for standing.'
            )
        ),
    ],
    'wx_h': 'Seoul today: grey, 8 °C, drizzle',
    'wx_b': (
    'Cloudy all day: 8 °C at the warmest around 15:00, 3 °C before dawn, 5–6 °C '
    'through the evening, with drizzle at times in the afternoon — a 35% chance for '
    'the day and no downpour. Wednesday is the wet one (rain, 89%) and Thursday too '
    '(91%); then it clears and turns cold, 3 °C on Friday and 1 °C on Saturday. '
    'Sunset 17:14, sunrise 07:39, so the lights still come on against a dark sky.'
    ),
    'act_h': 'Three cases — how they stand now',
    'act': [
        (
            'In Seoul today',
            (
            'Nothing on the square changed. Lights 18:00–23:00, market 17:30–22:00, '
            'observatory to 21:00. Line 5 to Gwanghwamun; an umbrella for the '
            'afternoon drizzle and a warm layer for the evening.'
            )
        ),
        (
            'Busan, the market today',
            (
            'Skip the 1F hall and the 2F sashimi centre — closed. The streets around '
            'the building, the outdoor stalls and the restaurants outside the market '
            "are the day's option; the market is back at 05:00 tomorrow, and 29 "
            'December is the next closure.'
            )
        ),
        (
            'Jeju, the oreum tomorrow',
            (
            'From 16 December the trail is open. Go before 09:00, take water and a '
            'windproof layer — the rim is exposed — and check Visit Jeju the morning '
            'you go, because a dry spell can extend a local closure.'
            )
        ),
    ],
    'free_h': 'Free ways to plan the night',
    'free_lead': 'No account, no payment, nothing to install.',
    'free': [
        ("Tonight's route, stop by stop", L('en', 'dayroute')),
        ('The subway map with fares', L('en', 'transit')),
        ('Airport to your hotel: time and fare', L('en', 'calc')),
        ('Where Seoul stays open at night', L('en', 'night')),
        ('What is open near you now — 109 verified places', L('en', 'nearby')),
    ],
    'chk_h': 'Check it yourself',
    'chk': [
        (
            'Jagalchi market',
            'https://www.bisco.or.kr/jagalchimarket/',
            "Busan's own market site: the floors, the hours and the closure day."
        ),
        (
            'Visit Jeju — Darangswi Oreum',
            'https://www.visitjeju.net/',
            'the oreum listing and the current entry notices.'
        ),
        (
            'Korea Forest Service',
            'https://www.forest.go.kr/',
            (
            'the fire-watch period and the closed-trail map, from the service that '
            'sets it.'
            )
        ),
        (
            'Seoul Winter Festival',
            'https://winterfestival.co.kr/en/',
            "the official programme and each venue's hours."
        ),
        (
            'Seoul Light Gwanghwamun',
            'https://www.seoullightgwanghwamun.com/en',
            "the festival's own site: the works and the show times."
        ),
        (
            'Live crowd levels',
            'https://data.seoul.go.kr/SeoulRtd/map',
            "Seoul's real-time crowd map for Gwanghwamun and Deoksugung."
        ),
        (
            'KORAIL',
            'https://www.korail.com/',
            (
            'the official service notices; the customer centre is 1588-7788, and '
            'station staff speak English.'
            )
        ),
        (
            'TOPIS',
            'https://topis.seoul.go.kr/',
            'bus arrivals, owl-bus routes and traffic, from the city traffic centre.'
        ),
        (
            'Seoul city, in English',
            'https://english.seoul.go.kr/',
            (
            "the city's own announcements; call centre 120 answers in English, "
            'tourist line 1330 runs 24 hours.'
            )
        ),
    ],
    'faq_h': 'Questions we get',
    'faq': [
        (
            'Is Jagalchi market open today?',
            (
            'No. The 1F seafood hall and the 2F sashimi centre close on the 1st, 3rd '
            'and 5th Tuesday of each month, and 15 December is the third Tuesday of '
            'December. It reopens at 05:00 on Wednesday 16 December; the next '
            'closure is 29 December. Shops in the streets around the building keep '
            'their own hours and may well be open.'
            )
        ),
        (
            'Can I walk Darangswi Oreum today?',
            (
            'Not today: the autumn fire-watch entry restriction runs to 15 December, '
            'and the trail opens again on the 16th. The period is set by the Korea '
            'Forest Service each year — 1 November to 15 December in 2026 — and a '
            'province can extend a local closure in dry weather, so check Visit Jeju '
            'or 064-740-6000 before a long drive.'
            )
        ),
        (
            'Do I need a ticket for the lights?',
            (
            'No. Seoul Light Gwanghwamun and the Gwanghwamun Market are free and '
            'need no booking — you walk onto the square. Only the ice rink at Seoul '
            'Plaza charges, ₩1,000, and it opens on 18 December.'
            )
        ),
        (
            'What time should I go?',
            (
            '18:00 for the first facade show, when the gate lights up. Weeknights '
            'after 20:00 are the quietest; Friday and Saturday evenings are the '
            'busiest and the market stays open to 22:30.'
            )
        ),
        (
            'Is the media facade on every night?',
            (
            'Every night from 18:00, every 30 minutes, ten shows with the last '
            'starting 22:30 — but only to 3 January. From 4 to 10 January the light '
            'sculptures and the market carry on without it.'
            )
        ),
        (
            'How do I get home after the lights?',
            (
            'The metro runs to about midnight. After that, a taxi from the temporary '
            'stand — 23:30–01:00 on 17, 18 and 24 December at Seoul Station, '
            'Yongsan, Gangnam and Suseo — or an owl bus, Tuesday to Saturday.'
            )
        ),
        (
            'Are the buses really running to 01:00?',
            (
            'From 17 to 31 December, yes: on the 87 routes that pass 11 hubs, the '
            'last bus reaches the hub stop by 01:00. Not on Sundays or public '
            'holidays — and the extension starts on the 17th, not before.'
            )
        ),
        (
            'Can I pay the taxi with a card?',
            (
            'Almost every Seoul taxi takes a card and the meter is the price. A flat '
            'fare, or more than the meter, is what the city is fining through 26 '
            'December: note the plate and call 120.'
            )
        ),
        (
            'Is it worth going out in this weather?',
            (
            'Yes, for the square: the drizzle is light and stops at times, the '
            'lights run whatever the sky does, and 8 °C in the afternoon is mild for '
            'December. Wednesday is the wet day — the market and the observatory are '
            'the dry options then.'
            )
        ),
        (
            'Is the rail strike still on?',
            (
            'No. The strike set for 10 December was called off at 23:55 on 9 '
            'December and every train has run to its normal timetable since; the '
            'line 1 accident north of Changdong on 14 December was repaired the same '
            'night. Union members vote on the deal from 21 to 23 December, so a new '
            'notice is possible; this page would carry it.'
            )
        ),
        (
            'Do I need a K-ETA to enter Korea?',
            (
            'Not from the countries covered by the temporary exemption — and that '
            'exemption now runs to 31 December 2027, extended by the Justice '
            'Ministry on 23 November. If you enter without a K-ETA, file an '
            'e-Arrival card in the three days before you land; a valid K-ETA '
            'replaces it.'
            )
        ),
        (
            'What if it rains or snows?',
            (
            'The lights stay on, and the city runs the taxi stands in rain and snow '
            'too. The market is outdoors; the arcades along Cheonggyecheon and the '
            'City Hall observatory are the dry options.'
            )
        ),
    ],
    'src_h': 'Where this comes from',
    'src': [
        (
            '15 Dec',
            'Busan Facilities Corporation — Jagalchi market',
            'https://www.bisco.or.kr/jagalchimarket/sub/sub02/sub02_1/',
            (
            'the 1F seafood hall and the 2F sashimi centre close on the 1st, 3rd and '
            '5th Tuesday of every month; the market runs 05:00–22:00'
            )
        ),
        (
            '15 Dec',
            'Visit Busan',
            'https://www.visitbusan.net/index.busan?lang_cd=en&menuCd=DOM_000000201003001000&uc_seq=412',
            (
            'closed every 1st, 3rd and 5th Tuesday, 05:00–22:00; the address (52 '
            'Jagalchihaean-ro) and the phone number 051-245-2594'
            )
        ),
        (
            '15 Dec',
            'Visit Jeju',
            'https://www.visitjeju.net/',
            (
            'Darangswi Oreum and the oreum entry notices; the trail reopens on 16 '
            'December'
            )
        ),
        (
            '22 Oct',
            'Korea Forest Service, notice 2026-418',
            'https://www.forest.go.kr/',
            (
            'the 2026 autumn fire-watch period set for 1 November – 15 December (45 '
            'days), with entry bans on closed trails'
            )
        ),
        (
            '10 Dec, 16:44',
            'Seoul City — naesohnan',
            'https://mediahub.seoul.go.kr/archives/2020319',
            (
            'Seoul Light Gwanghwamun 11 Dec – 10 Jan, 18:00–23:00; facade every 30 '
            'minutes from 18:00, ten shows, last at 22:30, to 3 Jan; City Hall '
            'observatory night hours 11 Dec – 9 Feb, Sundays included'
            )
        ),
        (
            '10 Dec, 16:08',
            'Seoul City — naesohnan',
            'https://mediahub.seoul.go.kr/archives/2020321',
            (
            'the year-end late-night plan: 1,000 extra taxis, temporary stands at '
            'four stations 23:30–01:00 on 11, 17, 18 and 24 Dec, 87 bus routes to '
            '01:00 on 17–31 Dec, owl buses 140 to 168, the overcharge crackdown 7–26 '
            'Dec'
            )
        ),
        (
            '10 Dec',
            'Seoul Winter Festival',
            'https://english.seoul.go.kr/2026-seoul-winter-festival/',
            (
            'the seven venues and their dates; Gwanghwamun Market 17:30–22:00, to '
            '22:30 Friday and Saturday'
            )
        ),
        (
            '10 Dec',
            'Seoul Winter Festival — programmes',
            'https://winterfestival.co.kr/en/program-festivals',
            (
            "each venue's official hours (18:00–23:00 for the lights) and the ice "
            "rink's ₩1,000 admission"
            )
        ),
        (
            '{src_short}, {time}',
            'Apple Weather',
            'https://developer.apple.com/weatherkit/data-source-attribution/',
            (
            'the Seoul forecast for today: cloud, 8 °C high and 3 °C low, drizzle at '
            'times, rain on Wednesday'
            )
        ),
        (
            '23 Nov',
            'K-ETA portal — Ministry of Justice',
            'https://www.k-eta.go.kr/portal/board/viewboarddetail.do?bbsSn=332884&locale=en',
            (
            'the temporary K-ETA exemption extended to 31 December 2027, and the '
            'e-Arrival card for travellers who enter without one'
            )
        ),
        (
            '5 Nov',
            'Korea Tourism Organization',
            'https://english.visitkorea.or.kr/',
            (
            '30% off app-booked airport taxi rides, 5 November – 31 December 2026, '
            'k.ride or GoHanpass, code on the sign at the seven Ride App Pickup spots'
            )
        ),
    ],
    'foot': ('Korea Travel Bible · free, no account, and no affiliate links on this page. '
             'If the city or the organiser says otherwise, they are right.'),
}

PAGES['ja'] = {
    'path': 'ja/alerts/index.html', 'lang_attr': 'ja', 'locale': 'ja_JP',
    'title': 'チャガルチ市場 休み、ダランシオルム明日再開',
    'desc': '釜山のチャガルチ市場は本日12月15日が定休日、16日05:00に再開します。済州のダランシオルムは入山規制の最終日で、明日から歩けます。ソウルは8℃・小雨、水曜は雨。',
    'kicker': 'Korea Travel Bible · 韓国交通アラート',
    'h1': '{cjk_day}ソウル：釜山の市場は休み、済州のオルムは明日再開',
    'sub': (
    '{cjk_date} '
    '{time}（韓国時間）確認。今日の予定を決める日付の話が二つあります。釜山のチャガルチ市場は、1階の水産市場と2階の刺身センターが毎月第1・第3・第5火曜日の定休日にあたり、本日12月15日は終日休みです。12月16日（水）05:00に再開し、次の休みは12月29日。建物の外の通りや屋台はそれぞれの時間で開いている場合があります。済州では今日が秋の山火事注意期間の最終日で、ダランシオルムは11月1日から入山が規制され、明日12月16日から歩けます（出発前にビジット済州か済州観光情報センター064-740-6000で確認を）。ソウルは曇り、日中8℃・明け方3℃、夜は5〜6℃で時々小雨。本格的な雨は水曜（89%）と木曜（91%）です。日の入りは17:14、光化門のライトは今日も暗くなってから点きます。'
    ),
    'badge': '本日 — チャガルチ休み／オルムは16日再開',
    'calm': True,
    'status_b': (
    '今日休みの場所が二つ、どちらも明日には開きます。釜山のチャガルチ市場は定休日で12月16日05:00に再開、済州のダランシオルムは秋の山火事注意期間の最終日で16日から入れます。冬の予定はすべて予定どおりです '
    '— '
    '光化門のライトとマーケットは1月10日まで毎晩、ソウル広場のスケートリンクは12月18日から、最終バスの01:00延長は12月17日から。12月14日の1号線放鶴の事故は終わり、その夜21:11から平常運転です。'
    ),
    'status_rows': [
        ('チャガルチ（本日）', '終日休み — 1階の水産市場と2階の刺身センターが第1・第3・第5火曜日の定休日。16日05:00に再開、次の休みは29日'),
        ('済州オルム', '本日は入山不可。秋の山火事注意期間（11/1〜12/15）の最終日で、16日から歩けます'),
        ('ソウルの天気', '曇り、最高8℃・明け方3℃、夜は5〜6℃、時々小雨（降水確率35%）。本格的な雨は水曜（89%）'),
        ('1号線', '12/14の21:11から平常運転。倉洞〜議政府の7駅すべてにまた停車します'),
        (
            '12/17 アシアナ',
            (
            '便名がOZ→KEに。家族のマイル合算と未加算マイルは12/16 '
            '18:00、スターアライアンス会籍は23:59で終了。特典航空券・アップグレード・キャッシュ&マイルズ・電子優待券は12/17 '
            '00:00〜12/18 14:00の38時間停止。'
            )
        ),
        ('12/17 仁川T2', 'チェジュ航空のチェックインがE列→J列、セルフバゲッジドロップがF→Lへ。'),
        ('12/18 スケート', 'ソウル広場のスケートリンクが12月18日（金）10:00開幕、₩1,000（スケート靴・ヘルメット込み）で2/9まで。'),
        (
            '12/31 空港タクシー',
            (
            '空港7か所でアプリ配車のタクシーが30%引き、12月31日まで。k.rideまたはGoHanpassで、コードは「Ride App '
            'Pickup」の案内板に。クーポンは早期終了あり。'
            )
        ),
        (
            'K-ETA',
            (
            'K-ETAの一時免除は2027年12月31日まで延長されました（法務部、11月23日）。免除対象で入国する場合は到着前3日以内にe-Arrival '
            'Cardを提出してください。'
            )
        ),
        ('点灯', '12/11〜1/10 毎晩18:00〜23:00、無料'),
        ('メディアファサード', '光化門に30分間隔・18:00から1日10回、最終22:30 — 1/3まで'),
        ('マーケット', '広場の南側、22:00まで（金・土は22:30）、1/10まで'),
        ('入場料', 'チケットも予約もアプリも不要 — 広場は誰でも歩けます'),
        ('タクシー乗り場', '23:30〜01:00、ソウル駅・龍山・江南・水西 — 12/17・18・24のみ'),
        ('最終バス', '12/17から87路線が01:00まで — 日曜・祝日は除く'),
        ('その他の路線', '平常 — 12/10の鉄道ストは中止のまま、組合投票は12/21〜23'),
    ],
    'go_h': '今日の2か所と、前後の日',
    'go_lead': 'どちらもソウルの外で、明日には開きます。冬の予定はほかすべて予定どおりです。',
    'go': [
        (
            'チャガルチ（釜山）',
            '市場の建物は1階の水産市場と2階の刺身センターが毎月第1・第3・第5火曜日に休み、12月15日は第3火曜日です。食事は可能です。建物の周りの通りと屋台はそれぞれの営業時間で開き、市場の外の食堂はほとんど開いています。市場そのものは16日05:00に戻り、次の休みは12月29日。南浦駅（1号線）10番出口から徒歩約7分です。'
        ),
        (
            'ダランシオルム（済州）',
            '細花里の上の噴火口は秋の山火事注意期間（11月1日〜12月15日）に立入りが規制され、今日が最終日です。12月16日から遊歩道が開きます。火口の縁を40分ほど歩く道で、漢拝山と東海岸のオルムが見えます。早めに。麓の駐車場は狭く、週末は09:00には埋まります。バス711番で細花里、そこから徒歩20分。'
        ),
        (
            '今日ソウルにいるなら',
            '広場は影響なし。ライト18:00〜23:00、マーケット17:30〜22:00、市庁の展望台は火曜日21:00まで。小雨は弱く、午後は傘、日が落ちて5〜6℃なので上着を。'
        ),
        ('明日12月16日', '2か所とも開きますが、水曜は雨の日（89%）。宮殿の建物、市場、展望台、博物館のほうが、オルムや屋上より落ち着きます。'),
        (
            '12月17日から',
            (
            'ソウルの深夜対策が始まります — '
            '87路線の最終バスが01:00、夜猫バス168台、臨時タクシー乗り場は12/17・18・24。同じ日にアシアナが大韓航空になるため、特典航空券とアップグレードは17日00:00〜18日14:00に止まります。'
            )
        ),
        (
            '12月14日の1号線事故',
            '終わりました。放鶴〜倉洞間の架線が復旧し、その夜21:11から運転しています。このページで1号線を避ける必要はありません。'
        ),
        ('確認先', '出発前に運営者のページを — チャガルチは市場公式サイト、オルムはビジット済州。どちらも下の「自分で確認する」にあります。'),
    ],
    'tl_h': 'ライトとマーケットの時間割',
    'tl': [
        ('17:14', '日の入り。広場はマーケットと店の明かりで色づき、光化門は18:00に点灯します。'),
        ('17:30', '光化門マーケットが南側で開場。巨大なクリスマスツリー、手づくり雑貨、フード。'
                  '金・土は22:30まで。'),
        ('18:00', '光化門ライトが点灯。門の最初のメディアファサード上映と、光の彫刻の点灯。'),
        ('18:00〜22:30', '30分ごとに上映、1日10回、最終回は22:30開始。この上映は1/3までの限定です。'),
        ('21:00〜22:00', '市庁舎のハヌル展望台（8〜9階）は金・土22:00まで。無料・予約不要、1階の'
                         'ロボットカフェ横の専用エレベーターで。'),
        ('22:30', '最終上映が始まり、マーケットは閉場（金・土）。'),
        ('23:00', '消灯。地下鉄はまだ動いており、終電は0時前後です。'),
        ('23:30〜01:00', 'ソウル駅・龍山駅・江南駅・水西駅に臨時タクシー乗り場。係員が列を整えます。'
                         '実施は12/17・18・24の3日です（開幕夜の12/11は終了）。'),
        ('00:00〜02:00', '夜猫バス（N路線、火〜土）が終夜運行。12/17からは28台増え、01:00〜02:00台に'
                         '集中します。'),
        ('12/17〜31', '11か所を通る87路線の最終バスが01:00まで（日曜・祝日を除く）。'),
    ],
    'aff_h': '何が、どこで',
    'aff_lead': 'ひとつの祭典、7つの会場、12月11日〜1月31日。そのうち5か所は広場から徒歩20分圏内です。',
    'aff': [
        ('ソウルライト光化門', '光化門と広場の北側、12/11〜1/10、18:00〜23:00。門の屋根や扉の形に'
                               '合わせて国内・海外の作家が制作したメディアファサード6作品と、光の彫刻展。'
                               'テーマは「ユンスル：時間の水面」— 水に映る光。'),
        ('光化門マーケット', '広場の南側と世宗路公園の一帯、12/11〜1/10、17:30〜22:00（金・土は22:30'
                             'まで）。巨大ツリーを囲むサンタの村。小規模事業者の手づくり雑貨、季節の'
                             'フード、フォトゾーン。'),
        ('市庁舎ハヌル展望台', '市庁舎8〜9階、無料・予約不要。月〜木は21:00まで、金・土は22:00まで、'
                               '日曜も10:00〜21:00に開館（2/9まで）。光の祭典を上から見下ろせます。'),
        ('ソウルランタン祭り', '清渓川、12/11〜1/31、18:00〜23:00、無料。韓紙のランタンと光の彫刻が'
                               '川沿いに並びます。広場から東へ徒歩10分。'),
        ('ソウル広場スケートリンク', 'ソウル広場、12/18〜2/9、₩1,000（スケート靴・ヘルメット込み）。'
                                     '日〜木10:00〜21:30、金・土は翌0:30まで。光の祭典から1週間後の'
                                     '金曜に開幕します。'),
    ],
    'ok_h': '23時以降の帰り方',
    'ok': [
        ('タクシー乗り場', 'ソウル駅・龍山駅・江南駅・水西駅で、12/17・18・24の23:30〜'
                                 '01:00。市とタクシー業界の係員が列を整えます。雨や雪でも支障のない範囲で'
                                 '運営します。'),
        ('タクシーを増車', '年末の夜に向けて1,000台を追加。木・金の22:00〜02:00は1時間あたり平均'
                           '2万3,200台（11月）から2万4,200台へ増やす計画です。'),
        ('最終バス01:00', '11か所（弘大入口・江南駅・鍾路2街・永登浦・新村・駅三・汝矣島・建大入口・'
                          'ソウル駅・明洞・九老駅）を通る87路線が12/17〜31に延長。日曜・祝日は延長なし、'
                          '平常の最終時刻です。'),
        ('夜猫バス', '深夜バス14路線が12/17から1晩140台→168台（火〜土）。増えた28台は01:00〜02:00台に'
                     '集中投入され、通常バスの最終後に動きます。'),
        ('メーターどおりに', 'ソウル市は12/7〜26、明洞・弘大・江南など6区間17か所で15:00〜01:00'
                             '（日曜を除く）取り締まり。外国人にメーターと違う金額を請求する行為も重点'
                             '対象です。領収書をもらい、困ったら120（英語可）へ。'),
    ],
    'city_h': '出かける前に',
    'city_lead': '広場そのものについて知っておきたい4点。',
    'city': [
        ('無料です', '光の祭典もマーケットもチケット・予約不要。有料なのは12/18からのソウル広場スケートリンク₩1,000だけです。'),
        (
            '行き方',
            (
            '5号線 光化門駅は9番出口が広場、7番出口が広場の南端。駅のヘチマダン連絡通路は道の下を通るので寒い夜は便利です。3号線 景福宮駅、1・2号線 '
            '市庁駅もそれぞれ1駅。近くの検証済み109か所は一枚の地図に。'
            )
        ),
        ('混雑', '週末の夜が最も混みます。平日20:00以降は落ち着きます。ソウル市は光化門・徳寿宮のリアルタイム混雑度をデータポータルで公開しています。'),
        ('服装', '夜は5〜6℃、午後の小雨のあとは乾きます。広場は屋根がなく世宗大路の風が吹き抜けます。暖かい上着、手袋、立ち歩き用の靴を。'),
    ],
    'wx_h': '今日のソウル：くもり、8℃、小雨',
    'wx_b': '一日くもり。15:00ごろに8℃まで上がり、明け方は3℃、夜は5〜6℃。午後は時々小雨で、降水確率は一日35%、強い降りはありません。水曜は雨（89%）、木曜も雨（91%）。その後は晴れて冷え、金曜3℃、土曜1℃。日の入り17:14、日の出07:39なので、ライトは今日も暗い空に点きます。',
    'act_h': '3つの場合 — いまの状況',
    'act': [
        (
            '今日ソウルにいる',
            '広場はいつもどおり。ライト18:00〜23:00、マーケット17:30〜22:00、展望台21:00まで。5号線で光化門へ。午後の小雨に傘、夜は上着を。'
        ),
        (
            '今日の釜山、市場',
            '1階の水産市場と2階の刺身センターは休みです。建物の周りの通り、屋台、市場の外の食堂が今日の選択肢。市場は明日05:00に戻り、次の休みは12月29日です。'
        ),
        (
            '明日の済州、オルム',
            '12月16日から遊歩道が開きます。09:00前に上がり、水と防風の上着を。火口の縁は風が出ます。行く日の朝にビジット済州を見てください。乾燥が続くと地域ごとに期間が延びることがあります。'
        ),
    ],
    'free_h': '無料で夜の計画を',
    'free_lead': '登録も支払いもインストールも要りません。',
    'free': [
        ('今夜のルートを駅ごとに組み立てる', L('ja', 'dayroute')),
        ('運賃つき地下鉄路線図', L('ja', 'transit')),
        ('空港からホテルまで：時間と運賃', L('ja', 'calc')),
        ('ソウルで夜も開いている場所', L('ja', 'night')),
        ('いま近くで開いている場所 — 検証済み109か所', L('ja', 'nearby')),
    ],
    'chk_h': '自分で確認する',
    'chk': [
        (
            'チャガルチ市場',
            'https://www.bisco.or.kr/jagalchimarket/',
            '釜山の市場公式サイト。階ごとの店と営業時間、定休日。'
        ),
        ('ビジット済州 — ダランシオルム', 'https://www.visitjeju.net/', 'オルムの案内と現在の入山告知。'),
        ('山林庁', 'https://www.forest.go.kr/', '山火事注意期間と通れない登山道の地図。期間を決める機関の発表。'),
        ('ソウル冬祭り', 'https://winterfestival.co.kr/en/', '公式プログラムと各会場の時間。'),
        (
            'Seoul Light Gwanghwamun',
            'https://www.seoullightgwanghwamun.com/en',
            '祭りの公式サイト。作品と上映時間。'
        ),
        ('混雑状況', 'https://data.seoul.go.kr/SeoulRtd/map', '光化門と徳寿宮のリアルタイム混雑マップ。'),
        ('KORAIL', 'https://www.korail.com/', '公式の運行情報。電話は1588-7788、駅員は英語対応。'),
        ('TOPIS', 'https://topis.seoul.go.kr/', 'バスの到着、夜猫バスの路線、交通情報。市の交通センター。'),
        ('ソウル市（英語）', 'https://english.seoul.go.kr/', '市の発表。電話120は英語対応、観光案内1330は24時間。'),
    ],
    'faq_h': 'よくある質問',
    'faq': [
        (
            'チャガルチ市場は今日開いていますか？',
            'いいえ。1階の水産市場と2階の刺身センターは毎月第1・第3・第5火曜日が休みで、12月15日は第3火曜日です。12月16日（水）05:00に再開し、次の休みは12月29日。建物の周りの通りや個別店舗はそれぞれの営業時間で、開いていることもあります。'
        ),
        (
            '今日ダランシオルムに登れますか？',
            '今日は入れません。秋の山火事注意期間の入山規制が12月15日までで、遊歩道は16日から開きます。期間は毎年、山林庁が定めます（2026年は11月1日〜12月15日）。乾燥が続くと自治体が地域ごとに延ばすことがあるので、遠出の前にビジット済州か064-740-6000で確認してください。'
        ),
        (
            'ライトにチケットは要りますか？',
            (
            '不要です。Seoul Light '
            'Gwanghwamunと光化門マーケットは無料・予約不要で、広場にそのまま入れます。料金がかかるのはソウル広場のスケートリンク（₩1,000）だけで、12月18日に開きます。'
            )
        ),
        (
            '何時に行くのがいい？',
            '18:00の初回上映に合わせて。光化門が点く瞬間です。平日は20:00以降がいちばん空き、金・土の夜は最も混み、マーケットも22:30まで開いています。'
        ),
        (
            'メディアファサードは毎晩やっていますか？',
            '毎晩18:00から30分間隔、1日10回、最終は22:30 — ただし1月3日まで。1月4日〜10日は光の彫刻とマーケットだけが続きます。'
        ),
        (
            'ライトのあと、どう帰りますか？',
            '地下鉄はおおよそ24時まで。それ以降は臨時タクシー乗り場（12/17・18・24の23:30〜01:00、ソウル駅・龍山・江南・水西）か、夜猫バス（火〜土）です。'
        ),
        (
            'バスは本当に01:00まで走りますか？',
            '12月17日〜31日は走ります。11のハブを通る87路線で、最終バスが01:00までにハブに着きます。日曜・祝日は除く。延長は17日からで、それより前はありません。'
        ),
        (
            'タクシーはカードで払えますか？',
            'ソウルのタクシーはほぼすべてカード可で、メーターが運賃です。定額やメーター超過は12月26日まで取り締まりの対象。ナンバーを控えて120番へ。'
        ),
        (
            'この天気でも出かける価値はありますか？',
            '広場ならあります。小雨は弱く、止む時間もあります。ライトは空に関係なく点き、日中の8℃は12月としては穏やかです。雨の本番は水曜。その日は市場と展望台が濡れない選択肢です。'
        ),
        (
            '鉄道ストはまだ続いていますか？',
            'いいえ。12月10日に予定されていたストは12月9日23:55に中止され、以来すべての列車が平常ダイヤです。12月14日の倉洞以北の1号線事故も同じ夜に復旧しました。組合は12月21〜23日に協定案を投票するので、新しい告知が出る可能性はあり、その時はこのページに載せます。'
        ),
        (
            '韓国入国にK-ETAは必要ですか？',
            (
            '一時免除の対象国なら不要です。免除は法務部が11月23日に2027年12月31日まで延長しました。K-ETAなしで入国する場合は、到着前3日以内にe-Arrival '
            'Cardを提出してください。有効なK-ETAがあればこちらが代わりになります。'
            )
        ),
        (
            '雨や雪の日はどうなりますか？',
            'ライトは点いたままで、タクシー乗り場も雨や雪の日に動きます。マーケットは屋外なので、清渓川のアーケードと市庁の展望台が濡れない選択肢です。'
        ),
    ],
    'src_h': '情報の出どころ',
    'src': [
        (
            '12/15',
            '釜山施設公団 — チャガルチ市場',
            'https://www.bisco.or.kr/jagalchimarket/sub/sub02/sub02_1/',
            '1階の水産市場と2階の刺身センターは毎月第1・第3・第5火曜日が定休日。市場の営業は05:00〜22:00'
        ),
        (
            '12/15',
            'ビジット釜山',
            'https://www.visitbusan.net/index.busan?lang_cd=ko&menuCd=DOM_000000201003001000&uc_seq=412',
            '毎月第1・第3・第5火曜日が休み、05:00〜22:00、住所（チャガルチ海岸路52）と電話051-245-2594'
        ),
        (
            '12/15',
            'ビジット済州',
            'https://www.visitjeju.net/',
            'ダランシオルムとオルムの入山案内。遊歩道は12月16日から再開'
        ),
        (
            '10/22',
            '山林庁 告示2026-418号',
            'https://www.forest.go.kr/',
            '2026年秋の山火事注意期間は11月1日〜12月15日（45日）、通れない登山道は入山禁止'
        ),
        (
            '12/10 16:44',
            'ソウル市 — naesohnan',
            'https://mediahub.seoul.go.kr/archives/2020319',
            (
            'Seoul Light Gwanghwamun '
            '12/11〜1/10、18:00〜23:00。ファサードは18:00から30分間隔、1日10回、最終22:30で1/3まで。市庁展望台の夜間開館は12/11〜2/9、日曜も'
            )
        ),
        (
            '12/10 16:08',
            'ソウル市 — naesohnan',
            'https://mediahub.seoul.go.kr/archives/2020321',
            '年末の深夜対策：タクシー1,000台増、臨時乗り場は4駅で23:30〜01:00（12/11・17・18・24）、87路線が17〜31日に01:00まで、夜猫バスは140→168台、不当料金の取り締まりは12/7〜26'
        ),
        (
            '12/10',
            'ソウル冬祭り',
            'https://english.seoul.go.kr/2026-seoul-winter-festival/',
            '7つの会場と日程。光化門マーケットは17:30〜22:00、金・土は22:30まで'
        ),
        (
            '12/10',
            'ソウル冬祭り — プログラム',
            'https://winterfestival.co.kr/en/program-festivals',
            '各会場の公式時間（ライトは18:00〜23:00）とスケートリンクの入場料₩1,000'
        ),
        (
            '{src_short}, {time}',
            'Apple Weather',
            'https://developer.apple.com/weatherkit/data-source-attribution/',
            '今日のソウル予報：くもり、最高8℃・最低3℃、時々小雨、水曜は雨'
        ),
        (
            '11/23',
            'K-ETAポータル — 法務部',
            'https://www.k-eta.go.kr/portal/board/viewboarddetail.do?bbsSn=332884&locale=en',
            'K-ETAの一時免除を2027年12月31日まで延長。K-ETAなしで入国する場合のe-Arrival Card'
        ),
        (
            '11/5',
            '韓国観光公社',
            'https://english.visitkorea.or.kr/',
            (
            'アプリ配車の空港タクシー30%引き、2026年11月5日〜12月31日。k.rideかGoHanpass、コードは7か所の「Ride App '
            'Pickup」の案内板に'
            )
        ),
    ],
    'foot': ('Korea Travel Bible · 無料・登録不要。このページにアフィリエイトリンクはありません。'
             '市や主催者の公式発表と食い違う場合は、公式発表が優先です。'),
}

PAGES['tw'] = {
    'path': 'tw/alerts/index.html', 'lang_attr': 'zh-Hant', 'locale': 'zh_TW',
    'title': '札嘎其市場今休市、達朗希嶽明日重開',
    'desc': '釜山札嘎其市場今（15）日為定休日，16 日 05:00 重開；濟州達朗希嶽今為入山管制最後一日，明日重開。首爾 8°C、時有毛毛雨，週三轉雨。',
    'kicker': 'Korea Travel Bible · 韓國交通提醒',
    'h1': '{cjk_day}首爾：釜山魚市場今休市，濟州岳明日重開',
    'sub': (
    '{cjk_date} {time}（韓國時間）核對。今天影響行程的日期資訊有兩件。釜山札嘎其市場的 1 樓水產市場與 2 樓生魚片中心，每月第 1、3、5 '
    '個星期二為定休日，12 月 15 日正是第三個星期二，全日休市；12 月 16 日（週三）05:00 重開，下次休市為 12 月 29 '
    '日。建築外圍的街邊攤與店家有各自的營業時間，可能照常營業。濟州方面，今天是秋季山火警戒期的最後一天，達朗希嶽自 11 月 1 日起入山管制，明天 12 月 '
    '16 日恢復開放（出發前請以 Visit Jeju 或濟州觀光資訊中心 064-740-6000 確認）。首爾多雲，白天 8°C、清晨 3°C、晚上 '
    '5–6°C，時有毛毛雨；真正下雨在週三（89%）與週四（91%）。日落 17:14，光化門燈光今晚照舊在入夜後點亮。'
    ),
    'badge': '今日 — 札嘎其休市／達朗希嶽 16 日重開',
    'calm': True,
    'status_b': (
    '今天有兩處休閉，明天都會重開：釜山札嘎其市場為每月第 1、3、5 個星期二的定休日，12 月 16 日 05:00 '
    '重開；濟州達朗希嶽今天是秋季山火警戒期的最後一天，16 日起恢復入山。冬季行程一切照舊 — 光化門燈光與市集每晚到 1 月 10 日、首爾廣場滑冰場 12 月 '
    '18 日開幕、12 月 17 日起末班公車延到 01:00。12 月 14 日放鶴的1號線事故已結束，當晚 21:11 起恢復正常行駛。'
    ),
    'status_rows': [
        ('札嘎其（今日）', '全日休市 — 1 樓水產市場與 2 樓生魚片中心，第 1、3、5 個星期二定休；16 日 05:00 重開，下次 29 日'),
        ('達朗希嶽', '今日禁止入山。秋季山火警戒期（11/1–12/15）最後一天，16 日起可上山'),
        ('首爾天氣', '多雲，最高 8°C、清晨 3°C、晚上 5–6°C，時有毛毛雨（35%）；週三有雨（89%）'),
        ('1號線', '12/14 21:11 起恢復正常，倉洞至議政府 7 站全部恢復停靠'),
        (
            '12/17 韓亞',
            (
            '航班編號 OZ 改 KE。家族里程合併與補登里程 12/16 18:00 截止，星空聯盟會籍 23:59 結束；酬賓機票、升等、Cash & '
            'Miles 與韓亞電子優惠券 12/17 00:00 至 12/18 14:00 凍結 38 小時。'
            )
        ),
        ('12/17 仁川T2', '真航空報到由 E 列移到 J 列，自助行李託運由 F 移到 L。'),
        ('12/18 滑冰', '首爾廣場滑冰場 12 月 18 日（週五）10:00 開幕，₩1,000 含冰鞋與頭盔，開到 2/9。'),
        (
            '12/31 機場計程車',
            (
            '七座機場 App 叫車 30% 折扣到 12 月 31 日：k.ride 或 GoHanpass，優惠碼在「Ride App '
            'Pickup」指示牌上。優惠券可能提早用完。'
            )
        ),
        (
            'K-ETA',
            (
            'K-ETA 暫時免簽延長至 2027 年 12 月 31 日（法務部，11 月 23 日）。免簽入境者仍須在抵達前 3 天內提交 '
            'e-Arrival Card。'
            )
        ),
        ('燈光', '12/11–1/10 每晚 18:00–23:00，免費'),
        ('光雕', '光化門每 30 分鐘一場，18:00 起每晚 10 場，最後一場 22:30 — 僅到 1/3'),
        ('市集', '廣場南側，開到 22:00（週五、六 22:30），到 1/10'),
        ('入場', '不用票、不用預約、不用 App — 廣場任何人都能走進去'),
        ('計程車站', '23:30–01:00，首爾站、龍山、江南、水西 — 僅 12/17、18、24'),
        ('末班公車', '12/17 起 87 條路線開到 01:00 — 週日與公休日除外'),
        ('其他路線', '正常 — 12/10 鐵路罷工仍取消，工會 12/21–23 表決'),
    ],
    'go_h': '今天的兩處，以及前後的幾天',
    'go_lead': '兩處都不在首爾，明天都會重開；冬季行程其餘一切照計畫。',
    'go': [
        (
            '札嘎其（釜山）',
            (
            '市場建築的 1 樓水產市場與 2 樓生魚片中心，每月第 1、3、5 個星期二休市，12 月 15 '
            '日是第三個星期二。今天仍吃得到：建築外圍的街道與路邊攤有各自營業時間，市場外的餐廳多半有開。市場本身 16 日 05:00 回來，下次休市 '
            '12 月 29 日。南浦站（1 號線）10 號出口步行約 7 分鐘。'
            )
        ),
        (
            '達朗希嶽（濟州）',
            (
            '細花里上方的火山口，秋季山火警戒期（11 月 1 日至 12 月 15 日）禁止入山，今天是最後一天。12 月 16 日起步道重開 — '
            '繞火山口一圈約 40 分鐘，看得到漢拏山與東海岸的岳。早點去：山腳停車場很小，週末 09:00 前就滿。711 號公車到細花里，再走 20 '
            '分鐘。'
            )
        ),
        (
            '今天在首爾',
            (
            '廣場不受影響：燈光 18:00–23:00、市集 17:30–22:00、市廳展望台週二開到 21:00。毛毛雨很弱，下午帶把傘，入夜 '
            '5–6°C 加件外套。'
            )
        ),
        ('明天 12 月 16 日', '兩處都開了，但週三是下雨日（89%）：宮殿室內、市場、展望台或博物館，比岳或屋頂平台舒服。'),
        (
            '12 月 17 日起',
            (
            '首爾深夜方案啟動 — 87 條路線末班公車 01:00、貓頭鷹公車 168 輛、臨時計程車站 '
            '12/17、18、24；同一天韓亞併入大韓航空，酬賓機票與升等自 17 日 00:00 凍結到 18 日 14:00。'
            )
        ),
        ('12 月 14 日的1號線事故', '已結束。放鶴至倉洞間電車線修復，當晚 21:11 起恢復行駛，這頁沒有要你避開的路段。'),
        ('要確認的話', '出發前看營運單位自己的頁面 — 札嘎其看市場官網、岳看 Visit Jeju，都列在下面的「自己查」。'),
    ],
    'tl_h': '燈光與市集的時間表',
    'tl': [
        ('17:14', '日落。廣場已被市集與店家燈光點亮，光化門 18:00 點燈。'),
        ('17:30', '光化門市集在南側開場：巨大聖誕樹、手作雜貨、美食。週五、六開到 22:30。'),
        ('18:00', '光化門燈光節點燈：光化門第一場媒體立面演出，光雕同步點亮。'),
        ('18:00–22:30', '每 30 分鐘一場，每晚 10 場，最後一場 22:30 開始。此演出只到 1/3。'),
        ('21:00–22:00', '市廳天空觀景台（8–9 樓）週五、六開到 22:00，免費免預約，一樓機器人咖啡旁'
                        '有專用電梯。'),
        ('22:30', '最後一場開演，市集收攤（週五、六）。'),
        ('23:00', '熄燈。地鐵還在行駛，末班車約在午夜前後。'),
        ('23:30–01:00', '首爾站、龍山站、江南站、水西站設臨時計程車站，有人員引導，僅 12/17、18、24 三晚'
                        '（開幕夜 12/11 已過）。'),
        ('00:00–02:00', '貓頭鷹公車（N 字路線，週二至週六）整夜行駛；12/17 起增 28 輛，集中在 '
                        '01:00–02:00。'),
        ('12/17–31', '行經 11 個據點的 87 條路線末班公車到 01:00（週日、公休日不延長）。'),
    ],
    'aff_h': '有什麼、在哪裡',
    'aff_lead': '一個節慶、7 個場地，12月11日–1月31日。其中 5 處在廣場步行 20 分鐘內。',
    'aff': [
        ('首爾光化門燈光節', '光化門與廣場北側，12/11–1/10，18:00–23:00。依門的屋頂與門扇造型製作、'
                             '由國內外藝術家創作的 6 件媒體立面作品，加上光雕展。主題「Yunseul：時間的'
                             '水面」— 映在水上的光。'),
        ('光化門市集', '廣場南側與世宗路公園一帶，12/11–1/10，17:30–22:00（週五、六到 22:30）。'
                       '繞著巨大聖誕樹的聖誕村：小店手作雜貨、季節美食、拍照區。'),
        ('市廳天空觀景台', '市廳 8–9 樓，免費免預約：週一–四到 21:00，週五、六到 22:00，週日也開放 '
                           '10:00–21:00（至 2/9）。可以從上往下看整片燈海。'),
        ('首爾燈籠節', '清溪川，12/11–1/31，18:00–23:00，免費。韓紙燈籠與光雕沿水岸排列，從廣場往東'
                       '走 10 分鐘。'),
        ('首爾廣場溜冰場', '首爾廣場，12/18–2/9，₩1,000（含冰鞋與頭盔）。週日–四 10:00–21:30，'
                           '週五、六到 00:30。比點燈晚一週，在週五開幕。'),
    ],
    'ok_h': '23:00 之後怎麼回家',
    'ok': [
        ('計程車站', '首爾站、龍山站、江南站、水西站，12/17、18、24 的 23:30–01:00。市府與'
                           '車隊人員在場維持排隊秩序，下雨下雪也在不影響行車的範圍內運作。'),
        ('計程車增量', '歲末夜晚追加 1,000 輛。週四、週五 22:00–02:00 的每小時平均從 11 月的 23,200 '
                       '輛提高到 24,200 輛。'),
        ('末班公車 01:00', '行經 11 個據點（弘大入口、江南站、鍾路2街、永登浦、新村、驛三、汝矣島、'
                           '建大入口、首爾站、明洞、九老站）的 87 條路線，12/17–31 延長。週日與公休日'
                           '不延長，照平常時刻。'),
        ('貓頭鷹公車', '深夜公車 14 條路線，12/17 起每晚 140 輛增為 168 輛（週二–六）。多出的 28 輛'
                       '集中在 01:00–02:00，一般公車末班之後仍有車。'),
        ('照錶收費', '首爾市 12/7–26 在明洞、弘大、江南等 6 個區段 17 處，15:00–01:00（週日除外）'
                     '加強取締。向外國旅客收取與跳錶不同的金額是重點項目。請索取收據，有問題打 120'
                     '（可英語）。'),
    ],
    'city_h': '出發前',
    'city_lead': '關於廣場本身，四件值得知道的事。',
    'city': [
        ('免費', '燈光節與市集都免門票、免預約。唯一收費的是 12/18 起的首爾廣場溜冰場 ₩1,000。'),
        (
            '怎麼去',
            (
            '5 號線光化門站 9 號出口就在廣場，7 號出口在廣場南端；站內的獬豸庭園連通道從馬路下方穿過，冷天很好用。3 號線景福宮站、1、2 '
            '號線市廳站各一站。附近 109 處已核對地點都在同一張地圖上。'
            )
        ),
        ('人潮', '週末晚上最擠，平日 20:00 後比較鬆。首爾市在資料入口網站公開光化門・德壽宮的即時擁擠度。'),
        ('穿著', '晚上 5–6°C，午後小雨之後轉乾。廣場沒有遮蔽，世宗大路的風會灌進來：保暖外套、手套、好站的鞋。'),
    ],
    'wx_h': '今日首爾：多雲、8°C、毛毛雨',
    'wx_b': (
    '整天多雲。15:00 前後最暖 8°C，天亮前 3°C、晚上 5–6°C，下午時有毛毛雨，全日降水機率 '
    '35%，沒有大雨。週三是下雨日（雨，89%），週四也是（91%）；之後轉晴變冷，週五 3°C、週六 1°C。日落 17:14、日出 '
    '07:39，燈光今晚依舊在暗下來的天空裡亮起。'
    ),
    'act_h': '三種情況 — 現在怎麼看',
    'act': [
        (
            '今天在首爾',
            '廣場一切照舊。燈光 18:00–23:00、市集 17:30–22:00、展望台到 21:00。搭 5 號線到光化門；下午備傘，晚上加外套。'
        ),
        (
            '今天在釜山，市場',
            '1 樓水產市場與 2 樓生魚片中心今天休市。改去建築外圍的街道、路邊攤與市場外餐廳；市場明天 05:00 回來，下次休市 12 月 29 日。'
        ),
        (
            '明天在濟州，岳',
            '12 月 16 日起步道開放。09:00 前上山，帶水與防風外套，火山口邊風大；出發當天早上再看 Visit Jeju，乾燥時地方管制可能延長。'
        ),
    ],
    'free_h': '免費規劃今晚',
    'free_lead': '免註冊、免付費、免安裝。',
    'free': [
        ('按站排出今晚的路線', L('tw', 'dayroute')),
        ('含票價的地鐵路線圖', L('tw', 'transit')),
        ('機場到飯店：時間與票價', L('tw', 'calc')),
        ('首爾夜裡還開著的地方', L('tw', 'night')),
        ('你附近現在有開的 — 已核對 109 處', L('tw', 'nearby')),
    ],
    'chk_h': '自己確認',
    'chk': [
        ('札嘎其市場', 'https://www.bisco.or.kr/jagalchimarket/', '釜山市場官網：樓層、營業時間與定休日。'),
        ('Visit Jeju — 達朗希嶽', 'https://www.visitjeju.net/', '岳的介紹與目前入山公告。'),
        ('韓國山林廳', 'https://www.forest.go.kr/', '山火警戒期與封閉步道地圖，由制定期間的機關公布。'),
        ('首爾冬季慶典', 'https://winterfestival.co.kr/en/', '官方節目與各場地時間。'),
        (
            'Seoul Light Gwanghwamun',
            'https://www.seoullightgwanghwamun.com/en',
            '慶典官網：作品與放映時間。'
        ),
        ('即時人潮', 'https://data.seoul.go.kr/SeoulRtd/map', '首爾市光化門與德壽宮即時人潮地圖。'),
        ('KORAIL', 'https://www.korail.com/', '官方運行公告；客服 1588-7788，站務員可說英語。'),
        ('TOPIS', 'https://topis.seoul.go.kr/', '公車到站、貓頭鷹公車路線與交通狀況，市交通中心。'),
        ('首爾市（英文）', 'https://english.seoul.go.kr/', '市政府公告；120 可說英語，觀光熱線 1330 為 24 小時。'),
    ],
    'faq_h': '常見問題',
    'faq': [
        (
            '札嘎其市場今天有開嗎？',
            (
            '沒有。1 樓水產市場與 2 樓生魚片中心每月第 1、3、5 個星期二休市，12 月 15 日正是 12 月的第三個星期二。12 月 16 '
            '日（週三）05:00 重開，下次休市 12 月 29 日。建築外圍的店家與攤位有各自時間，可能照常營業。'
            )
        ),
        (
            '今天能上達朗希嶽嗎？',
            (
            '今天不行：秋季山火警戒期的入山管制到 12 月 15 日，步道 16 日重開。期間由韓國山林廳每年公告（2026 年為 11 月 1 日至 '
            '12 月 15 日），乾燥時地方政府可能延長局部管制，長途出發前請查 Visit Jeju 或 064-740-6000。'
            )
        ),
        (
            '燈光要門票嗎？',
            (
            '不用。Seoul Light Gwanghwamun 與光化門市集免費、不用預約，直接走進廣場。只有首爾廣場滑冰場收費 ₩1,000，12 月 '
            '18 日開幕。'
            )
        ),
        ('幾點去比較好？', '18:00 第一場光雕，光化門亮起的那一刻。平日 20:00 後最鬆，週五、週六晚上最擠，市集也開到 22:30。'),
        (
            '光雕每晚都有嗎？',
            (
            '每晚 18:00 起、每 30 分鐘一場、一晚 10 場、最後一場 22:30 — 但只到 1 月 3 日。1 月 4 日至 10 '
            '日只剩燈光雕塑與市集。'
            )
        ),
        (
            '看完怎麼回家？',
            (
            '地鐵開到約午夜。之後可搭臨時計程車站（12/17、18、24 的 '
            '23:30–01:00，首爾站、龍山、江南、水西），或貓頭鷹公車（週二至週六）。'
            )
        ),
        (
            '公車真的開到 01:00 嗎？',
            (
            '12 月 17 日至 31 日是的：經過 11 個樞紐的 87 條路線，末班車在 01:00 前抵達樞紐站。週日與公休日沒有，且延長從 17 '
            '日才開始。'
            )
        ),
        ('計程車可以刷卡嗎？', '首爾計程車幾乎都能刷卡，跳表就是車資。喊價或超過跳表，是首爾市取締到 12 月 26 日的對象：記下車號打 120。'),
        (
            '這種天氣值得出門嗎？',
            '去廣場值得：毛毛雨很弱、偶爾會停，燈光不受天空影響，白天 8°C 在 12 月算溫和。真正的雨在週三，那天市場與展望台是不淋雨的選擇。'
        ),
        (
            '鐵路罷工還在嗎？',
            (
            '沒有。原定 12 月 10 日的罷工在 12 月 9 日 23:55 取消，之後所有列車照正常時刻行駛；12 月 14 '
            '日倉洞以北的1號線事故也在當晚修復。工會 12 月 21 至 23 日表決協議，仍可能有新公告，屆時會放在這頁。'
            )
        ),
        (
            '入境韓國需要 K-ETA 嗎？',
            (
            '適用暫時免簽的國家不需要，免簽已由法務部於 11 月 23 日延長至 2027 年 12 月 31 日。沒有 K-ETA 入境者，須在抵達前 '
            '3 天內提交 e-Arrival Card；有效的 K-ETA 可替代。'
            )
        ),
        ('下雨或下雪怎麼辦？', '燈光照常，計程車站在雨雪天也運作。市集在戶外；清溪川的拱廊與市廳展望台是不淋雨的選擇。'),
    ],
    'src_h': '資料來源',
    'src': [
        (
            '12/15',
            '釜山設施公團 — 札嘎其市場',
            'https://www.bisco.or.kr/jagalchimarket/sub/sub02/sub02_1/',
            '1 樓水產市場與 2 樓生魚片中心每月第 1、3、5 個星期二定休；市場營業 05:00–22:00'
        ),
        (
            '12/15',
            'Visit Busan（釜山觀光）',
            'https://www.visitbusan.net/index.busan?lang_cd=ko&menuCd=DOM_000000201003001000&uc_seq=412',
            '每月第 1、3、5 個星期二休市，05:00–22:00；地址（札嘎其海岸路 52）與電話 051-245-2594'
        ),
        (
            '12/15',
            'Visit Jeju（濟州觀光）',
            'https://www.visitjeju.net/',
            '達朗希嶽與岳的入山公告；步道 12 月 16 日重開'
        ),
        (
            '10/22',
            '韓國山林廳 公告 2026-418 號',
            'https://www.forest.go.kr/',
            '2026 年秋季山火警戒期為 11 月 1 日至 12 月 15 日（45 天），封閉步道禁止入山'
        ),
        (
            '12/10 16:44',
            '首爾市 — naesohnan',
            'https://mediahub.seoul.go.kr/archives/2020319',
            (
            'Seoul Light Gwanghwamun 12/11–1/10、18:00–23:00；光雕 18:00 起每 30 分鐘、每晚 10 '
            '場、最後 22:30，僅到 1/3；市廳展望台夜間開放 12/11–2/9，含週日'
            )
        ),
        (
            '12/10 16:08',
            '首爾市 — naesohnan',
            'https://mediahub.seoul.go.kr/archives/2020321',
            (
            '年末深夜方案：加開 1,000 輛計程車、四個車站臨時計程車站 23:30–01:00（12/11、17、18、24）、87 條路線 '
            '17–31 日開到 01:00、貓頭鷹公車 140 增至 168 輛、超收取締 12/7–26'
            )
        ),
        (
            '12/10',
            '首爾冬季慶典',
            'https://english.seoul.go.kr/2026-seoul-winter-festival/',
            '七個場地與日期；光化門市集 17:30–22:00，週五、六到 22:30'
        ),
        (
            '12/10',
            '首爾冬季慶典 — 節目',
            'https://winterfestival.co.kr/en/program-festivals',
            '各場地官方時間（燈光 18:00–23:00）與滑冰場 ₩1,000 入場費'
        ),
        (
            '{src_short}, {time}',
            'Apple Weather',
            'https://developer.apple.com/weatherkit/data-source-attribution/',
            '今日首爾預報：多雲，最高 8°C、最低 3°C，時有毛毛雨，週三有雨'
        ),
        (
            '11/23',
            'K-ETA 入口網站 — 法務部',
            'https://www.k-eta.go.kr/portal/board/viewboarddetail.do?bbsSn=332884&locale=en',
            'K-ETA 暫時免簽延長至 2027 年 12 月 31 日；無 K-ETA 入境者的 e-Arrival Card'
        ),
        (
            '11/5',
            '韓國觀光公社',
            'https://english.visitkorea.or.kr/',
            (
            'App 叫車機場計程車 30% 折扣，2026 年 11 月 5 日至 12 月 31 日；k.ride 或 '
            'GoHanpass，優惠碼在七處「Ride App Pickup」指示牌上'
            )
        ),
    ],
    'foot': ('Korea Travel Bible · 免費、免註冊，本頁沒有任何聯盟行銷連結。'
             '若與市府或主辦單位的公告不同，以他們為準。'),
}

PAGES['cn'] = {
    'path': 'cn/alerts/index.html', 'lang_attr': 'zh-CN', 'locale': 'zh_CN',
    'title': '札嘎其市场今日休市，达朗希岳明日重开',
    'desc': '釜山札嘎其市场今（15）日为定期休市，16 日 05:00 重开；济州达朗希岳今日为入山管制最后一天，明日重开。首尔 8°C、时有毛毛雨，周三转雨。',
    'kicker': 'Korea Travel Bible · 韩国交通提醒',
    'h1': '{cjk_day}首尔：釜山鱼市场今日休市，济州岳明日重开',
    'sub': (
    '{cjk_date} {time}（韩国时间）核对。今天影响行程的日期信息有两件。釜山札嘎其市场的 1 楼水产市场与 2 楼生鱼片中心，每月第 1、3、5 '
    '个星期二为定期休市，12 月 15 日正是第三个星期二，全日休市；12 月 16 日（周三）05:00 重开，下次休市为 12 月 29 '
    '日。建筑外围的街边摊与店家有各自的营业时间，可能照常营业。济州方面，今天是秋季山火警戒期的最后一天，达朗希岳自 11 月 1 日起入山管制，明天 12 月 '
    '16 日恢复开放（出发前请以 Visit Jeju 或济州观光信息中心 064-740-6000 确认）。首尔多云，白天 8°C、清晨 3°C、晚上 '
    '5–6°C，时有毛毛雨；真正下雨在周三（89%）与周四（91%）。日落 17:14，光化门灯光今晚照旧在入夜后点亮。'
    ),
    'badge': '今日 — 札嘎其休市／达朗希岳 16 日重开',
    'calm': True,
    'status_b': (
    '今天有两处闭市，明天都会重开：釜山札嘎其市场为每月第 1、3、5 个星期二的定期休市，12 月 16 日 05:00 '
    '重开；济州达朗希岳今天是秋季山火警戒期的最后一天，16 日起恢复入山。冬季行程一切照旧 — 光化门灯光与市集每晚到 1 月 10 日、首尔广场滑冰场 12 月 '
    '18 日开幕、12 月 17 日起末班公交延到 01:00。12 月 14 日放鹤的1号线事故已结束，当晚 21:11 起恢复正常行驶。'
    ),
    'status_rows': [
        ('札嘎其（今日）', '全日休市 — 1 楼水产市场与 2 楼生鱼片中心，第 1、3、5 个星期二定期休市；16 日 05:00 重开，下次 29 日'),
        ('达朗希岳', '今日禁止入山。秋季山火警戒期（11/1–12/15）最后一天，16 日起可上山'),
        ('首尔天气', '多云，最高 8°C、清晨 3°C、晚上 5–6°C，时有毛毛雨（35%）；周三有雨（89%）'),
        ('1号线', '12/14 21:11 起恢复正常，仓洞至议政府 7 站全部恢复停靠'),
        (
            '12/17 韩亚',
            (
            '航班号 OZ 改 KE。家族里程合并与补登里程 12/16 18:00 截止，星空联盟会籍 23:59 结束；奖励机票、升舱、Cash & '
            'Miles 与韩亚电子优惠券 12/17 00:00 至 12/18 14:00 冻结 38 小时。'
            )
        ),
        ('12/17 仁川T2', '真航空值机由 E 列移到 J 列，自助行李托运由 F 移到 L。'),
        ('12/18 滑冰', '首尔广场滑冰场 12 月 18 日（周五）10:00 开幕，₩1,000 含冰鞋与头盔，开到 2/9。'),
        (
            '12/31 机场出租车',
            (
            '七座机场 App 叫车 30% 折扣到 12 月 31 日：k.ride 或 GoHanpass，优惠码在「Ride App '
            'Pickup」指示牌上。优惠券可能提前用完。'
            )
        ),
        (
            'K-ETA',
            (
            'K-ETA 暂时免签延长至 2027 年 12 月 31 日（法务部，11 月 23 日）。免签入境者仍须在抵达前 3 天内提交 '
            'e-Arrival Card。'
            )
        ),
        ('灯光', '12/11–1/10 每晚 18:00–23:00，免费'),
        ('光雕', '光化门每 30 分钟一场，18:00 起每晚 10 场，最后一场 22:30 — 仅到 1/3'),
        ('市集', '广场南侧，开到 22:00（周五、六 22:30），到 1/10'),
        ('入场', '不用票、不用预约、不用 App — 广场任何人都能走进去'),
        ('出租车站', '23:30–01:00，首尔站、龙山、江南、水西 — 仅 12/17、18、24'),
        ('末班公交', '12/17 起 87 条线路开到 01:00 — 周日与公休日除外'),
        ('其他线路', '正常 — 12/10 铁路罢工仍取消，工会 12/21–23 表决'),
    ],
    'go_h': '今天的两处，以及前后的几天',
    'go_lead': '两处都不在首尔，明天都会重开；冬季行程其余一切照计划。',
    'go': [
        (
            '札嘎其（釜山）',
            (
            '市场建筑的 1 楼水产市场与 2 楼生鱼片中心，每月第 1、3、5 个星期二休市，12 月 15 '
            '日是第三个星期二。今天仍吃得到：建筑外围的街道与路边摊有各自营业时间，市场外的餐厅多半有开。市场本身 16 日 05:00 回来，下次休市 '
            '12 月 29 日。南浦站（1 号线）10 号出口步行约 7 分钟。'
            )
        ),
        (
            '达朗希岳（济州）',
            (
            '细花里上方的火山口，秋季山火警戒期（11 月 1 日至 12 月 15 日）禁止入山，今天是最后一天。12 月 16 日起步道重开 — '
            '绕火山口一圈约 40 分钟，看得到汉拿山与东海岸的岳。早点去：山脚停车场很小，周末 09:00 前就满。711 路公交到细花里，再走 20 '
            '分钟。'
            )
        ),
        (
            '今天在首尔',
            (
            '广场不受影响：灯光 18:00–23:00、市集 17:30–22:00、市厅展望台周二开到 21:00。毛毛雨很弱，下午带把伞，入夜 '
            '5–6°C 加件外套。'
            )
        ),
        ('明天 12 月 16 日', '两处都开了，但周三是下雨日（89%）：宫殿室内、市场、展望台或博物馆，比岳或屋顶平台舒服。'),
        (
            '12 月 17 日起',
            (
            '首尔深夜方案启动 — 87 条线路末班公交 01:00、猫头鹰公交 168 辆、临时出租车站 '
            '12/17、18、24；同一天韩亚并入大韩航空，奖励机票与升舱自 17 日 00:00 冻结到 18 日 14:00。'
            )
        ),
        ('12 月 14 日的1号线事故', '已结束。放鹤至仓洞间电车线修复，当晚 21:11 起恢复行驶，这页没有要你避开的区段。'),
        ('要确认的话', '出发前看运营单位自己的页面 — 札嘎其看市场官网、岳看 Visit Jeju，都列在下面的「自己查」。'),
    ],
    'tl_h': '灯光与市集的时间表',
    'tl': [
        ('17:14', '日落。广场已被市集与店家灯光点亮，光化门 18:00 亮灯。'),
        ('17:30', '光化门市集在南侧开场：巨大圣诞树、手作杂货、美食。周五、六开到 22:30。'),
        ('18:00', '光化门灯光节亮灯：光化门第一场媒体立面演出，光雕同时点亮。'),
        ('18:00–22:30', '每 30 分钟一场，每晚 10 场，最后一场 22:30 开始。此演出只到 1/3。'),
        ('21:00–22:00', '市厅天空观景台（8–9 层）周五、六开到 22:00，免费免预约，一层机器人咖啡旁'
                        '有专用电梯。'),
        ('22:30', '最后一场开演，市集收摊（周五、六）。'),
        ('23:00', '熄灯。地铁还在运行，末班车约在午夜前后。'),
        ('23:30–01:00', '首尔站、龙山站、江南站、水西站设临时出租车候车点，有人引导，仅 12/17、18、24 三晚'
                        '（开幕夜 12/11 已过）。'),
        ('00:00–02:00', '夜猫子公交（N 字线路，周二至周六）整夜运行；12/17 起增 28 辆，集中在 '
                        '01:00–02:00。'),
        ('12/17–31', '经过 11 个据点的 87 条线路末班公交到 01:00（周日、公休日不延长）。'),
    ],
    'aff_h': '有什么、在哪里',
    'aff_lead': '一个节庆、7 个场地，12月11日–1月31日。其中 5 处在广场步行 20 分钟内。',
    'aff': [
        ('首尔光化门灯光节', '光化门与广场北侧，12/11–1/10，18:00–23:00。按门的屋顶与门扇造型制作、'
                             '由国内外艺术家创作的 6 件媒体立面作品，加上光雕展。主题「Yunseul：时间的'
                             '水面」— 映在水上的光。'),
        ('光化门市集', '广场南侧与世宗路公园一带，12/11–1/10，17:30–22:00（周五、六到 22:30）。'
                       '围着巨大圣诞树的圣诞村：小店手作杂货、季节美食、拍照区。'),
        ('市厅天空观景台', '市厅 8–9 层，免费免预约：周一–四到 21:00，周五、六到 22:00，周日也开放 '
                           '10:00–21:00（至 2/9）。可以从上往下看整片灯海。'),
        ('首尔灯笼节', '清溪川，12/11–1/31，18:00–23:00，免费。韩纸灯笼与光雕沿水岸排列，从广场往东'
                       '走 10 分钟。'),
        ('首尔广场溜冰场', '首尔广场，12/18–2/9，₩1,000（含冰鞋与头盔）。周日–四 10:00–21:30，'
                           '周五、六到 00:30。比亮灯晚一周，在周五开幕。'),
    ],
    'ok_h': '23:00 之后怎么回家',
    'ok': [
        ('出租车点', '首尔站、龙山站、江南站、水西站，12/17、18、24 的 23:30–01:00。市政府与'
                           '车队人员在现场维持排队秩序，下雨下雪也在不影响行车的范围内运营。'),
        ('出租车增量', '岁末夜晚追加 1,000 辆。周四、周五 22:00–02:00 的每小时平均从 11 月的 23,200 '
                       '辆提高到 24,200 辆。'),
        ('末班公交 01:00', '经过 11 个据点（弘大入口、江南站、钟路2街、永登浦、新村、驿三、汝矣岛、'
                           '建大入口、首尔站、明洞、九老站）的 87 条线路，12/17–31 延长。周日与公休日'
                           '不延长，照平常时刻。'),
        ('夜猫子公交', '深夜公交 14 条线路，12/17 起每晚 140 辆增为 168 辆（周二–六）。多出的 28 辆'
                       '集中在 01:00–02:00，普通公交末班之后仍有车。'),
        ('按表收费', '首尔市 12/7–26 在明洞、弘大、江南等 6 个路段 17 处，15:00–01:00（周日除外）'
                     '加强查处。向外籍乘客收取与计价器不符的金额是重点。请索取收据，有问题打 120'
                     '（可英语）。'),
    ],
    'city_h': '出发前',
    'city_lead': '关于广场本身，四件值得知道的事。',
    'city': [
        ('免费', '灯光节与市集都免门票、免预约。唯一收费的是 12/18 起的首尔广场溜冰场 ₩1,000。'),
        (
            '怎么去',
            (
            '5 号线光化门站 9 号出口就在广场，7 号出口在广场南端；站内的獬豸庭园连通道从马路下方穿过，冷天很好用。3 号线景福宫站、1、2 '
            '号线市厅站各一站。附近 109 处已核对地点都在同一张地图上。'
            )
        ),
        ('人潮', '周末晚上最挤，平日 20:00 后比较松。首尔市在数据门户公开光化门・德寿宫的实时拥挤度。'),
        ('穿着', '晚上 5–6°C，午后小雨之后转干。广场没有遮挡，世宗大路的风会灌进来：保暖外套、手套、好站的鞋。'),
    ],
    'wx_h': '今日首尔：多云、8°C、毛毛雨',
    'wx_b': (
    '整天多云。15:00 前后最暖 8°C，天亮前 3°C、晚上 5–6°C，下午时有毛毛雨，全日降水概率 '
    '35%，没有大雨。周三是下雨日（雨，89%），周四也是（91%）；之后转晴变冷，周五 3°C、周六 1°C。日落 17:14、日出 '
    '07:39，灯光今晚依旧在暗下来的天空里亮起。'
    ),
    'act_h': '三种情况 — 现在怎么看',
    'act': [
        (
            '今天在首尔',
            '广场一切照旧。灯光 18:00–23:00、市集 17:30–22:00、展望台到 21:00。乘 5 号线到光化门；下午备伞，晚上加外套。'
        ),
        (
            '今天在釜山，市场',
            '1 楼水产市场与 2 楼生鱼片中心今天休市。改去建筑外围的街道、路边摊与市场外餐厅；市场明天 05:00 回来，下次休市 12 月 29 日。'
        ),
        (
            '明天在济州，岳',
            '12 月 16 日起步道开放。09:00 前上山，带水与防风外套，火山口边风大；出发当天早上再看 Visit Jeju，干燥时地方管制可能延长。'
        ),
    ],
    'free_h': '免费规划今晚',
    'free_lead': '免注册、免付费、免安装。',
    'free': [
        ('按站排出今晚的路线', L('cn', 'dayroute')),
        ('含票价的地铁路线图', L('cn', 'transit')),
        ('机场到酒店：时间与票价', L('cn', 'calc')),
        ('首尔夜里还开着的地方', L('cn', 'night')),
        ('你附近现在有开的 — 已核对 109 处', L('cn', 'nearby')),
    ],
    'chk_h': '自己确认',
    'chk': [
        ('札嘎其市场', 'https://www.bisco.or.kr/jagalchimarket/', '釜山市场官网：楼层、营业时间与定期休市。'),
        ('Visit Jeju — 达朗希岳', 'https://www.visitjeju.net/', '岳的介绍与目前入山公告。'),
        ('韩国山林厅', 'https://www.forest.go.kr/', '山火警戒期与封闭步道地图，由制定期间的机关公布。'),
        ('首尔冬季庆典', 'https://winterfestival.co.kr/en/', '官方节目与各场地时间。'),
        (
            'Seoul Light Gwanghwamun',
            'https://www.seoullightgwanghwamun.com/en',
            '庆典官网：作品与放映时间。'
        ),
        ('实时人流', 'https://data.seoul.go.kr/SeoulRtd/map', '首尔市光化门与德寿宫实时人流地图。'),
        ('KORAIL', 'https://www.korail.com/', '官方运行公告；客服 1588-7788，站务员可说英语。'),
        ('TOPIS', 'https://topis.seoul.go.kr/', '公交到站、猫头鹰公交线路与交通状况，市交通中心。'),
        ('首尔市（英文）', 'https://english.seoul.go.kr/', '市政府公告；120 可说英语，观光热线 1330 为 24 小时。'),
    ],
    'faq_h': '常见问题',
    'faq': [
        (
            '札嘎其市场今天有开吗？',
            (
            '没有。1 楼水产市场与 2 楼生鱼片中心每月第 1、3、5 个星期二休市，12 月 15 日正是 12 月的第三个星期二。12 月 16 '
            '日（周三）05:00 重开，下次休市 12 月 29 日。建筑外围的店家与摊位有各自时间，可能照常营业。'
            )
        ),
        (
            '今天能上达朗希岳吗？',
            (
            '今天不行：秋季山火警戒期的入山管制到 12 月 15 日，步道 16 日重开。期间由韩国山林厅每年公告（2026 年为 11 月 1 日至 '
            '12 月 15 日），干燥时地方政府可能延长局部管制，长途出发前请查 Visit Jeju 或 064-740-6000。'
            )
        ),
        (
            '灯光要门票吗？',
            (
            '不用。Seoul Light Gwanghwamun 与光化门市集免费、不用预约，直接走进广场。只有首尔广场滑冰场收费 ₩1,000，12 月 '
            '18 日开幕。'
            )
        ),
        ('几点去比较好？', '18:00 第一场光雕，光化门亮起的那一刻。平日 20:00 后最松，周五、周六晚上最挤，市集也开到 22:30。'),
        (
            '光雕每晚都有吗？',
            (
            '每晚 18:00 起、每 30 分钟一场、一晚 10 场、最后一场 22:30 — 但只到 1 月 3 日。1 月 4 日至 10 '
            '日只剩灯光雕塑与市集。'
            )
        ),
        (
            '看完怎么回家？',
            (
            '地铁开到约午夜。之后可搭临时出租车站（12/17、18、24 的 '
            '23:30–01:00，首尔站、龙山、江南、水西），或猫头鹰公交（周二至周六）。'
            )
        ),
        (
            '公交真的开到 01:00 吗？',
            (
            '12 月 17 日至 31 日是的：经过 11 个枢纽的 87 条线路，末班车在 01:00 前抵达枢纽站。周日与公休日没有，且延长从 17 '
            '日才开始。'
            )
        ),
        ('出租车可以刷卡吗？', '首尔出租车几乎都能刷卡，跳表就是车费。议价或超过跳表，是首尔市取缔到 12 月 26 日的对象：记下车号打 120。'),
        (
            '这种天气值得出门吗？',
            '去广场值得：毛毛雨很弱、偶尔会停，灯光不受天空影响，白天 8°C 在 12 月算温和。真正的雨在周三，那天市场与展望台是不淋雨的选择。'
        ),
        (
            '铁路罢工还在吗？',
            (
            '没有。原定 12 月 10 日的罢工在 12 月 9 日 23:55 取消，之后所有列车按正常时刻运行；12 月 14 '
            '日仓洞以北的1号线事故也在当晚修复。工会 12 月 21 至 23 日表决协议，仍可能有新公告，届时会放在这页。'
            )
        ),
        (
            '入境韩国需要 K-ETA 吗？',
            (
            '适用暂时免签的国家不需要，免签已由法务部于 11 月 23 日延长至 2027 年 12 月 31 日。没有 K-ETA 入境者，须在抵达前 '
            '3 天内提交 e-Arrival Card；有效的 K-ETA 可替代。'
            )
        ),
        ('下雨或下雪怎么办？', '灯光照常，出租车站雨雪天也运作。市集在户外；清溪川的拱廊与市厅展望台是不淋雨的选择。'),
    ],
    'src_h': '资料来源',
    'src': [
        (
            '12/15',
            '釜山设施公团 — 札嘎其市场',
            'https://www.bisco.or.kr/jagalchimarket/sub/sub02/sub02_1/',
            '1 楼水产市场与 2 楼生鱼片中心每月第 1、3、5 个星期二定期休市；市场营业 05:00–22:00'
        ),
        (
            '12/15',
            'Visit Busan（釜山观光）',
            'https://www.visitbusan.net/index.busan?lang_cd=ko&menuCd=DOM_000000201003001000&uc_seq=412',
            '每月第 1、3、5 个星期二休市，05:00–22:00；地址（札嘎其海岸路 52）与电话 051-245-2594'
        ),
        (
            '12/15',
            'Visit Jeju（济州观光）',
            'https://www.visitjeju.net/',
            '达朗希岳与岳的入山公告；步道 12 月 16 日重开'
        ),
        (
            '10/22',
            '韩国山林厅 公告 2026-418 号',
            'https://www.forest.go.kr/',
            '2026 年秋季山火警戒期为 11 月 1 日至 12 月 15 日（45 天），封闭步道禁止入山'
        ),
        (
            '12/10 16:44',
            '首尔市 — naesohnan',
            'https://mediahub.seoul.go.kr/archives/2020319',
            (
            'Seoul Light Gwanghwamun 12/11–1/10、18:00–23:00；光雕 18:00 起每 30 分钟、每晚 10 '
            '场、最后 22:30，仅到 1/3；市厅展望台夜间开放 12/11–2/9，含周日'
            )
        ),
        (
            '12/10 16:08',
            '首尔市 — naesohnan',
            'https://mediahub.seoul.go.kr/archives/2020321',
            (
            '年末深夜方案：加开 1,000 辆出租车、四个车站临时出租车站 23:30–01:00（12/11、17、18、24）、87 条线路 '
            '17–31 日开到 01:00、猫头鹰公交 140 增至 168 辆、超收取缔 12/7–26'
            )
        ),
        (
            '12/10',
            '首尔冬季庆典',
            'https://english.seoul.go.kr/2026-seoul-winter-festival/',
            '七个场地与日期；光化门市集 17:30–22:00，周五、六到 22:30'
        ),
        (
            '12/10',
            '首尔冬季庆典 — 节目',
            'https://winterfestival.co.kr/en/program-festivals',
            '各场地官方时间（灯光 18:00–23:00）与滑冰场 ₩1,000 入场费'
        ),
        (
            '{src_short}, {time}',
            'Apple Weather',
            'https://developer.apple.com/weatherkit/data-source-attribution/',
            '今日首尔预报：多云，最高 8°C、最低 3°C，时有毛毛雨，周三有雨'
        ),
        (
            '11/23',
            'K-ETA 门户 — 法务部',
            'https://www.k-eta.go.kr/portal/board/viewboarddetail.do?bbsSn=332884&locale=en',
            'K-ETA 暂时免签延长至 2027 年 12 月 31 日；无 K-ETA 入境者的 e-Arrival Card'
        ),
        (
            '11/5',
            '韩国观光公社',
            'https://english.visitkorea.or.kr/',
            (
            'App 叫车机场出租车 30% 折扣，2026 年 11 月 5 日至 12 月 31 日；k.ride 或 '
            'GoHanpass，优惠码在七处「Ride App Pickup」指示牌上'
            )
        ),
    ],
    'foot': ('Korea Travel Bible · 免费、免注册，本页没有任何联盟推广链接。'
             '若与市府或主办方的公告不同，以他们为准。'),
}

PAGES['es'] = {
    'path': 'es/alerts/index.html', 'lang_attr': 'es', 'locale': 'es_ES',
    'title': 'Cierra el mercado de Jagalchi; Darangswi Oreum abre el 16',
    'desc': (
    'El mercado de Jagalchi, en Busan, cierra hoy (15 dic) y reabre el 16 a las '
    '05:00; el oreum Darangswi, en Jeju, abre mañana. Seúl: 8 °C y llovizna.'
    ),
    'kicker': 'Korea Travel Bible · avisos de viaje',
    'h1': (
    'Seúl, {es_day}: cierra el mercado de pescado de Busan y el oreum de Jeju abre '
    'mañana'
    ),
    'sub': (
    'Revisado el {es_long}, {time} KST. Hoy hay dos cosas con fecha que cambian un '
    'plan. En Busan, el mercado de pescado de Jagalchi —la nave de mariscos de la 1ª '
    'planta y el centro de pescado crudo de la 2ª— cierra por su día de descanso, '
    'que cae en el 1.º, 3.º y 5.º martes del mes, y reabre el miércoles 16 de '
    'diciembre a las 05:00; el siguiente cierre es el 29 de diciembre, y las tiendas '
    'de las calles de alrededor mantienen su propio horario. En Jeju, hoy es el '
    'último día del periodo otoñal de vigilancia de incendios: Darangswi Oreum está '
    'cerrado a los caminantes desde el 1 de noviembre y vuelve a abrir mañana, 16 de '
    'diciembre —confirme en Visit Jeju o en el teléfono de turismo de Jeju '
    '(064-740-6000) antes de conducir hacia el este de la isla—. Seúl está gris y '
    'suave: 8 °C por la tarde, 3 °C al amanecer, 5–6 °C por la noche, llovizna a '
    'ratos, y la primera lluvia seria llega el miércoles (89%) y el jueves (91%). El '
    'sol se pone a las 17:14, así que las luces de Gwanghwamun siguen encendiéndose '
    'con el cielo ya oscuro.'
    ),
    'badge': 'HOY — JAGALCHI CERRADO · OREUM ABRE EL 16',
    'calm': True,
    'status_b': (
    'Hoy hay dos lugares cerrados y los dos vuelven mañana: el mercado de Jagalchi, '
    'en Busan, descansa por su día libre y reabre a las 05:00 del 16 de diciembre, y '
    'Darangswi Oreum, en Jeju, vive el último día de la restricción otoñal de '
    'incendios y abre también el 16. Todo lo que trae el plan de invierno va según '
    'lo previsto: las luces y el mercado de Gwanghwamun cada noche hasta el 10 de '
    'enero, la pista de hielo de Seoul Plaza desde el 18 de diciembre y los últimos '
    'autobuses a la 01:00 desde el 17. El accidente de la línea 1 en Banghak del 14 '
    'de diciembre terminó: los trenes circulan con normalidad desde las 21:11 de esa '
    'noche.'
    ),
    'status_rows': [
        (
            'Jagalchi, hoy',
            (
            'Cerrado todo el día — la nave de mariscos de la 1ª planta y el centro '
            'de pescado crudo de la 2ª cierran el 1.º, 3.º y 5.º martes; vuelve a '
            'las 05:00 del 16, siguiente cierre el 29'
            )
        ),
        (
            'Darangswi Oreum',
            (
            'Cerrado a los caminantes hoy, último día del periodo otoñal de '
            'incendios (1 nov – 15 dic); abre de nuevo el 16'
            )
        ),
        (
            'Seúl hoy',
            (
            'Nublado, 8 °C de máxima y 3 °C al amanecer, 5–6 °C por la noche, '
            'llovizna a ratos (35%); lluvia de verdad el miércoles (89%)'
            )
        ),
        (
            'Línea 1',
            (
            'Normal desde las 21:11 del 14 de diciembre: las siete estaciones entre '
            'Changdong y Uijeongbu vuelven a tener tren'
            )
        ),
        (
            '17 dic Asiana',
            (
            'En dos días los vuelos OZ pasan a KE. La acumulación familiar de millas '
            'y las reclamaciones cierran el 16 a las 18:00, Star Alliance termina a '
            'las 23:59, y los billetes premio, las mejoras, Cash & Miles y los '
            'e-cupones de Asiana se congelan del 17 a las 00:00 al 18 a las 14:00 '
            '(38 horas).'
            )
        ),
        (
            '17 dic Incheon T2',
            (
            'El check-in de Jin Air pasa de la fila E a la J, y la entrega de '
            'equipaje automática de la F a la L.'
            )
        ),
        (
            '18 dic pista de hielo',
            (
            'Seoul Plaza abre el viernes 18 de diciembre a las 10:00, ₩1,000 con '
            'patines y casco, hasta el 9 de febrero.'
            )
        ),
        (
            '31 dic taxi del aeropuerto',
            (
            '30% de descuento en viajes pedidos por app desde siete aeropuertos '
            'hasta el 31 de diciembre: k.ride o GoHanpass, el código en el cartel '
            'del punto Ride App Pickup. Los cupones pueden agotarse antes.'
            )
        ),
        (
            'K-ETA',
            (
            'La exención temporal llega ahora al 31 de diciembre de 2027 (Ministerio '
            'de Justicia, 23 de noviembre). Entrar sin ella sigue exigiendo una '
            'e-Arrival card en los tres días previos a la llegada.'
            )
        ),
        ('Luces', '11 dic – 10 ene, cada noche 18:00–23:00, gratis'),
        (
            'Fachada',
            (
            'en la puerta, cada 30 min desde las 18:00, 10 pases, último a las 22:30 '
            '— solo hasta el 3 de enero'
            )
        ),
        (
            'Mercado',
            (
            'lado sur de la plaza, hasta las 22:00 (viernes y sábado 22:30), hasta '
            'el 10 de enero'
            )
        ),
        ('Entrada', 'sin entrada, sin reserva, sin app: la plaza es de cualquiera'),
        (
            'Paradas de taxi',
            (
            '23:30–01:00 en la estación de Seúl, Yongsan, Gangnam y Suseo — 17, 18 y '
            '24 de diciembre'
            )
        ),
        (
            'Último bus',
            '01:00 en 87 rutas desde el 17 de diciembre — no los domingos ni festivos'
        ),
        (
            'Resto de la red',
            (
            'normal: la huelga del 10 de diciembre sigue desconvocada y el sindicato '
            'vota del 21 al 23'
            )
        ),
    ],
    'go_h': 'Los dos lugares de hoy y los días de alrededor',
    'go_lead': (
    'Ninguno está en Seúl y los dos abren mañana. El resto del calendario de '
    'invierno va como estaba.'
    ),
    'go': [
        (
            'Jagalchi, Busan',
            (
            'La nave de mariscos de la 1ª planta y el centro de pescado crudo de la '
            '2ª cierran el 1.º, 3.º y 5.º martes de cada mes, y el 15 de diciembre '
            'es el tercero. Se puede comer igual: las calles alrededor del edificio '
            'y los puestos de fuera tienen su propio horario, y casi todos los '
            'restaurantes de fuera del mercado abren. El mercado vuelve a las 05:00 '
            'del 16 y el siguiente cierre es el 29 de diciembre. La estación de '
            'Nampo (línea 1), salida 10, queda a unos 7 minutos a pie.'
            )
        ),
        (
            'Darangswi Oreum, Jeju',
            (
            'El cráter sobre Sehwa-ri ha estado cerrado a los caminantes durante el '
            'periodo otoñal de vigilancia de incendios (1 de noviembre – 15 de '
            'diciembre), que acaba hoy. Desde el 16 de diciembre el sendero vuelve a '
            'abrir: 40 minutos por el borde, con el Hallasan y los oreum de la costa '
            'este a la vista. Vaya temprano: el aparcamiento de abajo es pequeño y '
            'los fines de semana se llena a las 09:00. El bus 711 llega a Sehwa-ri y '
            'desde allí son 20 minutos a pie.'
            )
        ),
        (
            'Si está en Seúl hoy',
            (
            'La plaza no cambia: luces 18:00–23:00, mercado 17:30–22:00, el '
            'observatorio de City Hall abierto hasta las 21:00 un martes. La '
            'llovizna es fina: paraguas para la tarde y una capa de abrigo para los '
            '5–6 °C de la noche.'
            )
        ),
        (
            'Mañana, 16 de diciembre',
            (
            'Los dos lugares abren, pero el miércoles es el día de agua (lluvia, '
            '89%): una sala de palacio, un mercado, el observatorio o un museo '
            'funcionan mejor que un oreum o una azotea.'
            )
        ),
        (
            'Desde el 17 de diciembre',
            (
            'Arranca el plan nocturno de la ciudad —último bus a la 01:00 en 87 '
            'rutas, 168 buses búho, paradas de taxi temporales el 17, 18 y 24 de '
            'diciembre— y ese mismo día Asiana pasa a Korean Air, así que los '
            'billetes premio y las mejoras se congelan de las 00:00 del 17 a las '
            '14:00 del 18.'
            )
        ),
        (
            'El accidente de la línea 1 del 14 de diciembre',
            (
            'Terminó. La catenaria entre Banghak y Changdong se reparó y los trenes '
            'volvieron a circular desde las 21:11 de esa noche; nada en esta página '
            'le pide evitar la línea.'
            )
        ),
        (
            'Dónde comprobarlo',
            (
            'en la página del propio operador antes de salir: la web del mercado de '
            'Busan para Jagalchi y Visit Jeju para el oreum, ambas enlazadas en '
            'Compruebe usted mismo.'
            )
        ),
    ],
    'tl_h': 'Las luces y el mercado, hora a hora',
    'tl': [
        ('17:14', 'Atardecer. El mercado y los escaparates ya iluminan la plaza; la puerta se enciende '
                  'a las 18:00.'),
        ('17:30', 'Abre el mercado en el lado sur: el árbol gigante, artesanía y comida. Viernes y '
                  'sábado hasta las 22:30.'),
        ('18:00', 'Se encienden las luces: primer pase de fachada sobre la puerta y encendido de las '
                  'esculturas.'),
        ('18:00–22:30', 'Un pase cada 30 minutos, diez por noche, el último a las 22:30. Solo hasta el '
                        '3 de enero.'),
        ('21:00–22:00', 'El mirador del Ayuntamiento (plantas 8 y 9) abre hasta las 22:00 viernes y '
                        'sábado, gratis y sin reserva, ascensor junto a la cafetería de robots.'),
        ('22:30', 'Empieza el último pase y cierra el mercado (viernes y sábado).'),
        ('23:00', 'Se apagan las luces. El metro sigue: últimos trenes hacia medianoche.'),
        ('23:30–01:00', 'Paradas de taxi en Seúl, Yongsan, Gangnam y Suseo, con personal en el sitio — '
                        'solo los días 17, 18 y 24 de diciembre.'),
        ('00:00–02:00', 'Autobuses búho (rutas N, de martes a sábado) toda la noche; desde el 17 de '
                        'diciembre, 28 más entre la 01:00 y las 02:00.'),
        ('17–31 dic', 'Último autobús a la 01:00 en 87 rutas por 11 puntos, salvo domingos y festivos.'),
    ],
    'aff_h': 'Qué hay y dónde',
    'aff_lead': 'Un festival, siete sedes, del 11 de diciembre al 31 de enero. Estas cinco están a '
                'menos de 20 minutos a pie de la plaza.',
    'aff': [
        ('Seoul Light Gwanghwamun', 'La puerta de Gwanghwamun y el lado norte de la plaza, 11 dic – '
                                    '10 ene, 18:00–23:00. Seis obras de fachada creadas para el '
                                    'tejado y las puertas del monumento por artistas coreanos e '
                                    'internacionales, y una exposición de esculturas de luz. Tema: '
                                    '«Yunseul, la superficie del tiempo», luz sobre el agua.'),
        ('Mercado de Gwanghwamun', 'Lado sur de la plaza y la franja del parque Sejongno, 11 dic – '
                                   '10 ene, 17:30–22:00, hasta las 22:30 viernes y sábado. Un pueblo '
                                   'de Papá Noel en torno a un árbol gigante: artesanía de pequeños '
                                   'talleres, comida de temporada y zonas para fotos.'),
        ('Mirador del Ayuntamiento', 'Plantas 8 y 9 del Ayuntamiento, gratis y sin reserva: hasta las '
                                     '21:00 de lunes a jueves, hasta las 22:00 viernes y sábado, y '
                                     'abierto los domingos de 10:00 a 21:00 hasta el 9 de febrero. '
                                     'Las luces se ven desde arriba.'),
        ('Festival de farolillos', 'Arroyo Cheonggyecheon, 11 dic – 31 ene, 18:00–23:00, gratis. '
                                   'Farolillos de papel hanji y esculturas de luz junto al agua, a '
                                   'diez minutos a pie hacia el este.'),
        ('Pista de hielo de Seoul Plaza', 'Seoul Plaza, del 18 de diciembre al 9 de febrero, ₩1.000 '
                                          'con patines y casco; de 10:00 a 21:30 de domingo a jueves, '
                                          'hasta las 00:30 viernes y sábado. Abre un viernes, una semana '
                                          'después de las luces.'),
    ],
    'ok_h': 'Volver a casa después de las 23:00',
    'ok': [
        ('Paradas de taxi', 'Estaciones de Seúl, Yongsan, Gangnam y Suseo, de 23:30 a 01:00 '
                                       'los días 17, 18 y 24 de diciembre. Personal del '
                                       'ayuntamiento y del sector ordena la cola, y la parada funciona '
                                       'aunque llueva o nieve.'),
        ('Más taxis', 'La ciudad suma 1.000 taxis para las noches de fin de año y sube la media por '
                      'hora de los jueves y viernes entre las 22:00 y las 02:00 de 23.200 en noviembre '
                      'a 24.200.'),
        ('Último bus a la 01:00', '87 rutas de autobús por 11 puntos — Hongdae, estación de Gangnam, '
                                  'Jongno 2-ga, Yeongdeungpo, Sinchon, Yeoksam, Yeouido, estación de '
                                  'Konkuk, estación de Seúl, Myeongdong y estación de Guro — del 17 '
                                  'al 31 de diciembre. Sin prórroga los domingos ni festivos.'),
        ('Autobuses búho', '14 rutas nocturnas, de 140 a 168 autobuses por noche desde el 17 de '
                           'diciembre, de martes a sábado. Los 28 extra circulan entre la 01:00 y las '
                           '02:00, cuando ya no hay bus normal.'),
        ('Paguen el taxímetro', 'La ciudad multa el cobro abusivo, la negativa y la luz apagada para '
                                'elegir pasajeros de 15:00 a 01:00 hasta el 26 de diciembre en 17 '
                                'puntos de Myeongdong, Hongdae y Gangnam, salvo domingos. Pida el '
                                'recibo; el 120 atiende en inglés.'),
    ],
    'city_h': 'Antes de ir',
    'city_lead': 'Cuatro cosas sobre la plaza.',
    'city': [
        (
            'Es gratis',
            (
            'Ni entrada ni reserva para las luces o el mercado. Lo único que cuesta '
            'dinero es la pista de hielo, ₩1.000 desde el 18 de diciembre.'
            )
        ),
        (
            'Cómo llegar',
            (
            'La estación de Gwanghwamun (línea 5): la salida 9 da a la plaza y la 7 '
            'a su extremo sur, y el pasaje Haechi Madang cruza bajo la calle, algo '
            'que se agradece una noche fría. Gwanghwamun (línea 3) y City Hall '
            '(líneas 1 y 2) quedan a una parada. Los 109 lugares verificados están '
            'en un solo mapa.'
            )
        ),
        (
            'Cuánta gente',
            (
            'Los fines de semana son lo más lleno; entre semana después de las 20:00 '
            'hay menos gente. Seúl publica la ocupación en directo de Gwanghwamun y '
            'Deoksugung en su portal de datos.'
            )
        ),
        (
            'Qué ponerse',
            (
            'De 5 a 6 °C durante la noche, seco tras la llovizna de la tarde. La '
            'plaza está a cielo abierto y el viento baja por Sejong-daero: capa de '
            'abrigo, guantes y calzado para estar de pie.'
            )
        ),
    ],
    'wx_h': 'Seúl hoy: gris, 8 °C, llovizna',
    'wx_b': (
    'Nublado todo el día: 8 °C en el momento más cálido, hacia las 15:00, 3 °C antes '
    'del amanecer y 5–6 °C por la noche, con llovizna a ratos por la tarde —35% de '
    'probabilidad en el día y sin aguacero—. El miércoles es el día de agua (lluvia, '
    '89%) y el jueves también (91%); después se despeja y llega el frío, 3 °C el '
    'viernes y 1 °C el sábado. El sol se pone a las 17:14 y sale a las 07:39, así '
    'que las luces siguen encendiéndose con el cielo ya oscuro.'
    ),
    'act_h': 'Tres casos — cómo están ahora',
    'act': [
        (
            'Hoy en Seúl',
            (
            'La plaza no cambia. Luces 18:00–23:00, mercado 17:30–22:00, '
            'observatorio hasta las 21:00. Línea 5 hasta Gwanghwamun; paraguas para '
            'la llovizna de la tarde y abrigo para la noche.'
            )
        ),
        (
            'Busan, el mercado hoy',
            (
            'La nave de la 1ª planta y el centro de la 2ª están cerrados. La opción '
            'del día son las calles alrededor del edificio, los puestos de fuera y '
            'los restaurantes del mercado: el mercado vuelve a las 05:00 de mañana y '
            'el 29 de diciembre es el siguiente cierre.'
            )
        ),
        (
            'Jeju, el oreum mañana',
            (
            'Desde el 16 de diciembre el sendero está abierto. Suba antes de las '
            '09:00, lleve agua y una capa cortavientos —el borde está expuesto— y '
            'mire Visit Jeju la mañana de la salida, porque una racha seca puede '
            'alargar un cierre local.'
            )
        ),
    ],
    'free_h': 'Planear la noche gratis',
    'free_lead': 'Sin cuenta, sin pago y sin instalar nada.',
    'free': [
        ('La ruta de esta noche, parada a parada', L('es', 'dayroute')),
        ('El mapa del metro con tarifas', L('es', 'transit')),
        ('Del aeropuerto al hotel: tiempo y tarifa', L('es', 'calc')),
        ('Dónde sigue abierto de noche en Seúl', L('es', 'night')),
        ('Qué está abierto cerca de ti — 109 lugares verificados', L('es', 'nearby')),
    ],
    'chk_h': 'Compruébelo usted',
    'chk': [
        (
            'Mercado de Jagalchi',
            'https://www.bisco.or.kr/jagalchimarket/',
            'la web del propio mercado de Busan: plantas, horario y día de cierre.'
        ),
        (
            'Visit Jeju — Darangswi Oreum',
            'https://www.visitjeju.net/',
            'la ficha del oreum y los avisos de entrada vigentes.'
        ),
        (
            'Servicio Forestal de Corea',
            'https://www.forest.go.kr/',
            (
            'el periodo de vigilancia de incendios y el mapa de senderos cerrados, '
            'del organismo que lo fija.'
            )
        ),
        (
            'Seoul Winter Festival',
            'https://winterfestival.co.kr/en/',
            'el programa oficial y el horario de cada sede.'
        ),
        (
            'Seoul Light Gwanghwamun',
            'https://www.seoullightgwanghwamun.com/en',
            'la web del festival: las obras y los pases.'
        ),
        (
            'Nivel de gente en vivo',
            'https://data.seoul.go.kr/SeoulRtd/map',
            (
            'el mapa de afluencia en tiempo real de Seúl para Gwanghwamun y '
            'Deoksugung.'
            )
        ),
        (
            'KORAIL',
            'https://www.korail.com/',
            (
            'los avisos oficiales; el centro de atención es el 1588-7788 y el '
            'personal de estación habla inglés.'
            )
        ),
        (
            'TOPIS',
            'https://topis.seoul.go.kr/',
            (
            'llegadas de bus, rutas de bus búho y tráfico, del centro de tráfico de '
            'la ciudad.'
            )
        ),
        (
            'Ayuntamiento de Seúl, en inglés',
            'https://english.seoul.go.kr/',
            (
            'los avisos del consistorio; el 120 atiende en inglés y la línea '
            'turística 1330 funciona 24 horas.'
            )
        ),
    ],
    'faq_h': 'Preguntas frecuentes',
    'faq': [
        (
            '¿Está abierto hoy el mercado de Jagalchi?',
            (
            'No. La nave de mariscos de la 1ª planta y el centro de pescado crudo de '
            'la 2ª cierran el 1.º, 3.º y 5.º martes de cada mes, y el 15 de '
            'diciembre es el tercer martes de diciembre. Reabre el miércoles 16 a '
            'las 05:00; el siguiente cierre es el 29 de diciembre. Las tiendas de '
            'las calles de alrededor tienen su horario y pueden estar abiertas.'
            )
        ),
        (
            '¿Puedo subir hoy a Darangswi Oreum?',
            (
            'Hoy no: la restricción de entrada del periodo otoñal de incendios llega '
            'hasta el 15 de diciembre y el sendero abre el 16. El periodo lo fija '
            'cada año el Servicio Forestal de Corea —del 1 de noviembre al 15 de '
            'diciembre en 2026— y una provincia puede alargar un cierre local con '
            'tiempo seco, así que confirme en Visit Jeju o en el 064-740-6000 antes '
            'de un viaje largo.'
            )
        ),
        (
            '¿Hace falta entrada para las luces?',
            (
            'No. Seoul Light Gwanghwamun y el mercado de Gwanghwamun son gratis y '
            'sin reserva: se entra andando a la plaza. Solo cobra la pista de hielo '
            'de Seoul Plaza, ₩1,000, y abre el 18 de diciembre.'
            )
        ),
        (
            '¿A qué hora conviene ir?',
            (
            'A las 18:00, al primer pase de la fachada, cuando se enciende la '
            'puerta. Entre semana después de las 20:00 hay menos gente; las noches '
            'del viernes y el sábado son las más llenas y el mercado aguanta hasta '
            'las 22:30.'
            )
        ),
        (
            '¿La fachada se ve todas las noches?',
            (
            'Cada noche desde las 18:00, cada 30 minutos, diez pases con el último a '
            'las 22:30, pero solo hasta el 3 de enero. Del 4 al 10 de enero siguen '
            'las esculturas de luz y el mercado, sin la fachada.'
            )
        ),
        (
            '¿Cómo vuelvo después de las luces?',
            (
            'El metro funciona hasta cerca de medianoche. Después, un taxi en la '
            'parada temporal —23:30–01:00 los días 17, 18 y 24 de diciembre en la '
            'estación de Seúl, Yongsan, Gangnam y Suseo— o un bus búho, de martes a '
            'sábado.'
            )
        ),
        (
            '¿Los autobuses llegan de verdad a la 01:00?',
            (
            'Del 17 al 31 de diciembre, sí: en las 87 rutas que pasan por 11 nodos, '
            'el último bus llega al nodo antes de la 01:00. No los domingos ni '
            'festivos, y la extensión empieza el 17, no antes.'
            )
        ),
        (
            '¿Puedo pagar el taxi con tarjeta?',
            (
            'Casi todos los taxis de Seúl aceptan tarjeta y el taxímetro es el '
            'precio. Una tarifa fija, o más que el taxímetro, es lo que la ciudad '
            'multa hasta el 26 de diciembre: apunte la matrícula y llame al 120.'
            )
        ),
        (
            '¿Merece la pena salir con este tiempo?',
            (
            'A la plaza, sí: la llovizna es fina y para a ratos, las luces funcionan '
            'con cualquier cielo y 8 °C por la tarde es suave para diciembre. El día '
            'de agua es el miércoles; el mercado y el observatorio son entonces el '
            'plan seco.'
            )
        ),
        (
            '¿Sigue la huelga de trenes?',
            (
            'No. La huelga prevista para el 10 de diciembre se desconvocó a las '
            '23:55 del 9 y desde entonces todos los trenes van con su horario '
            'normal; el accidente de la línea 1 al norte de Changdong, del 14 de '
            'diciembre, se reparó esa misma noche. El sindicato vota el acuerdo del '
            '21 al 23 de diciembre, así que un aviso nuevo es posible; esta página '
            'lo llevaría.'
            )
        ),
        (
            '¿Necesito un K-ETA para entrar en Corea?',
            (
            'No desde los países cubiertos por la exención temporal, y esa exención '
            'llega ahora al 31 de diciembre de 2027, ampliada por el Ministerio de '
            'Justicia el 23 de noviembre. Si entra sin K-ETA, presente una e-Arrival '
            'card en los tres días previos a la llegada; un K-ETA válido la '
            'sustituye.'
            )
        ),
        (
            '¿Y si llueve o nieva?',
            (
            'Las luces siguen y la ciudad mantiene las paradas de taxi también con '
            'lluvia o nieve. El mercado es al aire libre; las arcadas de '
            'Cheonggyecheon y el observatorio de City Hall son el plan seco.'
            )
        ),
    ],
    'src_h': 'De dónde viene',
    'src': [
        (
            '15 dic',
            'Corporación de Instalaciones de Busan — mercado de Jagalchi',
            'https://www.bisco.or.kr/jagalchimarket/sub/sub02/sub02_1/',
            (
            'la nave de mariscos de la 1ª planta y el centro de pescado crudo de la '
            '2ª cierran el 1.º, 3.º y 5.º martes de cada mes; el mercado abre '
            '05:00–22:00'
            )
        ),
        (
            '15 dic',
            'Visit Busan',
            'https://www.visitbusan.net/index.busan?lang_cd=ko&menuCd=DOM_000000201003001000&uc_seq=412',
            (
            'cerrado el 1.º, 3.º y 5.º martes, 05:00–22:00; la dirección (52 '
            'Jagalchihaean-ro) y el teléfono 051-245-2594'
            )
        ),
        (
            '15 dic',
            'Visit Jeju',
            'https://www.visitjeju.net/',
            (
            'Darangswi Oreum y los avisos de entrada a los oreum; el sendero reabre '
            'el 16 de diciembre'
            )
        ),
        (
            '22 oct',
            'Servicio Forestal de Corea, aviso 2026-418',
            'https://www.forest.go.kr/',
            (
            'el periodo otoñal de vigilancia de incendios de 2026: del 1 de '
            'noviembre al 15 de diciembre (45 días), con prohibición de entrada en '
            'los senderos cerrados'
            )
        ),
        (
            '10 dic, 16:44',
            'Ayuntamiento de Seúl — naesohnan',
            'https://mediahub.seoul.go.kr/archives/2020319',
            (
            'Seoul Light Gwanghwamun 11 dic – 10 ene, 18:00–23:00; fachada cada 30 '
            'minutos desde las 18:00, diez pases, último a las 22:30, hasta el 3 de '
            'enero; observatorio de City Hall de noche 11 dic – 9 feb, domingos '
            'incluidos'
            )
        ),
        (
            '10 dic, 16:08',
            'Ayuntamiento de Seúl — naesohnan',
            'https://mediahub.seoul.go.kr/archives/2020321',
            (
            'el plan nocturno de fin de año: 1.000 taxis más, paradas temporales en '
            'cuatro estaciones 23:30–01:00 los días 11, 17, 18 y 24 de diciembre, 87 '
            'rutas de bus hasta la 01:00 del 17 al 31, buses búho de 140 a 168, la '
            'campaña contra el cobro abusivo del 7 al 26 de diciembre'
            )
        ),
        (
            '10 dic',
            'Seoul Winter Festival',
            'https://english.seoul.go.kr/2026-seoul-winter-festival/',
            (
            'las siete sedes y sus fechas; mercado de Gwanghwamun 17:30–22:00, hasta '
            'las 22:30 viernes y sábado'
            )
        ),
        (
            '10 dic',
            'Seoul Winter Festival — programas',
            'https://winterfestival.co.kr/en/program-festivals',
            (
            'el horario oficial de cada sede (18:00–23:00 para las luces) y los '
            '₩1,000 de la pista de hielo'
            )
        ),
        (
            '{src_short_es}, {time}',
            'Apple Weather',
            'https://developer.apple.com/weatherkit/data-source-attribution/',
            (
            'el pronóstico de Seúl para hoy: nubes, 8 °C de máxima y 3 °C de mínima, '
            'llovizna a ratos, lluvia el miércoles'
            )
        ),
        (
            '23 nov',
            'Portal K-ETA — Ministerio de Justicia',
            'https://www.k-eta.go.kr/portal/board/viewboarddetail.do?bbsSn=332884&locale=en',
            (
            'la exención temporal del K-ETA ampliada al 31 de diciembre de 2027 y la '
            'e-Arrival card para quien entra sin ella'
            )
        ),
        (
            '5 nov',
            'Organización de Turismo de Corea',
            'https://english.visitkorea.or.kr/',
            (
            '30% de descuento en taxis del aeropuerto pedidos por app, del 5 de '
            'noviembre al 31 de diciembre de 2026; k.ride o GoHanpass, código en el '
            'cartel de los siete puntos Ride App Pickup'
            )
        ),
    ],
    'foot': ('Korea Travel Bible · gratis, sin cuenta y sin enlaces de afiliado en esta página. '
             'Si el ayuntamiento o el organizador dicen otra cosa, mandan ellos.'),
}

CSS = """
:root{--ink:#2b2620;--ink2:#5c5348;--line:#ece3d7;--bg:#fcfaf7;--card:#fff;
--brand:#3f6b55;--amber:#8a5a12;--amberbg:#fdf6e6;--hot:#b8421b;--hotbg:#fdf0ea;--ok:#14563a;--okbg:#eef4ec}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-size:16px;line-height:1.62;
font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Hiragino Sans","Hiragino Kaku Gothic ProN","PingFang TC","PingFang SC","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased}
img{max-width:100%;height:auto}
a{color:#14563a}
.wrap{max-width:620px;margin:0 auto;padding:0 14px}
header{background:linear-gradient(168deg,#fdf9f3 0%,#faf1e5 58%,#f6e9d8 100%);border-bottom:1px solid #f0e4d3;padding:15px 0 14px}
.brandrow{display:flex;align-items:center;gap:8px;margin:0 0 6px}
.brandrow>a{flex:0 0 auto;display:block}
.brandrow img{flex:0 0 auto;width:46px;height:46px;border-radius:50%;background:#fcfaf7;border:1px solid #eadbc7}
.kicker{font-size:11px;letter-spacing:.09em;text-transform:uppercase;color:#a9512c;font-weight:800;line-height:1.4}
h1{font-size:22px;line-height:1.3;margin:6px 0 6px;letter-spacing:-.01em}
header p{margin:0;font-size:13.4px;line-height:1.5;color:var(--ink2)}
main{padding:14px 0 26px}
section{margin:0 0 15px}
h2{font-size:16.5px;line-height:1.35;margin:0 0 8px;display:flex;gap:8px;align-items:baseline}
h2 .n{flex:0 0 auto;display:inline-flex;align-items:center;justify-content:center;width:21px;height:21px;border-radius:50%;
background:var(--brand);color:#fff;font-size:11.5px;font-weight:800}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 13px}
.status{border:1.5px solid #f0d6bd;border-left:5px solid var(--hot);background:#fffdf9;border-radius:14px;padding:12px 13px}
.badge{display:inline-block;margin:0 0 7px;padding:3px 9px;border-radius:999px;background:var(--hotbg);
color:#8d3413;font-size:10.8px;font-weight:800;letter-spacing:.04em}
.status.calm{border:1.5px solid #cfe3d6;border-left:5px solid var(--ok);background:#fbfdfa}
.status.calm .badge{background:var(--okbg);color:#14563a}
.status .sb{margin:0 0 9px;font-size:14.6px;line-height:1.5;font-weight:600}
.rows{margin:0;padding:0}
.row{display:grid;grid-template-columns:6.4em minmax(0,1fr);gap:8px;padding:6px 0;border-bottom:1px dotted #eadfd0;font-size:13.2px;line-height:1.48}
.row:last-child{border-bottom:0}
.row dt{margin:0;font-weight:800;color:#6b4a2a;font-size:12.1px}
.row dd{margin:0}
.tl{list-style:none;margin:0;padding:0 0 0 12px;border-left:2px solid #e6d9c6}
.tl li{position:relative;padding:0 0 11px 2px}
.tl li:last-child{padding-bottom:0}
.tl li:before{content:"";position:absolute;left:-18px;top:7px;width:8px;height:8px;border-radius:50%;background:#c9b79c;border:2px solid #fcfaf7}
.tl .d{display:block;font-size:11.8px;font-weight:800;color:var(--amber);letter-spacing:.01em}
.tl .t{display:block;font-size:13.4px;line-height:1.5}
.lead{margin:0 0 9px;font-size:12.9px;line-height:1.5;color:var(--ink2)}
.list{list-style:none;margin:0;padding:0}
.list li{padding:8px 0 8px 11px;border-bottom:1px dotted #eadfd0}
.list li:last-child{border-bottom:0;padding-bottom:0}
.list li:first-child{padding-top:0}
.list .nm{display:block;font-size:13.6px;font-weight:800;line-height:1.4}
.list .tx{display:block;font-size:13.2px;line-height:1.5;color:#3d362e}
.aff li{border-left:3px solid #f0d6bd;padding-left:9px;margin-bottom:2px}
.ok li{border-left:3px solid #cfe3d6;padding-left:9px;margin-bottom:2px}
.wx{border:1px solid #d8e2ea;border-left:5px solid #4a7c95;border-radius:14px;background:#f6fafc;padding:11px 13px}
.wx h2{font-size:15.5px;margin:0 0 4px}
.wx p{margin:0;font-size:13.3px;line-height:1.5}
.wx .attr{display:block;margin:7px 0 0;font-size:10.8px;color:#6b6257}
.wx .attr a{color:#6b6257}
.act{list-style:none;margin:0;padding:0;counter-reset:a}
.act li{counter-increment:a;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:11px 13px;margin:0 0 8px}
.act li:last-child{margin-bottom:0}
.act .nm{display:block;font-size:14px;font-weight:800;line-height:1.4;margin:0 0 3px}
.act .nm:before{content:counter(a) ". ";color:var(--brand)}
.act .tx{display:block;font-size:13.2px;line-height:1.5;color:#3d362e}
.links{display:flex;flex-direction:column;gap:7px}
.links a{display:block;padding:11px 13px;border-radius:12px;background:#fff;border:1px solid #cfe3d6;
text-decoration:none;color:var(--ok);font-size:13.6px;font-weight:800;line-height:1.4}
.links a:after{content:" →";color:#8aa79a}
.chk{list-style:none;margin:0;padding:0}
.chk li{padding:7px 0;border-bottom:1px dotted #eadfd0;font-size:13.2px;line-height:1.5}
.chk li:last-child{border-bottom:0;padding-bottom:0}
.chk a{font-weight:800}
.chk .tx{display:block;font-size:12.7px;color:#4a4137}
details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:0 0 7px}
details summary{font-size:13.5px;font-weight:800;cursor:pointer;list-style:none;line-height:1.45}
details summary::-webkit-details-marker{display:none}
details summary:after{content:"＋";float:right;color:var(--amber);font-weight:800}
details[open] summary:after{content:"−"}
details p{margin:7px 0 0;font-size:13.1px;color:#4a4137;line-height:1.55}
.src{list-style:none;margin:0;padding:0;font-size:12.2px;line-height:1.5;color:#4a4137}
.src li{padding:6px 0;border-bottom:1px dotted #eadfd0}
.src li:last-child{border-bottom:0}
.src .d{font-weight:800;color:var(--amber);margin-right:5px}
.src a{color:#14563a}
.more{margin:16px 0 0;display:flex;flex-wrap:wrap;gap:7px}
.more a{font-size:12.4px;font-weight:700;padding:7px 11px;border:1px solid #e2d5c2;border-radius:999px;
background:#fffdfa;text-decoration:none;color:#3f3a33}
footer{margin:20px 0 0;padding:13px 0 26px;border-top:1px solid var(--line);font-size:11.7px;line-height:1.6;color:#6b6257}
footer .stamp{display:block;margin:0 0 6px;font-weight:800;color:#14563a}
@media(max-width:400px){
  h1{font-size:20px}
  .row{grid-template-columns:5.9em minmax(0,1fr);font-size:12.8px}
  .list .tx,.act .tx{font-size:12.9px}
}
"""

GA4 = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-LZJCQWM2YS"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  if (!/[?&]qa=1(?:&|$)/.test(location.search)) gtag('config', 'G-LZJCQWM2YS');
</script>"""


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
             .replace('"', '&quot;'))


def plain(s):
    """Copy carries <b> in a few places; keep it, escape only quotes."""
    return s.replace('"', '&quot;')


def fill(s):
    """A date in the copy is a placeholder ({en_day}, {cjk_day}, {time} …), never typed
    in by hand, so changing the check date changes the headline with it."""
    if '{' not in s:
        return s
    return s.format(**STAMP)


def build_page(lang):
    p = PAGES[lang]
    canon = (CN_HOST + '/alerts/') if lang == 'cn' else (BASE + f'/{lang}/alerts/')
    head = []
    head.append('<!DOCTYPE html>')
    head.append(f'<html lang="{p["lang_attr"]}">')
    head.append('<head>')
    head.append('<meta charset="utf-8">')
    if lang != 'cn':
        head.append('<!-- Google tag (gtag.js) — GA4 stream "Korea Travel Bible (koreatravelbible.com)" -->')
        head.append(GA4)
    head.append('<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">')
    head.append('<meta name="theme-color" content="#fcfaf7">')
    head.append('<meta name="robots" content="index,follow,max-image-preview:large">')
    head.append(f'<title>{esc(p["title"])}</title>')
    head.append(f'<meta name="description" content="{esc(p["desc"])}">')
    head.append('<link rel="icon" href="../../favicon.ico" sizes="any">')
    head.append('<link rel="apple-touch-icon" sizes="180x180" href="../../icons/apple-touch-icon.png">')
    head.append(f'<link rel="canonical" href="{canon}">')
    for hl, href in HREFLANG:
        head.append(f'<link rel="alternate" hreflang="{hl}" href="{href}">')
    head.append(f'<link rel="alternate" type="application/rss+xml" title="Korea Travel Bible — travel alerts" href="{BASE}/alerts/feed.xml">')
    head.append(f'<meta property="og:title" content="{esc(p["title"])}">')
    head.append(f'<meta property="og:description" content="{esc(p["desc"])}">')
    head.append('<meta property="og:type" content="article">')
    head.append(f'<meta property="og:url" content="{canon}">')
    head.append(f'<meta property="og:locale" content="{p["locale"]}">')
    head.append('<meta name="twitter:card" content="summary">')
    if lang != 'cn':
        import json as _json
        ld = {
            '@context': 'https://schema.org',
            '@graph': [
                {'@type': 'WebPage', 'name': p['title'], 'url': canon,
                 'description': p['desc'], 'inLanguage': p['lang_attr'],
                 'datePublished': PUB_DATE, 'dateModified': STAMP_DATE,
                 'isAccessibleForFree': True,
                 'publisher': {'@type': 'Organization', 'name': 'Korea Travel Bible'},
                 'about': ['Seoul Light Gwanghwamun', 'Gwanghwamun Market',
                           'Seoul late-night buses and taxis']},
                {'@type': 'FAQPage', 'inLanguage': p['lang_attr'],
                 'mainEntity': [{'@type': 'Question', 'name': q,
                                 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                for q, a in p['faq']]},
            ],
        }
        head.append('<script type="application/ld+json">')
        head.append(_json.dumps(ld, ensure_ascii=False, indent=1))
        head.append('</script>')
    head.append('<style>' + CSS.strip() + '</style>')
    head.append('</head>')

    b = []
    b.append('<body>')
    b.append('<header><div class="wrap">')
    b.append(f'  <div class="brandrow"><a href="/" aria-label="Korea Travel Bible">'
             f'<img src="../../assets/seori-logo.png" alt="" width="46" height="46" decoding="async"></a>'
             f'<div class="kicker">{esc(p["kicker"])}</div></div>')
    b.append(f'  <h1>{esc(fill(p["h1"]))}</h1>')
    b.append(f'  <p>{esc(fill(p["sub"]))}</p>')
    b.append('</div></header>')
    b.append('<main class="wrap">')

    # status
    b.append('<section class="status%s">' % (' calm' if p.get('calm') else ''))
    b.append(f'  <p class="badge">{esc(p["badge"])}</p>')
    b.append(f'  <p class="sb">{plain(p["status_b"])}</p>')
    b.append('  <dl class="rows">')
    for k, v in p['status_rows']:
        b.append(f'<div class="row"><dt>{esc(k)}</dt><dd>{plain(v)}</dd></div>')
    b.append('  </dl>')
    b.append('</section>')

    # the disruption, station by station — only the issues that carry one
    if p.get('go'):
        b.append('<section>')
        b.append(f'  <h2>🚉 {esc(p["go_h"])}</h2>')
        b.append('  <div class="card">')
        b.append(f'    <p class="lead">{plain(p["go_lead"])}</p>')
        b.append('    <ul class="list aff">')
        for nm, tx in p['go']:
            b.append(f'      <li><span class="nm">{esc(nm)}</span><span class="tx">{plain(tx)}</span></li>')
        b.append('    </ul>')
        b.append('  </div>')
        b.append('</section>')

    # timeline
    b.append('<section>')
    b.append(f'  <h2><span class="n">1</span>{esc(p["tl_h"])}</h2>')
    b.append('  <ul class="tl">')
    for d, t in p['tl']:
        b.append(f'    <li><span class="d">{esc(d)}</span><span class="t">{plain(t)}</span></li>')
    b.append('  </ul>')
    b.append('</section>')

    # affected
    b.append('<section>')
    b.append(f'  <h2><span class="n">2</span>{esc(p["aff_h"])}</h2>')
    b.append('  <div class="card">')
    b.append(f'    <p class="lead">{plain(p["aff_lead"])}</p>')
    b.append('    <ul class="list aff">')
    for nm, tx in p['aff']:
        b.append(f'      <li><span class="nm">{esc(nm)}</span><span class="tx">{plain(tx)}</span></li>')
    b.append('    </ul>')
    b.append('  </div>')
    b.append('</section>')

    # normal
    b.append('<section>')
    b.append(f'  <h2><span class="n">3</span>{esc(p["ok_h"])}</h2>')
    b.append('  <div class="card">')
    b.append('    <ul class="list ok">')
    for nm, tx in p['ok']:
        b.append(f'      <li><span class="nm">{esc(nm)}</span><span class="tx">{plain(tx)}</span></li>')
    b.append('    </ul>')
    b.append('  </div>')
    b.append('</section>')

    # what the city adds
    b.append('<section>')
    b.append(f'  <h2>🏙 {esc(p["city_h"])}</h2>')
    b.append('  <div class="card">')
    b.append(f'    <p class="lead">{plain(p["city_lead"])}</p>')
    b.append('    <ul class="list ok">')
    for nm, tx in p['city']:
        b.append(f'      <li><span class="nm">{esc(nm)}</span><span class="tx">{plain(tx)}</span></li>')
    b.append('    </ul>')
    b.append('  </div>')
    b.append('</section>')

    # weather
    b.append('<section class="wx">')
    b.append(f'  <h2>☔ {esc(p["wx_h"])}</h2>')
    b.append(f'  <p>{plain(p["wx_b"])}</p>')
    b.append(f'  <span class="attr">{WX_ATTR}</span>')
    b.append('</section>')

    # actions
    b.append('<section>')
    b.append(f'  <h2><span class="n">4</span>{esc(p["act_h"])}</h2>')
    b.append('  <ol class="act">')
    for nm, tx in p['act']:
        b.append(f'    <li><span class="nm">{esc(nm)}</span><span class="tx">{plain(tx)}</span></li>')
    b.append('  </ol>')
    b.append('</section>')

    # free
    b.append('<section>')
    b.append(f'  <h2><span class="n">5</span>{esc(p["free_h"])}</h2>')
    b.append(f'  <p class="lead">{plain(p["free_lead"])}</p>')
    b.append('  <div class="links">')
    for label, href in p['free']:
        b.append(f'    <a href="{esc(href)}">{esc(label)}</a>')
    b.append('  </div>')
    b.append('</section>')

    # check
    b.append('<section>')
    b.append(f'  <h2>{esc(p["chk_h"])}</h2>')
    b.append('  <div class="card">')
    b.append('    <ul class="chk">')
    for label, href, tx in p['chk']:
        b.append(f'      <li><a href="{esc(href)}" rel="noopener">{esc(label)}</a> ↗'
                 f'<span class="tx">{plain(tx)}</span></li>')
    b.append('    </ul>')
    b.append('  </div>')
    b.append('</section>')

    # faq
    b.append('<section>')
    b.append(f'  <h2>{esc(p["faq_h"])}</h2>')
    for q, a in p['faq']:
        b.append(f'  <details><summary>{esc(q)}</summary><p>{plain(a)}</p></details>')
    b.append('</section>')

    # sources
    b.append('<section>')
    b.append(f'  <h2>{esc(p["src_h"])}</h2>')
    b.append('  <ul class="src">')
    for d, name, url, tx in p['src']:
        b.append(f'    <li><span class="d">{esc(fill(d))}</span><a href="{esc(url)}" rel="noopener">{esc(name)}</a>'
                 f' — {plain(tx)}</li>')
    b.append('  </ul>')
    b.append('</section>')

    b.append(f'<div class="more"><a href="{L(lang, "home")}">Korea Travel Bible</a>'
             f'<a href="{L(lang, "nearby")}">109 verified places</a>'
             f'<a href="{BASE}/alerts/feed.xml">RSS</a></div>')
    b.append('<footer>')
    b.append(f'  <span class="stamp">{STAMP_DATE} {STAMP_TIME} KST</span>')
    b.append(f'  <p style="margin:0 0 4px">{plain(p["foot"])}</p>')
    b.append('</footer>')
    b.append('</main>')
    b.append('</body>')
    b.append('</html>')
    return '\n'.join(head + b) + '\n'


REDIRECT = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<title>Travel alerts for Korea — Korea Travel Bible</title>
<link rel="canonical" href="https://koreatravelbible.com/en/alerts/">
<link rel="alternate" hreflang="en" href="https://koreatravelbible.com/en/alerts/">
<link rel="alternate" hreflang="ja" href="https://koreatravelbible.com/ja/alerts/">
<link rel="alternate" hreflang="zh-Hant" href="https://koreatravelbible.com/tw/alerts/">
<link rel="alternate" hreflang="zh-Hans" href="https://cn.koreatravelbible.com/alerts/">
<link rel="alternate" hreflang="es" href="https://koreatravelbible.com/es/alerts/">
<link rel="alternate" hreflang="x-default" href="https://koreatravelbible.com/en/alerts/">
<meta http-equiv="refresh" content="0; url=/en/alerts/">
<style>
body{margin:0;background:#fcfaf7;color:#2b2620;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"PingFang SC","Microsoft YaHei",sans-serif;line-height:1.6}
main{max-width:520px;margin:0 auto;padding:48px 18px}
h1{font-size:20px;line-height:1.35;margin:0 0 8px}
p{color:#5c5348;font-size:14px;margin:0 0 16px}
ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
a{display:inline-block;padding:10px 15px;border-radius:999px;background:#fff;border:1px solid #cfe3d6;color:#14563a;text-decoration:none;font-weight:700;font-size:14px}
</style>
</head>
<body>
<main>
<h1>Korea Travel Bible — travel alerts</h1>
<p>Taking you to the English edition. Other languages:</p>
<ul>
<li><a href="/ja/alerts/">日本語</a></li>
<li><a href="/tw/alerts/">繁體中文</a></li>
<li><a href="/cn/alerts/">简体中文</a></li>
<li><a href="/es/alerts/">Español</a></li>
</ul>
</main>
</body>
</html>
"""

FEED = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>Korea Travel Bible — travel alerts</title>
  <link>https://koreatravelbible.com/en/alerts/</link>
  <atom:link href="https://koreatravelbible.com/alerts/feed.xml" rel="self" type="application/rss+xml"/>
  <description>Announced strikes, closures, accidents and same-day changes that affect a trip to Korea. Checked each morning at 06:30 KST, and again when something breaks: the newest check is the newest item.</description>
  <language>en</language>
  <lastBuildDate>{rss_date}</lastBuildDate>
  <item>
    <title>Line 1 runs again between Changdong and Uijeongbu from 21:11</title>
    <link>https://koreatravelbible.com/en/alerts/</link>
    <guid isPermaLink="true">https://koreatravelbible.com/en/alerts/</guid>
    <pubDate>{rss_date}</pubDate>
    <category>seoul</category>
    <description>KORAIL finished the repair and trains started running again between Changdong and Uijeongbu in both directions at 21:11 on 14 December, 4 hours 36 minutes after a moving company's ladder truck came down on the overhead line between Banghak and Changdong at 16:35 and cut the power. All seven stations are open, including Banghak, Dobong, Dobongsan, Mangwolsa and Hoeryong, and nobody was hurt. Line 1 south of Changdong, the Gyeongwon line north of Uijeongbu, the Airport Railroad to Gimpo and Incheon and lines 2 to 9 ran normally throughout; tomorrow's first trains run to the usual timetable. Gwanghwamun's lights and market are on tonight as planned.</description>
  </item>
</channel>
</rss>
""".replace('{rss_date}', RSS_DATE)

SITEMAP_BLOCK = """  <url>
    <loc>{loc}</loc>
    <lastmod>{mod}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.95</priority>
{xalts}  </url>
"""


def sitemap_xalts():
    lines = []
    for hl, href in HREFLANG:
        lines.append(f'    <xhtml:link rel="alternate" hreflang="{hl}" href="{href}"/>\n')
    return ''.join(lines)


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(text)
    return full


def update_main_sitemap():
    path = os.path.join(ROOT, 'sitemap.xml')
    with open(path, encoding='utf-8') as f:
        xml = f.read()
    before = xml
    for lang in ('en', 'ja', 'tw', 'es'):
        loc = f'{BASE}/{lang}/alerts/'
        if f'<loc>{loc}</loc>' in xml:
            # an existing entry keeps its URL; only the lastmod is re-stamped
            xml = re.sub(r'(<loc>' + re.escape(loc) + r'</loc>\s*<lastmod>)[^<]*(</lastmod>)',
                         lambda m: m.group(1) + STAMP_DATE + m.group(2), xml, count=1)
            continue
        block = SITEMAP_BLOCK.format(loc=loc, mod=STAMP_DATE, xalts=sitemap_xalts())
        xml = xml.replace('</urlset>', block + '</urlset>')
    # A stale lastmod is the bug this guards against: re-stamping alone changes the
    # file, so compare the text rather than tracking only added blocks.
    if xml != before:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(xml)
        return True
    return False


def check(lang, html):
    errs = []
    p = PAGES[lang]
    tb = len(p['title'].encode('utf-8'))
    if tb > 70:
        errs.append(f'{lang}: title {tb} bytes > 70')
    if len(p['desc']) > 160:
        errs.append(f'{lang}: description {len(p["desc"])} chars > 160')
    if lang != 'cn' and re.search(r'[\uac00-\ud7a3]', html):
        errs.append(f'{lang}: Hangul on a non-Korean page')
    if lang == 'cn':
        n = html.count('<script')
        if n:
            errs.append(f'cn: {n} <script> tags, must be 0')
        for bad in ('fonts.googleapis', 'fonts.gstatic', 'cdn.', 'unpkg', 'jsdelivr',
                    'googletagmanager', 'tp-em.com', 'klook', 'kkday', 'airalo.com'):
            if bad in html.lower():
                errs.append(f'cn: external/affiliate reference "{bad}"')
    for bad in ('klook.com', 'kkday.com', 'airalo', 'tp-em.com', 'travelpayouts',
                'partner_id', 'aid=143459', 'ktbweek20'):
        if bad in html.lower():
            errs.append(f'{lang}: affiliate reference "{bad}" on a crisis page')
    return errs


STAMP_RE = re.compile(r'<span class="stamp">(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}) KST</span>')


def disk_stamp():
    """The check stamp already written on the English page, or None.

    --check rebuilds with this stamp instead of the clock, so a file built at 07:40
    still verifies at 09:15: what --check answers is "is the page on disk what this
    copy builds", not "was it built this minute". --check-fresh answers the other
    question, and it is the one that catches yesterday's page.
    """
    full = os.path.join(ROOT, PAGES['en']['path'])
    if not os.path.exists(full):
        return None
    with open(full, encoding='utf-8') as f:
        m = STAMP_RE.search(f.read())
    if not m:
        return None
    return datetime.strptime(m.group(1) + ' ' + m.group(2), '%Y-%m-%d %H:%M').replace(tzinfo=KST)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true',
                    help='write nothing; fail if a page differs from this copy (built with the stamp on disk)')
    ap.add_argument('--check-fresh', action='store_true',
                    help='write nothing; fail (exit 3) if the page on disk is not stamped today in KST')
    ap.add_argument('--checked-at', metavar='ISO',
                    help='pin the check time, e.g. 2026-12-14T07:40+09:00 (default: now in KST)')
    args = ap.parse_args()

    today = datetime.now(KST).date()
    if args.checked_at:
        set_stamp(datetime.fromisoformat(args.checked_at))
    elif args.check or args.check_fresh:
        on_disk = disk_stamp()
        if on_disk:
            set_stamp(on_disk)
    global STAMP_DATE, STAMP_TIME, RSS_DATE
    STAMP_DATE, STAMP_TIME, RSS_DATE = STAMP['date'], STAMP['time'], STAMP['rss']

    if args.check_fresh:
        on_disk = disk_stamp()
        if not on_disk:
            print('FAIL no check stamp on ' + PAGES['en']['path'])
            return 3
        age = (today - on_disk.date()).days
        if age:
            print('FAIL the alerts pages are stamped %s, %d day(s) before today (%s) — '
                  'the home banner moves by itself, this page does not'
                  % (on_disk.date().isoformat(), age, today.isoformat()))
            return 3
        print('OK — the alert pages carry today, ' + today.isoformat())
        return 0

    errs = []
    for lang in PAGES:
        html = build_page(lang)
        errs += check(lang, html)
        if not args.check:
            write(PAGES[lang]['path'], html)
            print('wrote', PAGES[lang]['path'], len(html), 'bytes')
        else:
            full = os.path.join(ROOT, PAGES[lang]['path'])
            if not os.path.exists(full):
                errs.append(f'{lang}: {PAGES[lang]["path"]} missing')
            else:
                with open(full, encoding='utf-8') as f:
                    if f.read() != html:
                        errs.append(f'{lang}: file on disk differs from the build')

    if not args.check:
        write('alerts/index.html', REDIRECT)
        print('wrote alerts/index.html')
        write('alerts/feed.xml', FEED)
        print('wrote alerts/feed.xml')
        if update_main_sitemap():
            print('sitemap.xml lastmod re-stamped for the alert URLs')
        else:
            print('sitemap.xml unchanged — the alert URLs already carry ' + STAMP_DATE)
        if STAMP['date'] != today.isoformat():
            print('WARNING stamp is %s, today is %s — the page will read as stale'
                  % (STAMP['date'], today.isoformat()))

    if errs:
        print('\n'.join('FAIL ' + e for e in errs))
        return 2
    print('OK — titles, descriptions, no Hangul, cn script-free, no affiliate')
    return 0


if __name__ == '__main__':
    sys.exit(main())
