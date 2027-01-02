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
WEEKDAY_JA = ['月', '火', '水', '木', '金', '土', '日']
WEEKDAY_ZH = ['一', '二', '三', '四', '五', '六', '日']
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
        # 2027-01-02 P0: JA/TW/CN alerts copy carried {es_long} (the Spanish
        # weekday date "sábado 2 de enero de 2027") — each edition now has its
        # own long date with weekday, built from the same stamp.
        'ja_long': '%d年%d月%d日（%s）' % (d.year, d.month, d.day, WEEKDAY_JA[d.weekday()]),
        'tw_long': '%d 年 %d 月 %d 日（週%s）' % (d.year, d.month, d.day, WEEKDAY_ZH[d.weekday()]),
        'cn_long': '%d 年 %d 月 %d 日（周%s）' % (d.year, d.month, d.day, WEEKDAY_ZH[d.weekday()]),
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
        # 2027-01-01: / is the English canonical home; /en/ is a redirect stub to it
        return {'en': '/', 'ja': '/ja/', 'tw': '/tw/', 'cn': '/cn/', 'es': '/es/'}[lang]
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
        # 2027-01-01 index step 1: the EN KTX booking-open calculator (0 links from the alerts page before)
        ('KTX / train tickets — when booking opens (2 months ahead, 07:00 KST)', '/tools/ktx-open/'),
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
        # 2027-01-01 index step 1: Seollal (Feb 5–13) Seoul / Busan / Jeju — the TW alerts page had 0 links to them
        ('春節（2月5–13日）首爾哪裡有開', '/tw/near/seoul/seoul-open-seollal/'),
        ('春節（2月5–13日）釜山哪裡有開', '/tw/near/busan/busan-open-seollal/'),
        ('春節（2月5–13日）濟州哪裡有開', '/tw/near/jeju/jeju-open-seollal/'),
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
        ('K-ETA', '暂时免签延长至 2027 年 12 月 31 日（法务部，11 月 23 日）。免签入境者仍须在抵达前 3 天内提交 e-Arrival Card — 但入口网站维护期间（2026 年 12 月 14 日至 2027 年 1 月 25 日）改为机上或机场填纸本。注意：K-ETA 免除 ≠ 中国护照免签 — 中国大陆护照不在 22 个免除国家・地区名单内；个人自由行需签证，团体（3 人以上・指定旅行社・最长 15 天，至 2027-12-31）与济州直航（含个人・30 天）另有免签条件 — <a href="/cn/arrive/jeju/">3 条判定（2027-01-02 核对）</a>。'),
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
        # 2027-01-01 index step 1: Seollal (Feb 5–13) Seoul / Busan / Jeju + the CN KTX booking-open calculator
        ('2027年春节（2月5–13日）首尔哪里开门', '/cn/near/seoul/seoul-open-seollal/'),
        ('2027年春节（2月5–13日）釜山哪里开门', '/cn/near/busan/busan-open-seollal/'),
        ('2027年春节（2月5–13日）济州哪里开门', '/cn/near/jeju/jeju-open-seollal/'),
        ('KTX 车票开售时间计算器（出发前 2 个月 07:00 KST）', '/tools/ktx-open/'),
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


