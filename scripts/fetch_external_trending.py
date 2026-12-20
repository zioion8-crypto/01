#!/usr/bin/env python3
"""External search-ranking home spots (instructions 751+752).

External public rankings only. GA4, saves, clicks and every other KTB
internal metric are prohibited as inputs.

Priority:
  1. Google Trends explore/multiline direct comparison for the core spot
     set, normalized against a market anchor over the last 7 days.
  2. Rows merged from external-trending-supply.json (the main cn source).
  3. Google Trends RSS as an auxiliary source.

Spots closed today are excluded and the next candidate is pulled up.
On HTTP 429 (759 D3) Trends requests stop for this run but the supply
file is still merged on its own, so a rate limit never blocks cn. Hiding a snapshot stale for more than 48 hours is the home JS's
responsibility.

Supply schema:
  {market, term, platform, geo, window: 1d|7d|daily|weekly,
   date, rank, url}
"""

import http.cookiejar
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KST = timezone(timedelta(hours=9))
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)
DELAY = 3.5
MAX_TRENDS_REQUESTS = 90  # 754: ES compares es+en terms, wider spot set

MARKETS = {"en": ["US"], "ja": ["JP"], "tw": ["TW", "HK"], "es": ["ES"], "cn": []}
DIRECT_GEO = {"en": "US", "ja": "JP", "tw": "TW", "es": "ES"}
# Anchor must be travel-intent, not bare "Seoul": the bare city term is so
# strong it compresses every spot index to 0 (752 live run, en/es zero).
ANCHOR = {"en": "Seoul travel", "ja": "ソウル旅行", "tw": "首爾旅遊", "es": "viaje a Corea"}  # "viaje a Seúl" has no ES data

# Core spots compared directly. ES (754) compares the Spanish alias
# and the English name in parallel and adds ES_EXTRA spots, because
# English terms alone returned only 2 nonzero ES spots.
CORE = {
    14: {"en": "Gyeongbokgung", "ja": "景福宮", "tw": "景福宮", "es": "palacio Gyeongbokgung"},
    16: {"en": "N Seoul Tower", "ja": "Nソウルタワー", "tw": "N首爾塔", "es": "torre N de Seúl"},
    12: {"en": "Bukchon Hanok Village", "ja": "北村韓屋村", "tw": "北村韓屋村", "es": "aldea Bukchon"},
    13: {"en": "Dongdaemun Design Plaza", "ja": "東大門デザインプラザ", "tw": "東大門設計廣場", "es": "Dongdaemun"},
    2: {"en": "Gwangjang Market", "ja": "広蔵市場", "tw": "廣藏市場", "es": "mercado Gwangjang"},
    10: {"en": "Namdaemun Market", "ja": "南大門市場", "tw": "南大門市場", "es": "mercado Namdaemun"},
    8: {"en": "Starfield Library", "ja": "スターフィールド図書館", "tw": "星空圖書館", "es": "biblioteca Starfield"},
    15: {"en": "Hongdae", "ja": "弘大", "tw": "弘大", "es": "Hongdae Seúl"},
    9: {"en": "Olive Young Myeongdong", "ja": "オリーブヤング 明洞", "tw": "Olive Young 明洞", "es": "Olive Young Corea"},
    17: {"en": "The Hyundai Seoul", "ja": "ザ・ヒュンダイ・ソウル", "tw": "The Hyundai Seoul", "es": "Hyundai Seoul"},
    79: {"en": "Seoul Sky Lotte World Tower", "ja": "ソウルスカイ", "tw": "首爾天空塔", "es": "Lotte World Tower"},
    66: {"en": "National Museum of Korea", "ja": "国立中央博物館", "tw": "國立中央博物館", "es": "Museo Nacional de Corea"},
    61: {"en": "Deoksugung", "ja": "徳寿宮", "tw": "德壽宮", "es": "palacio Deoksugung"},
    67: {"en": "Jongmyo", "ja": "宗廟", "tw": "宗廟", "es": "santuario Jongmyo"},
    59: {"en": "Gwanghwamun Square", "ja": "光化門広場", "tw": "光化門廣場", "es": "plaza Gwanghwamun"},
    43: {"en": "Cheonggyecheon", "ja": "清渓川", "tw": "清溪川", "es": "arroyo Cheonggyecheon"},
    6: {"en": "Ikseondong", "ja": "益善洞", "tw": "益善洞", "es": "Ikseon-dong"},
    26: {"en": "Gamcheon Culture Village", "ja": "甘川文化村", "tw": "甘川文化村", "es": "aldea Gamcheon"},
    28: {"en": "Haeundae Blueline Park", "ja": "海雲台ブルーラインパーク", "tw": "海雲台藍線公園", "es": "Sky Capsule Busan"},
    27: {"en": "Gwangalli Beach", "ja": "広安里海水浴場", "tw": "廣安里海水浴場", "es": "playa Gwangalli"},
    22: {"en": "Jagalchi Market", "ja": "チャガルチ市場", "tw": "札嘎其市場", "es": "mercado Jagalchi"},
    35: {"en": "Seongsan Ilchulbong", "ja": "城山日出峰", "tw": "城山日出峰", "es": "pico Seongsan"},
    31: {"en": "Osulloc Tea Museum", "ja": "オソルロック", "tw": "雪綠茶博物館", "es": "museo del té Osulloc"},
    33: {"en": "Dongmun Market Jeju", "ja": "東門市場 済州", "tw": "東門市場 濟州", "es": "mercado Dongmun"},
}

