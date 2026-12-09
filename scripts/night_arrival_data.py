# -*- coding: utf-8 -*-
"""KTB /tools/night-arrival/ — data read from the operators' own pages on 2026-12-09.

Every time and fare below is copied from an official source, not from memory:

  AREX Express, 28 trains a day (timetable revised 2026-10-23)
      https://www.airportrailroad.com/train/express/info
  AREX all-stop trains, station timetable (revised 2025-12-29)
      https://www.airportrailroad.com/train/normal/info/077
  Seoul night buses N6000 N6002 N6701 N6703, departures and fares per terminal
      https://www.airport.kr/ap_ko/979/subview.do   (T1)
      https://www.airport.kr/ap_ko/982/subview.do   (T2)
  N6001 (Seoul Station / Myeongdong route) merged into N6002 on 1 August 2025
      Incheon Airport press release, 2025-07-31
      https://www.airport.kr/co_ko/664/subview.do?enc=...
  Seoul taxi: night surcharge 20% 22-23 and 02-04, 40% 23-02 (tariff since 2023-02-01)
      airport <-> Seoul fixed zone fares, tolls included (same table as /tools/airport-transfer/)

The 2026-12-09 check found no change against the 2026-11-28 figures the deep
guides (/cn/incheon-midnight-bus-2026/, /ja/incheon-midnight-transport-2026/,
/tw/incheon-midnight-transport-2026/) carry for the same timetables.
"""

CHECKED = "2026-12-09"

# --- AREX -------------------------------------------------------------------
# Express: Seoul Station only. dur = minutes to Seoul Station from that terminal.
AREX = {
    "express": {
        "t1": {"first": "05:24", "last": "22:48", "dur": 43},
        "t2": {"first": "05:16", "last": "22:40", "dur": 51},
        "adult": 13000,
        "child": 9500,
        "seoul_arrival_from_last": {"t1": "23:31", "t2": "23:31"},
    },
    # All-stop: T-money, stops Hongdae / Gongdeok / Seoul Station.
    "allstop": {
        "t1": {"first": "05:14", "last_seoul": "23:38", "last_any": "23:56", "dur_seoul": 59},
        "t2": {"first": "05:08", "last_seoul": "23:32", "last_any": "23:50", "dur_seoul": 66},
        "fare": {"t1": 4750, "t2": 5350},
        "fare_hongdae": {"t1": 4650, "t2": 5250},
        "single_ticket_extra": 100,
    },
}

# --- Night buses ------------------------------------------------------------
# departures: the terminal's own departure times, airport.kr (2026-12-09).
# stops: (name, minutes from T1); T2 is 20 minutes more to the same stop.
NIGHT = [
    {
        "no": "N6701",
        "terminus": "Dongdaemun Design Plaza",
        "fare": 18000,
        "child": 12000,
        "t1": ["23:50", "00:40", "01:40", "03:45", "04:40"],
        "t2": ["23:30", "00:20", "01:20", "03:25", "04:20"],
        "stops": [("Mapo Station", 50), ("Seoul Station", 60), ("Euljiro 1-ga", 65), ("Dongdaemun DDP", 70)],
    },
    {
        "no": "N6002",
        "terminus": "Cheongnyangni",
        "fare": 17000,
        "child": 10000,
        "t1": ["00:00", "00:30", "01:00", "01:40", "04:00", "04:40"],
        "t2": ["23:40", "00:10", "00:40", "01:20", "03:40", "04:20"],
        "stops": [("Hongdae", 45), ("Gwanghwamun (Four Seasons)", 60), ("Heunginjimun", 75), ("Cheongnyangni", 90)],
    },
    {
        "no": "N6703",
        "terminus": "Gwangnaru Station",
        "fare": 18000,
        "child": 12000,
        "t1": ["23:40", "00:20", "01:05", "01:45", "03:50", "04:50"],
        "t2": ["23:20", "00:00", "00:45", "01:25", "03:30", "04:30"],
        "stops": [("Seorae Village", 50), ("COEX", 65), ("Jamsil Lotte World", 70), ("Gangbyeon Station", 80), ("Gwangnaru Station", 85)],
    },
    {
        "no": "N6000",
        "terminus": "Gangnam Express Bus Terminal",
        "fare": 17000,
        "child": 10000,
        "t1": ["00:10", "00:50", "01:30", "02:10", "03:40", "04:20"],
        "t2": ["23:50", "00:30", "01:10", "01:50", "03:20", "04:00"],
        "stops": [("Songjeong Station", 40), ("Yeomchang Station", 50), ("Gangnam Express Bus Terminal", 70)],
    },
]

