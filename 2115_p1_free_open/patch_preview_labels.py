#!/usr/bin/env python3
"""2026-12-14 P1 (#111224) — the last "free preview" labels.

After the pivot nothing is a preview: /free/ is the 109-place + map-file page and the
map file itself is free. These are the nav labels and section heads that still called
it a preview, plus the two remaining "9 free places" sentences.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KML = "/free/Korea_Local_Guide_Spots_109.kml"

PAIRS = [
 # nav labels that point at the free map file / the 109 places
 ('freeSheet:"Free preview map (A4)"', 'freeSheet:"The 109 places &amp; map file (free)"'),
 ('freeSheet:"無料プレビューマップ（A4）"', 'freeSheet:"109か所と地図ファイル（無料）"'),
 ('freeSheet:"免費預覽地圖（A4）"', 'freeSheet:"109 處與地圖檔（免費）"'),
 ('freeSheet:"免费预览地图（A4）"', 'freeSheet:"109 处与地图文件（免费）"'),
 ('freeSheet:"Mapa de vista previa (A4)"', 'freeSheet:"Los 109 lugares y el mapa (gratis)"'),
 ('freeSheet:"無料プレビューマップ (A4)"', 'freeSheet:"109か所と地図ファイル（無料）"'),
 ('freeSheet:"免費預覽地圖 (A4)"', 'freeSheet:"109 處與地圖檔（免費）"'),
 ('freeSheet:"免费预览地图 (A4)"', 'freeSheet:"109 处与地图文件（免费）"'),
 ('freeMap:"Free preview map (A4)"', 'freeMap:"The 109 places &amp; map file (free)"'),
 ('freeMap:"無料プレビューマップ (A4)"', 'freeMap:"109か所と地図ファイル（無料）"'),
 ('freeMap:"免費預覽地圖 (A4)"', 'freeMap:"109 處與地圖檔（免費）"'),
 ('freeMap:"免费预览地图 (A4)"', 'freeMap:"109 处与地图文件（免费）"'),
 ('freeMap:"Mapa de vista previa (A4)"', 'freeMap:"Los 109 lugares y el mapa (gratis)"'),
 ('<a href="/free/" data-i18n="freeSheet">Free preview map (A4)</a>',
  '<a href="' + KML + '" download="Korea_Local_Guide_Spots_109.kml" data-i18n="freeSheet">The 109 places &amp; map file (free)</a>'),
 ('<a href="/free/" data-i18n="freeMap">Free preview map (A4)</a>',
  '<a href="' + KML + '" download="Korea_Local_Guide_Spots_109.kml" data-i18n="freeMap">The 109 places &amp; map file (free)</a>'),
 # the section heads that still said "free preview"
 ('<p class="fs-lead">從這裡開始 · 免費預覽＋Plus</p>', '<p class="fs-lead">從這裡開始 · 全部免費</p>'),
 ('aria-label="免費預覽"', 'aria-label="免費工具"'),
 ('<p class="fs-lead">ここから · 無料プレビュー＋プラス</p>', '<p class="fs-lead">ここから · すべて無料</p>'),
 ('aria-label="無料プレビュー"', 'aria-label="無料ツール"'),
 ('<p class="fs-lead">从这里开始 · 免费预览 · 免注册</p>', '<p class="fs-lead">从这里开始 · 全部免费 · 免注册</p>'),
 ('aria-label="免费预览"', 'aria-label="免费工具"'),
 ('<h2><span class="n">＋</span>免费预览与免费工具（不用登录）</h2>',
  '<h2><span class="n">＋</span>免费工具与 109 处地点（不用登录）</h2>'),
 # the two "9 free places" sentences left
 ('<a class="cta" href="/hub/nearby/?lang=en">9 free places — day-1 route + Busan · Jeju, with the Korean name ↗</a>',
  '<a class="cta" href="/hub/nearby/?lang=en">All 109 places, free — hours, prices and the Korean name on each ↗</a>'),
 ('<a href="/free/">免费预览地图</a>', '<a href="' + KML + '" download="Korea_Local_Guide_Spots_109.kml">109 钉点地图文件（.kml）</a>'),
 ('<a href="/free/">무료 프리뷰 지도</a>', '<a href="' + KML + '">109핀 지도 파일(.kml)</a>'),
]


def main() -> int:
    files = list(ROOT.glob("**/*.html")) + [ROOT / "llms.txt"]
    n = 0
    for f in files:
        s = f.read_text(encoding="utf-8")
        o = s
        for a, b in PAIRS:
            s = s.replace(a, b)
        # llms.txt sentence
        s = s.replace("Each stop carries one verified place with its Naver Map link (all 109 open free), a rain plan",
                      "Each stop carries one verified place with its Naver Map link (all 109 places are free), a rain plan")
        if s != o:
            f.write_text(s, encoding="utf-8")
            n += 1
    print(f"touched {n} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
