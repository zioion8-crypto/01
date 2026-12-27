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


DAY_COPY = {
            'en': {
             'for': '2026-12-27',
             'calm': False,
             'title': 'Sunday 27 December: six closures; Tongin Market open',
             'desc': 'Six of the checked 109 close today, Sun 27 Dec: #1, #10, #39, #49, #53, #102. Manseon Hof (#38) is open. '
              'Tongin Market 11:00–16:00. Seoul: snow, −1/−12 °C.',
             'h1': 'Seoul, {en_day}: six Sunday closures, and Tongin Market is open',
             'sub': 'Checked {en_long}, {time} KST. Seoul, Incheon and Gyeonggi: the cold-wave warning and advisory lifted at '
              '10:00; the heavy snow advisories that covered all of Seoul, Incheon (Ganghwa, Yeongjong — the Incheon '
              'International Airport area — and northern Incheon) and Gyeonggi (Gwangmyeong, Bucheon, Gimpo, Goyang, '
              'Suwon, southern Paju) were lifted at 19:30 (KMA 12-321) — earlier, Gyeonggi (Ansan, Siheung, Hwaseong) '
              'and Incheon (southern Incheon) lifted at 18:30 (12-318), and Incheon (Ongjin) and the five West Sea '
              'islands at 17:50 (12-317); they had been issued through the afternoon: Incheon (Yeongjong, Gyeonggi '
              'Ansan) 13:00 (12-305), Incheon (Ganghwa) 14:30 (12-308), Gyeonggi (Gimpo, Hwaseong) 15:00 (12-309), '
              'Incheon (southern, northern Incheon) 15:30 (12-310), Gyeonggi (Bucheon, Goyang, southern Paju) 16:20 '
              '(12-313), Seoul (south-west Seoul) and Gyeonggi (Gwangmyeong, Siheung) 17:00 (12-314), Gyeonggi (Suwon) '
              '17:10 (12-315), Seoul (south-east, north-east and north-west Seoul) 17:40 (12-316). A heavy snow '
              'advisory took effect at 19:10 for Gyeonggi (Yangpyeong east, Yangpyeong west) (KMA 12-319) and was '
              'lifted at 20:30 (KMA 12-323) — no heavy snow advisory is in effect in Seoul, Incheon or Gyeonggi. '
              'Gangwon (Hongcheon and Inje highlands) was added at 19:20 (12-320), Gangwon (Cheorwon, Hwacheon, Yanggu '
              'plain) at 20:00 (12-322) and Jeonbuk (Sunchang) at 21:00 (12-324), outside the tracked regions. A heavy '
              'snow preliminary advisory (KMA preliminary report 12-64, issued 18:00) runs tonight 18:00–24:00 for '
              'Gyeonggi (Dongducheon, Yeoncheon, Pocheon, Gapyeong, Yangju, north-east and north-west Paju); the '
              'late-afternoon slot for Dongducheon, Yangju and north-east and north-west Paju was extended to tonight, '
              'and Cheorwon and Hwacheon were raised to an advisory at 20:00 (12-322). In Jeju the heavy snow advisory '
              'was lifted at 16:00 for Seogwipo east and south (KMA 12-312) and earlier at 14:00 for Jeju City north '
              'and west and Seogwipo west (KMA 12-306); advisories remain for three districts — the Jeju highlands, '
              'Jeju City mid-mountain and Seogwipo mid-mountain — after the highlands warning was lowered to an '
              'advisory at 12:00 and the strong-wind advisory was lifted across the island. Six of the checked 109 '
              'close today, Sunday 27 December: Euljiro Golden Pork Belly Alley (#1), Namdaemun Market (#10), '
              'Yangdaejang (#39), Daesong Galbi (#49), Jinju-jip (#53) and Kim Hee-seon Jeju Momguk (#102) — all closed '
              'every Sunday. The other 103 are open. Manseon Hof (#38) is open today 12:00–05:00 in Euljiro: the Sunday '
              'closure listed for it came from its Gangnam branch (659317471), not the main shop (Kakao 8332362, no '
              'regular closing day). Tongin Market is open 11:00–16:00: today is the fourth Sunday, and the market '
              'shuts as a whole only on the third (next on 17 January). Sunday hours: the National Museum of Korea '
              '09:30–17:30 (last entry 17:00), MMCA Seoul 10:00–18:00 (the top Kakao match for MMCA is a different '
              'place — its Sunday closure and 10:30–18:30 are not used), Jongmyo general viewing 09:00–17:30 (last '
              'entry 16:30), Gyeongbokgung 09:00–17:00 (last entry 16:00), Deoksugung 09:00–21:00 (last entry 20:00), '
              'Coffee Hanyakbang 11:00–20:00, N Seoul Tower 10:00–23:00, Seoul Sky 10:30–22:00, Coex Aquarium '
              '10:00–20:00 (last entry 19:00) and DDP 10:00–20:00. Today is the last day of the Han River Christmas '
              'Market at Ttukseom (14:00–21:00). The DDP media facade is back to its normal hours after yesterday’s '
              'extension. This week: Monday 28, Yukhoe Jamaejip, Deoksugung and Leeum close, and Tongin’s lunchbox cafe '
              'shuts; Tuesday 29, Gyeongbokgung, Jongmyo and Jagalchi Market close; Wednesday 30, Jamae Guksu closes '
              'and the National Museum and MMCA Seoul hold their night opening to 21:00; Thursday 31, no closure among '
              'the places that publish the day; Friday 1 January, DDP, Jinju-jip, the National Museum, Leeum and MMCA '
              'Seoul close for New Year’s Day, and The Hyundai Seoul is closed as a department store. Seoul: snow, −1 '
              '°C at its warmest and −12 °C before dawn, 48% chance of precipitation; sunrise 07:45, sunset 17:20.',
             'badge': 'TODAY — 6 SUNDAY CLOSURES · TONGIN OPEN',
             'status_b': 'The cold wave is over in Seoul, Incheon and Gyeonggi: the warning and advisory lifted at 10:00. The '
              'heavy snow advisories that had covered all of Seoul (south-west Seoul from 17:00, KMA 12-314; '
              'south-east, north-east and north-west Seoul from 17:40, 12-316), Incheon (Ganghwa, Yeongjong — the '
              'Incheon International Airport area — and northern Incheon) and Gyeonggi (Gwangmyeong, Bucheon, Gimpo, '
              'Goyang, Suwon, southern Paju) were lifted at 19:30 (KMA 12-321); Gyeonggi (Ansan, Siheung, Hwaseong) and '
              'Incheon (southern Incheon) lifted earlier at 18:30 (12-318), and Incheon (Ongjin) and the five West Sea '
              'islands at 17:50 (12-317). Gyeonggi (Yangpyeong east, Yangpyeong west) had a heavy snow advisory from '
              '19:10 (KMA 12-319), lifted at 20:30 (KMA 12-323) — no heavy snow advisory is in effect in Seoul, Incheon '
              'or Gyeonggi. A heavy snow preliminary advisory (KMA preliminary report 12-64, issued 18:00) runs tonight '
              '18:00–24:00 for Gyeonggi (Dongducheon, Yeoncheon, Pocheon, Gapyeong, Yangju, north-east and north-west '
              'Paju); the late-afternoon slot for Dongducheon, Yangju and north-east and north-west Paju was extended '
              'to tonight, and Gangwon (Cheorwon, Hwacheon) was raised to an advisory at 20:00 (12-322). In Jeju the '
              'heavy snow advisory was lifted at 16:00 for Seogwipo east and south (KMA 12-312) and earlier at 14:00 '
              'for Jeju City north and west and Seogwipo west (KMA 12-306); it remains for three districts — the '
              'highlands, Jeju City mid-mountain and Seogwipo mid-mountain — after the highlands warning was lowered to '
              'an advisory at 12:00 and the strong-wind advisory was lifted across the island. Six of the checked 109 '
              'close today, Sunday 27 December — Euljiro Golden Pork Belly Alley, Namdaemun Market, Yangdaejang, '
              'Daesong Galbi, Jinju-jip and Kim Hee-seon Jeju Momguk, all closed every Sunday — and the other 103 are '
              'open. Manseon Hof (#38) is open 12:00–05:00; its Sunday closure came from the Gangnam branch of the same '
              'name, not the Euljiro main shop. Tongin Market is open 11:00–16:00 (fourth Sunday). Sunday hours: the '
              'National Museum of Korea 09:30–17:30 (last entry 17:00), MMCA Seoul 10:00–18:00, Jongmyo general viewing '
              '09:00–17:30 (last entry 16:30), Gyeongbokgung 09:00–17:00 (last entry 16:00), Deoksugung 09:00–21:00 '
              '(last entry 20:00), Coffee Hanyakbang 11:00–20:00, N Seoul Tower 10:00–23:00, Seoul Sky 10:30–22:00, '
              'Coex Aquarium 10:00–20:00 (last entry 19:00), DDP 10:00–20:00. The Han River Christmas Market at '
              'Ttukseom is on its last day (14:00–21:00). Everything the winter plan carries runs as scheduled — the '
              'Gwanghwamun lights nightly 18:00–23:00 and the market 17:30–22:00 tonight (Sun–Thu), Seoul Light at the '
              'DDP 18:00–23:00 to 3 January, the lantern festival on Cheonggyecheon 18:00–23:00 to 31 January. The '
              '01:00 last-bus extension does not run tonight: it skips Sundays and public holidays.',
             'status_rows': [
              [
               'Today, Sun 27 Dec',
               'Six Sunday closers shut (#1·10·39·49·53·102); Manseon Hof (#38) open 12:00–05:00; Tongin Market open '
                '11:00–16:00 (fourth Sunday); National Museum 09:30–17:30, MMCA Seoul 10:00–18:00; Han River Christmas '
                'Market last day 14:00–21:00; cold wave lifted 10:00; Seoul·Incheon·Gyeonggi heavy snow lifted 19:30 (all '
                'of Seoul; Incheon Ganghwa·Yeongjong·north Incheon; Gyeonggi Gwangmyeong·Bucheon·Gimpo·Goyang·Suwon·south '
                'Paju — Ansan·Siheung·Hwaseong·south Incheon 18:30, Ongjin 17:50); Gyeonggi Yangpyeong (east·west) heavy '
                'snow advisory 19:10 lifted 20:30 (12-323) — no heavy snow advisory in Seoul·Incheon·Gyeonggi; snow '
                'prelim 18:00–24:00 tonight (Dongducheon·Yeoncheon·Pocheon·Gapyeong·Yangju·NE·NW Paju only; '
                'Cheorwon·Hwacheon raised to an advisory 20:00); Jeju snow advisory lifted 16:00 for Seogwipo south·east '
                '(14:00 Jeju City north·west·Seogwipo west), 3 districts remain (12:00 warning→advisory, strong wind '
                'lifted)',
              ],
              [
               'Tomorrow, Mon 28 Dec',
               'Yukhoe Jamaejip, Deoksugung and Leeum close; Tongin lunchbox cafe shut (market open); snow 0/−5 °C',
              ],
              [
               'Seoul today',
               'Snow, −12 °C before dawn and −1 °C at its warmest, 48% precipitation; sunrise 07:45, sunset 17:20',
              ],
              [
               'Tue 29 – Thu 31 Dec',
               'Tue: Gyeongbokgung, Jongmyo, Jagalchi Market (fifth Tuesday). Wed: Jamae Guksu; National Museum and MMCA '
                'Seoul night opening to 21:00. Thu: no closure; Gwangalli countdown 23:50; Bosingak bell 23:15–00:25 — '
                'Jongno·Cheonggyecheon-ro·Ujeongguk-ro closed 18:00–07:00, Jonggak station closed from 23:00, last trains '
                'to 02:00 (full plan in the bell section above)',
              ],
             ],
             'go_h': "Today's hours, and the week ahead",
             'go_lead': 'Sunday 27 December: six places close for their Sunday day off — Euljiro Golden Pork Belly Alley, '
              'Namdaemun Market, Yangdaejang, Daesong Galbi, Jinju-jip and Kim Hee-seon Jeju Momguk; Manseon Hof is '
              'open, and Tongin Market is open 11:00–16:00.',
             'go': [
              [
               'Today, Sunday 27 December',
               'Six places close for their Sunday day off: Euljiro Golden Pork Belly Alley (#1), Namdaemun Market (#10), '
                'Yangdaejang (#39), Daesong Galbi (#49), Jinju-jip (#53) and Kim Hee-seon Jeju Momguk (#102). Manseon Hof '
                '(#38) stays open today 12:00–05:00 — the Sunday closure listed for it came from the Gangnam branch of '
                'the same name, not the Euljiro main shop; the other 103 places are open. Tongin Market opens 11:00–16:00 '
                '— today is the fourth Sunday, so the market is open (it closes as a whole on the third Sunday only, next '
                'on 17 January). Sunday hours: the National Museum of Korea 09:30–17:30 (last entry 17:00), MMCA Seoul '
                '10:00–18:00 (the museum’s own hours — the top Kakao match is a different place, so its Sunday closure '
                'and 10:30–18:30 are not used), Jongmyo general viewing 09:00–17:30 (last entry 16:30), Gyeongbokgung '
                '09:00–17:00 (last entry 16:00), Deoksugung 09:00–21:00 (last entry 20:00), Coffee Hanyakbang '
                '11:00–20:00, N Seoul Tower 10:00–23:00, Seoul Sky 10:30–22:00, Coex Aquarium 10:00–20:00 (last entry '
                '19:00), DDP 10:00–20:00. The Han River Christmas Market at Ttukseom runs 14:00–21:00 for its last day '
                'today. Taejongdae’s free shuttle runs 09:30–17:30; Jamae Guksu in Jeju is open 09:00–18:00 (next closed '
                'Wednesday 30 December).',
              ],
              [
               'Seoul, Incheon and Gyeonggi: no heavy snow advisory — Yangpyeong (east, west) lifted 20:30 (KMA 12-323); '
                'the rest lifted 19:30 (12-321); snow prelim tonight 18:00–24:00',
               'KMA special report 12-321 (issued 19:30, effective 19:30) lifted the heavy snow advisory at 19:30 for '
                'all of Seoul, Incheon (Ganghwa, Yeongjong — the Incheon International Airport area — and northern '
                'Incheon) and Gyeonggi (Gwangmyeong, Bucheon, Gimpo, Goyang, Suwon, southern Paju). KMA special report '
                '12-319 (issued 19:10) issued a heavy snow advisory at 19:10 for Gyeonggi (Yangpyeong east, Yangpyeong '
                'west), and special report 12-323 (issued 20:30, effective 20:30) lifted it at 20:30 — no heavy snow '
                'advisory remains in Seoul, Incheon or Gyeonggi. 12-320 (19:20) issued one for Gangwon (Hongcheon and '
                'Inje highlands), 12-322 (20:00) for Gangwon (Cheorwon, Hwacheon, Yanggu plain) and 12-324 (21:00) for '
                'Jeonbuk (Sunchang), outside the tracked regions. KMA special report 12-302 (10:00) lifted the cold-wave '
                'warning for Gyeonggi (Yeoncheon, Pocheon, Gapyeong, north-east and north-west Paju) and the cold-wave '
                'advisory for Seoul (except south-east Seoul), Incheon (Ganghwa, Yeongjong, north) and Gyeonggi — no '
                'cold-wave advisory remains in the capital area. KMA preliminary report 12-64 (issued 18:00) gives a '
                'heavy snow preliminary advisory for tonight (18:00–24:00) for Gyeonggi (Dongducheon, Yeoncheon, Pocheon, '
                'Gapyeong, Yangju, north-east and north-west Paju) — the late-afternoon slot for Dongducheon, Yangju and '
                'north-east and north-west Paju (preliminary report 12-63, 10:00) was extended to tonight. Gangwon '
                '(Cheorwon, Hwacheon) left the preliminary list when it was raised to an advisory at 20:00 (12-322). '
                'Through the afternoon, heavy snow advisories were issued for Incheon (Yeongjong, Gyeonggi Ansan) at '
                '13:00 (12-305), Incheon (Ganghwa) at 14:30 (12-308), Gyeonggi (Gimpo, Hwaseong) at 15:00 (12-309), '
                'Incheon (southern Incheon, northern Incheon) at 15:30 (12-310), Gyeonggi (Bucheon, Goyang, southern '
                'Paju) at 16:20 (12-313), Seoul (south-west Seoul) and Gyeonggi (Gwangmyeong, Siheung) at 17:00 (12-314), '
                'Gyeonggi (Suwon) at 17:10 (12-315) and the rest of Seoul (south-east, north-east and north-west Seoul) '
                'at 17:40 (12-316) — all of Seoul under a heavy snow advisory. They were lifted for Incheon (Ongjin) and '
                'the five West Sea islands at 17:50 (12-317), Gyeonggi (Ansan, Siheung, Hwaseong) and Incheon (southern '
                'Incheon) at 18:30 (12-318), and for the rest at 19:30 (12-321). If you are flying today, check your '
                'airline and Incheon Airport’s official channel before departing — the Incheon Yeongjong advisory was '
                'lifted at 19:30. Seoul was −12.6 °C at 06:00 this morning. The 109 checked places run their normal '
                'Sunday hours.',
              ],
              [
               'The week ahead',
               'Monday 28: Yukhoe Jamaejip, Deoksugung and Leeum close, and Tongin’s lunchbox cafe shuts (the market '
                'itself is open). Tuesday 29: Gyeongbokgung, Jongmyo and Jagalchi Market close (the fifth Tuesday). '
                'Wednesday 30: Jamae Guksu closes; the National Museum and MMCA Seoul keep their Wednesday night opening '
                'to 21:00; Jongmyo is on general viewing for Culture Day. Thursday 31: no closure among the places that '
                'publish the day — the Gwangalli countdown at 23:50 (3,000 drones and lasers), the Bosingak bell-ringing '
                '23:15–00:25 (Jongno·Cheonggyecheon-ro·Ujeongguk-ro closed 18:00–07:00, Jonggak station closed from '
                '23:00, last trains to 02:00 — the bell section above has the full plan) and the N Seoul Tower cable car '
                'running to 24:00; Jongmyo runs timed tours. Friday 1 January: five places close for New Year’s Day — '
                'DDP, Jinju-jip, the National Museum of Korea, Leeum and MMCA Seoul. The Hyundai Seoul shuts as a '
                'department store, the Heuinyeoul information centre is closed (the village lanes stay open), and the N '
                'Seoul Tower observatory starts its closure to 31 March (the cable car runs from 06:00). Open on 1 '
                'January: Gyeongbokgung 09:00–17:00, Deoksugung 09:00–21:00, Jongmyo 09:00–17:30, Coffee Hanyakbang '
                '11:00–20:00, Daesong Galbi 11:00–21:00, Tongin Market 11:00–16:00, Onion Anguk 09:00–22:00, Delmoondo '
                '06:00–24:00, Seoul Sky 10:30–23:00, Coex Aquarium 10:00–20:00.',
              ],
              [
               'Tongin Market and the third Sunday',
               'The market itself shuts on the third Sunday of each month (20 December, then 17 January and 21 '
                'February); its coin lunchbox cafe also closes every Monday. On any other day coins are sold 11:00–15:00 '
                'on weekdays and 11:00–16:00 at weekends; today, the fourth Sunday, the market is open 11:00–16:00. '
                'Tomorrow, Monday 28, the lunchbox cafe is shut and the market is open. The customer centre is under '
                'rebuilding work to 30 January 2027.',
              ],
              [
               'Today in Seoul',
               'Sunday hours: the National Museum of Korea 09:30–17:30 (last entry 17:00), MMCA Seoul 10:00–18:00, '
                'Jongmyo general viewing 09:00–17:30 (last entry 16:30), Gyeongbokgung 09:00–17:00 (last entry 16:00), '
                'Deoksugung 09:00–21:00 (last entry 20:00), N Seoul Tower 10:00–23:00, Seoul Sky 10:30–22:00, Coex '
                'Aquarium 10:00–20:00 (last entry 19:00), DDP 10:00–20:00, Coffee Hanyakbang 11:00–20:00. Seoul Plaza ice '
                'rink 10:00–00:30 at ₩1,000. Seoul Light Gwanghwamun 18:00–23:00 with the Gwanghwamun Market 17:30–22:00 '
                'tonight (Sun–Thu); the Seoul Lantern Festival on Cheonggyecheon 18:00–23:00. The DDP media facade is '
                'back to its normal hours after yesterday’s extension. Sunset 17:20. The 01:00 last-bus extension runs on '
                '87 routes through 31 December, except Sundays and public holidays — so not tonight.',
              ],
              [
               'Today in Busan and Jeju',
               'The Gwangalli Beach drone show does not fly tonight (regular shows are Saturdays 19:00 and 21:00); the '
                'next round is the countdown on 31 December at 23:50. Taejongdae’s free shuttle runs today (Wednesday to '
                'Sunday, 09:30–17:30, tickets from 09:10; the Danubi train stays off while safety work continues), and '
                'Jagalchi Market is open (next closed Tuesday 29 December). Jamae Guksu in Jeju is open today '
                '09:00–18:00; Manjanggul opens 09:00–17:00 (its first Wednesday closure next falls on 6 January 2027). '
                'Jeju is under a heavy snow advisory in three districts — the highlands, Jeju City mid-mountain and '
                'Seogwipo mid-mountain; the advisory was lifted at 16:00 for Seogwipo east and south (KMA 12-312) and '
                'earlier at 14:00 for Jeju City north and west and Seogwipo west (KMA 12-306). The highlands warning was '
                'lowered to an advisory at 12:00 and the strong-wind advisory was lifted across Jeju at the same hour '
                '(KMA 12-303). Jeju International Airport at 21:00: rain, 5.4 °C, north-north-west wind 12 kt, visibility '
                'over 10 km, ceiling 3,000 ft; windshear warnings and the strong-wind warning run to 00:00 on 28 '
                'December; 505 flights are planned today (the Jeju block above has the details).',
              ],
              [
               'Where to check',
               'The Tongin notice carried in the spot, the palace rule behind the holiday list, and the closing-day '
                'ledger the date filter reads — all linked under Check it yourself.',
              ],
             ],
             'wx_h': 'Seoul today: snow, −1/−12 °C, 48% precipitation',
             'wx_b': 'Snow through the day, −12 °C before dawn and −1 °C at its warmest in the afternoon, 48% chance of '
              'precipitation and a light wind. Monday brings snow early, 0/−5 °C (40%), and Tuesday clears, mostly '
              'clear 1/−7 °C. Sunrise 07:45, sunset 17:20.',
             'act': [
              [
               'Seoul, Incheon and Gyeonggi weather',
               'The cold wave is over in the capital: the warning and advisory lifted at 10:00. The heavy snow '
                'advisories that covered all of Seoul, Incheon (Ganghwa, Yeongjong — the Incheon International Airport '
                'area — and northern Incheon) and Gyeonggi (Gwangmyeong, Bucheon, Gimpo, Goyang, Suwon, southern Paju) '
                'were lifted at 19:30 (KMA 12-321); Gyeonggi (Ansan, Siheung, Hwaseong) and Incheon (southern Incheon) '
                'lifted at 18:30 (12-318), and Incheon (Ongjin) and the five West Sea islands at 17:50 (12-317). A heavy '
                'snow advisory took effect at 19:10 for Gyeonggi (Yangpyeong east, Yangpyeong west) (KMA 12-319) and was '
                'lifted at 20:30 (KMA 12-323) — no heavy snow advisory is in effect in Seoul, Incheon or Gyeonggi. '
                'Gangwon (Hongcheon and Inje highlands) was added at 19:20 (12-320), Gangwon (Cheorwon, Hwacheon, Yanggu '
                'plain) at 20:00 (12-322) and Jeonbuk (Sunchang) at 21:00 (12-324), outside the tracked regions. A heavy '
                'snow preliminary advisory runs tonight 18:00–24:00 for Gyeonggi (Dongducheon, Yeoncheon, Pocheon, '
                'Gapyeong, Yangju, north-east and north-west Paju) — a preliminary advisory, so watch for a formal '
                'advisory to follow; Cheorwon and Hwacheon were raised to an advisory at 20:00 (12-322). Seoul stays '
                'below freezing all day; snow that fell this afternoon can freeze overnight, so take care on the roads '
                'tonight and tomorrow morning.',
              ],
              [
               'In Seoul today',
               'A snowy Sunday and the city is open where it matters: Gyeongbokgung (09:00–17:00), the National Museum '
                'to 17:30, MMCA Seoul to 18:00, Deoksugung to 21:00, Jongmyo on general-viewing hours 09:00–17:30, the '
                'rink 10:00–00:30. Six places are closed for their Sunday day off, and Tongin Market is open 11:00–16:00. '
                'Lights 18:00–23:00 and the Gwanghwamun market 17:30–22:00. Line 5 to Gwanghwamun — a warm coat and '
                'waterproof shoes, −12 °C before dawn.',
              ],
              [
               'Tomorrow, Monday',
               'Yukhoe Jamaejip, Deoksugung and Leeum close for their day off; Tongin’s lunchbox cafe is shut and the '
                'market is open. Snow, 0/−5 °C.',
              ],
              [
               'Jeju and Busan',
               'The Gwangalli drone show does not fly tonight; the next round is the countdown on 31 December at 23:50. '
                'Taejongdae’s free shuttle runs 09:30–17:30 today. Jamae Guksu is open today 09:00–18:00 (next Wednesday '
                'closure 30 December). Manjanggul opens 09:00–17:00 today (next first-Wednesday closure 6 January 2027). '
                'Jeju: the heavy snow advisory was lifted at 16:00 for Seogwipo east and south (KMA 12-312) and earlier '
                'at 14:00 for Jeju City north and west and Seogwipo west (KMA 12-306); it remains for the highlands, Jeju '
                'City mid-mountain and Seogwipo mid-mountain. At 21:00 the airport has rain, 5.4 °C and visibility over '
                '10 km; windshear warnings and the strong-wind warning run to 00:00 on 28 December; 505 flights are '
                'planned today.',
              ],
             ],
             'faq': [
              [
               'Is Jamae Guksu open today?',
               'Yes. Jamae Guksu closes every Wednesday, so it is open today, Sunday 27 December, 09:00–18:00, with a '
                'break from 14:30 to 16:10 and the last order at 17:50; its next Wednesday closure is 30 December. The '
                'queue is shortest outside the lunch hour.',
              ],
              [
               'Is the Seongsu brewery open today?',
               'Yes. Seoul Brewery Seongsu runs 12:00–24:00 every day with no regular closing day, and no closure notice '
                'is open now.',
              ],
              [
               'What does the Asiana change mean today?',
               'Nothing changes today: the OZ-to-KE switch finished at 14:00 on 18 December, so award tickets, upgrades, '
                'Cash & Miles and e-coupons are issued normally, and OZ flight numbers are Korean Air’s KE. Tickets '
                'already issued still fly.',
              ],
              [
               'Is anything closed today?',
               'Six places close today, Sunday 27 December: Euljiro Golden Pork Belly Alley (#1), Namdaemun Market '
                '(#10), Yangdaejang (#39), Daesong Galbi (#49), Jinju-jip (#53) and Kim Hee-seon Jeju Momguk (#102) — all '
                'closed every Sunday. Manseon Hof (#38) is open today 12:00–05:00; its Sunday closure came from the '
                'Gangnam branch of the same name. The other 103 of the checked 109 are open, and Tongin Market is open '
                '11:00–16:00 (fourth Sunday). Sunday hours: National Museum of Korea 09:30–17:30 (last entry 17:00), MMCA '
                'Seoul 10:00–18:00, Jongmyo general viewing 09:00–17:30 (last entry 16:30), Gyeongbokgung 09:00–17:00 '
                '(last entry 16:00), Deoksugung 09:00–21:00. The list is free and needs no account.',
              ],
             ],
             'city': [
              [
               'What to wear',
               'About −1 °C at its warmest and −12 °C before dawn, with snow (48%): a warm winter coat, gloves, a scarf '
                'and waterproof shoes. Seoul stays below freezing all day, so paths can be icy.',
              ],
             ],
             'src': [
              [
               'Seoul Brewery',
               [
                '26 Dec',
                'Seoul Brewery',
                'https://www.seoulbrewery.com/',
                'its December notice — temporary closures 1–3 and 17 December and 12:00–24:00 otherwise, no regular '
                 'closing day; the 26 December pass confirms 12:00–24:00',
               ],
              ],
              [
               'Apple Weather',
               [
                '{src_short}, {time}',
                'Apple Weather',
                'https://developer.apple.com/weatherkit/data-source-attribution/',
                'the Seoul forecast for today: snow, −1 °C high and −12 °C low, 48% chance of precipitation',
               ],
              ],
             ],
            },
            'ja': {
             'for': '2026-12-27',
             'calm': False,
             'title': '本日12/27（日）：日曜定休6か所・通仁市場は営業',
             'desc': '確認済み109か所のうち本日12月27日（日）は日曜定休の6か所が休み、残る103か所は営業。万善ホフ（#38）は本日12:00〜05:00営業。通仁市場は第四日曜で11:00〜16:00営業。ソウルは雪、−'
              '1/−12℃。',
             'h1': '{cjk_day}ソウル：日曜定休の6か所が休み、通仁市場は営業',
             'sub': '{cjk_date} '
              '{time}（韓国時間）確認。ソウル・仁川・京畿は10:00に寒波警報・注意報が解除されました。午後からソウル全域、仁川（江華・仁川永宗＝仁川国際空港一帯・仁川北部）、京畿道（光明・富川・金浦・高陽・水原・坡'
              '州南部）に出ていた大雪注意報は19:30に解除されました（第12-321号）— '
              '京畿道（安山・始興・華城）と仁川（仁川南部）は18:30（第12-318号）、仁川（甕津）と西海5島は17:50（第12-317号）に解除。午後の発表は、13:00 '
              '仁川（仁川永宗）・京畿道（安山）（第12-305号）、14:30 仁川（江華）（第12-308号）、15:00 京畿道（金浦・華城）（第12-309号）、15:30 '
              '仁川（仁川南部・仁川北部）（第12-310号）、16:20 京畿道（富川・高陽・坡州南部）（第12-313号）、17:00 ソウル（ソウル南西部）・京畿道（光明・始興）（第12-314号）、17:10 '
              '京畿道（水原）（第12-315号）、17:40 '
              'ソウル（ソウル南東部・北東部・北西部）（第12-316号）。19:10に京畿道（楊平東部・楊平西部）に大雪注意報が発表され（第12-319号）、20:30に解除されました（第12-323号）— '
              'ソウル・仁川・京畿道に発効中の大雪注意報はありません（首都圏0地域）。江原道（洪川山間・麟蹄山間）は19:20（第12-320号）、江原道（鉄原・華川・楊口平地）は20:00（第12-322号）、全北（淳昌）'
              'は21:00（第12-324号）に追加されました（対象地域外）。大雪予備特報（第12-64号、18:00発表）が今夜18:00〜24:00に京畿道（東豆川・漣川・抱川・加平・楊州・坡州北東部・北西部）に出てい'
              'ます（東豆川・楊州・坡州北東部・北西部は遅い午後から今夜に延長。鉄原・華川は20:00の大雪注意報に格上げされ予備特報から外れました）。済州は16:00に西帰浦市南部・東部（第12-312号）、14:00に済'
              '州市北部・西部、西帰浦市西部の大雪注意報が解除されました（気象庁第12-306号）。大雪注意報は山地・済州市中山間・西帰浦市中山間の3地域に残っています（12:00に山地の大雪警報が注意報に下がり、強風注意報'
              'は全域で解除：第12-303号）。確認済み109か所のうち本日12月27日（日）に休みなのは、毎週日曜が定休の6か所 — '
              '乙支路サンスカプサンと路地サムギョプサル（#1）、南大門市場（#10）、両大腸（#39）、テソンカルビ（#49）、晋州家（#53）、キム・ヒソン済州モムグク（#102）— '
              'です。残る103か所は開いています。万善ホフ（#38）は本日12:00〜05:00で営業しています（これまで出ていた日曜休みは、同名の江南店のもので本店の情報ではありません）。通仁市場は本日、第四日曜なので1'
              '1:00〜16:00で開いています（市場全体が休むのは第三日曜のみ、次は1月17日）。日曜の時間：国立中央博物館09:30〜17:30（最終入場17:00）、国立現代美術館ソウル10:00〜18:00（カカオ'
              '上位の一致は別の場所で、その日曜休みと10:30〜18:30は使いません）、宗廟は一般観覧09:00〜17:30（最終入場16:30）、景福宮09:00〜17:00（最終入場16:00）、徳寿宮09:00〜2'
              '1:00（最終入場20:00）、コーヒー漢薬房11:00〜20:00、Nソウルタワー10:00〜23:00、ソウルスカイ10:30〜22:00、コエックス・アクアリウム10:00〜20:00（最終入場19:0'
              '0）、DDP '
              '10:00〜20:00。トゥクソム漢江公園の漢江クリスマスマーケットは本日が最終日（14:00〜21:00）。DDPのメディアファサードは昨日の延長が終わり、通常時間に戻りました。今週：月曜12月28日はユク'
              'フェジャメジプ・徳寿宮・リウムが休みで、通仁の弁当カフェも休み。火曜12月29日は景福宮・宗廟・チャガルチ市場が休み。水曜12月30日はチャメグクスが休み、国立中央博物館と国立現代美術館ソウルは水曜夜間開館で'
              '21:00まで。木曜12月31日はこの日を公表している場所に休みはありません。金曜1月1日は元日でDDP・晋州家・国立中央博物館・リウム・国立現代美術館ソウルの5か所が休館し、ザ・ヒュンダイ・ソウルは百貨店の'
              '休店日です。ソウルは雪、明け方−12℃・最高−1℃、降水確率48%。日の出07:45、日の入り17:20。',
             'badge': '本日 — 日曜定休6か所・通仁市場は営業',
             'status_b': 'ソウル・仁川・京畿の寒波警報・注意報は10:00に解除されました。ソウル全域（ソウル南西部は17:00・第12-314号、南東部・北東部・北西部は17:40・第12-316号）、仁川（江華・仁川永宗＝仁川国際'
              '空港一帯・仁川北部）、京畿道（光明・富川・金浦・高陽・水原・坡州南部）に出ていた大雪注意報は19:30に解除されました（気象庁第12-321号）。京畿道（安山・始興・華城）と仁川（仁川南部）は18:30（第1'
              '2-318号）、仁川（甕津）と西海5島は17:50（第12-317号）に先に解除されています。19:10から京畿道（楊平東部・楊平西部）に大雪注意報が発効していましたが、20:30に解除されました（第12-3'
              '23号）— '
              'ソウル・仁川・京畿道に発効中の大雪注意報はありません。大雪予備特報（第12-64号、18:00発表）が今夜18:00〜24:00に京畿道（東豆川・漣川・抱川・加平・楊州・坡州北東部・北西部）に出ています（東豆'
              '川・楊州・坡州北東部・北西部は遅い午後から今夜に延長。鉄原・華川は20:00の大雪注意報に格上げ）。済州は16:00に西帰浦市南部・東部（気象庁第12-312号）、14:00に済州市北部・西部、西帰浦市西部の'
              '大雪注意報が解除されました（第12-306号）。大雪注意報は山地・済州市中山間・西帰浦市中山間の3地域に残っています（12:00に山地の大雪警報が注意報に下がり、強風注意報は全域で解除：第12-303号）。確'
              '認済み109か所のうち本日12月27日（日）は日曜定休の6か所（乙支路サンスカプサンと路地サムギョプサル、南大門市場、両大腸、テソンカルビ、晋州家、キム・ヒソン済州モムグク）が休み、残る103か所が開いていま'
              'す。万善ホフ（#38）は本日12:00〜05:00で営業（日曜休みとしたのは江南の同名店の情報でした）。通仁市場は第四日曜で11:00〜16:00営業。日曜の時間：国立中央博物館09:30〜17:30（最終入'
              '場17:00）、国立現代美術館ソウル10:00〜18:00、宗廟は一般観覧09:00〜17:30（最終入場16:30）、景福宮09:00〜17:00（最終入場16:00）、徳寿宮09:00〜21:00、コーヒ'
              'ー漢薬房11:00〜20:00、Nソウルタワー10:00〜23:00、ソウルスカイ10:30〜22:00、コエックス・アクアリウム10:00〜20:00（最終入場19:00）、DDP '
              '10:00〜20:00。トゥクソム漢江公園の漢江クリスマスマーケットは本日が最終日（14:00〜21:00）。冬の予定は予定どおり：光化門のライトは毎晩18:00〜23:00・マーケットとともに1月10日まで'
              '（本日は17:30〜22:00）、DDPのソウルライトは18:00〜23:00で1月3日まで、清渓川のソウル灯籠祭は18:00〜23:00で1月31日まで。最終バス01:00の延長は日曜・祝日を除くため今夜は'
              'ありません。',
             'status_rows': [
              [
               '本日 12/27（日）',
               '日曜定休6か所が休み（#1・10・39・49・53・102）、万善ホフ（#38）は12:00〜05:00営業、通仁市場は11:00〜16:00営業（第四日曜）。国立中央博物館は17:30まで、国立現代美術館ソ'
                'ウルは18:00まで。漢江クリスマスマーケット最終日14:00〜21:00。寒波警報・注意報は10:00解除、ソウル全域・仁川（江華・仁川永宗・仁川北部）・京畿（光明・富川・金浦・高陽・水原・坡州南部）の大雪'
                '注意報は19:30解除（京畿（安山・始興・華城）・仁川（仁川南部）18:30解除、仁川（甕津）17:50解除）、京畿（楊平東部・西部）19:10大雪注意報→20:30解除（第12-323号、首都圏の大雪注意報'
                '0）、大雪予備特報は今夜18:00〜24:00に東豆川・漣川・抱川・加平・楊州・坡州北東部・北西部（鉄原・華川は20:00に注意報へ格上げ）、済州は大雪警報→注意報12:00・強風全域解除、16:00に西帰浦'
                '市南部・東部の注意報解除（14:00済州市北部・西部・西帰浦市西部解除、残り3地域）',
              ],
              [
               '明日 12/28（月）',
               'ユクフェジャメジプ・徳寿宮・リウムが休み、通仁の弁当カフェも休み（市場は営業）。雪、0/−5℃',
              ],
              [
               'ソウル天気',
               '雪、明け方−12℃・最高−1℃、降水確率48%。日の出07:45、日の入り17:20',
              ],
              [
               '12/29（火）〜31（木）',
               '火：景福宮・宗廟・チャガルチ市場（第五火曜）。水：チャメグクス、国立中央博物館・国立現代美術館ソウルは夜間開館21:00まで。木：休みなし、広安里カウントダウン23:50、普信閣の除夜の鐘23:15〜00:2'
                '5（鍾路・清渓川路・郵政局路は18:00〜07:00通行止め、鍾閣駅23:00から無停車、終電02:00 — 詳細は上の除夜の鐘ブロック）',
              ],
             ],
             'go_h': '本日の営業時間と、今週の予定',
             'go_lead': '12月27日（日）：日曜定休の6か所（乙支路サンスカプサンと路地サムギョプサル、南大門市場、両大腸、テソンカルビ、晋州家、キム・ヒソン済州モムグク）が休み、万善ホフは営業、通仁市場は11:00〜16:00で営'
              '業しています。',
             'go': [
              [
               '本日 12月27日（日）',
               '日曜定休の6か所が休みです：乙支路サンスカプサンと路地サムギョプサル（#1）、南大門市場（#10）、両大腸（#39）、テソンカルビ（#49）、晋州家（#53）、キム・ヒソン済州モムグク（#102）。万善ホフ（'
                '#38）は本日12:00〜05:00で営業します（日曜休みとしたのは江南の同名店の情報で、乙支路の本店は定休日なし）。残る103か所は開いています。通仁市場は11:00〜16:00で開いています — '
                '本日は第四日曜なので営業（市場全体が休むのは第三日曜のみ、次は1月17日）。日曜の時間：国立中央博物館09:30〜17:30（最終入場17:00）、国立現代美術館ソウル10:00〜18:00（同館の時間 — '
                'カカオ上位の一致は別の場所で、その日曜休みと10:30〜18:30は使いません）、宗廟は一般観覧09:00〜17:30（最終入場16:30）、景福宮09:00〜17:00（最終入場16:00）、徳寿宮09:0'
                '0〜21:00（最終入場20:00）、コーヒー漢薬房11:00〜20:00、Nソウルタワー10:00〜23:00、ソウルスカイ10:30〜22:00、コエックス・アクアリウム10:00〜20:00（最終入場1'
                '9:00）、DDP '
                '10:00〜20:00。トゥクソム漢江公園の漢江クリスマスマーケットは本日14:00〜21:00で最終日です。太宗台の無料シャトルは09:30〜17:30運行、済州のチャメグクスは09:00〜18:00で営業'
                '（次の水曜休みは12月30日）。',
              ],
              [
               'ソウル・仁川・京畿：発効中の大雪注意報なし — 楊平（東部・西部）は20:30解除（第12-323号）、残りは19:30解除（第12-321号）／大雪予備特報は今夜18:00〜24:00',
               'KMA '
                '特報第12-321号（19:30発表・19:30発効）は19:30、ソウル全域、仁川（江華・仁川永宗＝仁川国際空港一帯・仁川北部）、京畿道（光明・富川・金浦・高陽・水原・坡州南部）の大雪注意報を解除しました。'
                'KMA 特報第12-319号（19:10発表）は19:10、京畿道（楊平東部・楊平西部）に大雪注意報を発表し、第12-323号（20:30発表・20:30発効）が20:30に解除しました — '
                'ソウル・仁川・京畿道に大雪注意報は残っていません。第12-320号（19:20）は江原道（洪川山間・麟蹄山間）、第12-322号（20:00）は江原道（鉄原・華川・楊口平地）、第12-324号（21:00）は'
                '全北（淳昌）に発表しました（対象地域外）。KMA '
                '特報第12-302号（10:00）が京畿道（漣川・抱川・加平・坡州北東部・北西部）の寒波警報と、ソウル（ソウル東南部を除く）、仁川（江華・仁川永宗・仁川北部）、京畿道の寒波注意報を解除しました — '
                '首都圏に寒波特報は残っていません。KMA 予備特報第12-64号（18:00発表）は大雪予備特報を出しています：今夜（18:00〜24:00）は京畿道（東豆川・漣川・抱川・加平・楊州・坡州北東部・北西部）— '
                '第12-63号（10:00）で遅い午後とされていた東豆川・楊州・坡州北東部・北西部は今夜に延長されました。江原道（鉄原・華川）は20:00の大雪注意報（第12-322号）に格上げされ、予備特報から外れました。'
                '午後には、13:00 仁川（仁川永宗）・京畿道（安山）（第12-305号）、14:30 仁川（江華）（第12-308号）、15:00 京畿道（金浦・華城）（第12-309号）、15:30 '
                '仁川（仁川南部・仁川北部）（第12-310号）、16:20 京畿道（富川・高陽・坡州南部）（第12-313号）、17:00 ソウル（ソウル南西部）・京畿道（光明・始興）（第12-314号）、17:10 '
                '京畿道（水原）（第12-315号）、17:40 '
                'ソウル（ソウル南東部・北東部・北西部）（第12-316号）に大雪注意報が発表され、ソウルは全域が大雪注意報になりました。それらは仁川（甕津）と西海5島が17:50（第12-317号）、京畿道（安山・始興・華城'
                '）と仁川（仁川南部）が18:30（第12-318号）、残りすべてが19:30（第12-321号）に解除されました。今日フライトがある方は、出発前に航空会社と仁川国際空港の公式発表を確認してください — '
                '仁川永宗の大雪注意報は19:30に解除されました。今朝06:00のソウルは−12.6℃。確認済み109か所は通常の日曜営業のままです。',
              ],
              [
               '今週の予定',
               '月曜12/28：ユクフェジャメジプ・徳寿宮・リウムが休み、通仁の弁当カフェも休み（市場は営業）。火曜12/29：景福宮、宗廟、チャガルチ市場（第五火曜）が休み。水曜12/30：チャメグクスが休み、国立中央博物'
                '館と国立現代美術館ソウルは水曜夜間開館で21:00まで、宗廟は文化の日で一般観覧。木曜12/31：この日を公表している場所に休みはなく、広安里のカウントダウン23:50（3,000機とレーザー）、普信閣の除夜'
                'の鐘23:15〜00:25（鍾路・清渓川路・郵政局路は18:00〜翌07:00通行止め、鍾閣駅は23:00から無停車、終電は02:00まで — '
                '詳細は上の除夜の鐘ブロック）、Nソウルタワーのケーブルカーは24:00まで、宗廟は時間制観覧日。1月1日（金）：元日でDDP・晋州家・国立中央博物館・リウム・国立現代美術館ソウルの5か所が休館。ザ・ヒュンダイ'
                '・ソウルは百貨店の休店、ヒンニョル文化村の案内センターは休み（村の路地は開放）、Nソウルタワー展望台は3月31日まで休館が始まります（ケーブルカーは06:00から運行）。1月1日に営業：景福宮09:00〜17'
                ':00、徳寿宮09:00〜21:00、宗廟09:00〜17:30、コーヒー漢薬房11:00〜20:00、テソンカルビ11:00〜21:00、通仁市場11:00〜16:00、オニオン安国09:00〜22:00、'
                'カフェ・デルムンド06:00〜24:00、ソウルスカイ10:30〜23:00、コエックス・アクアリウム10:00〜20:00。',
              ],
              [
               '通仁市場と第三日曜',
               '市場全体は毎月第三日曜に休みます（12月20日、続いて1月17日・2月21日）。銅銭の弁当カフェも毎週月曜に休み。それ以外の日は平日11:00〜15:00・週末11:00〜16:00に銅銭が買え、本日は第四日'
                '曜なので市場は11:00〜16:00で開いています。明日月曜28日は弁当カフェが休みで市場は営業。顧客センターは2027年1月30日まで改修中です。',
              ],
              [
               '本日のソウル',
               '日曜の時間：国立中央博物館09:30〜17:30（最終入場17:00）、国立現代美術館ソウル10:00〜18:00、宗廟は一般観覧09:00〜17:30（最終入場16:30）、景福宮09:00〜17:00（最'
                '終入場16:00）、徳寿宮09:00〜21:00（最終入場20:00）、Nソウルタワー10:00〜23:00、ソウルスカイ10:30〜22:00、コエックス・アクアリウム10:00〜20:00（最終入場19:'
                '00）、DDP '
                '10:00〜20:00、コーヒー漢薬房11:00〜20:00。ソウル広場のスケートリンク10:00〜00:30（₩1,000）。光化門ライト18:00〜23:00・光化門マーケットは本日17:30〜22:00'
                '（日〜木）、清渓川のソウル灯籠祭は18:00〜23:00。DDPのメディアファサードは昨日の延長が終わり通常時間に戻りました。日の入り17:20。01:00までの最終バス延長は12月31日まで87路線で運行（'
                '日曜・祝日は除くため今夜はありません）。',
              ],
              [
               '本日の釜山・済州',
               '広安里海水浴場のドローンライトショーは今夜は飛びません（定期は土曜19:00・21:00）、次の回は12月31日23:50のカウントダウンです。太宗台の無料シャトルは本日運行（水〜日09:30〜17:30、乗'
                '車券09:10〜。ダヌビ列車は安全点検のため運休中）、チャガルチ市場は営業（次の休みは12月29日火曜）。済州のチャメグクスは本日09:00〜18:00で営業、万丈窟は09:00〜17:00（最初の水曜休館は'
                '次の2027年1月6日）。済州の大雪注意報は3地域（山地・済州市中山間・西帰浦市中山間）に残り、16:00に西帰浦市南部・東部（気象庁第12-312号）、14:00に済州市北部・西部・西帰浦市西部の注意報が解'
                '除されました（第12-306号）。12:00に山地の大雪警報が注意報に下がり、強風注意報は済州道の全陸域で解除されました（第12-303号）。済州国際空港21:00：雨、5.4℃、北北西の風12ノット、視程1'
                '0km以上、雲底3,000フィート。ウインドシア警報も強風警報も28日00:00までで、本日の運航計画は505便です（詳細は上の済州ブロック）。',
              ],
              [
               '確認するなら',
               'スポットに載せた通仁市場の告知、祝日一覧の背景の宮殿ルール、日付フィルターが読む休館日台帳 — すべて下の「自分で確認」にリンクしています。',
              ],
             ],
             'wx_h': '本日のソウル：雪、−1/−12℃、降水確率48%',
             'wx_b': '一日を通して雪、明け方−12℃・午後最高−1℃、降水確率48%で風は弱い。月曜は朝のうち雪で0/−5℃（40%）、火曜は晴れて1/−7℃。日の出07:45、日の入り17:20。',
             'act': [
              [
               'ソウル・仁川・京畿の天気',
               '首都圏の寒波は終わりました：10:00に寒波警報・注意報が解除されました。ソウル全域、仁川（江華・仁川永宗＝仁川国際空港一帯・仁川北部）、京畿道（光明・富川・金浦・高陽・水原・坡州南部）に出ていた大雪注意報は'
                '19:30に解除されました（気象庁第12-321号）。京畿道（安山・始興・華城）と仁川（仁川南部）は18:30（第12-318号）、仁川（甕津）と西海5島は17:50（第12-317号）に解除。19:10から'
                '京畿道（楊平東部・楊平西部）に大雪注意報が発効していましたが、20:30に解除されました（第12-323号）— '
                'ソウル・仁川・京畿道に発効中の大雪注意報はありません。江原道（洪川山間・麟蹄山間）は19:20（第12-320号）、江原道（鉄原・華川・楊口平地）は20:00（第12-322号）、全北（淳昌）は21:00（第'
                '12-324号）に追加されました（対象地域外）。今夜（18:00〜24:00）は京畿道（東豆川・漣川・抱川・加平・楊州・坡州北東部・北西部）に大雪予備特報（第12-64号、18:00発表）が出ています（予備特'
                '報なので、正式な注意報が続くか確認を。鉄原・華川は20:00の注意報に格上げ）。ソウルは今日一日氷点下なので、暖かくして、午後から積もった雪が夜間に凍るので今夜と明日朝の路面に注意してください。',
              ],
              [
               '本日ソウル',
               '雪の日曜で、街は開いています：景福宮（09:00〜17:00）、国立中央博物館は17:30まで、国立現代美術館ソウルは18:00まで、徳寿宮は21:00まで、宗廟は一般観覧09:00〜17:30、スケートリン'
                'クは10:00〜00:30。日曜定休の6か所が休み、通仁市場は11:00〜16:00で営業。ライト18:00〜23:00、光化門マーケット17:30〜22:00。5号線で光化門へ — '
                '厚めのコートと防水の靴を、明け方は−12℃です。',
              ],
              [
               '明日、月曜',
               'ユクフェジャメジプ・徳寿宮・リウムが定休で休み、通仁の弁当カフェは休みで市場は営業。雪、0/−5℃。',
              ],
              [
               '済州・釜山',
               '広安里のドローンショーは今夜は飛びません、次の回は12月31日23:50のカウントダウン。太宗台の無料シャトルは本日09:30〜17:30運行。チャメグクスは本日09:00〜18:00で営業（次の水曜休みは1'
                '2月30日）。万丈窟は本日09:00〜17:00開放（次の最初の水曜休館は2027年1月6日）。済州：16:00に西帰浦市南部・東部（気象庁第12-312号）、14:00に済州市北部・西部と西帰浦市西部の大雪'
                '注意報が解除（第12-306号）。大雪注意報は山地・済州市中山間・西帰浦市中山間に残ります。空港は21:00時点で雨・5.4℃・視程10km以上、ウインドシア警報と強風警報は28日00:00までで、本日の運航'
                '計画は505便。',
              ],
             ],
             'faq': [
              [
               'チャメグクスは今日開いていますか？',
               'はい。毎週水曜休みなので、本日12月27日（日）は営業しています。09:00〜18:00、14:30〜16:10が休憩、ラストオーダー17:50で、次の水曜休みは12月30日。列が最も短いのは昼どきを外した時'
                '間です。',
              ],
              [
               '聖水の醸造所は今日開いていますか？',
               'はい。ソウルブルワリー聖水は毎日12:00〜24:00、定休日はなく、臨時休業の告知もありません。',
              ],
              [
               'アシアナの変更で今日気をつけることは？',
               '今日はもう変わりません：OZからKEへの切り替えは12月18日14:00に完了し、特典航空券・アップグレード・Cash & '
                'Miles・電子優待券は通常どおり発行できます。OZ便名は大韓航空のKEになりました。発券済みの航空券は有効です。',
              ],
              [
               '今日休みの場所はありますか？',
               '本日12月27日（日）は6か所が休みです：乙支路サンスカプサンと路地サムギョプサル（#1）、南大門市場（#10）、両大腸（#39）、テソンカルビ（#49）、晋州家（#53）、キム・ヒソン済州モムグク（#102'
                '）— '
                'いずれも毎週日曜が定休です。万善ホフ（#38）は本日12:00〜05:00で営業しています（日曜休みは江南の同名店の情報でした）。確認済み109か所の残る103か所は営業し、通仁市場は11:00〜16:00で'
                '開いています（第四日曜）。日曜の時間：国立中央博物館09:30〜17:30（最終入場17:00）、国立現代美術館ソウル10:00〜18:00、宗廟は一般観覧09:00〜17:30（最終入場16:30）、景福宮'
                '09:00〜17:00（最終入場16:00）、徳寿宮09:00〜21:00。一覧は無料で登録も要りません。',
              ],
             ],
             'city': [
              [
               '服装',
               '最高−1℃、明け方−12℃、雪（48%）：暖かい冬のコート、手袋、マフラー、防水の靴を。ソウルは一日中氷点下なので、道が凍っていることがあります。',
              ],
             ],
             'src': [
              [
               'ソウルブルワリー',
               [
                '26 Dec',
                'ソウルブルワリー',
                'https://www.seoulbrewery.com/',
                '12月の告知 — 1〜3日と17日の臨時休業、それ以外は12:00〜24:00で定休日なし。26日の確認で12:00〜24:00',
               ],
              ],
              [
               'Apple Weather',
               [
                '{src_short}, {time}',
                'Apple Weather',
                'https://developer.apple.com/weatherkit/data-source-attribution/',
                '本日のソウル予報：雪、最高−1℃・最低−12℃、降水確率48%',
               ],
              ],
             ],
            },
            'tw': {
             'for': '2026-12-27',
             'calm': False,
             'title': '週日 12/27：固定公休 6 處・通仁市場營業',
             'desc': '已核對的 109 處今天（12 月 27 日週日）有 6 處固定公休，其餘 103 處開放（萬善 Hof #38 今天營業）。通仁市場第四個週日 11:00–16:00 營業。首爾雪，−1/−12°C。',
             'h1': '{cjk_day}首爾：週日固定公休 6 處，通仁市場照常營業',
             'sub': '{cjk_date} {time}（韓國時間）核對。首爾、仁川、京畿於 10:00 '
              '解除寒流警報與注意報。午後曾覆蓋首爾全境、仁川（江華、仁川永宗＝仁川國際機場一帶、仁川北部）與京畿道（光明、富川、金浦、高陽、水原、坡州南部）的大雪注意報已於 19:30 解除（KMA 第 12-321 '
              '號）— 京畿道（安山、始興、華城）與仁川（仁川南部）先於 18:30（第 12-318 號）、仁川（甕津）與西海五島於 17:50（第 12-317 號）解除。午後的發布依序為 13:00 '
              '仁川（仁川永宗）、京畿道（安山）（第 12-305 號）、14:30 仁川（江華）（第 12-308 號）、15:00 京畿道（金浦、華城）（第 12-309 號）、15:30 仁川（仁川南部、仁川北部）（第 '
              '12-310 號）、16:20 京畿道（富川、高陽、坡州南部）（第 12-313 號）、17:00 首爾（首爾西南部）、京畿道（光明、始興）（第 12-314 號）、17:10 京畿道（水原）（第 '
              '12-315 號）、17:40 首爾（首爾東南部、東北部、西北部）（第 12-316 號）。19:10 起京畿道（楊平東部、楊平西部）發布大雪注意報（KMA 第 12-319 號），已於 20:30 解除（第 '
              '12-323 號）— 首爾、仁川、京畿道目前沒有生效中的大雪注意報（首都圈 0 處）；江原道（洪川山區、麟蹄山區）於 19:20 追加（第 12-320 號）、江原道（鐵原、華川、楊口平地）於 20:00（第 '
              '12-322 號）、全北（淳昌）於 21:00（第 12-324 號）（不在追蹤範圍）。大雪預備特報（第 12-64 號，18:00 發布）涵蓋今晚 18:00〜24:00 '
              '的京畿道（東豆川、漣川、抱川、加平、楊州、坡州東北部・西北部），東豆川、楊州、坡州東北部・西北部原本排在午後晚些，已延長至今晚（鐵原、華川已於 20:00 升為大雪注意報）。濟州於 16:00 '
              '解除西歸浦市南部・東部（KMA 第 12-312 號）、14:00 解除濟州市北部・西部與西歸浦市西部的大雪注意報（第 12-306 號）；大雪注意報剩濟州道山地、濟州市中山間、西歸浦市中山間 3 '
              '區（12:00 山地大雪警報降為注意報、全島強風注意報解除，第 12-303 號）。已核對的 109 處今天（12 月 27 日週日）公休的是每週日固定休的 6 處 — '
              '乙支路山水甲山・巷弄五花肉（#1）、南大門市場（#10）、梁大醬（#39）、大成排骨（#49）、晉州家（#53）、金喜善濟州海藻湯（#102）— 其餘 103 處都開放。萬善 Hof（#38）今天 '
              '12:00–05:00 營業（先前列的週日公休是江南同名分店的資訊，不是乙支路本店）。通仁市場今天是第四個週日，11:00–16:00 營業（整個市場只在第三個週日休息，下次 1 月 17 '
              '日）。週日時間：國立中央博物館 09:30–17:30（最後入場 17:00）、國立現代美術館首爾 10:00–18:00（Kakao 第一筆是別的地方，其週日公休與 10:30–18:30 '
              '不採用）、宗廟一般參觀 09:00–17:30（最後入場 16:30）、景福宮 09:00–17:00（最後入場 16:00）、德壽宮 09:00–21:00（最後入場 20:00）、咖啡韓藥房 '
              '11:00–20:00、N 首爾塔 10:00–23:00、首爾天空 10:30–22:00、COEX 水族館 10:00–20:00（最後入場 19:00）、DDP '
              '10:00–20:00。纛島漢江公園的漢江聖誕市集今天最後一天（14:00–21:00）。DDP 光雕昨天延長結束，回到正常時間。本週：週一 12 月 28 日肉膾姊妹店、德壽宮、Leeum '
              '休息，通仁的便當咖啡館也休息；週二 12 月 29 日景福宮、宗廟、札嘎其市場休息；週三 12 月 30 日姊妹麵條休息，國立中央博物館與國立現代美術館首爾夜間開放到 21:00；週四 12 月 31 '
              '日公告這天的地點都沒有公休；週五 1 月 1 日元旦 DDP、晉州家、國立中央博物館、Leeum、國立現代美術館首爾 5 處休息，The Hyundai Seoul 百貨休店。首爾雪，日出前 −12°C、最高 '
              '−1°C，降水機率 48%。日出 07:45、日落 17:20。',
             'badge': '今日 — 固定公休 6 處・通仁市場營業',
             'status_b': '首爾、仁川、京畿的寒流警報與注意報於 10:00 解除。曾覆蓋首爾全境（首爾西南部 17:00，KMA 第 12-314 號；東南部、東北部、西北部 17:40，第 12-316 '
              '號）、仁川（江華、仁川永宗＝仁川國際機場一帶、仁川北部）與京畿道（光明、富川、金浦、高陽、水原、坡州南部）的大雪注意報已於 19:30 解除（KMA 第 12-321 '
              '號）；京畿道（安山、始興、華城）與仁川（仁川南部）先於 18:30 解除（第 12-318 號），仁川（甕津）與西海五島於 17:50 解除（第 12-317 號）。19:10 '
              '起京畿道（楊平東部、楊平西部）發效大雪注意報（KMA 第 12-319 號），已於 20:30 解除（第 12-323 號）— 首爾、仁川、京畿道目前沒有生效中的大雪注意報。大雪預備特報（第 12-64 '
              '號，18:00 發布）涵蓋今晚 18:00〜24:00 的京畿道（東豆川、漣川、抱川、加平、楊州、坡州東北部・西北部），東豆川、楊州、坡州東北部・西北部原本排在午後晚些，已延長至今晚（鐵原、華川已於 '
              '20:00 升為大雪注意報）。濟州於 16:00 解除西歸浦市南部・東部（KMA 第 12-312 號）、14:00 解除濟州市北部・西部與西歸浦市西部的大雪注意報（第 12-306 '
              '號）；大雪注意報剩濟州道山地、濟州市中山間、西歸浦市中山間 3 區（12:00 山地大雪警報降為注意報、全島強風注意報解除，第 12-303 號）。已核對的 109 處今天（12 月 27 日週日）有 6 '
              '處固定公休 — 乙支路山水甲山・巷弄五花肉、南大門市場、梁大醬、大成排骨、晉州家、金喜善濟州海藻湯，都是每週日休息 — 其餘 103 處開放。萬善 Hof（#38）今天 12:00–05:00 '
              '照常營業（週日公休是江南同名分店的資訊）。通仁市場 11:00–16:00 營業（第四個週日）。週日時間：國立中央博物館 09:30–17:30（最後入場 17:00）、國立現代美術館首爾 '
              '10:00–18:00、宗廟一般參觀 09:00–17:30（最後入場 16:30）、景福宮 09:00–17:00（最後入場 16:00）、德壽宮 09:00–21:00（最後入場 20:00）、咖啡韓藥房 '
              '11:00–20:00、N 首爾塔 10:00–23:00、首爾天空 10:30–22:00、COEX 水族館 10:00–20:00（最後入場 19:00）、DDP '
              '10:00–20:00。纛島漢江公園的漢江聖誕市集今天最後一天（14:00–21:00）。冬季行程都照計畫：光化門燈光每晚 18:00–23:00、光化門市集今天 17:30–22:00（週日至週四），DDP '
              '首爾之光 18:00–23:00 到 1 月 3 日，清溪川首爾燈節 18:00–23:00 到 1 月 31 日。末班公車 01:00 延長不包含週日與國定假日，所以今晚沒有。',
             'status_rows': [
              [
               '今天 12/27（日）',
               '固定公休 6 處休息（#1・10・39・49・53・102）；萬善 Hof（#38）12:00–05:00 營業；通仁市場 11:00–16:00 營業（第四個週日）；國立中央博物館 '
                '09:30–17:30、國立現代美術館首爾 10:00–18:00；漢江聖誕市集最後一天 14:00–21:00；寒流警報・注意報 10:00 '
                '解除、首爾全境・仁川（江華、仁川永宗、仁川北部）・京畿（光明、富川、金浦、高陽、水原、坡州南部）的大雪注意報 19:30 解除（京畿安山、始興、華城與仁川南部 18:30 解除、仁川甕津 17:50 '
                '解除）；京畿（楊平東部・西部）19:10 大雪注意報→20:30 解除（第 12-323 號，首都圈大雪注意報 0 處）；大雪預備特報 今晚 '
                '18:00〜24:00（東豆川・漣川・抱川・加平・楊州・坡州東北部・西北部；鐵原・華川 20:00 升為注意報）；濟州大雪警報→注意報 12:00・強風全面解除、16:00 '
                '西歸浦市南部・東部注意報解除（14:00 濟州市北部・西部・西歸浦市西部解除、剩 3 區）',
              ],
              [
               '明天 12/28（一）',
               '肉膾姊妹店、德壽宮、Leeum 休息；通仁便當咖啡館休息（市場營業）；雪 0/−5°C',
              ],
              [
               '首爾天氣',
               '雪，日出前 −12°C・最高 −1°C，降水機率 48%；日出 07:45、日落 17:20',
              ],
              [
               '12/29（二）至 31（四）',
               '週二：景福宮、宗廟、札嘎其市場（第五個週二）。週三：姊妹麵條；國立中央博物館與國立現代美術館首爾夜間開放至 21:00。週四：沒有公休；廣安里倒數 23:50、普信閣跨年鐘 '
                '23:15–00:25（鍾路・清溪川路・郵政局路 18:00–07:00 封閉、鍾閣站 23:00 起不停靠、末班車至 02:00 — 完整交通對策見上方跨年鐘區塊）',
              ],
             ],
             'go_h': '今天的營業時間，以及本週預定',
             'go_lead': '12 月 27 日（週日）：固定公休 6 處（乙支路山水甲山・巷弄五花肉、南大門市場、梁大醬、大成排骨、晉州家、金喜善濟州海藻湯）休息，萬善 Hof 照常營業，通仁市場 11:00–16:00 營業。',
             'go': [
              [
               '今天 12 月 27 日（週日）',
               '固定公休 6 處休息：乙支路山水甲山・巷弄五花肉（#1）、南大門市場（#10）、梁大醬（#39）、大成排骨（#49）、晉州家（#53）、金喜善濟州海藻湯（#102）。萬善 Hof（#38）今天 '
                '12:00–05:00 營業 — 先前列的週日公休是江南同名分店的資訊，乙支路本店沒有固定公休；其餘 103 處開放。通仁市場 11:00–16:00 營業 — '
                '今天是第四個週日所以營業（整個市場只在第三個週日休息，下次 1 月 17 日）。週日時間：國立中央博物館 09:30–17:30（最後入場 17:00）、國立現代美術館首爾 10:00–18:00（館方時間 '
                '— Kakao 第一筆是別的地方，其週日公休與 10:30–18:30 不採用）、宗廟一般參觀 09:00–17:30（最後入場 16:30）、景福宮 09:00–17:00（最後入場 16:00）、德壽宮 '
                '09:00–21:00（最後入場 20:00）、咖啡韓藥房 11:00–20:00、N 首爾塔 10:00–23:00、首爾天空 10:30–22:00、COEX 水族館 10:00–20:00（最後入場 '
                '19:00）、DDP 10:00–20:00。纛島漢江公園的漢江聖誕市集今天 14:00–21:00 最後一天。太宗臺免費接駁車 09:30–17:30 行駛；濟州姊妹麵條 09:00–18:00 '
                '營業（下次週三公休 12 月 30 日）。',
              ],
              [
               '首爾・仁川・京畿：無生效中的大雪注意報 — 楊平（東部・西部）20:30 解除（第 12-323 號），其餘 19:30 解除（第 12-321 號）／大雪預備特報今晚 18:00〜24:00',
               'KMA 第 12-321 號特報（19:30 發布、19:30 生效）於 19:30 '
                '解除首爾全境、仁川（江華、仁川永宗＝仁川國際機場一帶、仁川北部）與京畿道（光明、富川、金浦、高陽、水原、坡州南部）的大雪注意報。KMA 第 12-319 號特報（19:10 發布）於 19:10 '
                '對京畿道（楊平東部、楊平西部）發布大雪注意報，第 12-323 號（20:30 發布、20:30 生效）於 20:30 解除 — 首爾、仁川、京畿道已無大雪注意報；第 12-320 '
                '號（19:20）對江原道（洪川山區、麟蹄山區）、第 12-322 號（20:00）對江原道（鐵原、華川、楊口平地）、第 12-324 號（21:00）對全北（淳昌）發布（不在追蹤範圍）。KMA 第 '
                '12-302 號特報（10:00）解除京畿道（漣川、抱川、加平、坡州東北部・西北部）的寒流警報，以及首爾（首爾東南部除外）、仁川（江華、仁川永宗、仁川北部）、京畿道的寒流注意報 — 首都圈已無寒流特報。KMA '
                '預備特報第 12-64 號（18:00 發布）發布大雪預備特報：今晚（18:00〜24:00）京畿道（東豆川、漣川、抱川、加平、楊州、坡州東北部・西北部）— 第 12-63 '
                '號（10:00）中排在午後晚些的東豆川、楊州、坡州東北部・西北部已延長至今晚；江原道（鐵原、華川）於 20:00 升為大雪注意報（第 12-322 號），已從預備特報移除。午後依序發布：13:00 '
                '仁川（仁川永宗）與京畿道（安山）（第 12-305 號）、14:30 仁川（江華）（第 12-308 號）、15:00 京畿道（金浦、華城）（第 12-309 號）、15:30 仁川（仁川南部、仁川北部）（第 '
                '12-310 號）、16:20 京畿道（富川、高陽、坡州南部）（第 12-313 號）、17:00 首爾（首爾西南部）與京畿道（光明、始興）（第 12-314 號）、17:10 京畿道（水原）（第 '
                '12-315 號）、17:40 首爾（首爾東南部、東北部、西北部）（第 12-316 號），首爾全境都曾生效。之後仁川（甕津）與西海五島 17:50 解除（第 12-317 '
                '號）、京畿道（安山、始興、華城）與仁川（仁川南部）18:30 解除（第 12-318 號）、其餘全部於 19:30 解除（第 12-321 號）。今天要搭機的人請在出發前確認航空公司與仁川國際機場的官方公告 '
                '— 仁川永宗的大雪注意報已於 19:30 解除。今晨 06:00 首爾 −12.6°C。已核對的 109 處照常週日營業。',
              ],
              [
               '本週預定',
               '週一 12/28：肉膾姊妹店、德壽宮、Leeum 休息，通仁便當咖啡館也休息（市場營業）。週二 12/29：景福宮、宗廟、札嘎其市場（第五個週二）休息。週三 '
                '12/30：姊妹麵條休息；國立中央博物館與國立現代美術館首爾維持週三夜間開放至 21:00；宗廟文化日一般參觀。週四 12/31：公告這天的地點都沒有公休 — 廣安里倒數 23:50（3,000 '
                '架與雷射）、普信閣跨年鐘 23:15–00:25（鍾路・清溪川路・郵政局路 18:00–翌日 07:00 封閉、鍾閣站 23:00 起不停靠、末班車延至 02:00 — 完整交通對策見上方跨年鐘區塊）、N '
                '首爾塔纜車開到 24:00；宗廟定時參觀日。週五 1 月 1 日元旦：DDP、晉州家、國立中央博物館、Leeum、國立現代美術館首爾 5 處休息。The Hyundai Seoul '
                '百貨休店，白淺灘文化村服務中心休息（村內巷弄開放），N 首爾塔觀景台開始休館到 3 月 31 日（纜車 06:00 起行駛）。1 月 1 日開放：景福宮 09:00–17:00、德壽宮 '
                '09:00–21:00、宗廟 09:00–17:30、咖啡韓藥房 11:00–20:00、大成排骨 11:00–21:00、通仁市場 11:00–16:00、Onion 安國 09:00–22:00、Cafe '
                'Delmoondo 06:00–24:00、首爾天空 10:30–23:00、COEX 水族館 10:00–20:00。',
              ],
              [
               '通仁市場與第三個週日',
               '市場整個在每月第三個週日休息（12 月 20 日，接著 1 月 17 日、2 月 21 日）；銅錢便當咖啡館也每週一休。其他日子銅錢平日 11:00–15:00、週末 11:00–16:00 '
                '販售；今天第四個週日市場 11:00–16:00 營業。明天週一 28 日便當咖啡館休息，市場營業。顧客中心整修到 2027 年 1 月 30 日。',
              ],
              [
               '今天在首爾',
               '週日時間：國立中央博物館 09:30–17:30（最後入場 17:00）、國立現代美術館首爾 10:00–18:00、宗廟一般參觀 09:00–17:30（最後入場 16:30）、景福宮 '
                '09:00–17:00（最後入場 16:00）、德壽宮 09:00–21:00（最後入場 20:00）、N 首爾塔 10:00–23:00、首爾天空 10:30–22:00、COEX 水族館 '
                '10:00–20:00（最後入場 19:00）、DDP 10:00–20:00、咖啡韓藥房 11:00–20:00。首爾廣場溜冰場 10:00–00:30（₩1,000）。光化門燈光 '
                '18:00–23:00、光化門市集今天 17:30–22:00（週日至週四）；清溪川首爾燈節 18:00–23:00。DDP 光雕昨天延長結束，回到正常時間。日落 17:20。到 01:00 的末班公車延長 '
                '12 月 31 日止在 87 條路線運行，但週日與國定假日除外 — 今晚沒有。',
              ],
              [
               '今天在釜山與濟州',
               '廣安里海水浴場無人機燈光秀今晚不飛（定期是週六 19:00、21:00）；下一場是 12 月 31 日 23:50 的倒數。太宗臺免費接駁車今天行駛（週三至週日 09:30–17:30，票券 09:10 '
                '起；達努比列車因安全檢查停駛中），札嘎其市場營業（下次休息 12 月 29 日週二）。濟州姊妹麵條今天 09:00–18:00 營業；萬丈窟 09:00–17:00 開放（第一個週三休館下次 2027 年 1 '
                '月 6 日）。濟州的大雪注意報剩 3 區（山地、濟州市中山間、西歸浦市中山間），16:00 解除西歸浦市南部・東部（KMA 第 12-312 號）、14:00 解除濟州市北部・西部與西歸浦市西部（第 '
                '12-306 號）。12:00 山地大雪警報降為注意報，強風注意報在濟州道全境陸地解除（第 12-303 號）。濟州國際機場 21:00：雨、5.4°C、北北西風 12 節、能見度 10 公里以上、雲底 '
                '3,000 英尺。風切警報與強風警報都到 28 日 00:00，今天運航計畫 505 班（詳見上方濟州區塊）。',
              ],
              [
               '要確認的話',
               '各景點附帶的通仁市場公告、假日清單背後的宮殿規則、日期篩選讀取的休館日清冊 — 都在下方「自己確認」有連結。',
              ],
             ],
             'wx_h': '今日首爾：雪，−1/−12°C，降水機率 48%',
             'wx_b': '整天有雪，日出前 −12°C、午後最高 −1°C，降水機率 48%，風不大。週一清晨有雪 0/−5°C（40%），週二轉晴 1/−7°C。日出 07:45、日落 17:20。',
             'act': [
              [
               '首爾・仁川・京畿的天氣',
               '首都圈的寒流結束了：10:00 解除寒流警報與注意報。首爾全境、仁川（江華、仁川永宗＝仁川國際機場一帶、仁川北部）與京畿道（光明、富川、金浦、高陽、水原、坡州南部）的大雪注意報已於 19:30 解除（KMA '
                '第 12-321 號）；京畿道（安山、始興、華城）與仁川（仁川南部）18:30 解除（第 12-318 號），仁川（甕津）與西海五島 17:50 解除（第 12-317 號）。19:10 '
                '起京畿道（楊平東部、楊平西部）發效大雪注意報（第 12-319 號），已於 20:30 解除（第 12-323 號）— 首爾、仁川、京畿道目前沒有生效中的大雪注意報。江原道（洪川山區、麟蹄山區）於 '
                '19:20（第 12-320 號）、江原道（鐵原、華川、楊口平地）於 20:00（第 12-322 號）、全北（淳昌）於 21:00（第 12-324 '
                '號）追加（不在追蹤範圍）。今晚（18:00〜24:00）京畿道（東豆川、漣川、抱川、加平、楊州、坡州東北部・西北部）有大雪預備特報（第 12-64 號，18:00 '
                '發布）（這是預備特報，留意後續是否發布正式注意報；鐵原、華川 20:00 升為注意報）。首爾今天整天在冰點以下，午後落下的雪夜間可能結冰，今晚與明早開車請注意路面。',
              ],
              [
               '今天在首爾',
               '下雪的週日，該開的都開著：景福宮（09:00–17:00）、國立中央博物館到 17:30、國立現代美術館首爾到 18:00、德壽宮到 21:00、宗廟一般參觀 09:00–17:30、溜冰場 '
                '10:00–00:30。固定公休 6 處休息，通仁市場 11:00–16:00 營業。燈光 18:00–23:00、光化門市集 17:30–22:00。搭 5 號線到光化門 — 帶厚外套和防水鞋，清晨 '
                '−12°C。',
              ],
              [
               '明天，週一',
               '肉膾姊妹店、德壽宮、Leeum 公休；通仁便當咖啡館休息、市場營業。雪，0/−5°C。',
              ],
              [
               '濟州・釜山',
               '廣安里無人機秀今晚不飛；下一場是 12 月 31 日 23:50 倒數。太宗臺免費接駁車今天 09:30–17:30 行駛。姊妹麵條今天 09:00–18:00 營業（下次週三公休 12 月 30 '
                '日）。萬丈窟今天 09:00–17:00 開放（下一個第一個週三休館 2027 年 1 月 6 日）。濟州：16:00 解除西歸浦市南部・東部（KMA 第 12-312 號）、14:00 '
                '解除濟州市北部・西部與西歸浦市西部的大雪注意報（第 12-306 號）；大雪注意報剩山地、濟州市中山間、西歸浦市中山間 3 區。機場 21:00 雨、5.4°C、能見度 10 公里以上，風切警報與強風警報到 '
                '28 日 00:00，今天運航計畫 505 班。',
              ],
             ],
             'faq': [
              [
               '姊妹麵條今天有開嗎？',
               '有。它每週三公休，所以今天 12 月 27 日（週日）有開，09:00–18:00、14:30–16:10 休息、最後點餐 17:50，下次週三公休是 12 月 30 日。排隊最短的是午餐時段以外的時間。',
              ],
              [
               '聖水釀酒廠今天有開嗎？',
               '有。首爾釀酒廠聖水每天 12:00–24:00，沒有固定公休日，現在也沒有臨時公告。',
              ],
              [
               '韓亞的變動，今天要注意什麼？',
               '今天沒有變動：OZ 改 KE 已在 12 月 18 日 14:00 完成，酬賓機票、升等、Cash & Miles 與電子優惠券照常開立，OZ 班號已是大韓航空 KE。已開立的機票照常有效。',
              ],
              [
               '今天有公休的地方嗎？',
               '今天 12 月 27 日（週日）有 6 處休息：乙支路山水甲山・巷弄五花肉（#1）、南大門市場（#10）、梁大醬（#39）、大成排骨（#49）、晉州家（#53）、金喜善濟州海藻湯（#102）— '
                '都是每週日公休。萬善 Hof（#38）今天 12:00–05:00 營業（週日公休是江南同名分店的資訊）。已核對的 109 處其餘 103 處開放，通仁市場 11:00–16:00 '
                '營業（第四個週日）。週日時間：國立中央博物館 09:30–17:30（最後入場 17:00）、國立現代美術館首爾 10:00–18:00、宗廟一般參觀 09:00–17:30（最後入場 16:30）、景福宮 '
                '09:00–17:00（最後入場 16:00）、德壽宮 09:00–21:00。清單免費、不用註冊。',
              ],
             ],
             'city': [
              [
               '穿著',
               '最高 −1°C、清晨 −12°C，有雪（48%）：帶件暖和的冬季外套、手套、圍巾和防水鞋。首爾整天在冰點以下，路面可能結冰。',
              ],
             ],
             'src': [
              [
               '首爾釀酒廠',
               [
                '26 Dec',
                '首爾釀酒廠',
                'https://www.seoulbrewery.com/',
                '12 月公告 — 12 月 1–3 日與 17 日臨時休業，其他日子 12:00–24:00，沒有固定公休日；26 日確認 12:00–24:00',
               ],
              ],
              [
               'Apple Weather',
               [
                '{src_short}, {time}',
                'Apple Weather',
                'https://developer.apple.com/weatherkit/data-source-attribution/',
                '今日首爾預報：雪，最高 −1°C・最低 −12°C，降水機率 48%',
               ],
              ],
             ],
            },
            'cn': {
             'for': '2026-12-27',
             'calm': False,
             'title': '周日 12/27：固定公休 6 处・通仁市场营业',
             'desc': '已核对的 109 处今天（12 月 27 日周日）有 6 处固定公休，其余 103 处开放（万善 Hof #38 今天营业）。通仁市场第四个周日 11:00–16:00 营业。首尔雪，−1/−12°C。',
             'h1': '{cjk_day}首尔：周日固定公休 6 处，通仁市场照常营业',
             'sub': '{cjk_date} {time}（韩国时间）核对。首尔、仁川、京畿于 10:00 '
              '解除寒流警报与注意报。午后曾覆盖首尔全境、仁川（江华、仁川永宗＝仁川国际机场一带、仁川北部）与京畿道（光明、富川、金浦、高阳、水原、坡州南部）的大雪注意报已于 19:30 解除（KMA 第 12-321 '
              '号）— 京畿道（安山、始兴、华城）与仁川（仁川南部）先于 18:30（第 12-318 号）、仁川（瓮津）与西海五岛于 17:50（第 12-317 号）解除。午后的发布依序为 13:00 '
              '仁川（仁川永宗）、京畿道（安山）（第 12-305 号）、14:30 仁川（江华）（第 12-308 号）、15:00 京畿道（金浦、华城）（第 12-309 号）、15:30 仁川（仁川南部、仁川北部）（第 '
              '12-310 号）、16:20 京畿道（富川、高阳、坡州南部）（第 12-313 号）、17:00 首尔（首尔西南部）、京畿道（光明、始兴）（第 12-314 号）、17:10 京畿道（水原）（第 '
              '12-315 号）、17:40 首尔（首尔东南部、东北部、西北部）（第 12-316 号）。19:10 起京畿道（杨平东部、杨平西部）发布大雪注意报（KMA 第 12-319 号），已于 20:30 解除（第 '
              '12-323 号）— 首尔、仁川、京畿道目前没有生效中的大雪注意报（首都圈 0 处）；江原道（洪川山区、麟蹄山区）于 19:20 追加（第 12-320 号）、江原道（铁原、华川、杨口平地）于 20:00（第 '
              '12-322 号）、全北（淳昌）于 21:00（第 12-324 号）（不在追踪范围）。大雪预备特报（第 12-64 号，18:00 发布）涵盖今晚 18:00〜24:00 '
              '的京畿道（东豆川、涟川、抱川、加平、杨州、坡州东北部・西北部），东豆川、杨州、坡州东北部・西北部原本排在午后晚些，已延长至今晚（铁原、华川已于 20:00 升为大雪注意报）。济州于 16:00 '
              '解除西归浦市南部・东部（KMA 第 12-312 号）、14:00 解除济州市北部・西部与西归浦市西部的大雪注意报（第 12-306 号）；大雪注意报剩济州道山地、济州市中山间、西归浦市中山间 3 '
              '区（12:00 山地大雪警报降为注意报、全岛强风注意报解除，第 12-303 号）。已核对的 109 处今天（12 月 27 日周日）公休的是每周日固定休的 6 处 — '
              '乙支路山水甲山・巷弄五花肉（#1）、南大门市场（#10）、梁大酱（#39）、大成排骨（#49）、晋州家（#53）、金喜善济州海藻汤（#102）— 其余 103 处都开放。万善 Hof（#38）今天 '
              '12:00–05:00 营业（先前列的周日公休是江南同名分店的信息，不是乙支路本店）。通仁市场今天是第四个周日，11:00–16:00 营业（整个市场只在第三个周日休息，下次 1 月 17 '
              '日）。周日时间：国立中央博物馆 09:30–17:30（最后入场 17:00）、国立现代美术馆首尔 10:00–18:00（Kakao 第一笔是别的地方，其周日公休与 10:30–18:30 '
              '不采用）、宗庙一般参观 09:00–17:30（最后入场 16:30）、景福宫 09:00–17:00（最后入场 16:00）、德寿宫 09:00–21:00（最后入场 20:00）、咖啡韩药房 '
              '11:00–20:00、N 首尔塔 10:00–23:00、首尔天空 10:30–22:00、COEX 水族馆 10:00–20:00（最后入场 19:00）、DDP '
              '10:00–20:00。纛岛汉江公园的汉江圣诞市集今天最后一天（14:00–21:00）。DDP 光雕昨天延长结束，回到正常时间。本周：周一 12 月 28 日肉脍姊妹家、德寿宫、Leeum '
              '休息，通仁的便当咖啡馆也休息；周二 12 月 29 日景福宫、宗庙、札嘎其市场休息；周三 12 月 30 日姊妹面条休息，国立中央博物馆与国立现代美术馆首尔夜间开放到 21:00；周四 12 月 31 '
              '日公告这天的地点都没有公休；周五 1 月 1 日元旦 DDP、晋州家、国立中央博物馆、Leeum、国立现代美术馆首尔 5 处休息，The Hyundai Seoul 百货休店。首尔雪，日出前 −12°C、最高 '
              '−1°C，降水概率 48%。日出 07:45、日落 17:20。',
             'badge': '今日 — 固定公休 6 处・通仁市场营业',
             'status_b': '首尔、仁川、京畿的寒流警报与注意报于 10:00 解除。曾覆盖首尔全境（首尔西南部 17:00，KMA 第 12-314 号；东南部、东北部、西北部 17:40，第 12-316 '
              '号）、仁川（江华、仁川永宗＝仁川国际机场一带、仁川北部）与京畿道（光明、富川、金浦、高阳、水原、坡州南部）的大雪注意报已于 19:30 解除（KMA 第 12-321 '
              '号）；京畿道（安山、始兴、华城）与仁川（仁川南部）先于 18:30 解除（第 12-318 号），仁川（瓮津）与西海五岛于 17:50 解除（第 12-317 号）。19:10 '
              '起京畿道（杨平东部、杨平西部）发效大雪注意报（KMA 第 12-319 号），已于 20:30 解除（第 12-323 号）— 首尔、仁川、京畿道目前没有生效中的大雪注意报。大雪预备特报（第 12-64 '
              '号，18:00 发布）涵盖今晚 18:00〜24:00 的京畿道（东豆川、涟川、抱川、加平、杨州、坡州东北部・西北部），东豆川、杨州、坡州东北部・西北部原本排在午后晚些，已延长至今晚（铁原、华川已于 '
              '20:00 升为大雪注意报）。济州于 16:00 解除西归浦市南部・东部（KMA 第 12-312 号）、14:00 解除济州市北部・西部与西归浦市西部的大雪注意报（第 12-306 '
              '号）；大雪注意报剩济州道山地、济州市中山间、西归浦市中山间 3 区（12:00 山地大雪警报降为注意报、全岛强风注意报解除，第 12-303 号）。已核对的 109 处今天（12 月 27 日周日）有 6 '
              '处固定公休 — 乙支路山水甲山・巷弄五花肉、南大门市场、梁大酱、大成排骨、晋州家、金喜善济州海藻汤，都是每周日休息 — 其余 103 处开放。万善 Hof（#38）今天 12:00–05:00 '
              '照常营业（周日公休是江南同名分店的信息）。通仁市场 11:00–16:00 营业（第四个周日）。周日时间：国立中央博物馆 09:30–17:30（最后入场 17:00）、国立现代美术馆首尔 '
              '10:00–18:00、宗庙一般参观 09:00–17:30（最后入场 16:30）、景福宫 09:00–17:00（最后入场 16:00）、德寿宫 09:00–21:00（最后入场 20:00）、咖啡韩药房 '
              '11:00–20:00、N 首尔塔 10:00–23:00、首尔天空 10:30–22:00、COEX 水族馆 10:00–20:00（最后入场 19:00）、DDP '
              '10:00–20:00。纛岛汉江公园的汉江圣诞市集今天最后一天（14:00–21:00）。冬季行程都按计划：光化门灯光每晚 18:00–23:00、光化门市集今天 17:30–22:00（周日至周四），DDP '
              '首尔之光 18:00–23:00 到 1 月 3 日，清溪川首尔灯节 18:00–23:00 到 1 月 31 日。末班公交 01:00 延长不包含周日与法定节假日，所以今晚没有。',
             'status_rows': [
              [
               '今天 12/27（日）',
               '固定公休 6 处休息（#1・10・39・49・53・102）；万善 Hof（#38）12:00–05:00 营业；通仁市场 11:00–16:00 营业（第四个周日）；国立中央博物馆 '
                '09:30–17:30、国立现代美术馆首尔 10:00–18:00；汉江圣诞市集最后一天 14:00–21:00；寒流警报・注意报 10:00 '
                '解除、首尔全境・仁川（江华、仁川永宗、仁川北部）・京畿（光明、富川、金浦、高阳、水原、坡州南部）的大雪注意报 19:30 解除（京畿安山、始兴、华城与仁川南部 18:30 解除、仁川瓮津 17:50 '
                '解除）；京畿（杨平东部・西部）19:10 大雪注意报→20:30 解除（第 12-323 号，首都圈大雪注意报 0 处）；大雪预备特报 今晚 '
                '18:00〜24:00（东豆川・涟川・抱川・加平・杨州・坡州东北部・西北部；铁原・华川 20:00 升为注意报）；济州大雪警报→注意报 12:00・强风全面解除、16:00 '
                '西归浦市南部・东部注意报解除（14:00 济州市北部・西部・西归浦市西部解除、剩 3 区）',
              ],
              [
               '明天 12/28（一）',
               '肉脍姊妹家、德寿宫、Leeum 休息；通仁便当咖啡馆休息（市场营业）；雪 0/−5°C',
              ],
              [
               '首尔天气',
               '雪，日出前 −12°C・最高 −1°C，降水概率 48%；日出 07:45、日落 17:20',
              ],
              [
               '12/29（二）至 31（四）',
               '周二：景福宫、宗庙、札嘎其市场（第五个周二）。周三：姊妹面条；国立中央博物馆与国立现代美术馆首尔夜间开放至 21:00。周四：没有公休；广安里倒数 23:50、普信阁跨年钟 '
                '23:15–00:25（钟路・清溪川路・邮政局路 18:00–07:00 封闭、钟阁站 23:00 起不停靠、末班车至 02:00 — 完整交通对策见上方跨年钟区块）',
              ],
             ],
             'go_h': '今天的营业时间，以及本周安排',
             'go_lead': '12 月 27 日（周日）：固定公休 6 处（乙支路山水甲山・巷弄五花肉、南大门市场、梁大酱、大成排骨、晋州家、金喜善济州海藻汤）休息，万善 Hof 照常营业，通仁市场 11:00–16:00 营业。',
             'go': [
              [
               '今天 12 月 27 日（周日）',
               '固定公休 6 处休息：乙支路山水甲山・巷弄五花肉（#1）、南大门市场（#10）、梁大酱（#39）、大成排骨（#49）、晋州家（#53）、金喜善济州海藻汤（#102）。万善 Hof（#38）今天 '
                '12:00–05:00 营业 — 先前列的周日公休是江南同名分店的信息，乙支路本店没有固定公休；其余 103 处开放。通仁市场 11:00–16:00 营业 — '
                '今天是第四个周日所以营业（整个市场只在第三个周日休息，下次 1 月 17 日）。周日时间：国立中央博物馆 09:30–17:30（最后入场 17:00）、国立现代美术馆首尔 10:00–18:00（馆方时间 '
                '— Kakao 第一笔是别的地方，其周日公休与 10:30–18:30 不采用）、宗庙一般参观 09:00–17:30（最后入场 16:30）、景福宫 09:00–17:00（最后入场 16:00）、德寿宫 '
                '09:00–21:00（最后入场 20:00）、咖啡韩药房 11:00–20:00、N 首尔塔 10:00–23:00、首尔天空 10:30–22:00、COEX 水族馆 10:00–20:00（最后入场 '
                '19:00）、DDP 10:00–20:00。纛岛汉江公园的汉江圣诞市集今天 14:00–21:00 最后一天。太宗台免费接驳车 09:30–17:30 行驶；济州姊妹面条 09:00–18:00 '
                '营业（下次周三公休 12 月 30 日）。',
              ],
              [
               '首尔・仁川・京畿：无生效中的大雪注意报 — 杨平（东部・西部）20:30 解除（第 12-323 号），其余 19:30 解除（第 12-321 号）／大雪预备特报今晚 18:00〜24:00',
               'KMA 第 12-321 号特报（19:30 发布、19:30 生效）于 19:30 '
                '解除首尔全境、仁川（江华、仁川永宗＝仁川国际机场一带、仁川北部）与京畿道（光明、富川、金浦、高阳、水原、坡州南部）的大雪注意报。KMA 第 12-319 号特报（19:10 发布）于 19:10 '
                '对京畿道（杨平东部、杨平西部）发布大雪注意报，第 12-323 号（20:30 发布、20:30 生效）于 20:30 解除 — 首尔、仁川、京畿道已无大雪注意报；第 12-320 '
                '号（19:20）对江原道（洪川山区、麟蹄山区）、第 12-322 号（20:00）对江原道（铁原、华川、杨口平地）、第 12-324 号（21:00）对全北（淳昌）发布（不在追踪范围）。KMA 第 '
                '12-302 号特报（10:00）解除京畿道（涟川、抱川、加平、坡州东北部・西北部）的寒流警报，以及首尔（首尔东南部除外）、仁川（江华、仁川永宗、仁川北部）、京畿道的寒流注意报 — 首都圈已无寒流特报。KMA '
                '预备特报第 12-64 号（18:00 发布）发布大雪预备特报：今晚（18:00〜24:00）京畿道（东豆川、涟川、抱川、加平、杨州、坡州东北部・西北部）— 第 12-63 '
                '号（10:00）中排在午后晚些的东豆川、杨州、坡州东北部・西北部已延长至今晚；江原道（铁原、华川）于 20:00 升为大雪注意报（第 12-322 号），已从预备特报移除。午后依序发布：13:00 '
                '仁川（仁川永宗）与京畿道（安山）（第 12-305 号）、14:30 仁川（江华）（第 12-308 号）、15:00 京畿道（金浦、华城）（第 12-309 号）、15:30 仁川（仁川南部、仁川北部）（第 '
                '12-310 号）、16:20 京畿道（富川、高阳、坡州南部）（第 12-313 号）、17:00 首尔（首尔西南部）与京畿道（光明、始兴）（第 12-314 号）、17:10 京畿道（水原）（第 '
                '12-315 号）、17:40 首尔（首尔东南部、东北部、西北部）（第 12-316 号），首尔全境都曾生效。之后仁川（瓮津）与西海五岛 17:50 解除（第 12-317 '
                '号）、京畿道（安山、始兴、华城）与仁川（仁川南部）18:30 解除（第 12-318 号）、其余全部于 19:30 解除（第 12-321 号）。今天要搭机的人请在出发前确认航空公司与仁川国际机场的官方公告 '
                '— 仁川永宗的大雪注意报已于 19:30 解除。今晨 06:00 首尔 −12.6°C。已核对的 109 处照常周日营业。',
              ],
              [
               '本周安排',
               '周一 12/28：肉脍姊妹家、德寿宫、Leeum 休息，通仁便当咖啡馆也休息（市场营业）。周二 12/29：景福宫、宗庙、札嘎其市场（第五个周二）休息。周三 '
                '12/30：姊妹面条休息；国立中央博物馆与国立现代美术馆首尔维持周三夜间开放至 21:00；宗庙文化日一般参观。周四 12/31：公告这天的地点都没有公休 — 广安里倒数 23:50（3,000 '
                '架与激光）、普信阁跨年钟 23:15–00:25（钟路・清溪川路・邮政局路 18:00–次日 07:00 封闭、钟阁站 23:00 起不停靠、末班车延至 02:00 — 完整交通对策见上方跨年钟区块）、N '
                '首尔塔缆车开到 24:00；宗庙定时参观日。周五 1 月 1 日元旦：DDP、晋州家、国立中央博物馆、Leeum、国立现代美术馆首尔 5 处休息。The Hyundai Seoul '
                '百货休店，白浅滩文化村服务中心休息（村内巷弄开放），N 首尔塔观景台开始休馆到 3 月 31 日（缆车 06:00 起行驶）。1 月 1 日开放：景福宫 09:00–17:00、德寿宫 '
                '09:00–21:00、宗庙 09:00–17:30、咖啡韩药房 11:00–20:00、大成排骨 11:00–21:00、通仁市场 11:00–16:00、Onion 安国 09:00–22:00、Cafe '
                'Delmoondo 06:00–24:00、首尔天空 10:30–23:00、COEX 水族馆 10:00–20:00。',
              ],
              [
               '通仁市场与第三个周日',
               '市场整个在每月第三个周日休息（12 月 20 日，接着 1 月 17 日、2 月 21 日）；铜钱便当咖啡馆也每周一休。其他日子铜钱平日 11:00–15:00、周末 11:00–16:00 '
                '售卖；今天第四个周日市场 11:00–16:00 营业。明天周一 28 日便当咖啡馆休息，市场营业。顾客中心整修到 2027 年 1 月 30 日。',
              ],
              [
               '今天在首尔',
               '周日时间：国立中央博物馆 09:30–17:30（最后入场 17:00）、国立现代美术馆首尔 10:00–18:00、宗庙一般参观 09:00–17:30（最后入场 16:30）、景福宫 '
                '09:00–17:00（最后入场 16:00）、德寿宫 09:00–21:00（最后入场 20:00）、N 首尔塔 10:00–23:00、首尔天空 10:30–22:00、COEX 水族馆 '
                '10:00–20:00（最后入场 19:00）、DDP 10:00–20:00、咖啡韩药房 11:00–20:00。首尔广场滑冰场 10:00–00:30（₩1,000）。光化门灯光 '
                '18:00–23:00、光化门市集今天 17:30–22:00（周日至周四）；清溪川首尔灯节 18:00–23:00。DDP 光雕昨天延长结束，回到正常时间。日落 17:20。到 01:00 的末班公交延长 '
                '12 月 31 日止在 87 条线路运行，但周日与法定节假日除外 — 今晚没有。',
              ],
              [
               '今天在釜山与济州',
               '广安里海水浴场无人机灯光秀今晚不飞（定期是周六 19:00、21:00）；下一场是 12 月 31 日 23:50 的倒数。太宗台免费接驳车今天行驶（周三至周日 09:30–17:30，票券 09:10 '
                '起；达努比列车因安全检查停驶中），札嘎其市场营业（下次休息 12 月 29 日周二）。济州姊妹面条今天 09:00–18:00 营业；万丈窟 09:00–17:00 开放（第一个周三休馆下次 2027 年 1 '
                '月 6 日）。济州的大雪注意报剩 3 区（山地、济州市中山间、西归浦市中山间），16:00 解除西归浦市南部・东部（KMA 第 12-312 号）、14:00 解除济州市北部・西部与西归浦市西部（第 '
                '12-306 号）。12:00 山地大雪警报降为注意报，强风注意报在济州道全境陆地解除（第 12-303 号）。济州国际机场 21:00：雨、5.4°C、北北西风 12 节、能见度 10 公里以上、云底 '
                '3,000 英尺。风切警报与强风警报都到 28 日 00:00，今天运航计划 505 班（详见上方济州区段）。',
              ],
              [
               '要确认的话',
               '各景点附带的通仁市场公告、节假日清单背后的宫殿规则、日期筛选读取的休馆日清册 — 都在下方「自己确认」有链接。',
              ],
             ],
             'wx_h': '今日首尔：雪，−1/−12°C，降水概率 48%',
             'wx_b': '整天有雪，日出前 −12°C、午后最高 −1°C，降水概率 48%，风不大。周一清晨有雪 0/−5°C（40%），周二转晴 1/−7°C。日出 07:45、日落 17:20。',
             'act': [
              [
               '首尔・仁川・京畿的天气',
               '首都圈的寒流结束了：10:00 解除寒流警报与注意报。首尔全境、仁川（江华、仁川永宗＝仁川国际机场一带、仁川北部）与京畿道（光明、富川、金浦、高阳、水原、坡州南部）的大雪注意报已于 19:30 解除（KMA '
                '第 12-321 号）；京畿道（安山、始兴、华城）与仁川（仁川南部）18:30 解除（第 12-318 号），仁川（瓮津）与西海五岛 17:50 解除（第 12-317 号）。19:10 '
                '起京畿道（杨平东部、杨平西部）发效大雪注意报（第 12-319 号），已于 20:30 解除（第 12-323 号）— 首尔、仁川、京畿道目前没有生效中的大雪注意报。江原道（洪川山区、麟蹄山区）于 '
                '19:20（第 12-320 号）、江原道（铁原、华川、杨口平地）于 20:00（第 12-322 号）、全北（淳昌）于 21:00（第 12-324 '
                '号）追加（不在追踪范围）。今晚（18:00〜24:00）京畿道（东豆川、涟川、抱川、加平、杨州、坡州东北部・西北部）有大雪预备特报（第 12-64 号，18:00 '
                '发布）（这是预备特报，留意后续是否发布正式注意报；铁原、华川 20:00 升为注意报）。首尔今天整天在冰点以下，午后落下的雪夜间可能结冰，今晚与明早开车请注意路面。',
              ],
              [
               '今天在首尔',
               '下雪的周日，该开的都开着：景福宫（09:00–17:00）、国立中央博物馆到 17:30、国立现代美术馆首尔到 18:00、德寿宫到 21:00、宗庙一般参观 09:00–17:30、滑冰场 '
                '10:00–00:30。固定公休 6 处休息，通仁市场 11:00–16:00 营业。灯光 18:00–23:00、光化门市集 17:30–22:00。搭 5 号线到光化门 — 带厚外套和防水鞋，清晨 '
                '−12°C。',
              ],
              [
               '明天，周一',
               '肉脍姊妹家、德寿宫、Leeum 公休；通仁便当咖啡馆休息、市场营业。雪，0/−5°C。',
              ],
              [
               '济州・釜山',
               '广安里无人机秀今晚不飞；下一场是 12 月 31 日 23:50 倒数。太宗台免费接驳车今天 09:30–17:30 行驶。姊妹面条今天 09:00–18:00 营业（下次周三公休 12 月 30 '
                '日）。万丈窟今天 09:00–17:00 开放（下一个第一个周三休馆 2027 年 1 月 6 日）。济州：16:00 解除西归浦市南部・东部（KMA 第 12-312 号）、14:00 '
                '解除济州市北部・西部与西归浦市西部的大雪注意报（第 12-306 号）；大雪注意报剩山地、济州市中山间、西归浦市中山间 3 区。机场 21:00 雨、5.4°C、能见度 10 公里以上，风切警报与强风警报到 '
                '28 日 00:00，今天运航计划 505 班。',
              ],
             ],
             'faq': [
              [
               '姊妹面条今天有开吗？',
               '有。它每周三公休，所以今天 12 月 27 日（周日）有开，09:00–18:00、14:30–16:10 休息、最后点餐 17:50，下次周三公休是 12 月 30 日。排队最短的是午餐时段以外的时间。',
              ],
              [
               '圣水酿酒厂今天有开吗？',
               '有。首尔酿酒厂圣水每天 12:00–24:00，没有固定公休日，现在也没有临时公告。',
              ],
              [
               '韩亚的变动，今天要注意什么？',
               '今天没有变动：OZ 改 KE 已在 12 月 18 日 14:00 完成，奖励机票、升舱、Cash & Miles 与电子优惠券照常开具，OZ 班号已是大韩航空 KE。已开立的机票照常有效。',
              ],
              [
               '今天有公休的地方吗？',
               '今天 12 月 27 日（周日）有 6 处休息：乙支路山水甲山・巷弄五花肉（#1）、南大门市场（#10）、梁大酱（#39）、大成排骨（#49）、晋州家（#53）、金喜善济州海藻汤（#102）— '
                '都是每周日公休。万善 Hof（#38）今天 12:00–05:00 营业（周日公休是江南同名分店的信息）。已核对的 109 处其余 103 处开放，通仁市场 11:00–16:00 '
                '营业（第四个周日）。周日时间：国立中央博物馆 09:30–17:30（最后入场 17:00）、国立现代美术馆首尔 10:00–18:00、宗庙一般参观 09:00–17:30（最后入场 16:30）、景福宫 '
                '09:00–17:00（最后入场 16:00）、德寿宫 09:00–21:00。清单免费、不用注册。',
              ],
             ],
             'city': [
              [
               '穿着',
               '最高 −1°C、清晨 −12°C，有雪（48%）：带件暖和的冬季外套、手套、围巾和防水鞋。首尔整天在冰点以下，路面可能结冰。',
              ],
             ],
             'src': [
              [
               '首尔酿酒厂',
               [
                '26 Dec',
                '首尔酿酒厂',
                'https://www.seoulbrewery.com/',
                '12 月公告 — 12 月 1–3 日与 17 日临时休业，其他日子 12:00–24:00，没有固定公休日；26 日确认 12:00–24:00',
               ],
              ],
              [
               'Apple Weather',
               [
                '{src_short}, {time}',
                'Apple Weather',
                'https://developer.apple.com/weatherkit/data-source-attribution/',
                '今日首尔预报：雪，最高 −1°C・最低 −12°C，降水概率 48%',
               ],
              ],
             ],
            },
            'es': {
             'for': '2026-12-27',
             'calm': False,
             'title': 'Domingo 27: seis cierres del domingo; Tongin Market abre',
             'desc': 'Seis de los 109 cierran hoy, domingo 27 dic: #1, #10, #39, #49, #53, #102. Manseon Hof (#38) abre. '
              'Tongin Market 11:00–16:00. Seúl: nieve, −1/−12 °C.',
             'h1': 'Seúl, {es_day}: seis cierres del domingo y Tongin Market abierto',
             'sub': 'Revisado el {es_long}, {time} KST. Seúl, Incheon y Gyeonggi: el aviso de frío intenso y el aviso de ola '
              'de frío se levantaron a las 10:00; los avisos de nevada intensa que cubrían toda Seúl, Incheon (Ganghwa, '
              'Yeongjong — la zona del Aeropuerto Internacional de Incheon — y norte de Incheon) y Gyeonggi '
              '(Gwangmyeong, Bucheon, Gimpo, Goyang, Suwon, sur de Paju) se levantaron a las 19:30 (KMA 12-321) — antes '
              'se levantaron Gyeonggi (Ansan, Siheung, Hwaseong) e Incheon (sur de Incheon) a las 18:30 (12-318), e '
              'Incheon (Ongjin) y las cinco islas del Mar Occidental a las 17:50 (12-317); se habían emitido por la '
              'tarde: Incheon (Yeongjong, Gyeonggi Ansan) 13:00 (12-305), Incheon (Ganghwa) 14:30 (12-308), Gyeonggi '
              '(Gimpo, Hwaseong) 15:00 (12-309), Incheon (sur de Incheon, norte de Incheon) 15:30 (12-310), Gyeonggi '
              '(Bucheon, Goyang, sur de Paju) 16:20 (12-313), Seúl (suroeste de Seúl) y Gyeonggi (Gwangmyeong, Siheung) '
              '17:00 (12-314), Gyeonggi (Suwon) 17:10 (12-315) y Seúl (sureste, noreste y noroeste de Seúl) 17:40 '
              '(12-316). Un aviso de nevada intensa entró en vigor a las 19:10 para Gyeonggi (Yangpyeong este, '
              'Yangpyeong oeste) (KMA 12-319) y se levantó a las 20:30 (KMA 12-323) — no hay ningún aviso de nevada '
              'intensa en vigor en Seúl, Incheon ni Gyeonggi. Gangwon (sierra de Hongcheon y de Inje) se añadió a las '
              '19:20 (12-320), Gangwon (Cheorwon, Hwacheon, llanura de Yanggu) a las 20:00 (12-322) y Jeonbuk '
              '(Sunchang) a las 21:00 (12-324), fuera de las regiones seguidas. Un aviso preliminar de nevada intensa '
              '(aviso preliminar KMA 12-64, emitido a las 18:00) cubre esta noche 18:00–24:00 Gyeonggi (Dongducheon, '
              'Yeoncheon, Pocheon, Gapyeong, Yangju, noreste y noroeste de Paju); la franja de última hora de la tarde '
              'para Dongducheon, Yangju y el noreste y noroeste de Paju se ha extendido a esta noche, y Cheorwon y '
              'Hwacheon pasaron a aviso a las 20:00 (12-322). En Jeju, el aviso de nevada intensa se levantó a las '
              '16:00 para el este y el sur de Seogwipo (KMA 12-312) y antes a las 14:00 para el norte y el oeste de la '
              'ciudad de Jeju y el oeste de Seogwipo (KMA 12-306); sigue para tres distritos — la zona alta, la zona '
              'media de la ciudad de Jeju y la zona media de Seogwipo — tras bajar la alerta de la zona alta a aviso a '
              'las 12:00 y levantarse el aviso de viento fuerte en toda la isla. Seis de los 109 comprobados cierran '
              'hoy, domingo 27 de diciembre: Euljiro Golden Pork Belly Alley (#1), Namdaemun Market (#10), Yangdaejang '
              '(#39), Daesong Galbi (#49), Jinju-jip (#53) y Kim Hee-seon Jeju Momguk (#102) — todos cerrados todos los '
              'domingos. Los otros 103 están abiertos. Manseon Hof (#38) abre hoy 12:00–05:00 en Euljiro: el cierre '
              'dominical que se le atribuía venía de su sucursal de Gangnam (659317471), no del local principal (Kakao '
              '8332362, sin día de cierre regular). Tongin Market abre 11:00–16:00: hoy es el cuarto domingo, y el '
              'mercado entero cierra solo el tercero (el próximo, el 17 de enero). Horario del domingo: Museo Nacional '
              'de Corea 09:30–17:30 (última entrada 17:00), MMCA Seúl 10:00–18:00 (la primera ficha de Kakao para MMCA '
              'es otro lugar: su cierre del domingo y su 10:30–18:30 no se usan), Jongmyo visita general 09:00–17:30 '
              '(última entrada 16:30), Gyeongbokgung 09:00–17:00 (última entrada 16:00), Deoksugung 09:00–21:00 (última '
              'entrada 20:00), Coffee Hanyakbang 11:00–20:00, N Seoul Tower 10:00–23:00, Seoul Sky 10:30–22:00, acuario '
              'de Coex 10:00–20:00 (última entrada 19:00) y DDP 10:00–20:00. Hoy es el último día del mercado navideño '
              'del río Han en Ttukseom (14:00–21:00). La fachada del DDP vuelve a su horario normal tras la extensión '
              'de ayer. Esta semana: lunes 28, cierran Yukhoe Jamaejip, Deoksugung y Leeum, y la cafetería del lunchbox '
              'de Tongin; martes 29, cierran Gyeongbokgung, Jongmyo y el mercado Jagalchi; miércoles 30, cierra Jamae '
              'Guksu y el Museo Nacional y MMCA Seúl mantienen su apertura nocturna hasta las 21:00; jueves 31, no '
              'cierra ninguno de los lugares que publican el día; viernes 1 de enero, cierran por Año Nuevo el DDP, '
              'Jinju-jip, el Museo Nacional, Leeum y MMCA Seúl, y The Hyundai Seoul cierra como grandes almacenes. '
              'Seúl: nieve, −1 °C de máxima y −12 °C antes de amanecer, 48% de probabilidad de precipitación; sol a las '
              '07:45, puesta a las 17:20.',
             'badge': 'HOY — 6 CIERRES DEL DOMINGO · TONGIN ABIERTO',
             'status_b': 'En Seúl, Incheon y Gyeonggi la ola de frío terminó: el aviso se levantó a las 10:00. Los avisos de '
              'nevada intensa que cubrían toda Seúl (suroeste de Seúl desde las 17:00, KMA 12-314; sureste, noreste y '
              'noroeste de Seúl desde las 17:40, 12-316), Incheon (Ganghwa, Yeongjong — la zona del Aeropuerto '
              'Internacional de Incheon — y norte de Incheon) y Gyeonggi (Gwangmyeong, Bucheon, Gimpo, Goyang, Suwon, '
              'sur de Paju) se levantaron a las 19:30 (KMA 12-321); Gyeonggi (Ansan, Siheung, Hwaseong) y sur de '
              'Incheon se levantaron antes, a las 18:30 (12-318), e Incheon (Ongjin) y las cinco islas del Mar '
              'Occidental a las 17:50 (12-317). Gyeonggi (Yangpyeong este, Yangpyeong oeste) tuvo aviso de nevada '
              'intensa desde las 19:10 (KMA 12-319), levantado a las 20:30 (KMA 12-323) — no hay ningún aviso de nevada '
              'intensa en vigor en Seúl, Incheon ni Gyeonggi. Un aviso preliminar de nevada intensa (aviso preliminar '
              'KMA 12-64, emitido a las 18:00) cubre esta noche 18:00–24:00 Gyeonggi (Dongducheon, Yeoncheon, Pocheon, '
              'Gapyeong, Yangju, noreste y noroeste de Paju); la franja de última hora de la tarde para Dongducheon, '
              'Yangju y el noreste y noroeste de Paju se ha extendido a esta noche, y Gangwon (Cheorwon, Hwacheon) pasó '
              'a aviso a las 20:00 (12-322). En Jeju, el aviso de nevada intensa se levantó a las 16:00 para el este y '
              'el sur de Seogwipo (KMA 12-312) y antes a las 14:00 para el norte y el oeste de la ciudad de Jeju y el '
              'oeste de Seogwipo (KMA 12-306); sigue para tres distritos — la zona alta, la zona media de la ciudad de '
              'Jeju y la zona media de Seogwipo — tras bajar la alerta de la zona alta a aviso a las 12:00 y levantarse '
              'el aviso de viento fuerte en toda la isla. Seis de los 109 comprobados cierran hoy, domingo 27 de '
              'diciembre — Euljiro Golden Pork Belly Alley, Namdaemun Market, Yangdaejang, Daesong Galbi, Jinju-jip y '
              'Kim Hee-seon Jeju Momguk, todos cerrados todos los domingos — y los otros 103 están abiertos. Manseon '
              'Hof (#38) abre 12:00–05:00; el cierre del domingo venía de la sucursal de Gangnam del mismo nombre. '
              'Tongin Market abre 11:00–16:00 (cuarto domingo). Horario del domingo: Museo Nacional de Corea '
              '09:30–17:30 (última entrada 17:00), MMCA Seúl 10:00–18:00, Jongmyo visita general 09:00–17:30 (última '
              'entrada 16:30), Gyeongbokgung 09:00–17:00 (última entrada 16:00), Deoksugung 09:00–21:00 (última entrada '
              '20:00), Coffee Hanyakbang 11:00–20:00, N Seoul Tower 10:00–23:00, Seoul Sky 10:30–22:00, acuario de Coex '
              '10:00–20:00 (última entrada 19:00), DDP 10:00–20:00. El mercado navideño del río Han en Ttukseom vive '
              'hoy su último día (14:00–21:00). Todo lo que lleva el plan de invierno sigue en pie: las luces de '
              'Gwanghwamun cada noche 18:00–23:00 y el mercado hoy 17:30–22:00 (domingo a jueves), Seoul Light en el '
              'DDP 18:00–23:00 hasta el 3 de enero, el festival de faroles de Cheonggyecheon 18:00–23:00 hasta el 31 de '
              'enero. La extensión del último autobús a la 01:00 no funciona esta noche: no corre domingos ni festivos.',
             'status_rows': [
              [
               'Hoy, dom 27 dic',
               'Cierran los seis del domingo (#1·10·39·49·53·102); Manseon Hof (#38) abre 12:00–05:00; Tongin Market '
                'abre 11:00–16:00 (cuarto domingo); Museo Nacional 09:30–17:30, MMCA Seúl 10:00–18:00; mercado navideño '
                'del río Han, último día 14:00–21:00; ola de frío levantada 10:00; avisos de nevada intensa levantados '
                '19:30 para toda Seúl, Incheon (Ganghwa·Yeongjong·norte de Incheon) y Gyeonggi '
                '(Gwangmyeong·Bucheon·Gimpo·Goyang·Suwon·sur de Paju — Ansan·Siheung·Hwaseong·sur de Incheon 18:30, '
                'Ongjin 17:50); Gyeonggi Yangpyeong (este·oeste) aviso de nevada intensa 19:10 levantado 20:30 (12-323) — '
                'sin aviso de nevada intensa en Seúl·Incheon·Gyeonggi; nevada preliminar 18:00–24:00 esta noche '
                '(Dongducheon·Yeoncheon·Pocheon·Gapyeong·Yangju·noreste y noroeste de Paju; Cheorwon·Hwacheon pasó a '
                'aviso 20:00); Jeju: alerta→aviso 12:00, viento fuerte levantado; aviso levantado 16:00 en Seogwipo '
                'sur·este (14:00 Jeju norte·oeste y Seogwipo oeste), quedan 3',
              ],
              [
               'Mañana, lun 28 dic',
               'Cierran Yukhoe Jamaejip, Deoksugung y Leeum; cafetería del lunchbox de Tongin cerrada (mercado abierto); '
                'nieve 0/−5 °C',
              ],
              [
               'Seúl hoy',
               'Nieve, −12 °C antes de salir el sol y −1 °C de máxima, 48% de precipitación; sol 07:45, puesta 17:20',
              ],
              [
               'Mar 29 – jue 31 dic',
               'Mar: Gyeongbokgung, Jongmyo, mercado Jagalchi (quinto martes). Mié: Jamae Guksu; Museo Nacional y MMCA '
                'Seúl, nocturna hasta las 21:00. Jue: sin cierres; cuenta atrás de Gwangalli 23:50; campana de Bosingak '
                '23:15–00:25 (Jongno·Cheonggyecheon-ro·Ujeongguk-ro cerradas 18:00–07:00, Jonggak sin parada desde las '
                '23:00, últimos trenes a las 02:00 — el bloque de la campana de arriba tiene el plan completo)',
              ],
             ],
             'go_h': 'El horario de hoy y la semana que viene',
             'go_lead': 'Domingo 27 de diciembre: cierran seis lugares por su día libre del domingo — Euljiro Golden Pork Belly '
              'Alley, Namdaemun Market, Yangdaejang, Daesong Galbi, Jinju-jip y Kim Hee-seon Jeju Momguk; Manseon Hof '
              'abre, y Tongin Market abre 11:00–16:00.',
             'go': [
              [
               'Hoy, domingo 27 de diciembre',
               'Seis lugares cierran por su día libre del domingo: Euljiro Golden Pork Belly Alley (#1), Namdaemun '
                'Market (#10), Yangdaejang (#39), Daesong Galbi (#49), Jinju-jip (#53) y Kim Hee-seon Jeju Momguk (#102). '
                'Manseon Hof (#38) sigue abierto hoy 12:00–05:00 — el cierre dominical que se le atribuía venía de la '
                'sucursal de Gangnam del mismo nombre, no del local principal de Euljiro; los otros 103 lugares están '
                'abiertos. Tongin Market abre 11:00–16:00: hoy es el cuarto domingo, así que el mercado está abierto '
                '(cierra entero solo el tercer domingo, el próximo el 17 de enero). Horario del domingo: Museo Nacional '
                'de Corea 09:30–17:30 (última entrada 17:00), MMCA Seúl 10:00–18:00 (el horario propio del museo: la '
                'primera ficha de Kakao es otro lugar, así que su cierre del domingo y su 10:30–18:30 no se usan), '
                'Jongmyo visita general 09:00–17:30 (última entrada 16:30), Gyeongbokgung 09:00–17:00 (última entrada '
                '16:00), Deoksugung 09:00–21:00 (última entrada 20:00), Coffee Hanyakbang 11:00–20:00, N Seoul Tower '
                '10:00–23:00, Seoul Sky 10:30–22:00, acuario de Coex 10:00–20:00 (última entrada 19:00), DDP 10:00–20:00. '
                'El mercado navideño del río Han en Ttukseom funciona 14:00–21:00 en su último día hoy. El shuttle '
                'gratuito de Taejongdae funciona 09:30–17:30; Jamae Guksu en Jeju abre 09:00–18:00 (próximo cierre de '
                'miércoles, el 30 de diciembre).',
              ],
              [
               'Seúl, Incheon y Gyeonggi: sin aviso de nevada intensa — Yangpyeong (este, oeste) levantado a las 20:30 '
                '(KMA 12-323); el resto, a las 19:30 (12-321); aviso preliminar de nieve esta noche 18:00–24:00',
               'El aviso especial 12-321 de la KMA (emitido a las 19:30, efectivo 19:30) levantó a las 19:30 el aviso de '
                'nevada intensa de toda Seúl, Incheon (Ganghwa, Yeongjong — la zona del Aeropuerto Internacional de '
                'Incheon — y norte de Incheon) y Gyeonggi (Gwangmyeong, Bucheon, Gimpo, Goyang, Suwon, sur de Paju). El '
                'aviso especial 12-319 de la KMA (emitido a las 19:10) emitió a las 19:10 un aviso de nevada intensa para '
                'Gyeonggi (Yangpyeong este, Yangpyeong oeste), y el aviso especial 12-323 (emitido a las 20:30, efectivo '
                '20:30) lo levantó a las 20:30 — no queda aviso de nevada intensa en Seúl, Incheon ni Gyeonggi. El 12-320 '
                '(19:20) emitió uno para Gangwon (sierra de Hongcheon y de Inje), el 12-322 (20:00) para Gangwon '
                '(Cheorwon, Hwacheon, llanura de Yanggu) y el 12-324 (21:00) para Jeonbuk (Sunchang), fuera de las '
                'regiones seguidas. El aviso especial 12-302 de la KMA (10:00) levantó el aviso de frío intenso de '
                'Gyeonggi (Yeoncheon, Pocheon, Gapyeong, noreste y noroeste de Paju) y el aviso de ola de frío de Seúl '
                '(salvo el sureste), Incheon (Ganghwa, Yeongjong, norte) y Gyeonggi: no queda ningún aviso de frío en la '
                'capital. El aviso preliminar 12-64 de la KMA (emitido a las 18:00) anuncia nevada intensa para esta '
                'noche (18:00–24:00): Gyeonggi (Dongducheon, Yeoncheon, Pocheon, Gapyeong, Yangju, noreste y noroeste de '
                'Paju) — la franja de última hora de la tarde de Dongducheon, Yangju y el noreste y noroeste de Paju en '
                'el aviso preliminar 12-63 (10:00) se ha extendido a esta noche; Gangwon (Cheorwon, Hwacheon) salió de la '
                'lista al pasar a aviso a las 20:00 (12-322). Por la tarde se emitieron avisos de nevada intensa para '
                'Incheon (Yeongjong, Gyeonggi Ansan) a las 13:00 (12-305), Incheon (Ganghwa) a las 14:30 (12-308), '
                'Gyeonggi (Gimpo, Hwaseong) a las 15:00 (12-309), Incheon (sur de Incheon, norte de Incheon) a las 15:30 '
                '(12-310), Gyeonggi (Bucheon, Goyang, sur de Paju) a las 16:20 (12-313), Seúl (suroeste de Seúl) y '
                'Gyeonggi (Gwangmyeong, Siheung) a las 17:00 (12-314), Gyeonggi (Suwon) a las 17:10 (12-315) y el resto '
                'de Seúl (sureste, noreste y noroeste de Seúl) a las 17:40 (12-316) — toda Seúl bajo aviso de nevada '
                'intensa. Se levantaron para Incheon (Ongjin) y las cinco islas del Mar Occidental a las 17:50 (12-317), '
                'Gyeonggi (Ansan, Siheung, Hwaseong) y sur de Incheon a las 18:30 (12-318) y para el resto a las 19:30 '
                '(12-321). Si vuelas hoy, consulta con tu aerolínea y el canal oficial del Aeropuerto de Incheon antes de '
                'salir — el aviso de Incheon Yeongjong se levantó a las 19:30. Seúl marcó −12,6 °C a las 06:00. Los 109 '
                'lugares comprobados mantienen su horario normal de domingo.',
              ],
              [
               'La semana que viene',
               'Lunes 28: cierran Yukhoe Jamaejip, Deoksugung y Leeum, y la cafetería del lunchbox de Tongin (el mercado '
                'sigue abierto). Martes 29: cierran Gyeongbokgung, Jongmyo y el mercado Jagalchi (el quinto martes). '
                'Miércoles 30: cierra Jamae Guksu; el Museo Nacional y MMCA Seúl mantienen su apertura nocturna del '
                'miércoles hasta las 21:00; Jongmyo está en visita general por el Día de la Cultura. Jueves 31: no cierra '
                'ninguno de los lugares que publican el día — la cuenta atrás de Gwangalli a las 23:50 (3.000 drones y '
                'láseres), las campanadas de Bosingak 23:15–00:25 (Jongno·Cheonggyecheon-ro·Ujeongguk-ro cerradas '
                '18:00–07:00, Jonggak sin parada desde las 23:00, últimos trenes a las 02:00 — el bloque de la campana de '
                'arriba tiene el plan completo) y el teleférico de N Seoul Tower hasta las 24:00; Jongmyo funciona con '
                'visitas por horas. Viernes 1 de enero: cinco lugares cierran por Año Nuevo — DDP, Jinju-jip, el Museo '
                'Nacional de Corea, Leeum y MMCA Seúl. The Hyundai Seoul cierra como grandes almacenes, el centro de '
                'información de Huinnyeoul cierra (los callejones de la aldea siguen abiertos) y el observatorio de N '
                'Seoul Tower empieza su cierre hasta el 31 de marzo (el teleférico funciona desde las 06:00). Abiertos el '
                '1 de enero: Gyeongbokgung 09:00–17:00, Deoksugung 09:00–21:00, Jongmyo 09:00–17:30, Coffee Hanyakbang '
                '11:00–20:00, Daesong Galbi 11:00–21:00, Tongin Market 11:00–16:00, Onion Anguk 09:00–22:00, Delmoondo '
                '06:00–24:00, Seoul Sky 10:30–23:00, acuario de Coex 10:00–20:00.',
              ],
              [
               'Tongin Market y el tercer domingo',
               'El mercado entero cierra el tercer domingo de cada mes (20 de diciembre, luego 17 de enero y 21 de '
                'febrero); su cafetería del lunchbox también cierra todos los lunes. Los demás días las monedas se venden '
                '11:00–15:00 entre semana y 11:00–16:00 fines de semana; hoy, cuarto domingo, el mercado abre '
                '11:00–16:00. Mañana, lunes 28, la cafetería del lunchbox cierra y el mercado sigue abierto. El centro de '
                'visitantes está en obras hasta el 30 de enero de 2027.',
              ],
              [
               'Hoy en Seúl',
               'Horario del domingo: Museo Nacional de Corea 09:30–17:30 (última entrada 17:00), MMCA Seúl 10:00–18:00, '
                'Jongmyo visita general 09:00–17:30 (última entrada 16:30), Gyeongbokgung 09:00–17:00 (última entrada '
                '16:00), Deoksugung 09:00–21:00 (última entrada 20:00), N Seoul Tower 10:00–23:00, Seoul Sky 10:30–22:00, '
                'acuario de Coex 10:00–20:00 (última entrada 19:00), DDP 10:00–20:00, Coffee Hanyakbang 11:00–20:00. '
                'Pista de la Plaza de Seúl 10:00–00:30 por ₩1.000. Luces de Gwanghwamun 18:00–23:00 con el mercado de '
                'Gwanghwamun hoy 17:30–22:00 (domingo a jueves); el festival de faroles de Cheonggyecheon 18:00–23:00. La '
                'fachada del DDP vuelve a su horario normal tras la extensión de ayer. Sol a las 17:20. El último autobús '
                'extendido a la 01:00 funciona en 87 rutas hasta el 31 de diciembre, salvo domingos y festivos: hoy no.',
              ],
              [
               'Hoy en Busan y Jeju',
               'El espectáculo de drones de la playa de Gwangalli no vuela esta noche (las funciones regulares son los '
                'sábados a las 19:00 y 21:00); la próxima ronda es la cuenta atrás del 31 de diciembre a las 23:50. El '
                'shuttle gratuito de Taejongdae funciona hoy (miércoles a domingo, 09:30–17:30, billetes desde las 09:10; '
                'el tren Danubi sigue fuera de servicio por revisión de seguridad) y el mercado Jagalchi está abierto '
                '(próximo cierre el martes 29 de diciembre). Jamae Guksu en Jeju está abierto hoy 09:00–18:00; Manjanggul '
                'abre 09:00–17:00 (su primer miércoles de cierre es el 6 de enero de 2027). Jeju está bajo aviso de '
                'nevada intensa en tres distritos — la zona alta, la zona media de la ciudad de Jeju y la zona media de '
                'Seogwipo; el aviso se levantó a las 16:00 para el este y el sur de Seogwipo (KMA 12-312) y antes a las '
                '14:00 para el norte y el oeste de la ciudad de Jeju y el oeste de Seogwipo (KMA 12-306). A las 12:00 la '
                'alerta de la zona alta bajó a aviso y el aviso de viento fuerte se levantó en todo Jeju (KMA 12-303). '
                'Aeropuerto Internacional de Jeju a las 21:00: lluvia, 5,4 °C, viento nornoroeste de 12 nudos, '
                'visibilidad superior a 10 km, techo de 3.000 pies; aviso de cizalladura y aviso de viento fuerte hasta '
                'las 00:00 del 28 de diciembre; hoy hay 505 vuelos programados (el bloque de Jeju de arriba tiene los '
                'detalles).',
              ],
              [
               'Dónde comprobarlo',
               'El aviso de Tongin que lleva el spot, la regla palaciega detrás de la lista de festivos y el registro de '
                'días de cierre que lee el filtro: todo enlazado en Compruébalo tú.',
              ],
             ],
             'wx_h': 'Seúl hoy: nieve, −1/−12 °C, 48% de precipitación',
             'wx_b': 'Nieve todo el día, −12 °C antes de amanecer y −1 °C de máxima por la tarde, 48% de probabilidad de '
              'precipitación y viento flojo. El lunes llega nieve temprano, 0/−5 °C (40%), y el martes despeja, 1/−7 '
              '°C. El sol sale a las 07:45 y se pone a las 17:20.',
             'act': [
              [
               'El tiempo en Seúl, Incheon y Gyeonggi',
               'La ola de frío terminó en la capital: el aviso se levantó a las 10:00. Los avisos de nevada intensa que '
                'cubrían toda Seúl, Incheon (Ganghwa, Yeongjong — la zona del Aeropuerto Internacional de Incheon — y '
                'norte de Incheon) y Gyeonggi (Gwangmyeong, Bucheon, Gimpo, Goyang, Suwon, sur de Paju) se levantaron a '
                'las 19:30 (KMA 12-321); Gyeonggi (Ansan, Siheung, Hwaseong) y sur de Incheon se levantaron a las 18:30 '
                '(12-318), e Incheon (Ongjin) y las cinco islas del Mar Occidental a las 17:50 (12-317). Un aviso de '
                'nevada intensa entró en vigor a las 19:10 para Gyeonggi (Yangpyeong este, Yangpyeong oeste) (KMA 12-319) '
                'y se levantó a las 20:30 (KMA 12-323) — no hay ningún aviso de nevada intensa en vigor en Seúl, Incheon '
                'ni Gyeonggi. Gangwon (sierra de Hongcheon y de Inje) se añadió a las 19:20 (12-320), Gangwon (Cheorwon, '
                'Hwacheon, llanura de Yanggu) a las 20:00 (12-322) y Jeonbuk (Sunchang) a las 21:00 (12-324), fuera de '
                'las regiones seguidas. Un aviso preliminar de nevada intensa cubre esta noche 18:00–24:00 Gyeonggi '
                '(Dongducheon, Yeoncheon, Pocheon, Gapyeong, Yangju, noreste y noroeste de Paju): es un aviso preliminar, '
                'así que hay que ver si sigue un aviso formal; Cheorwon y Hwacheon pasaron a aviso a las 20:00 (12-322). '
                'Seúl sigue bajo cero hoy; la nieve caída esta tarde puede helarse durante la noche, así que vigila la '
                'calzada esta noche y mañana por la mañana.',
              ],
              [
               'En Seúl hoy',
               'Un domingo nevado y la ciudad abierta donde importa: Gyeongbokgung (09:00–17:00), el Museo Nacional '
                'hasta las 17:30, MMCA Seúl hasta las 18:00, Deoksugung hasta las 21:00, Jongmyo en horario de visita '
                'general 09:00–17:30, la pista 10:00–00:30. Seis lugares cierran por su día libre del domingo y Tongin '
                'Market abre 11:00–16:00. Luces 18:00–23:00 y el mercado de Gwanghwamun 17:30–22:00. Línea 5 hasta '
                'Gwanghwamun — un abrigo de invierno y calzado impermeable, −12 °C antes de amanecer.',
              ],
              [
               'Mañana, lunes',
               'Yukhoe Jamaejip, Deoksugung y Leeum cierran por su día libre; la cafetería del lunchbox de Tongin cierra '
                'y el mercado está abierto. Nieve, 0/−5 °C.',
              ],
              [
               'Jeju y Busan',
               'Los drones de Gwangalli no vuelan esta noche; la próxima ronda es la cuenta atrás del 31 de diciembre a '
                'las 23:50. El shuttle gratuito de Taejongdae funciona hoy 09:30–17:30. Jamae Guksu está abierto hoy '
                '09:00–18:00 (próximo cierre de miércoles, el 30 de diciembre). Manjanggul abre 09:00–17:00 hoy (próximo '
                'primer miércoles de cierre, el 6 de enero de 2027). Jeju: el aviso de nevada intensa se levantó a las '
                '16:00 para el este y el sur de Seogwipo (KMA 12-312) y antes a las 14:00 para el norte y el oeste de la '
                'ciudad de Jeju y el oeste de Seogwipo (KMA 12-306); sigue para la zona alta, la zona media de la ciudad '
                'de Jeju y la zona media de Seogwipo. El aeropuerto a las 21:00 tiene lluvia, 5,4 °C y visibilidad de 10 '
                'km; el aviso de cizalladura y el de viento fuerte corren hasta las 00:00 del 28 de diciembre; hoy hay '
                '505 vuelos programados.',
              ],
             ],
             'faq': [
              [
               '¿Jamae Guksu está abierto hoy?',
               'Sí. Cierra todos los miércoles, así que hoy, domingo 27 de diciembre, está abierto 09:00–18:00, con una '
                'pausa de 14:30 a 16:10 y el último pedido a las 17:50; su próximo cierre de miércoles es el 30 de '
                'diciembre. La cola es más corta fuera de la hora de comer.',
              ],
              [
               '¿La cervecería de Seongsu está abierta hoy?',
               'Sí. Seoul Brewery Seongsu abre todos los días 12:00–24:00, sin día de cierre regular y sin aviso de '
                'cierre ahora.',
              ],
              [
               '¿Qué significa hoy el cambio de Asiana?',
               'Hoy no cambia nada: el cambio de OZ a KE terminó a las 14:00 del 18 de diciembre, así que billetes '
                'premio, upgrades, Cash & Miles y e-coupons se emiten con normalidad, y los números de vuelo OZ son los '
                'KE de Korean Air. Los billetes ya emitidos siguen volando.',
              ],
              [
               '¿Hay algún cierre hoy?',
               'Hoy, domingo 27 de diciembre, cierran seis lugares: Euljiro Golden Pork Belly Alley (#1), Namdaemun '
                'Market (#10), Yangdaejang (#39), Daesong Galbi (#49), Jinju-jip (#53) y Kim Hee-seon Jeju Momguk (#102) '
                '— todos cerrados todos los domingos. Manseon Hof (#38) abre hoy 12:00–05:00; su cierre dominical venía '
                'de la sucursal de Gangnam del mismo nombre. Los otros 103 de los 109 comprobados están abiertos, y '
                'Tongin Market abre 11:00–16:00 (cuarto domingo). Horario del domingo: Museo Nacional de Corea '
                '09:30–17:30 (última entrada 17:00), MMCA Seúl 10:00–18:00, Jongmyo visita general 09:00–17:30 (última '
                'entrada 16:30), Gyeongbokgung 09:00–17:00 (última entrada 16:00), Deoksugung 09:00–21:00. La lista es '
                'gratis y sin cuenta.',
              ],
             ],
             'city': [
              [
               'Qué ponerse',
               'Unos −1 °C de máxima y −12 °C antes de amanecer, con nieve (48%): abrigo de invierno, guantes, bufanda y '
                'calzado impermeable. Seúl sigue bajo cero todo el día, así que las aceras pueden estar heladas.',
              ],
             ],
             'src': [
              [
               'Seoul Brewery',
               [
                '26 dic',
                'Seoul Brewery',
                'https://www.seoulbrewery.com/',
                'su aviso de diciembre — cierres temporales del 1 al 3 y el 17 de diciembre y 12:00–24:00 el resto, sin '
                 'día de cierre regular; el pase del 26 confirma 12:00–24:00',
               ],
              ],
              [
               'Apple Weather',
               [
                '{src_short}, {time}',
                'Apple Weather',
                'https://developer.apple.com/weatherkit/data-source-attribution/',
                'el pronóstico de Seúl para hoy: nieve, −1 °C de máxima y −12 °C de mínima, 48% de probabilidad de '
                 'precipitación',
               ],
              ],
             ],
            },
           }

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


