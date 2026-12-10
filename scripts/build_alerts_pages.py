#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the issue-timeline alert pages: /en/alerts/, /ja/alerts/, /tw/alerts/,
/cn/alerts/ and /es/alerts/ — plus the /alerts/ entry redirect and /alerts/feed.xml.

Why this page exists: on 9 December 2026 a KORAIL strike was announced for
09:00 on 10 December. It was suspended that night at 23:55 with a tentative
agreement, so the page's job today is the three answers a visitor needs — is it
still happening, does my train run, and what is left to watch (the members'
vote). Every line is dated, and anything that belongs to a strike day that did
not happen is labelled as such.

The one editorial rule: this is a crisis page, so it carries NO affiliate link,
button or script — no Klook, KKday, Airalo, no Travelpayouts. It links only the
free tools and the verified place map.

Re-stamped at 07:00 KST on 11 December: 10 December, the day the strike was set
for, ran to KORAIL's normal timetable (Money Today 15:57 on 10 December, YTN
03:52), and the timetable is normal again today. The only open item is the
members' vote: the union plans it about a week after the 9 December deal, with
the date not yet fixed. A page that says "today" must say which day it was
checked, so every date-bound line carries one.

    python3 scripts/build_alerts_pages.py            # write the five pages + feed + redirect
    python3 scripts/build_alerts_pages.py --check    # verify the files on disk, write nothing

What the build refuses (exit 2): a <title> over 70 UTF-8 bytes, a meta
description over 160 characters, Hangul on a page whose <html lang> is not
Korean, and on the Chinese page any <script> at all or any external font/CDN.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
BASE = 'https://koreatravelbible.com'
CN_HOST = 'https://cn.koreatravelbible.com'
STAMP_DATE = '2026-12-11'   # the check on the page, the sitemap lastmod, dateModified
PUB_DATE = '2026-12-10'     # the day the issue page was first published
STAMP_TIME = '07:00'
NEXT_CHECK = '11 Dec 18:00 KST'
RSS_DATE = 'Fri, 11 Dec 2026 07:00:00 +0900'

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

SRC = {
    'yonhap': 'https://www.yna.co.kr/view/AKR20261208148351063',
    'newsis': 'https://www.newsis.com/view/NISX20261208_0003900535',
    'mt': 'https://www.mt.co.kr/estate/2026/12/09/2026120819390429381',
    'mt_vote': 'https://www.mt.co.kr/estate/2026/12/10/2026121015434645803',
    'seoulpn': 'https://go.seoul.co.kr/news/newsView.php?id=20261209019006',
    'yonhap_seoul': 'https://www.yna.co.kr/view/AKR20261209068600004',
    'fnnews': 'https://www.fnnews.com/news/202612091029575434',
    'khan': 'https://www.khan.co.kr/article/202612092107001',
    'ytn': 'https://www.ytn.co.kr/_ln/0102_202612092143558018',
    'yonhap_deal': 'https://www.yna.co.kr/view/AKR20261210000251063',
    'chosun': 'https://www.chosun.com/national/transport-environment/2026/12/10/TEMVY4NASVCMLE2PEU4GXKEVQU/',
    'ytn_morning': 'https://www.ytn.co.kr/_ln/0102_202612100352189169',
}

# ------------------------------------------------------------------- the copy
# Each page is written in its own language. No Korean text on a non-Korean page
# (the build fails on Hangul), which is why station and company names are given
# in the language of the page only.
PAGES = {}

