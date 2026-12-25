#!/usr/bin/env python3
"""Validator for the daily dawn input (no third-party deps).

Gate rules — any failure exits 1 and the workflow commits nothing:
  1. JSON parses, required keys present, no unknown top-level keys.
  2. date == today in Asia/Seoul (or KTB_DAILY_DATE override for dispatch).
  3. coverage.total == 109, 0 <= checked <= 109, unknown spot numbers valid.
  4. Every change/alert spot number in 1..109, no duplicates in changes.
  5. No forbidden wording anywhere in string values (old paid/lock copy).
  6. String length caps so a corrupt input cannot bloat pages.
  7. Publishable completeness (2026-12-25 Jipi review, defects 1 and 6):
     an alert/notice is either FULLY written in every language, or a
     structured template kind that apply_daily_input.py can render in
     every language from the spot record. A half-written row (e.g. an
     English-only brief, or a notice that is only {kind, from, to} with
     an unknown kind) is rejected here instead of failing later in
     build_alerts_pages.py's five-language guard.

Input schema
------------
{
  "date": "2026-12-25",
  "source": "haepi-canonical",
  "coverage": {"checked": 105, "total": 109, "unknown": [23, 29, 52, 76]},
  "changes": [
    {"no": 53, "verified": "2026-12-25",
     "notice": {"kind": "christmas_closed",
                "from": "2026-12-25", "to": "2026-12-25"}}
    // or a full notice: {"kind": "closure", "from": ..., "to": ...,
    //   "asOf": "2026-12-25", "en": ..., "ja": ..., "zh": ...,
    //   "cn": ..., "es": ..., "kr": ...}
    // or "notice": null to clear the spot's notice.
  ],
  "alerts": [
    {"spotNo": 53, "kind": "christmas_closed",
     "from": "2026-12-25", "to": "2026-12-25",
     "title": "Jinju-jip closed on Christmas Day (1 of 109)"}
    // or a full alert: {"spotNo": 53, "from": ..., "to": ...,
    //   "priority": 3, "when": {en,ja,tw,cn,es}, "brief": {...},
    //   "title": {...}, "text": {...},
    //   "href": {...}, "linkText": {...}, "source": "..."}
  ],
  "trendingSupply": []
}

Template kinds apply can render without supplied prose:
  closed / christmas_closed  spot is shut for the from..to window
  special-hours              spot keeps special hours; "hours" required,
                             e.g. "11:00-20:00"
Any other kind must carry the full per-language body.
"""
import json
import os
import re
import sys
from datetime import date, datetime, timedelta, timezone

FORBIDDEN = ["무료 9곳", "잠금 100", "101+8", "$1.99", "$4.99", "$12.99", "$14.99"]
KST = timezone(timedelta(hours=9))
ALERT_LANGS = ("en", "ja", "tw", "cn", "es")
NOTICE_LANGS = ("en", "ja", "zh", "cn", "es", "kr")
TEMPLATE_KINDS = {"closed", "christmas_closed", "special-hours"}
HOURS_RE = re.compile(r"^\d{1,2}:\d{2}\s*[-–—~]\s*\d{1,2}:\d{2}$")


