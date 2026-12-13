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

On 14 December the user found the page saying "Checked Sunday 13 December" while
the home banner above it said 14: it was a hand-edited stamp, and nothing rolled
it. The date is now computed once (set_stamp) and every surface reads it, so a
date can only be moved in one place; --check-fresh fails when the page on disk is
not today, which is the guard that would have caught this the same morning.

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
    'title': 'Seoul: the Gwanghwamun lights, free every night to 10 Jan',
    'desc': ('Seoul Light Gwanghwamun and the Gwanghwamun Market run nightly, free, '
             '18:00-23:00, 11 Dec-10 Jan. Late-night buses, owl buses and taxi stands to year-end.'),
    'kicker': 'Korea Travel Bible · travel alerts',
    'h1': 'Seoul, {en_day}: the Gwanghwamun lights are on every night to 10 January',
    'sub': ('Checked {en_long}, {time} KST. The Gwanghwamun lights opened on '
            '11 December and run every night 18:00–23:00 to 10 January, free and with no ticket; '
            'the Gwanghwamun Market fills the south side of the square until 22:00, 22:30 on Friday '
            'and Saturday. Two dated things come next: the Asiana-to-Korean-Air switch on Thursday '
            '17 December and the Seoul Plaza ice rink opening on Friday 18 December. The city\'s '
            'year-end plan runs alongside: taxi stands at four stations on 17, 18 and 24 December, '
            'the last bus to 01:00 on 87 routes from 17 December, and 28 more owl buses. The rail '
            'strike stays off.'),
    'badge': 'ON EVERY NIGHT — FREE ENTRY',
    'calm': True,
    'status_b': ('The fifth Seoul Light Gwanghwamun opened on 11 December and lights Gwanghwamun '
                 'gate and the north side of the square every night to 10 January: six '
                 'media-facade works made for the gate itself, light sculptures across the square, '
                 'and a Christmas market village on the south side. Nothing needs a ticket or a '
                 'booking. What moves this week is around it: on Thursday 17 December Asiana '
                 'becomes Korean Air and the late-night plan steps up, with temporary taxi stands '
                 'that night and the last city bus to 01:00 on 87 routes; on Friday 18 December the '
                 'ice rink opens at Seoul Plaza.'),
    'status_rows': [
        ('17 Dec · Asiana', 'In three days OZ flight numbers become KE. Family mileage pooling and '
                            'missing-mileage claims close 16 Dec 18:00, Star Alliance ends 23:59, and award '
                            'tickets, upgrades, Cash & Miles and Asiana e-coupons freeze 17 Dec 00:00 → 18 Dec '
                            '14:00 (38 hours).'),
        ('17 Dec · Incheon T2', 'Jin Air check-in moves from row E to row J, and self bag drop from F '
                                'to L.'),
        ('18 Dec · Ice rink', 'Seoul Plaza opens at 10:00 on Friday 18 December, ₩1,000 with '
                              'skates and helmet, and runs to 9 February.'),
        ('31 Dec · Airport taxi', '30% off app-booked rides from seven airports to 31 December: k.ride '
                                  'or GoHanpass, the code on the sign at the Ride App Pickup spot. '
                                  'Coupons can run out early.'),
        ('K-ETA', 'The temporary exemption now runs to 31 December 2027 (Justice Ministry, 23 '
                  'November). Entering without one still means an e-Arrival card in the three days '
                  'before you land.'),
        ('Lights', '11 Dec – 10 Jan, every night 18:00–23:00, free'),
        ('Media facade', 'on the gate, every 30 min from 18:00, 10 shows, last 22:30 — to 3 Jan only'),
        ('Market', 'south side of the square, to 22:00 (Fri–Sat 22:30), to 10 Jan'),
        ('Free entry', 'no ticket, no booking, no app — the square is open to anyone'),
        ('Taxi stands', '23:30–01:00 at Seoul Station, Yongsan, Gangnam, Suseo — 17, 18 and 24 Dec '
                        '(the 11 Dec opening night has passed)'),
        ('Last bus', '01:00 on 87 routes from 17 Dec — not Sundays or public holidays'),
        ('Trains', 'normal — the 10 Dec rail strike is still off, the union votes 21–23 Dec'),
    ],
    'tl_h': 'Every night, hour by hour',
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
        ('It is free', 'No ticket and no booking for the lights or the market. The ice rink is the '
                       'only thing that costs money, ₩1,000 from 18 December.'),
        ('How to get there', 'Gwanghwamun Station (line 5): exit 9 comes up at the square and exit 7 '
                             'at its south end, and the Haechi Madang passage runs under the road, '
                             'which matters on a cold night. Gwanghwamun (line 3) and City Hall '
                             '(lines 1 and 2) are one stop away. The 109 verified places around it '
                             'are on one map.'),
        ('How busy', 'Weekend evenings are the busiest; weeknights after 20:00 are calmer. Seoul '
                     'publishes live crowd levels for Gwanghwamun and Deoksugung on its data portal.'),
        ('What to wear', '3–5 °C through the evening, dry, cloudy. The square is open sky '
                         'and the wind comes down Sejong-daero: a warm layer, gloves, and shoes '
                         'for standing.'),
    ],
    'wx_h': 'Tonight in Seoul: cloudy, 4–5 °C',
    'wx_b': 'Cloudy from 18:00 to 23:00, 5 °C at the first show and 4 °C by 23:00, with no '
            'precipitation in the hourly forecast. Tuesday stays cloudy, 2 to 7 °C, and rain comes '
            'on Wednesday. Sunset is 17:14, so the first show already plays against a dark sky.',
    'act_h': 'Three cases — how they stand now',
    'act': [
        ('In Seoul tonight', 'Go at 18:00 for the first facade show, or after 20:00 on a weeknight '
                             '— Monday is the quietest night of the week. Take line 5 to Gwanghwamun; '
                             'past 23:00 take an owl bus (Tuesday to Saturday).'),
        ('A KTX, SRT or flight on 17–18 Dec', 'The strike is off and trains run normally, but 17 '
                                              'December is also the day Asiana becomes Korean Air: '
                                              'award tickets and upgrades freeze from 00:00 on the 17th '
                                              'to 14:00 on the 18th, and mileage pooling closes at '
                                              '18:00 on the 16th.'),
        ('A late night out, 17–31 Dec', 'The last bus runs to 01:00 on 87 routes, Sundays and '
                                        'holidays excepted, and 168 owl buses run Tuesday to '
                                        'Saturday, so a 01:00 finish is workable. The taxi stands '
                                        'cover three nights only.'),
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
        ('Seoul Winter Festival', 'https://winterfestival.co.kr/en/',
         "the official programme and each venue's hours."),
        ('Seoul Light Gwanghwamun', 'https://www.seoullightgwanghwamun.com/en',
         "the festival's own site: the works and the show times."),
        ('Live crowd levels', 'https://data.seoul.go.kr/SeoulRtd/map',
         "Seoul's real-time crowd map for Gwanghwamun and Deoksugung."),
        ('TOPIS', 'https://topis.seoul.go.kr/',
         'bus arrivals, owl-bus routes and traffic, from the city traffic centre.'),
        ('Seoul city, in English', 'https://english.seoul.go.kr/',
         'the city\'s own announcements; call centre 120 answers in English, tourist line 1330 '
         'runs 24 hours.'),
    ],
    'faq_h': 'Questions we get',
    'faq': [
        ('Do I need a ticket for the lights?', 'No. Seoul Light Gwanghwamun and the Gwanghwamun '
                                               'Market are free and need no booking — you walk '
                                               'onto the square. Only the ice rink at Seoul Plaza '
                                               'charges, ₩1,000, and it opens on 18 '
                                               'December.'),
        ('What time should I go?', '18:00 for the first facade show, when the gate lights up. '
                                   'Weeknights after 20:00 are the quietest; Friday and Saturday '
                                   'evenings are the busiest and the market stays open to 22:30.'),
        ('Is the media facade on every night?', 'Every night from 18:00, every 30 minutes, ten '
                                                'shows with the last starting 22:30 — but only to '
                                                '3 January. From 4 to 10 January the light '
                                                'sculptures and the market carry on without it.'),
        ('How do I get home after the lights?', 'The metro runs to about midnight. After that, a '
                                                'taxi from the temporary stand — 23:30–01:00 on 17, '
                                                '18 and 24 December at Seoul Station, Yongsan, '
                                                'Gangnam and Suseo — or an owl bus, Tuesday to '
                                                'Saturday.'),
        ('Are the buses really running to 01:00?', 'From 17 to 31 December, yes: on the 87 routes '
                                                   'that pass 11 hubs, the last bus reaches the '
                                                   'hub stop by 01:00. Not on Sundays or public '
                                                   'holidays — and the extension starts on the '
                                                   '17th, not before.'),
        ('Can I pay the taxi with a card?', 'Almost every Seoul taxi takes a card and the meter is '
                                            'the price. A flat fare, or more than the meter, is '
                                            'what the city is fining through 26 December: note '
                                            'the plate and call 120.'),
        ('Is the rail strike still on?', 'No. The strike set for 10 December was called off at '
                                         '23:55 on 9 December and every train has run to its '
                                         'normal timetable since. Union members vote on the deal '
                                         'from 21 to 23 December, so a new notice is possible; this '
                                         'page would carry it.'),
        ('Do I need a K-ETA to enter Korea?', 'Not from the countries covered by the temporary '
                                             'exemption — and that exemption now runs to 31 '
                                             'December 2027, extended by the Justice Ministry on '
                                             '23 November. If you enter without a K-ETA, file an '
                                             'e-Arrival card in the three days before you land; a valid '
                                             'K-ETA replaces it.'),
        ('What if it rains or snows?', 'The lights stay on, and the city runs the taxi stands in '
                                       'rain and snow too. The market is outdoors; the arcades '
                                       'along Cheonggyecheon and the City Hall observatory are '
                                       'the dry options.'),
    ],
    'src_h': 'Where this comes from',
    'src': [
        ('10 Dec, 16:44', 'Seoul City — naesohnan', SRC['seoul_light'],
         'Seoul Light Gwanghwamun 11 Dec – 10 Jan, 18:00–23:00; facade every 30 minutes from '
         '18:00, ten shows, last at 22:30, to 3 Jan; City Hall observatory night hours 11 Dec – '
         '9 Feb, Sundays included'),
        ('10 Dec, 16:08', 'Seoul City — naesohnan', SRC['seoul_night'],
         'the year-end late-night plan: 1,000 extra taxis, temporary stands at four stations '
         '23:30–01:00 on 11, 17, 18 and 24 Dec, 87 bus routes to 01:00 on 17–31 Dec, owl buses '
         '140 to 168, the overcharge crackdown 7–26 Dec'),
        ('10 Dec', 'Seoul Winter Festival', SRC['festival'],
         'the seven venues and their dates; Gwanghwamun Market 17:30–22:00, to 22:30 Friday and '
         'Saturday'),
        ('10 Dec', 'Seoul Winter Festival — programmes', SRC['festival_prog'],
         "each venue's official hours (18:00–23:00 for the lights) and the ice rink's ₩1,000 "
         'admission'),
        ('{src_short}, {time}', 'Apple Weather',
         'https://developer.apple.com/weatherkit/data-source-attribution/',
         'the Seoul forecast for tonight: cloudy, 4–5 °C, no precipitation'),
        ('23 Nov', 'K-ETA portal — Ministry of Justice',
         'https://www.k-eta.go.kr/portal/board/viewboarddetail.do?bbsSn=332884&locale=en',
         'the temporary K-ETA exemption extended to 31 December 2027, and the e-Arrival card for '
         'travellers who enter without one'),
        ('5 Nov', 'Korea Tourism Organization',
         'https://english.visitkorea.or.kr/',
         '30% off app-booked airport taxi rides, 5 November – 31 December 2026, k.ride or GoHanpass, '
         'code on the sign at the seven Ride App Pickup spots'),
    ],
    'foot': ('Korea Travel Bible · free, no account, and no affiliate links on this page. '
             'If the city or the organiser says otherwise, they are right.'),
}

