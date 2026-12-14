#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Stage 3 · the five 72-hour landing pages join the design system (direct edit).

Why not the builder: scripts/build_arrival_pages.py no longer reproduces the
files on disk — the live pages carry a Travelpayouts partner script and a "(free)"
title that were added by hand after the last build, so running it would drop
them. These five pages are therefore edited where they are, with the same two
changes each:

  * assets/ktb-ds.css is loaded and <body> wears ds-tool, so the panels, the row
    tables, the .ics box and the buttons take the peach/coral surfaces from that
    sheet;
  * the page opens with the answer card (§2.8): the one deadline in a number
    line — D-3 for the e-Arrival Card, 31 Dec 2027 for the K-ETA exemption,
    43 minutes for the AREX — and a button that jumps to the two reminders.

Nothing else moves: head order, hreflang, JSON-LD, the install slot, the .ics
form and the copy stay exactly as they are.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

VERDICT = {
    "en": {
        "k": "Landing in 3 days", "tag": "Free",
        "h": "One real deadline: the e-Arrival Card opens 3 days before you land.",
        "rows": [("e-Arrival", "<strong>D-3</strong> — free, valid 72 hours, nothing to print"),
                 ("K-ETA", "<strong>Not needed</strong> for 22 countries and regions, to 31 Dec 2027"),
                 ("AREX", "<strong>43 min</strong> to Seoul Station, non-stop")],
        "cta": "Put the two reminders in my calendar",
    },
    "ja": {
        "k": "着陸まで3日", "tag": "無料",
        "h": "本当の締め切りは一つ：e-Arrival Card は着陸の3日前から。",
        "rows": [("e-Arrival", "<strong>3日前</strong> — 無料・提出後72時間有効・印刷不要"),
                 ("K-ETA", "22か国・地域は<strong>不要</strong>（2027年12月31日まで）"),
                 ("AREX", "ソウル駅まで<strong>43分</strong>・直通")],
        "cta": "カレンダーに2つのリマインダーを入れる",
    },
    "tw": {
        "k": "落地前 3 天", "tag": "免費",
        "h": "真正的期限只有一個：電子入境卡在落地前 3 天開放。",
        "rows": [("電子入境卡", "<strong>D-3</strong> — 免費、送出後 72 小時有效、不用列印"),
                 ("K-ETA", "22 個國家與地區<strong>免辦</strong>（到 2027 年 12 月 31 日）"),
                 ("AREX", "直達首爾站<strong>43 分</strong>")],
        "cta": "把兩個提醒加進行事曆",
    },
    "cn": {
        "k": "落地前 3 天", "tag": "免费",
        "h": "真正的截止只有一个：电子入境卡在落地前 3 天开放。",
        "rows": [("电子入境卡", "<strong>D-3</strong> — 免费、提交后 72 小时有效、不用打印"),
                 ("K-ETA", "22 个国家和地区<strong>免办</strong>（到 2027 年 12 月 31 日）"),
                 ("AREX", "直达首尔站<strong>43 分</strong>")],
        "cta": "把两个提醒加进日历",
    },
    "es": {
        "k": "Faltan 3 días para aterrizar", "tag": "Gratis",
        "h": "Un solo plazo real: la tarjeta de llegada se abre 3 días antes.",
        "rows": [("Tarjeta de llegada", "<strong>D-3</strong> — gratis, vale 72 horas, nada que imprimir"),
                 ("K-ETA", "<strong>No hace falta</strong> para 22 países y regiones, hasta el 31 dic 2027"),
                 ("AREX", "<strong>43 min</strong> hasta la estación de Seúl, sin paradas")],
        "cta": "Poner los dos recordatorios en mi calendario",
    },
}

PAGES = {
    "en": "en/arrival/index.html",
    "ja": "ja/arrival/index.html",
    "tw": "tw/arrival/index.html",
    "cn": "cn/arrival/index.html",
    "es": "es/arrival/index.html",
}


def verdict_block(lang):
    v = VERDICT[lang]
    root = "../" * PAGES[lang].count("/")        # en/arrival/index.html -> ../../
    rows = "".join('<li><b>%s</b><span>%s</span></li>' % (k, val) for k, val in v["rows"])
    return (
        '<section class="ds-verdict ds-3d" aria-label="%s">\n'
        '  <div class="ds-vd-top"><p class="ds-vd-k">%s</p><span class="ds-vd-tag">%s</span></div>\n'
        '  <p class="ds-vd-h">%s</p>\n'
        '  <ul class="ds-vd-list">%s</ul>\n'
        '  <a class="ds-vd-b ds-vd-b--solid ds-3d-cta" href="#calendar">%s</a>\n'
        '</section>\n' % (v["k"], v["k"], v["tag"], v["h"], rows, v["cta"]))


for lang, rel in PAGES.items():
    p = ROOT / rel
    s = p.read_text()
    if "ktb-ds.css" in s:
        print("skip (already ds)", rel)
        continue
    root = "../" * rel.count("/")
    # 1 · the sheet, right after the install sheet the template already loads
    anchor = '<link rel="stylesheet" href="%sassets/ktb-install.css' % root
    i = s.index(anchor)
    j = s.index(">", i) + 1
    s = s[:j] + '\n<link rel="stylesheet" href="%sassets/ktb-ds.css?v=20261215e">' % root + s[j:]
    # 2 · the page shell
    s = s.replace("<body>", '<body class="ds-tool">', 1)
    # 3 · the answer card opens <main>
    s = s.replace('<main class="wrap">\n', '<main class="wrap">\n' + verdict_block(lang), 1)
    p.write_text(s)
    print("patched", rel)
