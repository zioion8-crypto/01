#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the issue-timeline alert pages: /en/alerts/, /ja/alerts/, /tw/alerts/,
/cn/alerts/ and /es/alerts/ — plus the /alerts/ entry redirect and /alerts/feed.xml.

Why this page exists: on the morning of 9 December 2026 a KORAIL strike was
*announced* for 09:00 on 10 December and still undecided. A visitor does not
need a news feed; they need three answers on one screen — is it happening,
does my train run, and what do I do instead. This page gives those, dates each
line, and states the deadline (21:00 KST, 9 December) so the page can never read
as a confirmed strike.

The one editorial rule: this is a crisis page, so it carries NO affiliate link,
button or script — no Klook, KKday, Airalo, no Travelpayouts. It links only the
free tools and the verified place map.

Re-stamped at 21:45 KST on 9 December: the fourth main negotiation resumed at
20:50, the union's 21:00 deadline passed with both sides still at the table, and
no settlement or breakdown had been announced (Kyunghyang 21:07, YTN 21:43). The
10:36 Seoul City transport plan (Yonhap AKR20261209068600004) still stands.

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
STAMP_DATE = '2026-12-09'
STAMP_TIME = '21:45'
NEXT_CHECK = '10 Dec 06:30 KST'
RSS_DATE = 'Wed, 09 Dec 2026 21:45:00 +0900'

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
    'seoulpn': 'https://go.seoul.co.kr/news/newsView.php?id=20261209019006',
    'yonhap_seoul': 'https://www.yna.co.kr/view/AKR20261209068600004',
    'fnnews': 'https://www.fnnews.com/news/202612091029575434',
    'khan': 'https://www.khan.co.kr/article/202612092107001',
    'ytn': 'https://www.ytn.co.kr/_ln/0102_202612092143558018',
}

# ------------------------------------------------------------------- the copy
# Each page is written in its own language. No Korean text on a non-Korean page
# (the build fails on Hangul), which is why station and company names are given
# in the language of the page only.
PAGES = {}