PAGES['en'] = {
    'path': 'en/alerts/index.html', 'lang_attr': 'en', 'locale': 'en_US',
    'title': 'Korea rail strike 10 Dec: called off, trains running normally',
    'desc': ('The 10 Dec KORAIL strike was called off by a tentative deal late on 9 Dec. '
             'KTX, SRT, conventional trains and Seoul Metro ran normally, and still do.'),
    'kicker': 'Korea Travel Bible · travel alerts',
    'h1': 'Korea rail strike on 10 December: called off, trains run normally',
    'sub': ('Checked Friday 11 December 2026, 07:00 KST. The strike is off and the timetable is '
            'normal: KORAIL and the union reached a tentative agreement at 23:55 on 9 December, '
            '10 December, the day the strike was set for, ran with every train on time, and no '
            'notice is in effect for 11 December either. One step is left — the members\' vote, '
            'which the union plans about a week after the deal.'),
    'badge': 'STRIKE CALLED OFF — NORMAL SERVICE',
    'calm': True,
    'status_b': ('KORAIL and the rail union reached a tentative agreement at 23:55 on 9 December, '
                 'nine hours after the final round of talks began, and the union suspended the '
                 'general strike that would have started at 09:00 on 10 December. Every train ran '
                 'to the normal timetable that day — KTX, SRT, conventional trains and the '
                 'metropolitan lines KORAIL operates — and it stays normal. One step is left: the '
                 'deal becomes final when union members vote for it, a vote the union plans for '
                 'about a week after the agreement.'),
    'status_rows': [
        ('Strike', 'suspended — the 09:00 start on 10 December was called off'),
        ('Agreement', 'tentative deal at 23:55 on 9 Dec, after talks that began at 15:00'),
        ('What was agreed', 'safety staffing, promotion rules, the two-to-a-room rule withdrawn, '
                            'crew rooms'),
        ('Trains, 10 and 11 Dec', 'normal timetable on every line, both days: KTX, SRT, '
                                  'conventional, Seoul metro'),
        ('Still ahead', 'a vote of union members, planned about a week after the deal; the date is '
                        'not fixed yet'),
        ('If they reject it', 'the union can call the strike again, and this page is rewritten the '
                              'day it does'),
    ],
    'tl_h': 'The two weeks that led here',
    'tl': [
        ('26 Nov – 4 Dec', 'Work-to-rule by the same union: trains ran, but late. It ended on '
                           '4 December and timetables have been normal since 5 December.'),
        ('8 Dec, 13:00–15:00', "Fourth main negotiation at KORAIL's Seoul head office. It broke "
                               'up after two hours: safety staffing and promotion rules are still apart.'),
        ('9 Dec, 09:00', "The government's joint emergency transport headquarters opens, with the "
                          'land ministry and both rail operators, for as long as the strike lasts.'),
        ('9 Dec, 10:36', 'Seoul City publishes its fallback: 18 extra trains a day on lines 1, 3 '
                          'and 4, five more train sets on standby, and room for about 36,000 '
                          'more passengers a day.'),
        ('9 Dec, 15:00', 'Working-level talks by job type begin. The union says promotion rules '
                          'moved a little; safety staffing did not move at all.'),
        ('9 Dec, 20:50', 'The fourth main negotiation resumes at KORAIL, a day after it broke off '
                          '— the company asked for it, the union says.'),
        ('9 Dec, 21:00', "The union's deadline arrives with no deal and no breakdown: both sides "
                         'stay at the table.'),
        ('9 Dec, 23:55', 'A tentative agreement: safety staffing, promotion rules, withdrawal of '
                          'the two-to-a-room accommodation rule and better crew rooms. The union '
                          'suspends the strike and cancels the launch rallies set for 10 December.'),
        ('10 Dec, 04:10', 'This page is rewritten here: no strike, normal timetable, and one step '
                          'left — the members\' vote.'),
        ('10 Dec, 09:00', 'The hour the strike would have started. It did not: the trains ran '
                          'normally.'),
        ('10 Dec, 14:00', 'The launch rallies in Gwanghwamun, Busan and Daejeon were cancelled.'),
        ('11 Dec, 06:30', 'A second morning with the notice off and no disruption announced. The '
                          'members\' vote is still to come — about a week after the deal, the '
                          'union says, with no date fixed yet.'),
    ],
    'aff_h': 'What a strike day would have been',
    'aff_lead': 'None of this applies: the strike was suspended before it began. These are '
                "the operator's own strike-day figures, kept so the page is still right if the "
                'members vote the deal down.',
    'aff': [
        ('KTX and SRT', "fewer high-speed trains. KORAIL's plan for a strike day is 77.1% of "
                        'KTX trains and 75.4% on the metro lines it runs, with Saemaeul at 59.1% '
                        'and Mugunghwa at 62.5%; in the 2024 strike KTX ran at 66.8%.'),
        ('Saemaeul, Mugunghwa, Nuri-ro, ITX-Maum', 'conventional trains run on a reduced timetable.'),
        ('Lines 1, 3 and 4', 'these lines carry both Seoul Metro trains and KORAIL trains. The '
                             'KORAIL sections — the outer part of Line 1 and the KORAIL stretch of '
                             "Lines 3 and 4 — can lose trains, so a line can be half-normal while "
                             "Seoul Metro's own service is untouched."),
        ('Gyeongui–Jungang, Gyeongchun, Suin–Bundang, Gyeonggang', 'KORAIL-run suburban lines, '
                                                                   'with fewer trains. In 2024 '
                                                                   'Gyeongui–Jungang ran 90% at '
                                                                   'rush hour and about 60% the '
                                                                   'rest of the day.'),
        ('Nationwide', 'fewer long-distance seats in the week before Christmas — the same days '
                       'families travel.'),
    ],
    'ok_h': 'What runs normally today',
    'ok': [
        ('AREX, the airport railroad', 'a different company (Airport Railroad Co.). Its own '
                                        'dispute was settled on 13 November, so it was never part '
                                        'of this one: express and all-stop trains run to Incheon '
                                        'Airport as normal.'),
        ('Seoul Metro lines 1–8', "Seoul Metro's 25 November strike was called off, and the lines "
                                  'it runs are on their normal timetable today; the KORAIL trains '
                                  'on lines 1, 3 and 4 are running too.'),
        ('Line 9, Incheon lines 1 and 2', 'no strike at any point: normal service.'),
        ('City buses and airport buses', 'normal service. Seoul had 344 routes ready to run their '
                                         'rush-hour frequencies an hour longer for a strike day; '
                                         'today they keep their usual timetable.'),
    ],
    'city_h': 'What Seoul had ready',
    'city_lead': 'Announced by Seoul City at 10:36 on 9 December for a strike that did not '
                 'happen. None of it is in use today.',
    'city': [
        ('Lines 1, 3 and 4', '18 extra trains a day on the three lines KORAIL shares with Seoul '
                             'Metro: 8 on line 1 between Seoul Station and Cheongnyangni, 6 on '
                             'line 3 between Gupabal and Ogeum, 4 on line 4 between Bulamsan '
                             '(Danggogae until 2024) and Sadang. Five more train sets stand ready, '
                             'and the city counts about 36,000 extra riders a day.'),
        ('City buses', '344 routes run their rush-hour frequencies an hour longer: 06:00–09:00 '
                       'in the morning (from 07:00) and 17:00–20:00 in the evening (from 19:00).'),
        ('Live information', 'Bus-stop signs, road signs and the city traffic site '
                             'topis.seoul.go.kr show the real-time position.'),
        ('Normal either way', "Seoul Metro's own sections, Line 9, the Sillim Line and the "
                              'Ui-Sinseol Line run as usual.'),
    ],
    'wx_h': '10 December was wet; 11 December is drier',
    'wx_b': '10 December in Seoul was drizzle almost all day, 3–6 °C, a 96% chance of '
            'precipitation. 11 December is drier but not dry: partly cloudy, 3–8 °C, with a small '
            'chance of light drizzle. With every train on its normal timetable, the weather is the '
            'only thing left to plan around: one line, or somewhere indoors.',
    'act_h': 'Three cases — how they stand now',
    'act': [
        ('Flying out of Incheon on 11–13 Dec', 'go as planned: AREX and the airport buses run, and '
                                              'so do the KORAIL trains to Seoul Station. Leave '
                                              'the usual margin for the weather.'),
        ('A KTX or SRT ticket on 11 Dec or later', 'travel as booked. There is no reduced '
                                                   'timetable and no cancellation question: '
                                                   'KORAIL ran its normal schedule on 10 December '
                                                   'and is running it now. Check the train number '
                                                   'the evening before, as you always would.'),
        ('In Seoul on 11–13 Dec', 'every line and every bus runs normally, and the 14:00 rally at '
                                  'Gwanghwamun was cancelled, so there is no square to avoid. The '
                                  'weather plan still applies.'),
    ],
    'free_h': 'Free ways around it',
    'free_lead': 'No account, no payment, nothing to install.',
    'free': [
        ("Build today's route, stop by stop", L('en', 'dayroute')),
        ('The whole subway and airport rail map', L('en', 'transit')),
        ('Airport to your hotel: time and fare', L('en', 'calc')),
        ('23 places in Seoul that work in the rain', L('en', 'rain')),
        ('What is open near you now — 109 verified places', L('en', 'nearby')),
    ],
    'chk_h': 'Check it yourself',
    'chk': [
        ('KORAIL', 'https://www.letskorail.com',
         'train-by-train cancellations and the reduced timetable, plus the KORAIL Talk app.'),
        ('Airport Railroad (AREX)', 'https://www.arex.or.kr', 'airport train notices.'),
        ('Seoul Metro', 'https://www.seoulmetro.co.kr', 'line-by-line service notices.'),
        ('Ministry of Land, Infrastructure and Transport', 'https://www.molit.go.kr',
         "the government's emergency transport measures."),
    ],
    'faq_h': 'Questions we get',
    'faq': [
        ('Is there a strike today?', 'No. The strike due to start at 09:00 on 10 December was '
                                     'suspended after a tentative agreement at 23:55 on 9 '
                                     'December, and every train runs to its normal timetable '
                                     'today.'),
        ('Is it over for good?', 'Not yet. Union members still vote on the tentative agreement — '
                               'about a week after the deal, the union says, with no date fixed '
                               'yet. If they reject it the union can call the strike again, and '
                               'KORAIL would publish a reduced timetable first; this page is '
                               'rewritten the day that happens.'),
        ('Will the airport train run?', 'Yes. AREX is run by a separate company and was never part '
                                        'of this dispute.'),
        ('My KTX is on 11 or 12 December. Does it run?', 'Yes, at its normal time. No train was '
                                                        'cancelled over this dispute — 10 '
                                                        'December ran normally too — so there is '
                                                        'nothing to rebook or refund.'),
        ('Do the city buses change?', 'No. Seoul and Busan city buses and the airport '
                                       'limousine buses run their normal timetable today; the '
                                       '344-route rush-hour extension the city had ready was for '
                                       'a strike day.'),
        ('What was agreed?', 'The union says the deal covers safety staffing, changes to the '
                             'promotion system, withdrawal of the two-to-a-room accommodation '
                             'rule, and improvements to crew rooms and lodging.'),
        ('Does this change a trip later in December?', 'Not for now: the notice is off and the '
                                                     'timetable is normal. A rejection in the '
                                                     'members\' vote could bring a new notice, '
                                                     'which this page would carry.'),
    ],
    'src_h': 'Where this comes from',
    'src': [
        ('8 Dec, 17:06', 'Yonhap', SRC['yonhap'],
         'the fourth negotiation broke up; the union sets 21:00 on 9 December'),
        ('8 Dec, 15:47', 'Newsis', SRC['newsis'], "the same, in the union's wording"),
        ('9 Dec, 03:00', 'Money Today', SRC['mt'],
         "the ministry's 9 December meeting, the 75% target and 2024's 66.8%"),
        ('9 Dec, 00:57', 'Seoul Shinmun', SRC['seoulpn'],
         'Gyeonggi and Incheon buses and trams; which sections KORAIL runs'),
        ('9 Dec, 10:36', 'Yonhap', SRC['yonhap_seoul'],
         "Seoul City's emergency transport plan: 18 extra trains, 344 bus routes, about "
         '36,000 more passengers a day'),
        ('9 Dec, 10:29', 'Financial News (Yonhap)', SRC['fnnews'],
         'the issues still open — staffing, promotion rules and crew rooms — and the door left '
         'open for a late deal'),
        ('9 Dec, 21:07', 'Kyunghyang Shinmun', SRC['khan'],
         'the main negotiation resumed at 20:50: promotion rules edged closer, safety staffing did '
         "not; KORAIL's strike-day plan, KTX 77.1% and metro 75.4%"),
        ('9 Dec, 21:43', 'YTN', SRC['ytn'],
         'from KORAIL\'s Seoul head office at 21:43: five hours of working-level talks, the main '
         'table back at 20:50, staffing and some promotions still open, no deadline set for tonight'),
        ('10 Dec, 00:02', 'Chosun Ilbo', SRC['chosun'],
         'the settlement, which this paper times at 23:50: strike withdrawn, trains normal'),
        ('10 Dec, 00:54', 'Yonhap', SRC['yonhap_deal'],
         'the tentative agreement at 23:55 after nine hours of talks, the strike suspended, '
         'every train normal on 10 December'),
        ('10 Dec, 03:52', 'YTN', SRC['ytn_morning'],
         'the morning report: commuter trains running normally, the members\' vote still to come'),
        ('10 Dec, 15:57', 'Money Today', SRC['mt_vote'],
         "the union's plan for the members' vote about a week after the deal, with the date not "
         'fixed yet'),
        ('9 Dec, 06:40', 'Apple Weather',
         'https://developer.apple.com/weatherkit/data-source-attribution/',
         'the Seoul forecast for 10 and 11 December'),
    ],
    'foot': ('Korea Travel Bible · free, no account, and no affiliate links on this page. '
             "If an operator's own notice disagrees with this page, the operator is right."),
}