PAGES['ja'] = {
    'path': 'ja/alerts/index.html', 'lang_attr': 'ja', 'locale': 'ja_JP',
    'title': 'ソウル光化門ライト、1/10まで毎夜点灯・入場無料',
    'desc': ('ソウル光化門のライトフェスティバルと光化門マーケットは12/11〜1/10の毎晩18:00〜23:00、入場無料。'
             '深夜バス・タクシー乗り場も年末まで延長。'),
    'kicker': 'Korea Travel Bible · 韓国交通アラート',
    'h1': '{cjk_day}ソウル：光化門の光の祭典は1月10日まで毎夜点灯',
    'sub': '{cjk_date} {time}（韓国時間）確認。光化門の光の祭典は12月11日に開幕し、1月10日まで'
           '毎晩18:00〜23:00、入場無料でチケットも予約も不要です。広場の南側では光化門マーケットが'
           '毎日22:00まで（金・土は22:30まで）開きます。次に来る日付は2つ：アシアナ航空の'
           '大韓航空への統合が12月17日（木）、ソウル広場のスケートリンク開幕が12月18日（金）です。'
           'ソウル市の年末深夜交通対策も並行して続きます：17・18・24日は4駅に臨時タクシー乗り場、'
           '12月17日からは87路線の最終バスが01:00まで、夜猫（オルベミ）バスも28台増えます。'
           '鉄道ストは引き続き見送り中です。',
    'badge': '1/10まで毎夜点灯 — 入場無料',
    'calm': True,
    'status_b': '第5回「ソウルライト光化門」は12月11日に開幕し、1月10日まで毎晩18:00に光化門と広場の北側'
                'を照らします。門そのものに映すメディアファサード6作品、広場いっぱいの光の彫刻、南側の'
                'クリスマスマーケット村。チケットも予約も要りません。今週動くのはその周りです：12月17日'
                '（木）にアシアナが大韓航空に変わり、年末深夜対策も本番に入ります（臨時タクシー乗り場、'
                '87路線の最終バス01:00）。12月18日（金）にはソウル広場のスケートリンクが開幕します。',
    'status_rows': [
        ('12/17 アシアナ', '3日後、便名がOZ→KEに。家族のマイル合算と未加算マイルは12/16 18:00、'
                          'スターアライアンス会籍は23:59で終了。特典航空券・アップグレード・キャッシュ&マイルズ・'
                          '電子優待券は12/17 00:00〜12/18 14:00の38時間停止。'),
        ('12/17 仁川T2', 'チェジュ航空のチェックインがE列→J列、セルフバゲッジドロップがF→Lへ。'),
        ('12/18 スケート', 'ソウル広場のスケートリンクが12月18日（金）10:00開幕、₩1,000（スケート靴・'
                           'ヘルメット込み）で2/9まで。'),
        ('12/31 空港タクシー', '空港7か所でアプリ配車のタクシーが30%引き、12月31日まで。k.rideまたは'
                             'GoHanpassで、コードは「Ride App Pickup」の案内板に。クーポンは早期終了あり。'),
        ('K-ETA', 'K-ETAの一時免除は2027年12月31日まで延長されました（法務部、11月23日）。免除対象で'
                  '入国する場合は到着前3日以内にe-Arrival Cardを提出してください。'),
        ('点灯', '12/11〜1/10 毎晩18:00〜23:00、無料'),
        ('メディアファサード', '光化門に30分間隔・18:00から1日10回、最終22:30 — 1/3まで'),
        ('マーケット', '広場の南側、22:00まで（金・土は22:30）、1/10まで'),
        ('入場無料', 'チケット・予約・アプリ不要。広場は誰でも入れます'),
        ('タクシー乗り場', '23:30〜01:00、ソウル駅・龍山駅・江南駅・水西駅 — 12/17・18・24'
                         '（開幕夜12/11は終了）'),
        ('最終バス', '12/17から87路線が01:00まで（日曜・祝日は除く）'),
        ('列車', '平常運転。12/10の鉄道ストは中止のまま、組合員投票は12/21〜23'),
    ],
    'tl_h': '毎夜の時間割',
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
        ('無料です', '光の祭典もマーケットもチケット・予約不要。有料なのは12/18からのソウル広場'
                     'スケートリンク₩1,000だけです。'),
        ('行き方', '5号線 光化門駅は9番出口が広場、7番出口が広場の南端。駅のヘチマダン連絡通路は道の下を'
                   '通るので寒い夜は便利です。3号線 景福宮駅、1・2号線 市庁駅もそれぞれ1駅。近くの検証済み'
                   '109か所は一枚の地図に。'),
        ('混雑', '週末の夜が最も混みます。平日20:00以降は落ち着きます。ソウル市は光化門・徳寿宮の'
                 'リアルタイム混雑度をデータポータルで公開しています。'),
        ('服装', '夜は3〜5℃、雨なし・くもり。広場は屋根がなく世宗大路の風が吹き抜けます。'
                 '暖かい上着、手袋、立ち歩き用の靴を。'),
    ],
    'wx_h': '今夜のソウル：くもり、4〜5℃',
    'wx_b': '18:00〜23:00はくもり、上映開始時5℃、23:00に4℃、時間別予報に降水はありません。火曜は'
            '2〜7℃で、水曜から雨。日の入りは17:14なので、初回上映の時点でもう暗い空に光が映えます。',
    'act_h': '3つの場合 — いまの状況',
    'act': [
        ('今夜ソウルにいる', '18:00の初回上映に合わせて出かけるか、平日なら20:00以降に。月曜は一週間で'
                             'いちばん空いています。5号線光化門駅で。23:00を過ぎるなら夜猫バス（火〜土）へ。'),
        ('12/17〜18にKTX・SRT・飛行機', '鉄道ストは中止のままで列車は平常運転。ただし12/17は'
                                        'アシアナが大韓航空に変わる日で、特典航空券とアップグレードは'
                                        '17日00:00〜18日14:00に止まります。OZ便に乗るならマイル合算は'
                                        '16日18:00までです。'),
        ('12/17〜31に夜遅くまで', '87路線の最終バスが01:00まで（日曜・祝日除く）、夜猫バスは火〜土に'
                                  '168台。01:00上がりでも帰れます。タクシー乗り場は3日だけなので、'
                                  'それ以外はアプリか列に。'),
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
        ('ソウルウィンターフェスティバル', 'https://winterfestival.co.kr/en/',
         '公式プログラムと会場ごとの時間。'),
        ('ソウルライト光化門', 'https://www.seoullightgwanghwamun.com/en',
         '祭典公式サイト：作品と上映時間。'),
        ('リアルタイム混雑度', 'https://data.seoul.go.kr/SeoulRtd/map',
         '光化門・徳寿宮のソウル市混雑マップ。'),
        ('TOPIS', 'https://topis.seoul.go.kr/',
         'バスの到着、夜猫バスの路線、交通状況（市交通情報センター）。'),
        ('ソウル市（英語）', 'https://english.seoul.go.kr/',
         '市の発表。ダサンコールセンター120は英語対応、観光案内1330は24時間。'),
    ],
    'faq_h': 'よくある質問',
    'faq': [
        ('チケットは必要ですか？', '不要です。ソウルライト光化門も光化門マーケットも無料・予約不要で、'
                                   '広場に入れば見られます。有料はソウル広場スケートリンクの₩1,000だけで、'
                                   'こちらは12/18に開幕します。'),
        ('何時に行くのがいい？', '光化門が点灯する18:00の初回が狙い目です。平日の20:00以降が最も空き、'
                                 '金・土の夜が最も混みます（マーケットは22:30まで）。'),
        ('メディアファサードは毎晩やっていますか？', '毎晩18:00から30分ごと、1日10回、最終回は22:30'
                                                     '開始です。ただし1/3まで。1/4〜10は光の彫刻と'
                                                     'マーケットだけが続きます。'),
        ('帰りはどうすれば？', '地下鉄は0時前後まで。その後は臨時タクシー乗り場（12/17・18・24の'
                               '23:30〜01:00、ソウル駅・龍山・江南・水西）か、火〜土に走る夜猫バスです。'),
        ('バスは本当に01:00まで？', '12/17〜31は、11か所を通る87路線の最終バスが主要停留所に01:00までに'
                                    '来ます。日曜・祝日は延長なし。延長は17日からで、それ以前はありません。'),
        ('タクシーはカードで払えますか？', 'ソウルのタクシーはほぼカード可で、料金はメーターです。定額や'
                                          'メーター以上の金額を言われたら、それは市が12/26まで取り締まって'
                                          'いる行為です。ナンバーを控えて120へ。'),
        ('鉄道ストはまだ続いていますか？', 'いいえ。12/10のストは12/9 23:55に中止され、以降すべて平常'
                                           'ダイヤです。組合員投票は12/21〜23で、そこで否決されると新しい予告の'
                                           '可能性があり、その場合は本ページに載せます。'),
        ('K-ETAは必要ですか？', '一時免除の対象国・地域なら不要です。その免除は法務部が11月23日に'
                               '2027年12月31日まで延長しました。K-ETAなしで入国する場合は、到着前3日以内に'
                               'e-Arrival Cardを提出してください。'),
        ('雨や雪なら？', '光の祭典は雨天でも点灯し、タクシー乗り場も雨雪の中で運営されます。マーケットは'
                         '屋外なので、清渓川沿いのアーケードや市庁舎展望台が雨をしのげる選択肢です。'),
    ],
    'src_h': '情報の出どころ',
    'src': [
        ('12/10 16:44', 'ソウル市 — ネソンナン', SRC['seoul_light'],
         'ソウルライト光化門 12/11〜1/10、18:00〜23:00。ファサードは18:00から30分ごと1日10回・最終'
         '22:30、1/3まで。市庁舎展望台の夜間開館は12/11〜2/9、日曜も開館'),
        ('12/10 16:08', 'ソウル市 — ネソンナン', SRC['seoul_night'],
         '年末深夜交通対策：タクシー1,000台追加、4駅の臨時乗り場12/11・17・18・24の23:30〜01:00、'
         '87路線の最終バス12/17〜31に01:00まで、夜猫バス140→168台、不正営業の取り締まり12/7〜26'),
        ('12/10', 'ソウルウィンターフェスティバル', SRC['festival'],
         '7つの会場と期間。光化門マーケットは17:30〜22:00、金・土は22:30まで'),
        ('12/10', 'ソウルウィンターフェスティバル — プログラム', SRC['festival_prog'],
         '会場ごとの公式時間（ライトは18:00〜23:00）とスケートリンクの入場料₩1,000'),
        ('{mon_day} {time}', 'Apple Weather',
         'https://developer.apple.com/weatherkit/data-source-attribution/',
         '今夜のソウル予報：くもり、4〜5℃、降水なし'),
        ('11/23', 'K-ETA公式サイト — 法務部',
         'https://www.k-eta.go.kr/portal/board/viewboarddetail.do?bbsSn=332884&locale=en',
         'K-ETAの一時免除を2027年12月31日まで延長、免除で入国する場合はe-Arrival Cardが必要'),
        ('11/5', '韓国観光公社',
         'https://english.visitkorea.or.kr/',
         '空港発のアプリ配車タクシー30%引き、11/5〜12/31、k.rideまたはGoHanpass、コードは'
         '7か所のRide App Pickupの案内板に'),
    ],
    'foot': ('Korea Travel Bible · 無料・登録不要。このページにアフィリエイトリンクはありません。'
             '市や主催者の公式発表と食い違う場合は、公式発表が優先です。'),
}

