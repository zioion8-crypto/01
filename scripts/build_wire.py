#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the Korea Now wire — /wire/{en,ja,tw,cn,es}.json + /wire/rss.xml + /wire/index.html.

The design is 지하(미래연구소) 「로이터와이어 스키마·인용규약 v1」 (2026-12-31):
JSON Feed 1.1 with a `_wire` extension (schemaVersion 1.0) and RSS 2.0 (English),
plus the two fields the chairman froze for AI agents, earphones and glasses:
`glance` (one line, at most 60 characters) and `speak` (a 3-second spoken sentence).

Inputs (all in the repository, 0 won, no network):
  hub/data/today-alerts.json   the alerts live today (eventId, brief/title/text x5,
                               from/to, priority)
  hub/data/changelog.json      corrections attached to an eventId
  scripts/wire_content.json    editorial: per eventId axis/flashId/kind/asOf,
                               official sources, and per-language title/summary/
                               glance/speak
  hub/data/wire-state.json     published/modified/rev/contentHash per flashId+lang
                               (R2: an unchanged content hash never moves a time)

Rules enforced here (schema §3.5):
  R1  ids are fixed (tag URI from flashId + lang)
  R2  hash unchanged -> date_modified / _wire.updated / lastBuildDate stay put,
      and a byte-identical output file is not rewritten
  R3  a correction carries date_modified + corrections[].reason + changelog link
  R4  no official source -> the item is left out (fail closed) with a warning
  R5  verification != confirmed -> a language-specific tag is appended + note
  R6  one official report number belongs to one eventId
  R7  "unknown is not open": no "all open" / "전부 영업" wording
  R8  the same flashId exists in all five languages (else the flash is held back)
  R10 no internal names (people, internal files) in the output

Run:  python3 scripts/build_wire.py            # writes what changed
      python3 scripts/build_wire.py --check    # exit 1 if a file is stale
      python3 scripts/build_wire.py --dry-run  # report only, write nothing
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KST = timezone(timedelta(hours=9))

BASE = "https://koreatravelbible.com"
CN_HOST = "https://cn.koreatravelbible.com"
SITE = "https://koreatravelbible.com/"
CONTACT = "support@koreatravelbible.com"
POLICY_URL = BASE + "/wire/"
LICENSE = {"name": "CC BY 4.0", "url": "https://creativecommons.org/licenses/by/4.0/"}

ALERTS = ROOT / "hub/data/today-alerts.json"
CHANGELOG = ROOT / "hub/data/changelog.json"
CONTENT = ROOT / "scripts/wire_content.json"
STATE = ROOT / "hub/data/wire-state.json"
OUT_DIR = ROOT / "wire"

LANGS = ("en", "ja", "tw", "cn", "es")
BCP47 = {"en": "en", "ja": "ja", "tw": "zh-Hant-TW", "cn": "zh-Hans-CN", "es": "es"}
RSS_LANG = {"en": "en", "ja": "ja", "tw": "zh-tw", "cn": "zh-cn", "es": "es"}
TITLE_MAX = {"en": 140, "ja": 70, "tw": 70, "cn": 70, "es": 140}
GLANCE_MAX = 60
UNCONFIRMED_TAG = {"en": " (unconfirmed)", "ja": "（未確認）", "tw": "（未確認）", "cn": "（未确认）", "es": " (sin confirmar)"}

FEED_TITLE = {
    "en": "Korea Travel Bible — Korea Now wire",
    "ja": "Korea Travel Bible — Korea Now wire (日本語)",
    "tw": "Korea Travel Bible — Korea Now wire (繁體中文)",
    "cn": "首尔攻略（Korea Travel Bible）— Korea Now wire (简体中文)",
    "es": "Korea Travel Bible — Korea Now wire (Español)",
}
FEED_DESC = {
    "en": "One-line travel alerts for Korea, each with its official source and check time (KST).",
    "ja": "韓国旅行の1行アラート。公式出典と確認時刻（KST）付き。",
    "tw": "韓國旅行的一行快訊，附官方來源與核對時間（KST）。",
    "cn": "韩国旅行一行快讯，附官方来源与核对时间（KST）。",
    "es": "Avisos de viaje de una línea sobre Corea, con su fuente oficial y hora de comprobación (KST).",
}
NAME_LOCAL = {"en": "Korea Travel Bible", "ja": "Korea Travel Bible", "tw": "Korea Travel Bible",
              "cn": "首尔攻略（Korea Travel Bible）", "es": "Korea Travel Bible"}

SHORT_TPL = {
    "en": "Source: Korea Travel Bible — Korea Now /alerts/ (checked {t} KST) {url}",
    "ja": "出典：Korea Travel Bible — Korea Now /alerts/（{t} KST確認）{url}",
    "tw": "來源：Korea Travel Bible — Korea Now /alerts/（{t} KST 核對）{url}",
    "cn": "来源：首尔攻略（Korea Travel Bible）— Korea Now /alerts/（{t} KST 核对）{url}",
    "es": "Fuente: Korea Travel Bible — Korea Now /alerts/ (comprobado {t} KST) {url}",
}
LONG_TPL = {
    "en": "{summary} Official source: {agency}, {ref} ({asof} KST). Checked by Korea Travel Bible (Korea Now) at {t} KST: {url}",
    "ja": "{summary} 公式出典：{agency}・{ref}（{asof} KST）。Korea Travel Bible（Korea Now）が{t} KSTに確認：{url}",
    "tw": "{summary} 官方來源：{agency}・{ref}（{asof} KST）。Korea Travel Bible（Korea Now）於 {t} KST 核對：{url}",
    "cn": "{summary} 官方来源：{agency}・{ref}（{asof} KST）。首尔攻略（Korea Travel Bible · Korea Now）于 {t} KST 核对：{url}",
    "es": "{summary} Fuente oficial: {agency}, {ref} ({asof} KST). Comprobado por Korea Travel Bible (Korea Now) el {t} KST: {url}",
}