PAGES['ja'] = {
    'path': 'ja/alerts/index.html', 'lang_attr': 'ja', 'locale': 'ja_JP',
    'title': '韓国鉄道スト12/10 中止｜全列車が平常運転',
    'desc': ('12/10 09:00予告のコレイル無期限ストは、12/9 23:55の暫定合意で見送り。'
             'KTX・SRT・在来線・首都圏電鉄は10日も平常どおり運転され、いまも平常ダイヤです。'),
    'kicker': 'Korea Travel Bible · 韓国交通アラート',
    'h1': '12月10日の韓国鉄道スト：中止 — 全列車が平常運転',
    'sub': '2026年12月11日 07:00（韓国時間）確認。ストは見送られ、ダイヤは平常のままです。'
           'コレイルと労組は12月9日23:55に暫定合意し、ストが予定されていた12月10日も全列車が平常どおり運転されました。'
           '11日も新たな予告は出ていません。残るのは組合員の投票で、労組は合意から約1週間後に実施するとしています。',
    'badge': 'スト中止 — 平常運転',
    'calm': True,
    'status_b': 'コレイルと鉄道労組は12月9日23:55、最後の交渉開始から約9時間で暫定合意に達し、12月10日09:00に'
                '予定していた無期限ストを見送りました。10日はKTX・SRT・在来線・自社運行の首都圏電鉄のすべてが'
                '平常ダイヤで運転され、ダイヤはその後も平常のままです。残るのは組合員の投票で、'
                '労組は合意から約1週間後に実施するとしています。',
    'status_rows': [
        ('スト', '中止 — 12/10 09:00の開始は見送り'),
        ('合意', '12/9 23:55に暫定合意（15:00からの交渉で決着）'),
        ('合意内容', '安全人員の補充、昇進制度の改善、2人1室の指示撤回、宿舎・処所の改善'),
        ('12/10・11の列車', '両日とも全線平常ダイヤ：KTX・SRT・在来線・首都圏電鉄'),
        ('これから', '組合員の投票。労組は合意から約1週間後としており、日程は未定'),
        ('否決された場合', '労組はストを再び予告できます。その場合は当日中に本ページを書き換えます'),
    ],
    'tl_h': 'ここまでの2週間',
    'tl': [
        ('11/26〜12/4', '同じ労組による順法闘争。列車は走ったものの遅れた。12/4に終わり、12/5から平常ダイヤ。'),
        ('12/8 13:00〜15:00', 'コレイルのソウル本部で第4回本交渉。2時間で中断し、安全人員と昇進制度で隔たりが残る。'),
        ('12/9 09:00', '政府合同の非常対策本部が発足。国土部と鉄道の営業者も入り、スト期間中は運営を続けます。'),
        ('12/9 10:36', 'ソウル市が代替輸送策を発表。コレイル連係の1・3・4号線を1日18回増発し、'
                         '電車5編成を待機、1日約3万6千人の追加輸送を見込みます。'),
        ('12/9 15:00', '職種別の実務交渉が始まる。労組によれば昇進制度はやや前進、安全人員はまったく進まず。'),
        ('12/9 20:50', '第4回本交渉がコレイルで再開。中断から1日。会社側の申し入れで再開したと労組。'),
        ('12/9 21:00', '期限が来ても合意も決裂もなく、双方が席を離れない。'),
        ('12/9 23:55', '暫定合意。安全人員の補充、昇進制度の改善、2人1室の指示撤回、宿舎・処所の改善で一致し、'
                        '労組はストを見送り、12/10の出陣式も取りやめました。'),
        ('12/10 04:10', '本ページをここで書き換え。ストはなく、平常ダイヤ。残るのは組合員の投票だけです。'),
        ('12/10 09:00', 'ストが始まるはずだった時刻。実施されず、列車は平常どおり運転されました。'),
        ('12/10 14:00', '光化門・釜山駅・大田駅で予定されていた出陣式は中止されました。'),
        ('12/11 06:30', '予告は下りたまま2日目の朝、運休の発表もありません。組合員の投票は合意から'
                         '約1週間後とされ、日程はまだ出ていません。'),
    ],
    'aff_h': 'ストが実施されていたら',
    'aff_lead': 'いずれも適用されません。ストは始まる前に見送られました。以下は事業者が公表していた'
                'スト時の計画で、組合員の投票で否決された場合に備えて残しています。',
    'aff': [
        ('KTX・SRT', '高速列車が減便。コレイルのスト時計画はKTX 77.1%、自社運行の首都圏電鉄75.4%、'
                     'セマウル59.1%、ムグンファ62.5%。2024年のストではKTXは66.8%でした。'),
        ('セマウル・ムグンファ・ヌリロ・ITX-マウム', '在来線も減便ダイヤでの運行になります。'),
        ('1・3・4号線', 'この3路線はソウル交通公社とコレイルの列車が混在しています。コレイル区間'
                        '（1号線の郊外部分、3・4号線のコレイル区間）は減便になり得ます。公社の列車はストの対象外です。'),
        ('京義中央線・京春線・水仁盆唐線・京江線', 'コレイルが運行する広域路線で減便。2024年は京義中央線が'
                                                    'ラッシュ時90%、それ以外は約60%でした。'),
        ('全国', 'クリスマス前の週、家族が移動する同じ日に長距離の座席が減ります。'),
    ],
    'ok_h': '本日、平常どおりのもの',
    'ok': [
        ('空港鉄道（AREX）', '別会社（空港鉄道株式会社）。11月13日に労使が妥結し、今回のストの対象外でした。'
                             '仁川空港行きの直通・一般列車は平常どおりです。'),
        ('ソウル交通公社 1〜8号線', '11月25日のストは中止され、公社の路線は本日平常ダイヤです。'
                                    '1・3・4号線を走るコレイルの列車も運転しています。'),
        ('9号線・仁川1・2号線', 'スト予告はなく、平常運行です。'),
        ('市内バス・空港バス', '平常運行です。ソウル市はスト時に備えて344路線の集中配車を1時間延長する'
                               '用意をしていましたが、本日は通常のダイヤです。'),
    ],
    'city_h': 'ソウル市が用意していたもの',
    'city_lead': '実施されなかったストに備えて、ソウル市が12月9日10:36に発表した内容です。本日は適用されません。',
    'city': [
        ('1・3・4号線', 'コレイルとソウル交通公社が分け合って運行する3路線で1日18回の増発。'
                        '1号線 ソウル駅〜清凉里が8回、3号線 旧把撥〜梧琴が6回、4号線 仏岩山'
                        '（2024年までタンゴゲ）〜舎堂が4回です。電車5編成を追加で待機させ、'
                        '1日約3万6千人の追加輸送を見込みます。'),
        ('市内バス', '344路線の集中配車時間を朝夕それぞれ1時間延長します。朝は06:00〜09:00'
                      '（従来07:00〜09:00）、夕は17:00〜20:00（従来17:00〜19:00）です。'),
        ('リアルタイム情報', 'バス停の案内表示、道路の電光掲示、ソウル市交通情報システム'
                             '（topis.seoul.go.kr）で確認できます。'),
        ('これまでどおり', 'ソウル交通公社が運行する区間、9号線、新林線、牛耳新設線は平常どおりです。'),
    ],
    'wx_h': '12月10日は雨、11日は降ったりやんだり',
    'wx_b': '12月10日のソウルは一日じゅう霧雨、3〜6℃、降水確率96%。11日は少し乾きますが、晴れではありません。'
            '曇り時々晴れた3〜8℃、にわか雨の予報が出ています。列車は平常ダイヤなので、考えるのは天気のことだけ。'
            '1路線で完結させるか、屋内で過ごす日です。',
    'act_h': '3つの場合 — いまの状況',
    'act': [
        ('12/11〜13に仁川空港から出国する', '予定どおりで大丈夫です。空港鉄道も空港バスも動き、'
                                            'ソウル駅までのコレイルの列車も平常どおり。天気の分だけ余裕を。'),
        ('12/11以降のKTX・SRTの切符がある', '切符のまま乗れます。減便ダイヤも払い戻しの話もありません。'
                                            '10日も平常どおり運転されました。前日の夜に列車番号を確認する、'
                                            'いつもの習慣だけで十分です。'),
        ('12/11〜13にソウルにいる', '全路線・全バスが平常どおりで、光化門の14:00の出陣式も中止されました。'
                                    '避ける広場はありません。雨の日の計画だけ立てておけば大丈夫です。'),
    ],
    'free_h': '無料の代替案',
    'free_lead': '登録も支払いもインストールも要りません。',
    'free': [
        ('今日のルートを駅ごとに組み立てる', L('ja', 'dayroute')),
        ('地下鉄・空港鉄道の全路線図', L('ja', 'transit')),
        ('空港からホテルまで：時間と運賃', L('ja', 'calc')),
        ('雨の日でも開いているソウル23か所', L('ja', 'rain')),
        ('いま近くで開いている場所 — 検証済み109か所', L('ja', 'nearby')),
    ],
    'chk_h': '自分で確認する',
    'chk': [
        ('KORAIL', 'https://www.letskorail.com', '列車ごとの運休と減便ダイヤ、KORAIL Talk アプリ。'),
        ('空港鉄道（AREX）', 'https://www.arex.or.kr', '空港鉄道のお知らせ。'),
        ('ソウル交通公社', 'https://www.seoulmetro.co.kr', '路線ごとの運行情報。'),
        ('国土交通部', 'https://www.molit.go.kr', '政府の非常輸送対策。'),
    ],
    'faq_h': 'よくある質問',
    'faq': [
        ('いまストをしていますか？', 'いいえ。12/10 09:00開始予定のストは、12/9 23:55の暫定合意で見送られました。'
                                     '本日は全列車が平常ダイヤです。'),
        ('空港鉄道は動きますか？', '動きます。AREXは別会社で、今回の労使紛争の対象外でした。'),
        ('12/11・12のKTXは動きますか？', '動きます。平常どおりの時刻です。今回の紛争で運休はなく、10日も'
                                       '平常どおりでした。変更も払い戻しも要りません。'),
        ('これで終わりですか？', 'まだです。暫定合意は組合員の投票にかけられます。労組は合意から約1週間後としており、'
                                  '日程はまだ決まっていません。否決されれば労組は再びストを予告でき、その場合は'
                                  'コレイルが減便ダイヤを先に公表します。その日は本ページも書き換えます。'),
        ('何に合意したのですか？', '労組によれば、安全人員の補充、昇進制度の改善、2人1室の宿舎指示の撤回、'
                                  '宿舎・処所の改善です。'),
        ('12月後半の旅行への影響は？', 'いまはありません。予告は取り下げられ、ダイヤは平常です。'
                                        '投票で否決されれば新しい予告が出る可能性があり、そのときは本ページに反映します。'),
    ],
    'src_h': '情報の出どころ',
    'src': [
        ('12/8 17:06', '聯合ニュース', SRC['yonhap'], '第4回本交渉の中断と、12/9 21:00の労組期限'),
        ('12/8 15:47', 'ニューシス', SRC['newsis'], '同じ内容を労組の表現で'),
        ('12/9 03:00', 'マネートゥデイ', SRC['mt'], '12/9の国土部会議、75%目標、2024年の66.8%'),
        ('12/9 00:57', 'ソウル新聞', SRC['seoulpn'], '京畿道・仁川市のバスと軽電鉄、コレイル運行区間'),
        ('12/9 10:36', '聯合ニュース', SRC['yonhap_seoul'],
         'ソウル市の非常輸送対策：18回の増発、344路線のバス、1日約3万6千人の追加輸送'),
        ('12/9 10:29', 'ファイナンシャルニュース（聯合）', SRC['fnnews'],
         '残る争点（人員・昇進制度・宿舎）と、土壇場の妥結の余地'),
        ('12/9 21:07', '京郷新聞', SRC['khan'], '本交渉が20:50に再開。昇進制度はやや接近、安全人員は未解決。'
                                                 'コレイルのスト時計画（KTX 77.1%、首都圏電鉄75.4%）'),
        ('12/9 21:43', 'YTN', SRC['ytn'], 'コレイル本社から21:43の時点：実務交渉は5時間超、21:00に本交渉が再開、'
                                            '人員と一部昇進が未解決、今夜の期限は未設定'),
        ('12/10 00:02', '朝鮮日報', SRC['chosun'], '同じ合意を23:50と表記。ストは取り下げられ、列車は平常運転'),
        ('12/10 00:54', '聯合ニュース', SRC['yonhap_deal'],
         '9時間の交渉の末、23:55に暫定合意。スト見送り、10日は全列車が平常運転'),
        ('12/10 03:52', 'YTN', SRC['ytn_morning'], '朝の報道：通勤列車は平常運転、残るのは組合員投票'),
        ('12/10 15:57', 'マネートゥデイ', SRC['mt_vote'],
         '労組は組合員投票を合意から約1週間後とし、日程は未定'),
        ('12/9 06:40', 'Apple Weather', 'https://developer.apple.com/weatherkit/data-source-attribution/',
         '12/10・12/11のソウル予報'),
    ],
    'foot': 'Korea Travel Bible · 無料・登録不要。このページにアフィリエイトリンクはありません。'
            '事業者の公式発表と食い違う場合は、公式発表が優先です。',
}

