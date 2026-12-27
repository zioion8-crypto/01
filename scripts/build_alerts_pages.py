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
            '(14 December 2026 – 6 January 2027), when the paper card is used instead.'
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
            'normal — rail strike plan withdrawn; the deal was ratified on 23 Dec (78.42% in favour) and trains run normally (checked 2026-12-23)'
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
            'メンテナンス期間（2026年12月14日〜2027年1月6日）は、機内か空港で紙の'
            'カードを書きます。'
            )
        ),
        ('点灯', '12/11〜1/10 毎晩18:00〜23:00、無料'),
        ('ファサード', '光化門で18:00から30分おき、1日10回、最終22:30 — 1/3まで'),
        ('マーケット', '広場の南側、22:00まで（金・土は22:30）、1/10まで'),
        ('入場', 'チケットも予約もアプリも不要 — 広場は誰でも歩けます'),
        ('最終バス', '12/17から87路線が01:00まで — 日曜と祝日は除く'),
        ('他路線', '平常 — 鉄道スト計画は撤回、協定は12/23に賛成78.42%で可決、平常運転確定（2026-12-23確認）'),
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
        ('K-ETA', '暫時免簽延長至 2027 年 12 月 31 日（法務部，11 月 23 日）。免簽入境者仍須在抵達前 3 天內提交 e-Arrival Card — 但入口網站維護期間（2026 年 12 月 14 日至 2027 年 1 月 6 日）改在機上或機場填紙本。'),
        ('燈光', '12/11–1/10 每晚 18:00–23:00，免費'),
        ('光雕', '光化門每 30 分鐘一場，18:00 起每晚 10 場，最後一場 22:30 — 僅到 1/3'),
        ('市集', '廣場南側，開到 22:00（週五、六 22:30），到 1/10'),
        ('入場', '不用票、不用預約、不用 App — 廣場任何人都能走進去'),
        ('末班公車', '12/17 起 87 條路線開到 01:00 — 週日與公休日除外'),
        ('其他路線', '正常 — 鐵路罷工計畫已撤回，協議 12/23 以 78.42% 贊成通過，列車正常行駛確定（2026-12-23 確認）'),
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
        ('K-ETA', '暂时免签延长至 2027 年 12 月 31 日（法务部，11 月 23 日）。免签入境者仍须在抵达前 3 天内提交 e-Arrival Card — 但入口网站维护期间（2026 年 12 月 14 日至 2027 年 1 月 6 日）改为机上或机场填纸本。'),
        ('灯光', '12/11–1/10 每晚 18:00–23:00，免费'),
        ('光雕', '光化门每 30 分钟一场，18:00 起每晚 10 场，最后一场 22:30 — 仅到 1/3'),
        ('市集', '广场南侧，开到 22:00（周五、六 22:30），到 1/10'),
        ('入场', '不用票、不用预约、不用 App — 广场任何人都能走进去'),
        ('末班公交', '12/17 起 87 条线路开到 01:00 — 周日与公休日除外'),
        ('其他线路', '正常 — 铁路罢工计划已撤回，协议 12/23 以 78.42% 赞成通过，列车正常运行确定（2026-12-23 确认）'),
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
            'en mantenimiento (14 de diciembre de 2026 – 6 de enero de 2027), cuando se '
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
            'normal — plan de huelga ferroviaria retirado; el acuerdo se ratificó el 23 dic (78,42% a favor) y los trenes circulan con normalidad (comprobado el 2026-12-23)'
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