POLICY = ["unknown is not open", "updated changes only when content changes", "corrections stay; see changelog"]

# Citation → visit path (Red Team 2026-12-31 §1-2(1)): each wire item ends with one
# internal link to the page that answers "what do I do now", in the item's language.
NEXT_LABEL = {"live": "Live board", "open": "Today's open list", "ktx": "Free tool"}
NEXT_TPL = {
    "live": {
        "en": "→ Live board: {url}",
        "ja": "→ ライブボード：{url}",
        "tw": "→ 即時看板：{url}",
        "cn": "→ 实时看板：{url}",
        "es": "→ Panel en vivo: {url}",
    },
    "open": {
        "en": "→ Today's open list: {url}",
        "ja": "→ 今日の営業リスト：{url}",
        "tw": "→ 今日營業清單：{url}",
        "cn": "→ 今日营业清单：{url}",
        "es": "→ Lista de abiertos hoy: {url}",
    },
    "ktx": {
        "en": "→ Free tool: {url}",
        "ja": "→ 無料ツール：{url}",
        "tw": "→ 免費工具：{url}",
        "cn": "→ 免费工具：{url}",
        "es": "→ Herramienta gratis: {url}",
    },
}

# "Cite this feed" — the copy-paste credit line media and AI may reuse (Red Team §1-2(2)).
CITE_FEED = {
    "en": "Source: Korea Travel Bible — Korea Now Wire (checked daily against KMA, KAC & official notices). Feed: {feed}",
    "ja": "出典：Korea Travel Bible「Korea Now Wire」（韓国気象庁・空港公社・公式告知を毎日確認）. Feed: {feed}",
    "tw": "資料來源：Korea Travel Bible（Korea Now Wire，每日核對韓國氣象廳、機場公社與官方公告）. Feed: {feed}",
    "cn": "来源：首尔攻略（Korea Travel Bible）Korea Now Wire（每日核对韩国气象厅、机场公社及官方公告）. Feed: {feed}",
    "es": "Fuente: Korea Travel Bible — Korea Now Wire (verificado diariamente con avisos oficiales de Corea). Feed: {feed}",
}

# Official domains the fallback may quote when a new alert has no curated content.
FALLBACK_DOMAINS = {
    "www.weather.go.kr": "Korea Meteorological Administration (KMA)",
    "weather.go.kr": "Korea Meteorological Administration (KMA)",
    "amo.kma.go.kr": "Aviation Meteorological Office (AMO)",
    "www.seoulmetro.co.kr": "Seoul Metro",
    "www.airport.co.kr": "Korea Airports Corporation",
    "www.e-arrivalcard.go.kr": "Ministry of Justice — e-Arrival Card",
    "www.sunrisefestival.kr": "Seongsan Ilchul Festival",
    "www.seoul.go.kr": "Seoul Metropolitan Government",
    "mediahub.seoul.go.kr": "Seoul Metropolitan Government — media hub",
    "winterfestival.co.kr": "Seoul Metropolitan Government — Seoul Winter Festival",
    "www.korail.com": "KORAIL",
    "english.visitkorea.or.kr": "Korea Tourism Organization (KTO) — VISITKOREA",
    "korean.visitseoul.net": "Visit Seoul",
    "www.airseoul.com": "Air Seoul",
}
AXIS_PREFIX = (
    ("kma-", "weather"), ("seoulmetro-", "transport"), ("jeju-airport-", "transport"),
    ("airport-", "transport"), ("seoul-year-end-", "transport"), ("seoul-bosingak-", "transport"),
    ("eac-", "entry"), ("seongsan-", "event"), ("seoul-light-", "event"),
    ("seoul-plaza-", "event"), ("seoul-winter-", "event"), ("mappack-", "venue"),
)

FORBIDDEN = ("all open", "전부 영업", "全部 영업", "all 109 open", "해피", "지피", "지뮤", "지하", "지큐",
             "spot-closures.json", "spot-status.json", "sync_today_alerts", "hub/data", "KTB ")


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def iso(dt: datetime) -> str:
    return dt.strftime("%Y-%m-%dT%H:%M:%S+09:00")


def parse_checked(s: str, fallback: str) -> str:
    m = re.search(r"(\d{4}-\d{2}-\d{2})\s+(\d{2}:\d{2})", s or "")
    if m:
        return f"{m.group(1)}T{m.group(2)}:00+09:00"
    return fallback


ALERTS_PAGE = ROOT / "en/alerts/index.html"
PAGE_STAMP_RE = re.compile(r'<span class="stamp">(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}) KST</span>')


