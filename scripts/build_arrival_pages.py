#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 72-hour landing pages: /en/arrival/, /ja/arrival/, /tw/arrival/,
/cn/arrival/ and /es/arrival/.

Why these pages: everyone coming to Korea passes through one search moment three
days before landing — the e-Arrival Card, the K-ETA question, an eSIM, the train
in, and the fact that Google Maps will not route here. This page answers those
five in one screen, puts itself on the home screen with one tap, and hands out a
calendar file so the D-3 and D-0 reminders arrive without an email.

    python3 scripts/build_arrival_pages.py            # write the five pages
    python3 scripts/build_arrival_pages.py --check    # verify the files on disk

What is fixed in the template (and must not be edited per page): the head order,
hreflang cluster, FAQPage structured data, the install slot, the .ics form, and
the fact that every page loads only the site's own assets plus GA4.

The one rule the copy follows: a non-Korean page carries no Korean text. Each
page is written in its own language, and the build fails if Hangul appears in a
page whose <html lang> is not Korean.
"""
import argparse

# Cache-bust stamp derived from run date (same rule as gen_pages ASSET_VER);
# a hardcoded stamp regresses pages when regenerated after the daily bump.
VER = __import__('datetime').date.today().strftime('%Y%m%d') + 'a'

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import strip_lang_links  # one definition of how a ?lang= link is rewritten
ROOT = os.path.abspath(os.path.join(HERE, '..'))
BASE = 'https://koreatravelbible.com'
CN_HOST = 'https://cn.koreatravelbible.com'
STAMP = '2026-12-25'

HREFLANG = [
    ('en', BASE + '/en/arrival/'),
    ('ja', BASE + '/ja/arrival/'),
    ('zh-Hant', BASE + '/tw/arrival/'),
    ('zh-Hans', CN_HOST + '/arrival/'),
    ('es', BASE + '/es/arrival/'),
    ('x-default', BASE + '/en/arrival/'),
]

PAGES = [
    # ------------------------------------------------------------------ English
    {
        'path': 'en/arrival/index.html',
        'lang': 'en',
        'lang_attr': 'en',
        'canon': BASE + '/en/arrival/',
        'locale': 'en_US',
        'title': 'Korea e-Arrival Card 2026: file it 3 days before you land',
        'desc': 'The free e-Arrival Card opens 3 days before arrival and is valid 72 hours. '
                'K-ETA, eSIM, AREX and the map that works in Korea, plus a home-screen button.',
        'kicker': 'Korea Travel Bible · 72 hours before landing',
        'h1': 'Landing in Korea in 3 days? Do these five things.',
        'sub': 'Every figure below was read off the official page and dated {stamp}. Free, no account.',
        'install': {
            't': 'Before you fly, put this page on your home screen',
            'sub': 'At the baggage belt, one tap on an icon beats finding a browser tab with one hand.',
            'note': 'No app store, no account, no download — the same page, opened from your home screen.',
            'cta': 'Add to Home Screen',
            'steps': ['Tap <b>Share</b> in the bar at the bottom of Safari.',
                      'Scroll down the list and tap <b>Add to Home Screen</b>.',
                      'Tap <b>Add</b> — the icon lands next to your apps.'],
            'and': 'On Android, Chrome offers to install it (or use <b>⋮</b> → <b>Add to Home screen</b>).',
            'lead': 'iPhone / iPad, three taps',
        },
        'sections': [
            {
                'n': '1', 'h': 'The e-Arrival Card — the only real deadline',
                'rows': [
                    ('Opens', 'from 3 days before you land, Korea time — not earlier'),
                    ('Costs', 'nothing. The official form is free at <b>e-arrivalcard.go.kr</b>'),
                    ('Valid', '72 hours after you submit it'),
                    ('Who skips it', 'K-ETA holders and registered residents'),
                    ('Not the visa', 'the K-ETA is permission to board; this is the arrival form'),
                ],
                'warn': 'Lookalike sites charge US$30–50 for the same free form. If the address is not '
                        'e-arrivalcard.go.kr or immigration.go.kr, close it.',
                'link': ('https://www.e-arrivalcard.go.kr', 'Open the official form ↗'),
            },
            {
                'n': '2', 'h': 'K-ETA, in thirty seconds',
                'body': [
                    '22 countries and regions do not need one: Japan, Taiwan, Hong Kong, Macao, Singapore, '
                    'the United States, Canada, the United Kingdom and most of the EU are on the list. The '
                    'temporary exemption now runs to <b>31 December 2027</b> (Ministry of Justice, '
                    '23 November 2026).',
                    'If your passport is not on that list, a K-ETA costs ₩10,300 at <b>k-eta.go.kr</b> and is '
                    'valid three years — apply at least 72 hours before you board. Mainland China, India and '
                    'the Philippines need a Korean visa instead, and cannot use the K-ETA.',
                ],
                'link': ('/tools/arrival-checklist/?lang=en', 'Check your own passport — free, two minutes ↗'),
            },
            {
                'n': '3', 'h': 'Data before you land',
                'body': [
                    'Buy the eSIM before you fly and install it at home, on wifi: the QR code needs a '
                    'connection to scan.',
                    'A data-only plan gives you no Korean phone number. Some restaurant queues and taxi '
                    'apps ask for one, so a plan with a 010 number is worth the difference if you will '
                    'book tables or call a car.',
                    'The airport counters work, but the queue at 07:00 is real. If you land early, '
                    'having done it at home is the difference between a queue and a train.',
                ],
            },
            {
                'n': '4', 'h': 'Airport to the city',
                'rows': [
                    ('AREX express', 'Incheon T1 → Seoul Station, 43 minutes, ₩13,000, non-stop'),
                    ('AREX all-stop', '₩4,750 (₩5,350 from T2), 59 minutes, no seat to reserve'),
                    ('Last trains', 'express 22:48, all-stop 23:38 — after that a night bus or a taxi'),
                    ('Card note', 'the Climate Card cannot be used to board at Incheon T1 or T2'),
                ],
                'link': ('/tools/subway-cost-calc/?lang=en', 'Airport transit fare calculator ↗'),
            },
            {
                'n': '5', 'h': 'Google Maps will not give you directions here',
                'body': [
                    'Google Maps has no walking or driving directions in Korea: it shows the place and '
                    'gives you nothing to follow. <b>Naver Map</b> and <b>KakaoMap</b> do.',
                    'Search by the Korean name, not the English one — the name on the shopfront, the '
                    'subway exit and the map are the same word in Korean. Copy it from the place card, '
                    'and the last 300 metres stop being a guess.',
                ],
                'link': ('/hub/nearby/?lang=en', '7 free places — the day-1 route, with the Korean name ↗'),
            },
        ],
        'cal': {
            't': 'Two reminders in your calendar, no email',
            'sub': 'Pick the day you land. The file holds <b>D-3</b> (the e-Arrival window opens) and '
                   '<b>D-0 morning</b> (what to check before you land). Each reminder carries this '
                   'page&rsquo;s address.',
            'label': 'Your landing date in Korea',
            'button': 'Make the calendar file · 2 reminders',
            'note': 'Built in your browser. The date is not sent to us or anyone else.',
            'ok': 'Saved. Open the downloaded file and both reminders go into your calendar.',
            'nodate': 'Pick your landing date first.',
            'fail': 'This browser blocked the download — try Safari or Chrome.',
            'd3title': 'e-Arrival Card window opens — 3 days to Korea',
            'd3desc': 'The free e-Arrival Card can be filed from today: e-arrivalcard.go.kr. '
                      'It is valid 72 hours after you submit, so file it after this reminder, not before. '
                      'K-ETA holders and registered residents skip it.',
            'd0title': 'Landing in Korea today — before you switch the phone on',
            'd0desc': 'Have ready: the accommodation address in Korean, your ride in (AREX or bus), '
                      'the transit card you picked, and the order card if you eat out tonight.',
            'calname': 'Korea trip — e-Arrival and landing',
        },
        'faq': [
            ('Do I need the e-Arrival Card when I already have a K-ETA?',
             'No. A valid K-ETA, or residence registration, replaces it — there is nothing to file.'),
            ('Can I fill it in at the airport instead?',
             'There are paper forms on the plane and at the airport, but that is the queue the online '
             'form exists to skip. File it from home, three days out, and keep the confirmation. '
             'Right now the portal is closed for maintenance (to 25 January 2027), so the paper card '
             'is the only way in — the notice at the top of this page has the details.'),
            ('Is this the same as the arrival card handed out on the plane?',
             'Yes — the same declaration, filed before you land instead of in the cabin. You do not '
             'fill it twice.'),
            ('My flight lands at 23:50. Which day counts?',
             'The arrival date in Korea time. File within the three-day window that ends on that date, '
             'and the card stays valid for 72 hours after you submit.'),
        ],
        'foot': 'Korea Travel Bible · independent page, no agency or booking service. Figures checked '
                'against the operator and Ministry of Justice pages on {stamp}. Rules change by '
                'announcement: immigration.go.kr and e-arrivalcard.go.kr are the final word. No ads on '
                'this page; Google Analytics 4 counts visits anonymously, and what you type in the '
                'calendar box never leaves your phone.',
        'nav': [('/', 'The Korea travel guide'), ('/tools/', 'All free tools'),
                ('/free/', 'Free 109-place map'), ('/hub/nearby/?lang=en', 'Nearby: 109 places')],
        'tools_link': ('/tools/arrival-checklist/?lang=en', 'The interactive arrival checklist ↗'),
    },
    # ------------------------------------------------------------------ Japanese
    {
        'path': 'ja/arrival/index.html',
        'lang': 'ja',
        'lang_attr': 'ja',
        'canon': BASE + '/ja/arrival/',
        'locale': 'ja_JP',
        'title': '韓国 電子入国申告書（e-Arrival Card）2026｜到着3日前から・無料・72時間有効',
        'desc': '電子入国申告書は到着の3日前から無料で提出でき、提出後72時間有効。K-ETA・eSIM・AREX・'
                '韓国で動く地図 — そして、このページをホーム画面に置くボタンまで。',
        'kicker': 'Korea Travel Bible · 到着72時間前',
        'h1': '韓国到着3日前に、これだけ済ませておけば安心です。',
        'sub': '数字はすべて公式ページで確認し、{stamp} 時点のものです。無料・登録なし。',
        'install': {
            't': '出発前に、このページをホーム画面へ',
            'sub': '手荷物受取所で片手のとき、ブラウザのタブを探すよりアイコン1タップのほうが速い。',
            'note': 'アプリストアも、アカウントも、ダウンロードも不要。同じページがホーム画面から開くだけです。',
            'cta': 'ホーム画面に追加',
            'steps': ['Safari の下のバーで<b>共有</b>をタップ。',
                       '一覧を下にスクロールして<b>ホーム画面に追加</b>をタップ。',
                       '<b>追加</b>をタップ。アプリの並びにアイコンが入ります。'],
            'and': 'Android は Chrome がインストールを提案します（または <b>⋮</b> → <b>ホーム画面に追加</b>）。',
            'lead': 'iPhone / iPad は3タップ',
        },
        'sections': [
            {
                'n': '1', 'h': '電子入国申告書 — 唯一の締め切り',
                'rows': [
                    ('提出できる', '到着3日前から（韓国時間）。それより前は開きません'),
                    ('費用', '0ウォン。公式フォームは <b>e-arrivalcard.go.kr</b> で無料'),
                    ('有効', '提出から72時間'),
                    ('不要な人', 'K-ETA の有効な保有者、外国人登録者'),
                    ('ビザではない', 'K-ETA は搭乗前の許可、これは入国の申告書'),
                ],
                'warn': '同じ無料フォームを US$30〜50 で売る類似サイトがあります。アドレスが '
                        'e-arrivalcard.go.kr か immigration.go.kr でなければ閉じてください。',
                'link': ('https://www.e-arrivalcard.go.kr', '公式フォームを開く ↗'),
            },
            {
                'n': '2', 'h': 'K-ETA は30秒で',
                'body': [
                    '対象外の22か国・地域なら不要です。日本、台湾、香港、マカオ、シンガポール、米国、'
                    'カナダ、英国、EU の大部分が入っています。暫定免除は <b>2027年12月31日</b> まで'
                    '延長されました（法務部、2026年11月23日）。',
                    'リストにないパスポートは <b>k-eta.go.kr</b> で ₩10,300、有効期間3年。搭乗の'
                    '72時間前までに申請してください。中国本土・インド・フィリピンはビザが必要で、'
                    'K-ETA は使えません。',
                ],
                'link': ('/tools/arrival-checklist/?lang=ja', '自分のパスポートで確認する（無料・2分）↗'),
            },
            {
                'n': '3', 'h': 'データは出発前に',
                'body': [
                    'eSIM は出発前に買って、自宅の Wi-Fi で入れておきます。QR コードを読むには通信が要るからです。',
                    'データ専用プランには韓国の電話番号（010）が付きません。レストランの順番待ちや'
                    'タクシーのアプリは番号を尋ねることがあるので、席の予約や配車をするなら番号付きの'
                    'プランが安心です。',
                    '空港カウンターでも買えますが、朝7時の列は本当に長い。早朝着なら、家で済ませたかどうかが列と電車の差になります。',
                ],
            },
            {
                'n': '4', 'h': '空港から市内へ',
                'rows': [
                    ('AREX 直通', '仁川 T1 → ソウル駅 43分・₩13,000・ノンストップ'),
                    ('AREX 各駅停車', '₩4,750（T2 からは ₩5,350）・59分・座席指定なし'),
                    ('終電', '直通 22:48、各駅停車 23:38。それ以降は深夜バスかタクシー'),
                    ('カードの注意', '気候同行カードは仁川空港T1・T2からの乗車不可（※市内からの降車のみ可）'),
                ],
                'link': ('/tools/subway-cost-calc/?lang=ja', '空港からホテルまでの時間と運賃 ↗'),
            },
            {
                'n': '5', 'h': 'Google マップは韓国で道順を出しません',
                'body': [
                    'Google マップは韓国で徒歩・車のルートを出しません。場所は出るのに、ついていける'
                    '道順が出ないということです。<b>Naver マップ</b> と <b>KakaoMap</b> は出ます。',
                    '英語名ではなく<b>韓国語の店名</b>で検索してください。店頭の看板、地下鉄の出口、'
                    '地図の文字が同じ言葉になります。場所カードからコピーすれば、'
                    'お店までのラスト300mも迷わず着けます。',
                ],
                'link': ('/hub/nearby/?lang=ja', '無料109か所マップ・初日のルート（韓国語名つき）↗'),
            },
        ],
        'cal': {
            't': 'カレンダーに2つ入れる。メールは要りません',
            'sub': '到着日を選ぶだけ。<b>D-3</b>（申告書の受付開始）と <b>D-0 の朝</b>（着く前に'
                   '確認すること）が入り、どちらにもこのページのアドレスが付きます。',
            'label': '韓国に着く日',
            'button': 'カレンダーファイルを作る · 通知2件',
            'note': 'ブラウザの中で作ります。入力した日付はどこにも送信しません。',
            'ok': '保存しました。ダウンロードしたファイルを開くと2件ともカレンダーに入ります。',
            'nodate': '先に到着日を選んでください。',
            'fail': 'このブラウザがダウンロードを止めました。Safari か Chrome で開いてください。',
            'd3title': '電子入国申告書の受付開始 — 韓国まで3日',
            'd3desc': '今日から無料の電子入国申告書を出せます: e-arrivalcard.go.kr。提出から72時間'
                      '有効なので、この通知より後に出してください。K-ETA 保有者と外国人登録者は不要です。',
            'd0title': '今日、韓国に到着 — 通信を入れる前に',
            'd0desc': '用意するもの：韓国語の宿の住所、市内への移動（AREX かバス）、選んだ交通カード、'
                      '外食するなら注文カード。',
            'calname': '韓国旅行 — 電子入国申告書と到着',
        },
        'faq': [
            ('K-ETA を持っていても電子入国申告書は必要ですか？',
             'いいえ。有効な K-ETA か外国人登録があれば提出は不要です。'),
            ('空港で書いてもいいですか？',
             '紙の用紙は機内と空港にもありますが、その列を避けるためのオンラインフォームです。'
             '自宅で3日前に出して、控えを残してください。いまはポータルがメンテナンス中（2027年1月25日まで）'
             'なので紙のカードが唯一の手段です。詳しくはこのページ冒頭の案内に。'),
            ('機内で配る入国カードと同じものですか？',
             '同じ申告です。機内ではなく着陸前に出すだけで、二度書くことはありません。'),
            ('23:50 着の便です。どの日で数えますか？',
             '韓国時間の到着日です。その日で終わる3日間の受付期間に出せば、提出から72時間有効です。'),
        ],
        'foot': 'Korea Travel Bible · 独立したページで、旅行代理店でも予約サイトでもありません。数字は'
                '{stamp} に運営者と法務部のページで確認しました。制度は告示で変わります。最終判断は '
                'immigration.go.kr と e-arrivalcard.go.kr です。このページに広告はありません。訪問数は '
                'Google Analytics 4 が匿名で数え、カレンダー欄に入力した日付は端末の外に出ません。',
        'nav': [('/ja/', '韓国旅行ガイド'), ('/tools/', '無料ツール一覧'),
                ('/free/', '無料109か所マップの地図'), ('/hub/nearby/?lang=ja', '近くの109か所')],
        'tools_link': ('/tools/arrival-checklist/?lang=ja', '操作できる入国チェックリスト ↗'),
    },
    # ------------------------------------------------------------------ 繁體中文
    {
        'path': 'tw/arrival/index.html',
        'lang': 'zh-Hant',
        'lang_attr': 'zh-Hant',
        'canon': BASE + '/tw/arrival/',
        'locale': 'zh_TW',
        'title': '韓國電子入境卡 e-Arrival Card 2026｜落地前3天填寫・免費・72小時有效',
        'desc': '電子入境卡在落地前3天開放、免費、送出後72小時有效。K-ETA、eSIM、AREX，還有在韓國'
                '真的能用的地圖 — 以及把這頁放進手機主畫面的按鈕。',
        'kicker': 'Korea Travel Bible · 落地前72小時',
        'h1': '距離落地韓國還有 3 天，先把這 5 件事做完。',
        'sub': '以下數字都在官方頁面核對過，日期為 {stamp}。完全免費・免註冊登入。',
        'install': {
            't': '出發前，把這頁加到主畫面',
            'sub': '在行李轉盤前單手操作時，單手點桌捷徑，比重新找分頁快超多。',
            'note': '不用 App Store、不用帳號、不用下載 — 同一頁，只是從主畫面打開。',
            'cta': '加到主畫面',
            'steps': ['點 Safari 下方的<b>分享</b>。',
                      '把清單往下滑，選<b>加入主畫面</b>。',
                      '點<b>加入</b>，圖示就會出現在 App 旁邊。'],
            'and': 'Android 的 Chrome 會主動詢問安裝（或 <b>⋮</b> → <b>加到主畫面</b>）。',
            'lead': 'iPhone / iPad 三步',
        },
        'sections': [
            {
                'n': '1', 'h': '電子入境卡 — 唯一真正的期限',
                'rows': [
                    ('開放', '落地前3天起（韓國時間），不能更早'),
                    ('費用', '0 韓元。官方表單在 <b>e-arrivalcard.go.kr</b> 免費'),
                    ('有效', '送出後72小時'),
                    ('不用填', '持有效 K-ETA 者、外國人登錄者'),
                    ('不是簽證', 'K-ETA 是登機前的許可，這張是入境申報'),
                ],
                'warn': '有長得像官方的網站，把同一份免費表單賣 US$30～50。網址不是 '
                        'e-arrivalcard.go.kr 或 immigration.go.kr 就關掉。',
                'link': ('https://www.e-arrivalcard.go.kr', '開啟官方表單 ↗'),
            },
            {
                'n': '2', 'h': 'K-ETA，30 秒判斷',
                'body': [
                    '22 個國家・地區不用申請：日本、台灣、香港、澳門、新加坡、美國、加拿大、英國，'
                    '以及大部分歐盟國家。臨時免除已延長到 <b>2027 年 12 月 31 日</b>'
                    '（法務部，2026 年 11 月 23 日）。',
                    '護照不在名單上的話，在 <b>k-eta.go.kr</b> 申請要 ₩10,300、效期三年，'
                    '最晚登機前 72 小時送出。中國大陸、印度、菲律賓要辦簽證，不能用 K-ETA。',
                ],
                'link': ('/tools/arrival-checklist/?lang=tw', '用你的護照查一次（免費・2 分鐘）↗'),
            },
            {
                'n': '3', 'h': '網路先買好',
                'body': [
                    'eSIM 在出發前買好，在家用 Wi-Fi 先裝：掃 QR 碼本身就需要連線。',
                    '純流量 eSIM 沒有韓國門號（010），候位或叫車時可能派不上用場。有些餐廳候位系統和叫車 App 會要號碼，'
                    '如果要排隊吃飯或叫車，多一點錢選有號碼的方案比較省事。',
                    '機場櫃檯也買得到，但早上 7 點的隊伍是真的。早班機抵達的話，在家先辦好就是排隊和上車的差別。',
                ],
            },
            {
                'n': '4', 'h': '機場到市區',
                'rows': [
                    ('AREX 直達', '仁川 T1 → 首爾站 43 分・₩13,000・不停站'),
                    ('AREX 普通車', '₩4,750（T2 出發 ₩5,350）・59 分・不對號'),
                    ('末班車', '直達 22:48、普通車 23:38；之後只剩深夜巴士或計程車'),
                    ('卡片提醒', '氣候同行卡不能在仁川 T1・T2 上車'),
                ],
                'link': ('/tools/subway-cost-calc/?lang=tw', '機場到飯店的時間與票價 ↗'),
            },
            {
                'n': '5', 'h': 'Google 地圖在韓國不給路線',
                'body': [
                    'Google 地圖在韓國沒有步行和開車導航：看得到地點，卻沒有可以跟著走的路線。'
                    '<b>Naver Map</b> 和 <b>KakaoMap</b> 有。',
                    '用<b>韓文店名</b>搜尋，不是英文名。招牌、地鐵出口和地圖上是同一個詞。從地點卡'
                    '複製韓文名，最後 300 公尺就不用猜。',
                ],
                'link': ('/hub/nearby/?lang=tw', '每個區域 1 處・免費 109 處地圖（附韓文名）↗'),
            },
        ],
        'cal': {
            't': '日曆放兩個提醒，不用 email',
            'sub': '選落地那天。<b>D-3</b>（入境卡開放）和 <b>D-0 早上</b>（落地前要確認的事）'
                   '兩個提醒會進來，各自帶著這頁的網址。',
            'label': '抵達韓國的日期',
            'button': '產生日曆檔・2 個提醒',
            'note': '在瀏覽器裡產生。日期不會傳給我們或任何人。',
            'ok': '已存檔。打開下載的檔案，兩個提醒就會進到你的日曆。',
            'nodate': '先選抵達日期。',
            'fail': '這個瀏覽器擋下了下載，請用 Safari 或 Chrome 開啟。',
            'd3title': '電子入境卡開放了 — 距韓國 3 天',
            'd3desc': '今天起可以填免費的電子入境卡：e-arrivalcard.go.kr。送出後 72 小時有效，'
                      '所以請在這個提醒之後再送。持有效 K-ETA 與外國人登錄者不用填。',
            'd0title': '今天抵達韓國 — 開通網路之前',
            'd0desc': '先準備好：韓文的住宿地址、進市區的方式（AREX 或巴士）、你選的交通卡，'
                      '今晚要吃外食就帶上點餐卡。',
            'calname': '韓國旅行 — 入境卡與落地',
        },
        'faq': [
            ('已經有 K-ETA 還需要電子入境卡嗎？',
             '不用。有效的 K-ETA 或外國人登錄就取代它，沒有東西要填。'),
            ('可以在機場再寫嗎？',
             '機上和機場都有紙本，但那正是線上表單要幫你避開的隊伍。出發前 3 天在家填好，'
             '把確認畫面留著。目前入口網站在維護（至 2027 年 1 月 25 日），紙本卡是唯一的方式；'
             '詳見本頁最上方的說明。'),
            ('和飛機上發的入境卡是同一張嗎？',
             '是同一份申報，只是改成落地前送出，不會被要求寫兩次。'),
            ('我的班機 23:50 落地，算哪一天？',
             '以韓國時間的抵達日計算。在那天結束的 3 天內送出，送出後 72 小時都有效。'),
        ],
        'foot': 'Korea Travel Bible · 獨立頁面，不是旅行社也不是訂位平台。數字於 {stamp} 在營運方與'
                '法務部頁面核對。規定會隨公告變動，最終以 immigration.go.kr 與 '
                'e-arrivalcard.go.kr 為準。本頁沒有廣告；Google Analytics 4 匿名統計瀏覽次數，'
                '日曆欄輸入的日期不會離開你的手機。',
        'nav': [('/tw/', '韓國自由行指南'), ('/tools/', '免費工具一覽'),
                ('/free/', '免費 109 處地圖'), ('/hub/nearby/?lang=tw', '附近的 109 處')],
        'tools_link': ('/tools/arrival-checklist/?lang=tw', '可以操作的入境檢查清單 ↗'),
    },
    # ------------------------------------------------------------------ 简体中文
    {
        'path': 'cn/arrival/index.html',
        'lang': 'zh-Hans',
        'lang_attr': 'zh-CN',
        'canon': CN_HOST + '/arrival/',
        'locale': 'zh_CN',
        'title': '韩国电子入境卡 e-Arrival 2026｜入境前72小时填・免费免打印（首尔攻略）',
        'desc': '电子入境卡在落地前3天开放、免费、提交后72小时有效。K-ETA、eSIM、AREX，还有在韩国'
                '真能用的地图 — 以及把这页放进手机主屏幕的按钮。',
        'kicker': 'Korea Travel Bible · 落地前72小时',
        'h1': '距离落地韩国还有 3 天，先把这 5 件事做完。',
        'sub': '下面每个数字都在官方页面核对过，日期是 {stamp}。免费、不用注册。',
        'install': {
            't': '出发前，把这页添加到主屏幕',
            'sub': '在行李转盘前单手操作时，按一下图标比找浏览器标签页快得多。',
            'note': '不用应用商店、不用账号、不用下载 — 同一页，只是从主屏幕打开。',
            'cta': '添加到主屏幕',
            'steps': ['点 Safari 下方的<b>分享</b>。',
                      '把列表往下滑，选<b>添加到主屏幕</b>。',
                      '点<b>添加</b>，图标就会出现在 App 旁边。'],
            'and': 'Android 的 Chrome 会主动询问安装（或 <b>⋮</b> → <b>添加到主屏幕</b>）。',
            'lead': 'iPhone / iPad 三步',
        },
        'sections': [
            {
                'n': '1', 'h': '电子入境卡 — 唯一真正的期限',
                'rows': [
                    ('开放', '落地前3天起（韩国时间），不能更早'),
                    ('费用', '0 韩元。官方表单在 <b>e-arrivalcard.go.kr</b> 免费'),
                    ('有效', '提交后72小时'),
                    ('不用填', '持有效 K-ETA 者、外国人登录者'),
                    ('不是签证', 'K-ETA 是登机前的许可，这张是入境申报'),
                ],
                'warn': '有些长得像官方的网站，把同一份免费表单卖 US$30～50。网址不是 '
                        'e-arrivalcard.go.kr 或 immigration.go.kr 就关掉。',
                'link': ('https://www.e-arrivalcard.go.kr', '打开官方表单 ↗'),
            },
            {
                'n': '2', 'h': 'K-ETA，30 秒判断',
                'body': [
                    '22 个国家和地区不用申请：日本、台湾、香港、澳门、新加坡、美国、加拿大、英国，'
                    '以及大部分欧盟国家。临时免除已延长到 <b>2027 年 12 月 31 日</b>'
                    '（法务部，2026 年 11 月 23 日）。',
                    '<b>中国大陆护照不在名单里</b>，需要办韩国签证，不能用 K-ETA。其他名单外的护照在 '
                    '<b>k-eta.go.kr</b> 申请要 ₩10,300、有效期三年，最晚登机前 72 小时提交。',
                    '<b>例外（2027-01-02 核对）：</b>团体（3 人以上・指定旅行社・最长 15 天，'
                    '延长至 2027-12-31）与济州直航（含个人・30 天，须直飞济州・经仁川或金海'
                    '转机不算・仅限济州岛内）另有免签条件 — <a href="/cn/arrive/jeju/">'
                    '3 条判定与官方出处</a>。最终判断请以旅行社或韩国使领馆为准。',
                ],
                'link': ('/tools/arrival-checklist/?lang=cn', '用你的护照查一次（免费・2 分钟）↗'),
            },
            {
                'n': '3', 'h': '网络先买好',
                'body': [
                    'eSIM 在出发前买好，在家用 Wi-Fi 先装：扫二维码本身就需要联网。',
                    '纯流量套餐没有韩国电话号码（010）。有些餐厅排号和打车 App 会要号码，如果要排队'
                    '吃饭或叫车，多花一点选带号码的套餐更省事。',
                    '机场柜台也买得到，但早上 7 点的队伍是真的。早班机抵达的话，在家先办好就是排队和上车的差别。',
                ],
            },
            {
                'n': '4', 'h': '机场到市区',
                'rows': [
                    ('AREX 直达', '仁川 T1 → 首尔站 43 分・₩13,000・不停站'),
                    ('AREX 普通车', '₩4,750（T2 出发 ₩5,350）・59 分・不对号'),
                    ('末班车', '直达 22:48、普通车 23:38；之后只剩深夜巴士或出租车'),
                    ('卡片提醒', '气候同行卡不能在仁川 T1・T2 上车'),
                ],
                'link': ('/tools/subway-cost-calc/?lang=cn', '机场到酒店的时间和票价 ↗'),
            },
            {
                'n': '5', 'h': 'Google 地图在韩国不给路线',
                'body': [
                    'Google 地图在韩国没有步行和驾车导航：看得到地点，却没有能跟着走的路线。'
                    '<b>Naver Map</b> 和 <b>KakaoMap</b> 有。',
                    '用<b>韩文店名</b>搜索，不是英文名。招牌、地铁出口和地图上是同一个词。从地点卡'
                    '复制韩文名，最后 300 米就不用猜。',
                ],
                'link': ('/hub/nearby/cn/', '免费 7 处（第一天路线，附韩文名）↗'),
            },
        ],
        'cal': {
            't': '日历放两个提醒，不用邮件',
            'sub': '选落地那天。<b>D-3</b>（入境卡开放）和 <b>D-0 早上</b>（落地前要确认的事）'
                   '两个提醒会进来，各自带着这页的网址。',
            'label': '抵达韩国的日期',
            'button': '生成日历文件・2 个提醒',
            'note': '在浏览器里生成，日期不会传给我们或任何人。',
            'ok': '已保存。打开下载的文件，两个提醒就进到你的日历。',
            'nodate': '先选抵达日期。',
            'fail': '这个浏览器拦下了下载，请用 Safari 或 Chrome 打开。',
            'd3title': '电子入境卡开放了 — 距韩国 3 天',
            'd3desc': '今天起可以填免费的电子入境卡：e-arrivalcard.go.kr。提交后 72 小时有效，'
                      '所以请在这个提醒之后再提交。持有效 K-ETA 和外国人登录者不用填。',
            'd0title': '今天抵达韩国 — 开网络之前',
            'd0desc': '先准备好：韩文的住宿地址、进市区的方式（AREX 或巴士）、你选的交通卡，'
                      '今晚要在外面吃就带上点餐卡。',
            'calname': '韩国旅行 — 入境卡与落地',
        },
        'faq': [
            ('已经有 K-ETA 还需要电子入境卡吗？',
             '不用。有效的 K-ETA 或外国人登录就取代它，没有东西要填。'),
            ('可以在机场再写吗？',
             '机上和机场都有纸质表格，但那正是线上表单要帮你避开的队伍。出发前 3 天在家填好，'
             '把确认页面留着。目前网站在维护（至 2027 年 1 月 25 日），纸质卡是唯一方式；'
             '详见本页最上方的说明。'),
            ('和飞机上发的入境卡是同一张吗？',
             '是同一份申报，只是改成落地前提交，不会被要求写两次。'),
            ('我的航班 23:50 落地，算哪一天？',
             '按韩国时间的到达日计算。在那天结束的 3 天内提交，提交后 72 小时都有效。'),
        ],
        'foot': 'Korea Travel Bible · 独立页面，不是旅行社也不是订票平台。数字于 {stamp} 在运营方与'
                '法务部页面核对。规定会随公告变化，最终以 immigration.go.kr 和 '
                'e-arrivalcard.go.kr 为准。本页没有广告；Google Analytics 4 匿名统计浏览，'
                '日历栏输入的日期不会离开你的手机。',
        'nav': [('/cn/', '韩国自由行攻略'), ('/tools/', '免费工具一览'),
                ('/free/', '免费 7 处地图'), ('/hub/nearby/cn/', '附近的 109 处')],
        'tools_link': ('/tools/arrival-checklist/?lang=cn', '可以操作的入境检查清单 ↗'),
    },
    # ------------------------------------------------------------------ Español
    {
        'path': 'es/arrival/index.html',
        'lang': 'es',
        'lang_attr': 'es',
        'canon': BASE + '/es/arrival/',
        'locale': 'es_ES',
        'title': 'Tarjeta de llegada a Corea 2026: gratis, 3 días antes',
        'desc': 'La tarjeta de llegada electrónica se abre 3 días antes de aterrizar, es gratis y vale '
                '72 horas. K-ETA, eSIM, AREX y el mapa que sí funciona en Corea.',
        'kicker': 'Korea Travel Bible · 72 horas antes de aterrizar',
        'h1': '¿Aterrizas en Corea en 3 días? Haz estas cinco cosas.',
        'sub': 'Cada dato está leído en la página oficial y fechado el {stamp}. Gratis, sin cuenta.',
        'install': {
            't': 'Antes de volar, deja esta página en tu pantalla de inicio',
            'sub': 'En la cinta de equipajes, un toque en un icono gana a buscar una pestaña con una mano.',
            'note': 'Sin tienda de apps, sin cuenta y sin descarga: la misma página, abierta desde el icono.',
            'cta': 'Añadir a inicio',
            'steps': ['Toca <b>Compartir</b> en la barra de abajo de Safari.',
                      'Baja por la lista y toca <b>Añadir a inicio</b>.',
                      'Toca <b>Añadir</b>: el icono queda junto a tus apps.'],
            'and': 'En Android, Chrome ofrece instalarla (o <b>⋮</b> → <b>Añadir a pantalla de inicio</b>).',
            'lead': 'iPhone / iPad, tres toques',
        },
        'sections': [
            {
                'n': '1', 'h': 'La tarjeta de llegada — el único plazo real',
                'rows': [
                    ('Se abre', '3 días antes de aterrizar, hora coreana; nunca antes'),
                    ('Cuesta', 'nada. El formulario oficial es gratis en <b>e-arrivalcard.go.kr</b>'),
                    ('Vale', '72 horas desde que lo envías'),
                    ('Quién no la hace', 'quien tiene K-ETA vigente y los residentes registrados'),
                    ('No es el visado', 'la K-ETA es permiso para embarcar; esto es la declaración de llegada'),
                ],
                'warn': 'Hay webs clonadas que cobran US$30–50 por el mismo formulario gratuito. Si la '
                        'dirección no es e-arrivalcard.go.kr o immigration.go.kr, ciérrala.',
                'link': ('https://www.e-arrivalcard.go.kr', 'Abrir el formulario oficial ↗'),
            },
            {
                'n': '2', 'h': 'K-ETA en treinta segundos',
                'body': [
                    '22 países y regiones no la necesitan: Japón, Taiwán, Hong Kong, Macao, Singapur, '
                    'Estados Unidos, Canadá, Reino Unido y casi toda la UE están en la lista. La exención '
                    'temporal llega ahora al <b>31 de diciembre de 2027</b> (Ministerio de Justicia, '
                    '23 de noviembre de 2026).',
                    'Si tu pasaporte no está en la lista, la K-ETA cuesta ₩10.300 en <b>k-eta.go.kr</b> y '
                    'dura tres años: pídela al menos 72 horas antes de embarcar. China continental, India y '
                    'Filipinas necesitan visado y no pueden usar la K-ETA.',
                ],
                'link': ('/tools/arrival-checklist/?lang=es', 'Comprueba tu pasaporte — gratis, dos minutos ↗'),
            },
            {
                'n': '3', 'h': 'Datos antes de aterrizar',
                'body': [
                    'Compra la eSIM antes de volar e instálala en casa, con wifi: el código QR necesita '
                    'conexión para leerse.',
                    'Un plan solo de datos no trae número coreano. Algunas listas de espera de restaurantes '
                    'y apps de taxi lo piden, así que si vas a reservar mesa o pedir coche, un plan con '
                    'número 010 merece la diferencia.',
                    'En el aeropuerto también se compra, pero la cola de las 07:00 es real. Si aterrizas '
                    'temprano, haberlo hecho en casa es la diferencia entre una cola y un tren.',
                ],
            },
            {
                'n': '4', 'h': 'Del aeropuerto a la ciudad',
                'rows': [
                    ('AREX exprés', 'Incheon T1 → Seúl, 43 minutos, ₩13.000, sin paradas'),
                    ('AREX paradas', '₩4.750 (₩5.350 desde T2), 59 minutos, sin asiento asignado'),
                    ('Últimos trenes', 'exprés 22:48, paradas 23:38; después, bus nocturno o taxi'),
                    ('Ojo con la tarjeta', 'la Climate Card no sirve para subir en Incheon T1 ni T2'),
                ],
                'link': ('/tools/subway-cost-calc/?lang=es', 'Del aeropuerto a tu hotel: tiempo y tarifa ↗'),
            },
            {
                'n': '5', 'h': 'Google Maps no da rutas aquí',
                'body': [
                    'Google Maps no tiene indicaciones a pie ni en coche en Corea: te muestra el sitio y '
                    'no te da un camino que seguir. <b>Naver Map</b> y <b>KakaoMap</b> sí.',
                    'Busca por el <b>nombre en coreano</b>, no por el inglés: el rótulo, la salida del metro '
                    'y el mapa usan la misma palabra. Cópialo de la tarjeta del sitio y los últimos 300 '
                    'metros dejan de ser una apuesta.',
                ],
                'link': ('/hub/nearby/?lang=es', '18 sitios gratis, uno por zona, con el nombre en coreano ↗'),
            },
        ],
        'cal': {
            't': 'Dos recordatorios en tu calendario, sin correo',
            'sub': 'Elige el día en que aterrizas. El archivo trae <b>D-3</b> (se abre la tarjeta de '
                   'llegada) y <b>la mañana del D-0</b> (qué revisar antes de aterrizar), cada uno con '
                   'la dirección de esta página.',
            'label': 'Tu fecha de llegada a Corea',
            'button': 'Crear el archivo .ics · 2 recordatorios',
            'note': 'Se genera en tu navegador. La fecha no se envía a nadie.',
            'ok': 'Guardado. Abre el archivo descargado y los dos recordatorios entran en tu calendario.',
            'nodate': 'Elige primero tu fecha de llegada.',
            'fail': 'Este navegador bloqueó la descarga; prueba en Safari o Chrome.',
            'd3title': 'Se abre la tarjeta de llegada — faltan 3 días para Corea',
            'd3desc': 'Desde hoy puedes enviar la tarjeta de llegada gratuita: e-arrivalcard.go.kr. '
                      'Vale 72 horas desde el envío, así que hazlo después de este aviso. Quien tiene '
                      'K-ETA vigente y los residentes no la necesitan.',
            'd0title': 'Hoy aterrizas en Corea — antes de encender los datos',
            'd0desc': 'Ten a mano: la dirección del alojamiento en coreano, cómo entras a la ciudad '
                      '(AREX o bus), la tarjeta de transporte que elegiste y la tarjeta de pedido si '
                      'cenas fuera.',
            'calname': 'Viaje a Corea — tarjeta de llegada y aterrizaje',
        },
        'faq': [
            ('¿Necesito la tarjeta de llegada si ya tengo la K-ETA?',
             'No. La K-ETA vigente, o el registro de residencia, la sustituye: no hay nada que enviar.'),
            ('¿Puedo rellenarla en el aeropuerto?',
             'Hay formularios en papel en el avión y en el aeropuerto, pero la cola es justo lo que evita '
             'el formulario online. Hazlo en casa, tres días antes, y guarda la confirmación. Ahora el '
             'portal está en mantenimiento (hasta el 25 de enero de 2027), así que la tarjeta en papel es '
             'la única vía; el aviso del principio de esta página lo explica.'),
            ('¿Es la misma tarjeta que reparten en el avión?',
             'Es la misma declaración, enviada antes de aterrizar en lugar de en cabina: no se rellena dos veces.'),
            ('Mi vuelo aterriza a las 23:50. ¿Qué día cuenta?',
             'La fecha de llegada en hora coreana. Envíala dentro de los tres días que terminan ese día; '
             'luego vale 72 horas.'),
        ],
        'foot': 'Korea Travel Bible · página independiente, sin agencia ni servicio de reservas. Los datos '
                'se comprobaron en las páginas del operador y del Ministerio de Justicia el {stamp}. Las '
                'normas cambian por anuncio oficial: immigration.go.kr y e-arrivalcard.go.kr tienen la '
                'última palabra. Esta página no lleva anuncios; Google Analytics 4 cuenta las visitas de '
                'forma anónima y la fecha que escribes en el calendario no sale de tu teléfono.',
        'nav': [('/es/', 'La guía de Corea en español'), ('/tools/', 'Todas las herramientas gratis'),
                ('/free/', 'Mapa gratis de 7 sitios'), ('/hub/nearby/?lang=es', 'Cerca: 109 sitios')],
        'tools_link': ('/tools/arrival-checklist/?lang=es', 'La lista de llegada interactiva ↗'),
    },
]

HEAD = '''<!DOCTYPE html>
<html lang="{lang_attr}">
<head>
<meta charset="utf-8">
<!-- Google tag (gtag.js) — GA4 stream "Korea Travel Bible (koreatravelbible.com)" -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-LZJCQWM2YS"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  if (!/[?&]qa=1(?:&|$)/.test(location.search)) gtag('config', 'G-LZJCQWM2YS');
</script>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#fcfaf7">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{root}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{root}icons/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="{root}icons/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="{root}icons/apple-touch-icon.png">
<link rel="manifest" href="{manifest}">
<link rel="canonical" href="{canon}">
{hreflang}
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="article">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="{locale}">
<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-{og_lang}-1200x630.png">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">
{jsonld}
</script>
<link rel="stylesheet" href="{root}assets/ktb-install.css?v={VER}">
<style>
:root{{--ink:#2b2620;--ink2:#5c5348;--line:#ece3d7;--bg:#fcfaf7;--card:#fff;
--brand:#3f6b55;--brand2:#4f8167;--amber:#8a5a12;--amberbg:#fdf6e6;--hot:#b8421b;--hotbg:#fdf0ea}}
*{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:var(--bg);color:var(--ink);font-size:16px;line-height:1.62;
font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Hiragino Sans","Hiragino Kaku Gothic ProN","PingFang TC","PingFang SC","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased}}
img{{max-width:100%;height:auto}}
a{{color:#14563a}}
.wrap{{max-width:620px;margin:0 auto;padding:0 14px}}
header{{background:linear-gradient(168deg,#fdf9f3 0%,#faf1e5 58%,#f6e9d8 100%);border-bottom:1px solid #f0e4d3;padding:16px 0 15px}}
.brandrow>a{{flex:0 0 auto;display:block}}
.brandrow{{display:flex;align-items:center;gap:8px;margin:0 0 6px}}
.brandrow img{{flex:0 0 auto;width:54px;height:54px;border-radius:50%;background:#fcfaf7;border:1px solid #eadbc7}}
.kicker{{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#a9512c;font-weight:800}}
h1{{font-size:23px;line-height:1.3;margin:6px 0 7px;letter-spacing:-.01em}}
header p{{margin:0;font-size:13.5px;color:var(--ink2)}}
main{{padding:14px 0 30px}}
.eacbox{{background:#fdf3e8;border:1.5px solid #f0c9a8;border-radius:16px;padding:12px 13px;margin:0 0 14px}}
.eacbox h2{{display:block;font-size:15px;line-height:1.4;margin:0 0 5px;color:#7a3410}}
.eacbox p{{margin:0;font-size:12.9px;line-height:1.55;color:#6b3c22}}
.installbox{{background:#fff;border:1.5px solid #cfe3d6;border-radius:16px;padding:13px 13px 12px;margin:0 0 16px;
box-shadow:0 1px 2px rgba(43,38,32,.05)}}
.installbox h2{{font-size:16.5px;line-height:1.35;margin:0 0 5px}}
.installbox .isub{{margin:0 0 9px;font-size:13px;color:var(--ink2)}}
.installbox .inote{{margin:8px 0 0;font-size:11.6px;line-height:1.5;color:#6b6257}}
#ktb-install-slot{{margin:0 0 9px}}
#ktb-install-slot .ktb-install{{align-items:center;margin:0}}
#ktb-install-slot .ktb-install-b{{font-size:15.5px;padding:12px 22px;border-width:2px;width:100%;justify-content:center}}
.staticsteps{{margin:9px 0 0;padding:0;list-style:none;display:flex;flex-direction:column;gap:5px}}
.staticsteps li{{display:grid;grid-template-columns:19px 20px minmax(0,1fr);gap:7px;align-items:start;
font-size:12.7px;line-height:1.45;color:#3d362e;padding:6px 8px;border:1px solid #eee2d2;border-radius:9px;background:#fffdfa}}
.staticsteps .sn{{display:inline-flex;align-items:center;justify-content:center;width:19px;height:19px;border-radius:50%;
background:var(--brand);color:#fff;font-size:11px;font-weight:800;line-height:1}}
.staticsteps .si{{text-align:center;font-size:14px;line-height:1.3}}
.steplead{{margin:9px 0 4px;font-size:11px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#8a5a12}}
.andr{{margin:7px 0 0;font-size:12.2px;line-height:1.45;color:#4a4137}}
section{{margin:0 0 16px}}
h2{{font-size:17px;line-height:1.35;margin:0 0 8px;display:flex;gap:8px;align-items:baseline}}
h2 .n{{flex:0 0 auto;display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;border-radius:50%;
background:var(--brand);color:#fff;font-size:12px;font-weight:800}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 13px}}
.rows{{margin:0;padding:0}}
.row{{display:grid;grid-template-columns:5.6em minmax(0,1fr);gap:8px;padding:7px 0;border-bottom:1px dotted #eadfd0;font-size:13.6px;line-height:1.5}}
.row:last-child{{border-bottom:0}}
.row dt{{margin:0;font-weight:800;color:#6b4a2a;font-size:12.4px;letter-spacing:.01em}}
.row dd{{margin:0}}
p{{margin:0 0 8px}}
p:last-child{{margin-bottom:0}}
.warn{{margin:9px 0 0;padding:9px 11px;border:1px solid #f0d6bd;border-left:4px solid var(--hot);border-radius:10px;
background:var(--hotbg);font-size:12.8px;line-height:1.5;font-weight:600;color:#7d3413}}
.cta{{display:inline-flex;align-items:center;gap:6px;margin:10px 0 0;padding:9px 13px;border-radius:999px;
background:#eef4ec;border:1px solid #cfe3d6;color:#14563a;font-size:13px;font-weight:800;text-decoration:none}}
.cta:active{{background:#e2eee5}}
.icsbox{{background:#fff;border:1.5px solid #cfe3d6;border-radius:16px;padding:13px}}
.icsbox h2{{margin-bottom:6px}}
.icsbox .sub{{font-size:13px;color:var(--ink2);margin:0 0 10px}}
label.fl{{display:block;font-size:12px;font-weight:800;color:var(--ink2);margin:0 0 4px;letter-spacing:.02em}}
input[type=date]{{width:100%;font:inherit;font-size:16px;padding:11px 11px;border:1px solid #dccfbb;border-radius:11px;background:#fff;color:var(--ink)}}
button.ics{{width:100%;margin:9px 0 0;padding:13px 14px;border:0;border-radius:12px;background:var(--brand);color:#fff;
font:800 15px/1.2 inherit;cursor:pointer;-webkit-tap-highlight-color:transparent}}
button.ics:active{{background:#33594a}}
.ics-note{{margin:8px 0 0;font-size:11.6px;line-height:1.5;color:#6b6257}}
.ics-st{{margin:9px 0 0;font-size:13px;font-weight:700;line-height:1.45}}
.ics-ok{{color:#14563a}}
.ics-bad{{color:#a3331a}}
details{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:0 0 7px}}
details summary{{font-size:13.6px;font-weight:800;cursor:pointer;list-style:none}}
details summary::-webkit-details-marker{{display:none}}
details summary::after{{content:"＋";float:right;color:#8a5a12;font-weight:800}}
details[open] summary::after{{content:"−"}}
details p{{margin:7px 0 0;font-size:13.2px;color:#4a4137;line-height:1.55}}
.more{{margin:16px 0 0;display:flex;flex-wrap:wrap;gap:7px}}
.more a{{font-size:12.6px;font-weight:700;padding:7px 11px;border:1px solid #e2d5c2;border-radius:999px;
background:#fffdfa;text-decoration:none;color:#3f3a33}}
footer{{margin:22px 0 0;padding:14px 0 30px;border-top:1px solid var(--line);font-size:11.8px;line-height:1.6;color:#6b6257}}
footer nav{{display:flex;flex-wrap:wrap;gap:4px 12px;margin:0 0 7px;font-weight:700;font-size:12px}}
footer nav a{{color:#3f3a33}}
.stamp{{display:inline-block;margin:0 0 7px;padding:3px 8px;border-radius:999px;background:#eef4ec;color:#14563a;
font-size:11px;font-weight:800}}
@media(max-width:400px){{
  h1{{font-size:21px}}
  .row{{grid-template-columns:5.2em minmax(0,1fr);font-size:13.2px}}
}}
</style>
</head>
'''


# ---------------------------------------------------------------- 2026-12-16
# The e-Arrival Card portal went down for maintenance on 14 December (21:30) and
# reopens on 25 January 2027 (extended from 6 January, re-read 2027-01-01). These pages exist for the three days before landing,
# so the one screen a reader opens then must say the online form is closed — the
# CTA on the page points at e-arrivalcard.go.kr and will not open until then.
# The banner is written per page language, sits above the install box, and the
# .ics D-3 reminder carries the same clause. No causal link to the K-ETA portal
# breach of 14 December is drawn. Delete EAC_BANNER and the render block when the
# portal is back.
EAC_BANNER = {
    'en': ('The e-Arrival Card is offline to 25 January 2027',
           'The official portal (e-arrivalcard.go.kr) closed for maintenance at 21:30 on 14 '
           'December 2026 (Korea time; the schedule may change) and reopens on 25 January 2027, so the button below that opens the '
           'official form will not work until then. If you land before 25 January, fill in the '
           'paper arrival card on the plane or at the airport: bring a pen, your address in '
           'Korean or English, and a phone number. A valid K-ETA or a Korean residence card '
           'needs neither form. The K-ETA itself and the exemption to 31 December 2027 are '
           'unchanged.'),
    'ja': ('電子入国申告は2027年1月25日まで停止中',
           '公式ポータル（e-arrivalcard.go.kr）が2026年12月14日21:30（韓国時間）からメンテナンスで閉じています（時間は状況により変動することがあります）。2027年1月25日に再開します。'
           'そのため下の「公式フォームを開く」はそれまで開きません。1月25日より前に到着する人は、機内か空港で紙の'
           '入国申告書を記入します。持って行くのはペン、滞在先の住所（韓国語または英語）、電話番号。有効な K-ETA か'
           '韓国の居留カードがあればどちらの書式も不要です。K-ETA 制度と2027年12月31日までの一時免除は変わっていません。'),
    'zh-Hant': ('電子入境卡暫停至 2027 年 1 月 25 日',
                '官方入口網站（e-arrivalcard.go.kr）自 2026 年 12 月 14 日 21:30 起系統維護（韓國時間，時間可能變動），2027 年 1 月 25 日重新開放，'
                '所以下方「開啟官方表格」的按鈕在那之前不會打開。1 月 25 日前落地的人，請在飛機上或機場填寫紙本入境申報表：'
                '帶一支筆、住宿地址（韓文或英文）、電話號碼。持有效 K-ETA 或韓國居留卡的人兩種表格都不需要。'
                'K-ETA 制度與到 2027 年 12 月 31 日的臨時豁免沒有變化。'),
    'zh-Hans': ('电子入境卡暂停至 2027 年 1 月 25 日',
                '官方网站（e-arrivalcard.go.kr）自 2026 年 12 月 14 日 21:30 起系统维护（韩国时间，时间可能变动），2027 年 1 月 25 日重新开放，'
                '所以下方“打开官方表格”的按钮在那之前不会打开。1 月 25 日前落地的人，请在飞机上或机场填写纸本入境申报表：'
                '带一支笔、住宿地址（韩文或英文）、电话号码。持有效 K-ETA 或韩国居留卡的人两种表格都不需要。'
                'K-ETA 制度与到 2027 年 12 月 31 日的临时豁免没有变化。'),
    'es': ('La tarjeta de llegada está fuera de servicio hasta el 25 de enero de 2027',
           'El portal oficial (e-arrivalcard.go.kr) cerró por mantenimiento a las 21:30 del 14 de diciembre de 2026 (hora de Corea; el horario puede variar) y '
           'reabre el 25 de enero de 2027, así que el botón de abajo que abre el formulario oficial no funcionará hasta '
           'entonces. Si aterrizas antes del 25 de enero, rellena la tarjeta en papel en el avión o en el aeropuerto: '
           'bolígrafo, dirección en coreano o inglés y un teléfono. Una K-ETA válida o una tarjeta de residencia eximen '
           'de ambos formularios. La K-ETA y la exención hasta el 31 de diciembre de 2027 no cambian.'),
}

EAC_ICS = {
    'en': ' While the portal is under maintenance (14 December 2026 – 25 January 2027) the paper card is used instead.',
    'ja': ' ポータルのメンテナンス期間（2026年12月14日〜2027年1月25日）は紙のカードになります。',
    'zh-Hant': ' 入口網站維護期間（2026 年 12 月 14 日至 2027 年 1 月 25 日）改填紙本。',
    'zh-Hans': ' 网站维护期间（2026 年 12 月 14 日至 2027 年 1 月 25 日）改填纸本。',
    'es': ' Mientras el portal esté en mantenimiento (14 de diciembre de 2026 – 25 de enero de 2027) se usa la tarjeta en papel.',
}

for _p in PAGES:
    _p['eac'] = EAC_BANNER[_p['lang']]
    _p['cal']['d3desc'] = _p['cal']['d3desc'] + EAC_ICS[_p['lang']]


# All five banners quote the official portal's one maintenance clock
# ('26. 12. 14.(Mon) 21:30 ~ '27. 1. 25.(Mon)); the guard keeps a partial edit of
# one language from shipping, as happened on 19-21 December (P1-ALERTS-EAC-TIME).
EAC_PORTAL_CLOCK = '21:30'


def eac_banner_guard():
    if not EAC_BANNER:
        return []
    problems = []
    for _lang, _pair in EAC_BANNER.items():
        _found = re.findall(r'\d{1,2}:\d{2}', _pair[1])
        if _found != [EAC_PORTAL_CLOCK]:
            problems.append('e-Arrival banner %s quotes %s, not the portal clock %s'
                            % (_lang, ', '.join(_found) or 'no time', EAC_PORTAL_CLOCK))
    return problems

def hreflang_block():
    out = []
    for code, url in HREFLANG:
        out.append('<link rel="alternate" hreflang="%s" href="%s">' % (code, url))
    return '\n'.join(out)


def jsonld(p):
    faq = []
    for q, a in p['faq']:
        faq.append({
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        })
    graph = [
        {
            "@type": "WebPage",
            "name": p['title'].format(stamp=STAMP),
            "url": p['canon'],
            "description": p['desc'],
            "inLanguage": p['lang'],
            "datePublished": "2026-12-25",
            "dateModified": "2026-12-25",
            "isAccessibleForFree": True,
            "publisher": {"@type": "Organization", "name": "Korea Travel Bible"},
            "about": ["e-Arrival Card", "K-ETA", "Incheon Airport Railroad", "Korea travel"],
        },
        {"@type": "FAQPage", "inLanguage": p['lang'], "mainEntity": faq},
    ]
    import json as _json
    return _json.dumps({"@context": "https://schema.org", "@graph": graph},
                       ensure_ascii=False, indent=1)


def render(p):
    depth = p['path'].count('/')
    root = '../' * depth
    body = []

    if p.get('eac'):
        # 2026-12-16: the arrival-card portal is shut, and this page's own CTA
        # points at it. The note comes before anything else on the page.
        body.append('<section class="eacbox">\n  <h2>\u26a0\ufe0f %s</h2>\n  <p>%s</p>\n</section>'
                    % (p['eac'][0], p['eac'][1]))

    ins = p['install']
    steps = ''.join(
        '<li><span class="sn">%d</span><span class="si" aria-hidden="true">%s</span>'
        '<span>%s</span></li>' % (i + 1, icon, txt)
        for i, (icon, txt) in enumerate(zip(['⤴', '⬇', '⊕'], ins['steps'])))
    body.append(
        '<section class="installbox">\n'
        '  <h2>%s</h2>\n'
        '  <p class="isub">%s</p>\n'
        '  <div id="ktb-install-slot" data-force="1" data-label="%s"></div>\n'
        '  <p class="steplead">%s</p>\n'
        '  <ol class="staticsteps">%s</ol>\n'
        '  <p class="andr">%s</p>\n'
        '  <p class="inote">%s</p>\n'
        '</section>' % (ins['t'], ins['sub'], ins['cta'], ins['lead'], steps, ins['and'], ins['note']))

    for s in p['sections']:
        inner = []
        if s.get('rows'):
            inner.append('<dl class="rows">' + ''.join(
                '<div class="row"><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in s['rows']) + '</dl>')
        for para in s.get('body', []):
            inner.append('<p>%s</p>' % para)
        if s.get('warn'):
            inner.append('<p class="warn">%s</p>' % s['warn'])
        if s.get('link'):
            inner.append('<a class="cta" href="%s">%s</a>' % s['link'])
        body.append('<section>\n  <h2><span class="n">%s</span>%s</h2>\n  <div class="card">%s</div>\n</section>'
                    % (s['n'], s['h'], '\n'.join(inner)))

    cal = p['cal']
    body.append(
        '<section class="icsbox" id="calendar">\n'
        '  <h2>%s</h2>\n'
        '  <p class="sub">%s</p>\n'
        '  <form id="ktb-ics" novalidate\n'
        '        data-url="%s"\n'
        '        data-d3title="%s" data-d3desc="%s"\n'
        '        data-d0title="%s" data-d0desc="%s"\n'
        '        data-calname="%s"\n'
        '        data-msg-ok="%s" data-msg-nodate="%s" data-msg-fail="%s">\n'
        '    <label class="fl" for="ktb-ics-date">%s</label>\n'
        '    <input type="date" id="ktb-ics-date" name="date" required inputmode="numeric" autocomplete="off">\n'
        '    <button type="submit" class="ics">%s</button>\n'
        '    <p class="ics-note">%s</p>\n'
        '    <p id="ktb-ics-status" class="ics-st" role="status" aria-live="polite"></p>\n'
        '  </form>\n'
        '</section>' % (
            cal['t'], cal['sub'], p['canon'],
            attr(cal['d3title']), attr(cal['d3desc']),
            attr(cal['d0title']), attr(cal['d0desc']),
            attr(cal['calname']),
            attr(cal['ok']), attr(cal['nodate']), attr(cal['fail']),
            cal['label'], cal['button'], cal['note']))

    faq = '\n'.join('  <details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in p['faq'])
    body.append('<section>\n  <h2>FAQ</h2>\n%s\n</section>' % faq)

    more = ''.join('<a href="%s">%s</a>' % (h, t) for h, t in p['nav'])
    body.append('<div class="more">%s</div>' % more)

    foot = (
        '<footer>\n'
        '  <p class="stamp">%s</p>\n'
        '  <p>%s</p>\n'
        '  <nav aria-label="Site information"><a href="%sprivacy.html">Privacy</a>'
        ' <a href="%sterms.html">Terms</a> <a href="%sabout.html">About</a>'
        ' <a href="%scontact.html">Contact</a> <a href="%stools/arrival-checklist/">%s</a></nav>\n'
        '</footer>' % (
            {'en': 'Checked ' + STAMP, 'ja': STAMP + ' 確認', 'zh-Hant': STAMP + ' 核對',
             'zh-Hans': STAMP + ' 核对', 'es': 'Revisado el ' + STAMP}[p['lang']],
            p['foot'].format(stamp=STAMP), root, root, root, root, root, p['tools_link'][1]))

    html = HEAD.format(VER=VER,
        lang_attr=p['lang_attr'], title=p['title'].format(stamp=STAMP), desc=p['desc'],
        root=root, manifest=('/cn/manifest-cn.json' if p['lang'] == 'zh-Hans' else root + 'manifest.json'),
        canon=p['canon'], hreflang=hreflang_block(), locale=p['locale'], og_lang={'zh-Hans':'cn','zh-Hant':'tw'}.get(p['lang'], p['lang'][:2]),
        jsonld=jsonld(p))
    html += '<body>\n<header><div class="wrap">\n'
    html += '  <div class="brandrow"><a href="/" aria-label="Korea Travel Bible"><img src="%sassets/seori-logo.png" alt="" width="54" height="54" decoding="async"></a>' % root
    html += '<div class="kicker">%s</div></div>\n' % p['kicker']
    html += '  <h1>%s</h1>\n  <p>%s</p>\n</div></header>\n' % (p['h1'], p['sub'].format(stamp=STAMP))
    html += '<main class="wrap">\n' + '\n'.join(body) + '\n</main>\n'
    html += ('<script src="%sassets/ktb-install.js?v=' + VER + '" defer></script>\n'
             '<script src="%sassets/ktb-ics.js?v=' + VER + '" defer></script>\n'
             '<script src="%sassets/ktb-track.js?v=' + VER + '" defer></script>\n'
             '</body>\n</html>\n') % (root, root, root)
    return clean_lang_links(html, p['lang'])


def clean_lang_links(html, lang):
    """Write the links the way the live site wants them (2026-12-15 P0-1, 2026-12-16).

    A ?lang= address is disallowed by robots.txt. A page with one address per
    language gets that address; a single-address tool is linked clean and the
    language rides on data-lang, which /assets/ktb-lang-link.js remembers on the
    tap. The Chinese edition stays script-free, so there the link is just clean.
    scripts/strip_lang_links.py owns this rule; the build imports it so the two
    stop overwriting each other on the next run.
    """
    script_free = (lang == 'zh-Hans')
    gained = [0]

    def fix(match):
        tag = match.group(0)
        hm = strip_lang_links.HREF.search(tag)
        if not hm or 'lang=' not in hm.group(2):
            return tag
        new, label = strip_lang_links.rewrite(hm.group(2))
        if new is None:
            return tag
        tag = tag[:hm.start(2)] + new + tag[hm.end(2):]
        if label and not script_free and 'data-lang=' not in tag:
            tag = tag.replace('href="', 'data-lang="%s" href="' % label, 1)
            gained[0] += 1
        return tag

    out = strip_lang_links.A_TAG.sub(fix, html)
    if gained[0] and 'ktb-lang-link.js' not in out:
        out = out.replace('</body>', strip_lang_links.SCRIPT_TAG + '\n</body>', 1)
    return out


def attr(s):
    """Attribute-safe: quotes and angle brackets, no raw newlines."""
    return (s.replace('&', '&amp;').replace('"', '&quot;')
             .replace('<', '&lt;').replace('>', '&gt;'))


HANGUL = re.compile('[\uac00-\ud7a3\u1100-\u11ff\u3130-\u318f]')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    bad = 0
    eac_problems = eac_banner_guard()
    for msg in eac_problems:
        print('FAIL ' + msg)
        bad += 1
    if bad and not a.check:
        print('FAIL nothing written: the five e-Arrival banners must quote the portal clock (%s)' % EAC_PORTAL_CLOCK)
        return 1
    for p in PAGES:
        html = render(p)
        # the rule: a non-Korean page carries no Hangul at all
        hits = HANGUL.findall(html)
        if hits:
            print('%s: %d Hangul characters — %r' % (p['path'], len(hits), ''.join(hits[:12])))
            bad += 1
        if 'ktb-install-slot' not in html or 'id="ktb-ics"' not in html:
            print('%s: template lost the install slot or the calendar form' % p['path'])
            bad += 1
        out = os.path.join(ROOT, p['path'])
        if a.check:
            cur = open(out, encoding='utf-8').read() if os.path.exists(out) else ''
            if cur != html:
                print('%s: on disk differs from the template' % p['path'])
                bad += 1
            else:
                print('%s: ok (%d bytes)' % (p['path'], len(html.encode('utf-8'))))
            continue
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, 'w', encoding='utf-8') as f:
            f.write(html)
        print('wrote %s (%d bytes)' % (p['path'], len(html.encode('utf-8'))))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
