#!/usr/bin/env python3
"""Static situation-summary blocks for the feed surfaces (2026-12-19 design).

The picks cards are static but their status badges are JS, the nearby list
(<ul id="list">) is JS-rendered, and the home feed cards carry no question /
verdict / denominator in the extracted text. Search engines and AI crawlers
index the extracted text, so that gap is an indexing loss (design
20261219 feed situation-index, section 4).

This script inserts one VISIBLE static summary block (never hidden text,
never noscript) into each of the 16 feed surfaces:

  homes   /, /ja/, /tw/, /cn/, /es/              before the feed grid (/en/ was merged
          into / on 2027-01-01 and is only a redirect stub, so it has no feed grid)
  nearby  /hub/nearby/ + ja/tw/cn/es editions      before <ul id="list">
  picks   /picks/koreans-100x100/ + ja/tw/cn/es    before the first city <h2>

Each block is one situation card in text form: a question heading, the top
verdicts (counts with denominators + the first notice places by name), the
check date, and exactly 3 internal links rotating by surface
(home -> nearby/picks/stats, nearby -> picks/area-guides/stats,
picks -> nearby/area-guides/alerts). No ?lang= links, no affiliate hub.

Single data source: hub/data/spot-status.json (counts, names, check date)
plus hub/data/spot100x100.json + spots.json for the picks city denominators.
The block states its check date explicitly, so if the dawn chain does not
re-run this script the text stays a true dated statement instead of a stale
"today" claim. Re-run it in the dawn chain after build_spot_status.py.

Idempotent: the block is wrapped in KTB-FEED-SITUATION markers and replaced
in place on re-runs. Exit 1 if any surface anchor is missing, so a partial
set is never reported as clean.

Usage: python3 scripts/build_feed_situation_summary.py [--dry-run]
"""
import argparse
import collections
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
START = "<!--KTB-FEED-SITUATION-->"
END = "<!--/KTB-FEED-SITUATION-->"

# (path, lang, surface) -- lang keys into COPY and the spot-status name dict
# (tw names live under "zh" in spot-status.json).
PAGES = [
    ("index.html", "en", "home"),
    # 2027-01-01: /en/ merged into / (redirect stub) — no feed grid to anchor any more
    ("ja/index.html", "ja", "home"),
    ("tw/index.html", "tw", "home"),
    ("cn/index.html", "cn", "home"),
    ("es/index.html", "es", "home"),
    ("hub/nearby/index.html", "en", "nearby"),
    ("hub/nearby/ja/index.html", "ja", "nearby"),
    ("hub/nearby/tw/index.html", "tw", "nearby"),
    ("hub/nearby/cn/index.html", "cn", "nearby"),
    ("hub/nearby/es/index.html", "es", "nearby"),
    ("picks/koreans-100x100/index.html", "en", "picks"),
    ("picks/koreans-100x100/ja/index.html", "ja", "picks"),
    ("picks/koreans-100x100/tw/index.html", "tw", "picks"),
    ("picks/koreans-100x100/cn/index.html", "cn", "picks"),
    ("picks/koreans-100x100/es/index.html", "es", "picks"),
]

NAME_KEY = {"en": "en", "ja": "ja", "tw": "zh", "cn": "cn", "es": "es"}


def nearby_url(lang):
    return "/hub/nearby/" if lang == "en" else f"/hub/nearby/{lang}/"


def picks_url(lang):
    return "/picks/koreans-100x100/" if lang == "en" else f"/picks/koreans-100x100/{lang}/"


def near_url(lang):
    return "/near/" if lang == "en" else f"/{lang}/near/"


def alerts_url(lang):
    return "/alerts/" if lang == "en" else f"/{lang}/alerts/"