# Extra spots compared only for the ES market (754): specific, searchable
# places beyond the core set. Terms must denote the spot itself, not just
# its district, so district-only terms (Myeongdong, Insadong) stay out.
ES_EXTRA = {
    7: {"en": "Seongsu cafe street", "es": "Seongsu Seúl"},
    11: {"en": "Banpo Hangang Park", "es": "puente Banpo"},
    18: {"en": "Naksan Park", "es": "parque Naksan"},
    48: {"en": "Seoul Forest", "es": "bosque de Seúl"},
    78: {"en": "Leeum Museum", "es": "Museo Leeum"},
    81: {"en": "MMCA Seoul", "es": "Museo de Arte Moderno Seúl"},
    82: {"en": "Taejongdae", "es": "Taejongdae Busan"},
    84: {"en": "Songdo Beach Busan", "es": "playa Songdo"},
    90: {"en": "Haeundae Market", "es": "mercado Haeundae"},
    93: {"en": "Songjeong Beach", "es": "playa Songjeong"},
    34: {"en": "Hyeopjae Beach", "es": "playa Hyeopjae"},
    95: {"en": "Hamdeok Beach", "es": "playa Hamdeok"},
    96: {"en": "Manjanggul Lava Tube", "es": "tubo de lava Manjanggul"},
    100: {"en": "Cheonjiyeon Waterfall", "es": "cascada Cheonjiyeon"},
    68: {"en": "Ssamziegil Insadong", "es": "Ssamziegil Insadong"},
    77: {"en": "Gyeongnidan-gil Itaewon", "es": "calle Gyeongnidan Itaewon"},
}

# District aliases for ES (754): Spain search volume for individual spot
# names is near zero at daily granularity (754 probe: Gyeongbokgung,
# Bukchon, Cheonggyecheon, N Seoul Tower all 0 in geo=ES, today 1-m and
# 3-m; MX/AR also 0), while district names carry the signal (Myeongdong,
# Itaewon, Hongdae, Gangnam). Each alias maps to the representative spot
# in that district; the card evidence line shows the exact term searched.
ES_DISTRICT_ALIASES = {
    9: "Myeongdong",   # Olive Young Myeongdong Town, Myeongdong
    77: "Itaewon",     # Gyeongnidan-gil (Itaewon Backstreet), Itaewon
    8: "Gangnam",      # Starfield Library (COEX), Samseong Gangnam
    68: "Insadong",    # Ssamziegil (Insadong Craft Mall), Insadong
    7: "Seongsu",      # Seongsu-dong Cafe Street, Seongsu
}