def fail(msg):
    print(f"VALIDATE FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def walk_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from walk_strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from walk_strings(v)


def parse_date(value, what):
    if not isinstance(value, str):
        fail(f"{what} is not a date string: {value!r}")
    try:
        return date.fromisoformat(value)
    except ValueError:
        fail(f"{what} is not YYYY-MM-DD: {value!r}")


def is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def check_lang_dict(value, langs, what):
    """True if value is a complete per-language dict; fail if partial."""
    if value is None:
        return False
    if not isinstance(value, dict):
        fail(f"{what} must be an object keyed by language: {value!r}")
    extra = set(value) - set(langs)
    if extra:
        fail(f"{what} has unknown languages: {sorted(extra)}")
    missing = [l for l in langs if not str(value.get(l) or "").strip()]
    if missing and len(missing) < len(langs):
        fail(f"{what} is missing languages: {', '.join(missing)}")
    return not missing


def check_window(obj, run_date, what, default_to_run_date=True):
    start = parse_date(obj.get("from", run_date.isoformat()), f"{what}.from") \
        if (default_to_run_date or obj.get("from")) else None
    end = parse_date(obj.get("to", run_date.isoformat()), f"{what}.to") \
        if (default_to_run_date or obj.get("to")) else None
    if start and end and start > end:
        fail(f"{what} runs from {start} to {end}")
    return start, end


def check_notice(notice, run_date, what):
    if notice is None:
        return
    if not isinstance(notice, dict):
        fail(f"{what} must be an object or null")
    allowed = {"kind", "from", "to", "asOf", "hours",
               "officialBasis", "officialFrom", "officialTo",
               "officialReopen", "officialSource", "officialPosted"} \
        | set(NOTICE_LANGS)
    extra = set(notice) - allowed
    if extra:
        fail(f"{what} has unknown keys: {sorted(extra)}")
    kind = notice.get("kind")
    if not isinstance(kind, str) or not kind.strip():
        fail(f"{what}.kind is required")
    check_window(notice, run_date, what, default_to_run_date=False)
    if notice.get("asOf") is not None:
        as_of = parse_date(notice["asOf"], f"{what}.asOf")
        if as_of > run_date:
            fail(f"{what}.asOf {as_of} is after the run date {run_date}")
    body = {l: notice.get(l) for l in NOTICE_LANGS if notice.get(l)}
    complete = check_lang_dict(body or None, NOTICE_LANGS, f"{what} body")
    if complete:
        return
    if kind not in TEMPLATE_KINDS:
        fail(f"{what}: kind {kind!r} has no template, so the notice must "
             f"carry a full body in {', '.join(NOTICE_LANGS)}")
    if kind == "special-hours" and not HOURS_RE.match(str(notice.get("hours") or "")):
        fail(f"{what}: special-hours needs hours like '11:00-20:00'")


def check_alert(alert, run_date, what):
    if not isinstance(alert, dict):
        fail(f"{what} must be an object")
    allowed = {"spotNo", "kind", "from", "to", "priority", "title",
               "when", "brief", "text", "href", "linkText", "source", "hours"}
    extra = set(alert) - allowed
    if extra:
        fail(f"{what} has unknown keys: {sorted(extra)}")
    spot_no = alert.get("spotNo")
    if spot_no is not None and not (is_int(spot_no) and 1 <= spot_no <= 109):
        fail(f"{what}.spotNo out of range: {spot_no!r}")
    _, end = check_window(alert, run_date, what)
    if end < run_date:
        fail(f"{what} already ended on {end}; expired alerts are pruned, "
             f"not re-supplied")
    priority = alert.get("priority")
    if priority is not None and not (is_int(priority) and -10 <= priority <= 100):
        fail(f"{what}.priority out of range: {priority!r}")
    if ("href" in alert) != ("linkText" in alert):
        fail(f"{what}: href and linkText must come together")
    if "href" in alert:
        if not check_lang_dict(alert["href"], ALERT_LANGS, f"{what}.href"):
            fail(f"{what}.href must cover {', '.join(ALERT_LANGS)}")
        if not check_lang_dict(alert["linkText"], ALERT_LANGS, f"{what}.linkText"):
            fail(f"{what}.linkText must cover {', '.join(ALERT_LANGS)}")
        for lang, href in alert["href"].items():
            if not str(href).startswith("/"):
                fail(f"{what}.href.{lang} must be a site path: {href!r}")

    title = alert.get("title")
    if isinstance(title, str) and len(title) > 300:
        fail(f"{what}.title too long")
    full_fields = []
    for field in ("when", "brief", "title", "text"):
        value = alert.get(field)
        if isinstance(value, dict):
            full_fields.append(
                check_lang_dict(value, ALERT_LANGS, f"{what}.{field}"))
        else:
            full_fields.append(False)
    if all(full_fields):
        return
    kind = alert.get("kind")
    if kind not in TEMPLATE_KINDS:
        fail(f"{what}: without a full when/brief/title/text in "
             f"{', '.join(ALERT_LANGS)}, kind must be one of "
             f"{sorted(TEMPLATE_KINDS)} (got {kind!r})")
    if spot_no is None:
        fail(f"{what}: a templated alert needs spotNo to name the place "
             f"in every language")
    if kind == "special-hours" and not HOURS_RE.match(str(alert.get("hours") or "")):
        fail(f"{what}: special-hours needs hours like '11:00-20:00'")
    if title is not None and not isinstance(title, str):
        fail(f"{what}: a templated alert's title is one English string "
             f"or a full per-language object")


def main(path):
    try:
        data = json.loads(open(path, encoding="utf-8").read())
    except Exception as e:
        fail(f"unparseable JSON: {e}")
    if not isinstance(data, dict):
        fail("top level must be an object")
    allowed = {"date", "source", "coverage", "changes", "alerts", "trendingSupply"}
    extra = set(data) - allowed
    if extra:
        fail(f"unknown top-level keys: {sorted(extra)}")
    for k in ("date", "coverage", "changes", "alerts"):
        if k not in data:
            fail(f"missing {k}")
    today = os.environ.get("KTB_DAILY_DATE") or datetime.now(KST).date().isoformat()
    if data["date"] != today:
        fail(f"date {data['date']} != run date {today}")
    run_date = parse_date(data["date"], "date")

    cov = data["coverage"]
    if not isinstance(cov, dict) or cov.get("total") != 109 \
            or not (is_int(cov.get("checked")) and 0 <= cov["checked"] <= 109):
        fail(f"coverage invalid: {cov}")
    unknown = cov.get("unknown", [])
    if not isinstance(unknown, list) or len(set(unknown)) != len(unknown):
        fail(f"coverage.unknown must be a list without duplicates: {unknown!r}")
    for no in unknown:
        if not (is_int(no) and 1 <= no <= 109):
            fail(f"unknown spot out of range: {no}")
    if cov["checked"] + len(unknown) > 109:
        fail(f"coverage checked {cov['checked']} + unknown {len(unknown)} > 109")

    if not isinstance(data["changes"], list) or not isinstance(data["alerts"], list):
        fail("changes and alerts must be lists")
    seen = set()
    for c in data["changes"]:
        if not isinstance(c, dict):
            fail(f"change must be an object: {c!r}")
        extra = set(c) - {"no", "verified", "notice"}
        if extra:
            fail(f"change has unknown keys: {sorted(extra)}")
        no = c.get("no")
        if not (is_int(no) and 1 <= no <= 109):
            fail(f"change spot out of range: {c}")
        if no in seen:
            fail(f"duplicate change for spot {no}")
        seen.add(no)
        if c.get("verified") is not None:
            verified = parse_date(c["verified"], f"change #{no}.verified")
            if verified > run_date:
                fail(f"change #{no}.verified {verified} is after {run_date}")
        if "notice" in c:
            check_notice(c["notice"], run_date, f"change #{no}.notice")
    for i, a in enumerate(data["alerts"]):
        check_alert(a, run_date, f"alerts[{i}]")

    supply = data.get("trendingSupply") or []
    if not isinstance(supply, list) or len(supply) > 500 \
            or not all(isinstance(r, dict) for r in supply):
        fail("trendingSupply must be a list of at most 500 row objects")

    for s in walk_strings(data):
        if len(s) > 2000:
            fail("string value too long")
        for bad in FORBIDDEN:
            if bad in s:
                fail(f"forbidden wording: {bad}")
    print(f"VALIDATE OK: date={data['date']} checked={cov['checked']}/109 "
          f"changes={len(data['changes'])} alerts={len(data['alerts'])}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/daily-input.json")
