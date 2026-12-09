#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Local QA for /tools/night-arrival/ and /cn/night-arrival/.

Serves the repository on 127.0.0.1 and, in a 390x844 iPhone-class viewport,
checks for sideways overflow, JavaScript errors, the calculator's answers for
representative landing times, and the language switch (ja / zh-Hant / es).
Screenshots go to /workspace/downloads/.

    python3 scripts/qa_night_arrival.py [--shots]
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
PORT = 8807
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

        pg.goto(base + "/tools/night-arrival/", wait_until="load")
        pg.wait_for_timeout(500)
        log.append(("EN", pg.evaluate(PROBE)))
        log.append(("EN calc 22:30 T1 Myeongdong", pg.inner_text("#out")))
        if shots:
            pg.screenshot(path="/workspace/downloads/night-arrival-390-en.png", full_page=True)

        for t, label in (("01:00", "01:00"), ("03:00", "03:00"), ("04:30", "04:30")):
            pg.fill("#land", t)
            pg.dispatch_event("#land", "input")
            pg.wait_for_timeout(150)
            log.append(("T1 " + label, pg.inner_text("#out")))
        pg.fill("#land", "21:00")
        pg.dispatch_event("#land", "input")
        pg.select_option("#dest", "gangnam")
        pg.wait_for_timeout(150)
        log.append(("T1 21:00 Gangnam", pg.inner_text("#out")))
        pg.click('#term button[data-term="t2"]')
        pg.select_option("#dest", "jamsil")
        pg.wait_for_timeout(150)
        log.append(("T2 21:00 Jamsil", pg.inner_text("#out")))

        for lg in ("ja", "tw", "cn", "es"):
            pg.click('.langs button[data-lang="%s"]' % lg)
            pg.wait_for_timeout(250)
            log.append((lg.upper(), pg.evaluate(PROBE)))
            log.append((lg + " h1", pg.inner_text("h1")))
            log.append((lg + " table", pg.inner_text("table.mt tbody tr:nth-child(1)")))
            log.append((lg + " calc", pg.inner_text("#out")))
            if shots:
                pg.screenshot(path="/workspace/downloads/night-arrival-390-%s.png" % lg, full_page=True)

        pg.goto(base + "/cn/night-arrival/", wait_until="load")
        log.append(("CN", pg.evaluate(PROBE)))
        log.append(("CN h1", pg.inner_text("h1")))
        if shots:
            pg.screenshot(path="/workspace/downloads/night-arrival-390-cn-static.png", full_page=True)
        log.append(("JS errors", errs))
        b.close()
    for k, v in log:
        if isinstance(v, dict):
            print("== %s %s" % (k, json.dumps(v, ensure_ascii=False)))
        else:
            print("== %s\n%s\n" % (k, v))


if __name__ == "__main__":
    main()
