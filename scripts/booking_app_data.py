#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Data behind /tools/booking-app-check/ — which restaurant booking app a
traveller without a Korean phone number can actually use.

Everything here is a *condition*, not a price: each app's sign-up wall, the
deposit rule, and the route that still works. Sources and the date each fact was
read are in the text module (src1..src7 in booking_app_text_en.py), and every
entry below names the source it rests on so the page can be re-checked in one
place:

  catchtable  App Store listing "CATCHTABLE: Book Restaurants" (WAD Corp):
              "No Korean phone number required", 20 languages, 8,000+
              restaurants; CatchTable Global Terms of Service in force
              2026-11-12 (Article 10 reservation, 11 waiting, 12 deposit);
              VisitKorea's Catchtable Global guide (2024-09-23).
  naver       Naver Corp press release 2026-06-09 and Naver help 25234:
              passport verification from 2026-06-04, passport photo + face
              check, no Korean number, then Naver Map reservation/order/pay.
  tabling     Tabling's own help centre (docs.channel.io/tabling):  mobile
              number + CI identity verification through the carrier/PASS/KCB,
              KakaoTalk notifications, Korean-only App Store listing; the
              tablet at the door is a separate queue that the app does not see.
  kcatch      CatchTable (Korean app) privacy policy: mobile number + CI/DI
              identity verification at sign-up.
  kakao       Kakao's own booking guide: booking runs inside KakaoTalk /
              KakaoMap, paid with KakaoPay; ~530 restaurants at launch (2022).
  phone       Ministry of SMEs survey (published 2025-12-30): 95% of
              restaurants take bookings by phone, 18% Naver or Kakao, 5% a
              restaurant app.

The checker's answers are an ordered lookup, not a score: the first rule that
matches the three inputs wins.
"""

TODAY = "2026-12-09"

# Keys in the comparison table, in display order.
APP_KEYS = ["catchtable", "naver", "tabling", "kcatch", "kakao", "phone"]

# What the restaurant takes bookings on (the checker's first question).
CHANNELS = ["catchtable", "naver", "tabling", "kakao", "dm", "phone", "unknown"]
OPTION_KEYS = ["o1", "o2", "o3", "o4", "o5", "o6", "o7"]

# Every answer the checker can produce. (channel, korean number 0/1,
# overseas card 0/1) -> result key. First match wins.
RULES = [
    ("catchtable", 0, 0, "nocard"),
    ("catchtable", 0, 1, "catch_ok"),
    ("catchtable", 1, 0, "catch_ok"),
    ("catchtable", 1, 1, "catch_ok"),
    ("naver", 0, 0, "naver_pass"),
    ("naver", 0, 1, "naver_pass"),
    ("naver", 1, 0, "naver_kr"),
    ("naver", 1, 1, "naver_kr"),
    ("tabling", 0, 0, "tabling_no"),
    ("tabling", 0, 1, "tabling_no"),
    ("tabling", 1, 0, "tabling_kr"),
    ("tabling", 1, 1, "tabling_kr"),
    ("kakao", 0, 0, "kakao_weak"),
    ("kakao", 0, 1, "kakao_weak"),
    ("kakao", 1, 0, "kakao_ok"),
    ("kakao", 1, 1, "kakao_ok"),
    ("dm", 0, 0, "dm"),
    ("dm", 0, 1, "dm"),
    ("dm", 1, 0, "dm"),
    ("dm", 1, 1, "dm"),
    ("phone", 0, 0, "phone"),
    ("phone", 0, 1, "phone"),
    ("phone", 1, 0, "phone"),
    ("phone", 1, 1, "phone"),
    ("unknown", 0, 0, "unknown"),
    ("unknown", 0, 1, "unknown"),
    ("unknown", 1, 0, "unknown"),
    ("unknown", 1, 1, "unknown"),
]

RESULTS = ["catch_ok", "nocard", "naver_pass", "naver_kr", "tabling_no",
           "tabling_kr", "kakao_weak", "kakao_ok", "dm", "phone", "unknown"]

# Which "how to do it" block belongs to which channel.
STEPS_FOR = {
    "catchtable": "catch",
    "naver": "naver",
    "tabling": "table",
    "kakao": "kakao",
    "dm": "phone",
    "phone": "phone",
    "unknown": "catch",
}
STEPS = ["catch", "naver", "table", "kakao", "phone"]


def answer(channel, kr, card):
    """(channel, korean number, overseas card) -> result key."""
    for ch, krn, crd, key in RULES:
        if ch == channel and krn == kr and crd == card:
            return key
    return "unknown"
