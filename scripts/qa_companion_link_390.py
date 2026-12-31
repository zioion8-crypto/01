#!/usr/bin/env python3
"""390px QA for the EN live companion link pilot (/route/).

Serves work/01 on 127.0.0.1:8798 (or --live for the deployed URLs), then checks:
  * the change card, the checked stamp, the reassurance line, alerts, list badges
  * the share button copies the same ?s=… link and shows its note (companion_share)
  * 390px horizontal overflow 0, JS errors 0
  * no Hangul on the EN page, no affiliate link/script

    python3 scripts/qa_companion_link_390.py           # local files
    python3 scripts/qa_companion_link_390.py --live    # live URLs + screenshots to downloads/
"""
import functools
import http.server
import json
import os
import socketserver
import sys
import threading

os.environ.setdefault("LD_LIBRARY_PATH", ":".join([
    "/workspace/work-tmp/tablibs/root/usr/lib/x86_64-linux-gnu",
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
]))
from playwright.sync_api import sync_playwright  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
PORT = 8798
EXE = "/workspace/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome"
OUT = "/workspace/downloads"

TODAY = "/route/?s=10,4,9,16,74,15,70&qa=1"
NEWYEAR = "/route/?s=13,17,16,45,67&d=2027-01-01&qa=1"
FOUR = "/route/?s=13,17,45,67&qa=1"
INTRO = "/route/?qa=1"
BAD = "/route/?s=999,abc&qa=1"

PROBE = r"""
() => {
  const W = 390;
  const over = [];
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && r.right > W + 0.5) over.push({tag: el.tagName, cls: el.className || '', right: Math.round(r.right)});
  });
  const vis = id => { const el = document.getElementById(id); return !!el && !el.hidden; };
  const txt = id => { const el = document.getElementById(id); return el ? el.innerText : ''; };
  const raw = id => { const el = document.getElementById(id); return el ? el.textContent : ''; };
  const body = document.body.innerText;
  return {
    docScrollWidth: document.documentElement.scrollWidth,
    overflow: over.slice(0, 5),
    overflowCount: over.length,
    canScrollX: document.documentElement.scrollWidth > document.documentElement.clientWidth,
    title: document.title,
    descLen: [...((document.querySelector('meta[name=description]')||{}).content||'')].length,
    h1: (document.querySelector('h1')||{}).innerText,
    canon: (document.querySelector('link[rel=canonical]')||{}).href,
    state: {loading: vis('stateLoading'), intro: vis('stateIntro'), error: vis('stateError'), route: vis('stateRoute')},
    changeBox: raw('changeBox'),
    shareNote: txt('shareNote'),
    shareNoteVisible: vis('shareShareNote') || (document.getElementById('shareNote') && !document.getElementById('shareNote').hidden),
    listHead: txt('listHead'),
    listStamp: txt('listStamp'),
    stops: document.querySelectorAll('#stopList .stop').length,
    badges: [...document.querySelectorAll('#stopList .badge')].map(b => b.innerText),
    shareBtn: (document.querySelector('#shareBtn')||{}).innerText || '',
    hangul: /[가-힣]/.test(body),
    affiliate: /klook|kkday|airalo|tp-em\.com|travelpayouts|creem/i.test(document.documentElement.innerHTML),
    alertLinks: [...document.querySelectorAll('#changeBox a')].map(a => a.getAttribute('href')),
    introText: (raw('stateIntro') + ' ' + (document.getElementById('introBad') && !document.getElementById('introBad').hidden ? raw('introBad') : '')).slice(0, 5000)
  };
}
"""