PAGES['en'] = {
    'path': 'en/alerts/index.html', 'lang_attr': 'en', 'locale': 'en_US',
    'title': 'Korea rail strike 10 Dec: KTX, subway and AREX status',
    'desc': ('A KORAIL strike is announced for 09:00 on 10 Dec, not yet confirmed. '
             'Which trains change, which run normally, and the free way around it.'),
    'kicker': 'Korea Travel Bible · travel alerts',
    'h1': "Korea rail strike on 10 December: what changes, what doesn't",
    'sub': ('Checked Wednesday 9 December 2026, 21:45 KST. Still a notice, not a strike: the '
            '21:00 deadline has passed with both sides still at the table. A deal tonight cancels '
            'it; no deal means it starts at 09:00 tomorrow.'),
    'badge': 'TALKS RUNNING PAST THE 21:00 DEADLINE',
    'status_b': ('The KORAIL rail union has announced an indefinite general strike from 09:00 '
                 'on Thursday 10 December. The fourth main negotiation resumed at 20:50 tonight '
                 'and was still going at 21:45, past the union\'s 21:00 deadline, with no deal and '
                 'no breakdown announced. If it ends without agreement, the strike starts at 09:00 '
                 'tomorrow.'),
    'status_rows': [
        ('Announced', 'indefinite strike, 09:00 Thursday 10 Dec'),
        ('Union deadline', '21:00 tonight — passed; at 21:45 the two sides were still talking'),
        ('Talks now', 'the fourth main negotiation, resumed 20:50 tonight after more than five '
                      'hours of working-level talks; the union says staffing and some promotion '
                      'rules are still apart'),
        ('Seoul\'s plan', '18 extra trains a day on lines 1, 3 and 4; rush-hour buses an hour longer'),
        ('Government', 'joint emergency transport HQ running since 09:00 today'),
        ('If it is settled', "nothing on this page applies. The page is rewritten at 06:30 KST, "
                             "and tomorrow morning's edition carries whatever was decided overnight."),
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
                         'stay at the table. At 21:45 the talks are still running and no new '
                         'deadline has been set for tonight.'),
        ('10 Dec, 06:30', 'This page is rewritten here, with whatever was decided overnight: a '
                          'settlement, or the strike.'),
        ('10 Dec, 09:00', 'The strike would begin, with no end date. Rail is an essential service '
                          'in Korea, so a reduced service still runs.'),
        ('10 Dec, 14:00', 'Launch rallies: Gwanghwamun (in front of Donghwa Duty Free), Busan '
                          'Station plaza, Daejeon Station east plaza.'),
        ('12 Dec', 'A large rally is announced in Seoul.'),
    ],
    'aff_h': 'What can change',
    'aff_lead': "Only KORAIL's own trains and staff. This is what the operator and the ministry "
                'have said, not a forecast.',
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
    'ok_h': 'What runs as usual',
    'ok': [
        ('AREX, the airport railroad', 'a different company (Airport Railroad Co.). Its own '
                                        'dispute was settled on 13 November and it is not part of '
                                        'this strike: express and all-stop trains run to Incheon '
                                        'Airport as normal.'),
        ('Seoul Metro lines 1–8', "Seoul Metro's 25 November strike was called off, so there "
                                  'are no cuts from this strike — though on lines 1, 3 and 4 some '
                                  "trains are KORAIL's, as above."),
        ('Line 9, Incheon lines 1 and 2', 'no strike announced. Normal service, extra trains if '
                                          'it gets crowded.'),
        ('City buses and airport buses', 'no strike announced in Seoul or Busan. Seoul City '
                                         'runs 344 bus routes with their rush-hour frequencies an '
                                         'hour longer on 10 December (details below); Gyeonggi and '
                                         'Incheon open emergency desks on 9 December, add buses, '
                                         'and add trams on the Gimpo Goldline, Uijeongbu and '
                                         'Yongin lines.'),
    ],
    'city_h': 'What Seoul is adding',
    'city_lead': 'Announced by Seoul City at 10:36 on 9 December. It applies only if the strike '
                 'goes ahead.',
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
    'wx_h': 'And it rains on the same day',
    'wx_b': '10 December in Seoul: drizzle all day, 3–6 °C, a 96% chance of precipitation. '
            '9 December is drizzle too, 5–7 °C. A strike day and a wet day together are a day to '
            'stay on one line, or indoors.',
    'act_h': 'Three cases',
    'act': [
        ('Flying out of Incheon on 10–12 Dec', 'take AREX or an airport bus: neither is on strike. '
                                              'The only risk is the leg that reaches Seoul Station '
                                              '— if that is a KORAIL train, take one earlier and '
                                              'leave 40 minutes.'),
        ('A KTX or SRT ticket on 10 Dec or later', 'keep the ticket and check your train number '
                                                   'the night before: KORAIL posts the reduced '
                                                   'timetable a day or two ahead. If a flight or a '
                                                   'tour fixes the day, move to the earliest train '
                                                   'that still runs, or to an express bus.'),
        ('In Seoul on 10–12 Dec', 'lines 2, 5, 6, 7 and 9 and the buses are the safe backbone. On '
                                  '10 December avoid Gwanghwamun around 14:00, when the launch '
                                  'rally fills the square and the roads around it.'),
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
        ('Is there a strike right now?', 'No. At 21:45 on 9 December it is still an announced '
                                         'strike that would start at 09:00 on 10 December: the '
                                         "union's 21:00 deadline passed with the two sides still "
                                         'negotiating, so the night decides it.'),
        ('Will the airport train still run?', 'Yes. AREX is run by a separate company and is not '
                                              'part of this dispute.'),
        ('My KTX is on 10 December. Should I cancel?', 'No. Keep it and check the train number the '
                                                       'evening before. KORAIL has not yet posted '
                                                       'the 10 December timetable or any '
                                                       'cancellation-fee waiver; when it does, it '
                                                       'appears on letskorail.com. The trains that do '
                                                       'not run are the ones the operator announces; '
                                                       'the rest keep their times.'),
        ('Do the city buses stop too?', 'No strike has been announced for Seoul or Busan city '
                                        'buses, or for the airport limousine buses. Seoul is doing '
                                        'the opposite: 344 routes run their rush-hour frequencies '
                                        'an hour longer on 10 December.'),
        ('What is Seoul doing about it?', 'At 10:36 on 9 December the city said it will add 18 '
                                          'trains a day on lines 1, 3 and 4, keep five train sets '
                                          'on standby, and run rush-hour bus frequencies an hour '
                                          'longer on 344 routes. Seoul Metro\'s own lines run '
                                          'normally.'),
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
        ('9 Dec, 06:40', 'Apple Weather',
         'https://developer.apple.com/weatherkit/data-source-attribution/',
         'the Seoul forecast for 9 and 10 December'),
    ],
    'foot': ('Korea Travel Bible · free, no account, and no affiliate links on this page. '
             "If an operator's own notice disagrees with this page, the operator is right."),
}