def load(path, default):
    try:
        return json.loads((ROOT / path).read_text(encoding="utf-8"))
    except Exception:
        return default


def norm(value):
    return re.sub(
        r"[^0-9a-zà-ÿ가-힣ぁ-んァ-ヶー一-鿿]+",
        "",
        str(value).lower(),
    )


def _as_list(value):
    if value is None:
        return []
    if isinstance(value, (list, tuple, set)):
        return list(value)
    return [value]


def _spot_entry(container, no):
    """Return a per-spot dict from the small schema variants used in hub data."""
    if not isinstance(container, dict):
        return {}
    for key in ("spots", "items", "data"):
        value = container.get(key)
        if isinstance(value, dict):
            entry = value.get(str(no), value.get(no, {}))
            return entry if isinstance(entry, dict) else {}
        if isinstance(value, list):
            for entry in value:
                if isinstance(entry, dict) and str(entry.get("no", entry.get("id"))) == str(no):
                    return entry
            return {}
    entry = container.get(str(no), container.get(no, {}))
    return entry if isinstance(entry, dict) else {}


def _weekday_sunday0(day):
    return (day.weekday() + 1) % 7


def _nth_week(day):
    return (day.day - 1) // 7 + 1


def closed_today(no, closures, home_open, today):
    """Judge today's closure from spot-closures plus home-open x/xm rules."""
    closures = closures if isinstance(closures, dict) else {}
    home_open = home_open if isinstance(home_open, dict) else {}

    holidays = {}
    raw_holidays = closures.get("holidays", [])
    if isinstance(raw_holidays, dict):
        holidays = {str(day): kind for day, kind in raw_holidays.items()}
    elif isinstance(raw_holidays, list):
        for holiday in raw_holidays:
            if isinstance(holiday, dict) and holiday.get("date"):
                holidays[str(holiday["date"])] = holiday.get("kind")

    entry = _spot_entry(closures, no)
    weekday = _weekday_sunday0(today)
    holiday_kind = holidays.get(today.isoformat())

    # Holiday closure: hol contains "ph" (public holiday) or this holiday kind.
    hol = entry.get("hol", [])
    if holiday_kind and (
        hol is True or "ph" in _as_list(hol) or holiday_kind in _as_list(hol)
    ):
        return True

    weekly = [int(day) for day in _as_list(entry.get("w")) if str(day).lstrip("-").isdigit()]
    nth = [int(value) for value in _as_list(entry.get("nth")) if str(value).isdigit()]

    def regular_closure(day):
        return _weekday_sunday0(day) in weekly and (
            not nth or _nth_week(day) in nth
        )

    if regular_closure(today):
        # A shifted closure opens on the holiday itself and closes afterwards.
        if not (entry.get("shift") and holiday_kind):
            return True
    elif entry.get("shift"):
        previous = today - timedelta(days=1)
        while previous.isoformat() in holidays:
            if regular_closure(previous):
                return True
            previous -= timedelta(days=1)

    home_entry = _spot_entry(home_open, no)

    # x: regular closed weekdays (Sunday=0 ... Saturday=6).
    closed_weekdays = [
        int(day)
        for day in _as_list(home_entry.get("x"))
        if str(day).lstrip("-").isdigit()
    ]
    if weekday in closed_weekdays:
        return True

    # xm: [[nth, ...], weekday, ...], or a list of such rules.
    xm = home_entry.get("xm")
    rules = []
    if isinstance(xm, dict):
        rules = [[xm.get("nth", []), xm.get("w", xm.get("weekday"))]]
    elif isinstance(xm, (list, tuple)) and xm:
        if (
            isinstance(xm[0], (list, tuple))
            and len(xm) >= 2
            and isinstance(xm[1], int)
        ):
            rules = [xm]
        else:
            rules = list(xm)
    for rule in rules:
        if not isinstance(rule, (list, tuple)) or len(rule) < 2:
            continue
        rule_nth = [
            int(value) for value in _as_list(rule[0]) if str(value).isdigit()
        ]
        try:
            rule_weekday = int(rule[1])
        except (TypeError, ValueError):
            continue
        if rule_weekday == weekday and (
            not rule_nth or _nth_week(today) in rule_nth
        ):
            return True
    return False