PAGES['tw'] = {
    'path': 'tw/alerts/index.html', 'lang_attr': 'zh-Hant', 'locale': 'zh_TW',
    'title': '韓國鐵路罷工12/10 取消｜列車照常行駛',
    'desc': ('原訂 12/10 09:00 的 KORAIL 無限期罷工，因 12/9 23:55 達成暫定協議而取消。'
             'KTX、SRT、一般列車與首都圈電鐵12/10也照常行駛，現在仍是正常時刻表。'),
    'kicker': 'Korea Travel Bible · 韓國交通提醒',
    'h1': '12月10日韓國鐵路罷工：取消 — 列車照常行駛',
    'sub': '2026年12月11日 07:00（韓國時間）核對。罷工已取消，時刻表維持正常。KORAIL 與工會於12月9日23:55達成暫定協議，'
           '罷工原定的12月10日全線照常行駛，11日也沒有新的預告；剩下工會會員投票，工會表示約在協議後一週舉行。',
    'badge': '罷工取消 — 照常行駛',
    'calm': True,
    'status_b': 'KORAIL 與鐵道工會於12月9日23:55、最後一輪協商開始約9小時後達成暫定協議，原訂12月10日09:00開始的'
                '無限期罷工因此取消。當天 KTX、SRT、一般列車與其自行營運的首都圈電鐵全部依正常時刻表行駛，'
                '之後也維持正常。剩下一步是工會會員投票，工會表示約在協議後一週舉行。',
    'status_rows': [
        ('罷工', '取消 — 12/10 09:00 的開始已取消'),
        ('協議', '12/9 23:55 達成暫定協議（15:00 起的協商）'),
        ('協議內容', '安全人力補充、升遷制度改革、撤銷2人1房規定、宿舍與值勤處改善'),
        ('12/10・11 的列車', '兩天全線正常時刻表：KTX、SRT、一般列車、首都圈電鐵'),
        ('接下來', '工會會員投票，工會表示約在協議後一週，日期未定'),
        ('若被否決', '工會可再次預告罷工；若發生，本頁當天改寫'),
    ],
    'tl_h': '走到今天的兩週',
    'tl': [
        ('11/26–12/4', '同一工會的遵法鬥爭：列車照開但誤點。12/4 結束，12/5 起恢復正常時刻表。'),
        ('12/8 13:00–15:00', '第4次本協商於 KORAIL 首爾本部舉行，兩小時後中斷；安全人力與升遷制度仍無交集。'),
        ('12/9 09:00', '政府聯合非常對策本部啟動，國土部與鐵道營運方進駐，罷工期間持續運作。'),
        ('12/9 10:36', '首爾市公布替代運輸方案：與 KORAIL 連營的1・3・4號線每日增開18班、'
                         '電車5編成待命，預計每天多載約3萬6千人。'),
        ('12/9 15:00', '按職種的實務協商開始。工會表示升遷制度略有進展，安全人力完全沒有。'),
        ('12/9 20:50', '第4次本協商在 KORAIL 重啟，距中斷一天。工會表示是資方要求重啟。'),
        ('12/9 21:00', '期限到了，既沒共識也沒破局，雙方都留在桌前。'),
        ('12/9 23:55', '達成暫定協議：安全人力補充、升遷制度改革、撤銷2人1房規定、改善宿舍與值勤處。'
                        '工會取消罷工，12/10的出陣式也一併取消。'),
        ('12/10 04:10', '本頁在此改寫：沒有罷工，正常時刻表，只剩會員投票。'),
        ('12/10 09:00', '原本罷工開始的時刻。並未發生，列車照常行駛。'),
        ('12/10 14:00', '光化門、釜山站、大田站原訂的出陣式已取消。'),
        ('12/11 06:30', '預告撤下後的第二天早上，也沒有停駛公告。會員投票約在協議後一週，日期尚未公布。'),
    ],
    'aff_h': '如果罷工真的開始',
    'aff_lead': '以下都不適用：罷工在開始前就取消了。這些是營運方公布的罷工時計畫，'
                '保留在頁面上，以備會員投票否決時使用。',
    'aff': [
        ('KTX・SRT', '高速列車減班。KORAIL 的罷工時計畫為 KTX 77.1%、自行營運的首都圈電鐵 75.4%、'
                     '新村號 59.1%、無窮花號 62.5%；2024 年罷工時 KTX 為 66.8%。'),
        ('新村號・無窮花號・Nuri-ro・ITX-Maum', '一般列車以減班時刻表行駛。'),
        ('1・3・4號線', '這三條線同時有首爾交通公社與 KORAIL 的列車。KORAIL 區間（1號線郊區段、'
                        '3・4號線的 KORAIL 區間）可能減班；公社自己的列車不受影響。'),
        ('京義中央線・京春線・水仁盆唐線・京江線', 'KORAIL 營運的廣域路線減班。2024 年京義中央線尖峰維持 90%，'
                                                    '其餘時段約 60%。'),
        ('全國', '聖誕節前一週、家人返鄉的同一批日子，長途座位會變少。'),
    ],
    'ok_h': '今天照常運行的部分',
    'ok': [
        ('機場鐵道 AREX', '另一家公司（機場鐵道株式會社）。11月13日勞資已談成，本來就不屬於這次罷工；'
                          '往仁川機場的直達車與一般車照常行駛。'),
        ('首爾地鐵 1〜8號線', '首爾交通公社11月25日的罷工已取消，公社營運的路線今天依正常時刻表；'
                              '1・3・4號線上的 KORAIL 列車也照常行駛。'),
        ('9號線・仁川1・2號線', '沒有罷工，照常行駛。'),
        ('市內巴士・機場巴士', '照常行駛。首爾市原本為罷工準備了344條路線延長尖峰1小時的方案，'
                               '今天照正常時刻表。'),
    ],
    'city_h': '首爾市原本準備的',
    'city_lead': '為一場沒有發生的罷工，首爾市在12月9日10:36公布。今天不適用。',
    'city': [
        ('1・3・4號線', 'KORAIL 與首爾交通公社共同營運的三條線，每日增開18班：1號線首爾站–清涼里8班、'
                        '3號線舊把撥–梧琴6班、4號線佛巖山（2024年前稱堂嶺）–舍堂4班。'
                        '另有電車5編成待命，預計每天多載約3萬6千人。'),
        ('市內巴士', '344條路線的尖峰集中發車各延長1小時：上午06:00–09:00（原07:00–09:00）、'
                      '下午17:00–20:00（原17:00–19:00）。'),
        ('即時資訊', '公車站牌、道路電子看板與首爾市交通資訊系統（topis.seoul.go.kr）可查即時位置。'),
        ('照常不變', '首爾交通公社自行營運的區間、9號線、新林線、牛耳新設線照常行駛。'),
    ],
    'wx_h': '12月10日下雨，11日較乾',
    'wx_b': '12月10日首爾整日小雨，3〜6°C，降雨機率 96%。11日比較乾，但不算晴：多雲時晴，3〜8°C，'
            '預報有零星小雨。列車照常，所以只需要考慮天氣：待在一條線上，或待在室內。',
    'act_h': '三種情況 — 現在的狀況',
    'act': [
        ('12/11–13 從仁川機場出境', '照原訂計畫即可。機場鐵道與機場巴士都行駛，到首爾站的 KORAIL 列車也照常。'
                                    '多留一點天氣的餘裕就好。'),
        ('手上有 12/11 以後的 KTX・SRT 車票', '照車票搭乘。沒有減班時刻表，也沒有退票問題。'
                                              '10日也照常行駛。前一晚確認車次，跟平常一樣就好。'),
        ('12/11–13 待在首爾', '所有路線與巴士都照常，光化門14:00的出陣式也取消了，沒有需要避開的廣場。'
                              '照雨天計畫走就好。'),
    ],
    'free_h': '免費的替代方式',
    'free_lead': '不用註冊、不用付款、不用安裝。',
    'free': [
        ('把今天路線排到每一站', L('tw', 'dayroute')),
        ('地鐵與機場鐵道全線圖', L('tw', 'transit')),
        ('機場到飯店：時間與票價', L('tw', 'calc')),
        ('雨天也能去的首爾 23 處', L('tw', 'rain')),
        ('你附近現在有開的 — 109 處已核對', L('tw', 'nearby')),
    ],
    'chk_h': '自己確認',
    'chk': [
        ('KORAIL', 'https://www.letskorail.com', '逐班次的停駛與減班時刻表，以及 KORAIL Talk App。'),
        ('機場鐵道（AREX）', 'https://www.arex.or.kr', '機場鐵道公告。'),
        ('首爾交通公社', 'https://www.seoulmetro.co.kr', '各路線行駛資訊。'),
        ('國土交通部', 'https://www.molit.go.kr', '政府的非常運輸對策。'),
    ],
    'faq_h': '常見問題',
    'faq': [
        ('現在正在罷工嗎？', '沒有。原訂12/10 09:00開始的罷工，因12/9 23:55達成暫定協議而取消，'
                              '今天全線依正常時刻表行駛。'),
        ('機場鐵道會開嗎？', '會。AREX 是另一家公司，本來就不屬於這次爭議。'),
        ('12/11・12 的 KTX 會開嗎？', '會，依原本時刻行駛。這次爭議沒有停駛，10日也照常。不需要改票或退票。'),
        ('這樣就確定了嗎？', '還沒。暫定協議還要經工會會員投票，工會表示約在協議後一週，日期未定。'
                               '若被否決，工會可以再次預告罷工，屆時 KORAIL 會先公布減班時刻表；本頁也會在當天改寫。'),
        ('談成了什麼？', '據工會說明，包括安全人力補充、升遷制度改革、撤銷2人1房規定，'
                           '以及改善宿舍與值勤處。'),
        ('對12月下半的行程有影響嗎？', '目前沒有。預告已撤下、時刻表正常。若投票否決，可能出現新的預告，'
                                        '屆時本頁會反映。'),
    ],
    'src_h': '資料來源',
    'src': [
        ('12/8 17:06', '聯合ニュース', SRC['yonhap'], '第4次協商中斷與 12/9 21:00 的工會期限'),
        ('12/8 15:47', 'Newsis', SRC['newsis'], '同一內容，以工會的說法'),
        ('12/9 03:00', 'Money Today', SRC['mt'], '12/9 國土部會議、75% 目標、2024 年的 66.8%'),
        ('12/9 00:57', '首爾新聞', SRC['seoulpn'], '京畿道與仁川的巴士與輕軌、KORAIL 營運區間'),
        ('12/9 10:36', '韓聯社', SRC['yonhap_seoul'],
         '首爾市非常運輸對策：增開18班、344條巴士路線、每天多載約3萬6千人'),
        ('12/9 10:29', '財經新聞（韓聯社）', SRC['fnnews'],
         '仍未解的爭點（人力、升遷制度、宿舍）與最後一刻談成的可能'),
        ('12/9 21:07', '京鄉新聞', SRC['khan'], '本協商20:50重啟；升遷制度略有接近、安全人力未解；'
                                              'KORAIL 罷工時計畫（KTX 77.1%、首都圈電鐵 75.4%）'),
        ('12/9 21:43', 'YTN', SRC['ytn'], '21:43 於 KORAIL 首爾本部：實務協商超過5小時、21:00 本協商重啟、'
                                            '人力與部分升遷未解、今晚未設期限'),
        ('12/10 00:02', '朝鮮日報', SRC['chosun'], '同一協議，該報記為23:50；罷工取消、列車照常'),
        ('12/10 00:54', '韓聯社', SRC['yonhap_deal'],
         '9小時協商後於23:55達成暫定協議；罷工取消，10日全線照常'),
        ('12/10 03:52', 'YTN', SRC['ytn_morning'], '晨間報導：通勤列車照常，待會員投票'),
        ('12/10 15:57', 'Money Today', SRC['mt_vote'], '工會表示會員投票約在協議後一週，日期未定'),
        ('12/9 06:40', 'Apple Weather', 'https://developer.apple.com/weatherkit/data-source-attribution/',
         '12/10–12/11 首爾預報'),
    ],
    'foot': 'Korea Travel Bible · 免費、免註冊，本頁沒有任何聯盟行銷連結。'
            '若與營運方公告不同，以營運方為準。',
}