PAGES['ja'] = {
    'path': 'ja/alerts/index.html', 'lang_attr': 'ja', 'locale': 'ja_JP',
    'title': '韓国 鉄道スト 12/10｜KTX・地下鉄・空港鉄道',
    'desc': ('コレイルの無期限ストは12/10 09:00予告で未確定。KTX・在来線・首都圏電鉄で変わること、'
             '空港鉄道・ソウル交通公社・バスで平常どおりのもの、無料の代替案をまとめました。'),
    'kicker': 'Korea Travel Bible · 韓国交通アラート',
    'h1': '12月10日の韓国鉄道スト：変わること、変わらないこと',
    'sub': '2026年12月9日 21:45（韓国時間）確認。予告の段階で、ストはまだ始まっていません — 21:00の期限を過ぎても双方が席に着いたままです。'
           '今夜まとまれば中止、まとまらなければ明日09:00に実施されます。',
    'badge': '21:00の期限を越えて交渉が続いています',
    'status_b': '韓国鉄道公社（KORAIL）の労組が、12月10日（木）09:00からの無期限ストを予告しています。'
                '第4回本交渉は今夜20:50に再開し、労組の期限21:00を過ぎた21:45の時点でも続いています。'
                '合意も決裂もまだ発表されていません。合意なく終われば、明日09:00からストが始まります。',
    'status_rows': [
        ('予告内容', '12/10（木）09:00〜 無期限スト'),
        ('労組の期限', '今夜21:00を通過 — 21:45の時点でも交渉中'),
        ('いまの交渉', '第4回本交渉が今夜20:50に再開。5時間超の実務交渉の後。'
                        '労組は人員と一部の昇進制度がまだ隔たっていると説明'),
        ('ソウル市の対策', '1・3・4号線を1日18回増発、バスは朝夕の集中配車を1時間延長'),
        ('政府', '本日09:00から政府合同非常対策本部'),
        ('決着した場合', '本ページの内容は適用されません。毎朝06:30に書き換えるので、明朝の版に夜間の結論が載ります。'),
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
        ('12/9 21:00', '期限が来ても合意も決裂もなく、双方が席を離れない。21:45の時点でも交渉は続き、'
                        '今夜の新たな期限は示されていない。'),
        ('12/10 06:30', '本ページはここで書き換えます。夜の結論（妥結かストか）を載せます。'),
        ('12/10 09:00', 'ストが始まる場合、終わりの期限はない。鉄道は公益事業のため、減便しながら運行は続く。'),
        ('12/10 14:00', '出陣式：光化門（東和免税店の前）、釜山駅広場、大田駅東広場。'),
        ('12/12', 'ソウルで大規模な集会が予告されている。'),
    ],
    'aff_h': '変わりうること',
    'aff_lead': '影響するのはコレイル自身の列車と職員だけです。以下は事業者と国土部の発表にもとづく内容で、予測ではありません。',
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
    'ok_h': '平常どおりのもの',
    'ok': [
        ('空港鉄道（AREX）', '別会社（空港鉄道株式会社）。11月13日に労使が妥結し、今回のストの対象外です。'
                             '仁川空港行きの直通・一般列車は平常どおり運転します。'),
        ('ソウル交通公社 1〜8号線', '11月25日のストは中止されました。今回の影響はありません。ただし1・3・4号線には'
                                    'コレイルの列車も走ります。'),
        ('9号線・仁川1・2号線', 'スト予告はありません。平常運行で、混雑時は臨時列車が出ます。'),
        ('市内バス・空港バス', 'ソウル・釜山ともスト予告はありません。ソウル市は10日、344路線のバスの'
                               '集中配車を1時間延長します（下の欄）。京畿道と仁川市は12/9から非常輸送対策室を開き、'
                               'バスを増便。金浦ゴールドライン、議政府・龍仁の軽電鉄も増発します。'),
    ],
    'city_h': 'ソウル市が増やすもの',
    'city_lead': 'ソウル市が12月9日10:36に発表した内容です。ストが実施された場合に適用されます。',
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
    'wx_h': '同じ日に雨も降ります',
    'wx_b': '12月10日のソウル：一日じゅう霧雨、3〜6℃、降水確率96%。12月9日も霧雨で5〜7℃。'
            'ストと雨が重なる日は、1路線で完結させるか、屋内で過ごす日です。',
    'act_h': '3つの場合',
    'act': [
        ('12/10〜12に仁川空港から出国する', '空港鉄道か空港バスを使えば、どちらもストの対象外です。危ないのは'
                                            'ソウル駅までの足。コレイルの列車なら1本早めて、40分の余裕を。'),
        ('12/10以降のKTX・SRTの切符がある', '切符はそのまま。前日の夜に列車番号を確認してください（減便ダイヤは'
                                            '1〜2日前に発表）。航空便やツアーで日を動かせないなら、走る一番早い列車か高速バスへ。'),
        ('12/10〜12にソウルにいる', '2・5・6・7・9号線とバスが安全な軸です。12/10の14時前後は光化門を避けてください。'
                                    '出陣式で広場と周辺の道路が埋まります。'),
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
        ('いまストをしていますか？', 'いいえ。12/9 21:45の時点では予告の段階で、実施は12/10 09:00から。'
                                     '21:00の期限を過ぎても交渉が続いているため、決めるのは今夜です。'),
        ('空港鉄道は動きますか？', '動きます。AREXは別会社で、今回の労使紛争の対象外です。'),
        ('12/10のKTXはキャンセルすべき？', 'そのまま持っていてください。前日の夜に列車番号を確認します。'
                                           'コレイルはまだ12/10の減便ダイヤも、運休時の払い戻し・違約金免除の'
                                           '案内も出していません（出れば letskorail.com に載ります）。'
                                           '運休は事業者が発表し、それ以外は時刻どおりです。'),
        ('市内バスも止まりますか？', 'ソウル・釜山の市内バスと空港リムジンバスにスト予告はありません。'
                                     'ソウル市は逆に、10日は344路線のバスを朝夕1時間延長して増便します。'),
        ('ソウル市は何をしていますか？', '12/9 10:36、市は1・3・4号線を1日18回増発し、電車5編成を待機、'
                                          '344路線のバスの集中配車を1時間延長すると発表しました。'
                                          'ソウル交通公社の路線は平常どおりです。'),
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
        ('12/9 06:40', 'Apple Weather', 'https://developer.apple.com/weatherkit/data-source-attribution/',
         '12/9・12/10のソウル予報'),
    ],
    'foot': 'Korea Travel Bible · 無料・登録不要。このページにアフィリエイトリンクはありません。'
            '事業者の公式発表と食い違う場合は、公式発表が優先です。',
}

