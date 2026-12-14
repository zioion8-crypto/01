#!/usr/bin/env python3
"""2026-12-14 P1 (#111224) — the house banner and the footer line stop selling the pass.

Every page carried a 24-hour-pass house banner (five language variants) and a footer
sentence that said the site "stays free through the optional 24-hour pass from $2.99".
All 109 places, the 39 lines and the tools are free now, so the banner points at the
free list and the footer says what is true: the site is paid for by the affiliate
links. The banner keeps the same classes, so no CSS changes and no layout shift.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

BANNERS = {
 "en": """<a class="ktb-hb" data-ktb-placement="free-109" href="/hub/nearby/">
  <span class="ktb-hb-top">
    <span class="ktb-hb-txt">
      <span class="ktb-hb-k">109 places · 39 lines · all free</span>
      <b class="ktb-hb-t">Seoul, Busan, Jeju — every place open, no sign-up</b>
      <span class="ktb-hb-s">No pass · no account · the 109-pin map file (.kml) is free too</span>
    </span>
    <span class="ktb-hb-go">Open the 109 →</span>
  </span>
</a>""",
 "ja": """<a class="ktb-hb" data-ktb-placement="free-109" href="/hub/nearby/">
  <span class="ktb-hb-top">
    <span class="ktb-hb-txt">
      <span class="ktb-hb-k">109か所・39フレーズ・すべて無料</span>
      <b class="ktb-hb-t">ソウル・釜山・済州の109か所を、登録なしで全部開放</b>
      <span class="ktb-hb-s">パス不要・アカウント不要・109ピン地図ファイル（.kml）も無料</span>
    </span>
    <span class="ktb-hb-go">109か所を開く →</span>
  </span>
</a>""",
 "tw": """<a class="ktb-hb" data-ktb-placement="free-109" href="/hub/nearby/">
  <span class="ktb-hb-top">
    <span class="ktb-hb-txt">
      <span class="ktb-hb-k">109 處・39 句・全部免費</span>
      <b class="ktb-hb-t">首爾、釜山、濟州 109 處，免註冊全部開放</b>
      <span class="ktb-hb-s">免通行證・免帳號・109 釘點地圖檔（.kml）也免費</span>
    </span>
    <span class="ktb-hb-go">開啟 109 處 →</span>
  </span>
</a>""",
 "cn": """<a class="ktb-hb" data-ktb-placement="free-109" href="/hub/nearby/">
  <span class="ktb-hb-top">
    <span class="ktb-hb-txt">
      <span class="ktb-hb-k">109 处・39 句・全部免费</span>
      <b class="ktb-hb-t">首尔、釜山、济州 109 处，免注册全部开放</b>
      <span class="ktb-hb-s">免通行证・免账号・109 钉点地图文件（.kml）也免费</span>
    </span>
    <span class="ktb-hb-go">打开 109 处 →</span>
  </span>
</a>""",
 "es": """<a class="ktb-hb" data-ktb-placement="free-109" href="/hub/nearby/">
  <span class="ktb-hb-top">
    <span class="ktb-hb-txt">
      <span class="ktb-hb-k">109 lugares · 39 frases · todo gratis</span>
      <b class="ktb-hb-t">Seúl, Busan, Jeju: los 109 lugares abiertos, sin registro</b>
      <span class="ktb-hb-s">Sin pase · sin cuenta · el archivo de mapa (.kml) también es gratis</span>
    </span>
    <span class="ktb-hb-go">Abrir los 109 →</span>
  </span>
</a>""",
}

MARKERS = [
    ("24-hour pass · $2.99", "en"),
    ("24時間パス · $2.99", "ja"),
    ("24 小時通行證 · $2.99", "tw"),
    ("24 小时通行证 · $2.99", "cn"),
    ("Pase de 24 horas · $2.99", "es"),
]

FOOT_EN = ('<p><b>No ad scripts:</b> this site carries no advertising network and writes no ad '
           'cookie — no page loads an ad script. It stays free through the affiliate links, each '
           'marked as sponsored where it appears. Details in the '
           '<a href="/privacy.html">Privacy Policy</a>.</p>')


def main() -> int:
    changed = 0
    for f in sorted(ROOT.glob("**/*.html")):
        s = f.read_text(encoding="utf-8")
        m = re.search(r'<a class="ktb-hb".*?</a>', s, re.S)
        if m:
            block = m.group(0)
            lang = next((l for mark, l in MARKERS if mark in block), None)
            if lang is None:
                print("UNKNOWN BANNER", f)
            else:
                s = s[:m.start()] + BANNERS[lang] + s[m.end():]
                changed += 1
        s = s.replace(
            '<p><b>No ad scripts:</b> this site carries no advertising network and writes no ad cookie — '
            'no page loads an ad script. It stays free through the optional 24-hour pass from $2.99 and '
            'through the affiliate links, each marked as sponsored where it appears. Details in the '
            '<a href="/privacy.html">Privacy Policy</a>.</p>', FOOT_EN)
        f.write_text(s, encoding="utf-8")
    print(f"replaced {changed} house banners")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