class RateLimited(Exception):
    """Raised on HTTP 429 or when the Trends request cap would be exceeded."""


class Trends:
    def __init__(self):
        self.jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(
            urllib.request.HTTPCookieProcessor(self.jar)
        )
        self.count = 0
        self.last = 0.0

    def get(self, url, timeout=20):
        if self.count >= MAX_TRENDS_REQUESTS:
            raise RateLimited(
                f"Google Trends request cap reached ({MAX_TRENDS_REQUESTS})"
            )
        wait = DELAY - (time.monotonic() - self.last)
        if self.last and wait > 0:
            time.sleep(wait)
        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": UA,
                "Accept-Language": "en-US,en;q=0.9",
            },
        )
        self.count += 1
        self.last = time.monotonic()
        try:
            with self.opener.open(request, timeout=timeout) as response:
                return response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as error:
            if error.code == 429:
                raise RateLimited("Google Trends returned HTTP 429") from error
            raise

    def ensure_nid(self, geo):
        if any(cookie.name == "NID" for cookie in self.jar):
            return
        # Best effort only (752 live run: the Trends homepage read timed
        # out while the explore API itself answers). A failed cookie
        # fetch must not block the comparison; explore sets NID itself.
        try:
            self.get(
                f"https://trends.google.com/?geo={urllib.parse.quote(geo)}",
                timeout=8,
            )
        except RateLimited:
            raise
        except Exception:
            pass

    @staticmethod
    def _json_after_first_line(text):
        if text.startswith(")]}'"):
            text = text.split("\n", 1)[1] if "\n" in text else ""
        return json.loads(text)

    def compare(self, terms, geo, timeframe="today 1-m"):
        """Return TIMESERIES default.averages for terms in the same order."""
        self.ensure_nid(geo)
        explore_request = {
            "comparisonItem": [
                {"keyword": term, "geo": geo, "time": timeframe}
                for term in terms
            ],
            "category": 0,
            "property": "",
        }
        explore_url = "https://trends.google.com/trends/api/explore?" + urllib.parse.urlencode(
            {
                "hl": "en-US",
                "tz": -540,
                "req": json.dumps(explore_request, ensure_ascii=False),
            }
        )
        explore = self._json_after_first_line(self.get(explore_url))
        widget = next(
            (
                item
                for item in explore.get("widgets", [])
                if item.get("id") == "TIMESERIES"
            ),
            None,
        )
        if not widget or "token" not in widget or "request" not in widget:
            raise ValueError("Google Trends TIMESERIES widget not found")

        widget_request = widget["request"]
        if not isinstance(widget_request, str):
            widget_request = json.dumps(widget_request, ensure_ascii=False)
        multiline_url = (
            "https://trends.google.com/trends/api/widgetdata/multiline?"
            + urllib.parse.urlencode(
                {
                    "hl": "en-US",
                    "tz": -540,
                    "req": widget_request,
                    "token": widget["token"],
                }
            )
        )
        multiline = self._json_after_first_line(self.get(multiline_url))
        default = multiline.get("default", {})
        # default.averages are integers: against a strong anchor most spot
        # terms round to 0 (752 live run: en/es all zero). The mean of the
        # daily timelineData values keeps sub-1 differences, so prefer it.
        timeline = default.get("timelineData") or []
        if timeline:
            means = []
            for i in range(len(terms)):
                values = [float(p["value"][i]) for p in timeline
                          if len(p.get("value", [])) > i]
                means.append(sum(values) / len(values) if values else 0)
            return means
        averages = default.get("averages")
        if not isinstance(averages, list) or len(averages) != len(terms):
            raise ValueError("Google Trends averages length mismatch")
        return averages


def _number(value):
    number = float(value)
    return int(number) if number.is_integer() else number