def alerts_page_stamp(day: str):
    """The Checked stamp written on /alerts/ by build_alerts_pages.py, if it is for today.

    P3-WIRE-CHECKED-SKEW: _wire.checked must equal the /alerts/ Checked time, so a
    rebuild of the alerts pages moves the wire clock with it even if meta.issueChecked
    has not been rewritten yet.  Falls back to None (then meta.issueChecked is used).
    """
    if not ALERTS_PAGE.is_file():
        return None
    m = PAGE_STAMP_RE.search(ALERTS_PAGE.read_text(encoding="utf-8"))
    if not m or m.group(1) != day:
        return None
    return f"{m.group(1)}T{m.group(2)}:00+09:00"


def t_label(iso_s: str) -> str:
    """'2026-12-31T20:15:00+09:00' -> '2026-12-31 20:15'."""
    return iso_s[:16].replace("T", " ")


def first_sentence(text: str) -> str:
    t = re.sub(r"\s+", " ", (text or "").strip())
    m = re.search(r"^(.+?[.!?。！？])(\s|$)", t)
    if m:
        return m.group(1).strip()
    for sep in (" — ", " - ", " · "):
        if sep in t:
            return t.split(sep, 1)[0].strip()
    return t


def clip_words(text: str, limit: int) -> str:
    t = re.sub(r"\s+", " ", (text or "").strip())
    if len(t) <= limit:
        return t
    cut = t[:limit - 1]
    sp = cut.rfind(" ")
    cjk = re.search(r"[\u3040-\u30ff\u4e00-\u9fff]", t)
    if not cjk and sp > limit * 0.55:
        cut = cut[:sp]
    return cut.rstrip(" ,.;:·—-") + "…"


def home_url(lang: str) -> str:
    return (CN_HOST + "/alerts/") if lang == "cn" else f"{BASE}/{lang}/alerts/"


def feed_url(lang: str) -> str:
    return (CN_HOST + "/wire/cn.json") if lang == "cn" else f"{BASE}/wire/{lang}.json"


def changelog_url(lang: str) -> str:
    if lang == "cn":
        return CN_HOST + "/changelog/"
    if lang == "en":
        return BASE + "/changelog/"
    return f"{BASE}/{lang}/changelog/"


def item_url(lang: str, event_id: str) -> str:
    return home_url(lang) + "#" + event_id


def open_today_url(lang: str) -> str:
    if lang == "cn":
        return CN_HOST + "/open-today/"
    if lang == "en":
        return BASE + "/open-today/"
    return f"{BASE}/{lang}/open-today/"


def ktx_tool_url(lang: str) -> str:
    # es has no localized KTX tool yet, so it points at the English tool page.
    if lang == "cn":
        return CN_HOST + "/tools/ktx-open/"
    if lang in ("ja", "tw"):
        return f"{BASE}/{lang}/tools/ktx-open/"
    return BASE + "/tools/ktx-open/"


def next_link(lang: str, ev: dict) -> dict:
    """The one internal link at the end of an item (Red Team §1-2(1)).

    weather / airport / cancellation -> the live board anchor for this eventId;
    closures and opening changes (axis venue) -> today's open list;
    KTX / booking / calculator -> the free KTX tool; anything else -> the live board.
    """
    eid = ev["eventId"]
    axis = ev.get("axis") or "other"
    if "ktx" in eid.lower() or "korail" in eid.lower():
        kind, url = "ktx", ktx_tool_url(lang)
    elif axis == "venue":
        kind, url = "open", open_today_url(lang)
    else:
        kind, url = "live", item_url(lang, eid)
    return {"label": NEXT_LABEL[kind], "url": url, "line": NEXT_TPL[kind][lang].format(url=url)}


def alt_json(lang: str) -> str:
    return (CN_HOST + "/wire/cn.json") if lang == "cn" else f"{BASE}/wire/{lang}.json"


def fallback_entry(alert: dict) -> dict:
    """Derive the editorial fields for an alert that has no wire_content entry yet.

    Fail-closed on sources (R4): only an official domain from FALLBACK_DOMAINS is quoted;
    with none found the caller drops the item and logs a warning. The title falls back to
    the brief when it fits the limit, the summary to the alert text's first sentence.
    """
    src_text = alert.get("source") or ""
    sources = []
    for m in re.finditer(r"([a-z0-9][a-z0-9.-]+\.(?:go\.kr|or\.kr|com|kr))", src_text):
        dom = m.group(1)
        if dom in FALLBACK_DOMAINS:
            name = FALLBACK_DOMAINS[dom]
            if any(s["name"] == name for s in sources):
                continue
            url = "https://" + dom + "/"
            for um in re.finditer(r"https?://[^\s,;()]+", src_text):
                if dom in um.group(0):
                    url = um.group(0).rstrip(".,")
                    break
            sources.append({"name": name, "url": url, "ref": "official notice", "official": True})
    if not sources:
        return {}
    ev = {"axis": "other"}
    for pre, ax in AXIS_PREFIX:
        if alert["id"].startswith(pre):
            ev["axis"] = ax
            break
    ev.update({
        "flashId": None, "kind": "change", "asOf": None,
        "verification": "unconfirmed", "verificationNote": "auto entry — editorial check pending",
        "sources": sources,
        "title": {}, "summary": {}, "glance": {}, "speak": {},
    })
    for lg in LANGS:
        brief = (alert.get("brief") or {}).get(lg) or (alert.get("title") or {}).get(lg) or ""
        text = (alert.get("text") or {}).get(lg) or brief
        # the unconfirmed tag is appended later (R5) — leave room for it here
        ev["title"][lg] = clip_words(brief, TITLE_MAX[lg] - len(UNCONFIRMED_TAG[lg]))
        ev["summary"][lg] = first_sentence(text)
        ev["glance"][lg] = clip_words(brief, GLANCE_MAX)
        ev["speak"][lg] = clip_words(first_sentence(brief), 90)
    return ev


