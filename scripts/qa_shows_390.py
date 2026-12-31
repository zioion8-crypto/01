#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""390x844 (iPhone-class) check for the /shows/ Korea Now fact board.

Serves the repository on 127.0.0.1 and checks, in a real Chromium viewport:
  * sideways overflow (document scrollWidth and every element's right edge)
  * JavaScript console / page errors
  * broken images
  * the JSON-LD Event list parses and carries a date + venue for each run
  * visible text carries no Hangul and none of the banned brand tokens
  * <title> <= 60 and <meta description> <= 160

Usage:  python3 scripts/qa_shows_390.py [--shots] [--out PATH]
Screenshots default to /workspace/downloads/shows-390-en.png
"""
import functools
import http.server
import json
import os
import re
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
PORT = 8813
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

PROBE = r"""
() => {
  const W = window.innerWidth, over = [];
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && r.right > W + 0.5) {
      over.push({tag: el.tagName, cls: String(el.className || '').slice(0, 50), right: Math.round(r.right)});
    }
  });
  const imgs = [...document.images].map(i => ({src: i.getAttribute('src'), ok: i.complete && i.naturalWidth > 0}));
  const ld = [...document.querySelectorAll('script[type="application/ld+json"]')].map(s => s.textContent);
  return {
    sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
    over: over.slice(0, 8), overCount: over.length,
    imgs, ld, title: document.title,
    desc: (document.querySelector('meta[name=description]') || {}).content || '',
    canonical: (document.querySelector('link[rel=canonical]') || {}).href || '',
    text: document.body.innerText,
    cards: document.querySelectorAll('article.card').length,
    links: [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href')),
  };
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
    out = "/workspace/downloads/shows-390-en.png"
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    serve()
    base = "http://127.0.0.1:%d" % PORT
    fails = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                            user_agent=UA, is_mobile=True)
        pg = ctx.new_page()
        errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append("PAGEERROR " + str(e)))
        pg.goto(base + "/shows/", wait_until="load")
        pg.wait_for_timeout(500)
        r = pg.evaluate(PROBE)

        print("viewport 390x844 · scrollWidth", r["sw"], "· clientWidth", r["cw"])
        print("overflow elements:", r["overCount"], r["over"][:5])
        print("cards:", r["cards"], "· links:", len(r["links"]))

        if r["overCount"] or r["sw"] > r["cw"] + 0.5:
            fails.append("overflow")
        try:
            assert not errs, errs
            print("JS errors: 0")
        except AssertionError:
            fails.append("js-errors " + str(errs[:3]))
            print("JS errors:", errs[:3])
        broken = [i["src"] for i in r["imgs"] if not i["ok"]]
        print("images:", len(r["imgs"]), "· broken:", broken)
        if broken:
            fails.append("broken-images " + ",".join(broken))

        # JSON-LD
        events = []
        for raw in r["ld"]:
            doc = json.loads(raw)
            for node in doc.get("@graph", [doc]):
                if node.get("@type") in ("Event", "TheaterEvent", "MusicEvent", "PerformingArtsEvent"):
                    events.append(node)
        ev_ok = all(e.get("startDate") and e.get("endDate") and (e.get("location") or {}).get("name") for e in events)
        print("JSON-LD events:", len(events), "· all dated + located:", ev_ok)
        if not events or not ev_ok:
            fails.append("jsonld-events")

        # visible text policy
        hangul = re.findall(r"[\uac00-\ud7a3\u3130-\u318f]", r["text"])
        bad_tokens = re.findall(r"(?<![A-Za-z0-9_/-])KTB(?![A-Za-z0-9_/-])|圣经|聖經|G-2-N", r["text"])
        tilde = re.findall(r"\d\s*~\s*\d", r["text"])
        print("hangul:", len(hangul), "· banned tokens:", bad_tokens, "· date-range tilde:", tilde)
        if hangul:
            fails.append("hangul %d" % len(hangul))
        if bad_tokens:
            fails.append("banned-token")
        if tilde:
            fails.append("tilde-range")
        if len(r["title"]) > 60:
            fails.append("title-len %d" % len(r["title"]))
        if len(r["desc"]) > 160:
            fails.append("desc-len %d" % len(r["desc"]))
        print("title %d · desc %d · canonical %s" % (len(r["title"]), len(r["desc"]), r["canonical"]))
        if r["canonical"] != "https://koreatravelbible.com/shows/":
            fails.append("canonical")

        if shots:
            os.makedirs(os.path.dirname(out), exist_ok=True)
            pg.screenshot(path=out, full_page=True)
            print("screenshot:", out)
        b.close()
    print("RESULT", "FAIL " + ", ".join(fails) if fails else "PASS — overflow 0 · JS errors 0 · broken images 0")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
