# -*- coding: utf-8 -*-
"""Facts behind /tools/locker-fit/ — Seoul Metro's T-Locker (또타라커) and the
staffed T-Luggage counter, read from the operators' own pages on 2026-12-09.

Sources
  Seoul Metropolitan Government, "Subway Storage Facilities" (English edition):
    - T-Locker sizes W x D x H: S 50x30x60, M 50x45x60, L 50x90x60 cm
    - T-Locker base rate, first 4 hours: S 2,200 / M 3,300 / L 4,400 (weekday),
      S 3,100 / M 4,600 / L 6,100 (weekend and holidays); extra per hour
      S 500 / M 800 / L 1,000
    - T-Locker hours: 5 AM - 12 AM every day; nothing can be stored or
      collected outside them
    - T-Luggage counter: six stations, S ~20 in 3,000/4,000, M 20-23 in
      4,000/6,000, L 23-27 in 6,000/9,000, XL 27 in+ 9,000/13,000, +1,000 an hour
  Seoul Metro press release, 7 September 2026: from August 2026 every locker
    station reads a QR code and opens a web page — no app, no sign-up. The
    T-Locker app itself is Korean only (Seoul city page).
  Seoul Metro locker location data (30 September 2026): station counts of
    boxes and large boxes.
  Operator terms (서울도시철도엔지니어링): 5 days maximum, 30 kg, the prohibited
    items, compensation capped at 100,000 won, call centre 06:00-24:00.

Hours: the 01:00 figure the brief asks about belongs to T-Storage (monthly
storage units: 5 AM - 1 AM on weekdays), not to T-Locker. T-Locker itself is
05:00-24:00 every day on the city's own page, so this page uses that.
"""

# (code, width, depth, height) in cm — the locker's inside
LOCKERS = [
    ("S", 50, 30, 60),
    ("M", 50, 45, 60),
    ("L", 50, 90, 60),
]

# base fee, first 4 hours (weekday, weekend) and the fee for each extra hour
FEES = {
    "S": {"weekday": 2200, "weekend": 3100, "extra": 500},
    "M": {"weekday": 3300, "weekend": 4600, "extra": 800},
    "L": {"weekday": 4400, "weekend": 6100, "extra": 1000},
}
BASE_HOURS = 4

# typical outside size of a suitcase, wheels and handle included (H x W x D),
# in inches and cm. Brands differ by a few centimetres, so the page says so and
# lets the visitor type their own three numbers.
INCHES = [
    (20, 55, 36, 23),
    (22, 58, 38, 25),
    (24, 65, 42, 27),
    (26, 68, 45, 29),
    (28, 75, 50, 31),
    (30, 78, 53, 33),
    (32, 83, 56, 36),
]

# T-Luggage, the staffed counter (inches of the case, base 4 h weekday/weekend)
TLUGGAGE = [
    ("S", "~20", 3000, 4000),
    ("M", "20-23", 4000, 6000),
    ("L", "23-27", 6000, 9000),
    ("XL", "27+", 9000, 13000),
]
TL_EXTRA = 1000

# big stations: banks of boxes and the number of large boxes there
# (Seoul Metro locker location data, 30 September 2026)
STATIONS = [
    ("Seoul Station", 5, 38),
    ("Hongik Univ.", 6, 60),
    ("Myeongdong", 4, 16),
    ("Euljiro 1-ga", 2, 10),
    ("Gangnam", 4, 12),
    ("Express Bus Terminal", 3, 10),
]


def judge(box, locker):
    """(fits, how, tight) for a box (w, d, h) against one locker.

    how is "stand" (upright, as you would wheel it), "lie" (on its back, the
    way a case over 60 cm has to go in) or "side" (any other rotation).
    tight is 1.0 when a side touches the wall exactly.
    """
    w, d, h = box
    W, D, H = locker[1], locker[2], locker[3]
    if w <= W and d <= D and h <= H:
        return True, "stand", max(w / float(W), d / float(D), h / float(H))
    if w <= W and h <= D and d <= H:
        return True, "lie", max(w / float(W), h / float(D), d / float(H))
    b, l = sorted(box), sorted([W, D, H])
    if all(b[i] <= l[i] for i in range(3)):
        return True, "side", max(b[i] / float(l[i]) for i in range(3))
    return False, None, None


def fits(box, locker):
    """Can a box of three sides go into the locker, turned any way round?"""
    return judge(box, locker)[0]


def smallest(box):
    """(code, how, tight) of the smallest locker that takes the box."""
    for code, w, d, h in LOCKERS:
        ok, how, tight = judge(box, (code, w, d, h))
        if ok:
            return code, how, tight
    return None, None, None


def blocked_by(box, locker):
    """The side that stops the box going in, as (cm, locker cm)."""
    b = sorted(box)
    l = sorted(locker[1:])
    for i in range(3):
        if b[i] > l[i]:
            return b[i], l[i]
    return None, None


def fee(size, weekend, hours):
    f = FEES[size]
    base = f["weekend"] if weekend else f["weekday"]
    extra_hours = max(0, hours - BASE_HOURS)
    return base + extra_hours * f["extra"], extra_hours


def tl_size_for_inch(inch):
    if inch <= 20:
        return "S"
    if inch <= 23:
        return "M"
    if inch <= 27:
        return "L"
    return "XL"


def tl_size_for_length(cm):
    """The counter measures the case by its size in inches; map a length."""
    if cm <= 56:
        return "S"
    if cm <= 62:
        return "M"
    if cm <= 72:
        return "L"
    return "XL"


def tl_fee(size, weekend, hours):
    base = dict((s, (w, e)) for s, _, w, e in TLUGGAGE)[size][1 if weekend else 0]
    return base + max(0, hours - BASE_HOURS) * TL_EXTRA


def verdict_code(code, tight, length=None):
    """s / m / l / ltight (a side touches the wall) / lbig (over 30 inches)."""
    if code is None:
        return "none"
    if tight is not None and tight >= 0.995:
        return code.lower() + "tight"
    if code == "L" and length is not None and length >= 78:
        return "lbig"
    return code.lower()


def won(n):
    return "\u20a9" + format(n, ",")