PAGES['tw'] = {
    'path': 'tw/alerts/index.html', 'lang_attr': 'zh-Hant', 'locale': 'zh_TW',
    'title': '首爾光化門燈光節 1/10 前每晚點燈，免費入場',
    'desc': ('首爾光化門燈光節與光化門市集 12/11–1/10 每晚 18:00–23:00，免費、免預約。'
             '歲末深夜公車、貓頭鷹公車與計程車站同步上路。'),
    'kicker': 'Korea Travel Bible · 韓國交通提醒',
    'h1': '{cjk_day}首爾：光化門燈光節每晚點燈到 1/10',
    'sub': '{cjk_date} {time}（韓國時間）核對。光化門燈光節於 12月11日開幕，1月10日前每晚'
           '18:00–23:00，免費、免門票免預約；廣場南側的光化門市集每天開到 22:00（週五、六 22:30）。'
           '接下來兩個關鍵日期：12月17日（四）韓亞航空改為大韓航空，12月18日（五）首爾廣場'
           '溜冰場開幕。首爾市的歲末深夜交通方案同步進行：17、18、24 日在 4 個車站設臨時計程車站，'
           '12月17日起 87 條公車路線末班車延到 01:00，貓頭鷹公車也增 28 輛。鐵路罷工仍維持取消。',
           
    'badge': '每晚點燈 — 免費入場',
    'calm': True,
    'status_b': '第五屆「首爾光化門燈光節」於 12月11日開幕，1月10日前每晚 18:00 點亮光化門與廣場北側：映在'
                '門體上的 6 件媒體立面作品、廣場上的光雕展，以及南側的聖誕市集村。不必門票、不必預約。'
                '本週的變動都在周邊：12月17日（四）韓亞改大韓，歲末深夜方案也進入重點（當晚臨時計程車站、'
                '87 條路線末班公車 01:00）；12月18日（五）首爾廣場溜冰場開幕。',
    'status_rows': [
        ('12/17 韓亞', '三天後班號由 OZ 改 KE。家庭里程合併與漏登里程 12/16 18:00 截止，星空聯盟會籍 '
                        '23:59 結束；酬賓機票、升等、現金加里程與電子折價券 12/17 00:00–12/18 14:00（38 小時）停止。'),
        ('12/17 仁川T2', '真航空（Jin Air）報到櫃檯由 E 排移到 J 排，自助行李託運由 F 移到 L。'),
        ('12/18 溜冰場', '首爾廣場溜冰場 12月18日（五）10:00 開幕，₩1,000（含冰鞋與頭盔），開到 2/9。'),
        ('12/31 機場計程車', '7 座機場用 App 叫車 30% 折扣到 12月31日：k.ride 或 GoHanpass，折扣碼在'
                              '「Ride App Pickup」告示牌上，優惠券可能提早用完。'),
        ('K-ETA', 'K-ETA 臨時豁免延長到 2027年12月31日（法務部 11月23日）。以豁免身分入境者，須在'
                  '抵達前 3 天內提交 e-Arrival Card。'),
        ('點燈', '12/11–1/10 每晚 18:00–23:00，免費'),
        ('媒體立面', '光化門上每 30 分鐘、18:00 起每晚 10 場，最後一場 22:30 — 僅到 1/3'),
        ('市集', '廣場南側，開到 22:00（週五、六 22:30），至 1/10'),
        ('免費入場', '免門票、免預約、免 App，廣場任何人都能進'),
        ('計程車站', '23:30–01:00，首爾站、龍山站、江南站、水西站 — 12/17、18、24（開幕夜 12/11 已過）'),
        ('末班公車', '12/17 起 87 條路線延到 01:00（週日、公休日除外）'),
        ('列車', '正常行駛。12/10 鐵路罷工仍取消，工會會員投票 12/21–23'),
    ],
    'tl_h': '每晚時間表',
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
        ('怎麼去', '5 號線光化門站 9 號出口就在廣場，7 號出口在廣場南端；站內的獬豸庭園連通道從馬路下方'
                   '穿過，冷天很好用。3 號線景福宮站、1、2 號線市廳站各一站。附近 109 處已核對地點都在'
                   '同一張地圖上。'),
        ('人潮', '週末晚上最擠，平日 20:00 後比較鬆。首爾市在資料入口網站公開光化門・德壽宮'
                 '的即時擁擠度。'),
        ('穿著', '晚上 3–5°C，無雨、多雲。廣場沒有遮蔽，世宗大路的風會灌進來：保暖外套、手套、'
                 '好站的鞋。'),
    ],
    'wx_h': '今晚首爾：多雲，4–5°C',
    'wx_b': '18:00–23:00 多雲，第一場時 5°C、23:00 降到 4°C，逐時預報沒有降水。週二 2 至 7°C，'
            '週三起轉雨。日落 17:14，所以第一場演出時天已全暗，燈光直接映在夜空裡。',
    'act_h': '三種情況 — 現在怎麼看',
    'act': [
        ('今晚在首爾', '18:00 第一場演出去，或平日 20:00 後人少些；週一是一週裡最鬆的一晚。搭 5 號線到光化門站；'
                       '若待到 23:00 之後搭貓頭鷹公車（週二–六）。'),
        ('12/17–18 有 KTX、SRT 或航班', '鐵路罷工仍取消、列車照正常時刻行駛，但 12/17 正是韓亞改大韓'
                                        '的日子：酬賓機票與升等 17 日 00:00–18 日 14:00 停止，里程合併到'
                                        '16 日 18:00 截止。'),
        ('12/17–31 會晚歸', '87 條路線末班公車到 01:00（週日、公休日除外），貓頭鷹公車週二–六有 168 '
                            '輛，01:00 結束也回得去。計程車站只有三個晚上，其餘靠 App 或排隊。'),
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
        ('首爾冬季慶典', 'https://winterfestival.co.kr/en/', '官方節目表與各場地時間。'),
        ('首爾光化門燈光節', 'https://www.seoullightgwanghwamun.com/en', '活動官網：作品與演出時間。'),
        ('即時擁擠度', 'https://data.seoul.go.kr/SeoulRtd/map', '首爾市光化門・德壽宮即時人潮地圖。'),
        ('TOPIS', 'https://topis.seoul.go.kr/', '公車到站、貓頭鷹公車路線與路況（市交通資訊中心）。'),
        ('首爾市（英文）', 'https://english.seoul.go.kr/',
         '市府公告。120 茶山客服可英語應對，1330 觀光熱線 24 小時。'),
    ],
    'faq_h': '常見問題',
    'faq': [
        ('看燈需要門票嗎？', '不用。首爾光化門燈光節與光化門市集都免費、免預約，走進廣場就看得到。'
                             '唯一收費的是首爾廣場溜冰場 ₩1,000，12/18 開幕。'),
        ('幾點去比較好？', '18:00 第一場，光化門正好點燈。平日 20:00 後最鬆，週五、六晚上最擠'
                           '（市集開到 22:30）。'),
        ('媒體立面每晚都有嗎？', '每晚 18:00 起每 30 分鐘一場，一晚 10 場，最後一場 22:30 開始，'
                                 '但只到 1/3。1/4–10 只剩光雕與市集，沒有立面演出。'),
        ('看完燈怎麼回家？', '地鐵開到接近午夜。之後可以到臨時計程車站（12/17、18、24 的 '
                             '23:30–01:00，首爾站、龍山、江南、水西）或搭貓頭鷹公車（週二–六）。'),
        ('公車真的開到 01:00 嗎？', '12/17–31 是：行經 11 個據點的 87 條路線，末班車 01:00 前抵達'
                                    '據點站。週日與公休日不延長，而且延長是 17 日才開始，之前沒有。'),
        ('計程車可以刷卡嗎？', '首爾計程車幾乎都能刷卡，價錢就是跳錶金額。若被要求固定價或高於跳錶，'
                               '那正是市府取締到 12/26 的行為：記下車號打 120。'),
        ('鐵路罷工還在嗎？', '沒有。12/10 的罷工在 12/9 23:55 取消，之後所有列車照正常時刻行駛。'
                             '工會會員 12/21–23 投票，若否決仍可能有新預告，屆時本頁會更新。'),
        ('需要 K-ETA 嗎？', '屬臨時豁免的國家與地區就不用；該豁免已由法務部在 11 月 23 日延長到 '
                             '2027 年 12 月 31 日。若持豁免身分入境，抵達前 3 天內要提交 e-Arrival Card。'),
        ('下雨或下雪怎麼辦？', '燈光節照常點燈，計程車站也在雨雪中運作。市集在戶外，清溪川沿線的'
                               '遮雨步道與市廳觀景台是躲雨的選擇。'),
    ],
    'src_h': '資料來源',
    'src': [
        ('12/10 16:44', '首爾市 — 內孫安', SRC['seoul_light'],
         '首爾光化門燈光節 12/11–1/10、18:00–23:00；立面 18:00 起每 30 分鐘一晚 10 場、最後 22:30，'
         '至 1/3；市廳觀景台夜間開放 12/11–2/9，週日也開'),
        ('12/10 16:08', '首爾市 — 內孫安', SRC['seoul_night'],
         '歲末深夜交通方案：計程車增 1,000 輛、4 站臨時站 12/11・17・18・24 的 23:30–01:00、87 條'
         '路線末班車 12/17–31 延到 01:00、貓頭鷹公車 140→168 輛、取締 12/7–26'),
        ('12/10', '首爾冬季慶典', SRC['festival'],
         '7 個場地與期間；光化門市集 17:30–22:00，週五、六到 22:30'),
        ('12/10', '首爾冬季慶典 — 節目', SRC['festival_prog'],
         '各場地官方時間（燈光 18:00–23:00）與溜冰場入場費 ₩1,000'),
        ('{mon_day} {time}', 'Apple Weather',
         'https://developer.apple.com/weatherkit/data-source-attribution/',
         '今晚首爾預報：多雲、4–5°C、無降水'),
        ('11/23', 'K-ETA 官網 — 法務部',
         'https://www.k-eta.go.kr/portal/board/viewboarddetail.do?bbsSn=332884&locale=en',
         'K-ETA 臨時豁免延長到 2027/12/31；以免豁免身分入境需提交 e-Arrival Card'),
        ('11/5', '韓國觀光公社',
         'https://english.visitkorea.or.kr/',
         '機場 App 叫車 30% 折扣，11/5–12/31，k.ride 或 GoHanpass，折扣碼在 7 座機場的'
         'Ride App Pickup 告示牌上'),
    ],
    'foot': ('Korea Travel Bible · 免費、免註冊，本頁沒有任何聯盟行銷連結。'
             '若與市府或主辦單位的公告不同，以他們為準。'),
}