DAY_COPY = {'en': {'for': '2026-12-28',
        'calm': False,
        'title': 'Monday 28 Dec: 3 closures; capital snow advisories lifted',
        'desc': 'Three of the checked 109 close today (Mon 28 Dec: #41, #61, #78). Tongin Market open; lunchbox cafe '
                'shut. No snow advisory in Seoul·Incheon·Gyeonggi.',
        'h1': 'Seoul, {en_day}: three Monday closures — and Tongin Market stays open',
        'sub': 'Checked {en_long}, {time} KST. Three of the checked 109 close today, Monday 28 December, for their '
               'regular Monday day off: Yukhoe Jamaejip (#41) in Gwangjang Market, Deoksugung (#61) and Leeum Museum '
               '(#78); all three reopen on Tuesday 29 December. Tongin Market is open 07:00–21:00 (shop by shop) — '
               'only its lunchbox cafe and coin sales are shut on Mondays, and the market shuts as a whole on the '
               'third Sunday only (next 17 January). Manseon Hof (#38) in Euljiro is open today 12:00–05:00 as usual '
               '(the Euljiro main shop, Kakao 8332362, no regular closing day). The other 106 places are open. '
               'Monday hours: the National Museum of Korea 09:30–17:30 (last entry 17:00); MMCA Seoul 10:00–18:00 '
               '(the museum’s own hours — the top Kakao match is a different place, its 10:30–18:30 is not used); '
               'Jongmyo is on timed-entry tours today, Monday: Korean tours 09:20, 10:20, 11:20, 12:20, 13:20, '
               '14:20, 15:20 and 16:20 (about 50 minutes, 200 people each); Gyeongbokgung 09:00–17:00 (last entry '
               '16:00); Coffee Hanyakbang 10:00–22:00; N Seoul Tower 10:00–23:00; Seoul Sky 10:30–22:00; Coex '
               'Aquarium 10:00–20:00 (last entry 19:00); DDP 10:00–20:00; The Hyundai Seoul 10:30–20:00 (official '
               'weekday); Jamae Guksu 09:00–18:00; Manjanggul 09:00–17:00; Del Mondo 06:00–24:00. Taejongdae’s loop '
               'bus does not run on Mondays; the Gwangalli drone show has no show today (next: countdown 31 December '
               '23:50); the Han River Christmas Market at Ttukseom ended on 27 December (night sauna 24–31 '
               'December). Gwanghwamun Market 17:30–22:00 and Seoul Light Gwanghwamun 18:00–23:00; Cheonggyecheon '
               'lanterns 18:00–23:00. Weather: no heavy snow advisory is in effect in Seoul, Incheon or Gyeonggi — '
               'the Gyeonggi (Pocheon, Gapyeong) advisory was lifted at 06:30 (KMA 12-339), after Yeoncheon at 05:50 '
               '(KMA 12-337) — and no preliminary advisory (KMA 12-66, 04:20); heavy snow advisories remain only '
               'outside the regions this page tracks (Gangwon, Jeonbuk). Snow ends around 06:00, heavy in north-east '
               'Gyeonggi at 1–3 cm/h (KMA commentary 12-136, 04:40), and Seoul is 2 °C at its warmest. In Jeju all '
               'land weather warnings were lifted at 00:00 (KMA 12-328 / Jeju 12-87); a wind-wave advisory stays for '
               'the Jeju sea zones (the wind-wave advisory for Jeju northern and western coastal waters and the '
               'South Sea western far sea is lifted at 08:00, KMA 12-338), and Jeju Airport windshear runs to 18:00 '
               'and strong wind to 09:00 with four flights pre-cancelled today. Ahead: Tuesday 29 December '
               'Gyeongbokgung, Jongmyo and Jagalchi Market (fifth Tuesday) close; Wednesday 30 December Jamae Guksu '
               'closes, the National Museum and MMCA Seoul open to 21:00; Thursday 31 December no closures '
               '(Gwangalli countdown 23:50, N Seoul Tower cable car to 24:00); Friday 1 January DDP, The Hyundai '
               'Seoul, Jinju-jip, the National Museum, Leeum and MMCA Seoul close (6), plus the Heuinyeoul info '
               'centre and the N Seoul Tower observatory from 1 January.',
        'badge': 'TODAY — 3 MONDAY CLOSURES · CAPITAL AREA SNOW ADVISORIES LIFTED',
        'status_b': 'Three places close today for their Monday day off: Yukhoe Jamaejip (#41) in Gwangjang Market, '
                    'Deoksugung (#61) and Leeum Museum (#78); all three reopen on Tuesday. Tongin Market is open '
                    '07:00–21:00 (shop by shop): only its lunchbox cafe and coin sales are shut on Mondays, and the '
                    'market closes as a whole only on the third Sunday (next 17 January). Manseon Hof (#38) is open '
                    '12:00–05:00. Monday hours: the National Museum of Korea 09:30–17:30 (last entry 17:00), MMCA '
                    'Seoul 10:00–18:00, Jongmyo timed-entry tours 09:20–16:20, Gyeongbokgung 09:00–17:00 (last entry '
                    '16:00), Coffee Hanyakbang 10:00–22:00, N Seoul Tower 10:00–23:00, Seoul Sky 10:30–22:00, Coex '
                    'Aquarium 10:00–20:00 (last entry 19:00), DDP 10:00–20:00. Weather: no heavy snow advisory is in '
                    'effect in Seoul, Incheon or Gyeonggi — Pocheon·Gapyeong lifted 06:30 (KMA 12-339), Yeoncheon '
                    '05:50 (KMA 12-337); no preliminary advisory (KMA 12-66, 04:20); snow ends around 06:00, heavy '
                    'in north-east Gyeonggi at 1–3 cm/h (KMA commentary 12-136, 04:40), so roads can be icy. In Jeju '
                    'all land weather warnings were lifted at 00:00 (KMA 12-328 / Jeju 12-87); a wind-wave advisory '
                    'stays for the Jeju sea zones (Jeju northern and western coastal waters and the South Sea '
                    'western far sea lifted at 08:00, KMA 12-338) and Jeju Airport windshear runs to 18:00 and '
                    'strong wind to 09:00, with four flights pre-cancelled today. The winter calendar runs as '
                    'planned: Gwanghwamun lights and market every night to 10 January, the Seoul Plaza ice rink to 9 '
                    'February, the year-end late-night bus and taxi plan through 31 December, and the Bosingak bell '
                    'on 31 December.',
        'status_rows': [['Today, Mon 28 Dec',
                         'Three Monday closers shut (#41·61·78); Tongin Market lanes open 07:00–21:00, lunchbox cafe '
                         '& coins shut; Manseon Hof (#38) open 12:00–05:00; National Museum 09:30–17:30, MMCA Seoul '
                         '10:00–18:00, Jongmyo timed-entry tours 09:20–16:20, Coffee Hanyakbang 10:00–22:00; no '
                         'heavy snow advisory in Seoul·Incheon·Gyeonggi — Pocheon·Gapyeong lifted 06:30 (KMA '
                         '12-339), Yeoncheon 05:50 (KMA 12-337); no preliminary advisory (KMA 12-66, 04:20); snow '
                         'ends around 06:00; Jeju land warnings all lifted 00:00 (KMA 12-328), sea wind-wave '
                         'advisory stays, Jeju Airport windshear to 18:00 & strong wind to 09:00, 4 flights '
                         'pre-cancelled'],
                        ['Tomorrow, Tue 29 Dec',
                         'Gyeongbokgung, Jongmyo and Jagalchi Market (fifth Tuesday) close. Clear, 1/−6 °C'],
                        ['Seoul today',
                         'Snow ending around 06:00, −3 °C before dawn and 2 °C at its warmest, 67% precipitation; '
                         'sunrise 07:45, sunset 17:21'],
                        ['Tue 29 – Thu 31 Dec',
                         'Tue: Gyeongbokgung, Jongmyo, Jagalchi Market (fifth Tuesday). Wed: Jamae Guksu; National '
                         'Museum and MMCA Seoul night opening to 21:00; Jongmyo Culture Day general viewing. Thu: no '
                         'closure; Gwangalli countdown 23:50; N Seoul Tower cable car to 24:00; Bosingak bell '
                         '23:15–00:25 — Jongno·Cheonggyecheon-ro·Ujeongguk-ro closed 18:00–07:00, Jonggak station '
                         'closed from 23:00, last trains to 02:00 (full plan in the bell section above)']],
        'go_h': "Today's hours, and the week ahead",
        'go_lead': 'Monday 28 December: Yukhoe Jamaejip, Deoksugung and Leeum Museum close for their Monday day off; '
                   'Tongin Market is open (lunchbox cafe shut), Manseon Hof is open, and 106 of the 109 are open.',
        'go': [['Today, Monday 28 December',
                'Three places close for their Monday day off: Yukhoe Jamaejip (#41, Gwangjang Market), Deoksugung '
                '(#61) and Leeum Museum (#78); all three reopen on Tuesday 29 December. Tongin Market lanes and '
                'shops run 07:00–21:00 (shop by shop) — only the lunchbox cafe and coin sales are shut on Mondays '
                '(the market closes as a whole on the third Sunday only, next 17 January). Manseon Hof (#38) stays '
                'open today 12:00–05:00; the other 106 places are open. Monday hours: the National Museum of Korea '
                '09:30–17:30 (last entry 17:00), MMCA Seoul 10:00–18:00 (the museum’s own hours — the top Kakao '
                'match is a different place, its 10:30–18:30 is not used), Jongmyo is on timed-entry tours today: '
                'Korean tours 09:20, 10:20, 11:20, 12:20, 13:20, 14:20, 15:20 and 16:20 (about 50 minutes, 200 '
                'people each), Gyeongbokgung 09:00–17:00 (last entry 16:00), Coffee Hanyakbang 10:00–22:00, N Seoul '
                'Tower 10:00–23:00, Seoul Sky 10:30–22:00, Coex Aquarium 10:00–20:00 (last entry 19:00), DDP '
                '10:00–20:00, The Hyundai Seoul 10:30–20:00 (official weekday). Taejongdae’s loop bus does not run '
                'on Mondays; Jamae Guksu in Jeju is open 09:00–18:00 (next closed Wednesday 30 December).'],
               ['Capital area: heavy snow advisories all lifted — Pocheon·Gapyeong at 06:30 (KMA 12-339); snow '
                'ending around 06:00',
                'KMA special report 12-339 (issued 06:30 on 28 December 2026, effective 06:30) lifted the heavy snow '
                'advisory for Gyeonggi (Pocheon, Gapyeong) — no heavy snow advisory is now in effect in Seoul, '
                'Incheon or Gyeonggi (the capital area: 0). It follows 12-337 (issued 05:50, effective 05:50), which '
                'lifted Gyeonggi (Yeoncheon) that 12-330 had issued at 01:00, and 12-338 (issued 06:00), which '
                'lifted Gangwon (Cheorwon) at 06:00 and the wind-wave advisory for the South Sea western far sea and '
                'the northern and western Jeju coastal waters at 08:00. Special report 12-335 (issued 04:10) had '
                'issued the advisory for Gyeonggi (Pocheon, Gapyeong) and Jeonbuk (Muju), outside the regions this '
                'page tracks, and 12-336 (issued 05:45) added Jeonbuk (Wanju). Heavy snow advisories remain outside '
                'the regions this page tracks: Gangwon (Yanggu plain at warning level; Chuncheon, Hwacheon, Goseong '
                'highlands, Hongcheon, Inje, Yanggu highlands) and Jeonbuk (Wanju, Jinan, Muju). The advisories that '
                'had covered the rest of Gyeonggi and Seoul were lifted by 20:30 on 27 December (12-321, 12-323) and '
                'the cold-wave warning and advisory at 10:00 (12-302). Preliminary report 12-66 (issued 04:20) lists '
                'no preliminary advisory: the heavy snow preliminary advisory planned for early this morning for '
                'Gyeonggi (Dongducheon, Yangju, north-east and north-west Paju) was lifted as the chance of a formal '
                'advisory fell. KMA commentary 12-136 (issued 04:40): snow ends around 06:00 at 1–3 cm an hour in '
                'north-east Gyeonggi, with 1–5 cm expected today in north-east Gyeonggi and 1–3 cm elsewhere in the '
                'capital area. Melted snow can freeze overnight — take care on icy roads and pavements.'],
               ['The week ahead',
                'Tuesday 29: Gyeongbokgung, Jongmyo and Jagalchi Market (fifth Tuesday of December) close. Wednesday '
                '30: Jamae Guksu closes; the National Museum and MMCA Seoul open to 21:00; Jongmyo general viewing '
                'for Culture Day. Thursday 31: no closures — Gwangalli countdown 23:50, N Seoul Tower cable car to '
                '24:00, Jongmyo timed-entry day. Friday 1 January: DDP, The Hyundai Seoul, Jinju-jip, the National '
                'Museum, Leeum and MMCA Seoul close (6); the Heuinyeoul info centre is shut and the N Seoul Tower '
                'observatory is closed 1 January–31 March. Open on 1 January: Gyeongbokgung 09:00–17:00, Deoksugung '
                '09:00–21:00, Jongmyo 09:00–17:30, Coffee Hanyakbang 11:00–20:00, Daeseong Galbi 11:00–21:00, Tongin '
                'lunchbox cafe 11:00–16:00, Onion Anguk 09:00–22:00, Del Mondo 06:00–24:00, Seoul Sky 10:30–23:00, '
                'Coex Aquarium 10:00–20:00.'],
               ['Tongin Market on Mondays',
                'The market lanes and shops run 07:00–21:00 (shop by shop) — only the lunchbox cafe and coin sales '
                'are closed on Mondays (the cafe runs 11:00–15:00, and 11:00–16:00 on Saturdays and Sundays). The '
                'market closes as a whole on the third Sunday only (next 17 January 2027). The customer centre is '
                'being rebuilt to 30 January 2027.'],
               ['Today in Seoul',
                'Monday hours: the National Museum of Korea 09:30–17:30 (last entry 17:00), MMCA Seoul 10:00–18:00, '
                'Jongmyo timed-entry Korean tours 09:20–16:20 (8 tours, about 50 minutes, 200 people each), '
                'Gyeongbokgung 09:00–17:00 (last entry 16:00), Coffee Hanyakbang 10:00–22:00, N Seoul Tower '
                '10:00–23:00, Seoul Sky 10:30–22:00, Coex Aquarium 10:00–20:00 (last entry 19:00), DDP 10:00–20:00, '
                'The Hyundai Seoul 10:30–20:00 (official weekday). Gwanghwamun Market 17:30–22:00, Seoul Light '
                '18:00–23:00, Cheonggyecheon lanterns 18:00–23:00.'],
               ['Today in Busan and Jeju',
                'Taejongdae’s loop bus does not run on Mondays; the park is open 05:00–24:00. The Gwangalli drone '
                'show has no show today (regular Saturdays; next: countdown 31 December 23:50). Jamae Guksu is open '
                '09:00–18:00 (next Wednesday closure 30 December); Manjanggul opens 09:00–17:00 (next '
                'first-Wednesday closure 6 January 2027). In Jeju all land weather warnings were lifted at 00:00 '
                '(KMA 12-328 / Jeju 12-87); a wind-wave advisory stays for the Jeju sea zones (northern and western '
                'Jeju coastal waters lifted at 08:00, KMA 12-338); Jeju Airport windshear runs to 18:00 and strong '
                'wind to 09:00, and four flights are pre-cancelled today.'],
               ['Where to check',
                'The Tongin notice carried in the spot, the palace rule behind the holiday list, KMA special reports '
                '12-330, 12-335, 12-336, 12-337, 12-338, 12-339, 12-321, 12-323 and 12-328, preliminary report '
                '12-66, commentary 12-136 and weather information 12-73, and the airport weather at amo.go.kr — each '
                'row links its own source at the foot of this page.']],
        'wx_h': 'Seoul today: snow, 2/−3 °C, 67% precipitation',
        'wx_b': 'Snow ending around 06:00, −3 °C before dawn and 2 °C at its warmest in the afternoon, 67% chance of '
                'precipitation. Tuesday clears: mostly clear 1/−6 °C; Wednesday mostly cloudy 2/−6 °C. Sunrise '
                '07:45, sunset 17:21.',
        'act': [['Seoul, Incheon and Gyeonggi weather',
                 'No heavy snow advisory is in effect in Seoul, Incheon or Gyeonggi: the advisory for Gyeonggi '
                 '(Pocheon, Gapyeong) was lifted at 06:30 (KMA 12-339), after Gyeonggi (Yeoncheon), issued at 01:00 '
                 '(KMA 12-330), at 05:50 (KMA 12-337) — the capital area is at 0. Heavy snow advisories remain only '
                 'outside the regions this page tracks (Gangwon and Jeonbuk). No heavy snow, cold-wave or '
                 'preliminary advisory is in effect in Seoul or Incheon; the other capital-area advisories were '
                 'lifted by 20:30 on 27 December (12-321, 12-323) and the cold-wave warning and advisory at 10:00 '
                 '(12-302), and the preliminary advisory planned for Gyeonggi (Paju north-west, Paju north-east, '
                 'Yangju, Dongducheon) was lifted at 04:20 (preliminary report 12-66). Snow ends around 06:00 (KMA '
                 'commentary 12-136, 04:40) at 1–3 cm an hour in north-east Gyeonggi; 1–5 cm more is expected there '
                 'today and 1–3 cm elsewhere in the capital area. Snow that fell overnight can freeze, so watch for '
                 'icy roads and pavements on the way out and to the airport.'],
                ['In Seoul today',
                 'A Monday when the city is mostly open: three places close for their Monday day off (Yukhoe '
                 'Jamaejip, Deoksugung, Leeum), Tongin Market lanes run 07:00–21:00 with only the lunchbox cafe '
                 'shut, Gyeongbokgung 09:00–17:00, the National Museum to 17:30, MMCA Seoul to 18:00, Jongmyo on '
                 'timed-entry tours 09:20–16:20, Coffee Hanyakbang 10:00–22:00, N Seoul Tower to 23:00. Lights '
                 '18:00–23:00 and the Gwanghwamun market 17:30–22:00. Line 5 to Gwanghwamun — a warm coat and '
                 'waterproof shoes, −3 °C before dawn.'],
                ['Tomorrow, Tuesday',
                 'Gyeongbokgung, Jongmyo and Jagalchi Market (fifth Tuesday of December) close. Seoul clears: mostly '
                 'clear 1/−6 °C.'],
                ['Jeju and Busan',
                 'The Gwangalli drone show does not fly today; the next round is the countdown on 31 December at '
                 '23:50. Taejongdae’s loop bus does not run on Mondays (the park is open 05:00–24:00). Jamae Guksu '
                 'is open today 09:00–18:00 (next Wednesday closure 30 December). Manjanggul opens 09:00–17:00 today '
                 '(next first-Wednesday closure 6 January 2027). Jeju: all land weather advisories were lifted at '
                 '00:00 (KMA 12-328 / Jeju 12-87) — a wind-wave advisory stays for the Jeju sea zones (northern and '
                 'western Jeju coastal waters lifted at 08:00, KMA 12-338); Jeju Airport windshear runs to 18:00 and '
                 'strong wind to 09:00, and four flights are pre-cancelled today. Check your airline and the '
                 'airport’s official channel before leaving.']],
        'faq': [['Is Jamae Guksu open today?',
                 'Yes. Jamae Guksu closes every Wednesday, so it is open today, Monday 28 December, 09:00–18:00, '
                 'with a break from 14:30 to 16:10 and the last order at 17:50; its next Wednesday closure is 30 '
                 'December. The queue is shortest outside the lunch hour.'],
                ['Is the Seongsu brewery open today?',
                 'Yes. Seoul Brewery Seongsu runs 12:00–24:00 every day with no regular closing day, and no closure '
                 'notice is open now.'],
                ['What does the Asiana change mean today?',
                 'Nothing changes today: the OZ-to-KE switch finished at 14:00 on 18 December, so award tickets, '
                 'upgrades, Cash & Miles and e-coupons are issued normally, and OZ flight numbers are Korean Air’s '
                 'KE. Tickets already issued still fly.'],
                ['Is anything closed today?',
                 'Three places close today, Monday 28 December: Yukhoe Jamaejip (#41) in Gwangjang Market, '
                 'Deoksugung (#61) and Leeum Museum (#78) — all for their regular Monday day off. Tongin Market is '
                 'open 07:00–21:00 (shop by shop); only its lunchbox cafe and coin sales are shut on Mondays. '
                 'Manseon Hof (#38) is open today 12:00–05:00. The other 106 of the checked 109 are open. Monday '
                 'hours: the National Museum of Korea 09:30–17:30 (last entry 17:00), MMCA Seoul 10:00–18:00, '
                 'Jongmyo timed-entry tours 09:20–16:20, Gyeongbokgung 09:00–17:00 (last entry 16:00). The list is '
                 'free and needs no account.']],
        'city': [['What to wear',
                  'About 2 °C at its warmest and −3 °C before dawn, with snow ending around 06:00: a warm winter '
                  'coat, gloves, a scarf and waterproof shoes. Snow that fell overnight can freeze, so paths can be '
                  'icy.']],
        'src': [['Apple Weather',
                 ['{src_short}, {time}',
                  'Apple Weather',
                  'https://developer.apple.com/weatherkit/data-source-attribution/',
                  'the Seoul forecast for today: snow, 2 °C high and −3 °C low, 67% chance of precipitation']]]},
 'ja': {'for': '2026-12-28',
        'calm': False,
        'title': '12/28（月）：月曜定休3か所・大雪注意報解除',
        'desc': '確認済み109か所のうち12月28日（月）は月曜定休の3か所（#41・#61・#78）が休み、残る106か所は営業。抱川・加平の大雪注意報は06:30に解除（第12-339号）、ソウル・仁川・京畿は特報なし。ソウルは雪、2/−3℃。',
        'h1': '{cjk_day}ソウル：月曜定休の3か所が休み、通仁市場は営業',
        'sub': '{cjk_date} {time}（韓国時間）確認。確認済み109か所のうち本日12月28日（月）は、月曜の定休日で3か所が休みます — '
               '広蔵市場のユクフェジャメジプ（#41）、徳寿宮（#61）、リウム美術館（#78）で、いずれも12月29日（火）に再開します。通仁市場は07:00〜21:00（店舗により異なる）に営業し、月曜は弁当カフェと両替販売だけが休みです（市場全体の休みは第三日曜のみ、次回2027年1月17日）。乙支路の万善ホフ（#38）は本日も12:00〜05:00営業（乙支路本店、カカオ8332362、定休日なし）。残る106か所は営業しています。月曜の営業時間：国立中央博物館09:30〜17:30（入場17:00まで）、MMCAソウル10:00〜18:00（美術館公式値。カカオ上位の「ソウルソウルソウル」は別施設で10:30〜18:30は使わない）、宗廟は本日（月）時間制観覧日で韓国語解説が09:20・10:20・11:20・12:20・13:20・14:20・15:20・16:20（各約50分・各200人）、景福宮09:00〜17:00（入場16:00まで）、コーヒーハニャクバン10:00〜22:00、Nソウルタワー10:00〜23:00、ソウルスカイ10:30〜22:00、コエックス・アクアリウム10:00〜20:00（最終入場19:00）、DDP '
               '10:00〜20:00、ザ・ヒュンダイ・ソウル10:30〜20:00（平日公式）、チャメグクス09:00〜18:00、万丈窟09:00〜17:00、デルモンド06:00〜24:00。太宗台の周遊バスは月曜運休、広安里ドローンショーは本日なく次回は12月31日23:50のカウントダウン、トゥクソム漢江のクリスマスマーケットは27日に終了（ナイトサウナは12/24〜31）。光化門マーケット17:30〜22:00・ソウルライト18:00〜23:00、清渓川の灯りは18:00〜23:00。天気：ソウル・仁川・京畿に大雪注意報はありません '
               '— 京畿道（抱川・加平）は06:30に解除（第12-339号）、漣川は05:50に解除（第12-337号）。予備特報もなし（第12-66号 '
               '04:20）。大雪注意報は当ページ対象外の江原道・全北に残っています。雪は06:00ごろまで、京畿北東部では1時間に1〜3cmの強い雪（気象庁解説第12-136号 '
               '04:40）、ソウルは最高2℃。済州は00:00に陸上の気象特報がすべて解除され（第12-328号・済州第12-87号）、海上の波高注意報は継続（済州北部・西部前海と南海南西部沖は08:00に解除、第12-338号）、済州空港のウインドシアは18:00まで、強風は09:00までで本日4便が事前欠航。先の予定：12月29日（火）景福宮・宗廟・チャガルチ市場（第5火曜）が休み、12月30日（水）チャメグクス休み・国立中央博物館とMMCAソウルは21:00まで夜間開館、12月31日（木）休み0か所（広安里カウントダウン23:50、Nソウルタワーのケーブルカーは24:00まで）、2027年1月1日（金）はDDP・ザ・ヒュンダイ・ソウル・晋州家・国立中央博物館・リウム美術館・MMCAソウルの6か所が休み、ほかにヒヌル文化村案内センター休みとNソウルタワー展望台の1月1日〜3月31日休業開始。',
        'badge': '本日 — 月曜定休3か所・大雪注意報は解除',
        'status_b': '本日12月28日（月）は月曜の定休日で3か所が休みます：広蔵市場のユクフェジャメジプ（#41）、徳寿宮（#61）、リウム美術館（#78）で、3か所とも火曜に再開します。通仁市場は07:00〜21:00（店舗により異なる）に営業し、月曜は弁当カフェと両替販売だけが休みです（市場全体の休みは第三日曜のみ、次回1月17日）。万善ホフ（#38）は12:00〜05:00営業。月曜の営業時間：国立中央博物館09:30〜17:30（入場17:00まで）、MMCAソウル10:00〜18:00、宗廟は時間制観覧日で09:20〜16:20、景福宮09:00〜17:00（入場16:00まで）、コーヒーハニャクバン10:00〜22:00、Nソウルタワー10:00〜23:00、ソウルスカイ10:30〜22:00、コエックス・アクアリウム10:00〜20:00（最終入場19:00）、DDP '
                    '10:00〜20:00。天気：ソウル・仁川・京畿に大雪注意報はありません — '
                    '抱川・加平は06:30に解除（第12-339号）、漣川は05:50に解除（第12-337号）。予備特報なし（第12-66号 '
                    '04:20）。雪は06:00ごろまで、京畿北東部では1時間に1〜3cm（解説第12-136号 '
                    '04:40）で、道路が凍ることがあります。済州は00:00に陸上の特報がすべて解除され（第12-328号・済州第12-87号）、海上の波高注意報は継続（済州北部・西部前海などは08:00に解除、第12-338号）、済州空港のウインドシアは18:00まで、強風は09:00までで、本日4便が事前欠航しています。冬のカレンダーは予定通り：光化門のライトとマーケットは1月10日まで毎晩、ソウル広場アイスリンクは2月9日まで、年末の深夜バス・タクシー対策は12月31日まで、除夜の鐘は12月31日です。',
        'status_rows': [['本日 12/28（月）',
                         '月曜定休3か所（#41・61・78）が休み。通仁市場は07:00〜21:00で市場のみ営業（弁当カフェ・両替は休み）。万善ホフ（#38）は12:00〜05:00営業。国立中央博物館09:30〜17:30、MMCAソウル10:00〜18:00、宗廟は時間制観覧日09:20〜16:20、コーヒーハニャクバン10:00〜22:00。ソウル・仁川・京畿は大雪注意報なし '
                         '— 抱川・加平は06:30解除（第12-339号）、漣川は05:50解除（第12-337号）。予備特報なし（第12-66号 '
                         '04:20）。雪は06:00ごろまで。済州は00:00に陸上特報すべて解除（第12-328号）、海上の波高注意報継続、済州空港のウインドシアは18:00まで・強風は09:00まで、4便が事前欠航'],
                        ['明日 12/29（火）', '景福宮・宗廟・チャガルチ市場（第5火曜）が休み。晴れ、1/−6℃'],
                        ['ソウル天気', '雪は06:00ごろまで、明け方−3℃・最高2℃、降水確率67%。日の出07:45、日の入り17:21'],
                        ['12/29（火）〜31（木）',
                         '火：景福宮・宗廟・チャガルチ市場（第5火曜）。水：チャメグクス休み、国立中央博物館とMMCAソウルは21:00まで夜間開館、宗廟は文化がある日で一般観覧。木：休み0か所、広安里カウントダウン23:50、Nソウルタワーのケーブルカーは24:00まで、除夜の鐘23:15〜00:25 '
                         '— 鍾路・清渓川路・郵政局路は18:00〜07:00通行止め、鍾閣駅は23:00から無停車、終電は02:00まで（詳細は上の除夜の鐘の項）']],
        'go_h': '今日の営業時間と今週の予定',
        'go_lead': '12月28日（月）：ユクフェジャメジプ・徳寿宮・リウムが月曜定休。通仁市場は営業（弁当カフェは休み）、万善ホフは営業、109か所のうち106か所が営業しています。',
        'go': [['本日 12月28日（月）',
                '月曜の定休日で3か所が休みます：ユクフェジャメジプ（#41、広蔵市場）、徳寿宮（#61）、リウム美術館（#78）で、いずれも12月29日（火）に再開します。通仁市場の路地と店舗は07:00〜21:00（店舗により異なる）に営業し、月曜は弁当カフェと両替販売だけが休みです（市場全体の休みは第三日曜のみ、次回1月17日）。万善ホフ（#38）は本日も12:00〜05:00営業、残る106か所は営業しています。月曜の営業時間：国立中央博物館09:30〜17:30（入場17:00まで）、MMCAソウル10:00〜18:00（美術館公式値。カカオ上位の「ソウルソウルソウル」は別施設で10:30〜18:30は使わない）、宗廟は本日時間制観覧日で韓国語解説09:20・10:20・11:20・12:20・13:20・14:20・15:20・16:20（各約50分・各200人）、景福宮09:00〜17:00（入場16:00まで）、コーヒーハニャクバン10:00〜22:00、Nソウルタワー10:00〜23:00、ソウルスカイ10:30〜22:00、コエックス・アクアリウム10:00〜20:00（最終入場19:00）、DDP '
                '10:00〜20:00、ザ・ヒュンダイ・ソウル10:30〜20:00（平日公式）。太宗台の周遊バスは月曜運休、済州のチャメグクスは09:00〜18:00営業（次の水曜休みは12月30日）。'],
               ['首都圏：大雪注意報はすべて解除 — 抱川・加平は06:30解除（第12-339号）、雪は06:00ごろまで',
                '気象庁特報第12-339号（2026年12月28日06:30発表・06:30発効）は京畿道（抱川、加平）の大雪注意報を解除しました — '
                'ソウル・仁川・京畿に発効中の大雪注意報はなく、首都圏は0です。第12-337号（05:50発表・05:50発効）は01:00に第12-330号で発表した京畿道（漣川）の大雪注意報を解除し、第12-338号（06:00発表）は江原道（鉄原）の大雪注意報を06:00に、南海南西部沖と済州北部・西部前海の波高注意報を08:00に解除しました。第12-335号（04:10発表）は京畿道（抱川、加平）と全北（茂朱）に大雪注意報を発表しており（全北は当ページの対象外）、第12-336号（05:45発表）は全北（完州）に発表しました。大雪注意報は当ページの対象外である江原道（楊口平地は警報、春川、華川、高城山地、洪川、麟蹄、楊口山地）と全北（完州、鎮安、茂朱）に残っています。ソウル・京畿の他の地域の注意報は前日20:30までに（第12-321号・第12-323号）、寒波警報・注意報は10:00に（第12-302号）解除されています。予備特報第12-66号（04:20発表）は予備特報なし：今朝早くに予定されていた京畿道（東豆川、楊州、坡州北東部・北西部）の大雪予備特報は、正式な特報の発表可能性が下がり解除されました。気象庁解説第12-136号（04:40発表）：京畿北東部の雪は06:00ごろまで1時間に1〜3cm、今日の予想降雪量は京畿北東部1〜5cm、首都圏のその他1〜3cm。夜間に積もった雪が凍ることがあるため、凍結した道路や歩道に注意してください。'],
               ['今週の予定',
                '12月29日（火）：景福宮・宗廟・チャガルチ市場（12月の第5火曜）が休み。12月30日（水）：チャメグクス休み、国立中央博物館とMMCAソウルは21:00まで夜間開館、宗廟は文化がある日で一般観覧。12月31日（木）：休み0か所 '
                '— '
                '広安里カウントダウン23:50、Nソウルタワーのケーブルカーは24:00まで、宗廟は時間制観覧日。2027年1月1日（金）：DDP・ザ・ヒュンダイ・ソウル・晋州家・国立中央博物館・リウム美術館・MMCAソウルの6か所が休み、ヒヌル文化村の案内センターも休み、Nソウルタワー展望台は1月1日〜3月31日休業。1月1日の営業：景福宮09:00〜17:00、徳寿宮09:00〜21:00、宗廟09:00〜17:30、コーヒーハニャクバン11:00〜20:00、テソンカルビ11:00〜21:00、通仁の弁当カフェ11:00〜16:00、オニオン安国09:00〜22:00、デルモンド06:00〜24:00、ソウルスカイ10:30〜23:00、コエックス・アクアリウム10:00〜20:00。'],
               ['月曜の通仁市場',
                '市場の路地と店舗は07:00〜21:00（店舗により異なる）に営業し、月曜は弁当カフェと両替販売だけが休みです（カフェは11:00〜15:00、土・日は11:00〜16:00）。市場全体の休みは第三日曜のみ（次回2027年1月17日）。お客様センターは2027年1月30日まで改修中です。'],
               ['今日のソウル',
                '月曜の営業時間：国立中央博物館09:30〜17:30（入場17:00まで）、MMCAソウル10:00〜18:00、宗廟は時間制観覧の韓国語解説09:20〜16:20（8回、各約50分・各200人）、景福宮09:00〜17:00（入場16:00まで）、コーヒーハニャクバン10:00〜22:00、Nソウルタワー10:00〜23:00、ソウルスカイ10:30〜22:00、コエックス・アクアリウム10:00〜20:00（最終入場19:00）、DDP '
                '10:00〜20:00、ザ・ヒュンダイ・ソウル10:30〜20:00（平日公式）。光化門マーケット17:30〜22:00、ソウルライト18:00〜23:00、清渓川の灯り18:00〜23:00。'],
               ['今日の釜山・済州',
                '太宗台の周遊バスは月曜運休（公園は05:00〜24:00開園）。広安里ドローンショーは本日なく（定期は土曜、次回は12月31日23:50のカウントダウン）。チャメグクスは09:00〜18:00営業（次の水曜休みは12月30日）、万丈窟は09:00〜17:00営業（次の第1水曜休館は2027年1月6日）。済州は00:00に陸上の気象特報がすべて解除され（第12-328号・済州第12-87号）、海上の波高注意報は継続（済州北部・西部前海は08:00に解除、第12-338号）、済州空港のウインドシアは18:00まで、強風は09:00までで本日4便が事前欠航。'],
               ['確認先',
                '通仁の案内、休館日一覧の根拠となる宮殿の規則、気象庁特報第12-330号・第12-335号・第12-336号・第12-337号・第12-338号・第12-339号・第12-321号・第12-323号・第12-328号、予備特報第12-66号、解説第12-136号と気象情報第12-73号、amo.go.krの空港気象 '
                '— 各行の出典はこのページ末尾にリンクしています。']],
        'wx_h': '本日のソウル：雪、2/−3℃、降水確率67%',
        'wx_b': '雪は06:00ごろまで、明け方−3℃・午後最高2℃、降水確率67%。火曜は晴れて1/−6℃、水曜はくもり時々晴れ2/−6℃。日の出07:45、日の入り17:21。',
        'act': [['ソウル・仁川・京畿の天気',
                 'ソウル・仁川・京畿に大雪注意報は発効していません：京畿道（抱川、加平）の大雪注意報は06:30に解除され（第12-339号）、01:00に第12-330号で発表された京畿道（漣川）の大雪注意報も05:50に解除されました（第12-337号）— '
                 '首都圏は0です。大雪注意報は当ページの対象外の江原道・全北にのみ残っています。ソウル・仁川に大雪・寒波・予備特報はありません：その他の首都圏の注意報は前日20:30までに（第12-321号・第12-323号）、寒波警報・注意報は10:00に（第12-302号）解除され、京畿道（坡州北西部・北東部、楊州、東豆川）に予定されていた大雪予備特報も04:20に解除されました（予備特報第12-66号）。雪は06:00ごろまで、京畿北東部では1時間に1〜3cm続きます（気象庁解説第12-136号 '
                 '04:40）。追加の予想降雪量は京畿北東部1〜5cm、首都圏のその他1〜3cm。夜間に積もった雪が凍ることがあるため、外出時や空港への移動では凍結した道路と歩道に注意してください。'],
                ['今日のソウル',
                 '街はほぼ通常どおりの月曜です：月曜定休で3か所（ユクフェジャメジプ・徳寿宮・リウム）が休み、通仁市場は07:00〜21:00で弁当カフェだけ休み、景福宮09:00〜17:00、国立中央博物館は17:30まで、MMCAソウルは18:00まで、宗廟は時間制観覧09:20〜16:20、コーヒーハニャクバン10:00〜22:00、Nソウルタワーは23:00まで。ライトは18:00〜23:00、光化門マーケットは17:30〜22:00。5号線で光化門へ '
                 '— 暖かいコートと防水の靴を。明け方−3℃。'],
                ['明日 火曜', '景福宮・宗廟・チャガルチ市場（12月の第5火曜）が休み。ソウルは晴れ、おおむね晴れ1/−6℃。'],
                ['済州・釜山',
                 '広安里ドローンショーは本日飛びません。次回は12月31日23:50のカウントダウンです。太宗台の周遊バスは月曜運休（公園は05:00〜24:00開園）。チャメグクスは本日09:00〜18:00営業（次の水曜休みは12月30日）。万丈窟は本日09:00〜17:00営業（次の第1水曜休館は2027年1月6日）。済州は00:00に陸上の気象特報がすべて解除され（第12-328号・済州第12-87号）— '
                 '海上の波高注意報は継続（済州北部・西部前海は08:00に解除、第12-338号）、済州空港のウインドシアは18:00まで、強風は09:00までで本日4便が事前欠航。出発前に航空会社と空港の公式発表を確認してください。']],
        'faq': [['チャメグクスは今日開いていますか？',
                 'はい。毎週水曜休みなので、本日12月28日（月）は営業しています。09:00〜18:00、14:30〜16:10が休憩、ラストオーダー17:50で、次の水曜休みは12月30日。列が最も短いのは昼どきを外した時間です。'],
                ['聖水の醸造所は今日開いていますか？', 'はい。ソウルブルワリー聖水は定休日なしで毎日12:00〜24:00営業しており、現在休業の案内はありません。'],
                ['アシアナの変更で今日気をつけることは？',
                 '今日は何も変わりません：OZからKEへの切り替えは12月18日14:00に完了し、特典航空券・アップグレード・Cash & '
                 'Miles・eクーポンは通常どおり発行されます。OZ便名は大韓航空のKE便です。発行済みの航空券はそのまま使えます。'],
                ['今日休みの場所はありますか？',
                 '本日12月28日（月）は3か所が休みです：広蔵市場のユクフェジャメジプ（#41）、徳寿宮（#61）、リウム美術館（#78）— '
                 'いずれも月曜の定休日です。通仁市場は07:00〜21:00（店舗により異なる）に営業し、月曜は弁当カフェと両替販売だけが休みです。万善ホフ（#38）は本日12:00〜05:00営業。確認済み109か所の残る106か所は営業しています。月曜の営業時間：国立中央博物館09:30〜17:30（入場17:00まで）、MMCAソウル10:00〜18:00、宗廟は時間制観覧09:20〜16:20、景福宮09:00〜17:00（入場16:00まで）。一覧は無料でアカウントも不要です。']],
        'city': [['服装', '最高2℃、明け方−3℃、雪は06:00ごろまで：暖かい冬のコート、手袋、マフラー、防水の靴を。夜間に積もった雪が凍ることがあるため、道が凍っていることがあります。']],
        'src': [['Apple Weather',
                 ['{src_short}, {time}',
                  'Apple Weather',
                  'https://developer.apple.com/weatherkit/data-source-attribution/',
                  '本日のソウル予報：雪、最高2℃・最低−3℃、降水確率67%']]]},
 'tw': {'for': '2026-12-28',
        'calm': False,
        'title': '週一 12/28：週一公休 3 處・首都圈大雪注意報解除',
        'desc': '已核對的 109 處今天（12 月 28 日週一）有 3 處固定公休（#41、#61、#78），其餘 106 處開放。通仁市場市場區營業、便當咖啡館休。抱川・加平大雪注意報 06:30 解除（第 '
                '12-339 號），首爾・仁川・京畿無特報。首爾雪，2/−3°C。',
        'h1': '{cjk_day}首爾：週一公休 3 處，通仁市場照常營業',
        'sub': '{cjk_date} {time}（韓國時間）核對。已核對的 109 處中，今天 12 月 28 日（週一）有 3 處因週一固定公休而休息 — '
               '廣藏市場的肉膾姊妹店（#41）、德壽宮（#61）、Leeum 美術館（#78），三處都在 12 月 29 日（週二）重新開放。通仁市場 '
               '07:00–21:00（各店不同）營業，週一只有便當咖啡館與銅錢販售休息（整個市場只在第三個週日公休，下一次 2027 年 1 月 17 日）。乙支路的萬善 Hof（#38）今天照常 '
               '12:00–05:00 營業（乙支路本店，Kakao 8332362，無固定公休）。其餘 106 處開放。週一營業時間：國立中央博物館 09:30–17:30（最後入場 17:00）、MMCA 首爾 '
               '10:00–18:00（美術館官方時間；Kakao 搜尋的「首爾首爾首爾」是別處，10:30–18:30 不採用）、宗廟今天（週一）是時間制觀覽日，韓語導覽 '
               '09:20、10:20、11:20、12:20、13:20、14:20、15:20、16:20（每場約 50 分鐘、每場 200 人）、景福宮 09:00–17:00（最後入場 '
               '16:00）、咖啡韓藥房 10:00–22:00、N首爾塔 10:00–23:00、首爾天空 10:30–22:00、COEX 水族館 10:00–20:00（最後入場 19:00）、DDP '
               '10:00–20:00、The Hyundai Seoul 10:30–20:00（平日官方）、姊妹麵條 09:00–18:00、萬丈窟 09:00–17:00、Del Mondo '
               '06:00–24:00。太宗台循環巴士週一停駛；廣安里無人機秀今天沒有演出（下次是 12 月 31 日 23:50 跨年倒數）；纛島漢江公園的聖誕市集已於 27 日結束（夜間三溫暖 '
               '12/24–31）。光化門市集 17:30–22:00、首爾光 18:00–23:00，清溪川燈飾 18:00–23:00。天氣：首爾、仁川、京畿沒有大雪注意報 — 京畿道（抱川・加平）於 06:30 '
               '解除（第 12-339 號），漣川於 05:50 解除（第 12-337 號）；也無預備特報（第 12-66 號 04:20）。大雪注意報只留在本頁範圍外的江原道、全北。降雪到約 '
               '06:00，京畿東北每小時 1〜3 公分（氣象廳解說第 12-136 號 04:40），首爾最高 2°C。濟州在 00:00 解除所有陸上天氣特報（第 12-328 號、濟州第 12-87 '
               '號）；海上風浪注意報持續（濟州北部・西部前海與南海南西部遠海於 08:00 解除，第 12-338 號），濟州機場風切到 18:00、強風到 09:00，今天有 4 班預先取消。接下來：12 月 29 '
               '日（二）景福宮、宗廟、札嘎其市場（第五個週二）休息；12 月 30 日（三）姊妹麵條休息、國立中央博物館與 MMCA 首爾夜間開館到 21:00；12 月 31 日（四）無公休（廣安里倒數 '
               '23:50、N首爾塔纜車到 24:00）；2027 年 1 月 1 日（五）DDP、The Hyundai Seoul、晉州家、國立中央博物館、Leeum、MMCA 首爾 6 '
               '處休息，另有白淺灘文化村服務中心休息，以及 N首爾塔觀景台 1 月 1 日–3 月 31 日休館開始。',
        'badge': '今日 — 週一公休 3 處・大雪注意報解除',
        'status_b': '今天 12 月 28 日（週一）有 3 處因週一固定公休而休息：廣藏市場的肉膾姊妹店（#41）、德壽宮（#61）、Leeum 美術館（#78），三處週二都會重新開放。通仁市場 '
                    '07:00–21:00（各店不同）營業，週一只有便當咖啡館與銅錢販售休息（整個市場只在第三個週日公休，下一次 1 月 17 日）。萬善 Hof（#38）12:00–05:00 '
                    '營業。週一營業時間：國立中央博物館 09:30–17:30（最後入場 17:00）、MMCA 首爾 10:00–18:00、宗廟時間制觀覽 09:20–16:20、景福宮 '
                    '09:00–17:00（最後入場 16:00）、咖啡韓藥房 10:00–22:00、N首爾塔 10:00–23:00、首爾天空 10:30–22:00、COEX 水族館 '
                    '10:00–20:00（最後入場 19:00）、DDP 10:00–20:00。天氣：首爾、仁川、京畿沒有大雪注意報 — 抱川・加平於 06:30 解除（第 12-339 號）、漣川於 '
                    '05:50 解除（第 12-337 號）；無預備特報（第 12-66 號 04:20）；降雪到約 06:00，京畿東北每小時 1〜3 公分（解說第 12-136 號 '
                    '04:40），路面可能結冰。濟州在 00:00 解除所有陸上天氣特報（第 12-328 號、濟州第 12-87 號）；海上風浪注意報持續（濟州北部・西部前海於 08:00 解除，第 '
                    '12-338 號），濟州機場風切到 18:00、強風到 09:00，今天有 4 班預先取消。冬季行程照常：光化門燈光與市集每晚到 1 月 10 日、首爾廣場溜冰場到 2 月 9 '
                    '日、年末深夜公車與計程車對策到 12 月 31 日、除夕敲鐘在 12 月 31 日。',
        'status_rows': [['今天 12/28（一）',
                         '週一公休 3 處（#41・61・78）休息；通仁市場 07:00–21:00 市場區營業（便當咖啡館・銅錢休息）；萬善 Hof（#38）12:00–05:00 營業；國立中央博物館 '
                         '09:30–17:30、MMCA 首爾 10:00–18:00、宗廟時間制觀覽 09:20–16:20、咖啡韓藥房 10:00–22:00；首爾・仁川・京畿無大雪注意報 — '
                         '抱川・加平 06:30 解除（第 12-339 號）、漣川 05:50 解除（第 12-337 號）；無預備特報（第 12-66 號 04:20）；降雪到約 06:00；濟州 '
                         '00:00 陸上特報全部解除（第 12-328 號），海上風浪注意報持續，濟州機場風切到 18:00・強風到 09:00、4 班預先取消'],
                        ['明天 12/29（二）', '景福宮、宗廟、札嘎其市場（第五個週二）休息。晴，1/−6°C'],
                        ['首爾天氣', '降雪到約 06:00，清晨 −3°C、最高 2°C，降水機率 67%；日出 07:45、日落 17:21'],
                        ['12/29（二）至 31（四）',
                         '二：景福宮、宗廟、札嘎其市場（第五個週二）。三：姊妹麵條休息；國立中央博物館與 MMCA 首爾夜間開館到 21:00；宗廟文化日一般觀覽。四：無公休；廣安里倒數 '
                         '23:50；N首爾塔纜車到 24:00；除夕敲鐘 23:15–00:25 — 鍾路・清溪川路・郵政局路 18:00–07:00 封閉，鍾閣站 23:00 起不停靠，末班車到 '
                         '02:00（詳見上方除夕敲鐘段落）']],
        'go_h': '今日營業時間與本週預定',
        'go_lead': '12 月 28 日（週一）：肉膾姊妹店、德壽宮、Leeum 因週一公休；通仁市場營業（便當咖啡館休）、萬善 Hof 營業，109 處中有 106 處開放。',
        'go': [['今天 12 月 28 日（週一）',
                '週一固定公休 3 處：肉膾姊妹店（#41，廣藏市場）、德壽宮（#61）、Leeum 美術館（#78），三處都在 12 月 29 日（週二）重新開放。通仁市場的巷弄與店家 '
                '07:00–21:00（各店不同）營業，週一只有便當咖啡館與銅錢販售休息（整個市場只在第三個週日公休，下一次 1 月 17 日）。萬善 Hof（#38）今天照常 12:00–05:00 營業；其餘 '
                '106 處開放。週一營業時間：國立中央博物館 09:30–17:30（最後入場 17:00）、MMCA 首爾 10:00–18:00（美術館官方時間；Kakao '
                '搜尋的「首爾首爾首爾」是別處，10:30–18:30 不採用）、宗廟今天時間制觀覽，韓語導覽 09:20、10:20、11:20、12:20、13:20、14:20、15:20、16:20（每場約 '
                '50 分鐘、每場 200 人）、景福宮 09:00–17:00（最後入場 16:00）、咖啡韓藥房 10:00–22:00、N首爾塔 10:00–23:00、首爾天空 '
                '10:30–22:00、COEX 水族館 10:00–20:00（最後入場 19:00）、DDP 10:00–20:00、The Hyundai Seoul '
                '10:30–20:00（平日官方）。太宗台循環巴士週一停駛；濟州姊妹麵條 09:00–18:00 營業（下次週三公休 12 月 30 日）。'],
               ['首都圈：大雪注意報全部解除 — 抱川・加平 06:30 解除（第 12-339 號）、降雪到約 06:00',
                '氣象廳特報第 12-339 號（2026 年 12 月 28 日 06:30 發布・06:30 生效）解除京畿道（抱川、加平）大雪注意報 — 首爾、仁川、京畿已沒有生效中的大雪注意報（首都圈 '
                '0）。第 12-337 號（05:50 發布・05:50 生效）解除 01:00 由第 12-330 號發布的京畿道（漣川）大雪注意報；第 12-338 號（06:00 發布）於 06:00 '
                '解除江原道（鐵原）大雪注意報，並於 08:00 解除南海南西部遠海與濟州北部・西部前海的風浪注意報。第 12-335 號（04:10 '
                '發布）曾對京畿道（抱川、加平）與全北（茂朱）發布大雪注意報（全北不在本頁範圍），第 12-336 號（05:45 '
                '發布）另對全北（完州）發布。大雪注意報只留在本頁範圍外的江原道（楊口平地為警報，春川、華川、高城山地、洪川、麟蹄、楊口山地）與全北（完州、鎮安、茂朱）。首爾與京畿其餘地區的注意報已於前一日 '
                '20:30 前解除（第 12-321 號・第 12-323 號），寒流警報與注意報於 10:00 解除（第 12-302 號）。預備特報第 12-66 號（04:20 '
                '發布）表示沒有預備特報：原定今晨京畿道（東豆川、楊州、坡州東北部・西北部）的大雪預備特報，因正式特報發布可能性下降而解除。氣象廳解說第 12-136 號（04:40 發布）：京畿東北的降雪到約 '
                '06:00，每小時 1〜3 公分。夜間積雪可能結冰，請注意結冰道路與人行道。'],
               ['本週預定',
                '12 月 29 日（二）：景福宮、宗廟、札嘎其市場（12 月第五個週二）休息。12 月 30 日（三）：姊妹麵條休息；國立中央博物館與 MMCA 首爾夜間開館到 21:00；宗廟文化日一般觀覽。12 '
                '月 31 日（四）：無公休 — 廣安里倒數 23:50、N首爾塔纜車到 24:00、宗廟時間制觀覽日。2027 年 1 月 1 日（五）：DDP、The Hyundai '
                'Seoul、晉州家、國立中央博物館、Leeum、MMCA 首爾 6 處休息；白淺灘文化村服務中心休息；N首爾塔觀景台 1 月 1 日–3 月 31 日休館。1 月 1 日開放：景福宮 '
                '09:00–17:00、德壽宮 09:00–21:00、宗廟 09:00–17:30、咖啡韓藥房 11:00–20:00、大成排骨 11:00–21:00、通仁便當咖啡館 '
                '11:00–16:00、Onion 安國 09:00–22:00、Del Mondo 06:00–24:00、首爾天空 10:30–23:00、COEX 水族館 10:00–20:00。'],
               ['週一的通仁市場',
                '市場巷弄與店家 07:00–21:00（各店不同）營業，週一只有便當咖啡館與銅錢販售休息（咖啡館 11:00–15:00，週六・日 11:00–16:00）。整個市場只在第三個週日公休（下一次 '
                '2027 年 1 月 17 日）。服務中心整修到 2027 年 1 月 30 日。'],
               ['今天在首爾',
                '週一營業時間：國立中央博物館 09:30–17:30（最後入場 17:00）、MMCA 首爾 10:00–18:00、宗廟時間制觀覽韓語導覽 09:20–16:20（8 場，每場約 50 '
                '分鐘、200 人）、景福宮 09:00–17:00（最後入場 16:00）、咖啡韓藥房 10:00–22:00、N首爾塔 10:00–23:00、首爾天空 10:30–22:00、COEX 水族館 '
                '10:00–20:00（最後入場 19:00）、DDP 10:00–20:00、The Hyundai Seoul 10:30–20:00（平日官方）。光化門市集 17:30–22:00、首爾光 '
                '18:00–23:00、清溪川燈飾 18:00–23:00。'],
               ['今天在釜山・濟州',
                '太宗台循環巴士週一停駛（公園 05:00–24:00 開放）。廣安里無人機秀今天沒有（定期為週六，下一次 12 月 31 日 23:50 跨年倒數）。姊妹麵條 09:00–18:00 '
                '營業（下次週三公休 12 月 30 日）；萬丈窟 09:00–17:00 營業（下次第一個週三休館 2027 年 1 月 6 日）。濟州 00:00 解除所有陸上天氣特報（第 12-328 '
                '號、濟州第 12-87 號）；海上風浪注意報持續（濟州北部・西部前海於 08:00 解除，第 12-338 號）；濟州機場風切到 18:00、強風到 09:00，今天 4 班預先取消。'],
               ['查證來源',
                '通仁公告、休館日清單背後的宮殿規則、氣象廳特報第 12-330 號・第 12-335 號・第 12-336 號・第 12-337 號・第 12-338 號・第 12-339 號・第 12-321 '
                '號・第 12-323 號・第 12-328 號、預備特報第 12-66 號、解說第 12-136 號與氣象資訊第 12-73 號、amo.go.kr 機場氣象 — 每列來源都連結於本頁下方。']],
        'wx_h': '今日首爾：雪，2/−3°C，降水機率 67%',
        'wx_b': '降雪到約 06:00，清晨 −3°C、午後最高 2°C，降水機率 67%。週二轉晴：大致晴朗 1/−6°C；週三多雲 2/−6°C。日出 07:45、日落 17:21。',
        'act': [['首爾・仁川・京畿天氣',
                 '首爾、仁川、京畿已沒有生效中的大雪注意報：京畿道（抱川、加平）的大雪注意報已於 06:30 解除（第 12-339 號），01:00 由第 12-330 號發布的京畿道（漣川）大雪注意報也已於 '
                 '05:50 解除（第 12-337 號）— 首都圈 0。大雪注意報只留在本頁範圍外的江原道、全北。首爾、仁川沒有生效中的大雪、寒流或預備特報：首都圈其他注意報已於前一日 20:30 前解除（第 '
                 '12-321 號・第 12-323 號），寒流警報與注意報於 10:00 解除（第 12-302 號），原定京畿道（坡州西北部・東北部、楊州、東豆川）的大雪預備特報也於 04:20 '
                 '解除（預備特報第 12-66 號）。降雪到約 06:00，京畿東北每小時 1〜3 公分（氣象廳解說第 12-136 號 04:40）。夜間積雪可能結冰，外出或前往機場時請注意結冰的道路與人行道。'],
                ['今天在首爾',
                 '大致正常營業的週一：週一公休 3 處（肉膾姊妹店、德壽宮、Leeum）休息，通仁市場 07:00–21:00 只有便當咖啡館休，景福宮 09:00–17:00、國立中央博物館到 '
                 '17:30、MMCA 首爾到 18:00、宗廟時間制觀覽 09:20–16:20、咖啡韓藥房 10:00–22:00、N首爾塔到 23:00。燈光 18:00–23:00、光化門市集 '
                 '17:30–22:00。搭 5 號線到光化門 — 帶上保暖外套與防水鞋，清晨 −3°C。'],
                ['明天 週二', '景福宮、宗廟、札嘎其市場（12 月第五個週二）休息。首爾轉晴：大致晴朗 1/−6°C。'],
                ['濟州・釜山',
                 '廣安里無人機秀今天不飛；下一場是 12 月 31 日 23:50 的跨年倒數。太宗台循環巴士週一停駛（公園 05:00–24:00 開放）。姊妹麵條今天 09:00–18:00 營業（下次週三公休 '
                 '12 月 30 日）。萬丈窟今天 09:00–17:00 營業（下次第一個週三休館 2027 年 1 月 6 日）。濟州：00:00 解除所有陸上天氣特報（第 12-328 號、濟州第 12-87 '
                 '號）— 海上風浪注意報持續（濟州北部・西部前海於 08:00 解除，第 12-338 號）；濟州機場風切到 18:00、強風到 09:00，今天 4 '
                 '班預先取消。出發前請向航空公司及機場官方管道確認。']],
        'faq': [['姊妹麵條今天有開嗎？',
                 '有。它每週三公休，所以今天 12 月 28 日（週一）有開，09:00–18:00、14:30–16:10 休息、最後點餐 17:50，下次週三公休是 12 月 30 '
                 '日。排隊最短的是午餐時段以外的時間。'],
                ['聖水釀酒廠今天有開嗎？', '有。Seoul Brewery 聖水無固定公休，每天 12:00–24:00 營業，目前沒有休業公告。'],
                ['韓亞的變動，今天要注意什麼？',
                 '今天沒有變動：OZ 轉 KE 的切換已於 12 月 18 日 14:00 完成，哩程票・升等・Cash & Miles・e 兌換券都照常發行，OZ 班號就是韓亞／大韓航空的 KE '
                 '航班。已開立的機票照常使用。'],
                ['今天有公休的地方嗎？',
                 '今天 12 月 28 日（週一）有 3 處休息：廣藏市場的肉膾姊妹店（#41）、德壽宮（#61）、Leeum 美術館（#78）— 都是週一固定公休。通仁市場 '
                 '07:00–21:00（各店不同）營業，週一只有便當咖啡館與銅錢販售休息。萬善 Hof（#38）今天 12:00–05:00 營業。已核對的 109 處其餘 106 '
                 '處開放。週一營業時間：國立中央博物館 09:30–17:30（最後入場 17:00）、MMCA 首爾 10:00–18:00、宗廟時間制觀覽 09:20–16:20、景福宮 '
                 '09:00–17:00（最後入場 16:00）。清單免費、不需帳號。']],
        'city': [['穿著', '最高 2°C、清晨 −3°C，降雪到約 06:00：帶件暖和的冬季外套、手套、圍巾和防水鞋。夜間積雪可能結冰，路面可能結冰。']],
        'src': [['Apple Weather',
                 ['{src_short}, {time}',
                  'Apple Weather',
                  'https://developer.apple.com/weatherkit/data-source-attribution/',
                  '今日首爾預報：雪，最高 2°C・最低 −3°C，降水機率 67%']]]},
 'cn': {'for': '2026-12-28',
        'calm': False,
        'title': '周一 12/28：周一公休 3 处・首都圈大雪注意报解除',
        'desc': '已核对的 109 处今天（12 月 28 日周一）有 3 处固定公休（#41、#61、#78），其余 106 处开放。通仁市场市场区营业、便当咖啡馆休。抱川・加平大雪注意报 06:30 解除（第 '
                '12-339 号），首尔・仁川・京畿无特报。首尔雪，2/−3°C。',
        'h1': '{cjk_day}首尔：周一公休 3 处，通仁市场照常营业',
        'sub': '{cjk_date} {time}（韩国时间）核对。已核对的 109 处中，今天 12 月 28 日（周一）有 3 处因周一固定公休而休息 — '
               '广藏市场的肉脍姊妹家（#41）、德寿宫（#61）、Leeum 美术馆（#78），三处都在 12 月 29 日（周二）重新开放。通仁市场 '
               '07:00–21:00（各店不同）营业，周一只有便当咖啡馆与铜钱销售休息（整个市场只在第三个周日公休，下一次 2027 年 1 月 17 日）。乙支路的万善 Hof（#38）今天照常 '
               '12:00–05:00 营业（乙支路本店，Kakao 8332362，无固定公休）。其余 106 处开放。周一营业时间：国立中央博物馆 09:30–17:30（最后入场 17:00）、MMCA 首尔 '
               '10:00–18:00（美术馆官方时间；Kakao 搜索的「首尔首尔首尔」是别处，10:30–18:30 不采用）、宗庙今天（周一）是时间制观览日，韩语导览 '
               '09:20、10:20、11:20、12:20、13:20、14:20、15:20、16:20（每场约 50 分钟、每场 200 人）、景福宫 09:00–17:00（最后入场 '
               '16:00）、咖啡韩药房 10:00–22:00、N首尔塔 10:00–23:00、首尔天空 10:30–22:00、COEX 水族馆 10:00–20:00（最后入场 19:00）、DDP '
               '10:00–20:00、The Hyundai Seoul 10:30–20:00（平日官方）、姊妹面条 09:00–18:00、万丈窟 09:00–17:00、Del Mondo '
               '06:00–24:00。太宗台循环巴士周一停运；广安里无人机秀今天没有演出（下次是 12 月 31 日 23:50 跨年倒数）；纛岛汉江公园的圣诞市集已于 27 日结束（夜间桑拿 '
               '12/24–31）。光化门市集 17:30–22:00、首尔光 18:00–23:00，清溪川灯饰 18:00–23:00。天气：首尔、仁川、京畿没有大雪注意报 — 京畿道（抱川・加平）于 06:30 '
               '解除（第 12-339 号），涟川于 05:50 解除（第 12-337 号）；也无预备特报（第 12-66 号 04:20）。大雪注意报只留在本页范围外的江原道、全北。降雪到约 '
               '06:00，京畿东北每小时 1〜3 厘米（气象厅解说第 12-136 号 04:40），首尔最高 2°C。济州在 00:00 解除所有陆地天气特报（第 12-328 号、济州第 12-87 '
               '号）；海上风浪注意报持续（济州北部・西部前海与南海南西部远海于 08:00 解除，第 12-338 号），济州机场风切到 18:00、强风到 09:00，今天有 4 班预先取消。接下来：12 月 29 '
               '日（二）景福宫、宗庙、扎嘎其市场（第五个周二）休息；12 月 30 日（三）姊妹面条休息、国立中央博物馆与 MMCA 首尔夜间开馆到 21:00；12 月 31 日（四）无公休（广安里倒数 '
               '23:50、N首尔塔缆车到 24:00）；2027 年 1 月 1 日（五）DDP、The Hyundai Seoul、晋州家、国立中央博物馆、Leeum、MMCA 首尔 6 '
               '处休息，另有白浅滩文化村服务中心休息，以及 N首尔塔观景台 1 月 1 日–3 月 31 日休馆开始。',
        'badge': '今日 — 周一公休 3 处・大雪注意报解除',
        'status_b': '今天 12 月 28 日（周一）有 3 处因周一固定公休而休息：广藏市场的肉脍姊妹家（#41）、德寿宫（#61）、Leeum 美术馆（#78），三处周二都会重新开放。通仁市场 '
                    '07:00–21:00（各店不同）营业，周一只有便当咖啡馆与铜钱销售休息（整个市场只在第三个周日公休，下一次 1 月 17 日）。万善 Hof（#38）12:00–05:00 '
                    '营业。周一营业时间：国立中央博物馆 09:30–17:30（最后入场 17:00）、MMCA 首尔 10:00–18:00、宗庙时间制观览 09:20–16:20、景福宫 '
                    '09:00–17:00（最后入场 16:00）、咖啡韩药房 10:00–22:00、N首尔塔 10:00–23:00、首尔天空 10:30–22:00、COEX 水族馆 '
                    '10:00–20:00（最后入场 19:00）、DDP 10:00–20:00。天气：首尔、仁川、京畿没有大雪注意报 — 抱川・加平于 06:30 解除（第 12-339 号）、涟川于 '
                    '05:50 解除（第 12-337 号）；无预备特报（第 12-66 号 04:20）；降雪到约 06:00，京畿东北每小时 1〜3 厘米（解说第 12-136 号 '
                    '04:40），路面可能结冰。济州在 00:00 解除所有陆地天气特报（第 12-328 号、济州第 12-87 号）；海上风浪注意报持续（济州北部・西部前海于 08:00 解除，第 '
                    '12-338 号），济州机场风切到 18:00、强风到 09:00，今天有 4 班预先取消。冬季行程照常：光化门灯光与市集每晚到 1 月 10 日、首尔广场溜冰场到 2 月 9 '
                    '日、年末深夜公交与出租车对策到 12 月 31 日、除夕敲钟在 12 月 31 日。',
        'status_rows': [['今天 12/28（一）',
                         '周一公休 3 处（#41・61・78）休息；通仁市场 07:00–21:00 市场区营业（便当咖啡馆・铜钱休息）；万善 Hof（#38）12:00–05:00 营业；国立中央博物馆 '
                         '09:30–17:30、MMCA 首尔 10:00–18:00、宗庙时间制观览 09:20–16:20、咖啡韩药房 10:00–22:00；首尔・仁川・京畿无大雪注意报 — '
                         '抱川・加平 06:30 解除（第 12-339 号）、涟川 05:50 解除（第 12-337 号）；无预备特报（第 12-66 号 04:20）；降雪到约 06:00；济州 '
                         '00:00 陆地特报全部解除（第 12-328 号），海上风浪注意报持续，济州机场风切到 18:00・强风到 09:00、4 班预先取消'],
                        ['明天 12/29（二）', '景福宫、宗庙、扎嘎其市场（第五个周二）休息。晴，1/−6°C'],
                        ['首尔天气', '降雪到约 06:00，清晨 −3°C、最高 2°C，降水概率 67%；日出 07:45、日落 17:21'],
                        ['12/29（二）至 31（四）',
                         '二：景福宫、宗庙、扎嘎其市场（第五个周二）。三：姊妹面条休息；国立中央博物馆与 MMCA 首尔夜间开馆到 21:00；宗庙文化日一般观览。四：无公休；广安里倒数 '
                         '23:50；N首尔塔缆车到 24:00；除夕敲钟 23:15–00:25 — 钟路・清溪川路・邮政局路 18:00–07:00 封闭，钟阁站 23:00 起不停靠，末班车到 '
                         '02:00（详见上方除夕敲钟段落）']],
        'go_h': '今日营业时间与本周预定',
        'go_lead': '12 月 28 日（周一）：肉脍姊妹家、德寿宫、Leeum 因周一公休；通仁市场营业（便当咖啡馆休）、万善 Hof 营业，109 处中有 106 处开放。',
        'go': [['今天 12 月 28 日（周一）',
                '周一固定公休 3 处：肉脍姊妹家（#41，广藏市场）、德寿宫（#61）、Leeum 美术馆（#78），三处都在 12 月 29 日（周二）重新开放。通仁市场的巷弄与店家 '
                '07:00–21:00（各店不同）营业，周一只有便当咖啡馆与铜钱销售休息（整个市场只在第三个周日公休，下一次 1 月 17 日）。万善 Hof（#38）今天照常 12:00–05:00 营业；其余 '
                '106 处开放。周一营业时间：国立中央博物馆 09:30–17:30（最后入场 17:00）、MMCA 首尔 10:00–18:00（美术馆官方时间；Kakao '
                '搜索的「首尔首尔首尔」是别处，10:30–18:30 不采用）、宗庙今天时间制观览，韩语导览 09:20、10:20、11:20、12:20、13:20、14:20、15:20、16:20（每场约 '
                '50 分钟、每场 200 人）、景福宫 09:00–17:00（最后入场 16:00）、咖啡韩药房 10:00–22:00、N首尔塔 10:00–23:00、首尔天空 '
                '10:30–22:00、COEX 水族馆 10:00–20:00（最后入场 19:00）、DDP 10:00–20:00、The Hyundai Seoul '
                '10:30–20:00（平日官方）。太宗台循环巴士周一停运；济州姊妹面条 09:00–18:00 营业（下次周三公休 12 月 30 日）。'],
               ['首都圈：大雪注意报全部解除 — 抱川・加平 06:30 解除（第 12-339 号）、降雪到约 06:00',
                '气象厅特报第 12-339 号（2026 年 12 月 28 日 06:30 发布・06:30 生效）解除京畿道（抱川、加平）大雪注意报 — 首尔、仁川、京畿已没有生效中的大雪注意报（首都圈 '
                '0）。第 12-337 号（05:50 发布・05:50 生效）解除 01:00 由第 12-330 号发布的京畿道（涟川）大雪注意报；第 12-338 号（06:00 发布）于 06:00 '
                '解除江原道（铁原）大雪注意报，并于 08:00 解除南海南西部远海与济州北部・西部前海的风浪注意报。第 12-335 号（04:10 '
                '发布）曾对京畿道（抱川、加平）与全北（茂朱）发布大雪注意报（全北不在本页范围），第 12-336 号（05:45 '
                '发布）另对全北（完州）发布。大雪注意报只留在本页范围外的江原道（杨口平地为警报，春川、华川、高城山地、洪川、麟蹄、杨口山地）与全北（完州、镇安、茂朱）。首尔与京畿其余地区的注意报已在前一日 '
                '20:30 前解除（第 12-321 号・第 12-323 号），寒潮警报与注意报于 10:00 解除（第 12-302 号）。预备特报第 12-66 号（04:20 '
                '发布）表示没有预备特报：原定今晨京畿道（东豆川、杨州、坡州东北部・西北部）的大雪预备特报，因正式特报发布可能性下降而解除。气象厅解说第 12-136 号（04:40 发布）：京畿东北的降雪到约 '
                '06:00，每小时 1〜3 厘米。夜间积雪可能结冰，请注意结冰道路与人行道。'],
               ['本周预定',
                '12 月 29 日（二）：景福宫、宗庙、扎嘎其市场（12 月第五个周二）休息。12 月 30 日（三）：姊妹面条休息；国立中央博物馆与 MMCA 首尔夜间开馆到 21:00；宗庙文化日一般观览。12 '
                '月 31 日（四）：无公休 — 广安里倒数 23:50、N首尔塔缆车到 24:00、宗庙时间制观览日。2027 年 1 月 1 日（五）：DDP、The Hyundai '
                'Seoul、晋州家、国立中央博物馆、Leeum、MMCA 首尔 6 处休息；白浅滩文化村服务中心休息；N首尔塔观景台 1 月 1 日–3 月 31 日休馆。1 月 1 日开放：景福宫 '
                '09:00–17:00、德寿宫 09:00–21:00、宗庙 09:00–17:30、咖啡韩药房 11:00–20:00、大成排骨 11:00–21:00、通仁便当咖啡馆 '
                '11:00–16:00、Onion 安国 09:00–22:00、Del Mondo 06:00–24:00、首尔天空 10:30–23:00、COEX 水族馆 10:00–20:00。'],
               ['周一的通仁市场',
                '市场巷弄与店家 07:00–21:00（各店不同）营业，周一只有便当咖啡馆与铜钱销售休息（咖啡馆 11:00–15:00，周六・日 11:00–16:00）。整个市场只在第三个周日公休（下一次 '
                '2027 年 1 月 17 日）。服务中心整修到 2027 年 1 月 30 日。'],
               ['今天在首尔',
                '周一营业时间：国立中央博物馆 09:30–17:30（最后入场 17:00）、MMCA 首尔 10:00–18:00、宗庙时间制观览韩语导览 09:20–16:20（8 场，每场约 50 '
                '分钟、200 人）、景福宫 09:00–17:00（最后入场 16:00）、咖啡韩药房 10:00–22:00、N首尔塔 10:00–23:00、首尔天空 10:30–22:00、COEX 水族馆 '
                '10:00–20:00（最后入场 19:00）、DDP 10:00–20:00、The Hyundai Seoul 10:30–20:00（平日官方）。光化门市集 17:30–22:00、首尔光 '
                '18:00–23:00、清溪川灯饰 18:00–23:00。'],
               ['今天在釜山・济州',
                '太宗台循环巴士周一停运（公园 05:00–24:00 开放）。广安里无人机秀今天没有（定期为周六，下一次 12 月 31 日 23:50 跨年倒数）。姊妹面条 09:00–18:00 '
                '营业（下次周三公休 12 月 30 日）；万丈窟 09:00–17:00 营业（下次第一个周三休馆 2027 年 1 月 6 日）。济州 00:00 解除所有陆地天气特报（第 12-328 '
                '号、济州第 12-87 号）；海上风浪注意报持续（济州北部・西部前海于 08:00 解除，第 12-338 号）；济州机场风切到 18:00、强风到 09:00，今天 4 班预先取消。'],
               ['查证来源',
                '通仁公告、休馆日清单背后的宫殿规则、气象厅特报第 12-330 号・第 12-335 号・第 12-336 号・第 12-337 号・第 12-338 号・第 12-339 号・第 12-321 '
                '号・第 12-323 号・第 12-328 号、预备特报第 12-66 号、解说第 12-136 号与气象信息第 12-73 号、amo.go.kr 机场气象 — 每列来源都链接于本页下方。']],
        'wx_h': '今日首尔：雪，2/−3°C，降水概率 67%',
        'wx_b': '降雪到约 06:00，清晨 −3°C、午后最高 2°C，降水概率 67%。周二转晴：大致晴朗 1/−6°C；周三多云 2/−6°C。日出 07:45、日落 17:21。',
        'act': [['首尔・仁川・京畿天气',
                 '首尔、仁川、京畿已没有生效中的大雪注意报：京畿道（抱川、加平）的大雪注意报已于 06:30 解除（第 12-339 号），01:00 由第 12-330 号发布的京畿道（涟川）大雪注意报也于 '
                 '05:50 解除（第 12-337 号）— 首都圈 0。大雪注意报只留在本页范围外的江原道、全北。首尔、仁川没有生效中的大雪、寒潮或预备特报：首都圈其他注意报已在前一日 20:30 前解除（第 '
                 '12-321 号・第 12-323 号），寒潮警报与注意报于 10:00 解除（第 12-302 号），原定京畿道（坡州西北部・东北部、杨州、东豆川）的大雪预备特报也于 04:20 '
                 '解除（预备特报第 12-66 号）。降雪到约 06:00，京畿东北每小时 1〜3 厘米（气象厅解说第 12-136 号 04:40）。夜间积雪可能结冰，外出或前往机场时请注意结冰的道路与人行道。'],
                ['今天在首尔',
                 '大致正常营业的周一：周一公休 3 处（肉脍姊妹家、德寿宫、Leeum）休息，通仁市场 07:00–21:00 只有便当咖啡馆休，景福宫 09:00–17:00、国立中央博物馆到 '
                 '17:30、MMCA 首尔到 18:00、宗庙时间制观览 09:20–16:20、咖啡韩药房 10:00–22:00、N首尔塔到 23:00。灯光 18:00–23:00、光化门市集 '
                 '17:30–22:00。搭 5 号线到光化门 — 带上保暖外套与防水鞋，清晨 −3°C。'],
                ['明天 周二', '景福宫、宗庙、扎嘎其市场（12 月第五个周二）休息。首尔转晴：大致晴朗 1/−6°C。'],
                ['济州・釜山',
                 '广安里无人机秀今天不飞；下一场是 12 月 31 日 23:50 的跨年倒数。太宗台循环巴士周一停运（公园 05:00–24:00 开放）。姊妹面条今天 09:00–18:00 营业（下次周三公休 '
                 '12 月 30 日）。万丈窟今天 09:00–17:00 营业（下次第一个周三休馆 2027 年 1 月 6 日）。济州：00:00 解除所有陆地天气特报（第 12-328 号、济州第 12-87 '
                 '号）— 海上风浪注意报持续（济州北部・西部前海于 08:00 解除，第 12-338 号）；济州机场风切到 18:00、强风到 09:00，今天 4 '
                 '班预先取消。出发前请向航空公司及机场官方渠道确认。']],
        'faq': [['姊妹面条今天有开吗？',
                 '有。它每周三公休，所以今天 12 月 28 日（周一）有开，09:00–18:00、14:30–16:10 休息、最后点餐 17:50，下次周三公休是 12 月 30 '
                 '日。排队最短的是午餐时段以外的时间。'],
                ['圣水酿酒厂今天有开吗？', '有。Seoul Brewery 圣水无固定公休，每天 12:00–24:00 营业，目前没有休业公告。'],
                ['韩亚的变动，今天要注意什么？',
                 '今天没有变动：OZ 转 KE 的切换已于 12 月 18 日 14:00 完成，里程票・升等・Cash & Miles・e 兑换券都照常发行，OZ 班号就是韩亚／大韩航空的 KE '
                 '航班。已开立的机票照常使用。'],
                ['今天有公休的地方吗？',
                 '今天 12 月 28 日（周一）有 3 处休息：广藏市场的肉脍姊妹家（#41）、德寿宫（#61）、Leeum 美术馆（#78）— 都是周一固定公休。通仁市场 '
                 '07:00–21:00（各店不同）营业，周一只有便当咖啡馆与铜钱销售休息。万善 Hof（#38）今天 12:00–05:00 营业。已核对的 109 处其余 106 '
                 '处开放。周一营业时间：国立中央博物馆 09:30–17:30（最后入场 17:00）、MMCA 首尔 10:00–18:00、宗庙时间制观览 09:20–16:20、景福宫 '
                 '09:00–17:00（最后入场 16:00）。清单免费、不需账号。']],
        'city': [['穿着', '最高 2°C、清晨 −3°C，降雪到约 06:00：带件暖和的冬季外套、手套、围巾和防水鞋。夜间积雪可能结冰，路面可能结冰。']],
        'src': [['Apple Weather',
                 ['{src_short}, {time}',
                  'Apple Weather',
                  'https://developer.apple.com/weatherkit/data-source-attribution/',
                  '今日首尔预报：雪，最高 2°C・最低 −3°C，降水概率 67%']]]},
 'es': {'for': '2026-12-28',
        'calm': False,
        'title': 'Lunes 28: 3 cierres; sin avisos de nieve en la capital',
        'desc': 'Tres de los 109 cierran hoy (lun 28 dic: #41, #61, #78). Tongin Market abre; lunchbox cerrada. Sin '
                'aviso de nieve en Seúl·Incheon·Gyeonggi.',
        'h1': 'Seúl, {es_day}: tres cierres del lunes y Tongin Market abierto',
        'sub': 'Revisado el {es_long}, {time} KST. Tres de los 109 comprobados cierran hoy, lunes 28 de diciembre, '
               'por su descanso semanal: Yukhoe Jamaejip (#41) en el Mercado Gwangjang, Deoksugung (#61) y el Leeum '
               'Museum (#78); los tres reabren el martes 29 de diciembre. Tongin Market abre de 07:00 a 21:00 (según '
               'la tienda) — solo la cafetería del lunchbox y la venta de monedas cierran los lunes, y el mercado '
               'cierra entero solo el tercer domingo (próximo: 17 de enero). Manseon Hof (#38), en Euljiro, abre hoy '
               'de 12:00 a 05:00 como siempre (local principal de Euljiro, Kakao 8332362, sin día de cierre '
               'regular). Los otros 106 lugares están abiertos. Horario del lunes: Museo Nacional de Corea '
               '09:30–17:30 (última entrada 17:00); MMCA Seúl 10:00–18:00 (horario oficial del museo — el primer '
               'resultado de Kakao es otro lugar y su 10:30–18:30 no se usa); Jongmyo está hoy, lunes, en día de '
               'visitas con horario: visitas en coreano a las 09:20, 10:20, 11:20, 12:20, 13:20, 14:20, 15:20 y '
               '16:20 (unos 50 minutos, 200 personas cada una); Gyeongbokgung 09:00–17:00 (última entrada 16:00); '
               'Coffee Hanyakbang 10:00–22:00; N Seoul Tower 10:00–23:00; Seoul Sky 10:30–22:00; Coex Aquarium '
               '10:00–20:00 (última entrada 19:00); DDP 10:00–20:00; The Hyundai Seoul 10:30–20:00 (oficial entre '
               'semana); Jamae Guksu 09:00–18:00; Manjanggul 09:00–17:00; Del Mondo 06:00–24:00. El bus circular de '
               'Taejongdae no funciona los lunes; el espectáculo de drones de Gwangalli no vuela hoy (próximo: '
               'cuenta atrás el 31 de diciembre a las 23:50); el mercado navideño de Ttukseom terminó el 27 de '
               'diciembre (sauna nocturna 24–31 de diciembre). Gwanghwamun Market 17:30–22:00 y Seoul Light '
               'Gwanghwamun 18:00–23:00; farolillos de Cheonggyecheon 18:00–23:00. Tiempo: no hay aviso de nevada '
               'intensa en Seúl, Incheon ni Gyeonggi — el de Gyeonggi (Pocheon, Gapyeong) se levantó a las 06:30 '
               '(KMA 12-339), tras el de Yeoncheon a las 05:50 (KMA 12-337) — y no hay aviso preliminar (KMA 12-66, '
               '04:20); los avisos de nevada intensa quedan solo fuera de las regiones que sigue esta página '
               '(Gangwon, Jeonbuk). La nieve termina cerca de las 06:00, fuerte en el noreste de Gyeonggi a 1–3 cm '
               'por hora (KMA, comentario 12-136, 04:40), y Seúl marca 2 °C de máxima. En Jeju se levantaron todos '
               'los avisos de tierra a las 00:00 (KMA 12-328 / Jeju 12-87); sigue un aviso marítimo de olas (el de '
               'las aguas costeras del norte y oeste de Jeju y el del sur del mar del Sur occidental lejano se '
               'levanta a las 08:00, KMA 12-338), y en el aeropuerto de Jeju la cizalladura llega hasta las 18:00 y '
               'el viento fuerte hasta las 09:00, con cuatro vuelos precancelados hoy. Próximos días: martes 29 '
               'Gyeongbokgung, Jongmyo y el Mercado Jagalchi (quinto martes) cierran; miércoles 30 cierra Jamae '
               'Guksu y el Museo Nacional y MMCA Seúl abren hasta las 21:00; jueves 31 no hay cierres (cuenta atrás '
               'de Gwangalli 23:50, teleférico de N Seoul Tower hasta las 24:00); viernes 1 de enero DDP, The '
               'Hyundai Seoul, Jinju-jip, el Museo Nacional, Leeum y MMCA Seúl cierran (6), además del centro de '
               'información de Heuinyeoul y el observatorio de N Seoul Tower desde el 1 de enero.',
        'badge': 'HOY — 3 CIERRES DEL LUNES · AVISOS DE NIEVE LEVANTADOS',
        'status_b': 'Hoy, lunes 28 de diciembre, cierran tres lugares por su descanso del lunes: Yukhoe Jamaejip '
                    '(#41) en el Mercado Gwangjang, Deoksugung (#61) y el Leeum Museum (#78); los tres reabren el '
                    'martes. Tongin Market abre de 07:00 a 21:00 (según la tienda): solo la cafetería del lunchbox y '
                    'la venta de monedas cierran los lunes, y el mercado cierra entero solo el tercer domingo '
                    '(próximo: 17 de enero). Manseon Hof (#38) abre 12:00–05:00. Horario del lunes: Museo Nacional '
                    'de Corea 09:30–17:30 (última entrada 17:00), MMCA Seúl 10:00–18:00, Jongmyo en visitas con '
                    'horario 09:20–16:20, Gyeongbokgung 09:00–17:00 (última entrada 16:00), Coffee Hanyakbang '
                    '10:00–22:00, N Seoul Tower 10:00–23:00, Seoul Sky 10:30–22:00, Coex Aquarium 10:00–20:00 '
                    '(última entrada 19:00), DDP 10:00–20:00. Tiempo: no hay aviso de nevada intensa en Seúl, '
                    'Incheon ni Gyeonggi — Pocheon·Gapyeong se levantó a las 06:30 (KMA 12-339) y Yeoncheon a las '
                    '05:50 (KMA 12-337); sin aviso preliminar (KMA 12-66, 04:20); la nieve termina cerca de las '
                    '06:00, fuerte en el noreste de Gyeonggi a 1–3 cm por hora (comentario KMA 12-136, 04:40), así '
                    'que las calles pueden helarse. En Jeju se levantaron todos los avisos de tierra a las 00:00 '
                    '(KMA 12-328 / Jeju 12-87); sigue un aviso marítimo de olas (aguas costeras del norte y oeste de '
                    'Jeju y sur del mar del Sur occidental lejano, 08:00, KMA 12-338) y en el aeropuerto de Jeju la '
                    'cizalladura llega hasta las 18:00 y el viento fuerte hasta las 09:00, con cuatro vuelos '
                    'precancelados hoy. El calendario de invierno sigue como estaba: luces y mercado de Gwanghwamun '
                    'cada noche hasta el 10 de enero, pista de hielo de la Plaza de Seúl hasta el 9 de febrero, plan '
                    'de buses y taxis de madrugada hasta el 31 de diciembre y la campana de Bosingak el 31 de '
                    'diciembre.',
        'status_rows': [['Hoy, lun 28 dic',
                         'Tres cierres del lunes (#41·61·78); callejones de Tongin Market 07:00–21:00, cafetería del '
                         'lunchbox y monedas cerradas; Manseon Hof (#38) 12:00–05:00; Museo Nacional 09:30–17:30, '
                         'MMCA Seúl 10:00–18:00, Jongmyo visitas con horario 09:20–16:20, Coffee Hanyakbang '
                         '10:00–22:00; sin aviso de nevada en Seúl·Incheon·Gyeonggi — Pocheon·Gapyeong levantado '
                         '06:30 (KMA 12-339), Yeoncheon 05:50 (KMA 12-337); sin aviso preliminar (KMA 12-66, 04:20); '
                         'nieve hasta cerca de las 06:00; en Jeju avisos de tierra todos levantados 00:00 (KMA '
                         '12-328), sigue el aviso marítimo de olas, aeropuerto de Jeju: cizalladura hasta 18:00 y '
                         'viento fuerte hasta 09:00, 4 vuelos precancelados'],
                        ['Mañana, mar 29 dic',
                         'Cierran Gyeongbokgung, Jongmyo y el Mercado Jagalchi (quinto martes). Despejado, 1/−6 °C'],
                        ['Seúl hoy',
                         'Nieve hasta cerca de las 06:00, −3 °C al amanecer y 2 °C de máxima, 67% de precipitación; '
                         'amanecer 07:45, atardecer 17:21'],
                        ['Mar 29 – jue 31 dic',
                         'Mar: Gyeongbokgung, Jongmyo, Mercado Jagalchi (quinto martes). Mié: Jamae Guksu; Museo '
                         'Nacional y MMCA Seúl con apertura nocturna hasta las 21:00; Jongmyo, visita general del '
                         'Día de la Cultura. Jue: sin cierres; cuenta atrás de Gwangalli 23:50; teleférico de N '
                         'Seoul Tower hasta las 24:00; campana de Bosingak 23:15–00:25 — Jongno, Cheonggyecheon-ro y '
                         'Ujeongguk-ro cerradas 18:00–07:00, estación Jonggak sin parada desde las 23:00, últimos '
                         'trenes hasta las 02:00 (plan completo en la sección de la campana más arriba)']],
        'go_h': 'Horario de hoy y la semana que viene',
        'go_lead': 'Lunes 28 de diciembre: cierran Yukhoe Jamaejip, Deoksugung y el Leeum por su descanso del lunes; '
                   'Tongin Market abre (cafetería del lunchbox cerrada), Manseon Hof abre y 106 de los 109 están '
                   'abiertos.',
        'go': [['Hoy, lunes 28 de diciembre',
                'Cierran tres lugares por su descanso del lunes: Yukhoe Jamaejip (#41, Mercado Gwangjang), '
                'Deoksugung (#61) y el Leeum Museum (#78); los tres reabren el martes 29 de diciembre. Los '
                'callejones y tiendas de Tongin Market abren 07:00–21:00 (según la tienda): solo la cafetería del '
                'lunchbox y la venta de monedas cierran los lunes (el mercado cierra entero solo el tercer domingo, '
                'próximo 17 de enero). Manseon Hof (#38) abre hoy 12:00–05:00; los otros 106 lugares están abiertos. '
                'Horario del lunes: Museo Nacional de Corea 09:30–17:30 (última entrada 17:00), MMCA Seúl '
                '10:00–18:00 (horario oficial del museo — el primer resultado de Kakao es otro lugar y su '
                '10:30–18:30 no se usa), Jongmyo en día de visitas con horario: visitas en coreano 09:20, 10:20, '
                '11:20, 12:20, 13:20, 14:20, 15:20 y 16:20 (unos 50 minutos, 200 personas cada una), Gyeongbokgung '
                '09:00–17:00 (última entrada 16:00), Coffee Hanyakbang 10:00–22:00, N Seoul Tower 10:00–23:00, Seoul '
                'Sky 10:30–22:00, Coex Aquarium 10:00–20:00 (última entrada 19:00), DDP 10:00–20:00, The Hyundai '
                'Seoul 10:30–20:00 (oficial entre semana). El bus circular de Taejongdae no funciona los lunes; '
                'Jamae Guksu en Jeju abre 09:00–18:00 (próximo cierre de miércoles 30 de diciembre).'],
               ['Área capitalina: avisos de nevada intensa todos levantados — Pocheon·Gapyeong a las 06:30 (KMA '
                '12-339); nieve hasta cerca de las 06:00',
                'El aviso especial 12-339 de la KMA (emitido a las 06:30 del 28 de diciembre de 2026, efectivo '
                '06:30) levantó el aviso de nevada intensa para Gyeonggi (Pocheon, Gapyeong) — no hay aviso de '
                'nevada intensa en vigor en Seúl, Incheon ni Gyeonggi (el área capitalina: 0). Le siguen el 12-337 '
                '(emitido y efectivo a las 05:50), que levantó Gyeonggi (Yeoncheon) emitido a la 01:00 en el 12-330, '
                'y el 12-338 (emitido a las 06:00), que levantó Gangwon (Cheorwon) a las 06:00 y el aviso marítimo '
                'de olas del sur del mar del Sur occidental lejano y de las aguas costeras del norte y oeste de Jeju '
                'a las 08:00. El aviso especial 12-335 (emitido a las 04:10) había emitido el aviso para Gyeonggi '
                '(Pocheon, Gapyeong) y Jeonbuk (Muju), fuera de las regiones que sigue esta página, y el 12-336 '
                '(emitido a las 05:45) añadió Jeonbuk (Wanju). Los avisos de nevada intensa quedan fuera de las '
                'regiones que sigue esta página: Gangwon (Yanggu llanura en nivel de alerta; Chuncheon, Hwacheon, '
                'tierras altas de Goseong, Hongcheon, Inje, tierras altas de Yanggu) y Jeonbuk (Wanju, Jinan, Muju). '
                'Los avisos que cubrían el resto de Gyeonggi y Seúl se levantaron antes de las 20:30 del 27 de '
                'diciembre (12-321, 12-323) y el aviso y la alerta de ola de frío a las 10:00 (12-302). El aviso '
                'preliminar 12-66 (emitido a las 04:20) no lista ningún aviso preliminar: el aviso preliminar de '
                'nevada intensa previsto esta madrugada para Gyeonggi (Dongducheon, Yangju, noreste y noroeste de '
                'Paju) se levantó al bajar la probabilidad de un aviso formal. El comentario KMA 12-136 (emitido a '
                'las 04:40): la nieve termina cerca de las 06:00 a 1–3 cm por hora en el noreste de Gyeonggi, con '
                '1–5 cm previstos hoy en el noreste de Gyeonggi y 1–3 cm en el resto del área capitalina. La nieve '
                'puede helarse durante la noche: cuidado con calzadas y aceras heladas.'],
               ['La semana que viene',
                'Martes 29: cierran Gyeongbokgung, Jongmyo y el Mercado Jagalchi (quinto martes de diciembre). '
                'Miércoles 30: cierra Jamae Guksu; el Museo Nacional y MMCA Seúl abren hasta las 21:00; Jongmyo, '
                'visita general por el Día de la Cultura. Jueves 31: sin cierres — cuenta atrás de Gwangalli 23:50, '
                'teleférico de N Seoul Tower hasta las 24:00, Jongmyo en día de visitas con horario. Viernes 1 de '
                'enero: cierran DDP, The Hyundai Seoul, Jinju-jip, el Museo Nacional, Leeum y MMCA Seúl (6); el '
                'centro de información de Heuinyeoul cierra y el observatorio de N Seoul Tower cierra del 1 de enero '
                'al 31 de marzo. Abiertos el 1 de enero: Gyeongbokgung 09:00–17:00, Deoksugung 09:00–21:00, Jongmyo '
                '09:00–17:30, Coffee Hanyakbang 11:00–20:00, Daeseong Galbi 11:00–21:00, cafetería del lunchbox de '
                'Tongin 11:00–16:00, Onion Anguk 09:00–22:00, Del Mondo 06:00–24:00, Seoul Sky 10:30–23:00, Coex '
                'Aquarium 10:00–20:00.'],
               ['Tongin Market los lunes',
                'Los callejones y tiendas abren 07:00–21:00 (según la tienda) — solo la cafetería del lunchbox y la '
                'venta de monedas cierran los lunes (la cafetería abre 11:00–15:00 y 11:00–16:00 sábados y '
                'domingos). El mercado cierra entero solo el tercer domingo (próximo 17 de enero de 2027). El centro '
                'de atención al visitante está en obras hasta el 30 de enero de 2027.'],
               ['Hoy en Seúl',
                'Horario del lunes: Museo Nacional de Corea 09:30–17:30 (última entrada 17:00), MMCA Seúl '
                '10:00–18:00, Jongmyo en día de visitas con horario: visitas en coreano 09:20–16:20 (8 visitas, unos '
                '50 minutos, 200 personas cada una), Gyeongbokgung 09:00–17:00 (última entrada 16:00), Coffee '
                'Hanyakbang 10:00–22:00, N Seoul Tower 10:00–23:00, Seoul Sky 10:30–22:00, Coex Aquarium 10:00–20:00 '
                '(última entrada 19:00), DDP 10:00–20:00, The Hyundai Seoul 10:30–20:00 (oficial entre semana). '
                'Gwanghwamun Market 17:30–22:00, Seoul Light 18:00–23:00, farolillos de Cheonggyecheon 18:00–23:00.'],
               ['Hoy en Busan y Jeju',
                'El bus circular de Taejongdae no funciona los lunes; el parque abre 05:00–24:00. El espectáculo de '
                'drones de Gwangalli no vuela hoy (regulares los sábados; próximo: cuenta atrás el 31 de diciembre a '
                'las 23:50). Jamae Guksu abre 09:00–18:00 (próximo cierre de miércoles 30 de diciembre); Manjanggul '
                'abre 09:00–17:00 (próximo cierre del primer miércoles, 6 de enero de 2027). En Jeju se levantaron '
                'todos los avisos meteorológicos de tierra a las 00:00 (KMA 12-328 / Jeju 12-87); sigue un aviso '
                'marítimo de olas (aguas costeras del norte y oeste de Jeju y sur del mar del Sur occidental lejano, '
                '08:00, KMA 12-338); el aeropuerto de Jeju tiene cizalladura hasta las 18:00 y viento fuerte hasta '
                'las 09:00, y hoy hay cuatro vuelos precancelados.'],
               ['Dónde comprobarlo',
                'El aviso de Tongin que lleva el lugar, la regla de palacios tras la lista de festivos, los avisos '
                'especiales KMA 12-330, 12-335, 12-336, 12-337, 12-338, 12-339, 12-321, 12-323 y 12-328, el aviso '
                'preliminar 12-66, el comentario 12-136 y la información meteorológica 12-73, y el tiempo '
                'aeroportuario en amo.go.kr — cada fila enlaza su fuente al pie de esta página.']],
        'wx_h': 'Seúl hoy: nieve, 2/−3 °C, 67% de precipitación',
        'wx_b': 'Nieve hasta cerca de las 06:00, −3 °C antes de amanecer y 2 °C de máxima por la tarde, 67% de '
                'probabilidad de precipitación. El martes despeja: mayormente despejado 1/−6 °C; el miércoles, '
                'nubosidad mayor 2/−6 °C. Amanecer 07:45, atardecer 17:21.',
        'act': [['Tiempo en Seúl, Incheon y Gyeonggi',
                 'No hay aviso de nevada intensa en vigor en Seúl, Incheon ni Gyeonggi: el aviso para Gyeonggi '
                 '(Pocheon, Gapyeong) se levantó a las 06:30 (KMA 12-339), tras el de Gyeonggi (Yeoncheon), emitido '
                 'a la 01:00 (KMA 12-330), a las 05:50 (KMA 12-337) — el área capitalina está en 0. Los avisos de '
                 'nevada intensa quedan solo fuera de las regiones que sigue esta página (Gangwon y Jeonbuk). En '
                 'Seúl e Incheon no hay aviso de nevada intensa, de ola de frío ni preliminar: los demás avisos del '
                 'área capitalina se levantaron antes de las 20:30 del 27 de diciembre (12-321, 12-323) y el aviso y '
                 'la alerta de ola de frío a las 10:00 (12-302); el aviso preliminar previsto para Gyeonggi (Paju '
                 'noroeste, Paju noreste, Yangju, Dongducheon) se levantó a las 04:20 (aviso preliminar 12-66). La '
                 'nieve termina cerca de las 06:00 (comentario KMA 12-136, 04:40) a 1–3 cm por hora en el noreste de '
                 'Gyeonggi; se esperan 1–5 cm más allí hoy y 1–3 cm en el resto del área capitalina. La nieve caída '
                 'durante la noche puede helarse, así que vigila calzadas y aceras heladas al salir y camino al '
                 'aeropuerto.'],
                ['Hoy en Seúl',
                 'Un lunes con la ciudad casi abierta: tres lugares cierran por su descanso del lunes (Yukhoe '
                 'Jamaejip, Deoksugung, Leeum), los callejones de Tongin Market abren 07:00–21:00 con solo la '
                 'cafetería del lunchbox cerrada, Gyeongbokgung 09:00–17:00, el Museo Nacional hasta las 17:30, MMCA '
                 'Seúl hasta las 18:00, Jongmyo en visitas con horario 09:20–16:20, Coffee Hanyakbang 10:00–22:00, N '
                 'Seoul Tower hasta las 23:00. Luces 18:00–23:00 y el mercado de Gwanghwamun 17:30–22:00. Línea 5 '
                 'hasta Gwanghwamun — abrigo y calzado impermeable, −3 °C al amanecer.'],
                ['Mañana, martes',
                 'Cierran Gyeongbokgung, Jongmyo y el Mercado Jagalchi (quinto martes de diciembre). Seúl despeja: '
                 'mayormente despejado 1/−6 °C.'],
                ['Jeju y Busan',
                 'El espectáculo de drones de Gwangalli no vuela hoy; la próxima cita es la cuenta atrás del 31 de '
                 'diciembre a las 23:50. El bus circular de Taejongdae no funciona los lunes (el parque abre '
                 '05:00–24:00). Jamae Guksu abre hoy 09:00–18:00 (próximo cierre de miércoles 30 de diciembre). '
                 'Manjanggul abre hoy 09:00–17:00 (próximo cierre del primer miércoles, 6 de enero de 2027). Jeju: '
                 'se levantaron todos los avisos meteorológicos de tierra a las 00:00 (KMA 12-328 / Jeju 12-87) — '
                 'sigue un aviso marítimo de olas (aguas costeras del norte y oeste de Jeju y sur del mar del Sur '
                 'occidental lejano, 08:00, KMA 12-338); el aeropuerto de Jeju tiene cizalladura hasta las 18:00 y '
                 'viento fuerte hasta las 09:00, y hoy hay cuatro vuelos precancelados. Consulta con tu aerolínea y '
                 'el canal oficial del aeropuerto antes de salir.']],
        'faq': [['¿Jamae Guksu está abierto hoy?',
                 'Sí. Cierra todos los miércoles, así que hoy, lunes 28 de diciembre, está abierto 09:00–18:00, con '
                 'una pausa de 14:30 a 16:10 y el último pedido a las 17:50; su próximo cierre de miércoles es el 30 '
                 'de diciembre. La cola es más corta fuera de la hora de comer.'],
                ['¿La cervecería de Seongsu está abierta hoy?',
                 'Sí. Seoul Brewery Seongsu abre 12:00–24:00 todos los días, sin día de cierre regular, y ahora no '
                 'hay ningún aviso de cierre.'],
                ['¿Qué significa hoy el cambio de Asiana?',
                 'Hoy no cambia nada: el paso de OZ a KE terminó el 18 de diciembre a las 14:00, así que los '
                 'billetes de premio, las mejoras, Cash & Miles y los e-cupones se emiten con normalidad, y los '
                 'números de vuelo OZ son los KE de Korean Air. Los billetes ya emitidos siguen volando.'],
                ['¿Hay algún cierre hoy?',
                 'Hoy, lunes 28 de diciembre, cierran tres lugares: Yukhoe Jamaejip (#41) en el Mercado Gwangjang, '
                 'Deoksugung (#61) y el Leeum Museum (#78) — todos por su descanso regular del lunes. Tongin Market '
                 'abre 07:00–21:00 (según la tienda); solo la cafetería del lunchbox y la venta de monedas cierran '
                 'los lunes. Manseon Hof (#38) abre hoy 12:00–05:00. Los otros 106 de los 109 comprobados están '
                 'abiertos. Horario del lunes: Museo Nacional de Corea 09:30–17:30 (última entrada 17:00), MMCA Seúl '
                 '10:00–18:00, Jongmyo en visitas con horario 09:20–16:20, Gyeongbokgung 09:00–17:00 (última entrada '
                 '16:00). La lista es gratis y no necesita cuenta.']],
        'city': [['Qué ponerse',
                  'Unos 2 °C de máxima y −3 °C antes de amanecer, con nieve hasta cerca de las 06:00: abrigo de '
                  'invierno, guantes, bufanda y calzado impermeable. La nieve caída durante la noche puede helarse, '
                  'así que las aceras pueden estar heladas.']],
        'src': [['Apple Weather',
                 ['{src_short}, {time}',
                  'Apple Weather',
                  'https://developer.apple.com/weatherkit/data-source-attribution/',
                  'el pronóstico de Seúl para hoy: nieve, 2 °C de máxima y −3 °C de mínima, 67% de probabilidad de '
                  'precipitación']]]}}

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
                _i = _day_row(_p[_key], _name, _col)
                _p[_key][_i] = _row if _key == 'src' else (_name, _row)
        else:
            _p[_key] = _value