DAY_COPY = {'en': {'for': '2027-01-02',
        'calm': False,
        'title': 'Sat 2 Jan: no closures; west-coast snow; Jeju flights hit',
        'desc': 'Saturday 2 Jan: none of the 109 closes. Heavy-snow warning Buan Wido-myeon; advisory west '
                'coast·Jeju highlands; Jeju Airport 14 cancelled, 19 delayed.',
        'h1': 'Seoul, {en_day}: nobody closes, and the snow advisories move to the west coast as Jeju flights pile '
              'up',
        'badge': 'TODAY — NO REGULAR CLOSURE: 98 OPEN · 7 NOTICE · 4 UNCONFIRMED · HEAVY-SNOW WARNING JEONBUK (BUAN '
                 'WIDO-MYEON 11:30 01-64) · HEAVY-SNOW ADVISORY CHUNGNAM (SEOCHEON 16:10 01-74; BORYEONG ISLANDS '
                 '11:10 01-63), JEONBUK (GIMJE·GUNSAN EXCEPT OKDO-MYEON 17:30 01-75; GOCHANG·BUAN EXCEPT WIDO-MYEON '
                 '04:40 01-52; GUNSAN OKDO-MYEON EXCEPT EOCHEONGDO 08:30 01-58; GUNSAN EOCHEONGDO 10:10 01-62), '
                 'JEONNAM·GWANGJU (HAMPYEONG·YEONGGWANG EXCEPT NAKWOL-MYEON·MUAN NORTH·SOUTH 06:00 01-55; YEONGGWANG '
                 'NAKWOL-MYEON 09:30 01-60), JEJU HIGHLANDS · PRELIMINARY HEAVY SNOW ULLEUNGDO·DOKDO 21:00–24:00 '
                 '(01-7) · NO STRONG-WIND WARNING · STRONG-WIND ADVISORY SEHAEDO 12:30 (01-66)·CHUNGBUK DANYANG '
                 '15:30 (01-72)·JEONBUK GUNSAN EOCHEONGDO 14:30 (01-70)·JEONNAM·GWANGJU (MOKPO·JINDO·YEONGGWANG '
                 'NAKWOL-MYEON·HAENAM NORTH·SOUTH·WANDO EXCEPT YEOSEODO·MUAN NORTH 13:30 01-69; YEOSU 15:00 '
                 '01-71)·JEJU·ULLEUNGDO·DOKDO·GYEONGBUK (LIFT 21:00 01-76) · COLD-WAVE WARNING GANGWON '
                 '(CHEORWON)·BONGHWA MOUNTAIN · COLD-WAVE ADVISORY SEOUL·INCHEON·GYEONGGI · DRY ADVISORY BUSAN·ULSAN '
                 '10:00 01-61 · JEJU AIRPORT 1 PRE-CANCELLED·14 CANCELLED·19 DELAYED (CODESHARE EXCLUDED) · INCHEON '
                 'WIND SHEAR 16:02–21:00 (2)',
        'sub': 'Checked {en_long}, {time} KST. Today is Saturday 2 January 2027, the first weekend of the year, and '
               'none of the checked 109 closes today on a regular day off: 98 are open, 7 open with a notice and the '
               "other four are street-level anchors not yet confirmed (checked weekly). Today's daily check "
               'confirmed 105 of the 109 — 98 open, 7 open with a notice. Saturday hours: Gyeongbokgung 09:00–17:00 '
               '(last entry 16:00), Deoksugung 09:00–21:00, Jongmyo general viewing 09:00–17:30 (last entry 16:30; '
               'Saturday is not a timed-tour day), the National Museum of Korea 09:30–21:00 (Saturday night '
               'opening), MMCA Seoul 10:00–21:00, Leeum 10:00–18:00, Seoul Sky 10:30–23:00, Coex Aquarium '
               '10:00–20:00 (last entry 19:00) and DDP 10:00–20:00. The N Seoul Tower observatory is closed from 1 '
               'January to 31 March (the cable car runs 10:00–23:00). The Seoul Plaza ice rink runs 10:00–00:30 at '
               '₩1,000 (to 9 February); Seoul Light Gwanghwamun 18:00–23:00 and the Gwanghwamun Market 17:30–22:30 '
               '(to 10 January); the Seoul Lantern Festival on Cheonggyecheon 18:00–23:00 (to 31 January); the Seoul '
               'Winter Festival runs to 31 January. Tomorrow, Sunday 3 January, six places close for their Sunday '
               'day off — Euljiro Golden Pork Belly Alley (#1), Namdaemun Market (#10), Yangdaejang (#39), Daesong '
               'Galbi (#49), Jinju-jip (#53) and Kim Hee-seon Jeju Momguk (#102). The e-Arrival Card portal stays '
               'offline to 25 January 2027 — write the paper arrival card on the plane; Seoul Metro lists a protest '
               'at Seoul Station (Line 4) at 08:00 and at City Hall (Line 2) at 14:00 on Monday 4 January. Weather: '
               'the KMA warning table at {time} KST (latest report 01-76, issued 18:00 today) has no strong-wind '
               'warning in effect. A strong-wind advisory covers Seohaedo (Baengnyeongdo·Daecheongdo, from 12:30, '
               '01-66; lift 2 January night 21:00–24:00), Chungbuk (Danyang, from 15:30, 01-72; lift 3 January dawn '
               '03:00–06:00), Jeonbuk (Gunsan Eocheongdo from 14:30, 01-70; lift 21:00–24:00), Jeonnam·Gwangju '
               '(Mokpo, Jindo, Yeonggwang Nakwol-myeon, Haenam north·south, Wando except Yeoseodo and Muan north '
               'from 13:30, 01-69; Yeosu from 15:00, 01-71; lift 21:00–24:00 — Sinan except Heuksan-myeon from '
               '11:50, 01-65; Geomundo·Chodo, Wando Yeoseodo, Heuksando·Hongdo; lift 3 January dawn 03:00–06:00), '
               'Jeju City west·north·east·mid-mountain and Seogwipo west (lift 21:00–24:00), Ulleungdo·Dokdo (lift 3 '
               'January night 21:00–24:00) and Gyeongbuk (Yeongdeok·Pohang·Yeongyang mountain·Bonghwa mountain·Uljin '
               'plains and mountain·Gyeongju mid-north·east·south·west; lifted at 21:00 by 01-76); the Gangwon '
               'advisory was lifted at 18:00 (01-76). A heavy-snow warning covers Jeonbuk (Buan Wido-myeon, raised '
               'at 11:30, 01-64). A heavy-snow advisory covers Chungnam (Seocheon from 16:10, 01-74; Boryeong '
               'islands from 11:10, 01-63), Jeonbuk (Gimje·Gunsan except Okdo-myeon from 17:30, 01-75; Gochang, Buan '
               'except Wido-myeon from 04:40, 01-52; Gunsan Okdo-myeon except Eocheongdo from 08:30, 01-58; Gunsan '
               'Eocheongdo from 10:10, 01-62), Jeonnam·Gwangju (Yeonggwang Nakwol-myeon from 09:30, 01-60; '
               'Hampyeong, Yeonggwang except Nakwol-myeon, Muan north·south from 06:00, 01-55) and the Jeju '
               'highlands (from 17:00 on 31 December, 12-359); a preliminary heavy-snow advisory was issued for '
               'Ulleungdo·Dokdo at 16:10 (01-7) for 21:00–24:00 tonight. Lifted today: Gimje·Jangsu at 07:00 '
               '(01-57); Imsil·Sunchang and Hamyang north-west at 08:30 (01-58); Gwangju west·east, Damyang, '
               'Jangseong and Gokseong north at 09:30 (01-60); Seohaedo at 10:00 (01-61, issued 08:50, 01-59); '
               'Jeongeup at 13:00 (01-68); Hwasun, Naju south-east·north-west and Ulleungdo·Dokdo at 16:00 (01-73); '
               'Taean and Seosan at 16:10 (01-74). A cold-wave warning covers Gangwon (Cheorwon, taking effect at '
               '21:00 today, 01-61; Samcheok mountain, Goseong mountain, Hongcheon mountain, Yanggu mountain) and '
               'Bonghwa mountain (Gyeongbuk); a cold-wave advisory covers Seoul, Incheon (except Ongjin), Gyeonggi, '
               'parts of Gangwon (Taebaek·Yeongwol·Hoengseong·Wonju·Hwacheon·Chuncheon, Donghae·Sokcho·Yangyang '
               'mountains, Pyeongchang plain·mountain, Gangneung mountain, Jeongseon plain·mountain, '
               'Hongcheon·Yanggu·Inje plains, Inje mountain), Chungnam (Cheonan·Gyeryong; '
               'Gongju·Cheongyang·Hongseong east·west from 21:00 today, 01-61), Chungbuk, Gyeongbuk '
               '(Sangju·Mungyeong·Yecheon·Yeongju·Uiseong·Cheongsong·Andong north·east-south·west, Yeongyang '
               'plain·mountain, Bonghwa plain, Uljin mountain) and Sejong north. A dry advisory covers the Gangwon '
               'east coast, Gyeongbuk (Yeongdeok·Pohang·Uljin mountain) and, from 10:00 (01-61), Busan and Ulsan. '
               'Seoul is clear, −8 °C at {time} (feels −12 °C), north-west wind 11 km/h, humidity 56%; today mostly '
               'clear, high −4 °C and low −10 °C, 0% precipitation; Sunday snow at −1/−11 °C (36%), Monday flurries '
               '−1/−7 °C (46%). Airports at 20:00 KST: Jeju showers, 4.1 °C (feels −1.2 °C), north-north-west 19 kt, '
               'visibility 10 km or more, ceiling 2,500 ft (AMO 20:00) — AMO airport advisories in effect at Jeju '
               '(3): wind shear (takeoff·landing direction) to 06:00 on 3 January and strong wind to 02:00 on 3 '
               'January. The Korea Airports Corporation board for 2 January (read 20:28 KST; codeshare duplicates '
               'excluded) lists 1 flight pre-cancelled (Air Busan BX8686 to Gimhae, 08:50 departure), 14 cancelled '
               '(departures: Korean Air KE1604 07:50, Jin Air LJ7824 07:55, Jeju Air 7C302 08:20, Korean Air KE1610 '
               "09:00 and T'way TW902 10:35 to Gwangju, Jin Air LJ7826 12:40 to Gunsan and LJ7918 16:00 to Yeosu; "
               "arrivals: T'way TW901 09:55, Korean Air KE1603 10:30, Jeju Air 7C301 11:00 and Korean Air KE1605 "
               '11:30 from Gwangju, Jin Air LJ7825 10:40 and LJ7827 15:20 from Gunsan, and Korean Air KE1161 17:50 '
               'from Gimpo) and 19 delayed (departures: Air Busan BX8970 19:50 and Korean Air KE1562 21:05 to '
               'Gimhae, Aero K RF614 20:35 and Eastar Jet ZE716 21:45 to Cheongju, Korean Air KE1326 20:40, KE1334 '
               "20:45, KE1342 20:50 and KE1284 21:10, Jeju Air 7C138 20:55 and 7C140 21:00, T'way TW730 21:05 and "
               'Parata Air WE6504 21:10 to Gimpo, Korean Air KE2067 22:00 to Beijing; arrivals: Jeju Air 7C227 20:25 '
               'from Cheongju, Jeju Air 7C139 20:40, Eastar Jet ZE225 21:10, Korean Air KE1223 21:55 and KE1235 '
               '22:15 from Gimpo, Korean Air KE1629 20:55 from Gwangju). Counting every board row including '
               "codeshare duplicates, 17 flights are cancelled (1 pre-cancelled) and 20 delayed. Gimhae's board "
               '(read 20:28 KST; codeshare duplicates excluded) lists 5 flights pre-cancelled (Air Busan BX8056 '
               '14:50 and BX8064 18:20 to Gimpo, BX8686 10:00 from Jeju, BX8053 17:45 and BX8059 21:15 from Gimpo), '
               'no cancellations and 6 delayed (international departures: Tigerair Taiwan IT607 21:00 to Taipei; '
               'domestic arrivals: Air Busan BX8970 21:05 and Korean Air KE1562 22:05 from Jeju; international '
               'arrivals: Jin Air LJ586 19:35 from Taichung, LJ528 19:55 from Sapporo and Korean Air KE1409 20:45 '
               'from Incheon); counting every row, 10 pre-cancelled and 11 delayed. Incheon: AMO 20:30: clear, −6.4 '
               '°C, feels −13.6 °C, north-west 12 kt, visibility 10 km or more, no ceiling; AMO airport advisories '
               'in effect (2): wind shear (landing direction) and wind shear (takeoff direction), 16:02–21:00 on 2 '
               'January. Its departure board at airport.kr (read 20:30 KST) lists 15 delayed departure rows (10 '
               "flights) — Korean Air KE625 20:25 (was 20:05) to Manila, T'way TW033 20:35 (20:10) to Nha Trang, "
               'Korean Air KE145 20:40 (20:20) to Changsha (Xiamen MF9082 and China Eastern MU8944 codeshares), Air '
               'Seoul RS905 20:40 (20:10) to Guam, Eastar Jet ZE561 21:10 (20:50) to Nha Trang, Korean Air KE751 '
               '21:20 (20:40) to Tokyo Haneda (Japan Airlines JL5256, Air France AF5366 and Virgin Atlantic VS5529 '
               "codeshares), T'way TW307 21:40 (20:20) to Osaka Kansai, Korean Air KE403 22:00 (20:00) to Sydney, "
               'Air Seoul RS095 22:25 (20:55) to Da Nang and Philippine Airlines PR403 23:00 (20:30) to Manila — and '
               'no cancellation (no full-day count is quoted).',
        'status_b': 'Today, Saturday 2 January: none of the checked 109 closes on a regular day off — 98 open, 7 '
                    'open with a notice, 4 unconfirmed (checked weekly). The daily check on 2 January confirmed '
                    '105/109 (98 open, 7 open with a notice). Saturday hours: Gyeongbokgung 09:00–17:00 (last entry '
                    '16:00), Deoksugung 09:00–21:00, Jongmyo general viewing 09:00–17:30 (last entry 16:30), the '
                    'National Museum of Korea 09:30–21:00 (Saturday night opening), MMCA Seoul 10:00–21:00, Leeum '
                    '10:00–18:00, Seoul Sky 10:30–23:00, Coex Aquarium 10:00–20:00, DDP 10:00–20:00. The N Seoul '
                    'Tower observatory is closed 1 January–31 March (cable car 10:00–23:00). Seoul Plaza ice rink '
                    '10:00–00:30 (₩1,000, to 9 February); Seoul Light Gwanghwamun 18:00–23:00 and Gwanghwamun Market '
                    '17:30–22:30 (to 10 January); Cheonggyecheon lanterns 18:00–23:00 (to 31 January). Weather: no '
                    "strong-wind warning is in effect — Gangwon's advisory was lifted at 18:00 and Gyeongbuk's lifts "
                    'at 21:00 (01-76). A strong-wind advisory covers Seohaedo (12:30, 01-66), Chungbuk (Danyang '
                    '15:30, 01-72), Jeonbuk (Gunsan Eocheongdo 14:30, 01-70), Jeonnam·Gwangju '
                    '(Mokpo·Jindo·Yeonggwang Nakwol-myeon·Haenam north·south·Wando except Yeoseodo·Muan north 13:30, '
                    '01-69; Yeosu 15:00, 01-71; Sinan except Heuksan-myeon 11:50, 01-65), Jeju (lift 21:00–24:00), '
                    'Ulleungdo·Dokdo and Gyeongbuk (lift 21:00). A heavy-snow warning covers Jeonbuk (Buan '
                    'Wido-myeon, 11:30, 01-64); a heavy-snow advisory covers Chungnam (Seocheon 16:10, 01-74; '
                    'Boryeong islands 11:10, 01-63), Jeonbuk (Gimje·Gunsan except Okdo-myeon 17:30, 01-75; '
                    'Gochang·Buan except Wido-myeon; Gunsan Okdo-myeon except Eocheongdo; Gunsan Eocheongdo), '
                    'Jeonnam·Gwangju (Yeonggwang Nakwol-myeon, Hampyeong, Yeonggwang except Nakwol-myeon, Muan '
                    'north·south) and the Jeju highlands; a preliminary heavy-snow advisory covers Ulleungdo·Dokdo '
                    'for 21:00–24:00 (01-7). A cold-wave warning covers Gangwon (Cheorwon from 21:00 today, '
                    'Samcheok·Goseong·Hongcheon·Yanggu mountains) and Bonghwa mountain; a cold-wave advisory covers '
                    'Seoul·Incheon (except Ongjin)·Gyeonggi and parts of Gangwon·Chungnam (Cheonan·Gyeryong; '
                    'Gongju·Cheongyang·Hongseong from 21:00)·Chungbuk·Gyeongbuk·Sejong north; a dry advisory covers '
                    'Busan·Ulsan, the Gangwon east coast and Gyeongbuk. Jeju Airport 20:00: showers, 4.1 °C, '
                    'north-north-west 19 kt, ceiling 2,500 ft; AMO advisories (3) to 06:00 on 3 January; the board '
                    'for 2 January (20:28 KST, codeshare duplicates excluded) lists 1 flight pre-cancelled (BX8686 '
                    'to Gimhae 08:50), 14 cancelled and 19 delayed (17 cancelled and 20 delayed counting every row); '
                    'Gimhae 5 pre-cancelled·6 delayed; Incheon has 2 wind-shear advisories (16:02–21:00) and its '
                    'departure board (read 20:30 KST) lists 15 delayed departure rows (10 flights).',
        'status_rows': [['Today, Sat 2 Jan',
                         'No regular closure: 98 open, 7 notice, 4 unconfirmed (105/109 checked 2 Jan). Saturday '
                         'hours: National Museum 09:30–21:00, MMCA Seoul 10:00–21:00, Jongmyo general viewing '
                         '09:00–17:30, Gyeongbokgung 09:00–17:00. N Seoul Tower observatory closed 1 Jan–31 Mar. '
                         'Heavy-snow warning Buan Wido-myeon; advisory west coast·Jeju highlands; strong-wind '
                         'advisory Seohaedo·Danyang·Jeonnam coast·Jeju·Ulleungdo·Gyeongbuk.'],
                        ['Tomorrow, Sun 3 Jan',
                         'Six Sunday closers shut (#1·10·39·49·53·102); Tongin Market open 11:00–16:00; snow −1/−11 '
                         '°C (36%). Jeju strong-wind advisories lift 2 Jan night 21:00–24:00; Gyeongbuk lifts 21:00; '
                         'Gangwon lifted 18:00.'],
                        ['Seoul today',
                         'Clear, −8 °C at {time} (feels −12 °C), north-west wind 11 km/h, humidity 56%; today mostly '
                         'clear, high −4 °C and low −10 °C, 0% precipitation; sunrise 07:46, sunset 17:24'],
                        ['Mon 4 – Thu 7 Jan',
                         'Mon 4: #35·41·61·78 + Tongin lunchbox cafe (Seoul Metro protest 08:00 Seoul Station, 14:00 '
                         'City Hall). Tue 5: #14·22·67. Wed 6: #96·101. Thu 7: no closures.']],
        'go_h': "Today's hours, and the week ahead",
        'go_lead': 'Saturday 2 January: nobody closes on a regular day off — 98 open, 7 notice, 4 unconfirmed; a '
                   'heavy-snow warning covers Buan Wido-myeon, a heavy-snow advisory covers Seocheon·Boryeong '
                   'islands and Jeonbuk, and Jeju Airport has 14 cancelled and 19 delayed.',
        'go': [['Today, Saturday 2 January',
                'No regular closure: 98 open, 7 open with a notice, 4 unconfirmed. The daily check on 2 January '
                'confirmed 105 of the 109; the four street-level anchors are checked weekly. Saturday hours: '
                'Gyeongbokgung 09:00–17:00 (last entry 16:00), Deoksugung 09:00–21:00, Jongmyo general viewing '
                '09:00–17:30 (last entry 16:30 — Saturday is not a timed-tour day), the National Museum of Korea '
                '09:30–21:00 (Saturday night opening), MMCA Seoul 10:00–21:00, Leeum 10:00–18:00, Seoul Sky '
                '10:30–23:00, Coex Aquarium 10:00–20:00 (last entry 19:00), DDP 10:00–20:00. The N Seoul Tower '
                'observatory is closed 1 January–31 March (cable car 10:00–23:00). Taejongdae’s free shuttle runs '
                '09:30–17:30 (Wednesday–Sunday); Jagalchi Market is open (next closure Tuesday 5 January).'],
               ['Capital area and Korea: what the warning table says now',
                'At {time} KST the KMA warning table (latest report 01-76, issued 18:00) has no strong-wind warning '
                'in effect. Strong-wind advisory: Seohaedo (Baengnyeongdo·Daecheongdo, 12:30 by 01-66; lift '
                '21:00–24:00), Chungbuk (Danyang, 15:30 by 01-72; lift 3 January 03:00–06:00), Jeonbuk (Gunsan '
                'Eocheongdo, 14:30 by 01-70), Jeonnam·Gwangju (Mokpo·Jindo·Yeonggwang Nakwol-myeon·Haenam '
                'north·south·Wando except Yeoseodo·Muan north 13:30 by 01-69; Yeosu 15:00 by 01-71; Sinan except '
                'Heuksan-myeon 11:50 by 01-65; Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo; lift 3 January dawn), '
                'Jeju City west·north·east·mid-mountain and Seogwipo west (lift 21:00–24:00), Ulleungdo·Dokdo (lift '
                '3 January night) and Gyeongbuk (Yeongdeok·Pohang·Yeongyang mountain·Bonghwa mountain·Uljin plains '
                "and mountain·Gyeongju mid-north·east·south·west; lift 21:00 by 01-76); Gangwon's advisory was "
                'lifted at 18:00 (01-76). Heavy-snow warning: Jeonbuk (Buan Wido-myeon, 11:30 by 01-64). Heavy-snow '
                'advisory: Chungnam (Seocheon 16:10 by 01-74; Boryeong islands 11:10 by 01-63), Jeonbuk '
                '(Gimje·Gunsan except Okdo-myeon 17:30 by 01-75; Gochang·Buan except Wido-myeon 04:40 by 01-52; '
                'Gunsan Okdo-myeon except Eocheongdo 08:30 by 01-58; Gunsan Eocheongdo 10:10 by 01-62), '
                'Jeonnam·Gwangju (Yeonggwang Nakwol-myeon 09:30 by 01-60; Hampyeong·Yeonggwang except '
                'Nakwol-myeon·Muan north·south 06:00 by 01-55) and the Jeju highlands (from 17:00 on 31 December, '
                '12-359). Preliminary heavy-snow advisory: Ulleungdo·Dokdo 21:00–24:00 tonight (01-7, 16:10). Lifted '
                'today: Gimje·Jangsu 07:00 (01-57); Imsil·Sunchang and Hamyang north-west 08:30 (01-58); Gwangju '
                'west·east·Damyang·Jangseong·Gokseong north 09:30 (01-60); Seohaedo 10:00 (01-61); Jeongeup 13:00 '
                '(01-68); Hwasun·Naju south-east·north-west·Ulleungdo·Dokdo 16:00 (01-73); Taean·Seosan 16:10 '
                '(01-74); Gangwon strong wind 18:00 (01-76). Cold-wave warning: Gangwon (Cheorwon from 21:00 today '
                'by 01-61; Samcheok·Goseong·Hongcheon·Yanggu mountains) and Bonghwa mountain; cold-wave advisory: '
                'Seoul, Incheon (except Ongjin), Gyeonggi, parts of Gangwon, Chungnam (Cheonan·Gyeryong; '
                'Gongju·Cheongyang·Hongseong east·west from 21:00 today by 01-61), Chungbuk, Gyeongbuk, Sejong '
                'north. Dry advisory: Gangwon east coast, Gyeongbuk, Busan and Ulsan (from 10:00 by 01-61). Seoul: '
                'clear, −8 °C at {time} (feels −12 °C), north-west 11 km/h, humidity 56%; today mostly clear −4/−10 '
                '°C, 0%; Sunday snow −1/−11 °C (36%).'],
               ['The week ahead',
                'Sunday 3 January: six Sunday closers shut — Euljiro Golden Pork Belly Alley (#1), Namdaemun Market '
                '(#10), Yangdaejang (#39), Daesong Galbi (#49), Jinju-jip (#53) and Kim Hee-seon Jeju Momguk (#102); '
                'Tongin Market is open 11:00–16:00. Monday 4 January: Seongsan Ilchulbong, Yukhoe Jamaejip, '
                'Deoksugung and Leeum close, with Tongin’s lunchbox cafe; Seoul Metro protest notices at Seoul '
                'Station (Line 4) 08:00 and City Hall (Line 2) 14:00. Tuesday 5 January: Gyeongbokgung, Jongmyo and '
                'Jagalchi Market close. Wednesday 6 January: Manjanggul and Jamae Guksu close. Thursday 7 January: '
                'no closures.'],
               ['Jeju Airport and the airports today',
                'Jeju at 20:00 KST: showers, 4.1 °C (feels −1.2 °C), north-north-west 19 kt, visibility 10 km or '
                'more, ceiling 2,500 ft (AMO 20:00 observation). AMO airport advisories in effect at Jeju (re-read '
                '{time} KST): 3 — wind shear (takeoff direction) and wind shear (landing direction) 22:02 on 31 '
                'December – 06:00 on 3 January; strong wind 21:00 on 31 December – 02:00 on 3 January. Flights for 2 '
                'January (Korea Airports Corporation board, read 20:28 KST; codeshare duplicates excluded): 1 flight '
                'pre-cancelled (Air Busan BX8686, 08:50 to Gimhae); 14 cancelled (to Gwangju: Korean Air KE1604 '
                "07:50, Jeju Air 7C302 08:20, Korean Air KE1610 09:00, T'way TW902 10:35; to Gunsan: Jin Air LJ7824 "
                "07:55, LJ7826 12:40; to Yeosu: Jin Air LJ7918 16:00; from Gwangju: T'way TW901 09:55, Korean Air "
                'KE1603 10:30, Jeju Air 7C301 11:00, Korean Air KE1605 11:30; from Gunsan: Jin Air LJ7825 10:40, '
                'LJ7827 15:20; from Gimpo: Korean Air KE1161 17:50) and 19 delayed (to Gimhae: Air Busan BX8970 '
                '19:50, Korean Air KE1562 21:05; to Cheongju: Aero K RF614 20:35, Eastar Jet ZE716 21:45; to Gimpo: '
                "Korean Air KE1326 20:40, KE1334 20:45, KE1342 20:50, Jeju Air 7C138 20:55, 7C140 21:00, T'way TW730 "
                '21:05, Parata Air WE6504 21:10, Korean Air KE1284 21:10; to Beijing: Korean Air KE2067 22:00; from '
                'Cheongju: Jeju Air 7C227 20:25; from Gimpo: Jeju Air 7C139 20:40, Eastar Jet ZE225 21:10, Korean '
                'Air KE1223 21:55, KE1235 22:15; from Gwangju: Korean Air KE1629 20:55). Counting every board row '
                'including codeshare duplicates: 17 cancelled (1 pre-cancelled) and 20 delayed. Incheon at 20:30 '
                '(AMO): clear, −6.4 °C, feels −13.6 °C, north-west 12 kt, visibility 10 km or more, no ceiling; AMO '
                'airport advisories in effect (2): wind shear (landing·takeoff direction) 16:02–21:00 on 2 January. '
                'Its departure board (airport.kr, read 20:30 KST) lists 15 delayed departure rows (10 flights) — '
                "Korean Air KE625 20:25 (was 20:05) to Manila, T'way TW033 20:35 (20:10) to Nha Trang, Korean Air "
                'KE145 20:40 (20:20) to Changsha (Xiamen MF9082 and China Eastern MU8944 codeshares), Air Seoul '
                'RS905 20:40 (20:10) to Guam, Eastar Jet ZE561 21:10 (20:50) to Nha Trang, Korean Air KE751 21:20 '
                '(20:40) to Tokyo Haneda (Japan Airlines JL5256, Air France AF5366 and Virgin Atlantic VS5529 '
                "codeshares), T'way TW307 21:40 (20:20) to Osaka Kansai, Korean Air KE403 22:00 (20:00) to Sydney, "
                'Air Seoul RS095 22:25 (20:55) to Da Nang and Philippine Airlines PR403 23:00 (20:30) to Manila — '
                'and no cancellation. Gimhae at 20:00: clear, −1.0 °C (feels −6.2 °C), north-west 7 kt, visibility '
                '10 km or more, ceiling 5,000 ft (AMO 20:00), no advisory; its board (read 20:28 KST; codeshare '
                'duplicates excluded) lists 5 flights pre-cancelled — Air Busan BX8056 14:50 and BX8064 18:20 to '
                'Gimpo, BX8686 10:00 from Jeju, BX8053 17:45 and BX8059 21:15 from Gimpo — no cancellations and 6 '
                'delayed — international departures: Tigerair Taiwan IT607 21:00 to Taipei; domestic arrivals: Air '
                'Busan BX8970 21:05 and Korean Air KE1562 22:05 from Jeju; international arrivals: Jin Air LJ586 '
                '19:35 from Taichung, LJ528 19:55 from Sapporo, Korean Air KE1409 20:45 from Incheon. Counting every '
                'row: 10 pre-cancelled and 11 delayed.'],
               ['Today in Seoul',
                'Saturday hours: the National Museum of Korea 09:30–21:00 (Saturday night opening), MMCA Seoul '
                '10:00–21:00, Seoul Sky 10:30–23:00, Coex Aquarium 10:00–20:00 (last entry 19:00), DDP 10:00–20:00, '
                'Deoksugung 09:00–21:00, Gyeongbokgung 09:00–17:00 (last entry 16:00), Jongmyo general viewing '
                '09:00–17:30 (last entry 16:30). Seoul Plaza ice rink 10:00–00:30 at ₩1,000. Seoul Light Gwanghwamun '
                '18:00–23:00 with the Gwanghwamun Market 17:30–22:30 today; the Seoul Lantern Festival on '
                'Cheonggyecheon 18:00–23:00. Sunset 17:24. The N Seoul Tower cable car runs 10:00–23:00 (the '
                'observatory is closed to 31 March).'],
               ['Where to check',
                'The KMA special reports and warning table (weather.go.kr), the AMO airport weather and advisories '
                '(amo.kma.go.kr), the Jeju flight board (airport.co.kr/jeju) and the palace rule — each row links '
                'its source at the foot of this page.']],
        'wx_h': 'Seoul today: mostly clear, −4/−10 °C, 0% precipitation',
        'wx_b': '{time} is clear, −8 °C (feels −12 °C), north-west wind 11 km/h, humidity 56%. Today (2 January) is '
                'mostly clear — high −4 °C, low −10 °C, 0% chance of precipitation. Sunday snow −1/−11 °C (36%); '
                'Monday flurries −1/−7 °C (46%); Tuesday clear −2/−9 °C (29%); Wednesday snow 0/−9 °C (61%); '
                'Thursday clear −6/−13 °C (0%). Sunrise 07:46, sunset 17:24.',
        'act': [['Seoul, Incheon and Gyeonggi weather',
                 'KMA warning table at {time} KST (latest report 01-76, 18:00): no strong-wind warning in effect '
                 '(Gangwon lifted 18:00, Gyeongbuk lifts 21:00 by 01-76); strong-wind advisory Seohaedo (12:30, '
                 '01-66)·Chungbuk Danyang (15:30, 01-72)·Jeonbuk Gunsan Eocheongdo (14:30, 01-70)·Jeonnam·Gwangju '
                 '(Mokpo·Jindo·Yeonggwang Nakwol-myeon·Haenam north·south·Wando except Yeoseodo·Muan north 13:30, '
                 '01-69; Yeosu 15:00, 01-71; Sinan except Heuksan-myeon 11:50, 01-65)·Jeju (lift '
                 '21:00–24:00)·Ulleungdo·Dokdo (lift 3 Jan night)·Gyeongbuk (lift 21:00); heavy-snow warning Jeonbuk '
                 '(Buan Wido-myeon 11:30, 01-64); heavy-snow advisory Chungnam (Seocheon 16:10, 01-74; Boryeong '
                 'islands 11:10)·Jeonbuk (Gimje·Gunsan except Okdo-myeon 17:30, 01-75; Gochang·Buan except '
                 'Wido-myeon; Gunsan Okdo-myeon except Eocheongdo; Gunsan Eocheongdo)·Jeonnam·Gwangju (Yeonggwang '
                 'Nakwol-myeon; Hampyeong·Yeonggwang except Nakwol-myeon·Muan north·south)·Jeju highlands; '
                 'preliminary heavy-snow Ulleungdo·Dokdo 21:00–24:00 (01-7); lifted: Jeongeup 13:00 (01-68), '
                 'Hwasun·Naju south-east·north-west·Ulleungdo·Dokdo 16:00 (01-73), Taean·Seosan 16:10 (01-74), '
                 'Gangwon strong wind 18:00 (01-76); cold-wave warning Gangwon (Cheorwon from 21:00)·Bonghwa '
                 'mountain; cold-wave advisory Seoul·Incheon (except Ongjin)·Gyeonggi·Gangwon parts·Chungnam '
                 '(Cheonan·Gyeryong; Gongju·Cheongyang·Hongseong from 21:00)·Chungbuk·Gyeongbuk·Sejong north; dry '
                 'advisory Gangwon east coast·Gyeongbuk·Busan·Ulsan (from 10:00, 01-61).'],
                ['In Seoul today',
                 'No regular closure: 98 open, 7 open with a notice, 4 unconfirmed. Gyeongbokgung 09:00–17:00 (last '
                 'entry 16:00), Deoksugung 09:00–21:00, Jongmyo general viewing 09:00–17:30 (last entry 16:30), '
                 'National Museum of Korea 09:30–21:00, MMCA Seoul 10:00–21:00, Seoul Sky 10:30–23:00, Coex Aquarium '
                 '10:00–20:00. N Seoul Tower cable car 10:00–23:00 (observatory closed 1 Jan–31 Mar). Seoul Plaza '
                 'rink 10:00–00:30, Seoul Light Gwanghwamun 18:00–23:00, Gwanghwamun Market 17:30–22:30, '
                 'Cheonggyecheon lanterns 18:00–23:00.'],
                ['Jeju Airport today',
                 'Jeju at 20:00: showers, 4.1 °C (feels −1.2 °C), north-north-west 19 kt, ceiling 2,500 ft (AMO '
                 '20:00); AMO advisories 3 — wind shear (takeoff·landing direction) to 06:00 on 3 January and strong '
                 'wind to 02:00 on 3 January. KAC board for 2 January (read 20:28 KST; codeshare duplicates '
                 'excluded): 1 flight pre-cancelled (Air Busan BX8686, 08:50 to Gimhae), 14 cancelled (to Gwangju: '
                 "Korean Air KE1604 07:50, Jeju Air 7C302 08:20, Korean Air KE1610 09:00, T'way TW902 10:35; to "
                 "Gunsan: Jin Air LJ7824 07:55, LJ7826 12:40; to Yeosu: Jin Air LJ7918 16:00; from Gwangju: T'way "
                 'TW901 09:55, Korean Air KE1603 10:30, Jeju Air 7C301 11:00, Korean Air KE1605 11:30; from Gunsan: '
                 'Jin Air LJ7825 10:40, LJ7827 15:20; from Gimpo: Korean Air KE1161 17:50) and 19 delayed (to '
                 'Gimhae: Air Busan BX8970 19:50, Korean Air KE1562 21:05; to Cheongju: Aero K RF614 20:35, Eastar '
                 'Jet ZE716 21:45; to Gimpo: Korean Air KE1326 20:40, KE1334 20:45, KE1342 20:50, Jeju Air 7C138 '
                 "20:55, 7C140 21:00, T'way TW730 21:05, Parata Air WE6504 21:10, Korean Air KE1284 21:10; to "
                 'Beijing: Korean Air KE2067 22:00; from Cheongju: Jeju Air 7C227 20:25; from Gimpo: Jeju Air 7C139 '
                 '20:40, Eastar Jet ZE225 21:10, Korean Air KE1223 21:55, KE1235 22:15; from Gwangju: Korean Air '
                 'KE1629 20:55). Counting every board row including codeshare duplicates: 17 cancelled and 20 '
                 'delayed. Check the airline before leaving.'],
                ['Tomorrow, Sunday',
                 'Six places close for their Sunday day off — Euljiro Golden Pork Belly Alley (#1), Namdaemun Market '
                 '(#10), Yangdaejang (#39), Daesong Galbi (#49), Jinju-jip (#53) and Kim Hee-seon Jeju Momguk '
                 '(#102); Tongin Market is open 11:00–16:00. Flurries −1/−11 °C (36%).']],
        'faq': [['Is Jamae Guksu open today?',
                 'Yes. Jamae Guksu in Jeju City closes every Wednesday, so it is open today, Saturday 2 January, '
                 '09:00–18:00, with a break from 14:30 to 16:10 and the last order at 17:50; its next Wednesday '
                 'closure is 6 January. The queue is shortest outside the lunch hour.'],
                ['Is anything closed today?',
                 'No. None of the checked 109 closes today on a regular day off — 98 open, 7 open with a notice, 4 '
                 'unconfirmed (street-level anchors checked weekly). Today’s daily check confirmed 105 of the 109 '
                 '(98 open, 7 open with a notice). Saturday hours: the National Museum of Korea 09:30–21:00 '
                 '(Saturday night opening), MMCA Seoul 10:00–21:00, Jongmyo general viewing 09:00–17:30 (last entry '
                 '16:30), Gyeongbokgung 09:00–17:00 (last entry 16:00), Deoksugung 09:00–21:00. The N Seoul Tower '
                 'observatory is closed 1 January–31 March (the cable car runs 10:00–23:00). The list is free and '
                 'needs no account.'],
                ['What time are the Seongsan Ilchul Festival fireworks?',
                 'The 34th Seongsan Ilchul Festival (Seongsan Ilchulbong, Seogwipo, Jeju; 31 December – 1 January) '
                 'has ended. Its New Year fireworks were moved from 1 January 00:00 to 31 December 18:00 (the eve) '
                 'by the festival’s 29 December weather notice and were held that evening; the 1 January 06:10 '
                 'sunrise hike and the 08:00 tteokguk sharing were cancelled. Seongsan Ilchulbong stays open '
                 '06:00–18:00 daily and closes on the first Monday of the month (next 5 January).'],
                ['How busy is Incheon Airport today?',
                 'No crowding forecast is quoted for today — the live departure and arrival boards are at '
                 'airport.kr. Incheon at 20:30 KST (AMO): clear, −6.4 °C (feels −13.6 °C), north-west 12 kt, '
                 'visibility 10 km or more; AMO airport advisories in effect (2): wind shear (landing·takeoff '
                 'direction) 16:02–21:00. Its departure board (airport.kr, read 20:30 KST) lists 15 delayed '
                 'departure rows for 10 flights — KE625 to Manila, TW033 to Nha Trang, KE145 to Changsha '
                 '(MF9082·MU8944), RS905 to Guam, ZE561 to Nha Trang, KE751 to Tokyo Haneda (JL5256·AF5366·VS5529), '
                 'TW307 to Osaka Kansai, KE403 to Sydney, RS095 to Da Nang, PR403 to Manila — and no cancellation. '
                 'Gimhae at 20:00: clear, −1.0 °C, north-west 7 kt, no advisory; its board (20:28 KST) lists 5 '
                 'pre-cancelled·6 delayed and no cancellation.'],
                ['Is there a weather warning today?',
                 'No warning — only advisories. The KMA table at {time} KST (latest report 01-76, 18:00) has no '
                 "strong-wind warning; Gangwon's advisory was lifted at 18:00 and Gyeongbuk's lifts at 21:00 "
                 '(01-76). A heavy-snow warning covers Jeonbuk (Buan Wido-myeon, 11:30, 01-64) and a heavy-snow '
                 'advisory covers Chungnam (Seocheon 16:10, 01-74; Boryeong islands 11:10, 01-63), Jeonbuk '
                 '(Gimje·Gunsan except Okdo-myeon 17:30, 01-75; Gochang·Buan except Wido-myeon; Gunsan Okdo-myeon '
                 'except Eocheongdo; Gunsan Eocheongdo), Jeonnam·Gwangju (Yeonggwang Nakwol-myeon; '
                 'Hampyeong·Yeonggwang except Nakwol-myeon; Muan north·south) and the Jeju highlands. A strong-wind '
                 'advisory covers Seohaedo (12:30, 01-66), Chungbuk Danyang (15:30, 01-72), Jeonbuk Gunsan '
                 'Eocheongdo (14:30, 01-70), Jeonnam·Gwangju (Mokpo·Jindo·Yeonggwang Nakwol-myeon·Haenam '
                 'north·south·Wando except Yeoseodo·Muan north 13:30, 01-69; Yeosu 15:00, 01-71; Sinan except '
                 'Heuksan-myeon 11:50, 01-65), Jeju City west·north·east·mid-mountain and Seogwipo west, '
                 'Ulleungdo·Dokdo and Gyeongbuk (lift 21:00). A cold-wave warning covers Gangwon (Cheorwon from '
                 '21:00 today, Samcheok·Goseong·Hongcheon·Yanggu mountains) and Bonghwa mountain; a cold-wave '
                 'advisory covers Seoul, Incheon (except Ongjin), Gyeonggi, parts of Gangwon, Chungnam '
                 '(Cheonan·Gyeryong; Gongju·Cheongyang·Hongseong from 21:00), Chungbuk, Gyeongbuk and Sejong north; '
                 'a dry advisory covers Busan·Ulsan (from 10:00, 01-61), the Gangwon east coast and Gyeongbuk. A '
                 'preliminary heavy-snow advisory covers Ulleungdo·Dokdo for 21:00–24:00 tonight (01-7, 16:10). '
                 'Lifted today: Gimje·Jangsu 07:00, Imsil·Sunchang·Hamyang north-west 08:30, Gwangju '
                 'city·Damyang·Jangseong·Gokseong north 09:30, Seohaedo 10:00, Jeongeup 13:00, Hwasun·Naju '
                 'south-east·north-west·Ulleungdo·Dokdo 16:00, Taean·Seosan 16:10, Gangwon strong wind 18:00.'],
                ['Are Jeju Airport flights back to normal today?',
                 'No — 13 flights are cancelled and 19 delayed. The Korea Airports Corporation board for 2 January '
                 '(read 20:28 KST; codeshare duplicates excluded) lists 1 flight pre-cancelled — Air Busan BX8686, '
                 '08:50 to Gimhae — 14 cancelled (to Gwangju: Korean Air KE1604 07:50, Jeju Air 7C302 08:20, Korean '
                 "Air KE1610 09:00, T'way TW902 10:35; to Gunsan: Jin Air LJ7824 07:55, LJ7826 12:40; to Yeosu: Jin "
                 "Air LJ7918 16:00; from Gwangju: T'way TW901 09:55, Korean Air KE1603 10:30, Jeju Air 7C301 11:00, "
                 'Korean Air KE1605 11:30; from Gunsan: Jin Air LJ7825 10:40, LJ7827 15:20; from Gimpo: Korean Air '
                 'KE1161 17:50) and 19 delayed (to Gimhae: Air Busan BX8970 19:50, Korean Air KE1562 21:05; to '
                 'Cheongju: Aero K RF614 20:35, Eastar Jet ZE716 21:45; to Gimpo: Korean Air KE1326 20:40, KE1334 '
                 "20:45, KE1342 20:50, Jeju Air 7C138 20:55, 7C140 21:00, T'way TW730 21:05, Parata Air WE6504 "
                 '21:10, Korean Air KE1284 21:10; to Beijing: Korean Air KE2067 22:00; from Cheongju: Jeju Air 7C227 '
                 '20:25; from Gimpo: Jeju Air 7C139 20:40, Eastar Jet ZE225 21:10, Korean Air KE1223 21:55, KE1235 '
                 '22:15; from Gwangju: Korean Air KE1629 20:55). Counting every board row including codeshare '
                 'duplicates: 17 cancelled and 20 delayed. AMO airport advisories for Jeju (3) run to 06:00 on 3 '
                 'January for wind shear (takeoff·landing direction) and to 02:00 on 3 January for strong wind — and '
                 'the 20:00 observation is showers, 4.1 °C, north-north-west 19 kt. Check the airline before '
                 'leaving.']],
        'city': [['What to wear',
                  'About −4 °C at its warmest and −10 °C at night, mostly clear with a north-west wind: a warm '
                  'winter coat, gloves, a scarf and shoes with grip for ice. Sunday brings snow at −1/−11 °C (36%), '
                  'so keep the gloves.']],
        'src': [['Apple Weather',
                 ['{src_short}, {time}',
                  'Apple Weather',
                  'https://developer.apple.com/weatherkit/data-source-attribution/',
                  'the Seoul forecast for today, 2 January: mostly clear, −4 °C high and −10 °C low, 0% chance of '
                  'precipitation; clear at {time}, −8 °C (feels −12 °C), north-west wind 11 km/h, humidity 56%; '
                  'Sunday snow −1/−11 °C (36%)']]]},
 'ja': {'for': '2027-01-02',
        'calm': False,
        'title': '1/2（土）：休業なし・西海岸大雪警報・済州便乱れ',
        'desc': '1月2日（土）、確認済み109か所に定期休業はありません。大雪警報 扶安蝟島面、大雪注意報 忠南·全北·全南光州·済州山間、強風注意報 '
                '西海5島·全南·済州。済州空港は事前欠航1·欠航14·遅延19便。',
        'h1': 'ソウル、{cjk_day}：休業はなく、大雪注意報は西海岸へ移り、済州の便が乱れています',
        'badge': '本日 — 定期休業なし：98営業 · 7お知らせ · 4未確認 · 大雪警報 全北（扶安蝟島面 11:30 第01-64号）· 大雪注意報 忠南（舒川 16:10 第01-74号／保寧島嶼 '
                 '11:10 第01-63号）、全北（金堤·群山(玉島面を除く) 17:30 第01-75号、高敞·扶安(蝟島面を除く) 04:40 第01-52号、群山玉島面(於青島を除く) 08:30 '
                 '第01-58号、群山於青島 10:10 第01-62号）、全南光州（咸平·霊光(落月面を除く)·務安北部·南部 06:00 第01-55号、霊光落月面 09:30 第01-60号）、済州山間 · '
                 '大雪予備特報 鬱陵島·独島 21:00–24:00（第01-7号）· 強風警報なし · 強風注意報 西海5島 12:30（第01-66号）·忠北丹陽 15:30（第01-72号）·全北群山於青島 '
                 '14:30（第01-70号）·全南光州（木浦·珍島·霊光落月面·海南北部·南部·莞島(麗瑞島を除く)·務安北部 13:30 第01-69号、麗水 15:00 '
                 '第01-71号）·済州·鬱陵島·独島·慶北（21:00解除 第01-76号）· 寒波警報 江原（鉄原）·奉化山間 · 寒波注意報 ソウル·仁川·京畿 · 乾燥注意報 釜山·蔚山 10:00 '
                 '第01-61号 · 済州空港 事前欠航1·欠航14·遅延19（共同運航の重複を除く）· 仁川ウインドシアー 16:02–21:00（2件）',
        'sub': '確認 {ja_long} {time} '
               'KST。今日は2027年1月2日（土）、年の最初の週末で、確認済み109か所のうち定期休業で閉まる場所はありません：98か所が営業、7か所がお知らせ付きで営業、4か所は未確認です。本日の毎日確認で105/109を確認（営業98・お知らせ付き7）、残り4か所は毎週確認する路上の目印です。土曜日の時間：景福宮 '
               '09:00–17:00（最終入場16:00）、徳寿宮 09:00–21:00、宗廟の一般観覧 09:00–17:30（最終入場16:30、土曜は時間指定ツアーの日ではありません）、国立中央博物館 '
               '09:30–21:00（土曜夜間開館）、MMCAソウル 10:00–21:00、リーウム 10:00–18:00、ソウルスカイ 10:30–23:00、コエックス水族館 '
               '10:00–20:00（最終入場19:00）、DDP '
               '10:00–20:00。Nソウルタワー展望台は1月1日から3月31日まで休館です（ケーブルカーは10:00–23:00）。ソウル広場のスケートリンクは10:00–00:30（₩1,000、2月9日まで）、ソウルライト光化門は18:00–23:00と光化門マーケット17:30–22:30（1月10日まで）、清渓川のソウルランタンフェスティバルは18:00–23:00（1月31日まで）、ソウルウィンターフェスティバルは1月31日までです。明日1月3日（日）は、日曜休業の6か所が閉まります '
               '— '
               '乙支路サンスカプサン＆路地サムギョプサル（#1）、南大門市場（#10）、ヤンデジャン（#39）、デソンカルビ（#49）、ジンジュチプ（#53）、キム・ヒソン済州モムグク（#102）。e-Arrival '
               'Card（電子入国申告）のポータルは2027年1月25日まで停止中です — '
               '機内で紙の入国申告書を記入してください。ソウル交通公社は1月4日（月）08:00にソウル駅（4号線）、14:00に市庁（2号線）での集会を告知しています。天気：{time} '
               'KST時点の気象庁特報現況（最新は本日18:00発表の第01-76号）で強風警報は発効していません。強風注意報は西海5島（白翎島·大青島、12:30 第01-66号。解除予想 '
               '2日夜21:00–24:00）、忠北（丹陽、15:30 第01-72号。解除予想 3日未明03:00–06:00）、全北（群山於青島、14:30 第01-70号。解除予想 '
               '21:00–24:00）、全南光州（木浦·珍島·霊光落月面·海南北部·南部·莞島(麗瑞島を除く)·務安北部 13:30 第01-69号、麗水 15:00 第01-71号。解除予想 '
               '21:00–24:00 — 新安(黒山面を除く) 11:50 '
               '第01-65号、巨文島·草島·莞島麗瑞島·黒山島·紅島は3日未明03:00–06:00）、済州市西部·北部·東部·中山間と西帰浦市西部（解除予想 21:00–24:00）、鬱陵島·独島（解除予想 '
               '3日夜21:00–24:00）、慶北（盈徳·浦項·英陽山間·奉化山間·蔚珍平地·山間·慶州中北部·東部·南部·西部。第01-76号で21:00解除）です。江原の強風注意報は18:00に解除されました（第01-76号）。大雪警報は全北（扶安蝟島面、11:30に警報へ '
               '第01-64号）です。大雪注意報は忠南（舒川 16:10 第01-74号、保寧島嶼 11:10 第01-63号）、全北（金堤·群山(玉島面を除く) 17:30 '
               '第01-75号、高敞·扶安(蝟島面を除く) 04:40 第01-52号、群山玉島面(於青島を除く) 08:30 第01-58号、群山於青島 10:10 第01-62号）、全南光州（霊光落月面 '
               '09:30 第01-60号、咸平·霊光(落月面を除く)·務安北部·南部 06:00 第01-55号）、済州山間（12月31日17:00から '
               '第12-359号）です。鬱陵島·独島には16:10に大雪予備特報（第01-7号）が発表され、今夜21:00–24:00が対象です。本日の解除：全北（金堤·長水）07:00（第01-57号）、全北（任実·淳昌）と慶南（咸陽西北部）08:30（第01-58号）、光州西部·東部·潭陽·長城·谷城北部 '
               '09:30（第01-60号）、西海5島（白翎島·大青島）10:00（08:50発表 第01-59号ののち '
               '第01-61号）、全北（井邑）13:00（第01-68号）、全南光州（和順·羅州東南部·西北部）と鬱陵島·独島 '
               '16:00（第01-73号）、忠南（泰安·瑞山）16:10（第01-74号）。寒波警報は江原（鉄原 — 本日21:00発効 '
               '第01-61号、三陟山間·高城山間·洪川山間·楊口山間）と奉化山間（慶北）。寒波注意報はソウル、仁川（甕津を除く）、京畿、江原の一部（太白·寧越·横城·原州·華川·春川、東海·束草·襄陽山間、平昌平地·山間、江陵山間、旌善平地·山間、洪川·楊口·麟蹄平地、麟蹄山間）、忠南（天安·鶏龍、公州·青陽·洪城東部·西部は本日21:00から '
               '第01-61号）、忠北、慶北（尚州·聞慶·醴泉·栄州·義城·青松·安東北部·東南部·西部、英陽平地·山間、奉化平地、蔚珍山間）、世宗北部。乾燥注意報は江原東海岸、慶北（盈徳·浦項·蔚珍山間）、そして10:00から釜山·蔚山（第01-61号）です。ソウルは晴れ、{time}時点−8℃（体感−12℃）、北西の風11km/h、湿度56%。本日は晴れ '
               '— 最高−4℃·最低−10℃、降水0%。日曜は雪 −1/−11℃（36%）、月曜は雪 −1/−7℃（46%）。空港 20:00 '
               'KST：済州は通り雨、4.1℃（体感−1.2℃）、北北西19kt、視程10km以上、雲底2,500ft（AMO '
               '20:00）。航空気象庁の空港特報は済州に3件発効中（ウインドシアー離陸·着陸方向は1月3日06:00まで、強風は1月3日02:00まで）。韓国空港公社の2日ボード（20:28 '
               'KST読み取り、共同運航の重複を除く）：事前欠航1便（エア釜山 BX8686 08:50 金海行き）、欠航14便（光州行き：大韓航空 KE1604 07:50、チェジュ航空 7C302 '
               '08:20、大韓航空 KE1610 09:00、ティーウェイ TW902 10:35／群山行き：ジンエアー LJ7824 07:55、LJ7826 12:40／麗水行き：ジンエアー LJ7918 '
               '16:00／光州発：ティーウェイ TW901 09:55、大韓航空 KE1603 10:30、チェジュ航空 7C301 11:00、大韓航空 KE1605 11:30／群山発：ジンエアー LJ7825 '
               '10:40、LJ7827 15:20／金浦発：大韓航空 KE1161 17:50）、遅延19便（金海行き：エア釜山 BX8970 19:50、大韓航空 KE1562 21:05／清州行き：エアロK '
               'RF614 20:35、イースター航空 ZE716 21:45／金浦行き：大韓航空 KE1326 20:40、KE1334 20:45、KE1342 20:50、KE1284 21:10、チェジュ航空 '
               '7C138 20:55、7C140 21:00、ティーウェイ TW730 21:05、パラタ航空 WE6504 21:10／北京行き：大韓航空 KE2067 22:00／清州発：チェジュ航空 '
               '7C227 20:25／金浦発：チェジュ航空 7C139 20:40、イースター航空 ZE225 21:10、大韓航空 KE1223 21:55、KE1235 22:15／光州発：大韓航空 '
               'KE1629 20:55）。共同運航の重複も含めた全行では欠航17便（事前欠航1を含む）·遅延20便。金海ボード（20:28 KST読み取り、共同運航の重複を除く）は事前欠航5便（エア釜山 '
               'BX8056 14:50·BX8064 18:20 金浦行き、BX8686 10:00 済州発、BX8053 17:45·BX8059 21:15 '
               '金浦発）、欠航なし、遅延6便（国際線出発：タイガーエア台湾 IT607 21:00 台北行き／国内線到着：エア釜山 BX8970 21:05·大韓航空 KE1562 22:05 '
               '済州発／国際線到着：ジンエアー LJ586 19:35 台中発、LJ528 19:55 札幌発、大韓航空 KE1409 20:45 仁川発）。全行では事前欠航10便·遅延11便。仁川：AMO '
               '20:30：晴れ、−6.4℃（体感−13.6℃）、北西12kt、視程10km以上、雲底なし。AMO空港特報が2件発効中（ウインドシアー着陸方向·離陸方向、16:02–21:00）。仁川の出発ボード（airport.kr、20:30 '
               'KST読み取り）は遅延15便（10便） — 大韓航空 KE625 20:25（旧20:05）マニラ行き、ティーウェイ TW033 20:35（旧20:10）ニャチャン行き、大韓航空 KE145 '
               '20:40（旧20:20）長沙行き（廈門航空 MF9082·中国東方航空 MU8944 共同運航）、エアソウル RS905 20:40（旧20:10）グアム行き、イースター航空 ZE561 '
               '21:10（旧20:50）ニャチャン行き、大韓航空 KE751 21:20（旧20:40）東京·羽田行き（日本航空 JL5256·エールフランス AF5366·ヴァージン・アトランティック航空 '
               'VS5529 共同運航）、ティーウェイ TW307 21:40（旧20:20）大阪関西行き、大韓航空 KE403 22:00（旧20:00）シドニー行き、エアソウル RS095 '
               '22:25（旧20:55）ダナン行き、フィリピン航空 PR403 23:00（旧20:30）マニラ行き — で、欠航はありません（終日の集計は引用しません）。',
        'status_b': '本日1月2日（土）：確認済み109か所に定期休業はなく、98か所が営業・7か所がお知らせ付き・4か所は未確認です。本日の毎日確認は105/109確認（営業98·お知らせ付き7）、残り4か所は毎週確認です。土曜日の時間：景福宮 '
                    '09:00–17:00（最終入場16:00）、徳寿宮 09:00–21:00、宗廟一般観覧 09:00–17:30（最終入場16:30）、国立中央博物館 '
                    '09:30–21:00（土曜夜間開館）、MMCAソウル 10:00–21:00、リーウム 10:00–18:00、ソウルスカイ 10:30–23:00、コエックス水族館 '
                    '10:00–20:00、DDP '
                    '10:00–20:00。Nソウルタワー展望台は1月1日–3月31日休館（ケーブルカー10:00–23:00）。ソウル広場スケートリンク10:00–00:30（₩1,000、2月9日まで）、ソウルライト光化門18:00–23:00と光化門マーケット17:30–22:30（1月10日まで）、清渓川ランタン18:00–23:00（1月31日まで）。天気：強風警報は発効していません '
                    '— 江原の注意報は18:00に、慶北は21:00に解除されます（第01-76号）。強風注意報は西海5島（12:30 第01-66号）、忠北（丹陽 15:30 '
                    '第01-72号）、全北（群山於青島 14:30 第01-70号）、全南光州（木浦·珍島·霊光落月面·海南北部·南部·莞島(麗瑞島を除く)·務安北部 13:30 第01-69号、麗水 '
                    '15:00 第01-71号、新安(黒山面を除く) 11:50 第01-65号）、済州（21:00–24:00解除）、鬱陵島·独島、慶北（21:00解除）。大雪警報は全北（扶安蝟島面 '
                    '11:30 第01-64号）、大雪注意報は忠南（舒川 16:10 第01-74号、保寧島嶼 11:10 第01-63号）、全北（金堤·群山(玉島面を除く) 17:30 '
                    '第01-75号、高敞·扶安(蝟島面を除く)、群山玉島面(於青島を除く)、群山於青島）、全南光州（霊光落月面、咸平、霊光(落月面を除く)、務安北部·南部）、済州山間。大雪予備特報は鬱陵島·独島 '
                    '21:00–24:00（第01-7号）。寒波警報は江原（鉄原 '
                    '本日21:00から、三陟·高城·洪川·楊口山間）と奉化山間、寒波注意報はソウル·仁川（甕津を除く）·京畿と江原·忠南（天安·鶏龍、公州·青陽·洪城 '
                    '21:00から）·忠北·慶北·世宗北部の一部。乾燥注意報は釜山·蔚山、江原東海岸、慶北。済州空港 '
                    '20:00：通り雨、4.1℃、北北西19kt、雲底2,500ft。AMO特報3件は1月3日06:00（強風は02:00）まで。2日ボード（20:28 '
                    'KST、共同運航の重複を除く）は事前欠航1便（BX8686 金海 '
                    '08:50）·欠航14便·遅延19便（全行では欠航16·遅延18）。金海は事前欠航5·遅延6。仁川はウインドシアー特報2件（16:02–21:00）で、出発ボード（20:30 '
                    'KST）は遅延15便（10便）です。',
        'status_rows': [['本日 1/2（土）',
                         '定期休業なし：98営業・お知らせ付き7・未確認4（2日105/109確認）。土曜日の時間：国立中央博物館 09:30–21:00、MMCAソウル '
                         '10:00–21:00、宗廟一般観覧 09:00–17:30、景福宮 09:00–17:00。Nソウルタワー展望台は1/1–3/31休館。大雪警報 扶安蝟島面、大雪注意報 '
                         '西海岸·済州山間、強風注意報 西海5島·丹陽·全南海岸·済州·鬱陵島·慶北。'],
                        ['明日 1/3（日）',
                         '日曜休業の6か所が休み（#1·10·39·49·53·102）。通仁市場は11:00–16:00営業。雪 '
                         '−1/−11℃（36%）。済州の強風注意報は2日夜21:00–24:00に解除、慶北は21:00、江原は18:00に解除。'],
                        ['ソウル天気',
                         '晴れ、{time}時点−8℃（体感−12℃）、北西の風11km/h、湿度56%。本日は晴れ、最高−4℃·最低−10℃、降水0%。日の出07:46、日の入り17:24'],
                        ['1/4（月）〜1/7（木）',
                         '月4日：#35·41·61·78 + 通仁のランチボックスカフェ（ソウル交通公社の集会 08:00 ソウル駅、14:00 '
                         '市庁）。火5日：#14·22·67。水6日：#96·101。木7日：休業なし。']],
        'go_h': '本日の時間と一週間の予定',
        'go_lead': '1月2日（土）：定休はなく98営業・お知らせ付き7・未確認4。扶安蝟島面は大雪警報、舒川·保寧島嶼と全北は大雪注意報、済州空港は欠航14·遅延19便です。',
        'go': [['本日1月2日（土）',
                '定期休業はなく、98か所が営業・7か所がお知らせ付き・4か所は未確認です。本日の毎日確認で105か所を確認、残り4か所は毎週確認です。土曜日の時間：景福宮 '
                '09:00–17:00（最終入場16:00）、徳寿宮 09:00–21:00、宗廟一般観覧 09:00–17:30（最終入場16:30、土曜は時間指定ツアーの日ではありません）、国立中央博物館 '
                '09:30–21:00（土曜夜間開館）、MMCAソウル 10:00–21:00、リーウム 10:00–18:00、ソウルスカイ 10:30–23:00、コエックス水族館 '
                '10:00–20:00（最終入場19:00）、DDP '
                '10:00–20:00。Nソウルタワー展望台は1月1日–3月31日休館（ケーブルカー10:00–23:00）。太宗台の無料シャトルは09:30–17:30（水–日）、チャガルチ市場は営業中（次の休みは1月5日火曜）。'],
               ['首都圏・全国：特報現況のいま',
                '{time} KST時点の気象庁特報現況（最新は18:00発表の第01-76号）で強風警報は発効していません。強風注意報：西海5島（白翎島·大青島 12:30 '
                '第01-66号、21:00–24:00解除）、忠北（丹陽 15:30 第01-72号、3日03:00–06:00解除）、全北（群山於青島 14:30 '
                '第01-70号）、全南光州（木浦·珍島·霊光落月面·海南北部·南部·莞島(麗瑞島を除く)·務安北部 13:30 第01-69号、麗水 15:00 第01-71号、新安(黒山面を除く) 11:50 '
                '第01-65号、巨文島·草島·莞島麗瑞島·黒山島·紅島は3日未明）、済州市西部·北部·東部·中山間と西帰浦市西部（21:00–24:00解除）、鬱陵島·独島（3日夜解除）、慶北（盈徳·浦項·英陽山間·奉化山間·蔚珍平地·山間·慶州中北部·東部·南部·西部、21:00解除 '
                '第01-76号）。江原の注意報は18:00に解除（第01-76号）。大雪警報：全北（扶安蝟島面 11:30 第01-64号）。大雪注意報：忠南（舒川 16:10 第01-74号、保寧島嶼 11:10 '
                '第01-63号）、全北（金堤·群山(玉島面を除く) 17:30 第01-75号、高敞·扶安(蝟島面を除く) 04:40 第01-52号、群山玉島面(於青島を除く) 08:30 '
                '第01-58号、群山於青島 10:10 第01-62号）、全南光州（霊光落月面 09:30 第01-60号、咸平·霊光(落月面を除く)·務安北部·南部 06:00 '
                '第01-55号）、済州山間（12月31日17:00から 第12-359号）。大雪予備特報：鬱陵島·独島 今夜21:00–24:00（第01-7号 16:10）。本日の解除：金堤·長水 '
                '07:00（第01-57号）、任実·淳昌·咸陽西北部 08:30（第01-58号）、光州西部·東部·潭陽·長城·谷城北部 09:30（第01-60号）、西海5島 10:00（第01-61号）、井邑 '
                '13:00（第01-68号）、和順·羅州東南部·西北部·鬱陵島·独島 16:00（第01-73号）、泰安·瑞山 16:10（第01-74号）、江原の強風 '
                '18:00（第01-76号）。寒波警報：江原（鉄原 本日21:00から '
                '第01-61号、三陟·高城·洪川·楊口山間）、奉化山間。寒波注意報：ソウル、仁川（甕津を除く）、京畿、江原の一部、忠南（天安·鶏龍、公州·青陽·洪城東部·西部 本日21:00から '
                '第01-61号）、忠北、慶北、世宗北部。乾燥注意報：江原東海岸、慶北、釜山·蔚山（10:00から '
                '第01-61号）。ソウル：晴れ、{time}時点−8℃（体感−12℃）、北西11km/h、湿度56%。本日は晴れ −4/−10℃、0%。日曜は雪 −1/−11℃（36%）。'],
               ['今週の予定',
                '1月3日（日）：日曜休業の6か所 — '
                '乙支路サンスカプサン＆路地サムギョプサル（#1）、南大門市場（#10）、ヤンデジャン（#39）、デソンカルビ（#49）、ジンジュチプ（#53）、キム・ヒソン済州モムグク（#102）。通仁市場は11:00–16:00営業。1月4日（月）：城山日出峰、ユッケ・チャメジプ、徳寿宮、リーウムが休み、通仁のランチボックスカフェも休み。ソウル交通公社の集会告知 '
                'ソウル駅（4号線）08:00、市庁（2号線）14:00。1月5日（火）：景福宮、宗廟、チャガルチ市場。1月6日（水）：万丈窟、チャメグクス。1月7日（木）：休業なし。'],
               ['今日の済州空港と各空港',
                '済州 20:00 KST：通り雨、4.1℃（体感−1.2℃）、北北西19kt、視程10km以上、雲底2,500ft（AMO 20:00観測）。航空気象庁の空港特報が済州に発効中（{time} '
                'KST再確認）：3件 — ウインドシアー（離陸方向）と（着陸方向）12月31日22:02〜1月3日06:00、強風12月31日21:00〜1月3日02:00。2日の便（韓国空港公社ボード、20:28 '
                'KST読み取り、共同運航の重複を除く）：事前欠航1便（エア釜山 BX8686 08:50 金海行き）、欠航14便（光州行き：大韓航空 KE1604 07:50、チェジュ航空 7C302 '
                '08:20、大韓航空 KE1610 09:00、ティーウェイ TW902 10:35／群山行き：ジンエアー LJ7824 07:55、LJ7826 12:40／麗水行き：ジンエアー LJ7918 '
                '16:00／光州発：ティーウェイ TW901 09:55、大韓航空 KE1603 10:30、チェジュ航空 7C301 11:00、大韓航空 KE1605 11:30／群山発：ジンエアー '
                'LJ7825 10:40、LJ7827 15:20／金浦発：大韓航空 KE1161 17:50）、遅延19便（金海行き：エア釜山 BX8970 19:50、大韓航空 KE1562 '
                '21:05／清州行き：エアロK RF614 20:35、イースター航空 ZE716 21:45／金浦行き：大韓航空 KE1326 20:40、KE1334 20:45、KE1342 '
                '20:50、KE1284 21:10、チェジュ航空 7C138 20:55、7C140 21:00、ティーウェイ TW730 21:05、パラタ航空 WE6504 21:10／北京行き：大韓航空 '
                'KE2067 22:00／清州発：チェジュ航空 7C227 20:25／金浦発：チェジュ航空 7C139 20:40、イースター航空 ZE225 21:10、大韓航空 KE1223 '
                '21:55、KE1235 22:15／光州発：大韓航空 KE1629 20:55）。共同運航の重複も含めた全行では欠航17便（事前欠航1）·遅延20便。仁川 '
                '20:30（AMO）：晴れ、−6.4℃（体感−13.6℃）、北西12kt、視程10km以上、雲底なし。AMO空港特報2件（ウインドシアー着陸·離陸方向 '
                '16:02–21:00）。仁川の出発ボード（airport.kr、20:30 KST読み取り）は遅延15便（10便） — 大韓航空 KE625 20:25（旧20:05）マニラ行き、ティーウェイ '
                'TW033 20:35（旧20:10）ニャチャン行き、大韓航空 KE145 20:40（旧20:20）長沙行き（廈門航空 MF9082·中国東方航空 MU8944 共同運航）、エアソウル RS905 '
                '20:40（旧20:10）グアム行き、イースター航空 ZE561 21:10（旧20:50）ニャチャン行き、大韓航空 KE751 21:20（旧20:40）東京·羽田行き（日本航空 '
                'JL5256·エールフランス AF5366·ヴァージン・アトランティック航空 VS5529 共同運航）、ティーウェイ TW307 21:40（旧20:20）大阪関西行き、大韓航空 KE403 '
                '22:00（旧20:00）シドニー行き、エアソウル RS095 22:25（旧20:55）ダナン行き、フィリピン航空 PR403 23:00（旧20:30）マニラ行き — で欠航なし。金海 '
                '20:00：晴れ、−1.0℃（体感−6.2℃）、北西7kt、視程10km以上、雲底5,000ft（AMO 20:00）、特報なし。金海ボード（20:28 '
                'KST読み取り、共同運航の重複を除く）は事前欠航5便（エア釜山 BX8056 14:50·BX8064 18:20 金浦行き、BX8686 10:00 済州発、BX8053 17:45·BX8059 '
                '21:15 金浦発）、欠航なし、遅延6便（国際線出発：タイガーエア台湾 IT607 21:00 台北行き／国内線到着：エア釜山 BX8970 21:05·大韓航空 KE1562 22:05 '
                '済州発／国際線到着：ジンエアー LJ586 19:35 台中発、LJ528 19:55 札幌発、大韓航空 KE1409 20:45 仁川発）。全行では事前欠航10便·遅延11便。'],
               ['本日のソウル',
                '土曜日の時間：国立中央博物館 09:30–21:00（土曜夜間開館）、MMCAソウル 10:00–21:00、ソウルスカイ 10:30–23:00、コエックス水族館 '
                '10:00–20:00（最終入場19:00）、DDP 10:00–20:00、徳寿宮 09:00–21:00、景福宮 09:00–17:00（最終入場16:00）、宗廟一般観覧 '
                '09:00–17:30（最終入場16:30）。ソウル広場のスケートリンク10:00–00:30（₩1,000）。ソウルライト光化門18:00–23:00と光化門マーケット17:30–22:30、清渓川のソウルランタンフェスティバル18:00–23:00。日の入り17:24。Nソウルタワーのケーブルカーは10:00–23:00（展望台は3月31日まで休館）。'],
               ['確認先',
                '気象庁の特報と特報現況（weather.go.kr）、航空気象庁の空港気象と空港特報（amo.kma.go.kr）、済州の運航ボード（airport.co.kr/jeju）、宮殿の休館ルール — '
                '各項目の出典はこのページの末尾にリンクしています。']],
        'wx_h': 'ソウル本日：晴れ、−4/−10℃、降水0%',
        'wx_b': '{time}時点は晴れ、−8℃（体感−12℃）、北西の風11km/h、湿度56%。本日（1月2日）は晴れ — 最高−4℃、最低−10℃、降水確率0%。日曜は雪 −1/−11℃（36%）、月曜は雪 '
                '−1/−7℃（46%）、火曜は晴れ −2/−9℃（29%）、水曜は雪 0/−9℃（61%）、木曜は晴れ −6/−13℃（0%）。日の出07:46、日の入り17:24。',
        'act': [['ソウル・仁川・京畿の天気',
                 '{time} KSTの気象庁特報現況（最新は18:00の第01-76号）：強風警報なし（江原は18:00、慶北は21:00に解除 第01-76号）。強風注意報 西海5島（12:30 '
                 '第01-66号）·忠北丹陽（15:30 第01-72号）·全北群山於青島（14:30 第01-70号）·全南光州（木浦·珍島·霊光落月面·海南北部·南部·莞島(麗瑞島を除く)·務安北部 13:30 '
                 '第01-69号、麗水 15:00 第01-71号、新安(黒山面を除く) 11:50 '
                 '第01-65号）·済州（21:00–24:00解除）·鬱陵島·独島（3日夜解除）·慶北（21:00解除）。大雪警報 全北（扶安蝟島面 11:30 第01-64号）。大雪注意報 忠南（舒川 '
                 '16:10 第01-74号、保寧島嶼 11:10）·全北（金堤·群山(玉島面を除く) 17:30 '
                 '第01-75号、高敞·扶安(蝟島面を除く)、群山玉島面(於青島を除く)、群山於青島）·全南光州（霊光落月面、咸平·霊光(落月面を除く)·務安北部·南部）·済州山間。大雪予備特報 鬱陵島·独島 '
                 '21:00–24:00（第01-7号）。解除：井邑 13:00（第01-68号）、和順·羅州東南部·西北部·鬱陵島·独島 16:00（第01-73号）、泰安·瑞山 '
                 '16:10（第01-74号）、江原の強風 18:00（第01-76号）。寒波警報 江原（鉄原 21:00から）·奉化山間、寒波注意報 '
                 'ソウル·仁川（甕津を除く）·京畿·江原の一部·忠南（天安·鶏龍、公州·青陽·洪城 21:00から）·忠北·慶北·世宗北部、乾燥注意報 江原東海岸·慶北·釜山·蔚山（10:00から '
                 '第01-61号）。'],
                ['本日のソウル',
                 '定休なし：98営業・お知らせ付き7・未確認4。景福宮 09:00–17:00（最終入場16:00）、徳寿宮 09:00–21:00、宗廟一般観覧 '
                 '09:00–17:30（最終入場16:30）、国立中央博物館 09:30–21:00、MMCAソウル 10:00–21:00、ソウルスカイ 10:30–23:00、コエックス水族館 '
                 '10:00–20:00。Nソウルタワー ケーブルカー10:00–23:00（展望台は1/1–3/31休館）。ソウル広場スケートリンク '
                 '10:00–00:30、ソウルライト光化門18:00–23:00、光化門マーケット17:30–22:30、清渓川ランタン18:00–23:00。'],
                ['今日の済州空港',
                 '済州 20:00：通り雨、4.1℃（体感−1.2℃）、北北西19kt、雲底2,500ft（AMO 20:00）。AMO特報3件 — '
                 'ウインドシアー（離陸·着陸方向）は1月3日06:00まで、強風は1月3日02:00まで。KAC 2日ボード（20:28 KST読み取り、共同運航の重複を除く）：事前欠航1便（エア釜山 BX8686 '
                 '08:50 金海行き）、欠航14便（光州行き：大韓航空 KE1604 07:50、チェジュ航空 7C302 08:20、大韓航空 KE1610 09:00、ティーウェイ TW902 '
                 '10:35／群山行き：ジンエアー LJ7824 07:55、LJ7826 12:40／麗水行き：ジンエアー LJ7918 16:00／光州発：ティーウェイ TW901 09:55、大韓航空 '
                 'KE1603 10:30、チェジュ航空 7C301 11:00、大韓航空 KE1605 11:30／群山発：ジンエアー LJ7825 10:40、LJ7827 15:20／金浦発：大韓航空 '
                 'KE1161 17:50）、遅延19便（金海行き：エア釜山 BX8970 19:50、大韓航空 KE1562 21:05／清州行き：エアロK RF614 20:35、イースター航空 ZE716 '
                 '21:45／金浦行き：大韓航空 KE1326 20:40、KE1334 20:45、KE1342 20:50、KE1284 21:10、チェジュ航空 7C138 20:55、7C140 '
                 '21:00、ティーウェイ TW730 21:05、パラタ航空 WE6504 21:10／北京行き：大韓航空 KE2067 22:00／清州発：チェジュ航空 7C227 '
                 '20:25／金浦発：チェジュ航空 7C139 20:40、イースター航空 ZE225 21:10、大韓航空 KE1223 21:55、KE1235 22:15／光州発：大韓航空 KE1629 '
                 '20:55）。共同運航の重複も含む全行で欠航17便·遅延20便。出発前に航空会社へ確認を。'],
                ['明日（日）',
                 '日曜休業の6か所が休み — '
                 '乙支路サンスカプサン＆路地サムギョプサル（#1）、南大門市場（#10）、ヤンデジャン（#39）、デソンカルビ（#49）、ジンジュチプ（#53）、キム・ヒソン済州モムグク（#102）。通仁市場は11:00–16:00営業。雪 '
                 '−1/−11℃（36%）。']],
        'faq': [['チャメグクスは今日開いていますか？',
                 'はい。済州市のチャメグクスは毎週水曜休みのため、本日1月2日（土）は09:00–18:00（14:30〜16:10休憩、ラストオーダー17:50）で営業しています。次の水曜休みは1月6日です。昼の時間帯を外すと列が短くなります。'],
                ['今日休みの場所はありますか？',
                 'いいえ。確認済み109か所のうち本日1月2日（土）に定期休業で閉まる場所はなく、98か所が営業・7か所がお知らせ付き・4か所は未確認です。本日の毎日確認は105/109確認（営業98、お知らせ付き7）で、他の4か所は毎週確認する路上の目印です。土曜日の時間：国立中央博物館 '
                 '09:30–21:00（土曜夜間開館）、MMCAソウル 10:00–21:00、宗廟一般観覧 09:00–17:30（最終入場16:30）、景福宮 '
                 '09:00–17:00（最終入場16:00）、徳寿宮 '
                 '09:00–21:00。Nソウルタワー展望台は1月1日–3月31日休館（ケーブルカー10:00–23:00）。一覧は無料でアカウントも不要です。'],
                ['城山日出祭の花火は何時ですか？',
                 '第34回城山日出祭（済州·西帰浦の城山日出峰、12月31日〜1月1日）は終了しました。新年の花火は祭りの12月29日の天候告知により1月1日00:00から12月31日18:00（前夜）に変更され、その夜に実施されました。1月1日06:10の日の出登山と08:00のトックク配布は中止となりました。城山日出峰は毎日06:00–18:00で開いており、毎月第1月曜（次は1月5日）が休みです。'],
                ['仁川空港は今日混んでいますか？',
                 '本日の混雑予想は引用しません — ライブの出発·到着ボードは airport.kr です。仁川 20:30 '
                 'KST（AMO）：晴れ、−6.4℃（体感−13.6℃）、北西12kt、視程10km以上。AMO空港特報2件（ウインドシアー着陸·離陸方向 '
                 '16:02–21:00）。仁川の出発ボード（airport.kr、20:30 KST読み取り）は遅延15便（10便） — 大韓航空 KE625 20:25（旧20:05）マニラ行き、ティーウェイ '
                 'TW033 20:35（旧20:10）ニャチャン行き、大韓航空 KE145 20:40（旧20:20）長沙行き（廈門航空 MF9082·中国東方航空 MU8944 共同運航）、エアソウル '
                 'RS905 20:40（旧20:10）グアム行き、イースター航空 ZE561 21:10（旧20:50）ニャチャン行き、大韓航空 KE751 21:20（旧20:40）東京·羽田行き（日本航空 '
                 'JL5256·エールフランス AF5366·ヴァージン・アトランティック航空 VS5529 共同運航）、ティーウェイ TW307 21:40（旧20:20）大阪関西行き、大韓航空 KE403 '
                 '22:00（旧20:00）シドニー行き、エアソウル RS095 22:25（旧20:55）ダナン行き、フィリピン航空 PR403 23:00（旧20:30）マニラ行き — で欠航なし。金海 '
                 '20:00：晴れ、−1.0℃、北西7kt、特報なし。金海ボード（20:28 KST）は事前欠航5便·遅延6便·欠航なし。'],
                ['今日の気象特報はありますか？',
                 'いいえ — 警報はなく注意報だけです。{time} '
                 'KSTの気象庁特報現況（最新は18:00の第01-76号）に強風警報はありません。江原の注意報は18:00に、慶北は21:00に解除（第01-76号）。大雪警報は全北（扶安蝟島面 11:30 '
                 '第01-64号）、大雪注意報は忠南（舒川 16:10 第01-74号、保寧島嶼 11:10 第01-63号）、全北（金堤·群山(玉島面を除く) 17:30 '
                 '第01-75号、高敞·扶安(蝟島面を除く)、群山玉島面(於青島を除く)、群山於青島）、全南光州（霊光落月面、咸平·霊光(落月面を除く)、務安北部·南部）、済州山間。強風注意報は西海5島（12:30 '
                 '第01-66号）、忠北丹陽（15:30 第01-72号）、全北群山於青島（14:30 第01-70号）、全南光州（木浦·珍島·霊光落月面·海南北部·南部·莞島(麗瑞島を除く)·務安北部 13:30 '
                 '第01-69号、麗水 15:00 第01-71号、新安(黒山面を除く) 11:50 '
                 '第01-65号）、済州市西部·北部·東部·中山間と西帰浦市西部、鬱陵島·独島、慶北（21:00解除）。寒波警報は江原（鉄原 '
                 '本日21:00から、三陟·高城·洪川·楊口山間）と奉化山間、寒波注意報はソウル、仁川（甕津を除く）、京畿、江原の一部、忠南（天安·鶏龍、公州·青陽·洪城 '
                 '21:00から）、忠北、慶北、世宗北部。乾燥注意報は釜山·蔚山（10:00から 第01-61号）、江原東海岸、慶北。大雪予備特報は鬱陵島·独島 21:00–24:00（第01-7号 '
                 '16:10）。本日解除：金堤·長水 07:00、任実·淳昌·咸陽西北部 08:30、光州市街地·潭陽·長城·谷城北部 09:30、西海5島 10:00、井邑 '
                 '13:00、和順·羅州東南部·西北部·鬱陵島·独島 16:00、泰安·瑞山 16:10、江原の強風 18:00。'],
                ['済州空港の便は今日平常に戻っていますか？',
                 'いいえ — 欠航14便·遅延19便です。韓国空港公社の2日ボード（20:28 KST読み取り、共同運航の重複を除く）は、事前欠航1便（エア釜山 BX8686 08:50 '
                 '金海行き）、欠航14便（光州行き：大韓航空 KE1604 07:50、チェジュ航空 7C302 08:20、大韓航空 KE1610 09:00、ティーウェイ TW902 '
                 '10:35／群山行き：ジンエアー LJ7824 07:55、LJ7826 12:40／麗水行き：ジンエアー LJ7918 16:00／光州発：ティーウェイ TW901 09:55、大韓航空 '
                 'KE1603 10:30、チェジュ航空 7C301 11:00、大韓航空 KE1605 11:30／群山発：ジンエアー LJ7825 10:40、LJ7827 15:20／金浦発：大韓航空 '
                 'KE1161 17:50）、遅延19便（金海行き：エア釜山 BX8970 19:50、大韓航空 KE1562 21:05／清州行き：エアロK RF614 20:35、イースター航空 ZE716 '
                 '21:45／金浦行き：大韓航空 KE1326 20:40、KE1334 20:45、KE1342 20:50、KE1284 21:10、チェジュ航空 7C138 20:55、7C140 '
                 '21:00、ティーウェイ TW730 21:05、パラタ航空 WE6504 21:10／北京行き：大韓航空 KE2067 22:00／清州発：チェジュ航空 7C227 '
                 '20:25／金浦発：チェジュ航空 7C139 20:40、イースター航空 ZE225 21:10、大韓航空 KE1223 21:55、KE1235 22:15／光州発：大韓航空 KE1629 '
                 '20:55）。共同運航の重複も含む全行では欠航17便·遅延20便。航空気象庁の済州空港特報（3件）は1月3日06:00まで（ウインドシアー離陸·着陸方向、強風は1月3日02:00まで）— '
                 'で、20:00観測は通り雨、4.1℃、北北西19kt。出発前に航空会社へ確認を。']],
        'city': [['What to wear', '最高でも約−4℃、夜は−10℃の晴れ、北西の風：冬のコート、手袋、マフラー、氷でも滑りにくい靴を。日曜は雪 −1/−11℃（36%）なので手袋は手放せません。']],
        'src': [['Apple Weather',
                 ['{src_short}, {time}',
                  'Apple Weather',
                  'https://developer.apple.com/weatherkit/data-source-attribution/',
                  'ソウルの本日1月2日の予報：晴れ、最高−4℃·最低−10℃、降水確率0%。{time}時点晴れ −8℃（体感−12℃）、北西の風11km/h、湿度56%。日曜は雪 '
                  '−1/−11℃（36%）']]]},
 'tw': {'for': '2027-01-02',
        'calm': False,
        'title': '1/2（六）：無休館・西海岸大雪警報・濟州航班亂',
        'desc': '1 月 2 日（週六）已核對的 109 處沒有定期休館。大雪警報 扶安蝟島面，大雪注意報 忠南·全北·全南光州·濟州山區，強風注意報 西海5島·全南·濟州。濟州機場 事前取消 1·取消 14·延誤 '
                '19 班。',
        'h1': '首爾，{cjk_day}：無人休館，大雪注意報移向西海岸，濟州航班大亂',
        'badge': '今日 — 無定期休館：98 營業 · 7 公告 · 4 未確認 · 大雪警報 全北（扶安蝟島面 11:30 第01-64號）· 大雪注意報 忠南（舒川 16:10 第01-74號／保寧島嶼 '
                 '11:10 第01-63號）、全北（金堤·群山(除玉島面) 17:30 第01-75號、高敞·扶安(除蝟島面) 04:40 第01-52號、群山玉島面(除於青島) 08:30 '
                 '第01-58號、群山於青島 10:10 第01-62號）、全南光州（咸平·靈光(除落月面)·務安北部·南部 06:00 第01-55號、靈光落月面 09:30 第01-60號）、濟州山區 · '
                 '大雪預備特報 鬱陵島·獨島 21:00–24:00（第01-7號）· 無強風警報 · 強風注意報 西海5島 12:30（第01-66號）·忠北丹陽 15:30（第01-72號）·全北群山於青島 '
                 '14:30（第01-70號）·全南光州（木浦·珍島·靈光落月面·海南北部·南部·莞島(除麗瑞島)·務安北部 13:30 第01-69號、麗水 15:00 '
                 '第01-71號）·濟州·鬱陵島·獨島·慶北（21:00 解除 第01-76號）· 寒流警報 江原（鐵原）·奉化山區 · 寒流注意報 首爾·仁川·京畿 · 乾燥注意報 釜山·蔚山 10:00 '
                 '第01-61號 · 濟州機場 事前取消1·取消14·延誤19（不計共用航班重複）· 仁川風切 16:02–21:00（2 件）',
        'sub': '核對於 {tw_long} {time} KST。今天是 2027 年 1 月 2 日（週六），一年的第一個週末，已核對的 109 處今天沒有定期休館的店：98 處營業、7 處有公告、4 '
               '處未確認。本日每日核對確認 105/109 處（營業 98、有公告 7），其餘 4 處是每週核對的街邊點位。週六時間：景福宮 09:00–17:00（最後入場 16:00）、德壽宮 '
               '09:00–21:00、宗廟一般參觀 09:00–17:30（最後入場 16:30；週六不是定時導覽日）、國立中央博物館 09:30–21:00（週六夜間開放）、MMCA 首爾 '
               '10:00–21:00、Leeum 10:00–18:00、Seoul Sky 10:30–23:00、Coex 水族館 10:00–20:00（最後入場 19:00）、DDP '
               '10:00–20:00。N 首爾塔觀景台自 1 月 1 日至 3 月 31 日休館（纜車 10:00–23:00）。首爾廣場滑冰場 10:00–00:30（₩1,000，至 2 月 9 '
               '日）；Seoul Light 光化門 18:00–23:00 與光化門市集 17:30–22:30（至 1 月 10 日）；清溪川首爾燈節 18:00–23:00（至 1 月 31 '
               '日）；首爾冬季慶典至 1 月 31 日。明天 1 月 3 日（日），六處週日休館的店休息 — 乙支路 山水甲山 & '
               '小巷五花肉（#1）、南大門市場（#10）、楊大將（#39）、大成排骨（#49）、珍珠家（#53）、金熙善濟州海女湯（#102）。e-Arrival Card 網站維護至 2027 年 1 月 25 日 '
               '— 請在機上填寫紙本入境卡；首爾交通公社公告 1 月 4 日（一）08:00 首爾站（4 號線）與 14:00 市廳（2 號線）有集會。天氣：{time} KST 氣象廳特報現況（最新為今日 '
               '18:00 發布的第 01-76 號）沒有生效中的強風警報。強風注意報涵蓋西海5島（白翎島·大青島，12:30 第01-66號；預計 21:00–24:00 解除）、忠北（丹陽，15:30 '
               '第01-72號；預計 3 日清晨 03:00–06:00 解除）、全北（群山於青島，14:30 第01-70號；預計 21:00–24:00 '
               '解除）、全南光州（木浦·珍島·靈光落月面·海南北部·南部·莞島(除麗瑞島)·務安北部 13:30 第01-69號，麗水 15:00 第01-71號；預計 21:00–24:00 解除 — '
               '新安(除黑山面) 11:50 第01-65號；巨文島·草島·莞島麗瑞島·黑山島·紅島，預計 3 日清晨 03:00–06:00 解除）、濟州市西部·北部·東部·中山間與西歸浦市西部（預計 '
               '21:00–24:00 解除）、鬱陵島·獨島（預計 3 日夜間 21:00–24:00 解除）與慶北（盈德·浦項·英陽山區·奉化山區·蔚珍平地·山區·慶州中北部·東部·南部·西部；第01-76號於 '
               '21:00 解除）；江原的強風注意報已於 18:00 解除（第01-76號）。大雪警報涵蓋全北（扶安蝟島面，11:30 升為警報，第01-64號）。大雪注意報涵蓋忠南（舒川 16:10 '
               '第01-74號；保寧島嶼 11:10 第01-63號）、全北（金堤·群山(除玉島面) 17:30 第01-75號；高敞·扶安(除蝟島面) 04:40 第01-52號；群山玉島面(除於青島) 08:30 '
               '第01-58號；群山於青島 10:10 第01-62號）、全南光州（靈光落月面 09:30 第01-60號；咸平·靈光(除落月面)·務安北部·南部 06:00 第01-55號）與濟州山區（12 月 '
               '31 日 17:00 起·第12-359號）；16:10 對鬱陵島·獨島發布大雪預備特報（第01-7號），今晚 '
               '21:00–24:00。今日解除：全北（金堤·長水）07:00（第01-57號）；全北（任實·淳昌）與慶南（咸陽西北部）08:30（第01-58號）；光州西部·東部·潭陽·長城·谷城北部 '
               '09:30（第01-60號）；西海5島（白翎島·大青島）10:00（08:50 發布 '
               '第01-59號，第01-61號解除）；全北（井邑）13:00（第01-68號）；全南光州（和順·羅州東南部·西北部）與鬱陵島·獨島 '
               '16:00（第01-73號）；忠南（泰安·瑞山）16:10（第01-74號）。寒流警報涵蓋江原（鐵原，今日 21:00 '
               '生效，第01-61號；三陟山區·高城山區·洪川山區·楊口山區）與奉化山區（慶北）；寒流注意報涵蓋首爾、仁川（除甕津）、京畿、江原部分（太白·寧越·橫城·原州·華川·春川、東海·束草·襄陽山區、平昌平地·山區、江陵山區、旌善平地·山區、洪川·楊口·麟蹄平地、麟蹄山區）、忠南（天安·鷄龍；公州·青陽·洪城東部·西部今日 '
               '21:00 '
               '起，第01-61號）、忠北、慶北（尚州·聞慶·醴泉·榮州·義城·青松·安東北部·東南部·西部、英陽平地·山區、奉化平地、蔚珍山區）、世宗北部。乾燥注意報涵蓋江原東海岸、慶北（盈德·浦項·蔚珍山區），以及 '
               '10:00 起的釜山·蔚山（第01-61號）。首爾晴，{time} 時 −8°C（體感 −12°C），西北風 11km/h，濕度 56%；今日大致晴朗，最高 −4°C、最低 −10°C，降水 '
               '0%；週日雪 −1/−11°C（36%），週一雪 −1/−7°C（46%）。機場 20:00 KST：濟州陣雨，4.1°C（體感 −1.2°C），北北西 19kt，能見度 10km 以上，雲底 '
               '2,500ft（AMO 20:00）— 航空氣象廳機場特報在濟州 3 件生效中：風切（起飛·降落方向）至 1 月 3 日 06:00、強風至 1 月 3 日 02:00。韓國機場公社 2 '
               '日看板（20:28 KST 讀取，不計共用航班重複）列 1 班事前取消（釜山航空 BX8686 08:50 往金海）、14 班取消（往光州：大韓航空 KE1604 07:50、濟州航空 7C302 '
               '08:20、大韓航空 KE1610 09:00、德威航空 TW902 10:35；往群山：真航空 LJ7824 07:55、LJ7826 12:40；往麗水：真航空 LJ7918 '
               '16:00；光州起飛：德威航空 TW901 09:55、大韓航空 KE1603 10:30、濟州航空 7C301 11:00、大韓航空 KE1605 11:30；群山起飛：真航空 LJ7825 '
               '10:40、LJ7827 15:20；金浦起飛：大韓航空 KE1161 17:50）與 19 班延誤（往大邱：真航空 LJ7590 17:40、德威航空 TW810 19:15；往金浦：大韓航空 '
               'KE1276 18:30、KE1284 18:40；往金海：釜山航空 BX8962 18:55、濟州航空 7C512 19:00、釜山航空 BX8970 19:50；金浦起飛：大韓航空 KE1161 '
               '17:50；金海起飛：釜山航空 BX8961 18:15；蔚山起飛：釜山航空 BX8159 19:10；大邱起飛：真航空 LJ7587 19:20；光州起飛：大韓航空 KE1625 '
               '19:35；清州起飛：濟州航空 7C227 20:25）。若連共用航班重複的每一行都計，取消 17 班（含事前取消 1）、延誤 20 班。金海看板（20:28 KST 讀取，不計共用航班重複）列 5 '
               '班事前取消（釜山航空 BX8056 14:50、BX8064 18:20 往金浦；BX8686 10:00 濟州起飛；BX8053 17:45、BX8059 21:15 金浦起飛）、無取消、6 '
               '班延誤（國際線出發：台灣虎航 IT607 21:00 往台北；國內線抵達：釜山航空 BX8970 21:05、大韓航空 KE1562 22:05 濟州起飛；國際線抵達：真航空 LJ586 19:35 '
               '台中起飛、LJ528 19:55 札幌起飛、大韓航空 KE1409 20:45 仁川起飛）。若每行都計：事前取消 10、延誤 11。仁川：AMO 20:30：晴，−6.4°C，體感 '
               '−13.6°C，西北風 12kt，能見度 10km 以上，無雲底；AMO 機場特報 2 件生效中（風切 降落方向·起飛方向，16:02–21:00）。仁川 airport.kr 出發看板（20:30 '
               'KST 讀取）15 班延誤（10 班） — 大韓航空 KE625 20:25（原 20:05）往馬尼拉、德威航空 TW033 20:35（原 20:10）往芽莊、大韓航空 KE145 20:40（原 '
               '20:20）往長沙（廈門航空 MF9082·中國東方航空 MU8944 共用）、首爾航空 RS905 20:40（原 20:10）往關島、Eastar Jet ZE561 21:10（原 '
               '20:50）往芽莊、大韓航空 KE751 21:20（原 20:40）往東京羽田（日本航空 JL5256·法國航空 AF5366·維珍航空 VS5529 共用）、德威航空 TW307 21:40（原 '
               '20:20）往大阪關西、大韓航空 KE403 22:00（原 20:00）往雪梨、首爾航空 RS095 22:25（原 20:55）往峴港、菲律賓航空 PR403 23:00（原 20:30）往馬尼拉 '
               '— 無取消（不引用全日總數）。',
        'status_b': '今日 1 月 2 日（週六）：已核對的 109 處沒有定期休館；98 處營業、7 處有公告、4 處未確認。本日每日核對確認 105/109（營業 98、有公告 7），4 '
                    '處街邊點位每週核對。週六時間：景福宮 09:00–17:00（最後入場 16:00）、德壽宮 09:00–21:00、宗廟一般參觀 09:00–17:30（最後入場 '
                    '16:30）、國立中央博物館 09:30–21:00（週六夜間開放）、MMCA 首爾 10:00–21:00、Leeum 10:00–18:00、Seoul Sky '
                    '10:30–23:00、Coex 水族館 10:00–20:00、DDP 10:00–20:00。N 首爾塔觀景台 1 月 1 日–3 月 31 日休館（纜車 '
                    '10:00–23:00）。首爾廣場滑冰場 10:00–00:30（₩1,000，至 2 月 9 日）；Seoul Light 光化門 18:00–23:00、光化門市集 '
                    '17:30–22:30（至 1 月 10 日）；清溪川燈節 18:00–23:00（至 1 月 31 日）。天氣：沒有生效中的強風警報 — 江原的注意報已於 18:00 解除，慶北將於 '
                    '21:00 解除（第01-76號）。強風注意報涵蓋西海5島（12:30 第01-66號）、忠北（丹陽 15:30 第01-72號）、全北（群山於青島 14:30 '
                    '第01-70號）、全南光州（木浦·珍島·靈光落月面·海南北部·南部·莞島(除麗瑞島)·務安北部 13:30 第01-69號；麗水 15:00 第01-71號；新安(除黑山面) 11:50 '
                    '第01-65號）、濟州（21:00–24:00 解除）、鬱陵島·獨島、慶北（21:00 解除）。大雪警報涵蓋全北（扶安蝟島面 11:30 第01-64號）；大雪注意報涵蓋忠南（舒川 '
                    '16:10 第01-74號；保寧島嶼 11:10 第01-63號）、全北（金堤·群山(除玉島面) 17:30 '
                    '第01-75號；高敞·扶安(除蝟島面)；群山玉島面(除於青島)；群山於青島）、全南光州（靈光落月面；咸平；靈光(除落月面)；務安北部·南部）、濟州山區；大雪預備特報涵蓋鬱陵島·獨島 '
                    '21:00–24:00（第01-7號）。寒流警報涵蓋江原（鐵原今日 21:00 '
                    '起、三陟·高城·洪川·楊口山區）與奉化山區；寒流注意報涵蓋首爾·仁川（除甕津）·京畿與江原·忠南（天安·鷄龍；公州·青陽·洪城 21:00 '
                    '起）·忠北·慶北·世宗北部部分；乾燥注意報涵蓋釜山·蔚山、江原東海岸、慶北。濟州機場 20:00：陣雨，4.1°C，北北西 19kt，雲底 2,500ft；AMO 特報 3 件至 1 月 3 '
                    '日 06:00（強風至 02:00）；2 日看板（20:28 KST，不計共用航班重複）列事前取消 1 班（BX8686 金海 08:50）、取消 14 班、延誤 19 班（每行都計則取消 '
                    '17、延誤 20）；金海 事前取消 5·延誤 6；仁川有風切特報 2 件（16:02–21:00），出發看板（20:30 KST）列 15 班延誤（10 班）。',
        'status_rows': [['今日 1/2（六）',
                         '無定期休館：98 營業・7 公告・4 未確認（2 日確認 105/109）。週六時間：國立中央博物館 09:30–21:00、MMCA 首爾 10:00–21:00、宗廟一般參觀 '
                         '09:00–17:30、景福宮 09:00–17:00。N 首爾塔觀景台 1/1–3/31 休館。大雪警報 扶安蝟島面；大雪注意報 西海岸·濟州山區；強風注意報 '
                         '西海5島·丹陽·全南海岸·濟州·鬱陵島·慶北。'],
                        ['明日 1/3（日）',
                         '六處週日休館店休息（#1·10·39·49·53·102）；通仁市場 11:00–16:00 營業；雪 −1/−11°C（36%）。濟州強風注意報將於 2 日夜間 '
                         '21:00–24:00 解除；慶北 21:00、江原 18:00 已解除。'],
                        ['首爾天氣',
                         '晴，{time} 時 −8°C（體感 −12°C），西北風 11km/h，濕度 56%；今日大致晴朗，最高 −4°C、最低 −10°C，降水 0%；日出 07:46、日落 '
                         '17:24'],
                        ['1/4（一）〜1/7（四）',
                         '1 月 4 日：#35·41·61·78 + 通仁便當咖啡廳（首爾交通公社集會 08:00 首爾站、14:00 市廳）。1 月 5 日：#14·22·67。1 月 6 '
                         '日：#96·101。1 月 7 日：無休館。']],
        'go_h': '今日時間與本週預定',
        'go_lead': '1 月 2 日（週六）：無定期休館 — 98 營業・7 公告・4 未確認，扶安蝟島面為大雪警報，舒川·保寧島嶼與全北為大雪注意報，濟州機場取消 14 班、延誤 19 班。',
        'go': [['今日 1 月 2 日（週六）',
                '無定期休館：98 處營業、7 處有公告、4 處未確認。本日每日核對確認 105/109（營業 98、有公告 7），4 處街邊點位每週核對。週六時間：景福宮 09:00–17:00（最後入場 '
                '16:00）、德壽宮 09:00–21:00、宗廟一般參觀 09:00–17:30（最後入場 16:30，週六不是定時導覽日）、國立中央博物館 09:30–21:00（週六夜間開放）、MMCA 首爾 '
                '10:00–21:00、Leeum 10:00–18:00、Seoul Sky 10:30–23:00、Coex 水族館 10:00–20:00（最後入場 19:00）、DDP '
                '10:00–20:00。N 首爾塔觀景台 1 月 1 日–3 月 31 日休館（纜車 10:00–23:00）。太宗臺免費接駁車 09:30–17:30（週三至週日）；札嘎其市場營業中（下次休市為 '
                '1 月 5 日週二）。'],
               ['首都圈與全國：特報現況',
                '{time} KST 氣象廳特報現況（最新為 18:00 發布的第 01-76 號）沒有生效中的強風警報。強風注意報：西海5島（白翎島·大青島 12:30 第01-66號；21:00–24:00 '
                '解除）、忠北（丹陽 15:30 第01-72號；3 日 03:00–06:00 解除）、全北（群山於青島 14:30 '
                '第01-70號）、全南光州（木浦·珍島·靈光落月面·海南北部·南部·莞島(除麗瑞島)·務安北部 13:30 第01-69號；麗水 15:00 第01-71號；新安(除黑山面) 11:50 '
                '第01-65號；巨文島·草島·莞島麗瑞島·黑山島·紅島 3 日清晨）、濟州市西部·北部·東部·中山間與西歸浦市西部（21:00–24:00 解除）、鬱陵島·獨島（3 '
                '日夜間解除）、慶北（盈德·浦項·英陽山區·奉化山區·蔚珍平地·山區·慶州中北部·東部·南部·西部；21:00 解除 第01-76號）。江原的注意報已於 18:00 '
                '解除（第01-76號）。大雪警報：全北（扶安蝟島面 11:30 第01-64號）。大雪注意報：忠南（舒川 16:10 第01-74號；保寧島嶼 11:10 '
                '第01-63號）、全北（金堤·群山(除玉島面) 17:30 第01-75號；高敞·扶安(除蝟島面) 04:40 第01-52號；群山玉島面(除於青島) 08:30 第01-58號；群山於青島 '
                '10:10 第01-62號）、全南光州（靈光落月面 09:30 第01-60號；咸平·靈光(除落月面)·務安北部·南部 06:00 第01-55號）、濟州山區（12 月 31 日 17:00 起 '
                '第12-359號）。大雪預備特報：鬱陵島·獨島 今晚 21:00–24:00（第01-7號 16:10）。今日解除：金堤·長水 07:00（第01-57號）；任實·淳昌·咸陽西北部 '
                '08:30（第01-58號）；光州西部·東部·潭陽·長城·谷城北部 09:30（第01-60號）；西海5島 10:00（第01-61號）；井邑 '
                '13:00（第01-68號）；和順·羅州東南部·西北部·鬱陵島·獨島 16:00（第01-73號）；泰安·瑞山 16:10（第01-74號）；江原強風 '
                '18:00（第01-76號）。寒流警報：江原（鐵原今日 21:00 起 '
                '第01-61號；三陟·高城·洪川·楊口山區）、奉化山區。寒流注意報：首爾、仁川（除甕津）、京畿、江原部分、忠南（天安·鷄龍；公州·青陽·洪城東部·西部今日 21:00 起 '
                '第01-61號）、忠北、慶北、世宗北部。乾燥注意報：江原東海岸、慶北、釜山·蔚山（10:00 起 第01-61號）。首爾：晴，{time} 時 −8°C（體感 −12°C），西北風 '
                '11km/h，濕度 56%；今日大致晴朗 −4/−10°C、0%；週日雪 −1/−11°C（36%）。'],
               ['本週預定',
                '1 月 3 日（日）：六處週日休館店 — 乙支路 山水甲山 & '
                '小巷五花肉（#1）、南大門市場（#10）、楊大將（#39）、大成排骨（#49）、珍珠家（#53）、金熙善濟州海女湯（#102）；通仁市場 11:00–16:00 營業。1 月 4 '
                '日（一）：城山日出峰、生拌牛肉姊妹家、德壽宮、Leeum 休館，通仁便當咖啡廳也休息；首爾交通公社集會公告 首爾站（4 號線）08:00、市廳（2 號線）14:00。1 月 5 '
                '日（二）：景福宮、宗廟、札嘎其市場。1 月 6 日（三）：萬丈窟、姊妹麵條。1 月 7 日（四）：無休館。'],
               ['今日濟州機場與各機場',
                '濟州 20:00 KST：陣雨，4.1°C（體感 −1.2°C），北北西 19kt，能見度 10km 以上，雲底 2,500ft（AMO 20:00 '
                '觀測）。航空氣象廳機場特報在濟州生效中（{time} KST 再確認）：3 件 — 風切（起飛方向）與（降落方向）12 月 31 日 22:02 – 1 月 3 日 06:00；強風 12 月 31 '
                '日 21:00 – 1 月 3 日 02:00。2 日班機（韓國機場公社看板，20:28 KST 讀取，不計共用航班重複）：事前取消 1 班（釜山航空 BX8686，08:50 往金海）、取消 14 '
                '班（往光州：大韓航空 KE1604 07:50、濟州航空 7C302 08:20、大韓航空 KE1610 09:00、德威航空 TW902 10:35；往群山：真航空 LJ7824 '
                '07:55、LJ7826 12:40；往麗水：真航空 LJ7918 16:00；光州起飛：德威航空 TW901 09:55、大韓航空 KE1603 10:30、濟州航空 7C301 '
                '11:00、大韓航空 KE1605 11:30；群山起飛：真航空 LJ7825 10:40、LJ7827 15:20；金浦起飛：大韓航空 KE1161 17:50）、延誤 19 班（往金海：釜山航空 '
                'BX8970 19:50、大韓航空 KE1562 21:05；往清州：可依航空 RF614 20:35、Eastar Jet ZE716 21:45；往金浦：大韓航空 KE1326 '
                '20:40、KE1334 20:45、KE1342 20:50、KE1284 21:10、濟州航空 7C138 20:55、7C140 21:00、德威航空 TW730 21:05、帕拉塔航空 '
                'WE6504 21:10；往北京：大韓航空 KE2067 22:00；清州起飛：濟州航空 7C227 20:25；金浦起飛：濟州航空 7C139 20:40、Eastar Jet ZE225 '
                '21:10、大韓航空 KE1223 21:55、KE1235 22:15；光州起飛：大韓航空 KE1629 20:55）。若每行都計（含共用航班重複）：取消 17 班（含事前取消 1）、延誤 20 '
                '班。仁川 20:30（AMO）：晴，−6.4°C，體感 −13.6°C，西北風 12kt，能見度 10km 以上，無雲底；AMO 機場特報 2 件（風切 降落·起飛方向 '
                '16:02–21:00）。仁川出發看板（airport.kr，20:30 KST 讀取）15 班延誤（10 班） — 大韓航空 KE625 20:25（原 20:05）往馬尼拉、德威航空 TW033 '
                '20:35（原 20:10）往芽莊、大韓航空 KE145 20:40（原 20:20）往長沙（廈門航空 MF9082·中國東方航空 MU8944 共用）、首爾航空 RS905 20:40（原 '
                '20:10）往關島、Eastar Jet ZE561 21:10（原 20:50）往芽莊、大韓航空 KE751 21:20（原 20:40）往東京羽田（日本航空 JL5256·法國航空 '
                'AF5366·維珍航空 VS5529 共用）、德威航空 TW307 21:40（原 20:20）往大阪關西、大韓航空 KE403 22:00（原 20:00）往雪梨、首爾航空 RS095 '
                '22:25（原 20:55）往峴港、菲律賓航空 PR403 23:00（原 20:30）往馬尼拉 — 無取消。金海 20:00：晴，−1.0°C（體感 −6.2°C），西北風 7kt，能見度 '
                '10km 以上，雲底 5,000ft（AMO 20:00），無特報；金海看板（20:28 KST 讀取，不計共用航班重複）列 5 班事前取消（釜山航空 BX8056 14:50、BX8064 '
                '18:20 往金浦；BX8686 10:00 濟州起飛；BX8053 17:45、BX8059 21:15 金浦起飛）、無取消、6 班延誤（國際線出發：台灣虎航 IT607 21:00 '
                '往台北；國內線抵達：釜山航空 BX8970 21:05、大韓航空 KE1562 22:05 濟州起飛；國際線抵達：真航空 LJ586 19:35 台中起飛、LJ528 19:55 札幌起飛、大韓航空 '
                'KE1409 20:45 仁川起飛）。若每行都計：事前取消 10、延誤 11。'],
               ['今日首爾',
                '週六時間：國立中央博物館 09:30–21:00（週六夜間開放）、MMCA 首爾 10:00–21:00、Seoul Sky 10:30–23:00、Coex 水族館 '
                '10:00–20:00（最後入場 19:00）、DDP 10:00–20:00、德壽宮 09:00–21:00、景福宮 09:00–17:00（最後入場 16:00）、宗廟一般參觀 '
                '09:00–17:30（最後入場 16:30）。首爾廣場滑冰場 10:00–00:30（₩1,000）。Seoul Light 光化門 18:00–23:00 與光化門市集 '
                '17:30–22:30、清溪川首爾燈節 18:00–23:00。日落 17:24。N 首爾塔纜車 10:00–23:00（觀景台至 3 月 31 日休館）。'],
               ['確認來源',
                '氣象廳特報與特報現況（weather.go.kr）、航空氣象廳空港氣象與空港特報（amo.kma.go.kr）、濟州運航看板（airport.co.kr/jeju）、宮殿休館規則 — '
                '各項目的出處連結在本頁末尾。']],
        'wx_h': '首爾今日：大致晴朗，−4/−10°C，降水 0%',
        'wx_b': '{time} 時晴，−8°C（體感 −12°C），西北風 11km/h，濕度 56%。今日（1 月 2 日）大致晴朗 — 最高 −4°C、最低 −10°C、降水機率 0%。週日雪 '
                '−1/−11°C（36%），週一雪 −1/−7°C（46%），週二晴 −2/−9°C（29%），週三雪 0/−9°C（61%），週四晴 −6/−13°C（0%）。日出 07:46、日落 17:24。',
        'act': [['首爾・仁川・京畿天氣',
                 '{time} KST 氣象廳特報現況（最新為 18:00 的第 01-76 號）：無強風警報（江原 18:00、慶北 21:00 解除 第01-76號）。強風注意報 西海5島（12:30 '
                 '第01-66號）·忠北丹陽（15:30 第01-72號）·全北群山於青島（14:30 第01-70號）·全南光州（木浦·珍島·靈光落月面·海南北部·南部·莞島(除麗瑞島)·務安北部 13:30 '
                 '第01-69號、麗水 15:00 第01-71號、新安(除黑山面) 11:50 第01-65號）·濟州（21:00–24:00 解除）·鬱陵島·獨島（3 日夜間解除）·慶北（21:00 '
                 '解除）。大雪警報 全北（扶安蝟島面 11:30 第01-64號）。大雪注意報 忠南（舒川 16:10 第01-74號；保寧島嶼 11:10）·全北（金堤·群山(除玉島面) 17:30 '
                 '第01-75號、高敞·扶安(除蝟島面)、群山玉島面(除於青島)、群山於青島）·全南光州（靈光落月面、咸平·靈光(除落月面)·務安北部·南部）·濟州山區。大雪預備特報 鬱陵島·獨島 '
                 '21:00–24:00（第01-7號）。解除：井邑 13:00（第01-68號）、和順·羅州東南部·西北部·鬱陵島·獨島 16:00（第01-73號）、泰安·瑞山 '
                 '16:10（第01-74號）、江原強風 18:00（第01-76號）。寒流警報 江原（鐵原 21:00 起）·奉化山區，寒流注意報 '
                 '首爾·仁川（除甕津）·京畿·江原部分·忠南（天安·鷄龍；公州·青陽·洪城 21:00 起）·忠北·慶北·世宗北部，乾燥注意報 江原東海岸·慶北·釜山·蔚山（10:00 起 第01-61號）。'],
                ['今日首爾',
                 '無定期休館：98 處營業・7 處有公告・4 處未確認。景福宮 09:00–17:00（最後入場 16:00）、德壽宮 09:00–21:00、宗廟一般參觀 09:00–17:30（最後入場 '
                 '16:30）、國立中央博物館 09:30–21:00、MMCA 首爾 10:00–21:00、Seoul Sky 10:30–23:00、Coex 水族館 10:00–20:00。N 首爾塔纜車 '
                 '10:00–23:00（觀景台 1/1–3/31 休館）。首爾廣場滑冰場 10:00–00:30、Seoul Light 光化門 18:00–23:00、光化門市集 '
                 '17:30–22:30、清溪川燈節 18:00–23:00。'],
                ['今日濟州機場',
                 '濟州 20:00：陣雨，4.1°C（體感 −1.2°C），北北西 19kt，雲底 2,500ft（AMO 20:00）；AMO 特報 3 件 — 風切（起飛·降落方向）至 1 月 3 日 '
                 '06:00、強風至 1 月 3 日 02:00。KAC 2 日看板（20:28 KST 讀取，不計共用航班重複）：事前取消 1 班（釜山航空 BX8686 08:50 往金海）、取消 14 '
                 '班（往光州：大韓航空 KE1604 07:50、濟州航空 7C302 08:20、大韓航空 KE1610 09:00、德威航空 TW902 10:35；往群山：真航空 LJ7824 '
                 '07:55、LJ7826 12:40；往麗水：真航空 LJ7918 16:00；光州起飛：德威航空 TW901 09:55、大韓航空 KE1603 10:30、濟州航空 7C301 '
                 '11:00、大韓航空 KE1605 11:30；群山起飛：真航空 LJ7825 10:40、LJ7827 15:20；金浦起飛：大韓航空 KE1161 17:50）、延誤 19 '
                 '班（往金海：釜山航空 BX8970 19:50、大韓航空 KE1562 21:05；往清州：可依航空 RF614 20:35、Eastar Jet ZE716 21:45；往金浦：大韓航空 '
                 'KE1326 20:40、KE1334 20:45、KE1342 20:50、KE1284 21:10、濟州航空 7C138 20:55、7C140 21:00、德威航空 TW730 '
                 '21:05、帕拉塔航空 WE6504 21:10；往北京：大韓航空 KE2067 22:00；清州起飛：濟州航空 7C227 20:25；金浦起飛：濟州航空 7C139 20:40、Eastar '
                 'Jet ZE225 21:10、大韓航空 KE1223 21:55、KE1235 22:15；光州起飛：大韓航空 KE1629 20:55）。若每行都計（含共用航班重複）：取消 17 班、延誤 '
                 '20 班。出發前請向航空公司確認。'],
                ['明日（日）',
                 '六處週日休館店休息 — 乙支路 山水甲山 & 小巷五花肉（#1）、南大門市場（#10）、楊大將（#39）、大成排骨（#49）、珍珠家（#53）、金熙善濟州海女湯（#102）；通仁市場 '
                 '11:00–16:00 營業。雪 −1/−11°C（36%）。']],
        'faq': [['姊妹麵條今天有開嗎？',
                 '有。濟州市的姊妹麵條每週三休息，所以今天 1 月 2 日（週六）營業 09:00–18:00（14:30〜16:10 休息，最後點餐 17:50），下次週三休息是 1 月 6 '
                 '日。避開午餐時間排隊較短。'],
                ['今天有休息的地方嗎？',
                 '沒有。已核對的 109 處今天 1 月 2 日（週六）沒有定期休館的店：98 處營業、7 處有公告、4 處未確認。本日每日核對確認 105/109（營業 98、有公告 7），其餘 4 '
                 '處是每週核對的街邊點位。週六時間：國立中央博物館 09:30–21:00（週六夜間開放）、MMCA 首爾 10:00–21:00、宗廟一般參觀 09:00–17:30（最後入場 '
                 '16:30）、景福宮 09:00–17:00（最後入場 16:00）、德壽宮 09:00–21:00。N 首爾塔觀景台 1 月 1 日–3 月 31 日休館（纜車 '
                 '10:00–23:00）。清單免費、不需帳號。'],
                ['城山日出祭的煙火是幾點？',
                 '第 34 屆城山日出祭（濟州西歸浦城山日出峰，12 月 31 日至 1 月 1 日）已結束。新年煙火依祭典 12 月 29 日的天氣公告由 1 月 1 日 00:00 改至 12 月 31 日 '
                 '18:00（前夜）並於當晚施放；1 月 1 日 06:10 迎日出登山與 08:00 年糕湯分享取消。城山日出峰每日 06:00–18:00 開放，每月第一個週一休（下次 1 月 5 日）。'],
                ['仁川機場今天擠嗎？',
                 '今日不引用擁擠預報 — 即時出發·抵達看板在 airport.kr。仁川 20:30 KST（AMO）：晴，−6.4°C（體感 −13.6°C），西北風 12kt，能見度 10km 以上；AMO '
                 '機場特報 2 件（風切 降落·起飛方向 16:02–21:00）。仁川出發看板（airport.kr，20:30 KST 讀取）15 班延誤（10 班） — 大韓航空 KE625 20:25（原 '
                 '20:05）往馬尼拉、德威航空 TW033 20:35（原 20:10）往芽莊、大韓航空 KE145 20:40（原 20:20）往長沙（廈門航空 MF9082·中國東方航空 MU8944 '
                 '共用）、首爾航空 RS905 20:40（原 20:10）往關島、Eastar Jet ZE561 21:10（原 20:50）往芽莊、大韓航空 KE751 21:20（原 '
                 '20:40）往東京羽田（日本航空 JL5256·法國航空 AF5366·維珍航空 VS5529 共用）、德威航空 TW307 21:40（原 20:20）往大阪關西、大韓航空 KE403 '
                 '22:00（原 20:00）往雪梨、首爾航空 RS095 22:25（原 20:55）往峴港、菲律賓航空 PR403 23:00（原 20:30）往馬尼拉 — 無取消。金海 '
                 '20:00：晴，−1.0°C，西北風 7kt，無特報；金海看板（20:28 KST）列事前取消 5 班·延誤 6 班·無取消。'],
                ['今天有氣象特報嗎？',
                 '沒有 — 只有注意報，沒有警報。{time} KST 氣象廳特報現況（最新為 18:00 的第 01-76 號）沒有強風警報；江原的注意報已於 18:00 解除，慶北將於 21:00 '
                 '解除（第01-76號）。大雪警報涵蓋全北（扶安蝟島面 11:30 第01-64號），大雪注意報涵蓋忠南（舒川 16:10 第01-74號；保寧島嶼 11:10 '
                 '第01-63號）、全北（金堤·群山(除玉島面) 17:30 '
                 '第01-75號；高敞·扶安(除蝟島面)；群山玉島面(除於青島)；群山於青島）、全南光州（靈光落月面；咸平·靈光(除落月面)；務安北部·南部）、濟州山區。強風注意報涵蓋西海5島（12:30 '
                 '第01-66號）、忠北丹陽（15:30 第01-72號）、全北群山於青島（14:30 第01-70號）、全南光州（木浦·珍島·靈光落月面·海南北部·南部·莞島(除麗瑞島)·務安北部 13:30 '
                 '第01-69號；麗水 15:00 第01-71號；新安(除黑山面) 11:50 第01-65號）、濟州市西部·北部·東部·中山間與西歸浦市西部、鬱陵島·獨島、慶北（21:00 '
                 '解除）。寒流警報涵蓋江原（鐵原今日 21:00 起、三陟·高城·洪川·楊口山區）與奉化山區；寒流注意報涵蓋首爾、仁川（除甕津）、京畿、江原部分、忠南（天安·鷄龍；公州·青陽·洪城 21:00 '
                 '起）、忠北、慶北、世宗北部；乾燥注意報涵蓋釜山·蔚山（10:00 起 第01-61號）、江原東海岸、慶北。大雪預備特報涵蓋鬱陵島·獨島 21:00–24:00（第01-7號 '
                 '16:10）。今日解除：金堤·長水 07:00、任實·淳昌·咸陽西北部 08:30、光州市區·潭陽·長城·谷城北部 09:30、西海5島 10:00、井邑 '
                 '13:00、和順·羅州東南部·西北部·鬱陵島·獨島 16:00、泰安·瑞山 16:10、江原強風 18:00。'],
                ['濟州機場的班機今天恢復正常了嗎？',
                 '沒有 — 取消 14 班、延誤 19 班。韓國機場公社 2 日看板（20:28 KST 讀取，不計共用航班重複）列事前取消 1 班（釜山航空 BX8686 08:50 往金海）、取消 14 '
                 '班（往光州：大韓航空 KE1604 07:50、濟州航空 7C302 08:20、大韓航空 KE1610 09:00、德威航空 TW902 10:35；往群山：真航空 LJ7824 '
                 '07:55、LJ7826 12:40；往麗水：真航空 LJ7918 16:00；光州起飛：德威航空 TW901 09:55、大韓航空 KE1603 10:30、濟州航空 7C301 '
                 '11:00、大韓航空 KE1605 11:30；群山起飛：真航空 LJ7825 10:40、LJ7827 15:20；金浦起飛：大韓航空 KE1161 17:50）、延誤 19 '
                 '班（往金海：釜山航空 BX8970 19:50、大韓航空 KE1562 21:05；往清州：可依航空 RF614 20:35、Eastar Jet ZE716 21:45；往金浦：大韓航空 '
                 'KE1326 20:40、KE1334 20:45、KE1342 20:50、KE1284 21:10、濟州航空 7C138 20:55、7C140 21:00、德威航空 TW730 '
                 '21:05、帕拉塔航空 WE6504 21:10；往北京：大韓航空 KE2067 22:00；清州起飛：濟州航空 7C227 20:25；金浦起飛：濟州航空 7C139 20:40、Eastar '
                 'Jet ZE225 21:10、大韓航空 KE1223 21:55、KE1235 22:15；光州起飛：大韓航空 KE1629 20:55）。若每行都計（含共用航班重複）：取消 17 班、延誤 '
                 '20 班。航空氣象廳濟州機場特報 3 件至 1 月 3 日 06:00（風切起飛·降落方向，強風至 1 月 3 日 02:00）— 20:00 觀測為陣雨，4.1°C，北北西 '
                 '19kt。出發前請向航空公司確認。']],
        'city': [['What to wear', '最高約 −4°C、夜間 −10°C 的晴天，西北風：冬季大衣、手套、圍巾與防滑鞋。週日有雪 −1/−11°C（36%），手套別收。']],
        'src': [['Apple Weather',
                 ['{src_short}, {time}',
                  'Apple Weather',
                  'https://developer.apple.com/weatherkit/data-source-attribution/',
                  '首爾今日 1 月 2 日預報：大致晴朗，最高 −4°C·最低 −10°C，降水機率 0%；{time} 時晴 −8°C（體感 −12°C），西北風 11km/h，濕度 56%；週日雪 '
                  '−1/−11°C（36%）']]]},
 'cn': {'for': '2027-01-02',
        'calm': False,
        'title': '1/2（周六）：无休馆·西海岸大雪警报·济州航班乱',
        'desc': '1 月 2 日（周六）已核对的 109 处没有定期休馆。大雪警报 扶安猬岛面，大雪注意报 忠南·全北·全南光州·济州山区，强风注意报 西海5岛·全南·济州。济州机场 事前取消 1·取消 14·延误 '
                '19 班。',
        'h1': '首尔，{cjk_day}：无人休馆，大雪注意报移向西海岸，济州航班大乱',
        'badge': '今日 — 无定期休馆：98 营业 · 7 公告 · 4 未确认 · 大雪警报 全北（扶安猬岛面 11:30 第01-64号）· 大雪注意报 忠南（舒川 16:10 第01-74号／保宁岛屿 '
                 '11:10 第01-63号）、全北（金堤·群山(除玉岛面) 17:30 第01-75号、高敞·扶安(除猬岛面) 04:40 第01-52号、群山玉岛面(除于青岛) 08:30 '
                 '第01-58号、群山于青岛 10:10 第01-62号）、全南光州（咸平·灵光(除落月面)·务安北部·南部 06:00 第01-55号、灵光落月面 09:30 第01-60号）、济州山区 · '
                 '大雪预备特报 郁陵岛·独岛 21:00–24:00（第01-7号）· 无强风警报 · 强风注意报 西海5岛 12:30（第01-66号）·忠北丹阳 15:30（第01-72号）·全北群山于青岛 '
                 '14:30（第01-70号）·全南光州（木浦·珍岛·灵光落月面·海南北部·南部·莞岛(除丽瑞岛)·务安北部 13:30 第01-69号、丽水 15:00 '
                 '第01-71号）·济州·郁陵岛·独岛·庆北（21:00 解除 第01-76号）· 寒流警报 江原（铁原）·奉化山区 · 寒流注意报 首尔·仁川·京畿 · 干燥注意报 釜山·蔚山 10:00 '
                 '第01-61号 · 济州机场 事前取消1·取消14·延误19（不计共用航班重复）· 仁川风切 16:02–21:00（2 件）',
        'sub': '核对于 {cn_long} {time} KST。今天是 2027 年 1 月 2 日（周六），一年的第一个周末，已核对的 109 处今天没有定期休馆的店：98 处营业、7 处有公告、4 '
               '处未确认。本日每日核对确认 105/109 处（营业 98、有公告 7），其余 4 处是每周核对的街边点位。周六时间：景福宫 09:00–17:00（最后入场 16:00）、德寿宫 '
               '09:00–21:00、宗庙一般参观 09:00–17:30（最后入场 16:30；周六不是定时讲解日）、国立中央博物馆 09:30–21:00（周六夜间开放）、MMCA 首尔 '
               '10:00–21:00、Leeum 10:00–18:00、Seoul Sky 10:30–23:00、Coex 水族馆 10:00–20:00（最后入场 19:00）、DDP '
               '10:00–20:00。N 首尔塔观景台自 1 月 1 日至 3 月 31 日休馆（缆车 10:00–23:00）。首尔广场滑冰场 10:00–00:30（₩1,000，至 2 月 9 '
               '日）；Seoul Light 光化门 18:00–23:00 与光化门市集 17:30–22:30（至 1 月 10 日）；清溪川首尔灯节 18:00–23:00（至 1 月 31 '
               '日）；首尔冬季庆典至 1 月 31 日。明天 1 月 3 日（周日），六处周日休馆的店休息 — 乙支路 山水甲山 & '
               '小巷五花肉（#1）、南大门市场（#10）、杨大将（#39）、大成排骨（#49）、珍珠家（#53）、金熙善济州海女汤（#102）。e-Arrival Card 网站维护至 2027 年 1 月 25 日 '
               '— 请在机上填写纸质入境卡；首尔交通公社公告 1 月 4 日（周一）08:00 首尔站（4 号线）与 14:00 市厅（2 号线）有集会。天气：{time} KST 气象厅特报现况（最新为今日 '
               '18:00 发布的第 01-76 号）没有生效中的强风警报。强风注意报涵盖西海5岛（白翎岛·大青岛，12:30 第01-66号；预计 21:00–24:00 解除）、忠北（丹阳，15:30 '
               '第01-72号；预计 3 日清晨 03:00–06:00 解除）、全北（群山于青岛，14:30 第01-70号；预计 21:00–24:00 '
               '解除）、全南光州（木浦·珍岛·灵光落月面·海南北部·南部·莞岛(除丽瑞岛)·务安北部 13:30 第01-69号，丽水 15:00 第01-71号；预计 21:00–24:00 解除 — '
               '新安(除黑山面) 11:50 第01-65号；巨文岛·草岛·莞岛丽瑞岛·黑山岛·红岛，预计 3 日清晨 03:00–06:00 解除）、济州市西部·北部·东部·中山间与西归浦市西部（预计 '
               '21:00–24:00 解除）、郁陵岛·独岛（预计 3 日夜间 21:00–24:00 解除）与庆北（盈德·浦项·英阳山区·奉化山区·蔚珍平地·山区·庆州中北部·东部·南部·西部；第01-76号于 '
               '21:00 解除）；江原的强风注意报已于 18:00 解除（第01-76号）。大雪警报涵盖全北（扶安猬岛面，11:30 升为警报，第01-64号）。大雪注意报涵盖忠南（舒川 16:10 '
               '第01-74号；保宁岛屿 11:10 第01-63号）、全北（金堤·群山(除玉岛面) 17:30 第01-75号；高敞·扶安(除猬岛面) 04:40 第01-52号；群山玉岛面(除于青岛) 08:30 '
               '第01-58号；群山于青岛 10:10 第01-62号）、全南光州（灵光落月面 09:30 第01-60号；咸平·灵光(除落月面)·务安北部·南部 06:00 第01-55号）与济州山区（12 月 '
               '31 日 17:00 起·第12-359号）；16:10 对郁陵岛·独岛发布大雪预备特报（第01-7号），今晚 '
               '21:00–24:00。今日解除：全北（金堤·长水）07:00（第01-57号）；全北（任实·淳昌）与庆南（咸阳西北部）08:30（第01-58号）；光州西部·东部·潭阳·长城·谷城北部 '
               '09:30（第01-60号）；西海5岛（白翎岛·大青岛）10:00（08:50 发布 '
               '第01-59号，第01-61号解除）；全北（井邑）13:00（第01-68号）；全南光州（和顺·罗州东南部·西北部）与郁陵岛·独岛 '
               '16:00（第01-73号）；忠南（泰安·瑞山）16:10（第01-74号）。寒流警报涵盖江原（铁原，今日 21:00 '
               '生效，第01-61号；三陟山区·高城山区·洪川山区·杨口山区）与奉化山区（庆北）；寒流注意报涵盖首尔、仁川（除瓮津）、京畿、江原部分（太白·宁越·横城·原州·华川·春川、东海·束草·襄阳山区、平昌平地·山区、江陵山区、旌善平地·山区、洪川·杨口·麟蹄平地、麟蹄山区）、忠南（天安·鸡龙；公州·青阳·洪城东部·西部今日 '
               '21:00 '
               '起，第01-61号）、忠北、庆北（尚州·闻庆·醴泉·荣州·义城·青松·安东北部·东南部·西部、英阳平地·山区、奉化平地、蔚珍山区）、世宗北部。干燥注意报涵盖江原东海岸、庆北（盈德·浦项·蔚珍山区），以及 '
               '10:00 起的釜山·蔚山（第01-61号）。首尔晴，{time} 时 −8°C（体感 −12°C），西北风 11km/h，湿度 56%；今日大致晴朗，最高 −4°C、最低 −10°C，降水 '
               '0%；周日雪 −1/−11°C（36%），周一雪 −1/−7°C（46%）。机场 20:00 KST：济州阵雨，4.1°C（体感 −1.2°C），北北西 19kt，能见度 10km 以上，云底 '
               '2,500ft（AMO 20:00）— 航空气象厅机场特报在济州 3 件生效中：风切（起飞·降落方向）至 1 月 3 日 06:00、强风至 1 月 3 日 02:00。韩国机场公社 2 '
               '日看板（20:28 KST 读取，不计共用航班重复）列 1 班事前取消（釜山航空 BX8686 08:50 往金海）、14 班取消（往光州：大韩航空 KE1604 07:50、济州航空 7C302 '
               '08:20、大韩航空 KE1610 09:00、德威航空 TW902 10:35；往群山：真航空 LJ7824 07:55、LJ7826 12:40；往丽水：真航空 LJ7918 '
               '16:00；光州起飞：德威航空 TW901 09:55、大韩航空 KE1603 10:30、济州航空 7C301 11:00、大韩航空 KE1605 11:30；群山起飞：真航空 LJ7825 '
               '10:40、LJ7827 15:20；金浦起飞：大韩航空 KE1161 17:50）与 19 班延误（往大邱：真航空 LJ7590 17:40、德威航空 TW810 19:15；往金浦：大韩航空 '
               'KE1276 18:30、KE1284 18:40；往金海：釜山航空 BX8962 18:55、济州航空 7C512 19:00、釜山航空 BX8970 19:50；金浦起飞：大韩航空 KE1161 '
               '17:50；金海起飞：釜山航空 BX8961 18:15；蔚山起飞：釜山航空 BX8159 19:10；大邱起飞：真航空 LJ7587 19:20；光州起飞：大韩航空 KE1625 '
               '19:35；清州起飞：济州航空 7C227 20:25）。若连共用航班重复的每一行都计，取消 17 班（含事前取消 1）、延误 20 班。金海看板（20:28 KST 读取，不计共用航班重复）列 5 '
               '班事前取消（釜山航空 BX8056 14:50、BX8064 18:20 往金浦；BX8686 10:00 济州起飞；BX8053 17:45、BX8059 21:15 金浦起飞）、无取消、6 '
               '班延误（国际线出发：台湾虎航 IT607 21:00 往台北；国内线抵达：釜山航空 BX8970 21:05、大韩航空 KE1562 22:05 济州起飞；国际线抵达：真航空 LJ586 19:35 '
               '台中起飞、LJ528 19:55 札幌起飞、大韩航空 KE1409 20:45 仁川起飞）。若每行都计：事前取消 10、延误 11。仁川：AMO 20:30：晴，−6.4°C，体感 '
               '−13.6°C，西北风 12kt，能见度 10km 以上，无云底；AMO 机场特报 2 件生效中（风切 降落方向·起飞方向，16:02–21:00）。仁川 airport.kr 出发看板（20:30 '
               'KST 读取）15 班延误（10 班） — 大韩航空 KE625 20:25（原 20:05）往马尼拉、德威航空 TW033 20:35（原 20:10）往芽庄、大韩航空 KE145 20:40（原 '
               '20:20）往长沙（厦门航空 MF9082·中国东方航空 MU8944 共用）、首尔航空 RS905 20:40（原 20:10）往关岛、Eastar Jet ZE561 21:10（原 '
               '20:50）往芽庄、大韩航空 KE751 21:20（原 20:40）往东京羽田（日本航空 JL5256·法国航空 AF5366·维珍航空 VS5529 共用）、德威航空 TW307 21:40（原 '
               '20:20）往大阪关西、大韩航空 KE403 22:00（原 20:00）往雪梨、首尔航空 RS095 22:25（原 20:55）往岘港、菲律宾航空 PR403 23:00（原 20:30）往马尼拉 '
               '— 无取消（不引用全日总数）。',
        'status_b': '今日 1 月 2 日（周六）：已核对的 109 处没有定期休馆；98 处营业、7 处有公告、4 处未确认。本日每日核对确认 105/109（营业 98、有公告 7），4 '
                    '处街边点位每周核对。周六时间：景福宫 09:00–17:00（最后入场 16:00）、德寿宫 09:00–21:00、宗庙一般参观 09:00–17:30（最后入场 '
                    '16:30）、国立中央博物馆 09:30–21:00（周六夜间开放）、MMCA 首尔 10:00–21:00、Leeum 10:00–18:00、Seoul Sky '
                    '10:30–23:00、Coex 水族馆 10:00–20:00、DDP 10:00–20:00。N 首尔塔观景台 1 月 1 日–3 月 31 日休馆（缆车 '
                    '10:00–23:00）。首尔广场滑冰场 10:00–00:30（₩1,000，至 2 月 9 日）；Seoul Light 光化门 18:00–23:00、光化门市集 '
                    '17:30–22:30（至 1 月 10 日）；清溪川灯节 18:00–23:00（至 1 月 31 日）。天气：没有生效中的强风警报 — 江原的注意报已于 18:00 解除，庆北将于 '
                    '21:00 解除（第01-76号）。强风注意报涵盖西海5岛（12:30 第01-66号）、忠北（丹阳 15:30 第01-72号）、全北（群山于青岛 14:30 '
                    '第01-70号）、全南光州（木浦·珍岛·灵光落月面·海南北部·南部·莞岛(除丽瑞岛)·务安北部 13:30 第01-69号；丽水 15:00 第01-71号；新安(除黑山面) 11:50 '
                    '第01-65号）、济州（21:00–24:00 解除）、郁陵岛·独岛、庆北（21:00 解除）。大雪警报涵盖全北（扶安猬岛面 11:30 第01-64号）；大雪注意报涵盖忠南（舒川 '
                    '16:10 第01-74号；保宁岛屿 11:10 第01-63号）、全北（金堤·群山(除玉岛面) 17:30 '
                    '第01-75号；高敞·扶安(除猬岛面)；群山玉岛面(除于青岛)；群山于青岛）、全南光州（灵光落月面；咸平；灵光(除落月面)；务安北部·南部）、济州山区；大雪预备特报涵盖郁陵岛·独岛 '
                    '21:00–24:00（第01-7号）。寒流警报涵盖江原（铁原今日 21:00 '
                    '起、三陟·高城·洪川·杨口山区）与奉化山区；寒流注意报涵盖首尔·仁川（除瓮津）·京畿与江原·忠南（天安·鸡龙；公州·青阳·洪城 21:00 '
                    '起）·忠北·庆北·世宗北部部分；干燥注意报涵盖釜山·蔚山、江原东海岸、庆北。济州机场 20:00：阵雨，4.1°C，北北西 19kt，云底 2,500ft；AMO 特报 3 件至 1 月 3 '
                    '日 06:00（强风至 02:00）；2 日看板（20:28 KST，不计共用航班重复）列事前取消 1 班（BX8686 金海 08:50）、取消 14 班、延误 19 班（每行都计则取消 '
                    '17、延误 20）；金海 事前取消 5·延误 6；仁川有风切特报 2 件（16:02–21:00），出发看板（20:30 KST）列 15 班延误（10 班）。',
        'status_rows': [['今日 1/2（六）',
                         '无定期休馆：98 营业・7 公告・4 未确认（2 日确认 105/109）。周六时间：国立中央博物馆 09:30–21:00、MMCA 首尔 10:00–21:00、宗庙一般参观 '
                         '09:00–17:30、景福宫 09:00–17:00。N 首尔塔观景台 1/1–3/31 休馆。大雪警报 扶安猬岛面；大雪注意报 西海岸·济州山区；强风注意报 '
                         '西海5岛·丹阳·全南海岸·济州·郁陵岛·庆北。'],
                        ['明日 1/3（日）',
                         '六处周日休馆店休息（#1·10·39·49·53·102）；通仁市场 11:00–16:00 营业；雪 −1/−11°C（36%）。济州强风注意报将于 2 日夜间 '
                         '21:00–24:00 解除；庆北 21:00、江原 18:00 已解除。'],
                        ['首尔天气',
                         '晴，{time} 时 −8°C（体感 −12°C），西北风 11km/h，湿度 56%；今日大致晴朗，最高 −4°C、最低 −10°C，降水 0%；日出 07:46、日落 '
                         '17:24'],
                        ['1/4（一）〜1/7（四）',
                         '1 月 4 日：#35·41·61·78 + 通仁便当咖啡厅（首尔交通公社集会 08:00 首尔站、14:00 市厅）。1 月 5 日：#14·22·67。1 月 6 '
                         '日：#96·101。1 月 7 日：无休馆。']],
        'go_h': '今日时间与本周预告',
        'go_lead': '1 月 2 日（周六）：无定期休馆 — 98 营业・7 公告・4 未确认，扶安猬岛面为大雪警报，舒川·保宁岛屿与全北为大雪注意报，济州机场取消 14 班、延误 19 班。',
        'go': [['今日 1 月 2 日（周六）',
                '无定期休馆：98 处营业、7 处有公告、4 处未确认。本日每日核对确认 105/109（营业 98、有公告 7），4 处街边点位每周核对。周六时间：景福宫 09:00–17:00（最后入场 '
                '16:00）、德寿宫 09:00–21:00、宗庙一般参观 09:00–17:30（最后入场 16:30，周六不是定时讲解日）、国立中央博物馆 09:30–21:00（周六夜间开放）、MMCA 首尔 '
                '10:00–21:00、Leeum 10:00–18:00、Seoul Sky 10:30–23:00、Coex 水族馆 10:00–20:00（最后入场 19:00）、DDP '
                '10:00–20:00。N 首尔塔观景台 1 月 1 日–3 月 31 日休馆（缆车 10:00–23:00）。太宗台免费接驳车 09:30–17:30（周三至周日）；札嘎其市场营业中（下次休市为 '
                '1 月 5 日周二）。'],
               ['首都圈与全国：特报现况',
                '{time} KST 气象厅特报现况（最新为 18:00 发布的第 01-76 号）没有生效中的强风警报。强风注意报：西海5岛（白翎岛·大青岛 12:30 第01-66号；21:00–24:00 '
                '解除）、忠北（丹阳 15:30 第01-72号；3 日 03:00–06:00 解除）、全北（群山于青岛 14:30 '
                '第01-70号）、全南光州（木浦·珍岛·灵光落月面·海南北部·南部·莞岛(除丽瑞岛)·务安北部 13:30 第01-69号；丽水 15:00 第01-71号；新安(除黑山面) 11:50 '
                '第01-65号；巨文岛·草岛·莞岛丽瑞岛·黑山岛·红岛 3 日清晨）、济州市西部·北部·东部·中山间与西归浦市西部（21:00–24:00 解除）、郁陵岛·独岛（3 '
                '日夜间解除）、庆北（盈德·浦项·英阳山区·奉化山区·蔚珍平地·山区·庆州中北部·东部·南部·西部；21:00 解除 第01-76号）。江原的注意报已于 18:00 '
                '解除（第01-76号）。大雪警报：全北（扶安猬岛面 11:30 第01-64号）。大雪注意报：忠南（舒川 16:10 第01-74号；保宁岛屿 11:10 '
                '第01-63号）、全北（金堤·群山(除玉岛面) 17:30 第01-75号；高敞·扶安(除猬岛面) 04:40 第01-52号；群山玉岛面(除于青岛) 08:30 第01-58号；群山于青岛 '
                '10:10 第01-62号）、全南光州（灵光落月面 09:30 第01-60号；咸平·灵光(除落月面)·务安北部·南部 06:00 第01-55号）、济州山区（12 月 31 日 17:00 起 '
                '第12-359号）。大雪预备特报：郁陵岛·独岛 今晚 21:00–24:00（第01-7号 16:10）。今日解除：金堤·长水 07:00（第01-57号）；任实·淳昌·咸阳西北部 '
                '08:30（第01-58号）；光州西部·东部·潭阳·长城·谷城北部 09:30（第01-60号）；西海5岛 10:00（第01-61号）；井邑 '
                '13:00（第01-68号）；和顺·罗州东南部·西北部·郁陵岛·独岛 16:00（第01-73号）；泰安·瑞山 16:10（第01-74号）；江原强风 '
                '18:00（第01-76号）。寒流警报：江原（铁原今日 21:00 起 '
                '第01-61号；三陟·高城·洪川·杨口山区）、奉化山区。寒流注意报：首尔、仁川（除瓮津）、京畿、江原部分、忠南（天安·鸡龙；公州·青阳·洪城东部·西部今日 21:00 起 '
                '第01-61号）、忠北、庆北、世宗北部。干燥注意报：江原东海岸、庆北、釜山·蔚山（10:00 起 第01-61号）。首尔：晴，{time} 时 −8°C（体感 −12°C），西北风 '
                '11km/h，湿度 56%；今日大致晴朗 −4/−10°C、0%；周日雪 −1/−11°C（36%）。'],
               ['本周预告',
                '1 月 3 日（周日）：六处周日休馆店 — 乙支路 山水甲山 & '
                '小巷五花肉（#1）、南大门市场（#10）、杨大将（#39）、大成排骨（#49）、珍珠家（#53）、金熙善济州海女汤（#102）；通仁市场 11:00–16:00 营业。1 月 4 '
                '日（周一）：城山日出峰、生拌牛肉姊妹家、德寿宫、Leeum 休馆，通仁便当咖啡厅也休息；首尔交通公社集会公告 首尔站（4 号线）08:00、市厅（2 号线）14:00。1 月 5 '
                '日（周二）：景福宫、宗庙、札嘎其市场。1 月 6 日（周三）：万丈窟、姊妹面条。1 月 7 日（周四）：无休馆。'],
               ['今日济州机场与各机场',
                '济州 20:00 KST：阵雨，4.1°C（体感 −1.2°C），北北西 19kt，能见度 10km 以上，云底 2,500ft（AMO 20:00 '
                '观测）。航空气象厅机场特报在济州生效中（{time} KST 再确认）：3 件 — 风切（起飞方向）与（降落方向）12 月 31 日 22:02 – 1 月 3 日 06:00；强风 12 月 31 '
                '日 21:00 – 1 月 3 日 02:00。2 日班机（韩国机场公社看板，20:28 KST 读取，不计共用航班重复）：事前取消 1 班（釜山航空 BX8686，08:50 往金海）、取消 14 '
                '班（往光州：大韩航空 KE1604 07:50、济州航空 7C302 08:20、大韩航空 KE1610 09:00、德威航空 TW902 10:35；往群山：真航空 LJ7824 '
                '07:55、LJ7826 12:40；往丽水：真航空 LJ7918 16:00；光州起飞：德威航空 TW901 09:55、大韩航空 KE1603 10:30、济州航空 7C301 '
                '11:00、大韩航空 KE1605 11:30；群山起飞：真航空 LJ7825 10:40、LJ7827 15:20；金浦起飞：大韩航空 KE1161 17:50）、延误 19 班（往金海：釜山航空 '
                'BX8970 19:50、大韩航空 KE1562 21:05；往清州：可依航空 RF614 20:35、Eastar Jet ZE716 21:45；往金浦：大韩航空 KE1326 '
                '20:40、KE1334 20:45、KE1342 20:50、KE1284 21:10、济州航空 7C138 20:55、7C140 21:00、德威航空 TW730 21:05、帕拉塔航空 '
                'WE6504 21:10；往北京：大韩航空 KE2067 22:00；清州起飞：济州航空 7C227 20:25；金浦起飞：济州航空 7C139 20:40、Eastar Jet ZE225 '
                '21:10、大韩航空 KE1223 21:55、KE1235 22:15；光州起飞：大韩航空 KE1629 20:55）。若每行都计（含共用航班重复）：取消 17 班（含事前取消 1）、延误 20 '
                '班。仁川 20:30（AMO）：晴，−6.4°C，体感 −13.6°C，西北风 12kt，能见度 10km 以上，无云底；AMO 机场特报 2 件（风切 降落·起飞方向 '
                '16:02–21:00）。仁川出发看板（airport.kr，20:30 KST 读取）15 班延误（10 班） — 大韩航空 KE625 20:25（原 20:05）往马尼拉、德威航空 TW033 '
                '20:35（原 20:10）往芽庄、大韩航空 KE145 20:40（原 20:20）往长沙（厦门航空 MF9082·中国东方航空 MU8944 共用）、首尔航空 RS905 20:40（原 '
                '20:10）往关岛、Eastar Jet ZE561 21:10（原 20:50）往芽庄、大韩航空 KE751 21:20（原 20:40）往东京羽田（日本航空 JL5256·法国航空 '
                'AF5366·维珍航空 VS5529 共用）、德威航空 TW307 21:40（原 20:20）往大阪关西、大韩航空 KE403 22:00（原 20:00）往雪梨、首尔航空 RS095 '
                '22:25（原 20:55）往岘港、菲律宾航空 PR403 23:00（原 20:30）往马尼拉 — 无取消。金海 20:00：晴，−1.0°C（体感 −6.2°C），西北风 7kt，能见度 '
                '10km 以上，云底 5,000ft（AMO 20:00），无特报；金海看板（20:28 KST 读取，不计共用航班重复）列 5 班事前取消（釜山航空 BX8056 14:50、BX8064 '
                '18:20 往金浦；BX8686 10:00 济州起飞；BX8053 17:45、BX8059 21:15 金浦起飞）、无取消、6 班延误（国际线出发：台湾虎航 IT607 21:00 '
                '往台北；国内线抵达：釜山航空 BX8970 21:05、大韩航空 KE1562 22:05 济州起飞；国际线抵达：真航空 LJ586 19:35 台中起飞、LJ528 19:55 札幌起飞、大韩航空 '
                'KE1409 20:45 仁川起飞）。若每行都计：事前取消 10、延误 11。'],
               ['今日首尔',
                '周六时间：国立中央博物馆 09:30–21:00（周六夜间开放）、MMCA 首尔 10:00–21:00、Seoul Sky 10:30–23:00、Coex 水族馆 '
                '10:00–20:00（最后入场 19:00）、DDP 10:00–20:00、德寿宫 09:00–21:00、景福宫 09:00–17:00（最后入场 16:00）、宗庙一般参观 '
                '09:00–17:30（最后入场 16:30）。首尔广场滑冰场 10:00–00:30（₩1,000）。Seoul Light 光化门 18:00–23:00 与光化门市集 '
                '17:30–22:30、清溪川首尔灯节 18:00–23:00。日落 17:24。N 首尔塔缆车 10:00–23:00（观景台至 3 月 31 日休馆）。'],
               ['确认来源',
                '气象厅特报与特报现况（weather.go.kr）、航空气象厅空港气象与空港特报（amo.kma.go.kr）、济州运航看板（airport.co.kr/jeju）、宫殿休馆规则 — '
                '各项目的出处链接在本页末尾。']],
        'wx_h': '首尔今日：大致晴朗，−4/−10°C，降水 0%',
        'wx_b': '{time} 时晴，−8°C（体感 −12°C），西北风 11km/h，湿度 56%。今日（1 月 2 日）大致晴朗 — 最高 −4°C、最低 −10°C、降水机率 0%。周日雪 '
                '−1/−11°C（36%），周一雪 −1/−7°C（46%），周二晴 −2/−9°C（29%），周三雪 0/−9°C（61%），周四晴 −6/−13°C（0%）。日出 07:46、日落 17:24。',
        'act': [['首尔・仁川・京畿天气',
                 '{time} KST 气象厅特报现况（最新为 18:00 的第 01-76 号）：无强风警报（江原 18:00、庆北 21:00 解除 第01-76号）。强风注意报 西海5岛（12:30 '
                 '第01-66号）·忠北丹阳（15:30 第01-72号）·全北群山于青岛（14:30 第01-70号）·全南光州（木浦·珍岛·灵光落月面·海南北部·南部·莞岛(除丽瑞岛)·务安北部 13:30 '
                 '第01-69号、丽水 15:00 第01-71号、新安(除黑山面) 11:50 第01-65号）·济州（21:00–24:00 解除）·郁陵岛·独岛（3 日夜间解除）·庆北（21:00 '
                 '解除）。大雪警报 全北（扶安猬岛面 11:30 第01-64号）。大雪注意报 忠南（舒川 16:10 第01-74号；保宁岛屿 11:10）·全北（金堤·群山(除玉岛面) 17:30 '
                 '第01-75号、高敞·扶安(除猬岛面)、群山玉岛面(除于青岛)、群山于青岛）·全南光州（灵光落月面、咸平·灵光(除落月面)·务安北部·南部）·济州山区。大雪预备特报 郁陵岛·独岛 '
                 '21:00–24:00（第01-7号）。解除：井邑 13:00（第01-68号）、和顺·罗州东南部·西北部·郁陵岛·独岛 16:00（第01-73号）、泰安·瑞山 '
                 '16:10（第01-74号）、江原强风 18:00（第01-76号）。寒流警报 江原（铁原 21:00 起）·奉化山区，寒流注意报 '
                 '首尔·仁川（除瓮津）·京畿·江原部分·忠南（天安·鸡龙；公州·青阳·洪城 21:00 起）·忠北·庆北·世宗北部，干燥注意报 江原东海岸·庆北·釜山·蔚山（10:00 起 第01-61号）。'],
                ['今日首尔',
                 '无定期休馆：98 处营业・7 处有公告・4 处未确认。景福宫 09:00–17:00（最后入场 16:00）、德寿宫 09:00–21:00、宗庙一般参观 09:00–17:30（最后入场 '
                 '16:30）、国立中央博物馆 09:30–21:00、MMCA 首尔 10:00–21:00、Seoul Sky 10:30–23:00、Coex 水族馆 10:00–20:00。N 首尔塔缆车 '
                 '10:00–23:00（观景台 1/1–3/31 休馆）。首尔广场滑冰场 10:00–00:30、Seoul Light 光化门 18:00–23:00、光化门市集 '
                 '17:30–22:30、清溪川灯节 18:00–23:00。'],
                ['今日济州机场',
                 '济州 20:00：阵雨，4.1°C（体感 −1.2°C），北北西 19kt，云底 2,500ft（AMO 20:00）；AMO 特报 3 件 — 风切（起飞·降落方向）至 1 月 3 日 '
                 '06:00、强风至 1 月 3 日 02:00。KAC 2 日看板（20:28 KST 读取，不计共用航班重复）：事前取消 1 班（釜山航空 BX8686 08:50 往金海）、取消 14 '
                 '班（往光州：大韩航空 KE1604 07:50、济州航空 7C302 08:20、大韩航空 KE1610 09:00、德威航空 TW902 10:35；往群山：真航空 LJ7824 '
                 '07:55、LJ7826 12:40；往丽水：真航空 LJ7918 16:00；光州起飞：德威航空 TW901 09:55、大韩航空 KE1603 10:30、济州航空 7C301 '
                 '11:00、大韩航空 KE1605 11:30；群山起飞：真航空 LJ7825 10:40、LJ7827 15:20；金浦起飞：大韩航空 KE1161 17:50）、延误 19 '
                 '班（往金海：釜山航空 BX8970 19:50、大韩航空 KE1562 21:05；往清州：可依航空 RF614 20:35、Eastar Jet ZE716 21:45；往金浦：大韩航空 '
                 'KE1326 20:40、KE1334 20:45、KE1342 20:50、KE1284 21:10、济州航空 7C138 20:55、7C140 21:00、德威航空 TW730 '
                 '21:05、帕拉塔航空 WE6504 21:10；往北京：大韩航空 KE2067 22:00；清州起飞：济州航空 7C227 20:25；金浦起飞：济州航空 7C139 20:40、Eastar '
                 'Jet ZE225 21:10、大韩航空 KE1223 21:55、KE1235 22:15；光州起飞：大韩航空 KE1629 20:55）。若每行都计（含共用航班重复）：取消 17 班、延误 '
                 '20 班。出发前请向航空公司确认。'],
                ['明日（周日）',
                 '六处周日休馆店休息 — 乙支路 山水甲山 & 小巷五花肉（#1）、南大门市场（#10）、杨大将（#39）、大成排骨（#49）、珍珠家（#53）、金熙善济州海女汤（#102）；通仁市场 '
                 '11:00–16:00 营业。雪 −1/−11°C（36%）。']],
        'faq': [['姊妹面条今天有开吗？',
                 '有。济州市的姊妹面条每周三休息，所以今天 1 月 2 日（周六）营业 09:00–18:00（14:30〜16:10 休息，最后点餐 17:50），下次周三休息是 1 月 6 '
                 '日。避开午餐时间排队较短。'],
                ['今天有休息的地方吗？',
                 '没有。已核对的 109 处今天 1 月 2 日（周六）没有定期休馆的店：98 处营业、7 处有公告、4 处未确认。本日每日核对确认 105/109（营业 98、有公告 7），其余 4 '
                 '处是每周核对的街边点位。周六时间：国立中央博物馆 09:30–21:00（周六夜间开放）、MMCA 首尔 10:00–21:00、宗庙一般参观 09:00–17:30（最后入场 '
                 '16:30）、景福宫 09:00–17:00（最后入场 16:00）、德寿宫 09:00–21:00。N 首尔塔观景台 1 月 1 日–3 月 31 日休馆（缆车 '
                 '10:00–23:00）。清单免费、无需账号。'],
                ['城山日出节的烟火是几点？',
                 '第 34 届城山日出节（济州西归浦城山日出峰，12 月 31 日至 1 月 1 日）已结束。新年烟火依节庆 12 月 29 日的天气公告由 1 月 1 日 00:00 改至 12 月 31 日 '
                 '18:00（前夜）并于当晚施放；1 月 1 日 06:10 迎日出登山与 08:00 年糕汤分享取消。城山日出峰每日 06:00–18:00 开放，每月第一个周一休息（下次 1 月 5 日）。'],
                ['仁川机场今天挤吗？',
                 '今日不引用拥挤预报 — 即时出发·抵达看板在 airport.kr。仁川 20:30 KST（AMO）：晴，−6.4°C（体感 −13.6°C），西北风 12kt，能见度 10km 以上；AMO '
                 '机场特报 2 件（风切 降落·起飞方向 16:02–21:00）。仁川出发看板（airport.kr，20:30 KST 读取）15 班延误（10 班） — 大韩航空 KE625 20:25（原 '
                 '20:05）往马尼拉、德威航空 TW033 20:35（原 20:10）往芽庄、大韩航空 KE145 20:40（原 20:20）往长沙（厦门航空 MF9082·中国东方航空 MU8944 '
                 '共用）、首尔航空 RS905 20:40（原 20:10）往关岛、Eastar Jet ZE561 21:10（原 20:50）往芽庄、大韩航空 KE751 21:20（原 '
                 '20:40）往东京羽田（日本航空 JL5256·法国航空 AF5366·维珍航空 VS5529 共用）、德威航空 TW307 21:40（原 20:20）往大阪关西、大韩航空 KE403 '
                 '22:00（原 20:00）往雪梨、首尔航空 RS095 22:25（原 20:55）往岘港、菲律宾航空 PR403 23:00（原 20:30）往马尼拉 — 无取消。金海 '
                 '20:00：晴，−1.0°C，西北风 7kt，无特报；金海看板（20:28 KST）列事前取消 5 班·延误 6 班·无取消。'],
                ['今天有气象特报吗？',
                 '没有 — 只有注意报，没有警报。{time} KST 气象厅特报现况（最新为 18:00 的第 01-76 号）没有强风警报；江原的注意报已于 18:00 解除，庆北将于 21:00 '
                 '解除（第01-76号）。大雪警报涵盖全北（扶安猬岛面 11:30 第01-64号），大雪注意报涵盖忠南（舒川 16:10 第01-74号；保宁岛屿 11:10 '
                 '第01-63号）、全北（金堤·群山(除玉岛面) 17:30 '
                 '第01-75号；高敞·扶安(除猬岛面)；群山玉岛面(除于青岛)；群山于青岛）、全南光州（灵光落月面；咸平·灵光(除落月面)；务安北部·南部）、济州山区。强风注意报涵盖西海5岛（12:30 '
                 '第01-66号）、忠北丹阳（15:30 第01-72号）、全北群山于青岛（14:30 第01-70号）、全南光州（木浦·珍岛·灵光落月面·海南北部·南部·莞岛(除丽瑞岛)·务安北部 13:30 '
                 '第01-69号；丽水 15:00 第01-71号；新安(除黑山面) 11:50 第01-65号）、济州市西部·北部·东部·中山间与西归浦市西部、郁陵岛·独岛、庆北（21:00 '
                 '解除）。寒流警报涵盖江原（铁原今日 21:00 起、三陟·高城·洪川·杨口山区）与奉化山区；寒流注意报涵盖首尔、仁川（除瓮津）、京畿、江原部分、忠南（天安·鸡龙；公州·青阳·洪城 21:00 '
                 '起）、忠北、庆北、世宗北部；干燥注意报涵盖釜山·蔚山（10:00 起 第01-61号）、江原东海岸、庆北。大雪预备特报涵盖郁陵岛·独岛 21:00–24:00（第01-7号 '
                 '16:10）。今日解除：金堤·长水 07:00、任实·淳昌·咸阳西北部 08:30、光州市区·潭阳·长城·谷城北部 09:30、西海5岛 10:00、井邑 '
                 '13:00、和顺·罗州东南部·西北部·郁陵岛·独岛 16:00、泰安·瑞山 16:10、江原强风 18:00。'],
                ['济州机场的班机今天恢复正常了吗？',
                 '没有 — 取消 14 班、延误 19 班。韩国机场公社 2 日看板（20:28 KST 读取，不计共用航班重复）列事前取消 1 班（釜山航空 BX8686 08:50 往金海）、取消 14 '
                 '班（往光州：大韩航空 KE1604 07:50、济州航空 7C302 08:20、大韩航空 KE1610 09:00、德威航空 TW902 10:35；往群山：真航空 LJ7824 '
                 '07:55、LJ7826 12:40；往丽水：真航空 LJ7918 16:00；光州起飞：德威航空 TW901 09:55、大韩航空 KE1603 10:30、济州航空 7C301 '
                 '11:00、大韩航空 KE1605 11:30；群山起飞：真航空 LJ7825 10:40、LJ7827 15:20；金浦起飞：大韩航空 KE1161 17:50）、延误 19 '
                 '班（往金海：釜山航空 BX8970 19:50、大韩航空 KE1562 21:05；往清州：可依航空 RF614 20:35、Eastar Jet ZE716 21:45；往金浦：大韩航空 '
                 'KE1326 20:40、KE1334 20:45、KE1342 20:50、KE1284 21:10、济州航空 7C138 20:55、7C140 21:00、德威航空 TW730 '
                 '21:05、帕拉塔航空 WE6504 21:10；往北京：大韩航空 KE2067 22:00；清州起飞：济州航空 7C227 20:25；金浦起飞：济州航空 7C139 20:40、Eastar '
                 'Jet ZE225 21:10、大韩航空 KE1223 21:55、KE1235 22:15；光州起飞：大韩航空 KE1629 20:55）。若每行都计（含共用航班重复）：取消 17 班、延误 '
                 '20 班。航空气象厅济州机场特报 3 件至 1 月 3 日 06:00（风切起飞·降落方向，强风至 1 月 3 日 02:00）— 20:00 观测为阵雨，4.1°C，北北西 '
                 '19kt。出发前请向航空公司确认。']],
        'city': [['What to wear', '最高约 −4°C、夜间 −10°C 的晴天，西北风：冬季大衣、手套、围巾与防滑鞋。周日有雪 −1/−11°C（36%），手套别收。']],
        'src': [['Apple Weather',
                 ['{src_short}, {time}',
                  'Apple Weather',
                  'https://developer.apple.com/weatherkit/data-source-attribution/',
                  '首尔今日 1 月 2 日预报：大致晴朗，最高 −4°C·最低 −10°C，降水机率 0%；{time} 时晴 −8°C（体感 −12°C），西北风 11km/h，湿度 56%；周日雪 '
                  '−1/−11°C（36%）']]]},
 'es': {'for': '2027-01-02',
        'calm': False,
        'title': 'Sáb 2 ene: sin cierres; nieve oeste; Jeju 14 cancelados',
        'desc': 'Sábado 2 ene: no cierra ninguno de los 109. Alerta de nevadas Buan Wido-myeon; aviso costa '
                'oeste·Jeju; Jeju 14 cancelados, 19 retrasados.',
        'h1': 'Seúl, {es_day}: no cierra nadie y los avisos de nieve se mueven a la costa oeste mientras los vuelos '
              'de Jeju se acumulan',
        'badge': 'HOY — SIN CIERRE HABITUAL: 98 ABIERTOS · 7 AVISO · 4 SIN CONFIRMAR · ALERTA DE NEVADAS JEONBUK '
                 '(BUAN WIDO-MYEON 11:30 01-64) · AVISO DE NEVADAS CHUNGNAM (SEOCHEON 16:10 01-74; ISLAS BORYEONG '
                 '11:10 01-63), JEONBUK (GIMJE·GUNSAN SALVO OKDO-MYEON 17:30 01-75; GOCHANG·BUAN SALVO WIDO-MYEON '
                 '04:40 01-52; GUNSAN OKDO-MYEON SALVO EOCHEONGDO 08:30 01-58; GUNSAN EOCHEONGDO 10:10 01-62), '
                 'JEONNAM·GWANGJU (HAMPYEONG·YEONGGWANG SALVO NAKWOL-MYEON·MUAN NORTE·SUR 06:00 01-55; YEONGGWANG '
                 'NAKWOL-MYEON 09:30 01-60), MONTAÑA DE JEJU · AVISO PRELIMINAR DE NIEVE ULLEUNGDO·DOKDO 21:00–24:00 '
                 '(01-7) · SIN ALERTA DE VIENTO · AVISO DE VIENTO SEHAEDO 12:30 (01-66)·CHUNGBUK DANYANG 15:30 '
                 '(01-72)·JEONBUK GUNSAN EOCHEONGDO 14:30 (01-70)·JEONNAM·GWANGJU (MOKPO·JINDO·YEONGGWANG '
                 'NAKWOL-MYEON·HAENAM NORTE·SUR·WANDO SALVO YEOSEODO·MUAN NORTE 13:30 01-69; YEOSU 15:00 '
                 '01-71)·JEJU·ULLEUNGDO·DOKDO·GYEONGBUK (LEVANTAMIENTO 21:00 01-76) · ALERTA DE OLA DE FRÍO GANGWON '
                 '(CHEORWON)·MONTAÑA DE BONGHWA · AVISO DE OLA DE FRÍO SEÚL·INCHEON·GYEONGGI · AVISO DE SEQUEDAD '
                 'BUSAN·ULSAN 10:00 01-61 · JEJU 1 PRECANCELADO·13 CANCELADOS·13 RETRASADOS (SIN DUPLICADOS DE '
                 'CÓDIGO COMPARTIDO) · INCHEON CIZALLADURA 16:02–21:00 (2)',
        'sub': 'Comprobado el {es_long}, {time} KST. Hoy es sábado 2 de enero de 2027, el primer fin de semana del '
               'año, y ninguno de los 109 lugares comprobados cierra hoy por su día libre habitual: 98 abiertos, 7 '
               'abiertos con aviso y 4 puntos de calle sin confirmar (se comprueban cada semana). La comprobación '
               'diaria de hoy confirmó 105 de los 109 (98 abiertos, 7 abiertos con aviso). Horario del sábado: '
               'Gyeongbokgung 09:00–17:00 (última entrada 16:00), Deoksugung 09:00–21:00, visita general de Jongmyo '
               '09:00–17:30 (última entrada 16:30; el sábado no es día de visita guiada), Museo Nacional de Corea '
               '09:30–21:00 (apertura nocturna del sábado), MMCA Seúl 10:00–21:00, Leeum 10:00–18:00, Seoul Sky '
               '10:30–23:00, Coex Aquarium 10:00–20:00 (última entrada 19:00) y DDP 10:00–20:00. El observatorio de '
               'N Seoul Tower está cerrado del 1 de enero al 31 de marzo (el teleférico funciona 10:00–23:00). La '
               'pista de hielo de la Plaza de Seúl abre 10:00–00:30 por ₩1,000 (hasta el 9 de febrero); Seoul Light '
               'Gwanghwamun 18:00–23:00 y el mercado de Gwanghwamun 17:30–22:30 (hasta el 10 de enero); el Festival '
               'de Farolillos de Seúl en Cheonggyecheon 18:00–23:00 (hasta el 31 de enero); el Seoul Winter Festival '
               'sigue hasta el 31 de enero. Mañana, domingo 3 de enero, cierran seis lugares por su día libre '
               'dominical — Euljiro Golden Pork Belly Alley (#1), Namdaemun Market (#10), Yangdaejang (#39), Daesong '
               'Galbi (#49), Jinju-jip (#53) y Kim Hee-seon Jeju Momguk (#102). El portal de la e-Arrival Card sigue '
               'fuera de servicio hasta el 25 de enero de 2027 — rellena la tarjeta de llegada en papel en el avión; '
               'Seoul Metro anuncia una protesta en la estación de Seúl (línea 4) a las 08:00 y en City Hall (línea '
               '2) a las 14:00 del lunes 4 de enero. Tiempo: la tabla de avisos de la KMA a las {time} KST (último '
               'boletín 01-76, emitido a las 18:00 de hoy) no tiene ninguna alerta de viento fuerte en vigor. Un '
               'aviso de viento fuerte cubre Seohaedo (Baengnyeongdo·Daecheongdo, desde las 12:30, 01-66; '
               'levantamiento 21:00–24:00), Chungbuk (Danyang, desde las 15:30, 01-72; levantamiento 3 de enero '
               'madrugada 03:00–06:00), Jeonbuk (Gunsan Eocheongdo desde las 14:30, 01-70; levantamiento '
               '21:00–24:00), Jeonnam·Gwangju (Mokpo, Jindo, Yeonggwang Nakwol-myeon, Haenam norte·sur, Wando salvo '
               'Yeoseodo y Muan norte desde las 13:30, 01-69; Yeosu desde las 15:00, 01-71; levantamiento '
               '21:00–24:00 — Sinan salvo Heuksan-myeon desde las 11:50, 01-65; Geomundo·Chodo, Wando Yeoseodo, '
               'Heuksando·Hongdo; levantamiento 3 de enero madrugada 03:00–06:00), Jeju-si oeste·norte·este·media '
               'montaña y Seogwipo oeste (levantamiento 21:00–24:00), Ulleungdo·Dokdo (levantamiento 3 de enero '
               'noche 21:00–24:00) y Gyeongbuk (Yeongdeok·Pohang·montaña de Yeongyang·Bonghwa·llanura y montaña de '
               'Uljin·Gyeongju centro-norte·este·sur·oeste; levantado a las 21:00 por 01-76); el aviso de Gangwon se '
               'levantó a las 18:00 (01-76). Una alerta de nevadas fuertes cubre Jeonbuk (Buan Wido-myeon, elevada a '
               'las 11:30, 01-64). Un aviso de nevadas cubre Chungnam (Seocheon desde las 16:10, 01-74; islas '
               'Boryeong desde las 11:10, 01-63), Jeonbuk (Gimje·Gunsan salvo Okdo-myeon desde las 17:30, 01-75; '
               'Gochang, Buan salvo Wido-myeon desde las 04:40, 01-52; Gunsan Okdo-myeon salvo Eocheongdo desde las '
               '08:30, 01-58; Gunsan Eocheongdo desde las 10:10, 01-62), Jeonnam·Gwangju (Yeonggwang Nakwol-myeon '
               'desde las 09:30, 01-60; Hampyeong, Yeonggwang salvo Nakwol-myeon, Muan norte·sur desde las 06:00, '
               '01-55) y la montaña de Jeju (desde las 17:00 del 31 de diciembre, 12-359); a las 16:10 se emitió un '
               'aviso preliminar de nevadas para Ulleungdo·Dokdo (01-7) para las 21:00–24:00 de esta noche. '
               'Levantados hoy: Gimje·Jangsu a las 07:00 (01-57); Imsil·Sunchang y Hamyang noroeste a las 08:30 '
               '(01-58); Gwangju oeste·este, Damyang, Jangseong y Gokseong norte a las 09:30 (01-60); Seohaedo a las '
               '10:00 (01-61, emitido 08:50, 01-59); Jeongeup a las 13:00 (01-68); Hwasun, Naju sureste·noroeste y '
               'Ulleungdo·Dokdo a las 16:00 (01-73); Taean y Seosan a las 16:10 (01-74). Una alerta de ola de frío '
               'cubre Gangwon (Cheorwon, con efecto a las 21:00 de hoy, 01-61; montaña de '
               'Samcheok·Goseong·Hongcheon·Yanggu) y la montaña de Bonghwa (Gyeongbuk); un aviso de ola de frío '
               'cubre Seúl, Incheon (salvo Ongjin), Gyeonggi, partes de Gangwon '
               '(Taebaek·Yeongwol·Hoengseong·Wonju·Hwacheon·Chuncheon, montaña de Donghae·Sokcho·Yangyang, llanura y '
               'montaña de Pyeongchang, montaña de Gangneung, llanura y montaña de Jeongseon, llanura de '
               'Hongcheon·Yanggu·Inje, montaña de Inje), Chungnam (Cheonan·Gyeryong; Gongju·Cheongyang·Hongseong '
               'este·oeste desde las 21:00 de hoy, 01-61), Chungbuk, Gyeongbuk '
               '(Sangju·Mungyeong·Yecheon·Yeongju·Uiseong·Cheongsong·Andong norte·este-sur·oeste, llanura y montaña '
               'de Yeongyang, llanura de Bonghwa, montaña de Uljin) y Sejong norte. Un aviso de sequedad cubre la '
               'costa este de Gangwon, Gyeongbuk (Yeongdeok·Pohang·montaña de Uljin) y, desde las 10:00 (01-61), '
               'Busan y Ulsan. Seúl está despejado, −8 °C a las {time} (sensación −12 °C), viento noroeste 11 km/h, '
               'humedad 56 %; hoy mayormente despejado, máxima −4 °C y mínima −10 °C, 0 % de precipitación; domingo '
               'nieve −1/−11 °C (36 %), lunes nieve −1/−7 °C (46 %). Aeropuertos a las 20:00 KST: Jeju chubascos, '
               '4,1 °C (sensación −1,2 °C), nornoroeste 19 kt, visibilidad 10 km o más, techo 2.500 ft (AMO 20:00) — '
               'avisos aeronáuticos de la AMO en vigor en Jeju (3) hasta las 06:00 del 3 de enero para cizalladura '
               '(dirección de despegue·aterrizaje) y hasta las 02:00 del 3 de enero para viento fuerte. El panel de '
               'Korea Airports Corporation para el 2 de enero (leído 20:28 KST; sin duplicados de código compartido) '
               'lista 1 vuelo precancelado (Air Busan BX8686 a Gimhae, salida 08:50), 14 cancelados (a Gwangju: '
               "Korean Air KE1604 07:50, Jeju Air 7C302 08:20, Korean Air KE1610 09:00, T'way TW902 10:35; a Gunsan: "
               "Jin Air LJ7824 07:55, LJ7826 12:40; a Yeosu: Jin Air LJ7918 16:00; desde Gwangju: T'way TW901 09:55, "
               'Korean Air KE1603 10:30, Jeju Air 7C301 11:00, Korean Air KE1605 11:30; desde Gunsan: Jin Air LJ7825 '
               '10:40, LJ7827 15:20; desde Gimpo: Korean Air KE1161 17:50) y 19 retrasados (a Gimhae: Air Busan '
               'BX8970 19:50, Korean Air KE1562 21:05; a Cheongju: Aero K RF614 20:35, Eastar Jet ZE716 21:45; a '
               "Gimpo: Korean Air KE1326 20:40, KE1334 20:45, KE1342 20:50, Jeju Air 7C138 20:55, 7C140 21:00, T'way "
               'TW730 21:05, Parata Air WE6504 21:10, Korean Air KE1284 21:10; a Beijing: Korean Air KE2067 22:00; '
               'desde Cheongju: Jeju Air 7C227 20:25; desde Gimpo: Jeju Air 7C139 20:40, Eastar Jet ZE225 21:10, '
               'Korean Air KE1223 21:55, KE1235 22:15; desde Gwangju: Korean Air KE1629 20:55). Contando todas las '
               'filas del panel incluidas las duplicadas por código compartido: 17 cancelados (1 precancelado) y 20 '
               'retrasados. El panel de Gimhae (leído 20:28 KST; sin duplicados de código compartido) lista 5 vuelos '
               'precancelados (Air Busan BX8056 14:50 y BX8064 18:20 a Gimpo, BX8686 10:00 desde Jeju, BX8053 17:45 '
               'y BX8059 21:15 desde Gimpo), ninguna cancelación y 6 retrasados (salidas internacionales: Tigerair '
               'Taiwan IT607 21:00 a Taipei; llegadas nacionales: Air Busan BX8970 21:05 y Korean Air KE1562 22:05 '
               'desde Jeju; llegadas internacionales: Jin Air LJ586 19:35 desde Taichung, LJ528 19:55 desde Sapporo, '
               'Korean Air KE1409 20:45 desde Incheon); contando cada fila, 10 precancelados y 11 retrasados. '
               'Incheon: AMO 20:30: despejado, −6,4 °C, sensación −13,6 °C, noroeste 12 kt, visibilidad 10 km o más, '
               'sin techo; avisos aeronáuticos de la AMO en vigor (2): cizalladura (dirección de aterrizaje) y '
               'cizalladura (dirección de despegue), 16:02–21:00 del 2 de enero. Su panel de salidas en airport.kr '
               '(leído 20:30 KST) lista 15 salidas retrasadas (10 vuelos) — Korean Air KE625 20:25 (antes 20:05) a '
               "Manila, T'way TW033 20:35 (antes 20:10) a Nha Trang, Korean Air KE145 20:40 (antes 20:20) a Changsha "
               '(Xiamen MF9082 y China Eastern MU8944 códigos compartidos), Air Seoul RS905 20:40 (antes 20:10) a '
               'Guam, Eastar Jet ZE561 21:10 (antes 20:50) a Nha Trang, Korean Air KE751 21:20 (antes 20:40) a Tokio '
               'Haneda (Japan Airlines JL5256, Air France AF5366 y Virgin Atlantic VS5529 códigos compartidos), '
               "T'way TW307 21:40 (antes 20:20) a Osaka Kansai, Korean Air KE403 22:00 (antes 20:00) a Sídney, Air "
               'Seoul RS095 22:25 (antes 20:55) a Da Nang y Philippine Airlines PR403 23:00 (antes 20:30) a Manila — '
               'y ninguna cancelación (no se cita un total del día).',
        'status_b': 'Hoy, sábado 2 de enero: no cierra ninguno de los 109 comprobados — 98 abiertos, 7 abiertos con '
                    'aviso y 4 puntos de calle sin confirmar (se comprueban cada semana). La comprobación diaria de '
                    'hoy confirmó 105/109 (98 abiertos, 7 abiertos con aviso). Horario del sábado: Gyeongbokgung '
                    '09:00–17:00 (última entrada 16:00), Deoksugung 09:00–21:00, visita general de Jongmyo '
                    '09:00–17:30 (última entrada 16:30), Museo Nacional de Corea 09:30–21:00 (apertura nocturna del '
                    'sábado), MMCA Seúl 10:00–21:00, Leeum 10:00–18:00, Seoul Sky 10:30–23:00, Coex Aquarium '
                    '10:00–20:00, DDP 10:00–20:00. El observatorio de N Seoul Tower está cerrado del 1 de enero al '
                    '31 de marzo (teleférico 10:00–23:00). Pista de hielo de la Plaza de Seúl 10:00–00:30 (₩1.000, '
                    'hasta el 9 de febrero); Seoul Light Gwanghwamun 18:00–23:00 y mercado de Gwanghwamun '
                    '17:30–22:30 (hasta el 10 de enero); farolillos de Cheonggyecheon 18:00–23:00 (hasta el 31 de '
                    'enero). Tiempo: no hay alerta de viento fuerte en vigor — el aviso de Gangwon se levantó a las '
                    '18:00 y el de Gyeongbuk se levanta a las 21:00 (01-76). Un aviso de viento fuerte cubre '
                    'Seohaedo (12:30, 01-66), Chungbuk (Danyang 15:30, 01-72), Jeonbuk (Gunsan Eocheongdo 14:30, '
                    '01-70), Jeonnam·Gwangju (Mokpo·Jindo·Yeonggwang Nakwol-myeon·Haenam norte·sur·Wando salvo '
                    'Yeoseodo·Muan norte 13:30, 01-69; Yeosu 15:00, 01-71; Sinan salvo Heuksan-myeon 11:50, 01-65), '
                    'Jeju (levantamiento 21:00–24:00), Ulleungdo·Dokdo y Gyeongbuk (levantamiento 21:00). Una alerta '
                    'de nevadas cubre Jeonbuk (Buan Wido-myeon, 11:30, 01-64); un aviso de nevadas cubre Chungnam '
                    '(Seocheon 16:10, 01-74; islas Boryeong 11:10, 01-63), Jeonbuk (Gimje·Gunsan salvo Okdo-myeon '
                    '17:30, 01-75; Gochang·Buan salvo Wido-myeon; Gunsan Okdo-myeon salvo Eocheongdo; Gunsan '
                    'Eocheongdo), Jeonnam·Gwangju (Yeonggwang Nakwol-myeon, Hampyeong, Yeonggwang salvo '
                    'Nakwol-myeon, Muan norte·sur) y la montaña de Jeju; un aviso preliminar de nevadas cubre '
                    'Ulleungdo·Dokdo para las 21:00–24:00 (01-7). Una alerta de ola de frío cubre Gangwon (Cheorwon '
                    'desde las 21:00 de hoy, montaña de Samcheok·Goseong·Hongcheon·Yanggu) y la montaña de Bonghwa; '
                    'un aviso de ola de frío cubre Seúl·Incheon (salvo Ongjin)·Gyeonggi y partes de Gangwon·Chungnam '
                    '(Cheonan·Gyeryong; Gongju·Cheongyang·Hongseong desde las 21:00)·Chungbuk·Gyeongbuk·Sejong '
                    'norte; un aviso de sequedad cubre Busan·Ulsan, la costa este de Gangwon y Gyeongbuk. Aeropuerto '
                    'de Jeju 20:00: chubascos, 4,1 °C, nornoroeste 19 kt, techo 2.500 ft; avisos de la AMO (3) hasta '
                    'las 06:00 del 3 de enero; el panel del 2 de enero (20:28 KST, sin duplicados de código '
                    'compartido) lista 1 vuelo precancelado (BX8686 a Gimhae 08:50), 14 cancelados y 19 retrasados '
                    '(17 cancelados y 20 retrasados contando cada fila); Gimhae 5 precancelados·6 retrasados; '
                    'Incheon tiene 2 avisos de cizalladura (16:02–21:00) y su panel de salidas (leído 20:30 KST) '
                    'lista 15 salidas retrasadas (10 vuelos).',
        'status_rows': [['Hoy, sáb 2 ene',
                         'Sin cierre habitual: 98 abiertos, 7 aviso, 4 sin confirmar (105/109 comprobados el 2 ene). '
                         'Horario del sábado: Museo Nacional 09:30–21:00, MMCA Seúl 10:00–21:00, visita general de '
                         'Jongmyo 09:00–17:30, Gyeongbokgung 09:00–17:00. Observatorio de N Seoul Tower cerrado 1 '
                         'ene–31 mar. Alerta de nevadas Buan Wido-myeon; aviso costa oeste·montaña de Jeju; aviso de '
                         'viento Seohaedo·Danyang·costa de Jeonnam·Jeju·Ulleungdo·Gyeongbuk.'],
                        ['Mañana, dom 3 ene',
                         'Cierran seis por día libre dominical (#1·10·39·49·53·102); Tongin Market abierto '
                         '11:00–16:00; nieve −1/−11 °C (36 %). Los avisos de viento de Jeju se levantan el 2 ene '
                         'noche 21:00–24:00; Gyeongbuk a las 21:00; Gangwon se levantó a las 18:00.'],
                        ['Seúl hoy',
                         'Despejado, −8 °C a las {time} (sensación −12 °C), viento noroeste 11 km/h, humedad 56 %; '
                         'hoy mayormente despejado, máxima −4 °C y mínima −10 °C, 0 % de precipitación; amanecer '
                         '07:46, atardecer 17:24'],
                        ['Lun 4 – jue 7 ene',
                         'Lun 4: #35·41·61·78 + cafetería de fiambreras de Tongin (protesta de Seoul Metro 08:00 '
                         'estación de Seúl, 14:00 City Hall). Mar 5: #14·22·67. Mié 6: #96·101. Jue 7: sin '
                         'cierres.']],
        'go_h': 'Horario de hoy y la semana',
        'go_lead': 'Sábado 2 de enero: no cierra ninguno por su día libre — 98 abiertos, 7 aviso, 4 sin confirmar; '
                   'una alerta de nevadas cubre Buan Wido-myeon, un aviso de nevadas cubre Seocheon·islas Boryeong y '
                   'Jeonbuk, y el aeropuerto de Jeju tiene 14 cancelados y 19 retrasados.',
        'go': [['Hoy, sábado 2 de enero',
                'Sin cierre habitual: 98 abiertos, 7 con aviso, 4 sin confirmar. La comprobación diaria del 2 de '
                'enero confirmó 105 de los 109; los cuatro puntos de calle se comprueban cada semana. Horario del '
                'sábado: Gyeongbokgung 09:00–17:00 (última entrada 16:00), Deoksugung 09:00–21:00, visita general de '
                'Jongmyo 09:00–17:30 (última entrada 16:30 — el sábado no es día de visita guiada), Museo Nacional '
                'de Corea 09:30–21:00 (apertura nocturna del sábado), MMCA Seúl 10:00–21:00, Leeum 10:00–18:00, '
                'Seoul Sky 10:30–23:00, Coex Aquarium 10:00–20:00 (última entrada 19:00), DDP 10:00–20:00. El '
                'observatorio de N Seoul Tower está cerrado del 1 de enero al 31 de marzo (teleférico 10:00–23:00). '
                'El autobús gratuito de Taejongdae funciona 09:30–17:30 (miércoles a domingo); Jagalchi Market está '
                'abierto (próximo cierre, martes 5 de enero).'],
               ['Área capital y Corea: qué dice la tabla de avisos ahora',
                'A las {time} KST la tabla de avisos de la KMA (último boletín 01-76, emitido a las 18:00) no tiene '
                'ninguna alerta de viento fuerte en vigor. Aviso de viento fuerte: Seohaedo '
                '(Baengnyeongdo·Daecheongdo, 12:30 por 01-66; levantamiento 21:00–24:00), Chungbuk (Danyang, 15:30 '
                'por 01-72; levantamiento 3 de enero 03:00–06:00), Jeonbuk (Gunsan Eocheongdo, 14:30 por 01-70), '
                'Jeonnam·Gwangju (Mokpo·Jindo·Yeonggwang Nakwol-myeon·Haenam norte·sur·Wando salvo Yeoseodo·Muan '
                'norte 13:30 por 01-69; Yeosu 15:00 por 01-71; Sinan salvo Heuksan-myeon 11:50 por 01-65; '
                'Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo; levantamiento 3 de enero madrugada), Jeju-si '
                'oeste·norte·este·media montaña y Seogwipo oeste (levantamiento 21:00–24:00), Ulleungdo·Dokdo '
                '(levantamiento 3 de enero noche) y Gyeongbuk (Yeongdeok·Pohang·montaña de Yeongyang·Bonghwa·llanura '
                'y montaña de Uljin·Gyeongju centro-norte·este·sur·oeste; levantamiento 21:00 por 01-76); el aviso '
                'de Gangwon se levantó a las 18:00 (01-76). Alerta de nevadas: Jeonbuk (Buan Wido-myeon, 11:30 por '
                '01-64). Aviso de nevadas: Chungnam (Seocheon 16:10 por 01-74; islas Boryeong 11:10 por 01-63), '
                'Jeonbuk (Gimje·Gunsan salvo Okdo-myeon 17:30 por 01-75; Gochang·Buan salvo Wido-myeon 04:40 por '
                '01-52; Gunsan Okdo-myeon salvo Eocheongdo 08:30 por 01-58; Gunsan Eocheongdo 10:10 por 01-62), '
                'Jeonnam·Gwangju (Yeonggwang Nakwol-myeon 09:30 por 01-60; Hampyeong·Yeonggwang salvo '
                'Nakwol-myeon·Muan norte·sur 06:00 por 01-55) y la montaña de Jeju (desde las 17:00 del 31 de '
                'diciembre, 12-359). Aviso preliminar de nevadas: Ulleungdo·Dokdo 21:00–24:00 esta noche (01-7, '
                '16:10). Levantados hoy: Gimje·Jangsu 07:00 (01-57); Imsil·Sunchang y Hamyang noroeste 08:30 '
                '(01-58); Gwangju oeste·este·Damyang·Jangseong·Gokseong norte 09:30 (01-60); Seohaedo 10:00 (01-61); '
                'Jeongeup 13:00 (01-68); Hwasun·Naju sureste·noroeste·Ulleungdo·Dokdo 16:00 (01-73); Taean·Seosan '
                '16:10 (01-74); viento de Gangwon 18:00 (01-76). Alerta de ola de frío: Gangwon (Cheorwon desde las '
                '21:00 de hoy por 01-61; montaña de Samcheok·Goseong·Hongcheon·Yanggu) y la montaña de Bonghwa; '
                'aviso de ola de frío: Seúl, Incheon (salvo Ongjin), Gyeonggi, partes de Gangwon, Chungnam '
                '(Cheonan·Gyeryong; Gongju·Cheongyang·Hongseong este·oeste desde las 21:00 de hoy por 01-61), '
                'Chungbuk, Gyeongbuk, Sejong norte. Aviso de sequedad: costa este de Gangwon, Gyeongbuk, Busan y '
                'Ulsan (desde las 10:00 por 01-61). Seúl: despejado, −8 °C a las {time} (sensación −12 °C), noroeste '
                '11 km/h, humedad 56 %; hoy mayormente despejado −4/−10 °C, 0 %; domingo nieve −1/−11 °C (36 %).'],
               ['La semana',
                'Domingo 3 de enero: cierran los seis que cierran el domingo — Euljiro Golden Pork Belly Alley (#1), '
                'Namdaemun Market (#10), Yangdaejang (#39), Daesong Galbi (#49), Jinju-jip (#53) y Kim Hee-seon Jeju '
                'Momguk (#102); Tongin Market abre 11:00–16:00. Lunes 4: cierran Seongsan Ilchulbong, Yukhoe '
                'Jamaejip, Deoksugung y Leeum, con la cafetería de Tongin; avisos de protesta de Seoul Metro en la '
                'estación de Seúl (línea 4) 08:00 y City Hall (línea 2) 14:00. Martes 5: cierran Gyeongbokgung, '
                'Jongmyo y Jagalchi Market. Miércoles 6: cierran Manjanggul y Jamae Guksu. Jueves 7: sin cierres.'],
               ['El aeropuerto de Jeju y los aeropuertos hoy',
                'Jeju a las 20:00 KST: chubascos, 4,1 °C (sensación −1,2 °C), nornoroeste 19 kt, visibilidad 10 km o '
                'más, techo 2.500 ft (observación AMO 20:00). Avisos aeronáuticos de la AMO en vigor en Jeju '
                '(releído {time} KST): 3 — cizalladura (dirección de despegue) y cizalladura (dirección de '
                'aterrizaje) 22:02 del 31 de diciembre – 06:00 del 3 de enero; viento fuerte 21:00 del 31 de '
                'diciembre – 02:00 del 3 de enero. Vuelos del 2 de enero (panel de Korea Airports Corporation, leído '
                '20:28 KST; sin duplicados de código compartido): 1 vuelo precancelado (Air Busan BX8686, 08:50 a '
                'Gimhae); 14 cancelados (a Gwangju: Korean Air KE1604 07:50, Jeju Air 7C302 08:20, Korean Air KE1610 '
                "09:00, T'way TW902 10:35; a Gunsan: Jin Air LJ7824 07:55, LJ7826 12:40; a Yeosu: Jin Air LJ7918 "
                "16:00; desde Gwangju: T'way TW901 09:55, Korean Air KE1603 10:30, Jeju Air 7C301 11:00, Korean Air "
                'KE1605 11:30; desde Gunsan: Jin Air LJ7825 10:40, LJ7827 15:20; desde Gimpo: Korean Air KE1161 '
                '17:50) y 19 retrasados (a Gimhae: Air Busan BX8970 19:50, Korean Air KE1562 21:05; a Cheongju: Aero '
                'K RF614 20:35, Eastar Jet ZE716 21:45; a Gimpo: Korean Air KE1326 20:40, KE1334 20:45, KE1342 '
                "20:50, Jeju Air 7C138 20:55, 7C140 21:00, T'way TW730 21:05, Parata Air WE6504 21:10, Korean Air "
                'KE1284 21:10; a Beijing: Korean Air KE2067 22:00; desde Cheongju: Jeju Air 7C227 20:25; desde '
                'Gimpo: Jeju Air 7C139 20:40, Eastar Jet ZE225 21:10, Korean Air KE1223 21:55, KE1235 22:15; desde '
                'Gwangju: Korean Air KE1629 20:55). Contando todas las filas del panel incluidas las duplicadas por '
                'código compartido: 17 cancelados (1 precancelado) y 20 retrasados. Incheon a las 20:30 (AMO): '
                'despejado, −6,4 °C, sensación −13,6 °C, noroeste 12 kt, visibilidad 10 km o más, sin techo; avisos '
                'aeronáuticos de la AMO en vigor (2): cizalladura (aterrizaje·despegue) 16:02–21:00 del 2 de enero. '
                'Su panel de salidas (airport.kr, leído 20:30 KST) lista 15 salidas retrasadas (10 vuelos) — Korean '
                "Air KE625 20:25 (antes 20:05) a Manila, T'way TW033 20:35 (antes 20:10) a Nha Trang, Korean Air "
                'KE145 20:40 (antes 20:20) a Changsha (Xiamen MF9082 y China Eastern MU8944 códigos compartidos), '
                'Air Seoul RS905 20:40 (antes 20:10) a Guam, Eastar Jet ZE561 21:10 (antes 20:50) a Nha Trang, '
                'Korean Air KE751 21:20 (antes 20:40) a Tokio Haneda (Japan Airlines JL5256, Air France AF5366 y '
                "Virgin Atlantic VS5529 códigos compartidos), T'way TW307 21:40 (antes 20:20) a Osaka Kansai, Korean "
                'Air KE403 22:00 (antes 20:00) a Sídney, Air Seoul RS095 22:25 (antes 20:55) a Da Nang y Philippine '
                'Airlines PR403 23:00 (antes 20:30) a Manila — y ninguna cancelación. Gimhae a las 20:00: despejado, '
                '−1,0 °C (sensación −6,2 °C), noroeste 7 kt, visibilidad 10 km o más, techo 5.000 ft (AMO 20:00), '
                'sin aviso; su panel (leído 20:28 KST; sin duplicados de código compartido) lista 5 vuelos '
                'precancelados — Air Busan BX8056 14:50 y BX8064 18:20 a Gimpo, BX8686 10:00 desde Jeju, BX8053 '
                '17:45 y BX8059 21:15 desde Gimpo — ninguna cancelación y 6 retrasados — salidas internacionales: '
                'Air Busan BX515 17:55 a Fukuoka, Jin Air LJ531 20:40 a Guam, LJ763 21:15 a Da Nang; llegadas '
                'nacionales: Air Busan BX8962 19:55 y BX8970 21:05 desde Jeju; llegadas internacionales: Korean Air '
                'KE1405 17:45 desde Incheon, Jin Air LJ722 18:50 desde Narita, LJ586 19:35 desde Taichung, LJ528 '
                '19:55 desde Sapporo, Korean Air KE1409 20:45 desde Incheon. Contando cada fila: 10 precancelados y '
                '11 retrasados.'],
               ['Hoy en Seúl',
                'Horario del sábado: Museo Nacional de Corea 09:30–21:00 (apertura nocturna del sábado), MMCA Seúl '
                '10:00–21:00, Seoul Sky 10:30–23:00, Coex Aquarium 10:00–20:00 (última entrada 19:00), DDP '
                '10:00–20:00, Deoksugung 09:00–21:00, Gyeongbokgung 09:00–17:00 (última entrada 16:00), visita '
                'general de Jongmyo 09:00–17:30 (última entrada 16:30). Pista de hielo de la Plaza de Seúl '
                '10:00–00:30 por ₩1.000. Seoul Light Gwanghwamun 18:00–23:00 con el mercado de Gwanghwamun '
                '17:30–22:30 hoy; Festival de Farolillos de Seúl en Cheonggyecheon 18:00–23:00. Puesta del sol '
                '17:24. El teleférico de N Seoul Tower funciona 10:00–23:00 (el observatorio está cerrado hasta el '
                '31 de marzo).'],
               ['Dónde consultar',
                'Los boletines especiales y la tabla de avisos de la KMA (weather.go.kr), el tiempo y los avisos '
                'aeronáuticos de la AMO (amo.kma.go.kr), el panel de vuelos de Jeju (airport.co.kr/jeju) y la regla '
                'de los palacios — cada fila enlaza su fuente al pie de esta página.']],
        'wx_h': 'Seúl hoy: mayormente despejado, −4/−10 °C, 0 % precipitación',
        'wx_b': '{time} está despejado, −8 °C (sensación −12 °C), viento noroeste 11 km/h, humedad 56 %. Hoy (2 de '
                'enero) está mayormente despejado — máxima −4 °C, mínima −10 °C, 0 % de precipitación. Domingo nieve '
                '−1/−11 °C (36 %); lunes nieve −1/−7 °C (46 %); martes despejado −2/−9 °C (29 %); miércoles nieve '
                '0/−9 °C (61 %); jueves despejado −6/−13 °C (0 %). Amanecer 07:46, atardecer 17:24.',
        'act': [['Tiempo en Seúl, Incheon y Gyeonggi',
                 'Tabla de avisos de la KMA a las {time} KST (último boletín 01-76, 18:00): sin alerta de viento '
                 'fuerte (Gangwon levantado 18:00, Gyeongbuk se levanta 21:00 por 01-76); aviso de viento Seohaedo '
                 '(12:30, 01-66)·Chungbuk Danyang (15:30, 01-72)·Jeonbuk Gunsan Eocheongdo (14:30, '
                 '01-70)·Jeonnam·Gwangju (Mokpo·Jindo·Yeonggwang Nakwol-myeon·Haenam norte·sur·Wando salvo '
                 'Yeoseodo·Muan norte 13:30, 01-69; Yeosu 15:00, 01-71; Sinan salvo Heuksan-myeon 11:50, 01-65)·Jeju '
                 '(levantamiento 21:00–24:00)·Ulleungdo·Dokdo (3 ene noche)·Gyeongbuk (21:00); alerta de nevadas '
                 'Jeonbuk (Buan Wido-myeon 11:30, 01-64); aviso de nevadas Chungnam (Seocheon 16:10, 01-74; islas '
                 'Boryeong 11:10)·Jeonbuk (Gimje·Gunsan salvo Okdo-myeon 17:30, 01-75; Gochang·Buan salvo '
                 'Wido-myeon; Gunsan Okdo-myeon salvo Eocheongdo; Gunsan Eocheongdo)·Jeonnam·Gwangju (Yeonggwang '
                 'Nakwol-myeon; Hampyeong·Yeonggwang salvo Nakwol-myeon·Muan norte·sur)·montaña de Jeju; aviso '
                 'preliminar de nevadas Ulleungdo·Dokdo 21:00–24:00 (01-7); levantados: Jeongeup 13:00 (01-68), '
                 'Hwasun·Naju sureste·noroeste·Ulleungdo·Dokdo 16:00 (01-73), Taean·Seosan 16:10 (01-74), viento de '
                 'Gangwon 18:00 (01-76); alerta de ola de frío Gangwon (Cheorwon desde las 21:00)·montaña de '
                 'Bonghwa; aviso de ola de frío Seúl·Incheon (salvo Ongjin)·Gyeonggi·partes de Gangwon·Chungnam '
                 '(Cheonan·Gyeryong; Gongju·Cheongyang·Hongseong desde las 21:00)·Chungbuk·Gyeongbuk·Sejong norte; '
                 'aviso de sequedad costa este de Gangwon·Gyeongbuk·Busan·Ulsan (desde las 10:00, 01-61).'],
                ['Hoy en Seúl',
                 'Sin cierre habitual: 98 abiertos, 7 con aviso, 4 sin confirmar. Gyeongbokgung 09:00–17:00 (última '
                 'entrada 16:00), Deoksugung 09:00–21:00, visita general de Jongmyo 09:00–17:30 (última entrada '
                 '16:30), Museo Nacional de Corea 09:30–21:00, MMCA Seúl 10:00–21:00, Seoul Sky 10:30–23:00, Coex '
                 'Aquarium 10:00–20:00. Teleférico de N Seoul Tower 10:00–23:00 (observatorio cerrado 1 ene–31 mar). '
                 'Pista de la Plaza de Seúl 10:00–00:30, Seoul Light Gwanghwamun 18:00–23:00, mercado de Gwanghwamun '
                 '17:30–22:30, farolillos de Cheonggyecheon 18:00–23:00.'],
                ['Aeropuerto de Jeju hoy',
                 'Jeju a las 20:00: chubascos, 4,1 °C (sensación −1,2 °C), nornoroeste 19 kt, techo 2.500 ft (AMO '
                 '20:00); avisos de la AMO 3 — cizalladura (despegue·aterrizaje) hasta las 06:00 del 3 de enero y '
                 'viento fuerte hasta las 02:00 del 3 de enero. Panel de la KAC del 2 de enero (leído 20:28 KST; sin '
                 'duplicados de código compartido): 1 vuelo precancelado (Air Busan BX8686, 08:50 a Gimhae), 14 '
                 'cancelados (a Gwangju: Korean Air KE1604 07:50, Jeju Air 7C302 08:20, Korean Air KE1610 09:00, '
                 "T'way TW902 10:35; a Gunsan: Jin Air LJ7824 07:55, LJ7826 12:40; a Yeosu: Jin Air LJ7918 16:00; "
                 "desde Gwangju: T'way TW901 09:55, Korean Air KE1603 10:30, Jeju Air 7C301 11:00, Korean Air KE1605 "
                 '11:30; desde Gunsan: Jin Air LJ7825 10:40, LJ7827 15:20; desde Gimpo: Korean Air KE1161 17:50) y '
                 '19 retrasados (a Gimhae: Air Busan BX8970 19:50, Korean Air KE1562 21:05; a Cheongju: Aero K RF614 '
                 '20:35, Eastar Jet ZE716 21:45; a Gimpo: Korean Air KE1326 20:40, KE1334 20:45, KE1342 20:50, Jeju '
                 "Air 7C138 20:55, 7C140 21:00, T'way TW730 21:05, Parata Air WE6504 21:10, Korean Air KE1284 21:10; "
                 'a Beijing: Korean Air KE2067 22:00; desde Cheongju: Jeju Air 7C227 20:25; desde Gimpo: Jeju Air '
                 '7C139 20:40, Eastar Jet ZE225 21:10, Korean Air KE1223 21:55, KE1235 22:15; desde Gwangju: Korean '
                 'Air KE1629 20:55). Contando cada fila del panel incluidas las duplicadas por código compartido: 17 '
                 'cancelados y 20 retrasados. Consulta a la aerolínea antes de salir.'],
                ['Mañana, domingo',
                 'Cierran seis lugares por su día libre dominical — Euljiro Golden Pork Belly Alley (#1), Namdaemun '
                 'Market (#10), Yangdaejang (#39), Daesong Galbi (#49), Jinju-jip (#53) y Kim Hee-seon Jeju Momguk '
                 '(#102); Tongin Market abre 11:00–16:00. Copos −1/−11 °C (36 %).']],
        'faq': [['¿Jamae Guksu está abierto hoy?',
                 'Sí. Jamae Guksu, en la ciudad de Jeju, cierra todos los miércoles, así que hoy, sábado 2 de enero, '
                 'abre 09:00–18:00, con una pausa de 14:30 a 16:10 y el último pedido a las 17:50; su próximo cierre '
                 'es el miércoles 6 de enero. La cola es más corta fuera de la hora del almuerzo.'],
                ['¿Hay algún cierre hoy?',
                 'No. Ninguno de los 109 lugares comprobados cierra hoy por su día libre habitual: 98 abiertos, 7 '
                 'abiertos con aviso y 4 puntos de calle sin confirmar (se comprueban cada semana). La comprobación '
                 'diaria de hoy confirmó 105/109 (98 abiertos, 7 abiertos con aviso). Horario del sábado: Museo '
                 'Nacional de Corea 09:30–21:00 (apertura nocturna), MMCA Seúl 10:00–21:00, visita general de '
                 'Jongmyo 09:00–17:30 (última entrada 16:30), Gyeongbokgung 09:00–17:00 (última entrada 16:00), '
                 'Deoksugung 09:00–21:00. El observatorio de N Seoul Tower está cerrado del 1 de enero al 31 de '
                 'marzo (el teleférico funciona 10:00–23:00). La lista es gratis y no pide cuenta.'],
                ['¿A qué hora son los fuegos del Festival Seongsan Ilchul?',
                 'El 34.º Festival Seongsan Ilchul (Seongsan Ilchulbong, Seogwipo, Jeju; 31 de diciembre – 1 de '
                 'enero) ha terminado. Sus fuegos de Año Nuevo se trasladaron del 1 de enero 00:00 al 31 de '
                 'diciembre 18:00 (la víspera) por el aviso del tiempo del festival del 29 de diciembre y se '
                 'celebraron esa noche; la subida al amanecer del 1 de enero 06:10 y el reparto de tteokguk de las '
                 '08:00 se cancelaron. Seongsan Ilchulbong sigue abierto 06:00–18:00 todos los días y cierra el '
                 'primer lunes de cada mes (próximo, 5 de enero).'],
                ['¿Está muy lleno el aeropuerto de Incheon hoy?',
                 'Hoy no se cita pronóstico de congestión — los paneles en vivo de salidas y llegadas están en '
                 'airport.kr. Incheon a las 20:30 KST (AMO): despejado, −6,4 °C (sensación −13,6 °C), noroeste 12 '
                 'kt, visibilidad 10 km o más; avisos aeronáuticos de la AMO en vigor (2): cizalladura '
                 '(aterrizaje·despegue) 16:02–21:00. Su panel de salidas (airport.kr, leído 20:30 KST) lista 15 '
                 "salidas retrasadas (10 vuelos) — Korean Air KE625 20:25 (antes 20:05) a Manila, T'way TW033 20:35 "
                 '(antes 20:10) a Nha Trang, Korean Air KE145 20:40 (antes 20:20) a Changsha (Xiamen MF9082 y China '
                 'Eastern MU8944 códigos compartidos), Air Seoul RS905 20:40 (antes 20:10) a Guam, Eastar Jet ZE561 '
                 '21:10 (antes 20:50) a Nha Trang, Korean Air KE751 21:20 (antes 20:40) a Tokio Haneda (Japan '
                 "Airlines JL5256, Air France AF5366 y Virgin Atlantic VS5529 códigos compartidos), T'way TW307 "
                 '21:40 (antes 20:20) a Osaka Kansai, Korean Air KE403 22:00 (antes 20:00) a Sídney, Air Seoul RS095 '
                 '22:25 (antes 20:55) a Da Nang y Philippine Airlines PR403 23:00 (antes 20:30) a Manila — y ninguna '
                 'cancelación. Gimhae a las 20:00: despejado, −1,0 °C, noroeste 7 kt, sin aviso; su panel (20:28 '
                 'KST) lista 5 precancelados·6 retrasados y ninguna cancelación.'],
                ['¿Hay aviso meteorológico hoy?',
                 'No — solo avisos, sin alertas. La tabla de la KMA a las {time} KST (último boletín 01-76, 18:00) '
                 'no tiene alerta de viento fuerte; el aviso de Gangwon se levantó a las 18:00 y el de Gyeongbuk se '
                 'levanta a las 21:00 (01-76). Una alerta de nevadas cubre Jeonbuk (Buan Wido-myeon, 11:30, 01-64) y '
                 'un aviso de nevadas cubre Chungnam (Seocheon 16:10, 01-74; islas Boryeong 11:10, 01-63), Jeonbuk '
                 '(Gimje·Gunsan salvo Okdo-myeon 17:30, 01-75; Gochang·Buan salvo Wido-myeon; Gunsan Okdo-myeon '
                 'salvo Eocheongdo; Gunsan Eocheongdo), Jeonnam·Gwangju (Yeonggwang Nakwol-myeon; '
                 'Hampyeong·Yeonggwang salvo Nakwol-myeon; Muan norte·sur) y la montaña de Jeju. Un aviso de viento '
                 'fuerte cubre Seohaedo (12:30, 01-66), Chungbuk Danyang (15:30, 01-72), Jeonbuk Gunsan Eocheongdo '
                 '(14:30, 01-70), Jeonnam·Gwangju (Mokpo·Jindo·Yeonggwang Nakwol-myeon·Haenam norte·sur·Wando salvo '
                 'Yeoseodo·Muan norte 13:30, 01-69; Yeosu 15:00, 01-71; Sinan salvo Heuksan-myeon 11:50, 01-65), '
                 'Jeju-si oeste·norte·este·media montaña y Seogwipo oeste, Ulleungdo·Dokdo y Gyeongbuk '
                 '(levantamiento 21:00). Una alerta de ola de frío cubre Gangwon (Cheorwon desde las 21:00 de hoy, '
                 'montaña de Samcheok·Goseong·Hongcheon·Yanggu) y la montaña de Bonghwa; un aviso de ola de frío '
                 'cubre Seúl, Incheon (salvo Ongjin), Gyeonggi, partes de Gangwon, Chungnam (Cheonan·Gyeryong; '
                 'Gongju·Cheongyang·Hongseong desde las 21:00), Chungbuk, Gyeongbuk y Sejong norte; un aviso de '
                 'sequedad cubre Busan·Ulsan (desde las 10:00, 01-61), la costa este de Gangwon y Gyeongbuk. Un '
                 'aviso preliminar de nevadas cubre Ulleungdo·Dokdo para las 21:00–24:00 de esta noche (01-7, '
                 '16:10). Levantados hoy: Gimje·Jangsu 07:00, Imsil·Sunchang·Hamyang noroeste 08:30, Gwangju '
                 'ciudad·Damyang·Jangseong·Gokseong norte 09:30, Seohaedo 10:00, Jeongeup 13:00, Hwasun·Naju '
                 'sureste·noroeste·Ulleungdo·Dokdo 16:00, Taean·Seosan 16:10, viento de Gangwon 18:00.'],
                ['¿Los vuelos del aeropuerto de Jeju vuelven a la normalidad hoy?',
                 'No — hay 13 vuelos cancelados y 19 retrasados. El panel de Korea Airports Corporation del 2 de '
                 'enero (leído 20:28 KST; sin duplicados de código compartido) lista 1 vuelo precancelado — Air '
                 'Busan BX8686, 08:50 a Gimhae — 14 cancelados (a Gwangju: Korean Air KE1604 07:50, Jeju Air 7C302 '
                 "08:20, Korean Air KE1610 09:00, T'way TW902 10:35; a Gunsan: Jin Air LJ7824 07:55, LJ7826 12:40; a "
                 "Yeosu: Jin Air LJ7918 16:00; desde Gwangju: T'way TW901 09:55, Korean Air KE1603 10:30, Jeju Air "
                 '7C301 11:00, Korean Air KE1605 11:30; desde Gunsan: Jin Air LJ7825 10:40, LJ7827 15:20; desde '
                 'Gimpo: Korean Air KE1161 17:50) y 19 retrasados (a Gimhae: Air Busan BX8970 19:50, Korean Air '
                 'KE1562 21:05; a Cheongju: Aero K RF614 20:35, Eastar Jet ZE716 21:45; a Gimpo: Korean Air KE1326 '
                 "20:40, KE1334 20:45, KE1342 20:50, Jeju Air 7C138 20:55, 7C140 21:00, T'way TW730 21:05, Parata "
                 'Air WE6504 21:10, Korean Air KE1284 21:10; a Beijing: Korean Air KE2067 22:00; desde Cheongju: '
                 'Jeju Air 7C227 20:25; desde Gimpo: Jeju Air 7C139 20:40, Eastar Jet ZE225 21:10, Korean Air KE1223 '
                 '21:55, KE1235 22:15; desde Gwangju: Korean Air KE1629 20:55). Contando cada fila del panel '
                 'incluidas las duplicadas por código compartido: 17 cancelados y 20 retrasados. Los avisos '
                 'aeronáuticos de la AMO para Jeju (3) rigen hasta las 06:00 del 3 de enero para cizalladura '
                 '(despegue·aterrizaje) y hasta las 02:00 del 3 de enero para viento fuerte — y la observación de '
                 'las 20:00 es chubascos, 4,1 °C, nornoroeste 19 kt. Consulta a la aerolínea antes de salir.']],
        'city': [['What to wear',
                  'Unos −4 °C de máxima y −10 °C de noche, mayormente despejado con viento noroeste: abrigo de '
                  'invierno, guantes, bufanda y calzado con agarre para el hielo. El domingo trae nieve a −1/−11 °C '
                  '(36 %), así que guarda los guantes.']],
        'src': [['Apple Weather',
                 ['{src_short_es}, {time}',
                  'Apple Weather',
                  'https://developer.apple.com/weatherkit/data-source-attribution/',
                  'previsión de Seúl para hoy, 2 de enero: mayormente despejado, máxima −4 °C y mínima −10 °C, 0 % '
                  'de probabilidad de precipitación; despejado a las {time}, −8 °C (sensación −12 °C), viento '
                  'noroeste 11 km/h, humedad 56 %; domingo nieve −1/−11 °C (36 %)']]]}}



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
    # 2027-01-02: the Bosingak bell is over; the KDCA quarantine notice stays.
    PAGES[_lang]['bell_h'], PAGES[_lang]['bell_b'], PAGES[_lang]['kdca_h'], PAGES[_lang]['kdca_b'] = ('', '', _n[2], _n[3])