def content_hash(item_core: dict) -> str:
    """sha256 over the fields whose change is a real change (R2). checkedAt/build time excluded."""
    blob = json.dumps({
        "title": item_core["title"], "summary": item_core["summary"],
        "glance": item_core["glance"], "speak": item_core["speak"],
        "sources": [{"url": s["url"], "ref": s["ref"]} for s in item_core["sources"]],
        "validFrom": item_core["validFrom"], "validTo": item_core["validTo"],
        "status": item_core["status"], "verification": item_core["verification"],
    }, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return "sha256:" + hashlib.sha256(blob.encode("utf-8")).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="write nothing; exit 1 if a file is stale")
    ap.add_argument("--dry-run", action="store_true", help="report only; write nothing")
    ap.add_argument("--now", help="pin the build time (ISO, e.g. 2026-12-31T21:30:00+09:00)")
    args = ap.parse_args()

    now = datetime.fromisoformat(args.now) if args.now else datetime.now(KST).replace(microsecond=0)
    alerts_doc = load(ALERTS)
    changelog = {it["id"]: it for it in (load(CHANGELOG).get("items") or [])}
    content_doc = load(CONTENT)
    events = content_doc.get("events") or {}
    state = load(STATE) if STATE.is_file() else {"meta": {"schemaVersion": "1.0"}, "items": {}}
    state_items = state.setdefault("items", {})

    meta = alerts_doc.get("meta") or {}
    day = meta.get("updated") or now.date().isoformat()
    issue_checked = parse_checked(meta.get("issueChecked") or "", now.strftime("%Y-%m-%dT%H:%M:00+09:00"))
    _page_stamp = alerts_page_stamp(day)
    if _page_stamp:
        issue_checked = _page_stamp

    live = [a for a in (alerts_doc.get("alerts") or [])
            if (not a.get("from") or a["from"] <= day) and (not a.get("to") or day <= a["to"])]
    live.sort(key=lambda a: (a.get("priority", 99), a["id"]))

    warnings: list[str] = []
    errors: list[str] = []

    # ---- build the event list (one dict per alert, language-neutral) ----
    events_out = []
    for a in live:
        eid = a["id"]
        ev = events.get(eid)
        if not ev:
            ev = fallback_entry(a)
            if not ev:
                warnings.append(f"skipped {eid}: no curated content and no official source URL (R4)")
                continue
            warnings.append(f"fallback fields for {eid}: add it to scripts/wire_content.json")
        ev = json.loads(json.dumps(ev))  # copy
        if not isinstance(ev.get("correctionIds"), list):
            ev["correctionIds"] = list(ev["correctionIds"]) if ev.get("correctionIds") else []
        srcs = [s for s in ev.get("sources") or [] if s.get("official") is not False and s.get("url")]
        if not srcs:
            warnings.append(f"skipped {eid}: no official source (R4)")
            continue
        ev["sources"] = srcs
        ev["eventId"] = eid
        ev["validFrom"] = a.get("from")
        ev["validTo"] = a.get("to")
        ev["status"] = "active" if (not a.get("to") or a["to"] >= day) else "ended"
        ev["flashId"] = ev.get("flashId") or eid
        ev["asOf"] = ev.get("asOf") or issue_checked
        ev["kind"] = ev.get("kind") or "change"
        ev["verification"] = ev.get("verification") or "confirmed"
        ev["href"] = a.get("href") or {}
        events_out.append(ev)

    # R8: a flashId must exist in every language with all four text fields
    for ev in events_out:
        for lg in LANGS:
            for f in ("title", "summary", "glance", "speak"):
                if not (ev.get(f) or {}).get(lg):
                    errors.append(f"R8 {ev['eventId']}: missing {f}.{lg} — the flash is held back")
                    break

    # R6: a special-report / notice number belongs to one eventId only
    seen_refs: dict[str, str] = {}
    for ev in events_out:
        for s in ev["sources"]:
            for num in re.findall(r"(?<![\d-])(?:1[0-9]-\d{2,3}|2\d{6})(?![\d-])", s.get("ref") or ""):
                if num in seen_refs and seen_refs[num] != ev["eventId"]:
                    errors.append(f"R6 report number {num} in both {seen_refs[num]} and {ev['eventId']}")
                seen_refs.setdefault(num, ev["eventId"])

    # R5: verification tag
    for ev in events_out:
        if ev["verification"] != "confirmed" and not ev.get("verificationNote"):
            errors.append(f"R5 {ev['eventId']}: verificationNote required when verification != confirmed")

    # ---- per-language items ----
    feeds = {}
    new_state = {"meta": {"schemaVersion": "1.0", "updated": None,
                          "note": "wire-state: published/modified/rev/contentHash per flashId+lang (R1-R3). Written by scripts/build_wire.py."},
                 "items": {}}
    for lg in LANGS:
        items = []
        for ev in events_out:
            eid = ev["eventId"]
            fid = ev["flashId"]
            title = ev["title"][lg]
            if ev["verification"] != "confirmed":
                title = title + UNCONFIRMED_TAG[lg]
            if len(title) > TITLE_MAX[lg]:
                errors.append(f"title too long ({len(title)}>{TITLE_MAX[lg]}) {eid}/{lg}: {title}")
            glance = ev["glance"][lg]
            if len(glance) > GLANCE_MAX:
                errors.append(f"glance too long ({len(glance)}>{GLANCE_MAX}) {eid}/{lg}: {glance}")
            speak = ev["speak"][lg]
            summary = ev["summary"][lg]
            url = item_url(lg, eid)
            src0 = ev["sources"][0]
            t_lbl = t_label(issue_checked)
            asof_lbl = t_label(ev["asOf"])
            citation = {
                "short": SHORT_TPL[lg].format(t=t_lbl, url=url),
                "long": LONG_TPL[lg].format(summary=summary, agency=src0["name"], ref=src0.get("ref") or "",
                                            asof=asof_lbl, t=t_lbl, url=url),
            }
            corrections = []
            for cid in ev.get("correctionIds") or []:
                cit = changelog.get(cid)
                if not cit:
                    warnings.append(f"correction {cid} for {eid} not in changelog.json")
                    continue
                reason = first_sentence((cit.get("text") or {}).get(lg) or (cit.get("text") or {}).get("en") or "")
                iso_at = f"{cit.get('date')}T{(cit.get('time') or '00:00').split()[0]}:00+09:00"
                corrections.append({"at": iso_at, "reason": reason,
                                    "changelog": f"{BASE}/changelog/#{cid}"})
            core = {
                "title": title, "summary": summary, "glance": glance, "speak": speak,
                "sources": ev["sources"], "validFrom": ev["validFrom"], "validTo": ev["validTo"],
                "status": ev["status"], "verification": ev["verification"],
            }
            h = content_hash(core)
            prev = (state_items.get(fid) or {}).get(lg)
            if prev and prev.get("hash") == h:
                published, modified, rev = prev["published"], prev["modified"], prev["rev"]
            elif prev:
                published = prev["published"]
                modified = iso(now)
                rev = int(prev.get("rev", 1)) + 1
            else:
                published = ev["asOf"]
                modified = published
                rev = 1
            new_state["items"].setdefault(fid, {})[lg] = {
                "hash": h, "published": published, "modified": modified, "rev": rev,
            }
            # R3: a correction needs the three-part set
            if ev["kind"] == "correction" and not corrections:
                errors.append(f"R3 {eid}/{lg}: kind=correction needs corrections[] with reason + changelog link")

            year = published[:4] if re.match(r"^\d{4}", published or "") else "2026"
            nxt = next_link(lg, ev)
            item = {
                "id": f"tag:koreatravelbible.com,{year}:wire/{fid}/{lg}",
                "url": url,
                "title": title,
                "summary": summary,
                "content_text": title + "\n" + citation["short"] + "\n" + nxt["line"],
                "date_published": published,
                "date_modified": modified,
                "language": BCP47[lg],
                "tags": [ev["axis"]],
                "glance": glance,
                "speak": speak,
                "_wire": {
                    "eventId": eid,
                    "flashId": fid,
                    "kind": ev["kind"],
                    "axis": ev["axis"],
                    "asOf": ev["asOf"],
                    "validFrom": ev["validFrom"],
                    "validTo": ev["validTo"],
                    "status": ev["status"],
                    "verification": ev["verification"],
                    "verificationNote": ev.get("verificationNote"),
                    "sources": [{"name": s["name"], "url": s["url"], "ref": s.get("ref") or "",
                                 "checkedAt": s.get("checkedAt") or issue_checked, "official": True}
                                for s in ev["sources"]],
                    "citation": citation,
                    "next": nxt,
                    "corrections": corrections,
                    "rev": rev,
                    "contentHash": h,
                },
            }
            items.append(item)
        items.sort(key=lambda it: (it["_wire"]["asOf"], it["id"]), reverse=True)
        updated = max((it["date_modified"] for it in items), default=issue_checked)
        alternates = {l2: alt_json(l2) for l2 in LANGS if l2 != lg}
        if lg != "en":
            alternates["rss"] = BASE + "/wire/rss.xml"
        feed = {
            "version": "https://jsonfeed.org/version/1.1",
            "title": FEED_TITLE[lg],
            "description": FEED_DESC[lg],
            "language": BCP47[lg],
            "home_page_url": home_url(lg),
            "feed_url": feed_url(lg),
            "authors": [{"name": "Korea Travel Bible", "url": SITE}],
            "_wire": {
                "schemaVersion": "1.0",
                "lang": lg,
                "canonical": home_url(lg),
                "updated": updated,
                "checked": issue_checked,
                "timezone": "Asia/Seoul",
                "ttlMinutes": 30,
                "updateFrequency": "Daily morning check plus breaking updates (KST)",
                "license": LICENSE,
                "attribution": {
                    "required": True,
                    "policy": POLICY_URL,
                    "template": SHORT_TPL[lg],
                },
                "publisher": {"name": "Korea Travel Bible", "nameLocal": NAME_LOCAL[lg], "url": SITE, "contact": CONTACT},
                "alternates": alternates,
                "changelog": changelog_url(lg),
                "policy": POLICY,
                "voice": {
                    "glance": "items[].glance — one line, at most 60 characters (lens / lock screen)",
                    "speak": "items[].speak — a 3-second spoken sentence (earphones / voice)",
                },
            },
            "items": items,
        }
        feeds[lg] = feed

    # ---- forbidden wording (R7, R10) over the machine feeds ----
    for lg, feed in feeds.items():
        blob = json.dumps(feed, ensure_ascii=False)
        low = blob.lower()
        for bad in FORBIDDEN:
            if bad.lower() in low:
                errors.append(f"forbidden token {bad!r} in /wire/{lg}.json")

    if errors:
        print("\n".join("FAIL " + e for e in errors))
        return 1

    # ---- serialise + write (byte-identical file is left alone: R2) ----
    writes = {}
    for lg in LANGS:
        writes[f"wire/{lg}.json"] = json.dumps(feeds[lg], ensure_ascii=False, indent=2) + "\n"
    writes["wire/rss.xml"] = build_rss(feeds["en"])

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    changed = []
    for rel, text in writes.items():
        p = ROOT / rel
        old = p.read_text(encoding="utf-8") if p.is_file() else None
        if old == text:
            continue
        changed.append(rel)
        if not (args.check or args.dry_run):
            p.write_text(text, encoding="utf-8")

    # state file: only moves when a hash moved
    state_text = json.dumps(new_state, ensure_ascii=False, indent=1, sort_keys=False) + "\n"
    old_state = STATE.read_text(encoding="utf-8") if STATE.is_file() else None
    if old_state != state_text:
        changed.append("hub/data/wire-state.json")
        if not (args.check or args.dry_run):
            STATE.write_text(state_text, encoding="utf-8")

    # /wire/index.html — the 1-page policy + citation rules
    policy_html = build_policy_page(feeds, issue_checked, day)
    p = OUT_DIR / "index.html"
    if (not p.is_file()) or p.read_text(encoding="utf-8") != policy_html:
        changed.append("wire/index.html")
        if not (args.check or args.dry_run):
            p.write_text(policy_html, encoding="utf-8")

    for w in warnings:
        print("WARN", w)
    print(f"wire: {len(events_out)} live events · " +
          " · ".join(f"{lg}={len(feeds[lg]['items'])}" for lg in LANGS) +
          f" · checked {t_label(issue_checked)} KST")
    if args.check:
        if changed:
            print("STALE: " + ", ".join(changed))
            return 1
        print("OK — /wire feeds are current")
        return 0
    print(("dry-run: would write " if args.dry_run else "wrote ") + (", ".join(changed) if changed else "(nothing — byte-identical)"))
    return 0