def direct_candidates(trends, market, today):
    geo = DIRECT_GEO[market]
    anchor = ANCHOR[market]
    period = f"{(today - timedelta(days=29)).isoformat()}..{today.isoformat()}"
    # (spot no, search term) entries. ES compares the Spanish alias and the
    # English name in parallel over CORE + ES_EXTRA (754); other markets
    # compare their single local term over CORE.
    entries = []
    if market == "es":
        for no, terms_by_market in {**CORE, **ES_EXTRA}.items():
            for term in (
                terms_by_market.get("es"),
                terms_by_market.get("en"),
                ES_DISTRICT_ALIASES.get(no),
            ):
                if term and (no, term) not in entries:
                    entries.append((no, term))
    else:
        entries = [(no, terms[market]) for no, terms in CORE.items()]
    candidates = []

    # Four terms plus the anchor = Google Trends' five-term comparison limit.
    for start in range(0, len(entries), 4):
        chunk = entries[start : start + 4]
        terms = [term for _, term in chunk]
        try:
            averages = trends.compare(terms + [anchor], geo, timeframe="today 1-m")
        except RateLimited:
            raise
        except Exception as error:  # one bad batch must not kill the market
            print(f"direct {market} batch {start // 4} failed: {error}",
                  file=sys.stderr)
            continue
        anchor_index = _number(averages[-1])
        for (no, term), average in zip(chunk, averages[:-1]):
            raw_index = _number(average)
            if not raw_index:
                continue
            if float(anchor_index) >= 5:
                relative_index = round(float(raw_index) / float(anchor_index) * 100, 2)
            else:
                relative_index = round(float(raw_index), 2)
            candidates.append(
                {
                    "no": no,
                    "term": term,
                    "relativeIndex": relative_index,
                    "rawIndex": round(float(raw_index), 3),
                    "anchorIndex": round(float(anchor_index), 3),
                    "source": "Google Trends explore",
                    "geo": geo,
                    "window": "weekly",
                    "period": period,
                    "matchedBy": "alias",
                    "url": (
                        "https://trends.google.com/trends/explore?"
                        + urllib.parse.urlencode(
                            {"date": "today 1-m", "geo": geo, "q": term}
                        )
                    ),
                }
            )

    # ES compares two terms per spot: keep the stronger term per spot.
    best = {}
    for candidate in candidates:
        current = best.get(candidate["no"])
        if current is None or float(candidate["relativeIndex"]) > float(
            current["relativeIndex"]
        ):
            best[candidate["no"]] = candidate
    candidates = list(best.values())
    candidates.sort(key=lambda item: (-float(item["relativeIndex"]), item["no"]))
    for rank, candidate in enumerate(candidates, 1):
        candidate["termRank"] = rank
    return candidates