# Boarding point as printed by the airport (T1 1F, T2 Transportation Center B1).
BOARDING = {
    "t1": {"N6000": "1F exit 6A", "N6002": "1F exit 6A", "N6701": "1F exit 3B", "N6703": "1F exit 3B"},
    "t2": {"N6002": "B1 bay 24", "N6701": "B1 bay 18", "N6703": "B1 bay 19"},
}

# --- Destinations -----------------------------------------------------------
# taxi: Seoul airport <-> Seoul fixed zone fare (mid-size / deluxe), tolls included.
# arex: station to ride to ('seoul' or 'hongdae'), plus the subway leg that follows.
# bus: night bus route and the stop to get off at (None = no night bus).
ZONES = [
    {"id": "seoulstation", "zone": "C", "fix": 85000, "dlx": 120000, "arex": "seoul", "subway": 0, "bus": "N6701", "stop": "Seoul Station", "drive": "50–70"},
    {"id": "myeongdong", "zone": "C", "fix": 85000, "dlx": 120000, "arex": "seoul", "subway": 10, "bus": "N6701", "stop": "Euljiro 1-ga", "drive": "55–75"},
    {"id": "hongdae", "zone": "B", "fix": 75000, "dlx": 110000, "arex": "hongdae", "subway": 0, "bus": "N6002", "stop": "Hongdae", "drive": "50–70"},
    {"id": "gwanghwamun", "zone": "C", "fix": 85000, "dlx": 120000, "arex": "seoul", "subway": 18, "bus": "N6002", "stop": "Gwanghwamun (Four Seasons)", "drive": "55–75"},
    {"id": "dongdaemun", "zone": "C", "fix": 85000, "dlx": 120000, "arex": "seoul", "subway": 12, "bus": "N6701", "stop": "Dongdaemun DDP", "drive": "55–80"},
    {"id": "gangnam", "zone": "D", "fix": 90000, "dlx": 130000, "arex": "seoul", "subway": 30, "bus": "N6000", "stop": "Gangnam Express Bus Terminal", "drive": "60–90"},
    {"id": "coex", "zone": "D", "fix": 90000, "dlx": 130000, "arex": "seoul", "subway": 35, "bus": "N6703", "stop": "COEX", "drive": "65–95"},
    {"id": "jamsil", "zone": "E", "fix": 95000, "dlx": 140000, "arex": "seoul", "subway": 40, "bus": "N6703", "stop": "Jamsil Lotte World", "drive": "70–100"},
    {"id": "mapo", "zone": "B", "fix": 75000, "dlx": 110000, "arex": "hongdae", "subway": 0, "bus": "N6701", "stop": "Mapo Station", "drive": "50–70"},
    {"id": "cheongnyangni", "zone": "D", "fix": 90000, "dlx": 130000, "arex": "seoul", "subway": 25, "bus": "N6002", "stop": "Cheongnyangni", "drive": "60–85"},
    {"id": "itaewon", "zone": "C", "fix": 85000, "dlx": 120000, "arex": "seoul", "subway": 15, "bus": None, "stop": None, "drive": "55–75"},
    {"id": "yeouido", "zone": "B", "fix": 75000, "dlx": 110000, "arex": "hongdae", "subway": 20, "bus": None, "stop": None, "drive": "55–75"},
    {"id": "other", "zone": "C", "fix": 85000, "dlx": 120000, "arex": None, "subway": 0, "bus": None, "stop": None, "drive": "50–100"},
]

SUBWAY_FARE = 1550

# The empty hours, derived from the tables above rather than typed by hand:
# the last bus before the gap and the first one after it, per route and terminal.
def gap(route, term):
    mins = [t2m(x) for x in route[term]]
    for a, b in zip(mins, mins[1:]):
        if b - a >= 90:
            return a, b
    return None


def t2m(s):
    """'23:50' -> minutes since noon (710); '00:40' -> 760."""
    h, m = (int(x) for x in s.split(":"))
    h = h - 12 if h >= 12 else h + 12
    return h * 60 + m


def m2t(v):
    v = int(v) % 1440
    h, m = divmod(v, 60)
    h = h + 12 if h < 12 else h - 12
    return "%02d:%02d" % (h, m)
