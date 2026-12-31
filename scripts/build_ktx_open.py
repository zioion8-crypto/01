#!/usr/bin/env python3
"""Build the KTX booking-open calculator — EN · TW · CN · JA (1300 · 2026-12-30).

회장님 승인 #148154 (안1 파일럿 GO) + #148177 (설 연휴 배너를 외국인 여객 실용 관점으로)
+ 1307 오후판 안1 (JA 4면 확장, 2026-12-30).

Single source of truth for every rule, date, notice link and time zone:
    hub/data/ktx-open-rules.json
This file carries only the page template and the en / tw / cn / ja dictionaries.

Outputs (all written by this script, never hand-edited):
    tools/ktx-open/index.html      EN address.
    tw/tools/ktx-open/index.html   zh-Hant address, language locked.
    cn/tools/ktx-open/index.html   zh-Hans address, language locked — the whole
                                   page is Simplified Chinese in the served HTML
                                   (title, description, h1, body, banner, buttons,
                                   .ics labels), not an in-place JS swap over the
                                   English file. The ktb-cn worker serves this
                                   file at cn.koreatravelbible.com/tools/ktx-open/.
    ja/tools/ktx-open/index.html   Japanese, language locked — the whole page is
                                   Japanese in the served HTML. Asia/Tokyo is the
                                   first time-zone option (JST = KST, no difference).
    sitemap.xml                    the three <loc> entries + hreflang cluster.

Usage:  python3 scripts/build_ktx_open.py [--check]
        --check  build in memory, list the files that would change, exit 1 if any.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import html as _html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES_PATH = ROOT / "hub" / "data" / "ktx-open-rules.json"

SITE = "https://koreatravelbible.com"
CN = "https://cn.koreatravelbible.com"
EN_URL = SITE + "/tools/ktx-open/"
TW_URL = SITE + "/tw/tools/ktx-open/"
CN_URL = CN + "/tools/ktx-open/"
JA_URL = SITE + "/ja/tools/ktx-open/"

V = "20261230a"          # shared asset cache bust (same as the rest of the site)
LAST_MOD = "2026-12-30"   # the day the page and the rules were written


def _unc(a):
    return (a["from"], a["to"], a["notice"]["urlEn"], a["notice"]["urlKo"])


# --------------------------------------------------------------------------
# Dictionaries — every visible string on the page. Keys are shared by the
# three languages; the builder asserts the key sets are identical.
# --------------------------------------------------------------------------
D = {
    "en": {
        "metaTitle": "KTX ticket open time: 07:00 KST, two months before your date",
        "metaDesc": "Pick your KTX travel date and see when tickets open — 07:00 KST, two months before — in your own time zone, with a .ics calendar alert. Free, no login.",
        "ogTitle": "KTX booking open time calculator — 07:00 KST, two months before",
        "ogDesc": "Pick a date: see the moment KORAIL opens KTX tickets, in your time zone, and add it to your calendar. Free, no login.",
        "siteName": "Korea Travel Bible",
        "kicker": "Korea Travel Bible · free tool",
        "h1": "When do KTX tickets open for your date?",
        "sub": "Pick the day you want to ride. KORAIL opens general tickets at 07:00 KST, two months ahead — here is that moment in your own time zone, plus a calendar reminder.",
        "langAria": "Interface language",
        "skip": "Skip to the calculator",
        "peakKicker": "Seollal peak · Feb 5–9, 2027",
        "peakTitle": "Train tickets sell out fast this week — have a plan B",
        "peakBody": "Korea's Lunar New Year (Seollal) is the busiest train week of the year. KTX seats for Feb 5–9 sell out within minutes, so if your date is in this window, line up a backup now: a domestic flight or an express bus, or ride on Feb 4 or Feb 10 instead.",
        "peakFootTpl": "Seollal sale: general booking {range}, {open}–{close} KST, by line —",
        "peakLocalTpl": "Your time zone ({city}): {start} – {end}",
        "seolRangeTpl": "{a}–{b}, {year}",
        "seolLocalLbl": "Your time zone: ",
        "peakLink": "KORAIL notice (2026-12-30, Korean)",
        "calcH": "Your date",
        "dateLabel": "Travel date",
        "dateHint": "The day you want to ride the train.",
        "tzLabel": "Your time zone",
        "tzHint": "We picked your device's time zone — switch it to the city you'll book from.",
        "tzDevice": "my device",
        "resK": "Booking opens",
        "resKAlready": "Already on sale",
        "resTimeS": "KST · Korea time",
        "resTzK": "In your time zone",
        "resDays": "in {n} days",
        "resToday": "today",
        "resAlreadyP": "Tickets for this date opened on {when} (Korea time). Book on the KORAIL English site or in the KORAIL+ app.",
        "resClamp": "{travel} has no matching day two months earlier — KORAIL opens month-end dates on the last day of that earlier month ({open}).",
        "icsBtn": "Add .ics reminder",
        "icsSub": "Calendar file · alerts 10 minutes before 07:00 KST",
        "shareBtn": "Share this date",
        "copied": "Link copied — send it to your travel buddy",
        "shareTpl": "KTX tickets for {travel} open {open} at 07:00 KST → {url}",
        "shareExcTpl": "KTX tickets for {travel}: {big} → {url}",
        "seolK": "Seollal holiday sale · Feb 5–9, 2027",
        "seolBigTpl": "General sale {range} · {open}–{close} KST",
        "seolBody": "Every train running Feb 5–9, 2027 is sold in KORAIL's Seollal sale, and each line opens on one of three days (below). KORAIL membership is required and station counters do not sell Seollal tickets. A search that shows no trains before your sale day does not mean sold out.",
        "seolPayTpl": "Payment: {from} 00:00 – {to} 24:00 KST (KORAIL+ app or website).",
        "seolLeftoverTpl": "Leftover seats: from {when} KST (app, website and station counters).",
        "seolPriorityTpl": "Priority pre-sale (disabled, senior, pregnant and veteran passengers): {range}, {open}–{close} KST (pregnant passengers online only).",
        "seolLimitTpl": "Up to {n} tickets per person ({m} per booking).",
        "seolNotice": "KORAIL notice (2026-12-30, Korean)",
        "seolContact": "KORAIL customer service 1588-7788 · +82-1599-7777",
        "altH": "Have a plan B for this week",
        "altBody": "Seats on these five days sell out fast. In parallel, check a domestic flight (e.g. Seoul–Busan, Seoul–Jeju) and express buses — they run on their own schedules, not KORAIL's sale calendar. Or ride on Feb 4 or Feb 10: those dates follow the normal two-month rule.",
        "postK": "Booking date postponed · rides from Feb 19, 2027",
        "postBig": "Not open yet — new date to be announced",
        "postBody": "KORAIL announced on 18 Dec 2026 that trains on or after 19 Feb 2027 will not open on the usual two-month date. A new opening date will be announced separately. If a search shows no trains, it is not sold out — the sale has not opened.",
        "postNotice": "KORAIL notice (2026-12-18)",
        "refK": "Usual two-month date — reference only, not confirmed",
        "refNote": "KORAIL's notice above puts the booking opening for trains on or after 19 Feb 2027 on hold. This is the date the normal rule would give — use it to check the notice, not as a sale date.",
        "icsBtnRef": "Add .ics: check the notice on this day",
        "icsSummaryRef": "Check KORAIL notice: KTX booking for {travel} (usual date — not confirmed)",
        "icsDescRef": "KORAIL postponed the booking opening for trains on or after 19 Feb 2027 (notice, 18 Dec 2026). Under the normal rule {travel} would open at 07:00 KST (UTC+9) = {local} in {tz}. Confirm at the notice before booking: {noticeEn}\nBook: {bookEn} {bookKo}\nRule: {ruleEn}",
        "icsAlarmRef": "Check the KORAIL notice for your KTX booking (usual date was 07:00 KST)",
        "pastK": "Past date",
        "pastBody": "That date is already behind us. Pick today or a later date.",
        "faqH": "How the rule works",
        "faq1q": "How far in advance can I book KTX tickets?",
        "faq1a": "KORAIL opens general tickets at 07:00 Korea Standard Time (UTC+9), two calendar months before the travel date. A ticket for April 30 opens on February 28 — the same day two months earlier, or the last day of that month when it is shorter.",
        "faq2q": "What time is 07:00 KST where I live?",
        "faq2a": "Korea is UTC+9 all year, with no daylight saving. 07:00 KST is 06:00 in Taipei, Beijing, Hong Kong and Singapore, 07:00 in Tokyo and 05:00 in Bangkok. In Europe and the Americas it is the evening before: 22:00 in London (winter), 17:00 in New York and 14:00 in Los Angeles. Sydney is 09:00 the same day in summer.",
        "faq3q": "Do Seollal (Lunar New Year) tickets follow the same rule?",
        "faq3a": "No. Every train running from February 5 to February 9, 2027 is sold in KORAIL's Seollal sale: general booking opens 07:00–13:00 KST on January 11 (KTX Honam, Jeolla, Jungang, Gangneung, Jungbunaeryuk lines), January 12 (KTX Gyeongbu, Gyeongjeon, Donghae lines) and January 13 (ITX-Saemaeul, ITX-Maum, ITX-Cheongchun and Mugunghwa-ho, all routes). Pay by January 17; leftover seats go on sale from January 13, 15:00 KST. Trains on or after February 19, 2027 have a postponed opening date (KORAIL notice, 18 December 2026). Trains from February 10 to 18 follow the normal two-month rule.",
        "faq4q": "Is this calculator official?",
        "faq4a": "No. It is a free tool from Korea Travel Bible that applies KORAIL's published rule. Check the KORAIL notice and the booking page before you book — they are the final word.",
        "legal": "Korea Travel Bible · independent page, not affiliated with KORAIL. Times are calculated from KORAIL's published rule and the notices linked below; KORAIL's own page is the final word. No login, no account — everything is computed in your browser and nothing is uploaded.",
        "srcH": "Sources",
        "srcGuide": "KORAIL — Ticketing Guide: “You can buy tickets from 07:00 two months before your desired departure date.”",
        "srcSeol": "KORAIL — 2027 Seollal Holiday Ticket Reservation Notice (2026-12-30, Korean)",
        "srcSeolSched": "KORAIL — 2027 Seollal Ticket Sale Timetable (2026-12-30, Korean)",
        "srcPost": "KORAIL — Changes to Train Ticket Reservation Schedule (2026-12-19)",
        "checked": "Checked 2026-12-30 KST",
        "lfPriv": "Privacy Policy", "lfTerms": "Terms", "lfAbout": "About", "lfContact": "Contact",
        "navAria": "Site information",
        "icsSummary": "KTX tickets open · 07:00 KST · ride {travel}",
        "icsDesc": "KORAIL general tickets for {travel} open at 07:00 KST (UTC+9) = {local} in {tz}.\nBook: {bookEn} {bookKo}\nRule: {ruleEn}",
        "icsAlarm": "KTX tickets open in 10 minutes (07:00 KST)",
        "icsRail": "KORAIL (online)",
        "dz": "Your time zone",
        "appName": "KTX Booking Open Time Calculator",
        "brandAria": "Korea Travel Bible — home",
        "brandAlt": "Seori — Korea Travel Bible",
        "shareAria": "link",
        "homeHref": "/",
        "featureList": [
            "KORAIL general booking opens 07:00 KST two months before the travel date",
            "The opening moment converted to your own time zone",
            "Month-end dates open on the last day of the earlier month",
            ".ics calendar reminder 10 minutes before (no account, no server)",
            "Seollal 2027 (Feb 5–9): general sale Jan 11–13, 2027, 07:00–13:00 KST by line (2026-12-30 notice); postponed Feb 19+ flagged"
        ],
    },
    "tw": {
        "metaTitle": "KTX 車票開賣時間：出發前2個月 07:00 KST，換算成你的時區",
        "metaDesc": "選好要搭 KTX 的日期，立刻看到開賣時間（出發前 2 個月、07:00 KST）換算成你的時區，還能下載 .ics 行事曆提醒。免費、免登入。",
        "ogTitle": "KTX 車票開賣時間計算機：出發前2個月 07:00 KST",
        "ogDesc": "選好日期，馬上看 KORAIL 開賣時間換算成你的時區，並存進行事曆。免費、免登入。",
        "siteName": "首爾攻略",
        "kicker": "首爾攻略 · 免費工具",
        "h1": "你要搭 KTX 的那天，車票什麼時候開賣？",
        "sub": "選好要搭車的日期。KORAIL 一般車票在出發前兩個月 07:00（韓國時間）開賣——這裡換算成你的時區，並幫你存進行事曆。",
        "langAria": "介面語言",
        "skip": "跳到計算機",
        "peakKicker": "春節尖峰 · 2027年2月5–9日",
        "peakTitle": "這週車票很快就賣完 — 先準備 B 計畫",
        "peakBody": "韓國農曆新年（春節）是一年中最擠的火車週。2 月 5–9 日的 KTX 車票幾分鐘內就賣完，如果你的日期落在這段期間，請現在就準備備案：國內線航班或高速巴士，或改在 2 月 4 日、2 月 10 日搭車。",
        "peakFootTpl": "春節特別販售：一般預售 {range}、{open}–{close} KST，依路線分三天 —",
        "peakLocalTpl": "你的時區（{city}）：{start} – {end}",
        "seolRangeTpl": "{year}年{a}–{b}",
        "seolLocalLbl": "你的時區：",
        "peakLink": "KORAIL 公告（2026-12-30，韓文原文）",
        "calcH": "你的日期",
        "dateLabel": "搭車日期",
        "dateHint": "你想搭火車的那一天。",
        "tzLabel": "你的時區",
        "tzHint": "已用你裝置的時區，也可以改成你要訂票的城市。",
        "tzDevice": "我的裝置",
        "resK": "開賣時間",
        "resKAlready": "已開賣",
        "resTimeS": "KST · 韓國時間",
        "resTzK": "你的時區",
        "resDays": "還有 {n} 天",
        "resToday": "今天",
        "resAlreadyP": "這天的車票已於 {when}（韓國時間）開賣。請在 KORAIL 英文網站或 KORAIL+ App 訂票。",
        "resClamp": "{travel} 沒有對應的「兩個月前同一天」——月底日期由 KORAIL 在兩個月前那個月的最後一天開賣（{open}）。",
        "icsBtn": "加入 .ics 行事曆提醒",
        "icsSub": "行事曆檔案 · 07:00 KST 前 10 分鐘提醒",
        "shareBtn": "分享這個日期",
        "copied": "連結已複製——傳給一起旅行的夥伴吧",
        "shareTpl": "KTX {travel} 的車票在 {open} 07:00（KST）開賣 → {url}",
        "shareExcTpl": "KTX {travel} 的車票：{big} → {url}",
        "seolK": "春節特別販售 · 2027年2月5–9日",
        "seolBigTpl": "一般預售 {range} · {open}–{close} KST",
        "seolBody": "2027 年 2 月 5 日至 9 日行駛的所有列車都在 KORAIL 春節特別販售中開賣，依路線分三天預售（見下方）。需加入 KORAIL 會員，車站窗口不販售春節車票。在預售日之前查不到列車，不代表賣完。",
        "seolPayTpl": "付款期間：{from} 00:00 – {to} 24:00 KST（KORAIL+ App 或官網）。",
        "seolLeftoverTpl": "剩餘座位：{when} KST 起於 App、官網及車站窗口發售。",
        "seolPriorityTpl": "優先預售（身心障礙者、敬老、孕婦、國家有功者）：{range}，{open}–{close} KST（孕婦僅限線上預購）。",
        "seolLimitTpl": "每人最多 {n} 張（每次預訂 {m} 張以內）。",
        "seolNotice": "KORAIL 公告（2026-12-30，韓文原文）",
        "seolContact": "鐵道客服 1588-7788 · +82-1599-7777",
        "altH": "這週要有 B 計畫",
        "altBody": "這五天的座位很快就賣完。可以同時查國內線航班（例如首爾–釜山、首爾–濟州）和高速巴士——它們有自己的時刻與售票，不跟 KORAIL 的開賣行事曆走。或改在 2 月 4 日、2 月 10 日搭車：那兩天照一般的兩個月規則。",
        "postK": "開賣日延後 · 2027年2月19日以後的列車",
        "postBig": "尚未開賣 — 新日期另行公告",
        "postBody": "KORAIL 於 2026 年 12 月 18 日公告：2027 年 2 月 19 日以後行駛的列車，不照一般的兩個月前日期開賣，新的開賣日將另行公告。查不到列車不是賣完，是還沒開賣。",
        "postNotice": "KORAIL 公告（2026-12-18）",
        "refK": "一般兩個月規則的日期 — 僅供參考，尚未確認",
        "refNote": "上方 KORAIL 公告已把 2027 年 2 月 19 日以後列車的開賣日延後。這個日期只是照一般規則算出來的——請拿它來查看公告，不要當成開賣日。",
        "icsBtnRef": "加入 .ics：這天查看公告",
        "icsSummaryRef": "查看 KORAIL 公告：KTX {travel} 訂票（一般日期，未確認）",
        "icsDescRef": "KORAIL 已延後 2027 年 2 月 19 日以後列車的開賣（2026 年 12 月 18 日公告）。照一般規則 {travel} 會在 07:00 KST（UTC+9）開賣 = 你的時區 {tz} 的 {local}。訂票前請先在公告確認：{noticeEn}\n訂票：{bookEn} {bookKo}\n規則：{ruleEn}",
        "icsAlarmRef": "查看 KORAIL 公告：KTX 訂票（一般日期為 07:00 KST）",
        "pastK": "過去的日期",
        "pastBody": "這天已經過了。請選今天或之後的日期。",
        "faqH": "規則怎麼算",
        "faq1q": "KTX 車票最早什麼時候可以訂？",
        "faq1a": "KORAIL 一般車票在出發前 2 個日曆月、韓國時間（UTC+9）07:00 開賣。4 月 30 日的車票在 2 月 28 日開賣——就是兩個月前的同一天；那個月沒有 30 日時，用該月的最後一天。",
        "faq2q": "07:00 KST 是我這邊幾點？",
        "faq2a": "韓國全年固定 UTC+9，沒有日光節約時間。07:00 KST 等於台北、北京、香港、新加坡的 06:00，東京 07:00，曼谷 05:00；歐洲與美洲是前一天晚上：倫敦（冬季）22:00、紐約 17:00、洛杉磯 14:00；雪梨（夏季）是當天 09:00。",
        "faq3q": "春節（農曆新年）車票也照這個規則嗎？",
        "faq3a": "不是。2027 年 2 月 5 日至 9 日行駛的所有列車在 KORAIL 春節特別販售中開賣：一般預售於 1 月 11 日（KTX 湖南線、全羅線、中央線、江陵線、中部內陸線）、1 月 12 日（KTX 京釜線、慶全線、東海線）、1 月 13 日（ITX-Saemaeul、ITX-Maum、ITX-Cheongchun、無窮花號等所有路線）每日 07:00–13:00 KST 開賣。付款至 1 月 17 日；剩餘座位 1 月 13 日 15:00 KST 起發售。2027 年 2 月 19 日以後的列車開賣日已延後（KORAIL 2026 年 12 月 18 日公告）。2 月 10 日至 18 日則照一般兩個月規則。",
        "faq4q": "這個計算機是官方的嗎？",
        "faq4a": "不是。這是首爾攻略的免費工具，依 KORAIL 公布的規則計算。訂票前請以 KORAIL 公告與訂票頁面為準。",
        "legal": "首爾攻略（Korea Travel Bible）· 獨立頁面，與 KORAIL 無關。時間依 KORAIL 公布的規則與下方連結的公告計算；以 KORAIL 官方頁面為準。免登入、免帳號——全部在你的瀏覽器裡計算，不會上傳任何資料。",
        "srcH": "出處",
        "srcGuide": "KORAIL — Ticketing Guide：「You can buy tickets from 07:00 two months before your desired departure date.」",
        "srcSeol": "KORAIL — 2027 年春節假期車票預售公告（2026-12-30，韓文原文）",
        "srcSeolSched": "KORAIL — 2027 年春節車票預售日程表（2026-12-30，韓文原文）",
        "srcPost": "KORAIL — Changes to Train Ticket Reservation Schedule（2026-12-19）",
        "checked": "核對日 2026-12-30 KST",
        "lfPriv": "隱私政策", "lfTerms": "服務條款", "lfAbout": "關於本站", "lfContact": "聯絡我們",
        "navAria": "網站資訊",
        "icsSummary": "KTX 車票開賣 · 07:00 KST · 搭乘 {travel}",
        "icsDesc": "KORAIL {travel} 的一般車票在 07:00 KST（UTC+9）開賣 = 你的時區 {tz} 的 {local}。\n訂票：{bookEn} {bookKo}\n規則：{ruleEn}",
        "icsAlarm": "KTX 車票 10 分鐘後開賣（07:00 KST）",
        "icsRail": "KORAIL（網路）",
        "dz": "你的時區",
        "appName": "KTX 車票開賣時間計算機",
        "brandAria": "首爾攻略 — 首頁",
        "brandAlt": "Seori — 首爾攻略",
        "shareAria": "連結",
        "homeHref": "/",
        "featureList": [
            "KORAIL 一般車票在出發前 2 個月 07:00（KST）開賣",
            "開賣時間換算成你自己的時區",
            "月底日期在兩個月前那個月的最後一天開賣",
            ".ics 行事曆提醒（開賣前 10 分鐘，免帳號、免伺服器）",
            "2027 春節（2月5–9日）：一般預售 1月11–13日 07:00–13:00 KST，依路線分三天（KORAIL 2026-12-30 公告）"
        ],
    },
    "cn": {
        "metaTitle": "KTX 车票开卖时间：出发前2个月 07:00 KST，换算成你的时区",
        "metaDesc": "选好你要坐 KTX 的日期，马上看到开卖时间（出发前 2 个月、07:00 KST）换算成你的时区，还能下载 .ics 日历提醒。免费、免登录。",
        "ogTitle": "KTX 车票开卖时间计算器：出发前2个月 07:00 KST",
        "ogDesc": "选好日期，马上看 KORAIL 开卖时间换算成你的时区，并存进日历。免费、免登录。",
        "siteName": "首尔攻略",
        "kicker": "首尔攻略 · 免费工具",
        "h1": "你要坐 KTX 的那天，车票什么时候开卖？",
        "sub": "选好要坐车的日期。KORAIL 普通车票在出发前两个月 07:00（韩国时间）开卖——这里换算成你的时区，并帮你存进日历。",
        "langAria": "界面语言",
        "skip": "跳到计算器",
        "peakKicker": "春节高峰 · 2027年2月5–9日",
        "peakTitle": "这一周车票很快卖完 — 先准备好 B 计划",
        "peakBody": "韩国农历新年（春节）是一年中最挤的火车周。2 月 5–9 日的 KTX 车票几分钟内就会卖完，如果你的日期正好在这段期间，请现在就准备备选：国内航班或高速巴士，或改在 2 月 4 日、2 月 10 日坐车。",
        "peakFootTpl": "春节特别预售：普通预售 {range}、{open}–{close} KST，按线路分三天 —",
        "peakLocalTpl": "你的时区（{city}）：{start} – {end}",
        "seolRangeTpl": "{year}年{a}–{b}",
        "seolLocalLbl": "你的时区：",
        "peakLink": "KORAIL 公告（2026-12-30，韩文原文）",
        "calcH": "你的日期",
        "dateLabel": "乘车日期",
        "dateHint": "你想坐火车的那一天。",
        "tzLabel": "你的时区",
        "tzHint": "已用你设备的时区，也可以改成你要订票的城市。",
        "tzDevice": "我的设备",
        "resK": "开卖时间",
        "resKAlready": "已开卖",
        "resTimeS": "KST · 韩国时间",
        "resTzK": "你的时区",
        "resDays": "还有 {n} 天",
        "resToday": "今天",
        "resAlreadyP": "这一天的车票已于 {when}（韩国时间）开卖。请在 KORAIL 英文网站或 KORAIL+ 应用订票。",
        "resClamp": "{travel} 没有对应的“两个月前的同一天”——月底日期由 KORAIL 在两个月前那个月的最后一天开卖（{open}）。",
        "icsBtn": "加入 .ics 日历提醒",
        "icsSub": "日历文件 · 07:00 KST 前 10 分钟提醒",
        "shareBtn": "分享这个日期",
        "copied": "链接已复制——发给一起旅行的伙伴吧",
        "shareTpl": "KTX {travel} 的车票在 {open} 07:00（KST）开卖 → {url}",
        "shareExcTpl": "KTX {travel} 的车票：{big} → {url}",
        "seolK": "春节特别预售 · 2027年2月5–9日",
        "seolBigTpl": "普通预售 {range} · {open}–{close} KST",
        "seolBody": "2027 年 2 月 5 日至 9 日运行的所有列车都在 KORAIL 春节特别预售中开卖，按线路分三天预售（见下方）。需加入 KORAIL 会员，车站窗口不发售春节车票。在预售日之前查不到列车，不代表卖完。",
        "seolPayTpl": "付款时间：{from} 00:00 – {to} 24:00 KST（KORAIL+ 应用或官网）。",
        "seolLeftoverTpl": "剩余座位：{when} KST 起在应用、官网及车站窗口发售。",
        "seolPriorityTpl": "优先预售（残疾人、老年人、孕妇、国家有功者）：{range}，{open}–{close} KST（孕妇仅限线上预售）。",
        "seolLimitTpl": "每人最多 {n} 张（每次预订 {m} 张以内）。",
        "seolNotice": "KORAIL 公告（2026-12-30，韩文原文）",
        "seolContact": "铁道客服 1588-7788 · +82-1599-7777",
        "altH": "这一周要有 B 计划",
        "altBody": "这五天的座位很快卖完。可以同时查国内航班（例如首尔–釜山、首尔–济州）和高速巴士——它们有自己的时刻与售票，不跟 KORAIL 的开卖日历走。或改在 2 月 4 日、2 月 10 日坐车：那两天按普通的两个月规则。",
        "postK": "开卖日推迟 · 2027年2月19日以后的列车",
        "postBig": "还没开卖 — 新日期另行公告",
        "postBody": "KORAIL 于 2026 年 12 月 18 日公告：2027 年 2 月 19 日以后运行的列车，不按普通的两个月前日期开卖，新的开卖日将另行公告。查不到列车不是卖完，是还没开卖。",
        "postNotice": "KORAIL 公告（2026-12-18）",
        "refK": "普通两个月规则的日期 — 仅供参考，尚未确认",
        "refNote": "上方 KORAIL 公告已把 2027 年 2 月 19 日以后列车的开卖日推迟。这个日期只是按普通规则算出来的——请拿它来查看公告，不要当成开卖日。",
        "icsBtnRef": "加入 .ics：这天查看公告",
        "icsSummaryRef": "查看 KORAIL 公告：KTX {travel} 订票（普通日期，未确认）",
        "icsDescRef": "KORAIL 已推迟 2027 年 2 月 19 日以后列车的开卖（2026 年 12 月 18 日公告）。按普通规则 {travel} 会在 07:00 KST（UTC+9）开卖 = 你的时区 {tz} 的 {local}。订票前请先在公告确认：{noticeEn}\n订票：{bookEn} {bookKo}\n规则：{ruleEn}",
        "icsAlarmRef": "查看 KORAIL 公告：KTX 订票（普通日期为 07:00 KST）",
        "pastK": "过去的日期",
        "pastBody": "这一天已经过去了。请选今天或之后的日期。",
        "faqH": "规则怎么算",
        "faq1q": "KTX 车票最早什么时候可以订？",
        "faq1a": "KORAIL 普通车票在出发前 2 个日历月、韩国时间（UTC+9）07:00 开卖。4 月 30 日的车票在 2 月 28 日开卖——就是两个月前的同一天；那个月没有 30 日时，用该月的最后一天。",
        "faq2q": "07:00 KST 是我这边几点？",
        "faq2a": "韩国全年固定 UTC+9，没有夏令时。07:00 KST 等于台北、北京、香港、新加坡的 06:00，东京 07:00，曼谷 05:00；欧洲与美洲是前一天晚上：伦敦（冬季）22:00、纽约 17:00、洛杉矶 14:00；悉尼（夏季）是当天 09:00。",
        "faq3q": "春节（农历新年）车票也按这个规则吗？",
        "faq3a": "不是。2027 年 2 月 5 日至 9 日运行的所有列车在 KORAIL 春节特别预售中开卖：普通预售于 1 月 11 日（KTX 湖南线、全罗线、中央线、江陵线、中部内陆线）、1 月 12 日（KTX 京釜线、庆全线、东海线）、1 月 13 日（ITX-Saemaeul、ITX-Maum、ITX-Cheongchun、无穷花号等所有线路）每日 07:00–13:00 KST 开卖。付款至 1 月 17 日；剩余座位 1 月 13 日 15:00 KST 起发售。2027 年 2 月 19 日以后运行的列车开卖日已推迟（KORAIL 2026 年 12 月 18 日公告）。2 月 10 日至 18 日按普通两个月规则。",
        "faq4q": "这个计算器是官方的吗？",
        "faq4a": "不是。这是首尔攻略的免费工具，按 KORAIL 公布的规则计算。订票前请以 KORAIL 公告和订票页面为准。",
        "legal": "首尔攻略（Korea Travel Bible）· 独立页面，与 KORAIL 无关。时间按 KORAIL 公布的规则与下方链接的公告计算；以 KORAIL 官方页面为准。免登录、免账号——全部在你的浏览器里计算，不会上传任何数据。",
        "srcH": "出处",
        "srcGuide": "KORAIL — 购票指南：“出发日期两个月前 07:00 起可购票。”",
        "srcSeol": "KORAIL — 2027 年春节假期车票预售公告（2026-12-30，韩文原文）",
        "srcSeolSched": "KORAIL — 2027 年春节车票预售日程表（2026-12-30，韩文原文）",
        "srcPost": "KORAIL — 列车车票预售日程变更公告（2026-12-19）",
        "checked": "核对日 2026-12-30 KST",
        "lfPriv": "隐私政策", "lfTerms": "服务条款", "lfAbout": "关于本站", "lfContact": "联系我们",
        "navAria": "网站信息",
        "icsSummary": "KTX 车票开卖 · 07:00 KST · 乘坐 {travel}",
        "icsDesc": "KORAIL {travel} 的普通车票在 07:00 KST（UTC+9）开卖 = 你的时区 {tz} 的 {local}。\n订票：{bookEn} {bookKo}\n规则：{ruleEn}",
        "icsAlarm": "KTX 车票 10 分钟后开卖（07:00 KST）",
        "icsRail": "KORAIL（网上）",
        "dz": "你的时区",
        "appName": "KTX 车票开卖时间计算器",
        "brandAria": "首尔攻略 — 首页",
        "brandAlt": "Seori — 首尔攻略",
        "shareAria": "链接",
        "homeHref": "https://cn.koreatravelbible.com/",
        "featureList": [
            "KORAIL 普通车票在出发前 2 个月 07:00（KST）开卖",
            "开卖时间换算成你自己的时区",
            "月底日期在两个月前那个月的最后一天开卖",
            ".ics 日历提醒（开卖前 10 分钟，免账号、免服务器）",
            "2027 春节（2月5–9日）：普通预售 1月11–13日 07:00–13:00 KST，按线路分三天（KORAIL 2026-12-30 公告）"
        ],
    },
    "ja": {
        "metaTitle": "KTXの予約開始はいつ？出発2か月前07:00 KSTを時差で",
        "metaDesc": "KTXに乗る日を選ぶと、KORAILの予約開始（出発2か月前07:00 KST）を自分のタイムゾーンで表示。.icsカレンダー通知付き。無料・登録不要。",
        "ogTitle": "KTX予約開始時間計算機：出発2か月前07:00 KST",
        "ogDesc": "日付を選ぶと、KORAILのKTX予約開始の瞬間をタイムゾーン変換して表示。カレンダーにも追加できます。無料・登録不要。",
        "siteName": "Korea Travel Bible",
        "kicker": "Korea Travel Bible · 無料ツール",
        "h1": "乗る日のKTX切符、いつから予約できる？",
        "sub": "乗る日を選んでください。KORAILの一般切符は出発の2か月前07:00（韓国時間）に発売。その瞬間をあなたのタイムゾーンで表示し、カレンダー通知も作れます。",
        "langAria": "表示言語",
        "skip": "計算機へスキップ",
        "peakKicker": "旧正月（ソルラル）ピーク · 2027年2月5日〜9日",
        "peakTitle": "この週の切符はすぐ売り切れ — 代替案を先に",
        "peakBody": "韓国の旧正月（ソルラル）は1年でいちばん混む鉄道週です。2月5日〜9日のKTX切符は数分で売り切れるので、この期間が旅の日なら代替を今から用意しましょう。国内線か高速バス、または2月4日・2月10日の移動に変えるのも手です。",
        "peakFootTpl": "ソルラル特別販売：一般予約 {range}、{open}–{close} KST、路線ごとに3日間 —",
        "peakLocalTpl": "あなたのタイムゾーン（{city}）：{start} – {end}",
        "seolRangeTpl": "{year}年{a}–{b}",
        "seolLocalLbl": "あなたのタイムゾーン：",
        "peakLink": "KORAILのお知らせ（2026-12-30、韓国語）",
        "calcH": "あなたの日付",
        "dateLabel": "乗車日",
        "dateHint": "電車に乗る日を選んでください。",
        "tzLabel": "タイムゾーン",
        "tzHint": "端末のタイムゾーンを選択しています。予約する都市に合わせて切り替えてください。東京とソウルは同じUTC+9（時差なし）です。",
        "tzDevice": "この端末",
        "resK": "予約開始",
        "resKAlready": "販売中",
        "resTimeS": "KST · 韓国時間",
        "resTzK": "あなたのタイムゾーン",
        "resDays": "あと{n}日",
        "resToday": "今日",
        "resAlreadyP": "この日の切符は{when}（韓国時間）に販売開始済みです。KORAILの英語サイトかKORAIL+アプリで予約してください。",
        "resClamp": "{travel}には2か月前の同じ日がありません。月末の日は、2か月前の月の最終日にKORAILが発売します（{open}）。",
        "icsBtn": ".icsカレンダー通知を追加",
        "icsSub": "カレンダーファイル · 07:00 KSTの10分前に通知",
        "shareBtn": "この日付を共有",
        "copied": "リンクをコピーしました — 一緒に旅行する人へ送ってください",
        "shareTpl": "KTX {travel}の切符は{open} 07:00（KST）発売 → {url}",
        "shareExcTpl": "KTX {travel}の切符：{big} → {url}",
        "seolK": "ソルラル特別販売 · 2027年2月5日〜9日",
        "seolBigTpl": "一般予約 {range} · {open}–{close} KST",
        "seolBody": "2027年2月5日〜9日に運行するすべての列車がKORAILのソルラル特別販売で発売され、路線ごとに3日間に分かれます（下記）。KORAIL会員が必要で、駅窓口ではソルラルの切符を販売しません。予約開始日より前に検索しても列車が出ないのは、売り切れという意味ではありません。",
        "seolPayTpl": "支払い期限：{from} 00:00 – {to} 24:00 KST（KORAIL+アプリまたは公式サイト）。",
        "seolLeftoverTpl": "残席：{when} KSTからアプリ・公式サイト・駅窓口で発売。",
        "seolPriorityTpl": "優先予約（障害者・高齢者・妊婦・国家有功者）：{range}、{open}–{close} KST（妊婦はオンラインのみ）。",
        "seolLimitTpl": "1人最大{n}枚（1回の予約で{m}枚まで）。",
        "seolNotice": "KORAILのお知らせ（2026-12-30、韓国語）",
        "seolContact": "KORAILカスタマーセンター 1588-7788 · +82-1599-7777",
        "altH": "この週は代替プランを",
        "altBody": "この5日間の席はすぐ売り切れます。並行して国内線（例：ソウル–釜山、ソウル–済州）と高速バスも確認しましょう。それらは独自の時刻・販売で、KORAILの発売カレンダーには従いません。または2月4日・2月10日に乗る：この2日は通常の2か月ルールです。",
        "postK": "予約開始日が延期 · 2027年2月19日以降の列車",
        "postBig": "まだ販売していません — 新しい販売日は別途お知らせ",
        "postBody": "KORAILは2026年12月18日、2027年2月19日以降に運行する列車は通常の2か月前の日付では販売しないと発表しました。新しい販売日は別途お知らせされます。検索しても列車が出ないのは売り切れではなく、まだ販売していないためです。",
        "postNotice": "KORAILのお知らせ（2026-12-18）",
        "refK": "通常の2か月ルールの日付 — 参考のみ・未確認",
        "refNote": "上のKORAILのお知らせで、2027年2月19日以降の列車の予約開始は延期されています。この日付は通常ルールで計算したものなので、お知らせを確認するための目安として使い、販売日として扱わないでください。",
        "icsBtnRef": ".icsを追加：この日に通知",
        "icsSummaryRef": "KORAILのお知らせを確認：KTX {travel}の予約（通常日・未確認）",
        "icsDescRef": "KORAILは2027年2月19日以降の列車の予約開始を延期しました（2026年12月18日付お知らせ）。通常ルールでは{travel}は07:00 KST（UTC+9）＝{tz}の{local}に販売開始です。予約前にこちらでお知らせを確認してください：{noticeEn}\\n予約：{bookEn} {bookKo}\\nルール：{ruleEn}",
        "icsAlarmRef": "KORAILのお知らせを確認（通常の予約開始は07:00 KST）",
        "pastK": "過去の日付",
        "pastBody": "その日はもう過ぎています。今日以降の日付を選んでください。",
        "faqH": "ルールのしくみ",
        "faq1q": "KTXの切符はいつから予約できますか？",
        "faq1a": "KORAILの一般切符は、出発日の2暦月前の07:00（韓国標準時／UTC+9）に発売されます。4月30日の切符は2月28日に発売——2か月前の同じ日、その月に30日がなければその月の最終日です。",
        "faq2q": "07:00 KSTは日本では何時？",
        "faq2a": "韓国は年中UTC+9で、夏時間はありません。07:00 KSTは東京でも07:00（時差なし＝ソウルと同じ）、台北・北京・香港・シンガポールは06:00、バンコクは05:00。ヨーロッパとアメリカでは前日の夜：ロンドン（冬）22:00、ニューヨーク17:00、ロサンゼルス14:00。シドニーは（夏）当日09:00です。",
        "faq3q": "旧正月（ソルラル）の切符も同じルールですか？",
        "faq3a": "いいえ。2027年2月5日〜9日に運行するすべての列車はKORAILのソルラル特別販売で発売されます。一般予約は1月11日（KTX 湖南線・全羅線・中央線・江陵線・中部内陸線）、1月12日（KTX 京釜線・慶全線・東海線）、1月13日（ITX-セマウル・ITX-マウム・ITX-チョンチュン・ムグンファ号など全路線）に、それぞれ07:00〜13:00 KST。支払いは1月17日まで、残席は1月13日15:00 KSTから。2027年2月19日以降の列車は予約開始が延期されています（KORAIL 2026年12月18日お知らせ）。2月10日〜18日は通常の2か月ルールです。",
        "faq4q": "この計算機は公式ですか？",
        "faq4a": "いいえ。Korea Travel Bibleの無料ツールで、KORAILが公表したルールを当てはめたものです。予約前にKORAILのお知らせと予約ページで確認してください。そちらが最終的な判断です。",
        "legal": "Korea Travel Bible · KORAILとは関係のない独立ページです。時刻はKORAILが公表したルールと下のリンク先のお知らせから計算しています。最終的な判断はKORAILの公式ページによります。ログインもアカウントも不要 — すべてあなたのブラウザ内で計算し、どこにも送信しません。",
        "srcH": "出典",
        "srcGuide": "KORAIL — 予約ガイド：「ご希望の出発日の2か月前07:00から購入できます。」",
        "srcSeol": "KORAIL — 2027年ソルラル休暇の切符予約お知らせ（2026-12-30、韓国語）",
        "srcSeolSched": "KORAIL — 2027年ソルラル切符販売日程表（2026-12-30、韓国語）",
        "srcPost": "KORAIL — 列車切符の予約日程変更のお知らせ（2026-12-19）",
        "checked": "確認日 2026-12-30 KST",
        "lfPriv": "プライバシーポリシー",
        "lfTerms": "利用規約",
        "lfAbout": "このサイトについて",
        "lfContact": "お問い合わせ",
        "navAria": "サイト情報",
        "icsSummary": "KTX切符 販売開始 · 07:00 KST · 乗車 {travel}",
        "icsDesc": "KORAIL {travel}の一般切符は07:00 KST（UTC+9）＝{tz}の{local}に販売開始。\\n予約：{bookEn} {bookKo}\\nルール：{ruleEn}",
        "icsAlarm": "KTX切符の販売開始まであと10分（07:00 KST）",
        "icsRail": "KORAIL（オンライン）",
        "dz": "タイムゾーン",
        "appName": "KTX予約開始時間計算機",
        "brandAria": "Korea Travel Bible — ホーム",
        "brandAlt": "Seori — Korea Travel Bible",
        "shareAria": "リンク",
        "homeHref": "/ja/",
        "featureList": [
            "KORAILの一般切符は出発日の2か月前07:00 KSTに販売開始",
            "販売開始の瞬間を自分のタイムゾーンで表示",
            "月末の日付は2か月前の月の最終日に販売開始",
            ".icsカレンダー通知（10分前・アカウント不要・サーバー不要）",
            "2027年ソルラル（2月5日〜9日）：一般予約1月11日〜13日 07:00〜13:00 KST、路線ごとに3日間（KORAIL 2026-12-30お知らせ）"
        ]
    },
}

# The style block (design-system tokens from /assets/ktb-ds.css; bright peach tone).
STYLE = r"""
*{box-sizing:border-box}
[hidden]{display:none!important}
html{-webkit-text-size-adjust:100%}
body.ds-tool{margin:0}
body.ds-tool .wrap{max-width:720px;margin:0 auto;padding:0 var(--ds-pad,16px)}
.ktb-brandrow{display:flex;align-items:center;gap:9px}
.ktb-brandrow img{border-radius:8px;display:block}
.ktb-brandrow .kicker{margin:0}
body.ds-tool .langs a{display:inline-flex;align-items:center;min-height:28px;padding:0 10px;border-radius:999px;font-size:11px;font-weight:700;color:var(--ds-ink-2,#7a6e68);text-decoration:none;line-height:1}
body.ds-tool .langs a[aria-current="page"]{background:var(--ds-coral,#f0643c);color:#fff}
h1{overflow-wrap:anywhere}
.peak{margin:10px 0 0;padding:12px 13px 11px;border-radius:14px;background:#fff6ee;border:1px solid #ffd9c9;border-left:4px solid var(--ds-coral,#f0643c)}
.peak-k{margin:0 0 2px;font-size:11.5px;font-weight:800;letter-spacing:.02em;color:var(--ds-coral-deep,#d93b28)}
.peak-t{margin:0 0 4px;font-size:15.5px;font-weight:800;line-height:1.3;letter-spacing:-.01em;color:var(--ds-ink,#2b2320)}
.peak-b{margin:0 0 6px;font-size:13.5px;line-height:1.5;color:#473a30}
.peak-s{margin:0;font-size:11.5px;line-height:1.5;color:var(--ds-ink-2,#7a6e68)}
.peak-s a{font-weight:800;color:var(--ds-coral-deep,#d93b28)}
.card{margin:12px 0 0;padding:14px 14px 13px;border-radius:16px;background:#fff;border:1px solid var(--ds-line,#f3e2d9);box-shadow:0 2px 10px rgba(43,35,32,.06)}
.calc-h{margin:0 0 6px;font-size:11.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--ds-coral,#f0643c)}
.fld-l{display:block;font-size:13px;font-weight:800;color:var(--ds-ink,#2b2320);margin:10px 0 5px}
.fld{display:block;width:100%;max-width:100%;min-height:50px;padding:10px 12px;border-radius:12px;border:1.5px solid #e6d3c6;background:#fffdfb;color:var(--ds-ink,#2b2320);font:700 16px/1.25 inherit}
.fld:focus{outline:2px solid var(--ds-coral,#f0643c);outline-offset:1px;border-color:var(--ds-coral,#f0643c)}
.fld-h{margin:5px 0 0;font-size:12px;line-height:1.45;color:var(--ds-ink-2,#7a6e68)}
.res-k{margin:0;font-size:11.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--ds-coral,#f0643c)}
.res-big{margin:2px 0 0;font-size:27px;font-weight:800;line-height:1.16;letter-spacing:-.02em;color:var(--ds-ink,#2b2320);overflow-wrap:anywhere}
.res-time{margin:4px 0 0;font-size:15px;font-weight:800;color:var(--ds-ink,#2b2320)}
.res-time b{font-size:20px}
.res-tz{margin:10px 0 0;padding:10px 12px;border-radius:12px;background:#f3faf6;border:1px solid #cfe6da}
.res-tzk{display:block;font-size:11.5px;font-weight:800;color:var(--ds-green-ink,#166b45)}
.res-tz-b{display:block;font-size:18px;font-weight:800;letter-spacing:-.01em;color:var(--ds-ink,#2b2320)}
.res-tz-abbr{display:inline-block;margin-top:1px;font-size:12px;font-weight:700;color:var(--ds-ink-2,#7a6e68)}
.res-days{margin:8px 0 0;font-size:13px;font-weight:800;color:var(--ds-coral-deep,#d93b28)}
.res-clamp{margin:8px 0 0;font-size:12.5px;line-height:1.5;color:#473a30;background:#fffaf3;border:1px dashed #f0d9c4;border-radius:10px;padding:8px 10px}
.res-note{margin:8px 0 0;font-size:12.5px;line-height:1.5;color:#473a30}
.res-p{margin:8px 0 0;font-size:13.5px;line-height:1.55;color:#473a30}
.res-src{margin:10px 0 0;font-size:12.5px;line-height:1.5;color:var(--ds-ink-2,#7a6e68)}
.res-src a{font-weight:800;color:var(--ds-green-ink,#166b45)}
.refbox{margin:10px 0 0;padding:10px 12px;border-radius:12px;background:#f7f9fb;border:1px dashed #c9d6e2}
.ref-k{margin:0 0 2px;font-size:11.5px;font-weight:800;color:#4a6480}
.ref-big{margin:0;font-size:16px;font-weight:800;color:var(--ds-ink,#2b2320);letter-spacing:-.01em}
.ref-tz{margin:2px 0 0;font-size:14px;font-weight:700;color:var(--ds-ink,#2b2320)}
.ref-n{margin:5px 0 0;font-size:11.5px;line-height:1.5;color:var(--ds-ink-2,#7a6e68)}
.res-act{display:flex;flex-direction:column;gap:8px;margin-top:12px}
body.ds-tool .cta{display:flex;align-items:center;justify-content:center;gap:7px;width:100%;min-height:48px;padding:0 14px;border:1px solid transparent;border-radius:999px;font-size:15px;cursor:pointer;text-decoration:none}
body.ds-tool .cta.ghost{background:#fff;border-color:var(--ds-coral,#f0643c);color:var(--ds-coral-deep,#d93b28);box-shadow:none}
.res-sub{margin:-2px 0 2px;text-align:center;font-size:11.5px;color:var(--ds-ink-2,#7a6e68)}
.copied{margin:6px 0 0;font-size:12.5px;font-weight:700;color:var(--ds-green-ink,#166b45);text-align:center}
.copied input{width:100%;margin-top:6px;padding:8px 10px;border:1px solid #dcd0be;border-radius:9px;font:600 12px/1.3 ui-monospace,Menlo,Consolas,monospace;color:var(--ds-ink,#2b2320);background:#fff}
.alt{margin:12px 0 0;padding:11px 12px;border-radius:12px;background:#fff7f2;border:1px solid #ffd9c9}
.alt-h{margin:0 0 4px;font-size:13.5px;font-weight:800;color:var(--ds-ink,#2b2320)}
.alt-b{margin:0;font-size:13px;line-height:1.5;color:#473a30}
.sale-days{list-style:none;margin:10px 0 0;padding:0;display:flex;flex-direction:column;gap:8px}
.sale-days li{padding:9px 11px;border-radius:11px;border:1px solid #f3d9c9;background:#fffaf6}
.sd-date{display:block;font-size:13.5px;font-weight:800;line-height:1.35;color:var(--ds-ink,#2b2320)}
.sd-kst{display:inline-block;margin-top:1px;font-size:12.5px;font-weight:800;color:var(--ds-coral-deep,#d93b28)}
.sd-l{display:block;margin-top:1px;font-size:12px;font-weight:600;line-height:1.4;color:var(--ds-ink-2,#7a6e68);overflow-wrap:anywhere}
.sd-r{display:block;margin-top:4px;font-size:13px;line-height:1.45;color:#473a30;overflow-wrap:anywhere}
.sale-line{margin:8px 0 0;font-size:13px;line-height:1.5;color:#473a30}
.sale-note{margin:6px 0 0;font-size:12px;line-height:1.5;color:var(--ds-ink-2,#7a6e68)}
.faq{margin:18px 0 0}
.faq h2{font-size:18px;font-weight:800;letter-spacing:-.02em;margin:0 0 4px;color:var(--ds-ink,#2b2320)}
.faq h3{font-size:14.5px;font-weight:800;margin:13px 0 3px;color:var(--ds-ink,#2b2320)}
.faq p{margin:0;font-size:13.5px;line-height:1.6;color:#473a30}
.ds-foot{margin:20px 0 0;padding:14px 16px 40px;border-top:1px solid var(--ds-line,#f3e2d9);color:var(--ds-ink-2,#7a6e68);font-size:12px;line-height:1.55}
.ds-foot nav{margin:0 0 6px}
.ds-foot p{margin:0 0 6px}
.ds-foot a{color:var(--ds-ink-2,#7a6e68)}
.ds-foot .chk{margin:8px 0 0;font-weight:700;color:var(--ds-ink,#2b2320)}
.ds-skip{position:absolute;left:-9999px;top:0}
.ds-skip:focus{left:8px;top:8px;background:#fff;padding:6px 10px;border-radius:8px;z-index:9}
"""

BODY = r"""<body class="ds-page ds-tool">
<a class="ds-skip" href="#calc">@@skip@@</a>
<header>
  <div class="wrap">
    <div class="ktb-brandrow"><a class="ktb-seori" href="@@homeHref@@" aria-label="@@brandAria@@"><img src="/assets/seori-logo.png" alt="@@brandAlt@@" width="54" height="54" decoding="async"></a><div class="kicker" data-t="kicker">@@kicker@@</div></div>
    <h1 data-t="h1">@@h1@@</h1>
    <p class="sub" data-t="sub">@@sub@@</p>
    <div class="langs" id="langs" role="group" aria-label="@@langAria@@">
@@LANGLINKS@@
    </div>
  </div>
</header>

<main class="wrap" id="main">
  <section class="peak" id="peak" aria-labelledby="peakH">
    <p class="peak-k"><span aria-hidden="true">🌸</span> <b id="peakH" data-t="peakKicker">@@peakKicker@@</b></p>
    <p class="peak-t" data-t="peakTitle">@@peakTitle@@</p>
    <p class="peak-b" data-t="peakBody">@@peakBody@@</p>
    <p class="peak-s"><span id="peakFoot"></span> <a id="peakLink" href="@@peakNoticeUrl@@" target="_blank" rel="noopener" data-t="peakLink">@@peakLink@@</a></p>
    <p class="peak-s" id="peakLocal" hidden></p>
  </section>

  <section class="card calc" id="calc" aria-labelledby="calcH">
    <h2 class="calc-h" id="calcH" data-t="calcH">@@calcH@@</h2>
    <label class="fld-l" for="date" data-t="dateLabel">@@dateLabel@@</label>
    <input class="fld" type="date" id="date" min="2026-01-01" max="2031-12-31" autocomplete="off">
    <p class="fld-h" data-t="dateHint">@@dateHint@@</p>
    <label class="fld-l" for="tz" data-t="tzLabel">@@tzLabel@@</label>
    <select class="fld" id="tz"></select>
    <p class="fld-h" data-t="tzHint">@@tzHint@@</p>
  </section>

  <section class="card res" id="result" hidden aria-live="polite">
    <p class="res-k" id="resK">@@resK@@</p>
    <p class="res-big" id="resBig"></p>
    <p class="res-time"><b id="resTimeB">07:00</b> <span id="resTimeS" data-t="resTimeS">@@resTimeS@@</span></p>
    <div class="res-tz">
      <span class="res-tzk" id="resTzK">@@resTzK@@</span>
      <b class="res-tz-b" id="resTzBig"></b>
      <span class="res-tz-abbr" id="resTzAbbr"></span>
    </div>
    <p class="res-days" id="resDays"></p>
    <p class="res-clamp" id="resClamp" hidden></p>
    <p class="res-note" id="resNote" hidden></p>
    <div class="res-act">
      <button type="button" class="cta" id="icsBtn"><span aria-hidden="true">📅</span> <span data-t="icsBtn">@@icsBtn@@</span></button>
      <p class="res-sub" id="icsSub" data-t="icsSub">@@icsSub@@</p>
      <button type="button" class="cta ghost" id="shareBtn"><span aria-hidden="true">🔗</span> <span data-t="shareBtn">@@shareBtn@@</span></button>
    </div>
    <p class="copied" id="copied" hidden><span data-t="copied">@@copied@@</span><input id="shareUrl" readonly type="text" aria-label="@@shareAria@@"></p>
  </section>

  <section class="card res" id="excResult" hidden aria-live="polite">
    <p class="res-k" id="excK"></p>
    <p class="res-big" id="excBig"></p>
    <p class="res-p" id="excBody"></p>
    <ul class="sale-days" id="excDays" hidden></ul>
    <p class="sale-line" id="excPay" hidden></p>
    <p class="sale-line" id="excLeft" hidden></p>
    <p class="sale-note" id="excPri" hidden></p>
    <p class="sale-note" id="excLimit" hidden></p>
    <div class="refbox" id="refBox" hidden>
      <p class="ref-k" id="refK"></p>
      <p class="ref-big" id="refBig"></p>
      <p class="ref-tz" id="refTz"></p>
      <p class="ref-n" id="refNote"></p>
    </div>
    <p class="res-src"><a id="excNotice" href="#" target="_blank" rel="noopener"></a> <span id="excContact"></span></p>
    <div class="alt" id="altBox" hidden>
      <p class="alt-h"><span aria-hidden="true">🧳</span> <b id="altH"></b></p>
      <p class="alt-b" id="altB"></p>
    </div>
    <div class="res-act">
      <button type="button" class="cta" id="excIcsBtn" hidden><span aria-hidden="true">📅</span> <span id="excIcsLbl"></span></button>
      <button type="button" class="cta ghost" id="excShareBtn"><span aria-hidden="true">🔗</span> <span data-t="shareBtn">@@shareBtn@@</span></button>
    </div>
    <p class="copied" id="copied2" hidden><span data-t="copied">@@copied@@</span><input id="shareUrl2" readonly type="text" aria-label="@@shareAria@@"></p>
  </section>

  <section class="faq" id="faq" aria-labelledby="faqH">
    <h2 id="faqH" data-t="faqH">@@faqH@@</h2>
    <h3 data-t="faq1q">@@faq1q@@</h3><p data-t="faq1a">@@faq1a@@</p>
    <h3 data-t="faq2q">@@faq2q@@</h3><p data-t="faq2a">@@faq2a@@</p>
    <h3 data-t="faq3q">@@faq3q@@</h3><p data-t="faq3a">@@faq3a@@</p>
    <h3 data-t="faq4q">@@faq4q@@</h3><p data-t="faq4a">@@faq4a@@</p>
  </section>
</main>

<footer class="ds-foot">
  <nav aria-label="@@navAria@@"><a href="/privacy.html" data-t="lfPriv">@@lfPriv@@</a> · <a href="/terms.html" data-t="lfTerms">@@lfTerms@@</a> · <a href="/about.html" data-t="lfAbout">@@lfAbout@@</a> · <a href="/contact.html" data-t="lfContact">@@lfContact@@</a></nav>
  <p data-t="legal">@@legal@@</p>
  <p><b data-t="srcH">@@srcH@@</b>: <a href="@@srcGuideUrl@@" target="_blank" rel="noopener" data-t="srcGuide">@@srcGuide@@</a> · <a href="@@srcSeolUrl@@" target="_blank" rel="noopener" data-t="srcSeol">@@srcSeol@@</a> · <a href="@@srcSeolSchedUrl@@" target="_blank" rel="noopener" data-t="srcSeolSched">@@srcSeolSched@@</a> · <a href="@@srcPostUrl@@" target="_blank" rel="noopener" data-t="srcPost">@@srcPost@@</a></p>
  <p class="chk" data-t="checked">@@checked@@</p>
</footer>

<script src="/assets/ktb-analytics.js?v=@@V@@" defer></script>
<script src="/assets/ktb-tabbar.js?v=@@V@@" defer></script>
<script src="/assets/ktb-install.js?v=@@V@@" defer></script>
<script src="/assets/ktb-lang-link.js?v=@@V@@" defer></script>
<script>
__SCRIPT__
</script>
</body>
</html>
"""

# The calculator script. __RULES__ becomes the JSON from hub/data/ktx-open-rules.json,
# __T__ the dictionaries for this page (lang + fallback), __LOCK__ "tw" on the TW page
# and null on the shared EN page.
SCRIPT = r"""(function(){
"use strict";
var R = __RULES__;
var T = __T__;
var LOCK = __LOCK__;
var lang = LOCK || "en";
if (!LOCK) {
  try { if (location.hostname === "cn.koreatravelbible.com") lang = "cn"; } catch (e) {}
}
function t(k) {
  var v = T[lang] && T[lang][k];
  if (v == null) v = T.en && T.en[k];
  return v == null ? "" : v;
}
var LOCALE = lang === "tw" ? "zh-TW" : lang === "cn" ? "zh-CN" : lang === "ja" ? "ja-JP" : "en-US";
function pad2(n) { return (n < 10 ? "0" : "") + n; }
function isoOf(y, m, d) { return y + "-" + pad2(m) + "-" + pad2(d); }
function parseISO(s) {
  var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || ""));
  if (!m) return null;
  var y = +m[1], mo = +m[2], d = +m[3];
  var dt = new Date(Date.UTC(y, mo - 1, d));
  if (dt.getUTCFullYear() !== y || dt.getUTCMonth() !== mo - 1 || dt.getUTCDate() !== d) return null;
  return { y: y, m: mo, d: d };
}
function daysInMonth(y, m) { return new Date(Date.UTC(y, m, 0)).getUTCDate(); }
function kstToday() {
  try {
    var s = new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Seoul", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date());
    if (/^\d{4}-\d{2}-\d{2}$/.test(s)) return s;
  } catch (e) {}
  return new Date(Date.now() + 9 * 3600000).toISOString().slice(0, 10);
}
function validTz(z) {
  if (!z) return false;
  try { new Intl.DateTimeFormat("en", { timeZone: z }); return true; } catch (e) { return false; }
}
function fmtDateOnly(y, m, d) {
  try {
    return new Intl.DateTimeFormat(LOCALE, { timeZone: "UTC", weekday: "short", year: "numeric", month: "short", day: "numeric" }).format(new Date(Date.UTC(y, m - 1, d)));
  } catch (e) { return isoOf(y, m, d); }
}
function fmtMoment(ms, tz) {
  try {
    return new Intl.DateTimeFormat(LOCALE, { timeZone: tz, weekday: "short", year: "numeric", month: "short", day: "numeric", hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).format(new Date(ms));
  } catch (e) { return new Date(ms).toISOString().slice(0, 16).replace("T", " "); }
}
function tzAbbr(ms, tz) {
  try {
    var parts = new Intl.DateTimeFormat(LOCALE, { timeZone: tz, hour: "2-digit", minute: "2-digit", hourCycle: "h23", timeZoneName: "short" }).formatToParts(new Date(ms));
    for (var i = 0; i < parts.length; i++) if (parts[i].type === "timeZoneName") return parts[i].value;
  } catch (e) {}
  return "";
}
function cityOf(tz) {
  for (var i = 0; i < R.timezones.length; i++) if (R.timezones[i].id === tz) { var c = R.timezones[i].city; return (c && (c[lang] || c.en)) || tz; }
  return tz;
}
/* KST = UTC+9 all year: the UTC instant of a Korean date + HH:MM. */
function kstInstant(dateISO, hhmm) {
  var p = parseISO(dateISO); if (!p) return 0;
  var t = String(hhmm || "07:00").split(":");
  return Date.UTC(p.y, p.m - 1, p.d, (+t[0] || 0) - 9, (+t[1] || 0), 0);
}
function fmtTime(ms, tz) {
  try { return new Intl.DateTimeFormat(LOCALE, { timeZone: tz, hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).format(new Date(ms)); } catch (e) { return new Date(ms).toISOString().slice(11, 16); }
}
function fmtShortDate(iso) {
  var p = parseISO(iso); if (!p) return iso || "";
  try { return new Intl.DateTimeFormat(LOCALE, { timeZone: "UTC", month: "short", day: "numeric" }).format(new Date(Date.UTC(p.y, p.m - 1, p.d))); } catch (e) { return iso; }
}
function fmtDayNum(iso) {
  var p = parseISO(iso); if (!p) return "";
  try { return new Intl.DateTimeFormat(LOCALE, { timeZone: "UTC", day: "numeric" }).format(new Date(Date.UTC(p.y, p.m - 1, p.d))); } catch (e) { return String(p.d); }
}
function dateRangeText(fromISO, toISO) {
  var pa = parseISO(fromISO), pb = parseISO(toISO) || pa || {};
  var b = (pa && pb.y === pa.y && pb.m === pa.m) ? fmtDayNum(toISO) : fmtShortDate(toISO);
  return t("seolRangeTpl").replace("{a}", fmtShortDate(fromISO)).replace("{b}", b).replace("{year}", pb.y || "");
}
function dayLong(iso) { var p = parseISO(iso); return p ? fmtDateOnly(p.y, p.m, p.d) : (iso || ""); }
function specialEx() {
  for (var i = 0; i < R.exceptions.length; i++) if (R.exceptions[i].sale) return R.exceptions[i];
  return null;
}
function specialBig(ex) {
  var s = ex && ex.sale; if (!s || !s.window) return "";
  var w = s.window;
  return t("seolBigTpl").replace("{range}", dateRangeText(w.from, w.to)).replace("{open}", w.openKst || "07:00").replace("{close}", w.closeKst || "13:00");
}
/* Top banner: confirmed Seollal sale window, converted to the reader's time zone. */
function paintPeak() {
  var ex = specialEx(), el = document.getElementById("peakFoot"), pl = document.getElementById("peakLocal");
  if (!ex || !el) return;
  var w = ex.sale.window;
  el.textContent = t("peakFootTpl").replace("{range}", dateRangeText(w.from, w.to)).replace("{open}", w.openKst || "07:00").replace("{close}", w.closeKst || "13:00");
  if (pl) {
    var sm = kstInstant(w.from, w.openKst || "07:00"), em = kstInstant(w.from, w.closeKst || "13:00");
    pl.textContent = t("peakLocalTpl").replace("{city}", cityOf(state.tz)).replace("{start}", fmtMoment(sm, state.tz)).replace("{end}", fmtTime(em, state.tz) + " " + tzAbbr(sm, state.tz));
    pl.hidden = false;
  }
}
function hideSale() {
  var ids = ["excDays", "excPay", "excLeft", "excPri", "excLimit"], i, el;
  for (i = 0; i < ids.length; i++) { el = document.getElementById(ids[i]); if (el) { el.hidden = true; if (el.tagName === "UL") el.innerHTML = ""; } }
}
function renderSale(s) {
  if (!s || !s.days || !s.days.length) return;
  var ul = document.getElementById("excDays"), i;
  for (i = 0; i < s.days.length; i++) {
    var d = s.days[i], li = document.createElement("li");
    var o = d.openKst || s.window.openKst || "07:00", c = d.closeKst || s.window.closeKst || "13:00";
    var sm = kstInstant(d.date, o), em = kstInstant(d.date, c);
    var e1 = document.createElement("span"); e1.className = "sd-date"; e1.textContent = dayLong(d.date);
    var e2 = document.createElement("span"); e2.className = "sd-kst"; e2.textContent = o + "–" + c + " KST";
    var e3 = document.createElement("span"); e3.className = "sd-l";
    e3.textContent = t("seolLocalLbl") + fmtMoment(sm, state.tz) + " – " + fmtTime(em, state.tz) + " " + tzAbbr(sm, state.tz) + " (" + cityOf(state.tz) + ")";
    var e4 = document.createElement("span"); e4.className = "sd-r";
    var routes = d.routes || {}; e4.textContent = routes[lang] || routes.en || "";
    li.appendChild(e1); li.appendChild(e2); li.appendChild(e3); li.appendChild(e4);
    ul.appendChild(li);
  }
  ul.hidden = false;
  var pay = document.getElementById("excPay"), left = document.getElementById("excLeft"), pri = document.getElementById("excPri"), lim = document.getElementById("excLimit");
  if (s.payment) {
    pay.textContent = t("seolPayTpl").replace("{from}", dayLong(s.payment.from)).replace("{to}", dayLong(s.payment.to));
    pay.hidden = false;
  }
  if (s.leftover) {
    left.textContent = t("seolLeftoverTpl").replace("{when}", dayLong(s.leftover.date) + " " + (s.leftover.timeKst || "15:00"));
    left.hidden = false;
  }
  if (s.priority) {
    pri.textContent = t("seolPriorityTpl").replace("{range}", dateRangeText(s.priority.from, s.priority.to)).replace("{open}", s.priority.openKst || "09:00").replace("{close}", s.priority.closeKst || "15:00");
    pri.hidden = false;
  }
  if (s.maxTickets) {
    lim.textContent = t("seolLimitTpl").replace("{n}", s.maxTickets).replace("{m}", s.maxPerBooking || s.maxTickets);
    lim.hidden = false;
  }
}

/* The rule itself: general = 07:00 KST, advanceMonths calendar months before, day clamped
   to the last day of the earlier month; exceptions come first and only from the JSON. */
function generalFor(travelISO) {
  var p = parseISO(travelISO);
  if (!p) return null;
  var months = R.general.advanceMonths || 2;
  var tm = p.m - months, ty = p.y;
  while (tm <= 0) { tm += 12; ty -= 1; }
  var dim = daysInMonth(ty, tm);
  var od = Math.min(p.d, dim);
  var tp = (function () { var hh = (R.general.openTimeKst || "07:00").split(":"); return { h: +hh[0] || 7, mi: +hh[1] || 0 }; })();
  /* KST = UTC+9 with no daylight saving: 07:00 KST = 22:00 UTC the day before. */
  var utcMs = Date.UTC(ty, tm - 1, od, tp.h - 9, tp.mi, 0);
  return { openISO: isoOf(ty, tm, od), openParts: { y: ty, m: tm, d: od }, clamped: od !== p.d, instant: utcMs };
}
function calc(travelISO) {
  var p = parseISO(travelISO);
  if (!p) return null;
  var i, ex, g;
  for (i = 0; i < R.exceptions.length; i++) {
    ex = R.exceptions[i];
    if (travelISO >= ex.from && (!ex.to || travelISO <= ex.to)) {
      if (ex.kind === "special-sale") return { kind: "special", ex: ex, travel: travelISO };
      /* postponed: the notice overrides the date — the usual-rule date is a reference only */
      g = generalFor(travelISO);
      return { kind: "postponed", ex: ex, travel: travelISO, ref: g };
    }
  }
  g = generalFor(travelISO);
  g.kind = "general"; g.travel = travelISO;
  return g;
}

var DATE = document.getElementById("date");
var TZ = document.getElementById("tz");
var DetectedTZ = (function () {
  try { var z = Intl.DateTimeFormat().resolvedOptions().timeZone; if (z && validTz(z)) return z; } catch (e) {}
  return "Asia/Seoul";
})();
var state = { travel: "", tz: DetectedTZ, kind: "", openISO: "", openParts: null, instant: 0, ex: null, ref: null };
var lastSig = "";

function tzList(sel) {
  var out = [], i, found = false;
  for (i = 0; i < R.timezones.length; i++) if (R.timezones[i].id === DetectedTZ) found = true;
  if (!found) out.push({ id: DetectedTZ, city: null });
  for (i = 0; i < R.timezones.length; i++) out.push(R.timezones[i]);
  if (lang === "ja") {
    /* JA page: Asia/Tokyo at the top of the list (JST = KST, no time difference). */
    var tokyo = null, rest = [];
    for (i = 0; i < out.length; i++) { if (out[i].id === "Asia/Tokyo") tokyo = out[i]; else rest.push(out[i]); }
    if (tokyo) out = [tokyo].concat(rest);
  }
  if (sel && validTz(sel)) {
    var has = false;
    for (i = 0; i < out.length; i++) if (out[i].id === sel) has = true;
    if (!has) out.unshift({ id: sel, city: null });
  }
  return out;
}
function buildTzOptions(sel) {
  var list = tzList(sel), i, o;
  TZ.innerHTML = "";
  for (i = 0; i < list.length; i++) {
    o = document.createElement("option");
    o.value = list[i].id;
    o.textContent = (list[i].city ? (list[i].city[lang] || list[i].city.en) + " · " : "") + list[i].id + (lang === "ja" && list[i].id === "Asia/Tokyo" ? " (JST)" : "") + (list[i].id === DetectedTZ ? " (" + t("tzDevice") + ")" : "");
    TZ.appendChild(o);
  }
  TZ.value = sel || DetectedTZ;
}

function paint() {
  var els = document.querySelectorAll("[data-t]"), i, el, v;
  for (i = 0; i < els.length; i++) {
    el = els[i]; v = t(el.getAttribute("data-t"));
    if (v) el.textContent = v;
  }
  var box = document.getElementById("langs");
  if (box) {
    box.setAttribute("aria-label", t("langAria"));
    var ls = box.querySelectorAll("a");
    for (i = 0; i < ls.length; i++) {
      if (ls[i].getAttribute("data-l") === lang) ls[i].setAttribute("aria-current", "page");
      else ls[i].removeAttribute("aria-current");
    }
  }
  try { document.documentElement.lang = lang === "tw" ? "zh-Hant" : lang === "cn" ? "zh-CN" : lang === "ja" ? "ja" : "en"; } catch (e) {}
  if (lang === "cn") {
    try {
      document.title = t("metaTitle");
      var md = document.querySelector('meta[name="description"]');
      if (md) md.setAttribute("content", t("metaDesc"));
    } catch (e) {}
  }
}

function track(name, params) {
  try {
    if (window.ktbTrack) window.ktbTrack(name, params);
    else if (window.gtag) window.gtag("event", name, params);
  } catch (e) {}
}
function trackCalc(kind) {
  var sig = state.travel + "|" + state.tz + "|" + kind;
  if (sig === lastSig) return;
  lastSig = sig;
  var p = { result_kind: kind, tz_changed: state.tz !== DetectedTZ ? 1 : 0 };
  if (kind === "general") {
    p.days_ahead = Math.max(0, Math.round((state.instant - Date.now()) / 86400000));
  }
  track("ktx_calc_complete", p);
}

function showGeneral(c) {
  var res = document.getElementById("result"), exc = document.getElementById("excResult");
  exc.hidden = true; res.hidden = false;
  state.ex = null; state.openISO = c.openISO; state.openParts = c.openParts; state.instant = c.instant;
  state.kind = Date.now() >= c.instant ? "already" : "general";
  var opened = state.kind === "already";
  var openLong = fmtDateOnly(c.openParts.y, c.openParts.m, c.openParts.d);
  var travelP = parseISO(c.travel);
  var travelLong = fmtDateOnly(travelP.y, travelP.m, travelP.d);
  var tz = state.tz;
  document.getElementById("resK").textContent = opened ? t("resKAlready") : t("resK");
  document.getElementById("resBig").textContent = openLong;
  document.getElementById("resTimeB").textContent = R.general.openTimeKst || "07:00";
  document.getElementById("resTzK").textContent = t("resTzK") + " · " + cityOf(tz);
  document.getElementById("resTzBig").textContent = fmtMoment(c.instant, tz);
  document.getElementById("resTzAbbr").textContent = tzAbbr(c.instant, tz);
  var daysEl = document.getElementById("resDays"), clampEl = document.getElementById("resClamp"), noteEl = document.getElementById("resNote");
  var icsBtn = document.getElementById("icsBtn"), icsSub = document.getElementById("icsSub");
  if (opened) {
    daysEl.hidden = true; clampEl.hidden = true;
    noteEl.hidden = false;
    noteEl.textContent = t("resAlreadyP").replace("{when}", fmtMoment(c.instant, "Asia/Seoul"));
    icsBtn.hidden = true; icsSub.hidden = true;
  } else {
    noteEl.hidden = true;
    var dLeft = Math.max(1, Math.ceil((c.instant - Date.now()) / 86400000));
    daysEl.hidden = false;
    daysEl.textContent = dLeft <= 1 ? t("resToday") : t("resDays").replace("{n}", dLeft);
    if (c.clamped) {
      clampEl.hidden = false;
      clampEl.textContent = t("resClamp").replace("{travel}", travelLong).replace("{open}", openLong);
    } else clampEl.hidden = true;
    icsBtn.hidden = false; icsSub.hidden = false;
  }
  document.getElementById("copied").hidden = true;
}

function showExc(kind, ex, ref) {
  document.getElementById("result").hidden = true;
  document.getElementById("excResult").hidden = false;
  state.kind = kind; state.ex = ex || null; state.openISO = ""; state.openParts = null; state.instant = 0; state.ref = ref || null;
  var k = document.getElementById("excK"), big = document.getElementById("excBig"), body = document.getElementById("excBody");
  var a = document.getElementById("excNotice"), ct = document.getElementById("excContact");
  var alt = document.getElementById("altBox"), refBox = document.getElementById("refBox"), icsBtn = document.getElementById("excIcsBtn");
  var travelP = parseISO(state.travel);
  var travelLong = travelP ? fmtDateOnly(travelP.y, travelP.m, travelP.d) : "";
  state.travelLong = travelLong;
  refBox.hidden = true; icsBtn.hidden = true;
  hideSale();
  if (kind === "special") {
    k.textContent = t("seolK"); big.textContent = specialBig(ex); body.textContent = t("seolBody");
    a.href = ex.notice.urlEn || ex.notice.urlKo; a.textContent = t("seolNotice"); a.hidden = false;
    ct.textContent = "· " + t("seolContact");
    renderSale(ex.sale);
    document.getElementById("altH").textContent = t("altH");
    document.getElementById("altB").textContent = t("altBody");
    alt.hidden = false;
  } else if (kind === "postponed") {
    k.textContent = t("postK"); big.textContent = t("postBig"); body.textContent = t("postBody");
    a.href = ex.notice.urlEn || ex.notice.urlKo; a.textContent = t("postNotice"); a.hidden = false;
    ct.textContent = "";
    alt.hidden = true;
    if (ref && ref.openParts) {
      /* Reference only: the date the usual rule would give. KORAIL's notice overrides it. */
      state.openISO = ref.openISO; state.openParts = ref.openParts; state.instant = ref.instant;
      document.getElementById("refK").textContent = t("refK");
      document.getElementById("refBig").textContent = fmtDateOnly(ref.openParts.y, ref.openParts.m, ref.openParts.d) + " · " + (R.general.openTimeKst || "07:00") + " KST";
      document.getElementById("refTz").textContent = "= " + fmtMoment(ref.instant, state.tz) + " " + tzAbbr(ref.instant, state.tz) + " · " + cityOf(state.tz);
      document.getElementById("refNote").textContent = t("refNote");
      refBox.hidden = false;
      document.getElementById("excIcsLbl").textContent = t("icsBtnRef");
      icsBtn.hidden = false;
    }
  } else {
    k.textContent = t("pastK"); big.textContent = ""; body.textContent = t("pastBody");
    a.hidden = true; ct.textContent = ""; alt.hidden = true;
  }
  document.getElementById("copied2").hidden = true;
}

function render(fromUser) {
  var v = DATE.value || "";
  state.travel = v;
  state.tz = TZ.value || DetectedTZ;
  paintPeak();
  writeUrl();
  if (!v || !parseISO(v)) {
    document.getElementById("result").hidden = true;
    document.getElementById("excResult").hidden = true;
    return;
  }
  if (v < kstToday()) { showExc("past", null); if (fromUser) trackCalc("past"); return; }
  var c = calc(v);
  if (!c) return;
  if (c.kind === "special") { showExc("special", c.ex); if (fromUser) trackCalc("seollal"); return; }
  if (c.kind === "postponed") { showExc("postponed", c.ex, c.ref); if (fromUser) trackCalc("postponed"); return; }
  showGeneral(c);
  if (fromUser) trackCalc(state.kind);
}

/* ---------- calendar file (RFC 5545) ---------- */
function utcStamp(ms) {
  var d = new Date(ms);
  return d.getUTCFullYear() + pad2(d.getUTCMonth() + 1) + pad2(d.getUTCDate()) + "T" + pad2(d.getUTCHours()) + pad2(d.getUTCMinutes()) + pad2(d.getUTCSeconds()) + "Z";
}
function icsEsc(s) {
  return String(s).replace(/\\/g, "\\\\").replace(/;/g, "\\;").replace(/,/g, "\\,").replace(/\r?\n/g, "\\n");
}
function foldLine(line) {
  var enc = null;
  try { enc = new TextEncoder(); } catch (e) {}
  function blen(ch) { if (enc) return enc.encode(ch).length; var c = ch.charCodeAt(0); return c < 128 ? 1 : (c < 2048 ? 2 : 3); }
  var out = [], cur = "", len = 0, i, ch, b;
  for (i = 0; i < line.length; i++) {
    ch = line.charAt(i); b = blen(ch);
    if (len + b > 75) { out.push(cur); cur = " " + ch; len = 1 + b; }
    else { cur += ch; len += b; }
  }
  out.push(cur);
  return out.join("\r\n");
}
function buildICS() {
  var isRef = state.kind === "postponed";
  if (!(state.kind === "general" || (isRef && state.ref)) || !state.openISO || !state.openParts) return "";
  var p = state.openParts, tp = parseISO(state.travel);
  var travelLong = fmtDateOnly(tp.y, tp.m, tp.d);
  var startMs = state.instant, endMs = startMs + 15 * 60000, nowMs = Date.now();
  var local = fmtMoment(startMs, state.tz);
  var sum = (isRef ? t("icsSummaryRef") : t("icsSummary")).replace("{travel}", travelLong);
  var descTpl = isRef ? t("icsDescRef") : t("icsDesc");
  var desc = descTpl.replace("{travel}", travelLong).replace("{local}", local).replace("{tz}", state.tz + " " + tzAbbr(startMs, state.tz)).replace("{bookEn}", R.general.urlBookEn).replace("{bookKo}", R.general.urlBookKo).replace("{ruleEn}", R.general.urlRuleEn).replace("{noticeEn}", (state.ex && state.ex.notice && state.ex.notice.urlEn) || R.general.urlNoticeEn);
  var alarm = isRef ? t("icsAlarmRef") : t("icsAlarm");
  var lines = [
    "BEGIN:VCALENDAR",
    "VERSION:2.0",
    "PRODID:-//Korea Travel Bible//KTX booking open time//" + (lang === "en" ? "EN" : lang === "tw" ? "zh-Hant" : lang === "cn" ? "zh-Hans" : "JA"),
    "CALSCALE:GREGORIAN",
    "METHOD:PUBLISH",
    "BEGIN:VTIMEZONE",
    "TZID:Asia/Seoul",
    "BEGIN:STANDARD",
    "DTSTART:19700101T000000",
    "TZOFFSETFROM:+0900",
    "TZOFFSETTO:+0900",
    "TZNAME:KST",
    "END:STANDARD",
    "END:VTIMEZONE",
    "BEGIN:VEVENT",
    "UID:ktx-open-" + state.travel + "-" + utcStamp(nowMs) + "@koreatravelbible.com",
    "DTSTAMP:" + utcStamp(nowMs),
    "DTSTART:" + utcStamp(startMs),
    "DTEND:" + utcStamp(endMs),
    "SUMMARY:" + icsEsc(sum),
    "DESCRIPTION:" + icsEsc(desc),
    "LOCATION:" + icsEsc(t("icsRail")),
    "URL:" + R.general.urlBookEn,
    "BEGIN:VALARM",
    "ACTION:DISPLAY",
    "DESCRIPTION:" + icsEsc(alarm),
    "TRIGGER:-PT10M",
    "END:VALARM",
    "END:VEVENT",
    "END:VCALENDAR"
  ];
  var out = [];
  for (var i = 0; i < lines.length; i++) out.push(foldLine(lines[i]));
  return out.join("\r\n") + "\r\n";
}
function downloadICS() {
  var ics = buildICS();
  if (!ics) return;
  try {
    var blob = new Blob([ics], { type: "text/calendar;charset=utf-8" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url; a.download = "ktx-open-" + state.travel + ".ics";
    document.body.appendChild(a); a.click();
    setTimeout(function () { try { URL.revokeObjectURL(url); } catch (e) {} }, 5000);
    a.remove();
  } catch (e) { return; }
  track("ktx_ics_download", { result_kind: state.kind, days_ahead: Math.max(0, Math.round((state.instant - Date.now()) / 86400000)) });
}

/* ---------- share ---------- */
function shareLink() {
  var q = [];
  if (state.travel) q.push("date=" + encodeURIComponent(state.travel));
  if (state.tz) q.push("tz=" + encodeURIComponent(state.tz));
  return location.origin + location.pathname + (q.length ? "?" + q.join("&") : "");
}
function shareText(url) {
  if (state.kind === "general" || state.kind === "already") {
    var p = parseISO(state.travel);
    var travelLong = fmtDateOnly(p.y, p.m, p.d);
    var o = state.openParts;
    var openLong = o ? fmtDateOnly(o.y, o.m, o.d) : "";
    return t("shareTpl").replace("{travel}", travelLong).replace("{open}", openLong).replace("{url}", url);
  }
  var tp = parseISO(state.travel);
  var tl = tp ? fmtDateOnly(tp.y, tp.m, tp.d) : state.travel;
  var big = state.kind === "special" ? specialBig(state.ex) : state.kind === "postponed" ? t("postBig") : t("pastK");
  return t("shareExcTpl").replace("{travel}", tl).replace("{big}", big).replace("{url}", url);
}
function copyText(txt, inputEl) {
  try {
    if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(txt).catch(function () {}); return; }
  } catch (e) {}
  try { if (inputEl) { inputEl.focus(); inputEl.select(); document.execCommand("copy"); } } catch (e) {}
}
function doShare(boxId, inputId) {
  var url = shareLink();
  var txt = shareText(url);
  var box = document.getElementById(boxId), input = document.getElementById(inputId);
  input.value = url; box.hidden = false;
  /* 2026-12-31: count one ktx_share_click only after the outcome is known —
   * a cancelled share sheet (AbortError) is not a share. */
  function record(via) { track("ktx_share_click", { result_kind: state.kind, via: via }); }
  if (navigator.share) {
    try {
      navigator.share({ title: t("appName"), text: txt.replace(/\s*→\s*[^\s]+$/, ""), url: url })
        .then(function () { record("share"); })
        .catch(function (err) {
          if (err && err.name === "AbortError") return;
          copyText(txt, input);
          record("copy");
        });
      return;
    } catch (e) { /* fall through to copy */ }
  }
  copyText(txt, input);
  record("copy");
}

function writeUrl() {
  try {
    if (!window.history || !history.replaceState) return;
    var keep = [], extra = (location.search || "").replace(/^\?/, "").split("&"), i, p;
    for (i = 0; i < extra.length; i++) {
      p = extra[i];
      if (/^(utm_[^=]+|qa|internal|lang)=/.test(p)) keep.push(p);
    }
    if (state.travel) keep.push("date=" + encodeURIComponent(state.travel));
    if (state.tz) keep.push("tz=" + encodeURIComponent(state.tz));
    history.replaceState(null, "", location.pathname + (keep.length ? "?" + keep.join("&") : "") + location.hash);
  } catch (e) {}
}

function init() {
  var qDate = (location.search.match(/[?&]date=(\d{4}-\d{2}-\d{2})/) || [])[1] || "";
  var qTz = "";
  try { qTz = decodeURIComponent((location.search.match(/[?&]tz=([^&]+)/) || [])[1] || ""); } catch (e) {}
  if (qTz && !validTz(qTz)) qTz = "";
  state.tz = qTz || DetectedTZ;
  paint();
  buildTzOptions(state.tz);
  if (qDate && parseISO(qDate)) { DATE.value = qDate; state.travel = qDate; }
  render(false);
  DATE.addEventListener("change", function () { render(true); });
  TZ.addEventListener("change", function () { state.tz = TZ.value; render(true); });
  document.getElementById("icsBtn").addEventListener("click", downloadICS);
  document.getElementById("excIcsBtn").addEventListener("click", downloadICS);
  document.getElementById("shareBtn").addEventListener("click", function () { doShare("copied", "shareUrl"); });
  document.getElementById("excShareBtn").addEventListener("click", function () { doShare("copied2", "shareUrl2"); });
}

if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
else init();

window.__ktxOpen = {
  calc: calc, generalFor: generalFor, buildICS: buildICS, render: render, state: state, rules: R,
  getLang: function () { return lang; }, getDetectedTz: function () { return DetectedTZ; },
  setTz: function (z) { state.tz = z; buildTzOptions(z); render(false); },
  setDate: function (v) { DATE.value = v; render(false); }
};
})();
"""


def esc(s: str) -> str:
    return _html.escape(s, quote=False)


def head_for(lang: str, rules: dict) -> str:
    d = D[lang]
    alts = [("en", EN_URL), ("ja", JA_URL), ("zh-Hant", TW_URL), ("zh-Hans", CN_URL), ("x-default", EN_URL)]
    if lang == "en":
        canonical, ogimg, ogloc, htmllang = EN_URL, "ktb-og-en-1200x630.png", "en_US", 'lang="en"'
        ogalts = ["ja_JP", "zh_TW", "zh_CN"]
    elif lang == "tw":
        canonical, ogimg, ogloc, htmllang = TW_URL, "ktb-og-tw-1200x630.png", "zh_TW", 'lang="zh-Hant" data-lang-lock="tw"'
        ogalts = ["en_US", "ja_JP", "zh_CN"]
    elif lang == "ja":
        canonical, ogimg, ogloc, htmllang = JA_URL, "ktb-og-ja-1200x630.png", "ja_JP", 'lang="ja" data-lang-lock="ja"'
        ogalts = ["en_US", "zh_TW", "zh_CN"]
    else:  # cn — a zh-Hans page of its own, canonical on the cn host
        canonical, ogimg, ogloc, htmllang = CN_URL, "ktb-og-cn-1200x630.png", "zh_CN", 'lang="zh-CN" data-lang-lock="cn"'
        ogalts = ["en_US", "ja_JP", "zh_TW"]
    alt_html = "\n".join(
        f'<link rel="alternate" hreflang="{hl}" href="{href}">' for hl, href in alts
    )
    ogalt_html = "\n".join(
        f'<meta property="og:locale:alternate" content="{a}">' for a in ogalts
    )
    inlang = {"en": ["en", "ja", "zh-Hant", "zh-Hans"], "tw": ["zh-Hant"], "cn": ["zh-Hans"], "ja": ["ja"]}[lang]
    app_ld = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": d["appName"],
        "url": canonical,
        "description": d["metaDesc"],
        "applicationCategory": "TravelApplication",
        "operatingSystem": {"en": "Any (web browser)", "tw": "任何（網頁瀏覽器）", "cn": "任意（网页浏览器）", "ja": "任意（ウェブブラウザ）"}[lang],
        "inLanguage": inlang,
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"},
        "dateModified": LAST_MOD,
        "featureList": d["featureList"],
        "publisher": {"@type": "Organization", "name": "Korea Travel Bible" if lang in ("en", "ja") else ("首爾攻略" if lang == "tw" else "首尔攻略")},
    }
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "inLanguage": inlang[0],
        "mainEntity": [
            {"@type": "Question", "name": d[f"faq{i}q"], "acceptedAnswer": {"@type": "Answer", "text": d[f"faq{i}a"]}}
            for i in (1, 2, 3, 4)
        ],
    }
    j_esc = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!DOCTYPE html>
<html {htmllang}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#fff7f2">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>{esc(d['metaTitle'])}</title>
<meta name="description" content="{esc(d['metaDesc'])}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/icons/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">
<link rel="manifest" href="/manifest.json">
<link rel="stylesheet" href="/assets/ktb-ds.css?v={V}">
<link rel="stylesheet" href="/assets/ktb-tabbar.css?v={V}">
<link rel="canonical" id="canonical" href="{canonical}">
{alt_html}
<meta property="og:title" content="{esc(d['ogTitle'])}">
<meta property="og:description" content="{esc(d['ogDesc'])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="https://koreatravelbible.com/assets/og/{ogimg}">
<meta property="og:locale" content="{ogloc}">
{ogalt_html}
<meta property="og:site_name" content="{esc(d['siteName'])}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{esc(d['ogTitle'])}">
<meta name="twitter:description" content="{esc(d['ogDesc'])}">
<script type="application/ld+json">{j_esc(app_ld)}</script>
<script type="application/ld+json">{j_esc(faq_ld)}</script>
<style>{STYLE}</style>
</head>
"""


def lang_links(active: str) -> str:
    rows = [
        ("en", "EN", EN_URL),
        ("ja", "日本語", JA_URL),
        ("tw", "繁體", TW_URL),
        ("cn", "简体", CN_URL),
    ]
    out = []
    for code, label, href in rows:
        cur = ' aria-current="page"' if code == active else ""
        out.append(f'      <a href="{href}" data-lang="{code}" data-l="{code}"{cur}>{label}</a>')
    return "\n".join(out)


def build_page(lang: str, rules: dict) -> str:
    page_lang = lang
    if page_lang == "tw":
        tdict = {"tw": D["tw"], "en": D["en"]}
        lock = '"tw"'
    elif page_lang == "cn":
        # zh-Hans page of its own: the served HTML is already Chinese (title,
        # description, h1, body, banner, buttons, .ics labels). The ktb-cn worker
        # serves this file at cn.koreatravelbible.com/tools/ktx-open/. No English
        # fallback dictionary rides along in the script — every key exists in cn.
        tdict = {"cn": D["cn"]}
        lock = '"cn"'
    elif page_lang == "ja":
        # Japanese page of its own: the served HTML is already Japanese (title,
        # description, h1, body, banner, buttons, .ics labels). The script carries
        # only the ja dictionary — every key exists in ja.
        tdict = {"ja": D["ja"]}
        lock = '"ja"'
    else:  # shared EN page
        tdict = {"en": D["en"]}
        lock = "null"
    body = BODY
    d = D[lang]
    body = body.replace("@@LANGLINKS@@", lang_links(lang))
    body = body.replace("@@V@@", V)
    for k, v in d.items():
        if isinstance(v, str):
            body = body.replace("@@" + k + "@@", esc(v))
    # notice / source URLs come from the rules JSON, never from the template
    ex_by_id = {e.get("id"): e for e in rules.get("exceptions", [])}
    seol_n = (ex_by_id.get("seollal-2027") or {}).get("notice") or {}
    post_n = (ex_by_id.get("after-2027-02-19") or {}).get("notice") or {}
    url_tokens = {
        "@@peakNoticeUrl@@": seol_n.get("urlEn") or seol_n.get("urlKo") or "",
        "@@srcGuideUrl@@": rules["general"].get("urlRuleEn", ""),
        "@@srcSeolUrl@@": seol_n.get("urlEn") or seol_n.get("urlKo") or "",
        "@@srcSeolSchedUrl@@": seol_n.get("urlScheduleKo") or seol_n.get("urlKo") or "",
        "@@srcPostUrl@@": post_n.get("urlEn") or post_n.get("urlKo") or "",
    }
    for k, v in url_tokens.items():
        body = body.replace(k, _html.escape(v, quote=True))
    assert "@@" not in body, re.findall(r"@@[a-zA-Z0-9_]+@@", body)[:10]
    rules_js = json.dumps(rules, ensure_ascii=False).replace("</", "<\\/")
    t_js = json.dumps(tdict, ensure_ascii=False).replace("</", "<\\/")
    script = SCRIPT.replace("__RULES__", rules_js).replace("__T__", t_js).replace("__LOCK__", lock)
    body = body.replace("__SCRIPT__", script)
    page = head_for(lang, rules) + body
    if page_lang == "cn":
        # cn/ pages stay free of the ktb-lang-link helper (scripts/strip_lang_links.py:
        # SCRIPT_FREE = cn/), so the language bar is plain static links. Keep the
        # builder's output identical to what that pass leaves behind.
        page = re.sub(r' data-lang="[a-z]+"', '', page)
        page = page.replace(f'<script src="/assets/ktb-lang-link.js?v={V}" defer></script>\n', '')
    return page


SITEMAP_ALTS = (
    f'    <xhtml:link rel="alternate" hreflang="en" href="{EN_URL}"/>\n'
    f'    <xhtml:link rel="alternate" hreflang="ja" href="{JA_URL}"/>\n'
    f'    <xhtml:link rel="alternate" hreflang="zh-Hant" href="{TW_URL}"/>\n'
    f'    <xhtml:link rel="alternate" hreflang="zh-Hans" href="{CN_URL}"/>\n'
    f'    <xhtml:link rel="alternate" hreflang="x-default" href="{EN_URL}"/>\n'
)


def sitemap_block(loc: str) -> str:
    return (
        "  <url>\n"
        f"    <loc>{loc}</loc>\n"
        f"    <lastmod>{LAST_MOD}</lastmod>\n"
        "    <changefreq>monthly</changefreq>\n"
        "    <priority>0.85</priority>\n"
        f"{SITEMAP_ALTS}"
        "  </url>\n"
    )


def update_sitemap(text: str) -> str:
    # drop our three entries if a previous build added them, then re-insert after the last
    # /tools/ <url> block so the cluster stays in one place.
    for loc in (EN_URL, TW_URL, JA_URL):
        text = re.sub(r"  <url>\n    <loc>" + re.escape(loc) + r"</loc>.*?  </url>\n\n?", "", text, flags=re.S)
    blocks = list(re.finditer(r"  <url>\n    <loc>https://koreatravelbible\.com/(?:tw/|ja/|es/)?tools/[^<]+</loc>.*?  </url>\n", text, flags=re.S))
    ins = blocks[-1].end() if blocks else len(text)
    return (text[:ins].rstrip("\n") + "\n\n" + sitemap_block(EN_URL) + "\n"
            + sitemap_block(TW_URL) + "\n" + sitemap_block(JA_URL) + "\n" + text[ins:].lstrip("\n"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()

    rules = json.loads(RULES_PATH.read_text(encoding="utf-8"))
    # dictionary key sets must match across languages
    k_en = set(D["en"])
    for l in ("tw", "cn", "ja"):
        miss = k_en - set(D[l])
        extra = set(D[l]) - k_en
        assert not miss and not extra, (l, miss, extra)

    targets = {
        ROOT / "tools/ktx-open/index.html": build_page("en", rules),
        ROOT / "tw/tools/ktx-open/index.html": build_page("tw", rules),
        ROOT / "cn/tools/ktx-open/index.html": build_page("cn", rules),
        ROOT / "ja/tools/ktx-open/index.html": build_page("ja", rules),
    }
    sm_path = ROOT / "sitemap.xml"
    sm_old = sm_path.read_text(encoding="utf-8")
    sm_new = update_sitemap(sm_old)

    changed = []
    for path, content in targets.items():
        old = path.read_text(encoding="utf-8") if path.exists() else None
        if old != content:
            changed.append(str(path.relative_to(ROOT)))
            if not a.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
    if sm_old != sm_new:
        changed.append("sitemap.xml")
        if not a.check:
            sm_path.write_text(sm_new, encoding="utf-8")

    # title / description length guard (seo_check.py: 60 / 160)
    for l in ("en", "tw", "cn", "ja"):
        assert len(D[l]["metaTitle"]) <= 60, (l, len(D[l]["metaTitle"]), D[l]["metaTitle"])
        assert len(D[l]["metaDesc"]) <= 160, (l, len(D[l]["metaDesc"]), D[l]["metaDesc"])

    if a.check:
        for c in changed:
            print("would change:", c)
        print("build_ktx_open --check:", "clean" if not changed else f"{len(changed)} file(s) differ")
        return 1 if changed else 0
    for c in changed:
        print("wrote:", c)
    print("build_ktx_open: OK", f"({len(changed)} changed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
