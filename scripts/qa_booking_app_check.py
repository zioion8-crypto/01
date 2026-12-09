#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Local QA for /tools/booking-app-check/ and /cn/booking-app-check/.

Serves the repository on 127.0.0.1 and, in a 390x844 iPhone-class viewport,
checks sideways overflow, JavaScript errors, what the checker answers for each
channel, the language switch and the script-free Chinese mirror.
Screenshots go to /workspace/downloads/.

    python3 scripts/qa_booking_app_check.py [--shots]
"""
import functools
import http.server
import json
import os
import socketserver
import sys
import threading

os.environ["LD_LIBRARY_PATH"] = ":".join([
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
])
from playwright.sync_api import sync_playwright  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8812
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

PROBE = """
() => {
  const W = window.innerWidth, over = [];
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && r.right > W + 0.5) {
      over.push({tag: el.tagName, cls: String(el.className || '').slice(0, 40), right: Math.round(r.right)});
    }
  });
  return {sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
          over: over.slice(0, 8), title: document.title, lang: document.documentElement.lang};
}
"""


def serve():
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

    class TS(socketserver.ThreadingMixIn, socketserver.TCPServer):
        allow_reuse_address = True
        daemon_threads = True

    httpd = TS(("127.0.0.1", PORT), functools.partial(H, directory=ROOT))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def pick(pg, group, attr, value):
    pg.click('#%s button[%s="%s"]' % (group, attr, value))
    pg.wait_for_timeout(80)


def main():
    shots = "--shots" in sys.argv
    serve()
    base = "http://127.0.0.1:%d" % PORT
    log = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                            user_agent=UA, is_mobile=True)
        pg = ctx.new_page()
        errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append("PAGEERROR " + str(e)))

        pg.goto(base + "/tools/booking-app-check/", wait_until="load")
        pg.wait_for_timeout(350)
        log.append(("EN", pg.evaluate(PROBE)))
        log.append(("EN default", pg.inner_text("#out")))
        if shots:
            pg.screenshot(path="/workspace/downloads/booking-app-check-390-en.png", full_page=True)

        cases = [
            ("catchtable", "0", "1", "You can book it yourself"),
            ("catchtable", "0", "0", "Book it, but only where no deposit is asked"),
            ("naver", "0", "1", "Naver Map works"),
            ("naver", "1", "1", "Either route works"),
            ("tabling", "0", "1", "You cannot join this queue"),
            ("tokening", None, None, None),
        ]
        for ch, kr, card, want in cases[:5]:
            pick(pg, "channel", "data-ch", ch)
            pick(pg, "kr", "data-kr", kr)
            pick(pg, "card", "data-card", card)
            out = pg.inner_text("#out")
            log.append(("%s kr=%s card=%s" % (ch, kr, card), out))
            assert want in out, (ch, kr, card, out)

        # kakao with a Korean number and card
        pick(pg, "channel", "data-ch", "kakao")
        pick(pg, "kr", "data-kr", "1")
        pick(pg, "card", "data-card", "1")
        out = pg.inner_text("#out")
        log.append(("kakao kr=1 card=1", out))
        assert "Booking works" in out, out

        # phone only
        pick(pg, "channel", "data-ch", "phone")
        out = pg.inner_text("#out")
        log.append(("phone", out))
        assert "Phone is still how most of Korea books" in out, out

        # unknown
        pick(pg, "channel", "data-ch", "unknown")
        out = pg.inner_text("#out")
        log.append(("unknown", out))
        assert "Find the restaurant in CATCHTABLE Global first" in out, out
        if shots:
            pg.screenshot(path="/workspace/downloads/booking-app-check-390-unknown.png", full_page=True)

        # the answer is recomputed after the language changes too
        for lg in ("ja", "tw", "cn", "es"):
            pg.click('.langs button[data-lang="%s"]' % lg)
            pg.wait_for_timeout(220)
            log.append((lg.upper(), pg.evaluate(PROBE)))
            log.append((lg + " h1", pg.inner_text("h1")))
            log.append((lg + " out", pg.inner_text("#out")))
            log.append((lg + " row1", pg.inner_text("table.mt tbody tr:nth-child(1)")))
            if shots:
                pg.screenshot(path="/workspace/downloads/booking-app-check-390-%s.png" % lg, full_page=True)

        # the Chinese mirror, no script at all
        pg.goto(base + "/cn/booking-app-check/", wait_until="load")
        pg.wait_for_timeout(250)
        log.append(("CN", pg.evaluate(PROBE)))
        log.append(("CN h1", pg.inner_text("h1")))
        log.append(("CN table", pg.inner_text("table tbody tr:nth-child(2)")))
        if shots:
            pg.screenshot(path="/workspace/downloads/booking-app-check-390-cn-static.png", full_page=True)
        log.append(("JS errors", errs))
        b.close()

    for k, v in log:
        if isinstance(v, dict):
            print("== %s %s" % (k, json.dumps(v, ensure_ascii=False)))
        else:
            print("== %s\n%s\n" % (k, v))


if __name__ == "__main__":
    main()
