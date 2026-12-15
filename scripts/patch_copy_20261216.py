#!/usr/bin/env python3
"""12-16 잔존 카피 51행 1:1 치환 (해피 §2·§3·§4·§5, 회장님 "틀린건 다고쳐").

`/hub/nearby/` 5개 언어판과 `hub/lang.js`가 `open`을 A(무료 개방)·B(지금 영업중)·
C(동사 열다) 세 뜻으로 같이 쓰고 있었다. 같은 화면에 `{n} places open right now`
카운터가 있어 A만 오독된다. 이 스크립트는 A만 `free/무료/免費/免费/gratis` 축으로
옮긴다. B·C는 손대지 않는다(문서 §6 KEEP).

`data-i18n` 키는 정적 HTML과 `hub/lang.js`가 각각 문장을 들고 있고 화면은
`lang.js`가 이기므로, 같은 문장은 두 파일에 함께 넣었다(문서 §8-7).

Every pair carries the exact original string; a missing original stops the run
instead of silently skipping.

Usage:  python3 scripts/patch_copy_20261216.py [--dry-run]
"""
import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NEARBY = "hub/nearby/index.html"
NEARBY_JA = "hub/nearby/ja/index.html"
NEARBY_TW = "hub/nearby/tw/index.html"
NEARBY_CN = "hub/nearby/cn/index.html"
NEARBY_ES = "hub/nearby/es/index.html"
LANG_JS = "hub/lang.js"
ABOUT = "about.html"
STATIC_JS = "assets/ktb-static-i18n.js"