# Seoul's own 2026 Bosingak bell traffic plan page, re-read 2026-12-27 12:50 KST
# (seoul.go.kr/story/bell/pc.html): the source row behind the bell block above.
BELL_SRC = {}  # 2027-01-02: the Bosingak bell (31 Dec-1 Jan) is over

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
METRO_NOTICES = {'en': ['Capital area and Korea: no strong-wind warning · heavy-snow warning Jeonbuk (Buan Wido-myeon) · heavy-snow '
        'advisory Chungnam·Jeonbuk·Jeonnam·Jeju highlands · preliminary heavy snow Ulleungdo·Dokdo 21:00–24:00 · '
        'strong-wind advisory Seohaedo·Danyang·Jeonnam coast·Jeju·Ulleungdo·Gyeongbuk · cold-wave warning Gangwon '
        '(Cheorwon)·Bonghwa mountain from 21:00 · dry advisory Busan·Ulsan · cold-wave advisory '
        'Seoul·Incheon·Gyeonggi',
        [['KMA special reports 01-66 (12:30) to 01-76 (18:00) and the warning table',
          'KMA special report 01-76 (issued 18:00 on 2 January) lifted the strong-wind advisory for Gangwon at 18:00 '
          'and for Gyeongbuk at 21:00. 01-75 (17:30) issued a heavy-snow advisory for Jeonbuk (Gimje, Gunsan except '
          'Okdo-myeon); 01-74 (16:10) issued Chungnam (Seocheon) and lifted Chungnam (Taean, Seosan); 01-73 (16:00) '
          'lifted Jeonnam·Gwangju (Hwasun, Naju south-east·north-west) and Ulleungdo·Dokdo; 01-72 (15:30) issued '
          'Chungbuk (Danyang); 01-71 (15:00) Jeonnam·Gwangju (Yeosu); 01-70 (14:30) Jeonbuk (Gunsan Eocheongdo); '
          '01-69 (13:30) Jeonnam·Gwangju (Mokpo, Jindo, Yeonggwang Nakwol-myeon, Haenam north·south, Wando except '
          'Yeoseodo, Muan north); 01-68 (13:00) lifted Jeonbuk (Jeongeup); 01-67 (12:40) issued Chungnam (Seosan, '
          'lifted 16:10 by 01-74); 01-66 (12:30) issued Seohaedo (Baengnyeongdo·Daecheongdo); preliminary report '
          '01-7 (pwn:202701021610:7, 16:10) issued a heavy-snow preliminary advisory for Ulleungdo·Dokdo, '
          '21:00–24:00 on 2 January. The {time} KST warning table: no strong-wind warning; strong-wind advisory '
          'Seohaedo (lift 21:00–24:00), Chungbuk (Danyang, lift 3 Jan 03:00–06:00), Jeonbuk (Gunsan Eocheongdo), '
          'Jeonnam·Gwangju (Mokpo·Jindo·Yeonggwang Nakwol-myeon·Haenam north·south·Wando except Yeoseodo·Muan north, '
          'Yeosu, Sinan except Heuksan-myeon, Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo), Jeju City '
          'west·north·east·mid-mountain and Seogwipo west (lift 21:00–24:00), Ulleungdo·Dokdo (lift 3 Jan night), '
          'Gyeongbuk (lift 21:00); heavy-snow warning Jeonbuk (Buan Wido-myeon); heavy-snow advisory Chungnam '
          '(Seocheon·Boryeong islands), Jeonbuk (Gimje·Gunsan except Okdo-myeon, Gochang, Buan except Wido-myeon, '
          'Gunsan Okdo-myeon except Eocheongdo, Gunsan Eocheongdo), Jeonnam·Gwangju (Yeonggwang Nakwol-myeon, '
          'Hampyeong, Yeonggwang except Nakwol-myeon, Muan north·south), Jeju highlands; preliminary heavy snow '
          'Ulleungdo·Dokdo 21:00–24:00; cold-wave warning Gangwon (Cheorwon from 21:00, '
          'Samcheok·Goseong·Hongcheon·Yanggu mountains, Bonghwa mountain); cold-wave advisory Seoul·Incheon (except '
          'Ongjin)·Gyeonggi·parts of Gangwon·Chungnam (Cheonan·Gyeryong; Gongju·Cheongyang·Hongseong east·west from '
          '21:00)·Chungbuk·Gyeongbuk·Sejong north; dry advisory Busan·Ulsan, Gangwon east coast, Gyeongbuk.'],
         ['Seoul today',
          'Seoul: clear, −8 °C at {time} (feels −12 °C), north-west wind 11 km/h, humidity 56%; today mostly clear, '
          'high −4 °C and low −10 °C, 0% precipitation; Sunday snow −1/−11 °C (36%).']]],
 'ja': ['首都圏・全国：強風警報なし · 大雪警報 全北（扶安蝟島面）· 大雪注意報 忠南·全北·全南光州·済州山間 · 大雪予備特報 鬱陵島·独島 21:00–24:00 · 強風注意報 '
        '西海5島·丹陽·全南海岸·済州·鬱陵島·慶北 · 寒波警報 江原（鉄原）·奉化山間 21:00から · 乾燥注意報 釜山·蔚山 · 寒波注意報 ソウル·仁川·京畿',
        [['気象庁特報 第01-66号（12:30）〜第01-76号（18:00）と特報現況',
          '気象庁特報第01-76号（1月2日18:00発表）は江原の強風注意報を18:00に、慶北を21:00に解除しました。第01-75号（17:30）は全北（金堤、群山(玉島面を除く)）に大雪注意報、第01-74号（16:10）は忠南（舒川）に大雪注意報を発表し忠南（泰安·瑞山）を解除、第01-73号（16:00）は全南光州（和順·羅州東南部·西北部）と鬱陵島·独島を解除、第01-72号（15:30）は忠北（丹陽）に強風注意報、第01-71号（15:00）全南光州（麗水）、第01-70号（14:30）全北（群山於青島）、第01-69号（13:30）全南光州（木浦·珍島·霊光落月面·海南北部·南部·莞島(麗瑞島を除く)·務安北部）に強風注意報を発表しました。第01-68号（13:00）は全北（井邑）を解除、第01-67号（12:40）は忠南（瑞山、16:10に第01-74号で解除）、第01-66号（12:30）は西海5島（白翎島·大青島）に強風注意報を発表。予備特報第01-7号（16:10）は鬱陵島·独島に大雪予備特報（2日21:00–24:00）を発表しました。{time} '
          'KSTの特報現況：強風警報なし。強風注意報は西海5島·丹陽·群山於青島·全南光州（木浦·珍島·霊光落月面·海南北部·南部·莞島(麗瑞島を除く)·務安北部、麗水、新安(黒山面を除く)、巨文島·草島·莞島麗瑞島·黒山島·紅島）·済州（21:00–24:00解除）·鬱陵島·独島（3日夜解除）·慶北（21:00解除）。大雪警報は全北（扶安蝟島面）。大雪注意報は忠南（舒川·保寧島嶼）·全北（金堤·群山(玉島面を除く)、高敞·扶安(蝟島面を除く)、群山玉島面(於青島を除く)、群山於青島）·全南光州（霊光落月面、咸平·霊光(落月面を除く)、務安北部·南部）·済州山間。大雪予備特報 '
          '鬱陵島·独島 21:00–24:00。寒波警報 江原（鉄原 21:00から、三陟·高城·洪川·楊口山間）·奉化山間、寒波注意報 ソウル·仁川（甕津を除く）·京畿·江原の一部·忠南（天安·鶏龍、公州·青陽·洪城 '
          '21:00から）·忠北·慶北·世宗北部、乾燥注意報 釜山·蔚山（10:00から 第01-61号）·江原東海岸·慶北。'],
         ['本日のソウル', 'ソウル：晴れ、{time}時点−8℃（体感−12℃）、北西の風11km/h、湿度56%。本日は晴れ、最高−4℃·最低−10℃、降水0%。日曜は雪 −1/−11℃（36%）。']]],
 'tw': ['首都圈與全國：無強風警報 · 大雪警報 全北（扶安蝟島面）· 大雪注意報 忠南·全北·全南光州·濟州山區 · 大雪預備特報 鬱陵島·獨島 21:00–24:00 · 強風注意報 '
        '西海5島·丹陽·全南海岸·濟州·鬱陵島·慶北 · 寒流警報 江原（鐵原）·奉化山區 21:00 起 · 乾燥注意報 釜山·蔚山 · 寒流注意報 首爾·仁川·京畿',
        [['氣象廳特報 第 01-66 號（12:30）至第 01-76 號（18:00）與特報現況',
          '氣象廳特報第 01-76 號（1 月 2 日 18:00 發布）於 18:00 解除江原強風注意報、21:00 解除慶北。第 01-75 號（17:30）對全北（金堤、群山(除玉島面)）發布大雪注意報，第 '
          '01-74 號（16:10）對忠南（舒川）發布大雪注意報並解除忠南（泰安·瑞山），第 01-73 號（16:00）解除全南光州（和順·羅州東南部·西北部）與鬱陵島·獨島，第 01-72 '
          '號（15:30）忠北（丹陽）強風注意報，第 01-71 號（15:00）全南光州（麗水），第 01-70 號（14:30）全北（群山於青島），第 01-69 '
          '號（13:30）全南光州（木浦·珍島·靈光落月面·海南北部·南部·莞島(除麗瑞島)·務安北部），第 01-68 號（13:00）解除全北（井邑），第 01-67 號（12:40）忠南（瑞山，16:10 '
          '第01-74號解除），第 01-66 號（12:30）西海5島（白翎島·大青島）。預備特報第 01-7 號（16:10）對鬱陵島·獨島發布大雪預備特報（2 日 21:00–24:00）。{time} KST '
          '特報現況：無強風警報。強風注意報 '
          '西海5島·丹陽·群山於青島·全南光州（木浦·珍島·靈光落月面·海南北部·南部·莞島(除麗瑞島)·務安北部、麗水、新安(除黑山面)、巨文島·草島·莞島麗瑞島·黑山島·紅島）·濟州（21:00–24:00 '
          '解除）·鬱陵島·獨島（3 日夜間解除）·慶北（21:00 解除）。大雪警報 全北（扶安蝟島面）。大雪注意報 '
          '忠南（舒川·保寧島嶼）·全北（金堤·群山(除玉島面)、高敞·扶安(除蝟島面)、群山玉島面(除於青島)、群山於青島）·全南光州（靈光落月面、咸平·靈光(除落月面)、務安北部·南部）·濟州山區。大雪預備特報 '
          '鬱陵島·獨島 21:00–24:00。寒流警報 江原（鐵原 21:00 起、三陟·高城·洪川·楊口山區）·奉化山區，寒流注意報 首爾·仁川（除甕津）·京畿·江原部分·忠南（天安·鷄龍、公州·青陽·洪城 '
          '21:00 起）·忠北·慶北·世宗北部，乾燥注意報 釜山·蔚山（10:00 起 第01-61號）·江原東海岸·慶北。'],
         ['今日首爾',
          '首爾：晴，{time} 時 −8°C（體感 −12°C），西北風 11km/h，濕度 56%。今日大致晴朗，最高 −4°C·最低 −10°C，降水 0%。週日雪 −1/−11°C（36%）。']]],
 'cn': ['首都圈与全国：无强风警报 · 大雪警报 全北（扶安猬岛面）· 大雪注意报 忠南·全北·全南光州·济州山区 · 大雪预备特报 郁陵岛·独岛 21:00–24:00 · 强风注意报 '
        '西海5岛·丹阳·全南海岸·济州·郁陵岛·庆北 · 寒流警报 江原（铁原）·奉化山区 21:00 起 · 干燥注意报 釜山·蔚山 · 寒流注意报 首尔·仁川·京畿',
        [['气象厅特报 第 01-66 号（12:30）至第 01-76 号（18:00）与特报现况',
          '气象厅特报第 01-76 号（1 月 2 日 18:00 发布）于 18:00 解除江原强风注意报、21:00 解除庆北。第 01-75 号（17:30）对全北（金堤、群山(除玉岛面)）发布大雪注意报，第 '
          '01-74 号（16:10）对忠南（舒川）发布大雪注意报并解除忠南（泰安·瑞山），第 01-73 号（16:00）解除全南光州（和顺·罗州东南部·西北部）与郁陵岛·独岛，第 01-72 '
          '号（15:30）忠北（丹阳）强风注意报，第 01-71 号（15:00）全南光州（丽水），第 01-70 号（14:30）全北（群山于青岛），第 01-69 '
          '号（13:30）全南光州（木浦·珍岛·灵光落月面·海南北部·南部·莞岛(除丽瑞岛)·务安北部），第 01-68 号（13:00）解除全北（井邑），第 01-67 号（12:40）忠南（瑞山，16:10 '
          '第01-74号解除），第 01-66 号（12:30）西海5岛（白翎岛·大青岛）。预备特报第 01-7 号（16:10）对郁陵岛·独岛发布大雪预备特报（2 日 21:00–24:00）。{time} KST '
          '特报现况：无强风警报。强风注意报 '
          '西海5岛·丹阳·群山于青岛·全南光州（木浦·珍岛·灵光落月面·海南北部·南部·莞岛(除丽瑞岛)·务安北部、丽水、新安(除黑山面)、巨文岛·草岛·莞岛丽瑞岛·黑山岛·红岛）·济州（21:00–24:00 '
          '解除）·郁陵岛·独岛（3 日夜间解除）·庆北（21:00 解除）。大雪警报 全北（扶安猬岛面）。大雪注意报 '
          '忠南（舒川·保宁岛屿）·全北（金堤·群山(除玉岛面)、高敞·扶安(除猬岛面)、群山玉岛面(除于青岛)、群山于青岛）·全南光州（灵光落月面、咸平·灵光(除落月面)、务安北部·南部）·济州山区。大雪预备特报 '
          '郁陵岛·独岛 21:00–24:00。寒流警报 江原（铁原 21:00 起、三陟·高城·洪川·杨口山区）·奉化山区，寒流注意报 首尔·仁川（除瓮津）·京畿·江原部分·忠南（天安·鸡龙、公州·青阳·洪城 '
          '21:00 起）·忠北·庆北·世宗北部，干燥注意报 釜山·蔚山（10:00 起 第01-61号）·江原东海岸·庆北。'],
         ['今日首尔',
          '首尔：晴，{time} 时 −8°C（体感 −12°C），西北风 11km/h，湿度 56%。今日大致晴朗，最高 −4°C·最低 −10°C，降水 0%。周日雪 −1/−11°C（36%）。']]],
 'es': ['Área capital y Corea: sin alerta de viento fuerte · alerta de nevadas Jeonbuk (Buan Wido-myeon) · aviso de '
        'nevadas Chungnam·Jeonbuk·Jeonnam·montaña de Jeju · aviso preliminar de nieve Ulleungdo·Dokdo 21:00–24:00 · '
        'aviso de viento Seohaedo·Danyang·costa de Jeonnam·Jeju·Ulleungdo·Gyeongbuk · alerta de ola de frío Gangwon '
        '(Cheorwon)·montaña de Bonghwa desde las 21:00 · aviso de sequedad Busan·Ulsan · aviso de ola de frío '
        'Seúl·Incheon·Gyeonggi',
        [['Boletines especiales 01-66 (12:30) a 01-76 (18:00) y tabla de avisos de la KMA',
          'El boletín especial 01-76 de la KMA (emitido 18:00 del 2 de enero) levantó el aviso de viento fuerte de '
          'Gangwon a las 18:00 y de Gyeongbuk a las 21:00. 01-75 (17:30) emitió aviso de nevadas para Jeonbuk '
          '(Gimje, Gunsan salvo Okdo-myeon); 01-74 (16:10) emitió Chungnam (Seocheon) y levantó Chungnam (Taean, '
          'Seosan); 01-73 (16:00) levantó Jeonnam·Gwangju (Hwasun, Naju sureste·noroeste) y Ulleungdo·Dokdo; 01-72 '
          '(15:30) Chungbuk (Danyang); 01-71 (15:00) Jeonnam·Gwangju (Yeosu); 01-70 (14:30) Jeonbuk (Gunsan '
          'Eocheongdo); 01-69 (13:30) Jeonnam·Gwangju (Mokpo, Jindo, Yeonggwang Nakwol-myeon, Haenam norte·sur, '
          'Wando salvo Yeoseodo, Muan norte); 01-68 (13:00) levantó Jeonbuk (Jeongeup); 01-67 (12:40) Chungnam '
          '(Seosan, levantado 16:10 por 01-74); 01-66 (12:30) Seohaedo (Baengnyeongdo·Daecheongdo); el boletín '
          'preliminar 01-7 (16:10) emitió aviso preliminar de nevadas para Ulleungdo·Dokdo, 21:00–24:00 del 2 de '
          'enero. Tabla a las {time} KST: sin alerta de viento fuerte; aviso de viento Seohaedo (levantamiento '
          '21:00–24:00), Chungbuk (Danyang, levantamiento 3 ene 03:00–06:00), Jeonbuk (Gunsan Eocheongdo), '
          'Jeonnam·Gwangju (Mokpo·Jindo·Yeonggwang Nakwol-myeon·Haenam norte·sur·Wando salvo Yeoseodo·Muan norte, '
          'Yeosu, Sinan salvo Heuksan-myeon, Geomundo·Chodo·Wando Yeoseodo·Heuksando·Hongdo), Jeju-si '
          'oeste·norte·este·media montaña y Seogwipo oeste (21:00–24:00), Ulleungdo·Dokdo (3 ene noche), Gyeongbuk '
          '(21:00); alerta de nevadas Jeonbuk (Buan Wido-myeon); aviso de nevadas Chungnam (Seocheon·islas '
          'Boryeong), Jeonbuk (Gimje·Gunsan salvo Okdo-myeon, Gochang, Buan salvo Wido-myeon, Gunsan Okdo-myeon '
          'salvo Eocheongdo, Gunsan Eocheongdo), Jeonnam·Gwangju (Yeonggwang Nakwol-myeon, Hampyeong, Yeonggwang '
          'salvo Nakwol-myeon, Muan norte·sur), montaña de Jeju; aviso preliminar de nieve Ulleungdo·Dokdo '
          '21:00–24:00; alerta de ola de frío Gangwon (Cheorwon desde las 21:00, montaña de '
          'Samcheok·Goseong·Hongcheon·Yanggu, montaña de Bonghwa); aviso de ola de frío Seúl·Incheon (salvo '
          'Ongjin)·Gyeonggi·partes de Gangwon·Chungnam (Cheonan·Gyeryong; Gongju·Cheongyang·Hongseong este·oeste '
          'desde las 21:00)·Chungbuk·Gyeongbuk·Sejong norte; aviso de sequedad Busan·Ulsan, costa este de Gangwon, '
          'Gyeongbuk.'],
         ['Seúl hoy',
          'Seúl: despejado, −8 °C a las {time} (sensación −12 °C), viento noroeste 11 km/h, humedad 56 %; hoy '
          'mayormente despejado, máxima −4 °C y mínima −10 °C, 0 % de precipitación; domingo nieve −1/−11 °C (36 '
          '%).']]]}