# ---------------------------------------------------------------- 2026-12-27 09:00
# Jeju heavy snow warnings + Jeju International Airport status, refreshed for the
# 27 December KMA special report 12-301 (issued 09:00) and the airport weather of
# 09:00 KST. The KMA figures were re-read on weather.go.kr the same morning (the
# 09:00 special report and its 08:10 snow bulletin); the airport weather on
# amo.go.kr. A heavy snow advisory was added for western Jeju City and western
# Seogwipo, the strong-wind advisory lifted for the highlands and Seogwipo south,
# east and mid-mountain, and the sea warning for the outer south-eastern and
# south-western seas lifts 28 Dec 15:00–18:00 — refresh or delete then.
# Refreshed 16:10 KST: the airport observation is the amo.go.kr 16:00 reading (rain,
# 4.4 °C; take-off and landing windshear from 25 Dec 12:00 and the strong-wind
# warning from 15:19, both to 19:00; forecast sleet 17:00–18:00, rain 19:00–22:00).
JEJU_NOTICES = {
                'en': [
                 'Jeju heavy snow and flight status — updated 27 December, 21:45 KST',
                 [
                  [
                   'Heavy snow advisory lifted for Seogwipo east and south (KMA 16:00, 12-312) — three districts remain '
                    'under advisory',
                   "Korea's weather agency (KMA special report 12-312, issued 16:00 on 27 December 2026, effective 16:00) "
                    'lifted the heavy snow advisory at 16:00 for Jeju Island (Seogwipo south, Seogwipo east). Heavy snow '
                    'advisories remain for three districts: the Jeju highlands, Jeju City mid-mountain and Seogwipo '
                    'mid-mountain. Earlier at 14:00 (KMA special report 12-306) the advisory was lifted for Jeju City west, '
                    'Jeju City north and Seogwipo west, and at 12:00 (KMA special report 12-303) the heavy snow warning for '
                    'the Jeju highlands was lowered to a heavy snow advisory and the strong-wind advisory was lifted across '
                    'Jeju Island (Chuja Islands, Jeju City west, north, east and mid-mountain, Seogwipo west); no strong-wind '
                    'advisory remains on Jeju land. Deepest fresh snow 25–27 December, 08:00 (KMA): Sajebi 28.8 cm, '
                    'Samgakbong 27.9 cm, Pyoseon 9.9 cm and Hannam 9.0 cm. Snow falls on Jeju until tonight and in the '
                    "highlands to dawn on 28 December; KMA's 11:00 forecast adds 2–7 cm in the mid-mountain belt and 1–5 cm "
                    'on the coast to late tonight, and 5–15 cm in the highlands to dawn on 28 December.',
                  ],
                  [
                   'Sea warning: south-east middle open sea lifted at 13:00',
                   'The wind-wave advisory for the south-east middle open sea is lifted at 13:00 (KMA 12-303). Wind-wave '
                    'advisories remain on the Jeju waters, with lifts expected on 28 December — late afternoon (15:00–18:00) '
                    'for most, including the outer south-eastern and outer south-western seas.',
                  ],
                  [
                   'Jeju International Airport at 21:00, and flights today',
                   'The airport weather station at 21:00 reported rain, 5.4 °C (feels 1.9 °C), north-north-west wind 12 kt, '
                    'visibility over 10 km, ceiling 3,000 ft and 1.4 mm of precipitation today. Airport warnings in effect: '
                    'take-off and landing windshear from 25 December 12:00 to 28 December 00:00, and a strong-wind warning '
                    'from 15:19 to 00:00 on 28 December. The airport forecast gives sleet at 22:00–23:00 (5 °C, wind 300° 18 '
                    'kt, visibility 6,000 m, ceiling 1,500 ft, crosswind L 14 kt, temporarily variable) and mostly cloudy '
                    'from 00:00 on 28 December (300° 15 kt to 01:00, then 280° 10 kt; visibility over 10 km, ceiling 1,500 '
                    'ft). Jeju International Airport plans 505 flights today (426 domestic, 79 international; 88,373 '
                    'passengers booked). By the 11:28 report no flight had been cancelled today and operations were normal '
                    '(Kookmin Ilbo); an earlier 10:00 tally counted 2 cancellations and 42 delays among 294 departures '
                    '(Hankook Ilbo). Across 25–26 December, 157 flights were cancelled (131 on the 25th, 26 on the 26th) and '
                    '6 were diverted.',
                  ],
                  [
                   'Closed roads, Hallasan trails, and before you go',
                   'At 08:07 Road 1100 (Eoseungsaeng three-way to Gutamra intersection), Road 5·16 and the 1st Sanrok road '
                    '(all sections) were closed to all vehicles; the 2nd Sanrok road (Gwangpyeong to Gutamra rotary) is '
                    'closed to large vehicles and needs winter gear for cars, as do the Byeongyeong, Pyeonghwa, Hanchang, '
                    'Namjo, Bijarim, Seoseong, Myeongnim and Cheomdan roads. All seven Hallasan trails are shut. The 109 '
                    "checked places on the map keep their normal hours. Check your airline and the airport's official channel "
                    'before you leave for the airport. Sources: KMA weather.go.kr · airport weather, Korea Airports '
                    'Corporation amo.go.kr.',
                  ],
                 ],
                ],
                'ja': [
                 '済州に大雪注意報・済州国際空港の運航状況 — 12月27日 21:45 KST 更新',
                 [
                  [
                   '西帰浦市南部・東部の大雪注意報を解除（気象庁 16:00・第12-312号）— 3地域に大雪注意報が残る',
                   '韓国気象庁（KMA '
                    '特報第12-312号、2026年12月27日16:00発表・16:00発効）は16:00、済州道（西帰浦市南部・東部）の大雪注意報を解除しました。大雪注意報は済州道山地・済州市中山間・西帰浦市中山間の3地域に'
                    '残っています。14:00の第12-306号で済州市西部・北部、西帰浦市西部の注意報が解除され、12:00の第12-303号で済州道山地の大雪警報は大雪注意報に変更となり、強風注意報は済州道の全陸域（楸子島・済'
                    '州市西部・北部・東部・中山間、西帰浦市西部）で解除されました。済州道の陸域に強風注意報は残っていません。25日〜27日08:00の最深積雪：サジェビ28.8cm、サムガクボン27.9cm、ピョソン9.9cm、'
                    'ハンナム9.0cm。済州道の雪は今夜まで、山地は28日明け方まで続き、気象庁11:00の予報では今夜遅くまでに中山間で2〜7cm・海岸で1〜5cm、28日明け方までに山地で5〜15cmの追加積雪が見込まれます'
                    '。',
                  ],
                  [
                   '海上：南海東部中間沖は13:00に解除',
                   '南海東部中間沖の風浪注意報は13:00に解除されました（KMA '
                    '第12-303号）。済州道の各海域は風浪注意報が続き、解除は28日（外海の南東側・南西側を含め多くの海域で夕方15:00〜18:00）の見込みです。',
                  ],
                  [
                   '済州国際空港（27日21:00時点）と本日の運航',
                   '空港の気象観測（21:00）は雨、5.4℃（体感1.9℃）、北北西の風12ノット、視程10km以上、雲底3,000フィート、本日の降水量1.4mm。発効中の空港特報は、離着陸双方向のウインドシアが12月25日'
                    '12:00〜28日00:00、強風警報が本日15:19〜28日00:00です。空港予報は22:00〜23:00にみぞれ（5℃、風300°18ノット、視程6,000m、雲底1,500フィート、左横風14ノット、'
                    '一時的変動）、28日00:00以降は雲が多く（01:00までは300°15ノット、その後280°10ノット、視程10km以上、雲底1,500フィート）なります。済州国際空港の本日の運航計画は505便（国内線4'
                    '26・国際線79、予約8万8373人）。11:28の報道時点で本日の欠航はなく通常運航（国民日報）、10:00時点の集計では出発予定294便のうち2便欠航・42便遅延（韓国日報）。25日131便・26日26便'
                    'の計157便が欠航し、6便が回航しました。',
                  ],
                  [
                   '通行止め・漢拏山の探勝路・出発前の確認',
                   '08:07時点で1100道路・5・16道路・第1山麓道路（全区間）は全車両が通行止め、第2山麓道路は大型車が通行止めで小型車は冬用装備が必要です。繁栄路・平和路・漢昌路・南朝路・榧子林路・西成路・明林路・尖端'
                    '路も小型車は冬用装備が必要です。漢拏山の7つの探勝路は全面閉鎖です。地図の109か所は通常時間のままです。空港へ向かう前に航空会社と空港の公式発表を確認してください。出典：気象庁 '
                    'weather.go.kr・韓国空港公社 航空気象 amo.go.kr。',
                  ],
                 ],
                ],
                'tw': [
                 '濟州大雪注意報・濟州國際機場航班狀況 — 12 月 27 日 21:45 KST 更新',
                 [
                  [
                   '16:00 解除西歸浦市南部・東部的大雪注意報（氣象廳第 12-312 號）— 3 區仍在大雪注意報',
                   '韓國氣象廳（KMA 第 12-312 號特報，2026 年 12 月 27 日 16:00 發布、16:00 生效）於 16:00 '
                    '解除濟州道（西歸浦市南部・東部）的大雪注意報。大雪注意報剩濟州道山地、濟州市中山間、西歸浦市中山間 3 區。14:00 的第 12-306 號解除了濟州市西部・北部、西歸浦市西部；12:00 的第 '
                    '12-303 號已將濟州道山地的大雪警報降為大雪注意報，並解除濟州道全境陸地（楸子島、濟州市西部・北部・東部・中山間、西歸浦市西部）的強風注意報；濟州道陸地已無強風注意報。25 日至 27 日 08:00 '
                    '最深積雪：Sajebi 28.8 公分、Samgakbong 27.9 公分、Pyoseon 9.9 公分、Hannam 9.0 公分。濟州道的雪下到今晚、山地到 28 日清晨；氣象廳 11:00 '
                    '預報：到今晚深夜中山間再下 2〜7 公分、海岸 1〜5 公分，到 28 日清晨山地再下 5〜15 公分。',
                  ],
                  [
                   '海上：南海東部中間外海 13:00 解除',
                   '南海東部中間外海的風浪注意報於 13:00 解除（KMA 第 12-303 號）。濟州道各海域的風浪注意報仍在，解除預計在 28 日（包含東南方外海與西南方外海，多數海域為傍晚 15:00〜18:00）。',
                  ],
                  [
                   '濟州國際機場（27 日 21:00 時點）與今日航班',
                   '機場氣象站（21:00）：雨、5.4°C（體感 1.9°C）、北北西風 12 節、能見度 10 公里以上、雲底 3,000 英尺、今日降水 1.4 公釐。生效中的機場特報：起飛與降落雙向風切 12 月 25 '
                    '日 12:00〜28 日 00:00、強風警報今日 15:19〜28 日 00:00。機場預報 22:00〜23:00 雨夾雪（5°C、風 300° 18 節、能見度 6,000 公尺、雲底 1,500 '
                    '英尺、左側風 14 節，暫時性變動），28 日 00:00 起多雲（01:00 前 300° 15 節，之後 280° 10 節，能見度 10 公里以上，雲底 1,500 英尺）。濟州國際機場今日運航計畫 '
                    '505 班（國內線 426、國際線 79；預約 8 萬 8,373 人）。11:28 報導時點今天沒有取消航班、正常運作（國民日報）；10:00 時點的統計為 294 班出發中 2 班取消、42 '
                    '班延誤（韓國日報）。25 日 131 班、26 日 26 班共 157 班取消，6 班轉降。',
                  ],
                  [
                   '封閉路段・漢拏山步道・出發前確認',
                   '08:07 時點，1100 道路、5・16 道路、第 1 山麓道路（全段）所有車輛禁止通行；第 2 '
                    '山麓道路大型車禁止通行，小型車需冬季裝備。繁榮路、和平路、漢昌路、南朝路、榧子林路、西成路、明林路、尖端路的小型車也需冬季裝備。漢拏山 7 條步道全面封閉。地圖上的 109 '
                    '處照常。前往機場前請先向航空公司與機場官方管道確認。來源：氣象廳 weather.go.kr・韓國空港公社 航空氣象 amo.go.kr。',
                  ],
                 ],
                ],
                'cn': [
                 '济州大雪注意报・济州国际机场航班状况 — 12 月 27 日 21:45 KST 更新',
                 [
                  [
                   '16:00 解除西归浦市南部・东部的大雪注意报（气象厅第 12-312 号）— 剩 3 区仍在大雪注意报',
                   '韩国气象厅（KMA 第 12-312 号特报，2026 年 12 月 27 日 16:00 发布、16:00 生效）于 16:00 '
                    '解除济州道（西归浦市南部・东部）的大雪注意报。大雪注意报剩济州道山地、济州市中山间、西归浦市中山间 3 区。14:00 的第 12-306 号解除了济州市西部・北部、西归浦市西部；12:00 的第 '
                    '12-303 号已将济州道山地的大雪警报降为大雪注意报，并解除济州道全境陆地（楸子岛、济州市西部・北部・东部・中山间、西归浦市西部）的强风注意报；济州道陆地已无强风注意报。25 日至 27 日 08:00 '
                    '最深积雪：Sajebi 28.8 厘米、Samgakbong 27.9 厘米、Pyoseon 9.9 厘米、Hannam 9.0 厘米。济州道的雪下到今晚、山地到 28 日清晨；气象厅 11:00 '
                    '预报：到今晚深夜中山间再下 2〜7 厘米、海岸 1〜5 厘米，到 28 日清晨山地再下 5〜15 厘米。',
                  ],
                  [
                   '海上：南海东部中间外海 13:00 解除',
                   '南海东部中间外海的风浪注意报于 13:00 解除（KMA 第 12-303 号）。济州道各海域的风浪注意报仍在，解除预计在 28 日（包含东南方外海与西南方外海，多数海域为傍晚 15:00〜18:00）。',
                  ],
                  [
                   '济州国际机场（27 日 21:00 时点）与今日航班',
                   '机场气象站（21:00）：雨、5.4°C（体感 1.9°C）、北北西风 12 节、能见度 10 公里以上、云底 3,000 英尺、今日降水 1.4 毫米。生效中的机场特报：起飞与降落双向风切 12 月 25 '
                    '日 12:00〜28 日 00:00、强风警报今日 15:19〜28 日 00:00。机场预报 22:00〜23:00 雨夹雪（5°C、风 300° 18 节、能见度 6,000 米、云底 1,500 '
                    '英尺、左侧风 14 节，暂时性变动），28 日 00:00 起多云（01:00 前 300° 15 节，之后 280° 10 节，能见度 10 公里以上，云底 1,500 英尺）。济州国际机场今日运航计划 '
                    '505 班（国内线 426、国际线 79；预约 8 万 8,373 人）。11:28 报道时点今天没有取消航班、正常运作（国民日报）；10:00 时点的统计为 294 班出发中 2 班取消、42 '
                    '班延误（韩国日报）。25 日 131 班、26 日 26 班共 157 班取消，6 班备降。',
                  ],
                  [
                   '封闭路段・汉拏山步道・出发前确认',
                   '08:07 时点，1100 道路、5・16 道路、第 1 山麓道路（全段）所有车辆禁止通行；第 2 '
                    '山麓道路大型车禁止通行，小型车需冬季装备。繁荣路、和平路、汉昌路、南朝路、榧子林路、西成路、明林路、尖端路的小型车也需冬季装备。汉拏山 7 条步道全面封闭。地图上的 109 '
                    '处照常。前往机场前请先向航空公司与机场官方渠道确认。来源：气象厅 weather.go.kr・韩国机场公社 航空气象 amo.go.kr。',
                  ],
                 ],
                ],
                'es': [
                 'Jeju: aviso de nevada intensa y vuelos — actualizado 27 dic, 21:45 KST',
                 [
                  [
                   'Levantado el aviso de nevada intensa de Seogwipo este y sur a las 16:00 (KMA 12-312) — quedan tres '
                    'distritos en aviso',
                   'La agencia meteorológica de Corea (KMA, aviso especial 12-312, emitido el 27 de diciembre de 2026 a las '
                    '16:00, efectivo 16:00) levantó a las 16:00 el aviso de nevada intensa de Jeju (sur de Seogwipo, este de '
                    'Seogwipo). Los avisos de nevada intensa siguen para tres distritos: la zona alta de Jeju, la zona media '
                    'de la ciudad de Jeju y la zona media de Seogwipo. Antes, a las 14:00 (KMA, aviso especial 12-306) se '
                    'levantó para el oeste y el norte de la ciudad de Jeju y el oeste de Seogwipo, y a las 12:00 (KMA, aviso '
                    'especial 12-303) la alerta de nevada intensa de la zona alta de Jeju bajó a aviso de nevada intensa y se '
                    'levantó el aviso de viento fuerte en toda la isla de Jeju (islas Chuja, oeste, norte, este y zona media '
                    'de la ciudad de Jeju, oeste de Seogwipo); no queda ningún aviso de viento fuerte en tierra de Jeju. '
                    'Nieve nueva más espesa del 25 al 27 de diciembre a las 08:00 (KMA): Sajebi 28,8 cm, Samgakbong 27,9 cm, '
                    'Pyoseon 9,9 cm y Hannam 9,0 cm. La nieve cae en Jeju hasta la noche y en la zona alta hasta el amanecer '
                    'del 28 de diciembre; el pronóstico de la KMA de las 11:00 suma 2–7 cm en la franja media y 1–5 cm en la '
                    'costa hasta bien entrada la noche, y 5–15 cm en la zona alta hasta el amanecer del 28 de diciembre.',
                  ],
                  [
                   'El mar: aguas exteriores intermedias del sureste se levantan a las 13:00',
                   'El aviso de viento y oleaje para las aguas exteriores intermedias del sureste se levanta a las 13:00 '
                    '(KMA 12-303). Los avisos de viento y oleaje siguen en las aguas de Jeju, con levantamiento previsto el '
                    '28 de diciembre: a última hora de la tarde (15:00–18:00) en la mayoría, incluidas las aguas exteriores '
                    'del sureste y del suroeste.',
                  ],
                  [
                   'Aeropuerto Internacional de Jeju a las 21:00 y vuelos de hoy',
                   'La estación meteorológica del aeropuerto a las 21:00 registraba lluvia, 5,4 °C (sensación 1,9 °C), '
                    'viento nornoroeste de 12 nudos, visibilidad superior a 10 km, techo de 3.000 pies y 1,4 mm de '
                    'precipitación hoy. Avisos aeronáuticos en vigor: cizalladura en despegue y aterrizaje del 25 de '
                    'diciembre a las 12:00 al 28 de diciembre a las 00:00, y aviso de viento fuerte del 27 de diciembre a las '
                    '15:19 al 28 de diciembre a las 00:00. El pronóstico del aeropuerto da aguanieve de 22:00 a 23:00 (5 °C, '
                    'viento 300° 18 nudos, visibilidad 6.000 m, techo de 1.500 pies, viento cruzado L 14 nudos, variación '
                    'temporal) y nubosidad mayor desde las 00:00 del 28 de diciembre (300° 15 nudos hasta la 01:00, luego '
                    '280° 10 nudos; visibilidad superior a 10 km, techo de 1.500 pies). El aeropuerto de Jeju ha programado '
                    '505 vuelos hoy (426 nacionales, 79 internacionales; 88.373 pasajeros con reserva). Hasta el informe de '
                    'las 11:28 no se había cancelado ningún vuelo hoy y la operación era normal (Kookmin Ilbo); un recuento '
                    'anterior de las 10:00 contó 2 cancelaciones y 42 retrasos entre 294 salidas (Hankook Ilbo). Del 25 al 26 '
                    'de diciembre se cancelaron 157 vuelos (131 el 25 y 26 el 26) y 6 se desviaron.',
                  ],
                  [
                   'Carreteras cortadas, senderos del Hallasan y antes de salir',
                   'A las 08:07 estaban cerradas a todo vehículo la carretera 1100 (cruce de Eoseungsaeng a la intersección '
                    'de Gutamra), la 5·16 y la primera de Sanrok (todos sus tramos); la segunda de Sanrok está cerrada a '
                    'vehículos grandes y exige equipamiento de invierno a los coches, igual que las carreteras de '
                    'Byeongyeong, Pyeonghwa, Hanchang, Namjo, Bijarim, Seoseong, Myeongnim y Cheomdan. Los siete senderos del '
                    'Hallasan están cerrados. Los 109 lugares comprobados del mapa mantienen su horario normal. Consulta con '
                    'tu aerolínea y el canal oficial del aeropuerto antes de salir hacia el aeropuerto. Fuentes: KMA '
                    'weather.go.kr · meteorología aeroportuaria, Korea Airports Corporation amo.go.kr.',
                  ],
                 ],
                ],
               }

