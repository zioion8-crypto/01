#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Element-level shots of /tools/night-arrival/ (calculator, table, route cards)
at 390px, written to /workspace/downloads/. Usage: python3 scripts/shot_night_parts.py"""
import functools
import http.server
import os
import socketserver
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
PORT = 8813


def main():
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

    class TS(socketserver.ThreadingMixIn, socketserver.TCPServer):
        allow_reuse_address = True
        daemon_threads = True

    httpd = TS(("127.0.0.1", PORT), functools.partial(H, directory=ROOT))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:%d" % PORT
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        pg = ctx.new_page()
        pg.goto(base + "/tools/night-arrival/", wait_until="load")
        pg.wait_for_timeout(400)
        for sel, name in (("#calc", "calc"), ("#table", "table"), ("#night-bus", "routes"),
                          ("#gap", "gap"), ("#answer", "answer")):
            el = pg.query_selector(sel)
            if el:
                el.screenshot(path="/workspace/downloads/na-part-%s.png" % name)
        pg.goto(base + "/cn/night-arrival/", wait_until="load")
        el = pg.query_selector(".panel:nth-of-type(2)")
        if el:
            el.screenshot(path="/workspace/downloads/na-part-cn-band.png")
        b.close()
    print("done")


if __name__ == "__main__":
    main()