PAGES['tw'] = {
    'path': 'tw/alerts/index.html', 'lang_attr': 'zh-Hant', 'locale': 'zh_TW',
    'title': '韓國鐵路罷工 12/10｜KTX・地鐵・機場鐵道',
    'desc': ('KORAIL 預告 12/10 09:00 起無限期罷工，尚未確定。KTX、一般列車、首都圈電鐵會怎麼變，'
             '機場鐵道、首爾地鐵、巴士為何照常，以及免費的替代方式。'),
    'kicker': 'Korea Travel Bible · 韓國交通提醒',
    'h1': '12月10日韓國鐵路罷工：會變與不變',
    'sub': '2026年12月9日 21:45（韓國時間）核對。仍是預告、尚未確定 — 21:00 期限已過，雙方仍坐在談判桌前。'
           '今晚談成即取消，談不成就 12/10 09:00 開始。',
    'badge': '21:00 期限已過，協商仍在進行',
    'status_b': '韓國鐵道公社（KORAIL）工會預告自12月10日（週四）09:00起無限期罷工。'
                '第4次本協商於今晚20:50重啟，過了工會的21:00期限、截至21:45仍在進行，尚未宣布達成共識或破局。'
                '若未談成，罷工將於明早09:00開始。',
    'status_rows': [
        ('預告內容', '12/10（週四）09:00 起無限期罷工'),
        ('工會期限', '今晚21:00已過 — 21:45 仍在協商'),
        ('目前協商', '第4次本協商今晚20:50重啟，之前是超過5小時的實務協商；'
                      '工會表示人力與部分升遷制度仍無交集'),
        ('首爾市方案', '1・3・4號線每日增開18班；巴士尖峰集中發車各延長1小時'),
        ('政府', '今日 09:00 起政府聯合非常對策本部'),
        ('若今晚談成', '本頁內容全部不適用。本頁每天 06:30 更新，明早版本會寫上夜裡的結論。'),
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
        ('12/9 21:00', '期限到了，既沒共識也沒破局，雙方都留在桌前。21:45 仍在談，今晚沒有設新的期限。'),
        ('12/10 06:30', '本頁在此時改寫，寫上夜裡的結論 — 談成，或罷工。'),
        ('12/10 09:00', '若開始罷工，沒有結束日期。鐵路屬公益事業，仍維持減班行駛。'),
        ('12/10 14:00', '出陣式：光化門（東和免稅店前）、釜山站廣場、大田站東廣場。'),
        ('12/12', '首爾預告舉行大規模集會。'),
    ],
    'aff_h': '可能改變的部分',
    'aff_lead': '受影響的只有 KORAIL 自己的列車與人員。以下是營運方與國土部的說法，不是預測。',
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
    'ok_h': '照常運行的部分',
    'ok': [
        ('機場鐵道 AREX', '另一家公司（機場鐵道株式會社）。11月13日勞資已談成，不屬於這次罷工。'
                          '往仁川機場的直達車與一般車照常。'),
        ('首爾地鐵 1〜8號線', '首爾交通公社 11月25日的罷工已取消，這次不受影響。'
                              '但1・3・4號線上也有 KORAIL 的列車。'),
        ('9號線・仁川1・2號線', '沒有罷工預告，照常行駛，擁擠時加開。'),
        ('市內巴士・機場巴士', '首爾、釜山都沒有罷工預告。首爾市10日把344條路線的尖峰集中發車各延長1小時'
                               '（見下欄）；京畿道與仁川市自 12/9 開設非常運輸對策室，加開巴士；'
                               '金浦金線、議政府與龍仁輕軌也加開。'),
    ],
    'city_h': '首爾市加開的部分',
    'city_lead': '首爾市於12月9日10:36公布。只在罷工真的開始時適用。',
    'city': [
        ('1・3・4號線', 'KORAIL 與首爾交通公社共同營運的三條線，每日增開18班：1號線首爾站–清涼里8班、'
                        '3號線舊把撥–梧琴6班、4號線佛巖山（2024年前稱堂嶺）–舍堂4班。'
                        '另有電車5編成待命，預計每天多載約3萬6千人。'),
        ('市內巴士', '344條路線的尖峰集中發車各延長1小時：上午06:00–09:00（原07:00–09:00）、'
                      '下午17:00–20:00（原17:00–19:00）。'),
        ('即時資訊', '公車站牌、道路電子看板與首爾市交通資訊系統（topis.seoul.go.kr）可查即時位置。'),
        ('照常不變', '首爾交通公社自行營運的區間、9號線、新林線、牛耳新設線照常行駛。'),
    ],
    'wx_h': '同一天還下雨',
    'wx_b': '12月10日首爾：整日小雨，3〜6°C，降雨機率 96%。12月9日也是小雨，5〜7°C。'
            '罷工遇上雨天，適合只待在一條線上，或待在室內。',
    'act_h': '三種情況',
    'act': [
        ('12/10–12 從仁川機場出境', '搭機場鐵道或機場巴士，兩者都不在罷工範圍。要留意的是到首爾站那一段：'
                                    '若搭 KORAIL 的車，提早一班、多留 40 分鐘。'),
        ('手上有 12/10 以後的 KTX・SRT 車票', '留著車票，前一晚確認車次（減班時刻表通常一兩天前公布）。'
                                              '若航班或行程把日期卡死，改搭仍行駛的最早班次，或改搭高速巴士。'),
        ('12/10–12 待在首爾', '2・5・6・7・9號線與巴士是最穩的骨架。12/10 下午 14:00 前後避開光化門，'
                              '出陣式會占滿廣場與周邊道路。'),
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
        ('現在正在罷工嗎？', '沒有。截至12/9 21:45 仍是預告，12/10 09:00 才可能開始；'
                              '21:00 期限已過但協商還在進行，今晚才會有答案。'),
        ('機場鐵道會開嗎？', '會。AREX 是另一家公司，不屬於這次爭議。'),
        ('12/10 的 KTX 要退嗎？', '不用。留著，前一晚確認車次。KORAIL 還沒公布12/10的減班時刻表，'
                                   '也沒有停駛退費或違約金減免的公告；一公布會放在 letskorail.com。'
                                   '停駛的班次由營運方公告，其餘照原定時間。'),
        ('市內巴士也會停嗎？', '首爾、釜山市內巴士與機場巴士都沒有罷工預告。首爾市反而在10日把'
                                 '344條路線的尖峰集中發車各延長1小時。'),
        ('首爾市做了什麼？', '12/9 10:36，市府表示1・3・4號線每日增開18班、5編成電車待命，'
                               '344條巴士路線的尖峰集中發車各延長1小時。首爾交通公社的路線照常行駛。'),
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
        ('12/9 06:40', 'Apple Weather', 'https://developer.apple.com/weatherkit/data-source-attribution/',
         '12/9–12/10 首爾預報'),
    ],
    'foot': 'Korea Travel Bible · 免費、免註冊，本頁沒有任何聯盟行銷連結。'
            '若與營運方公告不同，以營運方為準。',
}