for _lang, _pair in METRO_NOTICES.items():
    PAGES[_lang]['metro_h'], PAGES[_lang]['metro_rows'] = _pair

METRO_SRC = {'en': [['KMA special reports — capital area',
         ['{src_short}, {time} KST',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/wnuri-fct2021/weather/warning.do',
          'KMA warning table and special reports (weather.go.kr), re-read {time} KST: latest report 01-76 (issued 2 '
          'January 18:00) — strong-wind advisory lifted for Gangwon at 18:00 and for Gyeongbuk at 21:00; 01-75 '
          '(17:30) heavy-snow advisory Jeonbuk (Gimje, Gunsan except Okdo-myeon); 01-74 (16:10) heavy-snow advisory '
          'Chungnam (Seocheon), lifted Taean·Seosan; 01-73 (16:00) lifted Jeonnam·Gwangju (Hwasun, Naju '
          'south-east·north-west) and Ulleungdo·Dokdo; 01-72 (15:30) strong-wind advisory Chungbuk (Danyang); 01-71 '
          '(15:00) Jeonnam·Gwangju (Yeosu); 01-70 (14:30) Jeonbuk (Gunsan Eocheongdo); 01-69 (13:30) Jeonnam·Gwangju '
          '(Mokpo, Jindo, Yeonggwang Nakwol-myeon, Haenam north·south, Wando except Yeoseodo, Muan north); 01-68 '
          '(13:00) lifted Jeonbuk (Jeongeup); 01-67 (12:40) Chungnam (Seosan); 01-66 (12:30) Seohaedo; preliminary '
          '01-7 (16:10) heavy snow Ulleungdo·Dokdo 21:00–24:00. Table at {time} KST: no strong-wind warning; '
          'strong-wind advisory Seohaedo·Danyang·Gunsan Eocheongdo·Jeonnam·Gwangju·Jeju·Ulleungdo·Dokdo·Gyeongbuk '
          '(Gyeongbuk lift 21:00); heavy-snow warning Jeonbuk (Buan Wido-myeon); heavy-snow advisory Chungnam '
          '(Seocheon·Boryeong islands)·Jeonbuk (Gimje·Gunsan except Okdo-myeon, Gochang, Buan except Wido-myeon, '
          'Gunsan Okdo-myeon except Eocheongdo, Gunsan Eocheongdo)·Jeonnam·Gwangju (Yeonggwang Nakwol-myeon, '
          'Hampyeong, Yeonggwang except Nakwol-myeon, Muan north·south)·Jeju highlands; preliminary heavy snow '
          'Ulleungdo·Dokdo 21:00–24:00; cold-wave warning Gangwon (Cheorwon from 21:00, '
          'Samcheok·Goseong·Hongcheon·Yanggu mountains)·Bonghwa mountain; cold-wave advisory Seoul·Incheon (except '
          'Ongjin)·Gyeonggi·parts of Gangwon·Chungnam (Cheonan·Gyeryong; Gongju·Cheongyang·Hongseong from '
          '21:00)·Chungbuk·Gyeongbuk·Sejong north (12-355); dry advisory Busan·Ulsan (from 10:00, 01-61)·Gangwon '
          'east coast·Gyeongbuk.']]],
 'ja': [['気象庁特報 — 首都圏',
         ['{src_short}, {time} KST',
          '気象庁 (weather.go.kr)',
          'https://www.weather.go.kr/w/wnuri-fct2021/weather/warning.do',
          '気象庁特報現況·通報文（weather.go.kr）を{time} KSTに再確認：最新は第01-76号（1月2日18:00発表）— '
          '江原の強風注意報は18:00、慶北は21:00に解除。第01-75号（17:30）全北（金堤·群山(玉島面を除く)）大雪注意報、第01-74号（16:10）忠南（舒川）大雪注意報発表·泰安·瑞山解除、第01-73号（16:00）全南光州（和順·羅州東南部·西北部）·鬱陵島·独島解除、第01-72号（15:30）忠北（丹陽）強風注意報、第01-71号（15:00）全南光州（麗水）、第01-70号（14:30）全北（群山於青島）、第01-69号（13:30）全南光州（木浦·珍島·霊光落月面·海南北部·南部·莞島(麗瑞島を除く)·務安北部）、第01-68号（13:00）全北（井邑）解除、第01-67号（12:40）忠南（瑞山）、第01-66号（12:30）西海5島、予備第01-7号（16:10）大雪予備特報 '
          '鬱陵島·独島 21:00–24:00。{time} KSTの特報現況：強風警報なし。強風注意報 西海5島·丹陽·群山於青島·全南光州·済州·鬱陵島·独島·慶北（慶北は21:00解除）。大雪警報 '
          '全北（扶安蝟島面）。大雪注意報 '
          '忠南（舒川·保寧島嶼）·全北（金堤·群山(玉島面を除く)、高敞·扶安(蝟島面を除く)、群山玉島面(於青島を除く)、群山於青島）·全南光州（霊光落月面、咸平、霊光(落月面を除く)、務安北部·南部）·済州山間。大雪予備特報 '
          '鬱陵島·独島 21:00–24:00。寒波警報 江原（鉄原 21:00から、三陟·高城·洪川·楊口山間）·奉化山間、寒波注意報 ソウル·仁川（甕津を除く）·京畿·江原の一部·忠南（天安·鶏龍、公州·青陽·洪城 '
          '21:00から）·忠北·慶北·世宗北部（第12-355号）、乾燥注意報 釜山·蔚山（10:00から 第01-61号）·江原東海岸·慶北。']]],
 'tw': [['氣象廳特報 — 首都圈',
         ['{src_short}, {time} KST',
          '氣象廳 (weather.go.kr)',
          'https://www.weather.go.kr/w/wnuri-fct2021/weather/warning.do',
          '氣象廳特報現況·通報文（weather.go.kr）於 {time} KST 再確認：最新為第 01-76 號（1 月 2 日 18:00 發布）— 江原強風注意報 18:00、慶北 21:00 解除。第 '
          '01-75 號（17:30）全北（金堤·群山(除玉島面)）大雪注意報，第 01-74 號（16:10）忠南（舒川）大雪注意報發布·泰安·瑞山解除，第 01-73 '
          '號（16:00）全南光州（和順·羅州東南部·西北部）·鬱陵島·獨島解除，第 01-72 號（15:30）忠北（丹陽）強風注意報，第 01-71 號（15:00）全南光州（麗水），第 01-70 '
          '號（14:30）全北（群山於青島），第 01-69 號（13:30）全南光州（木浦·珍島·靈光落月面·海南北部·南部·莞島(除麗瑞島)·務安北部），第 01-68 號（13:00）全北（井邑）解除，第 '
          '01-67 號（12:40）忠南（瑞山），第 01-66 號（12:30）西海5島，預備第 01-7 號（16:10）大雪預備特報 鬱陵島·獨島 21:00–24:00。{time} KST '
          '特報現況：無強風警報。強風注意報 西海5島·丹陽·群山於青島·全南光州·濟州·鬱陵島·獨島·慶北（慶北 21:00 解除）。大雪警報 全北（扶安蝟島面）。大雪注意報 '
          '忠南（舒川·保寧島嶼）·全北（金堤·群山(除玉島面)、高敞·扶安(除蝟島面)、群山玉島面(除於青島)、群山於青島）·全南光州（靈光落月面、咸平、靈光(除落月面)、務安北部·南部）·濟州山區。大雪預備特報 '
          '鬱陵島·獨島 21:00–24:00。寒流警報 江原（鐵原 21:00 起、三陟·高城·洪川·楊口山區）·奉化山區，寒流注意報 首爾·仁川（除甕津）·京畿·江原部分·忠南（天安·鷄龍、公州·青陽·洪城 '
          '21:00 起）·忠北·慶北·世宗北部（第12-355號），乾燥注意報 釜山·蔚山（10:00 起 第01-61號）·江原東海岸·慶北。']]],
 'cn': [['气象厅特报 — 首都圈',
         ['{src_short}, {time} KST',
          '气象厅 (weather.go.kr)',
          'https://www.weather.go.kr/w/wnuri-fct2021/weather/warning.do',
          '气象厅特报现况·通报文（weather.go.kr）于 {time} KST 再确认：最新为第 01-76 号（1 月 2 日 18:00 发布）— 江原强风注意报 18:00、庆北 21:00 解除。第 '
          '01-75 号（17:30）全北（金堤·群山(除玉岛面)）大雪注意报，第 01-74 号（16:10）忠南（舒川）大雪注意报发布·泰安·瑞山解除，第 01-73 '
          '号（16:00）全南光州（和顺·罗州东南部·西北部）·郁陵岛·独岛解除，第 01-72 号（15:30）忠北（丹阳）强风注意报，第 01-71 号（15:00）全南光州（丽水），第 01-70 '
          '号（14:30）全北（群山于青岛），第 01-69 号（13:30）全南光州（木浦·珍岛·灵光落月面·海南北部·南部·莞岛(除丽瑞岛)·务安北部），第 01-68 号（13:00）全北（井邑）解除，第 '
          '01-67 号（12:40）忠南（瑞山），第 01-66 号（12:30）西海5岛，预备第 01-7 号（16:10）大雪预备特报 郁陵岛·独岛 21:00–24:00。{time} KST '
          '特报现况：无强风警报。强风注意报 西海5岛·丹阳·群山于青岛·全南光州·济州·郁陵岛·独岛·庆北（庆北 21:00 解除）。大雪警报 全北（扶安猬岛面）。大雪注意报 '
          '忠南（舒川·保宁岛屿）·全北（金堤·群山(除玉岛面)、高敞·扶安(除猬岛面)、群山玉岛面(除于青岛)、群山于青岛）·全南光州（灵光落月面、咸平、灵光(除落月面)、务安北部·南部）·济州山区。大雪预备特报 '
          '郁陵岛·独岛 21:00–24:00。寒流警报 江原（铁原 21:00 起、三陟·高城·洪川·杨口山区）·奉化山区，寒流注意报 首尔·仁川（除瓮津）·京畿·江原部分·忠南（天安·鸡龙、公州·青阳·洪城 '
          '21:00 起）·忠北·庆北·世宗北部（第12-355号），干燥注意报 釜山·蔚山（10:00 起 第01-61号）·江原东海岸·庆北。']]],
 'es': [['Boletines KMA — área capital',
         ['{src_short}, {time} KST',
          'KMA (weather.go.kr)',
          'https://www.weather.go.kr/w/wnuri-fct2021/weather/warning.do',
          'Tabla de avisos y boletines especiales de la KMA (weather.go.kr), releídos {time} KST: último boletín '
          '01-76 (emitido 2 de enero 18:00) — aviso de viento fuerte levantado para Gangwon a las 18:00 y para '
          'Gyeongbuk a las 21:00; 01-75 (17:30) aviso de nevadas Jeonbuk (Gimje, Gunsan salvo Okdo-myeon); 01-74 '
          '(16:10) aviso de nevadas Chungnam (Seocheon), levantó Taean·Seosan; 01-73 (16:00) levantó Jeonnam·Gwangju '
          '(Hwasun, Naju sureste·noroeste) y Ulleungdo·Dokdo; 01-72 (15:30) aviso de viento Chungbuk (Danyang); '
          '01-71 (15:00) Jeonnam·Gwangju (Yeosu); 01-70 (14:30) Jeonbuk (Gunsan Eocheongdo); 01-69 (13:30) '
          'Jeonnam·Gwangju (Mokpo, Jindo, Yeonggwang Nakwol-myeon, Haenam norte·sur, Wando salvo Yeoseodo, Muan '
          'norte); 01-68 (13:00) levantó Jeonbuk (Jeongeup); 01-67 (12:40) Chungnam (Seosan); 01-66 (12:30) '
          'Seohaedo; preliminar 01-7 (16:10) nieve Ulleungdo·Dokdo 21:00–24:00. Tabla a las {time} KST: sin alerta '
          'de viento fuerte; aviso de viento Seohaedo·Danyang·Gunsan '
          'Eocheongdo·Jeonnam·Gwangju·Jeju·Ulleungdo·Dokdo·Gyeongbuk (Gyeongbuk levantamiento 21:00); alerta de '
          'nevadas Jeonbuk (Buan Wido-myeon); aviso de nevadas Chungnam (Seocheon·islas Boryeong)·Jeonbuk '
          '(Gimje·Gunsan salvo Okdo-myeon, Gochang, Buan salvo Wido-myeon, Gunsan Okdo-myeon salvo Eocheongdo, '
          'Gunsan Eocheongdo)·Jeonnam·Gwangju (Yeonggwang Nakwol-myeon, Hampyeong, Yeonggwang salvo Nakwol-myeon, '
          'Muan norte·sur)·montaña de Jeju; aviso preliminar de nieve Ulleungdo·Dokdo 21:00–24:00; alerta de ola de '
          'frío Gangwon (Cheorwon desde las 21:00, montaña de Samcheok·Goseong·Hongcheon·Yanggu)·montaña de Bonghwa; '
          'aviso de ola de frío Seúl·Incheon (salvo Ongjin)·Gyeonggi·partes de Gangwon·Chungnam (Cheonan·Gyeryong; '
          'Gongju·Cheongyang·Hongseong desde las 21:00)·Chungbuk·Gyeongbuk·Sejong norte (12-355); aviso de sequedad '
          'Busan·Ulsan (desde las 10:00, 01-61)·costa este de Gangwon·Gyeongbuk.']]]}



