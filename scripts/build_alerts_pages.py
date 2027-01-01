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

On 16 December the same seam opened the other way. The 04:10 pass rebuilt all five
pages and the feed with a fresh 04:19 stamp, but hub/data/today-alerts.json still
said 2026-12-15 and still carried the two rows that had expired at midnight — so
the page told readers that Jagalchi market was shut (it had reopened at 05:00 that
morning) and that Darangswi Oreum opened "tomorrow" (it opened that morning), and
left out the one place that was shut: #101 Jamae Guksu, the Jeju noodle house on
its regular Wednesday. Nothing noticed, because the stamp comes from the clock and
the words come from this file. The row is not a hand edit to skip, it is the day's
fact: #22 and #108 came out, #101 went in with its Wednesday closure and its 17
December reopening, #51 Seoul Brewery's 17 December private-rental closure joined
them, Asiana's deadline moved into today (16 December, 18:00), and the Christmas
list of 18 Seoul places stays. Seoul's weather turned wet: rain 6 °C / 4 °C, 99%.

What changed in this build because of it: `alerts_data_guard()` at the top of
main(). The data file's own `meta.updated` is the record of the day a person
reconciled the issue, so the build now refuses (exit 1) to stamp a page for a day
the data has not been reconciled for, or to ship while a row's window has already
closed, or while an alert is missing one of its five languages. A clock alone can
move the date on a page; it must not be able to move it past the facts.

On 17 December the row that had been the heads-up came due. The one place of the
109 shut today is #51 Seoul Brewery Seongsu, closed all floors for a private
rental and back at 12:00 on the 18th (the Hapjeong taproom trade as usual), and
#101 Jamae Guksu opened again at 09:00 in Jeju City after its regular Wednesday,
so its one-day row went out and the page now leads with the brewery and the day
Asiana turns into Korean Air: the 16 December mileage deadlines have closed and
the live part is the 38-hour freeze from 00:00 today to 14:00 on the 18th. Seoul
moved from rain to a grey day — drizzle before dawn, dry from late morning, 6/3 °C,
clear overnight — and the banner chip carries the same 6/3 °C.

On 18 December the temporary closure ran out the other way: the week's one shut
place, #51 Seoul Brewery Seongsu, reopens at 12:00 after its Thursday rental, and
nothing else in the checked 109 publishes a closing day for a Friday — so the
lead had to stop saying "a Seoul brewery is shut all day" or the page would have
carried yesterday's fact under today's stamp. It now leads with nothing being
closed, the Seoul Plaza ice rink opening at 10:00 and the last day of the Asiana
switch at 14:00. Seoul is dry and cold, 4/−3 °C. The day-specific fields are in
the DAY_COPY block below the five editions, so the next morning's edit touches
one place and a row name that no longer exists fails loudly instead of shipping.

On 19–20 December the issue turned over to the closing-day ledger: the 19th had
no regular Saturday closure and Jinju-jip's Kakao Christmas closing joined the
ledger; the 20th was the third Sunday — Tongin Market shut as a whole market and
seven Sunday closers went with it. On the 21st, Monday, the ledger's Monday row
is what the page leads with: #41 Yukhoe Jamaejip, #61 Deoksugung and #78 Leeum
close (all back Tuesday), while Tongin Market's street and shops are open and
only its coin lunchbox cafe and coin sale shut every Monday. Monday hours — the
National Museum to 17:30, MMCA Seoul to 18:00, N Seoul Tower 10:00–22:30 on
weekdays, Jongmyo timed tours only — are said explicitly, and the week leads on
to Gyeongbokgung and Jongmyo closing on Tuesday, Jamae Guksu on Wednesday and
the Christmas list on Friday. Seoul is mostly clear, −6/3 °C, with a few flurries
around 16:00 (41%); Tuesday turns milder and mostly cloudy, 6/0 °C.

On 22 December, Tuesday, the ledger's Tuesday row leads: #14 Gyeongbokgung and
#67 Jongmyo close (both back Wednesday at 09:00, last entry 16:00 and 16:30).
Deoksugung, Leeum and Yukhoe Jamaejip are back after Monday, and #22 Jagalchi
Market in Busan is open because 22 December is the fourth Tuesday — it closes on
the 1st, 3rd and 5th Tuesdays, next on 29 December. Tuesday hours — the National
Museum to 17:30, MMCA Seoul to 18:00, N Seoul Tower 10:00–22:30 on weekdays,
Seoul Sky 10:30–22:00 — are said explicitly, and the week leads on to Jamae Guksu
closing on Wednesday, the last temporary taxi stands on Thursday 24, the
Christmas list on Friday 25, the Gwangalli drone show on Saturday 26, the seven
Sunday closers on Sunday 27, and Yukhoe Jamaejip, Deoksugung and Leeum closing on
Monday 28. Seoul is partly cloudy, −1/6 °C, no precipitation, with a cloudier and
milder 8/2 °C on Wednesday (36%).

On 23 December, Wednesday, the ledger's Wednesday row leads: #101 Jamae Guksu
in Jeju closes every Wednesday and is back Thursday at 09:00. The other 108 are
open, Gyeongbokgung (09:00–17:00) and Jongmyo (09:00–17:30) are back after
Tuesday, the National Museum (09:30–21:00) and MMCA Seoul (10:00–21:00) keep
their Wednesday night hours, and Taejongdae's free shuttle runs again (09:30–17:30).
Jagalchi Market is open and next closes on the fifth Tuesday, 29 December. Seoul
is drizzly, 1/8 °C, 43% chance of rain, clearing overnight; Thursday is cloudy at
5/−1 °C and Christmas Day is cold at 2/−10 °C.

On 24 December, Thursday, the ledger's Thursday row is empty: none of the checked 109
closes, and #101 Jamae Guksu in Jeju is back at 09:00 after its Wednesday. The day's one
scheduled specificity is #67 Jongmyo, which runs timed tours only on Monday, Thursday
and Friday (Korean 09:20–16:20 every 20 minutes, 50-minute guided tour, 200 a tour;
English 10:00, 12:00, 14:00, 16:00). Thursday hours: Gyeongbokgung 09:00–17:00, the
National Museum 09:30–17:30, MMCA Seoul 10:00–18:00, N Seoul Tower 10:00–22:30 with the
cable car running to 24:00 tonight (rest of the observatory closure notice unchanged),
Seoul Sky 10:30–22:00; Taejongdae's shuttle runs 09:30–17:30 and there is no Gwangalli
drone show today. Tonight is the last night of the temporary taxi stands (23:30–01:00).
Christmas Day, Friday 25, is tomorrow: Jinju-jip closes and six places keep special hours
(#40 11:00–20:00, #49 11:00–21:00, #62 11:00–16:00, #67 09:00–17:30 last entry 16:30, #69
09:00–22:00, #104 06:00–24:00). Seoul is mostly cloudy, 0/6 °C, no precipitation
(sunrise 07:44, sunset 17:18); Christmas Day turns colder at 2/−10 °C.

On 25 December, Christmas Day, the ledger's holiday row leads: #53 Jinju-jip in
Yeouido is the one place of the checked 109 shut today (closed every Sunday and
on public holidays; back Saturday 10:00–19:00), so the issue stops being calm.
Six places keep special Christmas hours (#40 11:00–20:00, #49 11:00–21:00, #62
11:00–16:00, #67 09:00–17:30 last entry 16:30, #69 09:00–22:00, #104 06:00–24:00)
and 18 Seoul places publish the day as open. Jongmyo opens on its general-viewing
hours, not on the Monday/Thursday/Friday timed tours, because a public holiday is
a general-viewing day — the Kakao listing's 18:00 is not used. Gyeongbokgung
09:00–17:00 (last entry 16:00), Deoksugung 09:00–21:00 (last entry 20:00), the
National Museum 09:30–17:30 (last entry 17:00), MMCA Seoul 10:00–18:00, N Seoul
Tower 10:00–23:00, Seoul Sky 10:30–23:00, Coex Aquarium 10:00–20:00 (last entry
19:00); Taejongdae's shuttle runs 09:30–17:30 and there is no Gwangalli drone show
today. The DDP facade is extended to 23:00 on 25 and 26 December and the
Gwanghwamun market runs 17:30–22:30. Seoul is mostly clear, −11/3 °C, no
precipitation (sunrise 07:44, sunset 17:19); Saturday turns colder at −7/−14 °C
and Sunday brings snow (−2/−11 °C, 51%). The week ahead leads to the Saturday 26
drone show, the seven Sunday closers on 27, Yukhoe Jamaejip·Deoksugung·Leeum on
28, Gyeongbokgung·Jongmyo·Jagalchi Market on 29, Jamae Guksu on 30, and the
Gwangalli countdown on 31.

On 26 December, Saturday, the ledger's Saturday row is empty: none of the checked
109 closes, so the issue returns to calm. Jinju-jip is back at 10:00–19:00 after
its holiday closure (closed again tomorrow, Sunday). The Gwangalli Beach drone
show flies tonight at 19:00 and 21:00 ("Santa and Friends, Mission Clear!", 1,100
drones). The National Museum of Korea opens 09:30–21:00 for its Saturday night
opening and MMCA Seoul 10:00–21:00 on the museum's own Saturday hours (the top
Kakao match is a different place — its 10:30–18:30 is not used). Jongmyo runs
general viewing 09:00–17:30 (last entry 16:30); Saturday is not a timed-tour day.
Gyeongbokgung 09:00–17:00 (last entry 16:00), Deoksugung 09:00–21:00, N Seoul
Tower 10:00–23:00, Seoul Sky 10:30–23:00, Coex Aquarium 10:00–20:00 (last entry
19:00), DDP 10:00–20:00; Taejongdae's shuttle 09:30–17:30. The DDP media-facade
extension to 23:00 ends tonight. Gwanghwamun lights 18:00–23:00 with the market
17:30–22:30 tonight; Cheonggyecheon lanterns 18:00–23:00; Seoul Plaza ice rink
10:00–00:30. Seoul: clear, −13/−6 °C, no precipitation (sunrise 07:45, sunset
17:19); Sunday snow −2/−11 °C (39%), Monday flurries 2/−3 °C (35%). Tomorrow
Sunday 27: seven places close (#1, #10, #38, #39, #49, #53, #102); 1 January:
#13, #53, #66, #78, #81 close. 105 of the 109 pins were re-read this morning (the
four street-level anchors #23, #29, #52, #76 keep their weekly date). The
Christmas Day row retired after its 25 December end date.

Also on 26 December the KDCA notice of 24 December was updated: its attachment
is now the Q1 2027 list (file 270101, posted 26 December), so the five editions'
KDCA notice no longer says the general Quarantine Inspection Area list is not
yet published (P3-ALERT-KDCA-ATTACH-STALE). The notice carries the published
counts — Asia & Middle East 42, Africa 54, the Americas & Oceania 57, Europe 18
countries and territories (171) — and the Q-CODE rule the notice states. The
same day the P1 got its own guard: each DAY_COPY edition names the day its
words were written for in a `for` field, and day_copy_guard() refuses the build
(exit 1) when that date is not the stamp date and the hub/data/today-alerts.json
meta.updated date — the check alerts_data_guard() could not make, because the
data file had already moved to 26 December while DAY_COPY still told the
Christmas Day story.

Also on 26 December, at 18:54 KST, the chairman asked for the day's urgent Jeju item:
the KMA heavy snow warning for the Jeju highlands (special report 12-123, issued
17:40, effective 17:30) and the Jeju International Airport cancellations (16:00
report: 66 of 504 flights cancelled, 143 of 232 delayed, 33 of 44 on the three
Honam routes; strong-wind and windshear warnings extended to 08:00 on 27 December;
Road 1100, Road 5·16 and the Hallasan trails closed). It is the first block of the
five editions (JEJU_NOTICES, wired into PAGES after DAY_COPY), the two sources are
prepended to each edition's src list (JEJU_SRC), and the same facts lead
hub/data/today-alerts.json as priority -2 so the home line and the feed carry
them too. Delete or refresh it when the warnings lift.

On 27 December, Sunday, the ledger's Sunday row leads: the six Sunday closers shut
(#1 Euljiro Golden Pork Belly Alley, #10 Namdaemun Market, #39 Yangdaejang,
#49 Daesong Galbi, #53 Jinju-jip, #102 Kim Hee-seon Jeju Momguk), so the issue stops being
calm. Manseon Hof (#38) is NOT one of them: the Sunday closing the 04:20 pass read for it came
from the Gangnam branch of the same name (Kakao 659317471), not the Euljiro main shop
(원조만선호프 노가리체인본점, Kakao 8332362, no regular closing day, open 12:00–05:00 daily) —
corrected at 11:00 from the weekly fact-check (P1). Tongin
Market is open 11:00–16:00 because 27 December is the fourth Sunday (the market shuts as a
whole only on the third Sunday, next 17 January). Sunday hours: National Museum 09:30–17:30
(last entry 17:00), MMCA Seoul 10:00–18:00 (the top Kakao match is another place), Jongmyo
general viewing 09:00–17:30 (last entry 16:30), Gyeongbokgung 09:00–17:00 (last entry 16:00),
Deoksugung 09:00–21:00 (last entry 20:00), Coffee Hanyakbang 11:00–20:00, N Seoul Tower
10:00–23:00, Seoul Sky 10:30–22:00, Coex Aquarium 10:00–20:00 (last entry 19:00), DDP
10:00–20:00. The Han River Christmas Market at Ttukseom is on its last day (14:00–21:00); the
DDP facade extension ended on 26 December. Seoul: snow, −12/−1 °C, 48% (sunrise 07:45, sunset
17:20); Monday snow 0/−5 °C (40%), Tuesday mostly clear 1/−7 °C. The week ahead: 28th Yukhoe
Jamaejip, Deoksugung and Leeum plus Tongin's lunchbox cafe; 29th Gyeongbokgung, Jongmyo and
Jagalchi Market (fifth Tuesday); 30th Jamae Guksu, with the National Museum and MMCA Seoul
night opening to 21:00; 31st no closure, the Gwangalli countdown 23:50; 1 January DDP,
Jinju-jip, National Museum, Leeum and MMCA Seoul close, plus The Hyundai Seoul, the
Heuinyeoul centre and the N Seoul Tower observatory. 105 of the 109 pins were re-read this
morning (the four street-level anchors #23, #29, #52, #76 keep their weekly date). The Jeju
block was refreshed for the KMA 12-126 report (02:40) and the airport's 02:03 board: heavy
snow warning for the highlands, no cancellations or delays forecast.

At 09:00 the same morning the KMA issued special report 12-301: a heavy snow advisory for western
Jeju City and western Seogwipo (all of Jeju now under a snow alert), the strong-wind advisory
lifted for the highlands and Seogwipo south, east and mid-mountain, and a wind-wave notice change
for the outer south-eastern and south-western seas (lift expected 28 December, 15:00–18:00). The
Jeju block, its two source rows and the Jeju rows of the day copy were refreshed to the 09:00
report, the airport weather of 09:00 (sleet, north-west 13 kt, visibility over 10 km, strong-wind
warning to 15:00 and windshear warnings to 19:00), the 08:10 snow bulletin (deepest fresh snow
Sajebi 28.8 cm, Samgakbong 27.9 cm, Pyoseon 9.9 cm, Hannam 9.0 cm) and the morning reports (26
domestic flights cancelled by 08:07, two international departures cancelled, 28 island ferries
suspended at 08:26, Road 1100, 5·16 and 1st Sanrok closed, all seven Hallasan trails shut).

At 10:00 the KMA issued special report 12-302: it lifted the cold-wave warning and the
cold-wave advisory across Seoul, Incheon and Gyeonggi (effective 10:00), issued a heavy snow
advisory for the five West Sea islands and dry-air advisories for Gangwon and Gyeongbuk, and
lifts the wind-wave advisory at 12:00. A preliminary special report 12-63 (10:00) gives a
heavy snow preliminary advisory for Gyeonggi (Gimpo, Dongducheon, Yangju, Paju north-east,
north-west and south) and Incheon (Ganghwa) on 27 December 15:00–18:00 and for Gyeonggi
(Yeoncheon, Pocheon, Gapyeong) and Gangwon (Cheorwon, Hwacheon) 18:00–24:00. METRO_NOTICES
sits above the Jeju block on all five editions, its two source rows lead the src list
(METRO_SRC), and the day copy's sub, status and action rows carry the lift and the snow
timing. The Jeju block stays as written for the 09:00 report.

At 12:00 the KMA issued special report 12-303: the heavy snow warning for the Jeju highlands was
lowered to a heavy snow advisory and the strong-wind advisory lifted for the rest of Jeju (Chuja
Islands, Jeju City west, north, east and mid-mountain, Seogwipo west), with the wind-wave advisory
for the south-east middle open sea lifted at 13:00. At 12:10 special report 12-304 issued a heavy
snow advisory for Incheon (Ongjin) and lifted the one for Gunsan Eocheongdo. METRO_NOTICES leads
with the Ongjin advisory, JEJU_NOTICES with the 12:00 downgrade, and both blocks carry the 12:00
airport observation (mostly cloudy, 4.4 °C, NW 15 kt, visibility 10 km+, ceiling 3,000 ft;
strong-wind warning to 15:00, windshear to 19:00) and today's 505-flight plan.

At 13:00 the KMA issued special report 12-305: a heavy snow advisory for Incheon (Yeongjong — the
Incheon International Airport area) and Gyeonggi (Ansan), effective 13:00, and lifted the heavy snow
warning for Yeonggwang Nakwol-myeon and the heavy snow advisory for Mokpo, Sinan (except
Heuksan-myeon), Jindo and northern Muan (Jeonnam-Gwangju Unified City). METRO_NOTICES leads with the
Yeongjong–Ansan advisory (KMA 12-305, with the airline and Incheon Airport check), its source row
lead is refreshed (METRO_SRC), and the day copy's sub, status, go and action rows carry the 13:00
advisory. The Jeju block stays as written for the 12:00 report.

At 13:30 the day's live airport block was added above the status box: one section comparing Incheon
(ICN/RKSI), Gimhae (PUS/RKPK) and Jeju (CJU/RKPC) — the aerodrome weather read at 13:28–13:30 KST
(snow −3.9 °C at Incheon, clear 1.0 °C at Gimhae, rain 2.8 °C at Jeju), nowboarding.kr's live Incheon
board (585 departures, 260 delayed, 3 cancelled at 13:29; 589 arrivals, 125 delayed, 1 cancelled at
13:30; the tracker has no such board for Gimhae or Jeju), each airport's forecast caution windows
(Incheon 15:00–16:00, 17:00–19:00, 20:00–01:00 and 02:00–05:00; Jeju 14:00 rain and 15:00–23:00
rain/sleet; Gimhae none), and KMA's short-term outlook 12-53 (2–7 cm, 1–3 cm an hour 15:00–18:00 and
03:00–06:00). AIRPORT_LIVE and AIRPORT_SRC carry the block; refresh or delete when the windows pass.

At 14:00 the KMA issued special report 12-306: the heavy snow advisory was lifted for
Jeju Island (Jeju City west, Jeju City north, Seogwipo west), while heavy snow advisories
remain for five districts (Jeju highlands, Jeju City mid-mountain, Seogwipo mid-mountain,
Seogwipo east, Seogwipo south). JEJU_NOTICES leads with the 14:00 lift, its source row is
refreshed (JEJU_SRC), the airport observation is refreshed to 14:00 (rain, 4.2 °C), and the
day copy's Jeju sentences carry the lift.

At 15:35 the 13:30 KST delay and cancellation counts passed the two-hour TTL and were
withdrawn from the airport block (the third bring-down rule): AIRPORT_LIVE and AIRPORT_SRC now
carry the expired notice, the official airport links (airport.kr / airport.co.kr), the fresh
aerodrome observations read 15:00–15:30 KST (Incheon snow −3.1 °C, Gimhae clear 2.0 °C, Jeju
sleet 3.3 °C), the forecast caution windows (Incheon 15:00–16:00, 17:00–19:00, 20:00–01:00 and
02:00–05:00; Jeju windshear and strong-wind warnings to 19:00) and no live flight-board counts.
The nowboarding.kr source rows are removed.

At 15:30 the KMA issued special report 12-310: a heavy snow advisory for Incheon
(southern Incheon, northern Incheon) at 15:30 — the mainland districts of Incheon city.
METRO_NOTICES leads with the 15:30 advisory, its source rows are refreshed (METRO_SRC:
12-310 and the 16:00 warning table), and the day copy's sub, status, go and action rows
carry the 15:30 advisory. The Jeju block's airport observation is refreshed to the 16:00
amo.go.kr reading (rain, 4.4 °C; two-way windshear and strong-wind warnings to 19:00)
and the Jeju source rows match.

At 16:00 the KMA issued special report 12-312: a heavy snow advisory for Chungnam
(Dangjin), out of the tracked regions, and the lift of the heavy snow advisory for
Jeju Island (Seogwipo south, Seogwipo east) at 16:00. At 16:20 special report
12-313 issued a heavy snow advisory for Gyeonggi (Bucheon, Goyang, southern Paju)
at 16:20 — the last part of the 10:00 preliminary list raised to an advisory.
METRO_NOTICES leads with the 16:20 advisory and JEJU_NOTICES with the 16:00 lift
(three districts remain), their source rows are refreshed (METRO_SRC 12-313·12-312,
16:20 warning table; JEJU_SRC 12-312), and the day copy's sub, status, go and
action rows carry both.

At 17:00 the KMA issued special report 12-314: a heavy snow advisory for Seoul
(south-west Seoul) and Gyeonggi (Gwangmyeong, Siheung) effective 17:00, and it
lifts the wind-wave advisory for the south-east southern inner sea at 18:00 and
issues one for the north-west central inner sea at 19:00 (sea only, out of the
tracked types). At 17:10 special report 12-315 issued a heavy snow advisory for
Gyeonggi (Suwon) effective 17:10 and lifted the one for Chungnam (Dangjin), out
of the tracked regions. METRO_NOTICES leads with the 17:00 and 17:10 advisories,
METRO_SRC carries 12-315 and 12-314 and the 17:10 warning table, and the day
copy's sub, status, go and action rows carry both.

At 17:40 the KMA issued special report 12-316: a heavy snow advisory for Seoul except
south-west Seoul (south-east, north-east and north-west Seoul) — all of Seoul is now
under a heavy snow advisory — and at 17:50 special report 12-317 lifted the heavy
snow advisory for Incheon (Ongjin) and the five West Sea islands. METRO_NOTICES leads
with 17:40 and 17:50, METRO_SRC carries 12-317 and 12-316 and the 17:50 warning table,
the day copy's sub, status, go and action rows carry both, and the Ongjin row is now
the lift record.

At 18:30 the KMA issued special report 12-318: the heavy snow advisory lifted at
18:30 for Gyeonggi (Ansan, Siheung, Hwaseong) and Incheon (southern Incheon).
The 18:00 preliminary report 12-64 gives a heavy snow preliminary advisory for
tonight (18:00–24:00): Gyeonggi (Dongducheon, Yeoncheon, Pocheon, Gapyeong,
Yangju, north-east and north-west Paju) and Gangwon (Cheorwon, Hwacheon) — the
late-afternoon slot for Dongducheon, Yangju and north-east and north-west Paju
in the 10:00 report 12-63 was extended to tonight. The 18:10 weather information
12-71 gives 24-hour fresh snow at 18:00 (Deokjeokbuk-ri 11.2 cm, Boleumdo 6.4,
Bupyeong 5.7, Guro 5.0, Samgakbong 22.5). METRO_NOTICES leads with 18:30,
METRO_SRC carries 12-318 and 12-64, and the day copy's sub, status, go and
action rows carry the lift and the unified tonight window. Same commit: the
light guide's stale dates came down (P3-ALERTS-PAST-GUIDE) — the temporary taxi
stands (17, 18 and 24 December) and the meter crackdown (to 26 December) were
removed from the status box, the hour-by-hour timeline, the Getting-home list
and its FAQ answer in all five editions.

At 19:10 the KMA issued special report 12-319: a heavy snow advisory for Gyeonggi
(Yangpyeong east, Yangpyeong west); 12-320 (19:20) added Gangwon (Hongcheon and
Inje highlands), outside the tracked regions; and 12-321 (19:30) lifted the heavy
snow advisory for Seoul, Incheon (Ganghwa, Yeongjong, northern Incheon) and
Gyeonggi (Gwangmyeong, Bucheon, Gimpo, Goyang, Suwon, southern Paju) — no heavy
snow advisory remains in Seoul or Incheon, and in Gyeonggi only Yangpyeong. The
19:30 warning table lists heavy snow advisories only for Gyeonggi (Yangpyeong east
and west) 19:10, Gangwon (Hongcheon and Inje highlands) 19:20 and three Jeju
districts; preliminary report 12-64 still runs tonight 18:00–24:00. METRO_NOTICES
leads with 19:10 and 19:30, METRO_SRC carries 12-321·12-320·12-319 and the 19:30
table, the day copy's sub, status, go and action rows carry the lift, and the
airport block and the Jeju notice take the 19:00–19:30 readings.

At 20:30 the KMA issued special report 12-323, lifting the heavy snow advisory
for Gyeonggi (Yangpyeong east, Yangpyeong west) — no heavy snow advisory is now
in effect in Seoul, Incheon or Gyeonggi (the capital area: 0). 12-322 (20:00)
raised Gangwon (Cheorwon, Hwacheon, Yanggu plain) to an advisory and 12-324
(21:00) issued one for Jeonbuk (Sunchang), both outside the tracked regions;
the preliminary report 12-64 now lists only Gyeonggi (Dongducheon, Yeoncheon,
Pocheon, Gapyeong, Yangju, north-east and north-west Paju) for tonight
18:00–24:00. The 21:00 warning table leaves heavy snow advisories for Gangwon
(Hongcheon·Inje highlands 19:20; Cheorwon·Hwacheon·Yanggu plain 20:00), Jeonbuk
(Sunchang 21:00) and three Jeju districts. METRO_NOTICES / METRO_SRC / DAY_COPY
(x5) lead with the 20:30 lift and the capital-area zero; the airport block and
the Jeju notice take the 21:00–21:30 readings (ICN 21:30 mostly cloudy 1.5 °C;
PUS 21:00 clear −2.0 °C; CJU 21:00 rain 5.4 °C, windshear to 00:00 on 28 Dec and
strong wind extended to 00:00 on 28 Dec).

    python3 scripts/build_alerts_pages.py            # write the five pages + feed + redirect
    python3 scripts/build_alerts_pages.py --check    # verify the files on disk, write nothing
    python3 scripts/build_alerts_pages.py --check-fresh  # exit 3 if the page is not stamped today
    python3 scripts/build_alerts_pages.py --checked-at 2026-12-14T07:40+09:00  # pin the stamp

What the build refuses (exit 2): a <title> over 70 UTF-8 bytes, a meta
description over 160 characters, Hangul on a page whose <html lang> is not
Korean, and on the Chinese page any <script> at all or any external font/CDN.
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone

import seori_stamp  # 서리 확인 도장 (Seori & World stage 1, 2026-12-31)
import cju_cancel_card  # 제주공항(CJU) 결항 3단계 생존 카드 (2027-01-01)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
BASE = 'https://koreatravelbible.com'
CN_HOST = 'https://cn.koreatravelbible.com'
KST = timezone(timedelta(hours=9))
# The URL first carried an alert on 10 December, when it was the rail-strike page.
# The subject changed on 11 December but the URL did not, so datePublished keeps the
# day the page appeared and dateModified moves with the stamp.
PUB_DATE = '2026-12-10'
# 780 P2: the unified analytics tag (GA4 + Cloudflare beacon). Template-owned so a
# daily regeneration of any of the five pages keeps it; the last page (en) lost it
# because the tag was only hand-added after a build.
VER = __import__('datetime').date.today().strftime('%Y%m%d') + 'a'
ANALYTICS_TAG = f'<script defer src="/assets/ktb-analytics.js?v={VER}"></script>'
# 809 share recovery: alerts carry no ktb-install loader, so load the share
# module directly (cn stays script-free apart from the shared analytics tag).
SHARE_TAG = f'<script defer src="/assets/ktb-share.js?v={VER}"></script>'
# 2026-12-31 (1332·1336·1337·1338): fact-type 1-tap pilot (/alerts/ x4; cn stays script-free).
FACT_VOTE_TAG = f'<script defer src="/assets/ktb-fact-vote.js?v={VER}"></script>'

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
# Three of the linked screens keep one address for all five languages and read the
# language from ?lang= or from the label a tap left behind. Linking them with
# ?lang= put a robots.txt-disallowed URL on five indexed pages (2026-12-15, P0-1),
# so the address is clean here and the anchor carries data-lang=; the reader's tap
# is what /assets/ktb-lang-link.js remembers (2026-12-16).
TOOL_ADDR = {'dayroute': '/tools/day-route/',
             'transit': '/tools/seoul-transit-map/',
             'calc': '/tools/subway-cost-calc/'}
LANG_LINK_TAG = (f'<script src="/assets/ktb-lang-link.js?v={VER}" defer>'
                 '</script>')


def L(lang, kind):
    """One internal URL per language, following the site's existing path system."""
    if kind in TOOL_ADDR:
        return TOOL_ADDR[kind]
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
    'title': 'Seoul brewery shut today; Jeju noodle house open again',
    'desc': (
    "Seoul Brewery Seongsu shut all day today, back 12:00 on 18 Dec; Jeju's Jamae "
    "Guksu back at 09:00. Asiana becomes Korean Air today. Seoul: drizzle, 6/4 °C."
    ),
    'kicker': 'Korea Travel Bible · travel alerts',
    'h1': (
    'Seoul, {en_day}: a Seoul brewery is shut all day, and a Jeju noodle house is '
    'open again'
    ),
    'sub': (
    'Checked {en_long}, {time} KST. One place in the checked 109 is closed today — '
    'Seoul Brewery\'s Seongsu taproom, which shuts all floors for a private rental '
    'and reopens at 12:00 on Friday 18 December (no regular closing day; otherwise '
    '12:00–24:00, and the Hapjeong taproom is unaffected). Jeju is the opposite '
    'case: Jamae Guksu on Hanggollam-gil reopened at 09:00 this morning after its '
    'regular Wednesday and runs 09:00–18:00 with a break from 14:30 to 16:10 and '
    'the last order at 17:50; the next closure is 23 December. Today is also the '
    'Asiana day: the flight numbers turn from OZ to KE, and from 00:00 today to '
    '14:00 on 18 December — 38 hours — award tickets, upgrades, Cash & Miles and '
    'e-coupons cannot be issued, while the 16 December mileage deadlines have '
    'closed. Seoul is grey rather than wet: drizzle before dawn clears by late '
    'morning, 6 °C at its warmest, 3 °C at dawn, partly cloudy after dark. Sunset '
    'is 17:15, so the Gwanghwamun lights still come on against a dark sky.'
    ),
    'badge': 'TODAY — SEONGSU BREWERY SHUT · ASIANA SWITCHES',
    'calm': True,
    'status_b': (
    'One place is closed today, and it is back by noon tomorrow: Seoul Brewery\'s '
    'Seongsu taproom shuts all floors for a private rental and reopens at 12:00 on '
    '18 December. Jamae Guksu in Jeju City reopened at 09:00 this morning after its '
    'regular Wednesday. Everything the winter plan carries runs as scheduled — the '
    'Gwanghwamun lights and market every night to 10 January, the Seoul Plaza ice '
    'rink from Friday 18 December, and from today the late-night plan: the last bus '
    'to 01:00 on 87 routes and temporary taxi stands on 17, 18 and 24 December.'
    ),
    'status_rows': [
        (
            'Jamae Guksu, reopened',
            (
            'Open again from 09:00 today — 09:00–18:00, break 14:30–16:10, last '
            'order 17:50; closed again on 23 Dec'
            )
        ),
        (
            'Seoul Brewery, today',
            (
            'Shut all floors today for a private rental, back at 12:00 on 18 Dec. '
            'No regular closing day — 12:00–24:00 otherwise; Hapjeong is open'
            )
        ),
        (
            'Seoul today',
            'Drizzle before dawn, dry from late morning: 6 °C at its warmest, 3 °C at dawn, a cloudy evening and partly cloudy after dark',
        ),
        (
            '17 Dec Asiana',
            (
            'OZ becomes KE today: award tickets, upgrades, Cash & Miles and '
            'e-coupons cannot be issued from 17 Dec 00:00 to 18 Dec 14:00 (38 '
            'hours). The 16 Dec mileage deadlines have closed.'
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
            'three days before you land — except while the portal is under maintenance '
            '(14 December 2026 – 25 January 2027), when the paper card is used instead.'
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
        ('Last bus', '01:00 on 87 routes from 17 Dec — not Sundays or public holidays'),
        (
            'Rest of the network',
            'normal — rail strike plan withdrawn; the KORAIL deal was ratified on 23 Dec (78.42% in favour) and trains run normally. The Seoul Metro union ratified its 2026 wage deal on 30 Dec (88.48% in favour, turnout 70.69%) — no strike. From 31 Dec five weekday Line 5 trains (5153, 5694, 5205, 5207, 5209) arrive up to 1 minute later at the last stop (Seoul Metro notice 2222233, minor) (checked 2026-12-30)'
        ),
    ],
    'go_h': 'The two places, and the days around them',
    'go_lead': (
    'The Seongsu brewery is shut all day today and the Jeju noodle house is open '
    'again; neither closure lasts more than a day. Everything else on the winter '
    'calendar runs as planned.'
    ),
    'go': [
        (
            'Jamae Guksu, Jeju City',
            (
            'The pork-noodle shop on Hanggollam-gil was shut for its regular '
            'Wednesday and opened again at 09:00 this morning: 09:00–18:00, a break '
            'from 14:30 to 16:10, the last order at 17:50, and the next closure is '
            '23 December. Nothing else on your Jeju list is affected, and the queue '
            'here is shortest outside the lunch hour.'
            )
        ),
        (
            'Seoul Brewery, Seongsu',
            (
            'The taproom on Yeonmujang-gil is shut all floors today, Thursday 17 '
            'December, for a private full-building rental, and opens again at 12:00 '
            'on Friday 18 December. There is no regular closing day: it closes only '
            'for the private rentals on 1–3 and 17 December, and on every other day '
            'it runs 12:00–24:00. The Hapjeong taproom is open as usual today.'
            )
        ),
        (
            'If you are in Seoul today',
            (
            'The drizzle is over by late morning: 6 °C at its warmest, 4 °C after '
            'dark, and a cloudy evening that suits the square — lights 18:00–23:00, '
            'market 17:30–22:00, the City Hall observatory free to 21:00 on a '
            'Thursday, and the museums to 18:00 (MMCA Seoul free from 18:00 on its '
            'late nights, which are Wednesday and Saturday). Sunset 17:15.'
            )
        ),
        (
            'Tomorrow, 18 December',
            'The brewery opens again at 12:00, and the air turns properly cold: 3 °C by day and −3 °C at night, so the evening needs a proper coat.',
        ),
        (
            'From 18 December',
            (
            'The Seoul Plaza ice rink opens at 10:00 on Friday at ₩1,000, and the '
            'air turns properly cold: 3 °C on Friday, 1 °C on Saturday, both below '
            'freezing at night.'
            )
        ),
        (
            'Where to check',
            (
            "Visit Jeju's listing for the noodle shop, the brewery's own notice for "
            'the 17th, and the palace rule behind the Christmas list — all linked '
            'under Check it yourself.'
            )
        ),
    ],
    'tl_h': 'The lights and the market, hour by hour',
    'tl': [
        ('17:15', 'Sunset. The market and the shop windows already light the square; the gate '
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
            'which matters on a wet night. Gwanghwamun (line 3) and City Hall '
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
            '4–5 °C through the evening and a damp pavement after the morning '
            'drizzle: a warm layer, gloves, and shoes for standing. The square is '
            'open sky and the wind comes down Sejong-daero.'
            )
        ),
    ],
    'wx_h': 'Seoul today: drizzle, then a dry grey day, 6 °C',
    'wx_b': (
    (
    (
    'Drizzle until about 09:00, then dry: 69% in the morning and 0% from 10:00, 6 °C at its '
    'warmest around 15:00, 3 °C before dawn and 4–5 °C after dark, clearing to partly cloudy '
    'overnight. Friday is dry but colder — 3 °C by day, −3 °C at night — and Saturday 1 °C / '
    '−5 °C. Sunset 17:15, sunrise 07:40, so the lights come on against a dark sky.'
)
)
    ),
    'act_h': 'Three cases — how they stand now',
    'act': [
        (
            'In Seoul today',
            (
            'A dry evening after a damp morning: lights 18:00–23:00, market '
            '17:30–22:00, the City Hall observatory free to 21:00, the palace halls '
            'and the museums in the afternoon. Line 5 to Gwanghwamun; a warm layer '
            'rather than an umbrella.'
            )
        ),
        (
            'Jeju, the noodle shop',
            (
            'Open again today from 09:00 to 18:00, with the break at 14:30–16:10 '
            'and the last order at 17:50. It shuts again on 23 December; the '
            'markets and the seafood places in Jeju City run as usual.'
            )
        ),
        (
            'Seongsu, the brewery today',
            (
            'Shut all day for a private rental. Come back on the 18th, when it '
            'opens at 12:00 — or go to the Hapjeong taproom today.'
            )
        ),
    ],
    'free_h': 'Free ways to plan the night',
    'free_lead': 'No account, no payment, nothing to install.',
    'free': [
        ("Tonight's route, stop by stop", L('en', 'dayroute')),
        ('The subway map with fares', L('en', 'transit')),
        ('Airport transit fare calculator', L('en', 'calc')),
        ('Where Seoul stays open at night', L('en', 'night')),
        ('What is open near you now — 109 verified places', L('en', 'nearby')),
    ],
    'chk_h': 'Check it yourself',
    'chk': [
        (
            'Jamae Guksu — Visit Jeju',
            'https://www.visitjeju.net/',
            (
            'the shop listing: closed every Wednesday, 09:00–18:00, break '
            '14:30–16:10, last order 17:50.'
            )
        ),
        (
            'Seoul Brewery',
            'https://www.seoulbrewery.com/',
            (
            "the brewery's own notices: the December private rentals (1–3 and 17 "
            'Dec) and the 12:00–24:00 taproom.'
            )
        ),
        (
            'Korean Air — the Asiana change',
            'https://www.koreanair.com/',
            (
            'the airline notices behind 17 December: the mileage deadlines, the '
            '38-hour freeze and the OZ-to-KE switch.'
            )
        ),
        (
            'Royal Palaces — the holiday rule',
            'https://royal.khs.go.kr/ROYAL/contents/R702000000.do/',
            (
            'the rule behind the 25 December list: when a closing day falls on a '
            'public holiday the palace opens, and the next non-holiday closes.'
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
            'Is Jamae Guksu open today?',
            (
            'Yes. The noodle shop in Jeju City was shut yesterday for its regular '
            'Wednesday and opened again at 09:00 today: 09:00–18:00, a break from '
            '14:30 to 16:10, last order 17:50. The next closure is 23 December, and '
            'the queue is shortest outside the lunch hour.'
            )
        ),
        (
            'Is the Seongsu brewery open today?',
            (
            'No. Seoul Brewery Seongsu closes all floors today, Thursday 17 '
            'December, for a private full-building rental, and opens again at 12:00 '
            'on the 18th. It has no regular closing day: it shuts only for the '
            'private rentals on 1–3 and 17 December and otherwise runs 12:00–24:00.'
            )
        ),
        (
            'What does the Asiana change mean today?',
            (
            'Today is the switch: the flight numbers turn from OZ to KE, and from '
            '00:00 today to 14:00 on 18 December no award ticket, upgrade, Cash & '
            'Miles or e-coupon can be issued. Tickets already issued still fly, and '
            'the 16 December mileage deadlines have closed.'
            )
        ),
        (
            'Is anything closed today?',
            (
            '18 Seoul places publish 25 December as an open day, and none of the 109 '
            'checked places lists it as a closing day — the palaces follow the palace '
            'rule, where a closing day on a public holiday opens instead. The list is '
            'free and needs no account.'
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
            'The metro runs to about midnight. After that, take an owl bus (N '
            'routes, Tuesday to Saturday) or a taxi.'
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
            'Is it worth going out in this weather?',
            (
            'For the square, yes with an umbrella: the lights run whatever the sky '
            'does and the market keeps its stalls under cover. If you want to stay '
            'dry, the palace halls, the National Museum (to 21:00 on Wednesdays) and '
            'MMCA Seoul (to 21:00, free after 18:00) are the day\'s answer.'
            )
        ),
        (
            'Is the rail strike still on?',
            (
            'No. The strike set for 10 December was called off at 23:55 on 9 '
            'December and every train has run to its normal timetable since. Union '
            'members ratified the deal on 23 December with 78.42% in favour, so '
            'the general strike plan is withdrawn and trains run to their normal '
            'timetable (checked 2026-12-23). Separately, the vote on moving to an '
            'industrial union was rejected (43.82% in favour, 55.50% against), and a '
            'separate dispute at three Korail Networks branches is not a confirmed '
            'stoppage of main-line trains.'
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
            'too. The market is outdoors with covers over the stalls; the arcades '
            'along Cheonggyecheon and the City Hall observatory are the dry options.'
            )
        ),
    ],
    'src_h': 'Where this comes from',
    'src': [
        (
            '16 Dec',
            'Visit Jeju — Jamae Guksu',
            'https://www.visitjeju.net/',
            (
            'closed every Wednesday; 09:00–18:00 with a break 14:30–16:10 and the '
            'last order at 17:50 — read on the morning of 16 Dec, the day the shop '
            'is shut'
            )
        ),
        (
            '16 Dec',
            'Jeju map (jejumap.kr)',
            'https://www.jejumap.kr/',
            'the same hours and the Wednesday closure, checked the same morning'
        ),
        (
            '16 Dec',
            'Seoul Brewery',
            'https://www.seoulbrewery.com/',
            (
            'the official December temporary closures — 1–3 and 17 December — and '
            'the 12:00–24:00 taproom with no regular closing day; re-read on the '
            'morning of 17 Dec, the day of the rental'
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
            'the year-end late-night plan: 87 bus routes to 01:00 on 17–31 Dec, '
            'owl buses 140 to 168, and 1,000 extra taxis for the year-end nights'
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
            'the Seoul forecast for today: drizzle until about 09:00 then dry, 6 °C high and 3 °C low, partly cloudy overnight'
            )
        ),
        (
            '9 Dec',
            'Royal Palaces and Tombs Center',
            'https://royal.khs.go.kr/ROYAL/contents/R702000000.do/',
            (
            'the palace closing-day rule and the holiday exception behind the 25 '
            'December list of 18 Seoul places'
            )
        ),
        (
            '4 Dec',
            'Korean Air — notices',
            'https://www.koreanair.com/',
            (
            'the 17 December integration: mileage deadlines on 16 December, the '
            '38-hour freeze, OZ to KE, and the Incheon T2 check-in row change'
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
    'title': '聖水の醸造所が本日休み・済州の麺処は営業再開',
    'desc': (
    'ソウルブルワリー聖水は本日終日休業、18日12:00に再開。済州のチャメグクスは本日'
    '09:00から営業。アシアナは本日大韓航空に。ソウルは小雨のち曇り、6/4℃。'
    ),
    'kicker': 'Korea Travel Bible · 韓国交通アラート',
    'h1': '{cjk_day}ソウル：聖水の醸造所は本日休み、済州の麺処は営業再開',
    'sub': (
    '{cjk_date} {time}（韓国時間）確認。確認済み109か所のうち本日休みは1か所だけです。'
    'ソウルブルワリー聖水のタップルームが全フロア貸切で本日終日休業し、12月18日（金）'
    '12:00に再開します（定休日はなく通常12:00〜24:00、合井店は通常営業）。済州は逆で、'
    'ハンゴラム路のチャメグクスは毎週水曜の定休日が明けて、本日09:00から営業しています'
    '（09:00〜18:00、休憩14:30〜16:10、ラストオーダー17:50、次の休みは12月23日）。'
    '本日はアシアナの日でもあり、便名がOZからKEに変わり、本日00:00から12月18日14:00までの'
    '38時間、特典航空券・アップグレード・Cash & Miles・電子優待券は発行できません。'
    '12月16日のマイル手続きは締め切られました。ソウルは雨ではなく曇り：未明の小雨は'
    '午前中に上がり、最高6℃・未明3℃、夜は曇りのち晴れ。日の入りは17:15、光化門の灯りは'
    '今日も暗い空に点きます。'
    ),
    'badge': '本日 — 聖水の醸造所が休み・アシアナ統合',
    'calm': True,
    'status_b': (
    '本日休みは1か所だけで、明日の正午には戻ります。ソウルブルワリー聖水のタップルームが'
    '全フロア貸切で本日終日休み、12月18日（金）12:00に再開します。済州市のチャメグクスは'
    '毎週水曜の定休日が明けて、本日09:00から営業しています。冬の予定はすべて予定どおりです。'
    '光化門のライトとマーケットは1月10日まで毎晩、ソウル広場のスケートリンクは12月18日（金）'
    'から、そして本日から深夜対策が動きます。87路線の最終バスが01:00まで、臨時タクシー乗り場は'
    '12月17日・18日・24日です。'
    ),
    'status_rows': [
        (
            'チャメグクス 再開',
            (
            '本日09:00から営業 — 09:00〜18:00、休憩14:30〜16:10、ラストオーダー'
            '17:50。次の休みは23日'
            )
        ),
        (
            '12/17 醸造所',
            (
            '本日は全フロア貸切で終日休み、18日12:00に再開。定休日はなく通常は'
            '12:00〜24:00、合井店は営業'
            )
        ),
        (
            'ソウル天気',
            '未明の小雨は午前中に上がり、ひる過ぎから乾きます。最高6℃・未明3℃、夜は曇りのち晴れ',
        ),
        (
            '12/17 アシアナ',
            (
            '本日OZがKEに。特典航空券・アップグレード・Cash & Miles・電子優待券は'
            '12/17 00:00〜12/18 14:00の38時間、発行できません。12/16のマイル締切は終了'
            )
        ),
        ('12/17 仁川T2', 'チェジュ航空のチェックインがE列からJ列へ、セルフバゲッジドロップがFからLへ。'),
        ('12/18 スケート', 'ソウル広場のスケートリンクが12月18日（金）10:00オープン、₩1,000（靴とヘルメット込み）、2/9まで。'),
        (
            '12/31 空港タクシー',
            (
            '7空港のアプリ配車が12月31日まで30%引き：k.rideかGoHanpass、コードは'
            '「Ride App Pickup」の案内板に。クーポンは早期終了あり。'
            )
        ),
        (
            'K-ETA',
            (
            '一時免除は2027年12月31日まで延長（法務部、11月23日）。K-ETAなしで入国する'
            '場合は、到着前3日以内のe-Arrival Cardが必要です。ただしポータルの'
            'メンテナンス期間（2026年12月14日〜2027年1月25日）は、機内か空港で紙の'
            'カードを書きます。'
            )
        ),
        ('点灯', '12/11〜1/10 毎晩18:00〜23:00、無料'),
        ('ファサード', '光化門で18:00から30分おき、1日10回、最終22:30 — 1/3まで'),
        ('マーケット', '広場の南側、22:00まで（金・土は22:30）、1/10まで'),
        ('入場', 'チケットも予約もアプリも不要 — 広場は誰でも歩けます'),
        ('最終バス', '12/17から87路線が01:00まで — 日曜と祝日は除く'),
        ('他路線', '平常 — 鉄道スト計画は撤回、協定は12/23に賛成78.42%で可決、平常運転確定。ソウル交通公社の労組は12/30に2026年賃金協約の仮合意を賛成88.48%（投票率70.69%）で承認 — ストなし。12/31始発から5号線の平日列車5本（5153, 5694, 5205, 5207, 5209）が終着駅で10秒〜1分遅着（ソウル交通公社お知らせ2222233・軽微）（2026-12-30確認）'),
    ],
    'go_h': '2か所と、その前後の日',
    'go_lead': '聖水の醸造所は本日終日休み、済州の麺処は本日から営業。どちらの休みも1日を超えません。'
                '冬の予定はほかも予定どおりです。',
    'go': [
        (
            'チャメグクス（済州市）',
            (
            'ハンゴラム路の豚肉麺の店は、昨日が毎週水曜の定休日で、本日09:00から営業して'
            'います：09:00〜18:00、14:30〜16:10が休憩、ラストオーダー17:50、次の休みは'
            '12月23日。済州の他の予定は影響を受けず、行列が最も短いのは昼どきを外した'
            '時間です。'
            )
        ),
        (
            'ソウルブルワリー聖水',
            (
            'ヨンムジャンギルのタップルームは本日12月17日（木）、全館貸切のため全フロア休み、'
            '12月18日（金）12:00に再開します。定休日はありません。12月1〜3日と17日の'
            '貸切のときだけ休み、それ以外は12:00〜24:00。合井店は本日通常営業です。'
            )
        ),
        (
            '本日ソウルにいるなら',
            (
            '小雨は午前中に上がります。最高6℃、日が落ちて4℃、夜は曇りで、広場に向く'
            '一日です。ライト18:00〜23:00、マーケット17:30〜22:00、市庁舎の空の展望台は'
            '木曜なので21:00まで無料、午後は宮殿の内部と博物館。日の入りは17:15。'
            )
        ),
        (
            '明日12月18日',
            '醸造所は12:00に再開します。空気は本格的に冷え、日中3℃・夜は氷点下3℃、夜はしっかりしたコートが要ります。',
        ),
        (
            '12月18日から',
            (
            'ソウル広場のスケートリンクが金曜10:00に₩1,000でオープン。空気は本格的に'
            '冷え、金曜3℃・土曜1℃、どちらも夜は氷点下です。'
            )
        ),
        (
            '確認するなら',
            (
            '麺処はビジット済州の掲載、醸造所は公式の告知、クリスマス一覧の背景は宮殿の'
            '休館規則 — すべて下の「自分で確認」にリンクしています。'
            )
        ),
    ],
    'tl_h': 'ライトとマーケットの時間割',
    'tl': [
        ('17:15', '日の入り。広場はすでにマーケットと店の灯りで明るく、光化門は18:00に点灯。'),
        ('17:30', '光化門マーケットが南側で開場：巨大なクリスマスツリー、手仕事の雑貨、食べ物。金・土は22:30まで。'),
        ('18:00', '点灯。光化門の最初のメディアファサード上映と、光の彫刻が灯ります。'),
        ('18:00–22:30', '30分おきに1回、1日10回、最終回は22:30開始。この上映は1月3日までです。'),
        ('21:00–22:00', '市庁舎の空の展望台（8・9階）は無料・予約不要。金・土は22:00まで、'
                        '1階のロボットカフェ横のエレベーターで上がります。'),
        ('22:30', '最終回が始まり、マーケットは店じまい（金・土）。'),
        ('23:00', '消灯。地下鉄はまだ動いていて、終電は深夜0時前後です。'),
        ('00:00–02:00', '夜猫（N）バスは火〜土の終夜運行。12月17日から28台増え、'
                        '01:00〜02:00の時間帯に入ります。'),
        ('12/17–31', '11の拠点を通る87路線の最終バスが01:00まで（日曜・祝日は除く）。'),
    ],
    'aff_h': 'いま何が、どこで',
    'aff_lead': 'ひとつの祭り、7つの会場、12月11日〜1月31日。この5つは広場から徒歩20分以内です。',
    'aff': [
        ('ソウルライト光化門', '光化門と広場の北側、12/11〜1/10、18:00〜23:00。門の屋根と扉の形に'
                                '合わせて韓国と海外の作家が作った6つのメディアファサード作品と、'
                                '光の彫刻展。テーマは「潤瑟（ユンスル）、時間の水面」— 水に映る光。'),
        ('光化門マーケット', '広場の南側と世宗路公園の一帯、12/11〜1/10、17:30〜22:00（金・土は'
                             '22:30まで）。巨大なクリスマスツリーを囲むサンタの村：小さな作り手の'
                             '手仕事、季節の食べ物、撮影スポット。'),
        ('市庁舎の空の展望台', '市庁舎8・9階、無料・予約不要：月〜木は21:00まで、金・土は22:00まで、'
                               '日曜も10:00〜21:00（2/9まで）。灯りを上から見下ろせます。'),
        ('ソウルランタン祭り', '清渓川、12/11〜1/31、18:00〜23:00、無料。韓紙のランタンと光の彫刻が'
                               '水辺に並びます。広場から東へ徒歩10分。'),
        ('ソウル広場スケートリンク', 'ソウル広場、12月18日〜2月9日、₩1,000（靴とヘルメット込み）。'
                                     '日〜木10:00〜21:30、金・土は00:30まで。点灯から1週間後の'
                                     '金曜に開きます。'),
    ],
    'ok_h': '23:00以降の帰り方',
    'ok': [
        ('タクシー増車', '市は年末の夜に1,000台を追加し、木・金の22:00〜02:00の1時間平均を'
                         '11月の23,200台から24,200台に引き上げます。'),
        ('最終バス01:00', '11の拠点（弘大入口・江南駅・鍾路2街・永登浦・新村・駅三・汝矣島・'
                          '建国大入口・ソウル駅・明洞・九老駅）を通る87路線が、12月17〜31日は'
                          '延長。日曜と祝日は延長なし、平常どおりです。'),
        ('夜猫バス', '深夜バス14路線が12月17日から1晩140台から168台に（火〜土）。増えた28台は'
                     '01:00〜02:00に走り、通常の最終バスのあとにも足があります。'),
    ],
    'city_h': '出かける前に',
    'city_lead': '広場そのものについて、知っておきたい4つ。',
    'city': [
        ('無料', 'ライトもマーケットもチケット・予約は不要。お金がかかるのは12月18日からの'
                 'スケートリンク₩1,000だけです。'),
        ('行き方', '5号線光化門駅：9番出口が広場、7番出口が南端。駅の獬豸マダン連絡通路は道路の'
                   '下を通るので、濡れた夜に効きます。3号線景福宮駅、1・2号線市庁駅は一駅。'
                   '周辺の確認済み109か所は1枚の地図にあります。'),
        ('混雑', '週末の夜が最も混み、平日20:00以降は落ち着きます。ソウル市は光化門と徳寿宮の'
                 'リアルタイム混雑度をデータポータルで公開しています。'),
        ('服装', '夜は4〜5℃で、朝の小雨で路面が濡れています。上着、手袋、立っていても'
                 '疲れない靴。広場は空が開け、世宗大路から風が入ります。'),
    ],
    'wx_h': '本日のソウル：小雨のち曇り、6℃',
    'wx_b': (
    (
    '09:00ごろまで小雨、そのあとは降りません（午前の降水確率69%、10:00以降0%）。'
    '最高6℃は15:00前後、未明3℃、夜は4〜5℃、夜半には晴れてきます。金曜は降らずに寒く、'
    '日中3℃・夜は氷点下3℃、土曜は1℃／氷点下5℃。日の入り17:15、日の出07:40、'
    '灯りは今日も暗い空に点きます。'
)
    ),
    'act_h': '3つの場合 — いまの状況',
    'act': [
        ('本日ソウル',
         '朝は湿って、夜は乾きます。ライト18:00〜23:00、マーケット17:30〜22:00、'
         '市庁舎展望台は21:00まで無料、午後は宮殿の内部と博物館。5号線で光化門へ、'
         '傘より上着を。'),
        ('済州 麺処',
         '本日09:00から18:00まで営業、休憩14:30〜16:10、ラストオーダー17:50。次の休みは'
         '12月23日。済州市内の市場や海鮮の店はいつもどおりです。'),
        ('聖水 醸造所（本日）',
         '本日は全館貸切で終日休み。18日の12:00から戻ります。今日は合井店へどうぞ。'),
    ],
    'free_h': '無料で今夜を組む',
    'free_lead': '登録も支払いもインストールも不要。',
    'free': [
        ('今夜のルートを駅ごとに', L('ja', 'dayroute')),
        ('運賃つき地下鉄路線図', L('ja', 'transit')),
        ('空港からホテルまで：時間と運賃', L('ja', 'calc')),
        ('夜も開いているソウルの場所', L('ja', 'night')),
        ('近くで今開いている場所 — 確認済み109か所', L('ja', 'nearby')),
    ],
    'chk_h': '自分で確認',
    'chk': [
        ('チャメグクス — ビジット済州', 'https://www.visitjeju.net/',
         '店の掲載：毎週水曜が定休日、09:00〜18:00、休憩14:30〜16:10、ラストオーダー17:50。'),
        ('ソウルブルワリー', 'https://www.seoulbrewery.com/',
         '醸造所自身の告知：12月の臨時休業（1〜3日と17日）と12:00〜24:00のタップルーム。'),
        ('大韓航空 — アシアナ統合', 'https://www.koreanair.com/',
         '12月17日の背景になる航空会社の告知：マイルの締切、38時間の凍結、OZからKEへの変更。'),
        ('宮殿 — 祝日の規則', 'https://royal.khs.go.kr/ROYAL/contents/R702000000.do/',
         '12月25日の一覧の根拠：休館日が祝日に当たれば開館し、次の非祝日が休館になります。'),
        ('ソウル冬祭り', 'https://winterfestival.co.kr/en/', '公式プログラムと各会場の時間。'),
        ('ソウルライト光化門', 'https://www.seoullightgwanghwamun.com/en', '祭りの公式サイト：作品と上映時間。'),
        ('リアルタイム混雑', 'https://data.seoul.go.kr/SeoulRtd/map', 'ソウル市の光化門・徳寿宮の混雑マップ。'),
        ('KORAIL', 'https://www.korail.com/', '公式の運行情報。お客様センター1588-7788、駅係員は英語可。'),
        ('TOPIS', 'https://topis.seoul.go.kr/', 'バス到着、夜猫バスの路線、交通状況。市の交通センター。'),
        ('ソウル市（英語）', 'https://english.seoul.go.kr/', '市の発表。120は英語可、観光ホットライン1330は24時間。'),
    ],
    'faq_h': 'よくある質問',
    'faq': [
        ('チャメグクスは今日開いていますか？',
         'はい。済州市のこの店は昨日が毎週水曜の定休日で、本日09:00から営業しています：'
         '09:00〜18:00、14:30〜16:10が休憩、ラストオーダー17:50。次の休みは12月23日で、'
         '行列が最も短いのは昼どきを外した時間です。'),
        ('聖水の醸造所は今日開いていますか？',
         'いいえ。ソウルブルワリー聖水は本日12月17日（木）、全館貸切のため全フロア休み、'
         '18日12:00に再開します。定休日はなく、12月1〜3日と17日の貸切のときだけ休み、'
         'それ以外は12:00〜24:00です。'),
        ('アシアナの変更で今日気をつけることは？',
         '今日が切り替えの日です。便名がOZからKEに変わり、本日00:00から12月18日14:00までは、'
         '特典航空券・アップグレード・Cash & Miles・電子優待券を発行できません。発券済みの'
         '航空券は有効で、12月16日のマイル締切は終了しています。'),
        ('今日休みの場所はありますか？',
         'ソウルの18か所が12月25日を営業日として公表しており、確認済み109か所のうちこの日を'
         '休業日とする場所はありません。宮殿は祝日の規則で、休館日が祝日に当たれば開館します。'
         '一覧は無料で登録も要りません。'),
        ('ライトにチケットは必要ですか？',
         '不要です。ソウルライト光化門と光化門マーケットは無料・予約不要で、広場にそのまま'
         '入れます。有料なのはソウル広場のスケートリンク₩1,000だけで、12月18日に開きます。'),
        ('何時に行くのがいいですか？',
         '18:00の最初の上映、門が灯る瞬間。平日20:00以降が最も空き、金・土の夜が最も混み、'
         'マーケットも22:30まで開いています。'),
        ('メディアファサードは毎晩ありますか？',
         '毎晩18:00から30分おき、1日10回、最終回は22:30開始 — ただし1月3日まで。1月4〜10日は'
         '光の彫刻とマーケットだけが続きます。'),
        ('ライトのあと帰り方は？',
         '地下鉄は0時前後まで。そのあとは夜猫バス（火〜土）かタクシーです。'),
        ('バスは本当に01:00まで走りますか？',
         '12月17〜31日は走ります。11の拠点を通る87路線で、最終バスが01:00までに拠点の停留所に'
         '着きます。日曜と祝日はなく、延長は17日からです。'),
        ('この天気でも出かける価値は？',
         '広場なら傘を持って行く価値があります。灯りは空模様に関係なく点き、マーケットの'
         '屋台には屋根があります。濡れたくないなら、宮殿の内部、国立中央博物館（水曜は21:00まで）、'
         '国立現代美術館ソウル（21:00まで、18:00以降無料）が今日の答えです。'),
        ('鉄道ストはまだありますか？',
         'ありません。12月10日予定のストは12月9日23:55に中止され、以来すべての列車が平常どおり'
         '運転しています。組合員は12月23日に賛成78.42%で協定を可決し、総スト計画は撤回され、列車は平常ダイヤで運転しています（2026-12-23確認）。別件として、産別労組への転換投票は否決され（賛成43.82%・反対55.50%）、コレイルネートワークス3支部の争議は本線列車の運休確定ではありません。'
         'そのときはこのページに載せます。'),
        ('韓国入国にK-ETAは必要ですか？',
         '一時免除の対象国なら不要です。免除は法務部が11月23日に2027年12月31日まで延長しました。'
         'K-ETAなしで入国する場合は、到着前3日以内にe-Arrival Cardを出します。有効なK-ETAが'
         'あればそれに代わります。'),
        ('雨や雪のときは？',
         '灯りは点いたままで、タクシー乗り場も雨雪で運営します。マーケットは屋外ですが屋台には'
         '屋根があります。清渓川のアーケードと市庁舎展望台は濡れない選択肢です。'),
    ],
    'src_h': '出典',
    'src': [
        ('12/16', 'ビジット済州 — チャメグクス', 'https://www.visitjeju.net/',
         '毎週水曜が定休日。09:00〜18:00、休憩14:30〜16:10、ラストオーダー17:50 — '
         '休みの当日12月16日の朝に確認'),
        ('12/16', '済州マップ（jejumap.kr）', 'https://www.jejumap.kr/',
         '同じ営業時間と水曜休みを同じ朝に確認'),
        ('12/17', 'ソウルブルワリー', 'https://www.seoulbrewery.com/',
         '公式の12月の臨時休業（1〜3日と17日）と、定休日のない12:00〜24:00のタップルーム — '
         '貸切当日の12月17日朝に再確認'),
        ('12/10 16:44', 'ソウル市 — naesohnan', 'https://mediahub.seoul.go.kr/archives/2020319',
         'ソウルライト光化門 12/11〜1/10、18:00〜23:00。ファサードは18:00から30分おき、'
         '1日10回、最終22:30で1/3まで。市庁展望台の夜間開館は12/11〜2/9、日曜も'),
        ('12/10 16:08', 'ソウル市 — naesohnan', 'https://mediahub.seoul.go.kr/archives/2020321',
         '年末の深夜対策：87路線が17〜31日に01:00まで、夜猫バスは140→168台、'
         '年末の夜はタクシー1,000台増'),
        ('12/10', 'ソウル冬祭り', 'https://english.seoul.go.kr/2026-seoul-winter-festival/',
         '7つの会場と日程。光化門マーケットは17:30〜22:00、金・土は22:30まで'),
        ('12/10', 'ソウル冬祭り — プログラム', 'https://winterfestival.co.kr/en/program-festivals',
         '各会場の公式時間（ライトは18:00〜23:00）とスケートリンクの入場料₩1,000'),
        ('{src_short}, {time}', 'Apple Weather',
         'https://developer.apple.com/weatherkit/data-source-attribution/',
         '今日のソウル予報：09:00ごろまで小雨のち乾燥、最高6℃・最低3℃、夜半には晴れ'),
        ('12/9', '宮殿・王陵管理団', 'https://royal.khs.go.kr/ROYAL/contents/R702000000.do/',
         'ソウル18か所の12月25日一覧の根拠になる、宮殿の休館規則と祝日の例外'),
        ('12/4', '大韓航空 — 告知', 'https://www.koreanair.com/',
         '12月17日の統合：12月16日のマイル締切、38時間の凍結、OZからKEへ、仁川T2の'
         'チェックイン列の変更'),
        ('11/23', 'K-ETAポータル — 法務部',
         'https://www.k-eta.go.kr/portal/board/viewboarddetail.do?bbsSn=332884&locale=en',
         'K-ETAの一時免除を2027年12月31日まで延長。K-ETAなしで入国する場合のe-Arrival Card'),
        ('11/5', '韓国観光公社', 'https://english.visitkorea.or.kr/',
         'アプリ配車の空港タクシー30%引き、2026年11月5日〜12月31日。k.rideかGoHanpass、'
         'コードは7か所の「Ride App Pickup」の案内板に'),
    ],
    'foot': ('Korea Travel Bible · 無料・登録不要。このページにアフィリエイトリンクはありません。'
             '市や主催者の公式発表と食い違う場合は、公式発表が優先です。'),
}

PAGES['tw'] = {
    'path': 'tw/alerts/index.html', 'lang_attr': 'zh-Hant', 'locale': 'zh_TW',
    'title': '聖水釀酒廠今休・濟州麵店已重開',
    'desc': (
    (
    '首爾釀酒廠聖水今日全層包場休店，18 日 12:00 重開；濟州姊妹麵條今日 09:00 起照常營業。'
    '韓亞今日起改為大韓航空。首爾小雨後轉多雲，6/4°C。'
)
    ),
    'kicker': 'Korea Travel Bible · 韓國交通提醒',
    'h1': '{cjk_day}首爾：聖水釀酒廠今休，濟州麵店已重開',
    'sub': (
    (
    (
    '{cjk_date} {time}（韓國時間）核對。已核對的 109 處裡，今天只有一處休息：首爾釀酒廠聖水的 '
    'Taproom 全層包場，今日休店，12 月 18 日（週五）12:00 重開（沒有固定公休日，平常 '
    '12:00–24:00，合井店照常營業）。濟州正好相反：漢谷巖路的姊妹麵條昨天週三定休，今天 '
    '09:00 起營業（09:00–18:00，休息 14:30–16:10，最後點餐 17:50，下次休息 12 月 23 日）。'
    '今天也是韓亞的日子：班號由 OZ 改為 KE，今日 00:00 至 12 月 18 日 14:00 的 38 小時內，'
    '酬賓機票、升等、Cash & Miles 與電子優惠券皆無法開立；12 月 16 日的里程手續已截止。首爾 '
    '不是雨天而是陰天：清晨的毛毛雨上午就停，最高 6°C、清晨 3°C，入夜多雲後轉晴。日落 17:15，'
    '光化門燈光今天照舊在暗下來的天空裡亮起。'
)
)
    ),
    'badge': '今日 — 聖水釀酒廠休店・韓亞改大韓',
    'calm': True,
    'status_b': (
    (
    '今天只有一處休息，明天中午前就回來：首爾釀酒廠聖水的 Taproom 全層包場休店，12 月 18 日'
    '（週五）12:00 重開。濟州市的姊妹麵條昨天週三定休，今天 09:00 起照常營業。冬季行程一切'
    '照舊 — 光化門燈光與市集每晚到 1 月 10 日、首爾廣場溜冰場 12 月 18 日（週五）開幕，'
    '而且今天起深夜方案啟動：87 條路線末班公車到 01:00，臨時計程車站設在 12/17、18、24。'
)
    ),
    'status_rows': [
        (
            '姊妹麵條 重開',
            '今日 09:00 起營業 — 09:00–18:00，休息 14:30–16:10，最後點餐 17:50；下次休息 23 日',
        ),
        (
            '12/17 釀酒廠',
            '今日全層包場休店，18 日 12:00 重開。沒有固定公休日，平常 12:00–24:00；合井店照常',
        ),
        (
            '首爾天氣',
            '清晨的毛毛雨上午就停，之後轉乾：最高 6°C、清晨 3°C，入夜多雲後轉晴',
        ),
        (
            '12/17 韓亞',
            '今日 OZ 改為 KE：酬賓機票、升等、Cash & Miles 與電子優惠券 12/17 00:00 至 12/18 14:00 的 38 小時內無法開立；12/16 的里程截止已過',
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
        ('K-ETA', '暫時免簽延長至 2027 年 12 月 31 日（法務部，11 月 23 日）。免簽入境者仍須在抵達前 3 天內提交 e-Arrival Card — 但入口網站維護期間（2026 年 12 月 14 日至 2027 年 1 月 25 日）改在機上或機場填紙本。'),
        ('燈光', '12/11–1/10 每晚 18:00–23:00，免費'),
        ('光雕', '光化門每 30 分鐘一場，18:00 起每晚 10 場，最後一場 22:30 — 僅到 1/3'),
        ('市集', '廣場南側，開到 22:00（週五、六 22:30），到 1/10'),
        ('入場', '不用票、不用預約、不用 App — 廣場任何人都能走進去'),
        ('末班公車', '12/17 起 87 條路線開到 01:00 — 週日與公休日除外'),
        ('其他路線', '正常 — 鐵路罷工計畫已撤回，協議 12/23 以 78.42% 贊成通過，列車正常行駛確定。首爾交通公社工會 12/30 以 88.48% 贊成（投票率 70.69%）通過 2026 年勞資協議 — 無罷工。12/31 首班車起，5 號線平日 5 班列車（5153、5694、5205、5207、5209）終點站到站延後 10 秒〜1 分鐘（首爾交通公社公告 2222233・輕微）（2026-12-30 確認）'),
    ],
    'go_h': '兩處，以及前後的幾天',
    'go_lead': '聖水釀酒廠今天整日休店，濟州麵店今天起照常營業；兩邊的休息都不超過一天。冬季行程其餘一切照計畫。',
    'go': [
        (
            '姊妹麵條（濟州市）',
            '漢谷巖路的豬肉湯麵店昨天是每週三定休，今天 09:00 起營業：09:00–18:00、14:30–16:10 休息、最後點餐 17:50，下次休息 12 月 23 日。濟州其他行程不受影響，排隊最短的是避開午餐時段。',
        ),
        (
            '首爾釀酒廠 聖水',
            '練兵場街的 Taproom 今天 12 月 17 日（週四）全館包場，全層休店，12 月 18 日（週五）12:00 重開。它沒有固定公休日，只在 12 月 1–3 日與 17 日包場時休息，其他日子 12:00–24:00。合井店今天照常營業。',
        ),
        (
            '今天在首爾',
            '毛毛雨上午就停。最高 6°C、入夜 4°C，晚上多雲，正適合去廣場：燈光 18:00–23:00、市集 17:30–22:00、市廳天空觀景台週四免費開到 21:00，午後則可去宮殿室內與博物館。日落 17:15。',
        ),
        (
            '明天 12 月 18 日',
            '釀酒廠 12:00 重開。天氣真正轉冷：白天 3°C、夜裡 −3°C，晚上需要厚外套。',
        ),
        (
            '12 月 18 日起',
            (
            '首爾廣場溜冰場週五 10:00 開幕、₩1,000；天氣真正轉冷，週五 3°C、週六 1°C，'
            '兩晚都在冰點以下。'
            )
        ),
        (
            '要確認的話',
            (
            '麵店看 Visit Jeju 的店家頁、釀酒廠看官方公告、聖誕清單看宮殿的休館規則 — '
            '都列在下面的「自己查」。'
            )
        ),
    ],
    'tl_h': '燈光與市集的時間表',
    'tl': [
        ('17:15', '日落。廣場已被市集與店家燈光點亮，光化門 18:00 點燈。'),
        ('17:30', '光化門市集在南側開場：巨大聖誕樹、手作雜貨、美食。週五、六開到 22:30。'),
        ('18:00', '光化門燈光節點燈：光化門第一場媒體立面演出，光雕同步點亮。'),
        ('18:00–22:30', '每 30 分鐘一場，每晚 10 場，最後一場 22:30 開始。此演出只到 1/3。'),
        ('21:00–22:00', '市廳天空觀景台（8–9 樓）免費免預約，週五、六開到 22:00，一樓機器人咖啡旁'
                        '有專用電梯。'),
        ('22:30', '最後一場開演，市集收攤（週五、六）。'),
        ('23:00', '熄燈。地鐵還在行駛，末班車約在午夜前後。'),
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
        ('計程車增量', '歲末夜晚追加 1,000 輛。週四、週五 22:00–02:00 的每小時平均從 11 月的 23,200 '
                       '輛提高到 24,200 輛。'),
        ('末班公車 01:00', '行經 11 個據點（弘大入口、江南站、鍾路2街、永登浦、新村、驛三、汝矣島、'
                           '建大入口、首爾站、明洞、九老站）的 87 條路線，12/17–31 延長。週日與公休日'
                           '不延長，照平常時刻。'),
        ('貓頭鷹公車', '深夜公車 14 條路線，12/17 起每晚 140 輛增為 168 輛（週二–六）。多出的 28 輛'
                       '集中在 01:00–02:00，一般公車末班之後仍有車。'),
    ],
    'city_h': '出發前',
    'city_lead': '關於廣場本身，四件值得知道的事。',
    'city': [
        ('免費', '燈光節與市集都免門票、免預約。唯一收費的是 12/18 起的首爾廣場溜冰場 ₩1,000。'),
        ('怎麼去', '5 號線光化門站 9 號出口就在廣場，7 號出口在廣場南端；站內的獬豸庭園連通道從'
                   '馬路下方穿過，下雨的晚上很好用。3 號線景福宮站、1、2 號線市廳站各一站。'
                   '附近 109 處已核對地點都在同一張地圖上。'),
        ('人潮', '週末晚上最擠，平日 20:00 後比較鬆。首爾市在資料入口網站公開光化門・德壽宮的即時擁擠度。'),
        (
        '穿著',
        '晚上 4–5°C，清晨的毛毛雨讓地面還是濕的：保暖外套、手套、好站的鞋。廣場沒有遮蔽，世宗大路的風會灌進來。',
    ),
    ],
    'wx_h': '今日首爾：小雨後轉多雲、6°C',
    'wx_b': (
    (
    (
    '09:00 前後還有毛毛雨，之後不會再下（上午降雨機率 69%、10:00 後 0%）。最高 6°C 出現在'
    ' 15:00 前後，清晨 3°C、入夜 4–5°C，半夜轉多雲到晴。週五不雨但更冷：白天 3°C、夜裡 −3°C；'
    '週六 1°C／−5°C。日落 17:15、日出 07:40，燈光今天照舊在暗下來的天空裡亮起。'
)
)
    ),
    'act_h': '三種情況 — 現在怎麼看',
    'act': [
        (
            '今天在首爾',
            '早上濕、晚上乾：燈光 18:00–23:00、市集 17:30–22:00、市廳天空觀景台免費開到 21:00，午後去宮殿室內與博物館。搭 5 號線到光化門，帶外套比帶傘重要。',
        ),
        (
            '濟州 麵店',
            '今天 09:00–18:00 營業，休息 14:30–16:10，最後點餐 17:50。下次休息 12 月 23 日；濟州市內的市場與海鮮店照常。',
        ),
        (
            '聖水 釀酒廠（今天）',
            '今天全館包場，全天休店。18 日 12:00 起再開；今天可去合井店。',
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
        ('姊妹麵條 — Visit Jeju', 'https://www.visitjeju.net/',
         '店家頁：每週三定休、09:00–18:00、休息 14:30–16:10、最後點餐 17:50。'),
        ('首爾釀酒廠', 'https://www.seoulbrewery.com/',
         '釀酒廠自己的公告：12 月臨時休店（1–3 日與 17 日）與 12:00–24:00 的 Taproom。'),
        ('大韓航空 — 韓亞整合', 'https://www.koreanair.com/',
         '12 月 17 日背後的航空公告：里程截止、38 小時凍結、OZ 改 KE。'),
        ('宮殿 — 公休日規則', 'https://royal.khs.go.kr/ROYAL/contents/R702000000.do/',
         '12 月 25 日清單的依據：休館日遇公休日則開館，改由之後第一個非公休日休館。'),
        ('首爾冬季慶典', 'https://winterfestival.co.kr/en/', '官方節目與各場地時間。'),
        ('Seoul Light Gwanghwamun', 'https://www.seoullightgwanghwamun.com/en', '慶典官網：作品與放映時間。'),
        ('即時人潮', 'https://data.seoul.go.kr/SeoulRtd/map', '首爾市光化門與德壽宮即時人潮地圖。'),
        ('KORAIL', 'https://www.korail.com/', '官方運行公告；客服 1588-7788，站務員可說英語。'),
        ('TOPIS', 'https://topis.seoul.go.kr/', '公車到站、貓頭鷹公車路線與交通狀況，市交通中心。'),
        ('首爾市（英文）', 'https://english.seoul.go.kr/', '市政府公告；120 可說英語，觀光熱線 1330 為 24 小時。'),
    ],
    'faq_h': '常見問題',
    'faq': [
        (
        '姊妹麵條今天有開嗎？',
        '有。濟州市這家麵店昨天是每週三定休，今天 09:00 起營業：09:00–18:00、14:30–16:10 休息、最後點餐 17:50。下次休息 12 月 23 日，排隊最短的是避開午餐時段。',
    ),
        (
        '聖水釀酒廠今天有開嗎？',
        '沒有。首爾釀酒廠聖水今天 12 月 17 日（週四）全館包場，全層休店，18 日 12:00 重開。它沒有固定公休日，只在 12 月 1–3 日與 17 日包場時休息，其他日子 12:00–24:00。',
    ),
        (
        '韓亞的變動，今天要注意什麼？',
        '今天就是切換日：班號由 OZ 改為 KE，今天 00:00 至 12 月 18 日 14:00，酬賓機票、升等、Cash & Miles 與電子優惠券都無法開立。已開立的機票照常有效，12 月 16 日的里程截止已結束。',
    ),
        ('今天有公休的地方嗎？',
         '首爾 18 處把 12 月 25 日公告為營業日，已核對的 109 處中沒有任何一處把這天列為公休；'
         '宮殿依宮殿規則，休館日遇公休日改為開館。清單免費、不用註冊。'),
        ('燈光要門票嗎？',
         '不用。Seoul Light Gwanghwamun 與光化門市集免費、不用預約，直接走進廣場。只有首爾廣場'
         '溜冰場收費 ₩1,000，12 月 18 日開幕。'),
        ('幾點去比較好？', '18:00 第一場光雕，光化門亮起的那一刻。平日 20:00 後最鬆，週五、週六晚上最擠，市集也開到 22:30。'),
        ('光雕每晚都有嗎？',
         '每晚 18:00 起、每 30 分鐘一場、一晚 10 場、最後一場 22:30 — 但只到 1 月 3 日。'
         '1 月 4 日至 10 日只剩燈光雕塑與市集。'),
        ('看完怎麼回家？',
         '地鐵開到約午夜。之後可搭貓頭鷹公車（週二至週六）或計程車。'),
        ('公車真的開到 01:00 嗎？',
         '12 月 17 日至 31 日是的：經過 11 個樞紐的 87 條路線，末班車在 01:00 前抵達樞紐站。'
         '週日與公休日沒有，且延長從 17 日才開始。'),
        ('這種天氣值得出門嗎？',
         '去廣場值得，帶把傘：燈光不受天空影響，市集的攤位有遮雨。想不淋雨，就選宮殿室內、'
         '國立中央博物館（週三到 21:00）與國立現代美術館首爾（到 21:00，18:00 後免費）。'),
        ('鐵路罷工還在嗎？',
         '沒有。原定 12 月 10 日的罷工在 12 月 9 日 23:55 取消，之後所有列車照正常時刻行駛。'
         '工會會員 12 月 23 日以 78.42% 贊成通過協議，總罷工計畫已撤回，列車依正常時刻表行駛（2026-12-23 確認）。另，產別工會轉換表決遭否決（贊成 43.82%・反對 55.50%）；KORAIL Networks 3 個分會的另一爭議，並非本線列車停駛確定。'),
        ('入境韓國需要 K-ETA 嗎？',
         '適用暫時免簽的國家不需要，免簽已由法務部於 11 月 23 日延長至 2027 年 12 月 31 日。'
         '沒有 K-ETA 入境者，須在抵達前 3 天內提交 e-Arrival Card；有效的 K-ETA 可替代。'),
        ('下雨或下雪怎麼辦？', '燈光照常，計程車站雨雪天也運作。市集在戶外但攤位有遮雨；清溪川的拱廊與市廳展望台是不淋雨的選擇。'),
    ],
    'src_h': '資料來源',
    'src': [
        ('12/16', 'Visit Jeju — 姊妹麵條', 'https://www.visitjeju.net/',
         '每週三定休；09:00–18:00、休息 14:30–16:10、最後點餐 17:50 — 休息當天 12 月 16 日'
         '上午查閱'),
        ('12/16', '濟州地圖（jejumap.kr）', 'https://www.jejumap.kr/', '同樣的營業時間與週三休息，同一天上午確認'),
        ('12/17', '首爾釀酒廠', 'https://www.seoulbrewery.com/',
         '官方 12 月的臨時休業（1–3 日與 17 日）與沒有固定公休日的 12:00–24:00 Taproom — 包場當天 12 月 17 日早上再次確認'),
        ('12/10 16:44', '首爾市 — naesohnan', 'https://mediahub.seoul.go.kr/archives/2020319',
         'Seoul Light Gwanghwamun 12/11–1/10、18:00–23:00；光雕 18:00 起每 30 分鐘、每晚 10 '
         '場、最後 22:30，僅到 1/3；市廳展望台夜間開放 12/11–2/9，含週日'),
        ('12/10 16:08', '首爾市 — naesohnan', 'https://mediahub.seoul.go.kr/archives/2020321',
         '年末深夜方案：87 條路線 17–31 日開到 01:00、貓頭鷹公車 140 增至 168 輛、'
         '年末夜晚加開 1,000 輛計程車'),
        ('12/10', '首爾冬季慶典', 'https://english.seoul.go.kr/2026-seoul-winter-festival/',
         '七個場地與日期；光化門市集 17:30–22:00，週五、六到 22:30'),
        ('12/10', '首爾冬季慶典 — 節目', 'https://winterfestival.co.kr/en/program-festivals',
         '各場地官方時間（燈光 18:00–23:00）與滑冰場 ₩1,000 入場費'),
        ('{src_short}, {time}', 'Apple Weather',
         'https://developer.apple.com/weatherkit/data-source-attribution/',
         '今日首爾預報：09:00 前後毛毛雨後轉乾，最高 6°C、最低 3°C，半夜轉晴'),
        ('12/9', '宮殿・王陵管理團', 'https://royal.khs.go.kr/ROYAL/contents/R702000000.do/',
         '首爾 18 處 12 月 25 日清單的依據 — 宮殿休館規則與公休日例外'),
        ('12/4', '大韓航空 — 公告', 'https://www.koreanair.com/',
         '12 月 17 日整合：12 月 16 日里程截止、38 小時凍結、OZ 改 KE、仁川 T2 報到列變更'),
        ('11/23', 'K-ETA 入口網站 — 法務部',
         'https://www.k-eta.go.kr/portal/board/viewboarddetail.do?bbsSn=332884&locale=en',
         'K-ETA 暫時免簽延長至 2027 年 12 月 31 日；無 K-ETA 入境者的 e-Arrival Card'),
        ('11/5', '韓國觀光公社', 'https://english.visitkorea.or.kr/',
         'App 叫車機場計程車 30% 折扣，2026 年 11 月 5 日至 12 月 31 日；k.ride 或 GoHanpass，'
         '優惠碼在七處「Ride App Pickup」指示牌上'),
    ],
    'foot': ('Korea Travel Bible · 免費、免註冊，本頁沒有任何聯盟行銷連結。'
             '若與市府或主辦單位的公告不同，以他們為準。'),
}

PAGES['cn'] = {
    'path': 'cn/alerts/index.html', 'lang_attr': 'zh-CN', 'locale': 'zh_CN',
    'title': '圣水酿酒厂今休・济州面店已重开',
    'desc': (
    (
    '首尔酿酒厂圣水今日全层包场歇店，18 日 12:00 重开；济州姊妹面条今日 09:00 起照常营业。'
    '韩亚今日起改为大韩航空。首尔小雨后转多云，6/4°C。'
)
    ),
    'kicker': 'Korea Travel Bible · 韩国交通提醒',
    'h1': '{cjk_day}首尔：圣水酿酒厂今休，济州面店已重开',
    'sub': (
    (
    (
    '{cjk_date} {time}（韩国时间）核对。已核对的 109 处里，今天只有一处休息：首尔酿酒厂圣水的 '
    'Taproom 全层包场，今日歇店，12 月 18 日（周五）12:00 重开（没有固定公休日，平常 '
    '12:00–24:00，合井店照常营业）。济州正好相反：汉谷岩路的姊妹面条昨天周三定休，今天 '
    '09:00 起营业（09:00–18:00，休息 14:30–16:10，最后点餐 17:50，下次休息 12 月 23 日）。'
    '今天也是韩亚的日子：班号由 OZ 改为 KE，今日 00:00 至 12 月 18 日 14:00 的 38 小时内，'
    '奖励机票、升舱、Cash & Miles 与电子优惠券都无法开具；12 月 16 日的里程手续已截止。首尔 '
    '不是雨天而是阴天：清晨的毛毛雨上午就停，最高 6°C、清晨 3°C，入夜多云后转晴。日落 17:15，'
    '光化门灯光今天照旧在暗下来的天空里亮起。'
)
)
    ),
    'badge': '今日 — 圣水酿酒厂歇店・韩亚改大韩',
    'calm': True,
    'status_b': (
    (
    '今天只有一处休息，明天中午前就回来：首尔酿酒厂圣水的 Taproom 全层包场歇店，12 月 18 日'
    '（周五）12:00 重开。济州市的姊妹面条昨天周三定休，今天 09:00 起照常营业。冬季行程一切'
    '照旧 — 光化门灯光与市集每晚到 1 月 10 日、首尔广场溜冰场 12 月 18 日（周五）开幕，'
    '而且今天起深夜方案启动：87 条路线末班公交到 01:00，临时出租车站设在 12/17、18、24。'
)
    ),
    'status_rows': [
        (
            '姊妹面条 重开',
            '今日 09:00 起营业 — 09:00–18:00，休息 14:30–16:10，最后点餐 17:50；下次休息 23 日',
        ),
        (
            '12/17 酿酒厂',
            '今日全层包场歇店，18 日 12:00 重开。没有固定公休日，平常 12:00–24:00；合井店照常',
        ),
        (
            '首尔天气',
            '清晨的毛毛雨上午就停，之后转干：最高 6°C、清晨 3°C，入夜多云后转晴',
        ),
        (
            '12/17 韩亚',
            '今日 OZ 改为 KE：奖励机票、升舱、Cash & Miles 与电子优惠券 12/17 00:00 至 12/18 14:00 的 38 小时内无法开具；12/16 的里程截止已过',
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
        ('K-ETA', '暂时免签延长至 2027 年 12 月 31 日（法务部，11 月 23 日）。免签入境者仍须在抵达前 3 天内提交 e-Arrival Card — 但入口网站维护期间（2026 年 12 月 14 日至 2027 年 1 月 25 日）改为机上或机场填纸本。'),
        ('灯光', '12/11–1/10 每晚 18:00–23:00，免费'),
        ('光雕', '光化门每 30 分钟一场，18:00 起每晚 10 场，最后一场 22:30 — 仅到 1/3'),
        ('市集', '广场南侧，开到 22:00（周五、六 22:30），到 1/10'),
        ('入场', '不用票、不用预约、不用 App — 广场任何人都能走进去'),
        ('末班公交', '12/17 起 87 条线路开到 01:00 — 周日与公休日除外'),
        ('其他线路', '正常 — 铁路罢工计划已撤回，协议 12/23 以 78.42% 赞成通过，列车正常运行确定。首尔交通公社工会 12/30 以 88.48% 赞成（投票率 70.69%）通过 2026 年劳资协议 — 无罢工。12/31 首班车起，5 号线平日 5 班列车（5153、5694、5205、5207、5209）终点站到站延后 10 秒〜1 分钟（首尔交通公社公告 2222233・轻微）（2026-12-30 确认）'),
    ],
    'go_h': '两处，以及前后的几天',
    'go_lead': '圣水酿酒厂今天整日歇店，济州面店今天起照常营业；两边的休息都不超过一天。冬季行程其余一切照计划。',
    'go': [
        (
            '姊妹面条（济州市）',
            '汉谷岩路的猪肉汤面店昨天是每周三定休，今天 09:00 起营业：09:00–18:00、14:30–16:10 休息、最后点餐 17:50，下次休息 12 月 23 日。济州其他行程不受影响，排队最短的是避开午餐时段。',
        ),
        (
            '首尔酿酒厂 圣水',
            '练兵场街的 Taproom 今天 12 月 17 日（周四）全馆包场，全层歇店，12 月 18 日（周五）12:00 重开。它没有固定公休日，只在 12 月 1–3 日与 17 日包场时休息，其他日子 12:00–24:00。合井店今天照常营业。',
        ),
        (
            '今天在首尔',
            '毛毛雨上午就停。最高 6°C、入夜 4°C，晚上多云，正适合去广场：灯光 18:00–23:00、市集 17:30–22:00、市厅天空观景台周四免费开到 21:00，午后则可去宫殿室内与博物馆。日落 17:15。',
        ),
        (
            '明天 12 月 18 日',
            '酿酒厂 12:00 重开。天气真正转冷：白天 3°C、夜里 −3°C，晚上需要厚外套。',
        ),
        (
            '12 月 18 日起',
            (
            '首尔广场滑冰场周五 10:00 开幕、₩1,000；天气真正转冷，周五 3°C、周六 1°C，'
            '两晚都在冰点以下。'
            )
        ),
        (
            '要确认的话',
            (
            '面店看 Visit Jeju 的店家页、酿酒厂看官方公告、圣诞清单看宫殿的休馆规则 — '
            '都列在下面的「自己查」。'
            )
        ),
    ],
    'tl_h': '灯光与市集的时间表',
    'tl': [
        ('17:15', '日落。广场已被市集与店家灯光点亮，光化门 18:00 亮灯。'),
        ('17:30', '光化门市集在南侧开场：巨大圣诞树、手作杂货、美食。周五、六开到 22:30。'),
        ('18:00', '光化门灯光节亮灯：光化门第一场媒体立面演出，光雕同时点亮。'),
        ('18:00–22:30', '每 30 分钟一场，每晚 10 场，最后一场 22:30 开始。此演出只到 1/3。'),
        ('21:00–22:00', '市厅天空观景台（8–9 层）免费免预约，周五、六开到 22:00，一层机器人咖啡旁'
                        '有专用电梯。'),
        ('22:30', '最后一场开演，市集收摊（周五、六）。'),
        ('23:00', '熄灯。地铁还在运行，末班车约在午夜前后。'),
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
        ('出租车增量', '岁末夜晚追加 1,000 辆。周四、周五 22:00–02:00 的每小时平均从 11 月的 23,200 '
                       '辆提高到 24,200 辆。'),
        ('末班公交 01:00', '经过 11 个据点（弘大入口、江南站、钟路2街、永登浦、新村、驿三、汝矣岛、'
                           '建大入口、首尔站、明洞、九老站）的 87 条线路，12/17–31 延长。周日与公休日'
                           '不延长，照平常时刻。'),
        ('夜猫子公交', '深夜公交 14 条线路，12/17 起每晚 140 辆增为 168 辆（周二–六）。多出的 28 辆'
                       '集中在 01:00–02:00，普通公交末班之后仍有车。'),
    ],
    'city_h': '出发前',
    'city_lead': '关于广场本身，四件值得知道的事。',
    'city': [
        ('免费', '灯光节与市集都免门票、免预约。唯一收费的是 12/18 起的首尔广场溜冰场 ₩1,000。'),
        ('怎么去', '5 号线光化门站 9 号出口就在广场，7 号出口在广场南端；站内的獬豸庭园连通道从'
                   '马路下方穿过，下雨的晚上很好用。3 号线景福宫站、1、2 号线市厅站各一站。'
                   '附近 109 处已核对地点都在同一张地图上。'),
        ('人潮', '周末晚上最挤，平日 20:00 后比较松。首尔市在数据门户公开光化门・德寿宫的实时拥挤度。'),
        (
        '穿着',
        '晚上 4–5°C，清晨的毛毛雨让地面还是湿的：保暖外套、手套、好站的鞋。广场没有遮蔽，世宗大路的风会灌进来。',
    ),
    ],
    'wx_h': '今日首尔：小雨后转多云、6°C',
    'wx_b': (
    (
    (
    '09:00 前后还有毛毛雨，之后不会再下（上午降雨概率 69%、10:00 后 0%）。最高 6°C 出现在'
    ' 15:00 前后，清晨 3°C、入夜 4–5°C，半夜转多云到晴。周五不下但更冷：白天 3°C、夜里 −3°C；'
    '周六 1°C／−5°C。日落 17:15、日出 07:40，灯光今天照旧在暗下来的天空里亮起。'
)
)
    ),
    'act_h': '三种情况 — 现在怎么看',
    'act': [
        (
            '今天在首尔',
            '早上湿、晚上干：灯光 18:00–23:00、市集 17:30–22:00、市厅天空观景台免费开到 21:00，午后去宫殿室内与博物馆。乘 5 号线到光化门，带外套比带伞重要。',
        ),
        (
            '济州 面店',
            '今天 09:00–18:00 营业，休息 14:30–16:10，最后点餐 17:50。下次休息 12 月 23 日；济州市内的市场与海鲜店照常。',
        ),
        (
            '圣水 酿酒厂（今天）',
            '今天全馆包场，全天歇店。18 日 12:00 起再开；今天可去合井店。',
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
        ('姊妹面条 — Visit Jeju', 'https://www.visitjeju.net/',
         '店家页：每周三定休、09:00–18:00、休息 14:30–16:10、最后点餐 17:50。'),
        ('首尔酿酒厂', 'https://www.seoulbrewery.com/',
         '酿酒厂自己的公告：12 月临时歇店（1–3 日与 17 日）与 12:00–24:00 的 Taproom。'),
        ('大韩航空 — 韩亚整合', 'https://www.koreanair.com/',
         '12 月 17 日背后的航空公告：里程截止、38 小时冻结、OZ 改 KE。'),
        ('宫殿 — 公休日规则', 'https://royal.khs.go.kr/ROYAL/contents/R702000000.do/',
         '12 月 25 日清单的依据：休馆日遇公休日则开馆，改由之后第一个非公休日休馆。'),
        ('首尔冬季庆典', 'https://winterfestival.co.kr/en/', '官方节目与各场地时间。'),
        ('Seoul Light Gwanghwamun', 'https://www.seoullightgwanghwamun.com/en', '庆典官网：作品与放映时间。'),
        ('实时人流', 'https://data.seoul.go.kr/SeoulRtd/map', '首尔市光化门与德寿宫实时人流地图。'),
        ('KORAIL', 'https://www.korail.com/', '官方运行公告；客服 1588-7788，站务员可说英语。'),
        ('TOPIS', 'https://topis.seoul.go.kr/', '公交到站、夜猫子公交线路与交通状况，市交通中心。'),
        ('首尔市（英文）', 'https://english.seoul.go.kr/', '市政府公告；120 可说英语，观光热线 1330 为 24 小时。'),
    ],
    'faq_h': '常见问题',
    'faq': [
        (
        '姊妹面条今天有开吗？',
        '有。济州市这家面店昨天是每周三定休，今天 09:00 起营业：09:00–18:00、14:30–16:10 休息、最后点餐 17:50。下次休息 12 月 23 日，排队最短的是避开午餐时段。',
    ),
        (
        '圣水酿酒厂今天有开吗？',
        '没有。首尔酿酒厂圣水今天 12 月 17 日（周四）全馆包场，全层歇店，18 日 12:00 重开。它没有固定公休日，只在 12 月 1–3 日与 17 日包场时休息，其他日子 12:00–24:00。',
    ),
        (
        '韩亚的变动，今天要注意什么？',
        '今天就是切换日：班号由 OZ 改为 KE，今天 00:00 至 12 月 18 日 14:00，奖励机票、升舱、Cash & Miles 与电子优惠券都无法开具。已开具的机票照常有效，12 月 16 日的里程截止已结束。',
    ),
        ('今天有公休的地方吗？',
         '首尔 18 处把 12 月 25 日公告为营业日，已核对的 109 处中没有任何一处把这天列为公休；'
         '宫殿按宫殿规则，休馆日遇公休日改为开馆。清单免费、不用注册。'),
        ('灯光要门票吗？',
         '不用。Seoul Light Gwanghwamun 与光化门市集免费、不用预约，直接走进广场。只有首尔广场'
         '滑冰场收费 ₩1,000，12 月 18 日开幕。'),
        ('几点去比较好？', '18:00 第一场光雕，光化门亮起的那一刻。平日 20:00 后最松，周五、周六晚上最挤，市集也开到 22:30。'),
        ('光雕每晚都有吗？',
         '每晚 18:00 起、每 30 分钟一场、一晚 10 场、最后一场 22:30 — 但只到 1 月 3 日。'
         '1 月 4 日至 10 日只剩灯光雕塑与市集。'),
        ('看完怎么回家？',
         '地铁开到约午夜。之后可搭夜猫子公交（周二至周六）或出租车。'),
        ('公交真的开到 01:00 吗？',
         '12 月 17 日至 31 日是的：经过 11 个枢纽的 87 条线路，末班车在 01:00 前抵达枢纽站。'
         '周日与公休日没有，且延长从 17 日才开始。'),
        ('这种天气值得出门吗？',
         '去广场值得，带把伞：灯光不受天空影响，市集的摊位有遮雨。想不淋雨，就选宫殿室内、'
         '国立中央博物馆（周三到 21:00）与国立现代美术馆首尔（到 21:00，18:00 后免费）。'),
        ('铁路罢工还在吗？',
         '没有。原定 12 月 10 日的罢工在 12 月 9 日 23:55 取消，之后所有列车按正常时刻运行。'
         '工会会员 12 月 23 日以 78.42% 赞成通过协议，总罢工计划已撤回，列车按正常时刻表运行（2026-12-23 确认）。另，产业工会转换表决遭否决（赞成 43.82%・反对 55.50%）；KORAIL Networks 3 个分会的另一争议，并非干线列车停运确定。'),
        ('入境韩国需要 K-ETA 吗？',
         '适用暂时免签的国家不需要，免签已由法务部于 11 月 23 日延长至 2027 年 12 月 31 日。'
         '没有 K-ETA 入境者，须在抵达前 3 天内提交 e-Arrival Card；有效的 K-ETA 可替代。'),
        ('下雨或下雪怎么办？', '灯光照常，出租车站雨雪天也运作。市集在户外但摊位有遮雨；清溪川的拱廊与市厅展望台是不淋雨的选择。'),
    ],
    'src_h': '资料来源',
    'src': [
        ('12/16', 'Visit Jeju — 姊妹面条', 'https://www.visitjeju.net/',
         '每周三定休；09:00–18:00、休息 14:30–16:10、最后点餐 17:50 — 休息当天 12 月 16 日'
         '上午查阅'),
        ('12/16', '济州地图（jejumap.kr）', 'https://www.jejumap.kr/', '同样的营业时间与周三休息，同一天上午确认'),
        ('12/17', '首尔酿酒厂', 'https://www.seoulbrewery.com/',
         '官方 12 月的临时停业（1–3 日与 17 日）与没有固定公休日的 12:00–24:00 Taproom — 包场当天 12 月 17 日早上再次确认'),
        ('12/10 16:44', '首尔市 — naesohnan', 'https://mediahub.seoul.go.kr/archives/2020319',
         'Seoul Light Gwanghwamun 12/11–1/10、18:00–23:00；光雕 18:00 起每 30 分钟、每晚 10 '
         '场、最后 22:30，仅到 1/3；市厅展望台夜间开放 12/11–2/9，含周日'),
        ('12/10 16:08', '首尔市 — naesohnan', 'https://mediahub.seoul.go.kr/archives/2020321',
         '年末深夜方案：87 条线路 17–31 日开到 01:00、夜猫子公交 140 增至 168 辆、'
         '年末夜晚加开 1,000 辆出租车'),
        ('12/10', '首尔冬季庆典', 'https://english.seoul.go.kr/2026-seoul-winter-festival/',
         '七个场地与日期；光化门市集 17:30–22:00，周五、六到 22:30'),
        ('12/10', '首尔冬季庆典 — 节目', 'https://winterfestival.co.kr/en/program-festivals',
         '各场地官方时间（灯光 18:00–23:00）与滑冰场 ₩1,000 入场费'),
        ('{src_short}, {time}', 'Apple Weather',
         'https://developer.apple.com/weatherkit/data-source-attribution/',
         '今日首尔预报：09:00 前后毛毛雨后转干，最高 6°C、最低 3°C，半夜转晴'),
        ('12/9', '宫殿・王陵管理团', 'https://royal.khs.go.kr/ROYAL/contents/R702000000.do/',
         '首尔 18 处 12 月 25 日清单的依据 — 宫殿休馆规则与公休日例外'),
        ('12/4', '大韩航空 — 公告', 'https://www.koreanair.com/',
         '12 月 17 日整合：12 月 16 日里程截止、38 小时冻结、OZ 改 KE、仁川 T2 值机列变更'),
        ('11/23', 'K-ETA 门户 — 法务部',
         'https://www.k-eta.go.kr/portal/board/viewboarddetail.do?bbsSn=332884&locale=en',
         'K-ETA 暂时免签延长至 2027 年 12 月 31 日；无 K-ETA 入境者的 e-Arrival Card'),
        ('11/5', '韩国观光公社', 'https://english.visitkorea.or.kr/',
         'App 叫车机场出租车 30% 折扣，2026 年 11 月 5 日至 12 月 31 日；k.ride 或 GoHanpass，'
         '优惠码在七处「Ride App Pickup」指示牌上'),
    ],
    'foot': ('Korea Travel Bible · 免费、免注册，本页没有任何联盟推广链接。'
             '若与市府或主办方的公告不同，以他们为准。'),
}

PAGES['es'] = {
    'path': 'es/alerts/index.html', 'lang_attr': 'es', 'locale': 'es_ES',
    'title': 'Cervecería de Seúl cerrada hoy; fideos de Jeju abiertos',
    'desc': (
    (
    (
    (
    (
    'Seoul Brewery Seongsu cierra hoy y reabre el 18 a las 12:00; Jamae Guksu, en Jeju, '
    'abre a las 09:00. Asiana pasa hoy a Korean Air. Seúl: llovizna, 6/4 °C.'
)
)
)
)
    ),
    'kicker': 'Korea Travel Bible · avisos de viaje',
    'h1': (
    'Seúl, {es_day}: una cervecería de Seúl cierra todo el día y un local de fideos de Jeju vuelve a abrir'
    ),
    'sub': (
    (
    (
    'Revisado el {es_long}, {time} KST. De los 109 lugares comprobados solo uno está cerrado '
    'hoy: la taproom de Seoul Brewery en Seongsu, que cierra todas las plantas por un alquiler '
    'privado y reabre el viernes 18 de diciembre a las 12:00 (sin día de cierre regular; el '
    'resto de los días, 12:00–24:00, y la sede de Hapjeong no se ve afectada). En Jeju es al '
    'revés: Jamae Guksu, en Hanggollam-gil, volvió a abrir a las 09:00 de esta mañana tras su '
    'miércoles habitual y funciona 09:00–18:00 con una pausa de 14:30 a 16:10 y el último pedido '
    'a las 17:50; el próximo cierre es el 23 de diciembre. Hoy es además el día de Asiana: los '
    'números de vuelo pasan de OZ a KE y, desde las 00:00 de hoy hasta las 14:00 del 18 de '
    'diciembre —38 horas—, no se pueden emitir billetes premio, upgrades, Cash & Miles ni '
    'e-coupons, mientras que los plazos de millas del 16 de diciembre ya cerraron. Seúl está '
    'gris más que mojada: la llovizna de antes del amanecer se va a media mañana, 6 °C de '
    'máxima, 3 °C de madrugada y nubes que se abren de noche. El sol se pone a las 17:15, así '
    'que las luces de Gwanghwamun siguen encendiéndose contra un cielo oscuro.'
)
)
    ),
    'badge': 'HOY — CERVECERÍA DE SEONGSU CERRADA · ASIANA CAMBIA',
    'calm': True,
    'status_b': (
    (
    'Hoy cierra un solo lugar, y vuelve antes del mediodía de mañana: la taproom de Seoul Brewery'
    'en Seongsu cierra todas las plantas por un alquiler privado y reabre el 18 de diciembre a las'
    '12:00. Jamae Guksu, en la ciudad de Jeju, volvió a abrir a las 09:00 de esta mañana tras su'
    'miércoles habitual. Todo lo que lleva el plan de invierno sigue en pie —las luces y el mercado'
    'de Gwanghwamun cada noche hasta el 10 de enero, la pista de hielo de la Plaza de Seúl desde el'
    'viernes 18 de diciembre— y desde hoy arranca el plan de madrugada: el último autobús a la 01:00'
    'en 87 rutas y paradas de taxi temporales los días 17, 18 y 24 de diciembre.'
)
    ),
    'status_rows': [
        (
            'Jamae Guksu, reabierto',
            'Abierto otra vez desde las 09:00 de hoy — 09:00–18:00, pausa 14:30–16:10, último pedido 17:50; cierra de nuevo el 23 dic',
        ),
        (
            'Cervecería, hoy',
            'Cerrada todas las plantas hoy por un alquiler privado; vuelve el 18 dic a las 12:00. Sin día de cierre regular: 12:00–24:00 el resto; Hapjeong abre',
        ),
        (
            'Seúl hoy',
            'Llovizna antes del amanecer y seco desde media mañana: 6 °C de máxima, 3 °C de madrugada, tarde nublada y noche con claros',
        ),
        (
            '17 dic Asiana',
            'OZ pasa a KE hoy: billetes premio, upgrades, Cash & Miles y e-coupons no se emiten desde las 00:00 del 17 dic hasta las 14:00 del 18 dic (38 horas). Los plazos de millas del 16 dic ya cerraron.',
        ),
        (
            '17 dic Incheon T2',
            (
            'El check-in de Jin Air pasa de la fila E a la J, y la entrega de equipaje '
            'automática de la F a la L.'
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
            '30% de descuento en viajes pedidos por app desde siete aeropuertos hasta '
            'el 31 de diciembre: k.ride o GoHanpass, el código en el cartel del punto '
            'Ride App Pickup. Los cupones pueden agotarse antes.'
            )
        ),
        (
            'K-ETA',
            (
            'La exención temporal llega ahora al 31 de diciembre de 2027 (Ministerio de '
            'Justicia, 23 de noviembre). Entrar sin ella sigue exigiendo una e-Arrival '
            'card en los tres días previos a la llegada — salvo mientras el portal esté '
            'en mantenimiento (14 de diciembre de 2026 – 25 de enero de 2027), cuando se '
            'usa la tarjeta en papel.'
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
            'lado sur de la plaza, hasta las 22:00 (viernes y sábado 22:30), hasta el 10 '
            'de enero'
            )
        ),
        ('Entrada', 'sin entrada, sin reserva, sin app: la plaza es de cualquiera'),
        ('Último bus', '01:00 en 87 rutas desde el 17 — no los domingos ni festivos'),
        (
            'Resto de la red',
            'normal — plan de huelga ferroviaria retirado; el acuerdo se ratificó el 23 dic (78,42% a favor) y los trenes circulan con normalidad. El sindicato de Seoul Metro ratificó su acuerdo salarial 2026 el 30 dic (88,48% a favor, participación 70,69%) — sin huelga. Desde el 31 dic, cinco trenes de la Línea 5 en día laborable (5153, 5694, 5205, 5207, 5209) llegan hasta 1 minuto más tarde a la última estación (aviso 2222233, menor) (comprobado el 2026-12-30)'
        ),
    ],
    'go_h': 'Los dos lugares y los días de alrededor',
    'go_lead': (
    'La cervecería de Seongsu cierra todo el día de hoy y el local de fideos de Jeju vuelve a abrir; ningún cierre dura más de un día. El resto del calendario de invierno sigue como estaba.'
    ),
    'go': [
        (
            'Jamae Guksu, ciudad de Jeju',
            'El local de fideos de cerdo de Hanggollam-gil estuvo cerrado por su miércoles habitual y volvió a abrir a las 09:00 de esta mañana: 09:00–18:00, una pausa de 14:30 a 16:10, el último pedido a las 17:50, y el próximo cierre es el 23 de diciembre. Nada más de tu lista de Jeju se ve afectado, y la cola es más corta fuera de la hora de comer.',
        ),
        (
            'Seoul Brewery, Seongsu',
            'La taproom de Yeonmujang-gil cierra todas las plantas hoy, jueves 17 de diciembre, por un alquiler privado del edificio completo, y abre otra vez el viernes 18 de diciembre a las 12:00. No tiene día de cierre regular: solo cierra por los alquileres privados del 1 al 3 y el 17 de diciembre, y el resto de los días funciona 12:00–24:00. La sede de Hapjeong abre hoy como siempre.',
        ),
        (
            'Si estás en Seúl hoy',
            'La llovizna se va a media mañana: 6 °C de máxima, 4 °C después de anochecer y una tarde nublada que le sienta bien a la plaza — luces 18:00–23:00, mercado 17:30–22:00, el mirador del Ayuntamiento gratis hasta las 21:00 un jueves, y los museos hasta las 18:00 (MMCA Seúl gratis desde las 18:00 en sus días de apertura nocturna, miércoles y sábado). El sol se pone a las 17:15.',
        ),
        (
            'Mañana, 18 de diciembre',
            'La cervecería abre otra vez a las 12:00. El aire se vuelve frío de verdad: 3 °C de día y −3 °C de noche, así que hace falta un abrigo serio.',
        ),
        (
            'Desde el 18 de diciembre',
            (
            'La pista de hielo de Seoul Plaza abre el viernes a las 10:00 por ₩1,000, y '
            'el aire se vuelve frío de verdad: 3 °C el viernes y 1 °C el sábado, las dos '
            'noches bajo cero.'
            )
        ),
        (
            'Dónde comprobarlo',
            (
            'La ficha de Visit Jeju del local, el aviso propio de la cervecería para el '
            '17 y la regla de palacios detrás de la lista de Navidad: todo enlazado en '
            'Compruébalo tú.'
            )
        ),
    ],
    'tl_h': 'Las luces y el mercado, hora por hora',
    'tl': [
        ('17:15', 'Se pone el sol. El mercado y los escaparates ya iluminan la plaza; la puerta se '
                  'enciende a las 18:00.'),
        ('17:30', 'Abre el mercado de Gwanghwamun en el lado sur: el árbol de Navidad gigante, '
                  'artesanía y comida. Viernes y sábado hasta las 22:30.'),
        ('18:00', 'Se encienden las luces: primer pase de la fachada en la puerta y las esculturas '
                  'de luz.'),
        ('18:00–22:30', 'Un pase cada 30 minutos, diez por noche, el último a las 22:30. La fachada '
                        'solo hasta el 3 de enero.'),
        ('21:00–22:00', 'El mirador del Ayuntamiento, plantas 8 y 9: gratis, sin reserva, hasta las '
                        '22:00 viernes y sábado, ascensor junto a la cafetería robot de la planta '
                        'baja.'),
        ('22:30', 'Empieza el último pase y cierra el mercado (viernes y sábado).'),
        ('23:00', 'Se apagan. El metro sigue y los últimos trenes salen hacia medianoche.'),
        ('00:00–02:00', 'Los autobuses búho (rutas N, de martes a sábado) circulan toda la noche, y desde '
                        'el 17 de diciembre hay 28 más en la hora de 01:00 a 02:00.'),
        ('17–31 dic', 'Último autobús urbano a la 01:00 en 87 rutas por 11 nodos, salvo domingos y '
                      'festivos.'),
    ],
    'aff_h': 'Qué hay y dónde',
    'aff_lead': 'Un festival, siete sedes, del 11 de diciembre al 31 de enero. Estas cinco están a '
                '20 minutos a pie de la plaza.',
    'aff': [
        ('Seoul Light Gwanghwamun', 'La puerta de Gwanghwamun y el lado norte de la plaza, 11 dic – '
                                    '10 ene, 18:00–23:00. Seis obras de fachada hechas para el techo '
                                    'y las puertas de la propia puerta por artistas coreanos e '
                                    'internacionales, más una exposición de esculturas de luz. El '
                                    'tema es «Yunseul, la superficie del tiempo»: luz sobre el agua.'),
        ('Mercado de Gwanghwamun', 'El lado sur de la plaza y la franja del parque de Sejongno, 11 dic – '
                                   '10 ene, 17:30–22:00, hasta las 22:30 viernes y sábado. Un pueblo de '
                                   'Papá Noel alrededor de un árbol gigante: artesanía de pequeños '
                                   'talleres, comida de temporada y zonas de foto.'),
        ('Mirador del Ayuntamiento', 'Plantas 8 y 9 del Ayuntamiento, gratis y sin reserva: hasta las '
                                     '21:00 de lunes a jueves, hasta las 22:00 viernes y sábado, y '
                                     'abierto los domingos de 10:00 a 21:00 hasta el 9 de febrero. Las '
                                     'luces vistas desde arriba.'),
        ('Festival de Faroles de Seúl', 'Arroyo Cheonggyecheon, 11 dic – 31 ene, 18:00–23:00, gratis. '
                                        'Faroles de papel hanji y esculturas de luz junto al agua, a '
                                        '10 minutos a pie al este de la plaza.'),
        ('Pista de hielo de Seoul Plaza', 'Seoul Plaza, del 18 de diciembre al 9 de febrero, ₩1,000 con '
                                          'patines y casco; 10:00–21:30 de domingo a jueves, hasta las '
                                          '00:30 viernes y sábado. Abre el viernes, una semana después '
                                          'de las luces.'),
    ],
    'ok_h': 'Volver a casa después de las 23:00',
    'ok': [
        ('Más taxis', 'La ciudad suma 1.000 taxis para las noches de fin de año y sube la media por '
                      'hora de jueves y viernes entre las 22:00 y las 02:00 de 23.200 en noviembre a '
                      '24.200.'),
        ('Último bus 01:00', '87 rutas urbanas por 11 nodos —Hongdae, estación de Gangnam, Jongno '
                             '2-ga, Yeongdeungpo, Sinchon, Yeoksam, Yeouido, estación de la '
                             'Universidad Konkuk, estación de Seúl, Myeongdong y estación de Guro— '
                             'del 17 al 31 de diciembre. Sin extensión los domingos ni festivos.'),
        ('Autobuses búho', '14 rutas nocturnas pasan de 140 autobuses por noche a 168 el 17 de '
                           'diciembre, de martes a sábado. Los 28 extra cubren la hora de 01:00 a '
                           '02:00, después del último bus normal.'),
    ],
    'city_h': 'Antes de ir',
    'city_lead': 'Cuatro cosas que conviene saber de la plaza.',
    'city': [
        (
            'Es gratis',
            (
            'Sin entrada y sin reserva para las luces y el mercado. Lo único que cuesta '
            'dinero es la pista de hielo, ₩1,000 desde el 18 de diciembre.'
            )
        ),
        (
            'Cómo llegar',
            (
            'Estación de Gwanghwamun (línea 5): la salida 9 sube a la plaza y la 7 a su '
            'extremo sur, y el pasaje Haechi Madang cruza bajo la calle, algo que se '
            'agradece en una noche de lluvia. Gwanghwamun (línea 3) y Ayuntamiento '
            '(líneas 1 y 2) están a una parada. Los 109 lugares verificados de alrededor '
            'están en un solo mapa.'
            )
        ),
        (
            'Cuánta gente',
            (
            'Las noches de fin de semana son las más llenas; entre semana después de las '
            '20:00 hay más calma. Seúl publica la ocupación en tiempo real de Gwanghwamun '
            'y Deoksugung en su portal de datos.'
            )
        ),
        (
        'Qué ponerse',
        '4–5 °C durante la tarde y el suelo húmedo tras la llovizna de la mañana: una capa de abrigo, guantes y zapatos para estar de pie. La plaza está a cielo abierto y el viento baja por Sejong-daero.',
    ),
    ],
    'wx_h': 'Seúl hoy: llovizna y luego un día seco y gris, 6 °C',
    'wx_b': (
    (
    (
    (
    'Llovizna hasta las 09:00 y después seco: 69% por la mañana y 0% desde las 10:00, 6 °C de '
    'máxima hacia las 15:00, 3 °C antes del amanecer y 4–5 °C después de anochecer, con claros de '
    'madrugada. El viernes es seco pero más frío —3 °C de día y −3 °C de noche— y el sábado 1 °C '
    '/ −5 °C. El sol se pone a las 17:15 y sale a las 07:40, así que las luces se encienden contra '
    'un cielo oscuro.'
)
)
)
    ),
    'act_h': 'Tres casos: cómo están ahora',
    'act': [
        (
            'En Seúl hoy',
            'Una tarde seca después de una mañana húmeda: luces 18:00–23:00, mercado 17:30–22:00, el mirador del Ayuntamiento gratis hasta las 21:00 y, por la tarde, los salones de los palacios y los museos. Línea 5 hasta Gwanghwamun; una capa de abrigo más que un paraguas.',
        ),
        (
            'Jeju, el local de fideos',
            'Abierto otra vez hoy de 09:00 a 18:00, con la pausa de 14:30 a 16:10 y el último pedido a las 17:50. Cierra de nuevo el 23 de diciembre; los mercados y los sitios de marisco de la ciudad de Jeju funcionan como siempre.',
        ),
        (
            'Seongsu, la cervecería hoy',
            'Cerrada todo el día por un alquiler privado. Vuelve el 18 a las 12:00 — o ve hoy a la sede de Hapjeong.',
        ),
    ],
    'free_h': 'Formas gratis de planear la noche',
    'free_lead': 'Sin cuenta, sin pago y sin instalar nada.',
    'free': [
        ('La ruta de esta noche, parada a parada', L('es', 'dayroute')),
        ('El mapa del metro con tarifas', L('es', 'transit')),
        ('Del aeropuerto al hotel: tiempo y tarifa', L('es', 'calc')),
        ('Dónde sigue abierto Seúl de noche', L('es', 'night')),
        ('Qué está abierto cerca de ti — 109 lugares verificados', L('es', 'nearby')),
    ],
    'chk_h': 'Compruébalo tú',
    'chk': [
        (
            'Jamae Guksu — Visit Jeju',
            'https://www.visitjeju.net/',
            (
            'la ficha del local: cerrado todos los miércoles, 09:00–18:00, pausa '
            '14:30–16:10, último pedido 17:50.'
            )
        ),
        (
            'Seoul Brewery',
            'https://www.seoulbrewery.com/',
            (
            'los avisos de la propia cervecería: los alquileres privados de diciembre (1–3 '
            'y 17) y el taproom de 12:00 a 24:00.'
            )
        ),
        (
            'Korean Air — el cambio de Asiana',
            'https://www.koreanair.com/',
            (
            'los avisos de la aerolínea detrás del 17 de diciembre: los plazos de millas, '
            'el bloqueo de 38 horas y el paso de OZ a KE.'
            )
        ),
        (
            'Palacios reales — la regla festiva',
            'https://royal.khs.go.kr/ROYAL/contents/R702000000.do/',
            (
            'la regla detrás de la lista del 25 de diciembre: si el día de cierre cae en '
            'festivo el palacio abre, y cierra el primer día no festivo siguiente.'
            )
        ),
        (
            'Festival de Invierno de Seúl',
            'https://winterfestival.co.kr/en/',
            'el programa oficial y el horario de cada sede.'
        ),
        (
            'Seoul Light Gwanghwamun',
            'https://www.seoullightgwanghwamun.com/en',
            'la web del festival: las obras y los pases.'
        ),
        (
            'Ocupación en tiempo real',
            'https://data.seoul.go.kr/SeoulRtd/map',
            'el mapa de gente de Seúl para Gwanghwamun y Deoksugung.'
        ),
        (
            'KORAIL',
            'https://www.korail.com/',
            (
            'los avisos oficiales de servicio; el centro de atención es el 1588-7788 y el '
            'personal de estación habla inglés.'
            )
        ),
        (
            'TOPIS',
            'https://topis.seoul.go.kr/',
            'llegadas de bus, rutas búho y tráfico, del centro de tráfico municipal.'
        ),
        (
            'La ciudad de Seúl, en inglés',
            'https://english.seoul.go.kr/',
            (
            'los anuncios de la ciudad; el 120 atiende en inglés y la línea turística 1330 '
            'funciona 24 horas.'
            )
        ),
    ],
    'faq_h': 'Preguntas que recibimos',
    'faq': [
        (
        '¿Jamae Guksu está abierto hoy?',
        'Sí. El local de fideos de la ciudad de Jeju estuvo cerrado ayer por su miércoles habitual y volvió a abrir a las 09:00 de hoy: 09:00–18:00, una pausa de 14:30 a 16:10, último pedido 17:50. El próximo cierre es el 23 de diciembre, y la cola es más corta fuera de la hora de comer.',
    ),
        (
        '¿La cervecería de Seongsu está abierta hoy?',
        'No. Seoul Brewery Seongsu cierra todas las plantas hoy, jueves 17 de diciembre, por un alquiler privado del edificio completo, y abre otra vez el 18 a las 12:00. No tiene día de cierre regular: solo cierra por los alquileres privados del 1 al 3 y el 17 de diciembre y el resto de los días funciona 12:00–24:00.',
    ),
        (
        '¿Qué significa hoy el cambio de Asiana?',
        'Hoy es el día del cambio: los números de vuelo pasan de OZ a KE y, desde las 00:00 de hoy hasta las 14:00 del 18 de diciembre, no se pueden emitir billetes premio, upgrades, Cash & Miles ni e-coupons. Los billetes ya emitidos siguen volando y los plazos de millas del 16 de diciembre ya cerraron.',
    ),
        (
            '¿Hay algún cierre hoy?',
            (
            '18 lugares de Seúl publican el 25 de diciembre como día abierto y ninguno de '
            'los 109 comprobados lo marca como cierre; los palacios siguen la regla de '
            'palacios, por la que un día de cierre en festivo pasa a abierto. La lista es '
            'gratis y sin cuenta.'
            )
        ),
        (
            '¿Hace falta entrada para las luces?',
            (
            'No. Seoul Light Gwanghwamun y el mercado de Gwanghwamun son gratis y sin '
            'reserva: se entra caminando a la plaza. Lo único que cobra es la pista de '
            'hielo de Seoul Plaza, ₩1,000, y abre el 18 de diciembre.'
            )
        ),
        (
            '¿A qué hora conviene ir?',
            (
            'A las 18:00, para el primer pase de la fachada, cuando se enciende la puerta. '
            'Entre semana después de las 20:00 hay menos gente; las noches de viernes y '
            'sábado son las más llenas y el mercado aguanta hasta las 22:30.'
            )
        ),
        (
            '¿La fachada es todas las noches?',
            (
            'Todas las noches desde las 18:00, cada 30 minutos, diez pases con el último a '
            'las 22:30, pero solo hasta el 3 de enero. Del 4 al 10 de enero siguen las '
            'esculturas de luz y el mercado, sin fachada.'
            )
        ),
        (
            '¿Cómo vuelvo después de las luces?',
            (
            'El metro funciona hasta cerca de medianoche. Después, un autobús '
            'búho (de martes a sábado) o un taxi.'
            )
        ),
        (
            '¿Los autobuses llegan de verdad a la 01:00?',
            (
            'Del 17 al 31 de diciembre, sí: en las 87 rutas que pasan por 11 nodos, el '
            'último bus llega al nodo antes de la 01:00. No los domingos ni festivos, y la '
            'extensión empieza el 17, no antes.'
            )
        ),
        (
            '¿Vale la pena salir con este tiempo?',
            (
            'A la plaza, sí y con paraguas: las luces funcionan haga el cielo lo que haga y '
            'los puestos del mercado tienen techo. Si prefieres no mojarte, las salas de '
            'los palacios, el Museo Nacional (hasta las 21:00 los miércoles) y el MMCA '
            'Seúl (hasta las 21:00, gratis desde las 18:00) son la respuesta de hoy.'
            )
        ),
        (
            '¿Sigue la huelga de trenes?',
            (
            'No. La huelga prevista para el 10 de diciembre se desconvocó a las 23:55 del 9 '
            'de diciembre y desde entonces todos los trenes circulan con su horario normal. '
            'Los afiliados ratificaron el acuerdo el 23 de diciembre con un 78,42% a '
            'favor, así que el plan de huelga general queda retirado y los trenes '
            'circulan con su horario normal (comprobado el 2026-12-23). Por separado, '
            'el voto para pasar a un sindicato industrial fue rechazado (43,82% a '
            'favor, 55,50% en contra), y un conflicto aparte en tres secciones de '
            'Korail Networks no es una suspensión confirmada de los trenes de línea '
            'principal.'
            )
        ),
        (
            '¿Necesito K-ETA para entrar en Corea?',
            (
            'No desde los países cubiertos por la exención temporal, y esa exención llega '
            'ahora al 31 de diciembre de 2027, ampliada por el Ministerio de Justicia el 23 '
            'de noviembre. Si entras sin K-ETA, presenta una e-Arrival card en los tres '
            'días previos; una K-ETA válida la sustituye.'
            )
        ),
        (
            '¿Y si llueve o nieva?',
            (
            'Las luces siguen encendidas y las paradas de taxi funcionan también con lluvia '
            'o nieve. El mercado es al aire libre con techo en los puestos; las arcadas del '
            'Cheonggyecheon y el mirador del Ayuntamiento son las opciones secas.'
            )
        ),
    ],
    'src_h': 'De dónde sale esto',
    'src': [
        (
            '16 dic',
            'Visit Jeju — Jamae Guksu',
            'https://www.visitjeju.net/',
            (
            'cerrado todos los miércoles; 09:00–18:00 con pausa de 14:30 a 16:10 y último '
            'pedido 17:50 — leído la mañana del 16 de diciembre, el mismo día del cierre'
            )
        ),
        (
            '16 dic',
            'Mapa de Jeju (jejumap.kr)',
            'https://www.jejumap.kr/',
            'el mismo horario y el cierre de los miércoles, comprobado esa mañana'
        ),
        (
            '17 dic',
            'Seoul Brewery',
            'https://www.seoulbrewery.com/',
            (
            'los cierres temporales oficiales de diciembre —1–3 y 17 de diciembre— y la taproom 12:00–24:00 sin día de cierre regular; releído el 17 dic por la mañana, el día del alquiler'
            )
        ),
        (
            '10 dic, 16:44',
            'Ciudad de Seúl — naesohnan',
            'https://mediahub.seoul.go.kr/archives/2020319',
            (
            'Seoul Light Gwanghwamun 11 dic – 10 ene, 18:00–23:00; fachada cada 30 minutos '
            'desde las 18:00, diez pases, último a las 22:30, hasta el 3 de enero; mirador '
            'del Ayuntamiento de noche 11 dic – 9 feb, domingos incluidos'
            )
        ),
        (
            '10 dic, 16:08',
            'Ciudad de Seúl — naesohnan',
            'https://mediahub.seoul.go.kr/archives/2020321',
            (
            'el plan de madrugada de fin de año: 87 rutas hasta la 01:00 del 17 al 31, '
            'autobuses búho de 140 a 168 y 1.000 taxis más para las noches de fin de año'
            )
        ),
        (
            '10 dic',
            'Festival de Invierno de Seúl',
            'https://english.seoul.go.kr/2026-seoul-winter-festival/',
            (
            'las siete sedes y sus fechas; mercado de Gwanghwamun 17:30–22:00, hasta las '
            '22:30 viernes y sábado'
            )
        ),
        (
            '10 dic',
            'Festival de Invierno — programas',
            'https://winterfestival.co.kr/en/program-festivals',
            (
            'el horario oficial de cada sede (18:00–23:00 para las luces) y la entrada de '
            '₩1,000 de la pista de hielo'
            )
        ),
        (
            '{src_short}, {time}',
            'Apple Weather',
            'https://developer.apple.com/weatherkit/data-source-attribution/',
            (
            'el pronóstico de Seúl para hoy: llovizna hasta las 09:00 y luego seco, 6 °C de máxima y 3 °C de mínima, claros de madrugada'
            )
        ),
        (
            '9 dic',
            'Palacios Reales y Tumbas — centro',
            'https://royal.khs.go.kr/ROYAL/contents/R702000000.do/',
            (
            'la regla de cierre de los palacios y la excepción festiva detrás de la lista '
            'del 25 de diciembre con 18 lugares de Seúl'
            )
        ),
        (
            '4 dic',
            'Korean Air — avisos',
            'https://www.koreanair.com/',
            (
            'la integración del 17 de diciembre: plazos de millas el 16, el bloqueo de 38 '
            'horas, OZ a KE y el cambio de fila en Incheon T2'
            )
        ),
        (
            '23 nov',
            'Portal K-ETA — Ministerio de Justicia',
            'https://www.k-eta.go.kr/portal/board/viewboarddetail.do?bbsSn=332884&locale=en',
            (
            'la exención temporal de K-ETA ampliada al 31 de diciembre de 2027 y la '
            'e-Arrival card para quien entra sin ella'
            )
        ),
        (
            '5 nov',
            'Organización de Turismo de Corea',
            'https://english.visitkorea.or.kr/',
            (
            '30% menos en taxis de aeropuerto pedidos por app, del 5 de noviembre al 31 de '
            'diciembre de 2026, k.ride o GoHanpass, código en el cartel de los siete '
            'puntos Ride App Pickup'
            )
        ),
    ],
    'foot': ('Korea Travel Bible · gratis, sin cuenta y sin enlaces de afiliación en esta '
             'página. Si la ciudad o el organizador dicen otra cosa, tienen razón.'),
}

# ---------------------------------------------------------------- 2026-12-26
# The day's own copy. These are the fields that say something about *today*, so
# they are re-written each morning for the day the pages are stamped with; the
# long-lived calendar sections above (lights, market, taxi stops, last bus,
# K-ETA, Incheon T2, airport taxi) do not move.
#
# 26 December (Saturday): none of the checked 109 closes — all 109 are open.
# #53 Jinju-jip in Yeouido is back at 10:00–19:00 after its holiday closure
# (closed every Sunday and public holiday; closed again tomorrow, Sunday).
# Gwangalli Beach drone show tonight 19:00 and 21:00 ("Santa and Friends,
# Mission Clear!", 1,100 drones); next round the countdown on 31 December 23:50.
# Saturday hours: National Museum of Korea 09:30–21:00 (Saturday night opening),
# MMCA Seoul 10:00–21:00 (the museum's own Saturday hours — the top Kakao match
# is a different place, its 10:30–18:30 is not used), Jongmyo general viewing
# 09:00–17:30 (last entry 16:30; Saturday is not a timed-tour day), Gyeongbokgung
# 09:00–17:00 (last entry 16:00), Deoksugung 09:00–21:00, N Seoul Tower
# 10:00–23:00, Seoul Sky 10:30–23:00, Coex Aquarium 10:00–20:00 (last entry
# 19:00), DDP 10:00–20:00, Leeum 10:00–18:00; Seoul Plaza ice rink 10:00–00:30.
# Taejongdae's free shuttle 09:30–17:30. The DDP media-facade extension to 23:00
# ends tonight; Gwanghwamun lights 18:00–23:00 and the market 17:30–22:30
# tonight; Cheonggyecheon lanterns 18:00–23:00. Seoul: clear, −13/−6 °C, no
# precipitation (sunrise 07:45, sunset 17:19); Sunday snow −2/−11 °C (39%),
# Monday flurries 2/−3 °C (35%). Tomorrow Sunday 27: six places close (#1,
# #10, #39, #49, #53, #102; #38 Manseon Hof is open — it was a Gangnam branch match) and
# Tongin Market is open 11:00–16:00 (fourth
# Sunday); 1 January: #13, #53, #66, #78 and #81 close. 105 of the 109 pins were
# re-read this morning (the four street-level anchors #23, #29, #52, #76 keep
# their weekly date). The Christmas Day row retired after its 25 December end
# date.
# Keep this block and the module docstring in step.

def _day_row(rows, name, col=0):
    for i, row in enumerate(rows):
        if row[col] == name:
            return i
    raise KeyError('no row named %r' % name)


DAY_COPY = {'en': {'for': '2027-01-01',
        'calm': False,
        'title': "Fri 1 Jan: six closed on New Year's Day; 105/109 checked",
        'desc': "New Year's Day, Fri 1 Jan: 6 of the 109 closed (DDP, Hyundai Seoul, Jinju-jip, Leeum, MMCA "
                'Seoul); 93 open, 6 notice. Jeju mid-mountain snow advisory 03:30.',
        'h1': "Seoul, {en_day}: New Year's Day — six places closed, 105/109 confirmed",
        'badge': "TODAY — NEW YEAR'S DAY · 105/109 CONFIRMED: 6 CLOSED · 93 OPEN · 6 NOTICE · 4 WEEKLY · 19:30 REPORT (01-34; EFFECTIVE 19:30, BOARD FROM 20:00): STRONG-WIND ADVISORY ISSUED FOR GANGWON (SOKCHO·GOSEONG·YANGYANG PLAINS·MOUNTAINS, PYEONGCHANG·JEONGSEON·HONGCHEON·INJE·GANGNEUNG MOUNTAINS, GANGNEUNG PLAINS; LIFT 2 JAN AFTERNOON 15–18) · HEAVY-SNOW ADVISORY CHUNGNAM (SEOCHEON, BORYEONG EXCEPT ISLANDS AT 19:30·01-34; TAIAN 18:50·01-33; BORYEONG ISLANDS 18:00·01-31), JEJU (03:30·12-359), ULLEUNGDO·DOKDO · STRONG-WIND ADVISORY JEJU CITY WEST·NORTH·EAST·MID-MOUNTAIN, SEOGWIPO WEST (LIFT 2 JAN NIGHT 21–24), ULSAN, GANGWON, GYEONGBUK, JEONBUK, JEONNAM·GWANGJU, WEST SEA ISLANDS, ULLEUNGDO·DOKDO (NO STRONG-WIND WARNING ANYWHERE SINCE 16:00) · COLD-WAVE ADVISORY SEOUL·INCHEON (EXCEPT ONGJIN)·GYEONGGI·PARTS OF GANGWON·CHUNGNAM·CHUNGBUK·GYEONGBUK (BUSAN·JEJU LIFTED 01-23)",
        'sub': "Checked {en_long}, {time} KST. Today is New Year's Day, Friday 1 January 2027: 105 of the 109 (105/109) are confirmed for today — 93 open, 6 open with a notice, 6 closed; the other 4 are street-level anchors checked weekly. Closed today: DDP (#13), The Hyundai Seoul (#17), Jinju-jip (#53), the National Museum of Korea (#66), Leeum (#78) and MMCA Seoul (#81). The Huinnyeoul info centre (#24) is shut while the village stays open; the N Seoul Tower observatory starts its closure today to 31 March (the cable car runs 06:00–23:00); Gwanghwamun Lounge is closed. Open today: Gyeongbokgung 09:00–17:00 (last entry 16:00), Deoksugung 09:00–21:00, Jongmyo general viewing 09:00–17:30 (last entry 16:30, public holiday), Coffee Hanyakbang 11:00–20:00, Daeseong Galbi 11:00–21:00, Tongin Market with its lunchbox cafe 11:00–16:00, Onion Anguk 09:00–22:00, Del Mondo 06:00–24:00, Seoul Sky 10:30–23:00, Coex Aquarium 10:00–20:00, Seongsan Ilchulbong 06:00–18:00 (tickets to 17:00), Manjanggul 09:00–17:00, Jamae Guksu 09:00–18:00 (last order 17:50). At Seongsan Ilchulbong the 34th Seongsan Ilchul Festival is on its final day: the 08:00 hope tteokguk sharing and the 06:10 sunrise hike are cancelled (the festival posted the hike cancellation at 15:58 KST on 31 December; the 05:00–06:00 pass pickup is not run); the rest is free. Jongno roads stay closed until 07:00 today from last night's Bosingak bell (the bell ran 23:15–00:25). Seoul Metro lists a protest at Seoul Station (Line 4) at 08:00 and at City Hall (Line 2) at 14:00 on 4 January; last night's Hyehwa (Line 4) protest notice has passed. Weather: the KMA warning table at {time} KST (report 01-34, issued 19:30, effective 19:30 (strong-wind advisory Gangwon; heavy-snow advisory Chungnam Seocheon·Boryeong except islands; KMA board: from 20:00)): no strong-wind warning remains anywhere in Korea — the 19:30 report (01-34; effective 19:30, KMA board from 20:00) issued a strong-wind advisory for Gangwon (Sokcho·Goseong·Yangyang plains and mountains, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung mountains and Gangneung plains; lift 2 January afternoon 15:00–18:00) and a heavy-snow advisory for Chungnam (Seocheon, Boryeong except islands) — the 18:00 report (01-31) lifted the strong-wind advisory at 18:00 for Jeju highlands, Chuja-do and Seogwipo south·east·mid-mountain, issued a heavy-snow advisory for Chungnam (Boryeong islands at 18:00; Taian at 18:50 by 01-33) and changed wind-wave advisories for the Jeju south-east outer sea (18:00) and the Jeju south-west outer sea·South Sea east outer sea (20:00); the 18:30 report (01-32) lifted the heavy-snow advisory for Jeonnam·Gwangju (Yeongam·Hampyeong·Mokpo·Sinan except Heuksan-myeon·Yeonggwang except Nakwol-myeon·Yeonggwang Nakwol-myeon·Haenam north·Muan north·south); the 16:00 report (01-29) lowered the last one, Jeju City west·east and Seogwipo west (from 22:00 on 31 December; lift 2 January night 21:00–24:00; 12-362), to a strong-wind advisory, after the 13:00 report (01-27) lowered the Jeju highlands·Jeju City north·Jeju City mid-mountain·Seogwipo mid-mountain warnings and the southern Jeonnam·Gwangju coast warning (Yeosu, Geomundo·Chodo, Wando Yeoseodo, Heuksando·Hongdo) to a strong-wind advisory. The 16:00 report also lifted the strong-wind advisory for Chungnam (Asan, Yesan, Taean, Dangjin, Seosan, Seocheon, Boryeong except islands, Boryeong islands, Hongseong east·west) and lowered the wind-wave warning for the Jeju south-east inner sea to an advisory (lift 3 January morning 09:00–12:00). A strong-wind advisory is in force for Jeju City west·east and Seogwipo west (from 22:00 on 31 December; lowered to advisory at 16:00; lift 2 January night 21:00–24:00; 12-362) and Jeju City north·Jeju City mid-mountain (from 13:00; lift 2 January night 21:00–24:00) — the 18:00 report (01-31) lifted the advisory for Jeju highlands, Seogwipo mid-mountain, Seogwipo south, Chuja-do and Seogwipo east — the southern Jeonnam·Gwangju coast (from 13:00; lift 3 January dawn 03:00–06:00), Ulsan (from 02:00; lift 2 January dawn 03:00–06:00; 12-363), Gangwon (Donghae·Samcheok, plains and mountains; 06:00; plus Sokcho·Goseong·Yangyang plains and mountains, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung mountains and Gangneung plains from 19:30 by 01-34; lift 2 January afternoon 15:00–18:00; 01-15·01-34), Gyeongbuk (Yeongdeok·Pohang·Yeongyang·Bonghwa mountains and Uljin plains·mountains, Gyeongju mid-north·east·south·west; from 01:00; lift 2 January afternoon), Jeonbuk (Gochang·Gimje·Jeongeup·Buan except Wido-myeon·Gunsan except Okdo-myeon·Gunsan Eocheongdo; from 19:00 on 31 December; lift 1 January night), Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Yeongam·Hampyeong·Mokpo·Sinan except Heuksan-myeon·Jindo·Yeonggwang except Nakwol-myeon·Yeonggwang Nakwol-myeon·Goheung south·Haenam north·south·Wando except Yeoseodo·Muan north·south; lift 1 January night), the West Sea islands (Baengnyeong·Daecheong; from 11:00, lift 1 January night) and Ulleungdo·Dokdo (from 01:00; lift 3 January night); the 13:00 report (01-27) lifted the strong-wind advisory for Gyeongbuk (Yeongju) and Gyeongnam (Hadong south, Sancheong north·south-west·south-east, Hapcheon north-west·south). A heavy-snow advisory covers Ulleungdo·Dokdo (from 14:00, lowered from a warning by 01-28), the Jeju highlands from 17:00 on 31 December (12-359) and Jeju City mid-mountain·Seogwipo mid-mountain from 03:30 (01-9), and Chungnam (Boryeong islands at 18:00 by 01-31, Taian at 18:50 by 01-33, Seocheon·Boryeong except islands at 19:30 by 01-34); the 18:30 report (01-32) lifted the heavy-snow advisory for Jeonnam·Gwangju: Mokpo·Yeonggwang Nakwol-myeon·Haenam north (from 12:00), Sinan (except Heuksan-myeon)·Muan north·south (from 09:30), Yeongam (from 09:00) and Hampyeong·Yeonggwang (except Nakwol-myeon; from 05:10) — the 13:00 report (01-27) lifted the heavy-snow advisory for Jeonbuk (Gochang) and Jeonnam·Gwangju (Naju north-west). A snow preliminary from 16:00 covers Chungnam (Dangjin·Seosan·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00, parts of Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong for 2 January dawn·morning and additionally Jeonnam·Gwangju (Hampyeong·Yeonggwang except Nakwol-myeon·Muan north·south), Jeonbuk (Gochang·Jeongeup·Buan except Wido-myeon) and Jeonnam·Gwangju (Jangseong) for 2 January morning (preliminary 01-3·01-4); Taean came off it at 18:50 (01-33) and Seocheon·Boryeong except islands at 19:30 (01-34). A cold-wave warning covers the Gangwon mountains (Samcheok·Goseong·Hongcheon·Yanggu) and Bonghwa mountain (Gyeongbuk); a cold-wave advisory covers Seoul, Incheon (except Ongjin), Gyeonggi, Gangwon (Taebaek·Yeongwol·Hoengseong·Wonju·Cheorwon·Hwacheon·Chuncheon and the Donghae·Sokcho·Yangyang mountains, Pyeongchang, Gangneung mountain, Jeongseon, Hongcheon plain, Yanggu plain, Inje), Chungnam (Cheonan·Gyeryong), Chungbuk, Gyeongbuk (Sangju·Mungyeong·Yecheon·Yeongju·Uiseong·Cheongsong·Andong·Yeongyang·Bonghwa plain·Uljin mountain) and Sejong north (12-355; lifted 01-23 for Busan·Daegu·West Sea five islands·seven Jeju districts and parts of Gyeongnam·Gyeongbuk·Jeonbuk); a dry advisory covers the Gangwon east coast and Gyeongbuk (Yeongdeok·Pohang·Uljin). Seoul is clear, −12 °C at {time} (feels −21 °C), north-west wind 20 km/h, humidity 52%; today is clear, high −6 °C and low −13 °C, no precipitation; 2 January is mostly clear at −4/−10 °C. Latest KMA reports: 01-22 (09:30) put Sinan·Muan north·Muan south (Jeonnam·Gwangju) under a heavy-snow advisory and lifted Gwangju west·Jangseong·Jangheung; 01-23 (10:00) lifted the cold-wave advisory for the West Sea five islands, four Gangwon plains (Sokcho·Goseong·Yangyang·Gangneung), parts of Daegu·Gyeongbuk·Busan·Gyeongnam, Jinan·Jangsu (Jeonbuk), Jeonnam·Gwangju and seven Jeju districts, and changed it for Yangyang mountain (Gangwon); 01-24 (10:10) lifted the heavy-snow advisory for Naju south-east and the cold-wave advisory for Geomundo·Chodo. 01-18 (07:30, wind-wave warning change) and 01-19 (07:40, heavy-snow advisory) were Jeonnam·Gwangju bulletins. 12:00 KST update — KMA 01-25 (11:00): Ulleungdo·Dokdo heavy-snow warning (changed from advisory); strong-wind advisory for the West Sea islands (Baengnyeong·Daecheong) and Gunsan Eocheongdo; dry advisory for Gyeongbuk (Yeongdeok·Pohang·Uljin mountains); wind-wave advisory changes for the West Sea central outer sea. 01-26 (12:00): strong-wind advisory lifted for Incheon, Gyeonggi (Ansan·Siheung·Gimpo·Pyeongtaek·Hwaseong), the West Sea islands (Yeonpyeong·Udo), Chungbuk (Yeongdong) and Jeonnam·Gwangju (Gwangju west·east, Damyang, Jangseong, Hwasun, Naju south-east·north-west, Gokseong north·south, Gurye plains·mountains); heavy-snow advisory issued for Mokpo·Yeonggwang Nakwol-myeon·Haenam north and lifted for Buan (except Wido-myeon); wind-wave advisory lifted for the West Sea central inshore (Incheon·Gyeonggi north and south inshore; 13:00); wind-wave warnings changed for the East Sea south inshore (Gyeongbuk north inshore)·East Sea central inshore (14:00). 13:00 KST update — KMA 01-27 (13:00, met:202701011300:27): the strong-wind warning was lowered to a strong-wind advisory for Jeju highlands·Seogwipo mid-mountain (lift 1 January night 21:00–24:00), Jeju City north·Jeju City mid-mountain (lift 2 January night 21:00–24:00) and the southern Jeonnam·Gwangju coast (Yeosu, Geomundo·Chodo, Wando Yeoseodo, Heuksando·Hongdo; lift 3 January dawn 03:00–06:00); the strong-wind advisory was lifted for Gyeongbuk (Yeongju) and Gyeongnam (Hadong south, Sancheong north·south-west·south-east, Hapcheon north-west·south); the heavy-snow advisory was lifted for Jeonbuk (Gochang) and Jeonnam·Gwangju (Naju north-west); a wind-wave advisory change takes effect at 15:00 for the West Sea south inner north·inner south·outer south, South Sea west outer and the Jeju inshore (north·east·west; lift 3 January dawn 03:00–06:00). The cold-wave advisory was lifted on 01-23 (10:00) for Busan, Daegu, the West Sea five islands, seven Jeju districts and parts of Gyeongnam·Gyeongbuk·Jeonbuk, and on 01-24 (10:10) for Geomundo·Chodo. The Jeonnam snow preliminary ended at 12:00; a snow preliminary covers Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00 and parts of Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong for 2 January dawn·morning (preliminary 01-3, 16:00). 16:00 KST update — KMA 01-29 (16:00, met:202701011600:29): the last strong-wind warning, Jeju City west·east and Seogwipo west, was lowered to a strong-wind advisory (lift 2 January night 21:00–24:00) — no strong-wind warning remains anywhere in Korea; the strong-wind advisory was lifted for Chungnam (Asan, Yesan, Taean, Dangjin, Seosan, Seocheon, Boryeong except islands, Boryeong islands, Hongseong east·west); the wind-wave warning for the Jeju south-east inner sea was lowered to an advisory (lift 3 January morning 09:00–12:00). 01-28 (14:00) lowered the Ulleungdo·Dokdo heavy-snow warning to an advisory. Snow preliminary 01-3 (16:00): Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00, and for 2 January dawn·morning (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong; Jeonbuk Gochang·Jeongeup·Buan, Jeonnam·Gwangju Jangseong). 17:00 KST update — KMA 01-30 (17:00, met:202701011700:30): the strong-wind advisory was lifted at 17:00 for Busan (east·central·west), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) and Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung north); wind-wave advisories change at 17:00 in the East Sea south inshore (Gyeongbuk north inshore) and East Sea central inshore (lift 3 January night 21:00–24:00) and at 19:00 in the Jeju south-west inner sea (lift 3 January morning 09:00–12:00) and the South Sea east middle sea (lift 3 January afternoon 12:00–15:00), while the wind-wave advisories for the South Sea east inshore (Gyeongnam west·central south sea, Geoje east) and South Sea west inshore are lifted at 19:00. A strong-wind advisory remains for Ulsan (from 02:00; lift 2 January dawn 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk (Yeongdeok·Pohang·Yeongyang·Bonghwa mountains, Uljin plains·mountains, Gyeongju), Jeonbuk, the rest of Jeonnam·Gwangju (Goheung south·Haenam north·south·Muan north·south·Yeongam·Hampyeong·Mokpo·Sinan except Heuksan-myeon·Jindo·Yeonggwang except Nakwol-myeon·Yeonggwang Nakwol-myeon·Wando except Yeoseodo·Haenam south·Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo), the West Sea islands (Baengnyeong·Daecheong), Ulleungdo·Dokdo and the rest of Jeju (all Jeju at 17:00 — the 18:00 report (01-31) lifted the advisory for Jeju highlands·Chuja-do·Seogwipo south·east·mid-mountain; Jeju City west·east·Seogwipo west and Jeju City north·mid-mountain remain until 2 January night 21:00–24:00). 18:00 KST update — KMA 01-31 (18:00, met:202701011800:31): the strong-wind advisory was lifted at 18:00 for the Jeju highlands, Chuja-do and Seogwipo south·east·mid-mountain; a heavy-snow advisory was issued for Chungnam (Boryeong islands; Taian at 18:50 by 01-33); wind-wave advisories change for the Jeju south-east outer sea at 18:00 (lift 3 January afternoon 15:00–18:00) and for the Jeju south-west outer sea (lift 3 January morning 09:00–12:00) and the South Sea east outer sea (lift 3 January afternoon 15:00–18:00) at 20:00. The 18:30 report (01-32) lifted the heavy-snow advisory for Jeonnam·Gwangju (Yeongam, Hampyeong, Mokpo, Sinan except Heuksan-myeon, Yeonggwang except Nakwol-myeon, Yeonggwang Nakwol-myeon, Haenam north, Muan north·south); the 18:40 preliminary (01-4) adds Jeonnam·Gwangju (Hampyeong, Yeonggwang except Nakwol-myeon, Muan north·south) to the snow preliminary for 2 January morning (06:00–12:00). A strong-wind advisory remains for Jeju City west·east·Seogwipo west and Jeju City north·Jeju City mid-mountain (lift 2 January night 21:00–24:00), Ulsan (lift 2 January dawn 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk, Jeonbuk, the rest of Jeonnam·Gwangju, the West Sea islands (Baengnyeong·Daecheong) and Ulleungdo·Dokdo; a heavy-snow advisory remains for the Jeju highlands·Jeju City mid-mountain·Seogwipo mid-mountain, Ulleungdo·Dokdo and Chungnam (Boryeong islands; Taian at 18:50 by 01-33); the 18:50 report (01-33) issued a heavy-snow advisory for Chungnam (Taian) and took it off the snow preliminary; the cold-wave advisory for Seoul·Incheon (except Ongjin)·Gyeonggi remains. 19:30 KST update — KMA 01-34 (19:30, met:202701011930:34; KMA board: effective from 20:00): a strong-wind advisory was issued for Gangwon (Sokcho·Goseong·Yangyang plains and mountains, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung mountains and Gangneung plains; lift 2 January afternoon 15:00–18:00) and a heavy-snow advisory for Chungnam (Seocheon, Boryeong except islands); Seocheon and Boryeong except islands came off the snow preliminary (Taean came off at 18:50 by 01-33). The snow preliminary covers Chungnam (Dangjin·Seosan·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00, Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong for 2 January dawn and morning, and additionally Jeonnam·Gwangju (Hampyeong·Yeonggwang except Nakwol-myeon·Muan north·south), Jeonbuk (Gochang·Jeongeup·Buan except Wido-myeon) and Jeonnam·Gwangju (Jangseong) for 2 January morning. A strong-wind advisory remains for Jeju City west·east·Seogwipo west and Jeju City north·Jeju City mid-mountain (lift 2 January night 21:00–24:00), Ulsan (lift 2 January dawn 03:00–06:00), Gangwon (Donghae·Samcheok and the 19:30 areas), Gyeongbuk, Jeonbuk, the rest of Jeonnam·Gwangju, the West Sea islands (Baengnyeong·Daecheong) and Ulleungdo·Dokdo; a heavy-snow advisory remains for the Jeju highlands·Jeju City mid-mountain·Seogwipo mid-mountain, Ulleungdo·Dokdo and Chungnam (Taian·Seocheon·Boryeong except islands·Boryeong islands); the cold-wave advisory for Seoul·Incheon (except Ongjin)·Gyeonggi remains.",
        'status_b': "Today, Friday 1 January (New Year's Day): 105 of the 109 (105/109) are confirmed — 93 open, 6 open with a notice, 6 closed; the other 4 are street-level anchors checked weekly. Closed: DDP (#13), The Hyundai Seoul (#17), Jinju-jip (#53), the National Museum (#66), Leeum (#78) and MMCA Seoul (#81), plus the Huinnyeoul info centre; the N Seoul Tower observatory closes today to 31 March (cable car 06:00–23:00). Open: Gyeongbokgung 09:00–17:00 (last entry 16:00), Deoksugung 09:00–21:00, Jongmyo general viewing 09:00–17:30, Coffee Hanyakbang 11:00–20:00, Tongin Market and lunchbox cafe 11:00–16:00, Coex Aquarium 10:00–20:00, Seoul Sky 10:30–23:00, Seongsan Ilchulbong 06:00–18:00, Manjanggul 09:00–17:00. Seongsan Ilchul Festival final day: 08:00 tteokguk sharing and 06:10 sunrise hike cancelled (notice 15:58 KST, 31 Dec). Jongno roads stay closed until 07:00 from the Bosingak bell. Weather: 19:30 report (01-34; effective 19:30, KMA board from 20:00): a strong-wind advisory was issued for Gangwon (Sokcho·Goseong·Yangyang plains and mountains, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung mountains and Gangneung plains; lift 2 January afternoon 15:00–18:00) and a heavy-snow advisory for Chungnam (Seocheon, Boryeong except islands). 18:00 report (01-31): the strong-wind advisory was lifted at 18:00 for Jeju highlands, Chuja-do and Seogwipo south·east·mid-mountain; a heavy-snow advisory was issued for Chungnam (Boryeong islands at 18:00; Taian at 18:50 by 01-33); wind-wave advisories change for the Jeju south-east outer sea (18:00) and the Jeju south-west outer sea·South Sea east outer sea (20:00); the 18:30 report (01-32) lifted the heavy-snow advisory for Jeonnam·Gwangju (Yeongam·Hampyeong·Mokpo·Sinan except Heuksan-myeon·Yeonggwang except Nakwol-myeon·Yeonggwang Nakwol-myeon·Haenam north·Muan north·south). 17:00 report (01-30): the strong-wind advisory was lifted at 17:00 for Busan (east·central·west), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) and Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung north), with wind-wave changes in the East Sea south·central inshore (17:00) and the South Sea·Jeju south-west seas (19:00); the 16:00 report (01-29): the last strong-wind warning, Jeju City west·east·Seogwipo west (from 22:00 on 31 December; lift 2 Jan night 21:00–24:00), lowered to a strong-wind advisory — no strong-wind warning remains anywhere in Korea; Chungnam strong-wind advisory lifted (Asan·Yesan·Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong); wind-wave warning for the Jeju south-east inner sea lowered to advisory. Strong-wind advisory: Jeju City west·east·Seogwipo west (16:00; lift 2 Jan night), Jeju City north·Jeju City mid-mountain (13:00; lift 2 Jan night) — Jeju highlands·Seogwipo mid-mountain·Seogwipo south·Chuja-do·Seogwipo east lifted at 18:00 (01-31) — southern Jeonnam·Gwangju coast (13:00; lift 3 Jan dawn), Ulsan (from 02:00; lift 2 Jan dawn), Gangwon Donghae·Samcheok (06:00; lift 2 Jan afternoon) plus Sokcho·Goseong·Yangyang plains and mountains, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung mountains and Gangneung plains (19:30, 01-34), Gyeongbuk (Yeongdeok·Pohang·Uljin·Yeongyang·Bonghwa mountains, Gyeongju), Jeonbuk, Jeonnam·Gwangju, West Sea islands (Baengnyeong·Daecheong; from 11:00), Ulleungdo·Dokdo. Heavy-snow advisory: Ulleungdo·Dokdo (from 14:00, lowered from warning by 01-28), Chungnam (Taian from 18:50 by 01-33, Boryeong islands from 18:00 by 01-31, Seocheon·Boryeong except islands from 19:30 by 01-34), Jeju highlands (from 17:00 on 31 Dec)·Jeju City·Seogwipo mid-mountain (from 03:30); the 18:30 report (01-32) lifted the Jeonnam·Gwangju heavy-snow advisory (Mokpo·Yeonggwang Nakwol-myeon·Haenam north, Sinan except Heuksan-myeon·Muan north·south, Yeongam, Hampyeong·Yeonggwang except Nakwol-myeon). Snow preliminary: Chungnam (Dangjin·Seosan·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00, parts of Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong for 2 Jan dawn·morning plus Jeonnam·Gwangju (Hampyeong·Yeonggwang except Nakwol-myeon·Muan north·south), Jeonbuk (Gochang·Jeongeup·Buan except Wido-myeon) and Jeonnam·Gwangju (Jangseong) for 2 Jan morning (01-3·01-4); Taean (18:50, 01-33) and Seocheon·Boryeong except islands (19:30, 01-34) came off it. Cold-wave warning: Gangwon mountains·Bonghwa mountain; cold-wave advisory: Seoul·Incheon (except Ongjin)·Gyeonggi·parts of Gangwon·Chungnam (Cheonan·Gyeryong)·Chungbuk·Gyeongbuk·Sejong north (lifted 01-23 for Busan·Daegu·Jeju·West Sea five islands and parts of Gyeongnam·Gyeongbuk·Jeonbuk). Dry advisory: Gangwon east coast·Gyeongbuk (Yeongdeok·Pohang·Uljin). Seoul: clear, −12 °C at {time} (feels −21 °C), high −6 °C, low −13 °C, no precipitation. 12:00 KST update — KMA 01-25 (11:00): Ulleungdo·Dokdo heavy-snow warning (changed from advisory); strong-wind advisory for the West Sea islands (Baengnyeong·Daecheong) and Gunsan Eocheongdo; dry advisory for Gyeongbuk (Yeongdeok·Pohang·Uljin mountains); wind-wave advisory changes for the West Sea central outer sea. 01-26 (12:00): strong-wind advisory lifted for Incheon, Gyeonggi (Ansan·Siheung·Gimpo·Pyeongtaek·Hwaseong), the West Sea islands (Yeonpyeong·Udo), Chungbuk (Yeongdong) and Jeonnam·Gwangju (Gwangju west·east, Damyang, Jangseong, Hwasun, Naju south-east·north-west, Gokseong north·south, Gurye plains·mountains); heavy-snow advisory issued for Mokpo·Yeonggwang Nakwol-myeon·Haenam north and lifted for Buan (except Wido-myeon); wind-wave advisory lifted for the West Sea central inshore (Incheon·Gyeonggi north and south inshore; 13:00); wind-wave warnings changed for the East Sea south inshore (Gyeongbuk north inshore)·East Sea central inshore (14:00). 13:00 KST update — KMA 01-27 (13:00, met:202701011300:27): the strong-wind warning was lowered to a strong-wind advisory for Jeju highlands·Seogwipo mid-mountain (lift 1 January night 21:00–24:00), Jeju City north·Jeju City mid-mountain (lift 2 January night 21:00–24:00) and the southern Jeonnam·Gwangju coast (Yeosu, Geomundo·Chodo, Wando Yeoseodo, Heuksando·Hongdo; lift 3 January dawn 03:00–06:00); the strong-wind advisory was lifted for Gyeongbuk (Yeongju) and Gyeongnam (Hadong south, Sancheong north·south-west·south-east, Hapcheon north-west·south); the heavy-snow advisory was lifted for Jeonbuk (Gochang) and Jeonnam·Gwangju (Naju north-west); a wind-wave advisory change takes effect at 15:00 for the West Sea south inner north·inner south·outer south, South Sea west outer and the Jeju inshore (north·east·west; lift 3 January dawn 03:00–06:00). The cold-wave advisory was lifted on 01-23 (10:00) for Busan, Daegu, the West Sea five islands, seven Jeju districts and parts of Gyeongnam·Gyeongbuk·Jeonbuk, and on 01-24 (10:10) for Geomundo·Chodo. The Jeonnam snow preliminary ended at 12:00; a snow preliminary covers Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00 and parts of Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong for 2 January dawn·morning (preliminary 01-3, 16:00). 16:00 KST update — KMA 01-29 (16:00, met:202701011600:29): the last strong-wind warning, Jeju City west·east and Seogwipo west, was lowered to a strong-wind advisory (lift 2 January night 21:00–24:00) — no strong-wind warning remains anywhere in Korea; the strong-wind advisory was lifted for Chungnam (Asan, Yesan, Taean, Dangjin, Seosan, Seocheon, Boryeong except islands, Boryeong islands, Hongseong east·west); the wind-wave warning for the Jeju south-east inner sea was lowered to an advisory (lift 3 January morning 09:00–12:00). 01-28 (14:00) lowered the Ulleungdo·Dokdo heavy-snow warning to an advisory. Snow preliminary 01-3 (16:00): Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00, and for 2 January dawn·morning (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong; Jeonbuk Gochang·Jeongeup·Buan, Jeonnam·Gwangju Jangseong). 17:00 KST update — KMA 01-30 (17:00, met:202701011700:30): the strong-wind advisory was lifted at 17:00 for Busan (east·central·west), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) and Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung north); wind-wave advisories change at 17:00 in the East Sea south inshore (Gyeongbuk north inshore) and East Sea central inshore (lift 3 January night 21:00–24:00) and at 19:00 in the Jeju south-west inner sea (lift 3 January morning 09:00–12:00) and the South Sea east middle sea (lift 3 January afternoon 12:00–15:00), while the wind-wave advisories for the South Sea east inshore (Gyeongnam west·central south sea, Geoje east) and South Sea west inshore are lifted at 19:00. A strong-wind advisory remains for Ulsan (from 02:00; lift 2 January dawn 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk (Yeongdeok·Pohang·Yeongyang·Bonghwa mountains, Uljin plains·mountains, Gyeongju), Jeonbuk, the rest of Jeonnam·Gwangju (Goheung south·Haenam north·south·Muan north·south·Yeongam·Hampyeong·Mokpo·Sinan except Heuksan-myeon·Jindo·Yeonggwang except Nakwol-myeon·Yeonggwang Nakwol-myeon·Wando except Yeoseodo·Haenam south·Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo), the West Sea islands (Baengnyeong·Daecheong), Ulleungdo·Dokdo and the rest of Jeju (all Jeju at 17:00 — the 18:00 report (01-31) lifted the advisory for Jeju highlands·Chuja-do·Seogwipo south·east·mid-mountain; Jeju City west·east·Seogwipo west and Jeju City north·mid-mountain remain until 2 January night 21:00–24:00). 18:00 KST update — KMA 01-31 (18:00, met:202701011800:31): the strong-wind advisory was lifted at 18:00 for the Jeju highlands, Chuja-do and Seogwipo south·east·mid-mountain; a heavy-snow advisory was issued for Chungnam (Boryeong islands; Taian at 18:50 by 01-33); wind-wave advisories change for the Jeju south-east outer sea at 18:00 (lift 3 January afternoon 15:00–18:00) and for the Jeju south-west outer sea (lift 3 January morning 09:00–12:00) and the South Sea east outer sea (lift 3 January afternoon 15:00–18:00) at 20:00. The 18:30 report (01-32) lifted the heavy-snow advisory for Jeonnam·Gwangju (Yeongam, Hampyeong, Mokpo, Sinan except Heuksan-myeon, Yeonggwang except Nakwol-myeon, Yeonggwang Nakwol-myeon, Haenam north, Muan north·south); the 18:40 preliminary (01-4) adds Jeonnam·Gwangju (Hampyeong, Yeonggwang except Nakwol-myeon, Muan north·south) to the snow preliminary for 2 January morning (06:00–12:00). A strong-wind advisory remains for Jeju City west·east·Seogwipo west and Jeju City north·Jeju City mid-mountain (lift 2 January night 21:00–24:00), Ulsan (lift 2 January dawn 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk, Jeonbuk, the rest of Jeonnam·Gwangju, the West Sea islands (Baengnyeong·Daecheong) and Ulleungdo·Dokdo; a heavy-snow advisory remains for the Jeju highlands·Jeju City mid-mountain·Seogwipo mid-mountain, Ulleungdo·Dokdo and Chungnam (Boryeong islands; Taian at 18:50 by 01-33); the 18:50 report (01-33) issued a heavy-snow advisory for Chungnam (Taian) and took it off the snow preliminary; the cold-wave advisory for Seoul·Incheon (except Ongjin)·Gyeonggi remains. 19:30 KST update — KMA 01-34 (19:30, met:202701011930:34; KMA board: effective from 20:00): a strong-wind advisory was issued for Gangwon (Sokcho·Goseong·Yangyang plains and mountains, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung mountains and Gangneung plains; lift 2 January afternoon 15:00–18:00) and a heavy-snow advisory for Chungnam (Seocheon, Boryeong except islands); Seocheon and Boryeong except islands came off the snow preliminary (Taean came off at 18:50 by 01-33). The snow preliminary covers Chungnam (Dangjin·Seosan·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00, Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong for 2 January dawn and morning, and additionally Jeonnam·Gwangju (Hampyeong·Yeonggwang except Nakwol-myeon·Muan north·south), Jeonbuk (Gochang·Jeongeup·Buan except Wido-myeon) and Jeonnam·Gwangju (Jangseong) for 2 January morning. A strong-wind advisory remains for Jeju City west·east·Seogwipo west and Jeju City north·Jeju City mid-mountain (lift 2 January night 21:00–24:00), Ulsan (lift 2 January dawn 03:00–06:00), Gangwon (Donghae·Samcheok and the 19:30 areas), Gyeongbuk, Jeonbuk, the rest of Jeonnam·Gwangju, the West Sea islands (Baengnyeong·Daecheong) and Ulleungdo·Dokdo; a heavy-snow advisory remains for the Jeju highlands·Jeju City mid-mountain·Seogwipo mid-mountain, Ulleungdo·Dokdo and Chungnam (Taian·Seocheon·Boryeong except islands·Boryeong islands); the cold-wave advisory for Seoul·Incheon (except Ongjin)·Gyeonggi remains.",
        'status_rows': [['Today, Fri 1 Jan',
                         "Today, Fri 1 Jan (New Year's Day): 105/109 confirmed — 93 open, 6 notice, 6 closed (DDP·The Hyundai Seoul·Jinju-jip·National Museum·Leeum·MMCA Seoul); 4 weekly. Huinnyeoul info centre shut; N Seoul Tower observatory closed 1 Jan–31 Mar. Seongsan Ilchul Festival final day: 08:00 tteokguk sharing and 06:10 sunrise hike cancelled. Jongno closed to 07:00. 19:30 report (01-34; effective 19:30, board from 20:00): strong-wind advisory for Gangwon (Sokcho·Goseong·Yangyang plains·mountains, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung mountains, Gangneung plains; lift 2 Jan afternoon 15:00–18:00), heavy-snow advisory for Chungnam (Seocheon, Boryeong except islands); 18:00 report (01-31): strong-wind advisory lifted at 18:00 for Jeju highlands·Chuja-do·Seogwipo south·east·mid-mountain, heavy-snow advisory issued for Chungnam (Boryeong islands at 18:00; Taian at 18:50 by 01-33), wind-wave changes (Jeju south-east outer sea 18:00; Jeju south-west·South Sea east outer seas 20:00); 18:30 report (01-32): Jeonnam·Gwangju heavy-snow advisory lifted; 17:00 report (01-30): strong-wind advisory lifted for Busan (east·central·west), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) and Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung north) at 17:00, with wind-wave changes at sea; 16:00 report (01-29): last strong-wind warning (Jeju City west·east·Seogwipo west, lift 2 Jan night) lowered to advisory — no strong-wind warning anywhere in Korea; Chungnam strong-wind advisory lifted; 13:00 report (01-27) lowered Jeju highlands·Jeju City north·mid-mountain·Seogwipo mid-mountain and Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo to advisory, lifted Gyeongbuk (Yeongju)·Gyeongnam (Hadong south, Sancheong, Hapcheon) advisory and Gochang·Naju north-west heavy-snow advisory; 01-28 (14:00) Ulleungdo·Dokdo heavy-snow warning lowered to advisory. Heavy-snow advisory 03:30 Jeju City·Seogwipo mid-mountain (01-9), Jeju highlands (12-359), Ulleungdo·Dokdo (14:00, 01-28), Chungnam (Boryeong islands 18:00, Taian 18:50, Seocheon·Boryeong except islands 19:30 by 01-34; Jeonnam·Gwangju lifted 18:30 by 01-32); strong-wind advisory Jeju City west·east·Seogwipo west (16:00) and Jeju City north·mid-mountain (13:00) — rest of Jeju lifted 18:00 — Ulsan (from 02:00, 12-363), Gangwon (Donghae·Samcheok from 06:00 plus Sokcho·Goseong·Yangyang plains·mountains, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung mountains, Gangneung plains from 19:30 by 01-34), Gyeongbuk, Jeonbuk, Jeonnam·Gwangju, West Sea islands, Ulleungdo·Dokdo; cold-wave advisory Seoul·Incheon (except Ongjin)·Gyeonggi·parts of Gangwon·Chungbuk·Gyeongbuk (Busan·Jeju lifted 01-23)."],
                        ['Tomorrow, Sat 2 Jan',
                         'No closures; weekend hours. Clear −4/−10 °C. Jeju: the strong-wind advisories for Jeju City west·east·Seogwipo west (lowered from warning at 16:00) and Jeju City north·mid-mountain lift 2 Jan night 21:00–24:00; Jeju highlands·Chuja-do·Seogwipo south·east·mid-mountain lifted today 18:00 (01-31); Ulsan advisory lifts 2 Jan dawn 03:00–06:00 (Busan lifted today 17:00); the Gangwon advisory (incl. Sokcho·Goseong·Yangyang·Gangneung plains·mountains, Pyeongchang·Jeongseon·Hongcheon·Inje mountains added 19:30 by 01-34) and the Gyeongbuk advisory lift 2 Jan afternoon 15:00–18:00.'],
                        ['Seoul today',
                         'Seoul today: clear, −12 °C at {time} (feels −21 °C), north-west wind 20 km/h, '
                         'humidity 52%; clear, high −6 °C and low −13 °C, 0% precipitation; sunrise 07:46, '
                         'sunset 17:24'],
                        ['Fri 1 Jan – Thu 7 Jan',
                         'Sat 2 Jan: no closures. Sun 3 Jan: six Sunday closers (#1·10·39·49·53·102). Mon 4 '
                         'Jan: #35·41·61·78 + Tongin lunchbox cafe (Seoul Station protest 08:00, City Hall '
                         '14:00). Tue 5 Jan: #14·22·67. Wed 6 Jan: #96·101. Thu 7 Jan: no closures.']],
        'go_h': "Today's hours, and the week ahead",
        'go_lead': "Friday 1 January (New Year's Day): six of the checked 109 close; 93 open, 6 open with a "
                   'notice, 4 checked weekly — Gyeongbokgung, Deoksugung and Jongmyo open, the N Seoul Tower '
                   'observatory closed to 31 March.',
        'go': [['Today, Friday 1 January',
                'Six of the 105 confirmed today (105/109; 4 street-level anchors checked weekly) close for '
                "New Year's Day: DDP (#13), The Hyundai Seoul (#17), Jinju-jip (#53), the National Museum of "
                'Korea (#66), Leeum (#78) and MMCA Seoul (#81). Also shut: the Huinnyeoul info centre (#24, '
                'village open) and the N Seoul Tower observatory (closed 1 January–31 March; cable car '
                '06:00–23:00 today). Open: Gyeongbokgung 09:00–17:00 (last entry 16:00), Deoksugung '
                '09:00–21:00, Jongmyo general viewing 09:00–17:30 (last entry 16:30), Coffee Hanyakbang '
                '11:00–20:00, Daeseong Galbi 11:00–21:00, Tongin Market and its lunchbox cafe 11:00–16:00, '
                'Onion Anguk 09:00–22:00, Del Mondo 06:00–24:00, Seoul Sky 10:30–23:00, Coex Aquarium '
                '10:00–20:00, Manseon Hof 12:00–05:00. Jongno roads stay closed until 07:00 after the '
                'Bosingak bell. Seoul Metro: 4 January 08:00 Seoul Station (Line 4) and 14:00 City Hall '
                '(Line 2) protest notices.'],
               ['Capital area and Korea: what the warning table says now',
                'At {time} KST the KMA warning table (report 01-31, issued 18:00, effective 18:00 (wind-wave changes 20:00; 01-32 18:30 lifted the Jeonnam·Gwangju heavy-snow advisory)) shows no strong-wind warning anywhere in Korea — the 18:00 report (01-31) lifted the strong-wind advisory at 18:00 for Jeju highlands, Chuja-do and Seogwipo south·east·mid-mountain, issued a heavy-snow advisory for Chungnam (Boryeong islands at 18:00; Taian at 18:50 by 01-33) and changed wind-wave advisories for the Jeju south-east outer sea (18:00) and the Jeju south-west outer sea·South Sea east outer sea (20:00), and the 18:30 report (01-32) lifted the heavy-snow advisory for Jeonnam·Gwangju (Yeongam·Hampyeong·Mokpo·Sinan except Heuksan-myeon·Yeonggwang except Nakwol-myeon·Yeonggwang Nakwol-myeon·Haenam north·Muan north·south); a strong-wind advisory remains for Jeju City west·east and Seogwipo west (from 22:00 on 31 December; lowered to advisory at 16:00; lift 2 January night 21:00–24:00) and Jeju City north·Jeju City mid-mountain (from 13:00; lift 2 January night), the southern Jeonnam·Gwangju coast (Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo; from 13:00; lift 3 January dawn 03:00–06:00), Ulsan (from 02:00; lift 2 January dawn 03:00–06:00), Gangwon (Donghae·Samcheok, plains and mountains; 06:00; lift 2 January afternoon 15:00–18:00), Gyeongbuk (Yeongdeok·Pohang·Yeongyang·Bonghwa mountains and Uljin plains·mountains, Gyeongju; from 01:00; lift 2 January afternoon), Jeonbuk (from 19:00 on 31 December; lift 1 January night), Jeonnam·Gwangju districts (from 20:00–00:00; lift 1 January night), the West Sea islands (Baengnyeong·Daecheong; from 11:00; lift 1 January night) and Ulleungdo·Dokdo (from 01:00; lift 3 January night); a heavy-snow advisory for Ulleungdo·Dokdo (from 14:00, lowered from warning by 01-28), the Jeju highlands·Jeju City mid-mountain·Seogwipo mid-mountain and Chungnam (Boryeong islands from 18:00, Taian from 18:50 by 01-33; Jeonnam·Gwangju lifted 18:30 by 01-32); a snow preliminary from 16:00 for Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00, and for 2 January dawn·morning (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong); a cold-wave warning for the Gangwon mountains (Samcheok·Goseong·Hongcheon·Yanggu) and Bonghwa mountain; a cold-wave advisory for Seoul, Incheon (except Ongjin), Gyeonggi, parts of Gangwon·Chungnam (Cheonan·Gyeryong)·Chungbuk·Gyeongbuk and Sejong north; a dry advisory for the Gangwon east coast and Gyeongbuk (Yeongdeok·Pohang·Uljin). The 13:00 report (01-27) lowered the strong-wind warning for the Jeju highlands·Jeju City north·Jeju City mid-mountain·Seogwipo mid-mountain and for the southern Jeonnam·Gwangju coast (Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo) to a strong-wind advisory, and lifted the strong-wind advisory for Gyeongbuk (Yeongju) and Gyeongnam (Hadong south, Sancheong north·south-west·south-east, Hapcheon north-west·south) and the heavy-snow advisory for Jeonbuk (Gochang) and Jeonnam·Gwangju (Naju north-west); its wind-wave advisory change took effect at 15:00. The 16:00 report (01-29, met:202701011600:29) lowered the last strong-wind warning (Jeju City west·east and Seogwipo west) to a strong-wind advisory — no strong-wind warning remains anywhere in Korea — lifted the strong-wind advisory for Chungnam (Asan, Yesan, Taean, Dangjin, Seosan, Seocheon, Boryeong except islands, Boryeong islands, Hongseong east·west) and lowered the wind-wave warning for the Jeju south-east inner sea to an advisory (lift 3 January morning 09:00–12:00); 01-28 (14:00) lowered the Ulleungdo·Dokdo heavy-snow warning to an advisory. Latest KMA reports: 01-22 (09:30) put Sinan·Muan north·Muan south (Jeonnam·Gwangju) under a heavy-snow advisory and lifted Gwangju west·Jangseong·Jangheung; 01-23 (10:00) lifted the cold-wave advisory for the West Sea five islands, four Gangwon plains (Sokcho·Goseong·Yangyang·Gangneung), parts of Daegu·Gyeongbuk·Busan·Gyeongnam, Jinan·Jangsu (Jeonbuk), Jeonnam·Gwangju and seven Jeju districts, and changed it for Yangyang mountain (Gangwon); 01-24 (10:10) lifted the heavy-snow advisory for Naju south-east and the cold-wave advisory for Geomundo·Chodo. 01-18 (07:30, wind-wave warning change) and 01-19 (07:40, heavy-snow advisory) were Jeonnam·Gwangju bulletins. 12:00 KST update — KMA 01-25 (11:00): Ulleungdo·Dokdo heavy-snow warning (changed from advisory); strong-wind advisory for the West Sea islands (Baengnyeong·Daecheong) and Gunsan Eocheongdo; dry advisory for Gyeongbuk (Yeongdeok·Pohang·Uljin mountains); wind-wave advisory changes for the West Sea central outer sea. 01-26 (12:00): strong-wind advisory lifted for Incheon, Gyeonggi (Ansan·Siheung·Gimpo·Pyeongtaek·Hwaseong), the West Sea islands (Yeonpyeong·Udo), Chungbuk (Yeongdong) and Jeonnam·Gwangju (Gwangju west·east, Damyang, Jangseong, Hwasun, Naju south-east·north-west, Gokseong north·south, Gurye plains·mountains); heavy-snow advisory issued for Mokpo·Yeonggwang Nakwol-myeon·Haenam north and lifted for Buan (except Wido-myeon); wind-wave advisory lifted for the West Sea central inshore (Incheon·Gyeonggi north and south inshore; 13:00); wind-wave warnings changed for the East Sea south inshore (Gyeongbuk north inshore)·East Sea central inshore (14:00). 13:00 KST update — KMA 01-27 (13:00, met:202701011300:27): the strong-wind warning was lowered to a strong-wind advisory for Jeju highlands·Seogwipo mid-mountain (lift 1 January night 21:00–24:00), Jeju City north·Jeju City mid-mountain (lift 2 January night 21:00–24:00) and the southern Jeonnam·Gwangju coast (Yeosu, Geomundo·Chodo, Wando Yeoseodo, Heuksando·Hongdo; lift 3 January dawn 03:00–06:00); the strong-wind advisory was lifted for Gyeongbuk (Yeongju) and Gyeongnam (Hadong south, Sancheong north·south-west·south-east, Hapcheon north-west·south); the heavy-snow advisory was lifted for Jeonbuk (Gochang) and Jeonnam·Gwangju (Naju north-west); a wind-wave advisory change takes effect at 15:00 for the West Sea south inner north·inner south·outer south, South Sea west outer and the Jeju inshore (north·east·west; lift 3 January dawn 03:00–06:00). The cold-wave advisory was lifted on 01-23 (10:00) for Busan, Daegu, the West Sea five islands, seven Jeju districts and parts of Gyeongnam·Gyeongbuk·Jeonbuk, and on 01-24 (10:10) for Geomundo·Chodo. The Jeonnam snow preliminary ended at 12:00; a snow preliminary covers Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00 and parts of Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong for 2 January dawn·morning (preliminary 01-3, 16:00). 16:00 KST update — KMA 01-29 (16:00, met:202701011600:29): the last strong-wind warning, Jeju City west·east and Seogwipo west, was lowered to a strong-wind advisory (lift 2 January night 21:00–24:00) — no strong-wind warning remains anywhere in Korea; the strong-wind advisory was lifted for Chungnam (Asan, Yesan, Taean, Dangjin, Seosan, Seocheon, Boryeong except islands, Boryeong islands, Hongseong east·west); the wind-wave warning for the Jeju south-east inner sea was lowered to an advisory (lift 3 January morning 09:00–12:00). 01-28 (14:00) lowered the Ulleungdo·Dokdo heavy-snow warning to an advisory. Snow preliminary 01-3 (16:00): Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00, and for 2 January dawn·morning (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong; Jeonbuk Gochang·Jeongeup·Buan, Jeonnam·Gwangju Jangseong). 17:00 KST update — KMA 01-30 (17:00, met:202701011700:30): the strong-wind advisory was lifted at 17:00 for Busan (east·central·west), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) and Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung north); wind-wave advisories change at 17:00 in the East Sea south inshore (Gyeongbuk north inshore) and East Sea central inshore (lift 3 January night 21:00–24:00) and at 19:00 in the Jeju south-west inner sea (lift 3 January morning 09:00–12:00) and the South Sea east middle sea (lift 3 January afternoon 12:00–15:00), while the wind-wave advisories for the South Sea east inshore (Gyeongnam west·central south sea, Geoje east) and South Sea west inshore are lifted at 19:00. A strong-wind advisory remains for Ulsan (from 02:00; lift 2 January dawn 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk (Yeongdeok·Pohang·Yeongyang·Bonghwa mountains, Uljin plains·mountains, Gyeongju), Jeonbuk, the rest of Jeonnam·Gwangju (Goheung south·Haenam north·south·Muan north·south·Yeongam·Hampyeong·Mokpo·Sinan except Heuksan-myeon·Jindo·Yeonggwang except Nakwol-myeon·Yeonggwang Nakwol-myeon·Wando except Yeoseodo·Haenam south·Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo), the West Sea islands (Baengnyeong·Daecheong), Ulleungdo·Dokdo and the rest of Jeju (all Jeju at 17:00 — the 18:00 report (01-31) lifted the advisory for Jeju highlands·Chuja-do·Seogwipo south·east·mid-mountain; Jeju City west·east·Seogwipo west and Jeju City north·mid-mountain remain until 2 January night 21:00–24:00). 18:00 KST update — KMA 01-31 (18:00, met:202701011800:31): the strong-wind advisory was lifted at 18:00 for the Jeju highlands, Chuja-do and Seogwipo south·east·mid-mountain; a heavy-snow advisory was issued for Chungnam (Boryeong islands; Taian at 18:50 by 01-33); wind-wave advisories change for the Jeju south-east outer sea at 18:00 (lift 3 January afternoon 15:00–18:00) and for the Jeju south-west outer sea (lift 3 January morning 09:00–12:00) and the South Sea east outer sea (lift 3 January afternoon 15:00–18:00) at 20:00. The 18:30 report (01-32) lifted the heavy-snow advisory for Jeonnam·Gwangju (Yeongam, Hampyeong, Mokpo, Sinan except Heuksan-myeon, Yeonggwang except Nakwol-myeon, Yeonggwang Nakwol-myeon, Haenam north, Muan north·south); the 18:40 preliminary (01-4) adds Jeonnam·Gwangju (Hampyeong, Yeonggwang except Nakwol-myeon, Muan north·south) to the snow preliminary for 2 January morning (06:00–12:00). A strong-wind advisory remains for Jeju City west·east·Seogwipo west and Jeju City north·Jeju City mid-mountain (lift 2 January night 21:00–24:00), Ulsan (lift 2 January dawn 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk, Jeonbuk, the rest of Jeonnam·Gwangju, the West Sea islands (Baengnyeong·Daecheong) and Ulleungdo·Dokdo; a heavy-snow advisory remains for the Jeju highlands·Jeju City mid-mountain·Seogwipo mid-mountain, Ulleungdo·Dokdo and Chungnam (Boryeong islands; Taian at 18:50 by 01-33); the 18:50 report (01-33) issued a heavy-snow advisory for Chungnam (Taian) and took it off the snow preliminary; the cold-wave advisory for Seoul·Incheon (except Ongjin)·Gyeonggi remains.'],
               ['The week ahead',
                'Saturday 2 January: no closures; weekend hours. Sunday 3 January: six Sunday closers (#1, '
                '#10, #39, #49, #53, #102). Monday 4 January: Seongsan Ilchulbong, Deoksugung, Leeum and '
                "Tongin's lunchbox cafe close; Seoul Metro protest notices at Seoul Station 08:00 and City "
                'Hall 14:00. Tuesday 5 January: Gyeongbokgung, Jongmyo and Jagalchi Market close. Wednesday '
                '6 January: Manjanggul and Jamae Guksu close. Thursday 7 January: no closures.'],
               ["Palace Friday: New Year's Day general viewing",
                'Jongmyo opens as a public-holiday general-viewing day today, 09:00–17:30 (last entry '
                '16:30); it closes Tuesdays. Gyeongbokgung is open today 09:00–17:00 (last entry 16:00) and '
                'closes Tuesdays; Deoksugung is open today 09:00–21:00 (last entry 20:00) and closes '
                'Mondays.'],
               ['Today in Seoul',
                "New Year's Day hours: Coffee Hanyakbang 11:00–20:00, N Seoul Tower cable car 06:00–23:00 "
                '(observatory closed to 31 March), Seoul Sky 10:30–23:00, Coex Aquarium 10:00–20:00 (last '
                'entry 19:00), Tongin Market 07:00–21:00 (lunchbox cafe 11:00–16:00), Gwanghwamun Market '
                '17:30–22:00, Seoul Light Gwanghwamun 18:00–23:00 (to 10 January; media facade to 3 '
                'January), Cheonggyecheon lanterns 18:00–23:00, Seoul Plaza ice rink 10:00–21:30 (to 9 '
                'February, ₩1,000).'],
               ['Today in Busan and Jeju Jeju Bus Information System notice 716 (06:00): the 1100 road is closed, so Hallasan Snow Bus 1100·1100-1 is suspended until the closure is lifted; route 240 is diverted via Pyeonghwa-ro.',
                'Jagalchi Market is open (next closure 5 January). Taejongdae park 05:00–24:00; its loop bus runs (Thursday–Sunday). Jeju: Seongsan Ilchulbong 06:00–18:00 (tickets to 17:00; first-Monday closure 4 January) — the 34th Seongsan Ilchul Festival is on its last day today: 08:00 tteokguk sharing cancelled, 06:10 sunrise hike cancelled (festival notice 15:58 KST, 31 Dec; pass pickup 05:00–06:00 not run); Manjanggul 09:00–17:00 (first-Wednesday closure 6 January); Jamae Guksu 09:00–18:00; Del Mondo 06:00–24:00. Jeju weather: heavy-snow advisory 03:30 for Jeju City mid-mountain·Seogwipo mid-mountain (01-9) and from 17:00 on 31 December for the Jeju highlands (12-359); the 16:00 report (01-29) lowered the last strong-wind warning (Jeju City west·east and Seogwipo west; from 22:00 on 31 December; lift 2 Jan night 21:00–24:00) — no strong-wind warning remains in Korea; a strong-wind advisory is in force for Jeju City west·east·Seogwipo west (16:00) and Jeju City north·mid-mountain (13:00) — lift 2 Jan night 21:00–24:00 — after the 18:00 report (01-31) lifted it for Jeju highlands·Seogwipo mid-mountain·Seogwipo south·Chuja-do·Seogwipo east. Jeju Airport at 20:00 (METAR RKPC 011100Z): light snow showers, 3 °C, wind 310° 18 kt gust 31 kt, 10 km or more, wind shear runways 07·25; AMO airport advisories in effect until 21:00 — wind shear (takeoff direction) and (landing direction) from 22:02 on 31 December, strong wind from 21:00 on 31 December. KAC board 20:20 KST: 83 flights cancelled — 79 domestic (37 departures, 42 arrivals; codeshares counted once) and 4 international (Spring Airlines 9C and Eastar Jet ZE), with 16 more marked delayed (14 domestic, 2 international) — check the airline before heading out. Jeju Bus Information System notice 716 (06:00): the 1100 road is closed, so Hallasan Snow Bus 1100·1100-1 is suspended until the closure is lifted; route 240 is diverted via Pyeonghwa-ro.'],
               ['Where to check',
                'The palace rule (royal.khs.go.kr), the Kakao place panel, the Jeju closure ledger, KMA '
                "special reports (weather.go.kr), the airport weather at amo.go.kr and Jeju Airport's "
                'operations at airport.co.kr/jeju — each row links its source at the foot of this page.']],
        'wx_h': 'Seoul today: clear, −6/−13 °C, 0% precipitation',
        'wx_b': 'Clear at {time}, −12 °C (feels −21 °C), wind north-west 20 km/h, humidity 52%. Today (1 '
                'January) is clear with a high of −6 °C and a low of −13 °C and no precipitation. Saturday '
                'mostly clear −4/−10 °C (0%); Sunday flurries −2/−12 °C (33%); Monday partly cloudy 0/−5 °C '
                '(36%); Tuesday flurries −2/−9 °C (32%); Wednesday snow −2/−9 °C (38%); Thursday clear '
                '−3/−11 °C. Sunrise 07:46, sunset 17:24.',
        'act': [['Seoul, Incheon and Gyeonggi weather',
                 'KMA warning table at {time} KST (report 01-31, issued 18:00, effective 18:00 (wind-wave changes 20:00; 01-32 18:30 lifted the Jeonnam·Gwangju heavy-snow advisory)): no strong-wind warning remains anywhere in Korea — the 18:00 report (01-31) lifted the strong-wind advisory at 18:00 for Jeju highlands, Chuja-do and Seogwipo south·east·mid-mountain, issued a heavy-snow advisory for Chungnam (Boryeong islands at 18:00; Taian at 18:50 by 01-33) and changed wind-wave advisories for the Jeju south-east outer sea (18:00) and the Jeju south-west outer sea·South Sea east outer sea (20:00); the 18:30 report (01-32) lifted the heavy-snow advisory for Jeonnam·Gwangju (Yeongam·Hampyeong·Mokpo·Sinan except Heuksan-myeon·Yeonggwang except Nakwol-myeon·Yeonggwang Nakwol-myeon·Haenam north·Muan north·south); the 16:00 report (01-29) lowered the last one, Jeju City west·east and Seogwipo west (from 22:00 on 31 December; lift 2 January night 21:00–24:00), to a strong-wind advisory, lifted the strong-wind advisory for Chungnam (Asan·Yesan·Taean·Dangjin·Seosan·Seocheon·Boryeong except islands·Boryeong islands·Hongseong east·west) and lowered the wind-wave warning for the Jeju south-east inner sea to an advisory (lift 3 January morning 09:00–12:00). Still in force: a strong-wind advisory for Jeju City west·east and Seogwipo west (16:00) and Jeju City north·Jeju City mid-mountain (13:00) — Jeju highlands·Seogwipo mid-mountain·Seogwipo south·Chuja-do·Seogwipo east lifted at 18:00 (01-31) — Ulsan (from 02:00; 12-363), Gangwon (Donghae·Samcheok; 01-15), Gyeongbuk (Yeongdeok·Pohang·Yeongyang·Bonghwa mountains and Uljin plains·mountains, Gyeongju), Jeonbuk, Jeonnam·Gwangju, the West Sea islands (Baengnyeong·Daecheong; from 11:00; lift 1 January night) and Ulleungdo·Dokdo; a heavy-snow advisory for Ulleungdo·Dokdo (from 14:00, lowered from warning by 01-28), the Jeju highlands (12-359)·Jeju City mid-mountain·Seogwipo mid-mountain (01-9) and Chungnam (Boryeong islands from 18:00, Taian from 18:50 by 01-33; Jeonnam·Gwangju lifted 18:30 by 01-32); a snow preliminary from 16:00 for Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00 and for 2 January dawn·morning (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong); a cold-wave advisory for Seoul·Incheon (except Ongjin)·Gyeonggi, parts of Gangwon·Chungnam (Cheonan·Gyeryong)·Chungbuk·Gyeongbuk and Sejong north (12-355; lifted 01-23 for Busan·Daegu·West Sea five islands·seven Jeju districts and parts of Gyeongnam·Gyeongbuk·Jeonbuk); a cold-wave warning for the Gangwon mountains and Bonghwa mountain; a dry advisory for the Gangwon east coast and Gyeongbuk (Yeongdeok·Pohang·Uljin). Seoul: clear, −12 °C at {time} (feels −21 °C), high −6 °C, low −13 °C, 0%. Latest KMA reports: 01-22 (09:30) put Sinan·Muan north·Muan south (Jeonnam·Gwangju) under a heavy-snow advisory and lifted Gwangju west·Jangseong·Jangheung; 01-23 (10:00) lifted the cold-wave advisory for the West Sea five islands, four Gangwon plains (Sokcho·Goseong·Yangyang·Gangneung), parts of Daegu·Gyeongbuk·Busan·Gyeongnam, Jinan·Jangsu (Jeonbuk), Jeonnam·Gwangju and seven Jeju districts, and changed it for Yangyang mountain (Gangwon); 01-24 (10:10) lifted the heavy-snow advisory for Naju south-east and the cold-wave advisory for Geomundo·Chodo. 01-18 (07:30, wind-wave warning change) and 01-19 (07:40, heavy-snow advisory) were Jeonnam·Gwangju bulletins. 12:00 KST update — KMA 01-25 (11:00): Ulleungdo·Dokdo heavy-snow warning (changed from advisory); strong-wind advisory for the West Sea islands (Baengnyeong·Daecheong) and Gunsan Eocheongdo; dry advisory for Gyeongbuk (Yeongdeok·Pohang·Uljin mountains); wind-wave advisory changes for the West Sea central outer sea. 01-26 (12:00): strong-wind advisory lifted for Incheon, Gyeonggi (Ansan·Siheung·Gimpo·Pyeongtaek·Hwaseong), the West Sea islands (Yeonpyeong·Udo), Chungbuk (Yeongdong) and Jeonnam·Gwangju (Gwangju west·east, Damyang, Jangseong, Hwasun, Naju south-east·north-west, Gokseong north·south, Gurye plains·mountains); heavy-snow advisory issued for Mokpo·Yeonggwang Nakwol-myeon·Haenam north and lifted for Buan (except Wido-myeon); wind-wave advisory lifted for the West Sea central inshore (Incheon·Gyeonggi north and south inshore; 13:00); wind-wave warnings changed for the East Sea south inshore (Gyeongbuk north inshore)·East Sea central inshore (14:00). 13:00 KST update — KMA 01-27 (13:00, met:202701011300:27): the strong-wind warning was lowered to a strong-wind advisory for Jeju highlands·Seogwipo mid-mountain (lift 1 January night 21:00–24:00), Jeju City north·Jeju City mid-mountain (lift 2 January night 21:00–24:00) and the southern Jeonnam·Gwangju coast (Yeosu, Geomundo·Chodo, Wando Yeoseodo, Heuksando·Hongdo; lift 3 January dawn 03:00–06:00); the strong-wind advisory was lifted for Gyeongbuk (Yeongju) and Gyeongnam (Hadong south, Sancheong north·south-west·south-east, Hapcheon north-west·south); the heavy-snow advisory was lifted for Jeonbuk (Gochang) and Jeonnam·Gwangju (Naju north-west); a wind-wave advisory change takes effect at 15:00 for the West Sea south inner north·inner south·outer south, South Sea west outer and the Jeju inshore (north·east·west; lift 3 January dawn 03:00–06:00). The cold-wave advisory was lifted on 01-23 (10:00) for Busan, Daegu, the West Sea five islands, seven Jeju districts and parts of Gyeongnam·Gyeongbuk·Jeonbuk, and on 01-24 (10:10) for Geomundo·Chodo. The Jeonnam snow preliminary ended at 12:00; a snow preliminary covers Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00 and parts of Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong for 2 January dawn·morning (preliminary 01-3, 16:00). 16:00 KST update — KMA 01-29 (16:00, met:202701011600:29): the last strong-wind warning, Jeju City west·east and Seogwipo west, was lowered to a strong-wind advisory (lift 2 January night 21:00–24:00) — no strong-wind warning remains anywhere in Korea; the strong-wind advisory was lifted for Chungnam (Asan, Yesan, Taean, Dangjin, Seosan, Seocheon, Boryeong except islands, Boryeong islands, Hongseong east·west); the wind-wave warning for the Jeju south-east inner sea was lowered to an advisory (lift 3 January morning 09:00–12:00). 01-28 (14:00) lowered the Ulleungdo·Dokdo heavy-snow warning to an advisory. Snow preliminary 01-3 (16:00): Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00, and for 2 January dawn·morning (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong; Jeonbuk Gochang·Jeongeup·Buan, Jeonnam·Gwangju Jangseong). 17:00 KST update — KMA 01-30 (17:00, met:202701011700:30): the strong-wind advisory was lifted at 17:00 for Busan (east·central·west), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) and Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung north); wind-wave advisories change at 17:00 in the East Sea south inshore (Gyeongbuk north inshore) and East Sea central inshore (lift 3 January night 21:00–24:00) and at 19:00 in the Jeju south-west inner sea (lift 3 January morning 09:00–12:00) and the South Sea east middle sea (lift 3 January afternoon 12:00–15:00), while the wind-wave advisories for the South Sea east inshore (Gyeongnam west·central south sea, Geoje east) and South Sea west inshore are lifted at 19:00. A strong-wind advisory remains for Ulsan (from 02:00; lift 2 January dawn 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk (Yeongdeok·Pohang·Yeongyang·Bonghwa mountains, Uljin plains·mountains, Gyeongju), Jeonbuk, the rest of Jeonnam·Gwangju (Goheung south·Haenam north·south·Muan north·south·Yeongam·Hampyeong·Mokpo·Sinan except Heuksan-myeon·Jindo·Yeonggwang except Nakwol-myeon·Yeonggwang Nakwol-myeon·Wando except Yeoseodo·Haenam south·Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo), the West Sea islands (Baengnyeong·Daecheong), Ulleungdo·Dokdo and the rest of Jeju (all Jeju at 17:00 — the 18:00 report (01-31) lifted the advisory for Jeju highlands·Chuja-do·Seogwipo south·east·mid-mountain; Jeju City west·east·Seogwipo west and Jeju City north·mid-mountain remain until 2 January night 21:00–24:00). 18:00 KST update — KMA 01-31 (18:00, met:202701011800:31): the strong-wind advisory was lifted at 18:00 for the Jeju highlands, Chuja-do and Seogwipo south·east·mid-mountain; a heavy-snow advisory was issued for Chungnam (Boryeong islands; Taian at 18:50 by 01-33); wind-wave advisories change for the Jeju south-east outer sea at 18:00 (lift 3 January afternoon 15:00–18:00) and for the Jeju south-west outer sea (lift 3 January morning 09:00–12:00) and the South Sea east outer sea (lift 3 January afternoon 15:00–18:00) at 20:00. The 18:30 report (01-32) lifted the heavy-snow advisory for Jeonnam·Gwangju (Yeongam, Hampyeong, Mokpo, Sinan except Heuksan-myeon, Yeonggwang except Nakwol-myeon, Yeonggwang Nakwol-myeon, Haenam north, Muan north·south); the 18:40 preliminary (01-4) adds Jeonnam·Gwangju (Hampyeong, Yeonggwang except Nakwol-myeon, Muan north·south) to the snow preliminary for 2 January morning (06:00–12:00). A strong-wind advisory remains for Jeju City west·east·Seogwipo west and Jeju City north·Jeju City mid-mountain (lift 2 January night 21:00–24:00), Ulsan (lift 2 January dawn 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk, Jeonbuk, the rest of Jeonnam·Gwangju, the West Sea islands (Baengnyeong·Daecheong) and Ulleungdo·Dokdo; a heavy-snow advisory remains for the Jeju highlands·Jeju City mid-mountain·Seogwipo mid-mountain, Ulleungdo·Dokdo and Chungnam (Boryeong islands; Taian at 18:50 by 01-33); the 18:50 report (01-33) issued a heavy-snow advisory for Chungnam (Taian) and took it off the snow preliminary; the cold-wave advisory for Seoul·Incheon (except Ongjin)·Gyeonggi remains.'],
                ['In Seoul today',
                 "New Year's Day: six closed — DDP, The Hyundai Seoul, Jinju-jip, National Museum, Leeum, "
                 'MMCA Seoul; Huinnyeoul info centre shut; N Seoul Tower observatory closed 1 Jan–31 Mar '
                 '(cable car 06:00–23:00). Open: Gyeongbokgung 09:00–17:00 (last entry 16:00), Deoksugung '
                 '09:00–21:00, Jongmyo general viewing 09:00–17:30 (last entry 16:30), Coffee Hanyakbang '
                 '11:00–20:00, Tongin Market 11:00–16:00 (lunchbox cafe), Coex Aquarium 10:00–20:00, Seoul '
                 'Sky 10:30–23:00. Jongno closed to 07:00.'],
                ['Tonight and tomorrow, Saturday',
                 'Tonight: Seoul Light Gwanghwamun 18:00–23:00, Seoul Plaza rink to 21:30, Gwanghwamun Market 17:30–22:00. Tomorrow (Sat 2 Jan): no closures; clear −4/−10 °C; the Jeju strong-wind advisories for Jeju City west·east·Seogwipo west (lowered from warning at 16:00) and Jeju City north·mid-mountain lift 2 Jan night 21:00–24:00; the Ulsan advisory lifts 2 Jan dawn 03:00–06:00 (Busan lifted today 17:00); the Gangwon advisory (Donghae·Samcheok plus Sokcho·Goseong·Yangyang·Gangneung plains·mountains, Pyeongchang·Jeongseon·Hongcheon·Inje mountains, 19:30 by 01-34) and the Gyeongbuk advisory lift 2 Jan afternoon 15:00–18:00.'],
                ['Jeju and Busan Jeju Bus Information System notice 716 (06:00): the 1100 road is closed, so Hallasan Snow Bus 1100·1100-1 is suspended until the closure is lifted; route 240 is diverted via Pyeonghwa-ro.',
                 'Jeju: heavy-snow advisory 03:30 for Jeju City·Seogwipo mid-mountain (01-9) and Jeju highlands (12-359); the 16:00 report (01-29) lowered the last strong-wind warning (Jeju City west·east and Seogwipo west; from 22:00 on 31 December; lift 2 Jan night 21:00–24:00) — no strong-wind warning remains in Korea; a strong-wind advisory is in force for Jeju City west·east·Seogwipo west (16:00) and Jeju City north·mid-mountain (13:00) — lift 2 Jan night 21:00–24:00 — after the 18:00 report (01-31) lifted it for Jeju highlands·Seogwipo mid-mountain·Seogwipo south·Chuja-do·Seogwipo east. Jeju Airport 20:00: light snow showers 3 °C, 310° 18 kt gust 31 kt, 10 km or more, wind shear runways 07·25 (METAR RKPC 011100Z; AMO airport advisories in effect until 21:00: wind shear takeoff·landing direction from 22:02 on 31 December, strong wind from 21:00 on 31 December — 3 advisories); KAC board 20:20 KST: 83 flights cancelled (79 domestic, 4 international Spring Airlines 9C·Eastar Jet ZE), 16 delayed (14 domestic, 2 international). Incheon 20:00: 080° 3 kt, visibility 10,000 m or more (9,999 m), FEW 4,500 ft, −7 °C (METAR RKSI 011100Z); no AMO airport advisory in effect. Gimhae 20:00: 310° 7 kt, CAVOK, −2 °C (METAR RKPK 011100Z); no advisory. Busan: strong-wind advisory lifted at 17:00 (01-30); Taejongdae loop bus runs; Jagalchi open. Jeju Bus Information System notice 716 (06:00): the 1100 road is closed, so Hallasan Snow Bus 1100·1100-1 is suspended until the closure is lifted; route 240 is diverted via Pyeonghwa-ro.']],
        'faq': [['Is Jamae Guksu open today?',
                 'Yes. Jamae Guksu (#101) in Jeju is open today, Friday 1 January, 09:00–18:00 (break '
                 '14:30–16:10, last order 17:50); it next closes on Wednesday 6 January.'],
                ['Is anything closed today?',
                 'Yes. Six of the 105 confirmed today (105/109; 4 street-level anchors checked weekly) close '
                 "today, New Year's Day: DDP (#13), The Hyundai Seoul (#17), Jinju-jip (#53), the National "
                 'Museum (#66), Leeum (#78) and MMCA Seoul (#81). The Huinnyeoul info centre (#24) is shut '
                 'while the village is open, and the N Seoul Tower observatory is closed 1 January–31 March '
                 '(cable car 06:00–23:00). The other 93 are open, six of them with a notice (open on 1 Jan: '
                 'Gyeongbokgung 09:00–17:00, Deoksugung 09:00–21:00, Jongmyo general viewing 09:00–17:30).'],
                ['What time are the Seongsan Ilchul Festival fireworks?',
                 "There are no fireworks today: the 34th Seongsan Ilchul Festival's New Year fireworks were "
                 'moved to 18:00 on 31 December (eve), after the 18:00 opening ceremony. Today (1 January) '
                 "is the festival's last day: the 08:00 hope tteokguk sharing is cancelled and the 06:10 "
                 'sunrise hike is cancelled — the festival posted the cancellation at 15:58 KST on 31 '
                 'December (the 05:00–06:00 pass pickup is also not run). The rest of the festival is free.'],
                ['How busy is Incheon Airport today?',
                 'Incheon Airport publishes its official departure congestion forecast at airport.kr '
                 '(updated daily at 17:00); this page quotes no passenger count without a same-morning '
                 'reading. Live departure and arrival boards are at airport.kr (Incheon) and airport.co.kr '
                 '(Gimhae).'],
                ['Is there a weather warning today?',
                 'Today is Friday 1 January. Active now (KMA warning table — report 01-34, issued 19:30 KST, effective from 19:30 (KMA board: from 20:00); strong-wind advisory Gangwon; heavy-snow advisory Chungnam Seocheon·Boryeong except islands): no strong-wind warning anywhere in Korea — the last, Jeju City west·east and Seogwipo west (lift 2 January night 21:00–24:00), was lowered to a strong-wind advisory; a strong-wind advisory for Jeju City west·east and Seogwipo west (16:00), Jeju City north·Jeju City mid-mountain (lift 2 January night) — Jeju highlands·Seogwipo mid-mountain·Seogwipo south·Chuja-do·Seogwipo east lifted at 18:00 (01-31) — the southern Jeonnam·Gwangju coast (Yeosu, Geomundo·Chodo, Wando Yeoseodo, Heuksando·Hongdo; from 13:00, lift 3 January dawn 03:00–06:00), Ulsan (lift 2 January dawn 03:00–06:00), Gangwon (Donghae·Samcheok, plus Sokcho·Goseong·Yangyang plains and mountains, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung mountains and Gangneung plains from 19:30 by 01-34; lift 2 January afternoon), Gyeongbuk (Yeongdeok·Pohang·Uljin·Yeongyang·Bonghwa mountains, Gyeongju), Jeonbuk, Jeonnam·Gwangju, the West Sea islands (Baengnyeong·Daecheong) and Gunsan Eocheongdo (from 11:00; lift 1 January night) and Ulleungdo·Dokdo; a heavy-snow advisory for Ulleungdo·Dokdo (from 14:00, lowered from warning by 01-28), the Jeju highlands·Jeju City mid-mountain·Seogwipo mid-mountain (01-9 from 03:30, 12-359 from 17:00 on 31 December) and Chungnam (Boryeong islands from 18:00, Taian from 18:50 by 01-33, Seocheon·Boryeong except islands from 19:30 by 01-34; Jeonnam·Gwangju lifted 18:30 by 01-32); a snow preliminary from 16:00 for Chungnam (Dangjin·Seosan·Hongseong west) and Jeonbuk (Gimje·Gunsan) tonight 18:00–24:00 and for 2 January dawn·morning (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong; plus Jeonnam·Gwangju Hampyeong·Yeonggwang except Nakwol-myeon·Muan north·south, Jeonbuk Gochang·Jeongeup·Buan except Wido-myeon, Jeonnam·Gwangju Jangseong for 2 January morning); Taean (18:50, 01-33) and Seocheon·Boryeong except islands (19:30, 01-34) came off it; a cold-wave warning for the Gangwon mountains (Samcheok·Goseong·Hongcheon·Yanggu) and Bonghwa mountain (Gyeongbuk); a cold-wave advisory for Seoul, Incheon (except Ongjin), Gyeonggi, Gangwon (Taebaek·Yeongwol·Hoengseong·Wonju·Cheorwon·Hwacheon·Chuncheon and the Donghae·Sokcho·Yangyang mountains, Pyeongchang, Gangneung mountain, Jeongseon, Hongcheon plain, Yanggu plain, Inje), Chungnam (Cheonan·Gyeryong), Chungbuk, Gyeongbuk (Sangju·Mungyeong·Yecheon·Yeongju·Uiseong·Cheongsong·Andong·Yeongyang·Bonghwa plain·Uljin mountain) and Sejong north; a dry advisory for the Gangwon east coast (Donghae·Samcheok·Sokcho·Goseong·Yangyang·Gangneung) and Gyeongbuk (Yeongdeok·Pohang·Uljin). Lowered or lifted by the 18:00 report (01-31): the strong-wind advisory for Jeju highlands, Chuja-do and Seogwipo south·east·mid-mountain (18:00); the heavy-snow advisory for Jeonnam·Gwangju (18:30, 01-32); the 18:50 report (01-33) issued a heavy-snow advisory for Chungnam (Taian); wind-wave advisories changed for the Jeju south-east outer sea (18:00) and the Jeju south-west outer sea·South Sea east outer sea (20:00). Lowered or lifted by the 17:00 report (01-30): the strong-wind advisory for Busan (east·central·west), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) and Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung north) was lifted at 17:00; wind-wave advisories changed for the East Sea south inshore (Gyeongbuk north inshore) and East Sea central inshore (17:00; lift 3 January night 21:00–24:00), the Jeju south-west inner sea (19:00; lift 3 January morning 09:00–12:00) and the South Sea east middle sea (19:00; lift 3 January afternoon 12:00–15:00), and the wind-wave advisory was lifted at 19:00 for the South Sea east inshore (Gyeongnam west·central south sea, Geoje east) and South Sea west inshore. Lowered or lifted by the 16:00 report (01-29): the last strong-wind warning, Jeju City west·east and Seogwipo west, became a strong-wind advisory; the strong-wind advisory for Chungnam (Asan·Yesan·Taean·Dangjin·Seosan·Seocheon·Boryeong except islands·Boryeong islands·Hongseong east·west) was lifted; the wind-wave warning for the Jeju south-east inner sea became an advisory. 01-28 (14:00): the Ulleungdo·Dokdo heavy-snow warning became an advisory. 13:00 report (01-27): the strong-wind warning for the Jeju highlands·Jeju City north·Jeju City mid-mountain·Seogwipo mid-mountain and for the southern Jeonnam·Gwangju coast (Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo) became a strong-wind advisory; the strong-wind advisory was lifted for Gyeongbuk (Yeongju) and Gyeongnam (Hadong south, Sancheong north·south-west·south-east, Hapcheon north-west·south); the heavy-snow advisory was lifted for Jeonbuk (Gochang) and Jeonnam·Gwangju (Naju north-west). Earlier today: 01-26 (12:00) lifted the strong-wind advisory for Incheon·Gyeonggi 5 cities·Yeonpyeong·Udo·Chungbuk Yeongdong·Jeonnam·Gwangju districts, issued a heavy-snow advisory for Mokpo·Yeonggwang Nakwol-myeon·Haenam north and lifted it for Buan (except Wido-myeon); the cold-wave advisory was lifted on 01-23 (10:00) for Busan, Daegu, the West Sea five islands, seven Jeju districts and parts of Gyeongnam·Gyeongbuk·Jeonbuk — none of those are under a cold-wave advisory now.']],
        'city': [['What to wear',
                  '−12 °C at {time} (feels −21 °C), north-west wind 20 km/h, clear: a heavy winter coat, '
                  'gloves, a scarf and grip shoes for ice. Today is clear, high −6 °C and low −13 °C, 0% '
                  'precipitation; Saturday mostly clear −4/−10 °C.']],
        'src': [['Apple Weather',
                 ['{src_short}, {time}',
                  'Apple Weather',
                  'https://developer.apple.com/weatherkit/data-source-attribution/',
                  'the Seoul forecast for today, 1 January: clear, −6 °C high and −13 °C low, 0% chance of '
                  'precipitation; now −12 °C at {time}, feels −21 °C, north-west wind 20 km/h; Saturday '
                  'mostly clear −4/−10 °C']]]},
 'ja': {'for': '2027-01-01',
        'calm': False,
        'title': '1日(金)元日：6か所休み、105/109・済州大雪',
        'desc': '元日の1月1日（金）：確認した105/109か所のうち6か所が休み（DDP・ザ・現代ソウル・真珠屋・国立中央博物館・リーウム・MMCAソウル）、営業93・告知あり6。済州中山間大雪注意報03:30。',
        'h1': 'ソウル、{cjk_day}：元日 — 6か所が休み、105/109確認',
        'badge': '本日 — 元日 · 105/109確認：休み6・営業93・告知6・週次4 · 19:30第01-34号（19:30発表・19:30以降発効、特報現況は20:00以降）：江原（束草・高城・襄陽の平地・山間、平昌・旌善・洪川・麟蹄・江陵の山間、江陵平地。解除予想2日午後15〜18時）に強風注意報、忠南（舒川、保寧(島嶼を除く)、19:30発表）に大雪注意報 — 泰安は18:50第01-33号、保寧島嶼は18:00第01-31号 · 大雪注意報：忠南（舒川・保寧(島嶼を除く)・泰安・保寧島嶼）・済州（03:30・12-359）・鬱陵島・独島 · 強風注意報：済州市西部・北部・東部・中山間、西帰浦市西部（2日夜21:00〜24:00解除予想）、蔚山、江原（東海・三陟＋19:30追加）、慶北、全北、全南光州、西海5島、鬱陵島・独島（16:00以降、全国に強風警報なし） · 寒波注意報：ソウル・仁川（甕津を除く）・京畿・江原・忠南・忠北・慶北の一部（釜山・済州は01-23解除）',
        'sub': '2027年1月1日（金・元日）、{time} KST確認。本日は105/109か所を確認：営業93・告知ありの営業6・休み6（残り4か所は週次確認の路上アンカー）。本日休み：DDP（#13）、ザ・現代ソウル（#17）、真珠屋（#53）、国立中央博物館（#66）、リーウム（#78）、MMCAソウル（#81）。白浅灘案内センター（#24）は休みで集落は開放、Nソウルタワー展望台は本日から3月31日まで一時閉鎖（ケーブルカーは06:00〜23:00運行）、光化門ラウンジは休館。本日開館：景福宮09:00〜17:00（入場16:00まで）、徳寿宮09:00〜21:00、宗廟は公休日一般観覧09:00〜17:30（入場16:30まで）、コーヒー韓薬房11:00〜20:00、大成カルビ11:00〜21:00、通仁市場（弁当カフェ11:00〜16:00）、オニオン安国09:00〜22:00、デルモンド06:00〜24:00、ソウルスカイ10:30〜23:00、コエックス水族館10:00〜20:00、城山日出峰06:00〜18:00（入場券販売17:00まで）、万丈窟09:00〜17:00、チャメグクス09:00〜18:00（ラストオーダー17:50）。城山日出峰では第34回城山日出祭が最終日：08:00の希望トックク配布と06:10の日の出登山は中止（登山中止は12月31日15:58 KSTの祭り告知、05:00〜06:00の登山券配布も行わない）、ほかのプログラムは無料。昨日の普信閣の除夜の鐘（23:15〜00:25）に伴う鍾路の通行止めは本日07:00まで続きます。ソウル交通公社は1月4日08:00ソウル駅（4号線）・14:00市庁（2号線）の集会告知を掲載中（昨夜の恵化駅の告知は終了）。天気（{time} KSTの気象庁特報現況、第01-34号・19:30発表・19:30以降発効（特報現況は20:00以降） — 江原に強風注意報、忠南（舒川・保寧(島嶼を除く)）に大雪注意報を発表）：19:30の第01-34号（19:30発表・19:30以降発効、特報現況は20:00以降）で江原（束草・高城・襄陽の平地・山間、平昌・旌善・洪川・麟蹄・江陵の山間、江陵平地。解除予想2日午後15:00〜18:00）に強風注意報、忠南（舒川、保寧(島嶼を除く)）に大雪注意報を発表。18:00の第01-31号で済州山間・楸子島・西帰浦市南部・東部・中山間の強風注意報を解除（18:00）、忠南（保寧島嶼、18:00。泰安は18:50の第01-33号）に大雪注意報を発表、風浪注意報は済州道南東側外側遠海（18:00）・済州道南西側外側遠海・南海東部外側遠海（20:00）を変更。18:30の第01-32号で全南光州（霊岩・咸平・木浦・新安(黒山面を除く)・霊光(落月面を除く)・霊光落月面・海南北部・務安北部・南部）の大雪注意報を解除。17:00の第01-30号で釜山（東部・中部・西部）・慶南（昌原・統営・泗川・巨済・固城・南海）・全南光州（宝城・光陽・順天・長興・康津・高興北部）の強風注意報を解除。16:00の第01-29号で最後の強風警報だった済州市西部・東部・西帰浦市西部（12月31日22:00から、解除予想2日21:00〜24:00、第12-362号）が強風注意報に変更され、全国に強風警報はなくなりました。16:00の第01-29号は忠南（牙山・礼山・泰安・唐津・瑞山・舒川・保寧(島嶼を除く)・保寧島嶼・洪城東部・西部）の強風注意報を解除し、済州道南東側内側遠海の風浪警報を注意報に変更（解除予想3日午前09:00〜12:00）。13:00の第01-27号では済州山間・済州市北部・済州市中山間・西帰浦市中山間と全南光州南部海岸（麗水、巨文島・草島、莞島麗瑞島、黒山島・紅島）の強風警報が強風注意報に変更されています。強風注意報は済州市西部・東部・西帰浦市西部（16:00から、解除予想2日21:00〜24:00、第12-362号）、済州市北部・済州市中山間（13:00から、解除予想2日21:00〜24:00） — 済州山間・西帰浦市中山間・西帰浦市南部・楸子島・西帰浦市東部は18:00の第01-31号で解除 — 全南光州南部海岸（13:00から、解除予想3日未明03:00〜06:00）、蔚山（02:00から、解除予想2日未明03:00〜06:00、第12-363号）、江原（東海・三陟、平地・山間、06:00から、解除予想2日午後15:00〜18:00、第01-15号。19:30の第01-34号で束草・高城・襄陽の平地・山間、平昌・旌善・洪川・麟蹄・江陵の山間、江陵平地を追加）、慶北（英徳・浦項・英陽山間・奉化山間・蔚珍平地・山間、慶州、01:00から、解除予想2日午後）、全北（高敞・金堤・井邑・扶安(位島面を除く)・群山(玉島面を除く)・群山於青島、12月31日19:00から、解除予想1日夜）、全南光州（宝城・光陽・順天・長興・康津・霊岩・咸平・木浦・新安(黒山面を除く)・珍島・霊光(落月面を除く)・霊光落月面・高興南部・海南北部・南部・莞島(麗瑞島を除く)・務安北部・南部、解除予想1日夜）、西海5島（白翎島・大青島、11:00から、解除予想1日夜）、鬱陵島・独島（01:00から、解除予想3日夜）で発効中。13:00の第01-27号は慶北（英州）・慶南（河東南部、山清北部・南西部・南東部、陜川北西部・南部）の強風注意報を解除しました。大雪注意報は鬱陵島・独島（14:00から、第01-28号で警報から変更）、忠南（保寧島嶼、18:00から、第01-31号。泰安は18:50から、第01-33号。舒川・保寧(島嶼を除く)は19:30から、第01-34号）、済州山間（12月31日17:00から、第12-359号）・済州市中山間・西帰浦市中山間（03:30から、第01-9号）。18:30の第01-32号で全南光州（木浦・霊光落月面・海南北部は12:00から、新安(黒山面を除く)・務安北部・南部は09:30から、霊岩は09:00から、咸平・霊光(落月面を除く)は05:10から）の大雪注意報が解除されました。13:00の第01-27号で全北（高敞）・全南光州（羅州西北部）の大雪注意報が解除されました。大雪予備特報（第01-3号・第01-4号）は忠南（唐津・瑞山・洪城西部）・全北（金堤・群山(玉島面を除く)）今夜18:00〜24:00、2日未明（忠南・忠北・全北・大田・世宗）・2日午前（忠南・忠北・全北・大田・世宗、全北高敞・井邑・扶安、全南光州長城、全南光州咸平・霊光(落月面を除く)・務安北部・南部）。泰安は18:50（第01-33号）、舒川・保寧(島嶼を除く)は19:30（第01-34号）に大雪予備特報から外れました。寒波警報は江原山間部（三陟・高城・洪川・楊口）・奉化山間部、寒波注意報はソウル・仁川（甕津を除く）・京畿・江原（太白・寧越・横城・原州・鉄原・華川・春川、東海・束草・襄陽山間、平昌、江陵山間、旌善、洪川平地、楊口平地、麟蹄）・忠南（天安・鶏龍）・忠北・慶北（尚州・聞慶・醴泉・英州・義城・青松・安東・英陽・奉化平地・蔚珍山間）・世宗北部（第12-355号。釜山・大邱・西海5島・済州7地区・慶南・慶北・全北の一部は第01-23号10:00で解除）。乾燥注意報は江原東海岸・慶北（英徳・浦項・蔚珍）。ソウルは晴れ、{time}時点−12℃（体感−21℃）、北西の風20km/h、湿度52%。本日は晴れ、最高−6℃・最低−13℃、降水なし。2日は大体晴れ−4/−10℃。 最新の気象庁発表：第01-22号（09:30）全南光州（新安・務安北部・務安南部）に大雪注意報を発表し光州西部・長城・長興の大雪注意報を解除、第01-23号（10:00）西海5島・江原の平地4か所（束草・高城・襄陽・江陵）・大邱・慶北・釜山・慶南の一部・全北（鎮安・長水）・全南光州・済州7地区の寒波注意報を解除し江原（襄陽山間）の寒波注意報を変更、第01-24号（10:10）全南光州（羅州東南部）の大雪注意報と巨文島・草島の寒波注意報を解除。第01-18号（07:30、風浪警報変更）と第01-19号（07:40、大雪注意報）は全南光州の通報。 12:00 KST更新 — 気象庁第01-25号（11:00）：鬱陵島・独島大雪警報（注意報から変更）、西海5島（白翎島・大青島）・群山於青島に強風注意報、慶北（英徳・浦項・蔚珍山間）に乾燥注意報、西海中部外側遠海の風浪注意報変更。第01-26号（12:00）：仁川・京畿（安山・始興・金浦・平沢・華城）・西海5島（延坪島・隅島）・忠北（永同）・全南光州（光州西部・東部・潭陽・長城・和順・羅州東南部・西北部・谷城北部・南部・求礼平地・山間）の強風注意報を解除、木浦・霊光落月面・海南北部に大雪注意報を発表、全北（扶安、位島面を除く）の大雪注意報を解除、西海中部前海（仁川・京畿北部前海・南部前海）の風浪注意報を13:00に解除、東海南部前海（慶北北部前海）・東海中部前海の風浪警報を14:00に変更。 13:00 KST更新 — 気象庁第01-27号（13:00、met:202701011300:27）：済州山間・西帰浦市中山間（解除予想1日21:00〜24:00）、済州市北部・済州市中山間（解除予想2日21:00〜24:00）、全南光州南部海岸（麗水、巨文島・草島、莞島麗瑞島、黒山島・紅島。解除予想3日未明03:00〜06:00）の強風警報を強風注意報に変更。慶北（英州）・慶南（河東南部、山清北部・南西部・南東部、陜川北西部・南部）の強風注意報、全北（高敞）・全南光州（羅州西北部）の大雪注意報を解除。15:00から西海南部北側内側遠海・南側内側遠海・南側外側遠海、南西海西部遠海、済州道前海（北部・東部・西部前海）の風浪注意報を変更（解除予想3日未明03:00〜06:00）。寒波注意報は第01-23号（10:00）で釜山・大邱・西海5島・済州7地区・慶南・慶北・全北の一部、第01-24号（10:10）で巨文島・草島が解除済み。全南の大雪予備特報は12:00で終了。 16:00 KST更新 — 気象庁第01-29号（16:00、met:202701011600:29）：最後の強風警報だった済州（済州市西部・東部・西帰浦市西部）を強風注意報に変更（解除予想2日21:00〜24:00）し、全国の強風警報は0に。忠南（牙山・礼山・泰安・唐津・瑞山・舒川・保寧(島嶼を除く)・保寧島嶼・洪城東部・西部）の強風注意報を解除。済州道南東側内側遠海の風浪警報を注意報に変更（解除予想3日午前09:00〜12:00）。第01-28号（14:00）は鬱陵島・独島の大雪警報を注意報に変更。大雪予備特報第01-3号（16:00）：忠南（泰安・唐津・瑞山・舒川・保寧・洪城西部）・全北（金堤・群山(玉島面を除く)）今夜18:00〜24:00、2日未明（忠南・忠北・全北・大田・世宗）・2日午前（全北高敞・井邑・扶安、全南光州長城）。 17:00 KST更新 — 気象庁第01-30号（17:00、met:202701011700:30）：17:00付で釜山（東部・中部・西部）、慶南（昌原・統営・泗川・巨済・固城・南海）、全南光州（宝城・光陽・順天・長興・康津・高興北部）の強風注意報を解除。風浪注意報は17:00付で東海南部前海（慶北北部前海）・東海中部前海を変更（解除予想3日21:00〜24:00）、19:00付で済州道南西側内側遠海（解除予想3日午前09:00〜12:00）・南海東部中間遠海（解除予想3日12:00〜15:00）を変更、南海東部前海（慶南西部南海前海・慶南中部南海前海・巨済市東部前海）・南海西部前海は解除。強風注意報は蔚山（02:00から、解除予想2日未明03:00〜06:00）、江原（東海・三陟）、慶北（英徳・浦項・英陽山間・奉化山間・蔚珍平地・山間、慶州）、全北、全南光州（解除地域を除く）、西海5島（白翎島・大青島）、鬱陵島・独島、済州全域（17:00時点。18:00の第01-31号で済州山間・西帰浦市中山間・西帰浦市南部・楸子島・西帰浦市東部を解除、残りは2日21:00〜24:00解除予想）で継続。 18:00 KST更新 — 気象庁第01-31号（18:00、met:202701011800:31）：18:00付で済州山間・楸子島・西帰浦市南部・西帰浦市東部・西帰浦市中山間の強風注意報を解除、忠南（保寧島嶼、18:00。泰安は18:50の第01-33号）に大雪注意報を発表。風浪注意報は18:00付で済州道南東側外側遠海を変更（解除予想3日午後15:00〜18:00）、20:00付で済州道南西側外側遠海（解除予想3日午前09:00〜12:00）・南海東部外側遠海（解除予想3日午後15:00〜18:00）を変更。第01-32号（18:30）は全南光州（霊岩・咸平・木浦・新安(黒山面を除く)・霊光(落月面を除く)・霊光落月面・海南北部・務安北部・南部）の大雪注意報を解除。第01-4号（18:40）の大雪予備特報は全南光州（咸平・霊光(落月面を除く)・務安北部・南部）を2日午前（06:00〜12:00）に追加。強風注意報は済州市西部・東部・西帰浦市西部と済州市北部・済州市中山間（2日夜21:00〜24:00解除予想）、蔚山（2日未明03:00〜06:00解除予想）、江原（東海・三陟）、慶北、全北、全南光州（解除地域を除く）、西海5島（白翎島・大青島）、鬱陵島・独島で継続。大雪注意報は済州山間・済州市中山間・西帰浦市中山間、鬱陵島・独島、忠南（保寧島嶼、泰安は18:50第01-33号）で継続。ソウル・仁川（甕津を除く）・京畿の寒波注意報は継続。 19:30 KST更新 — 気象庁第01-34号（19:30、met:202701011930:34。特報現況の発効は20:00以降）：江原（束草・高城・襄陽の平地・山間、平昌・旌善・洪川・麟蹄・江陵の山間、江陵平地。解除予想2日午後15:00〜18:00）に強風注意報、忠南（舒川、保寧(島嶼を除く)）に大雪注意報を発表。舒川・保寧(島嶼を除く)は大雪予備特報から外れました（泰安は18:50の第01-33号）。大雪予備特報は今夜18:00〜24:00が忠南（唐津・瑞山・洪城西部）・全北（金堤・群山(玉島面を除く)）、2日未明・午前が忠南・忠北・全北・大田・世宗、2日午前に加え全南光州（咸平・霊光(落月面を除く)・務安北部・南部）・全北（高敞・井邑・扶安(位島面を除く)）・全南光州（長城）。強風注意報は済州市西部・東部・西帰浦市西部と済州市北部・済州市中山間（2日夜21:00〜24:00解除予想）、蔚山（2日未明03:00〜06:00解除予想）、江原（東海・三陟と19:30追加地域）、慶北、全北、全南光州（解除地域を除く）、西海5島（白翎島・大青島）、鬱陵島・独島で継続。大雪注意報は済州山間・済州市中山間・西帰浦市中山間、鬱陵島・独島、忠南（泰安・舒川・保寧(島嶼を除く)・保寧島嶼）で継続。ソウル・仁川（甕津を除く）・京畿の寒波注意報は継続。',
        'status_b': '本日1月1日（金・元日）：105/109か所を確認 — 営業93・告知あり6・休み6（残り4か所は週次確認）。休み：DDP・ザ・現代ソウル・真珠屋・国立中央博物館・リーウム・MMCAソウル、白浅灘案内センター。Nソウルタワー展望台は本日から3月31日まで閉鎖（ケーブルカー06:00〜23:00）。開館：景福宮09:00〜17:00、徳寿宮09:00〜21:00、宗廟一般観覧09:00〜17:30、コーヒー韓薬房11:00〜20:00、通仁市場・弁当カフェ11:00〜16:00、コエックス水族館10:00〜20:00、ソウルスカイ10:30〜23:00、城山日出峰06:00〜18:00、万丈窟09:00〜17:00。城山日出祭は最終日：08:00トックク配布・06:10日の出登山中止（12月31日15:58 KST告知）。鍾路は07:00まで通行止め。天気：19:30の第01-34号（19:30発表・19:30以降発効、特報現況は20:00以降）で江原（束草・高城・襄陽の平地・山間、平昌・旌善・洪川・麟蹄・江陵の山間、江陵平地。解除予想2日午後15:00〜18:00）に強風注意報、忠南（舒川、保寧(島嶼を除く)）に大雪注意報を発表。18:00の第01-31号で済州山間・楸子島・西帰浦市南部・東部・中山間の強風注意報を解除（18:00）、忠南（保寧島嶼、18:00。泰安は18:50の第01-33号）に大雪注意報を発表、風浪注意報は済州道南東側外側遠海（18:00）・済州道南西側外側遠海・南海東部外側遠海（20:00）を変更。18:30の第01-32号で全南光州（霊岩・咸平・木浦・新安(黒山面を除く)・霊光(落月面を除く)・霊光落月面・海南北部・務安北部・南部）の大雪注意報を解除。17:00の第01-30号で釜山・慶南（昌原・統営・泗川・巨済・固城・南海）・全南光州（宝城・光陽・順天・長興・康津・高興北部）の強風注意報を解除（東海南部前海・東海中部前海・済州道南西側内側遠海・南海東部中間遠海は風浪注意報を変更、南海東部前海・南海西部前海は19:00風浪注意報を解除）。16:00の第01-29号で最後の強風警報の済州（済州市西部・東部・西帰浦市西部）を強風注意報に変更 — 全国に強風警報なし。忠南（牙山・礼山・泰安・唐津・瑞山・舒川・保寧・洪城）の強風注意報を解除。強風注意報：済州市西部・東部・西帰浦市西部（16:00から、2日夜解除）、済州市北部・済州市中山間（13:00から、2日夜解除）、全南光州南部海岸（13:00から、3日未明解除）、蔚山（02:00から、2日未明解除）、江原東海・三陟（06:00から、2日午後解除）と19:30の第01-34号で追加の束草・高城・襄陽の平地・山間、平昌・旌善・洪川・麟蹄・江陵の山間、江陵平地、慶北（英徳・浦項・英陽山間・奉化山間・蔚珍、慶州）、全北、全南光州、西海5島（白翎島・大青島、11:00から）、鬱陵島・独島。大雪注意報：鬱陵島・独島（14:00から、01-28で警報から変更）、忠南（保寧島嶼、18:00から。泰安は18:50から、第01-33号。舒川・保寧(島嶼を除く)は19:30から、第01-34号）、済州山間（12月31日17:00から）・済州市・西帰浦市中山間（03:30から）。大雪予備特報：忠南（唐津・瑞山・洪城西部）・全北（金堤・群山）今夜18:00〜24:00、2日未明（忠南・忠北・全北・大田・世宗）・2日午前（忠南・忠北・全北・大田・世宗、全北高敞・井邑・扶安、全南光州長城、全南光州咸平・霊光(落月面を除く)・務安北部・南部）。泰安は18:50（第01-33号）、舒川・保寧(島嶼を除く)は19:30（第01-34号）に大雪予備特報から外れました。寒波警報：江原山間部・奉化山間部。寒波注意報：ソウル・仁川（甕津を除く）・京畿・江原・忠南（天安・鶏龍）・忠北・慶北・世宗北部（釜山・大邱・済州・西海5島・慶南・慶北・全北の一部は01-23解除）。乾燥注意報：江原東海岸・慶北（英徳・浦項・蔚珍）。ソウルは晴れ、{time}時点−12℃、最高−6℃・最低−13℃、降水なし。 最新の気象庁発表：第01-22号（09:30）全南光州（新安・務安北部・務安南部）に大雪注意報を発表し光州西部・長城・長興の大雪注意報を解除、第01-23号（10:00）西海5島・江原の平地4か所（束草・高城・襄陽・江陵）・大邱・慶北・釜山・慶南の一部・全北（鎮安・長水）・全南光州・済州7地区の寒波注意報を解除し江原（襄陽山間）の寒波注意報を変更、第01-24号（10:10）全南光州（羅州東南部）の大雪注意報と巨文島・草島の寒波注意報を解除。第01-18号（07:30、風浪警報変更）と第01-19号（07:40、大雪注意報）は全南光州の通報。 12:00 KST更新 — 気象庁第01-25号（11:00）：鬱陵島・独島大雪警報（注意報から変更）、西海5島（白翎島・大青島）・群山於青島に強風注意報、慶北（英徳・浦項・蔚珍山間）に乾燥注意報、西海中部外側遠海の風浪注意報変更。第01-26号（12:00）：仁川・京畿（安山・始興・金浦・平沢・華城）・西海5島（延坪島・隅島）・忠北（永同）・全南光州（光州西部・東部・潭陽・長城・和順・羅州東南部・西北部・谷城北部・南部・求礼平地・山間）の強風注意報を解除、木浦・霊光落月面・海南北部に大雪注意報を発表、全北（扶安、位島面を除く）の大雪注意報を解除、西海中部前海（仁川・京畿北部前海・南部前海）の風浪注意報を13:00に解除、東海南部前海（慶北北部前海）・東海中部前海の風浪警報を14:00に変更。 13:00 KST更新 — 気象庁第01-27号（13:00、met:202701011300:27）：済州山間・西帰浦市中山間（解除予想1日21:00〜24:00）、済州市北部・済州市中山間（解除予想2日21:00〜24:00）、全南光州南部海岸（麗水、巨文島・草島、莞島麗瑞島、黒山島・紅島。解除予想3日未明03:00〜06:00）の強風警報を強風注意報に変更。慶北（英州）・慶南（河東南部、山清北部・南西部・南東部、陜川北西部・南部）の強風注意報、全北（高敞）・全南光州（羅州西北部）の大雪注意報を解除。15:00から西海南部北側内側遠海・南側内側遠海・南側外側遠海、南西海西部遠海、済州道前海（北部・東部・西部前海）の風浪注意報を変更（解除予想3日未明03:00〜06:00）。寒波注意報は第01-23号（10:00）で釜山・大邱・西海5島・済州7地区・慶南・慶北・全北の一部、第01-24号（10:10）で巨文島・草島が解除済み。全南の大雪予備特報は12:00で終了。 16:00 KST更新 — 気象庁第01-29号（16:00、met:202701011600:29）：最後の強風警報だった済州（済州市西部・東部・西帰浦市西部）を強風注意報に変更（解除予想2日21:00〜24:00）し、全国の強風警報は0に。忠南（牙山・礼山・泰安・唐津・瑞山・舒川・保寧(島嶼を除く)・保寧島嶼・洪城東部・西部）の強風注意報を解除。済州道南東側内側遠海の風浪警報を注意報に変更（解除予想3日午前09:00〜12:00）。第01-28号（14:00）は鬱陵島・独島の大雪警報を注意報に変更。大雪予備特報第01-3号（16:00）：忠南（泰安・唐津・瑞山・舒川・保寧・洪城西部）・全北（金堤・群山(玉島面を除く)）今夜18:00〜24:00、2日未明（忠南・忠北・全北・大田・世宗）・2日午前（全北高敞・井邑・扶安、全南光州長城）。 17:00 KST更新 — 気象庁第01-30号（17:00、met:202701011700:30）：17:00付で釜山（東部・中部・西部）、慶南（昌原・統営・泗川・巨済・固城・南海）、全南光州（宝城・光陽・順天・長興・康津・高興北部）の強風注意報を解除。風浪注意報は17:00付で東海南部前海（慶北北部前海）・東海中部前海を変更（解除予想3日21:00〜24:00）、19:00付で済州道南西側内側遠海（解除予想3日午前09:00〜12:00）・南海東部中間遠海（解除予想3日12:00〜15:00）を変更、南海東部前海（慶南西部南海前海・慶南中部南海前海・巨済市東部前海）・南海西部前海は解除。強風注意報は蔚山（02:00から、解除予想2日未明03:00〜06:00）、江原（東海・三陟）、慶北（英徳・浦項・英陽山間・奉化山間・蔚珍平地・山間、慶州）、全北、全南光州（解除地域を除く）、西海5島（白翎島・大青島）、鬱陵島・独島、済州全域（17:00時点。18:00の第01-31号で済州山間・西帰浦市中山間・西帰浦市南部・楸子島・西帰浦市東部を解除、残りは2日21:00〜24:00解除予想）で継続。 18:00 KST更新 — 気象庁第01-31号（18:00、met:202701011800:31）：18:00付で済州山間・楸子島・西帰浦市南部・西帰浦市東部・西帰浦市中山間の強風注意報を解除、忠南（保寧島嶼、18:00。泰安は18:50の第01-33号）に大雪注意報を発表。風浪注意報は18:00付で済州道南東側外側遠海を変更（解除予想3日午後15:00〜18:00）、20:00付で済州道南西側外側遠海（解除予想3日午前09:00〜12:00）・南海東部外側遠海（解除予想3日午後15:00〜18:00）を変更。第01-32号（18:30）は全南光州（霊岩・咸平・木浦・新安(黒山面を除く)・霊光(落月面を除く)・霊光落月面・海南北部・務安北部・南部）の大雪注意報を解除。第01-4号（18:40）の大雪予備特報は全南光州（咸平・霊光(落月面を除く)・務安北部・南部）を2日午前（06:00〜12:00）に追加。強風注意報は済州市西部・東部・西帰浦市西部と済州市北部・済州市中山間（2日夜21:00〜24:00解除予想）、蔚山（2日未明03:00〜06:00解除予想）、江原（東海・三陟）、慶北、全北、全南光州（解除地域を除く）、西海5島（白翎島・大青島）、鬱陵島・独島で継続。大雪注意報は済州山間・済州市中山間・西帰浦市中山間、鬱陵島・独島、忠南（保寧島嶼、泰安は18:50第01-33号）で継続。ソウル・仁川（甕津を除く）・京畿の寒波注意報は継続。 19:30 KST更新 — 気象庁第01-34号（19:30、met:202701011930:34。特報現況の発効は20:00以降）：江原（束草・高城・襄陽の平地・山間、平昌・旌善・洪川・麟蹄・江陵の山間、江陵平地。解除予想2日午後15:00〜18:00）に強風注意報、忠南（舒川、保寧(島嶼を除く)）に大雪注意報を発表。舒川・保寧(島嶼を除く)は大雪予備特報から外れました（泰安は18:50の第01-33号）。大雪予備特報は今夜18:00〜24:00が忠南（唐津・瑞山・洪城西部）・全北（金堤・群山(玉島面を除く)）、2日未明・午前が忠南・忠北・全北・大田・世宗、2日午前に加え全南光州（咸平・霊光(落月面を除く)・務安北部・南部）・全北（高敞・井邑・扶安(位島面を除く)）・全南光州（長城）。強風注意報は済州市西部・東部・西帰浦市西部と済州市北部・済州市中山間（2日夜21:00〜24:00解除予想）、蔚山（2日未明03:00〜06:00解除予想）、江原（東海・三陟と19:30追加地域）、慶北、全北、全南光州（解除地域を除く）、西海5島（白翎島・大青島）、鬱陵島・独島で継続。大雪注意報は済州山間・済州市中山間・西帰浦市中山間、鬱陵島・独島、忠南（泰安・舒川・保寧(島嶼を除く)・保寧島嶼）で継続。ソウル・仁川（甕津を除く）・京畿の寒波注意報は継続。',
        'status_rows': [['本日 1/1（金）',
                         '本日1/1（金・元日）：105/109確認 — 営業93・告知6・休み6（DDP・ザ・現代ソウル・真珠屋・国立中央博物館・リーウム・MMCAソウル）、週次4。白浅灘案内センター休み、Nソウルタワー展望台1/1〜3/31閉鎖。城山日出祭最終日：08:00トックク配布・06:10日の出登山中止。鍾路07:00まで通行止め。19:30第01-34号：江原（束草・高城・襄陽の平地・山間、平昌・旌善・洪川・麟蹄・江陵の山間、江陵平地。解除予想2日午後15:00〜18:00）に強風注意報、忠南（舒川、保寧(島嶼を除く)）に大雪注意報（19:30発効、特報現況は20:00以降）。18:00第01-31号：済州山間・楸子島・西帰浦市南部・東部・中山間の強風注意報を解除（18:00）、忠南（保寧島嶼）大雪注意報発表（18:00、泰安は18:50第01-33号）、風浪変更（済州道南東側外側18:00、済州道南西・南海東部外側20:00）。18:30第01-32号：全南光州大雪注意報解除。17:00第01-30号：釜山・慶南（昌原・統営・泗川・巨済・固城・南海）・全南光州（宝城・光陽・順天・長興・康津・高興北部）の強風注意報を解除（17:00）。16:00第01-29号：最後の強風警報（済州市西部・東部・西帰浦市西部）を強風注意報に変更（2日夜解除予想）— 全国に強風警報なし。忠南強風注意報を解除。13:00第01-27号：済州山間・済州市北部・中山間・西帰浦市中山間と麗水・巨文島・草島・莞島麗瑞島・黒山島・紅島の強風警報を強風注意報に変更。01-28 14:00 鬱陵島・独島大雪警報→注意報。03:30済州市・西帰浦市中山間大雪注意報（01-9）、済州山間大雪注意報（12-359）、鬱陵島・独島大雪注意報（14:00）、忠南（保寧島嶼、18:00、01-31。泰安は18:50第01-33号、舒川・保寧(島嶼を除く)は19:30第01-34号、全南光州は18:30第01-32号で解除）、釜山は17:00に強風注意報を解除（01-30）、蔚山は02:00から強風注意報（12-363）、寒波注意報はソウル・仁川（甕津を除く）・京畿・江原・忠北・慶北の一部（釜山・済州は01-23解除、12-355）。'],
                        ['明日 1/2（土）',
                         '休みゼロ・週末営業。晴れ−4/−10℃。済州：強風注意報（済州市西部・東部・西帰浦市西部は16:00に警報から変更、済州市北部・中山間も）は2日夜21:00〜24:00解除予想。済州山間・楸子島・西帰浦市南部・東部・中山間は本日18:00に解除（01-31）。蔚山の強風注意報は2日未明03:00〜06:00解除予想（釜山は本日17:00解除）。江原（東海・三陟と第01-34号で追加の束草・高城・襄陽の平地・山間、平昌・旌善・洪川・麟蹄・江陵の山間、江陵平地）と慶北の強風注意報は2日午後15:00〜18:00解除予想。'],
                        ['ソウル天気',
                         '本日のソウル：晴れ、{time}時点−12℃（体感−21℃）、北西の風20km/h、湿度52%。晴れ、最高−6℃・最低−13℃、降水0%。日の出07:46、日の入り17:24'],
                        ['1/1（金）〜1/7（木）',
                         '1/2（土）：休みゼロ。1/3（日）：日曜定休6か所（#1·10·39·49·53·102）。1/4（月）：#35·41·61·78＋通仁市場弁当カフェ（ソウル駅08:00・市庁14:00集会）。1/5（火）：#14·22·67。1/6（水）：#96·101。1/7（木）：休みゼロ。']],
        'go_h': '今日の営業時間と今週の予定',
        'go_lead': '1月1日（金・元日）：確認した105/109か所のうち6か所が休み、営業93・告知あり6・週次4 — 景福宮・徳寿宮・宗廟は開館、Nソウルタワー展望台は3月31日まで閉鎖。',
        'go': [['本日1月1日（金）',
                '元日に休みは6か所：DDP（#13）、ザ・現代ソウル（#17）、真珠屋（#53）、国立中央博物館（#66）、リーウム（#78）、MMCAソウル（#81）。白浅灘案内センター（#24、集落は開放）とNソウルタワー展望台（1月1日〜3月31日閉鎖、ケーブルカー本日06:00〜23:00）も休止。開館：景福宮09:00〜17:00（入場16:00まで）、徳寿宮09:00〜21:00、宗廟一般観覧09:00〜17:30（入場16:30まで）、コーヒー韓薬房11:00〜20:00、大成カルビ11:00〜21:00、通仁市場・弁当カフェ11:00〜16:00、オニオン安国09:00〜22:00、デルモンド06:00〜24:00、ソウルスカイ10:30〜23:00、コエックス水族館10:00〜20:00、万善ホフ12:00〜05:00。鍾路は除夜の鐘のあと07:00まで通行止め。ソウル交通公社：1月4日08:00ソウル駅（4号線）・14:00市庁（2号線）。'],
               ['首都圏・全国：特報現況のいま',
                '{time} KSTの気象庁特報現況（第01-31号、18:00発表、18:00以降発効 — 風浪変更20:00、18:30の第01-32号で全南光州大雪注意報解除）：全国に強風警報はありません。18:00の第01-31号で済州山間・楸子島・西帰浦市南部・東部・中山間の強風注意報を解除、忠南（保寧島嶼、18:00。泰安は18:50の第01-33号）に大雪注意報を発表、風浪注意報は済州道南東側外側遠海（18:00）・済州道南西側外側遠海・南海東部外側遠海（20:00）を変更。18:30の第01-32号は全南光州（霊岩・咸平・木浦・新安(黒山面を除く)・霊光(落月面を除く)・霊光落月面・海南北部・務安北部・南部）の大雪注意報を解除。強風注意報は済州市西部・東部・西帰浦市西部（12月31日22:00から、16:00に注意報へ変更、解除予想2日21:00〜24:00）、済州市北部・済州市中山間（13:00から、解除予想2日21:00〜24:00）、全南光州南部海岸（麗水・巨文島・草島・莞島麗瑞島・黒山島・紅島、13:00から、解除予想3日未明03:00〜06:00）、蔚山（02:00から、解除予想2日未明03:00〜06:00）、江原（東海・三陟、平地・山間、06:00から、解除予想2日午後15:00〜18:00）、慶北（英徳・浦項・英陽山間・奉化山間・蔚珍平地・山間、慶州、01:00から、解除予想2日午後）、全北（高敞・金堤・井邑・扶安(位島面を除く)・群山(玉島面を除く)・群山於青島、12月31日19:00から、解除予想1日夜）、全南光州（宝城・光陽・順天・長興・康津・霊岩・咸平・木浦・新安(黒山面を除く)・珍島・霊光(落月面を除く)・霊光落月面・高興南部・海南北部・南部・莞島(麗瑞島を除く)・務安北部・南部、解除予想1日夜）、西海5島（白翎島・大青島、11:00から、解除予想1日夜）、鬱陵島・独島（01:00から、解除予想3日夜）。大雪注意報は鬱陵島・独島（14:00から、01-28で警報から変更）、忠南（保寧島嶼、18:00から。泰安は18:50から、第01-33号）、済州山間（12月31日17:00から）・済州市中山間・西帰浦市中山間（03:30から）。（全南光州の大雪注意報は18:30の第01-32号で解除）大雪予備特報（第01-4号、18:40）は忠南（泰安・唐津・瑞山・舒川・保寧・洪城西部）・全北（金堤・群山(玉島面を除く)）今夜18:00〜24:00、2日未明（忠南・忠北・全北・大田・世宗）・2日午前（全北高敞・井邑・扶安、全南光州長城）。寒波警報は江原山間部（三陟・高城・洪川・楊口）・奉化山間部、寒波注意報はソウル・仁川（甕津を除く）・京畿・江原・忠南（天安・鶏龍）・忠北・慶北・世宗北部、乾燥注意報は江原東海岸・慶北（英徳・浦項・蔚珍）。13:00の第01-27号は済州山間・済州市北部・済州市中山間・西帰浦市中山間と全南光州南部海岸の強風警報を強風注意報に変更し、慶北（英州）・慶南（河東南部、山清北部・南西部・南東部、陜川北西部・南部）の強風注意報と全北（高敞）・全南光州（羅州西北部）の大雪注意報を解除しました。風浪注意報の変更は15:00に発効しました。16:00の第01-29号（met:202701011600:29）は最後の強風警報である済州（済州市西部・東部・西帰浦市西部）を強風注意報に変更 — 全国に強風警報なし —、忠南（牙山・礼山・泰安・唐津・瑞山・舒川・保寧(島嶼を除く)・保寧島嶼・洪城東部・西部）の強風注意報を解除し、済州道南東側内側遠海の風浪警報を注意報に変更（解除予想3日午前09:00〜12:00）。第01-28号（14:00）は鬱陵島・独島の大雪警報を注意報に変更。 最新の気象庁発表：第01-22号（09:30）全南光州（新安・務安北部・務安南部）に大雪注意報を発表し光州西部・長城・長興の大雪注意報を解除、第01-23号（10:00）西海5島・江原の平地4か所（束草・高城・襄陽・江陵）・大邱・慶北・釜山・慶南の一部・全北（鎮安・長水）・全南光州・済州7地区の寒波注意報を解除し江原（襄陽山間）の寒波注意報を変更、第01-24号（10:10）全南光州（羅州東南部）の大雪注意報と巨文島・草島の寒波注意報を解除。第01-18号（07:30、風浪警報変更）と第01-19号（07:40、大雪注意報）は全南光州の通報。 12:00 KST更新 — 気象庁第01-25号（11:00）：鬱陵島・独島大雪警報（注意報から変更）、西海5島（白翎島・大青島）・群山於青島に強風注意報、慶北（英徳・浦項・蔚珍山間）に乾燥注意報、西海中部外側遠海の風浪注意報変更。第01-26号（12:00）：仁川・京畿（安山・始興・金浦・平沢・華城）・西海5島（延坪島・隅島）・忠北（永同）・全南光州（光州西部・東部・潭陽・長城・和順・羅州東南部・西北部・谷城北部・南部・求礼平地・山間）の強風注意報を解除、木浦・霊光落月面・海南北部に大雪注意報を発表、全北（扶安、位島面を除く）の大雪注意報を解除、西海中部前海（仁川・京畿北部前海・南部前海）の風浪注意報を13:00に解除、東海南部前海（慶北北部前海）・東海中部前海の風浪警報を14:00に変更。 13:00 KST更新 — 気象庁第01-27号（13:00、met:202701011300:27）：済州山間・西帰浦市中山間（解除予想1日21:00〜24:00）、済州市北部・済州市中山間（解除予想2日21:00〜24:00）、全南光州南部海岸（麗水、巨文島・草島、莞島麗瑞島、黒山島・紅島。解除予想3日未明03:00〜06:00）の強風警報を強風注意報に変更。慶北（英州）・慶南（河東南部、山清北部・南西部・南東部、陜川北西部・南部）の強風注意報、全北（高敞）・全南光州（羅州西北部）の大雪注意報を解除。15:00から西海南部北側内側遠海・南側内側遠海・南側外側遠海、南西海西部遠海、済州道前海（北部・東部・西部前海）の風浪注意報を変更（解除予想3日未明03:00〜06:00）。寒波注意報は第01-23号（10:00）で釜山・大邱・西海5島・済州7地区・慶南・慶北・全北の一部、第01-24号（10:10）で巨文島・草島が解除済み。全南の大雪予備特報は12:00で終了。 16:00 KST更新 — 気象庁第01-29号（16:00、met:202701011600:29）：最後の強風警報だった済州（済州市西部・東部・西帰浦市西部）を強風注意報に変更（解除予想2日21:00〜24:00）し、全国の強風警報は0に。忠南（牙山・礼山・泰安・唐津・瑞山・舒川・保寧(島嶼を除く)・保寧島嶼・洪城東部・西部）の強風注意報を解除。済州道南東側内側遠海の風浪警報を注意報に変更（解除予想3日午前09:00〜12:00）。第01-28号（14:00）は鬱陵島・独島の大雪警報を注意報に変更。大雪予備特報第01-3号（16:00）：忠南（泰安・唐津・瑞山・舒川・保寧・洪城西部）・全北（金堤・群山(玉島面を除く)）今夜18:00〜24:00、2日未明（忠南・忠北・全北・大田・世宗）・2日午前（全北高敞・井邑・扶安、全南光州長城）。 17:00 KST更新 — 気象庁第01-30号（17:00、met:202701011700:30）：17:00付で釜山（東部・中部・西部）、慶南（昌原・統営・泗川・巨済・固城・南海）、全南光州（宝城・光陽・順天・長興・康津・高興北部）の強風注意報を解除。風浪注意報は17:00付で東海南部前海（慶北北部前海）・東海中部前海を変更（解除予想3日21:00〜24:00）、19:00付で済州道南西側内側遠海（解除予想3日午前09:00〜12:00）・南海東部中間遠海（解除予想3日12:00〜15:00）を変更、南海東部前海（慶南西部南海前海・慶南中部南海前海・巨済市東部前海）・南海西部前海は解除。強風注意報は蔚山（02:00から、解除予想2日未明03:00〜06:00）、江原（東海・三陟）、慶北（英徳・浦項・英陽山間・奉化山間・蔚珍平地・山間、慶州）、全北、全南光州（解除地域を除く）、西海5島（白翎島・大青島）、鬱陵島・独島、済州全域（17:00時点。18:00の第01-31号で済州山間・西帰浦市中山間・西帰浦市南部・楸子島・西帰浦市東部を解除、残りは2日21:00〜24:00解除予想）で継続。 18:00 KST更新 — 気象庁第01-31号（18:00、met:202701011800:31）：18:00付で済州山間・楸子島・西帰浦市南部・西帰浦市東部・西帰浦市中山間の強風注意報を解除、忠南（保寧島嶼、18:00。泰安は18:50の第01-33号）に大雪注意報を発表。風浪注意報は18:00付で済州道南東側外側遠海を変更（解除予想3日午後15:00〜18:00）、20:00付で済州道南西側外側遠海（解除予想3日午前09:00〜12:00）・南海東部外側遠海（解除予想3日午後15:00〜18:00）を変更。第01-32号（18:30）は全南光州（霊岩・咸平・木浦・新安(黒山面を除く)・霊光(落月面を除く)・霊光落月面・海南北部・務安北部・南部）の大雪注意報を解除。第01-4号（18:40）の大雪予備特報は全南光州（咸平・霊光(落月面を除く)・務安北部・南部）を2日午前（06:00〜12:00）に追加。強風注意報は済州市西部・東部・西帰浦市西部と済州市北部・済州市中山間（2日夜21:00〜24:00解除予想）、蔚山（2日未明03:00〜06:00解除予想）、江原（東海・三陟）、慶北、全北、全南光州（解除地域を除く）、西海5島（白翎島・大青島）、鬱陵島・独島で継続。大雪注意報は済州山間・済州市中山間・西帰浦市中山間、鬱陵島・独島、忠南（保寧島嶼、泰安は18:50第01-33号）で継続。ソウル・仁川（甕津を除く）・京畿の寒波注意報は継続。'],
               ['今週の予定',
                '1月2日（土）：休みゼロ。1月3日（日）：日曜定休6か所（#1·10·39·49·53·102）。1月4日（月）：城山日出峰・徳寿宮・リーウム・通仁市場弁当カフェが休み、ソウル駅08:00・市庁14:00集会。1月5日（火）：景福宮・宗廟・チャガルチ市場。1月6日（水）：万丈窟・チャメグクス。1月7日（木）：休みゼロ。'],
               ['宮殿の金曜日：元日の一般観覧',
                '宗廟は本日、公休日の一般観覧日で09:00〜17:30（入場16:30まで）、火曜定休。景福宮は本日09:00〜17:00（入場16:00まで）で火曜定休、徳寿宮は本日09:00〜21:00（入場20:00まで）で月曜定休。'],
               ['本日のソウル',
                '元日の営業時間：コーヒー韓薬房11:00〜20:00、Nソウルタワーケーブルカー06:00〜23:00（展望台は3月31日まで休止）、ソウルスカイ10:30〜23:00、コエックス水族館10:00〜20:00（入場19:00まで）、通仁市場07:00〜21:00（弁当カフェ11:00〜16:00）、光化門マーケット17:30〜22:00、ソウルライト光化門18:00〜23:00（1月10日まで、メディアファサードは1月3日まで）、清渓川ランタン18:00〜23:00、ソウル広場スケートリンク10:00〜21:30（2月9日まで、1,000ウォン）。'],
               ['本日の釜山・済州 済州バス情報システムの告知第716号（06:00）：1100道路の交通規制により、漢拏雪花バス1100・1100-1は解除まで運休、240番は平和路へ迂回運行。',
                'チャガルチ市場は営業（次の休みは1月5日）。太宗台05:00〜24:00、周回バス運行（木〜日）。済州：城山日出峰06:00〜18:00（入場券販売17:00まで、第1月曜の1月4日休）——第34回城山日出祭は本日最終日：08:00トックク配布中止、06:10日の出登山中止（12月31日15:58 KST告知、05:00〜06:00登山券配布なし）。万丈窟09:00〜17:00（第1水曜の1月6日休）、チャメグクス09:00〜18:00、デルモンド06:00〜24:00。済州の天気：03:30から済州市中山間・西帰浦市中山間大雪注意報（01-9）、12月31日17:00から済州山間大雪注意報（12-359）。16:00の第01-29号で最後の強風警報が強風注意報に変更 — 全国に強風警報なし。18:00の第01-31号で済州山間・西帰浦市中山間・西帰浦市南部・楸子島・西帰浦市東部の強風注意報を解除 — 強風注意報は済州市西部・東部・北部・中山間、西帰浦市西部（2日21:00〜24:00解除予想）。済州空港20:00（METAR RKPC 011100Z）：弱い雪、3℃、風310°18kt（瞬間31kt、280°〜360°）、視程10km以上、滑走路07・25ウィンドシアー。航空気象庁の空港特報が3件発効中（20:27 KST再確認、1日21:00まで）：ウィンドシアー（離陸方向）12月31日22:02〜、ウィンドシアー（着陸方向）12月31日22:02〜、強風12月31日21:00〜。KACボード20:20 KST：83便が欠航 — 国内79便（出発37・到着42、コードシェア重複除く）・国際4便（春秋航空9C・イースター航空ZE）、ほかに16便が遅延表示（国内14・国際2）— 出発前に航空会社へ確認を。 済州バス情報システムの告知第716号（06:00）：1100道路の交通規制により、漢拏雪花バス1100・1100-1は解除まで運休、240番は平和路へ迂回運行。'],
               ['確認先',
                '宮殿の規定（royal.khs.go.kr）、カカオプレイスパネル、済州休業台帳、気象庁特報（weather.go.kr）、空港気象（amo.go.kr）、済州空港の運航（airport.co.kr/jeju）— '
                '各項目にページ下部の出典リンクがあります。']],
        'wx_h': '本日のソウル：晴れ、−6/−13℃、降水0%',
        'wx_b': '{time}時点は晴れ、−12℃（体感−21℃）、北西の風20km/h、湿度52%。本日1月1日は晴れ、最高−6℃・最低−13℃、降水なし。土曜は大体晴れ−4/−10℃（0%）、日曜は雪時々−2/−12℃（33%）、月曜は晴れ時々くもり0/−5℃（36%）、火曜は雪−2/−9℃（32%）、水曜は雪−2/−9℃（38%）、木曜は晴れ−3/−11℃。日の出07:46、日の入り17:24。',
        'act': [['ソウル・仁川・京畿の天気',
                 '{time} KSTの気象庁特報現況（第01-31号、18:00発表、18:00以降発効 — 風浪変更20:00、18:30の第01-32号で全南光州大雪注意報解除）：全国に強風警報はありません。18:00の第01-31号で済州山間・楸子島・西帰浦市南部・東部・中山間の強風注意報を解除、忠南（保寧島嶼、18:00。泰安は18:50の第01-33号）に大雪注意報を発表、風浪注意報は済州道南東側外側遠海（18:00）・済州道南西側外側遠海・南海東部外側遠海（20:00）を変更。18:30の第01-32号は全南光州（霊岩・咸平・木浦・新安(黒山面を除く)・霊光(落月面を除く)・霊光落月面・海南北部・務安北部・南部）の大雪注意報を解除。強風注意報は済州市西部・東部・西帰浦市西部（12月31日22:00から、16:00に注意報へ変更、解除予想2日21:00〜24:00）、済州市北部・済州市中山間（13:00から、解除予想2日21:00〜24:00）、全南光州南部海岸（麗水・巨文島・草島・莞島麗瑞島・黒山島・紅島、13:00から、解除予想3日未明03:00〜06:00）、蔚山（02:00から、解除予想2日未明03:00〜06:00）、江原（東海・三陟、平地・山間、06:00から、解除予想2日午後15:00〜18:00）、慶北（英徳・浦項・英陽山間・奉化山間・蔚珍平地・山間、慶州、01:00から、解除予想2日午後）、全北（高敞・金堤・井邑・扶安(位島面を除く)・群山(玉島面を除く)・群山於青島、12月31日19:00から、解除予想1日夜）、全南光州（宝城・光陽・順天・長興・康津・霊岩・咸平・木浦・新安(黒山面を除く)・珍島・霊光(落月面を除く)・霊光落月面・高興南部・海南北部・南部・莞島(麗瑞島を除く)・務安北部・南部、解除予想1日夜）、西海5島（白翎島・大青島、11:00から、解除予想1日夜）、鬱陵島・独島（01:00から、解除予想3日夜）。大雪注意報は鬱陵島・独島（14:00から、01-28で警報から変更）、忠南（保寧島嶼、18:00から。泰安は18:50から、第01-33号）、済州山間（12月31日17:00から）・済州市中山間・西帰浦市中山間（03:30から）。（全南光州の大雪注意報は18:30の第01-32号で解除）大雪予備特報（第01-4号、18:40）は忠南（泰安・唐津・瑞山・舒川・保寧・洪城西部）・全北（金堤・群山(玉島面を除く)）今夜18:00〜24:00、2日未明（忠南・忠北・全北・大田・世宗）・2日午前（全北高敞・井邑・扶安、全南光州長城）。寒波警報は江原山間部（三陟・高城・洪川・楊口）・奉化山間部、寒波注意報はソウル・仁川（甕津を除く）・京畿・江原・忠南（天安・鶏龍）・忠北・慶北・世宗北部、乾燥注意報は江原東海岸・慶北（英徳・浦項・蔚珍）。13:00の第01-27号は済州山間・済州市北部・済州市中山間・西帰浦市中山間と全南光州南部海岸の強風警報を強風注意報に変更し、慶北（英州）・慶南（河東南部、山清北部・南西部・南東部、陜川北西部・南部）の強風注意報と全北（高敞）・全南光州（羅州西北部）の大雪注意報を解除しました。風浪注意報の変更は15:00に発効しました。16:00の第01-29号（met:202701011600:29）は最後の強風警報である済州（済州市西部・東部・西帰浦市西部）を強風注意報に変更 — 全国に強風警報なし —、忠南（牙山・礼山・泰安・唐津・瑞山・舒川・保寧(島嶼を除く)・保寧島嶼・洪城東部・西部）の強風注意報を解除し、済州道南東側内側遠海の風浪警報を注意報に変更（解除予想3日午前09:00〜12:00）。第01-28号（14:00）は鬱陵島・独島の大雪警報を注意報に変更。 最新の気象庁発表：第01-22号（09:30）全南光州（新安・務安北部・務安南部）に大雪注意報を発表し光州西部・長城・長興の大雪注意報を解除、第01-23号（10:00）西海5島・江原の平地4か所（束草・高城・襄陽・江陵）・大邱・慶北・釜山・慶南の一部・全北（鎮安・長水）・全南光州・済州7地区の寒波注意報を解除し江原（襄陽山間）の寒波注意報を変更、第01-24号（10:10）全南光州（羅州東南部）の大雪注意報と巨文島・草島の寒波注意報を解除。第01-18号（07:30、風浪警報変更）と第01-19号（07:40、大雪注意報）は全南光州の通報。 12:00 KST更新 — 気象庁第01-25号（11:00）：鬱陵島・独島大雪警報（注意報から変更）、西海5島（白翎島・大青島）・群山於青島に強風注意報、慶北（英徳・浦項・蔚珍山間）に乾燥注意報、西海中部外側遠海の風浪注意報変更。第01-26号（12:00）：仁川・京畿（安山・始興・金浦・平沢・華城）・西海5島（延坪島・隅島）・忠北（永同）・全南光州（光州西部・東部・潭陽・長城・和順・羅州東南部・西北部・谷城北部・南部・求礼平地・山間）の強風注意報を解除、木浦・霊光落月面・海南北部に大雪注意報を発表、全北（扶安、位島面を除く）の大雪注意報を解除、西海中部前海（仁川・京畿北部前海・南部前海）の風浪注意報を13:00に解除、東海南部前海（慶北北部前海）・東海中部前海の風浪警報を14:00に変更。 13:00 KST更新 — 気象庁第01-27号（13:00、met:202701011300:27）：済州山間・西帰浦市中山間（解除予想1日21:00〜24:00）、済州市北部・済州市中山間（解除予想2日21:00〜24:00）、全南光州南部海岸（麗水、巨文島・草島、莞島麗瑞島、黒山島・紅島。解除予想3日未明03:00〜06:00）の強風警報を強風注意報に変更。慶北（英州）・慶南（河東南部、山清北部・南西部・南東部、陜川北西部・南部）の強風注意報、全北（高敞）・全南光州（羅州西北部）の大雪注意報を解除。15:00から西海南部北側内側遠海・南側内側遠海・南側外側遠海、南西海西部遠海、済州道前海（北部・東部・西部前海）の風浪注意報を変更（解除予想3日未明03:00〜06:00）。寒波注意報は第01-23号（10:00）で釜山・大邱・西海5島・済州7地区・慶南・慶北・全北の一部、第01-24号（10:10）で巨文島・草島が解除済み。全南の大雪予備特報は12:00で終了。 16:00 KST更新 — 気象庁第01-29号（16:00、met:202701011600:29）：最後の強風警報だった済州（済州市西部・東部・西帰浦市西部）を強風注意報に変更（解除予想2日21:00〜24:00）し、全国の強風警報は0に。忠南（牙山・礼山・泰安・唐津・瑞山・舒川・保寧(島嶼を除く)・保寧島嶼・洪城東部・西部）の強風注意報を解除。済州道南東側内側遠海の風浪警報を注意報に変更（解除予想3日午前09:00〜12:00）。第01-28号（14:00）は鬱陵島・独島の大雪警報を注意報に変更。大雪予備特報第01-3号（16:00）：忠南（泰安・唐津・瑞山・舒川・保寧・洪城西部）・全北（金堤・群山(玉島面を除く)）今夜18:00〜24:00、2日未明（忠南・忠北・全北・大田・世宗）・2日午前（全北高敞・井邑・扶安、全南光州長城）。 17:00 KST更新 — 気象庁第01-30号（17:00、met:202701011700:30）：17:00付で釜山（東部・中部・西部）、慶南（昌原・統営・泗川・巨済・固城・南海）、全南光州（宝城・光陽・順天・長興・康津・高興北部）の強風注意報を解除。風浪注意報は17:00付で東海南部前海（慶北北部前海）・東海中部前海を変更（解除予想3日21:00〜24:00）、19:00付で済州道南西側内側遠海（解除予想3日午前09:00〜12:00）・南海東部中間遠海（解除予想3日12:00〜15:00）を変更、南海東部前海（慶南西部南海前海・慶南中部南海前海・巨済市東部前海）・南海西部前海は解除。強風注意報は蔚山（02:00から、解除予想2日未明03:00〜06:00）、江原（東海・三陟）、慶北（英徳・浦項・英陽山間・奉化山間・蔚珍平地・山間、慶州）、全北、全南光州（解除地域を除く）、西海5島（白翎島・大青島）、鬱陵島・独島、済州全域（17:00時点。18:00の第01-31号で済州山間・西帰浦市中山間・西帰浦市南部・楸子島・西帰浦市東部を解除、残りは2日21:00〜24:00解除予想）で継続。 18:00 KST更新 — 気象庁第01-31号（18:00、met:202701011800:31）：18:00付で済州山間・楸子島・西帰浦市南部・西帰浦市東部・西帰浦市中山間の強風注意報を解除、忠南（保寧島嶼、18:00。泰安は18:50の第01-33号）に大雪注意報を発表。風浪注意報は18:00付で済州道南東側外側遠海を変更（解除予想3日午後15:00〜18:00）、20:00付で済州道南西側外側遠海（解除予想3日午前09:00〜12:00）・南海東部外側遠海（解除予想3日午後15:00〜18:00）を変更。第01-32号（18:30）は全南光州（霊岩・咸平・木浦・新安(黒山面を除く)・霊光(落月面を除く)・霊光落月面・海南北部・務安北部・南部）の大雪注意報を解除。第01-4号（18:40）の大雪予備特報は全南光州（咸平・霊光(落月面を除く)・務安北部・南部）を2日午前（06:00〜12:00）に追加。強風注意報は済州市西部・東部・西帰浦市西部と済州市北部・済州市中山間（2日夜21:00〜24:00解除予想）、蔚山（2日未明03:00〜06:00解除予想）、江原（東海・三陟）、慶北、全北、全南光州（解除地域を除く）、西海5島（白翎島・大青島）、鬱陵島・独島で継続。大雪注意報は済州山間・済州市中山間・西帰浦市中山間、鬱陵島・独島、忠南（保寧島嶼、泰安は18:50第01-33号）で継続。ソウル・仁川（甕津を除く）・京畿の寒波注意報は継続。'],
                ['本日のソウル',
                 '元日：休み6か所 — '
                 'DDP・ザ・現代ソウル・真珠屋・国立中央博物館・リーウム・MMCAソウル、白浅灘案内センター休み、Nソウルタワー展望台1/1〜3/31閉鎖（ケーブルカー06:00〜23:00）。開館：景福宮09:00〜17:00（入場16:00まで）、徳寿宮09:00〜21:00、宗廟一般観覧09:00〜17:30、コーヒー韓薬房11:00〜20:00、通仁市場11:00〜16:00、コエックス水族館10:00〜20:00、ソウルスカイ10:30〜23:00。鍾路07:00まで通行止め。'],
                ['今夜と明日（土）',
                 '今夜：ソウルライト光化門18:00〜23:00、ソウル広場スケートリンク21:30まで、光化門マーケット17:30〜22:00。明日1月2日（土）：休みゼロ、晴れ−4/−10℃。済州：強風注意報（済州市西部・東部・西帰浦市西部は16:00に警報から変更、済州市北部・中山間も）は2日夜21:00〜24:00解除予想。済州山間・楸子島・西帰浦市南部・東部・中山間は本日18:00に解除（01-31）。蔚山の強風注意報は2日未明03:00〜06:00解除予想（釜山は本日17:00解除）。江原（東海・三陟と第01-34号で追加の地域）と慶北の強風注意報は2日午後15:00〜18:00解除予想。'],
                ['済州・釜山 済州バス情報システムの告知第716号（06:00）：1100道路の交通規制により、漢拏雪花バス1100・1100-1は解除まで運休、240番は平和路へ迂回運行。',
                 '済州：03:30から済州市・西帰浦市中山間大雪注意報（01-9）、済州山間大雪注意報（12-359）。16:00の第01-29号で最後の強風警報が強風注意報に変更 — 全国に強風警報なし。18:00の第01-31号で済州山間・西帰浦市中山間・西帰浦市南部・楸子島・西帰浦市東部の強風注意報を解除 — 強風注意報は済州市西部・東部・北部・中山間、西帰浦市西部（2日21:00〜24:00解除予想）。済州空港20:00：弱い雪3℃、310°18kt（瞬間31kt、280°〜360°）、視程10km以上、滑走路07・25ウィンドシアー（METAR RKPC 011100Z）、航空気象庁の空港特報3件が発効中（1日21:00まで：ウィンドシアー離陸方向・着陸方向は12月31日22:02から、強風は12月31日21:00から）。KACボード20:20 KST：83便欠航（国内79・国際4、春秋航空9C・イースター航空ZE）、16便遅延（国内14・国際2）。仁川20:00：080°3kt、視程10km以上、FEW 4,500ft、−7℃（METAR RKSI 011100Z）、航空気象庁の空港特報は発効していません。金海20:00：310°7kt、CAVOK、−2℃（METAR RKPK 011100Z）、空港特報なし。釜山：17:00に強風注意報を解除（01-30）、太宗台周回バス運行、チャガルチ市場営業。 済州バス情報システムの告知第716号（06:00）：1100道路の交通規制により、漢拏雪花バス1100・1100-1は解除まで運休、240番は平和路へ迂回運行。']],
        'faq': [['チャメグクスは今日開いていますか？',
                 'はい。済州のチャメグクス（#101）は本日1月1日（金）09:00〜18:00（休憩14:30〜16:10、ラストオーダー17:50）営業。次の休みは1月6日（水）です。'],
                ['今日休みの場所はありますか？',
                 'はい。本日確認した105/109か所のうち6か所が元日で休みです：DDP（#13）、ザ・現代ソウル（#17）、真珠屋（#53）、国立中央博物館（#66）、リーウム（#78）、MMCAソウル（#81）。白浅灘案内センター（#24）は休みで集落は開放、Nソウルタワー展望台は1月1日〜3月31日閉鎖（ケーブルカー06:00〜23:00）。残り93か所は営業（うち6か所は告知あり）。元日開館：景福宮09:00〜17:00、徳寿宮09:00〜21:00、宗廟一般観覧09:00〜17:30。'],
                ['城山日出祭の花火は何時ですか？',
                 '今日の花火はありません。第34回城山日出祭の新年の花火は12月31日18:00（前夜、開会式の直後）に変更されました。本日1月1日は最終日で、08:00の希望トックク配布と06:10の日の出登山は中止（12月31日15:58 '
                 'KSTの祭り告知、05:00〜06:00の登山券配布もなし）。ほかのプログラムは無料です。'],
                ['仁川空港は今日混んでいますか？',
                 '仁川空港の公式出発混雑予報はairport.krで毎日17:00更新。同日朝の実測なしに人数は書きません。リアルタイムの出発・到着ボードはairport.kr（仁川）とairport.co.kr（金海）。'],
                ['今日の気象特報はありますか？',
                 '今日は1月1日（金）です。現在発効中（気象庁特報現況 — 第01-34号、19:30 KST発表、19:30以降発効（特報現況は20:00以降） — 江原に強風注意報、忠南（舒川・保寧(島嶼を除く)）に大雪注意報を発表）：全国に強風警報はありません — 最後の済州（済州市西部・東部・西帰浦市西部、解除予想2日21:00〜24:00）が強風注意報に変更。強風注意報：済州市西部・東部・西帰浦市西部（16:00から）、済州市北部・済州市中山間（解除予想2日21:00〜24:00）、全南光州南部海岸（麗水、巨文島・草島、莞島麗瑞島、黒山島・紅島。13:00から、解除予想3日未明03:00〜06:00）、蔚山（02:00から、解除予想2日未明03:00〜06:00）、江原（東海・三陟と第01-34号で追加の束草・高城・襄陽の平地・山間、平昌・旌善・洪川・麟蹄・江陵の山間、江陵平地、解除予想2日午後）、慶北（英徳・浦項・英陽山間・奉化山間・蔚珍、慶州）、全北、全南光州、西海5島（白翎島・大青島）・群山於青島（11:00から、解除予想1日夜）、鬱陵島・独島。（済州山間・西帰浦市中山間・西帰浦市南部・楸子島・西帰浦市東部は18:00の第01-31号で解除）大雪注意報：鬱陵島・独島（14:00から、01-28で警報から変更）、忠南（保寧島嶼、18:00から、第01-31号。泰安は18:50から、第01-33号。舒川・保寧(島嶼を除く)は19:30から、第01-34号）、済州山間・済州市中山間・西帰浦市中山間（第01-9号03:30から、第12-359号12月31日17:00から）。（全南光州の大雪注意報は18:30の第01-32号で解除）大雪予備特報（第01-3号・第01-4号）：忠南（唐津・瑞山・洪城西部）・全北（金堤・群山）今夜18:00〜24:00、2日未明（忠南・忠北・全北・大田・世宗）・2日午前（忠南・忠北・全北・大田・世宗、全北高敞・井邑・扶安、全南光州長城、全南光州咸平・霊光(落月面を除く)・務安北部・南部）。泰安は18:50（第01-33号）、舒川・保寧(島嶼を除く)は19:30（第01-34号）に大雪予備特報から外れました。寒波警報：江原山間部（三陟・高城・洪川・楊口）、慶北奉化山間部。寒波注意報：ソウル・仁川（甕津を除く）・京畿、江原（太白・寧越・横城・原州・鉄原・華川・春川、東海・束草・襄陽山間、平昌、江陵山間、旌善、洪川平地、楊口平地、麟蹄）、忠南（天安・鶏龍）、忠北、慶北（尚州・聞慶・醴泉・英州・義城・青松・安東・英陽・奉化平地・蔚珍山間）、世宗北部。乾燥注意報：江原東海岸（東海・三陟・束草・高城・襄陽・江陵）、慶北（英徳・浦項・蔚珍）。18:00の第01-31号で変更・解除：済州山間・楸子島・西帰浦市南部・東部・中山間の強風注意報を解除（18:00）、忠南（保寧島嶼、18:00。泰安は18:50の第01-33号）に大雪注意報を発表、風浪注意報は済州道南東側外側遠海（18:00）・済州道南西側外側遠海・南海東部外側遠海（20:00）を変更。18:30の第01-32号で全南光州の大雪注意報を解除、18:50の第01-33号で忠南（泰安）に大雪注意報を発表。17:00の第01-30号で変更・解除：釜山・慶南（昌原・統営・泗川・巨済・固城・南海）・全南光州（宝城・光陽・順天・長興・康津・高興北部）の強風注意報を解除（17:00）、東海南部前海（慶北北部前海）・東海中部前海の風浪注意報を変更（17:00、解除予想3日21:00〜24:00）、済州道南西側内側遠海の風浪注意報を変更（19:00、解除予想3日午前09:00〜12:00）、南海東部中間遠海の風浪注意報を変更（19:00、解除予想3日12:00〜15:00）、南海東部前海（慶南西部南海前海・慶南中部南海前海・巨済市東部前海）・南海西部前海の風浪注意報を解除（19:00）。16:00の第01-29号で変更・解除：最後の強風警報の済州（済州市西部・東部・西帰浦市西部）を強風注意報に変更、忠南（牙山・礼山・泰安・唐津・瑞山・舒川・保寧(島嶼を除く)・保寧島嶼・洪城東部・西部）の強風注意報を解除、済州道南東側内側遠海の風浪警報を注意報に変更。第01-28号（14:00）で鬱陵島・独島の大雪警報を注意報に変更。13:00の第01-27号で変更・解除：済州山間・済州市北部・済州市中山間・西帰浦市中山間と全南光州南部海岸（麗水・巨文島・草島・莞島麗瑞島・黒山島・紅島）の強風警報を強風注意報に変更、慶北（英州）・慶南（河東南部、山清北部・南西部・南東部、陜川北西部・南部）の強風注意報を解除、全北（高敞）・全南光州（羅州西北部）の大雪注意報を解除。これより前：第01-26号（12:00）は仁川・京畿5市・延坪島・隅島・忠北永同・全南光州各郡の強風注意報を解除し、木浦・霊光落月面・海南北部に大雪注意報を発表、全北（扶安、位島面を除く）の大雪注意報を解除。寒波注意報は第01-23号（10:00）で釜山・大邱・西海5島・済州7地区・慶南・慶北・全北の一部が解除済みで、これらは現在寒波注意報の対象外です。']],
        'city': [['What to wear',
                  '{time}時点−12℃（体感−21℃）、北西の風20km/h、晴れ：厚手の冬コート、手袋、マフラー、凍結用の滑り止め靴を。本日は晴れ、最高−6℃・最低−13℃、降水0%。土曜は大体晴れ−4/−10℃。']],
        'src': [['Apple Weather',
                 ['{src_short}, {time}',
                  'Apple Weather',
                  'https://developer.apple.com/weatherkit/data-source-attribution/',
                  'ソウルの本日（1月1日）予報：晴れ、最高−6℃・最低−13℃、降水確率0%。{time}時点−12℃（体感−21℃）、北西の風20km/h。土曜は大体晴れ−4/−10℃']]]},
 'tw': {'for': '2027-01-01',
        'calm': False,
        'title': '1/1(五)元旦：6處休息・105/109已核對，濟州大雪強風',
        'desc': '元旦1月1日（五）：核對的105/109處有6處休息（DDP、現代首爾、真珠屋、國立中央博物館、Leeum、MMCA首爾），93處營業、6處有公告。濟州中山間大雪注意報03:30。',
        'h1': '首爾，{cjk_day}：元旦 — 6處休息，105/109已核對',
        'badge': '今日 — 元旦 · 105/109已核對：休息6·營業93·公告6·每週4 · 19:30第01-34號（19:30發布·19:30後生效，特報現況20:00起）：江原（束草·高城·襄陽平地·山區，平昌·旌善·洪川·麟蹄·江陵山區，江陵平地；預計2日午後15〜18時解除）發布強風注意報、忠南（舒川、保寧(除島嶼)，19:30發布）發布大雪注意報 · 大雪注意報：忠南（舒川·保寧(除島嶼)·泰安18:50·保寧島嶼18:00）·濟州（03:30·12-359）·鬱陵島·獨島 · 強風注意報：濟州市西部·北部·東部·中山間、西歸浦市西部（預計2日夜21:00〜24:00解除）、蔚山、江原（東海·三陟＋19:30新增）、慶北、全北、全南光州、西海5島、鬱陵島·獨島（16:00起全國無強風警報） · 寒流注意報：首爾·仁川（除甕津）·京畿·江原·忠南·忠北·慶北部分（釜山·濟州於01-23解除）',
        'sub': '2027年1月1日（五·元旦），{time} KST 核對。今天核對105/109處：營業93、有公告6、休息6（其餘4處每週核對）。今天休息：DDP（#13）、現代首爾（#17）、真珠屋（#53）、國立中央博物館（#66）、Leeum（#78）、MMCA首爾（#81）；白淺灘案內中心（#24）休息但村落開放；N首爾塔展望台今起休館至3月31日（纜車06:00〜23:00運行）；光化門Lounge休館。今天開放：景福宮09:00〜17:00（入場16:00止）、德壽宮09:00〜21:00、宗廟公休日一般參觀09:00〜17:30（入場16:30止）、Coffee Hanyakbang 11:00〜20:00、大成排骨11:00〜21:00、通仁市場（便當咖啡11:00〜16:00）、Onion安國09:00〜22:00、Del Mondo 06:00〜24:00、首爾Sky 10:30〜23:00、COEX水族館10:00〜20:00、城山日出峰06:00〜18:00（售票至17:00）、萬丈窟09:00〜17:00、姊妹麵條09:00〜18:00（最後點餐17:50）。城山日出峰的第34屆城山日出祭今天最後一天：08:00希望年糕湯分享與06:10迎日出登山取消（登山取消公告為12月31日15:58 KST，05:00〜06:00登山券領取亦不舉行），其餘免費。昨晚普信閣跨年鐘（23:15〜00:25）的鍾路封閉持續到今天07:00。首爾交通公社公告1月4日08:00首爾站（4號線）、14:00市廳（2號線）集會；昨晚惠化站公告已過。天氣（{time} KST 氣象廳特報現況，第01-34號·19:30發布·19:30後生效（特報現況20:00起） — 江原發布強風注意報、忠南（舒川、保寧(除島嶼)）發布大雪注意報）：19:30第01-34號（19:30發布·19:30後生效，特報現況20:00起）對江原（束草·高城·襄陽平地·山區，平昌·旌善·洪川·麟蹄·江陵山區，江陵平地。預計2日午後15:00〜18:00解除）發布強風注意報、忠南（舒川、保寧(除島嶼)）發布大雪注意報。18:00第01-31號解除濟州山區·楸子島·西歸浦市南部·東部·中山間強風注意報（18:00），忠南（保寧島嶼，18:00；泰安於18:50第01-33號）發布大雪注意報，風浪注意報於濟州島東南側外側遠海（18:00）·濟州島南西側外側遠海·南海東部外側遠海（20:00）變更。18:30第01-32號解除全南光州（靈岩·咸平·木浦·新安(除黑山面)·靈光(除落月面)·靈光落月面·海南北部·務安北部·南部）大雪注意報。17:00第01-30號解除釜山（東部·中部·西部）·慶南（昌原·統營·泗川·巨濟·固城·南海）·全南光州（寶城·光陽·順天·長興·康津·高興北部）強風注意報（另變更風浪注意報）。16:00第01-29號將最後的強風警報濟州市西部·東部·西歸浦市西部（12月31日22:00起，預計2日21:00〜24:00解除，第12-362號）改為強風注意報，全國已無強風警報。16:00第01-29號解除忠南（牙山·禮山·泰安·唐津·瑞山·舒川·保寧(除島嶼)·保寧島嶼·洪城東部·西部）強風注意報，並將濟州島東南側內側遠海風浪警報改為風浪注意報（預計3日上午09:00〜12:00解除）。13:00第01-27號已將濟州山區·濟州市北部·濟州市中山間·西歸浦市中山間與全南光州南部海岸（麗水、巨文島·草島、莞島麗瑞島、黑山島·紅島）強風警報改為強風注意報。強風注意報生效中：濟州市西部·東部·西歸浦市西部（16:00起，預計2日21:00〜24:00解除，第12-362號）、濟州市北部·濟州市中山間（13:00起，預計2日21:00〜24:00解除） — 濟州山區·西歸浦市中山間·西歸浦市南部·楸子島·西歸浦市東部已於18:00第01-31號解除 — 全南光州南部海岸（13:00起，預計3日清晨03:00〜06:00解除）、蔚山（02:00起，預計2日清晨03:00〜06:00解除，第12-363號）、江原（東海·三陟，平地·山區，06:00起，預計2日午後15:00〜18:00解除，第01-15號；19:30第01-34號新增束草·高城·襄陽平地·山區，平昌·旌善·洪川·麟蹄·江陵山區，江陵平地）、慶北（英德·浦項·英陽山區·奉化山區·蔚珍平地·山區、慶州，01:00起，預計2日午後解除）、全北（高敞·金堤·井邑·扶安(除位島面)·群山(除玉島面)·群山於青島，12月31日19:00起，預計1日夜解除）、全南光州（寶城·光陽·順天·長興·康津·靈岩·咸平·木浦·新安(除黑山面)·珍島·靈光(除落月面)·靈光落月面·高興南部·海南北部·南部·莞島(除麗瑞島)·務安北部·南部，預計1日夜解除）、西海5島（白翎島·大青島，11:00起，預計1日夜解除）、鬱陵島·獨島（01:00起，預計3日夜解除）。13:00第01-27號解除慶北（英州）·慶南（河東南部、山清北部·西南部·東南部、陜川西北部·南部）強風注意報。大雪注意報為鬱陵島·獨島（14:00起，第01-28號由警報改為注意報）、忠南（保寧島嶼，18:00起，第01-31號；泰安18:50起，第01-33號；舒川·保寧(除島嶼)於19:30第01-34號）、濟州山區（12月31日17:00起，第12-359號）·濟州市中山間·西歸浦市中山間（03:30起，第01-9號）。18:30第01-32號解除全南光州（木浦·靈光落月面·海南北部12:00起、新安(除黑山面)·務安北部·南部09:30起、靈岩09:00起、咸平·靈光(除落月面)05:10起）大雪注意報。13:00第01-27號解除全北（高敞）·全南光州（羅州西北部）大雪注意報。大雪預備特報（第01-3號·第01-4號）為忠南（唐津·瑞山·洪城西部）·全北（金堤·群山(除玉島面)）今夜18:00〜24:00，2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（忠南·忠北·全北·大田·世宗、全北高敞·井邑·扶安、全南光州長城、全南光州咸平·靈光(除落月面)·務安北部·南部）。泰安於18:50（第01-33號）、舒川·保寧(除島嶼)於19:30（第01-34號）移出大雪預備特報。寒流警報為江原山區（三陟·高城·洪川·楊口）·奉化山區；寒流注意報為首爾·仁川（除甕津）·京畿·江原（太白·寧越·橫城·原州·鐵原·華川·春川、東海·束草·襄陽山區、平昌、江陵山區、旌善、洪川平地、楊口平地、麟蹄）·忠南（天安·鷄龍）·忠北·慶北（尚州·聞慶·醴泉·英州·義城·青松·安東·英陽·奉化平地·蔚珍山區）·世宗北部（第12-355號；釜山·大邱·西海5島·濟州7地區·慶南·慶北·全北部分已於第01-23號10:00解除）。乾燥注意報為江原東海岸·慶北（英德·浦項·蔚珍）。首爾晴朗，{time} −12°C（體感−21°C）、西北風20km/h、濕度52%；今天晴朗，高−6°C、低−13°C，無降水；2日大致晴朗−4/−10°C。 最新氣象廳發布：第01-22號（09:30）將全南光州（新安·務安北部·務安南部）列大雪注意報，解除光州西部·長城·長興；第01-23號（10:00）解除西海5島·江原4處平地（束草·高城·襄陽·江陵）·大邱·慶北·釜山·慶南部分·全北（鎮安·長水）·全南光州·濟州7地區的寒流注意報，並變更江原（襄陽山區）寒流注意報；第01-24號（10:10）解除全南光州（羅州東南部）大雪注意報與巨文島·草島寒流注意報。第01-18號（07:30，風浪警報變更）與第01-19號（07:40，大雪注意報）為全南光州通報。 12:00 KST更新 — 氣象廳第01-25號（11:00）：鬱陵島·獨島改為大雪警報、西海5島（白翎島·大青島）·群山於青島發布強風注意報、慶北（英德·浦項·蔚珍山區）發布乾燥注意報、西海中部外側遠海風浪注意報變更。第01-26號（12:00）：解除仁川·京畿（安山·始興·金浦·平澤·華城）·西海5島（延坪島·隅島）·忠北（永同）·全南光州（光州西部·東部·潭陽·長城·和順·羅州東南部·西北部·谷城北部·南部·求禮平地·山區）強風注意報，將木浦·靈光落月面·海南北部列大雪注意報，解除全北（扶安，除位島面）大雪注意報，13:00解除西海中部前海（仁川·京畿北部前海·南部前海）風浪注意報，14:00變更東海南部前海（慶北北部前海）·東海中部前海風浪警報。 13:00 KST更新 — 氣象廳第01-27號（13:00，met:202701011300:27）：濟州山區·西歸浦市中山間（預計1日21:00〜24:00解除）、濟州市北部·濟州市中山間（預計2日21:00〜24:00解除）、全南光州南部海岸（麗水、巨文島·草島、莞島麗瑞島、黑山島·紅島。預計3日清晨03:00〜06:00解除）強風警報改為強風注意報。解除慶北（英州）·慶南（河東南部、山清北部·西南部·東南部、陜川西北部·南部）強風注意報，以及全北（高敞）·全南光州（羅州西北部）大雪注意報。15:00起變更西海南部北側內側遠海·南側內側遠海·南側外側遠海、南西海西部遠海、濟州島前海（北部·東部·西部前海）風浪注意報（預計3日清晨03:00〜06:00解除）。寒流注意報已於第01-23號（10:00）解除釜山·大邱·西海5島·濟州7地區·慶南·慶北·全北部分地區，第01-24號（10:10）解除巨文島·草島。全南大雪預報已於12:00結束。 16:00 KST更新 — 氣象廳第01-29號（16:00，met:202701011600:29）：最後的強風警報濟州（濟州市西部·東部·西歸浦市西部）改為強風注意報（預計2日21:00〜24:00解除），全國強風警報為0。解除忠南（牙山·禮山·泰安·唐津·瑞山·舒川·保寧(除島嶼)·保寧島嶼·洪城東部·西部）強風注意報。濟州島東南側內側遠海風浪警報改為風浪注意報（預計3日上午09:00〜12:00解除）。第01-28號（14:00）將鬱陵島·獨島大雪警報改為大雪注意報。大雪預報第01-3號（16:00）：忠南（泰安·唐津·瑞山·舒川·保寧·洪城西部）·全北（金堤·群山(除玉島面)）今夜18:00〜24:00，以及2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（全北高敞·井邑·扶安、全南光州長城）。 17:00 KST更新 — 氣象廳第01-30號（17:00，met:202701011700:30）：17:00起解除釜山（東部·中部·西部）、慶南（昌原·統營·泗川·巨濟·固城·南海）、全南光州（寶城·光陽·順天·長興·康津·高興北部）強風注意報。風浪注意報於17:00變更東海南部前海（慶北北部前海）·東海中部前海（預計3日21:00〜24:00解除）、19:00變更濟州島南西側內側遠海（預計3日上午09:00〜12:00解除）·南海東部中間遠海（預計3日12:00〜15:00解除），並於19:00解除南海東部前海（慶南西部南海前海·慶南中部南海前海·巨濟市東部前海）·南海西部前海風浪注意報。強風注意報持續於蔚山（02:00起，預計2日清晨03:00〜06:00解除）、江原（東海·三陟）、慶北（英德·浦項·英陽山區·奉化山區·蔚珍平地·山區、慶州）、全北、全南光州（除解除地區）、西海5島（白翎島·大青島）、鬱陵島·獨島、濟州全境（17:00時點。18:00第01-31號解除濟州山區·西歸浦市中山間·西歸浦市南部·楸子島·西歸浦市東部，其餘預計2日21:00〜24:00解除）。 18:00 KST更新 — 氣象廳第01-31號（18:00，met:202701011800:31）：18:00解除濟州山區·楸子島·西歸浦市南部·西歸浦市東部·西歸浦市中山間強風注意報，忠南（保寧島嶼，18:00；泰安於18:50第01-33號）發布大雪注意報。風浪注意報於18:00變更濟州島東南側外側遠海（預計3日午後15:00〜18:00解除），20:00變更濟州島南西側外側遠海（預計3日上午09:00〜12:00解除）·南海東部外側遠海（預計3日午後15:00〜18:00解除）。第01-32號（18:30）解除全南光州（靈岩·咸平·木浦·新安(除黑山面)·靈光(除落月面)·靈光落月面·海南北部·務安北部·南部）大雪注意報。第01-4號（18:40）大雪預報新增全南光州（咸平·靈光(除落月面)·務安北部·南部）2日上午（06:00〜12:00）。強風注意報持續於濟州市西部·東部·西歸浦市西部與濟州市北部·濟州市中山間（預計2日夜21:00〜24:00解除）、蔚山（預計2日清晨03:00〜06:00解除）、江原（東海·三陟）、慶北、全北、全南光州（除解除地區）、西海5島（白翎島·大青島）、鬱陵島·獨島。大雪注意報持續於濟州山區·濟州市中山間·西歸浦市中山間、鬱陵島·獨島、忠南（保寧島嶼，泰安18:50第01-33號）。首爾·仁川（除甕津）·京畿寒流注意報持續。 19:30 KST更新 — 氣象廳第01-34號（19:30，met:202701011930:34；特報現況20:00起生效）：對江原（束草·高城·襄陽平地·山區，平昌·旌善·洪川·麟蹄·江陵山區，江陵平地。預計2日午後15:00〜18:00解除）發布強風注意報、忠南（舒川、保寧(除島嶼)）發布大雪注意報；舒川·保寧(除島嶼)移出大雪預備特報（泰安已於18:50第01-33號移出）。大雪預備特報今夜18:00〜24:00為忠南（唐津·瑞山·洪城西部）·全北（金堤·群山(除玉島面)），2日清晨·上午為忠南·忠北·全北·大田·世宗，2日上午另含全南光州（咸平·靈光(除落月面)·務安北部·南部）·全北（高敞·井邑·扶安(除位島面)）·全南光州（長城）。強風注意報持續於濟州市西部·東部·西歸浦市西部與濟州市北部·濟州市中山間（預計2日夜21:00〜24:00解除）、蔚山（預計2日清晨03:00〜06:00解除）、江原（東海·三陟及19:30新增區域）、慶北、全北、全南光州（除解除地區）、西海5島（白翎島·大青島）、鬱陵島·獨島。大雪注意報持續於濟州山區·濟州市中山間·西歸浦市中山間、鬱陵島·獨島、忠南（泰安·舒川·保寧(除島嶼)·保寧島嶼）。首爾·仁川（除甕津）·京畿寒流注意報持續。',
        'status_b': '今天1月1日（五·元旦）：105/109確認 — 營業93、有公告6、休息6（其餘4處每週核對）。休息：DDP、現代首爾、真珠屋、國立中央博物館、Leeum、MMCA首爾，白淺灘案內中心；N首爾塔展望台今起至3月31日休館（纜車06:00〜23:00）。開放：景福宮09:00〜17:00（入場16:00止）、德壽宮09:00〜21:00、宗廟一般參觀09:00〜17:30、Coffee Hanyakbang 11:00〜20:00、通仁市場·便當咖啡11:00〜16:00、COEX水族館10:00〜20:00、首爾Sky 10:30〜23:00、城山日出峰06:00〜18:00、萬丈窟09:00〜17:00。城山日出祭最後一天：08:00年糕湯分享、06:10迎日出登山取消（12月31日15:58 KST公告）。鍾路封閉至07:00。天氣：19:30第01-34號（19:30發布·19:30後生效，特報現況20:00起）對江原（束草·高城·襄陽平地·山區，平昌·旌善·洪川·麟蹄·江陵山區，江陵平地。預計2日午後15:00〜18:00解除）發布強風注意報、忠南（舒川、保寧(除島嶼)）發布大雪注意報。18:00第01-31號解除濟州山區·楸子島·西歸浦市南部·東部·中山間強風注意報（18:00），忠南（保寧島嶼，18:00；泰安於18:50第01-33號）發布大雪注意報，風浪注意報於濟州島東南側外側遠海（18:00）·濟州島南西側外側遠海·南海東部外側遠海（20:00）變更。18:30第01-32號解除全南光州（靈岩·咸平·木浦·新安(除黑山面)·靈光(除落月面)·靈光落月面·海南北部·務安北部·南部）大雪注意報。17:00第01-30號解除釜山·慶南（昌原·統營·泗川·巨濟·固城·南海）·全南光州（寶城·光陽·順天·長興·康津·高興北部）強風注意報（風浪注意報亦於17:00·19:00變更·解除）。16:00第01-29號將最後的強風警報濟州（濟州市西部·東部·西歸浦市西部）改為強風注意報 — 全國無強風警報。解除忠南（牙山·禮山·泰安·唐津·瑞山·舒川·保寧·洪城）強風注意報。強風注意報：濟州市西部·東部·西歸浦市西部（16:00起，2日夜解除）、濟州市北部·濟州市中山間（13:00起，2日夜解除）、全南光州南部海岸（13:00起，3日清晨解除）、蔚山（02:00起，2日清晨解除）、江原東海·三陟（06:00起，2日午後解除）及19:30第01-34號新增的束草·高城·襄陽平地·山區，平昌·旌善·洪川·麟蹄·江陵山區，江陵平地、慶北（英德·浦項·英陽山區·奉化山區·蔚珍、慶州）、全北、全南光州、西海5島（白翎島·大青島，11:00起）、鬱陵島·獨島。大雪注意報：鬱陵島·獨島（14:00起，01-28由警報改為注意報）、忠南（保寧島嶼，18:00起；泰安18:50起，第01-33號；舒川·保寧(除島嶼)於19:30第01-34號）、濟州山區（12月31日17:00起）·濟州市·西歸浦市中山間（03:30起）。大雪預備特報：忠南（唐津·瑞山·洪城西部）·全北（金堤·群山）今夜18:00〜24:00、2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（忠南·忠北·全北·大田·世宗、全北高敞·井邑·扶安、全南光州長城、全南光州咸平·靈光(除落月面)·務安北部·南部）。泰安於18:50（第01-33號）、舒川·保寧(除島嶼)於19:30（第01-34號）移出大雪預備特報。寒流警報：江原山區·奉化山區。寒流注意報：首爾·仁川（除甕津）·京畿·江原·忠南（天安·鷄龍）·忠北·慶北·世宗北部（釜山·大邱·濟州·西海5島·慶南·慶北·全北部分於01-23解除）。乾燥注意報：江原東海岸·慶北（英德·浦項·蔚珍）。首爾晴，{time} −12°C（體感−21°C），高−6°C、低−13°C，無降水。 最新氣象廳發布：第01-22號（09:30）將全南光州（新安·務安北部·務安南部）列大雪注意報，解除光州西部·長城·長興；第01-23號（10:00）解除西海5島·江原4處平地（束草·高城·襄陽·江陵）·大邱·慶北·釜山·慶南部分·全北（鎮安·長水）·全南光州·濟州7地區的寒流注意報，並變更江原（襄陽山區）寒流注意報；第01-24號（10:10）解除全南光州（羅州東南部）大雪注意報與巨文島·草島寒流注意報。第01-18號（07:30，風浪警報變更）與第01-19號（07:40，大雪注意報）為全南光州通報。 12:00 KST更新 — 氣象廳第01-25號（11:00）：鬱陵島·獨島改為大雪警報、西海5島（白翎島·大青島）·群山於青島發布強風注意報、慶北（英德·浦項·蔚珍山區）發布乾燥注意報、西海中部外側遠海風浪注意報變更。第01-26號（12:00）：解除仁川·京畿（安山·始興·金浦·平澤·華城）·西海5島（延坪島·隅島）·忠北（永同）·全南光州（光州西部·東部·潭陽·長城·和順·羅州東南部·西北部·谷城北部·南部·求禮平地·山區）強風注意報，將木浦·靈光落月面·海南北部列大雪注意報，解除全北（扶安，除位島面）大雪注意報，13:00解除西海中部前海（仁川·京畿北部前海·南部前海）風浪注意報，14:00變更東海南部前海（慶北北部前海）·東海中部前海風浪警報。 13:00 KST更新 — 氣象廳第01-27號（13:00，met:202701011300:27）：濟州山區·西歸浦市中山間（預計1日21:00〜24:00解除）、濟州市北部·濟州市中山間（預計2日21:00〜24:00解除）、全南光州南部海岸（麗水、巨文島·草島、莞島麗瑞島、黑山島·紅島。預計3日清晨03:00〜06:00解除）強風警報改為強風注意報。解除慶北（英州）·慶南（河東南部、山清北部·西南部·東南部、陜川西北部·南部）強風注意報，以及全北（高敞）·全南光州（羅州西北部）大雪注意報。15:00起變更西海南部北側內側遠海·南側內側遠海·南側外側遠海、南西海西部遠海、濟州島前海（北部·東部·西部前海）風浪注意報（預計3日清晨03:00〜06:00解除）。寒流注意報已於第01-23號（10:00）解除釜山·大邱·西海5島·濟州7地區·慶南·慶北·全北部分地區，第01-24號（10:10）解除巨文島·草島。全南大雪預報已於12:00結束。 16:00 KST更新 — 氣象廳第01-29號（16:00，met:202701011600:29）：最後的強風警報濟州（濟州市西部·東部·西歸浦市西部）改為強風注意報（預計2日21:00〜24:00解除），全國強風警報為0。解除忠南（牙山·禮山·泰安·唐津·瑞山·舒川·保寧(除島嶼)·保寧島嶼·洪城東部·西部）強風注意報。濟州島東南側內側遠海風浪警報改為風浪注意報（預計3日上午09:00〜12:00解除）。第01-28號（14:00）將鬱陵島·獨島大雪警報改為大雪注意報。大雪預報第01-3號（16:00）：忠南（泰安·唐津·瑞山·舒川·保寧·洪城西部）·全北（金堤·群山(除玉島面)）今夜18:00〜24:00，以及2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（全北高敞·井邑·扶安、全南光州長城）。 17:00 KST更新 — 氣象廳第01-30號（17:00，met:202701011700:30）：17:00起解除釜山（東部·中部·西部）、慶南（昌原·統營·泗川·巨濟·固城·南海）、全南光州（寶城·光陽·順天·長興·康津·高興北部）強風注意報。風浪注意報於17:00變更東海南部前海（慶北北部前海）·東海中部前海（預計3日21:00〜24:00解除）、19:00變更濟州島南西側內側遠海（預計3日上午09:00〜12:00解除）·南海東部中間遠海（預計3日12:00〜15:00解除），並於19:00解除南海東部前海（慶南西部南海前海·慶南中部南海前海·巨濟市東部前海）·南海西部前海風浪注意報。強風注意報持續於蔚山（02:00起，預計2日清晨03:00〜06:00解除）、江原（東海·三陟）、慶北（英德·浦項·英陽山區·奉化山區·蔚珍平地·山區、慶州）、全北、全南光州（除解除地區）、西海5島（白翎島·大青島）、鬱陵島·獨島、濟州全境（17:00時點。18:00第01-31號解除濟州山區·西歸浦市中山間·西歸浦市南部·楸子島·西歸浦市東部，其餘預計2日21:00〜24:00解除）。 18:00 KST更新 — 氣象廳第01-31號（18:00，met:202701011800:31）：18:00解除濟州山區·楸子島·西歸浦市南部·西歸浦市東部·西歸浦市中山間強風注意報，忠南（保寧島嶼，18:00；泰安於18:50第01-33號）發布大雪注意報。風浪注意報於18:00變更濟州島東南側外側遠海（預計3日午後15:00〜18:00解除），20:00變更濟州島南西側外側遠海（預計3日上午09:00〜12:00解除）·南海東部外側遠海（預計3日午後15:00〜18:00解除）。第01-32號（18:30）解除全南光州（靈岩·咸平·木浦·新安(除黑山面)·靈光(除落月面)·靈光落月面·海南北部·務安北部·南部）大雪注意報。第01-4號（18:40）大雪預報新增全南光州（咸平·靈光(除落月面)·務安北部·南部）2日上午（06:00〜12:00）。強風注意報持續於濟州市西部·東部·西歸浦市西部與濟州市北部·濟州市中山間（預計2日夜21:00〜24:00解除）、蔚山（預計2日清晨03:00〜06:00解除）、江原（東海·三陟）、慶北、全北、全南光州（除解除地區）、西海5島（白翎島·大青島）、鬱陵島·獨島。大雪注意報持續於濟州山區·濟州市中山間·西歸浦市中山間、鬱陵島·獨島、忠南（保寧島嶼，泰安18:50第01-33號）。首爾·仁川（除甕津）·京畿寒流注意報持續。 19:30 KST更新 — 氣象廳第01-34號（19:30，met:202701011930:34；特報現況20:00起生效）：對江原（束草·高城·襄陽平地·山區，平昌·旌善·洪川·麟蹄·江陵山區，江陵平地。預計2日午後15:00〜18:00解除）發布強風注意報、忠南（舒川、保寧(除島嶼)）發布大雪注意報；舒川·保寧(除島嶼)移出大雪預備特報（泰安已於18:50第01-33號移出）。大雪預備特報今夜18:00〜24:00為忠南（唐津·瑞山·洪城西部）·全北（金堤·群山(除玉島面)），2日清晨·上午為忠南·忠北·全北·大田·世宗，2日上午另含全南光州（咸平·靈光(除落月面)·務安北部·南部）·全北（高敞·井邑·扶安(除位島面)）·全南光州（長城）。強風注意報持續於濟州市西部·東部·西歸浦市西部與濟州市北部·濟州市中山間（預計2日夜21:00〜24:00解除）、蔚山（預計2日清晨03:00〜06:00解除）、江原（東海·三陟及19:30新增區域）、慶北、全北、全南光州（除解除地區）、西海5島（白翎島·大青島）、鬱陵島·獨島。大雪注意報持續於濟州山區·濟州市中山間·西歸浦市中山間、鬱陵島·獨島、忠南（泰安·舒川·保寧(除島嶼)·保寧島嶼）。首爾·仁川（除甕津）·京畿寒流注意報持續。',
        'status_rows': [['今日 1/1（五）',
                         '今天1/1（五·元旦）：105/109確認 — 營業93·公告6·休息6（DDP·現代首爾·真珠屋·國立中央博物館·Leeum·MMCA首爾），每週4。白淺灘案內中心休息；N首爾塔展望台1/1〜3/31休館。城山日出祭最後一天：08:00年糕湯分享、06:10迎日出登山取消。鍾路封閉至07:00。19:30第01-34號：對江原（束草·高城·襄陽平地·山區，平昌·旌善·洪川·麟蹄·江陵山區，江陵平地；預計2日午後15:00〜18:00解除）發布強風注意報、忠南（舒川、保寧(除島嶼)）發布大雪注意報（19:30發布·19:30後生效，特報現況20:00起）。18:00第01-31號：解除濟州山區·楸子島·西歸浦市南部·東部·中山間強風注意報（18:00），忠南（保寧島嶼，18:00；泰安於18:50第01-33號）發布大雪注意報，風浪變更（濟州島東南側外側18:00、濟州島南西·南海東部外側20:00）。18:30第01-32號：解除全南光州大雪注意報。17:00第01-30號：解除釜山·慶南（昌原·統營·泗川·巨濟·固城·南海）·全南光州（寶城·光陽·順天·長興·康津·高興北部）強風注意報（17:00）。16:00第01-29號：最後的強風警報（濟州市西部·東部·西歸浦市西部）改強風注意報（2日夜解除）— 全國無強風警報；解除忠南強風注意報。13:00第01-27號：濟州山區·濟州市北部·中山間·西歸浦市中山間與麗水·巨文島·草島·莞島麗瑞島·黑山島·紅島強風警報改強風注意報。01-28 14:00 鬱陵島·獨島大雪警報→注意報。03:30濟州市·西歸浦市中山間大雪注意報（01-9）、濟州山區大雪注意報（12-359）、鬱陵島·獨島大雪注意報（14:00）、忠南（保寧島嶼，18:00，01-31；泰安18:50第01-33號；舒川·保寧(除島嶼)19:30第01-34號；全南光州已於18:30第01-32號解除）、釜山於17:00解除強風注意報（01-30），蔚山自02:00起強風注意報（12-363），寒流注意報為首爾·仁川（除甕津）·京畿·江原·忠北·慶北部分（釜山·濟州於01-23解除，12-355）。'],
                        ['明日 1/2（六）',
                         '無休息·週末營業。晴−4/−10°C。濟州：強風注意報（濟州市西部·東部·西歸浦市西部於16:00由警報改為注意報，濟州市北部·中山間亦同）預計2日夜21:00〜24:00解除；濟州山區·楸子島·西歸浦市南部·東部·中山間已於本日18:00解除（01-31）。蔚山強風注意報2日清晨03:00〜06:00解除（釜山已於本日17:00解除）；江原（東海·三陟及第01-34號新增區域）與慶北強風注意報2日午後15:00〜18:00解除。'],
                        ['首爾天氣',
                         '今天首爾：晴，{time} −12°C（體感−21°C）、西北風20km/h、濕度52%；晴，高−6°C、低−13°C、降水0%；日出07:46、日落17:24'],
                        ['1/1（五）〜1/7（四）',
                         '1/2（六）：無休息。1/3（日）：週日公休6處（#1·10·39·49·53·102）。1/4（一）：#35·41·61·78＋通仁市場便當咖啡（首爾站08:00、市廳14:00集會）。1/5（二）：#14·22·67。1/6（三）：#96·101。1/7（四）：無休息。']],
        'go_h': '今日營業時間與本週預定',
        'go_lead': '1月1日（五·元旦）：核對的105/109處中6處休息，營業93、公告6、每週4 — 景福宮、德壽宮、宗廟開放，N首爾塔展望台休館至3月31日。',
        'go': [['今日1月1日（五）',
                '元旦休息6處：DDP（#13）、現代首爾（#17）、真珠屋（#53）、國立中央博物館（#66）、Leeum（#78）、MMCA首爾（#81）。白淺灘案內中心（#24，村落開放）與N首爾塔展望台（1/1〜3/31休館，纜車今日06:00〜23:00）亦休。開放：景福宮09:00〜17:00（入場16:00止）、德壽宮09:00〜21:00、宗廟一般參觀09:00〜17:30（入場16:30止）、Coffee '
                'Hanyakbang 11:00〜20:00、大成排骨11:00〜21:00、通仁市場與便當咖啡11:00〜16:00、Onion安國09:00〜22:00、Del Mondo '
                '06:00〜24:00、首爾Sky 10:30〜23:00、COEX水族館10:00〜20:00、萬善Hof '
                '12:00〜05:00。鍾路於跨年鐘後封閉至07:00。首爾交通公社：1月4日08:00首爾站（4號線）、14:00市廳（2號線）。'],
               ['首都圈與全國：特報現況',
                '{time} KST氣象廳特報（第01-31號，18:00發布，18:00後生效 — 風浪變更20:00，18:30第01-32號解除全南光州大雪注意報）：全國無強風警報。18:00第01-31號解除濟州山區·楸子島·西歸浦市南部·東部·中山間強風注意報，忠南（保寧島嶼，18:00；泰安於18:50第01-33號）發布大雪注意報，風浪注意報於濟州島東南側外側遠海（18:00）·濟州島南西側外側遠海·南海東部外側遠海（20:00）變更。18:30第01-32號解除全南光州（靈岩·咸平·木浦·新安(除黑山面)·靈光(除落月面)·靈光落月面·海南北部·務安北部·南部）大雪注意報。強風注意報：濟州市西部·東部·西歸浦市西部（12月31日22:00起，16:00改為注意報，預計2日21:00〜24:00解除）、濟州市北部·濟州市中山間（13:00起，預計2日21:00〜24:00解除）、全南光州南部海岸（麗水·巨文島·草島·莞島麗瑞島·黑山島·紅島，13:00起，預計3日清晨03:00〜06:00解除）、蔚山（02:00起，預計2日清晨03:00〜06:00解除）、江原（東海·三陟，平地·山區，06:00起，預計2日午後15:00〜18:00解除）、慶北（英德·浦項·英陽山區·奉化山區·蔚珍平地·山區、慶州，01:00起，預計2日午後解除）、全北（高敞·金堤·井邑·扶安(除位島面)·群山(除玉島面)·群山於青島，12月31日19:00起，預計1日夜解除）、全南光州（寶城·光陽·順天·長興·康津·靈岩·咸平·木浦·新安(除黑山面)·珍島·靈光(除落月面)·靈光落月面·高興南部·海南北部·南部·莞島(除麗瑞島)·務安北部·南部，預計1日夜解除）、西海5島（白翎島·大青島，11:00起，預計1日夜解除）、鬱陵島·獨島（01:00起，預計3日夜解除）。大雪注意報為鬱陵島·獨島（14:00起，01-28由警報改為注意報）、忠南（保寧島嶼，18:00起；泰安18:50起，第01-33號）、濟州山區·濟州市中山間·西歸浦市中山間。（全南光州大雪注意報已於18:30第01-32號解除）大雪預報（第01-4號、18:40）為忠南（泰安·唐津·瑞山·舒川·保寧·洪城西部）·全北（金堤·群山(除玉島面)）今夜18:00〜24:00、2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（全北高敞·井邑·扶安、全南光州長城）。寒流警報為江原山區（三陟·高城·洪川·楊口）·奉化山區，寒流注意報為首爾·仁川（除甕津）·京畿·江原·忠南（天安·鷄龍）·忠北·慶北·世宗北部，乾燥注意報為江原東海岸·慶北（英德·浦項·蔚珍）。13:00第01-27號將濟州山區·濟州市北部·濟州市中山間·西歸浦市中山間與全南光州南部海岸強風警報改為強風注意報，並解除慶北（英州）·慶南（河東南部、山清北部·西南部·東南部、陜川西北部·南部）強風注意報與全北（高敞）·全南光州（羅州西北部）大雪注意報。風浪注意報變更於15:00生效。16:00第01-29號（met:202701011600:29）將最後的強風警報濟州（濟州市西部·東部·西歸浦市西部）改為強風注意報 — 全國無強風警報 —，解除忠南（牙山·禮山·泰安·唐津·瑞山·舒川·保寧(除島嶼)·保寧島嶼·洪城東部·西部）強風注意報，並將濟州島東南側內側遠海風浪警報改為注意報（預計3日上午09:00〜12:00解除）。第01-28號（14:00）將鬱陵島·獨島大雪警報改為注意報。 最新氣象廳發布：第01-22號（09:30）將全南光州（新安·務安北部·務安南部）列大雪注意報，解除光州西部·長城·長興；第01-23號（10:00）解除西海5島·江原4處平地（束草·高城·襄陽·江陵）·大邱·慶北·釜山·慶南部分·全北（鎮安·長水）·全南光州·濟州7地區的寒流注意報，並變更江原（襄陽山區）寒流注意報；第01-24號（10:10）解除全南光州（羅州東南部）大雪注意報與巨文島·草島寒流注意報。第01-18號（07:30，風浪警報變更）與第01-19號（07:40，大雪注意報）為全南光州通報。 12:00 KST更新 — 氣象廳第01-25號（11:00）：鬱陵島·獨島改為大雪警報、西海5島（白翎島·大青島）·群山於青島發布強風注意報、慶北（英德·浦項·蔚珍山區）發布乾燥注意報、西海中部外側遠海風浪注意報變更。第01-26號（12:00）：解除仁川·京畿（安山·始興·金浦·平澤·華城）·西海5島（延坪島·隅島）·忠北（永同）·全南光州（光州西部·東部·潭陽·長城·和順·羅州東南部·西北部·谷城北部·南部·求禮平地·山區）強風注意報，將木浦·靈光落月面·海南北部列大雪注意報，解除全北（扶安，除位島面）大雪注意報，13:00解除西海中部前海（仁川·京畿北部前海·南部前海）風浪注意報，14:00變更東海南部前海（慶北北部前海）·東海中部前海風浪警報。 13:00 KST更新 — 氣象廳第01-27號（13:00，met:202701011300:27）：濟州山區·西歸浦市中山間（預計1日21:00〜24:00解除）、濟州市北部·濟州市中山間（預計2日21:00〜24:00解除）、全南光州南部海岸（麗水、巨文島·草島、莞島麗瑞島、黑山島·紅島。預計3日清晨03:00〜06:00解除）強風警報改為強風注意報。解除慶北（英州）·慶南（河東南部、山清北部·西南部·東南部、陜川西北部·南部）強風注意報，以及全北（高敞）·全南光州（羅州西北部）大雪注意報。15:00起變更西海南部北側內側遠海·南側內側遠海·南側外側遠海、南西海西部遠海、濟州島前海（北部·東部·西部前海）風浪注意報（預計3日清晨03:00〜06:00解除）。寒流注意報已於第01-23號（10:00）解除釜山·大邱·西海5島·濟州7地區·慶南·慶北·全北部分地區，第01-24號（10:10）解除巨文島·草島。全南大雪預報已於12:00結束。 16:00 KST更新 — 氣象廳第01-29號（16:00，met:202701011600:29）：最後的強風警報濟州（濟州市西部·東部·西歸浦市西部）改為強風注意報（預計2日21:00〜24:00解除），全國強風警報為0。解除忠南（牙山·禮山·泰安·唐津·瑞山·舒川·保寧(除島嶼)·保寧島嶼·洪城東部·西部）強風注意報。濟州島東南側內側遠海風浪警報改為風浪注意報（預計3日上午09:00〜12:00解除）。第01-28號（14:00）將鬱陵島·獨島大雪警報改為大雪注意報。大雪預報第01-3號（16:00）：忠南（泰安·唐津·瑞山·舒川·保寧·洪城西部）·全北（金堤·群山(除玉島面)）今夜18:00〜24:00，以及2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（全北高敞·井邑·扶安、全南光州長城）。 17:00 KST更新 — 氣象廳第01-30號（17:00，met:202701011700:30）：17:00起解除釜山（東部·中部·西部）、慶南（昌原·統營·泗川·巨濟·固城·南海）、全南光州（寶城·光陽·順天·長興·康津·高興北部）強風注意報。風浪注意報於17:00變更東海南部前海（慶北北部前海）·東海中部前海（預計3日21:00〜24:00解除）、19:00變更濟州島南西側內側遠海（預計3日上午09:00〜12:00解除）·南海東部中間遠海（預計3日12:00〜15:00解除），並於19:00解除南海東部前海（慶南西部南海前海·慶南中部南海前海·巨濟市東部前海）·南海西部前海風浪注意報。強風注意報持續於蔚山（02:00起，預計2日清晨03:00〜06:00解除）、江原（東海·三陟）、慶北（英德·浦項·英陽山區·奉化山區·蔚珍平地·山區、慶州）、全北、全南光州（除解除地區）、西海5島（白翎島·大青島）、鬱陵島·獨島、濟州全境（17:00時點。18:00第01-31號解除濟州山區·西歸浦市中山間·西歸浦市南部·楸子島·西歸浦市東部，其餘預計2日21:00〜24:00解除）。 18:00 KST更新 — 氣象廳第01-31號（18:00，met:202701011800:31）：18:00解除濟州山區·楸子島·西歸浦市南部·西歸浦市東部·西歸浦市中山間強風注意報，忠南（保寧島嶼，18:00；泰安於18:50第01-33號）發布大雪注意報。風浪注意報於18:00變更濟州島東南側外側遠海（預計3日午後15:00〜18:00解除），20:00變更濟州島南西側外側遠海（預計3日上午09:00〜12:00解除）·南海東部外側遠海（預計3日午後15:00〜18:00解除）。第01-32號（18:30）解除全南光州（靈岩·咸平·木浦·新安(除黑山面)·靈光(除落月面)·靈光落月面·海南北部·務安北部·南部）大雪注意報。第01-4號（18:40）大雪預報新增全南光州（咸平·靈光(除落月面)·務安北部·南部）2日上午（06:00〜12:00）。強風注意報持續於濟州市西部·東部·西歸浦市西部與濟州市北部·濟州市中山間（預計2日夜21:00〜24:00解除）、蔚山（預計2日清晨03:00〜06:00解除）、江原（東海·三陟）、慶北、全北、全南光州（除解除地區）、西海5島（白翎島·大青島）、鬱陵島·獨島。大雪注意報持續於濟州山區·濟州市中山間·西歸浦市中山間、鬱陵島·獨島、忠南（保寧島嶼，泰安18:50第01-33號）。首爾·仁川（除甕津）·京畿寒流注意報持續。'],
               ['本週預定',
                '1月2日（六）：無休息。1月3日（日）：週日公休6處（#1·10·39·49·53·102）。1月4日（一）：城山日出峰、德壽宮、Leeum、通仁市場便當咖啡休息；首爾站08:00、市廳14:00集會。1月5日（二）：景福宮·宗廟·札嘎其市場。1月6日（三）：萬丈窟·姊妹麵條。1月7日（四）：無休息。'],
               ['宮殿的週五：元旦一般參觀',
                '宗廟今天為公休日一般參觀日，09:00〜17:30（入場16:30止），週二休。景福宮今天09:00〜17:00（入場16:00止），週二休；德壽宮今天09:00〜21:00（入場20:00止），週一休。'],
               ['今日首爾',
                '元旦營業時間：Coffee Hanyakbang 11:00〜20:00、N首爾塔纜車06:00〜23:00（展望台休至3月31日）、首爾Sky '
                '10:30〜23:00、COEX水族館10:00〜20:00（入場19:00止）、通仁市場07:00〜21:00（便當咖啡11:00〜16:00）、光化門市集17:30〜22:00、Seoul '
                'Light光化門18:00〜23:00（至1月10日；光雕至1月3日）、清溪川燈籠18:00〜23:00、首爾廣場滑冰場10:00〜21:30（至2月9日，1,000韓元）。'],
               ['今日釜山・濟州 濟州巴士資訊系統公告第716號（06:00）：1100道路交通管制，漢拏雪花巴士1100·1100-1停駛至解除，240號改道和平路。',
                '札嘎其市場營業（下次休1月5日）。太宗台05:00〜24:00，循環巴士運行（木〜日）。濟州：城山日出峰06:00〜18:00（售票至17:00；第1週一1月4日休）——第34屆城山日出祭今天最後一天：08:00年糕湯分享取消、06:10迎日出登山取消（12月31日15:58 KST公告，05:00〜06:00登山券領取不舉行）；萬丈窟09:00〜17:00（第1週三1月6日休）；姊妹麵條09:00〜18:00；Del Mondo 06:00〜24:00。濟州天氣：03:30濟州市中山間·西歸浦市中山間大雪注意報（01-9）、12月31日17:00起濟州山區大雪注意報（12-359）。16:00第01-29號將最後的強風警報改為強風注意報 — 全國無強風警報。18:00第01-31號解除濟州山區·西歸浦市中山間·西歸浦市南部·楸子島·西歸浦市東部強風注意報 — 強風注意報為濟州市西部·東部·北部·中山間、西歸浦市西部（預計2日21:00〜24:00解除）。濟州機場20:00（METAR RKPC 011100Z）：弱雪、3°C、風310°18kt（陣風31kt、280°〜360°）、能見度10km以上、跑道07·25風切。航空氣象廳機場特報3件生效中（20:27 KST再確認，至1日21:00）：風切（起飛方向）12月31日22:02起、風切（降落方向）12月31日22:02起、強風12月31日21:00起。KAC 20:20 KST：83班取消 — 國內79班（出發37·到達42，代碼共享不重複計）·國際4班（春秋航空9C·易斯達航空ZE），另有16班標示延誤（國內14·國際2）— 出發前請向航空公司確認。 濟州巴士資訊系統公告第716號（06:00）：1100道路交通管制，漢拏雪花巴士1100·1100-1停駛至解除，240號改道和平路。'],
               ['確認來源',
                '宮殿規定（royal.khs.go.kr）、Kakao地點面板、濟州休業台帳、氣象廳特報（weather.go.kr）、機場氣象（amo.go.kr）、濟州機場運航（airport.co.kr/jeju）— '
                '各列在頁尾附來源連結。']],
        'wx_h': '今日首爾：晴，−6/−13°C，降水0%',
        'wx_b': '{time} '
                '晴，−12°C（體感−21°C）、西北風20km/h、濕度52%。今天1月1日晴朗，高−6°C、低−13°C，無降水。週六大致晴朗−4/−10°C（0%）、週日陣雪−2/−12°C（33%）、週一多雲間晴0/−5°C（36%）、週二陣雪−2/−9°C（32%）、週三雪−2/−9°C（38%）、週四晴−3/−11°C。日出07:46、日落17:24。',
        'act': [['首爾・仁川・京畿天氣',
                 '{time} KST氣象廳特報（第01-31號，18:00發布，18:00後生效 — 風浪變更20:00，18:30第01-32號解除全南光州大雪注意報）：18:00第01-31號解除濟州山區·楸子島·西歸浦市南部·東部·中山間強風注意報（18:00），忠南（保寧島嶼，18:00；泰安於18:50第01-33號）發布大雪注意報，風浪注意報於濟州島東南側外側遠海（18:00）·濟州島南西側外側遠海·南海東部外側遠海（20:00）變更。18:30第01-32號解除全南光州（靈岩·咸平·木浦·新安(除黑山面)·靈光(除落月面)·靈光落月面·海南北部·務安北部·南部）大雪注意報。16:00第01-29號將最後的強風警報濟州市西部·東部·西歸浦市西部（12月31日22:00起，預計2日21:00〜24:00解除）改為強風注意報 — 全國無強風警報 —，解除忠南（牙山·禮山·泰安·唐津·瑞山·舒川·保寧(除島嶼)·保寧島嶼·洪城東部·西部）強風注意報，並將濟州島東南側內側遠海風浪警報改為注意報（預計3日上午09:00〜12:00解除）。持續中：強風注意報為濟州市西部·東部·西歸浦市西部（16:00起）、濟州市北部·濟州市中山間（13:00起） — 濟州山區·西歸浦市中山間·西歸浦市南部·楸子島·西歸浦市東部已於18:00第01-31號解除 — 蔚山（02:00起，預計2日清晨03:00〜06:00解除）、江原（東海·三陟，06:00起）、慶北（英德·浦項·英陽山區·奉化山區·蔚珍、慶州）、全北、全南光州、西海5島（白翎島·大青島，11:00起，預計1日夜解除）、鬱陵島·獨島、濟州全境（西歸浦市南部·楸子島·西歸浦市東部）。大雪注意報為鬱陵島·獨島（14:00起，01-28由警報改為注意報）、忠南（保寧島嶼，18:00起；泰安18:50起，第01-33號）、濟州山區（12-359）·濟州市中山間·西歸浦市中山間（01-9）。（全南光州大雪注意報已於18:30第01-32號解除）大雪預報（第01-4號、18:40）為忠南（泰安·唐津·瑞山·舒川·保寧·洪城西部）·全北（金堤·群山(除玉島面)）今夜18:00〜24:00、2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（全北高敞·井邑·扶安、全南光州長城）。寒流注意報為首爾·仁川（除甕津）·京畿·江原·忠南（天安·鷄龍）·忠北·慶北·世宗北部（12-355；釜山·大邱·西海5島·濟州7地區·慶南·慶北·全北部分已於01-23 10:00解除），寒流警報為江原山區·奉化山區，乾燥注意報為江原東海岸·慶北（英德·浦項·蔚珍）。首爾：晴，{time} −12°C（體感−21°C），高−6°C、低−13°C，0%。 最新氣象廳發布：第01-22號（09:30）將全南光州（新安·務安北部·務安南部）列大雪注意報，解除光州西部·長城·長興；第01-23號（10:00）解除西海5島·江原4處平地（束草·高城·襄陽·江陵）·大邱·慶北·釜山·慶南部分·全北（鎮安·長水）·全南光州·濟州7地區的寒流注意報，並變更江原（襄陽山區）寒流注意報；第01-24號（10:10）解除全南光州（羅州東南部）大雪注意報與巨文島·草島寒流注意報。第01-18號（07:30，風浪警報變更）與第01-19號（07:40，大雪注意報）為全南光州通報。 12:00 KST更新 — 氣象廳第01-25號（11:00）：鬱陵島·獨島改為大雪警報、西海5島（白翎島·大青島）·群山於青島發布強風注意報、慶北（英德·浦項·蔚珍山區）發布乾燥注意報、西海中部外側遠海風浪注意報變更。第01-26號（12:00）：解除仁川·京畿（安山·始興·金浦·平澤·華城）·西海5島（延坪島·隅島）·忠北（永同）·全南光州（光州西部·東部·潭陽·長城·和順·羅州東南部·西北部·谷城北部·南部·求禮平地·山區）強風注意報，將木浦·靈光落月面·海南北部列大雪注意報，解除全北（扶安，除位島面）大雪注意報，13:00解除西海中部前海（仁川·京畿北部前海·南部前海）風浪注意報，14:00變更東海南部前海（慶北北部前海）·東海中部前海風浪警報。 13:00 KST更新 — 氣象廳第01-27號（13:00，met:202701011300:27）：濟州山區·西歸浦市中山間（預計1日21:00〜24:00解除）、濟州市北部·濟州市中山間（預計2日21:00〜24:00解除）、全南光州南部海岸（麗水、巨文島·草島、莞島麗瑞島、黑山島·紅島。預計3日清晨03:00〜06:00解除）強風警報改為強風注意報。解除慶北（英州）·慶南（河東南部、山清北部·西南部·東南部、陜川西北部·南部）強風注意報，以及全北（高敞）·全南光州（羅州西北部）大雪注意報。15:00起變更西海南部北側內側遠海·南側內側遠海·南側外側遠海、南西海西部遠海、濟州島前海（北部·東部·西部前海）風浪注意報（預計3日清晨03:00〜06:00解除）。寒流注意報已於第01-23號（10:00）解除釜山·大邱·西海5島·濟州7地區·慶南·慶北·全北部分地區，第01-24號（10:10）解除巨文島·草島。全南大雪預報已於12:00結束。 16:00 KST更新 — 氣象廳第01-29號（16:00，met:202701011600:29）：最後的強風警報濟州（濟州市西部·東部·西歸浦市西部）改為強風注意報（預計2日21:00〜24:00解除），全國強風警報為0。解除忠南（牙山·禮山·泰安·唐津·瑞山·舒川·保寧(除島嶼)·保寧島嶼·洪城東部·西部）強風注意報。濟州島東南側內側遠海風浪警報改為風浪注意報（預計3日上午09:00〜12:00解除）。第01-28號（14:00）將鬱陵島·獨島大雪警報改為大雪注意報。大雪預報第01-3號（16:00）：忠南（泰安·唐津·瑞山·舒川·保寧·洪城西部）·全北（金堤·群山(除玉島面)）今夜18:00〜24:00，以及2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（全北高敞·井邑·扶安、全南光州長城）。 17:00 KST更新 — 氣象廳第01-30號（17:00，met:202701011700:30）：17:00起解除釜山（東部·中部·西部）、慶南（昌原·統營·泗川·巨濟·固城·南海）、全南光州（寶城·光陽·順天·長興·康津·高興北部）強風注意報。風浪注意報於17:00變更東海南部前海（慶北北部前海）·東海中部前海（預計3日21:00〜24:00解除）、19:00變更濟州島南西側內側遠海（預計3日上午09:00〜12:00解除）·南海東部中間遠海（預計3日12:00〜15:00解除），並於19:00解除南海東部前海（慶南西部南海前海·慶南中部南海前海·巨濟市東部前海）·南海西部前海風浪注意報。強風注意報持續於蔚山（02:00起，預計2日清晨03:00〜06:00解除）、江原（東海·三陟）、慶北（英德·浦項·英陽山區·奉化山區·蔚珍平地·山區、慶州）、全北、全南光州（除解除地區）、西海5島（白翎島·大青島）、鬱陵島·獨島、濟州全境（17:00時點。18:00第01-31號解除濟州山區·西歸浦市中山間·西歸浦市南部·楸子島·西歸浦市東部，其餘預計2日21:00〜24:00解除）。 18:00 KST更新 — 氣象廳第01-31號（18:00，met:202701011800:31）：18:00解除濟州山區·楸子島·西歸浦市南部·西歸浦市東部·西歸浦市中山間強風注意報，忠南（保寧島嶼，18:00；泰安於18:50第01-33號）發布大雪注意報。風浪注意報於18:00變更濟州島東南側外側遠海（預計3日午後15:00〜18:00解除），20:00變更濟州島南西側外側遠海（預計3日上午09:00〜12:00解除）·南海東部外側遠海（預計3日午後15:00〜18:00解除）。第01-32號（18:30）解除全南光州（靈岩·咸平·木浦·新安(除黑山面)·靈光(除落月面)·靈光落月面·海南北部·務安北部·南部）大雪注意報。第01-4號（18:40）大雪預報新增全南光州（咸平·靈光(除落月面)·務安北部·南部）2日上午（06:00〜12:00）。強風注意報持續於濟州市西部·東部·西歸浦市西部與濟州市北部·濟州市中山間（預計2日夜21:00〜24:00解除）、蔚山（預計2日清晨03:00〜06:00解除）、江原（東海·三陟）、慶北、全北、全南光州（除解除地區）、西海5島（白翎島·大青島）、鬱陵島·獨島。大雪注意報持續於濟州山區·濟州市中山間·西歸浦市中山間、鬱陵島·獨島、忠南（保寧島嶼，泰安18:50第01-33號）。首爾·仁川（除甕津）·京畿寒流注意報持續。'],
                ['今日首爾',
                 '元旦：休息6處 — '
                 'DDP、現代首爾、真珠屋、國立中央博物館、Leeum、MMCA首爾；白淺灘案內中心休；N首爾塔展望台1/1〜3/31休館（纜車06:00〜23:00）。開放：景福宮09:00〜17:00（入場16:00止）、德壽宮09:00〜21:00、宗廟一般參觀09:00〜17:30、Coffee '
                 'Hanyakbang 11:00〜20:00、通仁市場11:00〜16:00、COEX水族館10:00〜20:00、首爾Sky 10:30〜23:00。鍾路封閉至07:00。'],
                ['今晚與明日（六）',
                 '今晚：Seoul Light光化門18:00〜23:00、首爾廣場滑冰場至21:30、光化門市集17:30〜22:00。明日1月2日（六）：無休息、晴−4/−10°C；濟州：濟州市西部·東部·西歸浦市西部與濟州市北部·中山間強風注意報2日夜21:00〜24:00解除；蔚山強風注意報2日清晨03:00〜06:00解除（釜山已於本日17:00解除）；江原（東海·三陟及第01-34號新增區域）與慶北強風注意報2日午後15:00〜18:00解除。'],
                ['濟州・釜山 濟州巴士資訊系統公告第716號（06:00）：1100道路交通管制，漢拏雪花巴士1100·1100-1停駛至解除，240號改道和平路。',
                 '濟州：03:30濟州市·西歸浦市中山間大雪注意報（01-9）、濟州山區大雪注意報（12-359）。16:00第01-29號將最後的強風警報改為強風注意報 — 全國無強風警報。18:00第01-31號解除濟州山區·西歸浦市中山間·西歸浦市南部·楸子島·西歸浦市東部強風注意報 — 強風注意報為濟州市西部·東部·北部·中山間、西歸浦市西部（預計2日21:00〜24:00解除）。濟州機場20:00：弱雪3°C、310°18kt（陣風31kt、280°〜360°）、能見度10km以上、跑道07·25風切（METAR RKPC 011100Z），航空氣象廳機場特報3件生效中（至1日21:00：風切起飛方向·降落方向12月31日22:02起、強風12月31日21:00起）。KAC 20:20 KST：83班取消（國內79·國際4，春秋航空9C·易斯達航空ZE）、16班延誤（國內14·國際2）。仁川20:00：080°3kt、能見度10km以上、FEW 4,500ft、−7°C（METAR RKSI 011100Z），無航空氣象廳機場特報生效。金海20:00：310°7kt、CAVOK、−2°C（METAR RKPK 011100Z），無機場特報。釜山：17:00解除強風注意報（01-30）；太宗台循環巴士運行；札嘎其市場營業。 濟州巴士資訊系統公告第716號（06:00）：1100道路交通管制，漢拏雪花巴士1100·1100-1停駛至解除，240號改道和平路。']],
        'faq': [['姊妹麵條今天有開嗎？', '有。濟州姊妹麵條（#101）今天1月1日（五）09:00〜18:00營業（休息14:30〜16:10，最後點餐17:50）；下次休1月6日（三）。'],
                ['今天有休息的地方嗎？',
                 '有。今天核對的105/109處中有6處元旦休息：DDP（#13）、現代首爾（#17）、真珠屋（#53）、國立中央博物館（#66）、Leeum（#78）、MMCA首爾（#81）。白淺灘案內中心（#24）休息但村落開放；N首爾塔展望台1月1日〜3月31日休館（纜車06:00〜23:00）。其餘93處營業（6處有公告）。元日開放：景福宮09:00〜17:00、德壽宮09:00〜21:00、宗廟一般參觀09:00〜17:30。'],
                ['城山日出祭的煙火是幾點？',
                 '今天沒有煙火。第34屆城山日出祭的新年煙火已改至12月31日18:00（前夜、開幕式後）。今天1月1日是最後一天：08:00希望年糕湯分享與06:10迎日出登山取消（12月31日15:58 '
                 'KST公告，05:00〜06:00登山券領取不舉行）。其餘節目免費。'],
                ['仁川機場今天擠嗎？',
                 '仁川機場官方出發混雜預報在airport.kr每天17:00更新；沒有當天上午實測前，本頁不引用人數。即時出發·到達看板在airport.kr（仁川）與airport.co.kr（金海）。'],
                ['今天有氣象特報嗎？',
                 '今天是1月1日（五）。目前生效（氣象廳特報現況 — 第01-34號，19:30 KST發布，19:30後生效（特報現況20:00起） — 江原發布強風注意報、忠南（舒川、保寧(除島嶼)）發布大雪注意報）：全國無強風警報 — 最後的濟州（濟州市西部·東部·西歸浦市西部，預計2日21:00〜24:00解除）改為強風注意報。強風注意報：濟州市西部·東部·西歸浦市西部（16:00起）、濟州市北部·濟州市中山間（預計2日21:00〜24:00解除）、全南光州南部海岸（麗水、巨文島·草島、莞島麗瑞島、黑山島·紅島。13:00起，預計3日清晨03:00〜06:00解除）、蔚山（02:00起，預計2日清晨03:00〜06:00解除）、江原（東海·三陟及第01-34號新增的束草·高城·襄陽平地·山區，平昌·旌善·洪川·麟蹄·江陵山區，江陵平地，預計2日午後解除）、慶北（英德·浦項·英陽山區·奉化山區·蔚珍、慶州）、全北、全南光州、西海5島（白翎島·大青島）·群山於青島（11:00起，預計1日夜解除）、鬱陵島·獨島。（濟州山區·西歸浦市中山間·西歸浦市南部·楸子島·西歸浦市東部已於18:00第01-31號解除）大雪注意報：鬱陵島·獨島（14:00起，01-28由警報改為注意報）、忠南（保寧島嶼，18:00起，第01-31號；泰安18:50起，第01-33號；舒川·保寧(除島嶼)於19:30第01-34號）、濟州山區·濟州市中山間·西歸浦市中山間（第01-9號03:30起、第12-359號12月31日17:00起）。（全南光州大雪注意報已於18:30第01-32號解除）大雪預備特報（第01-3號·第01-4號）：忠南（唐津·瑞山·洪城西部）·全北（金堤·群山）今夜18:00〜24:00、2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（忠南·忠北·全北·大田·世宗、全北高敞·井邑·扶安、全南光州長城、全南光州咸平·靈光(除落月面)·務安北部·南部）。泰安於18:50（第01-33號）、舒川·保寧(除島嶼)於19:30（第01-34號）移出大雪預備特報。寒流警報：江原山區（三陟·高城·洪川·楊口）、慶北奉化山區。寒流注意報：首爾·仁川（除甕津）·京畿、江原（太白·寧越·橫城·原州·鐵原·華川·春川、東海·束草·襄陽山區、平昌、江陵山區、旌善、洪川平地、楊口平地、麟蹄）、忠南（天安·鷄龍）、忠北、慶北（尚州·聞慶·醴泉·英州·義城·青松·安東·英陽·奉化平地·蔚珍山區）、世宗北部。乾燥注意報：江原東海岸（東海·三陟·束草·高城·襄陽·江陵）、慶北（英德·浦項·蔚珍）。18:00第01-31號變更·解除：解除濟州山區·楸子島·西歸浦市南部·東部·中山間強風注意報（18:00），忠南（保寧島嶼，18:00；泰安於18:50第01-33號）發布大雪注意報，風浪注意報於濟州島東南側外側遠海（18:00）·濟州島南西側外側遠海·南海東部外側遠海（20:00）變更。18:30第01-32號解除全南光州大雪注意報，18:50第01-33號對忠南（泰安）發布大雪注意報。17:00第01-30號變更·解除：解除釜山·慶南（昌原·統營·泗川·巨濟·固城·南海）·全南光州（寶城·光陽·順天·長興·康津·高興北部）強風注意報（17:00）；東海南部前海（慶北北部前海）·東海中部前海風浪注意報變更（17:00，預計3日21:00〜24:00解除）；濟州島南西側內側遠海風浪注意報變更（19:00，預計3日上午09:00〜12:00解除）；南海東部中間遠海風浪注意報變更（19:00，預計3日12:00〜15:00解除）；南海東部前海（慶南西部南海前海·慶南中部南海前海·巨濟市東部前海）·南海西部前海風浪注意報解除（19:00）。16:00第01-29號變更·解除：最後的強風警報濟州（濟州市西部·東部·西歸浦市西部）改為強風注意報；解除忠南（牙山·禮山·泰安·唐津·瑞山·舒川·保寧(除島嶼)·保寧島嶼·洪城東部·西部）強風注意報；濟州島東南側內側遠海風浪警報改為注意報。第01-28號（14:00）鬱陵島·獨島大雪警報改為注意報。13:00第01-27號變更·解除：濟州山區·濟州市北部·濟州市中山間·西歸浦市中山間與全南光州南部海岸（麗水·巨文島·草島·莞島麗瑞島·黑山島·紅島）強風警報改為強風注意報；解除慶北（英州）·慶南（河東南部、山清北部·西南部·東南部、陜川西北部·南部）強風注意報；解除全北（高敞）·全南光州（羅州西北部）大雪注意報。此前：第01-26號（12:00）解除仁川·京畿5市·延坪島·隅島·忠北永同·全南光州各郡強風注意報，將木浦·靈光落月面·海南北部列大雪注意報，解除全北（扶安，除位島面）大雪注意報。寒流注意報已於第01-23號（10:00）解除釜山·大邱·西海5島·濟州7地區·慶南·慶北·全北部分地區，這些地區目前不在寒流注意報範圍內。']],
        'city': [['What to wear',
                  '{time} −12°C（體感−21°C）、西北風20km/h、晴：厚外套、手套、圍巾與防滑鞋。今天晴，高−6°C、低−13°C，降水0%。週六大致晴朗−4/−10°C。']],
        'src': [['Apple Weather',
                 ['{src_short}, {time}',
                  'Apple Weather',
                  'https://developer.apple.com/weatherkit/data-source-attribution/',
                  '首爾今天（1月1日）預報：晴，高−6°C、低−13°C，降水機率0%；{time} −12°C（體感−21°C）、西北風20km/h；週六大致晴朗−4/−10°C']]]},
 'cn': {'for': '2027-01-01',
        'calm': False,
        'title': '1/1(周五)元旦：6处休息·105/109已核对，济州大雪强风',
        'desc': '元旦1月1日（周五）：核对的105/109处有6处休息（DDP、现代首尔、真珠屋、国立中央博物馆、Leeum、MMCA首尔），93处营业、6处有公告。济州中山间大雪注意报03:30。',
        'h1': '首尔，{cjk_day}：元旦 — 6处休息，105/109已核对',
        'badge': '今日 — 元旦 · 105/109已核对：休息6·营业93·公告6·每周4 · 19:30第01-34号（19:30发布·19:30后生效，特报现况20:00起）：江原（束草·高城·襄阳平地·山区，平昌·旌善·洪川·麟蹄·江陵山区，江陵平地；预计2日午后15〜18时解除）发布强风注意报、忠南（舒川、保宁(除岛屿)，19:30发布）发布大雪注意报 · 大雪注意报：忠南（舒川·保宁(除岛屿)·泰安18:50·保宁岛屿18:00）·济州（03:30·12-359）·郁陵岛·独岛 · 强风注意报：济州市西部·北部·东部·中山间、西归浦市西部（预计2日夜21:00〜24:00解除）、蔚山、江原（东海·三陟＋19:30新增）、庆北、全北、全南光州、西海5岛、郁陵岛·独岛（16:00起全国无强风警报） · 寒潮注意报：首尔·仁川（除瓮津）·京畿·江原·忠南·忠北·庆北部分（釜山·济州于01-23解除）',
        'sub': '2027年1月1日（周五·元旦），{time} KST 核对。今天核对105/109处：营业93、有公告6、休息6（其余4处每周核对）。今天休息：DDP（#13）、现代首尔（#17）、真珠屋（#53）、国立中央博物馆（#66）、Leeum（#78）、MMCA首尔（#81）；白浅滩案内中心（#24）休息但村落开放；N首尔塔展望台今起休馆至3月31日（缆车06:00〜23:00运行）；光化门Lounge休馆。今天开放：景福宫09:00〜17:00（入场16:00止）、德寿宫09:00〜21:00、宗庙公休日一般参观09:00〜17:30（入场16:30止）、Coffee Hanyakbang 11:00〜20:00、大成排骨11:00〜21:00、通仁市场（便当咖啡11:00〜16:00）、Onion安国09:00〜22:00、Del Mondo 06:00〜24:00、首尔Sky 10:30〜23:00、COEX水族馆10:00〜20:00、城山日出峰06:00〜18:00（售票至17:00）、万丈窟09:00〜17:00、姊妹面条09:00〜18:00（最后点餐17:50）。城山日出峰的第34届城山日出节今天最后一天：08:00希望年糕汤分享与06:10迎日出登山取消（登山取消公告为12月31日15:58 KST，05:00〜06:00登山券领取亦不举行），其余免费。昨晚普信阁跨年钟（23:15〜00:25）的钟路封闭持续到今天07:00。首尔交通公社公告1月4日08:00首尔站（4号线）、14:00市厅（2号线）集会；昨晚惠化站公告已过。天气（{time} KST 气象厅特报现况，第01-34号·19:30发布·19:30后生效（特报现况20:00起） — 江原发布强风注意报、忠南（舒川、保宁(除岛屿)）发布大雪注意报）：19:30第01-34号（19:30发布·19:30后生效，特报现况20:00起）对江原（束草·高城·襄阳平地·山区，平昌·旌善·洪川·麟蹄·江陵山区，江陵平地。预计2日午后15:00〜18:00解除）发布强风注意报、忠南（舒川、保宁(除岛屿)）发布大雪注意报。18:00第01-31号解除济州山区·楸子岛·西归浦市南部·东部·中山间强风注意报（18:00），忠南（保宁岛屿，18:00；泰安于18:50第01-33号）发布大雪注意报，风浪注意报于济州岛东南侧外侧远海（18:00）·济州岛南西侧外侧远海·南海东部外侧远海（20:00）变更。18:30第01-32号解除全南光州（灵岩·咸平·木浦·新安(除黑山面)·灵光(除落月面)·灵光落月面·海南北部·务安北部·南部）大雪注意报。17:00第01-30号解除釜山（东部·中部·西部）·庆南（昌原·统营·泗川·巨济·固城·南海）·全南光州（宝城·光阳·顺天·长兴·康津·高兴北部）强风注意报（另变更风浪注意报）。16:00第01-29号将最后的强风警报济州市西部·东部·西归浦市西部（12月31日22:00起，预计2日21:00〜24:00解除，第12-362号）改为强风注意报，全国已无强风警报。16:00第01-29号解除忠南（牙山·礼山·泰安·唐津·瑞山·舒川·保宁(除岛屿)·保宁岛屿·洪城东部·西部）强风注意报，并将济州岛东南侧内侧远海风浪警报改为风浪注意报（预计3日上午09:00〜12:00解除）。13:00第01-27号已将济州山区·济州市北部·济州市中山间·西归浦市中山间与全南光州南部海岸（丽水、巨文岛·草岛、莞岛丽瑞岛、黑山岛·红岛）强风警报改为强风注意报。强风注意报生效中：济州市西部·东部·西归浦市西部（16:00起，预计2日21:00〜24:00解除，第12-362号）、济州市北部·济州市中山间（13:00起，预计2日21:00〜24:00解除） — 济州山区·西归浦市中山间·西归浦市南部·楸子岛·西归浦市东部已于18:00第01-31号解除 — 全南光州南部海岸（13:00起，预计3日清晨03:00〜06:00解除）、蔚山（02:00起，预计2日清晨03:00〜06:00解除，第12-363号）、江原（东海·三陟，平地·山区，06:00起，预计2日午后15:00〜18:00解除，第01-15号；19:30第01-34号新增束草·高城·襄阳平地·山区，平昌·旌善·洪川·麟蹄·江陵山区，江陵平地）、庆北（英德·浦项·英阳山区·奉化山区·蔚珍平地·山区、庆州，01:00起，预计2日午后解除）、全北（高敞·金堤·井邑·扶安(除位岛面)·群山(除玉岛面)·群山於青岛，12月31日19:00起，预计1日夜解除）、全南光州（宝城·光阳·顺天·长兴·康津·灵岩·咸平·木浦·新安(除黑山面)·珍岛·灵光(除落月面)·灵光落月面·高兴南部·海南北部·南部·莞岛(除丽瑞岛)·务安北部·南部，预计1日夜解除）、西海5岛（白翎岛·大青岛，11:00起，预计1日夜解除）、郁陵岛·独岛（01:00起，预计3日夜解除）。13:00第01-27号解除庆北（英州）·庆南（河东南部、山清北部·西南部·东南部、陕川西北部·南部）强风注意报。大雪注意报为郁陵岛·独岛（14:00起，第01-28号由警报改为注意报）、忠南（保宁岛屿，18:00起，第01-31号；泰安18:50起，第01-33号；舒川·保宁(除岛屿)于19:30第01-34号）、济州山区（12月31日17:00起，第12-359号）·济州市中山间·西归浦市中山间（03:30起，第01-9号）。18:30第01-32号解除全南光州（木浦·灵光落月面·海南北部12:00起、新安(除黑山面)·务安北部·南部09:30起、灵岩09:00起、咸平·灵光(除落月面)05:10起）大雪注意报。13:00第01-27号解除全北（高敞）·全南光州（罗州西北部）大雪注意报。大雪预备特报（第01-3号·第01-4号）为忠南（唐津·瑞山·洪城西部）·全北（金堤·群山(除玉岛面)）今夜18:00〜24:00，2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（忠南·忠北·全北·大田·世宗、全北高敞·井邑·扶安、全南光州长城、全南光州咸平·灵光(除落月面)·务安北部·南部）。泰安于18:50（第01-33号）、舒川·保宁(除岛屿)于19:30（第01-34号）移出大雪预备特报。寒潮警报为江原山区（三陟·高城·洪川·杨口）·奉化山区；寒潮注意报为首尔·仁川（除瓮津）·京畿·江原（太白·宁越·横城·原州·铁原·华川·春川、东海·束草·襄阳山区、平昌·江陵山区·旌善·洪川平地·杨口平地·麟蹄）·忠南（天安·鸡龙）·忠北·庆北（尚州·闻庆·醴泉·英州·义城·青松·安东·英阳·奉化平地·蔚珍山区）·世宗北部（第12-355号；釜山·大邱·西海5岛·济州7个地区·庆南·庆北·全北部分地区已于第01-23号10:00解除）。干燥注意报为江原东海岸·庆北（英德·浦项·蔚珍）。首尔晴朗，{time} −12°C（体感−21°C）、西北风20km/h、湿度52%；今天晴朗，高−6°C、低−13°C，无降水；2日大致晴朗−4/−10°C。 最新气象厅发布：第01-22号（09:30）将全南光州（新安·务安北部·务安南部）列大雪注意报，解除光州西部·长城·长兴；第01-23号（10:00）解除西海5岛·江原4处平地（束草·高城·襄阳·江陵）·大邱·庆北·釜山·庆南部分·全北（镇安·长水）·全南光州·济州7个地区的寒潮注意报，并变更江原（襄阳山区）寒潮注意报；第01-24号（10:10）解除全南光州（罗州东南部）大雪注意报与巨文岛·草岛寒潮注意报。第01-18号（07:30，风浪警报变更）与第01-19号（07:40，大雪注意报）为全南光州通报。 12:00 KST更新 — 气象厅第01-25号（11:00）：郁陵岛·独岛改为大雪警报、西海5岛（白翎岛·大青岛）·群山於青岛发布强风注意报、庆北（英德·浦项·蔚珍山区）发布干燥注意报、西海中部外侧远海风浪注意报变更。第01-26号（12:00）：解除仁川·京畿（安山·始兴·金浦·平泽·华城）·西海5岛（延坪岛·隅岛）·忠北（永同）·全南光州（光州西部·东部·潭阳·长城·和顺·罗州东南部·西北部·谷城北部·南部·求礼平地·山区）强风注意报，将木浦·灵光落月面·海南北部列大雪注意报，解除全北（扶安，除位岛面）大雪注意报，13:00解除西海中部前海（仁川·京畿北部前海·南部前海）风浪注意报，14:00变更东海南部前海（庆北北部前海）·东海中部前海风浪警报。 13:00 KST更新 — 气象厅第01-27号（13:00，met:202701011300:27）：济州山区·西归浦市中山间（预计1日21:00〜24:00解除）、济州市北部·济州市中山间（预计2日21:00〜24:00解除）、全南光州南部海岸（丽水、巨文岛·草岛、莞岛丽瑞岛、黑山岛·红岛。预计3日清晨03:00〜06:00解除）强风警报改为强风注意报。解除庆北（英州）·庆南（河东南部、山清北部·西南部·东南部、陕川西北部·南部）强风注意报，以及全北（高敞）·全南光州（罗州西北部）大雪注意报。15:00起变更西海南部北侧内侧远海·南侧内侧远海·南侧外侧远海、南海西部西部远海、济州岛前海（北部·东部·西部前海）风浪注意报（预计3日清晨03:00〜06:00解除）。寒潮注意报已于第01-23号（10:00）解除釜山·大邱·西海5岛·济州7个地区·庆南·庆北·全北部分地区，第01-24号（10:10）解除巨文岛·草岛。全南大雪预报已于12:00结束。 16:00 KST更新 — 气象厅第01-29号（16:00，met:202701011600:29）：最后的强风警报济州（济州市西部·东部·西归浦市西部）改为强风注意报（预计2日21:00〜24:00解除），全国强风警报为0。解除忠南（牙山·礼山·泰安·唐津·瑞山·舒川·保宁(除岛屿)·保宁岛屿·洪城东部·西部）强风注意报。济州岛东南侧内侧远海风浪警报改为风浪注意报（预计3日上午09:00〜12:00解除）。第01-28号（14:00）将郁陵岛·独岛大雪警报改为大雪注意报。大雪预报第01-3号（16:00）：忠南（泰安·唐津·瑞山·舒川·保宁·洪城西部）·全北（金堤·群山(除玉岛面)）今夜18:00〜24:00，以及2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（全北高敞·井邑·扶安、全南光州长城）。 17:00 KST更新 — 气象厅第01-30号（17:00，met:202701011700:30）：17:00起解除釜山（东部·中部·西部）、庆南（昌原·统营·泗川·巨济·固城·南海）、全南光州（宝城·光阳·顺天·长兴·康津·高兴北部）强风注意报。风浪注意报于17:00变更东海南部前海（庆北北部前海）·东海中部前海（预计3日21:00〜24:00解除）、19:00变更济州岛南西侧内侧远海（预计3日上午09:00〜12:00解除）·南海东部中间远海（预计3日12:00〜15:00解除），并于19:00解除南海东部前海（庆南西部南海前海·庆南中部南海前海·巨济市东部前海）·南海西部前海风浪注意报。强风注意报持续于蔚山（02:00起，预计2日清晨03:00〜06:00解除）、江原（东海·三陟）、庆北（英德·浦项·英阳山区·奉化山区·蔚珍平地·山区、庆州）、全北、全南光州（除解除地区）、西海5岛（白翎岛·大青岛）、郁陵岛·独岛、济州全境（17:00时点。18:00第01-31号解除济州山区·西归浦市中山间·西归浦市南部·楸子岛·西归浦市东部，其余预计2日21:00〜24:00解除）。 18:00 KST更新 — 气象厅第01-31号（18:00，met:202701011800:31）：18:00解除济州山区·楸子岛·西归浦市南部·西归浦市东部·西归浦市中山间强风注意报，忠南（保宁岛屿，18:00；泰安于18:50第01-33号）发布大雪注意报。风浪注意报于18:00变更济州岛东南侧外侧远海（预计3日午后15:00〜18:00解除），20:00变更济州岛南西侧外侧远海（预计3日上午09:00〜12:00解除）·南海东部外侧远海（预计3日午后15:00〜18:00解除）。第01-32号（18:30）解除全南光州（灵岩·咸平·木浦·新安(除黑山面)·灵光(除落月面)·灵光落月面·海南北部·务安北部·南部）大雪注意报。第01-4号（18:40）大雪预报新增全南光州（咸平·灵光(除落月面)·务安北部·南部）2日上午（06:00〜12:00）。强风注意报持续于济州市西部·东部·西归浦市西部与济州市北部·济州市中山间（预计2日夜21:00〜24:00解除）、蔚山（预计2日清晨03:00〜06:00解除）、江原（东海·三陟）、庆北、全北、全南光州（除解除地区）、西海5岛（白翎岛·大青岛）、郁陵岛·独岛。大雪注意报持续于济州山区·济州市中山间·西归浦市中山间、郁陵岛·独岛、忠南（保宁岛屿，泰安18:50第01-33号）。首尔·仁川（除瓮津）·京畿寒潮注意报持续。 19:30 KST更新 — 气象厅第01-34号（19:30，met:202701011930:34；特报现况20:00起生效）：对江原（束草·高城·襄阳平地·山区，平昌·旌善·洪川·麟蹄·江陵山区，江陵平地。预计2日午后15:00〜18:00解除）发布强风注意报、忠南（舒川、保宁(除岛屿)）发布大雪注意报；舒川·保宁(除岛屿)移出大雪预备特报（泰安已于18:50第01-33号移出）。大雪预备特报今夜18:00〜24:00为忠南（唐津·瑞山·洪城西部）·全北（金堤·群山(除玉岛面)），2日清晨·上午为忠南·忠北·全北·大田·世宗，2日上午另含全南光州（咸平·灵光(除落月面)·务安北部·南部）·全北（高敞·井邑·扶安(除位岛面)）·全南光州（长城）。强风注意报持续于济州市西部·东部·西归浦市西部与济州市北部·济州市中山间（预计2日夜21:00〜24:00解除）、蔚山（预计2日清晨03:00〜06:00解除）、江原（东海·三陟及19:30新增区域）、庆北、全北、全南光州（除解除地区）、西海5岛（白翎岛·大青岛）、郁陵岛·独岛。大雪注意报持续于济州山区·济州市中山间·西归浦市中山间、郁陵岛·独岛、忠南（泰安·舒川·保宁(除岛屿)·保宁岛屿）。首尔·仁川（除瓮津）·京畿寒潮注意报持续。',
        'status_b': '今天1月1日（周五·元旦）：105/109确认 — 营业93、有公告6、休息6（其余4处每周核对）。休息：DDP、现代首尔、真珠屋、国立中央博物馆、Leeum、MMCA首尔，白浅滩案内中心；N首尔塔展望台今起至3月31日休馆（缆车06:00〜23:00）。开放：景福宫09:00〜17:00（入场16:00止）、德寿宫09:00〜21:00、宗庙一般参观09:00〜17:30、Coffee Hanyakbang 11:00〜20:00、通仁市场·便当咖啡11:00〜16:00、COEX水族馆10:00〜20:00、首尔Sky 10:30〜23:00、城山日出峰06:00〜18:00、万丈窟09:00〜17:00。城山日出节最后一天：08:00年糕汤分享、06:10迎日出登山取消（12月31日15:58 KST公告）。钟路封闭至07:00。天气：19:30第01-34号（19:30发布·19:30后生效，特报现况20:00起）对江原（束草·高城·襄阳平地·山区，平昌·旌善·洪川·麟蹄·江陵山区，江陵平地。预计2日午后15:00〜18:00解除）发布强风注意报、忠南（舒川、保宁(除岛屿)）发布大雪注意报。18:00第01-31号解除济州山区·楸子岛·西归浦市南部·东部·中山间强风注意报（18:00），忠南（保宁岛屿，18:00；泰安于18:50第01-33号）发布大雪注意报，风浪注意报于济州岛东南侧外侧远海（18:00）·济州岛南西侧外侧远海·南海东部外侧远海（20:00）变更。18:30第01-32号解除全南光州（灵岩·咸平·木浦·新安(除黑山面)·灵光(除落月面)·灵光落月面·海南北部·务安北部·南部）大雪注意报。17:00第01-30号解除釜山·庆南（昌原·统营·泗川·巨济·固城·南海）·全南光州（宝城·光阳·顺天·长兴·康津·高兴北部）强风注意报（风浪注意报亦于17:00·19:00变更·解除）。16:00第01-29号将最后的强风警报济州（济州市西部·东部·西归浦市西部）改为强风注意报 — 全国无强风警报。解除忠南（牙山·礼山·泰安·唐津·瑞山·舒川·保宁·洪城）强风注意报。强风注意报：济州市西部·东部·西归浦市西部（16:00起，2日夜解除）、济州市北部·济州市中山间（13:00起，2日夜解除）、全南光州南部海岸（13:00起，3日清晨解除）、蔚山（02:00起，2日清晨解除）、江原东海·三陟（06:00起，2日午后解除）及19:30第01-34号新增的束草·高城·襄阳平地·山区，平昌·旌善·洪川·麟蹄·江陵山区，江陵平地、庆北（英德·浦项·英阳山区·奉化山区·蔚珍、庆州）、全北、全南光州、西海5岛（白翎岛·大青岛，11:00起）、郁陵岛·独岛。大雪注意报：郁陵岛·独岛（14:00起，01-28由警报改为注意报）、忠南（保宁岛屿，18:00起；泰安18:50起，第01-33号；舒川·保宁(除岛屿)于19:30第01-34号）、济州山区（12月31日17:00起）·济州市·西归浦市中山间（03:30起）。大雪预备特报：忠南（唐津·瑞山·洪城西部）·全北（金堤·群山）今夜18:00〜24:00、2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（忠南·忠北·全北·大田·世宗、全北高敞·井邑·扶安、全南光州长城、全南光州咸平·灵光(除落月面)·务安北部·南部）。泰安于18:50（第01-33号）、舒川·保宁(除岛屿)于19:30（第01-34号）移出大雪预备特报。寒潮警报：江原山区·奉化山区。寒潮注意报：首尔·仁川（除瓮津）·京畿·江原·忠南（天安·鸡龙）·忠北·庆北·世宗北部（釜山·大邱·济州·西海5岛·庆南·庆北·全北部分于01-23解除）。干燥注意报：江原东海岸·庆北（英德·浦项·蔚珍）。首尔晴，{time} −12°C（体感−21°C），高−6°C、低−13°C，无降水。 最新气象厅发布：第01-22号（09:30）将全南光州（新安·务安北部·务安南部）列大雪注意报，解除光州西部·长城·长兴；第01-23号（10:00）解除西海5岛·江原4处平地（束草·高城·襄阳·江陵）·大邱·庆北·釜山·庆南部分·全北（镇安·长水）·全南光州·济州7个地区的寒潮注意报，并变更江原（襄阳山区）寒潮注意报；第01-24号（10:10）解除全南光州（罗州东南部）大雪注意报与巨文岛·草岛寒潮注意报。第01-18号（07:30，风浪警报变更）与第01-19号（07:40，大雪注意报）为全南光州通报。 12:00 KST更新 — 气象厅第01-25号（11:00）：郁陵岛·独岛改为大雪警报、西海5岛（白翎岛·大青岛）·群山於青岛发布强风注意报、庆北（英德·浦项·蔚珍山区）发布干燥注意报、西海中部外侧远海风浪注意报变更。第01-26号（12:00）：解除仁川·京畿（安山·始兴·金浦·平泽·华城）·西海5岛（延坪岛·隅岛）·忠北（永同）·全南光州（光州西部·东部·潭阳·长城·和顺·罗州东南部·西北部·谷城北部·南部·求礼平地·山区）强风注意报，将木浦·灵光落月面·海南北部列大雪注意报，解除全北（扶安，除位岛面）大雪注意报，13:00解除西海中部前海（仁川·京畿北部前海·南部前海）风浪注意报，14:00变更东海南部前海（庆北北部前海）·东海中部前海风浪警报。 13:00 KST更新 — 气象厅第01-27号（13:00，met:202701011300:27）：济州山区·西归浦市中山间（预计1日21:00〜24:00解除）、济州市北部·济州市中山间（预计2日21:00〜24:00解除）、全南光州南部海岸（丽水、巨文岛·草岛、莞岛丽瑞岛、黑山岛·红岛。预计3日清晨03:00〜06:00解除）强风警报改为强风注意报。解除庆北（英州）·庆南（河东南部、山清北部·西南部·东南部、陕川西北部·南部）强风注意报，以及全北（高敞）·全南光州（罗州西北部）大雪注意报。15:00起变更西海南部北侧内侧远海·南侧内侧远海·南侧外侧远海、南海西部西部远海、济州岛前海（北部·东部·西部前海）风浪注意报（预计3日清晨03:00〜06:00解除）。寒潮注意报已于第01-23号（10:00）解除釜山·大邱·西海5岛·济州7个地区·庆南·庆北·全北部分地区，第01-24号（10:10）解除巨文岛·草岛。全南大雪预报已于12:00结束。 16:00 KST更新 — 气象厅第01-29号（16:00，met:202701011600:29）：最后的强风警报济州（济州市西部·东部·西归浦市西部）改为强风注意报（预计2日21:00〜24:00解除），全国强风警报为0。解除忠南（牙山·礼山·泰安·唐津·瑞山·舒川·保宁(除岛屿)·保宁岛屿·洪城东部·西部）强风注意报。济州岛东南侧内侧远海风浪警报改为风浪注意报（预计3日上午09:00〜12:00解除）。第01-28号（14:00）将郁陵岛·独岛大雪警报改为大雪注意报。大雪预报第01-3号（16:00）：忠南（泰安·唐津·瑞山·舒川·保宁·洪城西部）·全北（金堤·群山(除玉岛面)）今夜18:00〜24:00，以及2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（全北高敞·井邑·扶安、全南光州长城）。 17:00 KST更新 — 气象厅第01-30号（17:00，met:202701011700:30）：17:00起解除釜山（东部·中部·西部）、庆南（昌原·统营·泗川·巨济·固城·南海）、全南光州（宝城·光阳·顺天·长兴·康津·高兴北部）强风注意报。风浪注意报于17:00变更东海南部前海（庆北北部前海）·东海中部前海（预计3日21:00〜24:00解除）、19:00变更济州岛南西侧内侧远海（预计3日上午09:00〜12:00解除）·南海东部中间远海（预计3日12:00〜15:00解除），并于19:00解除南海东部前海（庆南西部南海前海·庆南中部南海前海·巨济市东部前海）·南海西部前海风浪注意报。强风注意报持续于蔚山（02:00起，预计2日清晨03:00〜06:00解除）、江原（东海·三陟）、庆北（英德·浦项·英阳山区·奉化山区·蔚珍平地·山区、庆州）、全北、全南光州（除解除地区）、西海5岛（白翎岛·大青岛）、郁陵岛·独岛、济州全境（17:00时点。18:00第01-31号解除济州山区·西归浦市中山间·西归浦市南部·楸子岛·西归浦市东部，其余预计2日21:00〜24:00解除）。 18:00 KST更新 — 气象厅第01-31号（18:00，met:202701011800:31）：18:00解除济州山区·楸子岛·西归浦市南部·西归浦市东部·西归浦市中山间强风注意报，忠南（保宁岛屿，18:00；泰安于18:50第01-33号）发布大雪注意报。风浪注意报于18:00变更济州岛东南侧外侧远海（预计3日午后15:00〜18:00解除），20:00变更济州岛南西侧外侧远海（预计3日上午09:00〜12:00解除）·南海东部外侧远海（预计3日午后15:00〜18:00解除）。第01-32号（18:30）解除全南光州（灵岩·咸平·木浦·新安(除黑山面)·灵光(除落月面)·灵光落月面·海南北部·务安北部·南部）大雪注意报。第01-4号（18:40）大雪预报新增全南光州（咸平·灵光(除落月面)·务安北部·南部）2日上午（06:00〜12:00）。强风注意报持续于济州市西部·东部·西归浦市西部与济州市北部·济州市中山间（预计2日夜21:00〜24:00解除）、蔚山（预计2日清晨03:00〜06:00解除）、江原（东海·三陟）、庆北、全北、全南光州（除解除地区）、西海5岛（白翎岛·大青岛）、郁陵岛·独岛。大雪注意报持续于济州山区·济州市中山间·西归浦市中山间、郁陵岛·独岛、忠南（保宁岛屿，泰安18:50第01-33号）。首尔·仁川（除瓮津）·京畿寒潮注意报持续。 19:30 KST更新 — 气象厅第01-34号（19:30，met:202701011930:34；特报现况20:00起生效）：对江原（束草·高城·襄阳平地·山区，平昌·旌善·洪川·麟蹄·江陵山区，江陵平地。预计2日午后15:00〜18:00解除）发布强风注意报、忠南（舒川、保宁(除岛屿)）发布大雪注意报；舒川·保宁(除岛屿)移出大雪预备特报（泰安已于18:50第01-33号移出）。大雪预备特报今夜18:00〜24:00为忠南（唐津·瑞山·洪城西部）·全北（金堤·群山(除玉岛面)），2日清晨·上午为忠南·忠北·全北·大田·世宗，2日上午另含全南光州（咸平·灵光(除落月面)·务安北部·南部）·全北（高敞·井邑·扶安(除位岛面)）·全南光州（长城）。强风注意报持续于济州市西部·东部·西归浦市西部与济州市北部·济州市中山间（预计2日夜21:00〜24:00解除）、蔚山（预计2日清晨03:00〜06:00解除）、江原（东海·三陟及19:30新增区域）、庆北、全北、全南光州（除解除地区）、西海5岛（白翎岛·大青岛）、郁陵岛·独岛。大雪注意报持续于济州山区·济州市中山间·西归浦市中山间、郁陵岛·独岛、忠南（泰安·舒川·保宁(除岛屿)·保宁岛屿）。首尔·仁川（除瓮津）·京畿寒潮注意报持续。',
        'status_rows': [['今日 1/1（周五）',
                         '今天1/1（周五·元旦）：105/109确认 — 营业93·公告6·休息6（DDP·现代首尔·真珠屋·国立中央博物馆·Leeum·MMCA首尔），每周4。白浅滩案内中心休息；N首尔塔展望台1/1〜3/31休馆。城山日出节最后一天：08:00年糕汤分享、06:10迎日出登山取消。钟路封闭至07:00。19:30第01-34号：对江原（束草·高城·襄阳平地·山区，平昌·旌善·洪川·麟蹄·江陵山区，江陵平地；预计2日午后15:00〜18:00解除）发布强风注意报、忠南（舒川、保宁(除岛屿)）发布大雪注意报（19:30发布·19:30后生效，特报现况20:00起）。18:00第01-31号：解除济州山区·楸子岛·西归浦市南部·东部·中山间强风注意报（18:00），忠南（保宁岛屿，18:00；泰安于18:50第01-33号）发布大雪注意报，风浪变更（济州岛东南侧外侧18:00、济州岛南西·南海东部外侧20:00）。18:30第01-32号：解除全南光州大雪注意报。17:00第01-30号：解除釜山·庆南（昌原·统营·泗川·巨济·固城·南海）·全南光州（宝城·光阳·顺天·长兴·康津·高兴北部）强风注意报（17:00）。16:00第01-29号：最后的强风警报（济州市西部·东部·西归浦市西部）改强风注意报（2日夜解除）— 全国无强风警报；解除忠南强风注意报。13:00第01-27号：济州山区·济州市北部·中山间·西归浦市中山间与丽水·巨文岛·草岛·莞岛丽瑞岛·黑山岛·红岛强风警报改强风注意报。01-28 14:00 郁陵岛·独岛大雪警报→注意报。03:30济州市·西归浦市中山间大雪注意报（01-9）、济州山区大雪注意报（12-359）、郁陵岛·独岛大雪注意报（14:00）、忠南（保宁岛屿，18:00，01-31；泰安18:50第01-33号；舒川·保宁(除岛屿)19:30第01-34号；全南光州已于18:30第01-32号解除）、釜山于17:00解除强风注意报（01-30），蔚山自02:00起强风注意报（12-363），寒潮注意报为首尔·仁川（除瓮津）·京畿·江原·忠北·庆北部分（釜山·济州于01-23解除，12-355）。'],
                        ['明日 1/2（周六）',
                         '无休息·周末营业。晴−4/−10°C。济州：强风注意报（济州市西部·东部·西归浦市西部于16:00由警报改为注意报，济州市北部·中山间亦同）预计2日夜21:00〜24:00解除；济州山区·楸子岛·西归浦市南部·东部·中山间已于本日18:00解除（01-31）。蔚山强风注意报2日清晨03:00〜06:00解除（釜山已于本日17:00解除）；江原（东海·三陟及第01-34号新增区域）与庆北强风注意报2日午后15:00〜18:00解除。'],
                        ['首尔天气',
                         '今天首尔：晴，{time} −12°C（体感−21°C）、西北风20km/h、湿度52%；晴，高−6°C、低−13°C、降水0%；日出07:46、日落17:24'],
                        ['1/1（周五）〜1/7（周四）',
                         '1/2（周六）：无休息。1/3（周日）：周日公休6处（#1·10·39·49·53·102）。1/4（周一）：#35·41·61·78＋通仁市场便当咖啡（首尔站08:00、市厅14:00集会）。1/5（周二）：#14·22·67。1/6（周三）：#96·101。1/7（周四）：无休息。']],
        'go_h': '今日营业时间与本周预告',
        'go_lead': '1月1日（周五·元旦）：核对的105/109处中6处休息，营业93、公告6、每周4 — 景福宫、德寿宫、宗庙开放，N首尔塔展望台休馆至3月31日。',
        'go': [['今日1月1日（周五）',
                '元旦休息6处：DDP（#13）、现代首尔（#17）、真珠屋（#53）、国立中央博物馆（#66）、Leeum（#78）、MMCA首尔（#81）。白浅滩案内中心（#24，村落开放）与N首尔塔展望台（1/1〜3/31休馆，缆车今日06:00〜23:00）亦休。开放：景福宫09:00〜17:00（入场16:00止）、德寿宫09:00〜21:00、宗庙一般参观09:00〜17:30（入场16:30止）、Coffee '
                'Hanyakbang 11:00〜20:00、大成排骨11:00〜21:00、通仁市场与便当咖啡11:00〜16:00、Onion安国09:00〜22:00、Del Mondo '
                '06:00〜24:00、首尔Sky 10:30〜23:00、COEX水族馆10:00〜20:00、万善Hof '
                '12:00〜05:00。钟路于跨年钟后封闭至07:00。首尔交通公社：1月4日08:00首尔站（4号线）、14:00市厅（2号线）。'],
               ['首都圈与全国：特报现况',
                '{time} KST气象厅特报（第01-31号，18:00发布，18:00后生效 — 风浪变更20:00，18:30第01-32号解除全南光州大雪注意报）：全国无强风警报。18:00第01-31号解除济州山区·楸子岛·西归浦市南部·东部·中山间强风注意报，忠南（保宁岛屿，18:00；泰安于18:50第01-33号）发布大雪注意报，风浪注意报于济州岛东南侧外侧远海（18:00）·济州岛南西侧外侧远海·南海东部外侧远海（20:00）变更。18:30第01-32号解除全南光州（灵岩·咸平·木浦·新安(除黑山面)·灵光(除落月面)·灵光落月面·海南北部·务安北部·南部）大雪注意报。强风注意报：济州市西部·东部·西归浦市西部（12月31日22:00起，16:00改为注意报，预计2日21:00〜24:00解除）、济州市北部·济州市中山间（13:00起，预计2日21:00〜24:00解除）、全南光州南部海岸（丽水·巨文岛·草岛·莞岛丽瑞岛·黑山岛·红岛，13:00起，预计3日清晨03:00〜06:00解除）、蔚山（02:00起，预计2日清晨03:00〜06:00解除）、江原（东海·三陟，平地·山区，06:00起，预计2日午后15:00〜18:00解除）、庆北（英德·浦项·英阳山区·奉化山区·蔚珍平地·山区、庆州，01:00起，预计2日午后解除）、全北（高敞·金堤·井邑·扶安(除位岛面)·群山(除玉岛面)·群山於青岛，12月31日19:00起，预计1日夜解除）、全南光州（宝城·光阳·顺天·长兴·康津·灵岩·咸平·木浦·新安(除黑山面)·珍岛·灵光(除落月面)·灵光落月面·高兴南部·海南北部·南部·莞岛(除丽瑞岛)·务安北部·南部，预计1日夜解除）、西海5岛（白翎岛·大青岛，11:00起，预计1日夜解除）、郁陵岛·独岛（01:00起，预计3日夜解除）。大雪注意报为郁陵岛·独岛（14:00起，01-28由警报改为注意报）、忠南（保宁岛屿，18:00起；泰安18:50起，第01-33号）、济州山区·济州市中山间·西归浦市中山间。（全南光州大雪注意报已于18:30第01-32号解除）大雪预报（第01-4号、18:40）为忠南（泰安·唐津·瑞山·舒川·保宁·洪城西部）·全北（金堤·群山(除玉岛面)）今夜18:00〜24:00、2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（全北高敞·井邑·扶安、全南光州长城）。寒潮警报为江原山区（三陟·高城·洪川·杨口）·奉化山区，寒潮注意报为首尔·仁川（除瓮津）·京畿·江原·忠南（天安·鸡龙）·忠北·庆北·世宗北部，干燥注意报为江原东海岸·庆北（英德·浦项·蔚珍）。13:00第01-27号将济州山区·济州市北部·济州市中山间·西归浦市中山间与全南光州南部海岸强风警报改为强风注意报，并解除庆北（英州）·庆南（河东南部、山清北部·西南部·东南部、陕川西北部·南部）强风注意报与全北（高敞）·全南光州（罗州西北部）大雪注意报。风浪注意报变更于15:00生效。16:00第01-29号（met:202701011600:29）将最后的强风警报济州（济州市西部·东部·西归浦市西部）改为强风注意报 — 全国无强风警报 —，解除忠南（牙山·礼山·泰安·唐津·瑞山·舒川·保宁(除岛屿)·保宁岛屿·洪城东部·西部）强风注意报，并将济州岛东南侧内侧远海风浪警报改为注意报（预计3日上午09:00〜12:00解除）。第01-28号（14:00）将郁陵岛·独岛大雪警报改为注意报。 最新气象厅发布：第01-22号（09:30）将全南光州（新安·务安北部·务安南部）列大雪注意报，解除光州西部·长城·长兴；第01-23号（10:00）解除西海5岛·江原4处平地（束草·高城·襄阳·江陵）·大邱·庆北·釜山·庆南部分·全北（镇安·长水）·全南光州·济州7个地区的寒潮注意报，并变更江原（襄阳山区）寒潮注意报；第01-24号（10:10）解除全南光州（罗州东南部）大雪注意报与巨文岛·草岛寒潮注意报。第01-18号（07:30，风浪警报变更）与第01-19号（07:40，大雪注意报）为全南光州通报。 12:00 KST更新 — 气象厅第01-25号（11:00）：郁陵岛·独岛改为大雪警报、西海5岛（白翎岛·大青岛）·群山於青岛发布强风注意报、庆北（英德·浦项·蔚珍山区）发布干燥注意报、西海中部外侧远海风浪注意报变更。第01-26号（12:00）：解除仁川·京畿（安山·始兴·金浦·平泽·华城）·西海5岛（延坪岛·隅岛）·忠北（永同）·全南光州（光州西部·东部·潭阳·长城·和顺·罗州东南部·西北部·谷城北部·南部·求礼平地·山区）强风注意报，将木浦·灵光落月面·海南北部列大雪注意报，解除全北（扶安，除位岛面）大雪注意报，13:00解除西海中部前海（仁川·京畿北部前海·南部前海）风浪注意报，14:00变更东海南部前海（庆北北部前海）·东海中部前海风浪警报。 13:00 KST更新 — 气象厅第01-27号（13:00，met:202701011300:27）：济州山区·西归浦市中山间（预计1日21:00〜24:00解除）、济州市北部·济州市中山间（预计2日21:00〜24:00解除）、全南光州南部海岸（丽水、巨文岛·草岛、莞岛丽瑞岛、黑山岛·红岛。预计3日清晨03:00〜06:00解除）强风警报改为强风注意报。解除庆北（英州）·庆南（河东南部、山清北部·西南部·东南部、陕川西北部·南部）强风注意报，以及全北（高敞）·全南光州（罗州西北部）大雪注意报。15:00起变更西海南部北侧内侧远海·南侧内侧远海·南侧外侧远海、南海西部西部远海、济州岛前海（北部·东部·西部前海）风浪注意报（预计3日清晨03:00〜06:00解除）。寒潮注意报已于第01-23号（10:00）解除釜山·大邱·西海5岛·济州7个地区·庆南·庆北·全北部分地区，第01-24号（10:10）解除巨文岛·草岛。全南大雪预报已于12:00结束。 16:00 KST更新 — 气象厅第01-29号（16:00，met:202701011600:29）：最后的强风警报济州（济州市西部·东部·西归浦市西部）改为强风注意报（预计2日21:00〜24:00解除），全国强风警报为0。解除忠南（牙山·礼山·泰安·唐津·瑞山·舒川·保宁(除岛屿)·保宁岛屿·洪城东部·西部）强风注意报。济州岛东南侧内侧远海风浪警报改为风浪注意报（预计3日上午09:00〜12:00解除）。第01-28号（14:00）将郁陵岛·独岛大雪警报改为大雪注意报。大雪预报第01-3号（16:00）：忠南（泰安·唐津·瑞山·舒川·保宁·洪城西部）·全北（金堤·群山(除玉岛面)）今夜18:00〜24:00，以及2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（全北高敞·井邑·扶安、全南光州长城）。 17:00 KST更新 — 气象厅第01-30号（17:00，met:202701011700:30）：17:00起解除釜山（东部·中部·西部）、庆南（昌原·统营·泗川·巨济·固城·南海）、全南光州（宝城·光阳·顺天·长兴·康津·高兴北部）强风注意报。风浪注意报于17:00变更东海南部前海（庆北北部前海）·东海中部前海（预计3日21:00〜24:00解除）、19:00变更济州岛南西侧内侧远海（预计3日上午09:00〜12:00解除）·南海东部中间远海（预计3日12:00〜15:00解除），并于19:00解除南海东部前海（庆南西部南海前海·庆南中部南海前海·巨济市东部前海）·南海西部前海风浪注意报。强风注意报持续于蔚山（02:00起，预计2日清晨03:00〜06:00解除）、江原（东海·三陟）、庆北（英德·浦项·英阳山区·奉化山区·蔚珍平地·山区、庆州）、全北、全南光州（除解除地区）、西海5岛（白翎岛·大青岛）、郁陵岛·独岛、济州全境（17:00时点。18:00第01-31号解除济州山区·西归浦市中山间·西归浦市南部·楸子岛·西归浦市东部，其余预计2日21:00〜24:00解除）。 18:00 KST更新 — 气象厅第01-31号（18:00，met:202701011800:31）：18:00解除济州山区·楸子岛·西归浦市南部·西归浦市东部·西归浦市中山间强风注意报，忠南（保宁岛屿，18:00；泰安于18:50第01-33号）发布大雪注意报。风浪注意报于18:00变更济州岛东南侧外侧远海（预计3日午后15:00〜18:00解除），20:00变更济州岛南西侧外侧远海（预计3日上午09:00〜12:00解除）·南海东部外侧远海（预计3日午后15:00〜18:00解除）。第01-32号（18:30）解除全南光州（灵岩·咸平·木浦·新安(除黑山面)·灵光(除落月面)·灵光落月面·海南北部·务安北部·南部）大雪注意报。第01-4号（18:40）大雪预报新增全南光州（咸平·灵光(除落月面)·务安北部·南部）2日上午（06:00〜12:00）。强风注意报持续于济州市西部·东部·西归浦市西部与济州市北部·济州市中山间（预计2日夜21:00〜24:00解除）、蔚山（预计2日清晨03:00〜06:00解除）、江原（东海·三陟）、庆北、全北、全南光州（除解除地区）、西海5岛（白翎岛·大青岛）、郁陵岛·独岛。大雪注意报持续于济州山区·济州市中山间·西归浦市中山间、郁陵岛·独岛、忠南（保宁岛屿，泰安18:50第01-33号）。首尔·仁川（除瓮津）·京畿寒潮注意报持续。'],
               ['本周预告',
                '1月2日（周六）：无休息。1月3日（周日）：周日公休6处（#1·10·39·49·53·102）。1月4日（周一）：城山日出峰、德寿宫、Leeum、通仁市场便当咖啡休息；首尔站08:00、市厅14:00集会。1月5日（周二）：景福宫·宗庙·札嘎其市场。1月6日（周三）：万丈窟·姊妹面条。1月7日（周四）：无休息。'],
               ['宫殿的周五：元旦一般参观',
                '宗庙今天为公休日一般参观日，09:00〜17:30（入场16:30止），周二休。景福宫今天09:00〜17:00（入场16:00止），周二休；德寿宫今天09:00〜21:00（入场20:00止），周一休。'],
               ['今日首尔',
                '元旦营业时间：Coffee Hanyakbang 11:00〜20:00、N首尔塔缆车06:00〜23:00（展望台休至3月31日）、首尔Sky '
                '10:30〜23:00、COEX水族馆10:00〜20:00（入场19:00止）、通仁市场07:00〜21:00（便当咖啡11:00〜16:00）、光化门市集17:30〜22:00、Seoul '
                'Light光化门18:00〜23:00（至1月10日；光雕至1月3日）、清溪川灯笼18:00〜23:00、首尔广场滑冰场10:00〜21:30（至2月9日，1,000韩元）。'],
               ['今日釜山・济州 济州巴士信息系统公告第716号（06:00）：1100道路交通管制，汉拏雪花巴士1100·1100-1停驶至解除，240路改道和平路。',
                '札嘎其市场营业（下次休1月5日）。太宗台05:00〜24:00，循环巴士运行（周四〜周日）。济州：城山日出峰06:00〜18:00（售票至17:00；第1周一1月4日休）——第34届城山日出节今天最后一天：08:00年糕汤分享取消、06:10迎日出登山取消（12月31日15:58 KST公告，05:00〜06:00登山券领取不举行）；万丈窟09:00〜17:00（第1周三1月6日休）；姊妹面条09:00〜18:00；Del Mondo 06:00〜24:00。济州天气：03:30济州市中山间·西归浦市中山间大雪注意报（01-9）、12月31日17:00起济州山区大雪注意报（12-359）。16:00第01-29号将最后的强风警报改为强风注意报 — 全国无强风警报。18:00第01-31号解除济州山区·西归浦市中山间·西归浦市南部·楸子岛·西归浦市东部强风注意报 — 强风注意报为济州市西部·东部·北部·中山间、西归浦市西部（预计2日21:00〜24:00解除）。济州机场20:00（METAR RKPC 011100Z）：弱雪、3°C、风310°18kt（阵风31kt、280°〜360°）、能见度10km以上、跑道07·25风切。航空气象厅机场特报3件生效中（20:27 KST再确认，至1日21:00）：风切（起飞方向）12月31日22:02起、风切（降落方向）12月31日22:02起、强风12月31日21:00起。KAC 20:20 KST：83班取消 — 国内79班（出发37·到达42，代码共享不重复计）·国际4班（春秋航空9C·易斯达航空ZE），另有16班标示延误（国内14·国际2）— 出发前请向航空公司确认。 济州巴士信息系统公告第716号（06:00）：1100道路交通管制，汉拏雪花巴士1100·1100-1停驶至解除，240路改道和平路。'],
               ['确认来源',
                '宫殿规定（royal.khs.go.kr）、Kakao地点面板、济州休业台账、气象厅特报（weather.go.kr）、机场气象（amo.go.kr）、济州机场运航（airport.co.kr/jeju）— '
                '各列在页尾附来源链接。']],
        'wx_h': '今日首尔：晴，−6/−13°C，降水0%',
        'wx_b': '{time} '
                '晴，−12°C（体感−21°C）、西北风20km/h、湿度52%。今天1月1日晴朗，高−6°C、低−13°C，无降水。周六大致晴朗−4/−10°C（0%）、周日阵雪−2/−12°C（33%）、周一多云间晴0/−5°C（36%）、周二阵雪−2/−9°C（32%）、周三雪−2/−9°C（38%）、周四晴−3/−11°C。日出07:46、日落17:24。',
        'act': [['首尔・仁川・京畿天气',
                 '{time} KST气象厅特报（第01-31号，18:00发布，18:00后生效 — 风浪变更20:00，18:30第01-32号解除全南光州大雪注意报）：18:00第01-31号解除济州山区·楸子岛·西归浦市南部·东部·中山间强风注意报（18:00），忠南（保宁岛屿，18:00；泰安于18:50第01-33号）发布大雪注意报，风浪注意报于济州岛东南侧外侧远海（18:00）·济州岛南西侧外侧远海·南海东部外侧远海（20:00）变更。18:30第01-32号解除全南光州（灵岩·咸平·木浦·新安(除黑山面)·灵光(除落月面)·灵光落月面·海南北部·务安北部·南部）大雪注意报。16:00第01-29号将最后的强风警报济州市西部·东部·西归浦市西部（12月31日22:00起，预计2日21:00〜24:00解除）改为强风注意报 — 全国无强风警报 —，解除忠南（牙山·礼山·泰安·唐津·瑞山·舒川·保宁(除岛屿)·保宁岛屿·洪城东部·西部）强风注意报，并将济州岛东南侧内侧远海风浪警报改为注意报（预计3日上午09:00〜12:00解除）。持续中：强风注意报为济州市西部·东部·西归浦市西部（16:00起）、济州市北部·济州市中山间（13:00起） — 济州山区·西归浦市中山间·西归浦市南部·楸子岛·西归浦市东部已于18:00第01-31号解除 — 蔚山（02:00起，预计2日清晨03:00〜06:00解除）、江原（东海·三陟，06:00起）、庆北（英德·浦项·英阳山区·奉化山区·蔚珍、庆州）、全北、全南光州、西海5岛（白翎岛·大青岛，11:00起，预计1日夜解除）、郁陵岛·独岛、济州全境（西归浦市南部·楸子岛·西归浦市东部）。大雪注意报为郁陵岛·独岛（14:00起，01-28由警报改为注意报）、忠南（保宁岛屿，18:00起；泰安18:50起，第01-33号）、济州山区（12-359）·济州市中山间·西归浦市中山间（01-9）。（全南光州大雪注意报已于18:30第01-32号解除）大雪预报（第01-4号、18:40）为忠南（泰安·唐津·瑞山·舒川·保宁·洪城西部）·全北（金堤·群山(除玉岛面)）今夜18:00〜24:00、2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（全北高敞·井邑·扶安、全南光州长城）。寒潮注意报为首尔·仁川（除瓮津）·京畿·江原·忠南（天安·鸡龙）·忠北·庆北·世宗北部（12-355；釜山·大邱·西海5岛·济州7个地区·庆南·庆北·全北部分地区已于01-23 10:00解除），寒潮警报为江原山区·奉化山区，干燥注意报为江原东海岸·庆北（英德·浦项·蔚珍）。首尔：晴，{time} −12°C（体感−21°C），高−6°C、低−13°C，0%。 最新气象厅发布：第01-22号（09:30）将全南光州（新安·务安北部·务安南部）列大雪注意报，解除光州西部·长城·长兴；第01-23号（10:00）解除西海5岛·江原4处平地（束草·高城·襄阳·江陵）·大邱·庆北·釜山·庆南部分·全北（镇安·长水）·全南光州·济州7个地区的寒潮注意报，并变更江原（襄阳山区）寒潮注意报；第01-24号（10:10）解除全南光州（罗州东南部）大雪注意报与巨文岛·草岛寒潮注意报。第01-18号（07:30，风浪警报变更）与第01-19号（07:40，大雪注意报）为全南光州通报。 12:00 KST更新 — 气象厅第01-25号（11:00）：郁陵岛·独岛改为大雪警报、西海5岛（白翎岛·大青岛）·群山於青岛发布强风注意报、庆北（英德·浦项·蔚珍山区）发布干燥注意报、西海中部外侧远海风浪注意报变更。第01-26号（12:00）：解除仁川·京畿（安山·始兴·金浦·平泽·华城）·西海5岛（延坪岛·隅岛）·忠北（永同）·全南光州（光州西部·东部·潭阳·长城·和顺·罗州东南部·西北部·谷城北部·南部·求礼平地·山区）强风注意报，将木浦·灵光落月面·海南北部列大雪注意报，解除全北（扶安，除位岛面）大雪注意报，13:00解除西海中部前海（仁川·京畿北部前海·南部前海）风浪注意报，14:00变更东海南部前海（庆北北部前海）·东海中部前海风浪警报。 13:00 KST更新 — 气象厅第01-27号（13:00，met:202701011300:27）：济州山区·西归浦市中山间（预计1日21:00〜24:00解除）、济州市北部·济州市中山间（预计2日21:00〜24:00解除）、全南光州南部海岸（丽水、巨文岛·草岛、莞岛丽瑞岛、黑山岛·红岛。预计3日清晨03:00〜06:00解除）强风警报改为强风注意报。解除庆北（英州）·庆南（河东南部、山清北部·西南部·东南部、陕川西北部·南部）强风注意报，以及全北（高敞）·全南光州（罗州西北部）大雪注意报。15:00起变更西海南部北侧内侧远海·南侧内侧远海·南侧外侧远海、南海西部西部远海、济州岛前海（北部·东部·西部前海）风浪注意报（预计3日清晨03:00〜06:00解除）。寒潮注意报已于第01-23号（10:00）解除釜山·大邱·西海5岛·济州7个地区·庆南·庆北·全北部分地区，第01-24号（10:10）解除巨文岛·草岛。全南大雪预报已于12:00结束。 16:00 KST更新 — 气象厅第01-29号（16:00，met:202701011600:29）：最后的强风警报济州（济州市西部·东部·西归浦市西部）改为强风注意报（预计2日21:00〜24:00解除），全国强风警报为0。解除忠南（牙山·礼山·泰安·唐津·瑞山·舒川·保宁(除岛屿)·保宁岛屿·洪城东部·西部）强风注意报。济州岛东南侧内侧远海风浪警报改为风浪注意报（预计3日上午09:00〜12:00解除）。第01-28号（14:00）将郁陵岛·独岛大雪警报改为大雪注意报。大雪预报第01-3号（16:00）：忠南（泰安·唐津·瑞山·舒川·保宁·洪城西部）·全北（金堤·群山(除玉岛面)）今夜18:00〜24:00，以及2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（全北高敞·井邑·扶安、全南光州长城）。 17:00 KST更新 — 气象厅第01-30号（17:00，met:202701011700:30）：17:00起解除釜山（东部·中部·西部）、庆南（昌原·统营·泗川·巨济·固城·南海）、全南光州（宝城·光阳·顺天·长兴·康津·高兴北部）强风注意报。风浪注意报于17:00变更东海南部前海（庆北北部前海）·东海中部前海（预计3日21:00〜24:00解除）、19:00变更济州岛南西侧内侧远海（预计3日上午09:00〜12:00解除）·南海东部中间远海（预计3日12:00〜15:00解除），并于19:00解除南海东部前海（庆南西部南海前海·庆南中部南海前海·巨济市东部前海）·南海西部前海风浪注意报。强风注意报持续于蔚山（02:00起，预计2日清晨03:00〜06:00解除）、江原（东海·三陟）、庆北（英德·浦项·英阳山区·奉化山区·蔚珍平地·山区、庆州）、全北、全南光州（除解除地区）、西海5岛（白翎岛·大青岛）、郁陵岛·独岛、济州全境（17:00时点。18:00第01-31号解除济州山区·西归浦市中山间·西归浦市南部·楸子岛·西归浦市东部，其余预计2日21:00〜24:00解除）。 18:00 KST更新 — 气象厅第01-31号（18:00，met:202701011800:31）：18:00解除济州山区·楸子岛·西归浦市南部·西归浦市东部·西归浦市中山间强风注意报，忠南（保宁岛屿，18:00；泰安于18:50第01-33号）发布大雪注意报。风浪注意报于18:00变更济州岛东南侧外侧远海（预计3日午后15:00〜18:00解除），20:00变更济州岛南西侧外侧远海（预计3日上午09:00〜12:00解除）·南海东部外侧远海（预计3日午后15:00〜18:00解除）。第01-32号（18:30）解除全南光州（灵岩·咸平·木浦·新安(除黑山面)·灵光(除落月面)·灵光落月面·海南北部·务安北部·南部）大雪注意报。第01-4号（18:40）大雪预报新增全南光州（咸平·灵光(除落月面)·务安北部·南部）2日上午（06:00〜12:00）。强风注意报持续于济州市西部·东部·西归浦市西部与济州市北部·济州市中山间（预计2日夜21:00〜24:00解除）、蔚山（预计2日清晨03:00〜06:00解除）、江原（东海·三陟）、庆北、全北、全南光州（除解除地区）、西海5岛（白翎岛·大青岛）、郁陵岛·独岛。大雪注意报持续于济州山区·济州市中山间·西归浦市中山间、郁陵岛·独岛、忠南（保宁岛屿，泰安18:50第01-33号）。首尔·仁川（除瓮津）·京畿寒潮注意报持续。'],
                ['今日首尔',
                 '元旦：休息6处 — '
                 'DDP、现代首尔、真珠屋、国立中央博物馆、Leeum、MMCA首尔；白浅滩案内中心休；N首尔塔展望台1/1〜3/31休馆（缆车06:00〜23:00）。开放：景福宫09:00〜17:00（入场16:00止）、德寿宫09:00〜21:00、宗庙一般参观09:00〜17:30、Coffee '
                 'Hanyakbang 11:00〜20:00、通仁市场11:00〜16:00、COEX水族馆10:00〜20:00、首尔Sky 10:30〜23:00。钟路封闭至07:00。'],
                ['今晚与明日（周六）',
                 '今晚：Seoul Light光化门18:00〜23:00、首尔广场滑冰场至21:30、光化门市集17:30〜22:00。明日1月2日（周六）：无休息、晴−4/−10°C；济州：济州市西部·东部·西归浦市西部与济州市北部·中山间强风注意报2日夜21:00〜24:00解除；蔚山强风注意报2日清晨03:00〜06:00解除（釜山已于本日17:00解除）；江原（东海·三陟及第01-34号新增区域）与庆北强风注意报2日午后15:00〜18:00解除。'],
                ['济州・釜山 济州巴士信息系统公告第716号（06:00）：1100道路交通管制，汉拏雪花巴士1100·1100-1停驶至解除，240路改道和平路。',
                 '济州：03:30济州市·西归浦市中山间大雪注意报（01-9）、济州山区大雪注意报（12-359）。16:00第01-29号将最后的强风警报改为强风注意报 — 全国无强风警报。18:00第01-31号解除济州山区·西归浦市中山间·西归浦市南部·楸子岛·西归浦市东部强风注意报 — 强风注意报为济州市西部·东部·北部·中山间、西归浦市西部（预计2日21:00〜24:00解除）。济州机场20:00：弱雪3°C、310°18kt（阵风31kt、280°〜360°）、能见度10km以上、跑道07·25风切（METAR RKPC 011100Z），航空气象厅机场特报3件生效中（至1日21:00：风切起飞方向·降落方向12月31日22:02起、强风12月31日21:00起）。KAC 20:20 KST：83班取消（国内79·国际4，春秋航空9C·易斯达航空ZE）、16班延误（国内14·国际2）。仁川20:00：080°3kt、能见度10km以上、FEW 4,500ft、−7°C（METAR RKSI 011100Z），无航空气象厅机场特报生效。金海20:00：310°7kt、CAVOK、−2°C（METAR RKPK 011100Z），无机场特报。釜山：17:00解除强风注意报（01-30）；太宗台循环巴士运行；札嘎其市场营业。 济州巴士信息系统公告第716号（06:00）：1100道路交通管制，汉拏雪花巴士1100·1100-1停驶至解除，240路改道和平路。']],
        'faq': [['姊妹面条今天有开吗？', '有。济州姊妹面条（#101）今天1月1日（周五）09:00〜18:00营业（休息14:30〜16:10，最后点餐17:50）；下次休1月6日（周三）。'],
                ['今天有休息的地方吗？',
                 '有。今天核对的105/109处中有6处元旦休息：DDP（#13）、现代首尔（#17）、真珠屋（#53）、国立中央博物馆（#66）、Leeum（#78）、MMCA首尔（#81）。白浅滩案内中心（#24）休息但村落开放；N首尔塔展望台1月1日〜3月31日休馆（缆车06:00〜23:00）。其余93处营业（6处有公告）。元日开放：景福宫09:00〜17:00、德寿宫09:00〜21:00、宗庙一般参观09:00〜17:30。'],
                ['城山日出节的烟火是几点？',
                 '今天没有烟火。第34届城山日出节的新年烟火已改至12月31日18:00（前夜、开幕式后）。今天1月1日是最后一天：08:00希望年糕汤分享与06:10迎日出登山取消（12月31日15:58 '
                 'KST公告，05:00〜06:00登山券领取不举行）。其余节目免费。'],
                ['仁川机场今天挤吗？',
                 '仁川机场官方出发混杂预报在airport.kr每天17:00更新；没有当天上午实测前，本页不引用人数。实时出发·到达看板在airport.kr（仁川）与airport.co.kr（金海）。'],
                ['今天有气象特报吗？',
                 '今天是1月1日（周五）。目前生效（气象厅特报现况 — 第01-34号，19:30 KST发布，19:30后生效（特报现况20:00起） — 江原发布强风注意报、忠南（舒川、保宁(除岛屿)）发布大雪注意报）：全国无强风警报 — 最后的济州（济州市西部·东部·西归浦市西部，预计2日21:00〜24:00解除）改为强风注意报。强风注意报：济州市西部·东部·西归浦市西部（16:00起）、济州市北部·济州市中山间（预计2日21:00〜24:00解除）、全南光州南部海岸（丽水、巨文岛·草岛、莞岛丽瑞岛、黑山岛·红岛。13:00起，预计3日清晨03:00〜06:00解除）、蔚山（02:00起，预计2日清晨03:00〜06:00解除）、江原（东海·三陟及第01-34号新增的束草·高城·襄阳平地·山区，平昌·旌善·洪川·麟蹄·江陵山区，江陵平地，预计2日午后解除）、庆北（英德·浦项·英阳山区·奉化山区·蔚珍、庆州）、全北、全南光州、西海5岛（白翎岛·大青岛）·群山於青岛（11:00起，预计1日夜解除）、郁陵岛·独岛。（济州山区·西归浦市中山间·西归浦市南部·楸子岛·西归浦市东部已于18:00第01-31号解除）大雪注意报：郁陵岛·独岛（14:00起，01-28由警报改为注意报）、忠南（保宁岛屿，18:00起，第01-31号；泰安18:50起，第01-33号；舒川·保宁(除岛屿)于19:30第01-34号）、济州山区·济州市中山间·西归浦市中山间（第01-9号03:30起、第12-359号12月31日17:00起）。（全南光州大雪注意报已于18:30第01-32号解除）大雪预备特报（第01-3号·第01-4号）：忠南（唐津·瑞山·洪城西部）·全北（金堤·群山）今夜18:00〜24:00、2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（忠南·忠北·全北·大田·世宗、全北高敞·井邑·扶安、全南光州长城、全南光州咸平·灵光(除落月面)·务安北部·南部）。泰安于18:50（第01-33号）、舒川·保宁(除岛屿)于19:30（第01-34号）移出大雪预备特报。寒潮警报：江原山区（三陟·高城·洪川·杨口）、庆北奉化山区。寒潮注意报：首尔·仁川（除瓮津）·京畿、江原（太白·宁越·横城·原州·铁原·华川·春川、东海·束草·襄阳山区、平昌·江陵山区·旌善·洪川平地·杨口平地·麟蹄）、忠南（天安·鸡龙）、忠北、庆北（尚州·闻庆·醴泉·英州·义城·青松·安东·英阳·奉化平地·蔚珍山区）、世宗北部。干燥注意报：江原东海岸（东海·三陟·束草·高城·襄阳·江陵）、庆北（英德·浦项·蔚珍）。18:00第01-31号变更·解除：解除济州山区·楸子岛·西归浦市南部·东部·中山间强风注意报（18:00），忠南（保宁岛屿，18:00；泰安于18:50第01-33号）发布大雪注意报，风浪注意报于济州岛东南侧外侧远海（18:00）·济州岛南西侧外侧远海·南海东部外侧远海（20:00）变更。18:30第01-32号解除全南光州大雪注意报，18:50第01-33号对忠南（泰安）发布大雪注意报。17:00第01-30号变更·解除：解除釜山·庆南（昌原·统营·泗川·巨济·固城·南海）·全南光州（宝城·光阳·顺天·长兴·康津·高兴北部）强风注意报（17:00）；东海南部前海（庆北北部前海）·东海中部前海风浪注意报变更（17:00，预计3日21:00〜24:00解除）；济州岛南西侧内侧远海风浪注意报变更（19:00，预计3日上午09:00〜12:00解除）；南海东部中间远海风浪注意报变更（19:00，预计3日12:00〜15:00解除）；南海东部前海（庆南西部南海前海·庆南中部南海前海·巨济市东部前海）·南海西部前海风浪注意报解除（19:00）。16:00第01-29号变更·解除：最后的强风警报济州（济州市西部·东部·西归浦市西部）改为强风注意报；解除忠南（牙山·礼山·泰安·唐津·瑞山·舒川·保宁(除岛屿)·保宁岛屿·洪城东部·西部）强风注意报；济州岛东南侧内侧远海风浪警报改为注意报。第01-28号（14:00）郁陵岛·独岛大雪警报改为注意报。13:00第01-27号变更·解除：济州山区·济州市北部·济州市中山间·西归浦市中山间与全南光州南部海岸（丽水·巨文岛·草岛·莞岛丽瑞岛·黑山岛·红岛）强风警报改为强风注意报；解除庆北（英州）·庆南（河东南部、山清北部·西南部·东南部、陕川西北部·南部）强风注意报；解除全北（高敞）·全南光州（罗州西北部）大雪注意报。此前：第01-26号（12:00）解除仁川·京畿5市·延坪岛·隅岛·忠北永同·全南光州各郡强风注意报，将木浦·灵光落月面·海南北部列大雪注意报，解除全北（扶安，除位岛面）大雪注意报。寒潮注意报已于第01-23号（10:00）解除釜山·大邱·西海5岛·济州7个地区·庆南·庆北·全北部分地区，这些地区目前不在寒潮注意报范围内。']],
        'city': [['What to wear',
                  '{time} −12°C（体感−21°C）、西北风20km/h、晴：厚外套、手套、围巾与防滑鞋。今天晴，高−6°C、低−13°C，降水0%。周六大致晴朗−4/−10°C。']],
        'src': [['Apple Weather',
                 ['{src_short}, {time}',
                  'Apple Weather',
                  'https://developer.apple.com/weatherkit/data-source-attribution/',
                  '首尔今天（1月1日）预报：晴，高−6°C、低−13°C，降水概率0%；{time} −12°C（体感−21°C）、西北风20km/h；周六大致晴朗−4/−10°C']]]},
 'es': {'for': '2027-01-01',
        'calm': False,
        'title': 'Vie 1 ene: cierran 6 en Año Nuevo; 105/109 confirmados',
        'desc': 'Año Nuevo, vie 1 ene: 6 de los 109 cerrados (DDP, Hyundai Seoul, Leeum, MMCA Seúl); 93 '
                'abiertos, 6 con aviso. Nevada fuerte en la media montaña de Jeju 03:30.',
        'h1': 'Seúl, {es_day}: Año Nuevo — seis lugares cerrados, 105/109 confirmados',
        'badge': 'HOY — AÑO NUEVO · 105/109 CONFIRMADOS: 6 CERRADOS · 93 ABIERTOS · 6 CON AVISO · 4 SEMANALES · BOLETÍN 19:30 (01-34; EN VIGOR 19:30, TABLA DESDE LAS 20:00): AVISO DE VIENTO FUERTE PARA GANGWON (SOKCHO·GOSEONG·YANGYANG LLANURA Y MONTAÑA, PYEONGCHANG·JEONGSEON·HONGCHEON·INJE·GANGNEUNG MONTAÑA Y LLANURA DE GANGNEUNG; LEVANTAMIENTO 2 ENE TARDE 15–18) · AVISO DE NEVADAS FUERTES CHUNGNAM (SEOCHEON, BORYEONG SALVO ISLAS 19:30·01-34; TAIAN 18:50·01-33; ISLAS BORYEONG 18:00·01-31), JEJU (03:30·12-359), ULLEUNGDO·DOKDO · AVISO DE VIENTO FUERTE JEJU-SI OESTE·NORTE·ESTE·MEDIA MONTAÑA, SEOGWIPO OESTE (LEVANTAMIENTO 2 ENE NOCHE 21–24), ULSAN, GANGWON, GYEONGBUK, JEONBUK, JEONNAM·GWANGJU, ISLAS DEL MAR DEL OESTE, ULLEUNGDO·DOKDO (NINGUNA ALERTA DE VIENTO FUERTE DESDE 16:00) · AVISO DE OLA DE FRÍO SEÚL·INCHEON (SALVO ONGJIN)·GYEONGGI·PARTES DE GANGWON·CHUNGNAM·CHUNGBUK·GYEONGBUK (BUSAN·JEJU LEVANTADOS 01-23)',
        'sub': 'Revisado el {es_long}, {time} KST. Hoy es Año Nuevo, viernes 1 de enero de 2027: están confirmados 105 de los 109 (105/109) — 93 abiertos, 6 abiertos con aviso, 6 cerrados; los otros 4 son puntos de calle que se revisan cada semana. Cerrados hoy: DDP (#13), The Hyundai Seoul (#17), Jinju-jip (#53), el Museo Nacional de Corea (#66), Leeum (#78) y MMCA Seúl (#81). El centro de información de Huinnyeoul (#24) cierra y la aldea sigue abierta; el observatorio de N Seoul Tower empieza hoy su cierre hasta el 31 de marzo (el teleférico funciona 06:00–23:00); Gwanghwamun Lounge está cerrado. Abiertos hoy: Gyeongbokgung 09:00–17:00 (última entrada 16:00), Deoksugung 09:00–21:00, Jongmyo visita general 09:00–17:30 (última entrada 16:30, festivo), Coffee Hanyakbang 11:00–20:00, Daeseong Galbi 11:00–21:00, Tongin Market con su cafetería 11:00–16:00, Onion Anguk 09:00–22:00, Del Mondo 06:00–24:00, Seoul Sky 10:30–23:00, Coex Aquarium 10:00–20:00, Seongsan Ilchulbong 06:00–18:00 (entradas hasta 17:00), Manjanggul 09:00–17:00, Jamae Guksu 09:00–18:00 (último pedido 17:50). En Seongsan Ilchulbong, el 34.º Festival Seongsan Ilchul celebra hoy su último día: el reparto de tteokguk de las 08:00 y la subida al amanecer de las 06:10 están cancelados (el festival publicó la cancelación de la subida a las 15:58 KST del 31 de diciembre; la retirada de pases de 05:00–06:00 no se realiza); el resto es gratis. Las calles Jongno siguen cerradas hasta las 07:00 de hoy por la campana de Bosingak de anoche (la campana sonó 23:15–00:25). Seoul Metro anuncia protestas en la estación de Seúl (línea 4) a las 08:00 y en City Hall (línea 2) a las 14:00 del 4 de enero; el aviso de anoche en Hyehwa (línea 4) ya pasó. Tiempo: la tabla de avisos de la KMA a las {time} KST (boletín 01-34, emitido a las 19:30, en vigor a las 19:30 (tabla de avisos: desde las 20:00) — aviso de viento fuerte Gangwon y aviso de nevadas fuertes Chungnam (Seocheon, Boryeong salvo islas)): no queda ninguna alerta de viento fuerte en Corea — el boletín de las 19:30 (01-34; en vigor 19:30, tabla desde las 20:00) emite un aviso de viento fuerte para Gangwon (Sokcho·Goseong·Yangyang llanura y montaña, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung montaña y llanura de Gangneung; levantamiento 2 de enero tarde 15:00–18:00) y un aviso de nevadas fuertes para Chungnam (Seocheon, Boryeong salvo islas) — el boletín de las 18:00 (01-31) levanta a las 18:00 el aviso de viento fuerte para la montaña de Jeju, Chuja-do y Seogwipo sur·este·media montaña, emite un aviso de nevadas fuertes para Chungnam (islas Boryeong a las 18:00; Taian a las 18:50 por el 01-33) y cambia los avisos de oleaje para el mar exterior sureste de Jeju (18:00) y el mar exterior suroeste de Jeju·mar exterior este del mar del Sur (20:00); el boletín de las 18:30 (01-32) levanta el aviso de nevadas fuertes para Jeonnam·Gwangju (Yeongam·Hampyeong·Mokpo·Sinan salvo Heuksan-myeon·Yeonggwang salvo Nakwol-myeon·Yeonggwang Nakwol-myeon·Haenam norte·Muan norte·sur); el boletín de las 16:00 (01-29) bajó la última, Jeju-si oeste·este y Seogwipo oeste (desde las 22:00 del 31 de diciembre; levantamiento 2 de enero noche 21:00–24:00; 12-362), a aviso de viento fuerte, después de que el boletín de las 13:00 (01-27) bajara a aviso de viento fuerte las alertas de la montaña de Jeju·Jeju-si norte·Jeju-si media montaña·Seogwipo media montaña y de la costa sur de Jeonnam·Gwangju (Yeosu, Geomundo·Chodo, Wando Yeoseodo, Heuksando·Hongdo). El boletín de las 16:00 también levantó el aviso de viento fuerte para Chungnam (Asan, Yesan, Taean, Dangjin, Seosan, Seocheon, Boryeong salvo islas, Boryeong islas, Hongseong este·oeste) y bajó la alerta de oleaje del mar interior sureste de Jeju a aviso (levantamiento 3 de enero mañana 09:00–12:00). Hay aviso de viento fuerte para Jeju-si oeste·este y Seogwipo oeste (desde las 22:00 del 31 de diciembre; bajada a aviso a las 16:00; levantamiento 2 de enero noche 21:00–24:00; 12-362) y Jeju-si norte·Jeju-si media montaña (desde las 13:00; levantamiento 2 de enero noche 21:00–24:00) — el boletín de las 18:00 (01-31) levantó el aviso para la montaña de Jeju, Seogwipo media montaña, Seogwipo sur, Chuja-do y Seogwipo este — la costa sur de Jeonnam·Gwangju (desde las 13:00; levantamiento 3 de enero amanecer 03:00–06:00), Ulsan (desde las 02:00; levantamiento 2 de enero amanecer 03:00–06:00; 12-363), Gangwon (Donghae·Samcheok, llanura y montaña; 06:00; más Sokcho·Goseong·Yangyang llanura y montaña, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung montaña y llanura de Gangneung desde las 19:30 por el 01-34; levantamiento 2 de enero tarde 15:00–18:00; 01-15·01-34), Gyeongbuk (montañas Yeongdeok·Pohang·Yeongyang·Bonghwa y llanura·montaña de Uljin, Gyeongju centro-norte·este·sur·oeste; desde las 01:00; levantamiento 2 de enero tarde), Jeonbuk (Gochang·Gimje·Jeongeup·Buan salvo Wido-myeon·Gunsan salvo Okdo-myeon·Gunsan Eocheongdo; desde las 19:00 del 31 de diciembre; levantamiento 1 de enero noche), Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Yeongam·Hampyeong·Mokpo·Sinan salvo Heuksan-myeon·Jindo·Yeonggwang salvo Nakwol-myeon·Yeonggwang Nakwol-myeon·Goheung sur·Haenam norte·sur·Wando salvo Yeoseodo·Muan norte·sur; levantamiento 1 de enero noche), las islas del mar del Oeste (Baengnyeong·Daecheong; desde las 11:00, levantamiento 1 de enero noche) y Ulleungdo·Dokdo (desde las 01:00; levantamiento 3 de enero noche); el boletín de las 13:00 (01-27) levantó el aviso de viento fuerte para Gyeongbuk (Yeongju) y Gyeongnam (Hadong sur, Sancheong norte·suroeste·sureste, Hapcheon noroeste·sur). Un aviso de nevadas fuertes cubre Ulleungdo·Dokdo (desde las 14:00, bajado de alerta por el 01-28), la montaña de Jeju desde las 17:00 del 31 de diciembre (12-359) y Jeju-si media montaña·Seogwipo media montaña desde las 03:30 (01-9), y Chungnam (islas Boryeong; emitido a las 18:00 por el 01-31; Seocheon·Boryeong salvo islas desde las 19:30 por el 01-34); el boletín de las 18:30 (01-32) levantó el aviso de nevadas fuertes para Jeonnam·Gwangju: Mokpo·Yeonggwang Nakwol-myeon·Haenam norte (desde las 12:00), Sinan (salvo Heuksan-myeon)·Muan norte·sur (desde las 09:30), Yeongam (desde las 09:00) y Hampyeong·Yeonggwang (salvo Nakwol-myeon; desde las 05:10) — el boletín de las 13:00 (01-27) levantó el aviso de nevadas fuertes para Jeonbuk (Gochang) y Jeonnam·Gwangju (Naju noroeste). Un aviso preliminar de nieve desde las 16:00 cubre Chungnam (Dangjin·Seosan·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00, partes de Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong para el 2 de enero madrugada·mañana y además Jeonnam·Gwangju (Hampyeong·Yeonggwang salvo Nakwol-myeon·Muan norte·sur), Jeonbuk (Gochang·Jeongeup·Buan salvo Wido-myeon) y Jeonnam·Gwangju (Jangseong) para el 2 de enero mañana (preliminar 01-3·01-4); Taian salió a las 18:50 (01-33) y Seocheon·Boryeong salvo islas a las 19:30 (01-34). Una alerta de ola de frío cubre las montañas de Gangwon (Samcheok·Goseong·Hongcheon·Yanggu) y la montaña de Bonghwa (Gyeongbuk); un aviso de ola de frío cubre Seúl, Incheon (salvo Ongjin), Gyeonggi, Gangwon (Taebaek·Yeongwol·Hoengseong·Wonju·Cheorwon·Hwacheon·Chuncheon y las montañas de Donghae·Sokcho·Yangyang, Pyeongchang, montaña de Gangneung, Jeongseon, llanura de Hongcheon, llanura de Yanggu, Inje), Chungnam (Cheonan·Gyeryong), Chungbuk, Gyeongbuk (Sangju·Mungyeong·Yecheon·Yeongju·Uiseong·Cheongsong·Andong·Yeongyang·llanura de Bonghwa·montaña de Uljin) y Sejong norte (12-355; levantado el 01-23 para Busan·Daegu·cinco islas del mar del Oeste·siete distritos de Jeju y partes de Gyeongnam·Gyeongbuk·Jeonbuk); un aviso de sequedad cubre la costa este de Gangwon y Gyeongbuk (Yeongdeok·Pohang·Uljin). Seúl está despejado, −12 °C a las {time} (sensación −21 °C), viento noroeste 20 km/h, humedad 52 %; hoy despejado, máxima −6 °C y mínima −13 °C, sin precipitación; el 2 de enero, mayormente despejado con −4/−10 °C. Últimos boletines de la KMA: el 01-22 (09:30) puso a Sinan·Muan norte·Muan sur (Jeonnam·Gwangju) bajo aviso de nevadas fuertes y levantó Gwangju oeste·Jangseong·Jangheung; el 01-23 (10:00) levantó el aviso de ola de frío de las cinco islas del mar del Oeste, cuatro llanuras de Gangwon (Sokcho·Goseong·Yangyang·Gangneung), partes de Daegu·Gyeongbuk·Busan·Gyeongnam, Jinan·Jangsu, Jeonnam·Gwangju y siete distritos de Jeju, y lo cambió para la montaña de Yangyang (Gangwon); el 01-24 (10:10) levantó el aviso de nevadas fuertes de Naju sureste y el de ola de frío de Geomundo·Chodo. El 01-18 (07:30, cambio de alerta de oleaje) y el 01-19 (07:40, aviso de nevadas fuertes) fueron boletines de Jeonnam·Gwangju. Actualización 12:00 KST — KMA 01-25 (11:00): alerta de nevadas fuertes para Ulleungdo·Dokdo (cambiada de aviso); aviso de viento fuerte para las islas del mar del Oeste (Baengnyeong·Daecheong) y Gunsan Eocheongdo; aviso de sequedad para Gyeongbuk (Yeongdeok·Pohang·montaña de Uljin); cambios en el aviso de oleaje del mar exterior central del Oeste. 01-26 (12:00): aviso de viento fuerte levantado para Incheon, Gyeonggi (Ansan·Siheung·Gimpo·Pyeongtaek·Hwaseong), las islas del mar del Oeste (Yeonpyeong·Udo), Chungbuk (Yeongdong) y Jeonnam·Gwangju (Gwangju oeste·este, Damyang, Jangseong, Hwasun, Naju sureste·noroeste, Gokseong norte·sur, Gurye llanura·montaña); aviso de nevadas fuertes emitido para Mokpo·Yeonggwang Nakwol-myeon·Haenam norte y levantado para Buan (salvo Wido-myeon); aviso de oleaje levantado en la costa central del mar del Oeste (Incheon·Gyeonggi costa norte y sur; 13:00); alertas de oleaje cambiadas en la costa sur del mar del Este (Gyeongbuk costa norte)·costa central del mar del Este (14:00). Actualización 13:00 KST — KMA 01-27 (13:00, met:202701011300:27): la alerta de viento fuerte bajó a aviso de viento fuerte para la montaña de Jeju·Seogwipo media montaña (levantamiento 1 de enero noche 21:00–24:00), Jeju-si norte·Jeju-si media montaña (levantamiento 2 de enero noche 21:00–24:00) y la costa sur de Jeonnam·Gwangju (Yeosu, Geomundo·Chodo, Wando Yeoseodo, Heuksando·Hongdo; levantamiento 3 de enero amanecer 03:00–06:00); se levantó el aviso de viento fuerte para Gyeongbuk (Yeongju) y Gyeongnam (Hadong sur, Sancheong norte·suroeste·sureste, Hapcheon noroeste·sur); se levantó el aviso de nevadas fuertes para Jeonbuk (Gochang) y Jeonnam·Gwangju (Naju noroeste); un cambio de aviso de oleaje entra en vigor a las 15:00 para el mar del Oeste sur (interior norte·interior sur·exterior sur), mar del Sur oeste exterior y la costa de Jeju (norte·este·oeste; levantamiento 3 de enero amanecer 03:00–06:00). El aviso de ola de frío se levantó el 01-23 (10:00) para Busan, Daegu, las cinco islas del mar del Oeste, siete distritos de Jeju y partes de Gyeongnam·Gyeongbuk·Jeonbuk, y el 01-24 (10:10) para Geomundo·Chodo. El aviso preliminar de nieve de Jeonnam terminó a las 12:00; un aviso preliminar cubre Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00 y partes de Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong para el 2 de enero madrugada·mañana (preliminar 01-3, 16:00). Actualización 16:00 KST — boletín KMA 01-29 (16:00, met:202701011600:29): la última alerta de viento fuerte, Jeju-si oeste·este y Seogwipo oeste, baja a aviso de viento fuerte (levantamiento 2 de enero noche 21:00–24:00) — no queda ninguna alerta de viento fuerte en Corea; se levanta el aviso de viento fuerte para Chungnam (Asan, Yesan, Taean, Dangjin, Seosan, Seocheon, Boryeong salvo islas, Boryeong islas, Hongseong este·oeste); la alerta de oleaje del mar interior sureste de Jeju baja a aviso (levantamiento 3 de enero mañana 09:00–12:00). El boletín 01-28 (14:00) bajó la alerta de nevadas fuertes de Ulleungdo·Dokdo a aviso. Aviso preliminar de nieve 01-3 (16:00): Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00, y para el 2 de enero madrugada·mañana (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong; Jeonbuk Gochang·Jeongeup·Buan, Jeonnam·Gwangju Jangseong). Actualización 17:00 KST — boletín KMA 01-30 (17:00, met:202701011700:30): a las 17:00 se levanta el aviso de viento fuerte para Busan (este·centro·oeste), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) y Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung norte); los avisos de oleaje cambian a las 17:00 en la costa sur del mar del Este (costa norte de Gyeongbuk) y la costa central del mar del Este (levantamiento 3 de enero noche 21:00–24:00) y a las 19:00 en el mar interior suroeste de Jeju (levantamiento 3 de enero mañana 09:00–12:00) y el mar exterior este del mar del Sur (levantamiento 3 de enero tarde 12:00–15:00), mientras que a las 19:00 se levantan los avisos de oleaje de la costa sur del mar del Este (costa sur oeste·central de Gyeongnam, este de Geoje) y la costa oeste del mar del Sur. Sigue el aviso de viento fuerte para Ulsan (desde las 02:00; levantamiento 2 de enero amanecer 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk (montañas Yeongdeok·Pohang·Yeongyang·Bonghwa y llanura·montaña de Uljin, Gyeongju), Jeonbuk, los demás distritos de Jeonnam·Gwangju (Goheung sur·Haenam norte·sur·Muan norte·sur·Yeongam·Hampyeong·Mokpo·Sinan salvo Heuksan-myeon·Jindo·Yeonggwang salvo Nakwol-myeon·Yeonggwang Nakwol-myeon·Wando salvo Yeoseodo·Haenam sur·Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo), las islas del mar del Oeste (Baengnyeong·Daecheong), Ulleungdo·Dokdo y el resto de Jeju (todo Jeju a las 17:00 — el boletín de las 18:00 (01-31) levantó el aviso para la montaña de Jeju·Chuja-do·Seogwipo sur·este·media montaña; Jeju-si oeste·este·Seogwipo oeste y Jeju-si norte·media montaña siguen hasta la noche del 2 de enero 21:00–24:00). Actualización 18:00 KST — boletín KMA 01-31 (18:00, met:202701011800:31): se levanta a las 18:00 el aviso de viento fuerte para la montaña de Jeju, Chuja-do y Seogwipo sur·este·media montaña; se emite aviso de nevadas fuertes para Chungnam (islas Boryeong a las 18:00; Taian a las 18:50 por el 01-33); los avisos de oleaje cambian para el mar exterior sureste de Jeju a las 18:00 (levantamiento 3 de enero tarde 15:00–18:00) y para el mar exterior suroeste de Jeju (levantamiento 3 de enero mañana 09:00–12:00) y el mar exterior este del mar del Sur (levantamiento 3 de enero tarde 15:00–18:00) a las 20:00. El boletín de las 18:30 (01-32) levanta el aviso de nevadas fuertes para Jeonnam·Gwangju (Yeongam, Hampyeong, Mokpo, Sinan salvo Heuksan-myeon, Yeonggwang salvo Nakwol-myeon, Yeonggwang Nakwol-myeon, Haenam norte, Muan norte·sur); el aviso preliminar de las 18:40 (01-4) añade Jeonnam·Gwangju (Hampyeong, Yeonggwang salvo Nakwol-myeon, Muan norte·sur) al aviso preliminar de nieve para el 2 de enero mañana (06:00–12:00). El aviso de viento fuerte sigue para Jeju-si oeste·este·Seogwipo oeste y Jeju-si norte·media montaña (levantamiento 2 de enero noche 21:00–24:00), Ulsan (levantamiento 2 de enero amanecer 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk, Jeonbuk, los demás distritos de Jeonnam·Gwangju, las islas del mar del Oeste (Baengnyeong·Daecheong) y Ulleungdo·Dokdo; el aviso de nevadas fuertes sigue para la montaña de Jeju·Jeju-si media montaña·Seogwipo media montaña, Ulleungdo·Dokdo y Chungnam (islas Boryeong; Taian a las 18:50 por el 01-33); el boletín de las 18:50 (01-33) emite un aviso de nevadas fuertes para Chungnam (Taian) y lo saca del aviso preliminar de nieve; el aviso de ola de frío para Seúl·Incheon (salvo Ongjin)·Gyeonggi sigue. Actualización 19:30 KST — boletín KMA 01-34 (19:30, met:202701011930:34; la tabla de avisos rige desde las 20:00): se emite aviso de viento fuerte para Gangwon (Sokcho·Goseong·Yangyang llanura y montaña, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung montaña y llanura de Gangneung; levantamiento 2 de enero tarde 15:00–18:00) y aviso de nevadas fuertes para Chungnam (Seocheon, Boryeong salvo islas); Seocheon y Boryeong salvo islas salen del aviso preliminar de nieve (Taian salió a las 18:50 por el 01-33). El aviso preliminar de nieve cubre Chungnam (Dangjin·Seosan·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00, Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong para el 2 de enero madrugada·mañana y además Jeonnam·Gwangju (Hampyeong·Yeonggwang salvo Nakwol-myeon·Muan norte·sur), Jeonbuk (Gochang·Jeongeup·Buan salvo Wido-myeon) y Jeonnam·Gwangju (Jangseong) para el 2 de enero mañana. Sigue el aviso de viento fuerte para Jeju-si oeste·este·Seogwipo oeste y Jeju-si norte·Jeju-si media montaña (levantamiento 2 de enero noche 21:00–24:00), Ulsan (levantamiento 2 de enero amanecer 03:00–06:00), Gangwon (Donghae·Samcheok y las zonas nuevas), Gyeongbuk, Jeonbuk, el resto de Jeonnam·Gwangju, las islas del mar del Oeste (Baengnyeong·Daecheong) y Ulleungdo·Dokdo; el aviso de nevadas fuertes sigue para la montaña de Jeju·Jeju-si media montaña·Seogwipo media montaña, Ulleungdo·Dokdo y Chungnam (Taian·Seocheon·Boryeong salvo islas·islas Boryeong); el aviso de ola de frío para Seúl·Incheon (salvo Ongjin)·Gyeonggi sigue.',
        'status_b': 'Hoy, viernes 1 de enero (Año Nuevo): están confirmados 105 de los 109 (105/109) — 93 abiertos, 6 abiertos con aviso, 6 cerrados; los otros 4 son puntos de calle semanales. Cerrados: DDP (#13), The Hyundai Seoul (#17), Jinju-jip (#53), el Museo Nacional (#66), Leeum (#78) y MMCA Seúl (#81), más el centro de información de Huinnyeoul; el observatorio de N Seoul Tower cierra hoy hasta el 31 de marzo (teleférico 06:00–23:00). Abiertos: Gyeongbokgung 09:00–17:00 (última entrada 16:00), Deoksugung 09:00–21:00, Jongmyo visita general 09:00–17:30, Coffee Hanyakbang 11:00–20:00, Tongin Market y su cafetería 11:00–16:00, Coex Aquarium 10:00–20:00, Seoul Sky 10:30–23:00, Seongsan Ilchulbong 06:00–18:00, Manjanggul 09:00–17:00. Último día del Festival Seongsan Ilchul: reparto de tteokguk de las 08:00 y subida al amanecer de las 06:10 cancelados (aviso 15:58 KST, 31 dic). Las calles Jongno siguen cerradas hasta las 07:00 por la campana de Bosingak. Tiempo: el boletín de las 19:30 (01-34; en vigor 19:30, tabla desde las 20:00) emite un aviso de viento fuerte para Gangwon (Sokcho·Goseong·Yangyang llanura y montaña, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung montaña y llanura de Gangneung; levantamiento 2 de enero tarde 15:00–18:00) y un aviso de nevadas fuertes para Chungnam (Seocheon, Boryeong salvo islas). El boletín de las 18:00 (01-31) levanta a las 18:00 el aviso de viento fuerte para la montaña de Jeju, Chuja-do y Seogwipo sur·este·media montaña; emite un aviso de nevadas fuertes para Chungnam (islas Boryeong a las 18:00; Taian a las 18:50 por el 01-33); los avisos de oleaje cambian para el mar exterior sureste de Jeju (18:00) y el mar exterior suroeste de Jeju·mar exterior este del mar del Sur (20:00); el boletín de las 18:30 (01-32) levanta el aviso de nevadas fuertes para Jeonnam·Gwangju (Yeongam·Hampyeong·Mokpo·Sinan salvo Heuksan-myeon·Yeonggwang salvo Nakwol-myeon·Yeonggwang Nakwol-myeon·Haenam norte·Muan norte·sur). El boletín de las 17:00 (01-30) levanta a las 17:00 el aviso de viento fuerte para Busan (este·centro·oeste), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) y Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung norte), con cambios de oleaje en el mar del Este sur·central (17:00) y el mar del Sur·suroeste de Jeju (19:00). El boletín de las 16:00 (01-29) baja a aviso de viento fuerte la última alerta, Jeju-si oeste·este·Seogwipo oeste (desde las 22:00 del 31 de diciembre; levantamiento 2 ene noche 21:00–24:00) — no queda ninguna alerta de viento fuerte en Corea; se levanta el aviso de viento fuerte para Chungnam (Asan·Yesan·Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong); la alerta de oleaje del mar interior sureste de Jeju baja a aviso. Aviso de viento fuerte: Jeju-si oeste·este·Seogwipo oeste (16:00; levantamiento 2 ene noche), Jeju-si norte·Jeju-si media montaña (13:00; levantamiento 2 ene noche) — montaña de Jeju·Seogwipo media montaña·Seogwipo sur·Chuja-do·Seogwipo este levantados a las 18:00 (01-31) — costa sur de Jeonnam·Gwangju (13:00; levantamiento 3 ene amanecer), Ulsan (desde las 02:00; levantamiento 2 ene amanecer), Gangwon Donghae·Samcheok (06:00; levantamiento 2 ene tarde) más Sokcho·Goseong·Yangyang llanura y montaña, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung montaña y llanura de Gangneung (19:30, 01-34), Gyeongbuk (montañas Yeongdeok·Pohang·Uljin·Yeongyang·Bonghwa, Gyeongju), Jeonbuk, Jeonnam·Gwangju, islas del mar del Oeste (Baengnyeong·Daecheong; desde las 11:00), Ulleungdo·Dokdo. Aviso de nevadas fuertes: Ulleungdo·Dokdo (desde las 14:00, bajado de alerta por el 01-28), Chungnam (Taian desde las 18:50 por el 01-33, islas Boryeong desde las 18:00 por el 01-31, Seocheon·Boryeong salvo islas desde las 19:30 por el 01-34), montaña de Jeju (desde las 17:00 del 31 dic)·Jeju-si·Seogwipo media montaña (desde las 03:30); el boletín de las 18:30 (01-32) levantó el aviso de nevadas fuertes de Jeonnam·Gwangju (Mokpo·Yeonggwang Nakwol-myeon·Haenam norte, Sinan salvo Heuksan-myeon·Muan norte·sur, Yeongam, Hampyeong·Yeonggwang salvo Nakwol-myeon). Aviso preliminar de nieve: Chungnam (Dangjin·Seosan·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00, partes de Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong para el 2 de enero madrugada·mañana y además Jeonnam·Gwangju (Hampyeong·Yeonggwang salvo Nakwol-myeon·Muan norte·sur), Jeonbuk (Gochang·Jeongeup·Buan salvo Wido-myeon) y Jeonnam·Gwangju (Jangseong) para el 2 de enero mañana (01-3·01-4); Taian salió a las 18:50 (01-33) y Seocheon·Boryeong salvo islas a las 19:30 (01-34). Alerta de ola de frío: montañas de Gangwon·montaña de Bonghwa; aviso de ola de frío: Seúl·Incheon (salvo Ongjin)·Gyeonggi·partes de Gangwon·Chungnam (Cheonan·Gyeryong)·Chungbuk·Gyeongbuk·Sejong norte (levantado el 01-23 para Busan·Daegu·Jeju·cinco islas del mar del Oeste y partes de Gyeongnam·Gyeongbuk·Jeonbuk). Aviso de sequedad: costa este de Gangwon·Gyeongbuk (Yeongdeok·Pohang·Uljin).Seúl: despejado, −12 °C a las {time} (sensación −21 °C), máxima −6 °C, mínima −13 °C, sin precipitación. Últimos boletines de la KMA: el 01-22 (09:30) puso a Sinan·Muan norte·Muan sur (Jeonnam·Gwangju) bajo aviso de nevadas fuertes y levantó Gwangju oeste·Jangseong·Jangheung; el 01-23 (10:00) levantó el aviso de ola de frío de las cinco islas del mar del Oeste, cuatro llanuras de Gangwon (Sokcho·Goseong·Yangyang·Gangneung), partes de Daegu·Gyeongbuk·Busan·Gyeongnam, Jinan·Jangsu, Jeonnam·Gwangju y siete distritos de Jeju, y lo cambió para la montaña de Yangyang (Gangwon); el 01-24 (10:10) levantó el aviso de nevadas fuertes de Naju sureste y el de ola de frío de Geomundo·Chodo. El 01-18 (07:30, cambio de alerta de oleaje) y el 01-19 (07:40, aviso de nevadas fuertes) fueron boletines de Jeonnam·Gwangju. Actualización 12:00 KST — KMA 01-25 (11:00): alerta de nevadas fuertes para Ulleungdo·Dokdo (cambiada de aviso); aviso de viento fuerte para las islas del mar del Oeste (Baengnyeong·Daecheong) y Gunsan Eocheongdo; aviso de sequedad para Gyeongbuk (Yeongdeok·Pohang·montaña de Uljin); cambios en el aviso de oleaje del mar exterior central del Oeste. 01-26 (12:00): aviso de viento fuerte levantado para Incheon, Gyeonggi (Ansan·Siheung·Gimpo·Pyeongtaek·Hwaseong), las islas del mar del Oeste (Yeonpyeong·Udo), Chungbuk (Yeongdong) y Jeonnam·Gwangju (Gwangju oeste·este, Damyang, Jangseong, Hwasun, Naju sureste·noroeste, Gokseong norte·sur, Gurye llanura·montaña); aviso de nevadas fuertes emitido para Mokpo·Yeonggwang Nakwol-myeon·Haenam norte y levantado para Buan (salvo Wido-myeon); aviso de oleaje levantado en la costa central del mar del Oeste (Incheon·Gyeonggi costa norte y sur; 13:00); alertas de oleaje cambiadas en la costa sur del mar del Este (Gyeongbuk costa norte)·costa central del mar del Este (14:00). Actualización 13:00 KST — KMA 01-27 (13:00, met:202701011300:27): la alerta de viento fuerte bajó a aviso de viento fuerte para la montaña de Jeju·Seogwipo media montaña (levantamiento 1 de enero noche 21:00–24:00), Jeju-si norte·Jeju-si media montaña (levantamiento 2 de enero noche 21:00–24:00) y la costa sur de Jeonnam·Gwangju (Yeosu, Geomundo·Chodo, Wando Yeoseodo, Heuksando·Hongdo; levantamiento 3 de enero amanecer 03:00–06:00); se levantó el aviso de viento fuerte para Gyeongbuk (Yeongju) y Gyeongnam (Hadong sur, Sancheong norte·suroeste·sureste, Hapcheon noroeste·sur); se levantó el aviso de nevadas fuertes para Jeonbuk (Gochang) y Jeonnam·Gwangju (Naju noroeste); un cambio de aviso de oleaje entra en vigor a las 15:00 para el mar del Oeste sur (interior norte·interior sur·exterior sur), mar del Sur oeste exterior y la costa de Jeju (norte·este·oeste; levantamiento 3 de enero amanecer 03:00–06:00). El aviso de ola de frío se levantó el 01-23 (10:00) para Busan, Daegu, las cinco islas del mar del Oeste, siete distritos de Jeju y partes de Gyeongnam·Gyeongbuk·Jeonbuk, y el 01-24 (10:10) para Geomundo·Chodo. El aviso preliminar de nieve de Jeonnam terminó a las 12:00; un aviso preliminar cubre Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00 y partes de Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong para el 2 de enero madrugada·mañana (preliminar 01-3, 16:00). Actualización 16:00 KST — boletín KMA 01-29 (16:00, met:202701011600:29): la última alerta de viento fuerte, Jeju-si oeste·este y Seogwipo oeste, baja a aviso de viento fuerte (levantamiento 2 de enero noche 21:00–24:00) — no queda ninguna alerta de viento fuerte en Corea; se levanta el aviso de viento fuerte para Chungnam (Asan, Yesan, Taean, Dangjin, Seosan, Seocheon, Boryeong salvo islas, Boryeong islas, Hongseong este·oeste); la alerta de oleaje del mar interior sureste de Jeju baja a aviso (levantamiento 3 de enero mañana 09:00–12:00). El boletín 01-28 (14:00) bajó la alerta de nevadas fuertes de Ulleungdo·Dokdo a aviso. Aviso preliminar de nieve 01-3 (16:00): Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00, y para el 2 de enero madrugada·mañana (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong; Jeonbuk Gochang·Jeongeup·Buan, Jeonnam·Gwangju Jangseong). Actualización 17:00 KST — boletín KMA 01-30 (17:00, met:202701011700:30): a las 17:00 se levanta el aviso de viento fuerte para Busan (este·centro·oeste), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) y Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung norte); los avisos de oleaje cambian a las 17:00 en la costa sur del mar del Este (costa norte de Gyeongbuk) y la costa central del mar del Este (levantamiento 3 de enero noche 21:00–24:00) y a las 19:00 en el mar interior suroeste de Jeju (levantamiento 3 de enero mañana 09:00–12:00) y el mar exterior este del mar del Sur (levantamiento 3 de enero tarde 12:00–15:00), mientras que a las 19:00 se levantan los avisos de oleaje de la costa sur del mar del Este (costa sur oeste·central de Gyeongnam, este de Geoje) y la costa oeste del mar del Sur. Sigue el aviso de viento fuerte para Ulsan (desde las 02:00; levantamiento 2 de enero amanecer 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk (montañas Yeongdeok·Pohang·Yeongyang·Bonghwa y llanura·montaña de Uljin, Gyeongju), Jeonbuk, los demás distritos de Jeonnam·Gwangju (Goheung sur·Haenam norte·sur·Muan norte·sur·Yeongam·Hampyeong·Mokpo·Sinan salvo Heuksan-myeon·Jindo·Yeonggwang salvo Nakwol-myeon·Yeonggwang Nakwol-myeon·Wando salvo Yeoseodo·Haenam sur·Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo), las islas del mar del Oeste (Baengnyeong·Daecheong), Ulleungdo·Dokdo y el resto de Jeju (todo Jeju a las 17:00 — el boletín de las 18:00 (01-31) levantó el aviso para la montaña de Jeju·Chuja-do·Seogwipo sur·este·media montaña; Jeju-si oeste·este·Seogwipo oeste y Jeju-si norte·media montaña siguen hasta la noche del 2 de enero 21:00–24:00). Actualización 18:00 KST — boletín KMA 01-31 (18:00, met:202701011800:31): se levanta a las 18:00 el aviso de viento fuerte para la montaña de Jeju, Chuja-do y Seogwipo sur·este·media montaña; se emite aviso de nevadas fuertes para Chungnam (islas Boryeong a las 18:00; Taian a las 18:50 por el 01-33); los avisos de oleaje cambian para el mar exterior sureste de Jeju a las 18:00 (levantamiento 3 de enero tarde 15:00–18:00) y para el mar exterior suroeste de Jeju (levantamiento 3 de enero mañana 09:00–12:00) y el mar exterior este del mar del Sur (levantamiento 3 de enero tarde 15:00–18:00) a las 20:00. El boletín de las 18:30 (01-32) levanta el aviso de nevadas fuertes para Jeonnam·Gwangju (Yeongam, Hampyeong, Mokpo, Sinan salvo Heuksan-myeon, Yeonggwang salvo Nakwol-myeon, Yeonggwang Nakwol-myeon, Haenam norte, Muan norte·sur); el aviso preliminar de las 18:40 (01-4) añade Jeonnam·Gwangju (Hampyeong, Yeonggwang salvo Nakwol-myeon, Muan norte·sur) al aviso preliminar de nieve para el 2 de enero mañana (06:00–12:00). El aviso de viento fuerte sigue para Jeju-si oeste·este·Seogwipo oeste y Jeju-si norte·media montaña (levantamiento 2 de enero noche 21:00–24:00), Ulsan (levantamiento 2 de enero amanecer 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk, Jeonbuk, los demás distritos de Jeonnam·Gwangju, las islas del mar del Oeste (Baengnyeong·Daecheong) y Ulleungdo·Dokdo; el aviso de nevadas fuertes sigue para la montaña de Jeju·Jeju-si media montaña·Seogwipo media montaña, Ulleungdo·Dokdo y Chungnam (islas Boryeong; Taian a las 18:50 por el 01-33); el boletín de las 18:50 (01-33) emite un aviso de nevadas fuertes para Chungnam (Taian) y lo saca del aviso preliminar de nieve; el aviso de ola de frío para Seúl·Incheon (salvo Ongjin)·Gyeonggi sigue. Actualización 19:30 KST — boletín KMA 01-34 (19:30, met:202701011930:34; la tabla de avisos rige desde las 20:00): se emite aviso de viento fuerte para Gangwon (Sokcho·Goseong·Yangyang llanura y montaña, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung montaña y llanura de Gangneung; levantamiento 2 de enero tarde 15:00–18:00) y aviso de nevadas fuertes para Chungnam (Seocheon, Boryeong salvo islas); Seocheon y Boryeong salvo islas salen del aviso preliminar de nieve (Taian salió a las 18:50 por el 01-33). El aviso preliminar de nieve cubre Chungnam (Dangjin·Seosan·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00, Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong para el 2 de enero madrugada·mañana y además Jeonnam·Gwangju (Hampyeong·Yeonggwang salvo Nakwol-myeon·Muan norte·sur), Jeonbuk (Gochang·Jeongeup·Buan salvo Wido-myeon) y Jeonnam·Gwangju (Jangseong) para el 2 de enero mañana. Sigue el aviso de viento fuerte para Jeju-si oeste·este·Seogwipo oeste y Jeju-si norte·Jeju-si media montaña (levantamiento 2 de enero noche 21:00–24:00), Ulsan (levantamiento 2 de enero amanecer 03:00–06:00), Gangwon (Donghae·Samcheok y las zonas nuevas), Gyeongbuk, Jeonbuk, el resto de Jeonnam·Gwangju, las islas del mar del Oeste (Baengnyeong·Daecheong) y Ulleungdo·Dokdo; el aviso de nevadas fuertes sigue para la montaña de Jeju·Jeju-si media montaña·Seogwipo media montaña, Ulleungdo·Dokdo y Chungnam (Taian·Seocheon·Boryeong salvo islas·islas Boryeong); el aviso de ola de frío para Seúl·Incheon (salvo Ongjin)·Gyeonggi sigue.',
        'status_rows': [['Hoy, vie 1 ene',
                         'Hoy, vie 1 ene (Año Nuevo): 105/109 confirmados — 93 abiertos, 6 con aviso, 6 cerrados (DDP·Hyundai Seoul·Jinju-jip·Museo Nacional·Leeum·MMCA Seúl); 4 semanales. Centro de información de Huinnyeoul cerrado; observatorio de N Seoul Tower cerrado 1 ene–31 mar. Último día del Festival Seongsan Ilchul: reparto de tteokguk 08:00 y subida 06:10 cancelados. Jongno cerrado hasta 07:00. Boletín 19:30 (01-34; en vigor 19:30, tabla desde las 20:00): aviso de viento fuerte para Gangwon (Sokcho·Goseong·Yangyang llanura y montaña, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung montaña y llanura de Gangneung; levantamiento 2 ene tarde 15:00–18:00), aviso de nevadas fuertes para Chungnam (Seocheon, Boryeong salvo islas); boletín 18:00 (01-31): se levanta a las 18:00 el aviso de viento fuerte para la montaña de Jeju·Chuja-do·Seogwipo sur·este·media montaña, aviso de nevadas fuertes para Chungnam (islas Boryeong a las 18:00; Taian a las 18:50 por el 01-33), cambios de oleaje (mar exterior sureste de Jeju 18:00; mar exterior suroeste de Jeju·mar exterior este del mar del Sur 20:00); boletín 18:30 (01-32): se levanta el aviso de nevadas fuertes de Jeonnam·Gwangju; boletín 17:00 (01-30): se levanta el aviso de viento fuerte para Busan (este·centro·oeste), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) y Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung norte) a las 17:00, con cambios de oleaje; boletín 16:00 (01-29): la última alerta de viento fuerte (Jeju-si oeste·este·Seogwipo oeste, levantamiento 2 ene noche) baja a aviso — ninguna alerta de viento fuerte en Corea; aviso de viento fuerte levantado en Chungnam; el boletín 13:00 (01-27) bajó a aviso la montaña de Jeju·Jeju-si norte·media montaña·Seogwipo media montaña y Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo, levantó el aviso para Gyeongbuk (Yeongju)·Gyeongnam (Hadong sur, Sancheong, Hapcheon) y el aviso de nevadas fuertes para Gochang·Naju noroeste; 01-28 (14:00) la alerta de nevadas fuertes de Ulleungdo·Dokdo pasó a aviso. Aviso de nevadas fuertes 03:30 media montaña Jeju-si·Seogwipo (01-9), montaña de Jeju (12-359), Ulleungdo·Dokdo (14:00, 01-28), Chungnam (islas Boryeong 18:00, Taian 18:50, Seocheon·Boryeong salvo islas 19:30 por el 01-34; Jeonnam·Gwangju levantado 18:30 por el 01-32); aviso de viento fuerte Jeju-si oeste·este·Seogwipo oeste (16:00) y Jeju-si norte·media montaña (13:00) — resto de Jeju levantado 18:00 — desde 01:00 Ulsan (12-363), Gangwon (Donghae·Samcheok desde las 06:00 y Sokcho·Goseong·Yangyang llanura y montaña, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung montaña y llanura de Gangneung desde las 19:30 por el 01-34), Gyeongbuk, Jeonbuk, Jeonnam·Gwangju, islas del mar del Oeste, Ulleungdo·Dokdo; aviso de ola de frío Seúl·Incheon (salvo Ongjin)·Gyeonggi·partes de Gangwon·Chungbuk·Gyeongbuk (Busan·Jeju levantados 01-23).'],
                        ['Mañana, sáb 2 ene',
                         'Sin cierres; horario de fin de semana. Despejado −4/−10 °C. Jeju: los avisos de viento fuerte (Jeju-si oeste·este·Seogwipo oeste, bajados de alerta a las 16:00; y Jeju-si norte·media montaña) se levantan el 2 de enero de noche 21:00–24:00; la montaña de Jeju·Chuja-do·Seogwipo sur·este·media montaña se levantaron hoy a las 18:00 (01-31); el aviso de Ulsan se levanta el 2 de enero al amanecer 03:00–06:00 (Busan se levantó hoy a las 17:00); el aviso de Gangwon (Donghae·Samcheok y las zonas nuevas del 01-34) y el de Gyeongbuk se levantan el 2 de enero por la tarde 15:00–18:00.'],
                        ['Seúl hoy',
                         'Seúl hoy: despejado, −12 °C a las {time} (sensación −21 °C), viento noroeste 20 '
                         'km/h, humedad 52 %; despejado, máxima −6 °C y mínima −13 °C, 0 % de precipitación; '
                         'amanecer 07:46, atardecer 17:24'],
                        ['Vie 1 ene – jue 7 ene',
                         'Sáb 2 ene: sin cierres. Dom 3 ene: seis cierres dominicales (#1·10·39·49·53·102). '
                         'Lun 4 ene: #35·41·61·78 + cafetería de Tongin (protesta estación de Seúl 08:00, '
                         'City Hall 14:00). Mar 5 ene: #14·22·67. Mié 6 ene: #96·101. Jue 7 ene: sin '
                         'cierres.']],
        'go_h': 'Horario de hoy y la semana',
        'go_lead': 'Viernes 1 de enero (Año Nuevo): cierran seis de los 109 verificados; 93 abiertos, 6 con '
                   'aviso, 4 semanales — Gyeongbokgung, Deoksugung y Jongmyo abiertos; observatorio de N '
                   'Seoul Tower cerrado hasta el 31 de marzo.',
        'go': [['Hoy, viernes 1 de enero',
                'Seis de los 105 confirmados hoy (105/109; 4 puntos de calle semanales) cierran por Año '
                'Nuevo: DDP (#13), The Hyundai Seoul (#17), Jinju-jip (#53), el Museo Nacional de Corea '
                '(#66), Leeum (#78) y MMCA Seúl (#81). También cierran el centro de información de '
                'Huinnyeoul (#24, aldea abierta) y el observatorio de N Seoul Tower (cerrado 1 de enero–31 '
                'de marzo; teleférico 06:00–23:00 hoy). Abiertos: Gyeongbokgung 09:00–17:00 (última entrada '
                '16:00), Deoksugung 09:00–21:00, Jongmyo visita general 09:00–17:30 (última entrada 16:30), '
                'Coffee Hanyakbang 11:00–20:00, Daeseong Galbi 11:00–21:00, Tongin Market y su cafetería '
                '11:00–16:00, Onion Anguk 09:00–22:00, Del Mondo 06:00–24:00, Seoul Sky 10:30–23:00, Coex '
                'Aquarium 10:00–20:00, Manseon Hof 12:00–05:00. Las calles Jongno siguen cerradas hasta las '
                '07:00 tras la campana de Bosingak. Seoul Metro: avisos de protesta el 4 de enero a las '
                '08:00 en la estación de Seúl (línea 4) y a las 14:00 en City Hall (línea 2).'],
               ['Área capital y Corea: qué dicen los avisos ahora',
                'A las {time} KST la tabla de avisos de la KMA (boletín 01-31, emitido a las 18:00, en vigor a las 18:00 — cambios de oleaje 20:00, el 01-32 18:30 levanta el aviso de nevadas fuertes de Jeonnam·Gwangju) muestra que no queda ninguna alerta de viento fuerte en Corea — el boletín de las 18:00 (01-31) levanta a las 18:00 el aviso de viento fuerte para la montaña de Jeju, Chuja-do y Seogwipo sur·este·media montaña, emite un aviso de nevadas fuertes para Chungnam (islas Boryeong a las 18:00; Taian a las 18:50 por el 01-33), cambia los avisos de oleaje para el mar exterior sureste de Jeju (18:00) y el mar exterior suroeste de Jeju·mar exterior este del mar del Sur (20:00), y el boletín de las 18:30 (01-32) levanta el aviso de nevadas fuertes para Jeonnam·Gwangju (Yeongam·Hampyeong·Mokpo·Sinan salvo Heuksan-myeon·Yeonggwang salvo Nakwol-myeon·Yeonggwang Nakwol-myeon·Haenam norte·Muan norte·sur); un aviso de viento fuerte sigue para Jeju-si oeste·este y Seogwipo oeste (desde las 22:00 del 31 de diciembre; bajada a aviso a las 16:00; levantamiento 2 de enero noche 21:00–24:00) y Jeju-si norte·Jeju-si media montaña (desde las 13:00; levantamiento 2 de enero noche), la costa sur de Jeonnam·Gwangju (Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo; desde las 13:00; levantamiento 3 de enero amanecer 03:00–06:00), Ulsan (desde las 02:00; levantamiento 2 de enero amanecer 03:00–06:00), Gangwon (Donghae·Samcheok, llanura y montaña; 06:00; levantamiento 2 de enero tarde 15:00–18:00), Gyeongbuk (montañas Yeongdeok·Pohang·Yeongyang·Bonghwa y llanura·montaña de Uljin, Gyeongju; desde las 01:00; levantamiento 2 de enero tarde), Jeonbuk (desde las 19:00 del 31 de diciembre; levantamiento 1 de enero noche), distritos de Jeonnam·Gwangju (desde las 20:00–00:00; levantamiento 1 de enero noche), las islas del mar del Oeste (Baengnyeong·Daecheong; desde las 11:00; levantamiento 1 de enero noche) y Ulleungdo·Dokdo (desde las 01:00; levantamiento 3 de enero noche); un aviso de nevadas fuertes para Ulleungdo·Dokdo (desde las 14:00, bajado de alerta por el 01-28), la montaña de Jeju·Jeju-si media montaña·Seogwipo media montaña y Chungnam (islas Boryeong desde las 18:00, Taian desde las 18:50 por el 01-33; Jeonnam·Gwangju levantado 18:30 por el 01-32); un aviso preliminar de nieve desde las 16:00 para Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00 y para el 2 de enero madrugada·mañana (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong); una alerta de ola de frío para las montañas de Gangwon (Samcheok·Goseong·Hongcheon·Yanggu) y la montaña de Bonghwa; un aviso de ola de frío para Seúl, Incheon (salvo Ongjin), Gyeonggi, partes de Gangwon·Chungnam (Cheonan·Gyeryong)·Chungbuk·Gyeongbuk y Sejong norte; un aviso de sequedad para la costa este de Gangwon y Gyeongbuk (Yeongdeok·Pohang·Uljin). El boletín de las 13:00 (01-27) bajó a aviso de viento fuerte la alerta de la montaña de Jeju·Jeju-si norte·Jeju-si media montaña·Seogwipo media montaña y la de la costa sur de Jeonnam·Gwangju (Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo), y levantó el aviso de viento fuerte para Gyeongbuk (Yeongju) y Gyeongnam (Hadong sur, Sancheong norte·suroeste·sureste, Hapcheon noroeste·sur) y el aviso de nevadas fuertes para Jeonbuk (Gochang) y Jeonnam·Gwangju (Naju noroeste); su cambio de aviso de oleaje entró en vigor a las 15:00. El boletín de las 16:00 (01-29, met:202701011600:29) bajó la última alerta de viento fuerte (Jeju-si oeste·este y Seogwipo oeste) a aviso de viento fuerte — no queda ninguna alerta de viento fuerte en Corea —, levantó el aviso de viento fuerte para Chungnam (Asan, Yesan, Taean, Dangjin, Seosan, Seocheon, Boryeong salvo islas, Boryeong islas, Hongseong este·oeste) y bajó la alerta de oleaje del mar interior sureste de Jeju a aviso (levantamiento 3 de enero mañana 09:00–12:00); el 01-28 (14:00) bajó la alerta de nevadas fuertes de Ulleungdo·Dokdo a aviso. Últimos boletines de la KMA: el 01-22 (09:30) puso a Sinan·Muan norte·Muan sur (Jeonnam·Gwangju) bajo aviso de nevadas fuertes y levantó Gwangju oeste·Jangseong·Jangheung; el 01-23 (10:00) levantó el aviso de ola de frío de las cinco islas del mar del Oeste, cuatro llanuras de Gangwon (Sokcho·Goseong·Yangyang·Gangneung), partes de Daegu·Gyeongbuk·Busan·Gyeongnam, Jinan·Jangsu, Jeonnam·Gwangju y siete distritos de Jeju, y lo cambió para la montaña de Yangyang (Gangwon); el 01-24 (10:10) levantó el aviso de nevadas fuertes de Naju sureste y el de ola de frío de Geomundo·Chodo. El 01-18 (07:30, cambio de alerta de oleaje) y el 01-19 (07:40, aviso de nevadas fuertes) fueron boletines de Jeonnam·Gwangju. Actualización 12:00 KST — KMA 01-25 (11:00): alerta de nevadas fuertes para Ulleungdo·Dokdo (cambiada de aviso); aviso de viento fuerte para las islas del mar del Oeste (Baengnyeong·Daecheong) y Gunsan Eocheongdo; aviso de sequedad para Gyeongbuk (Yeongdeok·Pohang·montaña de Uljin); cambios en el aviso de oleaje del mar exterior central del Oeste. 01-26 (12:00): aviso de viento fuerte levantado para Incheon, Gyeonggi (Ansan·Siheung·Gimpo·Pyeongtaek·Hwaseong), las islas del mar del Oeste (Yeonpyeong·Udo), Chungbuk (Yeongdong) y Jeonnam·Gwangju (Gwangju oeste·este, Damyang, Jangseong, Hwasun, Naju sureste·noroeste, Gokseong norte·sur, Gurye llanura·montaña); aviso de nevadas fuertes emitido para Mokpo·Yeonggwang Nakwol-myeon·Haenam norte y levantado para Buan (salvo Wido-myeon); aviso de oleaje levantado en la costa central del mar del Oeste (Incheon·Gyeonggi costa norte y sur; 13:00); alertas de oleaje cambiadas en la costa sur del mar del Este (Gyeongbuk costa norte)·costa central del mar del Este (14:00). Actualización 13:00 KST — KMA 01-27 (13:00, met:202701011300:27): la alerta de viento fuerte bajó a aviso de viento fuerte para la montaña de Jeju·Seogwipo media montaña (levantamiento 1 de enero noche 21:00–24:00), Jeju-si norte·Jeju-si media montaña (levantamiento 2 de enero noche 21:00–24:00) y la costa sur de Jeonnam·Gwangju (Yeosu, Geomundo·Chodo, Wando Yeoseodo, Heuksando·Hongdo; levantamiento 3 de enero amanecer 03:00–06:00); se levantó el aviso de viento fuerte para Gyeongbuk (Yeongju) y Gyeongnam (Hadong sur, Sancheong norte·suroeste·sureste, Hapcheon noroeste·sur); se levantó el aviso de nevadas fuertes para Jeonbuk (Gochang) y Jeonnam·Gwangju (Naju noroeste); un cambio de aviso de oleaje entra en vigor a las 15:00 para el mar del Oeste sur (interior norte·interior sur·exterior sur), mar del Sur oeste exterior y la costa de Jeju (norte·este·oeste; levantamiento 3 de enero amanecer 03:00–06:00). El aviso de ola de frío se levantó el 01-23 (10:00) para Busan, Daegu, las cinco islas del mar del Oeste, siete distritos de Jeju y partes de Gyeongnam·Gyeongbuk·Jeonbuk, y el 01-24 (10:10) para Geomundo·Chodo. El aviso preliminar de nieve de Jeonnam terminó a las 12:00; un aviso preliminar cubre Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00 y partes de Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong para el 2 de enero madrugada·mañana (preliminar 01-3, 16:00). Actualización 16:00 KST — boletín KMA 01-29 (16:00, met:202701011600:29): la última alerta de viento fuerte, Jeju-si oeste·este y Seogwipo oeste, baja a aviso de viento fuerte (levantamiento 2 de enero noche 21:00–24:00) — no queda ninguna alerta de viento fuerte en Corea; se levanta el aviso de viento fuerte para Chungnam (Asan, Yesan, Taean, Dangjin, Seosan, Seocheon, Boryeong salvo islas, Boryeong islas, Hongseong este·oeste); la alerta de oleaje del mar interior sureste de Jeju baja a aviso (levantamiento 3 de enero mañana 09:00–12:00). El boletín 01-28 (14:00) bajó la alerta de nevadas fuertes de Ulleungdo·Dokdo a aviso. Aviso preliminar de nieve 01-3 (16:00): Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00, y para el 2 de enero madrugada·mañana (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong; Jeonbuk Gochang·Jeongeup·Buan, Jeonnam·Gwangju Jangseong). Actualización 17:00 KST — boletín KMA 01-30 (17:00, met:202701011700:30): a las 17:00 se levanta el aviso de viento fuerte para Busan (este·centro·oeste), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) y Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung norte); los avisos de oleaje cambian a las 17:00 en la costa sur del mar del Este (costa norte de Gyeongbuk) y la costa central del mar del Este (levantamiento 3 de enero noche 21:00–24:00) y a las 19:00 en el mar interior suroeste de Jeju (levantamiento 3 de enero mañana 09:00–12:00) y el mar exterior este del mar del Sur (levantamiento 3 de enero tarde 12:00–15:00), mientras que a las 19:00 se levantan los avisos de oleaje de la costa sur del mar del Este (costa sur oeste·central de Gyeongnam, este de Geoje) y la costa oeste del mar del Sur. Sigue el aviso de viento fuerte para Ulsan (desde las 02:00; levantamiento 2 de enero amanecer 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk (montañas Yeongdeok·Pohang·Yeongyang·Bonghwa y llanura·montaña de Uljin, Gyeongju), Jeonbuk, los demás distritos de Jeonnam·Gwangju (Goheung sur·Haenam norte·sur·Muan norte·sur·Yeongam·Hampyeong·Mokpo·Sinan salvo Heuksan-myeon·Jindo·Yeonggwang salvo Nakwol-myeon·Yeonggwang Nakwol-myeon·Wando salvo Yeoseodo·Haenam sur·Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo), las islas del mar del Oeste (Baengnyeong·Daecheong), Ulleungdo·Dokdo y el resto de Jeju (todo Jeju a las 17:00 — el boletín de las 18:00 (01-31) levantó el aviso para la montaña de Jeju·Chuja-do·Seogwipo sur·este·media montaña; Jeju-si oeste·este·Seogwipo oeste y Jeju-si norte·media montaña siguen hasta la noche del 2 de enero 21:00–24:00). Actualización 18:00 KST — boletín KMA 01-31 (18:00, met:202701011800:31): se levanta a las 18:00 el aviso de viento fuerte para la montaña de Jeju, Chuja-do y Seogwipo sur·este·media montaña; se emite aviso de nevadas fuertes para Chungnam (islas Boryeong a las 18:00; Taian a las 18:50 por el 01-33); los avisos de oleaje cambian para el mar exterior sureste de Jeju a las 18:00 (levantamiento 3 de enero tarde 15:00–18:00) y para el mar exterior suroeste de Jeju (levantamiento 3 de enero mañana 09:00–12:00) y el mar exterior este del mar del Sur (levantamiento 3 de enero tarde 15:00–18:00) a las 20:00. El boletín de las 18:30 (01-32) levanta el aviso de nevadas fuertes para Jeonnam·Gwangju (Yeongam, Hampyeong, Mokpo, Sinan salvo Heuksan-myeon, Yeonggwang salvo Nakwol-myeon, Yeonggwang Nakwol-myeon, Haenam norte, Muan norte·sur); el aviso preliminar de las 18:40 (01-4) añade Jeonnam·Gwangju (Hampyeong, Yeonggwang salvo Nakwol-myeon, Muan norte·sur) al aviso preliminar de nieve para el 2 de enero mañana (06:00–12:00). El aviso de viento fuerte sigue para Jeju-si oeste·este·Seogwipo oeste y Jeju-si norte·media montaña (levantamiento 2 de enero noche 21:00–24:00), Ulsan (levantamiento 2 de enero amanecer 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk, Jeonbuk, los demás distritos de Jeonnam·Gwangju, las islas del mar del Oeste (Baengnyeong·Daecheong) y Ulleungdo·Dokdo; el aviso de nevadas fuertes sigue para la montaña de Jeju·Jeju-si media montaña·Seogwipo media montaña, Ulleungdo·Dokdo y Chungnam (islas Boryeong; Taian a las 18:50 por el 01-33); el boletín de las 18:50 (01-33) emite un aviso de nevadas fuertes para Chungnam (Taian) y lo saca del aviso preliminar de nieve; el aviso de ola de frío para Seúl·Incheon (salvo Ongjin)·Gyeonggi sigue.'],
               ['La semana',
                'Sábado 2 de enero: sin cierres; horario de fin de semana. Domingo 3 de enero: seis cierres '
                'dominicales (#1, #10, #39, #49, #53, #102). Lunes 4 de enero: cierran Seongsan Ilchulbong, '
                'Deoksugung, Leeum y la cafetería de Tongin; avisos de protesta de Seoul Metro en la '
                'estación de Seúl 08:00 y City Hall 14:00. Martes 5 de enero: Gyeongbokgung, Jongmyo y '
                'Jagalchi Market. Miércoles 6 de enero: Manjanggul y Jamae Guksu. Jueves 7 de enero: sin '
                'cierres.'],
               ['Viernes de palacio: visita general de Año Nuevo',
                'Jongmyo abre hoy como día de visita general de festivo, 09:00–17:30 (última entrada 16:30); '
                'cierra los martes. Gyeongbokgung abre hoy 09:00–17:00 (última entrada 16:00) y cierra los '
                'martes; Deoksugung abre hoy 09:00–21:00 (última entrada 20:00) y cierra los lunes.'],
               ['Hoy en Seúl',
                'Horario de Año Nuevo: Coffee Hanyakbang 11:00–20:00, teleférico de N Seoul Tower '
                '06:00–23:00 (observatorio cerrado hasta el 31 de marzo), Seoul Sky 10:30–23:00, Coex '
                'Aquarium 10:00–20:00 (última entrada 19:00), Tongin Market 07:00–21:00 (cafetería '
                '11:00–16:00), Gwanghwamun Market 17:30–22:00, Seoul Light Gwanghwamun 18:00–23:00 (hasta el '
                '10 de enero; fachada hasta el 3 de enero), faroles de Cheonggyecheon 18:00–23:00, pista de '
                'hielo de Seúl Plaza 10:00–21:30 (hasta el 9 de febrero, ₩1,000).'],
               ['Hoy en Busan y Jeju Aviso 716 del sistema de buses de Jeju (06:00): la carretera 1100 está cortada, el Hallasan Snow Bus 1100·1100-1 no circula hasta que se levante el corte y la ruta 240 se desvía por Pyeonghwa-ro.',
                'Jagalchi Market está abierto (próximo cierre 5 de enero). Parque Taejongdae 05:00–24:00; su bus circular funciona (jueves–domingo). Jeju: Seongsan Ilchulbong 06:00–18:00 (entradas hasta 17:00; cierre del primer lunes 4 de enero) — el 34.º Festival Seongsan Ilchul celebra hoy su último día: reparto de tteokguk 08:00 cancelado, subida al amanecer 06:10 cancelada (aviso del festival 15:58 KST, 31 dic; retirada de pases 05:00–06:00 no realizada); Manjanggul 09:00–17:00 (cierre del primer miércoles 6 de enero); Jamae Guksu 09:00–18:00; Del Mondo 06:00–24:00. Tiempo en Jeju: aviso de nevadas fuertes 03:30 para la media montaña de Jeju-si·Seogwipo (01-9) y desde las 17:00 del 31 de diciembre para la montaña de Jeju (12-359); el boletín de las 16:00 (01-29) bajó la última alerta de viento fuerte a aviso — no queda ninguna alerta de viento fuerte en Corea; el boletín de las 18:00 (01-31) levanta el aviso de viento fuerte para la montaña de Jeju·Seogwipo media montaña·Seogwipo sur·Chuja-do·Seogwipo este — el aviso sigue para Jeju-si oeste·este·norte·media montaña y Seogwipo oeste (levantamiento 2 ene noche 21:00–24:00). Aeropuerto de Jeju a las 20:00 (METAR RKPC 011100Z): nieve débil, 3 °C, viento 310° 18 kt racha 31 kt (280°–360°), 10 km o más, cizalladura pistas 07·25. Avisos aeronáuticos de la AMO en vigor para Jeju: 3 (releído 20:27 KST, hasta las 21:00 del 1 de enero) — cizalladura (dirección de despegue) desde las 22:02 del 31 de diciembre, cizalladura (dirección de aterrizaje) desde las 22:02 del 31 de diciembre, viento fuerte desde las 21:00 del 31 de diciembre. Panel de KAC 20:20 KST: 83 vuelos cancelados — 79 nacionales (37 salidas, 42 llegadas; códigos compartidos contados una vez) y 4 internacionales (Spring Airlines 9C y Eastar Jet ZE), con otros 16 marcados con retraso (14 nacionales, 2 internacionales) — consulta a la aerolínea antes de salir. Aviso 716 del sistema de buses de Jeju (06:00): la carretera 1100 está cortada, el Hallasan Snow Bus 1100·1100-1 no circula hasta que se levante el corte y la ruta 240 se desvía por Pyeonghwa-ro.'],
               ['Dónde consultar',
                'La regla de los palacios (royal.khs.go.kr), el panel de Kakao, el registro de cierres de '
                'Jeju, los boletines de la KMA (weather.go.kr), el tiempo aeroportuario en amo.go.kr y las '
                'operaciones del aeropuerto de Jeju en airport.co.kr/jeju — cada fila enlaza su fuente al '
                'pie de esta página.']],
        'wx_h': 'Seúl hoy: despejado, −6/−13 °C, 0 % de precipitación',
        'wx_b': 'Despejado a las {time}, −12 °C (sensación −21 °C), viento noroeste 20 km/h, humedad 52 %. '
                'Hoy (1 de enero) está despejado, máxima −6 °C y mínima −13 °C, sin precipitación. Sábado '
                'mayormente despejado −4/−10 °C (0 %); domingo aguanieve −2/−12 °C (33 %); lunes '
                'parcialmente nublado 0/−5 °C (36 %); martes aguanieve −2/−9 °C (32 %); miércoles nieve '
                '−2/−9 °C (38 %); jueves despejado −3/−11 °C. Amanecer 07:46, atardecer 17:24.',
        'act': [['Tiempo en Seúl, Incheon y Gyeonggi',
                 'Tabla de avisos de la KMA a las {time} KST (boletín 01-31, emitido a las 18:00, en vigor a las 18:00 — cambios de oleaje 20:00, el 01-32 18:30 levanta el aviso de nevadas fuertes de Jeonnam·Gwangju): no queda ninguna alerta de viento fuerte en Corea — el boletín de las 18:00 (01-31) levanta a las 18:00 el aviso de viento fuerte para la montaña de Jeju, Chuja-do y Seogwipo sur·este·media montaña, emite un aviso de nevadas fuertes para Chungnam (islas Boryeong a las 18:00; Taian a las 18:50 por el 01-33) y cambia los avisos de oleaje para el mar exterior sureste de Jeju (18:00) y el mar exterior suroeste de Jeju·mar exterior este del mar del Sur (20:00); el boletín de las 18:30 (01-32) levanta el aviso de nevadas fuertes para Jeonnam·Gwangju (Yeongam·Hampyeong·Mokpo·Sinan salvo Heuksan-myeon·Yeonggwang salvo Nakwol-myeon·Yeonggwang Nakwol-myeon·Haenam norte·Muan norte·sur); el boletín de las 16:00 (01-29) bajó la última, Jeju-si oeste·este y Seogwipo oeste (desde las 22:00 del 31 de diciembre; levantamiento 2 de enero noche 21:00–24:00), a aviso de viento fuerte, levantó el aviso de viento fuerte para Chungnam (Asan·Yesan·Taean·Dangjin·Seosan·Seocheon·Boryeong salvo islas·Boryeong islas·Hongseong este·oeste) y bajó la alerta de oleaje del mar interior sureste de Jeju a aviso (levantamiento 3 de enero mañana 09:00–12:00). Siguen en vigor: un aviso de viento fuerte para Jeju-si oeste·este y Seogwipo oeste (16:00) y Jeju-si norte·Jeju-si media montaña (13:00) — montaña de Jeju·Seogwipo media montaña·Seogwipo sur·Chuja-do·Seogwipo este levantados a las 18:00 (01-31) — Ulsan (desde las 02:00; 12-363), Gangwon (Donghae·Samcheok; 01-15), Gyeongbuk (montañas Yeongdeok·Pohang·Yeongyang·Bonghwa y llanura·montaña de Uljin, Gyeongju), Jeonbuk, Jeonnam·Gwangju, las islas del mar del Oeste (Baengnyeong·Daecheong; desde las 11:00; levantamiento 1 de enero noche) y Ulleungdo·Dokdo; un aviso de nevadas fuertes para Ulleungdo·Dokdo (desde las 14:00, bajado de alerta por el 01-28), la montaña de Jeju (12-359)·Jeju-si media montaña·Seogwipo media montaña (01-9) y Chungnam (islas Boryeong desde las 18:00, Taian desde las 18:50 por el 01-33; Jeonnam·Gwangju levantado 18:30 por el 01-32); un aviso preliminar de nieve desde las 16:00 para Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00 y para el 2 de enero madrugada·mañana (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong); un aviso de ola de frío para Seúl·Incheon (salvo Ongjin)·Gyeonggi, partes de Gangwon·Chungnam (Cheonan·Gyeryong)·Chungbuk·Gyeongbuk y Sejong norte (12-355; levantado el 01-23 para Busan·Daegu·cinco islas del mar del Oeste·siete distritos de Jeju y partes de Gyeongnam·Gyeongbuk·Jeonbuk); una alerta de ola de frío para las montañas de Gangwon y la montaña de Bonghwa; un aviso de sequedad para la costa este de Gangwon y Gyeongbuk (Yeongdeok·Pohang·Uljin). Seúl: despejado, −12 °C a las {time} (sensación −21 °C), máxima −6 °C, mínima −13 °C, 0 %. Últimos boletines de la KMA: el 01-22 (09:30) puso a Sinan·Muan norte·Muan sur (Jeonnam·Gwangju) bajo aviso de nevadas fuertes y levantó Gwangju oeste·Jangseong·Jangheung; el 01-23 (10:00) levantó el aviso de ola de frío de las cinco islas del mar del Oeste, cuatro llanuras de Gangwon (Sokcho·Goseong·Yangyang·Gangneung), partes de Daegu·Gyeongbuk·Busan·Gyeongnam, Jinan·Jangsu, Jeonnam·Gwangju y siete distritos de Jeju, y lo cambió para la montaña de Yangyang (Gangwon); el 01-24 (10:10) levantó el aviso de nevadas fuertes de Naju sureste y el de ola de frío de Geomundo·Chodo. El 01-18 (07:30, cambio de alerta de oleaje) y el 01-19 (07:40, aviso de nevadas fuertes) fueron boletines de Jeonnam·Gwangju. Actualización 12:00 KST — KMA 01-25 (11:00): alerta de nevadas fuertes para Ulleungdo·Dokdo (cambiada de aviso); aviso de viento fuerte para las islas del mar del Oeste (Baengnyeong·Daecheong) y Gunsan Eocheongdo; aviso de sequedad para Gyeongbuk (Yeongdeok·Pohang·montaña de Uljin); cambios en el aviso de oleaje del mar exterior central del Oeste. 01-26 (12:00): aviso de viento fuerte levantado para Incheon, Gyeonggi (Ansan·Siheung·Gimpo·Pyeongtaek·Hwaseong), las islas del mar del Oeste (Yeonpyeong·Udo), Chungbuk (Yeongdong) y Jeonnam·Gwangju (Gwangju oeste·este, Damyang, Jangseong, Hwasun, Naju sureste·noroeste, Gokseong norte·sur, Gurye llanura·montaña); aviso de nevadas fuertes emitido para Mokpo·Yeonggwang Nakwol-myeon·Haenam norte y levantado para Buan (salvo Wido-myeon); aviso de oleaje levantado en la costa central del mar del Oeste (Incheon·Gyeonggi costa norte y sur; 13:00); alertas de oleaje cambiadas en la costa sur del mar del Este (Gyeongbuk costa norte)·costa central del mar del Este (14:00). Actualización 13:00 KST — KMA 01-27 (13:00, met:202701011300:27): la alerta de viento fuerte bajó a aviso de viento fuerte para la montaña de Jeju·Seogwipo media montaña (levantamiento 1 de enero noche 21:00–24:00), Jeju-si norte·Jeju-si media montaña (levantamiento 2 de enero noche 21:00–24:00) y la costa sur de Jeonnam·Gwangju (Yeosu, Geomundo·Chodo, Wando Yeoseodo, Heuksando·Hongdo; levantamiento 3 de enero amanecer 03:00–06:00); se levantó el aviso de viento fuerte para Gyeongbuk (Yeongju) y Gyeongnam (Hadong sur, Sancheong norte·suroeste·sureste, Hapcheon noroeste·sur); se levantó el aviso de nevadas fuertes para Jeonbuk (Gochang) y Jeonnam·Gwangju (Naju noroeste); un cambio de aviso de oleaje entra en vigor a las 15:00 para el mar del Oeste sur (interior norte·interior sur·exterior sur), mar del Sur oeste exterior y la costa de Jeju (norte·este·oeste; levantamiento 3 de enero amanecer 03:00–06:00). El aviso de ola de frío se levantó el 01-23 (10:00) para Busan, Daegu, las cinco islas del mar del Oeste, siete distritos de Jeju y partes de Gyeongnam·Gyeongbuk·Jeonbuk, y el 01-24 (10:10) para Geomundo·Chodo. El aviso preliminar de nieve de Jeonnam terminó a las 12:00; un aviso preliminar cubre Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00 y partes de Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong para el 2 de enero madrugada·mañana (preliminar 01-3, 16:00). Actualización 16:00 KST — boletín KMA 01-29 (16:00, met:202701011600:29): la última alerta de viento fuerte, Jeju-si oeste·este y Seogwipo oeste, baja a aviso de viento fuerte (levantamiento 2 de enero noche 21:00–24:00) — no queda ninguna alerta de viento fuerte en Corea; se levanta el aviso de viento fuerte para Chungnam (Asan, Yesan, Taean, Dangjin, Seosan, Seocheon, Boryeong salvo islas, Boryeong islas, Hongseong este·oeste); la alerta de oleaje del mar interior sureste de Jeju baja a aviso (levantamiento 3 de enero mañana 09:00–12:00). El boletín 01-28 (14:00) bajó la alerta de nevadas fuertes de Ulleungdo·Dokdo a aviso. Aviso preliminar de nieve 01-3 (16:00): Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00, y para el 2 de enero madrugada·mañana (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong; Jeonbuk Gochang·Jeongeup·Buan, Jeonnam·Gwangju Jangseong). Actualización 17:00 KST — boletín KMA 01-30 (17:00, met:202701011700:30): a las 17:00 se levanta el aviso de viento fuerte para Busan (este·centro·oeste), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) y Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung norte); los avisos de oleaje cambian a las 17:00 en la costa sur del mar del Este (costa norte de Gyeongbuk) y la costa central del mar del Este (levantamiento 3 de enero noche 21:00–24:00) y a las 19:00 en el mar interior suroeste de Jeju (levantamiento 3 de enero mañana 09:00–12:00) y el mar exterior este del mar del Sur (levantamiento 3 de enero tarde 12:00–15:00), mientras que a las 19:00 se levantan los avisos de oleaje de la costa sur del mar del Este (costa sur oeste·central de Gyeongnam, este de Geoje) y la costa oeste del mar del Sur. Sigue el aviso de viento fuerte para Ulsan (desde las 02:00; levantamiento 2 de enero amanecer 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk (montañas Yeongdeok·Pohang·Yeongyang·Bonghwa y llanura·montaña de Uljin, Gyeongju), Jeonbuk, los demás distritos de Jeonnam·Gwangju (Goheung sur·Haenam norte·sur·Muan norte·sur·Yeongam·Hampyeong·Mokpo·Sinan salvo Heuksan-myeon·Jindo·Yeonggwang salvo Nakwol-myeon·Yeonggwang Nakwol-myeon·Wando salvo Yeoseodo·Haenam sur·Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo), las islas del mar del Oeste (Baengnyeong·Daecheong), Ulleungdo·Dokdo y el resto de Jeju (todo Jeju a las 17:00 — el boletín de las 18:00 (01-31) levantó el aviso para la montaña de Jeju·Chuja-do·Seogwipo sur·este·media montaña; Jeju-si oeste·este·Seogwipo oeste y Jeju-si norte·media montaña siguen hasta la noche del 2 de enero 21:00–24:00). Actualización 18:00 KST — boletín KMA 01-31 (18:00, met:202701011800:31): se levanta a las 18:00 el aviso de viento fuerte para la montaña de Jeju, Chuja-do y Seogwipo sur·este·media montaña; se emite aviso de nevadas fuertes para Chungnam (islas Boryeong a las 18:00; Taian a las 18:50 por el 01-33); los avisos de oleaje cambian para el mar exterior sureste de Jeju a las 18:00 (levantamiento 3 de enero tarde 15:00–18:00) y para el mar exterior suroeste de Jeju (levantamiento 3 de enero mañana 09:00–12:00) y el mar exterior este del mar del Sur (levantamiento 3 de enero tarde 15:00–18:00) a las 20:00. El boletín de las 18:30 (01-32) levanta el aviso de nevadas fuertes para Jeonnam·Gwangju (Yeongam, Hampyeong, Mokpo, Sinan salvo Heuksan-myeon, Yeonggwang salvo Nakwol-myeon, Yeonggwang Nakwol-myeon, Haenam norte, Muan norte·sur); el aviso preliminar de las 18:40 (01-4) añade Jeonnam·Gwangju (Hampyeong, Yeonggwang salvo Nakwol-myeon, Muan norte·sur) al aviso preliminar de nieve para el 2 de enero mañana (06:00–12:00). El aviso de viento fuerte sigue para Jeju-si oeste·este·Seogwipo oeste y Jeju-si norte·media montaña (levantamiento 2 de enero noche 21:00–24:00), Ulsan (levantamiento 2 de enero amanecer 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk, Jeonbuk, los demás distritos de Jeonnam·Gwangju, las islas del mar del Oeste (Baengnyeong·Daecheong) y Ulleungdo·Dokdo; el aviso de nevadas fuertes sigue para la montaña de Jeju·Jeju-si media montaña·Seogwipo media montaña, Ulleungdo·Dokdo y Chungnam (islas Boryeong; Taian a las 18:50 por el 01-33); el boletín de las 18:50 (01-33) emite un aviso de nevadas fuertes para Chungnam (Taian) y lo saca del aviso preliminar de nieve; el aviso de ola de frío para Seúl·Incheon (salvo Ongjin)·Gyeonggi sigue.'],
                ['Hoy en Seúl',
                 'Año Nuevo: seis cerrados — DDP, The Hyundai Seoul, Jinju-jip, Museo Nacional, Leeum, MMCA '
                 'Seúl; centro de información de Huinnyeoul cerrado; observatorio de N Seoul Tower cerrado 1 '
                 'ene–31 mar (teleférico 06:00–23:00). Abiertos: Gyeongbokgung 09:00–17:00 (última entrada '
                 '16:00), Deoksugung 09:00–21:00, Jongmyo visita general 09:00–17:30 (última entrada 16:30), '
                 'Coffee Hanyakbang 11:00–20:00, Tongin Market 11:00–16:00 (cafetería), Coex Aquarium '
                 '10:00–20:00, Seoul Sky 10:30–23:00. Jongno cerrado hasta las 07:00.'],
                ['Esta noche y mañana, sábado',
                 'Esta noche: Seoul Light Gwanghwamun 18:00–23:00, pista de hielo de Seúl Plaza hasta 21:30, Gwanghwamun Market 17:30–22:00. Mañana (sáb 2 ene): sin cierres; despejado −4/−10 °C; los avisos de viento fuerte de Jeju (Jeju-si oeste·este·Seogwipo oeste, bajados de alerta a las 16:00; y Jeju-si norte·media montaña) se levantan el 2 de enero de noche 21:00–24:00; el aviso de Ulsan se levanta el 2 de enero al amanecer 03:00–06:00 (Busan se levantó hoy a las 17:00); el aviso de Gangwon (Donghae·Samcheok y las zonas nuevas del 01-34) y el de Gyeongbuk se levantan el 2 de enero por la tarde 15:00–18:00.'],
                ['Jeju y Busan Aviso 716 del sistema de buses de Jeju (06:00): la carretera 1100 está cortada, el Hallasan Snow Bus 1100·1100-1 no circula hasta que se levante el corte y la ruta 240 se desvía por Pyeonghwa-ro.',
                 'Jeju: aviso de nevadas fuertes 03:30 para la media montaña de Jeju-si·Seogwipo (01-9) y montaña de Jeju (12-359); el boletín de las 16:00 (01-29) bajó la última alerta de viento fuerte a aviso — no queda ninguna alerta de viento fuerte en Corea; el boletín de las 18:00 (01-31) levanta el aviso de viento fuerte para la montaña de Jeju·Seogwipo media montaña·Seogwipo sur·Chuja-do·Seogwipo este — el aviso sigue para Jeju-si oeste·este·norte·media montaña y Seogwipo oeste (levantamiento 2 ene noche 21:00–24:00). Aeropuerto de Jeju 20:00: nieve débil 3 °C, 310° 18 kt racha 31 kt (280°–360°), 10 km o más, cizalladura pistas 07·25 (METAR RKPC 011100Z); avisos aeronáuticos de la AMO 3 en vigor (hasta las 21:00 del 1 de enero: cizalladura dirección de despegue·aterrizaje desde las 22:02 del 31 de diciembre, viento fuerte desde las 21:00 del 31 de diciembre). Panel de KAC 20:20 KST: 83 vuelos cancelados (79 nacionales, 4 internacionales Spring Airlines 9C·Eastar Jet ZE), 16 con retraso (14 nacionales, 2 internacionales). Incheon 20:00: 080° 3 kt, visibilidad 10.000 m o más (9.999 m), FEW 4.500 ft, −7 °C (METAR RKSI 011100Z); sin aviso aeronáutico de la AMO en vigor. Gimhae 20:00: 310° 7 kt, CAVOK, −2 °C (METAR RKPK 011100Z); sin aviso. Busan: aviso de viento fuerte levantado a las 17:00 (01-30); bus circular de Taejongdae en servicio; Jagalchi abierto. Aviso 716 del sistema de buses de Jeju (06:00): la carretera 1100 está cortada, el Hallasan Snow Bus 1100·1100-1 no circula hasta que se levante el corte y la ruta 240 se desvía por Pyeonghwa-ro.']],
        'faq': [['¿Jamae Guksu está abierto hoy?',
                 'Sí. Jamae Guksu (#101) en Jeju está abierto hoy, viernes 1 de enero, 09:00–18:00 (pausa '
                 '14:30–16:10, último pedido 17:50); próximo cierre el miércoles 6 de enero.'],
                ['¿Hay algún cierre hoy?',
                 'Sí. Seis de los 105 confirmados hoy (105/109; 4 puntos de calle semanales) cierran hoy, '
                 'Año Nuevo: DDP (#13), The Hyundai Seoul (#17), Jinju-jip (#53), el Museo Nacional (#66), '
                 'Leeum (#78) y MMCA Seúl (#81). El centro de información de Huinnyeoul (#24) cierra con la '
                 'aldea abierta, y el observatorio de N Seoul Tower cierra del 1 de enero al 31 de marzo '
                 '(teleférico 06:00–23:00). Los otros 93 están abiertos, seis con aviso (abiertos el 1 de '
                 'enero: Gyeongbokgung 09:00–17:00, Deoksugung 09:00–21:00, Jongmyo visita general '
                 '09:00–17:30).'],
                ['¿A qué hora son los fuegos del Festival Seongsan Ilchul?',
                 'Hoy no hay fuegos: los fuegos de Año Nuevo del 34.º Festival Seongsan Ilchul se '
                 'trasladaron al 31 de diciembre a las 18:00 (víspera), tras la ceremonia de apertura de las '
                 '18:00. Hoy (1 de enero) es el último día del festival: el reparto de tteokguk de las 08:00 '
                 'está cancelado y la subida al amanecer de las 06:10 también — el festival publicó la '
                 'cancelación a las 15:58 KST del 31 de diciembre (la retirada de pases de 05:00–06:00 '
                 'tampoco se realiza). El resto del festival es gratis.'],
                ['¿Está muy lleno el aeropuerto de Incheon hoy?',
                 'El aeropuerto de Incheon publica su previsión oficial de congestión de salidas en '
                 'airport.kr (se actualiza cada día a las 17:00); esta página no cita pasajeros sin una '
                 'lectura de la misma mañana. Los paneles en vivo están en airport.kr (Incheon) y '
                 'airport.co.kr (Gimhae).'],
                ['¿Hay aviso meteorológico hoy?',
                 'Hoy es viernes 1 de enero. En vigor ahora (tabla de avisos de la KMA — boletín 01-34, emitido a las 19:30 KST, en vigor desde las 19:30 (tabla de avisos: desde las 20:00) — aviso de viento fuerte Gangwon y aviso de nevadas fuertes Chungnam (Seocheon, Boryeong salvo islas)): no queda ninguna alerta de viento fuerte en Corea — la última, Jeju-si oeste·este y Seogwipo oeste (levantamiento 2 de enero noche 21:00–24:00), bajó a aviso de viento fuerte; un aviso de viento fuerte para Jeju-si oeste·este y Seogwipo oeste (16:00), Jeju-si norte·Jeju-si media montaña (levantamiento 2 de enero noche) — montaña de Jeju·Seogwipo media montaña·Seogwipo sur·Chuja-do·Seogwipo este levantados a las 18:00 (01-31) — la costa sur de Jeonnam·Gwangju (Yeosu, Geomundo·Chodo, Wando Yeoseodo, Heuksando·Hongdo; desde las 13:00, levantamiento 3 de enero amanecer 03:00–06:00), Ulsan (levantamiento 2 de enero amanecer 03:00–06:00), Gangwon (Donghae·Samcheok; más Sokcho·Goseong·Yangyang llanura y montaña, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung montaña y llanura de Gangneung desde las 19:30 por el 01-34; levantamiento 2 de enero tarde), Gyeongbuk (montañas Yeongdeok·Pohang·Uljin·Yeongyang·Bonghwa, Gyeongju), Jeonbuk, Jeonnam·Gwangju, las islas del mar del Oeste (Baengnyeong·Daecheong) y Gunsan Eocheongdo (desde las 11:00; levantamiento 1 de enero noche) y Ulleungdo·Dokdo; un aviso de nevadas fuertes para Ulleungdo·Dokdo (desde las 14:00, bajado de alerta por el 01-28), la montaña de Jeju·Jeju-si media montaña·Seogwipo media montaña (01-9 desde las 03:30, 12-359 desde las 17:00 del 31 de diciembre) y Chungnam (islas Boryeong desde las 18:00, Taian desde las 18:50 por el 01-33, Seocheon·Boryeong salvo islas desde las 19:30 por el 01-34; Jeonnam·Gwangju levantado 18:30 por el 01-32); un aviso preliminar de nieve desde las 16:00 para Chungnam (Dangjin·Seosan·Hongseong oeste) y Jeonbuk (Gimje·Gunsan) esta noche 18:00–24:00 y para el 2 de enero madrugada·mañana (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong; además Jeonnam·Gwangju Hampyeong·Yeonggwang salvo Nakwol-myeon·Muan norte·sur, Jeonbuk Gochang·Jeongeup·Buan salvo Wido-myeon, Jeonnam·Gwangju Jangseong para el 2 de enero mañana); Taian salió a las 18:50 (01-33) y Seocheon·Boryeong salvo islas a las 19:30 (01-34); una alerta de ola de frío para las montañas de Gangwon (Samcheok·Goseong·Hongcheon·Yanggu) y la montaña de Bonghwa (Gyeongbuk); un aviso de ola de frío para Seúl, Incheon (salvo Ongjin), Gyeonggi, Gangwon (Taebaek·Yeongwol·Hoengseong·Wonju·Cheorwon·Hwacheon·Chuncheon y las montañas de Donghae·Sokcho·Yangyang, Pyeongchang, montaña de Gangneung, Jeongseon, llanura de Hongcheon, llanura de Yanggu, Inje), Chungnam (Cheonan·Gyeryong), Chungbuk, Gyeongbuk (Sangju·Mungyeong·Yecheon·Yeongju·Uiseong·Cheongsong·Andong·Yeongyang·llanura de Bonghwa·montaña de Uljin) y Sejong norte; un aviso de sequedad para la costa este de Gangwon (Donghae·Samcheok·Sokcho·Goseong·Yangyang·Gangneung) y Gyeongbuk (Yeongdeok·Pohang·Uljin). Bajado o levantado por el boletín de las 18:00 (01-31): se levanta el aviso de viento fuerte para la montaña de Jeju, Chuja-do y Seogwipo sur·este·media montaña (18:00); el aviso de nevadas fuertes de Jeonnam·Gwangju (18:30, 01-32); el 01-33 (18:50) emite un aviso de nevadas fuertes para Chungnam (Taian); cambios de oleaje para el mar exterior sureste de Jeju (18:00) y el mar exterior suroeste de Jeju·mar exterior este del mar del Sur (20:00). Bajado o levantado por el boletín de las 17:00 (01-30): se levanta el aviso de viento fuerte para Busan (este·centro·oeste), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) y Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung norte) a las 17:00; cambios de aviso de oleaje en la costa sur del mar del Este (costa norte de Gyeongbuk)·costa central del mar del Este (17:00; levantamiento 3 de enero noche 21:00–24:00), el mar interior suroeste de Jeju (19:00; levantamiento 3 de enero mañana 09:00–12:00) y el mar exterior este del mar del Sur (19:00; levantamiento 3 de enero tarde 12:00–15:00), y se levantan a las 19:00 los avisos de oleaje de la costa sur del mar del Este (costa sur oeste·central de Gyeongnam, este de Geoje) y la costa oeste del mar del Sur. Bajado o levantado por el boletín de las 16:00 (01-29): la última alerta de viento fuerte (Jeju-si oeste·este y Seogwipo oeste) pasó a aviso de viento fuerte; se levantó el aviso de viento fuerte para Chungnam (Asan·Yesan·Taean·Dangjin·Seosan·Seocheon·Boryeong salvo islas·Boryeong islas·Hongseong este·oeste); la alerta de oleaje del mar interior sureste de Jeju pasó a aviso. 01-28 (14:00): la alerta de nevadas fuertes de Ulleungdo·Dokdo pasó a aviso. Bajado o levantado por el boletín de las 13:00 (01-27): la alerta de viento fuerte para la montaña de Jeju·Jeju-si norte·Jeju-si media montaña·Seogwipo media montaña y para la costa sur de Jeonnam·Gwangju (Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo) pasó a aviso de viento fuerte; se levantó el aviso de viento fuerte para Gyeongbuk (Yeongju) y Gyeongnam (Hadong sur, Sancheong norte·suroeste·sureste, Hapcheon noroeste·sur); se levantó el aviso de nevadas fuertes para Jeonbuk (Gochang) y Jeonnam·Gwangju (Naju noroeste). Antes hoy: el 01-26 (12:00) levantó el aviso de viento fuerte para Incheon·5 ciudades de Gyeonggi·Yeonpyeong·Udo·Chungbuk Yeongdong·distritos de Jeonnam·Gwangju, emitió aviso de nevadas fuertes para Mokpo·Yeonggwang Nakwol-myeon·Haenam norte y lo levantó para Buan (salvo Wido-myeon); el aviso de ola de frío se levantó el 01-23 (10:00) para Busan, Daegu, las cinco islas del mar del Oeste, siete distritos de Jeju y partes de Gyeongnam·Gyeongbuk·Jeonbuk — ninguno de ellos está ahora bajo aviso de ola de frío.']],
        'city': [['What to wear',
                  '−12 °C a las {time} (sensación −21 °C), viento noroeste 20 km/h, despejado: abrigo de '
                  'invierno grueso, guantes, bufanda y calzado con agarre para el hielo. Hoy despejado, '
                  'máxima −6 °C y mínima −13 °C, 0 % de precipitación; sábado mayormente despejado −4/−10 '
                  '°C.']],
        'src': [['Apple Weather',
                 ['{src_short}, {time}',
                  'Apple Weather',
                  'https://developer.apple.com/weatherkit/data-source-attribution/',
                  'previsión de Seúl para hoy, 1 de enero: despejado, máxima −6 °C y mínima −13 °C, 0 % de '
                  'probabilidad de precipitación; ahora −12 °C a las {time}, sensación −21 °C, viento '
                  'noroeste 20 km/h; sábado mayormente despejado −4/−10 °C']]]}}

# The day copy replaces whole fields, and only the named rows of the lists, so a
# row that does not exist fails loudly here instead of shipping the old fact.
for _lg, _fields in DAY_COPY.items():
    _p = PAGES[_lg]
    for _key, _value in _fields.items():
        if _key == 'status_rows':
            _p['status_rows'][0:4] = _value
            # drop any older row with the same name further down (e.g. the
            # pre-19-Dec Christmas row contradicted the day copy's Jinju-jip row)
            _seen = set()
            _deduped = []
            for _row in _p['status_rows']:
                if _row[0] in _seen:
                    continue
                _seen.add(_row[0])
                _deduped.append(_row)
            _p['status_rows'] = _deduped
        elif _key in ('faq', 'src', 'city'):
            _col = 1 if _key == 'src' else 0
            for _name, _row in _value:
                try:
                    _i = _day_row(_p[_key], _name, _col)
                except KeyError:
                    _p[_key].append(_row if _key == 'src' else (_name, _row))
                    continue
                _p[_key][_i] = _row if _key == 'src' else (_name, _row)
        else:
            _p[_key] = _value

# ---------------------------------------------------------------- 2026-12-16
# The e-Arrival Card portal went down for maintenance on 14 December (21:30) and
# stays down to 25 January 2027 (extended from 6 January, re-read 2027-01-01), so the online arrival card cannot be filed and the
# paper card is back. The notice sits under the status block on every edition, in
# each language, and keeps today's stamp. There is no official link between this
# outage and the K-ETA portal breach reported on 14 December, so none is implied.
# Delete this dict and the render block in build_page when the portal reopens.
EAC_NOTICE = {
    'en': (
        'e-Arrival Card offline to 25 January 2027 — paper card instead',
        'The official portal (e-arrivalcard.go.kr) closed for maintenance at 21:30 on '
        '14 December 2026 (Korea time; the schedule may change) and reopens on 25 January 2027. '
        'Nobody can file the e-Arrival Card online in that window, so anyone landing '
        'before 25 January writes the paper arrival card on the plane or at the '
        'airport. Bring three things: a pen, your accommodation address in Korean or '
        'English, and a phone number. A valid K-ETA or a Korean residence card means '
        'neither form is needed; an SES automatic-gate registration usually covers it '
        'too, but you write the paper card if the gate sends you to a staffed desk or '
        'if this is your first entry on a new registration. The K-ETA itself is '
        'unchanged, the exemption to 31 December 2027 included. Check the portal on '
        'the day you fly: the dates can move.'),
    'ja': (
        '電子入国申告（e-Arrival Card）は2027年1月25日まで停止中 — 紙のカードで入国',
        '公式ポータル（e-arrivalcard.go.kr）が2026年12月14日21:30（韓国時間）からメンテナンスで閉じています（時間は状況により変動することがあります）。'
        '2027年1月25日に再開します。この期間はオンラインで'
        '入国申告を出せないため、1月25日より前に到着する人は機内か空港で紙の入国申告書を'
        '記入します。持って行くのはペン、滞在先の住所（韓国語または英語）、電話番号の3つ。'
        '有効な K-ETA か韓国の居留カードがあればどちらの書式も不要です。SES 自動ゲートの'
        '登録者は通常不要ですが、ゲートで有人窓口に回されたとき、または新しい登録での'
        '初回入国は紙のカードが必要です。K-ETA 制度そのものと2027年12月31日までの'
        '一時免除は変わっていません。出発当日にポータルを確認してください（日程は'
        '動くことがあります）。'),
    'tw': (
        '電子入境卡暫停至 2027 年 1 月 25 日 — 改填紙本入境卡',
        '官方入口網站（e-arrivalcard.go.kr）自 2026 年 12 月 14 日 21:30 起系統維護（韓國時間，時間可能變動），'
        '2027 年 1 月 25 日重新開放。這段期間無法線上提交電子入境卡，'
        '所以 1 月 25 日前落地的人要在飛機上或機場填寫紙本入境申報表。請準備三樣：'
        '一支筆、住宿地址（韓文或英文）、電話號碼。持有效 K-ETA 或韓國居留卡的人兩種'
        '表格都不需要；SES 自動通關登錄者原則上也不需要，但若在閘門被引導到人工櫃檯，'
        '或新登錄後的首次入境，就要填紙本。K-ETA 制度本身沒有變化，包括到 2027 年 '
        '12 月 31 日的臨時豁免。出發當天請再確認入口網站，日期可能調整。'),
    'cn': (
        '电子入境卡暂停至 2027 年 1 月 25 日 — 改填纸本入境卡',
        '官方网站（e-arrivalcard.go.kr）自 2026 年 12 月 14 日 21:30 起系统维护（韩国时间，时间可能变动），'
        '2027 年 1 月 25 日重新开放。这段时间无法在线提交电子入境卡，'
        '所以 1 月 25 日前落地的人要在飞机上或机场填写纸本入境申报表。请准备三样：'
        '一支笔、住宿地址（韩文或英文）、电话号码。持有效 K-ETA 或韩国居留卡的人两种'
        '表格都不需要；SES 自动通关登记者原则上也不需要，但若在闸机被引导到人工柜台，'
        '或新登记后的首次入境，就要填纸本。K-ETA 制度本身没有变化，包括到 2027 年 '
        '12 月 31 日的临时豁免。出发当天请再确认网站，日期可能调整。'),
    'es': (
        'La tarjeta de llegada está fuera de servicio hasta el 25 de enero de 2027 — se usa la tarjeta en papel',
        'El portal oficial (e-arrivalcard.go.kr) cerró por mantenimiento a las 21:30 del '
        '14 de diciembre de 2026 (hora de Corea; el horario puede variar) y vuelve a abrir el 25 de enero de 2027. '
        'En ese periodo nadie puede enviar la tarjeta de llegada en línea, '
        'así que quien aterrice antes del 25 de enero rellena la tarjeta en papel en el '
        'avión o en el aeropuerto. Lleva tres cosas: bolígrafo, la dirección del '
        'alojamiento en coreano o inglés y un número de teléfono. Una K-ETA válida o '
        'una tarjeta de residencia coreana eximen de los dos formularios; el registro '
        'en las puertas automáticas SES suele eximir también, pero se rellena el papel '
        'si la puerta te envía a una ventanilla atendida o si es tu primera entrada con '
        'un registro nuevo. La K-ETA no cambia, tampoco la exención hasta el 31 de '
        'diciembre de 2027. Comprueba el portal el día que vuelas: las fechas pueden '
        'moverse.'),
}
for _lang, _pair in EAC_NOTICE.items():
    PAGES[_lang]['eac_h'], PAGES[_lang]['eac_b'] = _pair

# ---------------------------------------------------------------- 2026-12-25 (800)
# Seoul New Year's Eve bell transport plan + KDCA Q1 2027 quarantine areas,
# five editions. Re-checked 2026-12-27 12:50 KST against the official page
# (seoul.go.kr/story/bell/pc.html): same hours and counts, plus the per-line 99-run
# breakdown, the closed road segments and the 18:00–07:00 bus detour window.
# Delete after 2027-01-01 (bell) / when the notice is folded
# into the entry guidance. Updated 2026-12-26: the KDCA notice's attachment is
# now the Q1 2027 edition (file 270101, posted 26 December) — the general
# Quarantine Inspection Area list is published: Asia & Middle East 42, Africa
# 54, the Americas & Oceania 57, Europe 18 (171). The earlier "not yet
# published" caveat came out (P3-ALERT-KDCA-ATTACH-STALE).
NOTICES_800 = {
    'en': ("New Year's Eve bell, 31 Dec – 1 Jan: roads closed, last trains to 02:00", "Seoul's official Bosingak bell plan (checked 2026-12-27, seoul.go.kr/story/bell/pc.html): the ceremony runs 23:15 on 31 December to 00:25 on 1 January (70 minutes, 33 strikes). Roads are fully closed 18:00 on 31 December to 07:00 on 1 January on Jongno (Sejong-daero Rotary–Jongno 2-ga Rotary), Cheonggyecheon-ro (Cheonggye Plaza–Cheonggye 2-ga Rotary) and Ujeongguk-ro (Gongpyeong Rotary–Gwanggyo Intersection); the release time may move with dismantling. Subway lines 1–9 (Seoul Metro sections), the Ui–Sinseol and Sillim lines run last trains extended from 01:00 to 02:00 (99 extra runs, every 10–30 minutes: Line 2 24, Line 5 15, Line 1 9, Lines 3, 6 and 9 8 each, Line 7 7, Lines 4 and 8 6 each, Ui–Sinseol and Sillim 4 each); the 02:00 last train is the arrival time at the terminus, so check your station's own last train in the Ttota app or TOPIS. Jonggak station (Line 1) is non-stop with entrances controlled from 23:00 until the event ends (may change with crowd conditions) — use Anguk, Jongno 3-ga, Euljiro 1-ga or Gwanghwamun instead (extra safety staff at 12 stations). Buses: 56 Seoul city routes detour 18:00 on 31 December to 07:00 on 1 January, 25 stops close, and 44 routes passing the venue run their last bus around 02:00 on 1 January. Ttareungi bike docks: 15 (164 docks) close 09:00 on 31 December to 09:00 on 1 January; shared e-scooters and e-bikes from 7 operators pause 18:00 on 31 December to 09:00 on 1 January; parking enforcement runs 19:00 on 31 December to 01:00 on 1 January. On line 8, Guri City Corporation's extended trains (announced 24 December) leave Jangja Lake Park at 25:01 and 25:35, Guri at 25:04 and 25:38, and Donggureung at 25:06 and 25:40 toward Byeollae. AI-assisted summary checked against the official Seoul notice · Korea Travel Bible", 'Korea quarantine update from 1 January 2027 (KDCA)', "According to the Korea Disease Control and Prevention Agency (KDCA, notice of 24 December 2026, updated 26 December, travelhealth.kdca.go.kr), South Korea's Q1 2027 Strict Quarantine Inspection Areas change on 1 January 2027: MERS narrows from 14 to 4 areas (Saudi Arabia, UAE, Qatar, and the Xinjiang Uygur Autonomous Region, China); Ebola expands from 13 to 16 countries (adding Somalia, Sudan and Djibouti); and plague, human infection with animal influenza, and Nipah virus infection are lifted. The attached general Quarantine Inspection Area list is now the Q1 2027 edition (file 270101, posted 26 December 2026): Asia & Middle East 42, Africa 54, the Americas & Oceania 57 and Europe 18 countries and territories — 171 in total. A stay in a strict area requires a Q-CODE whatever the symptoms; a general-area traveller files one only with symptoms. Check the official notice before you fly. AI-assisted summary verified against the public KDCA notice · Korea Travel Bible"),
    'ja': ('除夜の鐘 12月31日〜1月1日：道路通行止め・終電は02:00まで延長', 'ソウル市の公式交通対策（2026-12-27確認、seoul.go.kr/story/bell/pc.html）：式典は12月31日23:15〜1月1日00:25（70分、33回）。鍾路（世宗大路ロータリー〜鍾路2街ロータリー）・清渓川路（清渓広場〜清渓2街ロータリー）・郵政局路（公平ロータリー〜光橋交差点）は12月31日18:00〜1月1日07:00全面通行止め（撤去状況により解除時刻が変わる場合があります）。地下鉄1〜9号線（ソウル交通公社区間）・牛耳新設線・新林線は終電を01:00から02:00へ延長（10〜30分間隔、計99回増発：2号線24・5号線15・1号線9・3/6/9号線各8・7号線7・4/8号線各6・牛耳新設線/新林線各4）。02:00は終着駅到着基準のため、各駅の終電はTtotaアプリやTOPISで確認してください。鍾閣駅（1号線）は23:00〜行事終了まで無停車・出入口統制（現場状況により変動。代替駅：安国・鍾路3街・乙支路入口・光化門、12駅に安全要員増員）。バスはソウル市内56路線が12月31日18:00〜1月1日07:00迂回し25停留所が閉鎖、行事場を経由する44路線は1月1日02:00ごろまで終バスを延長。Ttareungiは15か所（164台分）が12月31日09:00〜1月1日09:00閉鎖、共有PM・電動自転車7社は12月31日18:00〜1月1日09:00停止、駐停車取締りは12月31日19:00〜1月1日01:00。8号線の九里都市公社延長運転（12月24日発表）は長者湖水公園25:01・25:35、九里25:04・25:38、東九陵25:06・25:40（別内行き）。AI補助で整理し公式発表と照合 · Korea Travel Bible', '韓国・2027年第1四半期 重点検疫管理地域の変更（2027年1月1日施行）', '韓国疾病管理庁（KDCA、2026年12月24日登録・12月26日更新、travelhealth.kdca.go.kr）の発表により、2027年1月1日からMERS対象は14か所から4か所（サウジアラビア・UAE・カタール・中国新疆ウイグル自治区）へ縮小、エボラは13か国から16か国（ソマリア・スーダン・ジブチ追加）へ拡大され、ペスト・動物インフルエンザのヒト感染・ニパウイルス感染症は解除されます。添付の「検疫管理地域」一覧は2027年第1四半期版（ファイル270101、2026年12月26日掲載）が公開済みです。アジア・中東42、アフリカ54、米州・オセアニア57、欧州18の計171の国・地域。重点検疫管理地域の滞在・経由者は症状の有無を問わずQ-CODEの提出が義務で、検疫管理地域の滞在・経由者は症状がある場合に提出します。渡航前に公式案内をご確認ください。AI補助で整理し公的発表と照合 · Korea Travel Bible'),
    'tw': ('除夕敲鐘 12月31日～1月1日：道路封閉、末班車延至02:00', '首爾市官方交通對策（2026-12-27 確認，seoul.go.kr/story/bell/pc.html）：儀式於12月31日23:15至1月1日00:25（70分鐘、33響）。鍾路（世宗大路圓環～鍾路2街圓環）、清溪川路（清溪廣場～清溪2街圓環）、郵政局路（公平圓環～光橋路口）自12月31日18:00至1月1日07:00全面封閉（解除時間隨拆除情況可能變動）。地鐵1～9號線（首爾交通公社區間）、牛耳新設線、新林線末班車由01:00延至02:00（每10～30分鐘一班，共增開99班：2號線24、5號線15、1號線9、3/6/9號線各8、7號線7、4/8號線各6、牛耳新設線/新林線各4）；02:00以抵達終點站為準，各站末班車請在Ttota App或TOPIS確認。鍾閣站（1號線）23:00至活動結束不停靠並管制出入口（依現場狀況變動；改用安國、鍾路3街、乙支路入口或光化門站，12站增派安全人員）。公車：首爾市內56條路線12月31日18:00至1月1日07:00改道、25站暫停使用，行經活動會場的44條路線末班延至1月1日約02:00。Ttareungi 15處（164個車柱）自12月31日09:00至1月1日09:00關閉；7家共享電動滑板車・電動單車12月31日18:00至1月1日09:00暫停；違停取締12月31日19:00至1月1日01:00。8號線九里都市公社延長班次（12月24日公告）：長者湖水公園25:01、25:35，九里25:04、25:38，東九陵25:06、25:40（往別內）。內容由 AI 輔助整理並對照官方公告 · Korea Travel Bible', '韓國 2027 年第 1 季重點檢疫管理地區更新（2027-01-01 生效）', '依據韓國疾病管理廳（KDCA，2026-12-24 公告、12-26 更新，travelhealth.kdca.go.kr），自 2027-01-01 起 MERS 由 14 處縮減為 4 處（沙烏地阿拉伯、阿拉伯聯合大公國、卡達、中國新疆維吾爾自治區）；伊波拉由 13 國增至 16 國（新增索馬利亞、蘇丹、吉布地）；鼠疫、動物流感人類感染及立百病毒感染症解除列管。公告附件的「檢疫管理地區」清單已更新為 2027 年第 1 季版（檔案 270101，2026-12-26 上架）：亞洲・中東 42、非洲 54、美洲・大洋洲 57、歐洲 18，合計 171 個國家與地區。重點檢疫管理地區的停留或過境者，無論有無症狀都須提交 Q-CODE；檢疫管理地區的停留或過境者，出現症狀時才須提交。出發前請再查官方最新公告。內容由 AI 輔助整理並對照公開來源 · Korea Travel Bible'),
    'cn': ('除夕敲钟 12月31日～1月1日：道路封闭、末班车延至02:00', '首尔市官方交通对策（2026-12-27 确认，seoul.go.kr/story/bell/pc.html）：仪式于12月31日23:15至1月1日00:25（70分钟、33响）。钟路（世宗大路圆环～钟路2街圆环）、清溪川路（清溪广场～清溪2街圆环）、邮政局路（公平圆环～光桥路口）自12月31日18:00至1月1日07:00全面封闭（解除时间随拆除情况可能变动）。地铁1～9号线（首尔交通公社区间）、牛耳新设线、新林线末班车由01:00延至02:00（每10～30分钟一班，共增开99班：2号线24、5号线15、1号线9、3/6/9号线各8、7号线7、4/8号线各6、牛耳新设线/新林线各4）；02:00以抵达终点站为准，各站末班车请在Ttota App或TOPIS确认。钟阁站（1号线）23:00至活动结束不停靠并管制出入口（依现场状况变动；改用安国、钟路3街、乙支路入口或光化门站，12站增派安全人员）。公交：首尔市内56条线路12月31日18:00至1月1日07:00绕行、25站暂停使用，途经活动会场的44条线路末班延至1月1日约02:00。Ttareungi 15处（164个车柱）自12月31日09:00至1月1日09:00关闭；7家共享电动滑板车・电动自行车12月31日18:00至1月1日09:00暂停；违停执法12月31日19:00至1月1日01:00。8号线九里都市公社延长班次（12月24日公告）：长者湖水公园25:01、25:35，九里25:04、25:38，东九陵25:06、25:40（往别内）。AI辅助整理并核对官方公告 · 首尔攻略 / Korea Travel Bible', '韩国2027年第1季度重点检疫管理地区更新（2027-01-01起施行）', '据韩国疾病管理厅（KDCA，2026-12-24发布、12-26更新，travelhealth.kdca.go.kr），自2027-01-01起，中东呼吸综合征（MERS）重点地区由14个缩减至4个（沙特阿拉伯、阿联酋、卡塔尔、中国新疆维吾尔自治区）；埃博拉由13国增至16国（新增索马里、苏丹、吉布提）；鼠疫、动物流感人感染及尼帕病毒感染解除。公告附件中的“检疫管理地区”清单已更新为2027年第1季度版（文件270101，2026-12-26上传）：亚洲·中东42、非洲54、美洲·大洋洲57、欧洲18，共171个国家和地区。重点检疫管理地区停留或过境者，无论有无症状均须提交Q-CODE；检疫管理地区停留或过境者，出现症状时须提交。出行前请以官方最新通知为准。AI辅助整理并核对公开公告 · 首尔攻略 / Korea Travel Bible'),
    'es': ('Campana de Nochevieja, 31 dic – 1 ene: calles cerradas y últimos trenes hasta las 02:00', 'Plan oficial de Seúl para la campana de Bosingak (comprobado el 2026-12-27, seoul.go.kr/story/bell/pc.html): la ceremonia es de 23:15 del 31 de diciembre a 00:25 del 1 de enero (70 minutos, 33 toques). Las calles Jongno (rotonda de Sejong-daero – rotonda de Jongno 2-ga), Cheonggyecheon-ro (plaza de Cheonggye – rotonda de Cheonggye 2-ga) y Ujeongguk-ro (rotonda de Gongpyeong – cruce de Gwanggyo) se cierran por completo de 18:00 del 31 de diciembre a 07:00 del 1 de enero (la apertura puede variar según el desmontaje). Las líneas 1–9 del metro (tramos de Seoul Metro), Ui–Sinseol y Sillim amplían los últimos trenes de 01:00 a 02:00 (99 trenes extra, cada 10–30 minutos: línea 2 24; línea 5 15; línea 1 9; líneas 3, 6 y 9 8 cada una; línea 7 7; líneas 4 y 8 6 cada una; Ui–Sinseol y Sillim 4 cada una); las 02:00 es la llegada a la terminal, así que comprueba el último tren de tu estación en la app Ttota o en TOPIS. La estación Jonggak (línea 1) no para y controla sus entradas desde las 23:00 hasta el fin del acto (puede variar según la afluencia): usa Anguk, Jongno 3-ga, Euljiro 1-ga o Gwanghwamun (personal de seguridad extra en 12 estaciones). Buses: 56 rutas urbanas de Seúl se desvían de 18:00 del 31 de diciembre a 07:00 del 1 de enero, cierran 25 paradas y 44 rutas que pasan por el lugar amplían el último bus hasta cerca de las 02:00 del 1 de enero. Ttareungi: 15 estaciones (164 anclajes) cierran de 09:00 del 31 de diciembre a 09:00 del 1 de enero; los patinetes y bicis eléctricas compartidas de 7 operadores paran de 18:00 del 31 de diciembre a 09:00 del 1 de enero; el control de aparcamiento va de 19:00 del 31 de diciembre a 01:00 del 1 de enero. En la línea 8, los trenes ampliados de Guri City Corporation (anunciados el 24 de diciembre) salen de Jangja Lake Park a las 25:01 y 25:35, de Guri a las 25:04 y 25:38 y de Donggureung a las 25:06 y 25:40 hacia Byeollae. Resumen con ayuda de IA contrastado con el aviso oficial · Korea Travel Bible', 'Actualización de cuarentena de Corea desde el 1 de enero de 2027 (KDCA)', 'Según la Agencia Coreana de Control y Prevención de Enfermedades (KDCA, aviso del 24 de diciembre de 2026, actualizado el 26 de diciembre, travelhealth.kdca.go.kr), las zonas de inspección estricta de cuarentena del primer trimestre de 2027 cambian el 1 de enero de 2027: MERS se reduce de 14 a 4 zonas (Arabia Saudí, EAU, Catar y la Región Autónoma Uigur de Xinjiang, China); el ébola pasa de 13 a 16 países (se añaden Somalia, Sudán y Yibuti); y se levantan la peste, la infección humana por gripe animal y la infección por el virus Nipah. La lista adjunta de zonas generales de inspección ya es la del primer trimestre de 2027 (archivo 270101, publicado el 26 de diciembre de 2026): Asia y Oriente Medio 42, África 54, América y Oceanía 57, Europa 18: 171 países y territorios. Quien estuvo en una zona de inspección estricta presenta el Q-CODE tenga o no síntomas; quien estuvo en una zona general lo presenta solo si tiene síntomas. Comprueba el aviso oficial antes de volar. Resumen con ayuda de IA contrastado con el aviso público de la KDCA · Korea Travel Bible'),
}
for _lang, _n in NOTICES_800.items():
    PAGES[_lang]['bell_h'], PAGES[_lang]['bell_b'], PAGES[_lang]['kdca_h'], PAGES[_lang]['kdca_b'] = _n

# Seoul's own 2026 Bosingak bell traffic plan page, re-read 2026-12-27 12:50 KST
# (seoul.go.kr/story/bell/pc.html): the source row behind the bell block above.
BELL_SRC = {
    'en': ('27 Dec', 'Seoul City — 2026 Bosingak bell',
           'https://www.seoul.go.kr/story/bell/pc.html',
           "the official 2026 Bosingak New Year's Eve bell traffic plan, re-read 27 December 2026 12:50 KST: ceremony 31 Dec 23:15 – 1 Jan 00:25 (70 min, 33 strikes); full road closure 31 Dec 18:00 – 1 Jan 07:00 on Jongno (Sejong-daero Rotary–Jongno 2-ga Rotary), Cheonggyecheon-ro (Cheonggye Plaza–Cheonggye 2-ga Rotary), Ujeongguk-ro (Gongpyeong Rotary–Gwanggyo Intersection); Jonggak station (Line 1) non-stop and entrances controlled 23:00 – end of event (site conditions); use Anguk, Jongno 3-ga, Euljiro 1-ga, Gwanghwamun; last trains extended to 02:00 terminus arrival on lines 1–9 (Seoul Metro), Ui–Sinseol, Sillim — 99 extra runs at 10–30 min intervals (L2 24, L5 15, L1 9, L3/6/9 8 each, L7 7, L4/8 6 each, Ui–Sinseol/Sillim 4 each); 56 Seoul city routes detour 18:00–07:00 with 25 stops closed; 44 routes passing the venue last bus ~02:00 on 1 Jan; Ttareungi 15 stations (164 docks) closed 31 Dec 09:00 – 1 Jan 09:00; shared PM/e-bikes 7 operators 31 Dec 18:00 – 1 Jan 09:00; parking enforcement 31 Dec 19:00 – 1 Jan 01:00; safety staff added at 12 subway stations."),
    'ja': ('12/27', 'ソウル市 — 2026年除夜の鐘',
           'https://www.seoul.go.kr/story/bell/pc.html',
           'ソウル市公式「2026年除夜の鐘（普信閣）交通対策」、2026年12月27日12:50再確認：式典12月31日23:15〜2027年1月1日00:25（70分・33回）／全面通行止め31日18:00〜1日07:00・鍾路（世宗大路ロータリー〜鍾路2街ロータリー）・清渓川路（清渓広場〜清渓2街ロータリー）・郵政局路（公平ロータリー〜光橋交差点）／鍾閣駅（1号線）23:00〜行事終了まで無停車・出入口統制（現場状況による）、代替駅は安国・鍾路3街・乙支路入口・光化門／地下鉄1〜9号線（ソウル交通公社区間）・牛耳新設線・新林線の終電を1日02:00（終着駅到着）まで延長、10〜30分間隔で計99回増発（2号線24・5号線15・1号線9・3/6/9号線各8・7号線7・4/8号線各6・牛耳新設線/新林線各4）／市内バス56路線18:00〜07:00迂回・25停留所閉鎖、行事場経由44路線は1日02:00ごろまで終バス延長／Ttareungi 15か所（164台分）31日09:00〜1日09:00閉鎖／共有PM・電動自転車7社31日18:00〜1日09:00停止／駐停車取締り31日19:00〜1日01:00／12駅に安全要員増員。'),
    'tw': ('12/27', '首爾市 — 2026 普信閣跨年鐘',
           'https://www.seoul.go.kr/story/bell/pc.html',
           '首爾市官方「2026 年普信閣跨年敲鐘交通對策」，2026 年 12 月 27 日 12:50 再確認：儀式 12 月 31 日 23:15 至 2027 年 1 月 1 日 00:25（70 分鐘、33 響）／全面封閉 31 日 18:00 至 1 日 07:00・鍾路（世宗大路圓環–鍾路2街圓環）、清溪川路（清溪廣場–清溪2街圓環）、郵政局路（公平圓環–光橋路口）／鍾閣站（1 號線）23:00 至活動結束不停靠並管制出入口（依現場狀況），改用安國、鍾路3街、乙支路入口、光化門／地鐵 1～9 號線（首爾交通公社）、牛耳新設線、新林線末班車延至 1 日 02:00（抵達終點站），10～30 分鐘一班共增開 99 班（2 號線 24、5 號線 15、1 號線 9、3/6/9 號線各 8、7 號線 7、4/8 號線各 6、牛耳新設線/新林線各 4）／市內公車 56 條路線 18:00–07:00 改道、25 站停用，行經會場 44 條路線末班延至 1 日約 02:00／Ttareungi 15 處（164 個車柱）31 日 09:00 至 1 日 09:00 關閉／7 家共享電動滑板車・電動單車 31 日 18:00 至 1 日 09:00 暫停／違停取締 31 日 19:00 至 1 日 01:00／12 站增派安全人員。'),
    'cn': ('12/27', '首尔市 — 2026 普信阁跨年钟',
           'https://www.seoul.go.kr/story/bell/pc.html',
           '首尔市官方「2026 年普信阁跨年敲钟交通对策」，2026 年 12 月 27 日 12:50 再确认：仪式 12 月 31 日 23:15 至 2027 年 1 月 1 日 00:25（70 分钟、33 响）／全面封闭 31 日 18:00 至 1 日 07:00・钟路（世宗大路圆环–钟路2街圆环）、清溪川路（清溪广场–清溪2街圆环）、邮政局路（公平圆环–光桥路口）／钟阁站（1 号线）23:00 至活动结束不停靠并管制出入口（依现场状况），改用安国、钟路3街、乙支路入口、光化门／地铁 1～9 号线（首尔交通公社）、牛耳新设线、新林线末班车延至 1 日 02:00（抵达终点站），10～30 分钟一班共增开 99 班（2 号线 24、5 号线 15、1 号线 9、3/6/9 号线各 8、7 号线 7、4/8 号线各 6、牛耳新设线/新林线各 4）／市内公交 56 条线路 18:00–07:00 绕行、25 站停用，途经会场 44 条线路末班延至 1 日约 02:00／Ttareungi 15 处（164 个车柱）31 日 09:00 至 1 日 09:00 关闭／7 家共享电动滑板车・电动自行车 31 日 18:00 至 1 日 09:00 暂停／违停执法 31 日 19:00 至 1 日 01:00／12 站增派安全人员。'),
    'es': ('27 dic', 'Ciudad de Seúl — campana de Bosingak 2026',
           'https://www.seoul.go.kr/story/bell/pc.html',
           'plan oficial de tráfico para la campana de Nochevieja 2026 en Bosingak, releído el 27 de diciembre de 2026 a las 12:50: ceremonia 31 dic 23:15 – 1 ene 00:25 (70 min, 33 toques); cierre total 31 dic 18:00 – 1 ene 07:00 en Jongno (rotonda de Sejong-daero–rotonda de Jongno 2-ga), Cheonggyecheon-ro (plaza de Cheonggye–rotonda de Cheonggye 2-ga) y Ujeongguk-ro (rotonda de Gongpyeong–cruce de Gwanggyo); estación Jonggak (línea 1) sin parada y entradas controladas 23:00–fin del acto (según afluencia); alternativas Anguk, Jongno 3-ga, Euljiro 1-ga, Gwanghwamun; últimos trenes hasta las 02:00 (llegada a terminal) en líneas 1–9 (Seoul Metro), Ui–Sinseol y Sillim, 99 trenes extra cada 10–30 min (L2 24, L5 15, L1 9, L3/6/9 8 cada una, L7 7, L4/8 6 cada una, Ui–Sinseol/Sillim 4 cada una); 56 rutas urbanas se desvían 18:00–07:00 con 25 paradas cerradas; 44 rutas que pasan por el lugar, último bus ~02:00 del 1 ene; Ttareungi 15 estaciones (164 anclajes) cerradas 31 dic 09:00 – 1 ene 09:00; patinetes/bicis eléctricas compartidas de 7 operadores 31 dic 18:00 – 1 ene 09:00; control de aparcamiento 31 dic 19:00 – 1 ene 01:00; personal de seguridad extra en 12 estaciones.'),
}
for _lang, _row in BELL_SRC.items():
    PAGES[_lang]['src'].append(list(_row))


# ---------------------------------------------------------------- 2026-12-30 04:10
# Wednesday 30 December: Jamae Guksu (#101) closes for its regular Wednesday day off (back Thu 31 Dec);
# Culture Day (last Wednesday of December): National Museum and MMCA Seoul open to 21:00,
# Jongmyo general viewing 09:00–17:30. Gyeongbokgung (#14) and Jagalchi (#22) back after Tuesday.
# KMA 12-351 (22:00 on 29 Dec) lifted the strong wind for Ulleung·Dokdo and the East Sea inner far-sea
# wind-wave notice; 12-352 (02:00 on 30 Dec) lifted the rest. Table at 04:00: cold wave northern Gyeonggi
# (5 districts) + Gangwon 8, dry Gangwon east coast + Uljin. Preliminary wind-wave 12-67 (04:00) for 31 Dec.
# Jeju Airport observed 04:00 (no airport warning), 6 domestic flights pre-cancelled (Air Seoul Gimpo 4,
# Air Busan Gimhae 2), none international. ICN/PUS carry links only (2 h TTL).
JEJU_NOTICES = {}
JEJU_SRC = {}
METRO_NOTICES = {'en': ['Capital area and Korea: strong-wind advisory lifted for Incheon·Gyeonggi 5 cities·Yeonpyeong·Udo from 12:00 (01-26) · heavy-snow advisory Mokpo·Yeonggwang Nakwol-myeon·Haenam north (01-26) · cold-wave advisory Seoul·Incheon (except Ongjin)·Gyeonggi·parts of Gangwon·Chungbuk·Gyeongbuk (Busan·Jeju lifted 01-23) · strong-wind advisory Chungnam·West Sea islands (Baengnyeong·Daecheong)',
        [['KMA special reports 01-16 (06:40), 01-15 (06:00), 01-14 (05:30) and the warning table',
          'KMA special report 01-16 (issued 06:40 today) puts Naju (east·west) in Jeonnam·Gwangju under a heavy-snow advisory from 06:40. Special report 01-15 (06:00) puts Gangwon (Donghae·Samcheok, plains and mountains) under a strong-wind advisory from 06:00 (lift expected 2 January afternoon 15:00–18:00) and changes a wind-wave warning. Special report 01-14 (05:30) puts Sancheong south-east (Gyeongnam) under a strong-wind advisory from 05:30 (lift 1 January night) and lifts the strong-wind advisory for Chungnam (Buyeo·Cheongyang). Special report 01-13 (05:10) puts Jeonbuk (Gunsan Okdo-myeon except Eocheongdo) and Jeonnam (Hampyeong·Yeonggwang except Nakwol-myeon) under a heavy-snow advisory from 05:10; 01-10 (04:30) lifted the heavy-snow advisory for Chungnam (Cheonan)·Sejong north; 01-17 (07:00) lifted the heavy-snow advisories for Gokseong north, Gimje·Gunsan and Sunchang and changed a wind-wave warning; 01-7 (02:40) put Gyeongju west (Gyeongbuk) under a strong-wind advisory; 01-6 (02:30) put Yeongdong (Chungbuk) under one from 02:30. Special report 01-20 (08:30) raises the strong-wind advisory to a strong-wind warning for Jeju highlands·Jeju City mid-mountain (lift 1 January night 21:00–24:00) and lifts the heavy-snow advisory for Jeongeup; 01-21 (09:00) puts Yeongam under a heavy-snow advisory and lifts those for Gunsan Okdo-myeon and Gwangju east·Damyang·Hwasun. Also on the table: heavy-snow advisory from 03:30 for Jeju City mid-mountain·Seogwipo mid-mountain (01-9), from 01:40 for Ulleungdo·Dokdo (01-5), from 00:00 for Gochang·Jeongeup·Buan and Gwangju west·east·Damyang·Jangseong·Hwasun (01-1), and from 17:00 on 31 December for the Jeju highlands (12-359); strong-wind warnings from 03:00 for Geomundo·Chodo·Wando Yeoseodo, from 01:20 for Yeosu, from 00:40 for Gunsan Eocheongdo and from 01:40 for Jeju City north (lift 2 January night 21:00–24:00) and from 08:30 for Jeju highlands·Jeju City mid-mountain (lift 1 January night 21:00–24:00; 01-20), plus the 22:00 and 18:00 warnings from 31 December (12-362, 12-360); strong-wind advisories from 20:00 for Seogwipo south·Chuja-do·Seogwipo east and Jeonnam (12-361), from 23:00 on 31 December for Busan (from 01:00; 12-363), Ulsan, Gyeongbuk and Gyeongnam, from 19:00 for Chungnam (Asan·Yesan·Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong; 12-360), from 11:00 for the West Sea islands (Baengnyeong·Daecheong), and from 18:00–19:00 for Jeonbuk (the 19:00 advisory was lifted at 12:00 by 01-26 for Incheon, Gyeonggi 5 cities, Yeonpyeong·Udo, Chungbuk Yeongdong and Jeonnam·Gwangju districts); cold-wave advisory from 21:00 on 31 December for Seoul·Incheon (except Ongjin)·Gyeonggi and parts of Gangwon·Chungnam (Cheonan·Gyeryong)·Chungbuk·Gyeongbuk and Sejong north (12-355; lifted 01-23 for Busan·Daegu·West Sea five islands·seven Jeju districts and parts of Gyeongnam·Gyeongbuk·Jeonbuk) with a cold-wave warning for the Gangwon and Bonghwa mountain districts; dry advisory for the Gangwon east coast and Gyeongbuk (Yeongdeok·Pohang·Uljin); a snow preliminary from 06:00 for Chungnam (Seocheon·Boryeong) tonight 18:00–24:00 and for Jeonnam·Gwangju (Yeongam·Mokpo·Sinan·Jindo·Haenam·Muan) 06:00–12:00. Latest KMA reports: 01-22 (09:30) put Sinan·Muan north·Muan south (Jeonnam·Gwangju) under a heavy-snow advisory and lifted Gwangju west·Jangseong·Jangheung; 01-23 (10:00) lifted the cold-wave advisory for the West Sea five islands, four Gangwon plains (Sokcho·Goseong·Yangyang·Gangneung), parts of Daegu·Gyeongbuk·Busan·Gyeongnam, Jinan·Jangsu (Jeonbuk), Jeonnam·Gwangju and seven Jeju districts, and changed it for Yangyang mountain (Gangwon); 01-24 (10:10) lifted the heavy-snow advisory for Naju south-east and the cold-wave advisory for Geomundo·Chodo. 01-18 (07:30, wind-wave warning change) and 01-19 (07:40, heavy-snow advisory) were Jeonnam·Gwangju bulletins. 12:00 KST update — KMA 01-25 (11:00): Ulleungdo·Dokdo heavy-snow warning (changed from advisory); strong-wind advisory for the West Sea islands (Baengnyeong·Daecheong) and Gunsan Eocheongdo; dry advisory for Gyeongbuk (Yeongdeok·Pohang·Uljin mountains); wind-wave advisory changes for the West Sea central outer sea. 01-26 (12:00): strong-wind advisory lifted for Incheon, Gyeonggi (Ansan·Siheung·Gimpo·Pyeongtaek·Hwaseong), the West Sea islands (Yeonpyeong·Udo), Chungbuk (Yeongdong) and Jeonnam·Gwangju (Gwangju west·east, Damyang, Jangseong, Hwasun, Naju south-east·north-west, Gokseong north·south, Gurye plains·mountains); heavy-snow advisory issued for Mokpo·Yeonggwang Nakwol-myeon·Haenam north and lifted for Buan (except Wido-myeon); wind-wave advisory lifted for the West Sea central inshore (Incheon·Gyeonggi north and south inshore; 13:00); wind-wave warnings changed for the East Sea south inshore (Gyeongbuk north inshore)·East Sea central inshore (14:00). The cold-wave advisory was lifted on 01-23 (10:00) for Busan, Daegu, the West Sea five islands, seven Jeju districts and parts of Gyeongnam·Gyeongbuk·Jeonbuk, and on 01-24 (10:10) for Geomundo·Chodo. The Jeonnam snow preliminary ended at 12:00; the Chungnam (Seocheon·Boryeong) snow preliminary stays tonight 18:00–24:00.'],
         ['Seoul today',
          'Seoul: clear, −12 °C at {time} (feels −21 °C), north-west wind 20 km/h, humidity 52%; today '
          'clear, high −6 °C and low −13 °C, 0% precipitation.']]],
 'ja': ['首都圏・全国：12:00の第01-26号で仁川・京畿5市・延坪島・隅島の強風注意報を解除 · 木浦・霊光落月面・海南北部に大雪注意報（01-26）· 寒波注意報はソウル・仁川（甕津を除く）・京畿・江原・忠北・慶北の一部（釜山・済州は01-23解除）· 忠南・西海5島（白翎島・大青島）は強風注意報継続',
        [['気象庁特報 第01-16号（06:40）・第01-15号（06:00）・第01-14号（05:30）ほか特報現況',
          '第01-16号（本日06:40発表）は全南光州（羅州東南部・西北部）を06:40から大雪注意報。第01-15号（06:00）は江原（東海・三陟、平地・山間）を06:00から強風注意報（解除予想2日午後15:00〜18:00）とし、風浪警報を変更。第01-14号（05:30）は慶南（山清東南部）を05:30から強風注意報（解除予想1日夜）とし、忠南（扶餘・青陽）の強風注意報を解除。第01-13号（05:10）は全北（群山玉島面・於青島を除く）・全南（咸平・霊光、落月面を除く）を05:10から大雪注意報、第01-10号（04:30）は忠南（天安）・世宗北部の大雪注意報を解除、第01-17号（07:00）は谷城北部・金堤・群山・淳昌の大雪注意報を解除し風浪警報を変更、第01-7号（02:40）は慶北（慶州西部）を強風注意報、第01-6号（02:30）は忠北（永同）を02:30から強風注意報とした。第01-20号（08:30）は済州山間・済州市中山間を強風警報に引き上げ（解除予想1日21:00〜24:00）全北（井邑）の大雪注意報を解除、第01-21号（09:00）は全南光州（霊岩）に大雪注意報を発表し群山玉島面（於青島を除く）・光州東部・潭陽・和順の大雪注意報を解除。ほかに継続中：03:30から済州市中山間・西帰浦市中山間大雪注意報（第01-9号）、01:40から鬱陵島・独島（第01-5号）、00:00から高敞・井邑・扶安と光州・全南（光州西部・東部・潭陽・長城・和順、第01-1号）、12月31日17:00から済州山間（第12-359号）の大雪注意報。強風警報は03:00から巨文島・草島・莞島麗瑞島、01:20から麗水、00:40から群山於青島、01:40から済州市北部（解除予想2日21:00〜24:00）・08:30から済州山間・済州市中山間（解除予想1日21:00〜24:00）、12月31日の22:00・18:00の各警報（第12-362号・第12-360号）。強風注意報は20:00から西帰浦市南部・楸子島・西帰浦市東部・全南各郡（第12-361号）、23:00（12月31日）から本日01:00発効の釜山（第12-363号）・蔚山・慶北・慶南、19:00から忠南（牙山・礼山・泰安・唐津・瑞山・舒川・保寧・洪城、第12-360号）、11:00から西海5島（白翎島・大青島）、12月31日18:00〜19:00から全北（19:00からの分は第01-26号12:00で仁川・京畿5市・延坪島・隅島・忠北永同・全南光州各郡が解除）。12月31日21:00からの寒波注意報（第12-355号）はソウル・仁川（甕津を除く）・京畿・江原・忠南（天安・鶏龍）・忠北・慶北・世宗北部の一部、寒波警報は江原山間部（三陟・高城・洪川・楊口）・奉化山間部（釜山・大邱・西海5島・済州7地区・慶南・慶北・全北の一部は第01-23号10:00で解除）、乾燥注意報は江原東海岸（東海・三陟・束草・高城・襄陽・江陵）・慶北（英徳・浦項・蔚珍）。06:00の大雪予備特報：忠南（舒川・保寧）今夜18:00〜24:00、全南光州（霊岩・木浦・新安・珍島・海南・務安）06:00〜12:00。 最新の気象庁発表：第01-22号（09:30）全南光州（新安・務安北部・務安南部）に大雪注意報を発表し光州西部・長城・長興の大雪注意報を解除、第01-23号（10:00）西海5島・江原の平地4か所（束草・高城・襄陽・江陵）・大邱・慶北・釜山・慶南の一部・全北（鎮安・長水）・全南光州・済州7地区の寒波注意報を解除し江原（襄陽山間）の寒波注意報を変更、第01-24号（10:10）全南光州（羅州東南部）の大雪注意報と巨文島・草島の寒波注意報を解除。第01-18号（07:30、風浪警報変更）と第01-19号（07:40、大雪注意報）は全南光州の通報。 12:00 KST更新 — 気象庁第01-25号（11:00）：鬱陵島・独島大雪警報（注意報から変更）、西海5島（白翎島・大青島）・群山於青島に強風注意報、慶北（英徳・浦項・蔚珍山間）に乾燥注意報、西海中部外側遠海の風浪注意報変更。第01-26号（12:00）：仁川・京畿（安山・始興・金浦・平沢・華城）・西海5島（延坪島・隅島）・忠北（永同）・全南光州（光州西部・東部・潭陽・長城・和順・羅州東南部・西北部・谷城北部・南部・求礼平地・山間）の強風注意報を解除、木浦・霊光落月面・海南北部に大雪注意報を発表、全北（扶安、位島面を除く）の大雪注意報を解除、西海中部前海（仁川・京畿北部前海・南部前海）の風浪注意報を13:00に解除、東海南部前海（慶北北部前海）・東海中部前海の風浪警報を14:00に変更。寒波注意報は第01-23号（10:00）で釜山・大邱・西海5島・済州7地区・慶南・慶北・全北の一部、第01-24号（10:10）で巨文島・草島が解除済み。全南の大雪予備特報は12:00で終了、忠南（舒川・保寧）の大雪予備特報は今夜18:00〜24:00継続。'],
         ['本日のソウル', 'ソウル：晴れ、{time}時点−12℃（体感−21℃）、北西の風20km/h、湿度52%。本日は晴れ、最高−6℃・最低−13℃、降水0%。']]],
 'tw': ['首都圈與全國：12:00第01-26號解除仁川·京畿5市·延坪島·隅島強風注意報 · 木浦·靈光落月面·海南北部大雪注意報（01-26）· 寒流注意報為首爾·仁川（除甕津）·京畿·江原·忠北·慶北部分（釜山·濟州已於01-23解除）· 忠南·西海5島（白翎島·大青島）強風注意報持續',
        [['氣象廳特報 第01-16號（06:40）·第01-15號（06:00）·第01-14號（05:30）與特報現況',
          '第01-16號（今日06:40發布）將全南光州（羅州東南部·西北部）自06:40起列大雪注意報。第01-15號（06:00）將江原（東海·三陟，平地·山區）自06:00起列強風注意報（預計2日午後15:00〜18:00解除），並變更風浪警報。第01-14號（05:30）將慶南（山清東南部）自05:30起列強風注意報（預計1日夜解除），並解除忠南（扶餘·青陽）強風注意報。第01-13號（05:10）將全北（群山玉島面·除於青島）·全南（咸平·靈光，除落月面）自05:10起列大雪注意報，第01-10號（04:30）解除忠南（天安）·世宗北部大雪注意報，第01-17號（07:00）解除谷城北部·金堤·群山·淳昌大雪注意報並變更風浪警報，第01-7號（02:40）將慶北（慶州西部）列強風注意報，第01-6號（02:30）將忠北（永同）自02:30起列強風注意報。第01-20號（08:30）將濟州山區·濟州市中山間提升為強風警報（預計1日21:00〜24:00解除）並解除全北（井邑）大雪注意報，第01-21號（09:00）將全南光州（靈岩）列大雪注意報並解除群山玉島面（除於青島）·光州東部·潭陽·和順大雪注意報。另持續中：03:30起濟州市中山間·西歸浦市中山間大雪注意報（第01-9號）、01:40起鬱陵島·獨島（第01-5號）、00:00起高敞·井邑·扶安與光州·全南（光州西部·東部·潭陽·長城·和順，第01-1號）、12月31日17:00起濟州山區（第12-359號）大雪注意報。強風警報：03:00起巨文島·草島·莞島麗瑞島、01:20起麗水、00:40起群山於青島、01:40起濟州市北部（預計2日21:00〜24:00解除）、08:30起濟州山區·濟州市中山間（預計1日21:00〜24:00解除）、12月31日22:00·18:00各警報（第12-362號·第12-360號）。強風注意報：20:00起西歸浦市南部·楸子島·西歸浦市東部與全南各郡（第12-361號）；23:00（12月31日）起今01:00生效的釜山（第12-363號）·蔚山·慶北·慶南；19:00起忠南（牙山·禮山·泰安·唐津·瑞山·舒川·保寧·洪城，第12-360號）、11:00起西海5島（白翎島·大青島）、12月31日18:00〜19:00起全北（19:00起的部分於第01-26號12:00解除仁川·京畿5市·延坪島·隅島·忠北永同·全南光州各郡）。12月31日21:00起寒流注意報（第12-355號）涵蓋首爾·仁川（除甕津）·京畿·江原·忠南（天安·鷄龍）·忠北·慶北·世宗北部部分地區；寒流警報為江原山區（三陟·高城·洪川·楊口）·奉化山區；釜山·大邱·西海5島·濟州7地區·慶南·慶北·全北部分地區已於第01-23號10:00解除；乾燥注意報為江原東海岸（東海·三陟·束草·高城·襄陽·江陵）·慶北（英德·浦項·蔚珍）。06:00大雪預報：忠南（舒川·保寧）今夜18:00〜24:00、全南光州（靈岩·木浦·新安·珍島·海南·務安）06:00〜12:00。 最新氣象廳發布：第01-22號（09:30）將全南光州（新安·務安北部·務安南部）列大雪注意報，解除光州西部·長城·長興；第01-23號（10:00）解除西海5島·江原4處平地（束草·高城·襄陽·江陵）·大邱·慶北·釜山·慶南部分·全北（鎮安·長水）·全南光州·濟州7地區的寒流注意報，並變更江原（襄陽山區）寒流注意報；第01-24號（10:10）解除全南光州（羅州東南部）大雪注意報與巨文島·草島寒流注意報。第01-18號（07:30，風浪警報變更）與第01-19號（07:40，大雪注意報）為全南光州通報。 12:00 KST更新 — 氣象廳第01-25號（11:00）：鬱陵島·獨島改為大雪警報、西海5島（白翎島·大青島）·群山於青島發布強風注意報、慶北（英德·浦項·蔚珍山區）發布乾燥注意報、西海中部外側遠海風浪注意報變更。第01-26號（12:00）：解除仁川·京畿（安山·始興·金浦·平澤·華城）·西海5島（延坪島·隅島）·忠北（永同）·全南光州（光州西部·東部·潭陽·長城·和順·羅州東南部·西北部·谷城北部·南部·求禮平地·山區）強風注意報，將木浦·靈光落月面·海南北部列大雪注意報，解除全北（扶安，除位島面）大雪注意報，13:00解除西海中部前海（仁川·京畿北部前海·南部前海）風浪注意報，14:00變更東海南部前海（慶北北部前海）·東海中部前海風浪警報。寒流注意報已於第01-23號（10:00）解除釜山·大邱·西海5島·濟州7地區·慶南·慶北·全北部分地區，第01-24號（10:10）解除巨文島·草島。全南大雪預報已於12:00結束，忠南（舒川·保寧）大雪預報今夜18:00〜24:00持續。'],
         ['今日首爾', '首爾：晴，{time} −12°C（體感−21°C）、西北風20km/h、濕度52%。今天晴，高−6°C、低−13°C，降水0%。']]],
 'cn': ['首都圈与全国：12:00第01-26号解除仁川·京畿5市·延坪岛·隅岛强风注意报 · 木浦·灵光落月面·海南北部大雪注意报（01-26）· 寒潮注意报为首尔·仁川（除瓮津）·京畿·江原·忠北·庆北部分（釜山·济州已于01-23解除）· 忠南·西海5岛（白翎岛·大青岛）强风注意报持续',
        [['气象厅特报 第01-16号（06:40）·第01-15号（06:00）·第01-14号（05:30）与特报现况',
          '第01-16号（今日06:40发布）将全南光州（罗州东南部·西北部）自06:40起列大雪注意报。第01-15号（06:00）将江原（东海·三陟，平地·山区）自06:00起列强风注意报（预计2日午后15:00〜18:00解除），并变更风浪警报。第01-14号（05:30）将庆南（山清东南部）自05:30起列强风注意报（预计1日夜解除），并解除忠南（扶余·青阳）强风注意报。第01-13号（05:10）将全北（群山玉岛面·除於青岛）·全南（咸平·灵光，除落月面）自05:10起列大雪注意报，第01-10号（04:30）解除忠南（天安）·世宗北部大雪注意报，第01-17号（07:00）解除谷城北部·金堤·群山·淳昌大雪注意报并变更风浪警报，第01-7号（02:40）将庆北（庆州西部）列强风注意报，第01-6号（02:30）将忠北（永同）自02:30起列强风注意报。第01-20号（08:30）将济州山区·济州市中山间提升为强风警报（预计1日21:00〜24:00解除）并解除全北（井邑）大雪注意报，第01-21号（09:00）将全南光州（灵岩）列大雪注意报并解除群山玉岛面（除於青岛）·光州东部·潭阳·和顺大雪注意报。另持续中：03:30起济州市中山间·西归浦市中山间大雪注意报（第01-9号）、01:40起郁陵岛·独岛（第01-5号）、00:00起高敞·井邑·扶安与光州·全南（光州西部·东部·潭阳·长城·和顺，第01-1号）、12月31日17:00起济州山区（第12-359号）大雪注意报。强风警报：03:00起巨文岛·草岛·莞岛丽瑞岛、01:20起丽水、00:40起群山於青岛、01:40起济州市北部（预计2日21:00〜24:00解除）、08:30起济州山区·济州市中山间（预计1日21:00〜24:00解除）、12月31日22:00·18:00各警报（第12-362号·第12-360号）。强风注意报：20:00起西归浦市南部·楸子岛·西归浦市东部与全南各郡（第12-361号）；23:00（12月31日）起今01:00生效的釜山（第12-363号）·蔚山·庆北·庆南；19:00起忠南（牙山·礼山·泰安·唐津·瑞山·舒川·保宁·洪城，第12-360号）、11:00起西海5岛（白翎岛·大青岛）、12月31日18:00〜19:00起全北（19:00起的部分于第01-26号12:00解除仁川·京畿5市·延坪岛·隅岛·忠北永同·全南光州各郡）。12月31日21:00起寒潮注意报（第12-355号）涵盖首尔·仁川（除瓮津）·京畿·江原·忠南（天安·鸡龙）·忠北·庆北·世宗北部部分地区；寒潮警报为江原山区（三陟·高城·洪川·杨口）·奉化山区；釜山·大邱·西海5岛·济州7个地区·庆南·庆北·全北部分地区已于第01-23号10:00解除；干燥注意报为江原东海岸（东海·三陟·束草·高城·襄阳·江陵）·庆北（英德·浦项·蔚珍）。06:00大雪预报：忠南（舒川·保宁）今夜18:00〜24:00、全南光州（灵岩·木浦·新安·珍岛·海南·务安）06:00〜12:00。 最新气象厅发布：第01-22号（09:30）将全南光州（新安·务安北部·务安南部）列大雪注意报，解除光州西部·长城·长兴；第01-23号（10:00）解除西海5岛·江原4处平地（束草·高城·襄阳·江陵）·大邱·庆北·釜山·庆南部分·全北（镇安·长水）·全南光州·济州7个地区的寒潮注意报，并变更江原（襄阳山区）寒潮注意报；第01-24号（10:10）解除全南光州（罗州东南部）大雪注意报与巨文岛·草岛寒潮注意报。第01-18号（07:30，风浪警报变更）与第01-19号（07:40，大雪注意报）为全南光州通报。 12:00 KST更新 — 气象厅第01-25号（11:00）：郁陵岛·独岛改为大雪警报、西海5岛（白翎岛·大青岛）·群山於青岛发布强风注意报、庆北（英德·浦项·蔚珍山区）发布干燥注意报、西海中部外侧远海风浪注意报变更。第01-26号（12:00）：解除仁川·京畿（安山·始兴·金浦·平泽·华城）·西海5岛（延坪岛·隅岛）·忠北（永同）·全南光州（光州西部·东部·潭阳·长城·和顺·罗州东南部·西北部·谷城北部·南部·求礼平地·山区）强风注意报，将木浦·灵光落月面·海南北部列大雪注意报，解除全北（扶安，除位岛面）大雪注意报，13:00解除西海中部前海（仁川·京畿北部前海·南部前海）风浪注意报，14:00变更东海南部前海（庆北北部前海）·东海中部前海风浪警报。寒潮注意报已于第01-23号（10:00）解除釜山·大邱·西海5岛·济州7个地区·庆南·庆北·全北部分地区，第01-24号（10:10）解除巨文岛·草岛。全南大雪预报已于12:00结束，忠南（舒川·保宁）大雪预报今夜18:00〜24:00持续。'],
         ['今日首尔', '首尔：晴，{time} −12°C（体感−21°C）、西北风20km/h、湿度52%。今天晴，高−6°C、低−13°C，降水0%。']]],
 'es': ['Área capital y Corea: aviso de viento fuerte levantado para Incheon·5 ciudades de Gyeonggi·Yeonpyeong·Udo desde las 12:00 (01-26) · aviso de nevadas fuertes Mokpo·Yeonggwang Nakwol-myeon·Haenam norte (01-26) · aviso de ola de frío Seúl·Incheon (salvo Ongjin)·Gyeonggi·partes de Gangwon·Chungbuk·Gyeongbuk (Busan·Jeju levantados 01-23) · aviso de viento fuerte Chungnam·islas del mar del Oeste (Baengnyeong·Daecheong)',
        [['Boletines especiales 01-16 (06:40), 01-15 (06:00), 01-14 (05:30) y tabla de avisos de la KMA',
          'El boletín especial 01-16 (emitido hoy a las 06:40) pone a Naju (este·oeste) en Jeonnam·Gwangju bajo aviso de nevadas fuertes desde las 06:40. El 01-15 (06:00) pone a Gangwon (Donghae·Samcheok, llanura y montaña) bajo aviso de viento fuerte desde las 06:00 (levantamiento previsto 2 de enero tarde 15:00–18:00) y cambia una alerta de oleaje. El 01-14 (05:30) pone a Sancheong sureste (Gyeongnam) bajo aviso de viento fuerte desde las 05:30 (levantamiento 1 de enero noche) y levanta el aviso de viento fuerte para Chungnam (Buyeo·Cheongyang). El 01-13 (05:10) pone a Jeonbuk (Gunsan Okdo-myeon salvo Eocheongdo) y Jeonnam (Hampyeong·Yeonggwang salvo Nakwol-myeon) bajo aviso de nevadas fuertes desde las 05:10; el 01-10 (04:30) levantó el aviso de nevadas fuertes para Chungnam (Cheonan)·Sejong norte; el 01-17 (07:00) levantó los avisos de nevadas fuertes de Gokseong norte, Gimje·Gunsan y Sunchang y cambió una alerta de oleaje; el 01-7 (02:40) puso a Gyeongju oeste (Gyeongbuk) bajo aviso de viento fuerte; el 01-6 (02:30) puso a Yeongdong (Chungbuk) bajo uno desde las 02:30. El boletín 01-20 (08:30) sube a alerta de viento fuerte la montaña de Jeju·Jeju-si media montaña (levantamiento 1 de enero noche 21:00–24:00) y levanta el aviso de nevadas fuertes de Jeongeup; el 01-21 (09:00) pone a Yeongam bajo aviso de nevadas fuertes y levanta los de Gunsan Okdo-myeon y Gwangju este·Damyang·Hwasun. También en la tabla: aviso de nevadas fuertes desde las 03:30 para la media montaña de Jeju-si·Seogwipo (01-9), desde las 01:40 para Ulleungdo·Dokdo (01-5), desde las 00:00 para Gochang·Jeongeup·Buan y Gwangju oeste·este·Damyang·Jangseong·Hwasun (01-1), y desde las 17:00 del 31 de diciembre para la montaña de Jeju (12-359); alertas de viento fuerte desde las 03:00 para Geomundo·Chodo·Wando Yeoseodo, desde las 01:20 para Yeosu, desde las 00:40 para Gunsan Eocheongdo, desde las 01:40 para Jeju-si norte (levantamiento 2 de enero noche 21:00–24:00) y desde las 08:30 para la montaña de Jeju·Jeju-si media montaña (levantamiento 1 de enero noche 21:00–24:00; 01-20), más las alertas de las 22:00 y 18:00 del 31 de diciembre (12-362, 12-360); avisos de viento fuerte desde las 20:00 para Seogwipo sur·Chuja-do·Seogwipo este y Jeonnam (12-361), desde las 23:00 del 31 de diciembre para Busan (desde las 01:00; 12-363), Ulsan, Gyeongbuk y Gyeongnam, desde las 19:00 para Chungnam (Asan·Yesan·Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong; 12-360), desde las 11:00 para las islas del mar del Oeste (Baengnyeong·Daecheong), y desde las 18:00–19:00 para Jeonbuk (el aviso de las 19:00 fue levantado a las 12:00 por el 01-26 para Incheon, 5 ciudades de Gyeonggi, Yeonpyeong·Udo, Chungbuk Yeongdong y distritos de Jeonnam·Gwangju); aviso de ola de frío desde las 21:00 del 31 de diciembre para Seúl·Incheon (salvo Ongjin)·Gyeonggi y partes de Gangwon·Chungnam (Cheonan·Gyeryong)·Chungbuk·Gyeongbuk y Sejong norte (12-355; levantado el 01-23 para Busan·Daegu·cinco islas del mar del Oeste·siete distritos de Jeju y partes de Gyeongnam·Gyeongbuk·Jeonbuk) con alerta de ola de frío para las zonas de montaña de Gangwon y Bonghwa; aviso de sequedad para la costa este de Gangwon y Gyeongbuk (Yeongdeok·Pohang·Uljin); aviso preliminar de nieve desde las 06:00 para Chungnam (Seocheon·Boryeong) esta noche 18:00–24:00 y para Jeonnam·Gwangju (Yeongam·Mokpo·Sinan·Jindo·Haenam·Muan) 06:00–12:00. Últimos boletines de la KMA: el 01-22 (09:30) puso a Sinan·Muan norte·Muan sur (Jeonnam·Gwangju) bajo aviso de nevadas fuertes y levantó Gwangju oeste·Jangseong·Jangheung; el 01-23 (10:00) levantó el aviso de ola de frío de las cinco islas del mar del Oeste, cuatro llanuras de Gangwon (Sokcho·Goseong·Yangyang·Gangneung), partes de Daegu·Gyeongbuk·Busan·Gyeongnam, Jinan·Jangsu, Jeonnam·Gwangju y siete distritos de Jeju, y lo cambió para la montaña de Yangyang (Gangwon); el 01-24 (10:10) levantó el aviso de nevadas fuertes de Naju sureste y el de ola de frío de Geomundo·Chodo. El 01-18 (07:30, cambio de alerta de oleaje) y el 01-19 (07:40, aviso de nevadas fuertes) fueron boletines de Jeonnam·Gwangju. Actualización 12:00 KST — KMA 01-25 (11:00): alerta de nevadas fuertes para Ulleungdo·Dokdo (cambiada de aviso); aviso de viento fuerte para las islas del mar del Oeste (Baengnyeong·Daecheong) y Gunsan Eocheongdo; aviso de sequedad para Gyeongbuk (Yeongdeok·Pohang·montaña de Uljin); cambios en el aviso de oleaje del mar exterior central del Oeste. 01-26 (12:00): aviso de viento fuerte levantado para Incheon, Gyeonggi (Ansan·Siheung·Gimpo·Pyeongtaek·Hwaseong), las islas del mar del Oeste (Yeonpyeong·Udo), Chungbuk (Yeongdong) y Jeonnam·Gwangju (Gwangju oeste·este, Damyang, Jangseong, Hwasun, Naju sureste·noroeste, Gokseong norte·sur, Gurye llanura·montaña); aviso de nevadas fuertes emitido para Mokpo·Yeonggwang Nakwol-myeon·Haenam norte y levantado para Buan (salvo Wido-myeon); aviso de oleaje levantado en la costa central del mar del Oeste (Incheon·Gyeonggi costa norte y sur; 13:00); alertas de oleaje cambiadas en la costa sur del mar del Este (Gyeongbuk costa norte)·costa central del mar del Este (14:00). El aviso de ola de frío se levantó el 01-23 (10:00) para Busan, Daegu, las cinco islas del mar del Oeste, siete distritos de Jeju y partes de Gyeongnam·Gyeongbuk·Jeonbuk, y el 01-24 (10:10) para Geomundo·Chodo. El aviso preliminar de nieve de Jeonnam terminó a las 12:00; el de Chungnam (Seocheon·Boryeong) sigue esta noche 18:00–24:00.'],
         ['Seúl hoy',
          'Seúl: despejado, −12 °C a las {time} (sensación −21 °C), viento noroeste 20 km/h, humedad 52 %; '
          'hoy despejado, máxima −6 °C y mínima −13 °C, 0 % de precipitación.']]]}

for _lang, _pair in METRO_NOTICES.items():
    PAGES[_lang]['metro_h'], PAGES[_lang]['metro_rows'] = _pair

METRO_SRC = {'en': [['KMA special reports — capital area',
         ['{src_short}, {time} KST',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/wnuri-fct2021/weather/warning.do',
          "KMA warning table and special reports (weather.go.kr) re-read at {time} KST: 01-16 (06:40) heavy-snow advisory Naju east·west; 01-15 (06:00) strong-wind advisory Gangwon (Donghae·Samcheok, plains and mountains; lift 2 January afternoon 15:00–18:00) and wind-wave warning change; 01-14 (05:30) strong-wind advisory Sancheong south-east and the strong-wind advisory for Chungnam (Buyeo·Cheongyang) lifted; 01-13 (05:10) heavy-snow advisory Gunsan Okdo-myeon except Eocheongdo and Hampyeong·Yeonggwang except Nakwol-myeon; 01-10 (04:30) heavy-snow advisory Chungnam (Cheonan)·Sejong north lifted; 01-17 (07:00) heavy-snow advisories Gokseong north, Gimje·Gunsan and Sunchang lifted and wind-wave warning change; 01-20 (08:30) strong-wind warning Jeju highlands·Jeju City mid-mountain (advisory raised; lift 1 January night 21:00–24:00) and heavy-snow advisory Jeongeup lifted; 01-21 (09:00) heavy-snow advisory Yeongam and lifted Gunsan Okdo-myeon, Gwangju east·Damyang·Hwasun; 01-8 (03:00) strong-wind warning Geomundo·Chodo·Wando Yeoseodo; 01-7 (02:40) strong-wind advisory Gyeongju west; 01-6 (02:30) strong-wind advisory Yeongdong; 01-5 (01:40) strong-wind warning Jeju City north (lift 2 January night 21:00–24:00), heavy-snow Ulleungdo·Dokdo, wind-wave warning change; 01-4 (01:20) strong-wind warning change (Yeosu 01:20); 01-2 (00:40) strong-wind warning Gunsan Eocheongdo; 01-1 (00:00) wind-wave warning change and heavy-snow Gochang·Jeongeup·Buan and Gwangju west·east·Damyang·Jangseong·Hwasun. Still in force: 12-363 (23:00 on 31 Dec) Ulsan strong-wind advisory from 02:00 (Busan's, from 01:00, lifted at 17:00 by 01-30); 12-362 (22:00 on 31 Dec) strong-wind warnings Seogwipo mid-mountain (lift 1 January night) and Jeju City west·east·Seogwipo west (lift 2 January night); 12-361 (20:00 on 31 Dec) strong-wind advisory Jeju highlands·Jeju City mid-mountain·Seogwipo south·Chuja-do·Seogwipo east and Jeonnam districts (Jeju highlands·Jeju City mid-mountain raised to a strong-wind warning at 08:30 by 01-20); 12-360 (18:00 on 31 Dec) strong-wind advisory from 19:00 for Incheon (Ganghwa·Ongjin·Incheon Yeongjong·south·north), Gyeonggi (Ansan·Siheung·Gimpo·Pyeongtaek·Hwaseong), the West Sea five islands (Yeonpyeong·Udo) and Chungnam (Asan·Yesan·Taean·Dangjin·Seosan·Seocheon·Boryeong except islands·Hongseong east·west) (Chungnam lift 1 January afternoon 15:00–18:00; lifted at 12:00 for Incheon, Gyeonggi 5 cities, Yeonpyeong·Udo, Chungbuk Yeongdong and Jeonnam·Gwangju districts by 01-26; Baengnyeong·Daecheong now under a strong-wind advisory from 11:00 by 01-25), strong-wind warning from 18:00 (until 01-25 11:00) for Baengnyeong·Daecheong, strong-wind warning for Heuksando·Hongdo (lift 3 January 03:00–06:00), and a strong-wind advisory for Jeonbuk districts from 19:00 (lift 1 January night); 12-355 (11:00 on 31 Dec) cold-wave advisory from 21:00 on 31 December for Seoul·Incheon (except Ongjin)·Gyeonggi and parts of Gangwon·Chungnam (Cheonan·Gyeryong)·Chungbuk·Gyeongbuk and Sejong north (no lift time given; Busan·Daegu·West Sea five islands·seven Jeju districts and parts of Gyeongnam·Gyeongbuk·Jeonbuk lifted by 01-23 10:00) and a cold-wave warning for the Gangwon (Samcheok·Goseong·Hongcheon·Yanggu) and Bonghwa mountain districts; 12-359 (17:00 on 31 Dec) heavy-snow advisory for the Jeju highlands; snow preliminary 01-1 (06:00) for Chungnam (Seocheon·Boryeong) tonight 18:00–24:00 and for Jeonnam·Gwangju (Yeongam·Mokpo·Sinan except Heuksan-myeon·Jindo·Yeonggwang Nakwol-myeon·Haenam·Muan) 06:00–12:00; dry advisory Gangwon east coast and Uljin. Latest KMA reports: 01-22 (09:30) put Sinan·Muan north·Muan south (Jeonnam·Gwangju) under a heavy-snow advisory and lifted Gwangju west·Jangseong·Jangheung; 01-23 (10:00) lifted the cold-wave advisory for the West Sea five islands, four Gangwon plains (Sokcho·Goseong·Yangyang·Gangneung), parts of Daegu·Gyeongbuk·Busan·Gyeongnam, Jinan·Jangsu (Jeonbuk), Jeonnam·Gwangju and seven Jeju districts, and changed it for Yangyang mountain (Gangwon); 01-24 (10:10) lifted the heavy-snow advisory for Naju south-east and the cold-wave advisory for Geomundo·Chodo. 01-18 (07:30, wind-wave warning change) and 01-19 (07:40, heavy-snow advisory) were Jeonnam·Gwangju bulletins. 12:00 KST update — KMA 01-25 (11:00): Ulleungdo·Dokdo heavy-snow warning (changed from advisory); strong-wind advisory for the West Sea islands (Baengnyeong·Daecheong) and Gunsan Eocheongdo; dry advisory for Gyeongbuk (Yeongdeok·Pohang·Uljin mountains); wind-wave advisory changes for the West Sea central outer sea. 01-26 (12:00): strong-wind advisory lifted for Incheon, Gyeonggi (Ansan·Siheung·Gimpo·Pyeongtaek·Hwaseong), the West Sea islands (Yeonpyeong·Udo), Chungbuk (Yeongdong) and Jeonnam·Gwangju (Gwangju west·east, Damyang, Jangseong, Hwasun, Naju south-east·north-west, Gokseong north·south, Gurye plains·mountains); heavy-snow advisory issued for Mokpo·Yeonggwang Nakwol-myeon·Haenam north and lifted for Buan (except Wido-myeon); wind-wave advisory lifted for the West Sea central inshore (Incheon·Gyeonggi north and south inshore; 13:00); wind-wave warnings changed for the East Sea south inshore (Gyeongbuk north inshore)·East Sea central inshore (14:00). 13:00 KST update — KMA 01-27 (13:00, met:202701011300:27): the strong-wind warning was lowered to a strong-wind advisory for Jeju highlands·Seogwipo mid-mountain (lift 1 January night 21:00–24:00), Jeju City north·Jeju City mid-mountain (lift 2 January night 21:00–24:00) and the southern Jeonnam·Gwangju coast (Yeosu, Geomundo·Chodo, Wando Yeoseodo, Heuksando·Hongdo; lift 3 January dawn 03:00–06:00); the strong-wind advisory was lifted for Gyeongbuk (Yeongju) and Gyeongnam (Hadong south, Sancheong north·south-west·south-east, Hapcheon north-west·south); the heavy-snow advisory was lifted for Jeonbuk (Gochang) and Jeonnam·Gwangju (Naju north-west); a wind-wave advisory change takes effect at 15:00 for the West Sea south inner north·inner south·outer south, South Sea west outer and the Jeju inshore (north·east·west; lift 3 January dawn 03:00–06:00). The cold-wave advisory was lifted on 01-23 (10:00) for Busan, Daegu, the West Sea five islands, seven Jeju districts and parts of Gyeongnam·Gyeongbuk·Jeonbuk, and on 01-24 (10:10) for Geomundo·Chodo. The Jeonnam snow preliminary ended at 12:00; a snow preliminary covers Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00 and parts of Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong for 2 January dawn·morning (preliminary 01-3, 16:00). 16:00 KST update — KMA 01-29 (16:00, met:202701011600:29): the last strong-wind warning, Jeju City west·east and Seogwipo west, was lowered to a strong-wind advisory (lift 2 January night 21:00–24:00) — no strong-wind warning remains anywhere in Korea; the strong-wind advisory was lifted for Chungnam (Asan, Yesan, Taean, Dangjin, Seosan, Seocheon, Boryeong except islands, Boryeong islands, Hongseong east·west); the wind-wave warning for the Jeju south-east inner sea was lowered to an advisory (lift 3 January morning 09:00–12:00). 01-28 (14:00) lowered the Ulleungdo·Dokdo heavy-snow warning to an advisory. Snow preliminary 01-3 (16:00): Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00, and for 2 January dawn·morning (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong; Jeonbuk Gochang·Jeongeup·Buan, Jeonnam·Gwangju Jangseong). 17:00 KST update — KMA 01-30 (17:00, met:202701011700:30): the strong-wind advisory was lifted at 17:00 for Busan (east·central·west), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) and Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung north); wind-wave advisories change at 17:00 in the East Sea south inshore (Gyeongbuk north inshore) and East Sea central inshore (lift 3 January night 21:00–24:00) and at 19:00 in the Jeju south-west inner sea (lift 3 January morning 09:00–12:00) and the South Sea east middle sea (lift 3 January afternoon 12:00–15:00), while the wind-wave advisories for the South Sea east inshore (Gyeongnam west·central south sea, Geoje east) and South Sea west inshore are lifted at 19:00. A strong-wind advisory remains for Ulsan (from 02:00; lift 2 January dawn 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk (Yeongdeok·Pohang·Yeongyang·Bonghwa mountains, Uljin plains·mountains, Gyeongju), Jeonbuk, the rest of Jeonnam·Gwangju (Goheung south·Haenam north·south·Muan north·south·Yeongam·Hampyeong·Mokpo·Sinan except Heuksan-myeon·Jindo·Yeonggwang except Nakwol-myeon·Yeonggwang Nakwol-myeon·Wando except Yeoseodo·Haenam south·Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo), the West Sea islands (Baengnyeong·Daecheong), Ulleungdo·Dokdo and the rest of Jeju (all Jeju at 17:00 — the 18:00 report (01-31) lifted the advisory for Jeju highlands·Chuja-do·Seogwipo south·east·mid-mountain; Jeju City west·east·Seogwipo west and Jeju City north·mid-mountain remain until 2 January night 21:00–24:00). 18:00 KST update — KMA 01-31 (18:00, met:202701011800:31): the strong-wind advisory was lifted at 18:00 for the Jeju highlands, Chuja-do and Seogwipo south·east·mid-mountain; a heavy-snow advisory was issued for Chungnam (Boryeong islands; Taian at 18:50 by 01-33); wind-wave advisories change for the Jeju south-east outer sea at 18:00 (lift 3 January afternoon 15:00–18:00) and for the Jeju south-west outer sea (lift 3 January morning 09:00–12:00) and the South Sea east outer sea (lift 3 January afternoon 15:00–18:00) at 20:00. The 18:30 report (01-32) lifted the heavy-snow advisory for Jeonnam·Gwangju (Yeongam, Hampyeong, Mokpo, Sinan except Heuksan-myeon, Yeonggwang except Nakwol-myeon, Yeonggwang Nakwol-myeon, Haenam north, Muan north·south); the 18:40 preliminary (01-4) adds Jeonnam·Gwangju (Hampyeong, Yeonggwang except Nakwol-myeon, Muan north·south) to the snow preliminary for 2 January morning (06:00–12:00). A strong-wind advisory remains for Jeju City west·east·Seogwipo west and Jeju City north·Jeju City mid-mountain (lift 2 January night 21:00–24:00), Ulsan (lift 2 January dawn 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk, Jeonbuk, the rest of Jeonnam·Gwangju, the West Sea islands (Baengnyeong·Daecheong) and Ulleungdo·Dokdo; a heavy-snow advisory remains for the Jeju highlands·Jeju City mid-mountain·Seogwipo mid-mountain, Ulleungdo·Dokdo and Chungnam (Boryeong islands; Taian at 18:50 by 01-33); the 18:50 report (01-33) issued a heavy-snow advisory for Chungnam (Taian) and took it off the snow preliminary; the cold-wave advisory for Seoul·Incheon (except Ongjin)·Gyeonggi remains. 19:30 KST update — KMA 01-34 (19:30, met:202701011930:34; KMA board: effective from 20:00): a strong-wind advisory was issued for Gangwon (Sokcho·Goseong·Yangyang plains and mountains, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung mountains and Gangneung plains; lift 2 January afternoon 15:00–18:00) and a heavy-snow advisory for Chungnam (Seocheon, Boryeong except islands); Seocheon and Boryeong except islands came off the snow preliminary (Taean came off at 18:50 by 01-33). The snow preliminary covers Chungnam (Dangjin·Seosan·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00, Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong for 2 January dawn and morning, and additionally Jeonnam·Gwangju (Hampyeong·Yeonggwang except Nakwol-myeon·Muan north·south), Jeonbuk (Gochang·Jeongeup·Buan except Wido-myeon) and Jeonnam·Gwangju (Jangseong) for 2 January morning. A strong-wind advisory remains for Jeju City west·east·Seogwipo west and Jeju City north·Jeju City mid-mountain (lift 2 January night 21:00–24:00), Ulsan (lift 2 January dawn 03:00–06:00), Gangwon (Donghae·Samcheok and the 19:30 areas), Gyeongbuk, Jeonbuk, the rest of Jeonnam·Gwangju, the West Sea islands (Baengnyeong·Daecheong) and Ulleungdo·Dokdo; a heavy-snow advisory remains for the Jeju highlands·Jeju City mid-mountain·Seogwipo mid-mountain, Ulleungdo·Dokdo and Chungnam (Taian·Seocheon·Boryeong except islands·Boryeong islands); the cold-wave advisory for Seoul·Incheon (except Ongjin)·Gyeonggi remains."]]],
 'ja': [['気象庁特報 — 首都圏',
         ['{src_short}, {time} KST',
          '気象庁 (weather.go.kr)',
          'https://www.weather.go.kr/w/wnuri-fct2021/weather/warning.do',
          '気象庁特報現況・通報文（weather.go.kr）を{time} KSTに再確認：第01-16号（06:40）羅州東南部・西北部大雪注意報、第01-15号（06:00）江原（東海・三陟、平地・山間）強風注意報（解除予想2日午後15:00〜18:00）・風浪警報変更、第01-14号（05:30）山清東南部強風注意報・忠南（扶餘・青陽）強風注意報解除、第01-13号（05:10）群山玉島面（於青島を除く）・咸平・霊光（落月面を除く）大雪注意報、第01-10号（04:30）忠南（天安）・世宗北部大雪注意報解除、第01-17号（07:00）谷城北部・金堤・群山・淳昌大雪注意報解除・風浪警報変更、第01-20号（08:30）済州山間・済州市中山間の強風注意報を強風警報に変更（解除予想1日21:00〜24:00）・全北（井邑）大雪注意報解除、第01-21号（09:00）全南光州（霊岩）大雪注意報発表・群山玉島面（於青島を除く）・光州東部・潭陽・和順大雪注意報解除、第01-8号（03:00）巨文島・草島・莞島麗瑞島強風警報、第01-7号（02:40）慶州西部強風注意報、第01-6号（02:30）永同強風注意報、第01-5号（01:40）済州市北部強風警報（解除予想2日21:00〜24:00）・鬱陵島・独島大雪注意報・風浪警報変更、第01-4号（01:20）強風警報変更（麗水01:20）、第01-2号（00:40）群山於青島強風警報、第01-1号（00:00）風浪警報変更・高敞・井邑・扶安と光州西部・東部・潭陽・長城・和順大雪注意報。継続中：第12-363号（12月31日23:00）蔚山強風注意報（02:00発効、解除予想2日未明03:00〜06:00。釜山は本日17:00に第01-30号で解除）、第12-362号（12月31日22:00）西帰浦市中山間（1日夜解除）・済州市西部・東部・西帰浦市西部（2日夜解除）強風警報、第12-361号（12月31日20:00）西帰浦市南部・楸子島・西帰浦市東部と全南各郡の強風注意報（済州山間・済州市中山間は08:30から第01-20号により強風警報）、第12-360号（12月31日18:00）仁川（強化・甕津・仁川永宗・南部・北部）・京畿（安山・始興・金浦・平沢・華城）・西海5島（延坪島・隅島）・忠南（牙山・礼山・泰安・唐津・瑞山・舒川・保寧(島嶼を除く)・洪城東部・西部）に19:00から強風注意報（忠南は1日15:00〜18:00解除予想。仁川・京畿5市・延坪島・隅島・忠北永同・全南光州各郡は第01-26号12:00で解除）、18:00から白翎島・大青島強風警報（第01-25号11:00で強風注意報に変更、1日夜解除予想）・黒山島・紅島強風警報（3日03:00〜06:00）、全北各市郡に19:00から強風注意報（1日夜）、第12-355号（12月31日11:00）ソウル・仁川（甕津を除く）・京畿・江原・忠南（天安・鶏龍）・忠北・慶北・世宗北部の一部に21:00から寒波注意報（解除予想なし。釜山・大邱・西海5島・済州7地区・慶南・慶北・全北の一部は第01-23号10:00で解除）・江原（三陟・高城・洪川・楊口）・奉化山間部に寒波警報、第12-359号（12月31日17:00）済州山間大雪注意報、大雪予備特報第01-1号（06:00）忠南（舒川・保寧）今夜18:00〜24:00・全南光州（霊岩・木浦・新安(黒山面を除く)・珍島・霊光落月面・海南・務安）06:00〜12:00、乾燥注意報は江原東海岸・蔚珍。 最新の気象庁発表：第01-22号（09:30）全南光州（新安・務安北部・務安南部）に大雪注意報を発表し光州西部・長城・長興の大雪注意報を解除、第01-23号（10:00）西海5島・江原の平地4か所（束草・高城・襄陽・江陵）・大邱・慶北・釜山・慶南の一部・全北（鎮安・長水）・全南光州・済州7地区の寒波注意報を解除し江原（襄陽山間）の寒波注意報を変更、第01-24号（10:10）全南光州（羅州東南部）の大雪注意報と巨文島・草島の寒波注意報を解除。第01-18号（07:30、風浪警報変更）と第01-19号（07:40、大雪注意報）は全南光州の通報。 12:00 KST更新 — 気象庁第01-25号（11:00）：鬱陵島・独島大雪警報（注意報から変更）、西海5島（白翎島・大青島）・群山於青島に強風注意報、慶北（英徳・浦項・蔚珍山間）に乾燥注意報、西海中部外側遠海の風浪注意報変更。第01-26号（12:00）：仁川・京畿（安山・始興・金浦・平沢・華城）・西海5島（延坪島・隅島）・忠北（永同）・全南光州（光州西部・東部・潭陽・長城・和順・羅州東南部・西北部・谷城北部・南部・求礼平地・山間）の強風注意報を解除、木浦・霊光落月面・海南北部に大雪注意報を発表、全北（扶安、位島面を除く）の大雪注意報を解除、西海中部前海（仁川・京畿北部前海・南部前海）の風浪注意報を13:00に解除、東海南部前海（慶北北部前海）・東海中部前海の風浪警報を14:00に変更。 13:00 KST更新 — 気象庁第01-27号（13:00、met:202701011300:27）：済州山間・西帰浦市中山間（解除予想1日21:00〜24:00）、済州市北部・済州市中山間（解除予想2日21:00〜24:00）、全南光州南部海岸（麗水、巨文島・草島、莞島麗瑞島、黒山島・紅島。解除予想3日未明03:00〜06:00）の強風警報を強風注意報に変更。慶北（英州）・慶南（河東南部、山清北部・南西部・南東部、陜川北西部・南部）の強風注意報、全北（高敞）・全南光州（羅州西北部）の大雪注意報を解除。15:00から西海南部北側内側遠海・南側内側遠海・南側外側遠海、南西海西部遠海、済州道前海（北部・東部・西部前海）の風浪注意報を変更（解除予想3日未明03:00〜06:00）。寒波注意報は第01-23号（10:00）で釜山・大邱・西海5島・済州7地区・慶南・慶北・全北の一部、第01-24号（10:10）で巨文島・草島が解除済み。全南の大雪予備特報は12:00で終了。 16:00 KST更新 — 気象庁第01-29号（16:00、met:202701011600:29）：最後の強風警報だった済州（済州市西部・東部・西帰浦市西部）を強風注意報に変更（解除予想2日21:00〜24:00）し、全国の強風警報は0に。忠南（牙山・礼山・泰安・唐津・瑞山・舒川・保寧(島嶼を除く)・保寧島嶼・洪城東部・西部）の強風注意報を解除。済州道南東側内側遠海の風浪警報を注意報に変更（解除予想3日午前09:00〜12:00）。第01-28号（14:00）は鬱陵島・独島の大雪警報を注意報に変更。大雪予備特報第01-3号（16:00）：忠南（泰安・唐津・瑞山・舒川・保寧・洪城西部）・全北（金堤・群山(玉島面を除く)）今夜18:00〜24:00、2日未明（忠南・忠北・全北・大田・世宗）・2日午前（全北高敞・井邑・扶安、全南光州長城）。 17:00 KST更新 — 気象庁第01-30号（17:00、met:202701011700:30）：17:00付で釜山（東部・中部・西部）、慶南（昌原・統営・泗川・巨済・固城・南海）、全南光州（宝城・光陽・順天・長興・康津・高興北部）の強風注意報を解除。風浪注意報は17:00付で東海南部前海（慶北北部前海）・東海中部前海を変更（解除予想3日21:00〜24:00）、19:00付で済州道南西側内側遠海（解除予想3日午前09:00〜12:00）・南海東部中間遠海（解除予想3日12:00〜15:00）を変更、南海東部前海（慶南西部南海前海・慶南中部南海前海・巨済市東部前海）・南海西部前海は解除。強風注意報は蔚山（02:00から、解除予想2日未明03:00〜06:00）、江原（東海・三陟）、慶北（英徳・浦項・英陽山間・奉化山間・蔚珍平地・山間、慶州）、全北、全南光州（解除地域を除く）、西海5島（白翎島・大青島）、鬱陵島・独島、済州全域（17:00時点。18:00の第01-31号で済州山間・西帰浦市中山間・西帰浦市南部・楸子島・西帰浦市東部を解除、残りは2日21:00〜24:00解除予想）で継続。 18:00 KST更新 — 気象庁第01-31号（18:00、met:202701011800:31）：18:00付で済州山間・楸子島・西帰浦市南部・西帰浦市東部・西帰浦市中山間の強風注意報を解除、忠南（保寧島嶼、18:00。泰安は18:50の第01-33号）に大雪注意報を発表。風浪注意報は18:00付で済州道南東側外側遠海を変更（解除予想3日午後15:00〜18:00）、20:00付で済州道南西側外側遠海（解除予想3日午前09:00〜12:00）・南海東部外側遠海（解除予想3日午後15:00〜18:00）を変更。第01-32号（18:30）は全南光州（霊岩・咸平・木浦・新安(黒山面を除く)・霊光(落月面を除く)・霊光落月面・海南北部・務安北部・南部）の大雪注意報を解除。第01-4号（18:40）の大雪予備特報は全南光州（咸平・霊光(落月面を除く)・務安北部・南部）を2日午前（06:00〜12:00）に追加。強風注意報は済州市西部・東部・西帰浦市西部と済州市北部・済州市中山間（2日夜21:00〜24:00解除予想）、蔚山（2日未明03:00〜06:00解除予想）、江原（東海・三陟）、慶北、全北、全南光州（解除地域を除く）、西海5島（白翎島・大青島）、鬱陵島・独島で継続。大雪注意報は済州山間・済州市中山間・西帰浦市中山間、鬱陵島・独島、忠南（保寧島嶼、泰安は18:50第01-33号）で継続。ソウル・仁川（甕津を除く）・京畿の寒波注意報は継続。 19:30 KST更新 — 気象庁第01-34号（19:30、met:202701011930:34。特報現況の発効は20:00以降）：江原（束草・高城・襄陽の平地・山間、平昌・旌善・洪川・麟蹄・江陵の山間、江陵平地。解除予想2日午後15:00〜18:00）に強風注意報、忠南（舒川、保寧(島嶼を除く)）に大雪注意報を発表。舒川・保寧(島嶼を除く)は大雪予備特報から外れました（泰安は18:50の第01-33号）。大雪予備特報は今夜18:00〜24:00が忠南（唐津・瑞山・洪城西部）・全北（金堤・群山(玉島面を除く)）、2日未明・午前が忠南・忠北・全北・大田・世宗、2日午前に加え全南光州（咸平・霊光(落月面を除く)・務安北部・南部）・全北（高敞・井邑・扶安(位島面を除く)）・全南光州（長城）。強風注意報は済州市西部・東部・西帰浦市西部と済州市北部・済州市中山間（2日夜21:00〜24:00解除予想）、蔚山（2日未明03:00〜06:00解除予想）、江原（東海・三陟と19:30追加地域）、慶北、全北、全南光州（解除地域を除く）、西海5島（白翎島・大青島）、鬱陵島・独島で継続。大雪注意報は済州山間・済州市中山間・西帰浦市中山間、鬱陵島・独島、忠南（泰安・舒川・保寧(島嶼を除く)・保寧島嶼）で継続。ソウル・仁川（甕津を除く）・京畿の寒波注意報は継続。']]],
 'tw': [['氣象廳特報 — 首都圈',
         ['{src_short}, {time} KST',
          '氣象廳 (weather.go.kr)',
          'https://www.weather.go.kr/w/wnuri-fct2021/weather/warning.do',
          '氣象廳特報現況與通報文（weather.go.kr）於{time} KST再確認：第01-16號（06:40）羅州東南部·西北部大雪注意報；第01-15號（06:00）江原（東海·三陟，平地·山區）強風注意報（預計2日午後15:00〜18:00解除）與風浪警報變更；第01-14號（05:30）山清東南部強風注意報、忠南（扶餘·青陽）強風注意報解除；第01-13號（05:10）群山玉島面（除於青島）·咸平·靈光（除落月面）大雪注意報；第01-10號（04:30）忠南（天安）·世宗北部大雪注意報解除；第01-17號（07:00）谷城北部·金堤·群山·淳昌大雪注意報解除·風浪警報變更；第01-20號（08:30）將濟州山區·濟州市中山間強風注意報提升為強風警報（預計1日21:00〜24:00解除）並解除全北（井邑）大雪注意報；第01-21號（09:00）將全南光州（靈岩）列大雪注意報並解除群山玉島面（除於青島）·光州東部·潭陽·和順大雪注意報；第01-8號（03:00）巨文島·草島·莞島麗瑞島強風警報；第01-7號（02:40）慶州西部強風注意報；第01-6號（02:30）永同強風注意報；第01-5號（01:40）濟州市北部強風警報（預計2日21:00〜24:00解除）·鬱陵島·獨島大雪注意報·風浪警報變更；第01-4號（01:20）強風警報變更（麗水01:20）；第01-2號（00:40）群山於青島強風警報；第01-1號（00:00）風浪警報變更·高敞·井邑·扶安與光州西部·東部·潭陽·長城·和順大雪注意報。持續中：第12-363號（12月31日23:00）蔚山強風注意報（02:00生效，預計2日清晨03:00〜06:00解除；釜山已於本日17:00第01-30號解除）；第12-362號（12月31日22:00）西歸浦市中山間（1日夜解除）·濟州市西部·東部·西歸浦市西部（2日夜解除）強風警報；第12-361號（12月31日20:00）西歸浦市南部·楸子島·西歸浦市東部與全南各郡強風注意報（濟州山區·濟州市中山間自08:30起依第01-20號為強風警報）；第12-360號（12月31日18:00）仁川（江華·甕津·仁川永宗·南部·北部）·京畿（安山·始興·金浦·平澤·華城）·西海5島（延坪島·隅島）·忠南（牙山·禮山·泰安·唐津·瑞山·舒川·保寧(除島嶼)·洪城東部·西部）自19:00起強風注意報（忠南預計1日15:00〜18:00解除；仁川·京畿5市·延坪島·隅島·忠北永同·全南光州各郡於第01-26號12:00解除），18:00起白翎島·大青島強風警報（於第01-25號11:00改為強風注意報，預計1日夜解除）·黑山島·紅島強風警報（3日03:00〜06:00），全北各市郡自19:00起強風注意報（1日夜）；第12-355號（12月31日11:00）首爾·仁川（除甕津）·京畿·江原·忠南（天安·鷄龍）·忠北·慶北·世宗北部部分地區自21:00起寒流注意報（無解除預報；釜山·大邱·西海5島·濟州7地區·慶南·慶北·全北部分地區於第01-23號10:00解除），江原（三陟·高城·洪川·楊口）·奉化山區寒流警報；第12-359號（12月31日17:00）濟州山區大雪注意報；大雪預報第01-1號（06:00）忠南（舒川·保寧）今夜18:00〜24:00、全南光州（靈岩·木浦·新安(除黑山面)·珍島·靈光落月面·海南·務安）06:00〜12:00；乾燥注意報為江原東海岸·蔚珍。 最新氣象廳發布：第01-22號（09:30）將全南光州（新安·務安北部·務安南部）列大雪注意報，解除光州西部·長城·長興；第01-23號（10:00）解除西海5島·江原4處平地（束草·高城·襄陽·江陵）·大邱·慶北·釜山·慶南部分·全北（鎮安·長水）·全南光州·濟州7地區的寒流注意報，並變更江原（襄陽山區）寒流注意報；第01-24號（10:10）解除全南光州（羅州東南部）大雪注意報與巨文島·草島寒流注意報。第01-18號（07:30，風浪警報變更）與第01-19號（07:40，大雪注意報）為全南光州通報。 12:00 KST更新 — 氣象廳第01-25號（11:00）：鬱陵島·獨島改為大雪警報、西海5島（白翎島·大青島）·群山於青島發布強風注意報、慶北（英德·浦項·蔚珍山區）發布乾燥注意報、西海中部外側遠海風浪注意報變更。第01-26號（12:00）：解除仁川·京畿（安山·始興·金浦·平澤·華城）·西海5島（延坪島·隅島）·忠北（永同）·全南光州（光州西部·東部·潭陽·長城·和順·羅州東南部·西北部·谷城北部·南部·求禮平地·山區）強風注意報，將木浦·靈光落月面·海南北部列大雪注意報，解除全北（扶安，除位島面）大雪注意報，13:00解除西海中部前海（仁川·京畿北部前海·南部前海）風浪注意報，14:00變更東海南部前海（慶北北部前海）·東海中部前海風浪警報。 13:00 KST更新 — 氣象廳第01-27號（13:00，met:202701011300:27）：濟州山區·西歸浦市中山間（預計1日21:00〜24:00解除）、濟州市北部·濟州市中山間（預計2日21:00〜24:00解除）、全南光州南部海岸（麗水、巨文島·草島、莞島麗瑞島、黑山島·紅島。預計3日清晨03:00〜06:00解除）強風警報改為強風注意報。解除慶北（英州）·慶南（河東南部、山清北部·西南部·東南部、陜川西北部·南部）強風注意報，以及全北（高敞）·全南光州（羅州西北部）大雪注意報。15:00起變更西海南部北側內側遠海·南側內側遠海·南側外側遠海、南西海西部遠海、濟州島前海（北部·東部·西部前海）風浪注意報（預計3日清晨03:00〜06:00解除）。寒流注意報已於第01-23號（10:00）解除釜山·大邱·西海5島·濟州7地區·慶南·慶北·全北部分地區，第01-24號（10:10）解除巨文島·草島。全南大雪預報已於12:00結束。 16:00 KST更新 — 氣象廳第01-29號（16:00，met:202701011600:29）：最後的強風警報濟州（濟州市西部·東部·西歸浦市西部）改為強風注意報（預計2日21:00〜24:00解除），全國強風警報為0。解除忠南（牙山·禮山·泰安·唐津·瑞山·舒川·保寧(除島嶼)·保寧島嶼·洪城東部·西部）強風注意報。濟州島東南側內側遠海風浪警報改為風浪注意報（預計3日上午09:00〜12:00解除）。第01-28號（14:00）將鬱陵島·獨島大雪警報改為大雪注意報。大雪預報第01-3號（16:00）：忠南（泰安·唐津·瑞山·舒川·保寧·洪城西部）·全北（金堤·群山(除玉島面)）今夜18:00〜24:00，以及2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（全北高敞·井邑·扶安、全南光州長城）。 17:00 KST更新 — 氣象廳第01-30號（17:00，met:202701011700:30）：17:00起解除釜山（東部·中部·西部）、慶南（昌原·統營·泗川·巨濟·固城·南海）、全南光州（寶城·光陽·順天·長興·康津·高興北部）強風注意報。風浪注意報於17:00變更東海南部前海（慶北北部前海）·東海中部前海（預計3日21:00〜24:00解除）、19:00變更濟州島南西側內側遠海（預計3日上午09:00〜12:00解除）·南海東部中間遠海（預計3日12:00〜15:00解除），並於19:00解除南海東部前海（慶南西部南海前海·慶南中部南海前海·巨濟市東部前海）·南海西部前海風浪注意報。強風注意報持續於蔚山（02:00起，預計2日清晨03:00〜06:00解除）、江原（東海·三陟）、慶北（英德·浦項·英陽山區·奉化山區·蔚珍平地·山區、慶州）、全北、全南光州（除解除地區）、西海5島（白翎島·大青島）、鬱陵島·獨島、濟州全境（17:00時點。18:00第01-31號解除濟州山區·西歸浦市中山間·西歸浦市南部·楸子島·西歸浦市東部，其餘預計2日21:00〜24:00解除）。 18:00 KST更新 — 氣象廳第01-31號（18:00，met:202701011800:31）：18:00解除濟州山區·楸子島·西歸浦市南部·西歸浦市東部·西歸浦市中山間強風注意報，忠南（保寧島嶼，18:00；泰安於18:50第01-33號）發布大雪注意報。風浪注意報於18:00變更濟州島東南側外側遠海（預計3日午後15:00〜18:00解除），20:00變更濟州島南西側外側遠海（預計3日上午09:00〜12:00解除）·南海東部外側遠海（預計3日午後15:00〜18:00解除）。第01-32號（18:30）解除全南光州（靈岩·咸平·木浦·新安(除黑山面)·靈光(除落月面)·靈光落月面·海南北部·務安北部·南部）大雪注意報。第01-4號（18:40）大雪預報新增全南光州（咸平·靈光(除落月面)·務安北部·南部）2日上午（06:00〜12:00）。強風注意報持續於濟州市西部·東部·西歸浦市西部與濟州市北部·濟州市中山間（預計2日夜21:00〜24:00解除）、蔚山（預計2日清晨03:00〜06:00解除）、江原（東海·三陟）、慶北、全北、全南光州（除解除地區）、西海5島（白翎島·大青島）、鬱陵島·獨島。大雪注意報持續於濟州山區·濟州市中山間·西歸浦市中山間、鬱陵島·獨島、忠南（保寧島嶼，泰安18:50第01-33號）。首爾·仁川（除甕津）·京畿寒流注意報持續。 19:30 KST更新 — 氣象廳第01-34號（19:30，met:202701011930:34；特報現況20:00起生效）：對江原（束草·高城·襄陽平地·山區，平昌·旌善·洪川·麟蹄·江陵山區，江陵平地。預計2日午後15:00〜18:00解除）發布強風注意報、忠南（舒川、保寧(除島嶼)）發布大雪注意報；舒川·保寧(除島嶼)移出大雪預備特報（泰安已於18:50第01-33號移出）。大雪預備特報今夜18:00〜24:00為忠南（唐津·瑞山·洪城西部）·全北（金堤·群山(除玉島面)），2日清晨·上午為忠南·忠北·全北·大田·世宗，2日上午另含全南光州（咸平·靈光(除落月面)·務安北部·南部）·全北（高敞·井邑·扶安(除位島面)）·全南光州（長城）。強風注意報持續於濟州市西部·東部·西歸浦市西部與濟州市北部·濟州市中山間（預計2日夜21:00〜24:00解除）、蔚山（預計2日清晨03:00〜06:00解除）、江原（東海·三陟及19:30新增區域）、慶北、全北、全南光州（除解除地區）、西海5島（白翎島·大青島）、鬱陵島·獨島。大雪注意報持續於濟州山區·濟州市中山間·西歸浦市中山間、鬱陵島·獨島、忠南（泰安·舒川·保寧(除島嶼)·保寧島嶼）。首爾·仁川（除甕津）·京畿寒流注意報持續。']]],
 'cn': [['气象厅特报 — 首都圈',
         ['{src_short}, {time} KST',
          '气象厅 (weather.go.kr)',
          'https://www.weather.go.kr/w/wnuri-fct2021/weather/warning.do',
          '气象厅特报现况与通报文（weather.go.kr）于{time} KST再核对：第01-16号（06:40）罗州东南部·西北部大雪注意报；第01-15号（06:00）江原（东海·三陟，平地·山区）强风注意报（预计2日午后15:00〜18:00解除）与风浪警报变更；第01-14号（05:30）山清东南部强风注意报、忠南（扶余·青阳）强风注意报解除；第01-13号（05:10）群山玉岛面（除於青岛）·咸平·灵光（除落月面）大雪注意报；第01-10号（04:30）忠南（天安）·世宗北部大雪注意报解除；第01-17号（07:00）谷城北部·金堤·群山·淳昌大雪注意报解除·风浪警报变更；第01-20号（08:30）将济州山区·济州市中山间强风注意报提升为强风警报（预计1日21:00〜24:00解除）并解除全北（井邑）大雪注意报；第01-21号（09:00）将全南光州（灵岩）列大雪注意报并解除群山玉岛面（除於青岛）·光州东部·潭阳·和顺大雪注意报；第01-8号（03:00）巨文岛·草岛·莞岛丽瑞岛强风警报；第01-7号（02:40）庆州西部强风注意报；第01-6号（02:30）永同强风注意报；第01-5号（01:40）济州市北部强风警报（预计2日21:00〜24:00解除）·郁陵岛·独岛大雪注意报·风浪警报变更；第01-4号（01:20）强风警报变更（丽水01:20）；第01-2号（00:40）群山於青岛强风警报；第01-1号（00:00）风浪警报变更·高敞·井邑·扶安与光州西部·东部·潭阳·长城·和顺大雪注意报。持续中：第12-363号（12月31日23:00）蔚山强风注意报（02:00生效，预计2日清晨03:00〜06:00解除；釜山已于本日17:00第01-30号解除）；第12-362号（12月31日22:00）西归浦市中山间（1日夜解除）·济州市西部·东部·西归浦市西部（2日夜解除）强风警报；第12-361号（12月31日20:00）西归浦市南部·楸子岛·西归浦市东部与全南各郡强风注意报（济州山区·济州市中山间自08:30起依第01-20号为强风警报）；第12-360号（12月31日18:00）仁川（江华·瓮津·仁川永宗·南部·北部）·京畿（安山·始兴·金浦·平泽·华城）·西海5岛（延坪岛·隅岛）·忠南（牙山·礼山·泰安·唐津·瑞山·舒川·保宁(除岛屿)·洪城东部·西部）自19:00起强风注意报（忠南预计1日15:00〜18:00解除；仁川·京畿5市·延坪岛·隅岛·忠北永同·全南光州各郡于第01-26号12:00解除），18:00起白翎岛·大青岛强风警报（于第01-25号11:00改为强风注意报，预计1日夜解除）·黑山岛·红岛强风警报（3日03:00〜06:00），全北各市郡自19:00起强风注意报（1日夜）；第12-355号（12月31日11:00）首尔·仁川（除瓮津）·京畿·江原·忠南（天安·鸡龙）·忠北·庆北·世宗北部部分地区自21:00起寒潮注意报（无解除预报；釜山·大邱·西海5岛·济州7个地区·庆南·庆北·全北部分地区于第01-23号10:00解除），江原（三陟·高城·洪川·杨口）·奉化山区寒潮警报；第12-359号（12月31日17:00）济州山区大雪注意报；大雪预报第01-1号（06:00）忠南（舒川·保宁）今夜18:00〜24:00、全南光州（灵岩·木浦·新安(除黑山面)·珍岛·灵光落月面·海南·务安）06:00〜12:00；干燥注意报为江原东海岸·蔚珍。 最新气象厅发布：第01-22号（09:30）将全南光州（新安·务安北部·务安南部）列大雪注意报，解除光州西部·长城·长兴；第01-23号（10:00）解除西海5岛·江原4处平地（束草·高城·襄阳·江陵）·大邱·庆北·釜山·庆南部分·全北（镇安·长水）·全南光州·济州7个地区的寒潮注意报，并变更江原（襄阳山区）寒潮注意报；第01-24号（10:10）解除全南光州（罗州东南部）大雪注意报与巨文岛·草岛寒潮注意报。第01-18号（07:30，风浪警报变更）与第01-19号（07:40，大雪注意报）为全南光州通报。 12:00 KST更新 — 气象厅第01-25号（11:00）：郁陵岛·独岛改为大雪警报、西海5岛（白翎岛·大青岛）·群山於青岛发布强风注意报、庆北（英德·浦项·蔚珍山区）发布干燥注意报、西海中部外侧远海风浪注意报变更。第01-26号（12:00）：解除仁川·京畿（安山·始兴·金浦·平泽·华城）·西海5岛（延坪岛·隅岛）·忠北（永同）·全南光州（光州西部·东部·潭阳·长城·和顺·罗州东南部·西北部·谷城北部·南部·求礼平地·山区）强风注意报，将木浦·灵光落月面·海南北部列大雪注意报，解除全北（扶安，除位岛面）大雪注意报，13:00解除西海中部前海（仁川·京畿北部前海·南部前海）风浪注意报，14:00变更东海南部前海（庆北北部前海）·东海中部前海风浪警报。 13:00 KST更新 — 气象厅第01-27号（13:00，met:202701011300:27）：济州山区·西归浦市中山间（预计1日21:00〜24:00解除）、济州市北部·济州市中山间（预计2日21:00〜24:00解除）、全南光州南部海岸（丽水、巨文岛·草岛、莞岛丽瑞岛、黑山岛·红岛。预计3日清晨03:00〜06:00解除）强风警报改为强风注意报。解除庆北（英州）·庆南（河东南部、山清北部·西南部·东南部、陕川西北部·南部）强风注意报，以及全北（高敞）·全南光州（罗州西北部）大雪注意报。15:00起变更西海南部北侧内侧远海·南侧内侧远海·南侧外侧远海、南海西部西部远海、济州岛前海（北部·东部·西部前海）风浪注意报（预计3日清晨03:00〜06:00解除）。寒潮注意报已于第01-23号（10:00）解除釜山·大邱·西海5岛·济州7个地区·庆南·庆北·全北部分地区，第01-24号（10:10）解除巨文岛·草岛。全南大雪预报已于12:00结束。 16:00 KST更新 — 气象厅第01-29号（16:00，met:202701011600:29）：最后的强风警报济州（济州市西部·东部·西归浦市西部）改为强风注意报（预计2日21:00〜24:00解除），全国强风警报为0。解除忠南（牙山·礼山·泰安·唐津·瑞山·舒川·保宁(除岛屿)·保宁岛屿·洪城东部·西部）强风注意报。济州岛东南侧内侧远海风浪警报改为风浪注意报（预计3日上午09:00〜12:00解除）。第01-28号（14:00）将郁陵岛·独岛大雪警报改为大雪注意报。大雪预报第01-3号（16:00）：忠南（泰安·唐津·瑞山·舒川·保宁·洪城西部）·全北（金堤·群山(除玉岛面)）今夜18:00〜24:00，以及2日清晨（忠南·忠北·全北·大田·世宗）·2日上午（全北高敞·井邑·扶安、全南光州长城）。 17:00 KST更新 — 气象厅第01-30号（17:00，met:202701011700:30）：17:00起解除釜山（东部·中部·西部）、庆南（昌原·统营·泗川·巨济·固城·南海）、全南光州（宝城·光阳·顺天·长兴·康津·高兴北部）强风注意报。风浪注意报于17:00变更东海南部前海（庆北北部前海）·东海中部前海（预计3日21:00〜24:00解除）、19:00变更济州岛南西侧内侧远海（预计3日上午09:00〜12:00解除）·南海东部中间远海（预计3日12:00〜15:00解除），并于19:00解除南海东部前海（庆南西部南海前海·庆南中部南海前海·巨济市东部前海）·南海西部前海风浪注意报。强风注意报持续于蔚山（02:00起，预计2日清晨03:00〜06:00解除）、江原（东海·三陟）、庆北（英德·浦项·英阳山区·奉化山区·蔚珍平地·山区、庆州）、全北、全南光州（除解除地区）、西海5岛（白翎岛·大青岛）、郁陵岛·独岛、济州全境（17:00时点。18:00第01-31号解除济州山区·西归浦市中山间·西归浦市南部·楸子岛·西归浦市东部，其余预计2日21:00〜24:00解除）。 18:00 KST更新 — 气象厅第01-31号（18:00，met:202701011800:31）：18:00解除济州山区·楸子岛·西归浦市南部·西归浦市东部·西归浦市中山间强风注意报，忠南（保宁岛屿，18:00；泰安于18:50第01-33号）发布大雪注意报。风浪注意报于18:00变更济州岛东南侧外侧远海（预计3日午后15:00〜18:00解除），20:00变更济州岛南西侧外侧远海（预计3日上午09:00〜12:00解除）·南海东部外侧远海（预计3日午后15:00〜18:00解除）。第01-32号（18:30）解除全南光州（灵岩·咸平·木浦·新安(除黑山面)·灵光(除落月面)·灵光落月面·海南北部·务安北部·南部）大雪注意报。第01-4号（18:40）大雪预报新增全南光州（咸平·灵光(除落月面)·务安北部·南部）2日上午（06:00〜12:00）。强风注意报持续于济州市西部·东部·西归浦市西部与济州市北部·济州市中山间（预计2日夜21:00〜24:00解除）、蔚山（预计2日清晨03:00〜06:00解除）、江原（东海·三陟）、庆北、全北、全南光州（除解除地区）、西海5岛（白翎岛·大青岛）、郁陵岛·独岛。大雪注意报持续于济州山区·济州市中山间·西归浦市中山间、郁陵岛·独岛、忠南（保宁岛屿，泰安18:50第01-33号）。首尔·仁川（除瓮津）·京畿寒潮注意报持续。 19:30 KST更新 — 气象厅第01-34号（19:30，met:202701011930:34；特报现况20:00起生效）：对江原（束草·高城·襄阳平地·山区，平昌·旌善·洪川·麟蹄·江陵山区，江陵平地。预计2日午后15:00〜18:00解除）发布强风注意报、忠南（舒川、保宁(除岛屿)）发布大雪注意报；舒川·保宁(除岛屿)移出大雪预备特报（泰安已于18:50第01-33号移出）。大雪预备特报今夜18:00〜24:00为忠南（唐津·瑞山·洪城西部）·全北（金堤·群山(除玉岛面)），2日清晨·上午为忠南·忠北·全北·大田·世宗，2日上午另含全南光州（咸平·灵光(除落月面)·务安北部·南部）·全北（高敞·井邑·扶安(除位岛面)）·全南光州（长城）。强风注意报持续于济州市西部·东部·西归浦市西部与济州市北部·济州市中山间（预计2日夜21:00〜24:00解除）、蔚山（预计2日清晨03:00〜06:00解除）、江原（东海·三陟及19:30新增区域）、庆北、全北、全南光州（除解除地区）、西海5岛（白翎岛·大青岛）、郁陵岛·独岛。大雪注意报持续于济州山区·济州市中山间·西归浦市中山间、郁陵岛·独岛、忠南（泰安·舒川·保宁(除岛屿)·保宁岛屿）。首尔·仁川（除瓮津）·京畿寒潮注意报持续。']]],
 'es': [['Boletines KMA — área capital',
         ['{src_short}, {time} KST',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/wnuri-fct2021/weather/warning.do',
          'Tabla de avisos y boletines especiales de la KMA (weather.go.kr) releídos a las {time} KST: 01-16 (06:40) aviso de nevadas fuertes Naju este·oeste; 01-15 (06:00) aviso de viento fuerte Gangwon (Donghae·Samcheok, llanura y montaña; levantamiento 2 de enero tarde 15:00–18:00) y cambio de alerta de oleaje; 01-14 (05:30) aviso de viento fuerte Sancheong sureste y aviso de viento fuerte Chungnam (Buyeo·Cheongyang) levantado; 01-13 (05:10) aviso de nevadas fuertes Gunsan Okdo-myeon salvo Eocheongdo y Hampyeong·Yeonggwang salvo Nakwol-myeon; 01-10 (04:30) aviso de nevadas fuertes Chungnam (Cheonan)·Sejong norte levantado; 01-17 (07:00) avisos de nevadas fuertes Gokseong norte, Gimje·Gunsan y Sunchang levantados y cambio de alerta de oleaje; 01-20 (08:30) cambio de alerta de viento fuerte montaña de Jeju·Jeju-si media montaña (aviso subido a alerta; levantamiento 1 de enero noche 21:00–24:00) y aviso de nevadas fuertes Jeongeup levantado; 01-21 (09:00) aviso de nevadas fuertes Yeongam y levantados Gunsan Okdo-myeon, Gwangju este·Damyang·Hwasun; 01-8 (03:00) alerta de viento fuerte Geomundo·Chodo·Wando Yeoseodo; 01-7 (02:40) aviso de viento fuerte Gyeongju oeste; 01-6 (02:30) aviso de viento fuerte Yeongdong; 01-5 (01:40) alerta de viento fuerte Jeju-si norte (levantamiento 2 de enero noche 21:00–24:00), nevadas Ulleungdo·Dokdo, cambio de alerta de oleaje; 01-4 (01:20) cambio de alerta de viento fuerte (Yeosu 01:20); 01-2 (00:40) alerta de viento fuerte Gunsan Eocheongdo; 01-1 (00:00) cambio de alerta de oleaje y nevadas Gochang·Jeongeup·Buan y Gwangju oeste·este·Damyang·Jangseong·Hwasun. Siguen en vigor: 12-363 (23:00 del 31 dic) aviso de viento fuerte Ulsan desde las 02:00 (el de Busan, desde las 01:00, levantado a las 17:00 por el 01-30); 12-362 (22:00 del 31 dic) alertas de viento fuerte Seogwipo media montaña (levantamiento 1 de enero noche) y Jeju-si oeste·este·Seogwipo oeste (levantamiento 2 de enero noche); 12-361 (20:00 del 31 dic) aviso de viento fuerte montaña de Jeju·Jeju-si media montaña·Seogwipo sur·Chuja-do·Seogwipo este y distritos de Jeonnam (montaña de Jeju·Jeju-si media montaña subida a alerta de viento fuerte a las 08:30 por el 01-20); 12-360 (18:00 del 31 dic) aviso de viento fuerte desde las 19:00 para Incheon (Ganghwa·Ongjin·Incheon Yeongjong·sur·norte), Gyeonggi (Ansan·Siheung·Gimpo·Pyeongtaek·Hwaseong), las cinco islas del mar del Oeste (Yeonpyeong·Udo) y Chungnam (Asan·Yesan·Taean·Dangjin·Seosan·Seocheon·Boryeong salvo islas·Hongseong este·oeste) (Chungnam, levantamiento 1 de enero tarde 15:00–18:00; levantado a las 12:00 para Incheon, 5 ciudades de Gyeonggi, Yeonpyeong·Udo, Chungbuk Yeongdong y distritos de Jeonnam·Gwangju por el 01-26), alerta de viento fuerte desde las 18:00 (hasta el 01-25 11:00) para Baengnyeong·Daecheong (ahora aviso de viento fuerte desde las 11:00 por el 01-25), alerta de viento fuerte para Heuksando·Hongdo (levantamiento 3 de enero 03:00–06:00), y un aviso de viento fuerte para distritos de Jeonbuk desde las 19:00 (levantamiento 1 de enero noche); 12-355 (11:00 del 31 dic) aviso de ola de frío desde las 21:00 del 31 de diciembre para Seúl·Incheon (salvo Ongjin)·Gyeonggi y partes de Gangwon·Chungnam (Cheonan·Gyeryong)·Chungbuk·Gyeongbuk y Sejong norte (sin hora de levantamiento; Busan·Daegu·cinco islas del mar del Oeste·siete distritos de Jeju y partes de Gyeongnam·Gyeongbuk·Jeonbuk levantados por el 01-23 10:00) y alerta de ola de frío para las zonas de montaña de Gangwon (Samcheok·Goseong·Hongcheon·Yanggu) y Bonghwa; 12-359 (17:00 del 31 dic) aviso de nevadas fuertes para la montaña de Jeju; aviso preliminar de nieve 01-1 (06:00) para Chungnam (Seocheon·Boryeong) esta noche 18:00–24:00 y para Jeonnam·Gwangju (Yeongam·Mokpo·Sinan salvo Heuksan-myeon·Jindo·Yeonggwang Nakwol-myeon·Haenam·Muan) 06:00–12:00; aviso de sequedad costa este de Gangwon y Uljin. Últimos boletines de la KMA: el 01-22 (09:30) puso a Sinan·Muan norte·Muan sur (Jeonnam·Gwangju) bajo aviso de nevadas fuertes y levantó Gwangju oeste·Jangseong·Jangheung; el 01-23 (10:00) levantó el aviso de ola de frío de las cinco islas del mar del Oeste, cuatro llanuras de Gangwon (Sokcho·Goseong·Yangyang·Gangneung), partes de Daegu·Gyeongbuk·Busan·Gyeongnam, Jinan·Jangsu, Jeonnam·Gwangju y siete distritos de Jeju, y lo cambió para la montaña de Yangyang (Gangwon); el 01-24 (10:10) levantó el aviso de nevadas fuertes de Naju sureste y el de ola de frío de Geomundo·Chodo. El 01-18 (07:30, cambio de alerta de oleaje) y el 01-19 (07:40, aviso de nevadas fuertes) fueron boletines de Jeonnam·Gwangju. Actualización 12:00 KST — KMA 01-25 (11:00): alerta de nevadas fuertes para Ulleungdo·Dokdo (cambiada de aviso); aviso de viento fuerte para las islas del mar del Oeste (Baengnyeong·Daecheong) y Gunsan Eocheongdo; aviso de sequedad para Gyeongbuk (Yeongdeok·Pohang·montaña de Uljin); cambios en el aviso de oleaje del mar exterior central del Oeste. 01-26 (12:00): aviso de viento fuerte levantado para Incheon, Gyeonggi (Ansan·Siheung·Gimpo·Pyeongtaek·Hwaseong), las islas del mar del Oeste (Yeonpyeong·Udo), Chungbuk (Yeongdong) y Jeonnam·Gwangju (Gwangju oeste·este, Damyang, Jangseong, Hwasun, Naju sureste·noroeste, Gokseong norte·sur, Gurye llanura·montaña); aviso de nevadas fuertes emitido para Mokpo·Yeonggwang Nakwol-myeon·Haenam norte y levantado para Buan (salvo Wido-myeon); aviso de oleaje levantado en la costa central del mar del Oeste (Incheon·Gyeonggi costa norte y sur; 13:00); alertas de oleaje cambiadas en la costa sur del mar del Este (Gyeongbuk costa norte)·costa central del mar del Este (14:00). Actualización 13:00 KST — KMA 01-27 (13:00, met:202701011300:27): la alerta de viento fuerte bajó a aviso de viento fuerte para la montaña de Jeju·Seogwipo media montaña (levantamiento 1 de enero noche 21:00–24:00), Jeju-si norte·Jeju-si media montaña (levantamiento 2 de enero noche 21:00–24:00) y la costa sur de Jeonnam·Gwangju (Yeosu, Geomundo·Chodo, Wando Yeoseodo, Heuksando·Hongdo; levantamiento 3 de enero amanecer 03:00–06:00); se levantó el aviso de viento fuerte para Gyeongbuk (Yeongju) y Gyeongnam (Hadong sur, Sancheong norte·suroeste·sureste, Hapcheon noroeste·sur); se levantó el aviso de nevadas fuertes para Jeonbuk (Gochang) y Jeonnam·Gwangju (Naju noroeste); un cambio de aviso de oleaje entra en vigor a las 15:00 para el mar del Oeste sur (interior norte·interior sur·exterior sur), mar del Sur oeste exterior y la costa de Jeju (norte·este·oeste; levantamiento 3 de enero amanecer 03:00–06:00). El aviso de ola de frío se levantó el 01-23 (10:00) para Busan, Daegu, las cinco islas del mar del Oeste, siete distritos de Jeju y partes de Gyeongnam·Gyeongbuk·Jeonbuk, y el 01-24 (10:10) para Geomundo·Chodo. El aviso preliminar de nieve de Jeonnam terminó a las 12:00; un aviso preliminar cubre Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00 y partes de Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong para el 2 de enero madrugada·mañana (preliminar 01-3, 16:00). Actualización 16:00 KST — boletín KMA 01-29 (16:00, met:202701011600:29): la última alerta de viento fuerte, Jeju-si oeste·este y Seogwipo oeste, baja a aviso de viento fuerte (levantamiento 2 de enero noche 21:00–24:00) — no queda ninguna alerta de viento fuerte en Corea; se levanta el aviso de viento fuerte para Chungnam (Asan, Yesan, Taean, Dangjin, Seosan, Seocheon, Boryeong salvo islas, Boryeong islas, Hongseong este·oeste); la alerta de oleaje del mar interior sureste de Jeju baja a aviso (levantamiento 3 de enero mañana 09:00–12:00). El boletín 01-28 (14:00) bajó la alerta de nevadas fuertes de Ulleungdo·Dokdo a aviso. Aviso preliminar de nieve 01-3 (16:00): Chungnam (Taean·Dangjin·Seosan·Seocheon·Boryeong·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00, y para el 2 de enero madrugada·mañana (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong; Jeonbuk Gochang·Jeongeup·Buan, Jeonnam·Gwangju Jangseong). Actualización 17:00 KST — boletín KMA 01-30 (17:00, met:202701011700:30): a las 17:00 se levanta el aviso de viento fuerte para Busan (este·centro·oeste), Gyeongnam (Changwon·Tongyeong·Sacheon·Geoje·Goseong·Namhae) y Jeonnam·Gwangju (Boseong·Gwangyang·Suncheon·Jangheung·Gangjin·Goheung norte); los avisos de oleaje cambian a las 17:00 en la costa sur del mar del Este (costa norte de Gyeongbuk) y la costa central del mar del Este (levantamiento 3 de enero noche 21:00–24:00) y a las 19:00 en el mar interior suroeste de Jeju (levantamiento 3 de enero mañana 09:00–12:00) y el mar exterior este del mar del Sur (levantamiento 3 de enero tarde 12:00–15:00), mientras que a las 19:00 se levantan los avisos de oleaje de la costa sur del mar del Este (costa sur oeste·central de Gyeongnam, este de Geoje) y la costa oeste del mar del Sur. Sigue el aviso de viento fuerte para Ulsan (desde las 02:00; levantamiento 2 de enero amanecer 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk (montañas Yeongdeok·Pohang·Yeongyang·Bonghwa y llanura·montaña de Uljin, Gyeongju), Jeonbuk, los demás distritos de Jeonnam·Gwangju (Goheung sur·Haenam norte·sur·Muan norte·sur·Yeongam·Hampyeong·Mokpo·Sinan salvo Heuksan-myeon·Jindo·Yeonggwang salvo Nakwol-myeon·Yeonggwang Nakwol-myeon·Wando salvo Yeoseodo·Haenam sur·Yeosu·Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo), las islas del mar del Oeste (Baengnyeong·Daecheong), Ulleungdo·Dokdo y el resto de Jeju (todo Jeju a las 17:00 — el boletín de las 18:00 (01-31) levantó el aviso para la montaña de Jeju·Chuja-do·Seogwipo sur·este·media montaña; Jeju-si oeste·este·Seogwipo oeste y Jeju-si norte·media montaña siguen hasta la noche del 2 de enero 21:00–24:00). Actualización 18:00 KST — boletín KMA 01-31 (18:00, met:202701011800:31): se levanta a las 18:00 el aviso de viento fuerte para la montaña de Jeju, Chuja-do y Seogwipo sur·este·media montaña; se emite aviso de nevadas fuertes para Chungnam (islas Boryeong a las 18:00; Taian a las 18:50 por el 01-33); los avisos de oleaje cambian para el mar exterior sureste de Jeju a las 18:00 (levantamiento 3 de enero tarde 15:00–18:00) y para el mar exterior suroeste de Jeju (levantamiento 3 de enero mañana 09:00–12:00) y el mar exterior este del mar del Sur (levantamiento 3 de enero tarde 15:00–18:00) a las 20:00. El boletín de las 18:30 (01-32) levanta el aviso de nevadas fuertes para Jeonnam·Gwangju (Yeongam, Hampyeong, Mokpo, Sinan salvo Heuksan-myeon, Yeonggwang salvo Nakwol-myeon, Yeonggwang Nakwol-myeon, Haenam norte, Muan norte·sur); el aviso preliminar de las 18:40 (01-4) añade Jeonnam·Gwangju (Hampyeong, Yeonggwang salvo Nakwol-myeon, Muan norte·sur) al aviso preliminar de nieve para el 2 de enero mañana (06:00–12:00). El aviso de viento fuerte sigue para Jeju-si oeste·este·Seogwipo oeste y Jeju-si norte·media montaña (levantamiento 2 de enero noche 21:00–24:00), Ulsan (levantamiento 2 de enero amanecer 03:00–06:00), Gangwon (Donghae·Samcheok), Gyeongbuk, Jeonbuk, los demás distritos de Jeonnam·Gwangju, las islas del mar del Oeste (Baengnyeong·Daecheong) y Ulleungdo·Dokdo; el aviso de nevadas fuertes sigue para la montaña de Jeju·Jeju-si media montaña·Seogwipo media montaña, Ulleungdo·Dokdo y Chungnam (islas Boryeong; Taian a las 18:50 por el 01-33); el boletín de las 18:50 (01-33) emite un aviso de nevadas fuertes para Chungnam (Taian) y lo saca del aviso preliminar de nieve; el aviso de ola de frío para Seúl·Incheon (salvo Ongjin)·Gyeonggi sigue. Actualización 19:30 KST — boletín KMA 01-34 (19:30, met:202701011930:34; la tabla de avisos rige desde las 20:00): se emite aviso de viento fuerte para Gangwon (Sokcho·Goseong·Yangyang llanura y montaña, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung montaña y llanura de Gangneung; levantamiento 2 de enero tarde 15:00–18:00) y aviso de nevadas fuertes para Chungnam (Seocheon, Boryeong salvo islas); Seocheon y Boryeong salvo islas salen del aviso preliminar de nieve (Taian salió a las 18:50 por el 01-33). El aviso preliminar de nieve cubre Chungnam (Dangjin·Seosan·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00, Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong para el 2 de enero madrugada·mañana y además Jeonnam·Gwangju (Hampyeong·Yeonggwang salvo Nakwol-myeon·Muan norte·sur), Jeonbuk (Gochang·Jeongeup·Buan salvo Wido-myeon) y Jeonnam·Gwangju (Jangseong) para el 2 de enero mañana. Sigue el aviso de viento fuerte para Jeju-si oeste·este·Seogwipo oeste y Jeju-si norte·Jeju-si media montaña (levantamiento 2 de enero noche 21:00–24:00), Ulsan (levantamiento 2 de enero amanecer 03:00–06:00), Gangwon (Donghae·Samcheok y las zonas nuevas), Gyeongbuk, Jeonbuk, el resto de Jeonnam·Gwangju, las islas del mar del Oeste (Baengnyeong·Daecheong) y Ulleungdo·Dokdo; el aviso de nevadas fuertes sigue para la montaña de Jeju·Jeju-si media montaña·Seogwipo media montaña, Ulleungdo·Dokdo y Chungnam (Taian·Seocheon·Boryeong salvo islas·islas Boryeong); el aviso de ola de frío para Seúl·Incheon (salvo Ongjin)·Gyeonggi sigue.']]]}

for _lang, _rows in METRO_SRC.items():
    PAGES[_lang]['src'] = [list(_r) for _n, _r in _rows] + list(PAGES[_lang]['src'])
    DAY_COPY[_lang]['src'] = _rows + list(DAY_COPY[_lang]['src'])

AIRPORT_LIVE = {'en': ['Airport status — Incheon (ICN), Gimhae (PUS) and Jeju (CJU): Incheon·Gimhae 20:00 KST, Jeju 20:00 KST (METAR 11:00 UTC); Jeju 83 flights cancelled — 79 domestic and 4 international, 16 delayed (KAC board 20:20 KST); AMO airport advisories in effect at Jeju until 21:00 — wind shear (takeoff·landing direction) and strong wind; none at Incheon or Gimhae',
        [['Jeju (CJU) — 20:00 KST',
          "Light snow showers, 3 °C at 20:00 (03/M02), wind 310° 18 kt gust 31 kt (varying 280°–360°), visibility 9,999 m, clouds SCT 2,000 ft·BKN 3,000 ft, QNH 1025 hPa, wind shear runways 07·25 (WS R07 R25; METAR RKPC 011100Z; NOSIG); AMO 20:00 observation: snow, 2.7 °C (feels −1.7 °C), north-west 18 kt, visibility 10 km or more, ceiling 2,000 ft, 0.1 mm precipitation. AMO airport advisories in effect for Jeju (re-read 20:27 KST): 3 — wind shear (takeoff direction) 22:02 on 31 December – 21:00 on 1 January; wind shear (landing direction) 22:02 on 31 December – 21:00 on 1 January; strong wind 21:00 on 31 December – 21:00 on 1 January. Today's flights (Korea Airports Corporation flight board, read 20:20 KST): 83 flights cancelled — 79 domestic (37 departures, 42 arrivals; 40 pre-cancelled — 22 departures, 16 arrivals — and 43 cancelled today — 15 departures, 27 arrivals; codeshares counted once) and 4 international: Spring Airlines (9C) departures 9C8574 to Shanghai/Pudong 07:50 and 9C6172 to Ningbo 08:00, arrival 9C8575 from Shanghai/Pudong 08:45 (all three pre-cancelled), and Eastar Jet ZE886 from Taipei/Taoyuan 06:05 (cancelled today). Delayed on the same board: 16 flights — 14 domestic (5 departures, 9 arrivals) and 2 international (1 departure, 1 arrival). Jeju weather: heavy-snow advisory for Jeju highlands·Jeju City mid-mountain·Seogwipo mid-mountain (KMA 01-9, 12-359); the last strong-wind warning was lowered to a strong-wind advisory at 16:00 (01-29) and the 18:00 report (01-31) lifted the advisory for Jeju highlands·Seogwipo mid-mountain·Seogwipo south·Chuja-do·Seogwipo east — a strong-wind advisory remains for Jeju City west·east·north·mid-mountain and Seogwipo west (lift 2 January night 21:00–24:00)."],
         ['Incheon (ICN) and Gimhae (PUS)',
          'Incheon at 20:00: 080° 3 kt (varying 050°–110°), visibility 9,999 m, FEW 4,500 ft, −7 °C, QNH 1023 hPa (METAR RKSI 011100Z; AMO 20:00: clear, −7.0 °C, feels −10.6 °C, east 3 kt, ceiling 4,500 ft); no AMO airport advisory in effect (the AMO list has none for Incheon). Gimhae at 20:00: 310° 7 kt, CAVOK (10 km or more), −2 °C, QNH 1022 hPa (METAR RKPK 011100Z; AMO 20:00: clear, −2.0 °C, feels −7.5 °C, north-west 7 kt); no airport advisory. No delay or cancellation count for these two is quoted without a live reading two hours old or less — check the official boards: Incheon at airport.kr, Gimhae at airport.co.kr.'],
         ['Seoul, Incheon and Gyeonggi',
          'KMA warning table at {time} KST (report 01-34, issued 19:30, effective 19:30; KMA board from 20:00): no strong-wind warning anywhere in Korea — the 19:30 report (01-34) issued a strong-wind advisory for Gangwon (Sokcho·Goseong·Yangyang plains and mountains, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung mountains and Gangneung plains; lift 2 January afternoon 15:00–18:00) and a heavy-snow advisory for Chungnam (Seocheon, Boryeong except islands); the 18:00 report (01-31) lifted the strong-wind advisory at 18:00 for Jeju highlands, Chuja-do and Seogwipo south·east·mid-mountain, issued a heavy-snow advisory for Chungnam (Boryeong islands at 18:00; Taian at 18:50 by 01-33) and changed wind-wave advisories for the Jeju south-east outer sea (18:00) and the Jeju south-west outer sea·South Sea east outer sea (20:00); the 18:30 report (01-32) lifted the heavy-snow advisory for Jeonnam·Gwangju (Yeongam·Hampyeong·Mokpo·Sinan except Heuksan-myeon·Yeonggwang except Nakwol-myeon·Yeonggwang Nakwol-myeon·Haenam north·Muan north·south); the 16:00 report (01-29) lowered the last strong-wind warning (Jeju City west·east and Seogwipo west; from 22:00 on 31 December; lift 2 January night 21:00–24:00) to a strong-wind advisory and lifted the strong-wind advisory for Chungnam (Asan·Yesan·Taean·Dangjin·Seosan·Seocheon·Boryeong except islands·Boryeong islands·Hongseong east·west). In force: a strong-wind advisory for Ulsan (from 02:00; 12-363), Gangwon (Donghae·Samcheok; 01-15; plus Sokcho·Goseong·Yangyang plains and mountains, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung mountains and Gangneung plains from 19:30 by 01-34), Gyeongbuk (Yeongdeok·Pohang·Yeongyang·Bonghwa mountains and Uljin plains·mountains, Gyeongju), Jeonbuk, Jeonnam·Gwangju, the West Sea islands (Baengnyeong·Daecheong; from 11:00; lift 1 January night), Ulleungdo·Dokdo and Jeju City west·east·north·mid-mountain and Seogwipo west (lift 2 January night 21:00–24:00); a heavy-snow advisory for Ulleungdo·Dokdo (from 14:00, lowered from warning by 01-28), Chungnam (Boryeong islands from 18:00, Taian from 18:50 by 01-33, Seocheon·Boryeong except islands from 19:30 by 01-34), the Jeju highlands (12-359)·Jeju City mid-mountain·Seogwipo mid-mountain (01-9); a snow preliminary from 16:00 (01-3·01-4) for Chungnam (Dangjin·Seosan·Hongseong west) and Jeonbuk (Gimje·Gunsan except Okdo-myeon) tonight 18:00–24:00, for 2 January dawn (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong) and for 2 January morning (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong; Jeonnam·Gwangju Hampyeong·Yeonggwang except Nakwol-myeon·Muan north·south; Jeonbuk Gochang·Jeongeup·Buan except Wido-myeon; Jeonnam·Gwangju Jangseong); a cold-wave advisory for Seoul·Incheon (except Ongjin)·Gyeonggi, parts of Gangwon·Chungnam (Cheonan·Gyeryong)·Chungbuk·Gyeongbuk and Sejong north (12-355; lifted 01-23 for Busan·Daegu·West Sea five islands·seven Jeju districts and parts of Gyeongnam·Gyeongbuk·Jeonbuk); a cold-wave warning for the Gangwon mountains (Samcheok·Goseong·Hongcheon·Yanggu) and Bonghwa mountain; a dry advisory for the Gangwon east coast and Gyeongbuk (Yeongdeok·Pohang·Uljin).']]],
 'ja': ['空港の運航状況 — 仁川（ICN）・金海（PUS）・済州（CJU）：仁川・金海は観測20:00 KST、済州は20:00 KST（METAR 11:00 UTC）、済州は83便が欠航 — 国内79便・国際4便、16便遅延（KACボード20:20 KST）、済州は航空気象庁の空港特報が3件発効中（1日21:00まで：ウィンドシアー離陸・着陸方向、強風）— 仁川・金海は特報なし',
        [['済州（CJU）— 20:00 KST',
          '弱い雪、20:00時点3℃（03/M02）、風310°18kt（瞬間31kt、280°〜360°）、視程9,999m、雲SCT 2,000ft·BKN 3,000ft、QNH 1025hPa、滑走路07・25ウィンドシアー（WS R07 R25、METAR RKPC 011100Z、NOSIG）。航空気象庁20:00観測：雪、2.7℃（体感−1.7℃）、北西18kt、視程10km以上、雲底2,000ft、降水0.1mm。航空気象庁の空港特報が済州に3件発効中（20:27 KST再確認）：ウィンドシアー（離陸方向）12月31日22:02〜1月1日21:00、ウィンドシアー（着陸方向）12月31日22:02〜1月1日21:00、強風12月31日21:00〜1月1日21:00。本日の便（韓国空港公社ボード、20:20 KST読み取り）：83便が欠航 — 国内79便（出発37・到着42。事前欠航40便＝出発22・到着16、本日欠航43便＝出発15・到着27、コードシェア重複除く）と国際4便：春秋航空（9C）出発9C8574上海/浦東07:50・9C6172寧波08:00、到着9C8575上海/浦東08:45（以上3便は事前欠航）、イースター航空ZE886台北/桃園06:05（本日欠航）。同じボードの遅延は16便 — 国内14便（出発5・到着9）、国際2便（出発1・到着1）。済州の天気：済州山間・済州市中山間・西帰浦市中山間大雪注意報（気象庁第01-9号・第12-359号）。16:00の第01-29号で最後の強風警報が強風注意報に変更、18:00の第01-31号で済州山間・西帰浦市中山間・西帰浦市南部・楸子島・西帰浦市東部の強風注意報を解除 — 強風注意報は済州市西部・東部・北部・中山間、西帰浦市西部（2日21:00〜24:00解除予想）。'],
         ['仁川（ICN）・金海（PUS）',
          '仁川20:00：080°3kt（050°〜110°）、視程10km以上（9,999m）、FEW 4,500ft、−7℃、QNH 1023hPa（METAR RKSI 011100Z、航空気象庁20:00：晴れ−7.0℃・体感−10.6℃・東3kt・雲底4,500ft）。航空気象庁の空港特報は発効していません（仁川は特報なし）。金海20:00：310°7kt、CAVOK（視程10km以上）、−2℃、QNH 1022hPa（METAR RKPK 011100Z、航空気象庁20:00：晴れ−2.0℃・体感−7.5℃・北西7kt）、空港特報なし。この2空港の遅延・欠航数は2時間以内の実測なしに書きません。公式ボードはairport.kr（仁川）・airport.co.kr（金海）。'],
         ['ソウル・仁川・京畿',
          '{time} KSTの気象庁特報（第01-34号、19:30発表、19:30以降発効。特報現況は20:00以降）：全国に強風警報はありません — 19:30の第01-34号で江原（束草・高城・襄陽の平地・山間、平昌・旌善・洪川・麟蹄・江陵の山間、江陵平地。解除予想2日午後15:00〜18:00）に強風注意報、忠南（舒川、保寧(島嶼を除く)）に大雪注意報を発表。18:00の第01-31号で済州山間・楸子島・西帰浦市南部・東部・中山間の強風注意報を解除、忠南（保寧島嶼、18:00。泰安は18:50の第01-33号）に大雪注意報を発表、風浪注意報は済州道南東側外側遠海（18:00）・済州道南西側外側遠海・南海東部外側遠海（20:00）を変更。18:30の第01-32号は全南光州（霊岩・咸平・木浦・新安(黒山面を除く)・霊光(落月面を除く)・霊光落月面・海南北部・務安北部・南部）の大雪注意報を解除。継続中：強風注意報は蔚山（02:00から、12-363）、江原（東海・三陟と第01-34号で追加の地域）、慶北（英徳・浦項・英陽山間・奉化山間・蔚珍、慶州）、全北、全南光州、西海5島（白翎島・大青島、11:00から、解除予想1日夜）、鬱陵島・独島、済州市西部・東部・北部・中山間、西帰浦市西部（2日21:00〜24:00解除予想）。大雪注意報は鬱陵島・独島（14:00から、01-28で警報から変更）、忠南（保寧島嶼18:00・泰安18:50・舒川・保寧(島嶼を除く)19:30）、済州山間（12-359）・済州市中山間・西帰浦市中山間（01-9）。大雪予備特報は今夜18:00〜24:00が忠南（唐津・瑞山・洪城西部）・全北（金堤・群山）、2日未明が忠南・忠北・全北・大田・世宗、2日午前が忠南・忠北・全北・大田・世宗と全南光州（咸平・霊光(落月面を除く)・務安北部・南部）・全北（高敞・井邑・扶安）・全南光州（長城）。寒波注意報はソウル・仁川（甕津を除く）・京畿・江原・忠南（天安・鶏龍）・忠北・慶北・世宗北部（12-355。釜山・大邱・西海5島・済州7地区・慶南・慶北・全北の一部は01-23 10:00で解除）、寒波警報は江原山間部（三陟・高城・洪川・楊口）・奉化山間部、乾燥注意報は江原東海岸・慶北（英徳・浦項・蔚珍）。']]],
 'tw': ['機場運航狀況 — 仁川（ICN）、金海（PUS）、濟州（CJU）：仁川·金海觀測20:00 KST、濟州20:00 KST（METAR 11:00 UTC），濟州83班取消 — 國內79班·國際4班、16班延誤（KAC看板20:20 KST），濟州航空氣象廳機場特報3件生效中（至1日21:00：風切起飛·降落方向、強風）— 仁川·金海無特報',
        [['濟州（CJU）— 20:00 KST',
          '弱雪，20:00 3°C（03/M02）、風310°18kt（陣風31kt、280°〜360°）、能見度9,999m、雲SCT 2,000ft·BKN 3,000ft、QNH 1025hPa、跑道07·25風切（WS R07 R25、METAR RKPC 011100Z、NOSIG）。航空氣象廳20:00觀測：雪、2.7°C（體感−1.7°C）、北西18kt、能見度10km以上、雲底2,000ft、降水0.1mm。航空氣象廳機場特報在濟州生效中3件（20:27 KST再確認）：風切（起飛方向）12月31日22:02〜1月1日21:00、風切（降落方向）12月31日22:02〜1月1日21:00、強風12月31日21:00〜1月1日21:00。今日班機（韓國機場公社看板，20:20 KST讀取）：83班取消 — 國內79班（出發37·到達42；預先取消40班＝出發22·到達16，今日取消43班＝出發15·到達27，代碼共享不重複計）與國際4班：春秋航空（9C）出發9C8574上海/浦東07:50·9C6172寧波08:00、到達9C8575上海/浦東08:45（以上3班預先取消），易斯達航空ZE886台北/桃園06:05（今日取消）。同看板延誤16班 — 國內14班（出發5·到達9）、國際2班（出發1·到達1）。濟州天氣：濟州山區·濟州市中山間·西歸浦市中山間大雪注意報（氣象廳第01-9號·第12-359號）。16:00第01-29號將最後的強風警報改為強風注意報，18:00第01-31號解除濟州山區·西歸浦市中山間·西歸浦市南部·楸子島·西歸浦市東部強風注意報 — 強風注意報為濟州市西部·東部·北部·中山間、西歸浦市西部（預計2日21:00〜24:00解除）。'],
         ['仁川（ICN）與金海（PUS）',
          '仁川20:00：080°3kt（050°〜110°）、能見度10km以上（9,999m）、FEW 4,500ft、−7°C、QNH 1023hPa（METAR RKSI 011100Z；航空氣象廳20:00：晴−7.0°C·體感−10.6°C·東3kt·雲底4,500ft），無航空氣象廳機場特報生效（仁川無特報）。金海20:00：310°7kt、CAVOK（能見度10km以上）、−2°C、QNH 1022hPa（METAR RKPK 011100Z；航空氣象廳20:00：晴−2.0°C·體感−7.5°C·北西7kt），無機場特報。這兩座機場的延誤·取消數，沒有2小時內實測就不寫。官方看板airport.kr（仁川）·airport.co.kr（金海）。'],
         ['首爾・仁川・京畿',
          '{time} KST氣象廳特報（第01-34號，19:30發布，19:30後生效；特報現況20:00起）：全國無強風警報 — 19:30第01-34號對江原（束草·高城·襄陽平地·山區，平昌·旌善·洪川·麟蹄·江陵山區，江陵平地；預計2日午後15:00〜18:00解除）發布強風注意報、忠南（舒川、保寧(除島嶼)）發布大雪注意報。18:00第01-31號解除濟州山區·楸子島·西歸浦市南部·東部·中山間強風注意報，忠南（保寧島嶼，18:00；泰安於18:50第01-33號）發布大雪注意報，風浪注意報於濟州島東南側外側遠海（18:00）·濟州島南西側外側遠海·南海東部外側遠海（20:00）變更。18:30第01-32號解除全南光州（靈岩·咸平·木浦·新安(除黑山面)·靈光(除落月面)·靈光落月面·海南北部·務安北部·南部）大雪注意報。持續中：強風注意報為蔚山（02:00起，12-363）、江原（東海·三陟及19:30新增）、慶北（英德·浦項·英陽山區·奉化山區·蔚珍、慶州）、全北、全南光州、西海5島（白翎島·大青島，11:00起，預計1日夜解除）、鬱陵島·獨島、濟州市西部·東部·北部·中山間、西歸浦市西部（預計2日21:00〜24:00解除）。大雪注意報為鬱陵島·獨島（14:00起，01-28由警報改為注意報）、忠南（保寧島嶼18:00·泰安18:50·舒川·保寧(除島嶼)19:30）、濟州山區（12-359）·濟州市中山間·西歸浦市中山間（01-9）。大雪預備特報為今夜18:00〜24:00忠南（唐津·瑞山·洪城西部）·全北（金堤·群山），2日清晨忠南·忠北·全北·大田·世宗，2日上午再加全南光州（咸平·靈光(除落月面)·務安北部·南部）·全北（高敞·井邑·扶安）·全南光州（長城）。寒流注意報為首爾·仁川（除甕津）·京畿·江原·忠南（天安·鷄龍）·忠北·慶北·世宗北部（12-355；釜山·大邱·西海5島·濟州7地區·慶南·慶北·全北部分已於01-23 10:00解除），寒流警報為江原山區（三陟·高城·洪川·楊口）·奉化山區，乾燥注意報為江原東海岸·慶北（英德·浦項·蔚珍）。']]],
 'cn': ['机场运航状况 — 仁川（ICN）、金海（PUS）、济州（CJU）：仁川·金海观测20:00 KST、济州20:00 KST（METAR 11:00 UTC），济州83班取消 — 国内79班·国际4班、16班延误（KAC看板20:20 KST），济州航空气象厅机场特报3件生效中（至1日21:00：风切起飞·降落方向、强风）— 仁川·金海无特报',
        [['济州（CJU）— 20:00 KST',
          '弱雪，20:00 3°C（03/M02）、风310°18kt（阵风31kt、280°〜360°）、能见度9,999m、云SCT 2,000ft·BKN 3,000ft、QNH 1025hPa、跑道07·25风切（WS R07 R25、METAR RKPC 011100Z、NOSIG）。航空气象厅20:00观测：雪、2.7°C（体感−1.7°C）、北西18kt、能见度10km以上、云底2,000ft、降水0.1mm。航空气象厅机场特报在济州生效中3件（20:27 KST再确认）：风切（起飞方向）12月31日22:02〜1月1日21:00、风切（降落方向）12月31日22:02〜1月1日21:00、强风12月31日21:00〜1月1日21:00。今日班机（韩国机场公社看板，20:20 KST读取）：83班取消 — 国内79班（出发37·到达42；预先取消40班＝出发22·到达16，今日取消43班＝出发15·到达27，代码共享不重复计）与国际4班：春秋航空（9C）出发9C8574上海/浦东07:50·9C6172宁波08:00、到达9C8575上海/浦东08:45（以上3班预先取消），易斯达航空ZE886台北/桃园06:05（今日取消）。同看板延误16班 — 国内14班（出发5·到达9）、国际2班（出发1·到达1）。济州天气：济州山区·济州市中山间·西归浦市中山间大雪注意报（气象厅第01-9号·第12-359号）。16:00第01-29号将最后的强风警报改为强风注意报，18:00第01-31号解除济州山区·西归浦市中山间·西归浦市南部·楸子岛·西归浦市东部强风注意报 — 强风注意报为济州市西部·东部·北部·中山间、西归浦市西部（预计2日21:00〜24:00解除）。'],
         ['仁川（ICN）与金海（PUS）',
          '仁川20:00：080°3kt（050°〜110°）、能见度10km以上（9,999m）、FEW 4,500ft、−7°C、QNH 1023hPa（METAR RKSI 011100Z；航空气象厅20:00：晴−7.0°C·体感−10.6°C·东3kt·云底4,500ft），无航空气象厅机场特报生效（仁川无特报）。金海20:00：310°7kt、CAVOK（能见度10km以上）、−2°C、QNH 1022hPa（METAR RKPK 011100Z；航空气象厅20:00：晴−2.0°C·体感−7.5°C·北西7kt），无机场特报。这两座机场的延误·取消数，没有2小时内实测就不写。官方看板airport.kr（仁川）·airport.co.kr（金海）。'],
         ['首尔・仁川・京畿',
          '{time} KST气象厅特报（第01-34号，19:30发布，19:30后生效；特报现况20:00起）：全国无强风警报 — 19:30第01-34号对江原（束草·高城·襄阳平地·山区，平昌·旌善·洪川·麟蹄·江陵山区，江陵平地；预计2日午后15:00〜18:00解除）发布强风注意报、忠南（舒川、保宁(除岛屿)）发布大雪注意报。18:00第01-31号解除济州山区·楸子岛·西归浦市南部·东部·中山间强风注意报，忠南（保宁岛屿，18:00；泰安于18:50第01-33号）发布大雪注意报，风浪注意报于济州岛东南侧外侧远海（18:00）·济州岛南西侧外侧远海·南海东部外侧远海（20:00）变更。18:30第01-32号解除全南光州（灵岩·咸平·木浦·新安(除黑山面)·灵光(除落月面)·灵光落月面·海南北部·务安北部·南部）大雪注意报。持续中：强风注意报为蔚山（02:00起，12-363）、江原（东海·三陟及19:30新增）、庆北（英德·浦项·英阳山区·奉化山区·蔚珍、庆州）、全北、全南光州、西海5岛（白翎岛·大青岛，11:00起，预计1日夜解除）、郁陵岛·独岛、济州市西部·东部·北部·中山间、西归浦市西部（预计2日21:00〜24:00解除）。大雪注意报为郁陵岛·独岛（14:00起，01-28由警报改为注意报）、忠南（保宁岛屿18:00·泰安18:50·舒川·保宁(除岛屿)19:30）、济州山区（12-359）·济州市中山间·西归浦市中山间（01-9）。大雪预备特报为今夜18:00〜24:00忠南（唐津·瑞山·洪城西部）·全北（金堤·群山），2日清晨忠南·忠北·全北·大田·世宗，2日上午再加全南光州（咸平·灵光(除落月面)·务安北部·南部）·全北（高敞·井邑·扶安）·全南光州（长城）。寒潮注意报为首尔·仁川（除瓮津）·京畿·江原·忠南（天安·鸡龙）·忠北·庆北·世宗北部（12-355；釜山·大邱·西海5岛·济州7地区·庆南·庆北·全北部分已于01-23 10:00解除），寒潮警报为江原山区（三陟·高城·洪川·杨口）·奉化山区，干燥注意报为江原东海岸·庆北（英德·浦项·蔚珍）。']]],
 'es': ['Estado de los aeropuertos — Incheon (ICN), Gimhae (PUS) y Jeju (CJU): Incheon·Gimhae observaciones 20:00 KST, Jeju 20:00 KST (METAR 11:00 UTC); Jeju 83 vuelos cancelados — 79 nacionales y 4 internacionales, 16 con retraso (panel de KAC 20:20 KST); avisos aeronáuticos de la AMO en vigor en Jeju hasta las 21:00 — cizalladura (dirección de despegue·aterrizaje) y viento fuerte; ninguno en Incheon ni Gimhae',
        [['Jeju (CJU) — 20:00 KST',
          'Nieve débil, 3 °C a las 20:00 (03/M02), viento 310° 18 kt racha 31 kt (280°–360°), visibilidad 9.999 m, nubes SCT 2.000 ft·BKN 3.000 ft, QNH 1025 hPa, cizalladura pistas 07·25 (WS R07 R25; METAR RKPC 011100Z; NOSIG). Observación de la AMO a las 20:00: nieve, 2,7 °C (sensación −1,7 °C), noroeste 18 kt, visibilidad 10 km o más, techo 2.000 ft, precipitación 0,1 mm. Avisos aeronáuticos de la AMO en vigor para Jeju (releído 20:27 KST): 3 — cizalladura (dirección de despegue) 22:02 del 31 de diciembre – 21:00 del 1 de enero; cizalladura (dirección de aterrizaje) 22:02 del 31 de diciembre – 21:00 del 1 de enero; viento fuerte 21:00 del 31 de diciembre – 21:00 del 1 de enero. Vuelos de hoy (panel de Korea Airports Corporation, leído 20:20 KST): 83 vuelos cancelados — 79 nacionales (37 salidas, 42 llegadas; 40 precancelados — 22 salidas, 16 llegadas — y 43 cancelados hoy — 15 salidas, 27 llegadas; códigos compartidos contados una vez) y 4 internacionales: Spring Airlines (9C) salidas 9C8574 Shanghái/Pudong 07:50 y 9C6172 Ningbo 08:00, llegada 9C8575 Shanghái/Pudong 08:45 (las tres precanceladas), y Eastar Jet ZE886 desde Taipéi/Taoyuan 06:05 (cancelado hoy). Retrasados en el mismo panel: 16 vuelos — 14 nacionales (5 salidas, 9 llegadas) y 2 internacionales (1 salida, 1 llegada). Tiempo en Jeju: aviso de nevadas fuertes para la montaña de Jeju·Jeju-si media montaña·Seogwipo media montaña (KMA 01-9, 12-359); el boletín de las 16:00 (01-29) bajó la última alerta de viento fuerte a aviso y el de las 18:00 (01-31) levantó el aviso para la montaña de Jeju·Seogwipo media montaña·Seogwipo sur·Chuja-do·Seogwipo este — el aviso de viento fuerte sigue para Jeju-si oeste·este·norte·media montaña y Seogwipo oeste (levantamiento 2 de enero noche 21:00–24:00).'],
         ['Incheon (ICN) y Gimhae (PUS)',
          'Incheon a las 20:00: 080° 3 kt (050°–110°), visibilidad 10.000 m o más (9.999 m), FEW 4.500 ft, −7 °C, QNH 1023 hPa (METAR RKSI 011100Z; AMO 20:00: despejado, −7,0 °C, sensación −10,6 °C, este 3 kt, techo 4.500 ft); no hay aviso aeronáutico de la AMO en vigor (ninguno para Incheon). Gimhae a las 20:00: 310° 7 kt, CAVOK (10 km o más), −2 °C, QNH 1022 hPa (METAR RKPK 011100Z; AMO 20:00: despejado, −2,0 °C, sensación −7,5 °C, noroeste 7 kt); sin aviso aeronáutico. No se cita cifra de retrasos o cancelaciones para estos dos sin una lectura en vivo de dos horas o menos: paneles oficiales en airport.kr (Incheon) y airport.co.kr (Gimhae).'],
         ['Seúl, Incheon y Gyeonggi',
          'Tabla de avisos de la KMA a las {time} KST (boletín 01-34, emitido a las 19:30, en vigor a las 19:30; tabla de avisos desde las 20:00): no queda ninguna alerta de viento fuerte en Corea — el boletín de las 19:30 (01-34) emite un aviso de viento fuerte para Gangwon (Sokcho·Goseong·Yangyang llanura y montaña, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung montaña y llanura de Gangneung; levantamiento 2 de enero tarde 15:00–18:00) y un aviso de nevadas fuertes para Chungnam (Seocheon, Boryeong salvo islas); el boletín de las 18:00 (01-31) levanta a las 18:00 el aviso de viento fuerte para la montaña de Jeju, Chuja-do y Seogwipo sur·este·media montaña, emite un aviso de nevadas fuertes para Chungnam (islas Boryeong a las 18:00; Taian a las 18:50 por el 01-33) y cambia los avisos de oleaje para el mar exterior sureste de Jeju (18:00) y el mar exterior suroeste de Jeju·mar exterior este del mar del Sur (20:00); el boletín de las 18:30 (01-32) levanta el aviso de nevadas fuertes para Jeonnam·Gwangju (Yeongam·Hampyeong·Mokpo·Sinan salvo Heuksan-myeon·Yeonggwang salvo Nakwol-myeon·Yeonggwang Nakwol-myeon·Haenam norte·Muan norte·sur); el boletín de las 16:00 (01-29) bajó la última alerta de viento fuerte (Jeju-si oeste·este y Seogwipo oeste; desde las 22:00 del 31 de diciembre; levantamiento 2 de enero noche 21:00–24:00) a aviso de viento fuerte y levantó el aviso de viento fuerte para Chungnam (Asan·Yesan·Taean·Dangjin·Seosan·Seocheon·Boryeong salvo islas·Boryeong islas·Hongseong este·oeste). En vigor: un aviso de viento fuerte para Ulsan (desde las 02:00; 12-363), Gangwon (Donghae·Samcheok; 01-15; más Sokcho·Goseong·Yangyang llanura y montaña, Pyeongchang·Jeongseon·Hongcheon·Inje·Gangneung montaña y llanura de Gangneung desde las 19:30 por el 01-34), Gyeongbuk (montañas Yeongdeok·Pohang·Yeongyang·Bonghwa y llanura·montaña de Uljin, Gyeongju), Jeonbuk, Jeonnam·Gwangju, las islas del mar del Oeste (Baengnyeong·Daecheong; desde las 11:00; levantamiento 1 de enero noche), Ulleungdo·Dokdo y Jeju-si oeste·este·norte·media montaña y Seogwipo oeste (levantamiento 2 de enero noche 21:00–24:00); un aviso de nevadas fuertes para Ulleungdo·Dokdo (desde las 14:00, bajado de alerta por el 01-28), Chungnam (islas Boryeong desde las 18:00, Taian desde las 18:50 por el 01-33, Seocheon·Boryeong salvo islas desde las 19:30 por el 01-34), la montaña de Jeju (12-359)·Jeju-si media montaña·Seogwipo media montaña (01-9); un aviso preliminar de nieve desde las 16:00 (01-3·01-4) para Chungnam (Dangjin·Seosan·Hongseong oeste) y Jeonbuk (Gimje·Gunsan salvo Okdo-myeon) esta noche 18:00–24:00, para el 2 de enero madrugada (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong) y para el 2 de enero mañana (Chungnam·Chungbuk·Jeonbuk·Daejeon·Sejong; Jeonnam·Gwangju Hampyeong·Yeonggwang salvo Nakwol-myeon·Muan norte·sur; Jeonbuk Gochang·Jeongeup·Buan salvo Wido-myeon; Jeonnam·Gwangju Jangseong); un aviso de ola de frío para Seúl·Incheon (salvo Ongjin)·Gyeonggi, partes de Gangwon·Chungnam (Cheonan·Gyeryong)·Chungbuk·Gyeongbuk y Sejong norte (12-355; levantado el 01-23 para Busan·Daegu·cinco islas del mar del Oeste·siete distritos de Jeju y partes de Gyeongnam·Gyeongbuk·Jeonbuk); una alerta de ola de frío para las montañas de Gangwon (Samcheok·Goseong·Hongcheon·Yanggu) y la montaña de Bonghwa; un aviso de sequedad para la costa este de Gangwon y Gyeongbuk (Yeongdeok·Pohang·Uljin).']]]}

for _lang, _pair in AIRPORT_LIVE.items():
    PAGES[_lang]['airport_h'], PAGES[_lang]['airport_rows'] = _pair

AIRPORT_SRC = {'en': [['Airport weather — Jeju',
         ['20:00 KST',
          'KMA Aviation Meteorological Office — METAR (amo.go.kr)',
          'https://global.amo.go.kr/control/metar-metreport.do',
          'Jeju Airport observation 20:00 KST (METAR RKPC 011100Z; NOSIG) — light snow showers, 3 °C (03/M02), wind 310° 18 kt gust 31 kt (varying 280°–360°), visibility 9,999 m, clouds SCT 2,000 ft·BKN 3,000 ft, QNH 1025 hPa, wind shear runways 07·25 (WS R07 R25); AMO 20:00 observation: snow, 2.7 °C (feels −1.7 °C), north-west 18 kt, visibility 10 km or more, ceiling 2,000 ft, precipitation 0.1 mm (re-read 20:27 KST). AMO airport advisories in effect for Jeju: 3 — wind shear (takeoff direction) 22:02 on 31 December – 21:00 on 1 January; wind shear (landing direction) 22:02 on 31 December – 21:00 on 1 January; strong wind 21:00 on 31 December – 21:00 on 1 January. Incheon at 20:00 KST (METAR RKSI 011100Z; AMO 20:00: clear, −7.0 °C, feels −10.6 °C, east 3 kt, ceiling 4,500 ft): 080° 3 kt (050°–110°), 9,999 m, FEW 4,500 ft, −7 °C, QNH 1023 hPa; no AMO airport advisory in effect. Gimhae at 20:00 KST (METAR RKPK 011100Z; CAVOK; AMO 20:00: clear, −2.0 °C, feels −7.5 °C, north-west 7 kt): 310° 7 kt, −2 °C, QNH 1022 hPa; no airport advisory.']],
        ['KAC Jeju operations — 1 Jan',
         ['{src_short}, 20:20 KST',
          'Korea Airports Corporation — Jeju Airport (airport.co.kr/jeju)',
          'https://www.airport.co.kr/jeju/',
          'Jeju Airport operations for 1 January 2027 (Korea Airports Corporation flight board, read 20:20 KST; codeshare master counted once): 83 flights cancelled — 79 domestic (37 departures, 42 arrivals; 40 pre-cancelled — 22 departures, 16 arrivals — and 43 cancelled today — 15 departures, 27 arrivals) and 4 international: Spring Airlines (9C) departures 9C8574 to Shanghai/Pudong 07:50 and 9C6172 to Ningbo 08:00, arrival 9C8575 from Shanghai/Pudong 08:45 (all three pre-cancelled), plus Eastar Jet ZE886 from Taipei/Taoyuan 06:05 (cancelled today). Delayed on the same board: 16 flights — 14 domestic (5 departures: TW836 Cheongju 19:05, RS6502 Gimpo 20:40, 7C140 Gimpo 21:00, TW730 Gimpo 21:05, ZE278 Gimpo 21:10; 9 arrivals: LJ7489 Cheongju 19:05, KE1185 Gimpo 20:05, KE1193 Gimpo 20:15, 7C227 Cheongju 20:25, KE1563 Gimhae 20:25, KE1727 Cheongju 21:00, 7C141 Gimpo 21:40, KE1217 Gimpo 21:50, KE1223 Gimpo 21:55) and 2 international (1 departure: TW165 Singapore 19:45; 1 arrival: 9C862W Hangzhou 12:30).']],
        ['Airport boards — Incheon·Gimhae',
         ['{src_short}',
          'Incheon (airport.kr) · Gimhae (airport.co.kr)',
          'https://www.airport.kr/',
          'official live departure and arrival boards — no delay or cancellation count is quoted without a '
          'reading two hours old or less.']]],
 'ja': [['空港気象 — 済州',
         ['20:00 KST',
          '気象庁 航空気象 — METAR (amo.go.kr)',
          'https://global.amo.go.kr/control/metar-metreport.do',
          '済州空港20:00 KST観測（METAR RKPC 011100Z、NOSIG）— 弱い雪、3℃（03/M02）、風310°18kt（瞬間31kt、280°〜360°）、視程9,999m、雲SCT 2,000ft·BKN 3,000ft、QNH 1025hPa、滑走路07・25ウィンドシアー（WS R07 R25）。航空気象庁20:00観測：雪、2.7℃（体感−1.7℃）、北西18kt、視程10km以上、雲底2,000ft、降水0.1mm（20:27 KST再確認）。航空気象庁の空港特報が済州に3件発効中：ウィンドシアー（離陸方向）12月31日22:02〜1月1日21:00、ウィンドシアー（着陸方向）12月31日22:02〜1月1日21:00、強風12月31日21:00〜1月1日21:00。仁川20:00 KST（METAR RKSI 011100Z、航空気象庁20:00：晴れ−7.0℃・体感−10.6℃・東3kt・雲底4,500ft）：080°3kt、視程9,999m、FEW 4,500ft、−7℃、QNH 1023hPa、空港特報なし。金海20:00 KST（METAR RKPK 011100Z、CAVOK、航空気象庁20:00：晴れ−2.0℃・体感−7.5℃・北西7kt）：310°7kt、−2℃、QNH 1022hPa、空港特報なし。']],
        ['済州空港 運航情報 — 1月1日',
         ['{src_short}, 20:20 KST',
          '韓国空港公社 — 済州空港 (airport.co.kr/jeju)',
          'https://www.airport.co.kr/jeju/',
          '済州空港2027年1月1日の運航（韓国空港公社の運航ボード、20:20 KST確認・コードシェアはマスター便1回集計）：83便が欠航 — 国内79便（出発37・到着42。事前欠航40便＝出発22・到着16、本日欠航43便＝出発15・到着27）と国際4便：春秋航空（9C）出発9C8574上海/浦東07:50・9C6172 寧波08:00、到着9C8575 上海/浦東08:45（以上3便は事前欠航）、イースター航空ZE886 台北/桃園06:05（本日欠航）。同じボードの遅延は16便 — 国内14便（出発5便：TW836 清州19:05・RS6502 金浦20:40・7C140 金浦21:00・TW730 金浦21:05・ZE278 金浦21:10、到着9便：LJ7489 清州19:05・KE1185 金浦20:05・KE1193 金浦20:15・7C227 清州20:25・KE1563 金海20:25・KE1727 清州21:00・7C141 金浦21:40・KE1217 金浦21:50・KE1223 金浦21:55）と国際2便（出発1便：TW165 シンガポール19:45、到着1便：9C862W 杭州12:30）。']],
        ['空港ボード — 仁川・金海',
         ['{src_short}',
          '仁川 (airport.kr) · 金海 (airport.co.kr)',
          'https://www.airport.kr/',
          '公式の出発・到着ボード — 2時間以内の最新値がない限り遅延・欠航便数は記しません。']]],
 'tw': [['機場氣象 — 濟州',
         ['20:00 KST',
          '氣象廳 航空氣象 — METAR (amo.go.kr)',
          'https://global.amo.go.kr/control/metar-metreport.do',
          '濟州機場20:00 KST觀測（METAR RKPC 011100Z，NOSIG）— 弱雪、3°C（03/M02）、風310°18kt（陣風31kt、280°〜360°）、能見度9,999m、雲SCT 2,000ft·BKN 3,000ft、QNH 1025hPa、跑道07·25風切（WS R07 R25）。航空氣象廳20:00觀測：雪、2.7°C（體感−1.7°C）、北西18kt、能見度10km以上、雲底2,000ft、降水0.1mm（20:27 KST再確認）。航空氣象廳機場特報在濟州生效中3件：風切（起飛方向）12月31日22:02〜1月1日21:00、風切（降落方向）12月31日22:02〜1月1日21:00、強風12月31日21:00〜1月1日21:00。仁川20:00 KST（METAR RKSI 011100Z；航空氣象廳20:00：晴−7.0°C·體感−10.6°C·東3kt·雲底4,500ft）：080°3kt、能見度9,999m、FEW 4,500ft、−7°C、QNH 1023hPa，無機場特報。金海20:00 KST（METAR RKPK 011100Z，CAVOK；航空氣象廳20:00：晴−2.0°C·體感−7.5°C·北西7kt）：310°7kt、−2°C、QNH 1022hPa，無機場特報。']],
        ['濟州機場 運航資訊 — 1月1日',
         ['{src_short}, 20:20 KST',
          '韓國機場公社 — 濟州機場 (airport.co.kr/jeju)',
          'https://www.airport.co.kr/jeju/',
          '濟州機場2027年1月1日運航（韓國機場公社運航看板，20:20 KST讀取·代碼共享以主班機計1次）：83班取消 — 國內79班（出發37·到達42；預先取消40班＝出發22·到達16，今日取消43班＝出發15·到達27）與國際4班：春秋航空（9C）出發9C8574上海/浦東07:50·9C6172 寧波08:00，到達9C8575 上海/浦東08:45（以上3班預先取消），易斯達航空ZE886 台北/桃園06:05（今日取消）。同看板延誤16班 — 國內14班（出發5班：TW836 清州19:05·RS6502 金浦20:40·7C140 金浦21:00·TW730 金浦21:05·ZE278 金浦21:10；到達9班：LJ7489 清州19:05·KE1185 金浦20:05·KE1193 金浦20:15·7C227 清州20:25·KE1563 金海20:25·KE1727 清州21:00·7C141 金浦21:40·KE1217 金浦21:50·KE1223 金浦21:55）與國際2班（出發1班：TW165 新加坡19:45；到達1班：9C862W 杭州12:30）。']],
        ['機場看板 — 仁川・金海',
         ['{src_short}',
          '仁川 (airport.kr) · 金海 (airport.co.kr)',
          'https://www.airport.kr/',
          '官方即時出發・抵達看板 — 無兩小時內最新實測則不列延誤・取消班次。']]],
 'cn': [['机场气象 — 济州',
         ['20:00 KST',
          '气象厅 航空气象 — METAR (amo.go.kr)',
          'https://global.amo.go.kr/control/metar-metreport.do',
          '济州机场20:00 KST观测（METAR RKPC 011100Z，NOSIG）— 弱雪、3°C（03/M02）、风310°18kt（阵风31kt、280°〜360°）、能见度9,999m、云SCT 2,000ft·BKN 3,000ft、QNH 1025hPa、跑道07·25风切（WS R07 R25）。航空气象厅20:00观测：雪、2.7°C（体感−1.7°C）、北西18kt、能见度10km以上、云底2,000ft、降水0.1mm（20:27 KST再确认）。航空气象厅机场特报在济州生效中3件：风切（起飞方向）12月31日22:02〜1月1日21:00、风切（降落方向）12月31日22:02〜1月1日21:00、强风12月31日21:00〜1月1日21:00。仁川20:00 KST（METAR RKSI 011100Z；航空气象厅20:00：晴−7.0°C·体感−10.6°C·东3kt·云底4,500ft）：080°3kt、能见度9,999m、FEW 4,500ft、−7°C、QNH 1023hPa，无机场特报。金海20:00 KST（METAR RKPK 011100Z，CAVOK；航空气象厅20:00：晴−2.0°C·体感−7.5°C·北西7kt）：310°7kt、−2°C、QNH 1022hPa，无机场特报。']],
        ['济州机场 运航资讯 — 1月1日',
         ['{src_short}, 20:20 KST',
          '韩国机场公社 — 济州机场 (airport.co.kr/jeju)',
          'https://www.airport.co.kr/jeju/',
          '济州机场2027年1月1日运航（韩国机场公社运航看板，20:20 KST读取·代码共享以主班机计1次）：83班取消 — 国内79班（出发37·到达42；预先取消40班＝出发22·到达16，今日取消43班＝出发15·到达27）与国际4班：春秋航空（9C）出发9C8574上海/浦东07:50·9C6172 宁波08:00，到达9C8575 上海/浦东08:45（以上3班预先取消），易斯达航空ZE886 台北/桃园06:05（今日取消）。同看板延误16班 — 国内14班（出发5班：TW836 清州19:05·RS6502 金浦20:40·7C140 金浦21:00·TW730 金浦21:05·ZE278 金浦21:10；到达9班：LJ7489 清州19:05·KE1185 金浦20:05·KE1193 金浦20:15·7C227 清州20:25·KE1563 金海20:25·KE1727 清州21:00·7C141 金浦21:40·KE1217 金浦21:50·KE1223 金浦21:55）与国际2班（出发1班：TW165 新加坡19:45；到达1班：9C862W 杭州12:30）。']],
        ['机场看板 — 仁川・金海',
         ['{src_short}',
          '仁川 (airport.kr) · 金海 (airport.co.kr)',
          'https://www.airport.kr/',
          '官方即时出发・抵达看板 — 无两小时内最新实测则不列延误・取消班次。']]],
 'es': [['Meteorología aeronáutica — Jeju',
         ['20:00 KST',
          'Oficina Meteorológica Aeronáutica de la KMA — METAR (amo.go.kr)',
          'https://global.amo.go.kr/control/metar-metreport.do',
          'observación del aeropuerto de Jeju a las 20:00 KST (METAR RKPC 011100Z; NOSIG) — nieve débil, 3 °C (03/M02), viento 310° 18 kt racha 31 kt (280°–360°), visibilidad 9.999 m, nubes SCT 2.000 ft·BKN 3.000 ft, QNH 1025 hPa, cizalladura pistas 07·25 (WS R07 R25); observación de la AMO a las 20:00: nieve, 2,7 °C (sensación −1,7 °C), noroeste 18 kt, visibilidad 10 km o más, techo 2.000 ft, precipitación 0,1 mm (releído 20:27 KST). Avisos aeronáuticos de la AMO en vigor para Jeju: 3 — cizalladura (dirección de despegue) 22:02 del 31 de diciembre – 21:00 del 1 de enero; cizalladura (dirección de aterrizaje) 22:02 del 31 de diciembre – 21:00 del 1 de enero; viento fuerte 21:00 del 31 de diciembre – 21:00 del 1 de enero. Incheon a las 20:00 KST (METAR RKSI 011100Z; AMO 20:00: despejado, −7,0 °C, sensación −10,6 °C, este 3 kt, techo 4.500 ft): 080° 3 kt (050°–110°), 9.999 m, FEW 4.500 ft, −7 °C, QNH 1023 hPa; sin aviso aeronáutico de la AMO en vigor. Gimhae a las 20:00 KST (METAR RKPK 011100Z; CAVOK; AMO 20:00: despejado, −2,0 °C, sensación −7,5 °C, noroeste 7 kt): 310° 7 kt, −2 °C, QNH 1022 hPa; sin aviso aeronáutico.']],
        ['Operaciones de Jeju — 1 ene',
         ['{src_short}, 20:20 KST',
          'Korea Airports Corporation — Aeropuerto de Jeju (airport.co.kr/jeju)',
          'https://www.airport.co.kr/jeju/',
          'operaciones del aeropuerto de Jeju del 1 de enero de 2027 (panel de Korea Airports Corporation, leído a las 20:20 KST; códigos compartidos contados una vez por el vuelo maestro): 83 vuelos cancelados — 79 nacionales (37 salidas, 42 llegadas; 40 precancelados — 22 salidas, 16 llegadas — y 43 cancelados hoy — 15 salidas, 27 llegadas) y 4 internacionales: Spring Airlines (9C) salidas 9C8574 a Shanghái/Pudong 07:50 y 9C6172 a Ningbo 08:00, llegada 9C8575 de Shanghái/Pudong 08:45 (las tres precanceladas), más Eastar Jet ZE886 desde Taipéi/Taoyuan 06:05 (cancelado hoy). Retrasados en el mismo panel: 16 vuelos — 14 nacionales (5 salidas: TW836 Cheongju 19:05, RS6502 Gimpo 20:40, 7C140 Gimpo 21:00, TW730 Gimpo 21:05, ZE278 Gimpo 21:10; 9 llegadas: LJ7489 Cheongju 19:05, KE1185 Gimpo 20:05, KE1193 Gimpo 20:15, 7C227 Cheongju 20:25, KE1563 Gimhae 20:25, KE1727 Cheongju 21:00, 7C141 Gimpo 21:40, KE1217 Gimpo 21:50, KE1223 Gimpo 21:55) y 2 internacionales (1 salida: TW165 Singapur 19:45; 1 llegada: 9C862W Hangzhou 12:30).']],
        ['Paneles de aeropuerto — Incheon·Gimhae',
         ['{src_short}',
          'Incheon (airport.kr) · Gimhae (airport.co.kr)',
          'https://www.airport.kr/',
          'paneles oficiales en vivo de salidas y llegadas — sin recuento de retrasos o cancelaciones sin '
          'una lectura de dos horas o menos.']]]}

for _lang, _rows in AIRPORT_SRC.items():
    PAGES[_lang]['src'] = [list(_r) for _n, _r in _rows] + list(PAGES[_lang]['src'])
    DAY_COPY[_lang]['src'] = _rows + list(DAY_COPY[_lang]['src'])

# ---------------------------------------------------------------- 2026-12-30 06:05
# Seongsan Ilchul Festival (34th; 31 Dec - 1 Jan, Seongsan Ilchulbong, Seogwipo, Jeju):
# the festival's official notice (sunrisefestival.kr, posted 29 Dec 20:23 KST, modified
# 21:25) changes the programme for the weather: New Year fireworks 1 Jan 00:00 ->
# 31 Dec 18:00 (eve); 1 Jan 08:00 hope tteokguk sharing cancelled; 1 Jan 06:10 sunrise
# hike may be cancelled in strong winds (10 m/s+ restricts outdoor programmes, 16 m/s+
# postpones or cancels). 31 Dec adjusted: gilteugi 11:00, performances 16:00-21:00,
# opening 18:00, eve fireworks 18:00. Re-read 30 Dec 06:10 KST.
# Incheon Airport departure congestion forecast (airport.kr, read 30 Dec 06:10 KST,
# updated daily 17:00): T1 30 Dec 64,138 (08-09h 5,574 RED; 07-08h 4,692 BLUE; 09-10h
# 4,785 YELLOW; 10-11h 4,538 BLUE); 31 Dec T1 60,312 (08-09h 4,685 BLUE); T2 30 Dec
# 46,482 (06-07h 4,979); 31 Dec 45,840 (06-07h 4,780, 07-08h 4,838). T1 bands: BLUE
# 4,300-4,699, YELLOW 4,700-5,099, ORANGE 5,100-5,499, RED 5,500+.
FEST_NOTICES = {'en': ['Seongsan Ilchul Festival, final day (1 January): 08:00 tteokguk sharing cancelled · 06:10 sunrise '
        'hike cancelled (notice 15:58 KST, 31 Dec)',
        [['Festival final day — 1 January',
          'The 34th Seongsan Ilchul Festival (Seongsan Ilchulbong, Seogwipo, Jeju; 31 December – 1 January; '
          'free) is on its last day today. The 1 January 08:00 hope tteokguk sharing is cancelled, and the '
          '06:10 sunrise hike is cancelled too: the festival posted at 15:58 KST on 31 December that the '
          'hike is called off because of bad weather and that the 05:00–06:00 pass pickup for the 600 '
          "confirmed participants is not run. The New Year fireworks were moved by the festival's 29 "
          'December weather notice from 1 January 00:00 to 31 December 18:00 (eve) and were held last night. '
          'The rest of the festival is free to everyone.']]],
 'ja': ['城山日出祭（12/31〜1/1）最終日：08:00トックク配布中止 · 06:10日の出登山中止（12月31日15:58 KST告知）',
        [['祭り最終日 — 1月1日',
          '第34回城山日出祭（済州・西帰浦の城山日出峰一帯、12月31日〜1月1日、無料）は本日が最終日です。1月1日08:00の希望トックク配布は中止、06:10の日の出登山も中止：祭りは12月31日15:58 '
          'KST、悪天候のため登山を中止し、確定通知を受けた600人向けの登山券配布（05:00〜06:00）も行わないと発表しました。新年の花火は12月29日の悪天候告知により1月1日00:00から12月31日18:00（前夜）に変更され、昨夜行われました。それ以外のプログラムは誰でも無料です。']]],
 'tw': ['城山日出祭（12/31〜1/1）最後一天：08:00年糕湯分享取消 · 06:10迎日出登山取消（12月31日15:58 KST公告）',
        [['祭典最後一天 — 1月1日',
          '第34屆城山日出祭（濟州西歸浦城山日出峰一帶，12月31日至1月1日，免費）今天最後一天。1月1日08:00希望年糕湯分享取消，06:10迎日出登山也取消：祭典於12月31日15:58 KST '
          '公告因天氣惡劣取消登山，確定訊息600人的登山券領取（05:00〜06:00）也不舉行。新年煙火依12月29日天候公告由1月1日00:00改至12月31日18:00（前夜）並已於昨晚施放。其他節目任何人皆可免費參加。']]],
 'cn': ['城山日出节（12/31〜1/1）最后一天：08:00年糕汤分享取消 · 06:10迎日出登山取消（12月31日15:58 KST公告）',
        [['节庆最后一天 — 1月1日',
          '第34届城山日出节（济州西归浦城山日出峰一带，12月31日至1月1日，免费）今天最后一天。1月1日08:00希望年糕汤分享取消，06:10迎日出登山也取消：节庆于12月31日15:58 KST '
          '公告因天气恶劣取消登山，确认信息600人的登山券领取（05:00〜06:00）也不举行。新年烟火依12月29日天气公告由1月1日00:00改至12月31日18:00（前夜）并已于昨晚施放。其他节目任何人皆可免费参加。']]],
 'es': ['Festival Seongsan Ilchul, último día (1 de enero): reparto de tteokguk de las 08:00 cancelado · '
        'subida al amanecer de las 06:10 cancelada (aviso 15:58 KST, 31 dic)',
        [['Último día del festival — 1 de enero',
          'El 34.º Festival Seongsan Ilchul (Seongsan Ilchulbong, Seogwipo, Jeju; 31 de diciembre – 1 de '
          'enero; gratis) celebra hoy su último día. El reparto de tteokguk de la esperanza de las 08:00 del '
          '1 de enero está cancelado, y la subida al amanecer de las 06:10 también: el festival publicó a '
          'las 15:58 KST del 31 de diciembre que la subida se cancela por el mal tiempo y que la retirada '
          'del pase (05:00–06:00) para las 600 personas confirmadas tampoco se realiza. Los fuegos de Año '
          'Nuevo se trasladaron, por el aviso del tiempo del 29 de diciembre, del 1 de enero 00:00 al 31 de '
          'diciembre 18:00 (víspera) y se celebraron anoche. El resto del festival es gratis para todos.']]]}

for _lang, _pair in FEST_NOTICES.items():
    PAGES[_lang]['fest_h'], PAGES[_lang]['fest_rows'] = _pair

T1_CONGESTION = {}

for _lang, _t1 in T1_CONGESTION.items():
    PAGES[_lang]['airport_h'] = PAGES[_lang]['airport_h'].rstrip() + _t1[2]
    PAGES[_lang]['airport_rows'].append(list(_t1[:2]))

FEST_SRC = {'en': [['31 Dec, 18:55 KST',
         'Seongsan Ilchul Festival — notice (sunrisefestival.kr)',
         'https://www.sunrisefestival.kr/post/%EC%A0%9C34%ED%9A%8C-%EC%84%B1%EC%82%B0%EC%9D%BC%EC%B6%9C%EC%B6%95%EC%A0%9C-%EA%B8%B0%EC%83%81%EC%95%85%ED%99%94%EC%97%90-%EB%94%B0%EB%A5%B8-%ED%96%89%EC%82%AC-%EC%9D%BC%EC%A0%95-%EB%B3%80%EA%B2%BD-%EB%B0%8F-%ED%98%84%EC%9E%A5-%EC%9A%B4%EC%98%81%EC%95%88%EB%82%B4',
         "the festival's weather notice, posted 29 December 20:23 KST (modified 21:25), re-read 31 December "
         '04:10 KST: New Year fireworks moved from 1 January 00:00 to 31 December 18:00 (eve); 31 December — '
         'gilteugi 11:00, performances 16:00–21:00, opening ceremony 18:00, eve fireworks 18:00; 1 January '
         '08:00 hope tteokguk sharing cancelled; 1 January 06:10 sunrise hike cancelled — a separate '
         'festival notice posted 31 December 15:58 KST cancels the hike and the 05:00–06:00 pass pickup; '
         'free.']],
 'ja': [['31 Dec, 18:55 KST',
         '城山日出祭 — 告知 (sunrisefestival.kr)',
         'https://www.sunrisefestival.kr/post/%EC%A0%9C34%ED%9A%8C-%EC%84%B1%EC%82%B0%EC%9D%BC%EC%B6%9C%EC%B6%95%EC%A0%9C-%EA%B8%B0%EC%83%81%EC%95%85%ED%99%94%EC%97%90-%EB%94%B0%EB%A5%B8-%ED%96%89%EC%82%AC-%EC%9D%BC%EC%A0%95-%EB%B3%80%EA%B2%BD-%EB%B0%8F-%ED%98%84%EC%9E%A5-%EC%9A%B4%EC%98%81%EC%95%88%EB%82%B4',
         '城山日出祭の悪天候告知（12月29日20:23 KST掲載・21:25修正、12月31日04:10 '
         'KST再確認）：新年の花火を1月1日00:00から12月31日18:00（前夜）へ変更。31日：道切り11:00、公演16:00〜21:00、開会式18:00、前夜花火18:00。1月1日08:00の希望トックク配布は中止。1月1日06:10の日の出登山は中止 '
         '— 別の祭り告知（12月31日15:58 KST掲載）が登山と05:00〜06:00の登山券配布の中止を発表。観覧無料。']],
 'tw': [['31 Dec, 18:55 KST',
         '城山日出祭 — 公告 (sunrisefestival.kr)',
         'https://www.sunrisefestival.kr/post/%EC%A0%9C34%ED%9A%8C-%EC%84%B1%EC%82%B0%EC%9D%BC%EC%B6%9C%EC%B6%95%EC%A0%9C-%EA%B8%B0%EC%83%81%EC%95%85%ED%99%94%EC%97%90-%EB%94%B0%EB%A5%B8-%ED%96%89%EC%82%AC-%EC%9D%BC%EC%A0%95-%EB%B3%80%EA%B2%BD-%EB%B0%8F-%ED%98%84%EC%9E%A5-%EC%9A%B4%EC%98%81%EC%95%88%EB%82%B4',
         '城山日出祭天候公告（12月29日20:23 KST發布・21:25修改，12月31日04:10 KST '
         '再查）：新年煙火由1月1日00:00改至12月31日18:00（前夜）。31日：傳統農樂巡遊11:00、表演16:00〜21:00、開幕式18:00、前夜煙火18:00。1月1日08:00希望年糕湯分享取消。1月1日06:10迎日出登山取消 '
         '— 另一則祭典公告（12月31日15:58 KST 發布）宣布登山與05:00〜06:00登山券領取皆取消。觀覽免費。']],
 'cn': [['31 Dec, 18:55 KST',
         '城山日出节 — 公告 (sunrisefestival.kr)',
         'https://www.sunrisefestival.kr/post/%EC%A0%9C34%ED%9A%8C-%EC%84%B1%EC%82%B0%EC%9D%BC%EC%B6%9C%EC%B6%95%EC%A0%9C-%EA%B8%B0%EC%83%81%EC%95%85%ED%99%94%EC%97%90-%EB%94%B0%EB%A5%B8-%ED%96%89%EC%82%AC-%EC%9D%BC%EC%A0%95-%EB%B3%80%EA%B2%BD-%EB%B0%8F-%ED%98%84%EC%9E%A5-%EC%9A%B4%EC%98%81%EC%95%88%EB%82%B4',
         '城山日出节天气公告（12月29日20:23 KST发布・21:25修改，12月31日04:10 KST '
         '再查）：新年烟火由1月1日00:00改至12月31日18:00（前夜）。31日：传统农乐巡游11:00、表演16:00〜21:00、开幕式18:00、前夜烟火18:00。1月1日08:00希望年糕汤分享取消。1月1日06:10迎日出登山取消 '
         '— 另一则节庆公告（12月31日15:58 KST 发布）宣布登山与05:00〜06:00登山券领取皆取消。观览免费。']],
 'es': [['31 Dec, 18:55 KST',
         'Festival Seongsan Ilchul — aviso (sunrisefestival.kr)',
         'https://www.sunrisefestival.kr/post/%EC%A0%9C34%ED%9A%8C-%EC%84%B1%EC%82%B0%EC%9D%BC%EC%B6%9C%EC%B6%95%EC%A0%9C-%EA%B8%B0%EC%83%81%EC%95%85%ED%99%94%EC%97%90-%EB%94%B0%EB%A5%B8-%ED%96%89%EC%82%AC-%EC%9D%BC%EC%A0%95-%EB%B3%80%EA%B2%BD-%EB%B0%8F-%ED%98%84%EC%9E%A5-%EC%9A%B4%EC%98%81%EC%95%88%EB%82%B4',
         'aviso del festival por el tiempo (publicado el 29 de diciembre a las 20:23 KST, modificado 21:25; '
         'releído el 31 de diciembre a las 04:10 KST): fuegos artificiales de Año Nuevo del 1 de enero 00:00 '
         'al 31 de diciembre 18:00 (víspera); 31 de diciembre: gilteugi 11:00, espectáculos 16:00–21:00, '
         'ceremonia de apertura 18:00, fuegos de víspera 18:00; reparto de tteokguk del 1 de enero 08:00 '
         'cancelado; subida al amanecer del 1 de enero 06:10 cancelada — otro aviso del festival (31 de '
         'diciembre, 15:58 KST) cancela la subida y la retirada del pase de 05:00–06:00; gratis.']]}

for _lang, _rows in FEST_SRC.items():
    PAGES[_lang]['src'] = [list(_r) for _r in _rows] + list(PAGES[_lang]['src'])
    DAY_COPY[_lang]['src'] = [list(_r) for _r in _rows] + list(DAY_COPY[_lang]['src'])

# The official portal notice reads '26. 12. 14.(Mon) 21:30 ~ '27. 1. 25.(Mon); all
# five editions quote one clock. On 21 December (P1-ALERTS-EAC-TIME) a hand patch
# fixed only the ja/tw/cn HTML back to 21:30 while this source still said 22:30, so
# the next 04:10 rebuild brought 22:30 back on those three pages. This guard fails
# the build before anything is written when the editions disagree or drift from
# the portal clock; change EAC_PORTAL_CLOCK only against the portal's own notice.
EAC_PORTAL_CLOCK = '21:30'


def eac_notice_guard():
    """Every edition of the e-Arrival notice must quote the portal's one clock."""
    if not EAC_NOTICE:
        return []
    problems = []
    for _lang2, _pair2 in EAC_NOTICE.items():
        _found = re.findall(r'\d{1,2}:\d{2}', _pair2[1])
        if _found != [EAC_PORTAL_CLOCK]:
            problems.append('e-Arrival notice %s quotes %s, not the portal clock %s'
                            % (_lang2, ', '.join(_found) or 'no time', EAC_PORTAL_CLOCK))
    return problems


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
h2 .ht{flex:1 1 auto;min-width:0;overflow-wrap:anywhere}
h2 .n{flex:0 0 auto;display:inline-flex;align-items:center;justify-content:center;width:21px;height:21px;border-radius:50%;
background:var(--brand);color:#fff;font-size:11.5px;font-weight:800}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 13px}
.urgent .card{border:1.5px solid #f0c9b8;border-left:5px solid var(--hot);background:#fffaf7}
.urgent h2{color:#8d3413}
.status{border:1.5px solid #f0d6bd;border-left:5px solid var(--hot);background:#fffdf9;border-radius:14px;padding:12px 13px}
.badge{display:inline-block;max-width:100%;margin:0 0 7px;padding:3px 9px;border-radius:999px;background:var(--hotbg);
color:#8d3413;font-size:10.8px;font-weight:800;letter-spacing:.04em;overflow-wrap:anywhere;word-break:break-word}
.status.calm{border:1.5px solid #cfe3d6;border-left:5px solid var(--ok);background:#fbfdfa}
.status.calm .badge{background:var(--okbg);color:#14563a}
.status .sb{margin:0 0 9px;font-size:14.6px;line-height:1.5;font-weight:600}
.status .sb{overflow-wrap:anywhere}
.rows{margin:0;padding:0}
.row{display:grid;grid-template-columns:6.4em minmax(0,1fr);gap:8px;padding:6px 0;border-bottom:1px dotted #eadfd0;font-size:13.2px;line-height:1.48}
.row:last-child{border-bottom:0}
.row dt{margin:0;font-weight:800;color:#6b4a2a;font-size:12.1px;overflow-wrap:anywhere}
.row dd{margin:0;overflow-wrap:anywhere}
.tl{list-style:none;margin:0;padding:0 0 0 12px;border-left:2px solid #e6d9c6}
.tl li{position:relative;padding:0 0 11px 2px}
.tl li:last-child{padding-bottom:0}
.tl li:before{content:"";position:absolute;left:-18px;top:7px;width:8px;height:8px;border-radius:50%;background:#c9b79c;border:2px solid #fcfaf7}
.tl .d{display:block;font-size:11.8px;font-weight:800;color:var(--amber);letter-spacing:.01em}
.tl .t{display:block;font-size:13.4px;line-height:1.5}
.lead{margin:0 0 9px;font-size:12.9px;line-height:1.5;color:var(--ink2)}
p,.act .tx,.lead,.chk .tx,.tl .t{overflow-wrap:anywhere;word-break:break-word}
.list{list-style:none;margin:0;padding:0}
.list li{padding:8px 0 8px 11px;border-bottom:1px dotted #eadfd0}
.list li:last-child{border-bottom:0;padding-bottom:0}
.list li:first-child{padding-top:0}
.list .nm{display:block;font-size:13.6px;font-weight:800;line-height:1.4}
.list .tx{display:block;font-size:13.2px;line-height:1.5;color:#3d362e;overflow-wrap:anywhere}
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
.src li,.src a{overflow-wrap:anywhere;word-break:break-word}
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
.cl-link{margin:0 0 12px;font-size:13px}
.cl-link a{display:inline-block;padding:7px 12px;border-radius:999px;background:#fff;border:1px solid #cfe3d6;color:#14563a;text-decoration:none;font-weight:700}
"""

CSS = CSS + seori_stamp.CSS + cju_cancel_card.CSS + """
.cju-pn{margin:-6px 0 14px;font-size:13px;line-height:1.45;overflow-wrap:anywhere}
.cju-pn a{font-weight:800;color:#14563a}
"""

GA4 = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-LZJCQWM2YS"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  if (!/[?&]qa=1(?:&|$)/.test(location.search)) gtag('config', 'G-LZJCQWM2YS');
</script>"""




_PLACEHOLDER_RE = re.compile(r'\{([a-z_]+)\}')


def fill(s):
    """A date in the copy is a placeholder ({en_day}, {cjk_day}, {time} …), never typed
    in by hand, so changing the check date changes the headline with it.

    Only names in STAMP are substituted; any other brace is left as written, so
    JSON-LD, CSS and script text are never touched."""
    if '{' not in s:
        return s
    return _PLACEHOLDER_RE.sub(
        lambda m: str(STAMP[m.group(1)]) if m.group(1) in STAMP else m.group(0), s)


def esc(s):
    s = fill(s)
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
             .replace('"', '&quot;'))


def plain(s):
    """Copy carries <b> in a few places; keep it, escape only quotes."""
    return fill(s).replace('"', '&quot;')


# 2026-12-31: one-line link to the public verified change log near the top (5 editions).
CL_LINK = {
    'en': ('/changelog/', "See today's and this week's changes and corrections →"),
    'ja': ('/ja/changelog/', '本日・今週の変更・訂正の記録を見る →'),
    'tw': ('/tw/changelog/', '看今日與本週的變更與更正紀錄 →'),
    'cn': ('/cn/changelog/', '查看今日与本周的变更与更正记录 →'),
    'es': ('/es/changelog/', 'Ver los cambios y correcciones de hoy y de esta semana →'),
}

# 서리 확인 도장 (2026-12-31): sub line under the alert stamp — count of live dated rows
_STAMP_ACTIVE_N = {
    'en': '{n} active notices',
    'ja': '発令中 {n} 件',
    'tw': '生效中 {n} 則',
    'cn': '生效中 {n} 条',
    'es': '{n} avisos activos',
}


def _active_alerts(day_iso):
    """The dated rows of hub/data/today-alerts.json that are live on day_iso."""
    path = os.path.join(ROOT, 'hub', 'data', 'today-alerts.json')
    try:
        with open(path, encoding='utf-8') as f:
            doc = json.load(f)
    except (OSError, ValueError):
        return []
    out = []
    for a in doc.get('alerts') or []:
        fr, to = a.get('from'), a.get('to')
        if (not fr or fr <= day_iso) and (not to or day_iso <= to):
            out.append(a)
    return out


def build_page(lang):
    p = PAGES[lang]
    # 서리 확인 도장 (2026-12-31): alert when a dated alert is live on the stamp date;
    # a quiet 'calm' day keeps 'checked'. A stale stamp date forces 'unknown'.
    _sr_active = _active_alerts(STAMP_DATE)
    _sr_kind = 'alert' if _sr_active else ('checked' if p.get('calm') else 'alert')
    _sr_state = seori_stamp.resolve(_sr_kind, STAMP_DATE, seori_stamp.kst_today())
    _sr_sub = _STAMP_ACTIVE_N[lang].format(n=len(_sr_active)) if _sr_active else None
    _sr_html = seori_stamp.render(lang, _sr_state, STAMP_DATE, STAMP_TIME, _sr_sub)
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
    head.append(f'<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-{lang}-1200x630.png">')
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
    # 780 P2: fixed in the template so daily regeneration keeps unified events
    head.append(ANALYTICS_TAG)
    if lang != 'cn':
        head.append(SHARE_TAG)
        head.append(FACT_VOTE_TAG)
    head.append('</head>')

    b = []
    b.append('<body>')
    b.append(seori_stamp.SPRITE)
    b.append('<header><div class="wrap">')
    b.append(f'  <div class="brandrow"><a href="/" aria-label="Korea Travel Bible">'
             f'<img src="../../assets/seori-logo.png" alt="" width="46" height="46" decoding="async"></a>'
             f'<div class="kicker">{esc(p["kicker"])}</div></div>')
    b.append(f'  <h1>{esc(fill(p["h1"]))}</h1>')
    # 서리 확인 도장 (2026-12-31 v2): first screen, right under the title (was above the status box at the very bottom)
    b.append('  ' + _sr_html)
    # 2027-01-01: Jeju Airport (CJU) cancellation — 3-step survival card at the very top
    # of all five editions, on the first screen under the check stamp and above the
    # day's summary paragraph (chairman approved: "아 그럼 추천대로해").
    b.append('  ' + cju_cancel_card.render(lang, cju_cancel_card.HELP_REL[lang]))
    if lang == 'en':
        # Red Team 2026-12-31 §1-1(3): /partners/ entry under the cancellation box on /en/alerts/
        b.append('  <p class="cju-pn"><a href="/partners/">Need an eSIM or stay backup? Browse verified partners \u2192</a></p>')
    b.append(f'  <p>{esc(fill(p["sub"]))}</p>')
    b.append('</div></header>')
    b.append('<main class="wrap">')
    # 2026-12-31 (지하 로이터와이어 S0): permanent per-event anchors so /wire/ items can
    # link to /<lang>/alerts/#{eventId}. Invisible, no text, one span per live alert.
    for _al in _sr_active:
        b.append(f'  <span id="{esc(_al["id"])}"></span>')
    _cl_href, _cl_text = CL_LINK[lang]
    b.append(f'  <p class="cl-link"><a href="{_cl_href}">{esc(_cl_text)}</a></p>')
    if lang != 'cn':
        b.append('  <div data-ktb-fact-vote="alerts-today"></div>')
    # 2026-12-27 10:00: the capital area — cold wave lifted, heavy snow prelim tonight
    if p.get('metro_rows'):
        b.append('<section class="eac urgent">')
        b.append(f'  <h2>🌨️ <span class="ht">{esc(p["metro_h"])}</span></h2>')
        b.append('  <div class="card"><ul class="list aff">')
        for nm, tx in p['metro_rows']:
            b.append(f'    <li><span class="nm">{esc(nm)}</span><span class="tx">{plain(tx)}</span></li>')
        b.append('  </ul></div>')
        b.append('</section>')

    # 2026-12-26 18:54: the day's urgent item — Jeju heavy snow and Jeju Airport
    # cancellations, above the status box in all five editions.
    if p.get('jeju_rows'):
        b.append('<section class="eac urgent">')
        b.append(f'  <h2>❄️ <span class="ht">{esc(p["jeju_h"])}</span></h2>')
        b.append('  <div class="card"><ul class="list aff">')
        for nm, tx in p['jeju_rows']:
            b.append(f'    <li><span class="nm">{esc(nm)}</span><span class="tx">{plain(tx)}</span></li>')
        b.append('  </ul></div>')
        b.append('</section>')

    # 2026-12-27 13:30: live airport status — Incheon (ICN), Gimhae (PUS), Jeju (CJU)
    if p.get('airport_rows'):
        b.append('<section class="eac urgent">')
        b.append(f'  <h2>✈️ <span class="ht">{esc(p["airport_h"])}</span></h2>')
        b.append('  <div class="card"><ul class="list aff">')
        for nm, tx in p['airport_rows']:
            b.append(f'    <li><span class="nm">{esc(nm)}</span><span class="tx">{plain(tx)}</span></li>')
        b.append('  </ul></div>')
        b.append('</section>')

    # 2026-12-30 06:05: Seongsan Ilchul Festival weather change
    if p.get('fest_rows'):
        b.append('<section class="eac urgent">')
        b.append(f'  <h2>🎆 <span class="ht">{esc(p["fest_h"])}</span></h2>')
        b.append('  <div class="card"><ul class="list aff">')
        for nm, tx in p['fest_rows']:
            b.append(f'    <li><span class="nm">{esc(nm)}</span><span class="tx">{plain(tx)}</span></li>')
        b.append('  </ul></div>')
        b.append('</section>')

    # status — 서리 확인 도장 was moved up under the <h1> (2026-12-31 v2)
    b.append('<section class="status%s">' % (' calm' if p.get('calm') else ''))
    b.append(f'  <p class="badge">{esc(p["badge"])}</p>')
    b.append(f'  <p class="sb">{plain(p["status_b"])}</p>')
    b.append('  <dl class="rows">')
    for k, v in p['status_rows']:
        b.append(f'<div class="row"><dt>{esc(k)}</dt><dd>{plain(v)}</dd></div>')
    b.append('  </dl>')
    b.append('</section>')

    # the e-Arrival Card outage, above everything else on the page (2026-12-16)
    if p.get('eac_b'):
        b.append('<section class="eac">')
        b.append(f'  <h2>⚠️ <span class="ht">{esc(p["eac_h"])}</span></h2>')
        b.append(f'  <div class="card"><p class="lead">{esc(p["eac_b"])}</p></div>')
        b.append('</section>')

    # instruction 800: New Year's Eve bell plan + KDCA Q1 2027 quarantine
    if p.get('bell_b'):
        b.append('<section class="eac">')
        b.append(f'  <h2>🔔 <span class="ht">{esc(p["bell_h"])}</span></h2>')
        b.append(f'  <div class="card"><p class="lead">{esc(p["bell_b"])}</p></div>')
        b.append('</section>')
    if p.get('kdca_b'):
        b.append('<section class="eac">')
        b.append(f'  <h2>🛂 <span class="ht">{esc(p["kdca_h"])}</span></h2>')
        b.append(f'  <div class="card"><p class="lead">{esc(p["kdca_b"])}</p></div>')
        b.append('</section>')

    # the disruption, station by station — only the issues that carry one
    if p.get('go'):
        b.append('<section>')
        b.append(f'  <h2>🚉 <span class="ht">{esc(p["go_h"])}</span></h2>')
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
    b.append(f'  <h2><span class="n">1</span><span class="ht">{esc(p["tl_h"])}</span></h2>')
    b.append('  <ul class="tl">')
    for d, t in p['tl']:
        b.append(f'    <li><span class="d">{esc(d)}</span><span class="t">{plain(t)}</span></li>')
    b.append('  </ul>')
    b.append('</section>')

    # affected
    b.append('<section>')
    b.append(f'  <h2><span class="n">2</span><span class="ht">{esc(p["aff_h"])}</span></h2>')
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
    b.append(f'  <h2><span class="n">3</span><span class="ht">{esc(p["ok_h"])}</span></h2>')
    b.append('  <div class="card">')
    b.append('    <ul class="list ok">')
    for nm, tx in p['ok']:
        b.append(f'      <li><span class="nm">{esc(nm)}</span><span class="tx">{plain(tx)}</span></li>')
    b.append('    </ul>')
    b.append('  </div>')
    b.append('</section>')

    # what the city adds
    b.append('<section>')
    b.append(f'  <h2>🏙 <span class="ht">{esc(p["city_h"])}</span></h2>')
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
    b.append(f'  <h2>☔ <span class="ht">{esc(p["wx_h"])}</span></h2>')
    b.append(f'  <p>{plain(p["wx_b"])}</p>')
    b.append(f'  <span class="attr">{WX_ATTR}</span>')
    b.append('</section>')

    # actions
    b.append('<section>')
    b.append(f'  <h2><span class="n">4</span><span class="ht">{esc(p["act_h"])}</span></h2>')
    b.append('  <ol class="act">')
    for nm, tx in p['act']:
        b.append(f'    <li><span class="nm">{esc(nm)}</span><span class="tx">{plain(tx)}</span></li>')
    b.append('  </ol>')
    b.append('</section>')

    # free
    b.append('<section>')
    b.append(f'  <h2><span class="n">5</span><span class="ht">{esc(p["free_h"])}</span></h2>')
    b.append(f'  <p class="lead">{plain(p["free_lead"])}</p>')
    b.append('  <div class="links">')
    for label, href in p['free']:
        b.append(f'    <a href="{esc(href)}">{esc(label)}</a>')
    b.append('  </div>')
    b.append('</section>')

    # check
    b.append('<section>')
    b.append(f'  <h2><span class="ht">{esc(p["chk_h"])}</span></h2>')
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
    b.append(f'  <h2><span class="ht">{esc(p["faq_h"])}</span></h2>')
    for q, a in p['faq']:
        b.append(f'  <details><summary>{esc(q)}</summary><p>{plain(a)}</p></details>')
    b.append('</section>')

    # sources
    b.append('<section>')
    b.append(f'  <h2><span class="ht">{esc(p["src_h"])}</span></h2>')
    b.append('  <ul class="src">')
    for d, name, url, tx in p['src']:
        b.append(f'    <li><span class="d">{esc(fill(d))}</span><a href="{esc(url)}" rel="noopener">{esc(name)}</a>'
                 f' — {plain(tx)}</li>')
    b.append('  </ul>')
    b.append('</section>')

    _shows_pill = ('<a href="/shows/#getting-home">Going to a show tonight? Venues &amp; last trains</a>'
                   if lang == 'en' else '')  # 지하 L3 (2026-12-31)
    # 2027-01-01 P3-NEWPAGE-LINKS: /help/ (per language), /shows/, /stay/, /wire/, /partners/
    # reachable from every /alerts/ edition (cn keeps main-host absolute links for EN-only pages).
    _more_extra = {
        'en': [('/en/help/', 'help · night pharmacies &amp; 119'), ('/shows/', 'shows'),
               ('/stay/', 'stay one-page'), ('/wire/', 'Korea Now wire'), ('/partners/', 'eSIM &amp; stay')],
        'ja': [('/ja/help/', '夜間の薬局・119'), ('/shows/', '公演'), ('/stay/', '宿1ページ'),
               ('/wire/', 'Korea Now wire'), ('/partners/', 'eSIM・宿')],
        'tw': [('/tw/help/', '深夜藥局・119'), ('/shows/', '演出'), ('/stay/', '住宿一頁'),
               ('/wire/', 'Korea Now wire'), ('/partners/', 'eSIM・住宿')],
        'cn': [('/help/', '深夜药店・119'), (BASE + '/shows/', '演出'), (BASE + '/stay/', '住宿一页'),
               (BASE + '/wire/', 'Korea Now wire'), (BASE + '/partners/', 'eSIM・住宿')],
        'es': [('/es/help/', 'farmacias nocturnas y 119'), ('/shows/', 'espectáculos'), ('/stay/', 'alojamiento'),
               ('/wire/', 'Korea Now wire'), ('/partners/', 'eSIM y alojamiento')],
    }
    _extra_pills = ''.join(f'<a href="{h}">{t}</a>' for h, t in _more_extra[lang])
    b.append(f'<div class="more"><a href="{L(lang, "home")}">Korea Travel Bible</a>'
             f'<a href="{L(lang, "nearby")}">109 verified places</a>'
             + _shows_pill + _extra_pills +
             f'<a href="{BASE}/alerts/feed.xml">RSS</a></div>')
    b.append('<footer>')
    b.append(f'  <span class="stamp">{STAMP_DATE} {STAMP_TIME} KST</span>')
    b.append(f'  <p style="margin:0 0 4px">{plain(p["foot"])}</p>')
    b.append('</footer>')
    b.append('</main>')
    b.append('</body>')
    b.append('</html>')
    html = '\n'.join(head + b) + '\n'
    if lang in ('ja', 'tw', 'es'):
        # the label is what the tool reads when the tap lands; the Chinese page
        # stays script-free (a filter, not a wrapper), so it keeps neither the
        # label nor the script, and English needs neither.
        for addr in TOOL_ADDR.values():
            html = html.replace(f'<a href="{addr}"', f'<a data-lang="{lang}" href="{addr}"')
        if 'ktb-lang-link.js' not in html:
            html = html.replace('</body>', LANG_LINK_TAG + '\n</body>')
    return html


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

FEED_HEAD = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>Korea Travel Bible — travel alerts</title>
  <link>https://koreatravelbible.com/en/alerts/</link>
  <atom:link href="https://koreatravelbible.com/alerts/feed.xml" rel="self" type="application/rss+xml"/>
  <description>Announced strikes, closures, accidents and same-day changes that affect a trip to Korea. Checked each morning at 06:30 KST, and again when something breaks: the newest check is the newest item.</description>
  <language>en</language>
"""


def _feed_esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def feed_description(day):
    """2026-12-17 — the RSS item body follows hub/data/today-alerts.json.

    Until today the feed's item title and description were a hand-kept string in
    this file: on 17 December the page, the home banner and the feed stamp all
    moved to the day's issue, while the feed still carried the 16 December text
    (Jamae Guksu shut today, the brewery shut tomorrow). The same data file the
    home banner and the data guard read now writes the body, so the stamp and
    the words cannot come from two different days. Only the rows live on `day`
    are taken, in priority order, as each row's English text.
    """
    try:
        with open(DATA, encoding='utf-8') as f:
            data = json.load(f)
    except (OSError, ValueError):
        return PAGES['en']['desc']
    live = []
    for a in data.get('alerts') or []:
        if a.get('id') == 'checked':
            continue
        if a.get('from') and a['from'] > day:
            continue
        if a.get('to') and a['to'] < day:
            continue
        live.append(a)
    live.sort(key=lambda a: a.get('priority', 99))
    parts = []
    for a in live:
        t = ((a.get('text') or {}).get('en') or '').strip()
        if not t:
            continue
        if not t.endswith(('.', '!', '?')):
            t += '.'
        parts.append(t)
    return ' '.join(parts) or PAGES['en']['desc']


def _live_alerts_for_feed(day):
    """Live rows of hub/data/today-alerts.json on `day`, in priority order."""
    try:
        with open(DATA, encoding='utf-8') as f:
            data = json.load(f)
    except (OSError, ValueError):
        return []
    live = []
    for a in data.get('alerts') or []:
        if a.get('id') == 'checked':
            continue
        if a.get('from') and a['from'] > day:
            continue
        if a.get('to') and a['to'] < day:
            continue
        live.append(a)
    live.sort(key=lambda a: (a.get('priority', 99), a.get('id') or ''))
    return live


def _wire_en_by_event():
    """English wire headline and publish time per eventId (scripts/build_wire.py)."""
    path = os.path.join(ROOT, 'wire', 'en.json')
    try:
        with open(path, encoding='utf-8') as f:
            doc = json.load(f)
    except (OSError, ValueError):
        return {}
    out = {}
    for it in doc.get('items') or []:
        eid = (it.get('_wire') or {}).get('eventId')
        if eid:
            out[eid] = {'title': it.get('title') or '', 'published': it.get('date_published') or ''}
    return out


def _rfc822_of(iso_s, fallback):
    from datetime import datetime as _dt
    from email.utils import format_datetime as _fd
    try:
        return _fd(_dt.fromisoformat(iso_s))
    except Exception:
        return fallback


def build_feed(rss_date, day):
    """2026-12-31 (지하 1393행): one <item> per live alert, each with its own guid.

    Until today the feed was one <item> whose guid was the page URL
    (https://koreatravelbible.com/en/alerts/), so a feed reader never saw a new post
    and one description glued all the day's alerts together. Now every live alert on
    `day` is its own item: the permanent event anchor #eventId as the link and a tag
    URI (isPermaLink="false") as the guid. The title is the wire's one-line headline
    when /wire/en.json has the event, else the alert's own brief clipped to 140.
    """
    wire = _wire_en_by_event()
    items = []
    for a in _live_alerts_for_feed(day):
        aid = a.get('id') or ''
        t = ((a.get('text') or {}).get('en') or '').strip()
        if not t:
            continue
        if not t.endswith(('.', '!', '?')):
            t += '.'
        wt = wire.get(aid) or {}
        title = wt.get('title') or ((a.get('brief') or {}).get('en') or aid)
        if len(title) > 140:
            title = title[:139].rstrip() + '…'
        pub = _rfc822_of(wt.get('published') or '', rss_date)
        items.append('  <item>\n'
                     '    <title>%s</title>\n' % _feed_esc(title) +
                     '    <link>https://koreatravelbible.com/en/alerts/#%s</link>\n' % _feed_esc(aid) +
                     '    <guid isPermaLink="false">tag:koreatravelbible.com,%s:alerts/%s/feed</guid>\n' % (str(day)[:4], aid) +
                     '    <pubDate>%s</pubDate>\n' % pub +
                     '    <category>seoul</category>\n'
                     '    <description>%s</description>\n' % _feed_esc(t) +
                     '  </item>\n')
    if not items:
        items.append('  <item>\n'
                     '    <title>%s</title>\n' % _feed_esc(PAGES['en']['title']) +
                     '    <link>https://koreatravelbible.com/en/alerts/</link>\n'
                     '    <guid isPermaLink="false">tag:koreatravelbible.com,%s:alerts/issue/%s/feed</guid>\n' % (str(day)[:4], day) +
                     '    <pubDate>%s</pubDate>\n' % rss_date +
                     '    <category>seoul</category>\n'
                     '    <description>%s</description>\n' % _feed_esc(feed_description(day)) +
                     '  </item>\n')
    return FEED_HEAD + '  <lastBuildDate>%s</lastBuildDate>\n' % rss_date + ''.join(items) + '</channel>\n</rss>\n'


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
    # 2027-01-01: one Korean token is allowed on the non-Korean pages — 결항확인서 in
    # parentheses on the Jeju cancellation card, the word a foreign visitor shows at
    # the airline desk to ask for the Flight Cancellation Certificate. Any other
    # Hangul is still a defect.
    if lang != 'cn' and re.search(r'[\uac00-\ud7a3]', html.replace('\uacb0\ud56d\ud655\uc778\uc11c', '')):
        errs.append(f'{lang}: Hangul on a non-Korean page')
    if lang == 'cn':
        # 2026-12-22 unified analytics (GA4 + Cloudflare beacon) is the one shared
        # tag every page carries, cn included; anything else stays out of cn.
        rest = html.replace(ANALYTICS_TAG, '')
        n = rest.count('<script')
        if n:
            errs.append(f'cn: {n} <script> tags, must be 0 (only the shared analytics tag)')
        for bad in ('fonts.googleapis', 'fonts.gstatic', 'cdn.', 'unpkg', 'jsdelivr',
                    'googletagmanager', 'tp-em.com', 'klook', 'kkday', 'airalo.com'):
            if bad in html.lower():
                errs.append(f'cn: external/affiliate reference "{bad}"')
    for bad in ('klook.com', 'kkday.com', 'airalo', 'tp-em.com', 'travelpayouts',
                'partner_id', 'aid=143459', 'ktbweek20'):
        if bad in html.lower():
            errs.append(f'{lang}: affiliate reference "{bad}" on a crisis page')
    # P1-ALERTS-TIME-LITERAL (2026-12-31): a copy placeholder left unfilled in the
    # rendered HTML ({time}, {en_day}, …) is a shipped defect, not copy. 34a90614
    # put {time} in body fields and the build wrote the literal on all five pages.
    leftover = sorted(set('{' + n + '}' for n in _PLACEHOLDER_RE.findall(html)))
    if leftover:
        errs.append(f'{lang}: unfilled copy placeholder(s) in the HTML: '
                    + ', '.join(leftover[:5]))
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


DATA = os.path.join(ROOT, 'hub', 'data', 'today-alerts.json')
LANGS = ('en', 'ja', 'tw', 'cn', 'es')


def alerts_data_guard(day):
    """Refuse to stamp a page for a day the alerts data has not been reconciled for.

    On 16 December the 04:10 pass rebuilt these five pages and the feed with a fresh
    04:19 stamp while hub/data/today-alerts.json still said 2026-12-15 and still held
    the two rows that had expired at midnight: the pages said Jagalchi market was
    shut (it reopened at 05:00 that morning) and that Darangswi Oreum opened
    "tomorrow" (it opened that morning), and left out #101 Jamae Guksu, the one place
    shut that day. A stamp from the clock cannot know any of that, so the data file's
    own `meta.updated` — the day a person last reconciled the issue — is now a
    precondition of the build, together with the windows and the five languages of
    every row. Returns the list of problems; main() exits 1 on a non-empty list.
    """
    problems = []
    if not os.path.exists(DATA):
        return ['hub/data/today-alerts.json is missing']
    try:
        with open(DATA, encoding='utf-8') as f:
            data = json.load(f)
    except ValueError as exc:
        return ['hub/data/today-alerts.json does not parse: %s' % exc]
    today = day.isoformat()
    updated = (data.get('meta') or {}).get('updated')
    if updated != today:
        problems.append(
            'today-alerts.json meta.updated is %s, not %s — the issue has not been '
            'reconciled for the day this page is to be stamped' % (updated, today))
    for item in data.get('alerts') or []:
        aid = item.get('id') or '?'
        start, end = item.get('from'), item.get('to')
        if end and end < today:
            problems.append(
                'alert "%s" ended on %s and is still in the file — remove it, or extend '
                'it with a source' % (aid, end))
        if start and end and start > end:
            problems.append('alert "%s" runs from %s to %s' % (aid, start, end))
        for field in ('when', 'brief', 'title', 'text'):
            value = item.get(field)
            missing = [l for l in LANGS
                       if not (isinstance(value, dict) and str(value.get(l) or '').strip())]
            if missing:
                problems.append('alert "%s" has no %s for %s'
                                % (aid, field, ', '.join(missing)))
    return problems


def day_copy_guard(day):
    """Refuse to build when the day's words were written for another day.

    P1-ALERT-TODAY-1226 (26 December): the 04:22 rollover rebuilt the five pages
    with a fresh 12-26 stamp while DAY_COPY still carried 25 December's Christmas
    Day story, and alerts_data_guard() passed because hub/data/today-alerts.json
    had already been reconciled for the 26th. Each edition now names the day its
    copy was written for in its own `for` field; the build stops (exit 1) when
    any edition lacks one, the editions disagree, or the date is not the stamp
    date and the today-alerts.json meta.updated date.
    """
    problems = []
    stamp = day.isoformat()
    data_date = None
    try:
        with open(DATA, encoding='utf-8') as f:
            data_date = (json.load(f).get('meta') or {}).get('updated')
    except (OSError, ValueError):
        data_date = None  # alerts_data_guard() reports the missing/unparsable file
    seen = {}
    for lang in LANGS:
        copy = DAY_COPY.get(lang)
        value = copy.get('for') if isinstance(copy, dict) else None
        value = str(value).strip() if value is not None else ''
        if not value:
            problems.append("DAY_COPY['%s'] has no 'for' date — name the day its words were written for" % lang)
            continue
        seen[lang] = value
    for value in sorted(set(seen.values())):
        langs = ', '.join(l for l in LANGS if seen.get(l) == value)
        if value != stamp:
            problems.append("DAY_COPY (%s) is written for %s, not the stamp date %s — rewrite the day's copy before rebuilding" % (langs, value, stamp))
        if data_date and value != data_date:
            problems.append("DAY_COPY (%s) is written for %s but hub/data/today-alerts.json meta.updated is %s" % (langs, value, data_date))
    if len(set(seen.values())) > 1:
        problems.append('the DAY_COPY editions disagree on their date: '
                        + ', '.join('%s=%s' % (l, seen[l]) for l in LANGS if l in seen))
    return problems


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

    # The day's words must have been written for the day the page is stamped for
    # (2026-12-26 P1-ALERT-TODAY-1226: the clock moved on, DAY_COPY did not).
    day_copy_problems = day_copy_guard(datetime.strptime(STAMP['date'], '%Y-%m-%d').date())
    if day_copy_problems:
        print('\n'.join('FAIL ' + p for p in day_copy_problems))
        print('FAIL nothing written: rewrite DAY_COPY for %s before rebuilding' % STAMP['date'])
        return 1

    # The stamp and the facts must belong to the same day (2026-12-16 P1-ALERT-TODAY).
    problems = alerts_data_guard(datetime.strptime(STAMP['date'], '%Y-%m-%d').date())
    if problems:
        print('\n'.join('FAIL ' + p for p in problems))
        print('FAIL nothing written: reconcile hub/data/today-alerts.json for %s first, '
              'then rebuild' % STAMP['date'])
        return 1

    eac_problems = eac_notice_guard()
    if eac_problems:
        print('\n'.join('FAIL ' + p for p in eac_problems))
        print('FAIL nothing written: the five e-Arrival notices must quote the same '
              'portal clock (%s)' % EAC_PORTAL_CLOCK)
        return 2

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
        # The redirect page carried the shared analytics tag since 781-783; keep it
        # in the template so a rebuild does not drop it (it did on 26 December).
        write('alerts/index.html', REDIRECT.replace('</head>', ANALYTICS_TAG + '</head>', 1))
        print('wrote alerts/index.html')
        write('alerts/feed.xml', build_feed(RSS_DATE, STAMP['date']))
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