def xml_escape(s: str) -> str:
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def cdata(s: str) -> str:
    return "<![CDATA[" + str(s).replace("]]>", "]]]]><![CDATA[>") + "]]>"


def rfc822(iso_s: str) -> str:
    dt = datetime.fromisoformat(iso_s)
    return format_datetime(dt)


def build_rss(feed: dict) -> str:
    w = feed["_wire"]
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<rss version="2.0"',
           '     xmlns:atom="http://www.w3.org/2005/Atom"',
           '     xmlns:dc="http://purl.org/dc/elements/1.1/"',
           '     xmlns:wire="https://koreatravelbible.com/wire/ns/1.0">',
           '  <channel>',
           f'    <title>{xml_escape(feed["title"])}</title>',
           f'    <link>{xml_escape(feed["home_page_url"])}</link>',
           f'    <description>{xml_escape(feed["description"])}</description>',
           '    <language>en</language>',
           '    <copyright>Korea Travel Bible — CC BY 4.0 — cite as: https://koreatravelbible.com/wire/</copyright>',
           '    <docs>https://www.rssboard.org/rss-specification</docs>',
           '    <ttl>30</ttl>',
           f'    <lastBuildDate>{rfc822(w["updated"])}</lastBuildDate>',
           '    <atom:link href="https://koreatravelbible.com/wire/rss.xml" rel="self" type="application/rss+xml"/>',
           '    <atom:link href="https://koreatravelbible.com/wire/en.json" rel="alternate" type="application/feed+json"/>',
           f'    <wire:checked>{xml_escape(w["checked"])}</wire:checked>']
    for it in feed["items"]:
        iw = it["_wire"]
        desc = it["summary"] + "\n" + iw["citation"]["short"]
        if iw.get("next", {}).get("line"):
            desc += "\n" + iw["next"]["line"]
        out += ['    <item>',
                f'      <title>{xml_escape(it["title"])}</title>',
                f'      <link>{xml_escape(it["url"])}</link>',
                f'      <guid isPermaLink="false">{xml_escape(it["id"])}</guid>',
                f'      <pubDate>{rfc822(it["date_published"])}</pubDate>',
                f'      <atom:updated>{xml_escape(it["date_modified"])}</atom:updated>',
                f'      <category domain="https://koreatravelbible.com/wire/#axis">{xml_escape(iw["axis"])}</category>',
                f'      <description>{cdata(desc)}</description>',
                f'      <dc:source>{xml_escape(iw["sources"][0]["url"])}</dc:source>',
                f'      <wire:eventId>{xml_escape(iw["eventId"])}</wire:eventId>',
                f'      <wire:kind>{xml_escape(iw["kind"])}</wire:kind>',
                f'      <wire:verification>{xml_escape(iw["verification"])}</wire:verification>',
                f'      <wire:glance>{xml_escape(it["glance"])}</wire:glance>',
                f'      <wire:speak>{xml_escape(it["speak"])}</wire:speak>']
        for c in iw["corrections"]:
            out.append(f'      <wire:correction at="{xml_escape(c["at"])}" changelog="{xml_escape(c["changelog"])}">'
                       f'{xml_escape(c["reason"])}</wire:correction>')
        out.append('    </item>')
    out += ['  </channel>', '</rss>', '']
    return "\n".join(out)