for _lang, _rows in METRO_SRC.items():
    PAGES[_lang]['src'] = [list(_r) for _n, _r in _rows] + list(PAGES[_lang]['src'])
    DAY_COPY[_lang]['src'] = _rows + list(DAY_COPY[_lang]['src'])

AIRPORT_LIVE = {'en': ['Airport status — Incheon (ICN), Gimhae (PUS) and Jeju (CJU): observations from 20:00 KST (AMO 20:00; '
        'Incheon 20:30); Jeju 1 flight pre-cancelled·14 cancelled·19 delayed on the 2 January board (KAC board 20:28 '
        'KST, codeshare duplicates excluded); Gimhae 5 pre-cancelled·6 delayed (20:28 KST); AMO airport advisories '
        'at Jeju (3: wind shear to 06:00 on 3 January, strong wind to 02:00 on 3 January) and at Incheon (2: wind '
        'shear) 16:02–21:00; none at Gimhae',
        [['Jeju (CJU) — 20:00 KST',
          'Showers, 4.1 °C (feels −1.2 °C), north-north-west 19 kt, visibility 10 km or more, ceiling 2,500 ft (AMO '
          '20:00 observation). AMO airport advisories in effect at Jeju: 3 — wind shear (takeoff direction) and wind '
          'shear (landing direction) 22:02 on 31 December – 06:00 on 3 January; strong wind 21:00 on 31 December – '
          '02:00 on 3 January. Korea Airports Corporation flight board for 2 January (read 20:28 KST; codeshare '
          'duplicates excluded): 1 flight pre-cancelled (Air Busan BX8686, 08:50 to Gimhae); 14 cancelled (to '
          "Gwangju: Korean Air KE1604 07:50, Jeju Air 7C302 08:20, Korean Air KE1610 09:00, T'way TW902 10:35; to "
          "Gunsan: Jin Air LJ7824 07:55, LJ7826 12:40; to Yeosu: Jin Air LJ7918 16:00; from Gwangju: T'way TW901 "
          '09:55, Korean Air KE1603 10:30, Jeju Air 7C301 11:00, Korean Air KE1605 11:30; from Gunsan: Jin Air '
          'LJ7825 10:40, LJ7827 15:20; from Gimpo: Korean Air KE1161 17:50); 19 delayed (to Gimhae: Air Busan BX8970 '
          '19:50, Korean Air KE1562 21:05; to Cheongju: Aero K RF614 20:35, Eastar Jet ZE716 21:45; to Gimpo: Korean '
          "Air KE1326 20:40, KE1334 20:45, KE1342 20:50, Jeju Air 7C138 20:55, 7C140 21:00, T'way TW730 21:05, "
          'Parata Air WE6504 21:10, Korean Air KE1284 21:10; to Beijing: Korean Air KE2067 22:00; from Cheongju: '
          'Jeju Air 7C227 20:25; from Gimpo: Jeju Air 7C139 20:40, Eastar Jet ZE225 21:10, Korean Air KE1223 21:55, '
          'KE1235 22:15; from Gwangju: Korean Air KE1629 20:55). Counting every board row including codeshare '
          'duplicates: 17 cancelled (1 pre-cancelled) and 20 delayed.'],
         ['Incheon (ICN) and Gimhae (PUS)',
          'Incheon at AMO 20:30: clear, −6.4 °C (feels −13.6 °C), north-west 12 kt, visibility 10 km or more, no '
          'ceiling; AMO airport advisories in effect (2): wind shear (landing direction) and wind shear (takeoff '
          'direction), 16:02–21:00 on 2 January. Its departure board at airport.kr (read 20:30 KST) lists 15 delayed '
          "departure rows (10 flights) — Korean Air KE625 20:25 (was 20:05) to Manila, T'way TW033 20:35 (was 20:10) "
          'to Nha Trang, Korean Air KE145 20:40 (was 20:20) to Changsha (Xiamen MF9082 and China Eastern MU8944 '
          'codeshares), Air Seoul RS905 20:40 (was 20:10) to Guam, Eastar Jet ZE561 21:10 (was 20:50) to Nha Trang, '
          'Korean Air KE751 21:20 (was 20:40) to Tokyo Haneda (Japan Airlines JL5256, Air France AF5366 and Virgin '
          "Atlantic VS5529 codeshares), T'way TW307 21:40 (was 20:20) to Osaka Kansai, Korean Air KE403 22:00 (was "
          '20:00) to Sydney, Air Seoul RS095 22:25 (was 20:55) to Da Nang and Philippine Airlines PR403 23:00 (was '
          '20:30) to Manila — and no cancellation (no full-day count is quoted). Gimhae at AMO 20:00: clear, −1.0 °C '
          '(feels −6.2 °C), north-west 7 kt, visibility 10 km or more, ceiling 5,000 ft; no AMO advisory; its board '
          '(read 20:28 KST; codeshare duplicates excluded) lists 5 flights pre-cancelled (Air Busan BX8056 14:50 and '
          'BX8064 18:20 to Gimpo, BX8686 10:00 from Jeju, BX8053 17:45 and BX8059 21:15 from Gimpo), no '
          'cancellations and 6 delayed (international departures: Air Busan BX515 17:55 to Fukuoka, Jin Air LJ531 '
          '20:40 to Guam, LJ763 21:15 to Da Nang; domestic arrivals: Air Busan BX8962 19:55 and BX8970 21:05 from '
          'Jeju; international arrivals: Korean Air KE1405 17:45 from Incheon, Jin Air LJ722 18:50 from Narita, '
          'LJ586 19:35 from Taichung, LJ528 19:55 from Sapporo, Korean Air KE1409 20:45 from Incheon); counting '
          'every row, 10 pre-cancelled and 11 delayed.']]],
 'ja': ['空港状況 — 仁川（ICN）·金海（PUS）·済州（CJU）：20:00 KST観測（AMO 20:00、仁川は20:30）。済州は2日ボード（KAC 20:28 '
        'KST、共同運航の重複を除く）で事前欠航1·欠航14·遅延19便、金海は事前欠航5·遅延6便（20:28 '
        'KST）。AMO空港特報は済州3件（ウインドシアー1月3日06:00まで、強風1月3日02:00まで）と仁川2件（ウインドシアー、16:02–21:00）、金海なし。',
        [['済州（CJU）— 20:00 KST',
          '通り雨、4.1℃（体感−1.2℃）、北北西19kt、視程10km以上、雲底2,500ft（AMO 20:00観測）。航空気象庁の空港特報が済州に発効中：3件 — '
          'ウインドシアー（離陸方向）と（着陸方向）12月31日22:02〜1月3日06:00、強風12月31日21:00〜1月3日02:00。韓国空港公社の2日ボード（20:28 '
          'KST読み取り、共同運航の重複を除く）：事前欠航1便（エア釜山 BX8686 08:50 金海行き）、欠航14便（光州行き：大韓航空 KE1604 07:50、チェジュ航空 7C302 08:20、大韓航空 '
          'KE1610 09:00、ティーウェイ TW902 10:35／群山行き：ジンエアー LJ7824 07:55、LJ7826 12:40／麗水行き：ジンエアー LJ7918 16:00／光州発：ティーウェイ '
          'TW901 09:55、大韓航空 KE1603 10:30、チェジュ航空 7C301 11:00、大韓航空 KE1605 11:30／群山発：ジンエアー LJ7825 10:40、LJ7827 '
          '15:20／金浦発：大韓航空 KE1161 17:50）、遅延19便（金海行き：エア釜山 BX8970 19:50、大韓航空 KE1562 21:05／清州行き：エアロK RF614 20:35、イースター航空 '
          'ZE716 21:45／金浦行き：大韓航空 KE1326 20:40、KE1334 20:45、KE1342 20:50、KE1284 21:10、チェジュ航空 7C138 20:55、7C140 '
          '21:00、ティーウェイ TW730 21:05、パラタ航空 WE6504 21:10／北京行き：大韓航空 KE2067 22:00／清州発：チェジュ航空 7C227 20:25／金浦発：チェジュ航空 '
          '7C139 20:40、イースター航空 ZE225 21:10、大韓航空 KE1223 21:55、KE1235 22:15／光州発：大韓航空 KE1629 '
          '20:55）。共同運航の重複も含む全行では欠航17便（事前欠航1）·遅延20便。'],
         ['仁川（ICN）・金海（PUS）',
          '仁川 AMO '
          '20:30：晴れ、−6.4℃（体感−13.6℃）、北西12kt、視程10km以上、雲底なし。AMO空港特報2件（ウインドシアー着陸方向·離陸方向、16:02–21:00）。仁川の出発ボード（airport.kr、20:30 '
          'KST読み取り）は遅延15便（10便） — 大韓航空 KE625 20:25（旧20:05）マニラ行き、ティーウェイ TW033 20:35（旧20:10）ニャチャン行き、大韓航空 KE145 '
          '20:40（旧20:20）長沙行き（廈門航空 MF9082·中国東方航空 MU8944 共同運航）、エアソウル RS905 20:40（旧20:10）グアム行き、イースター航空 ZE561 '
          '21:10（旧20:50）ニャチャン行き、大韓航空 KE751 21:20（旧20:40）東京·羽田行き（日本航空 JL5256·エールフランス AF5366·ヴァージン・アトランティック航空 VS5529 '
          '共同運航）、ティーウェイ TW307 21:40（旧20:20）大阪関西行き、大韓航空 KE403 22:00（旧20:00）シドニー行き、エアソウル RS095 '
          '22:25（旧20:55）ダナン行き、フィリピン航空 PR403 23:00（旧20:30）マニラ行き — で欠航なし（終日の集計は引用しません）。金海 AMO '
          '20:00：晴れ、−1.0℃（体感−6.2℃）、北西7kt、視程10km以上、雲底5,000ft、特報なし。金海ボード（20:28 KST読み取り、共同運航の重複を除く）は事前欠航5便（エア釜山 BX8056 '
          '14:50·BX8064 18:20 金浦行き、BX8686 10:00 済州発、BX8053 17:45·BX8059 21:15 金浦発）、欠航なし、遅延6便（国際線出発：タイガーエア台湾 IT607 '
          '21:00 台北行き／国内線到着：エア釜山 BX8970 21:05·大韓航空 KE1562 22:05 済州発／国際線到着：ジンエアー LJ586 19:35 台中発、LJ528 19:55 札幌発、大韓航空 '
          'KE1409 20:45 仁川発）。全行では事前欠航10便·遅延11便。']]],
 'tw': ['機場狀況 — 仁川（ICN）·金海（PUS）·濟州（CJU）：20:00 KST 觀測（AMO 20:00、仁川 20:30）。濟州 2 日看板（KAC 20:28 KST，不計共用航班重複）事前取消 1·取消 '
        '14·延誤 19 班；金海 事前取消 5·延誤 6 班（20:28 KST）；AMO 機場特報濟州 3 件（風切至 1 月 3 日 06:00、強風至 1 月 3 日 02:00）、仁川 2 '
        '件（風切，16:02–21:00）、金海無。',
        [['濟州（CJU）— 20:00 KST',
          '陣雨，4.1°C（體感 −1.2°C），北北西 19kt，能見度 10km 以上，雲底 2,500ft（AMO 20:00 觀測）。航空氣象廳機場特報在濟州生效中：3 件 — 風切（起飛方向）與（降落方向）12 '
          '月 31 日 22:02 – 1 月 3 日 06:00；強風 12 月 31 日 21:00 – 1 月 3 日 02:00。韓國機場公社 2 日看板（20:28 KST 讀取，不計共用航班重複）：事前取消 '
          '1 班（釜山航空 BX8686，08:50 往金海）、取消 14 班（往光州：大韓航空 KE1604 07:50、濟州航空 7C302 08:20、大韓航空 KE1610 09:00、德威航空 TW902 '
          '10:35；往群山：真航空 LJ7824 07:55、LJ7826 12:40；往麗水：真航空 LJ7918 16:00；光州起飛：德威航空 TW901 09:55、大韓航空 KE1603 10:30、濟州航空 '
          '7C301 11:00、大韓航空 KE1605 11:30；群山起飛：真航空 LJ7825 10:40、LJ7827 15:20；金浦起飛：大韓航空 KE1161 17:50）、延誤 19 班（往金海：釜山航空 '
          'BX8970 19:50、大韓航空 KE1562 21:05；往清州：可依航空 RF614 20:35、Eastar Jet ZE716 21:45；往金浦：大韓航空 KE1326 20:40、KE1334 '
          '20:45、KE1342 20:50、KE1284 21:10、濟州航空 7C138 20:55、7C140 21:00、德威航空 TW730 21:05、帕拉塔航空 WE6504 21:10；往北京：大韓航空 '
          'KE2067 22:00；清州起飛：濟州航空 7C227 20:25；金浦起飛：濟州航空 7C139 20:40、Eastar Jet ZE225 21:10、大韓航空 KE1223 21:55、KE1235 '
          '22:15；光州起飛：大韓航空 KE1629 20:55）。若每行都計（含共用航班重複）：取消 17 班（含事前取消 1）、延誤 20 班。'],
         ['仁川（ICN）與金海（PUS）',
          '仁川 AMO 20:30：晴，−6.4°C（體感 −13.6°C），西北風 12kt，能見度 10km 以上，無雲底；AMO 機場特報 2 件（風切 '
          '降落方向·起飛方向，16:02–21:00）。仁川出發看板（airport.kr，20:30 KST 讀取）15 班延誤（10 班） — 大韓航空 KE625 20:25（原 20:05）往馬尼拉、德威航空 '
          'TW033 20:35（原 20:10）往芽莊、大韓航空 KE145 20:40（原 20:20）往長沙（廈門航空 MF9082·中國東方航空 MU8944 共用）、首爾航空 RS905 20:40（原 '
          '20:10）往關島、Eastar Jet ZE561 21:10（原 20:50）往芽莊、大韓航空 KE751 21:20（原 20:40）往東京羽田（日本航空 JL5256·法國航空 AF5366·維珍航空 '
          'VS5529 共用）、德威航空 TW307 21:40（原 20:20）往大阪關西、大韓航空 KE403 22:00（原 20:00）往雪梨、首爾航空 RS095 22:25（原 20:55）往峴港、菲律賓航空 '
          'PR403 23:00（原 20:30）往馬尼拉 — 無取消（不引用全日總數）。金海 AMO 20:00：晴，−1.0°C（體感 −6.2°C），西北風 7kt，能見度 10km 以上，雲底 5,000ft；無 '
          'AMO 特報。金海看板（20:28 KST 讀取，不計共用航班重複）列 5 班事前取消（釜山航空 BX8056 14:50、BX8064 18:20 往金浦；BX8686 10:00 濟州起飛；BX8053 '
          '17:45、BX8059 21:15 金浦起飛）、無取消、6 班延誤（國際線出發：台灣虎航 IT607 21:00 往台北；國內線抵達：釜山航空 BX8970 21:05、大韓航空 KE1562 22:05 '
          '濟州起飛；國際線抵達：真航空 LJ586 19:35 台中起飛、LJ528 19:55 札幌起飛、大韓航空 KE1409 20:45 仁川起飛）。若每行都計：事前取消 10、延誤 11。']]],
 'cn': ['机场状况 — 仁川（ICN）·金海（PUS）·济州（CJU）：20:00 KST 观测（AMO 20:00、仁川 20:30）。济州 2 日看板（KAC 20:28 KST，不计共用航班重复）事前取消 1·取消 '
        '14·延误 19 班；金海 事前取消 5·延误 6 班（20:28 KST）；AMO 机场特报济州 3 件（风切至 1 月 3 日 06:00、强风至 1 月 3 日 02:00）、仁川 2 '
        '件（风切，16:02–21:00）、金海无。',
        [['济州（CJU）— 20:00 KST',
          '阵雨，4.1°C（体感 −1.2°C），北北西 19kt，能见度 10km 以上，云底 2,500ft（AMO 20:00 观测）。航空气象厅机场特报在济州生效中：3 件 — 风切（起飞方向）与（降落方向）12 '
          '月 31 日 22:02 – 1 月 3 日 06:00；强风 12 月 31 日 21:00 – 1 月 3 日 02:00。韩国机场公社 2 日看板（20:28 KST 读取，不计共用航班重复）：事前取消 '
          '1 班（釜山航空 BX8686，08:50 往金海）、取消 14 班（往光州：大韩航空 KE1604 07:50、济州航空 7C302 08:20、大韩航空 KE1610 09:00、德威航空 TW902 '
          '10:35；往群山：真航空 LJ7824 07:55、LJ7826 12:40；往丽水：真航空 LJ7918 16:00；光州起飞：德威航空 TW901 09:55、大韩航空 KE1603 10:30、济州航空 '
          '7C301 11:00、大韩航空 KE1605 11:30；群山起飞：真航空 LJ7825 10:40、LJ7827 15:20；金浦起飞：大韩航空 KE1161 17:50）、延误 19 班（往金海：釜山航空 '
          'BX8970 19:50、大韩航空 KE1562 21:05；往清州：可依航空 RF614 20:35、Eastar Jet ZE716 21:45；往金浦：大韩航空 KE1326 20:40、KE1334 '
          '20:45、KE1342 20:50、KE1284 21:10、济州航空 7C138 20:55、7C140 21:00、德威航空 TW730 21:05、帕拉塔航空 WE6504 21:10；往北京：大韩航空 '
          'KE2067 22:00；清州起飞：济州航空 7C227 20:25；金浦起飞：济州航空 7C139 20:40、Eastar Jet ZE225 21:10、大韩航空 KE1223 21:55、KE1235 '
          '22:15；光州起飞：大韩航空 KE1629 20:55）。若每行都计（含共用航班重复）：取消 17 班（含事前取消 1）、延误 20 班。'],
         ['仁川（ICN）与金海（PUS）',
          '仁川 AMO 20:30：晴，−6.4°C（体感 −13.6°C），西北风 12kt，能见度 10km 以上，无云底；AMO 机场特报 2 件（风切 '
          '降落方向·起飞方向，16:02–21:00）。仁川出发看板（airport.kr，20:30 KST 读取）15 班延误（10 班） — 大韩航空 KE625 20:25（原 20:05）往马尼拉、德威航空 '
          'TW033 20:35（原 20:10）往芽庄、大韩航空 KE145 20:40（原 20:20）往长沙（厦门航空 MF9082·中国东方航空 MU8944 共用）、首尔航空 RS905 20:40（原 '
          '20:10）往关岛、Eastar Jet ZE561 21:10（原 20:50）往芽庄、大韩航空 KE751 21:20（原 20:40）往东京羽田（日本航空 JL5256·法国航空 AF5366·维珍航空 '
          'VS5529 共用）、德威航空 TW307 21:40（原 20:20）往大阪关西、大韩航空 KE403 22:00（原 20:00）往雪梨、首尔航空 RS095 22:25（原 20:55）往岘港、菲律宾航空 '
          'PR403 23:00（原 20:30）往马尼拉 — 无取消（不引用全日总数）。金海 AMO 20:00：晴，−1.0°C（体感 −6.2°C），西北风 7kt，能见度 10km 以上，云底 5,000ft；无 '
          'AMO 特报。金海看板（20:28 KST 读取，不计共用航班重复）列 5 班事前取消（釜山航空 BX8056 14:50、BX8064 18:20 往金浦；BX8686 10:00 济州起飞；BX8053 '
          '17:45、BX8059 21:15 金浦起飞）、无取消、6 班延误（国际线出发：台湾虎航 IT607 21:00 往台北；国内线抵达：釜山航空 BX8970 21:05、大韩航空 KE1562 22:05 '
          '济州起飞；国际线抵达：真航空 LJ586 19:35 台中起飞、LJ528 19:55 札幌起飞、大韩航空 KE1409 20:45 仁川起飞）。若每行都计：事前取消 10、延误 11。']]],
 'es': ['Estado de los aeropuertos — Incheon (ICN), Gimhae (PUS) y Jeju (CJU): observaciones de las 20:00 KST (AMO '
        '20:00; Incheon 20:30); Jeju 1 vuelo precancelado·14 cancelados·19 retrasados en el panel del 2 de enero '
        '(panel KAC 20:28 KST, sin duplicados de código compartido); Gimhae 5 precancelados·6 retrasados (20:28 '
        'KST); avisos aeronáuticos de la AMO en Jeju (3: cizalladura hasta las 06:00 del 3 de enero, viento fuerte '
        'hasta las 02:00 del 3 de enero) y en Incheon (2: cizalladura) 16:02–21:00; ninguno en Gimhae',
        [['Jeju (CJU) — 20:00 KST',
          'Chubascos, 4,1 °C (sensación −1,2 °C), nornoroeste 19 kt, visibilidad 10 km o más, techo 2.500 ft '
          '(observación AMO 20:00). Avisos aeronáuticos de la AMO en vigor en Jeju: 3 — cizalladura (dirección de '
          'despegue) y cizalladura (dirección de aterrizaje) 22:02 del 31 de diciembre – 06:00 del 3 de enero; '
          'viento fuerte 21:00 del 31 de diciembre – 02:00 del 3 de enero. Panel de vuelos de Korea Airports '
          'Corporation del 2 de enero (leído 20:28 KST; sin duplicados de código compartido): 1 vuelo precancelado '
          '(Air Busan BX8686, 08:50 a Gimhae); 14 cancelados (a Gwangju: Korean Air KE1604 07:50, Jeju Air 7C302 '
          "08:20, Korean Air KE1610 09:00, T'way TW902 10:35; a Gunsan: Jin Air LJ7824 07:55, LJ7826 12:40; a Yeosu: "
          "Jin Air LJ7918 16:00; desde Gwangju: T'way TW901 09:55, Korean Air KE1603 10:30, Jeju Air 7C301 11:00, "
          'Korean Air KE1605 11:30; desde Gunsan: Jin Air LJ7825 10:40, LJ7827 15:20; desde Gimpo: Korean Air KE1161 '
          '17:50); 19 retrasados (a Gimhae: Air Busan BX8970 19:50, Korean Air KE1562 21:05; a Cheongju: Aero K '
          'RF614 20:35, Eastar Jet ZE716 21:45; a Gimpo: Korean Air KE1326 20:40, KE1334 20:45, KE1342 20:50, Jeju '
          "Air 7C138 20:55, 7C140 21:00, T'way TW730 21:05, Parata Air WE6504 21:10, Korean Air KE1284 21:10; a "
          'Beijing: Korean Air KE2067 22:00; desde Cheongju: Jeju Air 7C227 20:25; desde Gimpo: Jeju Air 7C139 '
          '20:40, Eastar Jet ZE225 21:10, Korean Air KE1223 21:55, KE1235 22:15; desde Gwangju: Korean Air KE1629 '
          '20:55). Contando todas las filas del panel incluidas las duplicadas por código compartido: 17 cancelados '
          '(1 precancelado) y 20 retrasados.'],
         ['Incheon (ICN) y Gimhae (PUS)',
          'Incheon a las AMO 20:30: despejado, −6,4 °C (sensación −13,6 °C), noroeste 12 kt, visibilidad 10 km o '
          'más, sin techo; avisos aeronáuticos de la AMO en vigor (2): cizalladura (dirección de aterrizaje) y '
          'cizalladura (dirección de despegue), 16:02–21:00 del 2 de enero. Su panel de salidas en airport.kr (leído '
          "20:30 KST) lista 15 salidas retrasadas (10 vuelos) — Korean Air KE625 20:25 (antes 20:05) a Manila, T'way "
          'TW033 20:35 (antes 20:10) a Nha Trang, Korean Air KE145 20:40 (antes 20:20) a Changsha (Xiamen MF9082 y '
          'China Eastern MU8944 códigos compartidos), Air Seoul RS905 20:40 (antes 20:10) a Guam, Eastar Jet ZE561 '
          '21:10 (antes 20:50) a Nha Trang, Korean Air KE751 21:20 (antes 20:40) a Tokio Haneda (Japan Airlines '
          "JL5256, Air France AF5366 y Virgin Atlantic VS5529 códigos compartidos), T'way TW307 21:40 (antes 20:20) "
          'a Osaka Kansai, Korean Air KE403 22:00 (antes 20:00) a Sídney, Air Seoul RS095 22:25 (antes 20:55) a Da '
          'Nang y Philippine Airlines PR403 23:00 (antes 20:30) a Manila — y ninguna cancelación (no se cita un '
          'total del día). Gimhae a las AMO 20:00: despejado, −1,0 °C (sensación −6,2 °C), noroeste 7 kt, '
          'visibilidad 10 km o más, techo 5.000 ft; sin aviso de la AMO; su panel (leído 20:28 KST; sin duplicados '
          'de código compartido) lista 5 vuelos precancelados (Air Busan BX8056 14:50 y BX8064 18:20 a Gimpo, BX8686 '
          '10:00 desde Jeju, BX8053 17:45 y BX8059 21:15 desde Gimpo), ninguna cancelación y 6 retrasados (salidas '
          'internacionales: Tigerair Taiwan IT607 21:00 a Taipei; llegadas nacionales: Air Busan BX8970 21:05 y '
          'Korean Air KE1562 22:05 desde Jeju; llegadas internacionales: Jin Air LJ586 19:35 desde Taichung, LJ528 '
          '19:55 desde Sapporo, Korean Air KE1409 20:45 desde Incheon); contando cada fila, 10 precancelados y 11 '
          'retrasados.']]]}