PAGES['cn'] = {
    'path': 'cn/alerts/index.html', 'lang_attr': 'zh-CN', 'locale': 'zh_CN',
    'title': '韩国铁路罢工 12/10｜KTX・地铁・机场铁道',
    'desc': ('KORAIL 预告 12/10 09:00 起无限期罢工，尚未确定。KTX、普通列车、首都圈电铁会怎么变，'
             '机场铁道、首尔地铁、巴士为何照常，以及免费的替代方式。'),
    'kicker': 'Korea Travel Bible · 韩国交通提醒',
    'h1': '12月10日韩国铁路罢工：会变与不变',
    'sub': '2026年12月9日 21:45（韩国时间）核对。仍是预告、尚未确定 — 21:00 期限已过，双方仍坐在谈判桌前。'
           '今晚谈成即取消，谈不成 12/10 09:00 开始。',
    'badge': '21:00 期限已过，协商仍在进行',
    'status_b': '韩国铁道公社（KORAIL）工会预告自12月10日（周四）09:00起无限期罢工。'
                '第4次本协商于今晚20:50重启，过了工会的21:00期限、截至21:45仍在进行，尚未宣布达成共识或破裂。'
                '若未谈成，罢工将于明早09:00开始。',
    'status_rows': [
        ('预告内容', '12/10（周四）09:00 起无限期罢工'),
        ('工会期限', '今晚21:00已过 — 21:45 仍在协商'),
        ('目前协商', '第4次本协商今晚20:50重启，之前是超过5小时的实务协商；'
                      '工会表示人力与部分晋升制度仍无交集'),
        ('首尔市方案', '1・3・4号线每日增开18班；巴士高峰集中发车各延长1小时'),
        ('政府', '今日 09:00 起政府联合非常对策本部'),
        ('若今晚谈成', '本页内容全部不适用。本页每天 06:30 更新，明早版本会写上一夜的结论。'),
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
        ('12/9 21:00', '期限到了，既没共识也没破裂，双方都留在桌前。21:45 仍在谈，今晚没有设新的期限。'),
        ('12/10 06:30', '本页在此时改写，写上一夜的结论 — 谈成，或罢工。'),
        ('12/10 09:00', '若开始罢工，没有结束日期。铁路属公益事业，仍维持减班运行。'),
        ('12/10 14:00', '出阵式：光化门（东和免税店前）、釜山站广场、大田站东广场。'),
        ('12/12', '首尔预告举行大规模集会。'),
    ],
    'aff_h': '可能改变的部分',
    'aff_lead': '受影响的只有 KORAIL 自己的列车与人员。以下是运营方与国土部的说法，不是预测。',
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
    'ok_h': '照常运行的部分',
    'ok': [
        ('机场铁道 AREX', '另一家公司（机场铁道株式会社）。11月13日劳资已谈成，不属于这次罢工。'
                          '开往仁川机场的直达车与普通车照常。'),
        ('首尔地铁 1〜8号线', '首尔交通公社 11月25日的罢工已取消，这次不受影响。'
                              '但1・3・4号线上也有 KORAIL 的列车。'),
        ('9号线・仁川1・2号线', '没有罢工预告，照常运行，拥挤时加开。'),
        ('市内巴士・机场巴士', '首尔、釜山都没有罢工预告。首尔市10日把344条路线的高峰集中发车各延长1小时'
                               '（见下栏）；京畿道与仁川市自 12/9 开设非常运输对策室，加开巴士；'
                               '金浦金线、议政府与龙仁轻轨也加开。'),
    ],
    'city_h': '首尔市加开的部分',
    'city_lead': '首尔市于12月9日10:36公布。只在罢工真的开始时适用。',
    'city': [
        ('1・3・4号线', 'KORAIL 与首尔交通公社共同运营的三条线，每日增开18班：1号线首尔站–清淉里8班、'
                        '3号线旧把拨–梧琴6班、4号线佛岩山（2024年前称堂岭）–舍堂4班。'
                        '另有电车5编组待命，预计每天多载约3万6千人。'),
        ('市内巴士', '344条路线的高峰集中发车各延长1小时：上午06:00–09:00（原07:00–09:00）、'
                      '下午17:00–20:00（原17:00–19:00）。'),
        ('实时信息', '公交站牌、道路电子屏与首尔市交通信息系统（topis.seoul.go.kr）可查实时位置。'),
        ('照常不变', '首尔交通公社自行运营的区段、9号线、新林线、牛耳新设线照常运行。'),
    ],
    'wx_h': '同一天还下雨',
    'wx_b': '12月10日首尔：整日小雨，3〜6°C，降雨概率 96%。12月9日也是小雨，5〜7°C。'
            '罢工遇到雨天，适合只待一条线，或待在室内。',
    'act_h': '三种情况',
    'act': [
        ('12/10–12 从仁川机场出境', '坐机场铁道或机场巴士，两者都不在罢工范围。要留意的是到首尔站那一段：'
                                    '如果坐 KORAIL 的车，提早一班、多留 40 分钟。'),
        ('手上有 12/10 以后的 KTX・SRT 车票', '留着车票，前一晚确认车次（减班时刻表通常提前一两天公布）。'
                                              '如果航班或行程把日期卡死，改坐仍运行的最早班次，或改坐高速巴士。'),
        ('12/10–12 待在首尔', '2・5・6・7・9号线和巴士是最稳的骨架。12/10 下午 14:00 前后避开光化门，'
                              '出阵式会占满广场和周边道路。'),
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
        ('现在正在罢工吗？', '没有。截至12/9 21:45 仍是预告，12/10 09:00 才可能开始；'
                              '21:00 期限已过但协商还在进行，今晚才会有答案。'),
        ('机场铁道会开吗？', '会。AREX 是另一家公司，不属于这次争议。'),
        ('12/10 的 KTX 要退吗？', '不用。留着，前一晚确认车次。KORAIL 还没公布12/10的减班时刻表，'
                                   '也没有停运退费或违约金减免的公告；一公布会放在 letskorail.com。'
                                   '停运的班次由运营方公告，其余按原定时间。'),
        ('市内巴士也会停吗？', '首尔、釜山市内巴士和机场巴士都没有罢工预告。首尔市反而在10日把'
                                 '344条路线的高峰集中发车各延长1小时。'),
        ('首尔市做了什么？', '12/9 10:36，市政府表示1・3・4号线每日增开18班、5编组电车待命，'
                               '344条巴士路线的高峰集中发车各延长1小时。首尔交通公社的路线照常运行。'),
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
        ('12/9 06:40', 'Apple Weather', 'https://developer.apple.com/weatherkit/data-source-attribution/',
         '12/9–12/10 首尔预报'),
    ],
    'foot': 'Korea Travel Bible · 免费、免注册，本页没有任何联盟推广链接。'
            '若与运营方公告不同，以运营方为准。',
}