for _lang, _pair in JEJU_NOTICES.items():
    PAGES[_lang]['jeju_h'], PAGES[_lang]['jeju_rows'] = _pair

JEJU_SRC = {
            'en': [
             [
              'KMA special report',
              [
               '{src_short}',
               'KMA (weather.go.kr)',
               'https://www.weather.go.kr/w/special-report/list.do?stn=184',
               'special report 12-312, issued 16:00 on 27 December 2026 (effective 16:00) — heavy snow advisory lifted '
                'for Jeju Island (Seogwipo south, Seogwipo east); heavy snow advisories remain for the Jeju highlands, '
                'Jeju City mid-mountain and Seogwipo mid-mountain; special report 12-306, issued 14:00 (effective 14:00) '
                '— heavy snow advisory lifted for Jeju Island (Jeju City west, Jeju City north, Seogwipo west); special '
                'report 12-303, issued 12:00 (effective 12:00) — heavy snow warning for the Jeju highlands lowered to a '
                'heavy snow advisory, strong-wind advisory lifted for the Chuja Islands, Jeju City west, north, east and '
                'mid-mountain and Seogwipo west; wind-wave advisory lifted 13:00 for the south-east middle open sea; KMA '
                '11:00 forecast: further 2–7 cm mid-mountain and 1–5 cm coast to late tonight, 5–15 cm highlands to dawn '
                '28 Dec; deepest fresh snow 25–27 December 08:00 Sajebi 28.8 cm, Samgakbong 27.9, Pyoseon 9.9, Hannam 9.0',
              ],
             ],
             [
              'KAC airport weather',
              [
               '{src_short}',
               'Korea Airports Corporation (amo.go.kr)',
               'http://amo.go.kr/weather/airport.do?icaoCode=RKPC',
               'Jeju Airport weather 21:00 KST — rain, 5.4 °C (feels 1.9 °C), NNW 12 kt, visibility 10 km+, ceiling '
                '3,000 ft, daily precipitation 1.4 mm; airport warnings: take-off and landing windshear 25 Dec 12:00 – 28 '
                'Dec 00:00, strong wind 27 Dec 15:19 – 28 Dec 00:00; airport forecast: 22:00–23:00 sleet 5 °C, wind 300° '
                '18 kt, visibility 6,000 m, ceiling 1,500 ft, crosswind L 14 kt (temporarily variable); mostly cloudy '
                'from 00:00 on 28 Dec (300° 15 kt to 01:00, then 280° 10 kt; visibility 10 km+, ceiling 1,500 ft); 505 '
                'flights planned today (426 domestic, 79 international; 88,373 booked); Kookmin Ilbo 11:28: no '
                'cancellations today, normal operations; Hankook Ilbo 10:00: 2 cancellations, 42 delays among 294 '
                'departures; 25–26 Dec 157 cancelled, 6 diverted; Road 1100, 5·16 and 1st Sanrok closed, all seven '
                'Hallasan trails shut (08:07)',
              ],
             ],
            ],
            'ja': [
             [
              '気象庁 特報',
              [
               '{src_short}',
               '気象庁 (weather.go.kr)',
               'https://www.weather.go.kr/w/special-report/list.do?stn=184',
               '特報第12-312号、2026年12月27日16:00発表（発効16:00）— '
                '済州道（西帰浦市南部・東部）の大雪注意報を解除。大雪注意報は済州道山地・済州市中山間・西帰浦市中山間の3地域に残る。特報第12-306号、14:00発表（発効14:00）— '
                '済州道（済州市西部・北部、西帰浦市西部）の大雪注意報を解除。特報第12-303号、12:00発表（発効12:00）— '
                '済州道山地の大雪警報を大雪注意報に変更、楸子島・済州市西部・北部・東部・中山間・西帰浦市西部の強風注意報を解除、南海東部中間沖の風浪注意報を13:00に解除。気象庁11:00予報：今夜遅くまでに中山間2〜7c'
                'm・海岸1〜5cm、28日明け方までに山地5〜15cmの追加積雪。25日〜27日08:00の最深積雪 サジェビ28.8cm・サムガクボン27.9・ピョソン9.9・ハンナム9.0',
              ],
             ],
             [
              '空港公社 航空気象',
              [
               '{src_short}',
               '韓国空港公社 (amo.go.kr)',
               'http://amo.go.kr/weather/airport.do?icaoCode=RKPC',
               '済州空港の気象（21:00時点）— 雨、5.4℃（体感1.9℃）、北北西の風12ノット、視程10km以上、雲底3,000フィート、日降水量1.4mm。空港特報：離着陸双方向のウインドシア '
                '25日12:00〜28日00:00、強風 27日15:19〜28日00:00。空港予報：22:00〜23:00 '
                'みぞれ5℃・風300°18ノット・視程6,000m・雲底1,500フィート・左横風14ノット（一時的変動）、28日00:00以降は雲が多く（01:00までは300°15ノット、その後280°10ノット、視程1'
                '0km以上、雲底1,500フィート）。本日の運航計画505便（国内線426・国際線79、予約8万8373人）。国民日報 11:28：本日の欠航なし・通常運航。韓国日報 '
                '10:00：出発予定294便のうち2便欠航・42便遅延。25日131便・26日26便の計157便欠航、6便回航。1100道路・5・16道路・第1山麓道路は通行止め、漢拏山の7つの探勝路は全面閉鎖（08:07）',
              ],
             ],
            ],
            'tw': [
             [
              '氣象廳 特報',
              [
               '{src_short}',
               '氣象廳 (weather.go.kr)',
               'https://www.weather.go.kr/w/special-report/list.do?stn=184',
               '第 12-312 號特報，2026 年 12 月 27 日 16:00 發布（生效 16:00）— 解除濟州道（西歸浦市南部・東部）大雪注意報；大雪注意報剩濟州道山地、濟州市中山間、西歸浦市中山間 3 區。第 '
                '12-306 號特報，14:00 發布（生效 14:00）— 解除濟州道（濟州市西部・北部、西歸浦市西部）大雪注意報。第 12-303 號特報，12:00 發布（生效 12:00）— '
                '濟州道山地大雪警報降為大雪注意報、解除楸子島・濟州市西部・北部・東部・中山間・西歸浦市西部的強風注意報、南海東部中間外海風浪注意報 13:00 解除。氣象廳 11:00 預報：到今晚深夜中山間 2〜7 '
                '公分、海岸 1〜5 公分，到 28 日清晨山地 5〜15 公分。25 日至 27 日 08:00 最深積雪 Sajebi 28.8 公分・Samgakbong 27.9・Pyoseon 9.9・Hannam '
                '9.0',
              ],
             ],
             [
              '空港公社 航空氣象',
              [
               '{src_short}',
               '韓國空港公社 (amo.go.kr)',
               'http://amo.go.kr/weather/airport.do?icaoCode=RKPC',
               '濟州機場氣象（21:00 時點）— 雨、5.4°C（體感 1.9°C）、北北西風 12 節、能見度 10 公里以上、雲底 3,000 英尺、日降水 1.4 公釐。機場特報：起飛與降落雙向風切 25 日 '
                '12:00〜28 日 00:00、強風 27 日 15:19〜28 日 00:00。機場預報：22:00〜23:00 雨夾雪 5°C・風 300° 18 節・能見度 6,000 公尺・雲底 1,500 '
                '英尺・左側風 14 節（暫時性變動），28 日 00:00 起多雲（01:00 前 300° 15 節，之後 280° 10 節，能見度 10 公里以上，雲底 1,500 英尺）。今日運航計畫 505 '
                '班（國內線 426、國際線 79；預約 8 萬 8,373 人）。國民日報 11:28：今日無取消航班、正常運作。韓國日報 10:00：294 班出發中 2 班取消、42 班延誤。25 日 131 班・26 '
                '日 26 班共 157 班取消、6 班轉降。1100 道路・5・16 道路・第 1 山麓道路封閉，漢拏山 7 條步道全面封閉（08:07）',
              ],
             ],
            ],
            'cn': [
             [
              '气象厅 特报',
              [
               '{src_short}',
               '气象厅 (weather.go.kr)',
               'https://www.weather.go.kr/w/special-report/list.do?stn=184',
               '第 12-312 号特报，2026 年 12 月 27 日 16:00 发布（生效 16:00）— 解除济州道（西归浦市南部・东部）大雪注意报；大雪注意报剩济州道山地、济州市中山间、西归浦市中山间 3 区。第 '
                '12-306 号特报，14:00 发布（生效 14:00）— 解除济州道（济州市西部・北部、西归浦市西部）大雪注意报。第 12-303 号特报，12:00 发布（生效 12:00）— '
                '济州道山地大雪警报降为大雪注意报、解除楸子岛・济州市西部・北部・东部・中山间・西归浦市西部的强风注意报、南海东部中间外海风浪注意报 13:00 解除。气象厅 11:00 预报：到今晚深夜中山间 2〜7 '
                '厘米、海岸 1〜5 厘米，到 28 日清晨山地 5〜15 厘米。25 日至 27 日 08:00 最深积雪 Sajebi 28.8 厘米・Samgakbong 27.9・Pyoseon 9.9・Hannam '
                '9.0',
              ],
             ],
             [
              '机场公社 航空气象',
              [
               '{src_short}',
               '韩国机场公社 (amo.go.kr)',
               'http://amo.go.kr/weather/airport.do?icaoCode=RKPC',
               '济州机场气象（21:00 时点）— 雨、5.4°C（体感 1.9°C）、北北西风 12 节、能见度 10 公里以上、云底 3,000 英尺、日降水 1.4 毫米。机场特报：起飞与降落双向风切 25 日 '
                '12:00〜28 日 00:00、强风 27 日 15:19〜28 日 00:00。机场预报：22:00〜23:00 雨夹雪 5°C・风 300° 18 节・能见度 6,000 米・云底 1,500 '
                '英尺・左侧风 14 节（暂时性变动），28 日 00:00 起多云（01:00 前 300° 15 节，之后 280° 10 节，能见度 10 公里以上，云底 1,500 英尺）。今日运航计划 505 '
                '班（国内线 426、国际线 79；预约 8 万 8,373 人）。国民日报 11:28：今日无取消航班、正常运作。韩国日报 10:00：294 班出发中 2 班取消、42 班延误。25 日 131 班・26 '
                '日 26 班共 157 班取消，6 班备降。1100 道路・5・16 道路・第 1 山麓道路封闭，汉拏山 7 条步道全面封闭（08:07）',
              ],
             ],
            ],
            'es': [
             [
              'Aviso KMA',
              [
               '{src_short}',
               'KMA (weather.go.kr)',
               'https://www.weather.go.kr/w/special-report/list.do?stn=184',
               'aviso especial 12-312, emitido el 27 de diciembre de 2026 a las 16:00 (efectivo 16:00) — levantado el '
                'aviso de nevada intensa de Jeju (sur de Seogwipo, este de Seogwipo); siguen los avisos de nevada intensa '
                'para la zona alta de Jeju, la zona media de la ciudad de Jeju y la zona media de Seogwipo; aviso '
                'especial 12-306, emitido a las 14:00 (efectivo 14:00) — levantado el aviso de nevada intensa de Jeju '
                '(oeste, norte de la ciudad de Jeju y oeste de Seogwipo); aviso especial 12-303, emitido a las 12:00 '
                '(efectivo 12:00) — la alerta de nevada intensa de la zona alta de Jeju bajó a aviso, levantado el aviso '
                'de viento fuerte de las islas Chuja, oeste, norte, este y zona media de la ciudad de Jeju y oeste de '
                'Seogwipo; aviso de viento y oleaje levantado a las 13:00 para las aguas exteriores intermedias del '
                'sureste; pronóstico KMA de las 11:00: 2–7 cm más en la franja media y 1–5 cm en la costa hasta bien '
                'entrada la noche, 5–15 cm en la zona alta hasta el amanecer del 28; nieve nueva más espesa del 25 al 27 '
                'de diciembre a las 08:00 Sajebi 28,8 cm, Samgakbong 27,9, Pyoseon 9,9, Hannam 9,0',
              ],
             ],
             [
              'Meteorología aeroportuaria KAC',
              [
               '{src_short}',
               'Korea Airports Corporation (amo.go.kr)',
               'http://amo.go.kr/weather/airport.do?icaoCode=RKPC',
               'tiempo en el aeropuerto de Jeju a las 21:00 KST — lluvia, 5,4 °C (sensación 1,9 °C), NNO 12 nudos, '
                'visibilidad 10 km+, techo 3.000 pies, precipitación diaria 1,4 mm; avisos aeronáuticos: cizalladura en '
                'despegue y aterrizaje 25 dic 12:00 – 28 dic 00:00, viento fuerte 27 dic 15:19 – 28 dic 00:00; pronóstico '
                'del aeropuerto: 22:00–23:00 aguanieve 5 °C, viento 300° 18 nudos, visibilidad 6.000 m, techo 1.500 pies, '
                'viento cruzado L 14 nudos (variación temporal); nubosidad mayor desde las 00:00 del 28 dic (300° 15 '
                'nudos hasta la 01:00, luego 280° 10 nudos; visibilidad 10 km+, techo 1.500 pies); 505 vuelos programados '
                'hoy (426 nacionales, 79 internacionales; 88.373 reservados); Kookmin Ilbo 11:28: sin cancelaciones hoy, '
                'operación normal; Hankook Ilbo 10:00: 2 cancelaciones y 42 retrasos entre 294 salidas; 25–26 dic 157 '
                'cancelados, 6 desviados; carretera 1100, 5·16 y 1.ª de Sanrok cerradas, los siete senderos del Hallasan '
                'cerrados (08:07)',
              ],
             ],
            ],
           }