COPY = {
    "en": {
        "q": "Which of the {total} checked places were open on {date}, and which need a check first?",
        "q_picks": "Of the {picked} Korean-picked places ({picked}/{total}), which need a check before you go?",
        "body": "Checked {date}: {open}/{total} marked open, {notice}/{total} with a notice to check, "
                "{unknown}/{total} unconfirmed (street-level anchors last checked {wdate}, {wage_txt}), and {closed} marked closed that day. "
                "{checked} of {total} were re-checked on {date}; the other {weekly} were last checked on {wdate}. "
                "The full list expands with the filters on this page; this summary is the static verdict "
                "readers and search engines see first.",
        "city": "By city: Seoul {seoul} · Busan {busan} · Jeju {jeju}. ",
        "notice_label": "Notice — check before going",
        "links": {"nearby": "All {total} nearby, with status", "picks": "{picked}/{total} picked by Koreans",
                  "stats": "{total} places in numbers (denominators)", "near": "Area guides: Seoul · Busan · Jeju",
                  "alerts": "Today's notices and closures"},
    },
    "ja": {
        "q": "{total}か所のうち、{date}に営業中だったのは何か所で、事前確認が必要なのはどこですか？",
        "q_picks": "韓国人が選んだ{picked}か所（{picked}/{total}）のうち、出かける前に確認すべき場所はどこですか？",
        "body": "{date}確認：営業中{open}/{total}、注意・変更の確認が必要{notice}/{total}、"
                "未確認{unknown}/{total}（路上アンカー、直近の確認は{wdate}、{wage_txt}）、その日に休業と表示された場所は{closed}か所でした。"
                "{total}か所中{checked}か所を{date}に再確認し、残り{weekly}か所は{wdate}が直近の確認です。"
                "一覧全体はこのページの絞り込みで広がり、この要約が読者と検索エンジンが最初に見る静的な判定です。",
        "city": "都市別：ソウル{seoul}・釜山{busan}・済州{jeju}。",
        "notice_label": "注意 — 出かける前に確認",
        "links": {"nearby": "{total}か所すべて・状態つき", "picks": "韓国人が選んだ{picked}/{total}",
                  "stats": "数字で見る{total}か所（分母つき）", "near": "エリアガイド：ソウル・釜山・済州",
                  "alerts": "今日のお知らせと休業"},
    },
    "tw": {
        "q": "{total}個地點中，{date}有開的是幾處，哪些要先確認？",
        "q_picks": "韓國人票選的{picked}處（{picked}/{total}）中，出發前要先確認哪些？",
        "body": "{date}查核：標示營業中{open}/{total}、有注意事項要確認{notice}/{total}、"
                "未確認{unknown}/{total}（街邊點位，最後查核 {wdate}，{wage_txt}），當天被標示休息的有{closed}處。"
                "{total}處中有{checked}處在{date}重新查核，其餘{weekly}處最後查核 {wdate}。"
                "完整清單可用本頁篩選展開，這段摘要是讀者與搜尋引擎先看到的靜態判定。",
        "city": "依城市：首爾{seoul}・釜山{busan}・濟州{jeju}。",
        "notice_label": "注意 — 出發前先確認",
        "links": {"nearby": "{total}處全部・含狀態", "picks": "韓國人票選{picked}/{total}",
                  "stats": "用數字看{total}處（含分母）", "near": "地區指南：首爾・釜山・濟州",
                  "alerts": "今日通知與休息"},
    },
    "cn": {
        "q": "{total}个地点中，{date}营业的是几处，哪些要先确认？",
        "q_picks": "韩国人票选的{picked}处（{picked}/{total}）中，出发前要先确认哪些？",
        "body": "{date}核验：标示营业中{open}/{total}、有注意事项要确认{notice}/{total}、"
                "未确认{unknown}/{total}（街边点位，最后核对 {wdate}，{wage_txt}），当天被标示休息的有{closed}处。"
                "{total}处中有{checked}处在{date}重新核验，其余{weekly}处最后核验 {wdate}。"
                "完整列表可用本页筛选展开，这段摘要是读者与搜索引擎先看到的静态判定。",
        "city": "按城市：首尔{seoul}・釜山{busan}・济州{jeju}。",
        "notice_label": "注意 — 出发前先确认",
        "links": {"nearby": "{total}处全部・含状态", "picks": "韩国人票选{picked}/{total}",
                  "stats": "用数字看{total}处（含分母）", "near": "地区指南：首尔・釜山・济州",
                  "alerts": "今日通知与休息"},
    },
    "es": {
        "q": "¿Cuáles de los {total} lugares comprobados estaban abiertos el {date} y cuáles hay que revisar antes de ir?",
        "q_picks": "¿Cuáles de los {picked} lugares elegidos por coreanos ({picked}/{total}) hay que revisar antes de ir?",
        "body": "Comprobado el {date}: {open}/{total} marcados abiertos, {notice}/{total} con un aviso por revisar, "
                "{unknown}/{total} sin confirmar (puntos de calle, última revisión {wdate}, {wage_txt}) y {closed} marcados cerrados ese día. "
                "{checked} de {total} se volvieron a comprobar el {date}; los otros {weekly} se comprobaron por última vez el {wdate}. "
                "La lista completa se amplía con los filtros de esta página; este resumen es el veredicto estático "
                "que ven primero lectores y buscadores.",
        "city": "Por ciudad: Seúl {seoul} · Busan {busan} · Jeju {jeju}. ",
        "notice_label": "Aviso: revisar antes de ir",
        "links": {"nearby": "Los {total} cerca de ti, con estado", "picks": "{picked}/{total} elegidos por coreanos",
                  "stats": "{total} lugares en cifras (denominadores)", "near": "Guías por zona: Seúl · Busan · Jeju",
                  "alerts": "Avisos y cierres de hoy"},
    },
}