def fetch_rss(geo):
    time.sleep(DELAY)
    request = urllib.request.Request(
        f"https://trends.google.com/trending/rss?geo={urllib.parse.quote(geo)}",
        headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"},
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            payload = response.read()
    except urllib.error.HTTPError as error:
        if error.code == 429:
            raise RateLimited("Google Trends RSS returned HTTP 429") from error
        raise
    root = ET.fromstring(payload)
    out = []
    for rank, item in enumerate(root.iter("item"), 1):
        term = item.findtext("title", "").strip()
        approx_traffic = item.findtext(
            "{https://trends.google.com/trending/rss}approx_traffic", ""
        )
        if term:
            out.append(
                {
                    "term": term,
                    "termRank": rank,
                    "approxTraffic": approx_traffic,
                    "source": "Google Trends",
                    "geo": geo,
                    "url": f"https://trends.google.com/trending?geo={geo}",
                }
            )
    return out


def traffic(value):
    match = re.search(r"([\d,.]+)\s*([KM]?)", str(value or ""))
    if not match:
        return 0
    return float(match.group(1).replace(",", "")) * {
        "K": 1e3,
        "M": 1e6,
    }.get(match.group(2), 1)


def match_terms(terms, aliases, window, period):
    """Match external terms to spot aliases; closed filtering happens in main."""
    found = {}
    normalized_aliases = {}
    if isinstance(aliases, dict):
        for no, values in aliases.items():
            try:
                spot_no = int(no)
            except (TypeError, ValueError):
                continue
            if isinstance(values, dict):
                values = [value for value in values.values() if value]
            normalized_aliases[spot_no] = [
                normalized
                for normalized in (norm(value) for value in _as_list(values))
                if len(normalized) >= 3
            ]

    for term in terms:
        normalized_term = norm(term.get("term", ""))
        if not normalized_term:
            continue
        # 759 D3: supply rows carry spotNo — direct match beats alias text.
        try:
            direct_no = int(term.get("spotNo"))
        except (TypeError, ValueError):
            direct_no = None
        if direct_no is not None and 1 <= direct_no <= 109:
            candidate = {**term, "no": direct_no,
                         "window": term.get("window") or window,
                         "period": term.get("period") or period,
                         "matchedBy": "spotNo"}
            current = found.get(direct_no)
            if current is None or candidate.get("termRank", 10**9) < current.get("termRank", 10**9):
                found[direct_no] = candidate
            continue
        for no, spot_aliases in normalized_aliases.items():
            if not any(alias in normalized_term for alias in spot_aliases):
                continue
            candidate = {
                **term,
                "no": no,
                "window": term.get("window") or window,
                "period": term.get("period") or period,
                "matchedBy": "alias",
            }
            current = found.get(no)
            candidate_key = (
                candidate.get("termRank", 10**9),
                -traffic(candidate.get("approxTraffic")),
                no,
            )
            current_key = (
                current.get("termRank", 10**9),
                -traffic(current.get("approxTraffic")),
                no,
            ) if current else None
            if current is None or candidate_key < current_key:
                found[no] = candidate

    return sorted(
        found.values(),
        key=lambda item: (
            item.get("termRank", 10**9),
            -traffic(item.get("approxTraffic")),
            item["no"],
        ),
    )


def _spot_map(raw_spots):
    values = raw_spots.get("spots", []) if isinstance(raw_spots, dict) else raw_spots
    spots = {}
    if isinstance(values, list):
        for spot in values:
            if not isinstance(spot, dict):
                continue
            try:
                spots[int(spot["no"])] = spot
            except (KeyError, TypeError, ValueError):
                continue
    elif isinstance(values, dict):
        for no, spot in values.items():
            if isinstance(spot, dict):
                try:
                    spots[int(no)] = spot
                except (TypeError, ValueError):
                    continue
    return spots


def _name_and_photo(candidate, spots):
    spot = spots.get(candidate.get("no"), {})
    raw_name = spot.get("name") if isinstance(spot.get("name"), dict) else {}
    candidate["name"] = {
        "en": spot.get("en") or raw_name.get("en", ""),
        "ja": spot.get("ja") or raw_name.get("ja", ""),
        "tw": spot.get("zh") or spot.get("tw") or raw_name.get("zh") or raw_name.get("tw", ""),
        "cn": spot.get("cn") or raw_name.get("cn", ""),
        "es": spot.get("es") or raw_name.get("es", ""),
    }
    candidate["photoUrl"] = (
        spot.get("photoUrl")
        or spot.get("photo_url")
        or spot.get("photo")
        or candidate.get("photoUrl", "")
    )


def _previous_is_fresh(previous, now):
    updated_at = previous.get("meta", {}).get("updatedAt") if isinstance(previous, dict) else None
    if not updated_at:
        return False
    try:
        parsed = datetime.fromisoformat(str(updated_at).replace("Z", "+00:00"))
    except ValueError:
        return False
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=KST)
    age = now - parsed.astimezone(KST)
    return timedelta(0) <= age <= timedelta(hours=48)


def _period_within_48h(previous_market, now):
    """48h guard keyed on the market's own period (supply date).

    meta.updatedAt is re-stamped on every run, so it cannot bound how
    long a preserved supply-only market (cn) may be carried forward.
    The period is a date (or a range ending in a date); the last ISO
    date in it is the supply date. A date-only period is treated as
    covering that whole day, so preservation is allowed while the
    supply date is at most 2 calendar days before today and stops
    after that, even if updatedAt keeps being refreshed.
    """
    if not isinstance(previous_market, dict):
        return False
    dates = re.findall(r"\d{4}-\d{2}-\d{2}", str(previous_market.get("period") or ""))
    if not dates:
        return False
    try:
        supply_date = datetime.fromisoformat(dates[-1]).date()
    except ValueError:
        return False
    return timedelta(0) <= (now.date() - supply_date) <= timedelta(days=2)