for _lang, _rows in JEJU_SRC.items():
    PAGES[_lang]['src'] = [list(_r) for _n, _r in _rows] + list(PAGES[_lang]['src'])
    DAY_COPY[_lang]['src'] = _rows + list(DAY_COPY[_lang]['src'])


# 19:10 KMA special report 12-319 (Gyeonggi Yangpyeong east, west), 19:20 12-320
# (Gangwon Hongcheon·Inje highlands) and 19:30 12-321 (heavy snow lifted for Seoul,
# Incheon Ganghwa·Yeongjong·north and Gyeonggi Gwangmyeong·Bucheon·Gimpo·Goyang·Suwon·south
# Paju).
# ---------------------------------------------------------------- 2026-12-27 14:30 / 15:00 / 15:30
# KMA special report 12-310 (issued 15:30) issued a heavy snow advisory for Incheon
# (southern Incheon, northern Incheon) at 15:30 — the mainland districts of Incheon
# city. On top of 12-308 (Ganghwa, 14:30), 12-309 (Gyeonggi Gimpo, Hwaseong, 15:00),
# 12-305 (Yeongjong, Ansan, 13:00), 12-304 (Ongjin, 12:10) and 12-302 (cold wave
# lifted, 10:00). Preliminary report 12-63 (10:00) lists Gyeonggi (Dongducheon, Yangju,
# Paju north-east, north-west, south) 15:00–18:00 and Gyeonggi (Yeoncheon, Pocheon,
# Gapyeong) and Gangwon (Cheorwon, Hwacheon) 18:00–24:00. Refresh or delete when it lifts.
METRO_NOTICES = {
                 'en': [
                  'Seoul, Incheon and Gyeonggi: no heavy snow advisory — Yangpyeong (east, west) lifted at 20:30 (KMA '
                   '12-323); the rest lifted at 19:30 (12-321); snow prelim tonight 18:00–24:00',
                  [
                   [
                    'Gyeonggi (Yangpyeong east, west) advisory lifted at 20:30 — KMA 12-323; no heavy snow advisory in Seoul, '
                     'Incheon or Gyeonggi; Cheorwon·Hwacheon advisory 20:00 — KMA 12-322',
                    "Korea's weather agency (KMA special report 12-323, issued 20:30 on 27 December 2026, effective 20:30) "
                     'lifted the heavy snow advisory at 20:30 for Gyeonggi (Yangpyeong east, Yangpyeong west). Earlier, '
                     'special report 12-321 (issued 19:30, effective 19:30) had lifted the heavy snow advisory for all of '
                     'Seoul (south-east, north-east, north-west and south-west Seoul), Incheon (Ganghwa, Yeongjong — the '
                     'Incheon International Airport area — and northern Incheon) and Gyeonggi (Gwangmyeong, Bucheon, Gimpo, '
                     'Goyang, Suwon, southern Paju), and special report 12-319 (issued 19:10) had issued the Yangpyeong '
                     'advisory at 19:10; 12-320 (19:20) issued one for Gangwon (Hongcheon and Inje highlands), 12-322 (20:00) '
                     'for Gangwon (Cheorwon, Hwacheon, Yanggu plain) and 12-324 (21:00) for Jeonbuk (Sunchang), outside the '
                     'regions this page tracks. The 21:00 warning table lists no heavy snow advisory in Seoul, Incheon or '
                     'Gyeonggi — the capital area is clear; heavy snow advisories remain for Gangwon (Hongcheon and Inje '
                     'highlands 19:20; Cheorwon, Hwacheon, Yanggu plain 20:00), Jeonbuk (Sunchang 21:00) and three Jeju '
                     'districts (Jeju highlands, Jeju City mid-mountain, Seogwipo mid-mountain). KMA weather information 12-71 '
                     '(issued 18:10) reported 24-hour fresh snow at 18:00 of 11.2 cm at Deokjeokbuk-ri (Ongjin), 6.4 cm at '
                     'Boleumdo (Ganghwa), 5.7 cm at Bupyeong (Incheon), 5.0 cm at Guro (Seoul) and 22.5 cm at Samgakbong '
                     '(Jeju); Yonhap at 19:21, quoting KMA observations at 19:00, gave Guro 5.7 cm, Dongjak 5.4 cm, Gwanak 5.1 '
                     'cm, Seocho 4.0 cm, Mapo 2.0 cm and Gwangjin 2.0 cm in Seoul. Snow or rain continues to early tomorrow '
                     'morning (00:00–06:00) in Jeju and to tomorrow morning (06:00–09:00) in the capital area, and the snow on '
                     'the ground can freeze overnight. A heavy snow preliminary advisory (KMA preliminary report 12-64, issued '
                     '18:00) remains for tonight 18:00–24:00 in Gyeonggi (Dongducheon, Yeoncheon, Pocheon, Gapyeong, Yangju, '
                     'north-east and north-west Paju); Cheorwon and Hwacheon left the preliminary list when raised to an '
                     'advisory at 20:00 (12-322).',
                   ],
                   [
                    'Afternoon and evening heavy snow advisories, 13:00–20:30 — all lifted',
                    'Before the 19:30 lift, heavy snow advisories were issued through the afternoon for Incheon (Yeongjong — '
                     'the Incheon International Airport area — and Gyeonggi Ansan) at 13:00 (12-305), Incheon (Ganghwa) at '
                     '14:30 (12-308), Gyeonggi (Gimpo, Hwaseong) at 15:00 (12-309), Incheon (southern Incheon, northern '
                     'Incheon) at 15:30 (12-310), Gyeonggi (Bucheon, Goyang, southern Paju) at 16:20 (12-313), Seoul '
                     '(south-west Seoul) and Gyeonggi (Gwangmyeong, Siheung) at 17:00 (12-314), Gyeonggi (Suwon) at 17:10 '
                     '(12-315) and Seoul (south-east, north-east and north-west Seoul) at 17:40 (12-316) — all of Seoul under '
                     'a heavy snow advisory. They were lifted for Incheon (Ongjin) and the five West Sea islands at 17:50 '
                     '(12-317), Gyeonggi (Ansan, Siheung, Hwaseong) and Incheon (southern Incheon) at 18:30 (12-318), and for '
                     'the rest — all of Seoul, Incheon (Ganghwa, Yeongjong, northern Incheon) and Gyeonggi (Gwangmyeong, '
                     'Bucheon, Gimpo, Goyang, Suwon, southern Paju) — at 19:30 (12-321). Gyeonggi (Yangpyeong east, west), '
                     'issued at 19:10 (12-319), was lifted at 20:30 (12-323) — no heavy snow advisory remains in Seoul, '
                     'Incheon or Gyeonggi.',
                   ],
                   [
                    'Cold-wave warning and advisory lifted — KMA 10:00 (12-302)',
                    "Korea's weather agency (KMA special report 12-302, issued 10:00 on 27 December 2026) lifted the cold "
                     'wave at 10:00: the cold-wave warning for Gyeonggi (Yeoncheon, Pocheon, Gapyeong, north-east and '
                     'north-west Paju) and the cold-wave advisory for Seoul (except south-east Seoul), Incheon (Ganghwa, '
                     'Yeongjong, northern Incheon) and Gyeonggi (Gwacheon, Ansan, Siheung, Gimpo, Dongducheon, Goyang, Yangju, '
                     'Uijeongbu, Guri, Namyangju, Gunpo, Uiwang, Hanam, Icheon, Anseong, Gwangju, southern Paju, Yongin '
                     'north-east, north-west and south, Yeoju south-east and west, Yangpyeong east and west). No cold-wave '
                     'advisory remains in Seoul, Incheon or Gyeonggi.',
                   ],
                   [
                    'Heavy snow preliminary advisory tonight 18:00–24:00 — KMA 12-64',
                    'A KMA preliminary special report (12-64, issued 18:00) gives a heavy snow preliminary advisory for '
                     'tonight (18:00–24:00) — a heads-up that a heavy snow advisory may follow, not yet an advisory: Gyeonggi '
                     '(Dongducheon, Yeoncheon, Pocheon, Gapyeong, Yangju, north-east and north-west Paju). Gangwon (Cheorwon, '
                     'Hwacheon) was on the list until it was raised to a heavy snow advisory at 20:00 (12-322). The earlier '
                     '12-63 report (10:00) had listed Dongducheon, Yangju and north-east and north-west Paju for the late '
                     'afternoon; KMA extended them to tonight. Gimpo and Ganghwa were raised to advisories earlier (12-309, '
                     '12-308), southern Paju at 16:20 (12-313), Yangpyeong (east, west) at 19:10 (12-319) — lifted again at '
                     '20:30 (12-323) — and the advisories that had covered Seoul, Incheon and Gyeonggi were all lifted by '
                     '20:30 (12-318 at 18:30, 12-321 at 19:30, 12-323 at 20:30). KMA expects rain or snow through tomorrow '
                     'morning across the central region, except the east coast of Gangwon.',
                   ],
                   [
                    'Also in the 10:00 report, and this morning’s cold',
                    'The same report 12-302 issued dry-air advisories for Gangwon and Gyeongbuk and lifts the wind-wave '
                     'advisory at 12:00. This morning at 06:00: Seoul −12.6 °C, Pocheon Idong −17.3 °C, Yeoncheon Sinseo −17.0 '
                     '°C, Paju Panmunjeom −16.6 °C, Suwon −11.1 °C, Incheon −10.9 °C. Temperatures return to near or above '
                     'normal tomorrow; pavements can still be icy today.',
                   ],
                   [
                    'Before you go out',
                    'The 109 checked places keep their normal Sunday hours. Seoul stays below freezing today, so dress warm. '
                     'At 21:00 no heavy snow advisory is in effect in Seoul, Incheon or Gyeonggi — the Yangpyeong (east, west) '
                     'advisory was lifted at 20:30 (KMA 12-323) — and a heavy snow preliminary advisory runs for tonight '
                     '18:00–24:00 in northern Gyeonggi (Dongducheon, Yeoncheon, Pocheon, Gapyeong, Yangju, north-east and '
                     'north-west Paju). Snow that fell through the afternoon can freeze overnight — watch for icy roads '
                     'tonight and tomorrow morning. Sources: KMA weather.go.kr (special reports 12-324, 12-323, 12-322, '
                     '12-321, 12-320, 12-319, 12-318, 12-317, 12-316, 12-315, 12-314, 12-313, 12-310, 12-309, 12-308, 12-305, '
                     '12-304 and 12-302, preliminary reports 12-64 and 12-63, weather information 12-71).',
                   ],
                  ],
                 ],
                 'ja': [
                  'ソウル・仁川・京畿：発効中の大雪注意報なし — 楊平（東部・西部）は20:30に解除（第12-323号）、残りは19:30に解除（第12-321号）／大雪予備特報は今夜18:00〜24:00',
                  [
                   [
                    '京畿道（楊平東部・西部）の大雪注意報を20:30に解除 — 気象庁 第12-323号／ソウル・仁川・京畿道に発効中の大雪注意報なし（鉄原・華川は20:00に大雪注意報 — 第12-322号）',
                    '韓国気象庁（KMA '
                     '特報第12-323号、2026年12月27日20:30発表・20:30発効）は20:30、京畿道（楊平東部・楊平西部）の大雪注意報を解除しました。先に特報第12-321号（19:30発表・19:30発効）がソ'
                     'ウル全域（ソウル南東部・北東部・北西部・南西部）、仁川（江華・仁川永宗＝仁川国際空港一帯・仁川北部）、京畿道（光明・富川・金浦・高陽・水原・坡州南部）の大雪注意報を19:30に解除し、特報第12-319号（1'
                     '9:10発表）が19:10に京畿道（楊平東部・楊平西部）に大雪注意報を発表していました。特報第12-320号（19:20）は江原道（洪川山間・麟蹄山間）、第12-322号（20:00）は江原道（鉄原・華川・楊'
                     '口平地）、第12-324号（21:00）は全北（淳昌）に発表しました（このページの対象地域外）。21:00の特報発効状況表にソウル・仁川・京畿道の大雪注意報はありません（首都圏0地域）。大雪注意報は江原道（洪'
                     '川山間・麟蹄山間19:20、鉄原・華川・楊口平地20:00）、全北（淳昌21:00）、済州道の3地域（済州道山地・済州市中山間・西帰浦市中山間）に残ります。気象庁の気象情報第12-71号（18:10発表）の1'
                     '8:00現在の24時間新積雪は徳積北里（甕津）11.2cm、乶音島（江華）6.4cm、富平（仁川）5.7cm、九老（ソウル）5.0cm、三角峰（済州）22.5cmでした。聯合ニュースが19:21に伝えた気象庁'
                     'の19:00観測では、ソウルの積雪は九老5.7cm、銅雀5.4cm、冠岳5.1cm、瑞草4.0cm、麻浦2.0cm、広津2.0cmです。雪か雨は済州道で明日未明（00:00〜06:00）まで、首都圏で明日朝（'
                     '06:00〜09:00）まで続き、積もった雪が夜間に凍ることがあります。大雪予備特報（KMA '
                     '予備特報第12-64号、18:00発表）は今夜18:00〜24:00、京畿道（東豆川・漣川・抱川・加平・楊州・坡州北東部・北西部）に出たままです（鉄原・華川は20:00の大雪注意報に格上げされ予備特報から外れ'
                     'ました）。',
                   ],
                   [
                    '午後〜夜に出た大雪注意報（13:00〜20:30）— すべて解除済み',
                    '19:30の解除の前、午後には次の地域に大雪注意報が発表されていました：13:00 仁川（仁川永宗＝仁川国際空港一帯）・京畿道（安山）（第12-305号）、14:30 '
                     '仁川（江華）（第12-308号）、15:00 京畿道（金浦・華城）（第12-309号）、15:30 仁川（仁川南部・仁川北部）（第12-310号）、16:20 '
                     '京畿道（富川・高陽・坡州南部）（第12-313号）、17:00 ソウル（ソウル南西部）・京畿道（光明・始興）（第12-314号）、17:10 京畿道（水原）（第12-315号）、17:40 '
                     'ソウル（ソウル南東部・北東部・北西部）（第12-316号）— '
                     'ソウルは全域が大雪注意報になりました。これらは仁川（甕津）と西海5島が17:50（第12-317号）、京畿道（安山・始興・華城）と仁川（仁川南部）が18:30（第12-318号）、残りすべて — '
                     'ソウル全域、仁川（江華・仁川永宗・仁川北部）、京畿道（光明・富川・金浦・高陽・水原・坡州南部）— が19:30（第12-321号）に解除され、楊平東部・西部は20:30（第12-323号）に解除されました — '
                     'ソウル・仁川・京畿道に大雪注意報は残っていません。',
                   ],
                   [
                    '寒波警報・注意報の解除（気象庁 10:00）',
                    '韓国気象庁（KMA '
                     '特報第12-302号、2026年12月27日10:00発表）は10:00、寒波特報を解除しました：京畿道（漣川・抱川・加平・坡州北東部・北西部）の寒波警報と、ソウル（ソウル東南部を除く）、仁川（江華・仁川永宗'
                     '・仁川北部）、京畿道（果川・安山・始興・金浦・東豆川・高陽・楊州・議政府・九里・南楊州・軍浦・義王・河南・利川・安城・広州・坡州南部・龍仁北東部・北西部・南部・驪州東南部・西部・楊平東部・西部）の寒波注意報。'
                     'ソウル・仁川・京畿に寒波特報は残っていません。',
                   ],
                   [
                    '大雪予備特報：今夜18:00〜24:00 — 気象庁 第12-64号',
                    'KMA '
                     'の予備特報（第12-64号、18:00発表）は大雪予備特報を出しています（大雪注意報につながる可能性の事前情報で、まだ注意報ではありません）：12月27日夜（18:00〜24:00）京畿道（東豆川・漣川・抱川'
                     '・加平・楊州・坡州北東部・北西部）。江原道（鉄原・華川）は20:00の大雪注意報（第12-322号）に格上げされ、予備特報から外れました。10:00の第12-63号では東豆川・楊州・坡州北東部・北西部が遅い午'
                     '後とされていましたが、今夜に延長されました。金浦と江華はその後大雪注意報に格上げされ（第12-309号・第12-308号）、坡州南部も16:20に格上げされました（第12-313号）。楊平東部・西部は19:1'
                     '0に大雪注意報になり（第12-319号）、20:30に解除されました（第12-323号）。ソウル・仁川・京畿道に出ていた大雪注意報は20:30までにすべて解除されました（18:30に第12-318号、19:3'
                     '0に第12-321号、20:30に第12-323号）。気象庁は明日の朝にかけて、中部地方（江原道東海岸を除く）で雨か雪が降ると見込んでいます。',
                   ],
                   [
                    '同じ通報のほかの内容と今朝の寒さ',
                    '同じ第12-302号は江原道・慶尚北道に乾燥注意報を発表し、風浪注意報は12:00に解除されます。今朝06:00の最低気温：ソウル−12.6℃、抱川・二東−17.3℃、漣川・新西−17.0℃、坡州・板門店−1'
                     '6.6℃、水原−11.1℃、仁川−10.9℃。明日は平年並みか平年より高くなる見込みで、今日は一日を通して路面が凍ることがあります。',
                   ],
                   [
                    '出かける前に',
                    '確認済み109か所は通常の日曜営業のままです。ソウルは今日一日氷点下なので、暖かくして出かけてください。21:00現在、ソウル・仁川・京畿道に大雪注意報はありません（楊平東部・西部は20:30に解除、第12-'
                     '323号）。今夜18:00〜24:00は京畿北部（東豆川・漣川・抱川・加平・楊州・坡州北東部・北西部）に大雪予備特報が出ています。午後から積もった雪は夜間に凍ることがあるので、今夜と明日朝の路面に注意してくだ'
                     'さい。出典：気象庁 '
                     'weather.go.kr（特報第12-324号・第12-323号・第12-322号・第12-321号・第12-320号・第12-319号・第12-318号・第12-317号・第12-316号・第12-315'
                     '号・第12-314号・第12-313号・第12-310号・第12-309号・第12-308号・第12-305号・第12-304号・第12-302号、予備特報第12-64号・第12-63号、気象情報第12-71'
                     '号）。',
                   ],
                  ],
                 ],
                 'tw': [
                  '首爾・仁川・京畿：無生效中的大雪注意報 — 楊平（東部・西部）20:30 解除（第 12-323 號），其餘 19:30 解除（第 12-321 號）／大雪預備特報今晚 18:00〜24:00',
                  [
                   [
                    '20:30 解除京畿道（楊平東部・西部）大雪注意報 — 氣象廳第 12-323 號／首爾・仁川・京畿道無生效中的大雪注意報（鐵原・華川 20:00 發布大雪注意報 — 第 12-322 號）',
                    '韓國氣象廳（KMA 第 12-323 號特報，2026 年 12 月 27 日 20:30 發布、20:30 生效）於 20:30 解除京畿道（楊平東部、楊平西部）的大雪注意報。先前的第 12-321 '
                     '號特報（19:30 發布、19:30 生效）已於 19:30 '
                     '解除首爾全境（首爾東南部、東北部、西北部、西南部）、仁川（江華、仁川永宗＝仁川國際機場一帶、仁川北部）與京畿道（光明、富川、金浦、高陽、水原、坡州南部）的大雪注意報，第 12-319 號特報（19:10 '
                     '發布）於 19:10 對京畿道（楊平東部、楊平西部）發布大雪注意報。第 12-320 號（19:20）對江原道（洪川山區、麟蹄山區）、第 12-322 號（20:00）對江原道（鐵原、華川、楊口平地）、第 '
                     '12-324 號（21:00）對全北（淳昌）發布（不在本頁追蹤範圍）。21:00 的特報生效現況表上首爾、仁川、京畿道已無大雪注意報（首都圈 0 處）；大雪注意報剩江原道（洪川山區、麟蹄山區 '
                     '19:20；鐵原、華川、楊口平地 20:00）、全北（淳昌 21:00）、濟州道 3 區（濟州道山地、濟州市中山間、西歸浦市中山間）。氣象廳氣象資訊第 12-71 號（18:10 發布）的 18:00 現在 '
                     '24 小時新積雪：德積北里（甕津）11.2 公分、乶音島（江華）6.4 公分、富平（仁川）5.7 公分、九老（首爾）5.0 公分、三角峰（濟州）22.5 公分。聯合新聞 19:21 引述氣象廳 19:00 '
                     '觀測，首爾積雪九老 5.7 公分、銅雀 5.4 公分、冠岳 5.1 公分、瑞草 4.0 公分、麻浦 2.0 公分、廣津 2.0 '
                     '公分。濟州道雨雪到明晨（00:00〜06:00）、首都圈到明天早上（06:00〜09:00），積雪夜間可能結冰。大雪預備特報（KMA 預備特報第 12-64 號，18:00 發布）仍在今晚 '
                     '18:00〜24:00 的京畿道（東豆川、漣川、抱川、加平、楊州、坡州東北部・西北部）（鐵原、華川已於 20:00 升為大雪注意報，從預備特報移除）。',
                   ],
                   [
                    '午後至夜間發布的大雪注意報（13:00〜20:30）— 全部已解除',
                    '19:30 解除之前，午後的大雪注意報依序為：13:00 仁川（仁川永宗＝仁川國際機場一帶）、京畿道（安山）（第 12-305 號）；14:30 仁川（江華）（第 12-308 號）；15:00 '
                     '京畿道（金浦、華城）（第 12-309 號）；15:30 仁川（仁川南部、仁川北部）（第 12-310 號）；16:20 京畿道（富川、高陽、坡州南部）（第 12-313 號）；17:00 '
                     '首爾（首爾西南部）、京畿道（光明、始興）（第 12-314 號）；17:10 京畿道（水原）（第 12-315 號）；17:40 首爾（首爾東南部、東北部、西北部）（第 12-316 號）— '
                     '首爾全境都曾在大雪注意報之下。之後仁川（甕津）與西海五島 17:50 解除（第 12-317 號），京畿道（安山、始興、華城）與仁川（仁川南部）18:30 解除（第 12-318 號），其餘全部 — '
                     '首爾全境、仁川（江華、仁川永宗、仁川北部）、京畿道（光明、富川、金浦、高陽、水原、坡州南部）— 於 19:30 解除（第 12-321 號），楊平東部・西部於 20:30 解除（第 12-323 號）— '
                     '首爾、仁川、京畿道已無大雪注意報。',
                   ],
                   [
                    '寒流警報・注意報解除（氣象廳 10:00）',
                    '韓國氣象廳（KMA 第 12-302 號特報，2026 年 12 月 27 日 10:00 發布）於 10:00 '
                     '解除寒流特報：京畿道（漣川、抱川、加平、坡州東北部・西北部）的寒流警報，以及首爾（首爾東南部除外）、仁川（江華、仁川永宗、仁川北部）、京畿道（果川、安山、始興、金浦、東豆川、高陽、楊州、議政府、九里、南楊州、'
                     '軍浦、義王、河南、利川、安城、廣州、坡州南部、龍仁東北部・西北部・南部、驪州東南部・西部、楊平東部・西部）的寒流注意報。首爾、仁川、京畿已無寒流特報。',
                   ],
                   [
                    '大雪預備特報：今晚 18:00〜24:00 — 氣象廳第 12-64 號',
                    'KMA 預備特報（第 12-64 號，18:00 發布）發布大雪預備特報（可能接著發布大雪注意報的事前通知，還不是注意報）：12 月 27 '
                     '日夜間（18:00〜24:00）京畿道（東豆川、漣川、抱川、加平、楊州、坡州東北部・西北部）。江原道（鐵原、華川）於 20:00 升為大雪注意報（第 12-322 號），從預備特報移除。原第 12-63 '
                     '號（10:00）把東豆川、楊州、坡州東北部・西北部排在午後晚些，已延長至今晚。金浦與江華之後已分別升級為大雪注意報（第 12-309 號、第 12-308 號），坡州南部也在 16:20 升級（第 '
                     '12-313 號）。楊平東部・西部於 19:10 發布大雪注意報（第 12-319 號），已於 20:30 解除（第 12-323 號）。首爾、仁川、京畿道的大雪注意報已於 20:30 前全部解除（18:30 '
                     '第 12-318 號、19:30 第 12-321 號、20:30 第 12-323 號）。氣象廳預估到明天早上，中部地方（江原道東海岸除外）會下雨或雪。',
                   ],
                   [
                    '同一份特報的其他內容與今晨低溫',
                    '同一份第 12-302 號對江原道與慶尚北道發布乾燥注意報，風浪注意報於 12:00 解除。今晨 06:00 最低氣溫：首爾 −12.6°C、抱川二東 −17.3°C、漣川新西 −17.0°C、坡州板門店 '
                     '−16.6°C、水原 −11.1°C、仁川 −10.9°C。明天接近或高於平年，今天整天路面可能結冰。',
                   ],
                   [
                    '出門前',
                    '已核對的 109 處照常週日營業。首爾今天整天在冰點以下，請穿暖。21:00 現在首爾、仁川、京畿道已無大雪注意報（楊平東部・西部已於 20:30 解除，第 12-323 號）。今晚 18:00〜24:00 '
                     '京畿北部（東豆川、漣川、抱川、加平、楊州、坡州東北部・西北部）有大雪預備特報。午後落下的積雪夜間可能結冰，今晚與明早開車請注意路面。來源：氣象廳 weather.go.kr（第 12-324 號、第 '
                     '12-323 號、第 12-322 號、第 12-321 號、第 12-320 號、第 12-319 號、第 12-318 號、第 12-317 號、第 12-316 號、第 12-315 號、第 '
                     '12-314 號、第 12-313 號、第 12-310 號、第 12-309 號、第 12-308 號、第 12-305 號、第 12-304 號、第 12-302 號、預備特報第 12-64 號・第 '
                     '12-63 號、氣象資訊第 12-71 號）。',
                   ],
                  ],
                 ],
                 'cn': [
                  '首尔・仁川・京畿：无生效中的大雪注意报 — 杨平（东部・西部）20:30 解除（第 12-323 号），其余 19:30 解除（第 12-321 号）／大雪预备特报今晚 18:00〜24:00',
                  [
                   [
                    '20:30 解除京畿道（杨平东部・西部）大雪注意报 — 气象厅第 12-323 号／首尔・仁川・京畿道无生效中的大雪注意报（铁原・华川 20:00 发布大雪注意报 — 第 12-322 号）',
                    '韩国气象厅（KMA 第 12-323 号特报，2026 年 12 月 27 日 20:30 发布、20:30 生效）于 20:30 解除京畿道（杨平东部、杨平西部）的大雪注意报。先前的第 12-321 '
                     '号特报（19:30 发布、19:30 生效）已于 19:30 '
                     '解除首尔全境（首尔东南部、东北部、西北部、西南部）、仁川（江华、仁川永宗＝仁川国际机场一带、仁川北部）与京畿道（光明、富川、金浦、高阳、水原、坡州南部）的大雪注意报，第 12-319 号特报（19:10 '
                     '发布）于 19:10 对京畿道（杨平东部、杨平西部）发布大雪注意报。第 12-320 号（19:20）对江原道（洪川山区、麟蹄山区）、第 12-322 号（20:00）对江原道（铁原、华川、杨口平地）、第 '
                     '12-324 号（21:00）对全北（淳昌）发布（不在本页追踪范围）。21:00 的特报生效现况表上首尔、仁川、京畿道已无大雪注意报（首都圈 0 处）；大雪注意报剩江原道（洪川山区、麟蹄山区 '
                     '19:20；铁原、华川、杨口平地 20:00）、全北（淳昌 21:00）、济州道 3 区（济州道山地、济州市中山间、西归浦市中山间）。气象厅气象信息第 12-71 号（18:10 发布）的 18:00 现在 '
                     '24 小时新积雪：德积北里（瓮津）11.2 厘米、乶音岛（江华）6.4 厘米、富平（仁川）5.7 厘米、九老（首尔）5.0 厘米、三角峰（济州）22.5 厘米。联合新闻 19:21 引述气象厅 19:00 '
                     '观测，首尔积雪九老 5.7 厘米、铜雀 5.4 厘米、冠岳 5.1 厘米、瑞草 4.0 厘米、麻浦 2.0 厘米、广津 2.0 '
                     '厘米。济州道雨雪到明晨（00:00〜06:00）、首都圈到明天早上（06:00〜09:00），积雪夜间可能结冰。大雪预备特报（KMA 预备特报第 12-64 号，18:00 发布）仍在今晚 '
                     '18:00〜24:00 的京畿道（东豆川、涟川、抱川、加平、杨州、坡州东北部・西北部）（铁原、华川已于 20:00 升为大雪注意报，从预备特报移除）。',
                   ],
                   [
                    '午后至夜间发布的大雪注意报（13:00〜20:30）— 全部已解除',
                    '19:30 解除之前，午后的大雪注意报依序为：13:00 仁川（仁川永宗＝仁川国际机场一带）、京畿道（安山）（第 12-305 号）；14:30 仁川（江华）（第 12-308 号）；15:00 '
                     '京畿道（金浦、华城）（第 12-309 号）；15:30 仁川（仁川南部、仁川北部）（第 12-310 号）；16:20 京畿道（富川、高阳、坡州南部）（第 12-313 号）；17:00 '
                     '首尔（首尔西南部）、京畿道（光明、始兴）（第 12-314 号）；17:10 京畿道（水原）（第 12-315 号）；17:40 首尔（首尔东南部、东北部、西北部）（第 12-316 号）— '
                     '首尔全境都曾在大雪注意报之下。之后仁川（瓮津）与西海五岛 17:50 解除（第 12-317 号），京畿道（安山、始兴、华城）与仁川（仁川南部）18:30 解除（第 12-318 号），其余全部 — '
                     '首尔全境、仁川（江华、仁川永宗、仁川北部）、京畿道（光明、富川、金浦、高阳、水原、坡州南部）— 于 19:30 解除（第 12-321 号），杨平东部・西部于 20:30 解除（第 12-323 号）— '
                     '首尔、仁川、京畿道已无大雪注意报。',
                   ],
                   [
                    '寒流警报・注意报解除（气象厅 10:00）',
                    '韩国气象厅（KMA 第 12-302 号特报，2026 年 12 月 27 日 10:00 发布）于 10:00 '
                     '解除寒流特报：京畿道（涟川、抱川、加平、坡州东北部・西北部）的寒流警报，以及首尔（首尔东南部除外）、仁川（江华、仁川永宗、仁川北部）、京畿道（果川、安山、始兴、金浦、东豆川、高阳、杨州、议政府、九里、南杨州、'
                     '军浦、义王、河南、利川、安城、广州、坡州南部、龙仁东北部・西北部・南部、骊州东南部・西部、杨平东部・西部）的寒流注意报。首尔、仁川、京畿已无寒流特报。',
                   ],
                   [
                    '大雪预备特报：今晚 18:00〜24:00 — 气象厅第 12-64 号',
                    'KMA 预备特报（第 12-64 号，18:00 发布）发布大雪预备特报（可能接着发布大雪注意报的事前通知，还不是注意报）：12 月 27 '
                     '日夜间（18:00〜24:00）京畿道（东豆川、涟川、抱川、加平、杨州、坡州东北部・西北部）。江原道（铁原、华川）于 20:00 升为大雪注意报（第 12-322 号），从预备特报移除。原第 12-63 '
                     '号（10:00）把东豆川、杨州、坡州东北部・西北部排在午后晚些，已延长至今晚。金浦与江华之后已分别升级为大雪注意报（第 12-309 号、第 12-308 号），坡州南部也在 16:20 升级（第 '
                     '12-313 号）。杨平东部・西部于 19:10 发布大雪注意报（第 12-319 号），已于 20:30 解除（第 12-323 号）。首尔、仁川、京畿道的大雪注意报已于 20:30 前全部解除（18:30 '
                     '第 12-318 号、19:30 第 12-321 号、20:30 第 12-323 号）。气象厅预估到明天早上，中部地方（江原道东海岸除外）会下雨或雪。',
                   ],
                   [
                    '同一份特报的其他内容与今晨低温',
                    '同一份第 12-302 号对江原道与庆尚北道发布干燥注意报，风浪注意报于 12:00 解除。今晨 06:00 最低气温：首尔 −12.6°C、抱川二东 −17.3°C、涟川新西 −17.0°C、坡州板门店 '
                     '−16.6°C、水原 −11.1°C、仁川 −10.9°C。明天接近或高于平年，今天整天路面可能结冰。',
                   ],
                   [
                    '出门前',
                    '已核对的 109 处照常周日营业。首尔今天整天在冰点以下，请穿暖。21:00 现在首尔、仁川、京畿道已无大雪注意报（杨平东部・西部已于 20:30 解除，第 12-323 号）。今晚 18:00〜24:00 '
                     '京畿北部（东豆川、涟川、抱川、加平、杨州、坡州东北部・西北部）有大雪预备特报。午后落下的积雪夜间可能结冰，今晚与明早开车请注意路面。来源：气象厅 weather.go.kr（第 12-324 号、第 '
                     '12-323 号、第 12-322 号、第 12-321 号、第 12-320 号、第 12-319 号、第 12-318 号、第 12-317 号、第 12-316 号、第 12-315 号、第 '
                     '12-314 号、第 12-313 号、第 12-310 号、第 12-309 号、第 12-308 号、第 12-305 号、第 12-304 号、第 12-302 号、预备特报第 12-64 号・第 '
                     '12-63 号、气象信息第 12-71 号）。',
                   ],
                  ],
                 ],
                 'es': [
                  'Seúl, Incheon y Gyeonggi: sin aviso de nevada intensa — Yangpyeong (este, oeste) levantado a las 20:30 '
                   '(KMA 12-323); el resto, a las 19:30 (12-321); aviso preliminar de nieve esta noche 18:00–24:00',
                  [
                   [
                    'Aviso de Gyeonggi (Yangpyeong este, oeste) levantado a las 20:30 — KMA 12-323; sin aviso de nevada '
                     'intensa en Seúl, Incheon ni Gyeonggi; aviso para Cheorwon·Hwacheon a las 20:00 — KMA 12-322',
                    'La agencia meteorológica de Corea (KMA, aviso especial 12-323, emitido el 27 de diciembre de 2026 a las '
                     '20:30, efectivo 20:30) levantó a las 20:30 el aviso de nevada intensa de Gyeonggi (Yangpyeong este, '
                     'Yangpyeong oeste). Antes, el aviso especial 12-321 (emitido a las 19:30, efectivo 19:30) había levantado '
                     'a las 19:30 el aviso de toda Seúl (sureste, noreste, noroeste y suroeste de Seúl), Incheon (Ganghwa, '
                     'Yeongjong — la zona del Aeropuerto Internacional de Incheon — y norte de Incheon) y Gyeonggi '
                     '(Gwangmyeong, Bucheon, Gimpo, Goyang, Suwon, sur de Paju), y el aviso especial 12-319 (emitido a las '
                     '19:10) había emitido a las 19:10 el de Yangpyeong; el 12-320 (19:20) emitió uno para Gangwon (sierra de '
                     'Hongcheon y de Inje), el 12-322 (20:00) para Gangwon (Cheorwon, Hwacheon, llanura de Yanggu) y el 12-324 '
                     '(21:00) para Jeonbuk (Sunchang), fuera de las regiones que sigue esta página. El cuadro de avisos de las '
                     '21:00 no recoge aviso de nevada intensa en Seúl, Incheon ni Gyeonggi (área capitalina: 0); siguen para '
                     'Gangwon (sierra de Hongcheon y de Inje 19:20; Cheorwon, Hwacheon, llanura de Yanggu 20:00), Jeonbuk '
                     '(Sunchang 21:00) y tres distritos de Jeju (zona alta de Jeju, zona media de la ciudad de Jeju, zona '
                     'media de Seogwipo). La información meteorológica 12-71 de la KMA (emitida a las 18:10) da la nieve nueva '
                     'en 24 horas a las 18:00: 11,2 cm en Deokjeokbuk-ri (Ongjin), 6,4 cm en Boleumdo (Ganghwa), 5,7 cm en '
                     'Bupyeong (Incheon), 5,0 cm en Guro (Seúl) y 22,5 cm en Samgakbong (Jeju); Yonhap a las 19:21, con las '
                     'lecturas de la KMA de las 19:00, da en Seúl Guro 5,7 cm, Dongjak 5,4 cm, Gwanak 5,1 cm, Seocho 4,0 cm, '
                     'Mapo 2,0 cm y Gwangjin 2,0 cm. La lluvia o nieve sigue hasta la madrugada (00:00–06:00) en Jeju y hasta '
                     'mañana por la mañana (06:00–09:00) en el área capitalina, y la nieve puede helarse durante la noche. El '
                     'aviso preliminar de nevada intensa (aviso preliminar 12-64 de la KMA, emitido a las 18:00) sigue para '
                     'esta noche 18:00–24:00 en Gyeonggi (Dongducheon, Yeoncheon, Pocheon, Gapyeong, Yangju, noreste y '
                     'noroeste de Paju); Cheorwon y Hwacheon salieron de la lista al pasar a aviso a las 20:00 (12-322).',
                   ],
                   [
                    'Avisos de nevada intensa de la tarde y la noche (13:00–20:30) — todos levantados',
                    'Antes del levantamiento de las 19:30, durante la tarde se emitieron avisos de nevada intensa para '
                     'Incheon (Yeongjong — la zona del Aeropuerto Internacional de Incheon — y Gyeonggi Ansan) a las 13:00 '
                     '(12-305), Incheon (Ganghwa) a las 14:30 (12-308), Gyeonggi (Gimpo, Hwaseong) a las 15:00 (12-309), '
                     'Incheon (sur de Incheon, norte de Incheon) a las 15:30 (12-310), Gyeonggi (Bucheon, Goyang, sur de Paju) '
                     'a las 16:20 (12-313), Seúl (suroeste de Seúl) y Gyeonggi (Gwangmyeong, Siheung) a las 17:00 (12-314), '
                     'Gyeonggi (Suwon) a las 17:10 (12-315) y Seúl (sureste, noreste y noroeste de Seúl) a las 17:40 (12-316) '
                     '— toda Seúl bajo aviso de nevada intensa. Se levantaron para Incheon (Ongjin) y las cinco islas del Mar '
                     'Occidental a las 17:50 (12-317), Gyeonggi (Ansan, Siheung, Hwaseong) y sur de Incheon a las 18:30 '
                     '(12-318) y para el resto — toda Seúl, Incheon (Ganghwa, Yeongjong, norte de Incheon) y Gyeonggi '
                     '(Gwangmyeong, Bucheon, Gimpo, Goyang, Suwon, sur de Paju) — a las 19:30 (12-321); Gyeonggi (Yangpyeong '
                     'este, oeste), emitido a las 19:10 (12-319), se levantó a las 20:30 (12-323) — no queda aviso de nevada '
                     'intensa en Seúl, Incheon ni Gyeonggi.',
                   ],
                   [
                    'Levantados el aviso de frío intenso y el de ola de frío (KMA, 10:00)',
                    'La agencia meteorológica de Corea (KMA, aviso especial 12-302, emitido el 27 de diciembre de 2026 a las '
                     '10:00) levantó la ola de frío a las 10:00: el aviso de frío intenso para Gyeonggi (Yeoncheon, Pocheon, '
                     'Gapyeong, noreste y noroeste de Paju) y el aviso de ola de frío para Seúl (salvo el sureste), Incheon '
                     '(Ganghwa, Yeongjong, norte de Incheon) y Gyeonggi (Gwacheon, Ansan, Siheung, Gimpo, Dongducheon, Goyang, '
                     'Yangju, Uijeongbu, Guri, Namyangju, Gunpo, Uiwang, Hanam, Icheon, Anseong, Gwangju, sur de Paju, '
                     'noreste, noroeste y sur de Yongin, sureste y oeste de Yeoju, este y oeste de Yangpyeong). No queda '
                     'ningún aviso de frío en Seúl, Incheon ni Gyeonggi.',
                   ],
                   [
                    'Aviso preliminar de nevada intensa para esta noche 18:00–24:00 — KMA 12-64',
                    'Un aviso preliminar de la KMA (12-64, emitido a las 18:00) anuncia nevada intensa para esta noche '
                     '(18:00–24:00): es un aviso previo, y el aviso de nevada intensa puede seguir; todavía no lo es. Gyeonggi '
                     '(Dongducheon, Yeoncheon, Pocheon, Gapyeong, Yangju, noreste y noroeste de Paju). Gangwon (Cheorwon, '
                     'Hwacheon) salió de la lista al pasar a aviso a las 20:00 (12-322). El aviso 12-63 (10:00) había puesto a '
                     'Dongducheon, Yangju y el noreste y noroeste de Paju en la franja de última hora de la tarde; la KMA los '
                     'ha extendido a esta noche. Gimpo y Ganghwa pasaron antes a aviso (12-309, 12-308), el sur de Paju a las '
                     '16:20 (12-313), Yangpyeong (este, oeste) a las 19:10 (12-319) — levantado a las 20:30 (12-323) —, y los '
                     'avisos que cubrían Seúl, Incheon y Gyeonggi se levantaron todos a más tardar a las 20:30 (12-318 a las '
                     '18:30, 12-321 a las 19:30, 12-323 a las 20:30). La KMA espera lluvia o nieve hasta mañana por la mañana '
                     'en la región central, salvo la costa este de Gangwon.',
                   ],
                   [
                    'También en el aviso de las 10:00 y el frío de esta mañana',
                    'El mismo aviso 12-302 emitió avisos de aire seco para Gangwon y Gyeongbuk y levanta el aviso de viento y '
                     'oleaje a las 12:00. Mínimas de esta mañana a las 06:00: Seúl −12,6 °C, Pocheon Idong −17,3 °C, Yeoncheon '
                     'Sinseo −17,0 °C, Paju Panmunjeom −16,6 °C, Suwon −11,1 °C, Incheon −10,9 °C. Mañana las temperaturas '
                     'vuelven a valores normales o algo superiores; hoy las aceras pueden seguir heladas.',
                   ],
                   [
                    'Antes de salir',
                    'Los 109 lugares comprobados mantienen su horario normal de domingo. Seúl sigue bajo cero todo el día: '
                     'abrígate. A las 21:00 no queda aviso de nevada intensa en Seúl, Incheon ni Gyeonggi (el de Yangpyeong '
                     'este, oeste se levantó a las 20:30, KMA 12-323), y un aviso preliminar de nevada intensa cubre esta '
                     'noche 18:00–24:00 el norte de Gyeonggi (Dongducheon, Yeoncheon, Pocheon, Gapyeong, Yangju, noreste y '
                     'noroeste de Paju). La nieve caída por la tarde puede helarse durante la noche: vigila la calzada esta '
                     'noche y mañana por la mañana. Fuentes: KMA weather.go.kr (avisos especiales 12-324, 12-323, 12-322, '
                     '12-321, 12-320, 12-319, 12-318, 12-317, 12-316, 12-315, 12-314, 12-313, 12-310, 12-309, 12-308, 12-305, '
                     '12-304 y 12-302, avisos preliminares 12-64 y 12-63, información meteorológica 12-71).',
                   ],
                  ],
                 ],
                }