CASES = [
    ("today", TODAY, {
        "state": "route",
        "must": ["What changed on this route today", "Checked 2026-12-31 09:40 KST",
                 "All 7 saved stops on this route are open as checked (2026-12-31 KST)", "Alerts for this date"],
        "stops": 7,
    }),
    ("newyear", NEWYEAR, {
        "state": "route",
        "must": ["What changes on this route on", "New Year's Day", "Closed", "Notice",
                 "N Seoul Tower", "Checked 2026-12-31 09:40 KST", "Alerts for this date"],
        "stops": 5,
    }),
    ("four", FOUR, {
        "state": "route",
        "must": ["What changed on this route today", "All 4 saved stops on this route are open as checked (2026-12-31 KST)"],
        "stops": 4,
    }),
    ("intro", INTRO, {"state": "intro", "must": ["Try a sample route", "Seoul day-1 route"], "stops": 0}),
    ("bad", BAD, {"state": "intro", "must": ["no valid place numbers"], "stops": 0}),
]


def serve():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def main():
    live = '--live' in sys.argv
    os.makedirs(OUT, exist_ok=True)
    base = 'https://koreatravelbible.com' if live else f'http://127.0.0.1:{PORT}'
    httpd = None if live else serve()
    rows, bad = [], []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=EXE, args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu"])
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        for name, path, want in CASES:
            pg = ctx.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
            pg.goto(base + path, wait_until="load", timeout=60000)
            if want["state"] == "route":
                pg.wait_for_function("() => !document.getElementById('stateRoute').hidden", timeout=20000)
            else:
                pg.wait_for_function("() => !document.getElementById('stateIntro').hidden", timeout=20000)
            pg.wait_for_timeout(300)
            m = pg.evaluate(PROBE)
            m["url"] = base + path
            m["jserrors"] = errs
            missing = [x for x in want["must"] if x not in (m["changeBox"] + "\n" + m["introText"] + "\n" + m["listStamp"] + "\n" + m["listHead"])]
            ok_state = m["state"][want["state"]]
            fails = []
            if not ok_state: fails.append("state")
            if missing: fails.append("text:" + str(missing))
            if m["stops"] != want["stops"]: fails.append(f"stops {m['stops']} != {want['stops']}")
            if m["overflowCount"] or m["canScrollX"]: fails.append("overflow")
            if errs: fails.append("js")
            if m["hangul"]: fails.append("hangul")
            if m["affiliate"]: fails.append("affiliate")
            m["fails"] = fails
            if fails: bad.append((name, fails))
            rows.append({k: v for k, v in m.items() if k not in ("changeBox", "introText")})
            rows[-1]["changeBoxHead"] = m["changeBox"][:420]

            # share button: clipboard path (navigator.share is undefined in headless Chromium)
            if name in ("today", "newyear"):
                pg.evaluate("""() => {
                  window.__copied = '';
                  try { Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: (t) => { window.__copied = t; return Promise.resolve(); } } }); } catch (e) {}
                }""")
                pg.click("#shareBtn")
                pg.wait_for_timeout(400)
                copied = pg.evaluate("() => window.__copied")
                sm = pg.evaluate(PROBE)
                rows[-1]["share"] = {"copied": copied, "note": sm["shareNote"], "noteVisible": sm["shareNoteVisible"]}
                if not copied or "/route/?s=" not in copied: bad.append((name, ["share-copy"]))
                if "Link copied" not in sm["shareNote"]: bad.append((name, ["share-note"]))
                pg.screenshot(path=f"{OUT}/companion-link-390-{name}-share.png")
                pg.evaluate("() => window.scrollTo(0, 0)")
                pg.wait_for_timeout(250)
            if name == "newyear":
                pg.screenshot(path=f"{OUT}/companion-link-390-en.png")
                pg.screenshot(path=f"{OUT}/companion-link-390-en-full.png", full_page=True)
            if name == "today":
                pg.screenshot(path=f"{OUT}/companion-link-390-today.png")
            pg.close()
        b.close()
    if httpd:
        httpd.shutdown()
    print(json.dumps(rows, ensure_ascii=False, indent=1))
    if bad:
        print("FAIL:", bad)
        return 1
    print("OK: 390px clean · change box + stamp + share copy + lists verified · no JS error · no Hangul · no affiliate")
    return 0


if __name__ == '__main__':
    sys.exit(main())