def main():
    started = time.monotonic()
    now = datetime.now(KST)
    today = now.date()
    yesterday = (today - timedelta(days=1)).isoformat()

    spots = _spot_map(load("hub/data/spots.json", {}))
    aliases_data = load("hub/data/external-trending-aliases.json", {})
    aliases = (
        aliases_data.get("aliases", {})
        if isinstance(aliases_data, dict) and "aliases" in aliases_data
        else aliases_data
    )
    closures = load("hub/data/spot-closures.json", {})
    home_open = load("hub/data/home-open.json", {})
    history = load("hub/data/external-trending-history.json", {"days": {}})
    if not isinstance(history, dict) or not isinstance(history.get("days"), dict):
        history = {"days": {}}
    supply = load("hub/data/external-trending-supply.json", {"rows": []})
    supply_rows = supply.get("rows", []) if isinstance(supply, dict) else []
    if not isinstance(supply_rows, list):
        supply_rows = []
    previous = load("hub/data/external-trending.json", {})
    previous_fresh = _previous_is_fresh(previous, now)
    previous_markets = previous.get("markets", {}) if isinstance(previous, dict) else {}

    trends = Trends()
    trends_dead = os.environ.get("KTB_TRENDING_SUPPLY_ONLY")=="1"  # 759 D3: after a 429 / forced, supply-only merge
    markets = {}
    summary = {}

    try:
        for market, geos in MARKETS.items():
            direct = []
            direct_error = None
            if market in DIRECT_GEO and not trends_dead:
                try:
                    direct = direct_candidates(trends, market, today)
                except RateLimited as error:
                    trends_dead = True
                    direct_error = f"RateLimited: {error} (supply-only fallback)"
                except Exception as error:
                    direct_error = f"{type(error).__name__}: {error}"

            supply_terms = []
            for row in supply_rows:
                if not isinstance(row, dict) or row.get("market") != market:
                    continue
                if not row.get("term"):
                    continue
                window = {
                    "1d": "daily",
                    "7d": "weekly",
                    "daily": "daily",
                    "weekly": "weekly",
                }.get(row.get("window"), row.get("window") or "daily")
                try:
                    rank = int(row.get("rank"))
                except (TypeError, ValueError):
                    rank = len(supply_terms) + 1
                supply_terms.append(
                    {
                        "term": row["term"],
                        "termRank": rank,
                        "approxTraffic": "",
                        "source": row.get("platform", ""),
                        "geo": row.get("geo", ""),
                        "window": window,
                        "period": row.get("date") or yesterday,
                        "url": row.get("url", ""),
                        "spotNo": row.get("spotNo"),
                    }
                )
            supplied = match_terms(supply_terms, aliases, "daily", yesterday)

            rss_terms = []
            rss_errors = []
            for geo in ([] if trends_dead else geos):
                try:
                    rss_terms.extend(fetch_rss(geo))
                except RateLimited as error:
                    trends_dead = True
                    rss_errors.append(f"{geo}: RateLimited: {error} (supply-only fallback)")
                    break
                except Exception as error:
                    rss_errors.append(f"{geo}: {type(error).__name__}: {error}")
            rss = match_terms(rss_terms, aliases, "daily", yesterday)

            history["days"].setdefault(yesterday, {})[market] = rss_terms + supply_terms

            merged = []
            seen = set()
            # Merge priority is direct comparison, then supply, then RSS.
            for candidate in direct + supplied + rss:
                no = candidate.get("no")
                if no in seen:
                    continue
                if closed_today(no, closures, home_open, today):
                    continue
                seen.add(no)
                merged.append(dict(candidate))
                if len(merged) >= 5:
                    break

            previous_market = (
                previous_markets.get(market, {})
                if isinstance(previous_markets, dict)
                else {}
            )
            preserved = False
            # Supply-only markets (cn: no direct comparison, no RSS geo)
            # have no error signal when supply is late, so an empty merge
            # alone triggers preservation for them. The period-based 48h
            # guard bounds carry-forward; direct markets keep the
            # previous_fresh (updatedAt) check as well.
            supply_only = market not in DIRECT_GEO and not geos
            if (
                not merged
                and (direct_error or supply_only)
                and _period_within_48h(previous_market, now)
                and (supply_only or previous_fresh)
            ):
                previous_spots = previous_market.get("spots", [])
                if isinstance(previous_spots, list) and previous_spots:
                    preserved = True
                    for candidate in previous_spots:
                        if not isinstance(candidate, dict):
                            continue
                        no = candidate.get("no")
                        if no in seen or closed_today(
                            no, closures, home_open, today
                        ):
                            continue
                        seen.add(no)
                        merged.append(dict(candidate))
                        if len(merged) >= 5:
                            break

            for rank, candidate in enumerate(merged, 1):
                candidate["rank"] = rank
                _name_and_photo(candidate, spots)

            if merged:
                window = merged[0].get("window") or (
                    previous_market.get("window") if preserved else "daily"
                )
                period = merged[0].get("period") or (
                    previous_market.get("period") if preserved else yesterday
                )
            elif preserved:
                window = previous_market.get("window", "weekly")
                period = previous_market.get("period", yesterday)
            else:
                window = "weekly" if market in DIRECT_GEO else "daily"
                period = (
                    f"{(today - timedelta(days=29)).isoformat()}..{today.isoformat()}"
                    if market in DIRECT_GEO
                    else yesterday
                )
            markets[market] = {"window": window, "period": period, "spots": merged}

            errors = [error for error in [direct_error, *rss_errors] if error]
            summary[market] = {
                "direct": len(direct),
                "supply": len(supplied),
                "rss": len(rss),
                "shown": len(merged),
                "preserved": preserved,
                "error": "; ".join(errors) if errors else None,
                "top": [
                    {
                        "no": candidate.get("no"),
                        "term": candidate.get("term"),
                        "relativeIndex": candidate.get("relativeIndex"),
                        "rank": candidate.get("rank"),
                    }
                    for candidate in merged
                ],
            }
    except RateLimited as error:
        print(
            f"external trending stopped; previous snapshot preserved: {error}",
            file=sys.stderr,
        )
        return 0

    # If every direct market failed and nothing would be shown, keep the
    # previous snapshot (and its updatedAt) untouched instead of stamping
    # a fresh-but-empty file that would defeat the 48h stale rule.
    if (
        all(summary[m]["error"] for m in DIRECT_GEO)
        and not any(summary[m]["shown"] for m in summary)
        and previous.get("meta", {}).get("updatedAt")
    ):
        print(
            "external trending: all direct markets failed; "
            "previous snapshot preserved",
            file=sys.stderr,
        )
        print(json.dumps(
            {"requests": trends.count,
             "elapsedSec": round(time.monotonic() - started, 2),
             "markets": summary}, ensure_ascii=False))
        return 0

    history["days"] = {
        day: history["days"][day] for day in sorted(history["days"])[-14:]
    }
    output = {
        "meta": {
            "updatedAt": datetime.now(KST).isoformat(timespec="seconds"),
            "asOf": today.isoformat(),
            "sources": [
                "Google Trends explore/multiline direct comparison",
                "external-trending-supply.json",
                "Google Trends RSS",
            ],
            "rule": (
                "External public search rankings only. No GA4, saves, clicks "
                "or any KTB internal data. Priority: direct Google Trends "
                "comparison > supplied external rows > RSS. Spots closed "
                "today are excluded. Home JS hides snapshots older than 48 hours."
            ),
        },
        "markets": markets,
    }
    data_dir = ROOT / "hub/data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / "external-trending.json").write_text(
        json.dumps(output, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    (data_dir / "external-trending-history.json").write_text(
        json.dumps(history, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "requests": trends.count,
                "elapsedSec": round(time.monotonic() - started, 2),
                "markets": summary,
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