for _lang, _pair in METRO_NOTICES.items():
    PAGES[_lang]['metro_h'], PAGES[_lang]['metro_rows'] = _pair

METRO_SRC = {
             'en': [
              [
               'KMA special report',
               [
                '{src_short}',
                'KMA (weather.go.kr)',
                'https://www.weather.go.kr/w/special-report/list.do',
                'special report 12-324, issued 21:00 on 27 December 2026 (effective 21:00) — heavy snow advisory issued '
                 'for Jeonbuk (Sunchang), outside the tracked regions; special report 12-323, issued 20:30 on 27 December '
                 '2026 (effective 20:30) — heavy snow advisory lifted for Gyeonggi (Yangpyeong east, Yangpyeong west); '
                 'special report 12-322, issued 20:00 on 27 December 2026 (effective 20:00) — heavy snow advisory issued '
                 'for Gangwon (Cheorwon, Hwacheon, Yanggu plain), outside the tracked regions; special report 12-321, '
                 'issued 19:30 on 27 December 2026 (effective 19:30) — heavy snow advisory lifted for all of Seoul, '
                 'Incheon (Ganghwa, Yeongjong, northern Incheon) and Gyeonggi (Gwangmyeong, Bucheon, Gimpo, Goyang, Suwon, '
                 'southern Paju); special report 12-320, issued 19:20 on 27 December 2026 (effective 19:20) — heavy snow '
                 'advisory issued for Gangwon (Hongcheon and Inje highlands); special report 12-319, issued 19:10 on 27 '
                 'December 2026 (effective 19:10) — heavy snow advisory issued for Gyeonggi (Yangpyeong east, Yangpyeong '
                 'west); special report 12-318, issued 18:30 on 27 December 2026 (effective 18:30) — heavy snow advisory '
                 'lifted for Gyeonggi (Ansan, Siheung, Hwaseong) and Incheon (southern Incheon); special report 12-317, '
                 'issued 17:50 on 27 December 2026 (effective 17:50) — heavy snow advisory lifted for Incheon (Ongjin) and '
                 'the five West Sea islands; special report 12-316, issued 17:40 on 27 December 2026 (effective 17:40) — '
                 'heavy snow advisory issued for Seoul except south-west Seoul (south-east, north-east and north-west '
                 'Seoul); special report 12-315, issued 17:10 on 27 December 2026 (effective 17:10) — heavy snow advisory '
                 'issued for Gyeonggi (Suwon); heavy snow advisory lifted for Chungnam (Dangjin); special report 12-314, '
                 'issued 17:00 on 27 December 2026 (effective 17:00) — heavy snow advisory issued for Seoul (south-west '
                 'Seoul) and Gyeonggi (Gwangmyeong, Siheung); special report 12-313, issued 16:20 on 27 December 2026 '
                 '(effective 16:20) — heavy snow advisory issued for Gyeonggi (Bucheon, Goyang, southern Paju); special '
                 'report 12-312, issued 16:00 (effective 16:00) — heavy snow advisory issued for Chungnam (Dangjin), '
                 'lifted for Jeju Island (Seogwipo south, Seogwipo east); special report 12-310, issued 15:30 on 27 '
                 'December 2026 (effective 15:30) — heavy snow advisory issued for Incheon (southern Incheon, northern '
                 'Incheon); special report 12-309, issued 15:00 on 27 December 2026 (effective 15:00) — heavy snow '
                 'advisory issued for Gyeonggi (Gimpo, Hwaseong); special report 12-308, issued 14:30 (effective 14:30) — '
                 'heavy snow advisory issued for Incheon (Ganghwa); special report 12-305, issued 13:00 on 27 December '
                 '2026 (effective 13:00) — heavy snow advisory issued for Incheon (Yeongjong — the Incheon International '
                 'Airport area) and Gyeonggi (Ansan); heavy snow warning lifted Jeonnam-Gwangju Unified City (Yeonggwang '
                 'Nakwol-myeon); heavy snow advisory lifted Jeonnam-Gwangju Unified City (Mokpo, Sinan except '
                 'Heuksan-myeon, Jindo, northern Muan); special report 12-304, issued 12:10 (effective 12:10) — heavy snow '
                 'advisory issued for Incheon (Ongjin); lifted for Gunsan Eocheongdo (North Jeolla); special report '
                 '12-302, issued 10:00 (effective 10:00) — cold-wave warning lifted Gyeonggi (Yeoncheon, Pocheon, '
                 'Gapyeong, north-east and north-west Paju); cold-wave advisory lifted Seoul (except south-east Seoul), '
                 'Incheon (Ganghwa, Yeongjong, north) and Gyeonggi; heavy snow advisory issued for the five West Sea '
                 'islands (Baengnyeong, Daecheong, Yeonpyeong, Udo); dry-air advisory for Gangwon and Gyeongbuk; wind-wave '
                 'advisory lifted 12:00',
               ],
              ],
              [
               'KMA preliminary report',
               [
                '{src_short}',
                'KMA (weather.go.kr)',
                'https://www.weather.go.kr/w/wnuri-fct2021/weather/warning.do',
                'preliminary special report 12-64, issued 18:00 on 27 December 2026 — heavy snow preliminary advisory: 27 '
                 'December night (18:00–24:00) Gyeonggi (Dongducheon, Yeoncheon, Pocheon, Gapyeong, Yangju, north-east and '
                 'north-west Paju), Gangwon (Cheorwon, Hwacheon); the late-afternoon slot for Dongducheon, Yangju and '
                 'north-east and north-west Paju in preliminary report 12-63 (10:00) was extended to tonight. KMA warning '
                 'table 21:00: no heavy snow advisory row for Seoul, Incheon or Gyeonggi (Yangpyeong east and west lifted '
                 '20:30); heavy snow advisory rows remain Gangwon (Cheorwon, Hwacheon, Yanggu plain 20:00; Hongcheon and '
                 'Inje highlands 19:20) and Jeju three districts (Jeju highlands 12:00, Seogwipo mid-mountain, Jeju City '
                 'mid-mountain); heavy snow preliminary advisory rows Gyeonggi (Dongducheon, Yangju, north-east and '
                 'north-west Paju) 18:00 and Gyeonggi (Yeoncheon, Pocheon, Gapyeong) 10:00, both for 27 December night '
                 '(18:00–24:00) — Cheorwon and Hwacheon left the preliminary list when raised to an advisory at 20:00 '
                 '(12-322). Yonhap 19:21 (KMA 19:00 readings): Guro 5.7 cm, Dongjak 5.4 cm, Gwanak 5.1 cm, Seocho 4.0 cm, '
                 'Mapo 2.0 cm, Gwangjin 2.0 cm in Seoul. KMA weather information 12-71 (18:10): 24-hour fresh snow at '
                 '18:00 Deokjeokbuk-ri (Ongjin) 11.2 cm, Boleumdo (Ganghwa) 6.4, Bupyeong (Incheon) 5.7, Guro (Seoul) 5.0, '
                 'Samgakbong (Jeju) 22.5; rain or snow to early tomorrow morning in Jeju and to tomorrow morning in the '
                 'capital area. 06:20 bulletin: 06:00 lows Seoul −12.6 °C, Pocheon Idong −17.3, Yeoncheon Sinseo −17.0, '
                 'Paju Panmunjeom −16.6, Suwon −11.1, Incheon −10.9',
               ],
              ],
             ],
             'ja': [
              [
               '気象庁 特報',
               [
                '{src_short}',
                '気象庁 (weather.go.kr)',
                'https://www.weather.go.kr/w/special-report/list.do',
                '特報第12-324号、2026年12月27日21:00発表（発効21:00）— 全北（淳昌）に大雪注意報を発表（対象地域外）。特報第12-323号、20:30発表（発効20:30）— '
                 '京畿道（楊平東部・楊平西部）の大雪注意報を解除。特報第12-322号、20:00発表（発効20:00）— '
                 '江原道（鉄原・華川・楊口平地）に大雪注意報を発表（対象地域外）。特報第12-321号、2026年12月27日19:30発表（発効19:30）— '
                 'ソウル全域・仁川（江華・仁川永宗・仁川北部）・京畿道（光明・富川・金浦・高陽・水原・坡州南部）の大雪注意報を解除。特報第12-320号、19:20発表（発効19:20）— '
                 '江原道（洪川山間・麟蹄山間）に大雪注意報を発表。特報第12-319号、19:10発表（発効19:10）— '
                 '京畿道（楊平東部・楊平西部）に大雪注意報を発表。特報第12-318号、2026年12月27日18:30発表（発効18:30）— '
                 '京畿道（安山・始興・華城）と仁川（仁川南部）の大雪注意報を解除。特報第12-317号、2026年12月27日17:50発表（発効17:50）— '
                 '仁川（甕津）と西海5島の大雪注意報を解除。特報第12-316号、17:40発表（発効17:40）— '
                 'ソウル（ソウル南西部を除く＝ソウル南東部・北東部・北西部）に大雪注意報を発表。特報第12-315号、2026年12月27日17:10発表（発効17:10）— '
                 '京畿道（水原）に大雪注意報を発表、忠清南道（唐津）の大雪注意報を解除。特報第12-314号、17:00発表（発効17:00）— '
                 'ソウル（ソウル南西部）・京畿道（光明・始興）に大雪注意報を発表。特報第12-313号、2026年12月27日16:20発表（発効16:20）— '
                 '京畿道（富川・高陽・坡州南部）に大雪注意報を発表。特報第12-312号、16:00発表（発効16:00）— '
                 '忠清南道（唐津）に大雪注意報を発表、済州道（西帰浦市南部・東部）の大雪注意報を解除。特報第12-310号、2026年12月27日15:30発表（発効15:30）— '
                 '仁川（仁川南部・仁川北部）に大雪注意報を発表。特報第12-309号、15:00発表（発効15:00）— 京畿道（金浦・華城）に大雪注意報を発表。特報第12-308号、14:30発表（発効14:30）— '
                 '仁川（江華）に大雪注意報を発表。特報第12-305号、2026年12月27日13:00発表（発効13:00）— '
                 '仁川（仁川永宗＝仁川国際空港一帯）・京畿道（安山）に大雪注意報を発表、全南光州統合市（霊光落月面）の大雪警報と同市（木浦・新安（黒山面を除く）・珍島・務安北部）の大雪注意報を解除。特報第12-304号、12:'
                 '10発表（発効12:10）— 仁川（甕津）に大雪注意報を発表、全北（群山・魚青島）の大雪注意報を解除。特報第12-302号、10:00発表（発効10:00）— '
                 '京畿道（漣川・抱川・加平・坡州北東部・北西部）の寒波警報を解除、ソウル（ソウル東南部を除く）・仁川（江華・仁川永宗・仁川北部）・京畿道の寒波注意報を解除、西海5島（白翎島・大青島・延坪島・隅島）に大雪注意報、'
                 '江原道・慶尚北道に乾燥注意報を発表、風浪注意報は12:00に解除',
               ],
              ],
              [
               '気象庁 予備特報',
               [
                '{src_short}',
                '気象庁 (weather.go.kr)',
                'https://www.weather.go.kr/w/wnuri-fct2021/weather/warning.do',
                '予備特報第12-64号、2026年12月27日18:00発表 — 大雪予備特報：27日夜（18:00〜24:00）京畿道（東豆川・漣川・抱川・加平・楊州・坡州北東部・北西部）・江原道（鉄原・華川）— '
                 '第12-63号（10:00）の遅い午後の東豆川・楊州・坡州北東部・北西部は今夜に延長。気象庁特報発効状況（21:00）：ソウル・仁川・京畿道の大雪注意報はなし（楊平東部・西部は20:30解除）。大雪注意報が残'
                 'るのは江原道（鉄原・華川・楊口平地20:00、洪川山間・麟蹄山間19:20）と済州道3地域（済州道山地12:00・西帰浦市中山間・済州市中山間）のみ。大雪予備特報は京畿道（東豆川・楊州・坡州北東部・北西部）1'
                 '8:00、京畿道（漣川・抱川・加平）10:00、いずれも27日夜（18:00〜24:00）— '
                 '鉄原・華川は20:00の大雪注意報（第12-322号）に格上げされ予備特報から外れた。聯合ニュース19:21（気象庁19:00観測）：ソウル積雪 '
                 '九老5.7cm・銅雀5.4cm・冠岳5.1cm・瑞草4.0cm・麻浦2.0cm・広津2.0cm。気象庁気象情報第12-71号（18:10）：18:00現在の24時間新積雪 '
                 '徳積北里（甕津）11.2cm・乶音島（江華）6.4・富平（仁川）5.7・九老（ソウル）5.0・三角峰（済州）22.5。雪か雨は済州道で明日未明、首都圏で明日朝まで。06:20の気象速報：06:00の最低気温 '
                 'ソウル−12.6℃・抱川二東−17.3・漣川新西−17.0・坡州板門店−16.6・水原−11.1・仁川−10.9',
               ],
              ],
             ],
             'tw': [
              [
               '氣象廳 特報',
               [
                '{src_short}',
                '氣象廳 (weather.go.kr)',
                'https://www.weather.go.kr/w/special-report/list.do',
                '第 12-324 號特報，2026 年 12 月 27 日 21:00 發布（發效 21:00）— 對全北（淳昌）發布大雪注意報（對象圈外）。第 12-323 號特報，20:30 發布（發效 20:30）— '
                 '解除京畿道（楊平東部、楊平西部）大雪注意報。第 12-322 號特報，20:00 發布（發效 20:00）— 對江原道（鐵原、華川、楊口平地）發布大雪注意報（對象圈外）。第 12-321 號特報，2026 年 '
                 '12 月 27 日 19:30 發布（發效 19:30）— 解除首爾全境、仁川（江華、仁川永宗、仁川北部）與京畿道（光明、富川、金浦、高陽、水原、坡州南部）大雪注意報。第 12-320 號特報，19:20 '
                 '發布（發效 19:20）— 對江原道（洪川山區、麟蹄山區）發布大雪注意報。第 12-319 號特報，19:10 發布（發效 19:10）— 對京畿道（楊平東部、楊平西部）發布大雪注意報。第 12-318 '
                 '號特報，2026 年 12 月 27 日 18:30 發布（發效 18:30）— 解除京畿道（安山、始興、華城）與仁川（仁川南部）大雪注意報。第 12-317 號特報，2026 年 12 月 27 日 '
                 '17:50 發布（發效 17:50）— 解除仁川（甕津）與西海五島大雪注意報。第 12-316 號特報，17:40 發布（發效 17:40）— '
                 '對首爾（首爾西南部除外＝首爾東南部、東北部、西北部）發布大雪注意報。第 12-315 號特報，2026 年 12 月 27 日 17:10 發布（發效 17:10）— '
                 '對京畿道（水原）發布大雪注意報、解除忠清南道（唐津）大雪注意報。第 12-314 號特報，17:00 發布（發效 17:00）— 對首爾（首爾西南部）與京畿道（光明、始興）發布大雪注意報。第 12-313 '
                 '號特報，2026 年 12 月 27 日 16:20 發布（發效 16:20）— 對京畿道（富川、高陽、坡州南部）發布大雪注意報。第 12-312 號特報，16:00 發布（發效 16:00）— '
                 '對忠清南道（唐津）發布大雪注意報、解除濟州道（西歸浦市南部・東部）大雪注意報。第 12-310 號特報，2026 年 12 月 27 日 15:30 發布（發效 15:30）— '
                 '對仁川（仁川南部・仁川北部）發布大雪注意報。第 12-309 號特報，15:00 發布（發效 15:00）— 對京畿道（金浦、華城）發布大雪注意報。第 12-308 號特報，14:30 發布（發效 '
                 '14:30）— 對仁川（江華）發布大雪注意報。第 12-305 號特報，2026 年 12 月 27 日 13:00 發布（發效 13:00）— '
                 '對仁川（仁川永宗＝仁川國際機場一帶）與京畿道（安山）發布大雪注意報、解除全南光州統合市（靈光落月面）大雪警報與同市（木浦、新安（黑山面除外）、珍島、務安北部）大雪注意報。第 12-304 號特報，12:10 '
                 '發布（發效 12:10）— 對仁川（甕津）發布大雪注意報、解除全北（群山魚青島）大雪注意報。第 12-302 號特報，10:00 發布（發效 10:00）— '
                 '解除京畿道（漣川、抱川、加平、坡州東北部・西北部）寒流警報；解除首爾（首爾東南部除外）、仁川（江華、仁川永宗、仁川北部）、京畿道寒流注意報；發布西海五島（白翎島、大青島、延坪島、隅島）大雪注意報、江原道與慶尚'
                 '北道乾燥注意報；風浪注意報 12:00 解除',
               ],
              ],
              [
               '氣象廳 預備特報',
               [
                '{src_short}',
                '氣象廳 (weather.go.kr)',
                'https://www.weather.go.kr/w/wnuri-fct2021/weather/warning.do',
                '第 12-64 號預備特報，2026 年 12 月 27 日 18:00 發布 — 大雪預備特報：27 '
                 '日夜間（18:00〜24:00）京畿道（東豆川、漣川、抱川、加平、楊州、坡州東北部・西北部）與江原道（鐵原、華川）— 第 12-63 '
                 '號（10:00）午後晚些的東豆川、楊州、坡州東北部・西北部已延長至今晚。氣象廳特報生效現況（21:00）：首爾、仁川、京畿道無大雪注意報（楊平東部・西部已於 20:30 '
                 '解除）。大雪注意報剩江原道（鐵原、華川、楊口平地 20:00；洪川山區、麟蹄山區 19:20）與濟州道 3 區（濟州道山地 '
                 '12:00、西歸浦市中山間、濟州市中山間）。大雪預備特報為京畿道（東豆川、楊州、坡州東北部・西北部）18:00，京畿道（漣川、抱川、加平）10:00，皆為 27 日夜間（18:00〜24:00）— '
                 '鐵原、華川已於 20:00 升為大雪注意報（第 12-322 號），從預備特報移除。聯合新聞 19:21（氣象廳 19:00 觀測）：首爾積雪 九老 5.7 公分・銅雀 5.4 公分・冠岳 5.1 公分・瑞草 '
                 '4.0 公分・麻浦 2.0 公分・廣津 2.0 公分。氣象廳氣象資訊第 12-71 號（18:10）：18:00 現在 24 小時新積雪 德積北里（甕津）11.2 '
                 '公分・乶音島（江華）6.4・富平（仁川）5.7・九老（首爾）5.0・三角峰（濟州）22.5。濟州道雨雪到明晨、首都圈到明早。06:20 氣象速報：06:00 最低氣溫 首爾 −12.6°C・抱川二東 '
                 '−17.3・漣川新西 −17.0・坡州板門店 −16.6・水原 −11.1・仁川 −10.9',
               ],
              ],
             ],
             'cn': [
              [
               '气象厅 特报',
               [
                '{src_short}',
                '气象厅 (weather.go.kr)',
                'https://www.weather.go.kr/w/special-report/list.do',
                '第 12-324 号特报，2026 年 12 月 27 日 21:00 发布（生效 21:00）— 对全北（淳昌）发布大雪注意报（对象圈外）。第 12-323 号特报，20:30 发布（生效 20:30）— '
                 '解除京畿道（杨平东部、杨平西部）大雪注意报。第 12-322 号特报，20:00 发布（生效 20:00）— 对江原道（铁原、华川、杨口平地）发布大雪注意报（对象圈外）。第 12-321 号特报，2026 年 '
                 '12 月 27 日 19:30 发布（生效 19:30）— 解除首尔全境、仁川（江华、仁川永宗、仁川北部）与京畿道（光明、富川、金浦、高阳、水原、坡州南部）大雪注意报。第 12-320 号特报，19:20 '
                 '发布（生效 19:20）— 对江原道（洪川山区、麟蹄山区）发布大雪注意报。第 12-319 号特报，19:10 发布（生效 19:10）— 对京畿道（杨平东部、杨平西部）发布大雪注意报。第 12-318 '
                 '号特报，2026 年 12 月 27 日 18:30 发布（生效 18:30）— 解除京畿道（安山、始兴、华城）与仁川（仁川南部）大雪注意报。第 12-317 号特报，2026 年 12 月 27 日 '
                 '17:50 发布（生效 17:50）— 解除仁川（瓮津）与西海五岛大雪注意报。第 12-316 号特报，17:40 发布（生效 17:40）— '
                 '对首尔（首尔西南部除外＝首尔东南部、东北部、西北部）发布大雪注意报。第 12-315 号特报，2026 年 12 月 27 日 17:10 发布（生效 17:10）— '
                 '对京畿道（水原）发布大雪注意报、解除忠清南道（唐津）大雪注意报。第 12-314 号特报，17:00 发布（生效 17:00）— 对首尔（首尔西南部）与京畿道（光明、始兴）发布大雪注意报。第 12-313 '
                 '号特报，2026 年 12 月 27 日 16:20 发布（生效 16:20）— 对京畿道（富川、高阳、坡州南部）发布大雪注意报。第 12-312 号特报，16:00 发布（生效 16:00）— '
                 '对忠清南道（唐津）发布大雪注意报、解除济州道（西归浦市南部・东部）大雪注意报。第 12-310 号特报，2026 年 12 月 27 日 15:30 发布（生效 15:30）— '
                 '对仁川（仁川南部・仁川北部）发布大雪注意报。第 12-309 号特报，15:00 发布（生效 15:00）— 对京畿道（金浦、华城）发布大雪注意报。第 12-308 号特报，14:30 发布（生效 '
                 '14:30）— 对仁川（江华）发布大雪注意报。第 12-305 号特报，2026 年 12 月 27 日 13:00 发布（生效 13:00）— '
                 '对仁川（仁川永宗＝仁川国际机场一带）与京畿道（安山）发布大雪注意报、解除全南光州统合市（灵光落月面）大雪警报与同市（木浦、新安（黑山面除外）、珍岛、务安北部）大雪注意报。第 12-304 号特报，12:10 '
                 '发布（生效 12:10）— 对仁川（瓮津）发布大雪注意报、解除全北（群山鱼青岛）大雪注意报。第 12-302 号特报，10:00 发布（生效 10:00）— '
                 '解除京畿道（涟川、抱川、加平、坡州东北部・西北部）寒流警报；解除首尔（首尔东南部除外）、仁川（江华、仁川永宗、仁川北部）、京畿道寒流注意报；发布西海五岛（白翎岛、大青岛、延坪岛、隅岛）大雪注意报、江原道与庆尚'
                 '北道干燥注意报；风浪注意报 12:00 解除',
               ],
              ],
              [
               '气象厅 预备特报',
               [
                '{src_short}',
                '气象厅 (weather.go.kr)',
                'https://www.weather.go.kr/w/wnuri-fct2021/weather/warning.do',
                '第 12-64 号预备特报，2026 年 12 月 27 日 18:00 发布 — 大雪预备特报：27 '
                 '日夜间（18:00〜24:00）京畿道（东豆川、涟川、抱川、加平、杨州、坡州东北部・西北部）与江原道（铁原、华川）— 第 12-63 '
                 '号（10:00）午后晚些的东豆川、杨州、坡州东北部・西北部已延长至今晚。气象厅特报生效现况（21:00）：首尔、仁川、京畿道无大雪注意报（杨平东部・西部已于 20:30 '
                 '解除）。大雪注意报剩江原道（铁原、华川、杨口平地 20:00；洪川山区、麟蹄山区 19:20）与济州道 3 区（济州道山地 '
                 '12:00、西归浦市中山间、济州市中山间）。大雪预备特报为京畿道（东豆川、杨州、坡州东北部・西北部）18:00，京畿道（涟川、抱川、加平）10:00，皆为 27 日夜间（18:00〜24:00）— '
                 '铁原、华川已于 20:00 升为大雪注意报（第 12-322 号），从预备特报移除。联合新闻 19:21（气象厅 19:00 观测）：首尔积雪 九老 5.7 厘米・铜雀 5.4 厘米・冠岳 5.1 厘米・瑞草 '
                 '4.0 厘米・麻浦 2.0 厘米・广津 2.0 厘米。气象厅气象信息第 12-71 号（18:10）：18:00 现在 24 小时新积雪 德积北里（瓮津）11.2 '
                 '厘米・乶音岛（江华）6.4・富平（仁川）5.7・九老（首尔）5.0・三角峰（济州）22.5。济州道雨雪到明晨、首都圈到明早。06:20 气象速报：06:00 最低气温 首尔 −12.6°C・抱川二东 '
                 '−17.3・涟川新西 −17.0・坡州板门店 −16.6・水原 −11.1・仁川 −10.9',
               ],
              ],
             ],
             'es': [
              [
               'Aviso KMA',
               [
                '{src_short}',
                'KMA (weather.go.kr)',
                'https://www.weather.go.kr/w/special-report/list.do',
                'aviso especial 12-324, emitido el 27 de diciembre de 2026 a las 21:00 (efectivo 21:00): aviso de nevada '
                 'intensa para Jeonbuk (Sunchang), fuera de las regiones seguidas; aviso especial 12-323, emitido a las '
                 '20:30 (efectivo 20:30): levantado el aviso de nevada intensa para Gyeonggi (Yangpyeong este, Yangpyeong '
                 'oeste); aviso especial 12-322, emitido a las 20:00 (efectivo 20:00): aviso de nevada intensa para '
                 'Gangwon (Cheorwon, Hwacheon, llanura de Yanggu), fuera de las regiones seguidas; aviso especial 12-321, '
                 'emitido el 27 de diciembre de 2026 a las 19:30 (efectivo 19:30): levantado el aviso de nevada intensa '
                 'para toda Seúl, Incheon (Ganghwa, Yeongjong, norte de Incheon) y Gyeonggi (Gwangmyeong, Bucheon, Gimpo, '
                 'Goyang, Suwon, sur de Paju); aviso especial 12-320, emitido a las 19:20 (efectivo 19:20): aviso de '
                 'nevada intensa para Gangwon (sierra de Hongcheon y de Inje); aviso especial 12-319, emitido a las 19:10 '
                 '(efectivo 19:10): aviso de nevada intensa para Gyeonggi (Yangpyeong este, Yangpyeong oeste); aviso '
                 'especial 12-318, emitido el 27 de diciembre de 2026 a las 18:30 (efectivo 18:30): levantado el aviso de '
                 'nevada intensa de Gyeonggi (Ansan, Siheung, Hwaseong) y de Incheon (sur de Incheon); aviso especial '
                 '12-317, emitido el 27 de diciembre de 2026 a las 17:50 (efectivo 17:50): levantado el aviso de nevada '
                 'intensa de Incheon (Ongjin) y las cinco islas del Mar Occidental; aviso especial 12-316, emitido a las '
                 '17:40 (efectivo 17:40): aviso de nevada intensa para Seúl excepto el suroeste (sureste, noreste y '
                 'noroeste de Seúl); aviso especial 12-315, emitido el 27 de diciembre de 2026 a las 17:10 (efectivo '
                 '17:10): aviso de nevada intensa para Gyeonggi (Suwon); levantado para Chungnam (Dangjin); aviso especial '
                 '12-314, emitido a las 17:00 (efectivo 17:00): aviso de nevada intensa para Seúl (suroeste de Seúl) y '
                 'Gyeonggi (Gwangmyeong, Siheung); aviso especial 12-313, emitido el 27 de diciembre de 2026 a las 16:20 '
                 '(efectivo 16:20): aviso de nevada intensa para Gyeonggi (Bucheon, Goyang, sur de Paju); aviso especial '
                 '12-312, emitido a las 16:00 (efectivo 16:00): aviso de nevada intensa para Chungnam (Dangjin); levantado '
                 'para Jeju (sur de Seogwipo, este de Seogwipo); aviso especial 12-310, emitido el 27 de diciembre de 2026 '
                 'a las 15:30 (efectivo 15:30): aviso de nevada intensa para Incheon (sur de Incheon y norte de Incheon); '
                 'aviso especial 12-309, emitido a las 15:00 (efectivo 15:00): aviso de nevada intensa para Gyeonggi '
                 '(Gimpo, Hwaseong); aviso especial 12-308, emitido a las 14:30 (efectivo 14:30): aviso de nevada intensa '
                 'para Incheon (Ganghwa); aviso especial 12-305, emitido el 27 de diciembre de 2026 a las 13:00 (efectivo '
                 '13:00): aviso de nevada intensa para Incheon (Yeongjong, zona del Aeropuerto Internacional de Incheon) y '
                 'Gyeonggi (Ansan); levantada la alerta de nevada intensa de la ciudad unificada de Jeonnam-Gwangju '
                 '(Yeonggwang Nakwol-myeon) y el aviso de la misma ciudad (Mokpo, Sinan salvo Heuksan-myeon, Jindo, norte '
                 'de Muan); aviso especial 12-304, emitido a las 12:10 (efectivo 12:10): aviso de nevada intensa para '
                 'Incheon (Ongjin); levantado el aviso de nevada intensa de Gunsan Eocheongdo (Jeolla del Norte); aviso '
                 'especial 12-302, emitido el 27 de diciembre de 2026 a las 10:00 (efectivo 10:00): levantado el aviso de '
                 'frío intenso de Gyeonggi (Yeoncheon, Pocheon, Gapyeong, noreste y noroeste de Paju); levantado el aviso '
                 'de ola de frío de Seúl (salvo el sureste), Incheon (Ganghwa, Yeongjong, norte) y Gyeonggi; aviso de '
                 'nevada intensa para las cinco islas del Mar Occidental (Baengnyeong, Daecheong, Yeonpyeong, Udo); aviso '
                 'de aire seco para Gangwon y Gyeongbuk; aviso de viento y oleaje levantado a las 12:00',
               ],
              ],
              [
               'Aviso preliminar KMA',
               [
                '{src_short}',
                'KMA (weather.go.kr)',
                'https://www.weather.go.kr/w/wnuri-fct2021/weather/warning.do',
                'aviso preliminar 12-64, emitido el 27 de diciembre de 2026 a las 18:00 — aviso preliminar de nevada '
                 'intensa: 27 de diciembre por la noche (18:00–24:00) Gyeonggi (Dongducheon, Yeoncheon, Pocheon, Gapyeong, '
                 'Yangju, noreste y noroeste de Paju), Gangwon (Cheorwon, Hwacheon); la franja de última hora de la tarde '
                 'de Dongducheon, Yangju y el noreste y noroeste de Paju en el aviso preliminar 12-63 (10:00) se ha '
                 'extendido a esta noche. Cuadro de avisos KMA 21:00: sin fila de aviso de nevada intensa para Seúl, '
                 'Incheon ni Gyeonggi (Yangpyeong este y oeste levantado 20:30); siguen Gangwon (Cheorwon, Hwacheon, '
                 'llanura de Yanggu 20:00; sierra de Hongcheon y de Inje 19:20) y tres distritos de Jeju (zona alta de '
                 'Jeju 12:00, zona media de Seogwipo, zona media de la ciudad de Jeju); aviso preliminar de nevada '
                 'Gyeonggi (Dongducheon, Yangju, noreste y noroeste de Paju) 18:00 y Gyeonggi (Yeoncheon, Pocheon, '
                 'Gapyeong) 10:00, ambos para la noche del 27 de diciembre (18:00–24:00) — Cheorwon y Hwacheon salieron de '
                 'la lista al pasar a aviso a las 20:00 (12-322). Yonhap 19:21 (lecturas KMA de las 19:00): Guro 5,7 cm, '
                 'Dongjak 5,4 cm, Gwanak 5,1 cm, Seocho 4,0 cm, Mapo 2,0 cm, Gwangjin 2,0 cm en Seúl. Información '
                 'meteorológica KMA 12-71 (18:10): nieve nueva en 24 horas a las 18:00 Deokjeokbuk-ri (Ongjin) 11,2 cm, '
                 'Boleumdo (Ganghwa) 6,4, Bupyeong (Incheon) 5,7, Guro (Seúl) 5,0, Samgakbong (Jeju) 22,5; lluvia o nieve '
                 'hasta la madrugada en Jeju y hasta la mañana en el área capitalina. Boletín 06:20: mínimas de las 06:00 '
                 'Seúl −12,6 °C, Pocheon Idong −17,3, Yeoncheon Sinseo −17,0, Paju Panmunjeom −16,6, Suwon −11,1, Incheon '
                 '−10,9',
               ],
              ],
             ],
            }