PAGES['es'] = {
    'path': 'es/alerts/index.html', 'lang_attr': 'es', 'locale': 'es_ES',
    'title': 'Huelga de trenes en Corea el 10 dic: KTX, metro y AREX',
    'desc': ('KORAIL anuncia una huelga indefinida el 10 dic a las 09:00, aún sin confirmar. Qué '
             'cambia en KTX y cercanías, qué sigue normal y cómo desplazarse gratis.'),
    'kicker': 'Korea Travel Bible · avisos de viaje',
    'h1': 'Huelga de trenes en Corea el 10 de diciembre: qué cambia y qué no',
    'sub': 'Revisado el miércoles 9 de diciembre de 2026, 21:45 KST. Sigue siendo un aviso, no una '
           'huelga: el plazo de las 21:00 ha pasado y las dos partes siguen en la mesa. Un acuerdo '
           'esta noche la cancela; sin acuerdo, empieza mañana a las 09:00.',
    'badge': 'LA NEGOCIACIÓN SIGUE PASADO EL PLAZO DE LAS 21:00',
    'status_b': 'El sindicato de ferroviarios de KORAIL ha anunciado una huelga general indefinida '
                'desde las 09:00 del jueves 10 de diciembre. La cuarta negociación principal se '
                'reanudó a las 20:50 de esta noche y a las 21:45 seguía en marcha, pasado el plazo '
                'del sindicato de las 21:00, sin acuerdo ni ruptura anunciados. Si termina sin '
                'acuerdo, la huelga empieza mañana a las 09:00.',
    'status_rows': [
        ('Anuncio', 'huelga indefinida, 10 dic a las 09:00'),
        ('Plazo del sindicato', 'hoy a las 21:00: cumplido, y a las 21:45 seguían negociando'),
        ('Negociación ahora', 'la cuarta ronda, reanudada hoy a las 20:50 tras más de cinco horas '
                              'de trabajo técnico; el sindicato dice que personal y parte de los '
                              'ascensos siguen sin acuerdo'),
        ('Plan de Seúl', '18 trenes más al día en las líneas 1, 3 y 4; hora punta de autobús una hora más larga'),
        ('Gobierno', 'centro conjunto de emergencia desde las 09:00 de hoy'),
        ('Si se resuelve', 'nada de esta página se aplica. Se reescribe a las 06:30 KST, así que la '
                           'edición de mañana lleva lo que se decida de madrugada.'),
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
        ('9 dic, 21:00', 'Llega el plazo sin acuerdo ni ruptura: los dos siguen en la mesa. A las '
                         '21:45 la negociación continúa y no hay plazo nuevo para esta noche.'),
        ('10 dic, 06:30', 'Aquí se reescribe la página, con lo que se decida por la noche: acuerdo '
                          'o huelga.'),
        ('10 dic, 09:00', 'Empezaría la huelga, sin fecha de fin. El tren es servicio esencial en '
                          'Corea, así que sigue circulando con menos trenes.'),
        ('10 dic, 14:00', 'Actos de inicio: Gwanghwamun (frente a Donghwa Duty Free), plaza de la '
                          'estación de Busan y plaza este de la estación de Daejeon.'),
        ('12 dic', 'Hay convocada una gran concentración en Seúl.'),
    ],
    'aff_h': 'Qué puede cambiar',
    'aff_lead': 'Afecta solo a los trenes y al personal de KORAIL. Esto es lo que han dicho la '
                'operadora y el ministerio, no una previsión.',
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
    'ok_h': 'Qué funciona como siempre',
    'ok': [
        ('AREX, el tren del aeropuerto', 'es otra empresa (Airport Railroad Co.). Su conflicto se '
                                         'cerró el 13 de noviembre y no entra en esta huelga: los '
                                         'trenes exprés y los que paran en todas las estaciones van '
                                         'a Incheon con normalidad.'),
        ('Líneas 1–8 de Seoul Metro', 'la huelga de Seoul Metro del 25 de noviembre se desconvocó, '
                                      'así que no hay recortes por esta huelga; aunque en las líneas '
                                      '1, 3 y 4 algunos trenes son de KORAIL.'),
        ('Línea 9, líneas 1 y 2 de Incheon', 'sin huelga anunciada. Servicio normal y trenes extra '
                                             'si se llena.'),
        ('Autobuses urbanos y del aeropuerto', 'sin huelga anunciada en Seúl ni en Busan. Seúl alarga '
                                               'una hora la hora punta de 344 rutas de autobús el '
                                               '10 de diciembre (abajo); Gyeonggi e Incheon abren su '
                                               'centro de emergencia el 9 de diciembre, suman '
                                               'autobuses y refuerzan el Gimpo Goldline y los trenes '
                                               'ligeros de Uijeongbu y Yongin.'),
    ],
    'city_h': 'Lo que añade Seúl',
    'city_lead': 'El Ayuntamiento lo anunció el 9 de diciembre a las 10:36. Solo se aplica si la '
                 'huelga sigue adelante.',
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
    'wx_h': 'Y ese día llueve',
    'wx_b': '10 de diciembre en Seúl: llovizna todo el día, 3–6 °C, un 96% de probabilidad de lluvia. '
            'El 9 también hay llovizna, 5–7 °C. Huelga y lluvia juntas piden un día en una sola '
            'línea, o bajo techo.',
    'act_h': 'Tres casos',
    'act': [
        ('Vuelas desde Incheon el 10–12 dic', 'toma AREX o un autobús del aeropuerto: ninguno está '
                                              'en huelga. El riesgo es el tramo hasta la estación de '
                                              'Seúl: si es un tren de KORAIL, coge uno antes y deja '
                                              '40 minutos.'),
        ('Tienes billete de KTX o SRT para el 10 dic o después', 'guarda el billete y mira tu '
                                                                 'número de tren la noche anterior: '
                                                                 'KORAIL publica el horario reducido '
                                                                 'uno o dos días antes. Si el día lo '
                                                                 'fija un vuelo o una excursión, pasa '
                                                                 'al primer tren que circule o a un '
                                                                 'autobús exprés.'),
        ('Estás en Seúl del 10 al 12 dic', 'las líneas 2, 5, 6, 7 y 9 y los autobuses son la base '
                                           'segura. El 10 de diciembre evita Gwanghwamun hacia las '
                                           '14:00, cuando el acto de inicio llena la plaza y las '
                                           'calles de alrededor.'),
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
        ('¿Hay huelga ahora mismo?', 'No. A las 21:45 del 9 de diciembre sigue siendo una huelga '
                                     'anunciada que empezaría el 10 a las 09:00: el plazo de las '
                                     '21:00 pasó con las dos partes negociando, así que lo decide la noche.'),
        ('¿Circula el tren del aeropuerto?', 'Sí. AREX es otra empresa y no está en este conflicto.'),
        ('Tengo un KTX el 10 de diciembre, ¿lo cancelo?', 'No. Guárdalo y mira el número de tren la '
                                                         'noche anterior. KORAIL aún no ha publicado '
                                                         'el horario del 10 de diciembre ni ninguna '
                                                         'exención de la comisión de cancelación; '
                                                         'cuando lo haga, estará en letskorail.com. Los '
                                                         'trenes que no circulan son los que anuncia la '
                                                         'operadora; el resto mantiene su hora.'),
        ('¿También paran los autobuses urbanos?', 'No hay huelga anunciada para los autobuses de '
                                                 'Seúl o Busan, ni para los del aeropuerto. Seúl '
                                                 'hace lo contrario: el 10 de diciembre alarga una '
                                                 'hora la hora punta de 344 rutas.'),
        ('¿Qué hace Seúl al respecto?', 'El 9 de diciembre, a las 10:36, el ayuntamiento dijo que '
                                        'añadirá 18 trenes al día en las líneas 1, 3 y 4, '
                                        'mantendrá cinco trenes en reserva y alargará una hora la '
                                        'hora punta de 344 rutas de autobús. Las líneas de Seoul '
                                        'Metro van con normalidad.'),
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
        ('9 dic, 06:40', 'Apple Weather', 'https://developer.apple.com/weatherkit/data-source-attribution/',
         'la previsión de Seúl para el 9 y el 10 de diciembre'),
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
                 'datePublished': STAMP_DATE, 'dateModified': STAMP_DATE,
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
    b.append('<section class="status">')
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
    <title>Korea rail strike on 10 December: what changes, what doesn't</title>
    <link>https://koreatravelbible.com/en/alerts/</link>
    <guid isPermaLink="true">https://koreatravelbible.com/en/alerts/</guid>
    <pubDate>{rss_date}</pubDate>
    <category>rail</category>
    <description>A KORAIL general strike is announced for 09:00 on 10 December, still a notice at 21:45 on 9 December: the fourth main negotiation resumed at 20:50 and the union's 21:00 deadline passed with both sides still at the table, no deal and no breakdown announced. Seoul City has published its fallback — 18 extra trains a day on lines 1, 3 and 4, five train sets on standby, and rush-hour bus frequencies an hour longer on 344 routes — and the government's joint emergency HQ opened at 09:00. KTX and conventional trains and KORAIL-run sections of Lines 1, 3 and 4 can run reduced; AREX and Seoul Metro's own lines are not part of it.</description>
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
    changed = False
    for lang in ('en', 'ja', 'tw', 'es'):
        loc = f'{BASE}/{lang}/alerts/'
        if f'<loc>{loc}</loc>' in xml:
            continue
        block = SITEMAP_BLOCK.format(loc=loc, mod=STAMP_DATE, xalts=sitemap_xalts())
        xml = xml.replace('</urlset>', block + '</urlset>')
        changed = True
    if changed:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(xml)
    return changed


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
            print('updated sitemap.xml')
        else:
            print('sitemap.xml already carries the four alert URLs')

    if errs:
        print('\n'.join('FAIL ' + e for e in errs))
        return 2
    print('OK — titles, descriptions, no Hangul, cn script-free, no affiliate')
    return 0


if __name__ == '__main__':
    sys.exit(main())