# Exactly 3 internal links per block, rotating by surface (design 3.2:
# adjacent question / area situation list / tool-or-stats, no link bombs).
LINK_ROTATION = {
    "home": ["nearby", "picks", "stats"],
    "nearby": ["picks", "near", "stats"],
    "picks": ["nearby", "near", "alerts"],
}


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def build_block(lang, surface, facts):
    c = COPY[lang]
    # wage_txt is per language ("20 days ago" / "20日前" / "20 天前" …)
    facts = dict(facts, wage_txt=(facts.get("wage_txt") or {}).get(lang, ""))
    q = (c["q_picks"] if surface == "picks" else c["q"]).format(**facts)
    body = (c["city"].format(**facts) if surface == "picks" else "") + c["body"].format(**facts)
    notice_items = "".join(
        f'<li>{html.escape(name)} — {html.escape(c["notice_label"])}</li>'
        for name in facts["notice_names"][lang]
    )
    url_for = {"nearby": nearby_url(lang), "picks": picks_url(lang), "near": near_url(lang),
               "alerts": alerts_url(lang), "stats": "/stats/"}
    links = " · ".join(
        f'<a href="{url_for[k]}">{html.escape(c["links"][k].format(**facts))}</a>'
        for k in LINK_ROTATION[surface]
    )
    return (
        f"{START}\n"
        f'<section class="ktb-situation" aria-label="{html.escape(q, quote=True)}" '
        f'style="margin:12px 0;padding:14px 16px;border:1px solid rgba(201,79,38,.35);'
        f'border-radius:14px;background:rgba(255,138,101,.10);font-size:.95rem;line-height:1.55;overflow-wrap:anywhere">\n'
        f'<h2 style="margin:0 0 6px;font-size:1.05rem;line-height:1.4">{html.escape(q)}</h2>\n'
        f'<p style="margin:0 0 6px">{html.escape(body)}</p>\n'
        f'<ul style="margin:0 0 6px;padding-left:1.2em">{notice_items}</ul>\n'
        f'<p style="margin:0">{links}</p>\n'
        f"</section>\n{END}"
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    status = load("hub/data/spot-status.json")
    spots = load("hub/data/spots.json")["spots"]
    picked = load("hub/data/spot100x100.json")["spots"]
    counts = collections.Counter(v["status"] for v in status["spots"].values())
    total = status["meta"]["coverage"]["total"]
    checked = status["meta"]["coverage"]["checked"]
    by_no = {s["no"]: s for s in spots}
    city_total = collections.Counter(s["city"] for s in spots)
    city_picked = collections.Counter(by_no[n]["city"] for n in picked)
    notice_nos = [int(n) for n, v in sorted(status["spots"].items(), key=lambda kv: int(kv[0]))
                  if v["status"] == "notice"]
    # the street-level anchors that stay on their own date: the latest date they hold
    # (2026-12-13 today) is written with the date the daily pass carries, not rolled up
    behind_dates = sorted(v.get("verified") for v in status["spots"].values()
                          if v.get("status") == "unknown" and v.get("verified"))
    wdate = behind_dates[-1] if behind_dates else ""
    # 2027-01-02 (지하 1528행): show the age of the anchors' own date, not just the date.
    from datetime import date as _date
    _d = status["meta"]["updated"]
    wage = (_date.fromisoformat(_d) - _date.fromisoformat(wdate)).days if wdate else 0
    wage_txt = {
        "en": f"{wage} days ago" if wage != 1 else "1 day ago",
        "ja": f"{wage}日前",
        "tw": f"{wage} 天前",
        "cn": f"{wage} 天前",
        "es": f"hace {wage} días" if wage != 1 else "hace 1 día",
    }
    facts = {
        "date": status["meta"]["updated"],
        "wdate": wdate,
        "wage_txt": wage_txt,
        "total": total, "checked": checked, "weekly": total - checked,
        "open": counts.get("open", 0), "notice": counts.get("notice", 0),
        "unknown": counts.get("unknown", 0), "closed": counts.get("closed_today", 0),
        "picked": len(picked),
        "seoul": f'{city_picked["Seoul"]}/{city_total["Seoul"]}',
        "busan": f'{city_picked["Busan"]}/{city_total["Busan"]}',
        "jeju": f'{city_picked["Jeju"]}/{city_total["Jeju"]}',
        "notice_names": {
            lang: [status["spots"][str(n)]["name"].get(NAME_KEY[lang])
                   or status["spots"][str(n)]["name"]["en"] for n in notice_nos]
            for lang in COPY
        },
    }
    if facts["open"] + facts["notice"] + facts["unknown"] + facts["closed"] != total:
        print("FAIL: status counts do not sum to total", counts, total)
        return 1

    anchors = {
        "home": re.compile(r'(?=<div class="ktb-feed-grid">)'),
        "nearby": re.compile(r'(?=<ul class="spots" id="list")'),
        "picks": re.compile(r'(?=<h2>)'),
    }
    existing = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    failures = []
    for rel, lang, surface in PAGES:
        path = ROOT / rel
        text = path.read_text(encoding="utf-8")
        block = build_block(lang, surface, facts)
        if existing.search(text):
            new = existing.sub(lambda _: block, text, count=1)
        elif surface == "picks":
            # first city <h2> after the todayLine placeholder
            i = text.find('id="todayLine"')
            m = anchors[surface].search(text, i if i >= 0 else 0)
            if not m:
                failures.append(rel)
                continue
            new = text[:m.start()] + block + "\n" + text[m.start():]
        else:
            m = anchors[surface].search(text)
            if not m:
                failures.append(rel)
                continue
            new = text[:m.start()] + block + "\n" + text[m.start():]
        if new != text and not args.dry_run:
            path.write_text(new, encoding="utf-8")
        print(("would update " if args.dry_run else "updated ") + rel if new != text else "unchanged " + rel)
    if failures:
        print("FAIL: anchor missing in", ", ".join(failures))
        return 1
    print(f"facts: {facts['date']} open {facts['open']}/{total} notice {facts['notice']} "
          f"unknown {facts['unknown']} closed {facts['closed']} picked {facts['picked']}/{total} "
          f"notice-top {notice_nos}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
