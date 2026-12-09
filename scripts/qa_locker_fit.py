#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Local QA for /tools/locker-fit/ and /cn/locker-fit/.

Serves the repository on 127.0.0.1 and, in a 390x844 iPhone-class viewport,
checks sideways overflow, JavaScript errors, what the checker answers for
representative suitcases, the fee arithmetic, and the language switch.
Screenshots go to /workspace/downloads/.

    python3 scripts/qa_locker_fit.py [--shots]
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
PORT = 8811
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

        pg.goto(base + "/tools/locker-fit/", wait_until="load")
        pg.wait_for_timeout(400)
        log.append(("EN", pg.evaluate(PROBE)))
        log.append(("EN default 65x27x42", pg.inner_text("#out")))
        if shots:
            pg.screenshot(path="/workspace/downloads/locker-fit-390-en.png", full_page=True)

        for inch in ("20", "24", "28", "32"):
            pg.click('#presets button[data-inch="%s"]' % inch)
            pg.wait_for_timeout(120)
            log.append(("preset " + inch, pg.inner_text("#out")))

        # a 20-inch case must be the S box; the fee has to be the published one
        pg.click('#presets button[data-inch="20"]')
        pg.wait_for_timeout(100)
        out = pg.inner_text("#out")
        assert "S" in out, out
        assert "\u20a92,200" in out, out
        # 24 inches: only L, and six hours costs 4,400 + 2 x 1,000
        pg.click('#presets button[data-inch="24"]')
        pg.select_option("#hours", "6")
        pg.wait_for_timeout(150)
        out = pg.inner_text("#out")
        log.append(("24in 6h", out))
        assert "\u20a96,400" in out, out
        # weekend price for the same case: 6,100 + 2,000
        pg.click('#when button[data-we="1"]')
        pg.wait_for_timeout(150)
        out = pg.inner_text("#out")
        log.append(("24in 6h weekend", out))
        assert "\u20a98,100" in out, out
        pg.click('#when button[data-we="0"]')
        pg.select_option("#hours", "4")

        # hand-typed case longer than the L box is deep: no box, the counter is named
        for fid, val in (("w", "100"), ("d", "45"), ("h", "55")):
            pg.fill("#" + fid, val)
            pg.dispatch_event("#" + fid, "input")
        pg.wait_for_timeout(150)
        out = pg.inner_text("#out")
        log.append(("oversize 100x45x55", out))
        assert "No T-Locker box" in out, out
        if shots:
            pg.screenshot(path="/workspace/downloads/locker-fit-390-oversize.png", full_page=True)

        # a backpack
        for fid, val in (("w", "30"), ("d", "20"), ("h", "45")):
            pg.fill("#" + fid, val)
            pg.dispatch_event("#" + fid, "input")
        pg.wait_for_timeout(150)
        log.append(("backpack 30x20x45", pg.inner_text("#out")))

        for lg in ("ja", "tw", "cn", "es"):
            pg.click('.langs button[data-lang="%s"]' % lg)
            pg.wait_for_timeout(250)
            log.append((lg.upper(), pg.evaluate(PROBE)))
            log.append((lg + " h1", pg.inner_text("h1")))
            log.append((lg + " table", pg.inner_text("table.mt tbody tr:nth-child(1)")))
            log.append((lg + " calc", pg.inner_text("#out")))
            if shots:
                pg.screenshot(path="/workspace/downloads/locker-fit-390-%s.png" % lg, full_page=True)

        pg.goto(base + "/cn/locker-fit/", wait_until="load")
        log.append(("CN", pg.evaluate(PROBE)))
        log.append(("CN h1", pg.inner_text("h1")))
        if shots:
            pg.screenshot(path="/workspace/downloads/locker-fit-390-cn-static.png", full_page=True)
        log.append(("JS errors", errs))
        b.close()

    for k, v in log:
        if isinstance(v, dict):
            print("== %s %s" % (k, json.dumps(v, ensure_ascii=False)))
        else:
            print("== %s\n%s\n" % (k, v))


if __name__ == "__main__":
    main()