PAGES['cn'] = {
    'path': 'cn/alerts/index.html', 'lang_attr': 'zh-CN', 'locale': 'zh_CN',
    'title': '首尔光化门灯光节 1/10 前每晚亮灯，免费入场',
    'desc': ('首尔光化门灯光节与光化门市集 12/11–1/10 每晚 18:00–23:00，免费、免预约。'
             '岁末深夜公交、夜猫子公交与出租车候车点同步启动。'),
    'kicker': 'Korea Travel Bible · 韩国交通提醒',
    'h1': '{cjk_day}首尔：光化门灯光节每晚亮灯到 1/10',
    'sub': '{cjk_date} {time}（韩国时间）核对。光化门灯光节于 12月11日开幕，1月10日前每晚'
           '18:00–23:00，免费、免门票免预约；广场南侧的光化门市集每天开到 22:00（周五、六 22:30）。'
           '接下来两个关键日期：12月17日（周四）韩亚航空改为大韩航空，12月18日（周五）首尔广场'
           '溜冰场开幕。首尔市的岁末深夜交通方案同步进行：17、18、24 日在 4 个车站设临时出租车候车点，'
           '12月17日起 87 条公交线路末班车延到 01:00，夜猫子公交也增 28 辆。铁路罢工仍维持取消。',
           'badge': '每晚亮灯 — 免费入场',
    'calm': True,
    'status_b': '第五届「首尔光化门灯光节」于 12月11日开幕，1月10日前每晚 18:00 点亮光化门与广场北侧：投在'
                '门体上的 6 件媒体立面作品、广场上的光雕展，以及南侧的圣诞市集村。不必门票、不必预约。'
                '本周的变动都在周边：12月17日（周四）韩亚改大韩，岁末深夜方案也进入重点（当晚临时出租车点、'
                '87 条线路末班公交 01:00）；12月18日（周五）首尔广场溜冰场开幕。',
    'status_rows': [
        ('12/17 韩亚', '三天后航班号由 OZ 改 KE。家庭里程合并与漏登里程 12/16 18:00 截止，星空联盟会籍 '
                        '23:59 结束；奖励机票、升舱、现金加里程与电子优惠券 12/17 00:00–12/18 14:00（38 小时）停止。'),
        ('12/17 仁川T2', '真航空（Jin Air）值机柜台由 E 排移到 J 排，自助行李托运由 F 移到 L。'),
        ('12/18 溜冰场', '首尔广场溜冰场 12月18日（周五）10:00 开幕，₩1,000（含冰鞋与头盔），开到 2/9。'),
        ('12/31 机场出租车', '7 座机场用 App 叫车 30% 折扣到 12月31日：k.ride 或 GoHanpass，折扣码在'
                              '「Ride App Pickup」告示牌上，优惠券可能提前用完。'),
        ('K-ETA', 'K-ETA 临时豁免延长到 2027年12月31日（法务部 11月23日）。以豁免身分入境者，须在'
                  '入境前 3 天内提交 e-Arrival Card。'),
        ('亮灯', '12/11–1/10 每晚 18:00–23:00，免费'),
        ('媒体立面', '光化门上每 30 分钟、18:00 起每晚 10 场，最后一场 22:30 — 仅到 1/3'),
        ('市集', '广场南侧，开到 22:00（周五、六 22:30），至 1/10'),
        ('免费入场', '免门票、免预约、免 App，广场任何人都能进'),
        ('出租车点', '23:30–01:00，首尔站、龙山站、江南站、水西站 — 12/17、18、24（开幕夜 12/11 已过）'),
        ('末班公交', '12/17 起 87 条线路延到 01:00（周日、公休日除外）'),
        ('列车', '正常运行。12/10 铁路罢工仍取消，工会会员投票 12/21–23'),
    ],
    'tl_h': '每晚时间表',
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
        ('怎么去', '5 号线光化门站 9 号出口就在广场，7 号出口在广场南端；站内的獬豸庭园连通道从马路下方'
                   '穿过，冷天很好用。3 号线景福宫站、1、2 号线市厅站各一站。附近 109 处已核对地点都在'
                   '同一张地图上。'),
        ('人潮', '周末晚上最挤，平日 20:00 后比较松。首尔市在数据门户公开光化门・德寿宫的'
                 '实时拥挤度。'),
        ('穿着', '晚上 3–5°C，无雨、多云。广场没有遮挡，世宗大路的风会灌进来：保暖外套、手套、'
                 '好站的鞋。'),
    ],
    'wx_h': '今晚首尔：多云，4–5°C',
    'wx_b': '18:00–23:00 多云，第一场时 5°C、23:00 降到 4°C，逐时预报没有降水。周二 2 至 7°C，'
            '周三起转雨。日落 17:14，所以第一场演出时天已全暗，灯光直接映在夜空里。',
    'act_h': '三种情况 — 现在怎么看',
    'act': [
        ('今晚在首尔', '18:00 第一场演出去，或平日 20:00 后人少些；周一是一周里最松的一晚。乘 5 号线到光化门站；'
                       '若待到 23:00 之后乘夜猫子公交（周二–六）。'),
        ('12/17–18 有 KTX、SRT 或航班', '铁路罢工仍取消、列车按正常时刻运行，但 12/17 正是韩亚改大韩'
                                        '的日子：奖励机票与升舱 17 日 00:00–18 日 14:00 停止，里程合并到'
                                        '16 日 18:00 截止。'),
        ('12/17–31 会晚归', '87 条线路末班公交到 01:00（周日、公休日除外），夜猫子公交周二–六有 168 '
                            '辆，01:00 结束也回得去。出租车点只有三个晚上，其余靠 App 或排队。'),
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
        ('首尔冬季庆典', 'https://winterfestival.co.kr/en/', '官方节目表与各场地时间。'),
        ('首尔光化门灯光节', 'https://www.seoullightgwanghwamun.com/en', '活动官网：作品与演出时间。'),
        ('实时拥挤度', 'https://data.seoul.go.kr/SeoulRtd/map', '首尔市光化门・德寿宫实时人潮地图。'),
        ('TOPIS', 'https://topis.seoul.go.kr/', '公交到站、夜猫子公交路线与路况（市交通信息中心）。'),
        ('首尔市（英文）', 'https://english.seoul.go.kr/',
         '市府公告。120 茶山客服可英语应对，1330 观光热线 24 小时。'),
    ],
    'faq_h': '常见问题',
    'faq': [
        ('看灯需要门票吗？', '不用。首尔光化门灯光节与光化门市集都免费、免预约，走进广场就看得到。'
                             '唯一收费的是首尔广场溜冰场 ₩1,000，12/18 开幕。'),
        ('几点去比较好？', '18:00 第一场，光化门正好亮灯。平日 20:00 后最松，周五、六晚上最挤'
                           '（市集开到 22:30）。'),
        ('媒体立面每晚都有吗？', '每晚 18:00 起每 30 分钟一场，一晚 10 场，最后一场 22:30 开始，'
                                 '但只到 1/3。1/4–10 只剩光雕与市集，没有立面演出。'),
        ('看完灯怎么回家？', '地铁开到接近午夜。之后可以到临时出租车点（12/17、18、24 的 '
                             '23:30–01:00，首尔站、龙山、江南、水西）或乘夜猫子公交（周二–六）。'),
        ('公交真的开到 01:00 吗？', '12/17–31 是：经过 11 个据点的 87 条线路，末班车 01:00 前到达'
                                    '据点站。周日与公休日不延长，而且延长是 17 日才开始，之前没有。'),
        ('出租车可以刷卡吗？', '首尔出租车几乎都能刷卡，价钱就是计价器金额。若被要求固定价或高于计价器，'
                               '那正是市府查处到 12/26 的行为：记下车号打 120。'),
        ('铁路罢工还在吗？', '没有。12/10 的罢工在 12/9 23:55 取消，之后所有列车按正常时刻运行。'
                             '工会会员 12/21–23 投票，若否决仍可能有新预告，届时本页会更新。'),
        ('需要 K-ETA 吗？', '属临时豁免的国家与地区就不用；该豁免已由法务部在 11 月 23 日延长到 '
                             '2027 年 12 月 31 日。若持豁免身分入境，入境前 3 天内要提交 e-Arrival Card。'),
        ('下雨或下雪怎么办？', '灯光节照常亮灯，出租车点也在雨雪中运营。市集在户外，清溪川沿线的'
                               '遮雨步道与市厅观景台是躲雨的选择。'),
    ],
    'src_h': '资料来源',
    'src': [
        ('12/10 16:44', '首尔市 — 内孙安', SRC['seoul_light'],
         '首尔光化门灯光节 12/11–1/10、18:00–23:00；立面 18:00 起每 30 分钟一晚 10 场、最后 22:30，'
         '至 1/3；市厅观景台夜间开放 12/11–2/9，周日也开'),
        ('12/10 16:08', '首尔市 — 内孙安', SRC['seoul_night'],
         '岁末深夜交通方案：出租车增 1,000 辆、4 站临时点 12/11・17・18・24 的 23:30–01:00、87 条'
         '线路末班车 12/17–31 延到 01:00、夜猫子公交 140→168 辆、查处 12/7–26'),
        ('12/10', '首尔冬季庆典', SRC['festival'],
         '7 个场地与期间；光化门市集 17:30–22:00，周五、六到 22:30'),
        ('12/10', '首尔冬季庆典 — 节目', SRC['festival_prog'],
         '各场地官方时间（灯光 18:00–23:00）与溜冰场入场费 ₩1,000'),
        ('{mon_day} {time}', 'Apple Weather',
         'https://developer.apple.com/weatherkit/data-source-attribution/',
         '今晚首尔预报：多云、4–5°C、无降水'),
        ('11/23', 'K-ETA 官网 — 法务部',
         'https://www.k-eta.go.kr/portal/board/viewboarddetail.do?bbsSn=332884&locale=en',
         'K-ETA 临时豁免延长到 2027/12/31；以豁免身分入境需提交 e-Arrival Card'),
        ('11/5', '韩国观光公社',
         'https://english.visitkorea.or.kr/',
         '机场 App 叫车 30% 折扣，11/5–12/31，k.ride 或 GoHanpass，折扣码在 7 座机场的'
         'Ride App Pickup 告示牌上'),
    ],
    'foot': ('Korea Travel Bible · 免费、免注册，本页没有任何联盟推广链接。'
             '若与市府或主办方的公告不同，以他们为准。'),
}