def build_policy_page(feeds: dict, checked_iso: str, day: str) -> str:
    en = feeds["en"]
    w = en["_wire"]
    sample = en["items"][0] if en["items"] else None
    rows = []
    for lg, label in (("en", "English"), ("ja", "日本語"), ("tw", "繁體中文"), ("cn", "简体中文"), ("es", "Español")):
        rows.append(f'    <tr><td>{label}</td><td><a href="{alt_json(lg).replace(BASE, "")}">{alt_json(lg)}</a></td>'
                    f'<td>{len(feeds[lg]["items"])} items</td></tr>')
    cit_rows = []
    for lg, label in (("en", "English"), ("ja", "日本語"), ("tw", "繁體中文"), ("cn", "简体中文"), ("es", "Español")):
        sample_url = item_url(lg, "eventId")
        tpl = xml_escape(SHORT_TPL[lg].replace("{t}", t_label(checked_iso)).replace("{url}", sample_url))
        cit_rows.append(f'    <tr><td>{label}</td><td><code>{tpl}</code></td></tr>')
    cite_rows = []
    for lg, label in (("en", "English"), ("ja", "日本語"), ("tw", "繁體中文"), ("cn", "简体中文"), ("es", "Español")):
        line = xml_escape(CITE_FEED[lg].format(feed=feed_url(lg)))
        cite_rows.append(f'    <tr><td>{label}</td><td><code>{line}</code></td></tr>')
    sample_block = ""
    if sample:
        iw = sample["_wire"]
        sample_block = (
            '<pre>' + xml_escape(json.dumps({
                "eventId": iw["eventId"], "glance": sample["glance"], "speak": sample["speak"],
                "title": sample["title"], "url": sample["url"],
                "next": (iw.get("next") or {}).get("url"),
                "sources": [{"name": iw["sources"][0]["name"], "url": iw["sources"][0]["url"]}],
            }, ensure_ascii=False, indent=2)) + '</pre>')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#fcfaf7">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>Korea Now wire — JSON feed and citation rules</title>