PATCHES = {
    NEARBY: [
        # R1 — meta description
        ("— every one open free with hours, prices and both map links.",
         "— free in full with hours, prices and both map links."),
        # R2a — nb.sub (static)
        ("<b>109 places, all open in full and free</b>",
         "<b>109 checked places, free in full</b>"),
        # R3 — nb.aboutT (static)
        ("What is open free, and how we check it",
         "What is free, and how we check it"),
        # R4a — nb.mpD (static)
        ("above is open in full —", "above is free in full —"),
        # S1b — nb.about (static)
        ("Every place opens in full:", "Every place is free in full:"),
        # T1 — day-1 heading
        ("Day 1 · every field open, no lock", "Day 1 · every field free, no lock"),
        # T2 — day-1 lede
        ("every address, hour and price open, no pack needed.",
         "every address, hour and price free, no pack needed."),
        # T3 — day-1 footer line
        ("The other 102 places are open too, free:",
         "The other 102 places are free too:"),
    ],
    NEARBY_JA: [
        # S2b — nb.sub (static)
        ("ソウル・プサン・チェジュ <b>109か所すべてが無料で記事まで開きます</b>",
         "ソウル・プサン・チェジュ <b>109か所（確認済み）は記事まで全部無料です</b>"),
        # S3b — nb.about (static)
        ("も記事まで開き、韓国語39フレーズと全ツールも無料。",
         "も記事まで無料、韓国語39フレーズと全ツールも同じく無料。"),
        # S4b — nb.mpD (static)
        ("上の109か所はすべて記事まで開いています",
         "上の109か所はすべて記事まで無料で読めます"),
        # T4 — day-1 heading
        ("1日目・全項目オープン（ロックなし）", "1日目・全項目無料（ロックなし）"),
        # T5 — day-1 lede
        ("地図リンクまで無料で開いています。", "地図リンクまで無料で読めます。"),
        # T6 — day-1 footer line
        ("残り102か所も無料で開いています —", "残り102か所も無料で読めます —"),
    ],
    NEARBY_TW: [
        # R5
        ("第一天・全部開放（不上鎖）", "第一天・全部免費（不上鎖）"),
        # R6
        ("7 處全部開放，地址、營業時間、價格、地圖連結都免費看。",
         "7 處都免費，地址、營業時間、價格、地圖連結全部看得到。"),
        # S5b — nb.sub (static)
        ("首爾、釜山、濟州 <b>109 處全部免費開到完整條目</b>",
         "首爾、釜山、濟州 <b>109 處查核完成，完整條目全部免費</b>"),
        # S6b — nb.about (static)
        ("與其餘 102 處都開到完整條目，", "與其餘 102 處的完整條目全部免費，"),
        # S7b — nb.mpD (static)
        ("上面 109 處全部開到完整條目", "上面 109 處，完整條目全部免費"),
        # T7 — day-1 footer line
        ("其餘 102 處也免費開放 —", "其餘 102 處也免費 —"),
    ],
    NEARBY_CN: [
        # R7
        ("第一天・全部开放（不上锁）", "第一天・全部免费（不上锁）"),
        # R8
        ("7 处全部开放，地址、营业时间、价格、地图链接都免费看。",
         "7 处都免费，地址、营业时间、价格、地图链接全部看得到。"),
        # S8b — nb.sub (static)
        ("首尔、釜山、济州 <b>109 处全部免费开到完整条目</b>",
         "首尔、釜山、济州 <b>109 处核验完成，完整条目全部免费</b>"),
        # S9b — nb.about (static)
        ("与其余 102 处都开到完整条目，", "与其余 102 处的完整条目全部免费，"),
        # S10b — nb.mpD (static)
        ("上面 109 处全部开到完整条目", "上面 109 处，完整条目全部免费"),
        # T8 — day-1 footer line
        ("其余 102 处也免费开放 —", "其余 102 处也免费 —"),
    ],
    NEARBY_ES: [
        # R9 — nb.mpD (static)
        ("Los 109 lugares de arriba están abiertos del todo:",
         "Los 109 lugares de arriba están completos y gratis:"),
        # R10 — day-1 footer line
        ("Los otros 102 lugares también están abiertos y gratis:",
         "Los otros 102 lugares también son gratis:"),
        # S11 — nb.about (static)
        ("Cada lugar se abre entero:", "Cada ficha se lee entera, gratis:"),
        # T9 — day-1 heading
        ("Día 1 · todo abierto, sin candado", "Día 1 · todo gratis, sin candado"),
        # T10 — day-1 lede
        ("precio y enlaces de mapa abiertos, sin comprar nada.",
         "precio y enlaces de mapa, sin comprar nada."),
    ],
    LANG_JS: [
        # R2b — en nb.sub (rendered)
        ("<b>109 places, all open in full and free</b>",
         "<b>109 checked places, free in full</b>"),
        # R4b — en nb.mpD (rendered)
        ("in the list is open in full —", "in the list is free in full —"),
        # S1 — en nb.about (rendered)
        ("Every place opens in full:", "Every place is free in full:"),
        # S2a — ja nb.sub (rendered)
        ("ソウル・釜山・済州 <b>109か所すべてが無料で記事まで開きます</b>",
         "ソウル・釜山・済州 <b>109か所（確認済み）は記事まで全部無料です</b>"),
        # S3a — ja nb.about (rendered)
        ("も記事まで開き、韓国語39フレーズと全ツールも無料。",
         "も記事まで無料、韓国語39フレーズと全ツールも同じく無料。"),
        # S4a — ja nb.mpD (rendered)
        ("一覧の109か所はすべて記事まで開いています",
         "一覧の109か所はすべて記事まで無料で読めます"),
        # S5a — tw nb.sub (rendered)
        ("首爾、釜山、濟州 <b>109 處全部免費開到完整條目</b>",
         "首爾、釜山、濟州 <b>109 處查核完成，完整條目全部免費</b>"),
        # S6a — tw nb.about (rendered)
        ("與其餘 102 處都開到完整條目，", "與其餘 102 處的完整條目全部免費，"),
        # S7a — tw nb.mpD (rendered)
        ("上面這份清單的 109 處全部開到完整條目",
         "上面這份清單的 109 處，完整條目全部免費"),
        # S8a — cn nb.sub (rendered)
        ("首尔、釜山、济州 <b>109 处全部免费开到完整条目</b>",
         "首尔、釜山、济州 <b>109 处核验完成，完整条目全部免费</b>"),
        # S9a — cn nb.about (rendered)
        ("与其余 102 处都开到完整条目，", "与其余 102 处的完整条目全部免费，"),
        # S10a — cn nb.mpD (rendered)
        ("上面这份清单的 109 处全部开到完整条目",
         "上面这份清单的 109 处，完整条目全部免费"),
        # S12a — es nb.mpD (rendered)
        ("Los 109 lugares de la lista están abiertos del todo:",
         "Los 109 lugares de la lista están completos y gratis:"),
        # S13 — es nb.about (rendered)
        ("Cada lugar se abre entero:", "Cada ficha se lee entera, gratis:"),
    ],
    ABOUT: [
        # R11
        ("all 109 places open in full in the browser",
         "all 109 places are free in full in the browser"),
    ],
    STATIC_JS: [
        # B1..B5 — the house banner the three script pages repaint in five languages
        ("Seoul, Busan, Jeju — every place open, no sign-up",
         "Seoul, Busan, Jeju — every place free, no sign-up"),
        ("Seúl, Busan, Jeju: cada lugar abierto, sin registro",
         "Seúl, Busan, Jeju: todos los lugares, gratis, sin registro"),
        ("ソウル・釜山・済州 — どの場所も開放、登録不要",
         "ソウル・釜山・済州 — どの場所も無料、登録不要"),
        ("首爾、釜山、濟州 — 每一處都開放，免註冊",
         "首爾、釜山、濟州 — 每一處都免費，免註冊"),
        ("首尔、釜山、济州 — 每一处都开放，免注册",
         "首尔、釜山、济州 — 每一处都免费，免注册"),
    ],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    total = 0
    problems = []
    for rel, rows in PATCHES.items():
        path = os.path.join(ROOT, rel)
        with open(path, encoding="utf-8") as fh:
            src = fh.read()
        out = src
        hits = 0
        for old, new in rows:
            n = out.count(old)
            if n == 0:
                problems.append(f"{rel}: NOT FOUND — {old[:60]}")
                continue
            if n > 1:
                problems.append(f"{rel}: {n} occurrences — {old[:60]}")
            out = out.replace(old, new)
            hits += n
        if out != src and not args.dry_run:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(out)
        print(f"{hits:3d}  {rel}")
        total += hits

    print(f"\n{total} rows replaced" + (" (dry run)" if args.dry_run else ""))

    # nothing may be left behind
    left = []
    for rel, rows in PATCHES.items():
        text = open(os.path.join(ROOT, rel), encoding="utf-8").read()
        for old, _new in rows:
            if old in text:
                left.append(f"{rel}: STILL PRESENT — {old[:50]}")
    for line in problems + left:
        print("FAIL", line)
    if problems or left:
        return 2
    print("OK — every row replaced once, nothing left behind")
    return 0


if __name__ == "__main__":
    sys.exit(main())