for _lang, _rows in METRO_SRC.items():
    PAGES[_lang]['src'] = [list(_r) for _n, _r in _rows] + list(PAGES[_lang]['src'])
    DAY_COPY[_lang]['src'] = _rows + list(DAY_COPY[_lang]['src'])


# ---------------------------------------------------------------- 2026-12-27 15:35
# Airport status — Incheon (ICN/RKSI), Gimhae (PUS/RKPK) and Jeju (CJU/RKPC).
# The 13:29–13:30 KST delay/cancellation counts (nowboarding.kr) passed the
# two-hour TTL at 15:30 KST and were withdrawn: the block now carries only the
# expiry notice, the official airport links (airport.kr / airport.co.kr), the
# fresh aerodrome observations read 15:00–15:30 KST (RKSI 15:30, RKPK 15:00,
# RKPC 15:29, amo.kma.go.kr) and the forecast caution windows (Incheon
# 15:00–16:00, 17:00–19:00, 20:00–01:00, 02:00–05:00; Jeju windshear and
# strong-wind warnings to 19:00, sleet/rain to 22:00). No delay or cancellation
# count is stated without a live source. Refresh or delete when the windows pass.
AIRPORT_LIVE = {
                'en': [
                 'Airport status — Incheon (ICN), Gimhae (PUS) and Jeju (CJU): the 13:30 KST delay and cancellation counts '
                  'have expired (readings 21:00–21:30 KST)',
                 [
                  [
                   'Incheon ICN (RKSI) — 21:30 KST: mostly cloudy, 1.5 °C, visibility over 10 km; no airport warning in '
                    'effect',
                   'Delay and cancellation counts from 13:30 KST have expired — check live flight boards directly on Incheon '
                    'Airport (airport.kr). Observed 21:30 KST: mostly cloudy, 1.5 °C (feels −3.8 °C), wind WSW 13 kt, '
                    'visibility over 10 km, ceiling 4,500 ft, 0.5 mm of precipitation today. No airport warning is in effect. '
                    'Airport forecast: 22:00–02:00 mostly cloudy, wind 260° 15 kt, ceiling 1,200 ft, visibility 6,000 m, '
                    'crosswind R 14 kt; 03:00–05:00 on 28 December snow, wind 290° 12 kt, ceiling 800 ft, visibility 2,500 m, '
                    'crosswind R 8 kt; 06:00–16:00 few clouds, wind 340° 10 kt, ceiling 3,000 ft, visibility 6,000 m. The '
                    'heavy snow advisory for Incheon Yeongjong (the airport area), in force from 13:00 (KMA 12-305), was '
                    'lifted at 19:30 (KMA 12-321), and the rest of Seoul, Incheon and Gyeonggi followed by 20:30 (KMA 12-323, '
                    'Yangpyeong) — no heavy snow advisory is in effect in the capital area. Check your airline and Incheon '
                    'Airport’s official channel before you leave.',
                  ],
                  [
                   'Gimhae PUS (RKPK) — 21:00 KST: clear, −2.0 °C, no airport warning; no live delay count published',
                   'No live delay or cancellation count is published for Gimhae — check live flight boards directly on '
                    'Gimhae Airport (airport.co.kr). Observed 21:00 KST: clear, −2.0 °C (feels −2.0 °C), wind W 1 kt, '
                    'visibility over 10 km, ceiling 5,000 ft. No airport warning is in effect. Airport forecast to 28 '
                    'December: few clouds 22:00–03:00 (300° 6 kt, ceiling 3,000 ft, visibility over 10 km, crosswind L 5 kt) '
                    'and mostly cloudy from 04:00 (270° 6 kt, ceiling 3,000 ft, visibility over 10 km; 12:00–16:00 wind 270° '
                    '12 kt); no rain or snow in the forecast to 31 December. Check your airline and Gimhae Airport’s official '
                    'channel before you leave.',
                  ],
                  [
                   'Jeju CJU (RKPC) — 21:00 KST: rain, 5.4 °C, visibility over 10 km; windshear and strong wind to 00:00 on '
                    '28 Dec',
                   'Delay and cancellation counts from 13:30 KST have expired — check live flight boards directly on Jeju '
                    'Airport (airport.co.kr). Observed 21:00 KST: rain, 5.4 °C (feels 1.9 °C), wind NNW 12 kt, visibility '
                    'over 10 km, ceiling 3,000 ft, 1.4 mm of precipitation today. Airport warnings in effect: take-off and '
                    'landing windshear (from 25 December 12:00) to 00:00 on 28 December, and strong wind (from 15:19) to '
                    '00:00 on 28 December — extended from 21:00. Airport forecast: 22:00–23:00 sleet, wind 300° 18 kt, '
                    'visibility 6,000 m, ceiling 1,500 ft, crosswind L 14 kt (temporarily variable); mostly cloudy from 00:00 '
                    'on 28 December (300° 15 kt to 01:00, then 280° 10 kt; visibility over 10 km, ceiling 1,500 ft). Check '
                    'your airline and Jeju Airport’s official channel before you leave.',
                  ],
                 ],
                ],
                'ja': [
                 '3空港の運航状況 — 仁川（ICN）・金海（PUS）・済州（CJU）：13:30 KSTの遅延・欠航便数は期限切れ（観測 21:00〜21:30 KST）',
                 [
                  [
                   '仁川 ICN（RKSI）— 21:30 KST：雲が多く1.5℃・視程10km以上、空港特報なし',
                   '13:30 KSTの遅延・欠航便数は期限切れとなりました — 仁川国際空港の公式運航ボード（airport.kr）で直接確認してください。21:30 '
                    'KST観測：雲が多く1.5℃（体感−3.8℃）、西南西の風13ノット、視程10km以上、雲底4,500フィート、本日の降水量0.5mm。空港特報は発効していません。空港予報：22:00〜02:00 '
                    '雲が多く風260°15ノット・雲底1,200フィート・視程6,000m・右横風14ノット／28日03:00〜05:00 '
                    '雪・風290°12ノット・雲底800フィート・視程2,500m・右横風8ノット／06:00〜16:00 '
                    '雲が少なく風340°10ノット・雲底3,000フィート・視程6,000m。仁川永宗（仁川国際空港一帯）の大雪注意報は13:00からでしたが（第12-305号）、19:30に解除され（第12-321号）、ソウル'
                    '・仁川・京畿道の残りも20:30までに解除されました（楊平・第12-323号）— 首都圏に発効中の大雪注意報はありません。出発前に航空会社と仁川国際空港の公式発表を確認してください。',
                  ],
                  [
                   '金海 PUS（RKPK）— 21:00 KST：晴れ−2.0℃、空港特報なし・遅延便数の集計なし',
                   '金海の遅延・欠航便数の集計は公表されていません — 金海国際空港の公式運航ボード（airport.co.kr）で直接確認してください。21:00 '
                    'KST観測：晴れ、−2.0℃（体感−2.0℃）、西の風1ノット、視程10km以上、雲底5,000フィート。空港特報は発効していません。28日にかけての空港予報：22:00〜03:00 '
                    '雲が少なく（300°6ノット・雲底3,000フィート・視程10km以上・左横風5ノット）、04:00以降は雲が多く（270°6ノット・雲底3,000フィート・視程10km以上、12:00〜16:00は12ノッ'
                    'ト）。31日までの予報に雨雪はありません。出発前に航空会社と金海国際空港の公式発表を確認してください。',
                  ],
                  [
                   '済州 CJU（RKPC）— 21:00 KST：雨5.4℃・視程10km以上、ウインドシアと強風は28日00:00まで',
                   '13:30 KSTの遅延・欠航便数は期限切れとなりました — 済州国際空港の公式運航ボード（airport.co.kr）で直接確認してください。21:00 '
                    'KST観測：雨、5.4℃（体感1.9℃）、北北西の風12ノット、視程10km以上、雲底3,000フィート、本日の降水量1.4mm。発効中の空港特報：離着陸双方向のウインドシア（25日12:00から）は28日0'
                    '0:00まで、強風（15:19から）は28日00:00まで（21:00から延長）。空港予報：22:00〜23:00 '
                    'みぞれ・風300°18ノット・視程6,000m・雲底1,500フィート・左横風14ノット（一時的変動）／28日00:00以降は雲が多く（01:00までは300°15ノット、その後280°10ノット、視程10k'
                    'm以上、雲底1,500フィート）。出発前に航空会社と済州国際空港の公式発表を確認してください。',
                  ],
                 ],
                ],
                'tw': [
                 '3 座機場運航狀況 — 仁川（ICN）・金海（PUS）・濟州（CJU）：13:30 KST 的延誤・取消班次數已過期（觀測 21:00〜21:30 KST）',
                 [
                  [
                   '仁川 ICN（RKSI）— 21:30 KST：多雲、1.5°C、能見度 10 公里以上，無機場特報',
                   '13:30 KST 的延誤・取消班次數已過期 — 請直接到仁川國際機場官方運航看板（airport.kr）確認。21:30 KST 觀測：多雲、1.5°C（體感 −3.8°C）、西南西風 13 節、能見度 '
                    '10 公里以上、雲底 4,500 英尺、今日降水 0.5 公釐。機場特報未生效。機場預報：22:00〜02:00 多雲、風 260° 15 節、雲底 1,200 英尺、能見度 6,000 公尺、右側風 14 '
                    '節／28 日 03:00〜05:00 雪、風 290° 12 節、雲底 800 英尺、能見度 2,500 公尺、右側風 8 節／06:00〜16:00 少雲、風 340° 10 節、雲底 3,000 '
                    '英尺、能見度 6,000 公尺。仁川永宗（仁川國際機場一帶）的大雪注意報自 13:00 起生效（KMA 第 12-305 號），已於 19:30 解除（第 12-321 號），首爾、仁川、京畿道其餘地區也於 '
                    '20:30 前全部解除（楊平・第 12-323 號）— 首都圈已無生效中的大雪注意報。出發前請先向航空公司與仁川國際機場官方管道確認。',
                  ],
                  [
                   '金海 PUS（RKPK）— 21:00 KST：晴朗 −2.0°C，無機場特報，未公布延誤數',
                   '金海未公布延誤・取消班次數 — 請直接到金海國際機場官方運航看板（airport.co.kr）確認。21:00 KST 觀測：晴朗、−2.0°C（體感 −2.0°C）、西風 1 節、能見度 10 '
                    '公里以上、雲底 5,000 英尺。機場特報未生效。至 28 日的機場預報：22:00〜03:00 少雲（300° 6 節、雲底 3,000 英尺、能見度 10 公里以上、左側風 5 節），04:00 '
                    '起多雲（270° 6 節、雲底 3,000 英尺、能見度 10 公里以上，12:00〜16:00 為 12 節）。至 31 日預報無雨雪。出發前請先向航空公司與金海國際機場官方管道確認。',
                  ],
                  [
                   '濟州 CJU（RKPC）— 21:00 KST：雨 5.4°C、能見度 10 公里以上；風切與強風到 28 日 00:00',
                   '13:30 KST 的延誤・取消班次數已過期 — 請直接到濟州國際機場官方運航看板（airport.co.kr）確認。21:00 KST 觀測：雨、5.4°C（體感 1.9°C）、北北西風 12 節、能見度 '
                    '10 公里以上、雲底 3,000 英尺、今日降水 1.4 公釐。生效中的機場特報：起飛與降落雙向風切（25 日 12:00 起）至 28 日 00:00、強風（15:19 起）至 28 日 00:00（由 '
                    '21:00 延長）。機場預報：22:00〜23:00 雨夾雪、風 300° 18 節、能見度 6,000 公尺、雲底 1,500 英尺、左側風 14 節（暫時性變動）／28 日 00:00 起多雲（01:00 '
                    '前 300° 15 節，之後 280° 10 節，能見度 10 公里以上，雲底 1,500 英尺）。出發前請先向航空公司與濟州國際機場官方管道確認。',
                  ],
                 ],
                ],
                'cn': [
                 '3 座机场运航状况 — 仁川（ICN）・金海（PUS）・济州（CJU）：13:30 KST 的延误・取消班次数已过期（观测 21:00〜21:30 KST）',
                 [
                  [
                   '仁川 ICN（RKSI）— 21:30 KST：多云、1.5°C、能见度 10 公里以上，无机场特报',
                   '13:30 KST 的延误・取消班次数已过期 — 请直接到仁川国际机场官方运航看板（airport.kr）确认。21:30 KST 观测：多云、1.5°C（体感 −3.8°C）、西南西风 13 节、能见度 '
                    '10 公里以上、云底 4,500 英尺、今日降水 0.5 毫米。机场特报未生效。机场预报：22:00〜02:00 多云、风 260° 15 节、云底 1,200 英尺、能见度 6,000 米、右侧风 14 '
                    '节／28 日 03:00〜05:00 雪、风 290° 12 节、云底 800 英尺、能见度 2,500 米、右侧风 8 节／06:00〜16:00 少云、风 340° 10 节、云底 3,000 '
                    '英尺、能见度 6,000 米。仁川永宗（仁川国际机场一带）的大雪注意报自 13:00 起生效（KMA 第 12-305 号），已于 19:30 解除（第 12-321 号），首尔、仁川、京畿道其余地区也于 '
                    '20:30 前全部解除（杨平・第 12-323 号）— 首都圈已无生效中的大雪注意报。出发前请先向航空公司与仁川国际机场官方渠道确认。',
                  ],
                  [
                   '金海 PUS（RKPK）— 21:00 KST：晴朗 −2.0°C，无机场特报，未公布延误数',
                   '金海未公布延误・取消班次数 — 请直接到金海国际机场官方运航看板（airport.co.kr）确认。21:00 KST 观测：晴朗、−2.0°C（体感 −2.0°C）、西风 1 节、能见度 10 '
                    '公里以上、云底 5,000 英尺。机场特报未生效。至 28 日的机场预报：22:00〜03:00 少云（300° 6 节、云底 3,000 英尺、能见度 10 公里以上、左侧风 5 节），04:00 '
                    '起多云（270° 6 节、云底 3,000 英尺、能见度 10 公里以上，12:00〜16:00 为 12 节）。至 31 日预报无雨雪。出发前请先向航空公司与金海国际机场官方渠道确认。',
                  ],
                  [
                   '济州 CJU（RKPC）— 21:00 KST：雨 5.4°C、能见度 10 公里以上；风切与强风到 28 日 00:00',
                   '13:30 KST 的延误・取消班次数已过期 — 请直接到济州国际机场官方运航看板（airport.co.kr）确认。21:00 KST 观测：雨、5.4°C（体感 1.9°C）、北北西风 12 节、能见度 '
                    '10 公里以上、云底 3,000 英尺、今日降水 1.4 毫米。生效中的机场特报：起飞与降落双向风切（25 日 12:00 起）至 28 日 00:00、强风（15:19 起）至 28 日 00:00（由 '
                    '21:00 延长）。机场预报：22:00〜23:00 雨夹雪、风 300° 18 节、能见度 6,000 米、云底 1,500 英尺、左侧风 14 节（暂时性变动）／28 日 00:00 起多云（01:00 '
                    '前 300° 15 节，之后 280° 10 节，能见度 10 公里以上，云底 1,500 英尺）。出发前请先向航空公司与济州国际机场官方渠道确认。',
                  ],
                 ],
                ],
                'es': [
                 'Estado de los aeropuertos — Incheon (ICN), Gimhae (PUS) y Jeju (CJU): los recuentos de retrasos y '
                  'cancelaciones de las 13:30 KST han caducado (lecturas 21:00–21:30 KST)',
                 [
                  [
                   'Incheon ICN (RKSI) — 21:30 KST: nubosidad mayor, 1,5 °C, visibilidad superior a 10 km; sin aviso '
                    'aeronáutico',
                   'Los recuentos de retrasos y cancelaciones de las 13:30 KST han caducado — consulta los paneles de vuelos '
                    'en directo directamente en el Aeropuerto de Incheon (airport.kr). Observado a las 21:30 KST: nubosidad '
                    'mayor, 1,5 °C (sensación −3,8 °C), viento OSO de 13 nudos, visibilidad superior a 10 km, techo 4.500 '
                    'pies, 0,5 mm de precipitación hoy. No hay aviso aeronáutico en vigor. Pronóstico del aeropuerto: '
                    '22:00–02:00 nubosidad mayor, viento 260° 15 nudos, techo 1.200 pies, visibilidad 6.000 m, viento cruzado '
                    'R 14 nudos; 03:00–05:00 del 28 de diciembre nieve, viento 290° 12 nudos, techo 800 pies, visibilidad '
                    '2.500 m, viento cruzado R 8 nudos; 06:00–16:00 pocas nubes, viento 340° 10 nudos, techo 3.000 pies, '
                    'visibilidad 6.000 m. El aviso de nevada intensa para Incheon Yeongjong (la zona del aeropuerto), vigente '
                    'desde las 13:00 (KMA 12-305), se levantó a las 19:30 (KMA 12-321), y el resto de Seúl, Incheon y '
                    'Gyeonggi lo hizo a más tardar a las 20:30 (KMA 12-323, Yangpyeong) — no hay aviso de nevada intensa en '
                    'vigor en el área capitalina. Consulta con tu aerolínea y el canal oficial del Aeropuerto de Incheon '
                    'antes de salir.',
                  ],
                  [
                   'Gimhae PUS (RKPK) — 21:00 KST: despejado, −2,0 °C, sin aviso aeronáutico; sin recuento de retrasos '
                    'publicado',
                   'No hay recuento de retrasos ni cancelaciones publicado para Gimhae — consulta los paneles de vuelos en '
                    'directo directamente en el Aeropuerto de Gimhae (airport.co.kr). Observado a las 21:00 KST: despejado, '
                    '−2,0 °C (sensación −2,0 °C), viento O de 1 nudo, visibilidad superior a 10 km, techo 5.000 pies. No hay '
                    'aviso aeronáutico en vigor. Pronóstico aeronáutico hasta el 28 de diciembre: pocas nubes 22:00–03:00 '
                    '(300° 6 nudos, techo 3.000 pies, visibilidad superior a 10 km, viento cruzado L 5 nudos) y nubosidad '
                    'mayor desde las 04:00 (270° 6 nudos, techo 3.000 pies, visibilidad superior a 10 km; 12:00–16:00, 270° '
                    '12 nudos); sin lluvia ni nieve hasta el 31 de diciembre. Consulta con tu aerolínea y el canal oficial '
                    'del Aeropuerto de Gimhae antes de salir.',
                  ],
                  [
                   'Jeju CJU (RKPC) — 21:00 KST: lluvia, 5,4 °C, visibilidad superior a 10 km; cizalladura y viento fuerte '
                    'hasta las 00:00 del 28 dic',
                   'Los recuentos de retrasos y cancelaciones de las 13:30 KST han caducado — consulta los paneles de vuelos '
                    'en directo directamente en el Aeropuerto de Jeju (airport.co.kr). Observado a las 21:00 KST: lluvia, 5,4 '
                    '°C (sensación 1,9 °C), viento NNO de 12 nudos, visibilidad superior a 10 km, techo 3.000 pies, '
                    'precipitación de hoy 1,4 mm. Avisos aeronáuticos en vigor: cizalladura en despegue y aterrizaje (desde '
                    'el 25 de diciembre a las 12:00) hasta las 00:00 del 28 de diciembre, y viento fuerte (desde las 15:19) '
                    'hasta las 00:00 del 28 de diciembre — ampliado desde las 21:00. Pronóstico aeronáutico: 22:00–23:00 '
                    'aguanieve, viento 300° 18 nudos, visibilidad 6.000 m, techo 1.500 pies, viento cruzado L 14 nudos '
                    '(variación temporal); nubosidad mayor desde las 00:00 del 28 de diciembre (300° 15 nudos hasta la 01:00, '
                    'luego 280° 10 nudos; visibilidad superior a 10 km, techo 1.500 pies). Consulta con tu aerolínea y el '
                    'canal oficial del Aeropuerto de Jeju antes de salir.',
                  ],
                 ],
                ],
               }