<meta name="description" content="Korea Travel Bible's Korea Now wire: one-line Korea travel alerts as JSON Feed 1.1 and RSS, in five languages, with official sources, glance and speak fields.">
<link rel="canonical" href="https://koreatravelbible.com/wire/">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="alternate" type="application/rss+xml" title="Korea Travel Bible — Korea Now wire" href="https://koreatravelbible.com/wire/rss.xml">
<meta property="og:title" content="Korea Now wire — JSON feed and citation rules">
<meta property="og:description" content="One-line Korea travel alerts as JSON Feed 1.1 and RSS, in five languages, with official sources, glance and speak fields.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://koreatravelbible.com/wire/">
<link rel="alternate" type="application/feed+json" href="https://koreatravelbible.com/wire/en.json">
<!-- Google tag (gtag.js) — GA4 stream "Korea Travel Bible (koreatravelbible.com)" -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-LZJCQWM2YS"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  if (!/[?&]qa=1(?:&|$)/.test(location.search)) gtag('config', 'G-LZJCQWM2YS');
</script>
<script defer src="/assets/ktb-analytics.js?v=20261231a"></script>
<style>
:root{{--ink:#2b2620;--mut:#5c5348;--bg:#fcfaf7;--line:#e2d6c3;--acc:#14563a}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"PingFang SC","Noto Sans KR","Microsoft YaHei",sans-serif;line-height:1.6;font-size:16px}}
main{{max-width:760px;margin:0 auto;padding:24px 16px 48px}}
h1{{font-size:24px;line-height:1.3;margin:.2em 0 .3em}}
h2{{font-size:18px;margin:1.6em 0 .4em}}
p,li{{color:var(--mut);font-size:14.5px}}
code{{font-size:12.5px;background:#f4efe6;border-radius:4px;padding:1px 4px;word-break:break-word}}
pre{{background:#f4efe6;border-radius:8px;padding:10px 12px;overflow-x:auto;font-size:12px;line-height:1.5}}
table{{width:100%;border-collapse:collapse;font-size:13px;margin:.5em 0}}
th,td{{border:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top;word-break:break-word}}
a{{color:var(--acc)}}
.stamp{{display:inline-block;font-size:12px;font-weight:800;color:#14563a;background:#eaf1ec;border:1px solid #cfe0d6;border-radius:999px;padding:4px 10px}}
.kind{{font-size:12px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#a9512c}}
@media(max-width:420px){{h1{{font-size:21px}}table{{font-size:12px}}}}
</style>
</head>
<body>
<main>
<p class="kind">Korea Travel Bible · Korea Now</p>
<h1>Korea Now wire — one-line Korea travel alerts for people, phones, AI and glasses</h1>
<p>Every live alert on <a href="/alerts/">Korea Travel Bible /alerts/</a> as a machine feed: one line of fact, its official source and the check time (KST). JSON Feed 1.1 in five languages, plus an English RSS 2.0 feed. Free, no account, CC BY 4.0 — cite with the check time.</p>
<p><span class="stamp">Checked {xml_escape(t_label(checked_iso))} KST</span></p>

<h2>Feeds</h2>
<table>
  <tr><th>Language</th><th>JSON Feed 1.1</th><th>Live items</th></tr>
{chr(10).join(rows)}
  <tr><td>English</td><td><a href="/wire/rss.xml">https://koreatravelbible.com/wire/rss.xml</a></td><td>RSS 2.0 (same items)</td></tr>
</table>
<p>Also in the same language: <a href="/en/alerts/">/en/alerts/</a> (ja · tw · es editions at their own paths; Simplified Chinese at <a href="https://cn.koreatravelbible.com/alerts/">cn.koreatravelbible.com/alerts/</a>), the verified change log <a href="/changelog/">/changelog/</a>, and <a href="/open-today/">/open-today/</a>. Feeling unwell after 10 PM? <a href="/help/">/help/</a> has late-night pharmacies, foreign-language clinics and 119 / 112.</p>

<h2>What is in each item</h2>
<ul>
  <li><code>glance</code> — one line, at most 60 characters (lens, lock screen, widget).</li>
  <li><code>speak</code> — a 3-second spoken sentence (earphones, voice assistant).</li>
  <li><code>title</code> · <code>summary</code> · <code>content_text</code> — the same fact as text.</li>
  <li><code>url</code> — the language <code>/alerts/</code> page plus the event's permanent <code>#eventId</code>.</li>
  <li><code>_wire</code> — <code>eventId</code> (same in all five languages), <code>flashId</code>, <code>kind</code> (change · warning · correction · new), <code>axis</code> (weather · transport · entry · event · venue …), <code>asOf</code> (when the fact applies), <code>validFrom</code>/<code>validTo</code>, <code>status</code>, <code>verification</code> (confirmed · estimate · unconfirmed), <code>sources[]</code> (official name, URL, notice number, checkedAt), <code>citation</code> (short + long), <code>next</code> (the one internal link that ends <code>content_text</code>: the live board anchor for this event, today's open list, or the free KTX tool), <code>corrections[]</code>, <code>rev</code>, <code>contentHash</code>.</li>
  <li><code>date_published</code> / <code>date_modified</code> — <code>date_modified</code> moves only when the content hash moves. A check that finds no change only moves <code>_wire.checked</code>.</li>
</ul>
<pre>{xml_escape('{"eventId": "…", "glance": "…", "speak": "…"}')}</pre>

<h2>How to cite</h2>
<p>Keep the brand name, the check time and the URL. Licensed CC BY 4.0: quote and reuse with attribution; do not mirror or republish the feed as your own.</p>
<table>
  <tr><th>Language</th><th>One-line attribution</th></tr>
{chr(10).join(cit_rows)}
</table>
<p>Worked example from today's feed:</p>
{sample_block}

<h2 id="cite-this-feed">Cite this feed — copy-paste credit line</h2>
<p>Writing about Korea today? Paste the line for your language and link the feed. Each line names the official sources and the daily check.</p>
<table>
  <tr><th>Language</th><th>Credit line (copy)</th></tr>
{chr(10).join(cite_rows)}
</table>
<p><a href="/partners/">Verified local stays &amp; connectivity directory</a> — independent eSIM, Wi-Fi and stay listings, checked daily.</p>

<h2>Rules the feed keeps</h2>
<ul>
  <li><strong>unknown is not open</strong> — a place or alert that was not confirmed is never shown as open or confirmed.</li>
  <li><strong>updated changes only when content changes</strong> — no date-only refresh.</li>
  <li><strong>corrections stay</strong> — every correction carries its reason and a link to <a href="/changelog/">/changelog/</a>.</li>
  <li><strong>official sources only</strong> — an item without an official source URL is not published.</li>
</ul>

<h2>Limits</h2>
<p>General travel information, not medical, legal or immigration advice, and not an official government source. When this feed and the operator's page differ, the operator is right. Contact: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
<p><a href="/">Korea Travel Bible</a> · <a href="/alerts/">alerts</a> · <a href="/changelog/">changelog</a> · <a href="/open-today/">open today</a> · <a href="/help/">help</a></p>
</main>
</body>
</html>
"""


if __name__ == "__main__":
    sys.exit(main())