PAGES['cn'] = {
    'path': 'cn/alerts/index.html', 'lang_attr': 'zh-CN', 'locale': 'zh_CN',
    'title': '韩国铁路罢工12/10 取消｜列车照常运行',
    'desc': ('原定 12/10 09:00 的 KORAIL 无限期罢工，因 12/9 23:55 达成临时协议而取消。'
             'KTX、SRT、普通列车与首都圈电铁12/10也照常运行，现在仍是正常时刻表。'),
    'kicker': 'Korea Travel Bible · 韩国交通提醒',
    'h1': '12月10日韩国铁路罢工：取消 — 列车照常运行',
    'sub': '2026年12月11日 07:00（韩国时间）核对。罢工已取消，时刻表维持正常。KORAIL 与工会于12月9日23:55达成临时协议，'
           '罢工原定的12月10日全线照常运行，11日也没有新的预告；剩下工会会员投票，工会表示约在协议后一周举行。',
    'badge': '罢工取消 — 照常运行',
    'calm': True,
    'status_b': 'KORAIL 与铁道工会于12月9日23:55、最后一轮协商开始约9小时后达成临时协议，原定12月10日09:00开始的'
                '无限期罢工因此取消。当天 KTX、SRT、普通列车与其自行运营的首都圈电铁全部按正常时刻表运行，'
                '之后也维持正常。还剩一步：工会会员投票，工会表示约在协议后一周举行。',
    'status_rows': [
        ('罢工', '取消 — 12/10 09:00 的启动已取消'),
        ('协议', '12/9 23:55 达成临时协议（15:00 起的协商）'),
        ('协议内容', '安全人力补充、晋升制度改革、撤销2人1房规定、宿舍与值勤处改善'),
        ('12/10・11 的列车', '两天全线正常时刻表：KTX、SRT、普通列车、首都圈电铁'),
        ('接下来', '工会会员投票，工会表示约在协议后一周，日期未定'),
        ('若被否决', '工会可再次预告罢工；若发生，本页当天改写'),
    ],
    'tl_h': '走到今天的这两周',
    'tl': [
        ('11/26–12/4', '同一工会的遵法斗争：列车照开但晚点。12/4 结束，12/5 起恢复正常时刻表。'),
        ('12/8 13:00–15:00', '第4次本协商在 KORAIL 首尔本部举行，两小时后中断；安全人力与晋升制度仍无交集。'),
        ('12/9 09:00', '政府联合非常对策本部启动，国土部与铁道运营方进驻，罢工期间持续运作。'),
        ('12/9 10:36', '首尔市公布替代运输方案：与 KORAIL 连营的1・3・4号线每日增开18班、'
                         '电车5编组待命，预计每天多载约3万6千人。'),
        ('12/9 15:00', '按工种的实务协商开始。工会表示晋升制度略有进展，安全人力完全没有。'),
        ('12/9 20:50', '第4次本协商在 KORAIL 重启，距中断一天。工会表示是资方要求重启。'),
        ('12/9 21:00', '期限到了，既没共识也没破裂，双方都留在桌前。'),
        ('12/9 23:55', '达成临时协议：安全人力补充、晋升制度改革、撤销2人1房规定、改善宿舍与值勤处。'
                        '工会取消罢工，12/10的出阵式也一并取消。'),
        ('12/10 04:10', '本页在此改写：没有罢工，正常时刻表，只剩会员投票。'),
        ('12/10 09:00', '原本罢工开始的时刻。并未发生，列车照常运行。'),
        ('12/10 14:00', '光化门、釜山站、大田站原定的出阵式已取消。'),
        ('12/11 06:30', '预告撤下后的第二天早上，也没有停运公告。会员投票约在协议后一周，日期尚未公布。'),
    ],
    'aff_h': '如果罢工真的开始',
    'aff_lead': '以下都不适用：罢工在开始前就取消了。这些是运营方公布的罢工时计划，'
                '保留在页面上，以备会员投票否决时使用。',
    'aff': [
        ('KTX・SRT', '高速列车减班。KORAIL 的罢工时计划为 KTX 77.1%、自行运营的首都圈电铁 75.4%、'
                     '新村号 59.1%、无穷花号 62.5%；2024 年罢工时 KTX 为 66.8%。'),
        ('新村号・无穷花号・Nuri-ro・ITX-Maum', '普通列车按减班时刻表运行。'),
        ('1・3・4号线', '这三条线同时有首尔交通公社和 KORAIL 的列车。KORAIL 区段（1号线郊区段、'
                        '3・4号线的 KORAIL 区段）可能减班；公社自己的列车不受影响。'),
        ('京义中央线・京春线・水仁盆唐线・京江线', 'KORAIL 运营的广域线路减班。2024 年京义中央线高峰维持 90%，'
                                                    '其余时段约 60%。'),
        ('全国', '圣诞节前一周、家人返乡的同一批日子，长途座位会变少。'),
    ],
    'ok_h': '今天照常运行的部分',
    'ok': [
        ('机场铁道 AREX', '另一家公司（机场铁道株式会社）。11月13日劳资已谈成，本来就不属于这次罢工；'
                          '开往仁川机场的直达车与普通车照常运行。'),
        ('首尔地铁 1〜8号线', '首尔交通公社11月25日的罢工已取消，公社运营的线路今天按正常时刻表；'
                              '1・3・4号线上的 KORAIL 列车也照常运行。'),
        ('9号线・仁川1・2号线', '没有罢工，照常运行。'),
        ('市内巴士・机场巴士', '照常运行。首尔市原本为罢工准备了344条路线延长高峰1小时的方案，'
                               '今天按正常时刻表。'),
    ],
    'city_h': '首尔市原本准备的',
    'city_lead': '为一场没有发生的罢工，首尔市在12月9日10:36公布。今天不适用。',
    'city': [
        ('1・3・4号线', 'KORAIL 与首尔交通公社共同运营的三条线，每日增开18班：1号线首尔站–清凉里8班、'
                        '3号线旧把拨–梧琴6班、4号线佛岩山（2024年前称堂岭）–舍堂4班。'
                        '另有电车5编组待命，预计每天多载约3万6千人。'),
        ('市内巴士', '344条路线的高峰集中发车各延长1小时：上午06:00–09:00（原07:00–09:00）、'
                      '下午17:00–20:00（原17:00–19:00）。'),
        ('实时信息', '公交站牌、道路电子屏与首尔市交通信息系统（topis.seoul.go.kr）可查实时位置。'),
        ('照常不变', '首尔交通公社自行运营的区段、9号线、新林线、牛耳新设线照常运行。'),
    ],
    'wx_h': '12月10日下雨，11日较干',
    'wx_b': '12月10日首尔整日小雨，3〜6°C，降雨概率 96%。11日比较干，但不算晴：多云时晴，3〜8°C，'
            '预报有零星小雨。列车照常，所以只需要考虑天气：待在一条线上，或待在室内。',
    'act_h': '三种情况 — 现在的状况',
    'act': [
        ('12/11–13 从仁川机场出境', '照原定计划即可。机场铁道与机场巴士都运行，到首尔站的 KORAIL 列车也照常。'
                                    '多留一点天气的余裕就好。'),
        ('手上有 12/11 以后的 KTX・SRT 车票', '照车票搭乘。没有减班时刻表，也没有退票问题。'
                                              '10日也照常运行。前一晚确认车次，跟平常一样就好。'),
        ('12/11–13 待在首尔', '所有线路与巴士都照常，光化门14:00的出阵式也取消了，没有需要避开的广场。'
                              '照雨天计划走就好。'),
    ],
    'free_h': '免费的替代方式',
    'free_lead': '不用注册、不用付款、不用安装。',
    'free': [
        ('把今天路线排到每一站', L('cn', 'dayroute')),
        ('地铁与机场铁道全线图', L('cn', 'transit')),
        ('机场到酒店：时间与票价', L('cn', 'calc')),
        ('雨天也能去的首尔 23 处', L('cn', 'rain')),
        ('你附近现在开着的 — 109 处已核对', L('cn', 'nearby')),
    ],
    'chk_h': '自己确认',
    'chk': [
        ('KORAIL', 'https://www.letskorail.com', '逐班次的停运与减班时刻表，以及 KORAIL Talk App。'),
        ('机场铁道（AREX）', 'https://www.arex.or.kr', '机场铁道公告。'),
        ('首尔交通公社', 'https://www.seoulmetro.co.kr', '各线路运行信息。'),
        ('国土交通部', 'https://www.molit.go.kr', '政府的非常运输对策。'),
    ],
    'faq_h': '常见问题',
    'faq': [
        ('现在正在罢工吗？', '没有。原定12/10 09:00开始的罢工，因12/9 23:55达成临时协议而取消，'
                              '今天全线按正常时刻表运行。'),
        ('机场铁道会开吗？', '会。AREX 是另一家公司，本来就不属于这次争议。'),
        ('12/11・12 的 KTX 会开吗？', '会，按原本时刻运行。这次争议没有停运，10日也照常。不需要改票或退票。'),
        ('这样就确定了吗？', '还没。临时协议还要经工会会员投票，工会表示约在协议后一周，日期未定。'
                               '若被否决，工会可以再次预告罢工，届时 KORAIL 会先公布减班时刻表；本页也会在当天改写。'),
        ('谈成了什么？', '据工会说明，包括安全人力补充、晋升制度改革、撤销2人1房规定，'
                           '以及改善宿舍与值勤处。'),
        ('对12月下半的行程有影响吗？', '目前没有。预告已撤下、时刻表正常。若投票否决，可能出现新的预告，'
                                        '届时本页会反映。'),
    ],
    'src_h': '资料来源',
    'src': [
        ('12/8 17:06', '韩联社', SRC['yonhap'], '第4次协商中断与 12/9 21:00 的工会期限'),
        ('12/8 15:47', 'Newsis', SRC['newsis'], '同一内容，以工会的说法'),
        ('12/9 03:00', 'Money Today', SRC['mt'], '12/9 国土部会议、75% 目标、2024 年的 66.8%'),
        ('12/9 00:57', '首尔新闻', SRC['seoulpn'], '京畿道与仁川的巴士与轻轨、KORAIL 运营区段'),
        ('12/9 10:36', '韩联社', SRC['yonhap_seoul'],
         '首尔市非常运输对策：增开18班、344条巴士路线、每天多载约3万6千人'),
        ('12/9 10:29', '财经新闻（韩联社）', SRC['fnnews'],
         '仍未解决的争点（人力、晋升制度、宿舍）与最后一刻谈成的可能'),
        ('12/9 21:07', '京乡新闻', SRC['khan'], '本协商20:50重启；晋升制度略有接近、安全人力未解；'
                                              'KORAIL 罢工时计划（KTX 77.1%、首都圈电铁 75.4%）'),
        ('12/9 21:43', 'YTN', SRC['ytn'], '21:43 在 KORAIL 首尔本部：实务协商超过5小时、21:00 本协商重启、'
                                            '人力与部分晋升未解、今晚未设期限'),
        ('12/10 00:02', '朝鲜日报', SRC['chosun'], '同一协议，该报记为23:50；罢工取消、列车照常'),
        ('12/10 00:54', '韩联社', SRC['yonhap_deal'],
         '9小时协商后于23:55达成临时协议；罢工取消，10日全线照常'),
        ('12/10 03:52', 'YTN', SRC['ytn_morning'], '晨间报道：通勤列车照常，待会员投票'),
        ('12/10 15:57', 'Money Today', SRC['mt_vote'], '工会表示会员投票约在协议后一周，日期未定'),
        ('12/9 06:40', 'Apple Weather', 'https://developer.apple.com/weatherkit/data-source-attribution/',
         '12/10–12/11 首尔预报'),
    ],
    'foot': 'Korea Travel Bible · 免费、免注册，本页没有任何联盟推广链接。'
            '若与运营方公告不同，以运营方为准。',
}