# ---------------------------------------------------------------- 2026-12-16
# The e-Arrival Card portal went down for maintenance on 14 December (21:30) and
# stays down to 6 January 2027, so the online arrival card cannot be filed and the
# paper card is back. The notice sits under the status block on every edition, in
# each language, and keeps today's stamp. There is no official link between this
# outage and the K-ETA portal breach reported on 14 December, so none is implied.
# Delete this dict and the render block in build_page when the portal reopens.
EAC_NOTICE = {
    'en': (
        'e-Arrival Card offline to 6 January 2027 — paper card instead',
        'The official portal (e-arrivalcard.go.kr) closed for maintenance at 21:30 on '
        '14 December 2026 (Korea time; the schedule may change) and reopens on 6 January 2027. '
        'Nobody can file the e-Arrival Card online in that window, so anyone landing '
        'before 6 January writes the paper arrival card on the plane or at the '
        'airport. Bring three things: a pen, your accommodation address in Korean or '
        'English, and a phone number. A valid K-ETA or a Korean residence card means '
        'neither form is needed; an SES automatic-gate registration usually covers it '
        'too, but you write the paper card if the gate sends you to a staffed desk or '
        'if this is your first entry on a new registration. The K-ETA itself is '
        'unchanged, the exemption to 31 December 2027 included. Check the portal on '
        'the day you fly: the dates can move.'),
    'ja': (
        '電子入国申告（e-Arrival Card）は2027年1月6日まで停止中 — 紙のカードで入国',
        '公式ポータル（e-arrivalcard.go.kr）が2026年12月14日21:30（韓国時間）からメンテナンスで閉じています（時間は状況により変動することがあります）。'
        '2027年1月6日に再開します。この期間はオンラインで'
        '入国申告を出せないため、1月6日より前に到着する人は機内か空港で紙の入国申告書を'
        '記入します。持って行くのはペン、滞在先の住所（韓国語または英語）、電話番号の3つ。'
        '有効な K-ETA か韓国の居留カードがあればどちらの書式も不要です。SES 自動ゲートの'
        '登録者は通常不要ですが、ゲートで有人窓口に回されたとき、または新しい登録での'
        '初回入国は紙のカードが必要です。K-ETA 制度そのものと2027年12月31日までの'
        '一時免除は変わっていません。出発当日にポータルを確認してください（日程は'
        '動くことがあります）。'),
    'tw': (
        '電子入境卡暫停至 2027 年 1 月 6 日 — 改填紙本入境卡',
        '官方入口網站（e-arrivalcard.go.kr）自 2026 年 12 月 14 日 21:30 起系統維護（韓國時間，時間可能變動），'
        '2027 年 1 月 6 日重新開放。這段期間無法線上提交電子入境卡，'
        '所以 1 月 6 日前落地的人要在飛機上或機場填寫紙本入境申報表。請準備三樣：'
        '一支筆、住宿地址（韓文或英文）、電話號碼。持有效 K-ETA 或韓國居留卡的人兩種'
        '表格都不需要；SES 自動通關登錄者原則上也不需要，但若在閘門被引導到人工櫃檯，'
        '或新登錄後的首次入境，就要填紙本。K-ETA 制度本身沒有變化，包括到 2027 年 '
        '12 月 31 日的臨時豁免。出發當天請再確認入口網站，日期可能調整。'),
    'cn': (
        '电子入境卡暂停至 2027 年 1 月 6 日 — 改填纸本入境卡',
        '官方网站（e-arrivalcard.go.kr）自 2026 年 12 月 14 日 21:30 起系统维护（韩国时间，时间可能变动），'
        '2027 年 1 月 6 日重新开放。这段时间无法在线提交电子入境卡，'
        '所以 1 月 6 日前落地的人要在飞机上或机场填写纸本入境申报表。请准备三样：'
        '一支笔、住宿地址（韩文或英文）、电话号码。持有效 K-ETA 或韩国居留卡的人两种'
        '表格都不需要；SES 自动通关登记者原则上也不需要，但若在闸机被引导到人工柜台，'
        '或新登记后的首次入境，就要填纸本。K-ETA 制度本身没有变化，包括到 2027 年 '
        '12 月 31 日的临时豁免。出发当天请再确认网站，日期可能调整。'),
    'es': (
        'La tarjeta de llegada está fuera de servicio hasta el 6 de enero de 2027 — se usa la tarjeta en papel',
        'El portal oficial (e-arrivalcard.go.kr) cerró por mantenimiento a las 21:30 del '
        '14 de diciembre de 2026 (hora de Corea; el horario puede variar) y vuelve a abrir el 6 de enero de 2027. '
        'En ese periodo nadie puede enviar la tarjeta de llegada en línea, '
        'así que quien aterrice antes del 6 de enero rellena la tarjeta en papel en el '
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


# ---------------------------------------------------------------- 2026-12-28 06:30
# The 28 December morning weather story closed at 06:30: special report 12-339
# lifted the heavy snow advisory for Gyeonggi (Pocheon, Gapyeong), the last one in
# the capital area (12-337 had lifted Yeoncheon at 05:50, 12-338 Gangwon (Cheorwon)
# at 06:00). No heavy snow advisory is in effect in Seoul, Incheon or Gyeonggi — the
# capital area is at 0; heavy snow advisories remain outside the tracked regions in
# Gangwon and Jeonbuk. Preliminary report 12-66 (04:20) lists none. The airport block
# keeps the 06:00 readings (ICN windshear ended; CJU windshear to 18:00, strong wind
# to 09:00, four flights pre-cancelled).
JEJU_NOTICES = {}
JEJU_SRC = {}
METRO_NOTICES = {'en': ['Capital area: heavy snow advisories all lifted — Pocheon·Gapyeong 06:30 (KMA 12-339); no advisory in '
        'Seoul·Incheon·Gyeonggi, no preliminary advisory (12-66)',
        [['Heavy snow advisory lifted for Gyeonggi (Pocheon, Gapyeong) — KMA 12-339 (06:30); capital area at 0',
          'KMA special report 12-339 (issued 06:30 on 28 December 2026, effective 06:30) lifted the heavy snow '
          'advisory for Gyeonggi (Pocheon, Gapyeong) — no heavy snow advisory is now in effect in Seoul, Incheon or '
          'Gyeonggi (the capital area: 0). It follows 12-337 (issued 05:50, effective 05:50), which lifted Gyeonggi '
          '(Yeoncheon) that 12-330 had issued at 01:00, and 12-338 (issued 06:00), which lifted Gangwon (Cheorwon) '
          'at 06:00 and the wind-wave advisory for the South Sea western far sea and the northern and western Jeju '
          'coastal waters at 08:00. Special report 12-335 (issued 04:10) had issued the advisory for Gyeonggi '
          '(Pocheon, Gapyeong) and Jeonbuk (Muju), outside the regions this page tracks, and 12-336 (issued 05:45) '
          'added Jeonbuk (Wanju). Heavy snow advisories remain outside the regions this page tracks: Gangwon (Yanggu '
          'plain at warning level; Chuncheon, Hwacheon, Goseong highlands, Hongcheon, Inje, Yanggu highlands) and '
          'Jeonbuk (Wanju, Jinan, Muju). The advisories that had covered the rest of Gyeonggi and Seoul were lifted '
          'by 20:30 on 27 December (12-321, 12-323) and the cold-wave warning and advisory at 10:00 (12-302). '
          'Preliminary report 12-66 (issued 04:20) lists no preliminary advisory: the heavy snow preliminary '
          'advisory planned for early this morning for Gyeonggi (Dongducheon, Yangju, north-east and north-west '
          'Paju) was lifted as the chance of a formal advisory fell. KMA commentary 12-136 (issued 04:40): snow ends '
          'around 06:00 at 1–3 cm an hour in north-east Gyeonggi, with 1–5 cm expected today in north-east Gyeonggi '
          'and 1–3 cm elsewhere in the capital area. Melted snow can freeze overnight — take care on icy roads and '
          'pavements.'],
         ['No preliminary advisory — KMA preliminary report 12-66 (04:20)',
          'KMA preliminary report 12-66 (issued 04:20 on 28 December 2026) lists no preliminary special report. It '
          'lifted the heavy snow preliminary advisory planned for early this morning for Gyeonggi (Dongducheon, '
          'Yangju, Paju north-east, Paju north-west) because the chance of a formal advisory had fallen. The 109 '
          'checked places in Seoul keep their Monday hours and no temporary closure notice was confirmed.'],
         ['Jeju: land advisories all lifted at 00:00 — KMA 12-328 / Jeju 12-87',
          'The heavy snow advisory for Jeju Island (Jeju highlands, Jeju City mid-mountain, Seogwipo mid-mountain) '
          'was lifted at 00:00 on 28 December (KMA 12-328; Jeju regional 12-87) — no land weather advisory remains '
          'on Jeju. A wind-wave advisory stays for the remaining Jeju sea zones; it is lifted at 08:00 for the '
          'northern and western Jeju coastal waters (KMA 12-338). Jeju International Airport at 06:00: mostly '
          'cloudy, 8.2 °C, west wind 12 kt, visibility over 10 km, ceiling 3,500 ft; airport windshear (take-off and '
          'landing) runs to 18:00 and the strong-wind warning to 09:00, and four flights are pre-cancelled today.'],
         ['Before you go out',
          'Seoul is at 2 °C at its warmest with snow ending around 06:00; no weather advisory is in effect in Seoul, '
          'Incheon or Gyeonggi — the Gyeonggi (Pocheon, Gapyeong) heavy snow advisory was lifted at 06:30 (KMA '
          '12-339). Snow that fell overnight can freeze — watch for icy roads and pavements. Incheon (ICN) at 06:00 '
          'shows sleet 1.1 °C with no airport warning (the windshear warning ended at 06:00); Gimhae (PUS) at 06:00 '
          'is mostly cloudy −1.0 °C with no airport warning; Jeju (CJU) at 06:00 is mostly cloudy 8.2 °C with '
          'windshear to 18:00 and strong wind to 09:00.']]],
 'ja': ['首都圏：大雪注意報はすべて解除 — 抱川・加平 06:30（気象庁第12-339号）。ソウル・仁川・京畿は特報なし、予備特報なし（第12-66号）',
        [['京畿道（抱川、加平）の大雪注意報を解除 — 気象庁第12-339号（06:30）、首都圏0',
          '気象庁特報第12-339号（2026年12月28日06:30発表・06:30発効）は京畿道（抱川、加平）の大雪注意報を解除しました — '
          'ソウル・仁川・京畿に発効中の大雪注意報はなく、首都圏は0です。第12-337号（05:50発表・05:50発効）は01:00に第12-330号で発表した京畿道（漣川）の大雪注意報を解除し、第12-338号（06:00発表）は江原道（鉄原）の大雪注意報を06:00に、南海南西部沖と済州北部・西部前海の波高注意報を08:00に解除しました。第12-335号（04:10発表）は京畿道（抱川、加平）と全北（茂朱）に大雪注意報を発表しており（全北は当ページの対象外）、第12-336号（05:45発表）は全北（完州）に発表しました。大雪注意報は当ページの対象外である江原道（楊口平地は警報、春川、華川、高城山地、洪川、麟蹄、楊口山地）と全北（完州、鎮安、茂朱）に残っています。ソウル・京畿の他の地域の注意報は前日20:30までに（第12-321号・第12-323号）、寒波警報・注意報は10:00に（第12-302号）解除されています。予備特報第12-66号（04:20発表）は予備特報なし：今朝早くに予定されていた京畿道（東豆川、楊州、坡州北東部・北西部）の大雪予備特報は、正式な特報の発表可能性が下がり解除されました。気象庁解説第12-136号（04:40発表）：京畿北東部の雪は06:00ごろまで1時間に1〜3cm、今日の予想降雪量は京畿北東部1〜5cm、首都圏のその他1〜3cm。夜間に積もった雪が凍ることがあるため、凍結した道路や歩道に注意してください。'],
         ['予備特報なし — 気象庁予備特報第12-66号（04:20）',
          '気象庁予備特報第12-66号（2026年12月28日04:20発表）は予備特報なしとしています。今朝早くに予定されていた京畿道（東豆川、楊州、坡州北東部・北西部）の大雪予備特報は、正式な特報の発表可能性が下がり解除されました。確認済みのソウル109か所は月曜の営業時間どおりで、臨時休業の告知は確認されていません。'],
         ['済州：00:00に陸上特報すべて解除 — 第12-328号・済州第12-87号',
          '済州道（済州道山地・済州市中山間・西帰浦市中山間）の大雪注意報は28日00:00に解除されました（気象庁第12-328号、済州地域第12-87号）。済州の陸上に気象特報は残っていません。済州の残る海域には波高注意報が継続し、済州北部・西部前海は08:00に解除されます（第12-338号）。済州国際空港06:00：くもり、8.2℃、西の風12ノット、視程10km以上、雲底3,500フィート。離着陸のウインドシアは18:00まで、強風は09:00までで、本日4便が事前欠航です。'],
         ['外出前に',
          'ソウルは最高2℃で雪は06:00ごろまで、ソウル・仁川・京畿に発効中の気象特報はありません — '
          '京畿道（抱川、加平）の大雪注意報は06:30に解除されました（第12-339号）。夜間に積もった雪が凍ることがあるため、凍結した道路と歩道に注意してください。仁川（ICN）06:00はみぞれ1.1℃で空港特報なし（ウインドシア特報は06:00に終了）、金海（PUS）06:00はくもり−1.0℃で空港特報なし、済州（CJU）06:00はくもり8.2℃でウインドシアは18:00まで、強風は09:00まで。']]],
 'tw': ['首都圈：大雪注意報全部解除 — 抱川・加平 06:30（第 12-339 號）。首爾・仁川・京畿無特報、無預備特報（第 12-66 號）',
        [['京畿道（抱川、加平）大雪注意報解除 — 氣象廳第 12-339 號（06:30），首都圈 0',
          '氣象廳特報第 12-339 號（2026 年 12 月 28 日 06:30 發布・06:30 生效）解除京畿道（抱川、加平）大雪注意報 — 首爾、仁川、京畿已沒有生效中的大雪注意報（首都圈 0）。第 '
          '12-337 號（05:50 發布・05:50 生效）解除 01:00 由第 12-330 號發布的京畿道（漣川）大雪注意報；第 12-338 號（06:00 發布）於 06:00 '
          '解除江原道（鐵原）大雪注意報，並於 08:00 解除南海南西部遠海與濟州北部・西部前海的風浪注意報。第 12-335 號（04:10 '
          '發布）曾對京畿道（抱川、加平）與全北（茂朱）發布大雪注意報（全北不在本頁範圍），第 12-336 號（05:45 '
          '發布）另對全北（完州）發布。大雪注意報只留在本頁範圍外的江原道（楊口平地為警報，春川、華川、高城山地、洪川、麟蹄、楊口山地）與全北（完州、鎮安、茂朱）。首爾與京畿其餘地區的注意報已於前一日 20:30 '
          '前解除（第 12-321 號・第 12-323 號），寒流警報與注意報於 10:00 解除（第 12-302 號）。預備特報第 12-66 號（04:20 '
          '發布）表示沒有預備特報：原定今晨京畿道（東豆川、楊州、坡州東北部・西北部）的大雪預備特報，因正式特報發布可能性下降而解除。氣象廳解說第 12-136 號（04:40 發布）：京畿東北的降雪到約 '
          '06:00，每小時 1〜3 公分。夜間積雪可能結冰，請注意結冰道路與人行道。'],
         ['無預備特報 — 氣象廳預備特報第 12-66 號（04:20）',
          '氣象廳預備特報第 12-66 號（2026 年 12 月 28 日 04:20 '
          '發布）表示沒有預備特報。原定今晨京畿道（東豆川、楊州、坡州東北部・西北部）的大雪預備特報，因正式特報發布可能性下降而解除。已核對的首爾 109 處維持週一營業時間，未確認臨時休業公告。'],
         ['濟州：00:00 解除所有陸上特報 — 第 12-328 號・濟州第 12-87 號',
          '濟州道（濟州道山地、濟州市中山間、西歸浦市中山間）的大雪注意報已於 28 日 00:00 解除（氣象廳第 12-328 號、濟州地域第 12-87 '
          '號），濟州陸地已無氣象特報。濟州其餘海域仍有風浪注意報，濟州北部・西部前海於 08:00 解除（第 12-338 號）。濟州國際機場 06:00：多雲、8.2°C、西風 12 節、能見度 10 公里以上、雲底 '
          '3,500 英尺；起降風切到 18:00、強風到 09:00，本日 4 班預先取消。'],
         ['出門前',
          '首爾最高 2°C，降雪到約 06:00；首爾、仁川、京畿沒有生效中的天氣特報 — 京畿道（抱川、加平）大雪注意報已於 06:30 解除（第 12-339 '
          '號）。夜間積雪可能結冰，請注意結冰道路與人行道。仁川（ICN）06:00 雨夾雪 1.1°C，無機場警報（風切警報已於 06:00 結束）；金海（PUS）06:00 多雲 '
          '−1.0°C，無機場警報；濟州（CJU）06:00 多雲 8.2°C，風切到 18:00、強風到 09:00。']]],
 'cn': ['首都圈：大雪注意报全部解除 — 抱川・加平 06:30（第 12-339 号）。首尔・仁川・京畿无特报、无预备特报（第 12-66 号）',
        [['京畿道（抱川、加平）大雪注意报解除 — 气象厅第 12-339 号（06:30），首都圈 0',
          '气象厅特报第 12-339 号（2026 年 12 月 28 日 06:30 发布・06:30 生效）解除京畿道（抱川、加平）大雪注意报 — 首尔、仁川、京畿已没有生效中的大雪注意报（首都圈 0）。第 '
          '12-337 号（05:50 发布・05:50 生效）解除 01:00 由第 12-330 号发布的京畿道（涟川）大雪注意报；第 12-338 号（06:00 发布）于 06:00 '
          '解除江原道（铁原）大雪注意报，并于 08:00 解除南海南西部远海与济州北部・西部前海的风浪注意报。第 12-335 号（04:10 '
          '发布）曾对京畿道（抱川、加平）与全北（茂朱）发布大雪注意报（全北不在本页范围），第 12-336 号（05:45 '
          '发布）另对全北（完州）发布。大雪注意报只留在本页范围外的江原道（杨口平地为警报，春川、华川、高城山地、洪川、麟蹄、杨口山地）与全北（完州、镇安、茂朱）。首尔与京畿其余地区的注意报已在前一日 20:30 '
          '前解除（第 12-321 号・第 12-323 号），寒潮警报与注意报于 10:00 解除（第 12-302 号）。预备特报第 12-66 号（04:20 '
          '发布）表示没有预备特报：原定今晨京畿道（东豆川、杨州、坡州东北部・西北部）的大雪预备特报，因正式特报发布可能性下降而解除。气象厅解说第 12-136 号（04:40 发布）：京畿东北的降雪到约 '
          '06:00，每小时 1〜3 厘米。夜间积雪可能结冰，请注意结冰道路与人行道。'],
         ['无预备特报 — 气象厅预备特报第 12-66 号（04:20）',
          '气象厅预备特报第 12-66 号（2026 年 12 月 28 日 04:20 发布）表示没有预备特报。原定今晨京畿道（东豆川、杨州、坡州东北部・西北部）的大雪预备特报，因正式特报发布可能性下降而解除。已核对的 '
          '109 处首尔地点维持周一营业时间，未确认临时休业公告。'],
         ['济州：00:00 解除所有陆地特报 — 第 12-328 号・济州第 12-87 号',
          '济州道（济州道山地、济州市中山间、西归浦市中山间）的大雪注意报已于 28 日 00:00 解除（气象厅第 12-328 号、济州地域第 12-87 '
          '号），济州陆地已无气象特报。济州其余海域仍有风浪注意报，济州北部・西部前海于 08:00 解除（第 12-338 号）。济州国际机场 06:00：多云、8.2°C、西风 12 节、能见度 10 公里以上、云底 '
          '3,500 英尺；起降风切到 18:00、强风到 09:00，本日 4 班预先取消。'],
         ['出门前',
          '首尔最高 2°C，降雪到约 06:00；首尔、仁川、京畿没有生效中的天气特报 — 京畿道（抱川、加平）大雪注意报已于 06:30 解除（第 12-339 '
          '号）。夜间积雪可能结冰，请注意结冰道路与人行道。仁川（ICN）06:00 雨夹雪 1.1°C，无机场警报（风切警报已于 06:00 结束）；金海（PUS）06:00 多云 '
          '−1.0°C，无机场警报；济州（CJU）06:00 多云 8.2°C，风切到 18:00、强风到 09:00。']]],
 'es': ['Área capitalina: avisos de nevada intensa todos levantados — Pocheon·Gapyeong 06:30 (KMA 12-339); sin aviso '
        'en Seúl·Incheon·Gyeonggi, sin aviso preliminar (12-66)',
        [['Aviso de nevada intensa levantado para Gyeonggi (Pocheon, Gapyeong) — KMA 12-339 (06:30); área capitalina '
          'en 0',
          'El aviso especial 12-339 de la KMA (emitido a las 06:30 del 28 de diciembre de 2026, efectivo 06:30) '
          'levantó el aviso de nevada intensa para Gyeonggi (Pocheon, Gapyeong) — no hay aviso de nevada intensa en '
          'vigor en Seúl, Incheon ni Gyeonggi (el área capitalina: 0). Le siguen el 12-337 (emitido y efectivo a las '
          '05:50), que levantó Gyeonggi (Yeoncheon) emitido a la 01:00 en el 12-330, y el 12-338 (emitido a las '
          '06:00), que levantó Gangwon (Cheorwon) a las 06:00 y el aviso marítimo de olas del sur del mar del Sur '
          'occidental lejano y de las aguas costeras del norte y oeste de Jeju a las 08:00. El aviso especial 12-335 '
          '(emitido a las 04:10) había emitido el aviso para Gyeonggi (Pocheon, Gapyeong) y Jeonbuk (Muju), fuera de '
          'las regiones que sigue esta página, y el 12-336 (emitido a las 05:45) añadió Jeonbuk (Wanju). Los avisos '
          'de nevada intensa quedan fuera de las regiones que sigue esta página: Gangwon (Yanggu llanura en nivel de '
          'alerta; Chuncheon, Hwacheon, tierras altas de Goseong, Hongcheon, Inje, tierras altas de Yanggu) y '
          'Jeonbuk (Wanju, Jinan, Muju). Los avisos que cubrían el resto de Gyeonggi y Seúl se levantaron antes de '
          'las 20:30 del 27 de diciembre (12-321, 12-323) y el aviso y la alerta de ola de frío a las 10:00 '
          '(12-302). El aviso preliminar 12-66 (emitido a las 04:20) no lista ningún aviso preliminar: el aviso '
          'preliminar de nevada intensa previsto esta madrugada para Gyeonggi (Dongducheon, Yangju, noreste y '
          'noroeste de Paju) se levantó al bajar la probabilidad de un aviso formal. El comentario KMA 12-136 '
          '(emitido a las 04:40): la nieve termina cerca de las 06:00 a 1–3 cm por hora en el noreste de Gyeonggi, '
          'con 1–5 cm previstos hoy en el noreste de Gyeonggi y 1–3 cm en el resto del área capitalina. La nieve '
          'puede helarse durante la noche: cuidado con calzadas y aceras heladas.'],
         ['Sin aviso preliminar — aviso preliminar KMA 12-66 (04:20)',
          'El aviso preliminar KMA 12-66 (emitido a las 04:20 del 28 de diciembre de 2026) no lista ningún aviso '
          'preliminar. Levantó el aviso preliminar de nevada intensa previsto esta madrugada para Gyeonggi '
          '(Dongducheon, Yangju, noreste y noroeste de Paju) al bajar la probabilidad de un aviso formal. Los 109 '
          'lugares comprobados de Seúl mantienen su horario del lunes y no se confirmó ningún cierre temporal.'],
         ['Jeju: avisos de tierra todos levantados a las 00:00 — KMA 12-328 / Jeju 12-87',
          'El aviso de nevada intensa para la isla de Jeju (zona alta de Jeju, zona media de la ciudad de Jeju y '
          'zona media de Seogwipo) se levantó a las 00:00 del 28 de diciembre (KMA 12-328; regional de Jeju 12-87): '
          'no queda ningún aviso meteorológico en tierra de Jeju. Sigue un aviso marítimo de olas para las demás '
          'zonas marítimas de Jeju; en las aguas costeras del norte y oeste de Jeju se levanta a las 08:00 (KMA '
          '12-338). Aeropuerto Internacional de Jeju a las 06:00: nubosidad mayor, 8,2 °C, viento oeste de 12 nudos, '
          'visibilidad superior a 10 km, techo de 3.500 pies; los avisos de cizalladura (despegue y aterrizaje) y '
          'viento fuerte del aeropuerto llegan hasta las 18:00 y las 09:00, y hoy hay cuatro vuelos precancelados.'],
         ['Antes de salir',
          'Seúl marca 2 °C de máxima con nieve hasta cerca de las 06:00; no hay aviso meteorológico en vigor en '
          'Seúl, Incheon ni Gyeonggi — el aviso de nevada intensa de Gyeonggi (Pocheon, Gapyeong) se levantó a las '
          '06:30 (KMA 12-339). La nieve caída durante la noche puede helarse: vigila calzadas y aceras heladas. '
          'Incheon (ICN) a las 06:00 muestra aguanieve 1,1 °C sin aviso del aeropuerto (el aviso de cizalladura '
          'terminó a las 06:00); Gimhae (PUS) a las 06:00, nubosidad mayor −1,0 °C sin aviso; Jeju (CJU) a las '
          '06:00, nubosidad mayor 8,2 °C con cizalladura hasta las 18:00 y viento fuerte hasta las 09:00.']]]}

for _lang, _pair in METRO_NOTICES.items():
    PAGES[_lang]['metro_h'], PAGES[_lang]['metro_rows'] = _pair

METRO_SRC = {'en': [['KMA special reports — northern Gyeonggi',
         ['{src_short}',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/special-report/list.do?stn=109',
          'special report 12-339 (national, issued and effective 06:30 on 28 December 2026) — heavy snow advisory '
          'lifted for Gyeonggi (Pocheon, Gapyeong); no heavy snow advisory remains in Seoul, Incheon or Gyeonggi '
          '(capital area 0), with advisories staying outside the tracked regions in Gangwon (Yanggu plain at warning '
          'level; Chuncheon, Hwacheon, Goseong highlands, Hongcheon, Inje, Yanggu highlands) and Jeonbuk (Wanju, '
          'Jinan, Muju); special report 12-335 (national, issued 04:10 on 28 December 2026, effective 04:10) — heavy '
          'snow advisory for Gyeonggi (Pocheon, Gapyeong) and Jeonbuk (Muju); special report 12-336 (issued 05:45) — '
          'heavy snow advisory for Jeonbuk (Wanju); special report 12-337 (issued and effective 05:50) — heavy snow '
          'advisory lifted for Gyeonggi (Yeoncheon; issued 01:00 in 12-330); special report 12-338 (issued 06:00) — '
          'heavy snow advisory lifted for Gangwon (Cheorwon) at 06:00 and wind-wave advisory lifted for the South '
          'Sea western far sea and the northern and western Jeju coastal waters at 08:00; special report 12-328 '
          '(00:00) — heavy snow advisory lifted for Jeju Island (Jeju highlands, Jeju City mid-mountain, Seogwipo '
          'mid-mountain); preliminary report 12-66 (issued 04:20) — no preliminary special report, the Gyeonggi '
          '(Dongducheon, Yangju, Paju north-east, north-west) preliminary lifted; commentary 12-136 (issued 04:40) — '
          'snow ends around 06:00, 1–3 cm/h in north-east Gyeonggi; weather information 12-73 (00:30) — snow or rain '
          'in Jeju to about 06:00.']]],
 'ja': [['KMA special reports — 京畿北部',
         ['{src_short}',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/special-report/list.do?stn=109',
          '特報第12-339号（全国、2026年12月28日06:30発表・06:30発効）— '
          '京畿道（抱川、加平）の大雪注意報を解除。ソウル・仁川・京畿に大雪注意報なし（首都圏0）、大雪注意報は対象外の江原道（楊口平地は警報、春川、華川、高城山地、洪川、麟蹄、楊口山地）と全北（完州、鎮安、茂朱）に残る。特報第12-335号（全国、2026年12月28日04:10発表・04:10発効）— '
          '京畿道（抱川、加平）と全北（茂朱）に大雪注意報。特報第12-336号（05:45発表）— 全北（完州）に大雪注意報。特報第12-337号（05:50発表・05:50発効）— '
          '01:00の第12-330号で発表した京畿道（漣川）の大雪注意報を解除。特報第12-338号（06:00発表）— '
          '江原道（鉄原）の大雪注意報を06:00に、南海南西部沖と済州北部・西部前海の波高注意報を08:00に解除。特報第12-328号（00:00）— '
          '済州道（済州道山地・済州市中山間・西帰浦市中山間）の大雪注意報を解除。予備特報第12-66号（04:20発表）— 予備特報なし（京畿道 '
          '東豆川・楊州・坡州北東部・北西部の予備特報を解除）。気象庁解説第12-136号（04:40発表）— 雪は06:00ごろまで、京畿北東部で毎時1〜3cm。気象庁気象情報第12-73号（00:30）— '
          '済州の雪または雨は06:00ごろまで。']]],
 'tw': [['KMA special reports — 京畿北部',
         ['{src_short}',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/special-report/list.do?stn=109',
          '第 12-339 號（全國，2026 年 12 月 28 日 06:30 發布・06:30 生效）— 解除京畿道（抱川、加平）大雪注意報。首爾、仁川、京畿已無大雪注意報（首都圈 '
          '0），大雪注意報留在範圍外的江原道（楊口平地為警報，春川、華川、高城山地、洪川、麟蹄、楊口山地）與全北（完州、鎮安、茂朱）。第 12-335 號（全國，2026 年 12 月 28 日 04:10 '
          '發布・04:10 生效）— 京畿道（抱川、加平）與全北（茂朱）大雪注意報。第 12-336 號（05:45 發布）— 全北（完州）大雪注意報。第 12-337 號（05:50 發布・05:50 生效）— '
          '解除京畿道（漣川；01:00 第 12-330 號發布）大雪注意報。第 12-338 號（06:00 發布）— '
          '解除江原道（鐵原）大雪注意報（06:00）與南海南西部遠海、濟州北部・西部前海風浪注意報（08:00）。第 12-328 號（00:00）— '
          '解除濟州道（濟州道山地、濟州市中山間、西歸浦市中山間）大雪注意報。預備特報第 12-66 號（04:20 發布）— 無預備特報（京畿道 東豆川・楊州・坡州東北部・西北部解除）。氣象廳解說第 12-136 '
          '號（04:40 發布）— 降雪到約 06:00，京畿東北每小時 1〜3 公分。氣象廳氣象資訊第 12-73 號（00:30）— 濟州的雪或雨到約 06:00。']]],
 'cn': [['KMA special reports — 京畿北部',
         ['{src_short}',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/special-report/list.do?stn=109',
          '第 12-339 号（全国，2026 年 12 月 28 日 06:30 发布・06:30 生效）— 解除京畿道（抱川、加平）大雪注意报。首尔、仁川、京畿已无大雪注意报（首都圈 '
          '0），大雪注意报留在范围外的江原道（杨口平地为警报，春川、华川、高城山地、洪川、麟蹄、杨口山地）与全北（完州、镇安、茂朱）。第 12-335 号（全国，2026 年 12 月 28 日 04:10 '
          '发布・04:10 生效）— 京畿道（抱川、加平）与全北（茂朱）大雪注意报。第 12-336 号（05:45 发布）— 全北（完州）大雪注意报。第 12-337 号（05:50 发布・05:50 生效）— '
          '解除京畿道（涟川；01:00 第 12-330 号发布）大雪注意报。第 12-338 号（06:00 发布）— '
          '解除江原道（铁原）大雪注意报（06:00）与南海南西部远海、济州北部・西部前海风浪注意报（08:00）。第 12-328 号（00:00）— '
          '解除济州道（济州道山地、济州市中山间、西归浦市中山间）大雪注意报。预备特报第 12-66 号（04:20 发布）— 无预备特报（京畿道 东豆川・杨州・坡州东北部・西北部解除）。气象厅解说第 12-136 '
          '号（04:40 发布）— 降雪到约 06:00，京畿东北每小时 1〜3 厘米。气象厅气象信息第 12-73 号（00:30）— 济州的雪或雨到约 06:00。']]],
 'es': [['KMA special reports — norte de Gyeonggi',
         ['{src_short}',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/special-report/list.do?stn=109',
          'aviso especial 12-339 (nacional, emitido y efectivo a las 06:30 del 28 de diciembre de 2026) — aviso de '
          'nevada intensa levantado para Gyeonggi (Pocheon, Gapyeong); sin aviso de nevada intensa en Seúl, Incheon '
          'ni Gyeonggi (área capitalina 0), con avisos que quedan fuera de las regiones seguidas en Gangwon (Yanggu '
          'llanura en nivel de alerta; Chuncheon, Hwacheon, tierras altas de Goseong, Hongcheon, Inje, tierras altas '
          'de Yanggu) y Jeonbuk (Wanju, Jinan, Muju); aviso especial 12-335 (nacional, emitido a las 04:10 del 28 de '
          'diciembre de 2026, efectivo 04:10) — aviso de nevada intensa para Gyeonggi (Pocheon, Gapyeong) y Jeonbuk '
          '(Muju); aviso especial 12-336 (emitido a las 05:45) — aviso de nevada intensa para Jeonbuk (Wanju); aviso '
          'especial 12-337 (emitido y efectivo a las 05:50) — aviso de nevada intensa levantado para Gyeonggi '
          '(Yeoncheon; emitido a la 01:00 en el 12-330); aviso especial 12-338 (emitido a las 06:00) — aviso de '
          'nevada intensa levantado para Gangwon (Cheorwon) a las 06:00 y aviso marítimo de olas levantado para el '
          'sur del mar del Sur occidental lejano y las aguas costeras del norte y oeste de Jeju a las 08:00; aviso '
          'especial 12-328 (00:00) — aviso de nevada intensa levantado para la isla de Jeju (zona alta de Jeju, zona '
          'media de la ciudad de Jeju y zona media de Seogwipo); aviso preliminar 12-66 (emitido a las 04:20) — sin '
          'aviso preliminar, levantado el de Gyeonggi (Dongducheon, Yangju, noreste y noroeste de Paju); comentario '
          'KMA 12-136 (emitido a las 04:40) — la nieve termina cerca de las 06:00, 1–3 cm/h en el noreste de '
          'Gyeonggi; información meteorológica 12-73 (00:30) — nieve o lluvia en Jeju hasta cerca de las 06:00.']]]}

for _lang, _rows in METRO_SRC.items():
    PAGES[_lang]['src'] = [list(_r) for _n, _r in _rows] + list(PAGES[_lang]['src'])
    DAY_COPY[_lang]['src'] = _rows + list(DAY_COPY[_lang]['src'])

AIRPORT_LIVE = {'en': ['Airport status — Incheon (ICN), Gimhae (PUS) and Jeju (CJU): observations 06:00 KST; Incheon warning '
        'lifted; Jeju windshear to 18:00, strong wind to 09:00',
        [['Incheon (ICN) — 06:00 KST',
          'Sleet, 1.1 °C (feels −3.4 °C), wind NW 10 kt, visibility 8,000 m, ceiling 800 ft. No airport warning is '
          'in effect: the windshear warning (landing and take-off directions) that ran from 27 Dec 22:12 ended at '
          '06:00 and was not extended. No delay or cancellation count is quoted without a live reading two hours old '
          'or less — check the official board at airport.kr before leaving.'],
         ['Gimhae (PUS) — 06:00 KST',
          'Mostly cloudy, −1.0 °C (feels −3.2 °C), wind NE 2 kt, visibility over 10 km, ceiling 6,000 ft. No airport '
          'warning is in effect. Check the official board at airport.co.kr for today’s departures and arrivals.'],
         ['Jeju (CJU) — 06:00 KST',
          'Mostly cloudy, 8.2 °C (feels 5.0 °C), wind W 12 kt, visibility over 10 km, ceiling 3,500 ft. Airport '
          'warnings: windshear (take-off and landing directions) from 25 Dec 12:00, extended to 18:00 on 28 '
          'December, and strong wind from 27 Dec 15:19, extended to 09:00 on 28 December. Today’s plan (Korea '
          'Airports Corporation): four flights pre-cancelled — domestic departures 214 with BX8768 14:35 cancelled, '
          'domestic arrivals 215 with BX8763 13:55 cancelled, international departures 38 with 9C7048 19:55 '
          'cancelled, international arrivals 36 with 9C7047 18:55 cancelled.'],
         ['Seoul, Incheon and Gyeonggi',
          'No weather advisory is in effect in Seoul, Incheon or Gyeonggi — the heavy snow advisory for Gyeonggi '
          '(Pocheon·Gapyeong) was lifted at 06:30 (KMA 12-339), after Yeoncheon at 05:50 (KMA 12-337); no '
          'preliminary advisory (KMA 12-66, 04:20). Snow ends around 06:00, heavy in north-east Gyeonggi at 1–3 cm/h '
          '(KMA commentary 12-136, 04:40), so allow extra time to the airport and watch for icy roads.']]],
 'ja': ['空港の運航状況 — 仁川（ICN）・金海（PUS）・済州（CJU）：06:00 KST観測、仁川のウインドシアは解除、済州のウインドシアは18:00まで・強風は09:00まで',
        [['仁川（ICN）— 06:00 KST',
          'みぞれ、1.1℃（体感−3.4℃）、北西の風10ノット、視程8,000m、雲底800フィート。発効中の空港特報はありません：12月27日22:12からの離着陸双方向のウインドシア特報は06:00に終了し、延長されませんでした。2時間以内の最新値がない限り遅延・欠航便数は記しません '
          '— 出発前に公式ボード（airport.kr）で確認してください。'],
         ['金海（PUS）— 06:00 KST',
          'くもり、−1.0℃（体感−3.2℃）、北東の風2ノット、視程10km以上、雲底6,000フィート。発効中の空港特報はありません。本日の出発・到着は公式ボード（airport.co.kr）で確認してください。'],
         ['済州（CJU）— 06:00 KST',
          'くもり、8.2℃（体感5.0℃）、西の風12ノット、視程10km以上、雲底3,500フィート。空港特報：離着陸のウインドシアは12月25日12:00から12月28日18:00までに、強風は12月27日15:19から12月28日09:00までに延長。本日の運航計画（韓国空港公社）：4便が事前欠航 '
          '— 国内線出発214便中BX8768 14:35、国内線到着215便中BX8763 13:55、国際線出発38便中9C7048 19:55、国際線到着36便中9C7047 18:55。'],
         ['ソウル・仁川・京畿',
          'ソウル・仁川・京畿に発効中の気象特報はありません — 京畿道（抱川・加平）の大雪注意報は06:30に解除（第12-339号）、漣川は05:50に解除（第12-337号）。予備特報なし（第12-66号 '
          '04:20）。雪は06:00ごろまで、京畿北東部では1時間に1〜3cm（気象庁解説第12-136号 04:40）続くため、空港へは時間に余裕を持って、凍結した道路に注意してください。']]],
 'tw': ['機場運航狀況 — 仁川（ICN）、金海（PUS）、濟州（CJU）：06:00 KST 觀測；仁川風切已解除，濟州風切到 18:00、強風到 09:00',
        [['仁川（ICN）— 06:00 KST',
          '雨夾雪、1.1°C（體感 −3.4°C）、西北風 10 節、能見度 8,000 公尺、雲底 800 英尺。目前沒有生效中的機場警報：12 月 27 日 22:12 起的起降雙向風切警報已於 06:00 '
          '結束，未延長。沒有兩小時內的最新實測就不列延誤・取消班次數 — 出發前請查官方看板（airport.kr）。'],
         ['金海（PUS）— 06:00 KST',
          '多雲、−1.0°C（體感 −3.2°C）、東北風 2 節、能見度 10 公里以上、雲底 6,000 英尺。目前沒有生效中的機場警報。本日出發與抵達請查官方看板（airport.co.kr）。'],
         ['濟州（CJU）— 06:00 KST',
          '多雲、8.2°C（體感 5.0°C）、西風 12 節、能見度 10 公里以上、雲底 3,500 英尺。機場警報：起降風切自 12 月 25 日 12:00 起，延長至 12 月 28 日 18:00；強風自 '
          '12 月 27 日 15:19 起，延長至 12 月 28 日 09:00。本日運航計畫（韓國機場公社）：4 班預先取消 — 國內線出發 214 班中 BX8768 14:35、國內線抵達 215 班中 '
          'BX8763 13:55、國際線出發 38 班中 9C7048 19:55、國際線抵達 36 班中 9C7047 18:55。'],
         ['首爾・仁川・京畿',
          '首爾、仁川、京畿沒有生效中的天氣特報 — 京畿道（抱川・加平）大雪注意報已於 06:30 解除（第 12-339 號）、漣川已於 05:50 解除（第 12-337 號）；無預備特報（第 12-66 號 '
          '04:20）。降雪到約 06:00，京畿東北每小時 1〜3 公分（氣象廳解說第 12-136 號 04:40），前往機場請預留時間並注意結冰道路。']]],
 'cn': ['机场运航状况 — 仁川（ICN）、金海（PUS）、济州（CJU）：06:00 KST 观测；仁川风切已解除，济州风切到 18:00、强风到 09:00',
        [['仁川（ICN）— 06:00 KST',
          '雨夹雪、1.1°C（体感 −3.4°C）、西北风 10 节、能见度 8,000 米、云底 800 英尺。目前没有生效中的机场警报：12 月 27 日 22:12 起的起降双向风切警报已于 06:00 '
          '结束，未延长。没有两小时内的最新实测就不列延误・取消班次数 — 出发前请查官方看板（airport.kr）。'],
         ['金海（PUS）— 06:00 KST',
          '多云、−1.0°C（体感 −3.2°C）、东北风 2 节、能见度 10 公里以上、云底 6,000 英尺。目前没有生效中的机场警报。本日出发与到达请查官方看板（airport.co.kr）。'],
         ['济州（CJU）— 06:00 KST',
          '多云、8.2°C（体感 5.0°C）、西风 12 节、能见度 10 公里以上、云底 3,500 英尺。机场警报：起降风切自 12 月 25 日 12:00 起，延长至 12 月 28 日 18:00；强风自 '
          '12 月 27 日 15:19 起，延长至 12 月 28 日 09:00。本日运航计划（韩国机场公社）：4 班预先取消 — 国内线出发 214 班中 BX8768 14:35、国内线到达 215 班中 '
          'BX8763 13:55、国际线出发 38 班中 9C7048 19:55、国际线到达 36 班中 9C7047 18:55。'],
         ['首尔・仁川・京畿',
          '首尔、仁川、京畿没有生效中的天气特报 — 京畿道（抱川・加平）大雪注意报已于 06:30 解除（第 12-339 号）、涟川已于 05:50 解除（第 12-337 号）；无预备特报（第 12-66 号 '
          '04:20）。降雪到约 06:00，京畿东北每小时 1〜3 厘米（气象厅解说第 12-136 号 04:40），前往机场请预留时间并注意结冰道路。']]],
 'es': ['Estado de los aeropuertos — Incheon (ICN), Gimhae (PUS) y Jeju (CJU): observaciones 06:00 KST; en Incheon '
        'levanta la cizalladura; en Jeju, cizalladura hasta las 18:00 y viento fuerte hasta las 09:00',
        [['Incheon (ICN) — 06:00 KST',
          'Aguanieve, 1,1 °C (sensación −3,4 °C), viento noroeste de 10 nudos, visibilidad 8.000 m, techo de 800 '
          'pies. No hay ningún aviso del aeropuerto en vigor: el aviso de cizalladura (aterrizaje y despegue) que '
          'regía desde el 27 dic 22:12 terminó a las 06:00 y no se prorrogó. No se cita ningún recuento de retrasos '
          'o cancelaciones sin una lectura en vivo de dos horas o menos: consulta el panel oficial en airport.kr '
          'antes de salir.'],
         ['Gimhae (PUS) — 06:00 KST',
          'Nubosidad mayor, −1,0 °C (sensación −3,2 °C), viento noreste de 2 nudos, visibilidad superior a 10 km, '
          'techo de 6.000 pies. No hay ningún aviso del aeropuerto en vigor. Consulta el panel oficial en '
          'airport.co.kr para las salidas y llegadas de hoy.'],
         ['Jeju (CJU) — 06:00 KST',
          'Nubosidad mayor, 8,2 °C (sensación 5,0 °C), viento oeste de 12 nudos, visibilidad superior a 10 km, techo '
          'de 3.500 pies. Avisos del aeropuerto: cizalladura (despegue y aterrizaje) desde el 25 dic 12:00, '
          'prorrogada hasta las 18:00 del 28 de diciembre, y viento fuerte desde el 27 dic 15:19, prorrogado hasta '
          'las 09:00 del 28 de diciembre. Plan de hoy (Korea Airports Corporation): cuatro vuelos precancelados — '
          'salidas nacionales 214 con BX8768 14:35 cancelada, llegadas nacionales 215 con BX8763 13:55 cancelada, '
          'salidas internacionales 38 con 9C7048 19:55 cancelada, llegadas internacionales 36 con 9C7047 18:55 '
          'cancelada.'],
         ['Seúl, Incheon y Gyeonggi',
          'No hay aviso meteorológico en vigor en Seúl, Incheon ni Gyeonggi — el aviso de nevada intensa para '
          'Gyeonggi (Pocheon·Gapyeong) se levantó a las 06:30 (KMA 12-339), tras Yeoncheon a las 05:50 (KMA 12-337); '
          'sin aviso preliminar (KMA 12-66, 04:20). La nieve termina cerca de las 06:00, fuerte en el noreste de '
          'Gyeonggi a 1–3 cm/h (comentario KMA 12-136, 04:40), así que deja tiempo extra hasta el aeropuerto y '
          'cuidado con las carreteras heladas.']]]}

for _lang, _pair in AIRPORT_LIVE.items():
    PAGES[_lang]['airport_h'], PAGES[_lang]['airport_rows'] = _pair

AIRPORT_SRC = {'en': [['KAC airport weather — Incheon',
         ['06:00 KST',
          'Korea Airports Corporation — AMO (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKSI',
          'Incheon Airport observation 06:00 KST — sleet, 1.1 °C (feels −3.4 °C), wind NW 10 kt, visibility 8,000 m, '
          'ceiling 800 ft; no airport warning in effect: the windshear warning (landing and take-off directions) '
          'from 27 Dec 22:12 ended at 06:00 and was not extended.']],
        ['KAC airport weather — Gimhae',
         ['06:00 KST',
          'Korea Airports Corporation — AMO (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPK',
          'Gimhae Airport observation 06:00 KST — mostly cloudy, −1.0 °C (feels −3.2 °C), wind NE 2 kt, visibility '
          'over 10 km, ceiling 6,000 ft; no airport warning in effect.']],
        ['KAC airport weather — Jeju',
         ['06:00 KST',
          'Korea Airports Corporation — AMO (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPC',
          'Jeju Airport observation 06:00 KST — mostly cloudy, 8.2 °C (feels 5.0 °C), wind W 12 kt, visibility over '
          '10 km, ceiling 3,500 ft; airport warnings: windshear (take-off and landing directions) from 25 Dec 12:00, '
          'to 18:00 on 28 December (extended), and strong wind from 27 Dec 15:19, to 09:00 on 28 December '
          '(extended).']],
        ['KMA special reports — capital area',
         ['{src_short}',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/special-report/list.do?stn=109',
          'special report 12-339 (national, issued and effective 06:30 on 28 December 2026) — heavy snow advisory '
          'lifted for Gyeonggi (Pocheon, Gapyeong); no heavy snow advisory in effect in Seoul, Incheon or Gyeonggi '
          '(capital area 0); advisories stay outside the tracked regions in Gangwon (Yanggu plain at warning level; '
          'Chuncheon, Hwacheon, Goseong highlands, Hongcheon, Inje, Yanggu highlands) and Jeonbuk (Wanju, Jinan, '
          'Muju); special report 12-335 (national, issued 04:10 on 28 December 2026, effective 04:10) — heavy snow '
          'advisory for Gyeonggi (Pocheon, Gapyeong) and Jeonbuk (Muju); special report 12-336 (issued 05:45) — '
          'heavy snow advisory for Jeonbuk (Wanju); special report 12-337 (issued and effective 05:50) — heavy snow '
          'advisory lifted for Gyeonggi (Yeoncheon; 12-330, 01:00); special report 12-338 (issued 06:00) — Gangwon '
          '(Cheorwon) heavy snow lifted 06:00, wind-wave advisory lifted 08:00 (South Sea western far sea, northern '
          'and western Jeju coastal waters); preliminary report 12-66 (issued 04:20) — no preliminary special report '
          'in effect (Gyeonggi Dongducheon, Yangju, Paju north-east and north-west lifted); KMA commentary 12-136 '
          '(issued 04:40) — snow ends around 06:00, 1–3 cm/h in north-east Gyeonggi; KMA weather information 12-73 '
          '(00:30).']],
        ['KMA special report — Jeju',
         ['{src_short}',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/special-report/list.do?stn=184',
          'special report 12-328 (national; Jeju regional 12-87), issued 00:00 on 28 December 2026 (effective 00:00) '
          '— heavy snow advisory lifted for Jeju Island (Jeju highlands, Jeju City mid-mountain, Seogwipo '
          'mid-mountain); no land weather advisory remains on Jeju; wind-wave advisory lifted at 08:00 for the '
          'northern and western Jeju coastal waters (12-338), while it stays for the remaining Jeju sea zones; KMA '
          'weather information 12-73 (00:30) — snow or rain in Jeju to about 06:00.']],
        ['KAC Jeju operations — 28 Dec',
         ['{src_short}',
          'Korea Airports Corporation (airport.co.kr/jeju)',
          'https://www.airport.co.kr/jeju/index.do',
          'Jeju operations for 28 December 2026 — domestic departures 214 with 1 pre-cancelled (BX8768 14:35), '
          'domestic arrivals 215 with 1 pre-cancelled (BX8763 13:55), international departures 38 with 1 '
          'pre-cancelled (9C7048 19:55), international arrivals 36 with 1 pre-cancelled (9C7047 18:55).']],
        ['Incheon Airport — official',
         ['{src_short}',
          'Incheon International Airport (airport.kr)',
          'https://www.airport.kr/ap_en/index.do',
          'official airport channel — check live flight boards, flight status and airline notices before '
          'departing.']],
        ['Gimhae Airport — official',
         ['{src_short}',
          'Gimhae International Airport (airport.co.kr)',
          'https://www.airport.co.kr/gimhae/index.do',
          'official airport channel — check live departures and arrivals before departing.']],
        ['Jeju Airport — official',
         ['{src_short}',
          'Jeju International Airport (airport.co.kr)',
          'https://www.airport.co.kr/jeju/index.do',
          'official airport channel — check live departures and arrivals before departing.']]],
 'ja': [['KAC airport weather — 仁川',
         ['06:00 KST',
          'Korea Airports Corporation — AMO (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKSI',
          '仁川空港06:00観測 — '
          'みぞれ、1.1℃（体感−3.4℃）、北西の風10ノット、視程8,000m、雲底800フィート。発効中の空港特報なし：12月27日22:12からの離着陸双方向のウインドシア特報は06:00に終了し、延長されませんでした。']],
        ['KAC airport weather — 金海',
         ['06:00 KST',
          'Korea Airports Corporation — AMO (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPK',
          '金海空港06:00観測 — くもり、−1.0℃（体感−3.2℃）、北東の風2ノット、視程10km以上、雲底6,000フィート。発効中の空港特報なし。']],
        ['KAC airport weather — 済州',
         ['06:00 KST',
          'Korea Airports Corporation — AMO (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPC',
          '済州空港06:00観測 — '
          'くもり、8.2℃（体感5.0℃）、西の風12ノット、視程10km以上、雲底3,500フィート。空港特報：離着陸のウインドシアは12月25日12:00から12月28日18:00まで（延長）、強風は12月27日15:19から12月28日09:00まで（延長）。']],
        ['KMA special reports — 首都圏',
         ['{src_short}',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/special-report/list.do?stn=109',
          '特報第12-339号（全国、2026年12月28日06:30発表・06:30発効）— '
          '京畿道（抱川、加平）の大雪注意報を解除、ソウル・仁川・京畿に大雪注意報なし（首都圏0）。大雪注意報は対象外の江原道（楊口平地は警報、春川、華川、高城山地、洪川、麟蹄、楊口山地）と全北（完州、鎮安、茂朱）に残る。特報第12-335号（全国、2026年12月28日04:10発表・04:10発効）— '
          '京畿道（抱川、加平）と全北（茂朱）に大雪注意報。特報第12-336号（05:45発表）— 全北（完州）に大雪注意報。特報第12-337号（05:50発表・05:50発効）— '
          '京畿道（漣川、01:00の第12-330号）の大雪注意報を解除。特報第12-338号（06:00発表）— '
          '江原道（鉄原）の大雪注意報を06:00に、南海南西部沖と済州北部・西部前海の波高注意報を08:00に解除。予備特報第12-66号（04:20発表）— 発効中の予備特報なし（京畿道 '
          '東豆川・楊州・坡州北東部・北西部を解除）。気象庁解説第12-136号（04:40発表）— 雪は06:00ごろまで、京畿北東部で毎時1〜3cm。気象庁気象情報第12-73号（00:30）。']],
        ['KMA special report — 済州',
         ['{src_short}',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/special-report/list.do?stn=184',
          '特報第12-328号（全国・済州地域第12-87号、2026年12月28日00:00発表・発効）— '
          '済州道（済州道山地・済州市中山間・西帰浦市中山間）の大雪注意報を解除、済州の陸上に気象特報なし。済州の残る海域に波高注意報が継続し、済州北部・西部前海は08:00に解除（第12-338号）。気象庁気象情報第12-73号（00:30）— '
          '済州の雪または雨は06:00ごろまで。']],
        ['KAC Jeju operations — 28 Dec',
         ['{src_short}',
          'Korea Airports Corporation (airport.co.kr/jeju)',
          'https://www.airport.co.kr/jeju/index.do',
          '2026年12月28日の済州運航計画 — 国内線出発214便のうち事前欠航1便（BX8768 14:35）、国内線到着215便のうち1便（BX8763 13:55）、国際線出発38便のうち1便（9C7048 '
          '19:55）、国際線到着36便のうち1便（9C7047 18:55）。']],
        ['Incheon Airport — official',
         ['{src_short}',
          'Incheon International Airport (airport.kr)',
          'https://www.airport.kr/ap_en/index.do',
          '公式の空港チャンネル — 出発前に運航ボード・運航状況・航空会社の案内を確認してください。']],
        ['Gimhae Airport — official',
         ['{src_short}',
          'Gimhae International Airport (airport.co.kr)',
          'https://www.airport.co.kr/gimhae/index.do',
          '公式の空港チャンネル — 出発前に本日の出発・到着を確認してください。']],
        ['Jeju Airport — official',
         ['{src_short}',
          'Jeju International Airport (airport.co.kr)',
          'https://www.airport.co.kr/jeju/index.do',
          '公式の空港チャンネル — 出発前に本日の出発・到着を確認してください。']]],
 'tw': [['KAC airport weather — 仁川',
         ['06:00 KST',
          'Korea Airports Corporation — AMO (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKSI',
          '仁川機場 06:00 觀測 — 雨夾雪、1.1°C（體感 −3.4°C）、西北風 10 節、能見度 8,000 公尺、雲底 800 英尺。目前沒有生效中的機場警報：12 月 27 日 22:12 '
          '起的起降雙向風切警報已於 06:00 結束，未延長。']],
        ['KAC airport weather — 金海',
         ['06:00 KST',
          'Korea Airports Corporation — AMO (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPK',
          '金海機場 06:00 觀測 — 多雲、−1.0°C（體感 −3.2°C）、東北風 2 節、能見度 10 公里以上、雲底 6,000 英尺。目前沒有生效中的機場警報。']],
        ['KAC airport weather — 濟州',
         ['06:00 KST',
          'Korea Airports Corporation — AMO (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPC',
          '濟州機場 06:00 觀測 — 多雲、8.2°C（體感 5.0°C）、西風 12 節、能見度 10 公里以上、雲底 3,500 英尺。機場警報：起降風切自 12 月 25 日 12:00 起至 12 月 28 '
          '日 18:00（延長）；強風自 12 月 27 日 15:19 起至 12 月 28 日 09:00（延長）。']],
        ['KMA special reports — 首都圈',
         ['{src_short}',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/special-report/list.do?stn=109',
          '第 12-339 號（全國，2026 年 12 月 28 日 06:30 發布・06:30 生效）— 解除京畿道（抱川、加平）大雪注意報，首爾、仁川、京畿無大雪注意報（首都圈 '
          '0）；大雪注意報留在範圍外的江原道（楊口平地為警報，春川、華川、高城山地、洪川、麟蹄、楊口山地）與全北（完州、鎮安、茂朱）。第 12-335 號（全國，2026 年 12 月 28 日 04:10 '
          '發布・04:10 生效）— 京畿道（抱川、加平）與全北（茂朱）大雪注意報。第 12-336 號（05:45 發布）— 全北（完州）大雪注意報。第 12-337 號（05:50 發布・05:50 生效）— '
          '解除京畿道（漣川；01:00 第 12-330 號）大雪注意報。第 12-338 號（06:00 發布）— '
          '解除江原道（鐵原）大雪注意報（06:00）與南海南西部遠海、濟州北部・西部前海風浪注意報（08:00）。預備特報第 12-66 號（04:20 發布）— 無生效中的預備特報（京畿道 '
          '東豆川・楊州・坡州東北部・西北部解除）。氣象廳解說第 12-136 號（04:40 發布）— 降雪到約 06:00，京畿東北每小時 1〜3 公分。氣象廳氣象資訊第 12-73 號（00:30）。']],
        ['KMA special report — 濟州',
         ['{src_short}',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/special-report/list.do?stn=184',
          '第 12-328 號（全國・濟州地域第 12-87 號，2026 年 12 月 28 日 00:00 發布・生效）— '
          '解除濟州道（濟州道山地、濟州市中山間、西歸浦市中山間）大雪注意報，濟州陸地已無氣象特報。濟州其餘海域風浪注意報持續，濟州北部・西部前海於 08:00 解除（第 12-338 號）。氣象廳氣象資訊第 12-73 '
          '號（00:30）— 濟州的雪或雨到約 06:00。']],
        ['KAC Jeju operations — 28 Dec',
         ['{src_short}',
          'Korea Airports Corporation (airport.co.kr/jeju)',
          'https://www.airport.co.kr/jeju/index.do',
          '2026 年 12 月 28 日濟州運航計畫 — 國內線出發 214 班中預先取消 1 班（BX8768 14:35）、國內線抵達 215 班中 1 班（BX8763 13:55）、國際線出發 38 班中 1 '
          '班（9C7048 19:55）、國際線抵達 36 班中 1 班（9C7047 18:55）。']],
        ['Incheon Airport — official',
         ['{src_short}',
          'Incheon International Airport (airport.kr)',
          'https://www.airport.kr/ap_en/index.do',
          '整體官方機場管道 — 出發前請確認看板、航班狀態與航空公司公告。']],
        ['Gimhae Airport — official',
         ['{src_short}',
          'Gimhae International Airport (airport.co.kr)',
          'https://www.airport.co.kr/gimhae/index.do',
          '官方機場管道 — 出發前請確認今日出發與抵達。']],
        ['Jeju Airport — official',
         ['{src_short}',
          'Jeju International Airport (airport.co.kr)',
          'https://www.airport.co.kr/jeju/index.do',
          '官方機場管道 — 出發前請確認今日出發與抵達。']]],
 'cn': [['KAC airport weather — 仁川',
         ['06:00 KST',
          'Korea Airports Corporation — AMO (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKSI',
          '仁川机场 06:00 观测 — 雨夹雪、1.1°C（体感 −3.4°C）、西北风 10 节、能见度 8,000 米、云底 800 英尺。目前没有生效中的机场警报：12 月 27 日 22:12 '
          '起的起降双向风切警报已于 06:00 结束，未延长。']],
        ['KAC airport weather — 金海',
         ['06:00 KST',
          'Korea Airports Corporation — AMO (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPK',
          '金海机场 06:00 观测 — 多云、−1.0°C（体感 −3.2°C）、东北风 2 节、能见度 10 公里以上、云底 6,000 英尺。目前没有生效中的机场警报。']],
        ['KAC airport weather — 济州',
         ['06:00 KST',
          'Korea Airports Corporation — AMO (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPC',
          '济州机场 06:00 观测 — 多云、8.2°C（体感 5.0°C）、西风 12 节、能见度 10 公里以上、云底 3,500 英尺。机场警报：起降风切自 12 月 25 日 12:00 起至 12 月 28 '
          '日 18:00（延长）；强风自 12 月 27 日 15:19 起至 12 月 28 日 09:00（延长）。']],
        ['KMA special reports — 首都圈',
         ['{src_short}',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/special-report/list.do?stn=109',
          '第 12-339 号（全国，2026 年 12 月 28 日 06:30 发布・06:30 生效）— 解除京畿道（抱川、加平）大雪注意报，首尔、仁川、京畿无大雪注意报（首都圈 '
          '0）；大雪注意报留在范围外的江原道（杨口平地为警报，春川、华川、高城山地、洪川、麟蹄、杨口山地）与全北（完州、镇安、茂朱）。第 12-335 号（全国，2026 年 12 月 28 日 04:10 '
          '发布・04:10 生效）— 京畿道（抱川、加平）与全北（茂朱）大雪注意报。第 12-336 号（05:45 发布）— 全北（完州）大雪注意报。第 12-337 号（05:50 发布・05:50 生效）— '
          '解除京畿道（涟川；01:00 第 12-330 号）大雪注意报。第 12-338 号（06:00 发布）— '
          '解除江原道（铁原）大雪注意报（06:00）与南海南西部远海、济州北部・西部前海风浪注意报（08:00）。预备特报第 12-66 号（04:20 发布）— 无生效中的预备特报（京畿道 '
          '东豆川・杨州・坡州东北部・西北部解除）。气象厅解说第 12-136 号（04:40 发布）— 降雪到约 06:00，京畿东北每小时 1〜3 厘米。气象厅气象信息第 12-73 号（00:30）。']],
        ['KMA special report — 济州',
         ['{src_short}',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/special-report/list.do?stn=184',
          '第 12-328 号（全国・济州地域第 12-87 号，2026 年 12 月 28 日 00:00 发布・生效）— '
          '解除济州道（济州道山地、济州市中山间、西归浦市中山间）大雪注意报，济州陆地已无气象特报。济州其余海域风浪注意报持续，济州北部・西部前海于 08:00 解除（第 12-338 号）。气象厅气象信息第 12-73 '
          '号（00:30）— 济州的雪或雨到约 06:00。']],
        ['KAC Jeju operations — 28 Dec',
         ['{src_short}',
          'Korea Airports Corporation (airport.co.kr/jeju)',
          'https://www.airport.co.kr/jeju/index.do',
          '2026 年 12 月 28 日济州运航计划 — 国内线出发 214 班中预先取消 1 班（BX8768 14:35）、国内线到达 215 班中 1 班（BX8763 13:55）、国际线出发 38 班中 1 '
          '班（9C7048 19:55）、国际线到达 36 班中 1 班（9C7047 18:55）。']],
        ['Incheon Airport — official',
         ['{src_short}',
          'Incheon International Airport (airport.kr)',
          'https://www.airport.kr/ap_en/index.do',
          '官方机场渠道 — 出发前请确认看板、航班状态与航空公司公告。']],
        ['Gimhae Airport — official',
         ['{src_short}',
          'Gimhae International Airport (airport.co.kr)',
          'https://www.airport.co.kr/gimhae/index.do',
          '官方机场渠道 — 出发前请确认今日出发与到达。']],
        ['Jeju Airport — official',
         ['{src_short}',
          'Jeju International Airport (airport.co.kr)',
          'https://www.airport.co.kr/jeju/index.do',
          '官方机场渠道 — 出发前请确认今日出发与到达。']]],
 'es': [['KAC airport weather — Incheon',
         ['06:00 KST',
          'Korea Airports Corporation — AMO (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKSI',
          'Observación del aeropuerto de Incheon 06:00 KST — aguanieve, 1,1 °C (sensación −3,4 °C), viento noroeste '
          'de 10 nudos, visibilidad 8.000 m, techo de 800 pies; sin aviso del aeropuerto en vigor: el aviso de '
          'cizalladura (aterrizaje y despegue) desde el 27 dic 22:12 terminó a las 06:00 y no se prorrogó.']],
        ['KAC airport weather — Gimhae',
         ['06:00 KST',
          'Korea Airports Corporation — AMO (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPK',
          'Observación del aeropuerto de Gimhae 06:00 KST — nubosidad mayor, −1,0 °C (sensación −3,2 °C), viento '
          'noreste de 2 nudos, visibilidad superior a 10 km, techo de 6.000 pies; sin aviso del aeropuerto en '
          'vigor.']],
        ['KAC airport weather — Jeju',
         ['06:00 KST',
          'Korea Airports Corporation — AMO (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPC',
          'Observación del aeropuerto de Jeju 06:00 KST — nubosidad mayor, 8,2 °C (sensación 5,0 °C), viento oeste '
          'de 12 nudos, visibilidad superior a 10 km, techo de 3.500 pies; avisos del aeropuerto: cizalladura en '
          'despegue y aterrizaje desde el 25 dic 12:00 hasta las 18:00 del 28 de diciembre (prorrogada), y viento '
          'fuerte desde el 27 dic 15:19 hasta las 09:00 del 28 de diciembre (prorrogado).']],
        ['KMA special reports — capital area',
         ['{src_short}',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/special-report/list.do?stn=109',
          'aviso especial 12-339 (nacional, emitido y efectivo a las 06:30 del 28 de diciembre de 2026) — aviso de '
          'nevada intensa levantado para Gyeonggi (Pocheon, Gapyeong); sin aviso de nevada intensa en vigor en Seúl, '
          'Incheon ni Gyeonggi (área capitalina 0); avisos fuera de las regiones seguidas en Gangwon (Yanggu llanura '
          'en nivel de alerta; Chuncheon, Hwacheon, tierras altas de Goseong, Hongcheon, Inje, tierras altas de '
          'Yanggu) y Jeonbuk (Wanju, Jinan, Muju); aviso especial 12-335 (nacional, emitido a las 04:10 del 28 de '
          'diciembre de 2026, efectivo 04:10) — aviso de nevada intensa para Gyeonggi (Pocheon, Gapyeong) y Jeonbuk '
          '(Muju); aviso especial 12-336 (emitido a las 05:45) — aviso de nevada intensa para Jeonbuk (Wanju); aviso '
          'especial 12-337 (emitido y efectivo a las 05:50) — aviso de nevada intensa levantado para Gyeonggi '
          '(Yeoncheon; 12-330, 01:00); aviso especial 12-338 (emitido a las 06:00) — aviso de nevada intensa '
          'levantado para Gangwon (Cheorwon) a las 06:00 y aviso marítimo de olas levantado a las 08:00 (sur del mar '
          'del Sur occidental lejano, aguas costeras del norte y oeste de Jeju); aviso preliminar 12-66 (emitido a '
          'las 04:20) — sin aviso preliminar en vigor (Gyeonggi Dongducheon, Yangju, noreste y noroeste de Paju '
          'levantados); comentario KMA 12-136 (emitido a las 04:40) — la nieve termina cerca de las 06:00, 1–3 cm/h '
          'en el noreste de Gyeonggi; información meteorológica KMA 12-73 (00:30).']],
        ['KMA special report — Jeju',
         ['{src_short}',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/special-report/list.do?stn=184',
          'aviso especial 12-328 (nacional; regional de Jeju 12-87), emitido a las 00:00 del 28 de diciembre de 2026 '
          '(efectivo 00:00) — aviso de nevada intensa levantado para la isla de Jeju (zona alta de Jeju, zona media '
          'de la ciudad de Jeju y zona media de Seogwipo); no queda ningún aviso meteorológico en tierra de Jeju; el '
          'aviso marítimo de olas sigue para las demás zonas marítimas de Jeju y se levanta a las 08:00 en las aguas '
          'costeras del norte y oeste de Jeju (12-338); información meteorológica KMA 12-73 (00:30) — nieve o lluvia '
          'en Jeju hasta cerca de las 06:00.']],
        ['KAC Jeju operations — 28 Dec',
         ['{src_short}',
          'Korea Airports Corporation (airport.co.kr/jeju)',
          'https://www.airport.co.kr/jeju/index.do',
          'Operación de Jeju del 28 de diciembre de 2026 — salidas nacionales 214 con 1 precancelada (BX8768 14:35), '
          'llegadas nacionales 215 con 1 precancelada (BX8763 13:55), salidas internacionales 38 con 1 precancelada '
          '(9C7048 19:55), llegadas internacionales 36 con 1 precancelada (9C7047 18:55).']],
        ['Incheon Airport — official',
         ['{src_short}',
          'Incheon International Airport (airport.kr)',
          'https://www.airport.kr/ap_en/index.do',
          'canal oficial del aeropuerto — consulta paneles de vuelos, estado de vuelos y avisos de aerolíneas antes '
          'de salir.']],
        ['Gimhae Airport — official',
         ['{src_short}',
          'Gimhae International Airport (airport.co.kr)',
          'https://www.airport.co.kr/gimhae/index.do',
          'canal oficial del aeropuerto — consulta salidas y llegadas en directo antes de salir.']],
        ['Jeju Airport — official',
         ['{src_short}',
          'Jeju International Airport (airport.co.kr)',
          'https://www.airport.co.kr/jeju/index.do',
          'canal oficial del aeropuerto — consulta salidas y llegadas en directo antes de salir.']]]}

for _lang, _rows in AIRPORT_SRC.items():
    PAGES[_lang]['src'] = [list(_r) for _n, _r in _rows] + list(PAGES[_lang]['src'])
    DAY_COPY[_lang]['src'] = _rows + list(DAY_COPY[_lang]['src'])

# The official portal notice reads '26. 12. 14.(Mon) 21:30 ~ '27. 1. 6.(Wed); all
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
h2 .n{flex:0 0 auto;display:inline-flex;align-items:center;justify-content:center;width:21px;height:21px;border-radius:50%;
background:var(--brand);color:#fff;font-size:11.5px;font-weight:800}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 13px}
.urgent .card{border:1.5px solid #f0c9b8;border-left:5px solid var(--hot);background:#fffaf7}
.urgent h2{color:#8d3413}
.status{border:1.5px solid #f0d6bd;border-left:5px solid var(--hot);background:#fffdf9;border-radius:14px;padding:12px 13px}
.badge{display:inline-block;margin:0 0 7px;padding:3px 9px;border-radius:999px;background:var(--hotbg);
color:#8d3413;font-size:10.8px;font-weight:800;letter-spacing:.04em}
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
    # 2026-12-27 10:00: the capital area — cold wave lifted, heavy snow prelim tonight
    if p.get('metro_rows'):
        b.append('<section class="eac urgent">')
        b.append(f'  <h2>🌨️ {esc(p["metro_h"])}</h2>')
        b.append('  <div class="card"><ul class="list aff">')
        for nm, tx in p['metro_rows']:
            b.append(f'    <li><span class="nm">{esc(nm)}</span><span class="tx">{plain(tx)}</span></li>')
        b.append('  </ul></div>')
        b.append('</section>')

    # 2026-12-26 18:54: the day's urgent item — Jeju heavy snow and Jeju Airport
    # cancellations, above the status box in all five editions.
    if p.get('jeju_rows'):
        b.append('<section class="eac urgent">')
        b.append(f'  <h2>❄️ {esc(p["jeju_h"])}</h2>')
        b.append('  <div class="card"><ul class="list aff">')
        for nm, tx in p['jeju_rows']:
            b.append(f'    <li><span class="nm">{esc(nm)}</span><span class="tx">{plain(tx)}</span></li>')
        b.append('  </ul></div>')
        b.append('</section>')

    # 2026-12-27 13:30: live airport status — Incheon (ICN), Gimhae (PUS), Jeju (CJU)
    if p.get('airport_rows'):
        b.append('<section class="eac urgent">')
        b.append(f'  <h2>✈️ {esc(p["airport_h"])}</h2>')
        b.append('  <div class="card"><ul class="list aff">')
        for nm, tx in p['airport_rows']:
            b.append(f'    <li><span class="nm">{esc(nm)}</span><span class="tx">{plain(tx)}</span></li>')
        b.append('  </ul></div>')
        b.append('</section>')

    # status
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
        b.append(f'  <h2>⚠️ {esc(p["eac_h"])}</h2>')
        b.append(f'  <div class="card"><p class="lead">{esc(p["eac_b"])}</p></div>')
        b.append('</section>')

    # instruction 800: New Year's Eve bell plan + KDCA Q1 2027 quarantine
    if p.get('bell_b'):
        b.append('<section class="eac">')
        b.append(f'  <h2>🔔 {esc(p["bell_h"])}</h2>')
        b.append(f'  <div class="card"><p class="lead">{esc(p["bell_b"])}</p></div>')
        b.append('</section>')
    if p.get('kdca_b'):
        b.append('<section class="eac">')
        b.append(f'  <h2>🛂 {esc(p["kdca_h"])}</h2>')
        b.append(f'  <div class="card"><p class="lead">{esc(p["kdca_b"])}</p></div>')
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


def build_feed(rss_date, day):
    title = _feed_esc(PAGES['en']['title'])
    desc = _feed_esc(feed_description(day))
    return (FEED_HEAD + '  <lastBuildDate>%s</lastBuildDate>\n' % rss_date +
            '  <item>\n'
            '    <title>%s</title>\n' % title +
            '    <link>https://koreatravelbible.com/en/alerts/</link>\n'
            '    <guid isPermaLink="true">https://koreatravelbible.com/en/alerts/</guid>\n' +
            '    <pubDate>%s</pubDate>\n' % rss_date +
            '    <category>seoul</category>\n'
            '    <description>%s</description>\n' % desc +
            '  </item>\n</channel>\n</rss>\n')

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
