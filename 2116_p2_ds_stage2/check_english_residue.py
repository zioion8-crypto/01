#!/usr/bin/env python3
"""Stage 2 · does any English still print on the ja / tw / es screens?

JQ's retest (2026-12-15) found the house banner, the legal footer and the checklist
form still in English under /tools/order-card/ and /tools/day-route/. This reads the
rendered text of each page in each language and reports every line that is still
English: it takes the leaf text nodes plus the two notice paragraphs (whose text is
split by <b>/<span>), and flags anything that reads as an English sentence — a word
from a small English word list with no Korean/Japanese/Han character in the line.

Usage: python3 2116_p2_ds_stage2/check_english_residue.py
"""
import json
import os
import pathlib
import re
import subprocess
import sys
import time

os.environ["LD_LIBRARY_PATH"] = ":".join([
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
])
from playwright.sync_api import sync_playwright  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
PORT = 8128
BASE = f"http://127.0.0.1:{PORT}"
CJK = re.compile(r"[\uac00-\ud7a3\u3040-\u30ff\u3400-\u9fff]")
EN = re.compile(r"\b(the|and|your|this|with|from|please|tap|free|places?|open|map|hours|price|account|"
                r"links?|booking|privacy|terms|about|contact|works|offline|cookie|script|network|"
                r"is|are|of|for|to|on|in|you|we|it)\b", re.I)
SKIP = re.compile(r"^(EN|ES|KTC|Korea Travel Bible|Google|Naver|Trip\.com|Klook|KKday|T-money|WOWPASS|"
                  r"Apple Pay|Olive Young|Airbnb|Seori|KTB|Arex|AREX|Incheon|Seoul|Busan|Jeju|"
                  r"Copyright|©)")
PAGES = [("order-card", "/tools/order-card/?lang={lg}&qa=1"),
         ("day-route", "/tools/day-route/?lang={lg}&qa=1")]


def main() -> int:
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=str(ROOT), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    bad_total = 0
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            ctx = b.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
            pg = ctx.new_page()
            for name, tpl in PAGES:
                for lg in ("ja", "tw", "es"):
                    pg.goto(BASE + tpl.format(lg=lg), wait_until="load")
                    pg.wait_for_timeout(1400)
                    txt = pg.evaluate("""() => {
                      const out = [];
                      const push = t => { t = (t || '').replace(/\\s+/g, ' ').trim(); if (t) out.push(t); };
                      document.querySelectorAll('body *').forEach(e => {
                        if (e.children.length === 0) push(e.textContent);
                      });
                      document.querySelectorAll('footer.ktb-legal p, .ktb-hb, .ktb-lead-inline').forEach(e => push(e.textContent));
                      return [...new Set(out)];
                    }""")
                    bad = [t for t in txt if EN.search(t) and not CJK.search(t) and not SKIP.match(t)]
                    bad_total += len(bad)
                    print(json.dumps({"page": name, "lang": lg, "lines": len(txt),
                                      "english_left": len(bad), "examples": bad[:8]}, ensure_ascii=False))
            b.close()
    finally:
        srv.terminate()
    print("RESIDUE", bad_total)
    return 1 if bad_total else 0


if __name__ == "__main__":
    raise SystemExit(main())