PAGES['es'] = {
    'path': 'es/alerts/index.html', 'lang_attr': 'es', 'locale': 'es_ES',
    'title': 'Huelga de trenes en Corea cancelada: KTX y metro normales',
    'desc': ('La huelga de KORAIL del 10 dic se desconvocó con un acuerdo provisional el 9 dic. '
             'KTX, SRT, trenes convencionales y metro de Seúl circulan con normalidad.'),
    'kicker': 'Korea Travel Bible · avisos de viaje',
    'h1': 'Huelga de trenes en Corea el 10 de diciembre: desconvocada, todo circula con normalidad',
    'sub': 'Revisado el viernes 11 de diciembre de 2026, 07:00 KST. La huelga está desconvocada y el '
           'horario es normal: KORAIL y el sindicato llegaron a un acuerdo provisional a las 23:55 del '
           '9 de diciembre; el 10 de diciembre, el día para el que estaba convocada, circularon todos '
           'los trenes con normalidad, y no hay ningún aviso vigente para el 11. Queda un paso: la '
           'votación de los afiliados, que el sindicato prevé para alrededor de una semana después '
           'del acuerdo.',
    'badge': 'HUELGA SUSPENDIDA — SERVICIO NORMAL',
    'calm': True,
    'status_b': 'KORAIL y el sindicato ferroviario alcanzaron un acuerdo provisional a las 23:55 '
                'del 9 de diciembre, nueve horas después de empezar la última ronda, y el sindicato '
                'suspendió la huelga general que habría empezado el 10 de diciembre a las 09:00. Ese '
                'día todos los trenes circularon con el horario normal —KTX, SRT, convencionales y '
                'las líneas metropolitanas que opera KORAIL— y el horario sigue normal. Queda un '
                'paso: el acuerdo será definitivo cuando lo aprueben los afiliados en votación, que '
                'el sindicato prevé para alrededor de una semana después del acuerdo.',
    'status_rows': [
        ('Huelga', 'suspendida: el inicio del 10 de diciembre a las 09:00 se desconvocó'),
        ('Acuerdo', 'provisional, a las 23:55 del 9 dic, tras negociar desde las 15:00'),
        ('Qué se acordó', 'personal de seguridad, ascensos, retirada de la norma de dos por '
                          'habitación, alojamientos'),
        ('Trenes, 10 y 11 dic', 'horario normal en todas las líneas, ambos días: KTX, SRT, '
                                'convencionales, metro'),
        ('Pendiente', 'la votación de los afiliados, prevista para alrededor de una semana después; '
                      'la fecha no está fijada'),
        ('Si la rechazan', 'el sindicato puede convocar la huelga otra vez; ese día se reescribe esta '
                           'página'),
    ],
    'tl_h': 'Las dos semanas que trajeron hasta aquí',
    'tl': [
        ('26 nov – 4 dic', 'Huelga de celo del mismo sindicato: los trenes salían, con retraso. '
                           'Terminó el 4 dic y desde el 5 dic los horarios son normales.'),
        ('8 dic, 13:00–15:00', 'Cuarta negociación en la sede de KORAIL en Seúl. Se rompió a las dos '
                               'horas: siguen lejos en personal de seguridad y ascensos.'),
        ('9 dic, 09:00', 'Abre el centro conjunto de emergencia del Gobierno, con el ministerio y los '
                          'dos operadores ferroviarios, mientras dure la huelga.'),
        ('9 dic, 10:36', 'El Ayuntamiento de Seúl anuncia su plan: 18 trenes más al día en las líneas '
                          '1, 3 y 4, cinco trenes en reserva y capacidad para unos 36.000 viajeros '
                          'más al día.'),
        ('9 dic, 15:00', 'Empiezan las negociaciones técnicas por categoría. El sindicato dice que '
                         'los ascensos se acercaron algo y el personal de seguridad nada.'),
        ('9 dic, 20:50', 'Se reanuda la cuarta negociación principal en KORAIL, un día después de '
                         'romperse; según el sindicato, la pidió la empresa.'),
        ('9 dic, 21:00', 'Llega el plazo sin acuerdo ni ruptura: los dos siguen en la mesa.'),
        ('9 dic, 23:55', 'Acuerdo provisional: personal de seguridad, ascensos, retirada de la norma '
                         'de dos por habitación y mejores alojamientos. El sindicato suspende la '
                         'huelga y cancela los actos del 10 de diciembre.'),
        ('10 dic, 04:10', 'Aquí se reescribe la página: sin huelga, horario normal y solo queda la '
                          'votación de los afiliados.'),
        ('10 dic, 09:00', 'A esta hora habría empezado la huelga. No empezó: los trenes circularon '
                          'con normalidad.'),
        ('10 dic, 14:00', 'Se cancelaron los actos de Gwanghwamun, la estación de Busan y la de '
                          'Daejeon.'),
        ('11 dic, 06:30', 'Segunda mañana sin aviso y sin ninguna alteración anunciada. La votación '
                          'de los afiliados se prevé para alrededor de una semana después del '
                          'acuerdo; aún no hay fecha.'),
    ],
    'aff_h': 'Lo que habría sido un día de huelga',
    'aff_lead': 'Nada de esto se aplica: la huelga se suspendió antes de empezar. Son las cifras '
                'que la operadora tenía para un día de huelga, y se quedan aquí por si los afiliados '
                'rechazan el acuerdo.',
    'aff': [
        ('KTX y SRT', 'menos trenes de alta velocidad. El plan de KORAIL para un día de huelga es '
                      'el 77,1% de los KTX y el 75,4% del metro que opera, con Saemaeul al 59,1% y '
                      'Mugunghwa al 62,5%; en la huelga de 2024, KTX circuló al 66,8%.'),
        ('Saemaeul, Mugunghwa, Nuri-ro, ITX-Maum', 'trenes convencionales con horario reducido.'),
        ('Líneas 1, 3 y 4', 'en estas líneas circulan trenes de Seoul Metro y de KORAIL. Los tramos '
                            'de KORAIL (la parte exterior de la línea 1 y los tramos de KORAIL de '
                            'las líneas 3 y 4) pueden perder trenes; los de Seoul Metro no están en huelga.'),
        ('Gyeongui–Jungang, Gyeongchun, Suin–Bundang, Gyeonggang', 'líneas de cercanías de KORAIL, '
                                                                   'con menos trenes. En 2024, '
                                                                   'Gyeongui–Jungang mantuvo el 90% '
                                                                   'en hora punta y cerca del 60% el '
                                                                   'resto del día.'),
        ('Todo el país', 'menos plazas de largo recorrido en la semana antes de Navidad, justo '
                         'cuando viajan las familias.'),
    ],
    'ok_h': 'Qué circula hoy con normalidad',
    'ok': [
        ('AREX, el tren del aeropuerto', 'es otra empresa (Airport Railroad Co.). Su conflicto se '
                                         'cerró el 13 de noviembre y nunca entró en esta huelga: los '
                                         'trenes exprés y los que paran en todas las estaciones van '
                                         'a Incheon con normalidad.'),
        ('Líneas 1–8 de Seoul Metro', 'la huelga del 25 de noviembre se desconvocó y sus líneas van '
                                      'hoy con horario normal; los trenes de KORAIL de las líneas '
                                      '1, 3 y 4 también circulan.'),
        ('Línea 9, líneas 1 y 2 de Incheon', 'sin huelga: servicio normal.'),
        ('Autobuses urbanos y del aeropuerto', 'servicio normal. Seúl tenía preparado alargar una '
                                               'hora la hora punta de 344 rutas para un día de '
                                               'huelga; hoy van con su horario habitual.'),
    ],
    'city_h': 'Lo que Seúl tenía preparado',
    'city_lead': 'El Ayuntamiento lo anunció el 9 de diciembre a las 10:36 para una huelga que no '
                 'llegó. Hoy no se aplica.',
    'city': [
        ('Líneas 1, 3 y 4', '18 trenes más al día en las tres líneas que KORAIL comparte con Seoul '
                            'Metro: 8 en la línea 1 entre Seoul Station y Cheongnyangni, 6 en la '
                            'línea 3 entre Gupabal y Ogeum, 4 en la línea 4 entre Bulamsan '
                            '(Danggogae hasta 2024) y Sadang. Cinco trenes más quedan en reserva y '
                            'la ciudad calcula unos 36.000 viajeros adicionales al día.'),
        ('Autobuses urbanos', '344 rutas alargan una hora su frecuencia de hora punta: de 06:00 a '
                              '09:00 por la mañana (antes desde las 07:00) y de 17:00 a 20:00 por '
                              'la tarde (antes hasta las 19:00).'),
        ('Información en vivo', 'Las marquesinas de las paradas, los paneles de carretera y la web '
                                 'de tráfico municipal topis.seoul.go.kr dan la posición real.'),
        ('Siempre normal', 'Los tramos de Seoul Metro, la línea 9, la línea Sillim y la línea '
                            'Ui-Sinseol circulan con normalidad.'),
    ],
    'wx_h': 'El 10 de diciembre llovió; el 11 está más seco',
    'wx_b': 'El 10 de diciembre en Seúl hubo llovizna casi todo el día, 3–6 °C y un 96% de '
            'probabilidad de lluvia. El 11 está más seco pero no seco: parcialmente nublado, 3–8 °C y '
            'alguna llovizna en la previsión. Con los trenes en horario normal, el tiempo es lo único '
            'que hay que planear: una sola línea, o algo bajo techo.',
    'act_h': 'Tres casos: cómo están ahora',
    'act': [
        ('Vuelas desde Incheon el 11–13 dic', 've como tenías previsto: AREX y los autobuses del '
                                              'aeropuerto funcionan, y los trenes de KORAIL a la '
                                              'estación de Seúl también. Deja el margen de siempre '
                                              'por el tiempo.'),
        ('Tienes billete de KTX o SRT para el 11 dic o después', 'viaja con tu billete: no hay '
                                                                 'horario reducido ni duda sobre la '
                                                                 'cancelación. El 10 también circuló '
                                                                 'todo con normalidad. Mira el número '
                                                                 'de tren la noche anterior, como '
                                                                 'siempre.'),
        ('Estás en Seúl del 11 al 13 dic', 'todas las líneas y autobuses van con normalidad y el '
                                           'acto de las 14:00 en Gwanghwamun se canceló, así que '
                                           'no hay plaza que evitar. El plan para el tiempo sigue '
                                           'igual.'),
    ],
    'free_h': 'Cómo moverse gratis',
    'free_lead': 'Sin cuenta, sin pagos, sin instalar nada.',
    'free': [
        ('Arma la ruta de hoy, parada por parada', L('es', 'dayroute')),
        ('El mapa completo del metro y del tren del aeropuerto', L('es', 'transit')),
        ('Del aeropuerto a tu hotel: tiempo y tarifa', L('es', 'calc')),
        ('23 lugares de Seúl que funcionan con lluvia', L('es', 'rain')),
        ('Qué está abierto cerca de ti: 109 lugares comprobados', L('es', 'nearby')),
    ],
    'chk_h': 'Compruébalo tú',
    'chk': [
        ('KORAIL', 'https://www.letskorail.com',
         'cancelaciones tren por tren y el horario reducido, más la app KORAIL Talk.'),
        ('Airport Railroad (AREX)', 'https://www.arex.or.kr', 'avisos del tren del aeropuerto.'),
        ('Seoul Metro', 'https://www.seoulmetro.co.kr', 'avisos línea por línea.'),
        ('Ministerio de Tierra, Infraestructura y Transporte', 'https://www.molit.go.kr',
         'las medidas de transporte de emergencia del gobierno.'),
    ],
    'faq_h': 'Preguntas frecuentes',
    'faq': [
        ('¿Hay huelga ahora mismo?', 'No. La huelga que debía empezar a las 09:00 del 10 de '
                                     'diciembre se suspendió tras un acuerdo provisional a las '
                                     '23:55 del 9 de diciembre. Hoy todos los trenes circulan con '
                                     'su horario normal.'),
        ('¿Circula el tren del aeropuerto?', 'Sí. AREX es otra empresa y nunca estuvo en este '
                                            'conflicto.'),
        ('¿Mi KTX del 11 o el 12 de diciembre circula?', 'Sí, a su hora normal. No se canceló '
                                                        'ningún tren por este conflicto —el 10 '
                                                        'también fue normal—, así que no hay que '
                                                        'cambiar ni pedir reembolso.'),
        ('¿Ya es definitivo?', 'Todavía no. Los afiliados votan el acuerdo provisional, según el '
                               'sindicato alrededor de una semana después del acuerdo y aún sin '
                               'fecha. Si lo rechazan, el sindicato puede convocar la huelga de '
                               'nuevo y KORAIL tendría que publicar antes un horario reducido; ese '
                               'día se reescribe esta página.'),
        ('¿Qué han acordado?', 'Según el sindicato: personal de seguridad, cambios en el sistema de '
                               'ascensos, retirada de la norma de dos por habitación y mejoras en '
                               'los alojamientos.'),
        ('¿Afecta a un viaje a finales de diciembre?', 'Por ahora no: el aviso está retirado y el '
                                                      'horario es normal. Si la votación lo rechaza '
                                                      'puede haber un aviso nuevo, y esta página lo '
                                                      'recogería.'),
    ],
    'src_h': 'De dónde sale esto',
    'src': [
        ('8 dic, 17:06', 'Yonhap', SRC['yonhap'],
         'la cuarta negociación se rompió; el sindicato fija las 21:00 del 9 de diciembre'),
        ('8 dic, 15:47', 'Newsis', SRC['newsis'], 'lo mismo, con las palabras del sindicato'),
        ('9 dic, 03:00', 'Money Today', SRC['mt'],
         'la reunión del ministerio del 9 de diciembre, el objetivo del 75% y el 66,8% de 2024'),
        ('9 dic, 00:57', 'Seoul Shinmun', SRC['seoulpn'],
         'autobuses y trenes ligeros de Gyeonggi e Incheon; qué tramos opera KORAIL'),
        ('9 dic, 10:36', 'Yonhap', SRC['yonhap_seoul'],
         'el plan de transporte de emergencia de Seúl: 18 trenes más, 344 rutas de autobús y unos '
         '36.000 viajeros más al día'),
        ('9 dic, 10:29', 'Financial News (Yonhap)', SRC['fnnews'],
         'los puntos aún abiertos (personal, ascensos y alojamiento) y la puerta abierta a un '
         'acuerdo de última hora'),
        ('9 dic, 21:07', 'Kyunghyang Shinmun', SRC['khan'],
         'la negociación principal se reanudó a las 20:50: ascensos algo más cerca, personal de '
         'seguridad sin avance; y el plan de KORAIL para el día de huelga, KTX 77,1% y metro 75,4%'),
        ('9 dic, 21:43', 'YTN', SRC['ytn'],
         'desde la sede de KORAIL en Seúl a las 21:43: más de cinco horas de negociación técnica, la '
         'mesa principal de nuevo a las 20:50, personal y parte de los ascensos abiertos, sin plazo '
         'nuevo para esta noche'),
        ('10 dic, 00:02', 'Chosun Ilbo', SRC['chosun'],
         'el mismo acuerdo, que este diario sitúa a las 23:50: huelga retirada, trenes normales'),
        ('10 dic, 00:54', 'Yonhap', SRC['yonhap_deal'],
         'el acuerdo provisional a las 23:55 tras nueve horas de negociación, la huelga suspendida, '
         'todos los trenes normales el 10 de diciembre'),
        ('10 dic, 03:52', 'YTN', SRC['ytn_morning'],
         'el parte de la mañana: trenes de cercanías normales, la votación de los afiliados por llegar'),
        ('10 dic, 15:57', 'Money Today', SRC['mt_vote'],
         'el sindicato prevé la votación de los afiliados alrededor de una semana después del '
         'acuerdo, aún sin fecha'),
        ('9 dic, 06:40', 'Apple Weather', 'https://developer.apple.com/weatherkit/data-source-attribution/',
         'la previsión de Seúl para el 10 y el 11 de diciembre'),
    ],
    'foot': 'Korea Travel Bible · gratis, sin cuenta y sin enlaces de afiliado en esta página. '
            'Si el aviso de la operadora dice otra cosa, manda la operadora.',
}