PAGES['es'] = {
    'path': 'es/alerts/index.html', 'lang_attr': 'es', 'locale': 'es_ES',
    'title': 'Seúl: luces de Gwanghwamun gratis hasta el 10 de enero',
    'desc': ('Las luces de Gwanghwamun y su mercado, cada noche de 18:00 a 23:00 del 11 dic al '
             '10 de enero, gratis. Autobuses y taxis nocturnos hasta fin de año.'),
    'kicker': 'Korea Travel Bible · avisos de viaje',
    'h1': 'Seúl, {es_day}: las luces se encienden cada noche hasta el 10 de enero',
    'sub': 'Revisado el {es_long}, {time} KST. Las luces de Gwanghwamun se '
           'encendieron el 11 de diciembre y siguen cada noche de 18:00 a 23:00 hasta el 10 de '
           'enero, gratis y sin entrada; el mercado ocupa el lado sur de la plaza hasta las 22:00 '
           '(22:30 viernes y sábado). Vienen dos fechas: el jueves 17 de diciembre Asiana pasa a '
           'Korean Air y el viernes 18 abre la pista de hielo de Seoul Plaza. El plan nocturno de '
           'fin de año sigue en paralelo: paradas de taxi en cuatro estaciones los días 17, 18 y 24 '
           'de diciembre, el último autobús a la 01:00 en 87 rutas desde el 17 y 28 autobuses búho '
           'más. La huelga de trenes sigue desconvocada.',
    'badge': 'CADA NOCHE — GRATIS',
    'calm': True,
    'status_b': 'La quinta edición de Seoul Light Gwanghwamun se encendió el 11 de diciembre y '
                'ilumina la puerta y el lado norte de la plaza cada noche hasta el 10 de enero: seis '
                'obras de fachada hechas para la propia puerta, esculturas de luz por la plaza y un '
                'mercadillo navideño en el lado sur. No hace falta entrada ni reserva. Lo que cambia '
                'esta semana está alrededor: el jueves 17 de diciembre Asiana pasa a Korean Air y el '
                'plan nocturno entra en su tramo fuerte, con paradas de taxis esa noche y el último '
                'autobús de 87 rutas a la 01:00; el viernes 18 abre la pista de hielo de Seoul Plaza.',
    'status_rows': [
        ('17 dic · Asiana', 'En tres días el número de vuelo pasa de OZ a KE. La acumulación familiar y '
                             'las millas no acreditadas cierran el 16 a las 18:00, Star Alliance termina a las 23:59, '
                             'y los billetes premio, mejoras, Cash & Miles y cupones de Asiana se paran del 17 a las '
                             '00:00 al 18 a las 14:00 (38 horas).'),
        ('17 dic · Incheon T2', 'El check-in de Jin Air pasa de la fila E a la J y el autochequeo de '
                                'equipaje de F a L.'),
        ('18 dic · Pista de hielo', 'Seoul Plaza abre el viernes 18 a las 10:00, ₩1.000 con patines y '
                                    'casco, y cierra el 9 de febrero.'),
        ('31 dic · Taxi del aeropuerto', '30% de descuento en viajes pedidos por app desde siete '
                                         'aeropuertos hasta el 31 de diciembre: k.ride o GoHanpass, '
                                         'código en el cartel del punto Ride App Pickup. Los cupones '
                                         'pueden agotarse antes.'),
        ('K-ETA', 'La exención temporal va ahora hasta el 31 de diciembre de 2027 (Ministerio de '
                  'Justicia, 23 de noviembre). Quien entre sin K-ETA presenta una e-Arrival card en '
                  'los tres días anteriores a la llegada.'),
        ('Luces', '11 dic – 10 ene, cada noche 18:00–23:00, gratis'),
        ('Fachada', 'en la puerta, cada 30 min desde las 18:00, 10 pases, último 22:30 — solo hasta el 3 de enero'),
        ('Mercado', 'lado sur de la plaza, hasta 22:00 (vie–sáb 22:30), hasta el 10 de enero'),
        ('Gratis', 'sin entrada, sin reserva y sin app: la plaza es de todos'),
        ('Parada de taxi', '23:30–01:00 en Seúl, Yongsan, Gangnam y Suseo — 17, 18 y 24 dic (la noche '
                            'de apertura del 11 ya pasó)'),
        ('Último bus', 'a la 01:00 en 87 rutas desde el 17 dic, salvo domingos y festivos'),
        ('Trenes', 'normal: la huelga del 10 dic sigue desconvocada, el voto sindical es del 21 al 23 dic'),
    ],
    'tl_h': 'Cada noche, hora a hora',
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
        ('Es gratis', 'Ni entrada ni reserva para las luces o el mercado. Lo único que cuesta dinero '
                      'es la pista de hielo, ₩1.000 desde el 18 de diciembre.'),
        ('Cómo llegar', 'La estación de Gwanghwamun (línea 5): la salida 9 da a la plaza y la 7 a su '
                        'extremo sur, y el pasaje Haechi Madang cruza bajo la calle, algo que se '
                        'agradece una noche fría. Gwanghwamun (línea 3) y City Hall (líneas 1 y 2) '
                        'quedan a una parada. Los 109 lugares verificados están en un solo mapa.'),
        ('Cuánta gente', 'Los fines de semana son lo más lleno; entre semana '
                         'después de las 20:00 hay menos gente. Seúl publica la ocupación en directo '
                         'de Gwanghwamun y Deoksugung en su portal de datos.'),
        ('Qué ponerse', 'De 3 a 5 °C durante la noche, sin lluvia y con nubes. La plaza está '
                        'a cielo abierto y el viento baja por Sejong-daero: capa de abrigo, guantes y '
                        'calzado para estar de pie.'),
    ],
    'wx_h': 'Esta noche en Seúl: nubes, 4–5 °C',
    'wx_b': 'Nubes de 18:00 a 23:00, 5 °C en el primer pase y 4 °C a las 23:00, sin precipitación '
            'en el pronóstico por horas. El martes sigue nublado, de 2 a 7 °C, y el miércoles llega '
            'la lluvia. El sol se pone a las 17:14, así que el primer pase ya cae sobre un cielo negro.',
    'act_h': 'Tres casos — cómo están ahora',
    'act': [
        ('Esta noche en Seúl', 'Vaya a las 18:00 al primer pase, o después de las 20:00 si es entre '
                               'semana; el lunes es la noche más tranquila. Línea 5 hasta Gwanghwamun; si '
                               'se queda después de las 23:00, tome un bus búho (martes a sábado).'),
        ('Un KTX, SRT o vuelo del 17 al 18 de diciembre', 'La huelga sigue desconvocada y los trenes '
                                                          'van con su horario normal, pero el 17 de '
                                                          'diciembre Asiana pasa a Korean Air: los '
                                                          'billetes premio y las mejoras se paran del 17 '
                                                          'a las 00:00 al 18 a las 14:00, y las millas '
                                                          'se agrupan hasta el 16 a las 18:00.'),
        ('Una noche larga del 17 al 31 de diciembre', 'El último bus sale a la 01:00 en 87 rutas, salvo '
                                                     'domingos y festivos, y hay 168 autobuses búho de '
                                                     'martes a sábado, así que terminar a la 01:00 es '
                                                     'viable. Las paradas de taxi son solo tres '
                                                     'noches.'),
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
        ('Seoul Winter Festival', 'https://winterfestival.co.kr/en/',
         'el programa oficial y el horario de cada sede.'),
        ('Seoul Light Gwanghwamun', 'https://www.seoullightgwanghwamun.com/en',
         'la web del festival: las obras y los pases.'),
        ('Ocupación en directo', 'https://data.seoul.go.kr/SeoulRtd/map',
         'el mapa de gente en tiempo real de Gwanghwamun y Deoksugung.'),
        ('TOPIS', 'https://topis.seoul.go.kr/',
         'llegadas de bus, rutas búho y tráfico, del centro de tráfico municipal.'),
        ('Ayuntamiento de Seúl (inglés)', 'https://english.seoul.go.kr/',
         'los anuncios de la ciudad; el teléfono 120 atiende en inglés y el 1330, 24 horas.'),
    ],
    'faq_h': 'Preguntas frecuentes',
    'faq': [
        ('¿Hace falta entrada para las luces?', 'No. Seoul Light Gwanghwamun y el mercado son gratis y '
                                                'sin reserva: se entra andando a la plaza. Solo cobra '
                                                'la pista de hielo de Seoul Plaza, ₩1.000, que abre el '
                                                '18 de diciembre.'),
        ('¿A qué hora conviene ir?', 'A las 18:00, al primer pase, cuando se enciende la puerta. Entre '
                                     'semana después de las 20:00 es lo más tranquilo; viernes y '
                                     'sábado es lo más lleno y el mercado aguanta hasta las 22:30.'),
        ('¿La fachada es todas las noches?', 'Todas las noches desde las 18:00, cada 30 minutos, diez '
                                             'pases con el último a las 22:30, pero solo hasta el 3 de '
                                             'enero. Del 4 al 10 de enero siguen las esculturas y el '
                                             'mercado, sin fachada.'),
        ('¿Cómo vuelvo después de las luces?', 'El metro circula hasta cerca de medianoche. Después: '
                                               'taxi en la parada temporal (23:30–01:00 los días 17, '
                                               '18 y 24 de diciembre, en Seúl, Yongsan, Gangnam y '
                                               'Suseo) o un bus búho, de martes a sábado.'),
        ('¿De verdad hay buses hasta la 01:00?', 'Del 17 al 31 de diciembre, sí: en las 87 rutas que '
                                                 'pasan por 11 puntos, el último bus llega al punto '
                                                 'antes de la 01:00. No los domingos ni festivos, y la '
                                                 'prórroga empieza el 17, no antes.'),
        ('¿Puedo pagar el taxi con tarjeta?', 'Casi todos los taxis de Seúl aceptan tarjeta y el precio '
                                              'es el del taxímetro. Si le piden una tarifa fija o más '
                                              'que el taxímetro, es justo lo que la ciudad multa hasta '
                                              'el 26 de diciembre: apunte la matrícula y llame al 120.'),
        ('¿Sigue la huelga de trenes?', 'No. La huelga prevista para el 10 de diciembre se desconvocó a '
                                        'las 23:55 del día 9 y desde entonces todo circula con '
                                        'normalidad. Los afiliados votan del 21 al 23 de diciembre, así '
                                        'que un nuevo preaviso es posible; esta página lo recogería.'),
        ('¿Necesito K-ETA para entrar?', 'No si viene de los países cubiertos por la exención '
                                         'temporal, que ahora va hasta el 31 de diciembre de 2027 '
                                         '(Ministerio de Justicia, 23 de noviembre). Si entra sin '
                                         'K-ETA, presente una e-Arrival card en los tres días '
                                         'anteriores a la llegada.'),
        ('¿Y si llueve o nieva?', 'Las luces se mantienen y las paradas de taxi funcionan también con '
                                  'lluvia o nieve. El mercado es al aire libre: las arcadas del '
                                  'Cheonggyecheon y el mirador del Ayuntamiento son los planes secos.'),
    ],
    'src_h': 'De dónde viene',
    'src': [
        ('10 dic, 16:44', 'Ayuntamiento de Seúl — naesohnan', SRC['seoul_light'],
         'Seoul Light Gwanghwamun 11 dic – 10 ene, 18:00–23:00; fachada cada 30 minutos desde las '
         '18:00, diez pases, último a las 22:30, hasta el 3 de enero; mirador del Ayuntamiento 11 dic – '
         '9 feb, domingos incluidos'),
        ('10 dic, 16:08', 'Ayuntamiento de Seúl — naesohnan', SRC['seoul_night'],
         'el plan nocturno de fin de año: 1.000 taxis más, paradas temporales en cuatro estaciones '
         '23:30–01:00 los días 11, 17, 18 y 24 de diciembre, 87 rutas de bus hasta la 01:00 del 17 al '
         '31 de diciembre, autobuses búho de 140 a 168, la campaña contra el cobro abusivo del 7 al 26 '
         'de diciembre'),
        ('10 dic', 'Seoul Winter Festival', SRC['festival'],
         'las siete sedes y sus fechas; el mercado de Gwanghwamun 17:30–22:00, hasta las 22:30 viernes '
         'y sábado'),
        ('10 dic', 'Seoul Winter Festival — programas', SRC['festival_prog'],
         'el horario oficial de cada sede (18:00–23:00 para las luces) y la entrada de ₩1.000 de la '
         'pista de hielo'),
        ('{src_short_es}, {time}', 'Apple Weather',
         'https://developer.apple.com/weatherkit/data-source-attribution/',
         'el pronóstico de Seúl para esta noche: nubes, 4–5 °C, sin precipitación'),
        ('23 nov', 'Portal K-ETA — Ministerio de Justicia',
         'https://www.k-eta.go.kr/portal/board/viewboarddetail.do?bbsSn=332884&locale=en',
         'la exención temporal de K-ETA prorrogada hasta el 31 de diciembre de 2027, y la '
         'e-Arrival card para quien entra sin una'),
        ('5 nov', 'Organización de Turismo de Corea',
         'https://english.visitkorea.or.kr/',
         '30% de descuento en taxis pedidos por app desde el aeropuerto, del 5 de noviembre al 31 '
         'de diciembre de 2026, k.ride o GoHanpass, código en el cartel de los siete puntos Ride '
         'App Pickup'),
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
  <description>Announced strikes, closures, festivals and same-day changes that affect a trip to Korea. Checked each morning at 06:30 KST; the newest check is the newest item.</description>
  <language>en</language>
  <lastBuildDate>{rss_date}</lastBuildDate>
  <item>
    <title>Seoul Light Gwanghwamun is on every night to 10 January, free — and the year-end late-night plan runs on</title>
    <link>https://koreatravelbible.com/en/alerts/</link>
    <guid isPermaLink="true">https://koreatravelbible.com/en/alerts/</guid>
    <pubDate>{rss_date}</pubDate>
    <category>seoul</category>
    <description>Seoul Light Gwanghwamun opened at 18:00 on 11 December on Gwanghwamun Square and runs every night to 10 January, 18:00–23:00, free and with no booking; the Gwanghwamun Market fills the south side of the square to 22:00 (22:30 on Friday and Saturday) over the same dates. The media facade on the gate plays every 30 minutes from 18:00, ten shows a night, the last starting 22:30, and only until 3 January. The City Hall sky observatory keeps night hours to 9 February, Sundays included. From the same evening Seoul runs its year-end late-night plan: temporary taxi stands at Seoul Station, Yongsan, Gangnam and Suseo, 23:30–01:00 on 11, 17, 18 and 24 December; from 17 to 31 December the last bus on 87 routes through 11 hubs moves to 01:00, Sundays and public holidays excepted; and owl buses go from 140 to 168 a night, Tuesday to Saturday. The rail strike set for 10 December stays called off, with the union's vote still pending.</description>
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