for _lang, _pair in AIRPORT_LIVE.items():
    PAGES[_lang]['airport_h'], PAGES[_lang]['airport_rows'] = _pair

AIRPORT_SRC = {'en': [['Airport weather — Jeju',
         ['20:00 KST',
          'KMA Aviation Meteorological Office (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPC',
          'AMO airport weather for RKPC, re-read {time} KST: 2 January 20:00 observation — showers, 4.1 °C (feels '
          '−1.2 °C), north-north-west 19 kt, visibility 10 km or more, ceiling 2,500 ft; airport advisories in '
          'effect: 3 — wind shear (takeoff) 31 Dec 22:02 – 3 Jan 06:00, wind shear (landing) 31 Dec 22:02 – 3 Jan '
          '06:00, strong wind 31 Dec 21:00 – 3 Jan 02:00.']],
        ['KAC Jeju operations — 2 Jan',
         ['{src_short}, {time} KST',
          'Korea Airports Corporation — Jeju Airport (airport.co.kr/jeju)',
          'https://www.airport.co.kr/jeju/',
          'Jeju Airport departure and arrival board for 2 January, read 20:28 KST, codeshare duplicates excluded: 1 '
          'flight pre-cancelled (Air Busan BX8686, 08:50 to Gimhae); 14 cancelled (to Gwangju: Korean Air KE1604 '
          "07:50, Jeju Air 7C302 08:20, Korean Air KE1610 09:00, T'way TW902 10:35; to Gunsan: Jin Air LJ7824 07:55, "
          "LJ7826 12:40; to Yeosu: Jin Air LJ7918 16:00; from Gwangju: T'way TW901 09:55, Korean Air KE1603 10:30, "
          'Jeju Air 7C301 11:00, Korean Air KE1605 11:30; from Gunsan: Jin Air LJ7825 10:40, LJ7827 15:20; from '
          'Gimpo: Korean Air KE1161 17:50); 19 delayed (to Gimhae: Air Busan BX8970 19:50, Korean Air KE1562 21:05; '
          'to Cheongju: Aero K RF614 20:35, Eastar Jet ZE716 21:45; to Gimpo: Korean Air KE1326 20:40, KE1334 20:45, '
          "KE1342 20:50, Jeju Air 7C138 20:55, 7C140 21:00, T'way TW730 21:05, Parata Air WE6504 21:10, Korean Air "
          'KE1284 21:10; to Beijing: Korean Air KE2067 22:00; from Cheongju: Jeju Air 7C227 20:25; from Gimpo: Jeju '
          'Air 7C139 20:40, Eastar Jet ZE225 21:10, Korean Air KE1223 21:55, KE1235 22:15; from Gwangju: Korean Air '
          'KE1629 20:55). Counting every board row including codeshare duplicates: 17 cancelled (1 pre-cancelled) '
          'and 20 delayed.']],
        ['Airport boards — Incheon·Gimhae',
         ['{src_short}',
          'Incheon (airport.kr) · Gimhae (airport.co.kr)',
          'https://www.airport.kr/',
          'live departure and arrival boards — no delay or cancellation count is quoted without a reading two hours '
          'old or less; read at {time} KST: Incheon departure board (airport.kr, read 20:30 KST) lists 15 delayed '
          'departure rows, 10 flights — KE625 20:25 (was 20:05) to Manila, TW033 20:35 (20:10) to Nha Trang, KE145 '
          '20:40 (20:20) to Changsha (MF9082, MU8944), RS905 20:40 (20:10) to Guam, ZE561 21:10 (20:50) to Nha '
          'Trang, KE751 21:20 (20:40) to Tokyo Haneda (JL5256, AF5366, VS5529), TW307 21:40 (20:20) to Osaka Kansai, '
          'KE403 22:00 (20:00) to Sydney, RS095 22:25 (20:55) to Da Nang, PR403 23:00 (20:30) to Manila — and no '
          'cancellation; Gimhae board (Korea Airports Corporation, read 20:28 KST, codeshare excluded) lists 5 '
          'pre-cancelled and 6 delayed (no cancellation). AMO airport weather: RKSI (20:30: clear, −6.4 °C, feels '
          '−13.6 °C, north-west 12 kt, wind shear landing·takeoff 16:02–21:00, 2 advisories) and RKPK (20:00: clear, '
          '−1.0 °C, north-west 7 kt, no advisory).']]],
 'ja': [['空港気象 — 済州',
         ['20:00 KST',
          '気象庁 航空気象 (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPC',
          'RKPCの航空気象庁空港気象を{time} KSTに再確認：1月2日20:00観測 — 通り雨、4.1℃（体感−1.2℃）、北北西19kt、視程10km以上、雲底2,500ft。発効中の空港特報：3件 — '
          'ウインドシアー（離陸）12月31日22:02〜1月3日06:00、ウインドシアー（着陸）12月31日22:02〜1月3日06:00、強風12月31日21:00〜1月3日02:00。']],
        ['済州空港 運航情報 — 1月2日',
         ['{src_short}, {time} KST',
          '韓国空港公社 — 済州空港 (airport.co.kr/jeju)',
          'https://www.airport.co.kr/jeju/',
          '済州空港の1月2日の出発·到着ボード（20:28 KST読み取り、共同運航の重複を除く）：事前欠航1便（エア釜山 BX8686、08:50 金海行き）、欠航14便（光州行き：大韓航空 KE1604 '
          '07:50、チェジュ航空 7C302 08:20、大韓航空 KE1610 09:00、ティーウェイ TW902 10:35／群山行き：ジンエアー LJ7824 07:55、LJ7826 '
          '12:40／麗水行き：ジンエアー LJ7918 16:00／光州発：ティーウェイ TW901 09:55、大韓航空 KE1603 10:30、チェジュ航空 7C301 11:00、大韓航空 KE1605 '
          '11:30／群山発：ジンエアー LJ7825 10:40、LJ7827 15:20／金浦発：大韓航空 KE1161 17:50）、遅延19便（金海行き：エア釜山 BX8970 19:50、大韓航空 KE1562 '
          '21:05／清州行き：エアロK RF614 20:35、イースター航空 ZE716 21:45／金浦行き：大韓航空 KE1326 20:40、KE1334 20:45、KE1342 20:50、KE1284 '
          '21:10、チェジュ航空 7C138 20:55、7C140 21:00、ティーウェイ TW730 21:05、パラタ航空 WE6504 21:10／北京行き：大韓航空 KE2067 '
          '22:00／清州発：チェジュ航空 7C227 20:25／金浦発：チェジュ航空 7C139 20:40、イースター航空 ZE225 21:10、大韓航空 KE1223 21:55、KE1235 '
          '22:15／光州発：大韓航空 KE1629 20:55）。共同運航の重複も含む全行では欠航17便（事前欠航1）·遅延20便。']],
        ['空港ボード — 仁川・金海',
         ['{src_short}',
          '仁川 (airport.kr) · 金海 (airport.co.kr)',
          'https://www.airport.kr/',
          '出発·到着のライブボード — 2時間以内の実測なしに遅延·欠航の数は引用しません。{time} KSTに確認：仁川の出発ボード（airport.kr、20:30 KST読み取り）は遅延15便（10便） — '
          '大韓航空 KE625 20:25（旧20:05）マニラ行き、ティーウェイ TW033 20:35（旧20:10）ニャチャン行き、大韓航空 KE145 20:40（旧20:20）長沙行き（廈門航空 '
          'MF9082·中国東方航空 MU8944 共同運航）、エアソウル RS905 20:40（旧20:10）グアム行き、イースター航空 ZE561 21:10（旧20:50）ニャチャン行き、大韓航空 KE751 '
          '21:20（旧20:40）東京·羽田行き（日本航空 JL5256·エールフランス AF5366·ヴァージン・アトランティック航空 VS5529 共同運航）、ティーウェイ TW307 '
          '21:40（旧20:20）大阪関西行き、大韓航空 KE403 22:00（旧20:00）シドニー行き、エアソウル RS095 22:25（旧20:55）ダナン行き、フィリピン航空 PR403 '
          '23:00（旧20:30）マニラ行き — で欠航なし。金海ボード（韓国空港公社、20:28 '
          'KST読み取り、共同運航を除く）は事前欠航5便·遅延6便（欠航なし）。AMO空港気象：RKSI（20:30：晴れ、−6.4℃、体感−13.6℃、北西12kt、ウインドシアー着陸·離陸 '
          '16:02–21:00、特報2件）、RKPK（20:00：晴れ、−1.0℃、北西7kt、特報なし）。']]],
 'tw': [['機場氣象 — 濟州',
         ['20:00 KST',
          '氣象廳 航空氣象 (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPC',
          'RKPC 的航空氣象廳機場氣象於 {time} KST 再確認：1 月 2 日 20:00 觀測 — 陣雨，4.1°C（體感 −1.2°C），北北西 19kt，能見度 10km 以上，雲底 '
          '2,500ft。生效中的機場特報：3 件 — 風切（起飛）12 月 31 日 22:02 – 1 月 3 日 06:00、風切（降落）12 月 31 日 22:02 – 1 月 3 日 06:00、強風 12 '
          '月 31 日 21:00 – 1 月 3 日 02:00。']],
        ['濟州機場 運航資訊 — 1月2日',
         ['{src_short}, {time} KST',
          '韓國機場公社 — 濟州機場 (airport.co.kr/jeju)',
          'https://www.airport.co.kr/jeju/',
          '濟州機場 1 月 2 日出發·抵達看板（20:28 KST 讀取，不計共用航班重複）：事前取消 1 班（釜山航空 BX8686，08:50 往金海）、取消 14 班（往光州：大韓航空 KE1604 '
          '07:50、濟州航空 7C302 08:20、大韓航空 KE1610 09:00、德威航空 TW902 10:35；往群山：真航空 LJ7824 07:55、LJ7826 12:40；往麗水：真航空 '
          'LJ7918 16:00；光州起飛：德威航空 TW901 09:55、大韓航空 KE1603 10:30、濟州航空 7C301 11:00、大韓航空 KE1605 11:30；群山起飛：真航空 LJ7825 '
          '10:40、LJ7827 15:20；金浦起飛：大韓航空 KE1161 17:50）、延誤 19 班（往金海：釜山航空 BX8970 19:50、大韓航空 KE1562 21:05；往清州：可依航空 RF614 '
          '20:35、Eastar Jet ZE716 21:45；往金浦：大韓航空 KE1326 20:40、KE1334 20:45、KE1342 20:50、KE1284 21:10、濟州航空 7C138 '
          '20:55、7C140 21:00、德威航空 TW730 21:05、帕拉塔航空 WE6504 21:10；往北京：大韓航空 KE2067 22:00；清州起飛：濟州航空 7C227 '
          '20:25；金浦起飛：濟州航空 7C139 20:40、Eastar Jet ZE225 21:10、大韓航空 KE1223 21:55、KE1235 22:15；光州起飛：大韓航空 KE1629 '
          '20:55）。若每行都計（含共用航班重複）：取消 17 班（含事前取消 1）、延誤 20 班。']],
        ['機場看板 — 仁川・金海',
         ['{src_short}',
          '仁川 (airport.kr) · 金海 (airport.co.kr)',
          'https://www.airport.kr/',
          '即時出發·抵達看板 — 兩小時以內的實測才引用延誤·取消數字。{time} KST 確認：仁川出發看板（airport.kr，20:30 KST 讀取）15 班延誤（10 班） — 大韓航空 KE625 '
          '20:25（原 20:05）往馬尼拉、德威航空 TW033 20:35（原 20:10）往芽莊、大韓航空 KE145 20:40（原 20:20）往長沙（廈門航空 MF9082·中國東方航空 MU8944 '
          '共用）、首爾航空 RS905 20:40（原 20:10）往關島、Eastar Jet ZE561 21:10（原 20:50）往芽莊、大韓航空 KE751 21:20（原 20:40）往東京羽田（日本航空 '
          'JL5256·法國航空 AF5366·維珍航空 VS5529 共用）、德威航空 TW307 21:40（原 20:20）往大阪關西、大韓航空 KE403 22:00（原 20:00）往雪梨、首爾航空 RS095 '
          '22:25（原 20:55）往峴港、菲律賓航空 PR403 23:00（原 20:30）往馬尼拉 — 無取消。金海看板（韓國機場公社，20:28 KST 讀取，不含共用航班）列事前取消 5 班·延誤 6 '
          '班（無取消）。AMO 機場氣象：RKSI（20:30：晴，−6.4°C，體感 −13.6°C，西北風 12kt，風切 降落·起飛 16:02–21:00，特報 2 '
          '件）、RKPK（20:00：晴，−1.0°C，西北風 7kt，無特報）。']]],
 'cn': [['机场气象 — 济州',
         ['20:00 KST',
          '气象厅 航空气象 (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPC',
          'RKPC 的航空气象厅机场气象于 {time} KST 再确认：1 月 2 日 20:00 观测 — 阵雨，4.1°C（体感 −1.2°C），北北西 19kt，能见度 10km 以上，云底 '
          '2,500ft。生效中的机场特报：3 件 — 风切（起飞）12 月 31 日 22:02 – 1 月 3 日 06:00、风切（降落）12 月 31 日 22:02 – 1 月 3 日 06:00、强风 12 '
          '月 31 日 21:00 – 1 月 3 日 02:00。']],
        ['济州机场 运航资讯 — 1月2日',
         ['{src_short}, {time} KST',
          '韩国机场公社 — 济州机场 (airport.co.kr/jeju)',
          'https://www.airport.co.kr/jeju/',
          '济州机场 1 月 2 日出发·抵达看板（20:28 KST 读取，不计共用航班重复）：事前取消 1 班（釜山航空 BX8686，08:50 往金海）、取消 14 班（往光州：大韩航空 KE1604 '
          '07:50、济州航空 7C302 08:20、大韩航空 KE1610 09:00、德威航空 TW902 10:35；往群山：真航空 LJ7824 07:55、LJ7826 12:40；往丽水：真航空 '
          'LJ7918 16:00；光州起飞：德威航空 TW901 09:55、大韩航空 KE1603 10:30、济州航空 7C301 11:00、大韩航空 KE1605 11:30；群山起飞：真航空 LJ7825 '
          '10:40、LJ7827 15:20；金浦起飞：大韩航空 KE1161 17:50）、延误 19 班（往金海：釜山航空 BX8970 19:50、大韩航空 KE1562 21:05；往清州：可依航空 RF614 '
          '20:35、Eastar Jet ZE716 21:45；往金浦：大韩航空 KE1326 20:40、KE1334 20:45、KE1342 20:50、KE1284 21:10、济州航空 7C138 '
          '20:55、7C140 21:00、德威航空 TW730 21:05、帕拉塔航空 WE6504 21:10；往北京：大韩航空 KE2067 22:00；清州起飞：济州航空 7C227 '
          '20:25；金浦起飞：济州航空 7C139 20:40、Eastar Jet ZE225 21:10、大韩航空 KE1223 21:55、KE1235 22:15；光州起飞：大韩航空 KE1629 '
          '20:55）。若每行都计（含共用航班重复）：取消 17 班（含事前取消 1）、延误 20 班。']],
        ['机场看板 — 仁川・金海',
         ['{src_short}',
          '仁川 (airport.kr) · 金海 (airport.co.kr)',
          'https://www.airport.kr/',
          '即时出发·抵达看板 — 两小时以内的实测才引用延误·取消数字。{time} KST 确认：仁川出发看板（airport.kr，20:30 KST 读取）15 班延误（10 班） — 大韩航空 KE625 '
          '20:25（原 20:05）往马尼拉、德威航空 TW033 20:35（原 20:10）往芽庄、大韩航空 KE145 20:40（原 20:20）往长沙（厦门航空 MF9082·中国东方航空 MU8944 '
          '共用）、首尔航空 RS905 20:40（原 20:10）往关岛、Eastar Jet ZE561 21:10（原 20:50）往芽庄、大韩航空 KE751 21:20（原 20:40）往东京羽田（日本航空 '
          'JL5256·法国航空 AF5366·维珍航空 VS5529 共用）、德威航空 TW307 21:40（原 20:20）往大阪关西、大韩航空 KE403 22:00（原 20:00）往雪梨、首尔航空 RS095 '
          '22:25（原 20:55）往岘港、菲律宾航空 PR403 23:00（原 20:30）往马尼拉 — 无取消。金海看板（韩国机场公社，20:28 KST 读取，不含共用航班）列事前取消 5 班·延误 6 '
          '班（无取消）。AMO 机场气象：RKSI（20:30：晴，−6.4°C，体感 −13.6°C，西北风 12kt，风切 降落·起飞 16:02–21:00，特报 2 '
          '件）、RKPK（20:00：晴，−1.0°C，西北风 7kt，无特报）。']]],
 'es': [['Meteorología aeronáutica — Jeju',
         ['20:00 KST',
          'Oficina Meteorológica Aeronáutica de la KMA (amo.kma.go.kr)',
          'https://amo.kma.go.kr/weather/airport.do?icaoCode=RKPC',
          'Meteorología aeronáutica de la AMO para RKPC, releída {time} KST: observación del 2 de enero 20:00 — '
          'chubascos, 4,1 °C (sensación −1,2 °C), nornoroeste 19 kt, visibilidad 10 km o más, techo 2.500 ft; avisos '
          'aeronáuticos en vigor: 3 — cizalladura (despegue) 31 dic 22:02 – 3 ene 06:00, cizalladura (aterrizaje) 31 '
          'dic 22:02 – 3 ene 06:00, viento fuerte 31 dic 21:00 – 3 ene 02:00.']],
        ['Operaciones de Jeju — 2 ene',
         ['{src_short}, {time} KST',
          'Korea Airports Corporation — Aeropuerto de Jeju (airport.co.kr/jeju)',
          'https://www.airport.co.kr/jeju/',
          'Panel de salidas y llegadas del aeropuerto de Jeju para el 2 de enero, leído 20:28 KST, sin duplicados de '
          'código compartido: 1 vuelo precancelado (Air Busan BX8686, 08:50 a Gimhae); 14 cancelados (a Gwangju: '
          "Korean Air KE1604 07:50, Jeju Air 7C302 08:20, Korean Air KE1610 09:00, T'way TW902 10:35; a Gunsan: Jin "
          "Air LJ7824 07:55, LJ7826 12:40; a Yeosu: Jin Air LJ7918 16:00; desde Gwangju: T'way TW901 09:55, Korean "
          'Air KE1603 10:30, Jeju Air 7C301 11:00, Korean Air KE1605 11:30; desde Gunsan: Jin Air LJ7825 10:40, '
          'LJ7827 15:20; desde Gimpo: Korean Air KE1161 17:50); 19 retrasados (a Gimhae: Air Busan BX8970 19:50, '
          'Korean Air KE1562 21:05; a Cheongju: Aero K RF614 20:35, Eastar Jet ZE716 21:45; a Gimpo: Korean Air '
          "KE1326 20:40, KE1334 20:45, KE1342 20:50, Jeju Air 7C138 20:55, 7C140 21:00, T'way TW730 21:05, Parata "
          'Air WE6504 21:10, Korean Air KE1284 21:10; a Beijing: Korean Air KE2067 22:00; desde Cheongju: Jeju Air '
          '7C227 20:25; desde Gimpo: Jeju Air 7C139 20:40, Eastar Jet ZE225 21:10, Korean Air KE1223 21:55, KE1235 '
          '22:15; desde Gwangju: Korean Air KE1629 20:55). Contando todas las filas del panel incluidas las '
          'duplicadas por código compartido: 17 cancelados (1 precancelado) y 20 retrasados.']],
        ['Paneles de aeropuerto — Incheon·Gimhae',
         ['{src_short}',
          'Incheon (airport.kr) · Gimhae (airport.co.kr)',
          'https://www.airport.kr/',
          'paneles en vivo de salidas y llegadas — no se cita un recuento de retrasos o cancelaciones sin una '
          'lectura de dos horas o menos; leído a las {time} KST: panel de salidas de Incheon (airport.kr, leído '
          "20:30 KST) lista 15 salidas retrasadas (10 vuelos) — Korean Air KE625 20:25 (antes 20:05) a Manila, T'way "
          'TW033 20:35 (antes 20:10) a Nha Trang, Korean Air KE145 20:40 (antes 20:20) a Changsha (Xiamen MF9082 y '
          'China Eastern MU8944 códigos compartidos), Air Seoul RS905 20:40 (antes 20:10) a Guam, Eastar Jet ZE561 '
          '21:10 (antes 20:50) a Nha Trang, Korean Air KE751 21:20 (antes 20:40) a Tokio Haneda (Japan Airlines '
          "JL5256, Air France AF5366 y Virgin Atlantic VS5529 códigos compartidos), T'way TW307 21:40 (antes 20:20) "
          'a Osaka Kansai, Korean Air KE403 22:00 (antes 20:00) a Sídney, Air Seoul RS095 22:25 (antes 20:55) a Da '
          'Nang y Philippine Airlines PR403 23:00 (antes 20:30) a Manila — y ninguna cancelación; panel de Gimhae '
          '(Korea Airports Corporation, leído 20:28 KST, sin códigos compartidos) lista 5 precancelados y 6 '
          'retrasados (ninguna cancelación). Meteorología aeronáutica de la AMO: RKSI (20:30: despejado, −6,4 °C, '
          'sensación −13,6 °C, noroeste 12 kt, cizalladura aterrizaje·despegue 16:02–21:00, 2 avisos) y RKPK (20:00: '
          'despejado, −1,0 °C, noroeste 7 kt, sin aviso).']]]}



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
FEST_NOTICES = {}  # 2027-01-02: the 34th Seongsan Ilchul Festival ended on 1 January