for _lang, _pair in AIRPORT_LIVE.items():
    PAGES[_lang]['airport_h'], PAGES[_lang]['airport_rows'] = _pair

AIRPORT_SRC = {
               'en': [
                [
                 'KAC airport weather — Incheon',
                 [
                  '{src_short}, 21:30 KST',
                  'Korea Airports Corporation — AMO (amo.kma.go.kr)',
                  'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKSI',
                  'Incheon Airport observation 21:30 KST — mostly cloudy, 1.5 °C (feels −3.8 °C), wind WSW 13 kt, '
                   'visibility over 10 km, ceiling 4,500 ft, 0.5 mm precipitation today; no airport warning in effect. '
                   'Forecast: 22:00–02:00 mostly cloudy, 260° 15 kt, ceiling 1,200 ft, visibility 6,000 m, crosswind R 14 '
                   'kt; 03:00–05:00 on 28 Dec snow, 290° 12 kt, ceiling 800 ft, visibility 2,500 m, crosswind R 8 kt; '
                   '06:00–16:00 few clouds, 340° 10 kt, ceiling 3,000 ft, visibility 6,000 m.',
                 ],
                ],
                [
                 'KAC airport weather — Gimhae',
                 [
                  '{src_short}, 21:00 KST',
                  'Korea Airports Corporation — AMO (amo.kma.go.kr)',
                  'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPK',
                  'Gimhae Airport observation 21:00 KST — clear, −2.0 °C (feels −2.0 °C), wind W 1 kt, visibility over 10 '
                   'km, ceiling 5,000 ft; no airport warning in effect. Forecast: 22:00–03:00 few clouds, 300° 6 kt, ceiling '
                   '3,000 ft, visibility over 10 km, crosswind L 5 kt; from 04:00 mostly cloudy, 270° 6 kt, ceiling 3,000 '
                   'ft, visibility over 10 km (12:00–16:00 12 kt); no rain or snow in the forecast to 31 Dec.',
                 ],
                ],
                [
                 'KAC airport weather — Jeju',
                 [
                  '{src_short}, 21:00 KST',
                  'Korea Airports Corporation — AMO (amo.kma.go.kr)',
                  'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPC',
                  'Jeju Airport observation 21:00 KST — rain, 5.4 °C (feels 1.9 °C), wind NNW 12 kt, visibility over 10 km, '
                   'ceiling 3,000 ft, daily precipitation 1.4 mm. Airport warnings: windshear climb-out and approach 25 Dec '
                   '12:00 – 28 Dec 00:00; strong wind 27 Dec 15:19 – 28 Dec 00:00. Forecast: 22:00–23:00 sleet, 300° 18 kt, '
                   'ceiling 1,500 ft, visibility 6,000 m, crosswind L 14 kt (temporarily variable); mostly cloudy from 00:00 '
                   'on 28 Dec, 300° 15 kt to 01:00 then 280° 10 kt, ceiling 1,500 ft, visibility over 10 km.',
                 ],
                ],
                [
                 'KMA short-term outlook',
                 [
                  '{src_short}, 04:50 KST',
                  'KMA (weather.go.kr)',
                  'https://www.weather.go.kr/w/special-report/list.do?date=2026-12-27&kind=cmt&stn=109',
                  'short-term outlook 12-53 (issued 04:50 on 27 December 2026, Seoul·Incheon·Gyeonggi, to 30 December): '
                   'snow 2–7 cm (27–28 Dec); heavy snow 15:00–18:00 in Seoul·Incheon·north-west Gyeonggi, 15:00–18:00 to '
                   '00:00–03:00 in north-east Gyeonggi, and 03:00–06:00 in Seoul·Incheon·Gyeonggi except the north-east, at '
                   '1–3 cm an hour possible. KMA 11:00 short-term forecast: Seoul·Incheon·Gyeonggi 2–7 cm to 28 December.',
                 ],
                ],
                [
                 'Incheon Airport — official',
                 [
                  '{src_short}',
                  'Incheon International Airport (airport.kr)',
                  'https://www.airport.kr/ap_en/index.do',
                  'official airport channel — check live flight boards, flight status and airline notices before departing.',
                 ],
                ],
                [
                 'Gimhae Airport — official',
                 [
                  '{src_short}',
                  'Gimhae International Airport (airport.co.kr)',
                  'https://www.airport.co.kr/gimhae/index.do',
                  'official airport channel — check live departures and arrivals before departing.',
                 ],
                ],
                [
                 'Jeju Airport — official',
                 [
                  '{src_short}',
                  'Jeju International Airport (airport.co.kr)',
                  'https://www.airport.co.kr/jeju/index.do',
                  'official airport channel — check live departures and arrivals before departing.',
                 ],
                ],
               ],
               'ja': [
                [
                 '空港公社 航空気象 — 仁川',
                 [
                  '{src_short}, 21:30 KST',
                  '韓国空港公社 — 航空気象 (amo.kma.go.kr)',
                  'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKSI',
                  '仁川空港の観測（21:30 KST）— '
                   '雲が多く1.5℃（体感−3.8℃）、西南西の風13ノット、視程10km以上、雲底4,500フィート、本日の降水量0.5mm、空港特報の発効なし。予報：22:00〜02:00 '
                   '雲が多く・260°15ノット・雲底1,200フィート・視程6,000m・右横風14ノット／28日03:00〜05:00 '
                   '雪・290°12ノット・雲底800フィート・視程2,500m・右横風8ノット／06:00〜16:00 雲が少なく・340°10ノット・雲底3,000フィート・視程6,000m。',
                 ],
                ],
                [
                 '空港公社 航空気象 — 金海',
                 [
                  '{src_short}, 21:00 KST',
                  '韓国空港公社 — 航空気象 (amo.kma.go.kr)',
                  'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPK',
                  '金海空港の観測（21:00 KST）— 晴れ、−2.0℃（体感−2.0℃）、西の風1ノット、視程10km以上、雲底5,000フィート、空港特報の発効なし。予報：22:00〜03:00 '
                   '雲少なく・300°6ノット・雲底3,000フィート・視程10km以上・左横風5ノット／04:00以降 '
                   '曇り・270°6ノット・雲底3,000フィート・視程10km以上（12:00〜16:00は12ノット）／31日までの予報に雨雪なし。',
                 ],
                ],
                [
                 '空港公社 航空気象 — 済州',
                 [
                  '{src_short}, 21:00 KST',
                  '韓国空港公社 — 航空気象 (amo.kma.go.kr)',
                  'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPC',
                  '済州空港の観測（21:00 KST）— '
                   '雨、5.4℃（体感1.9℃）、北北西の風12ノット、視程10km以上、雲底3,000フィート、日降水量1.4mm。空港特報：ウインドシア（離陸・着陸）25日12:00〜28日00:00、強風 '
                   '27日15:19〜28日00:00。予報：22:00〜23:00 みぞれ・300°18ノット・雲底1,500フィート・視程6,000m・左横風14ノット（一時的変動）／28日00:00以降 '
                   '曇り・01:00までは300°15ノット、その後280°10ノット・雲底1,500フィート・視程10km以上。',
                 ],
                ],
                [
                 '気象庁 短期展望',
                 [
                  '{src_short}, 04:50 KST',
                  '気象庁 (weather.go.kr)',
                  'https://www.weather.go.kr/w/special-report/list.do?date=2026-12-27&kind=cmt&stn=109',
                  '短期展望 '
                   '第12-53号（2026年12月27日04:50発表、ソウル・仁川・京畿道、30日まで）：降雪2〜7cm（27〜28日）。大雪の時間帯は、ソウル・仁川・京畿北西部が15:00〜18:00、京畿北東部が15:0'
                   '0〜18:00〜00:00〜03:00、それ以外のソウル・仁川・京畿道が03:00〜06:00で、1時間1〜3cmの雪のおそれ。気象庁11:00の短期予報：ソウル・仁川・京畿道 2〜7cm（28日まで）。',
                 ],
                ],
                [
                 '仁川国際空港 — 公式',
                 [
                  '{src_short}',
                  '仁川国際空港 (airport.kr)',
                  'https://www.airport.kr/ap_en/index.do',
                  '空港の公式発表 — 出発前に最新の運航ボード・運航状況と航空会社のお知らせを確認。',
                 ],
                ],
                [
                 '金海国際空港 — 公式',
                 [
                  '{src_short}',
                  '金海国際空港 (airport.co.kr)',
                  'https://www.airport.co.kr/gimhae/index.do',
                  '空港の公式発表 — 出発前に最新の出発・到着案内を確認。',
                 ],
                ],
                [
                 '済州国際空港 — 公式',
                 [
                  '{src_short}',
                  '済州国際空港 (airport.co.kr)',
                  'https://www.airport.co.kr/jeju/index.do',
                  '空港の公式発表 — 出発前に最新の出発・到着案内を確認。',
                 ],
                ],
               ],
               'tw': [
                [
                 '空港公社 航空氣象 — 仁川',
                 [
                  '{src_short}, 21:30 KST',
                  '韓國空港公社 — 航空氣象 (amo.kma.go.kr)',
                  'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKSI',
                  '仁川機場觀測（21:30 KST）— 多雲、1.5°C（體感 −3.8°C）、西南西風 13 節、能見度 10 公里以上、雲底 4,500 英尺、今日降水 0.5 '
                   '公釐，機場特報未生效。預報：22:00〜02:00 多雲・260° 15 節・雲底 1,200 英尺・能見度 6,000 公尺・右側風 14 節／28 日 03:00〜05:00 雪・290° 12 節・雲底 '
                   '800 英尺・能見度 2,500 公尺・右側風 8 節／06:00〜16:00 少雲・340° 10 節・雲底 3,000 英尺・能見度 6,000 公尺。',
                 ],
                ],
                [
                 '空港公社 航空氣象 — 金海',
                 [
                  '{src_short}, 21:00 KST',
                  '韓國空港公社 — 航空氣象 (amo.kma.go.kr)',
                  'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPK',
                  '金海機場觀測（21:00 KST）— 晴朗、−2.0°C（體感 −2.0°C）、西風 1 節、能見度 10 公里以上、雲底 5,000 英尺，機場特報未生效。預報：22:00〜03:00 少雲・300° 6 '
                   '節・雲底 3,000 英尺・能見度 10 公里以上・左側風 5 節／04:00 起多雲・270° 6 節・雲底 3,000 英尺・能見度 10 公里以上（12:00〜16:00 為 12 節）／至 31 '
                   '日預報無雨雪。',
                 ],
                ],
                [
                 '空港公社 航空氣象 — 濟州',
                 [
                  '{src_short}, 21:00 KST',
                  '韓國空港公社 — 航空氣象 (amo.kma.go.kr)',
                  'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPC',
                  '濟州機場觀測（21:00 KST）— 雨、5.4°C（體感 1.9°C）、北北西風 12 節、能見度 10 公里以上、雲底 3,000 英尺、日降水 1.4 公釐。機場特報：風切（起飛・降落）25 日 '
                   '12:00〜28 日 00:00、強風 27 日 15:19〜28 日 00:00。預報：22:00〜23:00 雨夾雪・300° 18 節・雲底 1,500 英尺・能見度 6,000 公尺・左側風 14 '
                   '節（暫時性變動）／28 日 00:00 起多雲・01:00 前 300° 15 節，之後 280° 10 節・雲底 1,500 英尺・能見度 10 公里以上。',
                 ],
                ],
                [
                 '氣象廳 短期展望',
                 [
                  '{src_short}, 04:50 KST',
                  '氣象廳 (weather.go.kr)',
                  'https://www.weather.go.kr/w/special-report/list.do?date=2026-12-27&kind=cmt&stn=109',
                  '短期展望第 12-53 號（2026 年 12 月 27 日 04:50 發布，首爾・仁川・京畿道，至 30 日）：降雪 2〜7 公分（27〜28 日）。大雪時段：首爾・仁川・京畿西北部 '
                   '15:00〜18:00、京畿東北部 15:00〜18:00〜00:00〜03:00、其餘首爾・仁川・京畿道 03:00〜06:00，可能每小時 1〜3 公分。氣象廳 11:00 短期預報：首爾・仁川・京畿道 '
                   '2〜7 公分（至 28 日）。',
                 ],
                ],
                [
                 '仁川國際機場 — 官方',
                 [
                  '{src_short}',
                  '仁川國際機場 (airport.kr)',
                  'https://www.airport.kr/ap_en/index.do',
                  '機場官方管道 — 出發前確認最新運航看板、航班狀況與航空公司公告。',
                 ],
                ],
                [
                 '金海國際機場 — 官方',
                 [
                  '{src_short}',
                  '金海國際機場 (airport.co.kr)',
                  'https://www.airport.co.kr/gimhae/index.do',
                  '機場官方管道 — 出發前確認最新出發・抵達資訊。',
                 ],
                ],
                [
                 '濟州國際機場 — 官方',
                 [
                  '{src_short}',
                  '濟州國際機場 (airport.co.kr)',
                  'https://www.airport.co.kr/jeju/index.do',
                  '機場官方管道 — 出發前確認最新出發・抵達資訊。',
                 ],
                ],
               ],
               'cn': [
                [
                 '机场公社 航空气象 — 仁川',
                 [
                  '{src_short}, 21:30 KST',
                  '韩国机场公社 — 航空气象 (amo.kma.go.kr)',
                  'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKSI',
                  '仁川机场观测（21:30 KST）— 多云、1.5°C（体感 −3.8°C）、西南西风 13 节、能见度 10 公里以上、云底 4,500 英尺、今日降水 0.5 '
                   '毫米，机场特报未生效。预报：22:00〜02:00 多云・260° 15 节・云底 1,200 英尺・能见度 6,000 米・右侧风 14 节／28 日 03:00〜05:00 雪・290° 12 节・云底 '
                   '800 英尺・能见度 2,500 米・右侧风 8 节／06:00〜16:00 少云・340° 10 节・云底 3,000 英尺・能见度 6,000 米。',
                 ],
                ],
                [
                 '机场公社 航空气象 — 金海',
                 [
                  '{src_short}, 21:00 KST',
                  '韩国机场公社 — 航空气象 (amo.kma.go.kr)',
                  'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPK',
                  '金海机场观测（21:00 KST）— 晴朗、−2.0°C（体感 −2.0°C）、西风 1 节、能见度 10 公里以上、云底 5,000 英尺，机场特报未生效。预报：22:00〜03:00 少云・300° 6 '
                   '节・云底 3,000 英尺・能见度 10 公里以上・左侧风 5 节／04:00 起多云・270° 6 节・云底 3,000 英尺・能见度 10 公里以上（12:00〜16:00 为 12 节）／至 31 '
                   '日预报无雨雪。',
                 ],
                ],
                [
                 '机场公社 航空气象 — 济州',
                 [
                  '{src_short}, 21:00 KST',
                  '韩国机场公社 — 航空气象 (amo.kma.go.kr)',
                  'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPC',
                  '济州机场观测（21:00 KST）— 雨、5.4°C（体感 1.9°C）、北北西风 12 节、能见度 10 公里以上、云底 3,000 英尺、日降水 1.4 毫米。机场特报：风切（起飞・降落）25 日 '
                   '12:00〜28 日 00:00、强风 27 日 15:19〜28 日 00:00。预报：22:00〜23:00 雨夹雪・300° 18 节・云底 1,500 英尺・能见度 6,000 米・左侧风 14 '
                   '节（暂时性变动）／28 日 00:00 起多云・01:00 前 300° 15 节，之后 280° 10 节・云底 1,500 英尺・能见度 10 公里以上。',
                 ],
                ],
                [
                 '气象厅 短期展望',
                 [
                  '{src_short}, 04:50 KST',
                  '气象厅 (weather.go.kr)',
                  'https://www.weather.go.kr/w/special-report/list.do?date=2026-12-27&kind=cmt&stn=109',
                  '短期展望第 12-53 号（2026 年 12 月 27 日 04:50 发布，首尔・仁川・京畿道，至 30 日）：降雪 2〜7 厘米（27〜28 日）。大雪时段：首尔・仁川・京畿西北部 '
                   '15:00〜18:00、京畿东北部 15:00〜18:00〜00:00〜03:00、其余首尔・仁川・京畿道 03:00〜06:00，可能每小时 1〜3 厘米。气象厅 11:00 短期预报：首尔・仁川・京畿道 '
                   '2〜7 厘米（至 28 日）。',
                 ],
                ],
                [
                 '仁川国际机场 — 官方',
                 [
                  '{src_short}',
                  '仁川国际机场 (airport.kr)',
                  'https://www.airport.kr/ap_en/index.do',
                  '机场官方渠道 — 出发前确认最新运航看板、航班状况与航空公司公告。',
                 ],
                ],
                [
                 '金海国际机场 — 官方',
                 [
                  '{src_short}',
                  '金海国际机场 (airport.co.kr)',
                  'https://www.airport.co.kr/gimhae/index.do',
                  '机场官方渠道 — 出发前确认最新出发・抵达信息。',
                 ],
                ],
                [
                 '济州国际机场 — 官方',
                 [
                  '{src_short}',
                  '济州国际机场 (airport.co.kr)',
                  'https://www.airport.co.kr/jeju/index.do',
                  '机场官方渠道 — 出发前确认最新出发・抵达信息。',
                 ],
                ],
               ],
               'es': [
                [
                 'Meteorología aeroportuaria KAC — Incheon',
                 [
                  '{src_short}, 21:30 KST',
                  'Korea Airports Corporation — AMO (amo.kma.go.kr)',
                  'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKSI',
                  'Observación del Aeropuerto de Incheon a las 21:30 KST — nubosidad mayor, 1,5 °C (sensación −3,8 °C), '
                   'viento OSO de 13 nudos, visibilidad superior a 10 km, techo 4.500 pies, 0,5 mm de precipitación hoy; sin '
                   'aviso aeronáutico en vigor. Pronóstico: 22:00–02:00 nubosidad mayor, 260° 15 nudos, techo 1.200 pies, '
                   'visibilidad 6.000 m, viento cruzado R 14 nudos; 03:00–05:00 del 28 dic nieve, 290° 12 nudos, techo 800 '
                   'pies, visibilidad 2.500 m, viento cruzado R 8 nudos; 06:00–16:00 pocas nubes, 340° 10 nudos, techo 3.000 '
                   'pies, visibilidad 6.000 m.',
                 ],
                ],
                [
                 'Meteorología aeroportuaria KAC — Gimhae',
                 [
                  '{src_short}, 21:00 KST',
                  'Korea Airports Corporation — AMO (amo.kma.go.kr)',
                  'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPK',
                  'Observación del Aeropuerto de Gimhae a las 21:00 KST — despejado, −2,0 °C (sensación −2,0 °C), viento O '
                   'de 1 nudo, visibilidad superior a 10 km, techo 5.000 pies; sin aviso aeronáutico en vigor. Pronóstico: '
                   '22:00–03:00 pocas nubes, 300° 6 nudos, techo 3.000 pies, visibilidad superior a 10 km, viento cruzado L '
                   '5 nudos; desde las 04:00 nubosidad mayor, 270° 6 nudos, techo 3.000 pies, visibilidad superior a 10 km '
                   '(12:00–16:00, 12 nudos); sin lluvia ni nieve hasta el 31 dic.',
                 ],
                ],
                [
                 'Meteorología aeroportuaria KAC — Jeju',
                 [
                  '{src_short}, 21:00 KST',
                  'Korea Airports Corporation — AMO (amo.kma.go.kr)',
                  'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPC',
                  'Observación del Aeropuerto de Jeju a las 21:00 KST — lluvia, 5,4 °C (sensación 1,9 °C), viento NNO de 12 '
                   'nudos, visibilidad superior a 10 km, techo 3.000 pies, precipitación diaria 1,4 mm. Avisos aeronáuticos: '
                   'cizalladura en despegue y aproximación 25 dic 12:00 – 28 dic 00:00; viento fuerte 27 dic 15:19 – 28 dic '
                   '00:00. Pronóstico: 22:00–23:00 aguanieve, 300° 18 nudos, techo 1.500 pies, visibilidad 6.000 m, viento '
                   'cruzado L 14 nudos (variación temporal); desde las 00:00 del 28 dic nubosidad mayor, 300° 15 nudos hasta '
                   'la 01:00 y luego 280° 10 nudos, techo 1.500 pies, visibilidad superior a 10 km.',
                 ],
                ],
                [
                 'Perspectiva a corto plazo KMA',
                 [
                  '{src_short}, 04:50 KST',
                  'KMA (weather.go.kr)',
                  'https://www.weather.go.kr/w/special-report/list.do?date=2026-12-27&kind=cmt&stn=109',
                  'perspectiva a corto plazo 12-53 (emitida el 27 de diciembre de 2026 a las 04:50, Seúl·Incheon·Gyeonggi, '
                   'hasta el 30 de diciembre): nieve 2–7 cm (27–28 dic); nieve intensa 15:00–18:00 en Seúl·Incheon·noroeste '
                   'de Gyeonggi, 15:00–18:00 a 00:00–03:00 en el noreste de Gyeonggi y 03:00–06:00 en Seúl·Incheon·Gyeonggi '
                   'salvo el noreste, con 1–3 cm por hora posibles. Pronóstico a corto plazo de la KMA de las 11:00: '
                   'Seúl·Incheon·Gyeonggi 2–7 cm hasta el 28 de diciembre.',
                 ],
                ],
                [
                 'Aeropuerto de Incheon — oficial',
                 [
                  '{src_short}',
                  'Aeropuerto Internacional de Incheon (airport.kr)',
                  'https://www.airport.kr/ap_en/index.do',
                  'canal oficial del aeropuerto — consulta los paneles de vuelos en directo, el estado de vuelos y los '
                   'avisos de las aerolíneas antes de salir.',
                 ],
                ],
                [
                 'Aeropuerto de Gimhae — oficial',
                 [
                  '{src_short}',
                  'Aeropuerto Internacional de Gimhae (airport.co.kr)',
                  'https://www.airport.co.kr/gimhae/index.do',
                  'canal oficial del aeropuerto — consulta las salidas y llegadas en directo antes de salir.',
                 ],
                ],
                [
                 'Aeropuerto de Jeju — oficial',
                 [
                  '{src_short}',
                  'Aeropuerto Internacional de Jeju (airport.co.kr)',
                  'https://www.airport.co.kr/jeju/index.do',
                  'canal oficial del aeropuerto — consulta las salidas y llegadas en directo antes de salir.',
                 ],
                ],
               ],
              }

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
