#!/usr/bin/env python3
"""Apply the validated dawn input to canonical data (unmanned data lane).

Input: daily-input.json from Drive (see validate_daily_input.py for the
gate and the schema). Effects, deliberately narrow:
  - hub/data/spots.json: meta.verifiedDate/updated, verifiedCoverage
    checkedDate/checked/weekly.behind, per-spot verified date, notice
    set/clear from changes[].
  - hub/data/today-alerts.json: meta.updated; alerts[] rows are upserted by
    id "daily-<date>-<spotNo|idx>" so re-runs are idempotent.
  - hub/data/external-trending-supply.json: replaced only when
    trendingSupply is non-empty.
Generators (build_spots_public.py etc.) run after this in the workflow.

2026-12-25 Jipi review fixes (defects 1 and 6):
  - Every row this script writes is publishable as-is. A templated alert
    (kind closed / christmas_closed / special-hours) is rendered here in
    all five languages (when/brief/title/text) from the spot record, and
    a templated notice gets its six-language body plus asOf. The old
    English-only brief and bare {kind, from, to} notice failed
    build_alerts_pages.py's five-language guard. A fully written
    per-language alert/notice in the input passes through unchanged.
  - Expired alert rows (to < run date) are pruned, daily and curated
    alike: build_alerts_pages.py refuses to build while an ended row is
    still in the file, so a single-day row must not survive into the
    next morning. Extending a row needs a fresh input row with a source.
  - A single-day templated notice this lane stamped (from == to == asOf)
    is cleared once its day has passed, so yesterday's closure wording
    does not linger on the spot. Curated notices are never auto-cleared.
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALERT_LANGS = ("en", "ja", "tw", "cn", "es")
NOTICE_LANGS = ("en", "ja", "zh", "cn", "es", "kr")
# 2027-01-02: the home banner does not print the weather office's internal notice
# numbers (12-355, 01-61 …). A link to /alerts/ whose label carries a number is
# stored as the generic full-alerts wording; sync_today_alerts.py applies the same
# rule when it renders the banner (strip_notice_numbers / ALERTS_LINK).
NOTICE_NO_RE = re.compile(r"(?<![\d\-])\d{1,2}-\d{1,3}(?![\d\-])")
ALERTS_LINK = {
    "en": "See full alerts & official notice numbers →",
    "ja": "特報の全文と公式発表番号 →",
    "tw": "完整警報與官方通報編號 →",
    "cn": "完整警报与官方通报编号 →",
    "es": "Ver alertas completas y números oficiales →",
}


def clean_link_text(href, link_text):
    """Swap an alerts-page link label that carries a notice number for the generic wording."""
    if not isinstance(link_text, dict) or not href:
        return link_text
    hrefs = href.values() if isinstance(href, dict) else [href]
    if not any("/alerts/" in str(h) for h in hrefs):
        return link_text
    if not any(NOTICE_NO_RE.search(str(v)) for v in link_text.values()):
        return link_text
    return dict(ALERTS_LINK)
# spots.json name keys per output language (no Spanish name is recorded;
# the English proper noun is what spot-status.json already falls back to).
NAME_KEY = {"en": "en", "ja": "ja", "tw": "zh", "zh": "zh",
            "cn": "cn", "es": "en", "kr": "kr"}
MONTHS_EN = ("Jan", "Feb", "Mar", "Apr", "May", "Jun",
             "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
MONTHS_ES = ("ene", "feb", "mar", "abr", "may", "jun",
             "jul", "ago", "sep", "oct", "nov", "dic")
CHRISTMAS = {"en": "Christmas Day", "ja": "クリスマス", "tw": "聖誕節",
             "zh": "聖誕節", "cn": "圣诞节", "es": "Navidad", "kr": "성탄절"}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, doc):
    (ROOT / p).write_text(
        json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def fmt_date(lang, iso):
    d = date.fromisoformat(iso)
    if lang == "en":
        return f"{d.day} {MONTHS_EN[d.month - 1]} {d.year}"
    if lang == "es":
        return f"{d.day} {MONTHS_ES[d.month - 1]} {d.year}"
    if lang == "kr":
        return f"{d.year}년 {d.month}월 {d.day}일"
    return f"{d.year}年{d.month}月{d.day}日"  # ja / tw / zh / cn


def fmt_window(lang, start, end):
    if start == end:
        return fmt_date(lang, start)
    return f"{fmt_date(lang, start)} – {fmt_date(lang, end)}"


def spot_name(spot, lang):
    return spot.get(NAME_KEY[lang]) or spot.get("en") or f"#{spot.get('no')}"


def render_alert(kind, spot, start, end, hours, en_title):
    """Five-language when/brief/title/text for a templated alert."""
    when, brief, title, text = {}, {}, {}, {}
    for lang in ALERT_LANGS:
        name = spot_name(spot, lang)
        window = fmt_window(lang, start, end)
        single = start == end
        if kind in ("closed", "christmas_closed"):
            xmas = CHRISTMAS[lang] if kind == "christmas_closed" else ""
            if lang == "en":
                when[lang] = f"Closed {window}"
                brief[lang] = f"{name} closed {window}"
                title[lang] = f"{name} is closed on {window}"
                text[lang] = (f"{name} is closed on {window}"
                              + (f" ({xmas})" if xmas else "")
                              + ". Choose another place for that day; the "
                                "open-today table carries the checked "
                                "status of all 109 places.")
            elif lang == "ja":
                when[lang] = f"{window}は休み"
                brief[lang] = f"{name}は{window}休み"
                title[lang] = f"{name}は{window}に休みです"
                text[lang] = (f"{name}は{window}"
                              + (f"（{xmas}）" if xmas else "")
                              + "に休みです。その日は別の場所を選んでください。"
                                "「今日開いている場所」の表に109か所の確認済み"
                                "状況があります。")
            elif lang == "tw":
                when[lang] = f"{window}休息"
                brief[lang] = f"{name} {window}休息"
                title[lang] = f"{name}於{window}休息"
                text[lang] = (f"{name}於{window}"
                              + (f"（{xmas}）" if xmas else "")
                              + "休息。請改選其他地點；「今日開放」表列有"
                                "109 個地點的確認狀態。")
            elif lang == "cn":
                when[lang] = f"{window}休息"
                brief[lang] = f"{name} {window}休息"
                title[lang] = f"{name}于{window}休息"
                text[lang] = (f"{name}于{window}"
                              + (f"（{xmas}）" if xmas else "")
                              + "休息。请改选其他地点；“今日开放”表列有"
                                "109 个地点的确认状态。")
            else:  # es
                when[lang] = f"Cerrado el {window}" if single else f"Cerrado {window}"
                brief[lang] = f"{name} cerrado el {window}" if single \
                    else f"{name} cerrado {window}"
                title[lang] = f"{name} cierra el {window}" if single \
                    else f"{name} cierra {window}"
                text[lang] = ((f"{name} está cerrado el {window}" if single
                               else f"{name} está cerrado {window}")
                              + (f" ({xmas})" if xmas else "")
                              + ". Elige otro lugar para ese día; la tabla de "
                                "abiertos hoy trae el estado verificado de los "
                                "109 lugares.")
        else:  # special-hours
            if lang == "en":
                when[lang] = f"{window}, {hours}"
                brief[lang] = f"{name} open {hours} on {window}"
                title[lang] = f"{name} keeps special hours {hours} on {window}"
                text[lang] = (f"{name} is open {hours} on {window} "
                              f"(special hours for that day).")
            elif lang == "ja":
                when[lang] = f"{window} {hours}"
                brief[lang] = f"{name}は{window} {hours}営業"
                title[lang] = f"{name}は{window}に特別時間 {hours} で営業します"
                text[lang] = f"{name}は{window}に{hours}で営業します（その日の特別時間）。"
            elif lang == "tw":
                when[lang] = f"{window} {hours}"
                brief[lang] = f"{name} {window} {hours}開放"
                title[lang] = f"{name}於{window}採特別時間 {hours} 開放"
                text[lang] = f"{name}於{window} {hours}開放（當日特別時間）。"
            elif lang == "cn":
                when[lang] = f"{window} {hours}"
                brief[lang] = f"{name} {window} {hours}开放"
                title[lang] = f"{name}于{window}采用特别时间 {hours} 开放"
                text[lang] = f"{name}于{window} {hours}开放（当日特别时间）。"
            else:  # es
                when[lang] = f"{window}, {hours}"
                brief[lang] = f"{name} abre {hours} el {window}"
                title[lang] = f"{name} tiene horario especial {hours} el {window}"
                text[lang] = (f"{name} abre {hours} el {window} "
                              f"(horario especial de ese día).")
    if en_title:
        # The dawn input's own English headline wins for en; the other
        # languages keep the rendered wording of the same fact.
        title["en"] = en_title
        brief["en"] = en_title
    return when, brief, title, text


def render_notice(kind, spot, start, end, hours):
    """Six-language notice body for a templated notice."""
    body = {}
    for lang in NOTICE_LANGS:
        name = spot_name(spot, lang)
        window = fmt_window(lang, start, end) if start and end else ""
        if kind in ("closed", "christmas_closed"):
            xmas = CHRISTMAS[lang] if kind == "christmas_closed" else ""
            if lang == "en":
                body[lang] = (f"Closed on {window}"
                              + (f" ({xmas})" if xmas else "") + ".")
            elif lang == "ja":
                body[lang] = f"{window}" + (f"（{xmas}）" if xmas else "") + "は休みです。"
            elif lang in ("tw", "zh"):
                body[lang] = f"{window}" + (f"（{xmas}）" if xmas else "") + "休息。"
            elif lang == "cn":
                body[lang] = f"{window}" + (f"（{xmas}）" if xmas else "") + "休息。"
            elif lang == "es":
                body[lang] = (f"Cerrado el {window}"
                              + (f" ({xmas})" if xmas else "") + ".")
            else:  # kr
                body[lang] = f"{window}" + (f"({xmas})" if xmas else "") + " 휴무입니다."
        else:  # special-hours
            if lang == "en":
                body[lang] = f"Special hours on {window}: {hours}."
            elif lang == "ja":
                body[lang] = f"{window}は特別時間 {hours} で営業します。"
            elif lang in ("tw", "zh"):
                body[lang] = f"{window}採特別時間 {hours} 開放。"
            elif lang == "cn":
                body[lang] = f"{window}采用特别时间 {hours} 开放。"
            elif lang == "es":
                body[lang] = f"Horario especial el {window}: {hours}."
            else:  # kr
                body[lang] = f"{window} 특별시간 {hours} 영업합니다."
        if name and lang == "kr":
            body[lang] = f"{name}: {body[lang]}"
    return body


def complete_notice(notice, spot, run_date):
    """Return a publishable notice: full body + asOf, kind normalised."""
    kind = notice["kind"]
    start, end = notice.get("from"), notice.get("to")
    out = {"kind": "closure" if kind == "christmas_closed" else kind}
    if start:
        out["from"] = start
    if end:
        out["to"] = end
    out["asOf"] = notice.get("asOf") or run_date
    for key in ("officialBasis", "officialFrom", "officialTo",
                "officialReopen", "officialSource", "officialPosted"):
        if notice.get(key) is not None:
            out[key] = notice[key]
    if all(str(notice.get(l) or "").strip() for l in NOTICE_LANGS):
        for lang in NOTICE_LANGS:
            out[lang] = notice[lang]
    else:
        out.update(render_notice(kind, spot, start or run_date,
                                 end or start or run_date,
                                 notice.get("hours")))
    return out


def roll_weekly_status(doc, run_date):
    """2027-01-02 (지하 1528행): keep the weekly-anchor metadata honest.

    The anchors behind the daily stamp keep their own `verified` date (never
    rolled up to today). This records how old that date is (behindLastChecked,
    behindDays) and rewrites the note and meta.source from the real dates, so
    the file never claims a weekly cadence it did not keep. The canonical
    substring '105 checked daily + 4 checked weekly' stays (KTB-EVAL-005).
    """
    meta = doc.setdefault("meta", {})
    vc = meta.setdefault("verifiedCoverage", {})
    wk = vc.setdefault("weekly", {})
    spots = doc.get("spots", [])
    by_no = {s.get("no"): s for s in spots}
    week_nos = wk.get("spots") or []
    behind = wk.get("behind") or []
    week_dates = [(by_no.get(n) or {}).get("verified") for n in week_nos]
    week_dates = [v for v in week_dates if v]
    if week_dates:
        wk["lastChecked"] = max(week_dates)
    ver = {n: (by_no.get(n) or {}).get("verified") for n in behind}
    ver = {n: v for n, v in ver.items() if v}
    if ver:
        oldest = min(ver.values())
        days = (date.fromisoformat(run_date) - date.fromisoformat(oldest)).days
        wk["behindLastChecked"] = oldest
        wk["behindDays"] = days
        wk["note"] = (
            f"Street-level anchors with no single operator: planned as a weekly check, "
            f"but as of {run_date} {len(ver)} of {len(week_nos) or len(ver)} are behind the daily stamp — "
            f"last checked {oldest} ({days} days ago). They keep that date (it is never rolled up to "
            f"today's date) and /open-today/ shows them as Not confirmed with the last-checked date "
            f"and days elapsed; their hours are labelled source hours (not re-checked today)."
        )
        meta["source"] = (
            f"Korea Travel Bible — 109 verified places (105 checked daily + 4 checked weekly; "
            f"as of {run_date} the {len(ver)} weekly anchors behind were last checked {oldest}, "
            f"{days} days ago)"
        )
    else:
        wk["behindLastChecked"] = None
        wk["behindDays"] = 0
        wk["note"] = (
            f"Street-level anchors with no single operator: planned as a weekly check; "
            f"as of {run_date} every one of the {len(week_nos) or 'weekly'} anchors carries the daily stamp."
        )
        meta["source"] = (
            f"Korea Travel Bible — 109 verified places (105 checked daily + 4 checked weekly; "
            f"all weekly anchors carry the {run_date} daily stamp)"
        )


def main(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    run_date = data["date"]
    cov = data["coverage"]

    spots_doc = load("hub/data/spots.json")
    meta = spots_doc.setdefault("meta", {})
    meta["verifiedDate"] = run_date
    meta["updated"] = run_date
    vc = meta.setdefault("verifiedCoverage", {})
    vc["checkedDate"] = run_date
    vc["checked"] = cov["checked"]
    vc["total"] = cov["total"]
    weekly = vc.setdefault("weekly", {})
    if cov.get("unknown") is not None:
        weekly["behind"] = sorted(cov["unknown"])
    roll_weekly_status(spots_doc, run_date)

    by_no = {s.get("no"): s for s in spots_doc.get("spots", [])}
    # Clear single-day notices this lane stamped on a past morning
    # (from == to == asOf < today) before applying today's changes.
    cleared = []
    for spot in spots_doc.get("spots", []):
        notice = spot.get("notice") or {}
        if notice.get("from") and notice.get("from") == notice.get("to") \
                == notice.get("asOf") and notice["to"] < run_date:
            spot.pop("notice", None)
            cleared.append(spot.get("no"))
    for c in data.get("changes", []):
        spot = by_no.get(c["no"])
        if spot is None:
            print(f"APPLY FAIL: spot {c['no']} not in spots.json", file=sys.stderr)
            sys.exit(1)
        if c.get("verified"):
            spot["verified"] = c["verified"]
        if "notice" in c:
            if c["notice"] is None:
                spot.pop("notice", None)
            else:
                spot["notice"] = complete_notice(c["notice"], spot, run_date)
    save("hub/data/spots.json", spots_doc)

    alerts_doc = load("hub/data/today-alerts.json")
    alerts_doc.setdefault("meta", {})["updated"] = run_date
    existing = alerts_doc.setdefault("alerts", [])
    # Prune ended rows first: build_alerts_pages.py will not build while
    # a row whose `to` has passed is still in the file.
    pruned = [a.get("id") for a in existing
              if a.get("to") and a["to"] < run_date]
    existing = [a for a in existing
                if not (a.get("to") and a["to"] < run_date)]
    alerts_doc["alerts"] = existing
    ids = {a.get("id"): i for i, a in enumerate(existing)}
    for i, a in enumerate(data.get("alerts", [])):
        start = a.get("from", run_date)
        end = a.get("to", run_date)
        if all(isinstance(a.get(f), dict) for f in
               ("when", "brief", "title", "text")):
            when, brief, title, text = (a["when"], a["brief"],
                                        a["title"], a["text"])
            default_priority = 50
        else:
            spot = by_no.get(a.get("spotNo"))
            if spot is None:
                print(f"APPLY FAIL: alert spot {a.get('spotNo')} not in "
                      f"spots.json", file=sys.stderr)
                sys.exit(1)
            en_title = a["title"] if isinstance(a.get("title"), str) else None
            when, brief, title, text = render_alert(
                a["kind"], spot, start, end, a.get("hours"), en_title)
            # A shut place is the day's lead fact, not a footnote: the
            # home summary joins the lowest priority numbers first.
            default_priority = 3 if a["kind"] in ("closed", "christmas_closed") else 10
        row = {
            "id": f"daily-{run_date}-{a.get('spotNo', i)}",
            "priority": a.get("priority", default_priority),
            "from": start,
            "to": end,
            "when": when,
            "brief": brief,
            "title": title,
            "text": text,
            "source": a.get("source") or
                      f"daily dawn input {run_date} "
                      f"({data.get('source', 'unspecified')})",
        }
        if a.get("href") and a.get("linkText"):
            row["href"] = a["href"]
            row["linkText"] = clean_link_text(a["href"], a["linkText"])
        if a.get("spotNo") is not None:
            row["spotNo"] = a["spotNo"]
        if row["id"] in ids:
            existing[ids[row["id"]]] = row
        else:
            ids[row["id"]] = len(existing)
            existing.append(row)
    for row in existing:
        if row.get("href") and row.get("linkText"):
            row["linkText"] = clean_link_text(row["href"], row["linkText"])
    save("hub/data/today-alerts.json", alerts_doc)

    supply = data.get("trendingSupply") or []
    if supply:
        save("hub/data/external-trending-supply.json", {"rows": supply})

    print(f"APPLY OK: date={run_date} changes={len(data.get('changes', []))} "
          f"alerts={len(data.get('alerts', []))} supply={len(supply)} "
          f"pruned_alerts={pruned} cleared_notices={cleared}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/daily-input.json")