for _lang, _pair in FEST_NOTICES.items():
    PAGES[_lang]['fest_h'], PAGES[_lang]['fest_rows'] = _pair

T1_CONGESTION = {}

for _lang, _t1 in T1_CONGESTION.items():
    PAGES[_lang]['airport_h'] = PAGES[_lang]['airport_h'].rstrip() + _t1[2]
    PAGES[_lang]['airport_rows'].append(list(_t1[:2]))

FEST_SRC = {}  # 2027-01-02: festival over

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
    # 2027-01-02 (GEO-First P0 #2): the zh-CN /alerts/ page carried no JSON-LD at all
    # (the other four editions have had WebPage + FAQPage since the start).  JSON-LD
    # is data, not a script, so it goes on the script-free cn edition too; the CN
    # FAQ list is its own 18 questions (PAGES['cn']['faq']).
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
             'mainEntity': [{'@type': 'Question', 'name': fill(q),
                             'acceptedAnswer': {'@type': 'Answer', 'text': fill(a)}}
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
        # 2027-01-02 (GEO-First P0 #2): JSON-LD is data, not a script — it is allowed.
        rest = html.replace(ANALYTICS_TAG, '')
        rest = re.sub(r'<script type="application/ld\+json">.*?</script>', '', rest, flags=re.S)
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