# --------------------------------------------------------------------- the HTML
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
  gtag('config', 'G-LZJCQWM2YS');
</script>"""


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
             .replace('"', '&quot;'))


def plain(s):
    """Copy carries <b> in a few places; keep it, escape only quotes."""
    return s.replace('"', '&quot;')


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
                 'about': ['KORAIL strike', 'Seoul transport', 'Incheon Airport Railroad']},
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
    b.append(f'  <h1>{esc(p["h1"])}</h1>')
    b.append(f'  <p>{esc(p["sub"])}</p>')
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
        b.append(f'    <li><span class="d">{esc(d)}</span><a href="{esc(url)}" rel="noopener">{esc(name)}</a>'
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
  <description>Announced strikes, closures and same-day changes that affect a trip to Korea. Checked each morning at 06:30 KST; the newest check is the newest item.</description>
  <language>en</language>
  <lastBuildDate>{rss_date}</lastBuildDate>
  <item>
    <title>Korea rail strike on 10 December called off: trains ran normally, and still do</title>
    <link>https://koreatravelbible.com/en/alerts/</link>
    <guid isPermaLink="true">https://koreatravelbible.com/en/alerts/</guid>
    <pubDate>Thu, 10 Dec 2026 04:10:00 +0900</pubDate>
    <category>rail</category>
    <description>The KORAIL general strike that was set for 09:00 on 10 December was suspended at 23:55 on 9 December, when the two sides reached a tentative agreement after nine hours of talks. 10 December ran to the normal timetable — KTX, SRT, conventional trains and the Seoul metropolitan lines KORAIL operates — and 11 December is normal too; the union cancelled the launch rallies. One step is left: the agreement is final only when union members vote for it, a vote the union plans about a week after the deal, with the date not fixed yet. If they reject it, the union can call the strike again. The page keeps the operator's strike-day figures (KTX 77.1%, metro 75.4%, Seoul's 18 extra trains and 344 bus routes) labelled as a plan that is not in use.</description>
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()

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

    if errs:
        print('\n'.join('FAIL ' + e for e in errs))
        return 2
    print('OK — titles, descriptions, no Hangul, cn script-free, no affiliate')
    return 0


if __name__ == '__main__':
    sys.exit(main())
