#!/usr/bin/env python3
"""390px QA for the stay one-page pilot (/stay/).

Serves work/01 on 127.0.0.1:8799 (or --live for the deployed URLs), then checks:
  * intro: generator form, two No.1 pilot cards, six area cards
  * stay page: stay name, today's open places, alerts, map searches, host
    check-in messages (EN/ZH/JA) and the A4 print card
  * copy link + message copy through a stubbed clipboard
  * @media print shows only the welcome card
  * 390px horizontal overflow 0, JS errors 0, broken images 0
  * no Hangul on the EN page, no affiliate link/script, no banned brand tokens

    python3 scripts/qa_stay_390.py           # local files
    python3 scripts/qa_stay_390.py --live    # live URLs + screenshots to downloads/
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
PORT = 8799
EXE = "/workspace/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome"
OUT = "/workspace/downloads"

INTRO = "/stay/?qa=1"
HONGDAE = "/stay/?h=Hongdae%20Stay%20No.1&area=hongdae&qa=1"
MYEONGDONG = "/stay/?h=Myeongdong%20Stay%20No.1&area=myeongdong&qa=1"
INVALID = "/stay/?area=nowhere&qa=1"
NAMEONLY = "/stay/?h=Test%20Stay&qa=1"

AREA_COUNTS = {"hongdae": 8, "myeongdong": 4, "euljiro": 8, "seongsu": 10, "haeundae": 4, "jeju": 8}

PROBE = r"""
() => {
  const W = 390;
  const over = [];
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && r.right > W + 0.5) over.push({tag: el.tagName, cls: String(el.className || '').slice(0, 40), right: Math.round(r.right)});
  });
  const vis = id => { const el = document.getElementById(id); return !!el && !el.hidden; };
  const txt = id => { const el = document.getElementById(id); return el ? el.innerText : ''; };
  const imgs = [...document.querySelectorAll('img')].map(i => ({src: i.getAttribute('src'), ok: i.complete && i.naturalWidth > 0}));
  const body = document.body.innerText;
  return {
    docScrollWidth: document.documentElement.scrollWidth,
    overflow: over.slice(0, 6),
    overflowCount: over.length,
    canScrollX: document.documentElement.scrollWidth > document.documentElement.clientWidth,
    title: document.title,
    descLen: [...((document.querySelector('meta[name=description]')||{}).content||'')].length,
    h1: (document.querySelector('h1')||{}).innerText,
    canon: (document.querySelector('link[rel=canonical]')||{}).href,
    state: {loading: vis('stateLoading'), intro: vis('stateIntro'), error: vis('stateError'), stay: vis('stateStay')},
    introBad: vis('introBad'),
    stayName: (document.getElementById('stayName')||{}).value || '',
    areaSel: (document.getElementById('areaSel')||{}).value || '',
    introText: txt('stateIntro').slice(0, 4000),
    pageText: document.body.innerText.slice(0, 8000),
    stayTitle: txt('stayTitle'),
    stayArea: txt('stayArea'),
    stayDate: txt('stayDate'),
    todayStamp: txt('todayStamp'),
    todaySum: txt('todaySum'),
    weather: txt('weatherLine'),
    tomorrow: txt('tomorrowLine'),
    spots: document.querySelectorAll('#spotList .spot').length,
    badges: [...document.querySelectorAll('#spotList .badge')].map(b => b.innerText),
    spotFirst: (document.querySelector('#spotList .spot h3')||{}).innerText || '',
    alerts: document.querySelectorAll('#alertList li').length,
    alertStamp: txt('alertStamp'),
    alertAll: txt('alertAll'),
    alertFirst: (document.querySelector('#alertList .abrief')||{}).innerText || '',
    quick: [...document.querySelectorAll('#quickGrid a')].map(a => a.getAttribute('href')),
    quickText: [...document.querySelectorAll('#quickGrid .qbtn')].map(a => a.innerText.replace(/\n/g, ' ')),
    msgs: [...document.querySelectorAll('.msgbtn')].map(b => b.getAttribute('data-lang')),
    msgPreview: txt('msgPreview'),
    pcStay: txt('pcStay'),
    pcUrl: txt('pcUrl'),
    pcChecked: txt('pcChecked'),
    pcNear: txt('pcNear'),
    printCardScreen: (document.getElementById('printCard')||{}).offsetParent !== null,
    imgs: imgs,
    imgsBroken: imgs.filter(i => !i.ok).length,
    hangul: /[가-힣]/.test(body),
    banned: /(?<![A-Za-z0-9_/-])KTB(?![A-Za-z0-9_/-])|圣经|聖經|G-2-N/.test(body),
    affiliate: /klook|kkday|airalo|tp-em\.com|travelpayouts|creem/i.test(document.documentElement.innerHTML),
    urlBox: (document.getElementById('urlBox')||{}).value || '',
    copyNote: txt('copyNote'),
    copyNoteVis: !!(document.getElementById('copyNote') && !document.getElementById('copyNote').hidden),
    msgNote: txt('msgNote'),
    msgNoteVis: !!(document.getElementById('msgNote') && !document.getElementById('msgNote').hidden),
  };
}
"""

PRINT_PROBE = r"""
() => {
  const card = document.getElementById('printCard');
  const cs = card ? getComputedStyle(card) : null;
  const hdr = document.querySelector('header');
  const hs = hdr ? getComputedStyle(hdr) : null;
  const main = document.querySelector('main');
  const ms = main ? getComputedStyle(main) : null;
  const rect = card ? card.getBoundingClientRect() : null;
  return {
    cardDisplay: cs ? cs.display : '',
    cardWidth: rect ? Math.round(rect.width) : 0,
    cardHeight: rect ? Math.round(rect.height) : 0,
    headerDisplay: hs ? hs.display : '',
    mainWidth: ms ? Math.round(main.getBoundingClientRect().width) : 0
  };
}
"""

CASES = [
    ("hongdae", HONGDAE, {"stay": True, "spots": 8, "title": "Hongdae Stay No.1",
                          "must": ["Hongdae & Mapo", "Open near you today", "Alerts today",
                                   "Around your stay", "For the host", "Checked 2026-12-31 09:40 KST"]}),
    ("myeongdong", MYEONGDONG, {"stay": True, "spots": 4, "title": "Myeongdong Stay No.1",
                                "must": ["Myeongdong & Namdaemun", "Open near you today", "Alerts today"]}),
]


def serve():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def wait_stay(pg):
    pg.wait_for_function("() => { const e = document.getElementById('stateStay'); return e && !e.hidden; }", timeout=20000)


def wait_intro(pg):
    pg.wait_for_function("() => { const e = document.getElementById('stateIntro'); return e && !e.hidden; }", timeout=20000)


def main():
    live = '--live' in sys.argv
    os.makedirs(OUT, exist_ok=True)
    base = 'https://koreatravelbible.com' if live else f'http://127.0.0.1:{PORT}'
    httpd = None if live else serve()
    rows, bad = [], []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=EXE, args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu"])
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        ctx.add_init_script("""window.__copied = ''; try { Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: (t) => { window.__copied = t; return Promise.resolve(); } } }); } catch (e) {}""")

        for name, path, want in CASES:
            pg = ctx.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
            pg.goto(base + path, wait_until="load", timeout=60000)
            wait_stay(pg)
            pg.wait_for_timeout(300)
            m = pg.evaluate(PROBE)
            m["url"] = base + path
            m["jserrors"] = errs
            fails = []
            if not m["state"]["stay"]: fails.append("state")
            if m["stayTitle"] != want["title"]: fails.append("title:" + m["stayTitle"])
            if m["spots"] != want["spots"]: fails.append(f"spots {m['spots']} != {want['spots']}")
            missing = [x for x in want["must"] if x not in m["pageText"]]
            if missing: fails.append("text:" + str(missing))
            if m["overflowCount"] or m["canScrollX"]: fails.append("overflow")
            if errs: fails.append("js")
            if m["imgsBroken"]: fails.append("img:" + str([i for i in m["imgs"] if not i["ok"]]))
            if m["hangul"]: fails.append("hangul")
            if m["banned"]: fails.append("banned")
            if m["affiliate"]: fails.append("affiliate")
            if m["alerts"] != 4: fails.append("alerts != 4: %s" % m["alerts"])
            if len(m["quick"]) != 4: fails.append("quick != 4")
            if sorted(m["msgs"]) != ["en", "ja", "zh"]: fails.append("msg buttons")
            if m["pcStay"] != want["title"]: fails.append("pcStay")
            if not m["printCardScreen"]: fails.append("print card preview missing")
            m["fails"] = fails
            if fails: bad.append((name, fails))
            rows.append({k: v for k, v in m.items() if k not in ("introText", "msgPreview", "pageText")})

            if name == "hongdae":
                # copy link button
                pg.click("#copyLinkBtn")
                pg.wait_for_timeout(250)
                cp = pg.evaluate("() => ({copied: window.__copied, note: document.getElementById('copyNote').innerText, vis: !document.getElementById('copyNote').hidden})")
                rows[-1]["copyLink"] = cp
                if "/stay/?h=Hongdae%20Stay%20No.1&area=hongdae" not in cp["copied"]: bad.append((name, ["copy-link"]))
                if "Link copied" not in cp["note"] or not cp["vis"]: bad.append((name, ["copy-note"]))
                # check-in message buttons
                got = {}
                for lg in ("en", "zh", "ja"):
                    pg.click('.msgbtn[data-lang="%s"]' % lg)
                    pg.wait_for_timeout(200)
                    got[lg] = pg.evaluate("() => ({copied: window.__copied, note: document.getElementById('msgNote').innerText})")
                rows[-1]["msgs"] = got
                if "Welcome to Hongdae Stay No.1!" not in got["en"]["copied"]: bad.append((name, ["msg-en"]))
                if "欢迎入住Hongdae Stay No.1" not in got["zh"]["copied"]: bad.append((name, ["msg-zh"]))
                if "ようこそ Hongdae Stay No.1" not in got["ja"]["copied"]: bad.append((name, ["msg-ja"]))
                if "/stay/?h=Hongdae%20Stay%20No.1&area=hongdae" not in got["en"]["copied"]: bad.append((name, ["msg-url"]))
                if "Copied the English check-in message." not in got["en"]["note"]: bad.append((name, ["msg-note"]))
                # print media
                pg.emulate_media(media="print")
                pg.wait_for_timeout(150)
                pm = pg.evaluate(PRINT_PROBE)
                rows[-1]["print"] = pm
                if pm["cardDisplay"] == "none": bad.append((name, ["print-card-hidden"]))
                if pm["headerDisplay"] != "none": bad.append((name, ["print-header-shown"]))
                pg.emulate_media(media="screen")
                pg.wait_for_timeout(100)
            if live:
                shot = os.path.join(OUT, "stay-390-%s.png" % name)
                pg.evaluate("() => window.scrollTo(0, 0)")
                pg.wait_for_timeout(200)
                pg.screenshot(path=shot)
                rows[-1]["shot"] = shot
            pg.close()

        # all six areas: spot count matches spots.json + no overflow
        for key, cnt in AREA_COUNTS.items():
            pg = ctx.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
            pg.goto(base + "/stay/?area=%s&qa=1" % key, wait_until="load", timeout=60000)
            wait_stay(pg)
            pg.wait_for_timeout(200)
            m = pg.evaluate(PROBE)
            fails = []
            if m["spots"] != cnt: fails.append(f"spots {m['spots']} != {cnt}")
            if m["overflowCount"] or m["canScrollX"]: fails.append("overflow")
            if errs: fails.append("js")
            if m["hangul"]: fails.append("hangul")
            if m["imgsBroken"]: fails.append("img")
            if fails: bad.append(("area-" + key, fails))
            rows.append({"case": "area-" + key, "spots": m["spots"], "sum": m["todaySum"], "title": m["stayTitle"], "fails": fails})
            pg.close()

        # intro + invalid + name only
        for name, path, exp in (("intro", INTRO, "intro"), ("invalid", INVALID, "introBad"), ("nameonly", NAMEONLY, "intro")):
            pg = ctx.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
            pg.goto(base + path, wait_until="load", timeout=60000)
            wait_intro(pg)
            pg.wait_for_timeout(200)
            m = pg.evaluate(PROBE)
            fails = []
            if not m["state"]["intro"]: fails.append("state")
            if exp == "introBad" and not m["introBad"]: fails.append("introBad-missing")
            if exp == "intro" and m["introBad"]: fails.append("introBad-shown")
            if m["overflowCount"] or m["canScrollX"]: fails.append("overflow")
            if errs: fails.append("js")
            if m["imgsBroken"]: fails.append("img")
            if m["hangul"]: fails.append("hangul")
            if m["banned"]: fails.append("banned")
            if m["affiliate"]: fails.append("affiliate")
            if name == "intro":
                need = ["Make your stay page", "Pilot cards — Hongdae No.1 and Myeongdong No.1",
                        "Six pilot areas", "How it works"]
                miss = [x for x in need if x not in m["introText"]]
                if miss: fails.append("text:" + str(miss))
                if m["areaSel"] != "hongdae": fails.append("areaSel")
            if name == "nameonly" and m["stayName"] != "Test Stay": fails.append("prefill:" + m["stayName"])
            if fails: bad.append((name, fails))
            rows.append({"case": name, "state": m["state"], "introBad": m["introBad"], "stayName": m["stayName"],
                         "over": m["overflowCount"], "jserror": errs, "fails": fails})
            pg.close()

        b.close()
    if httpd:
        httpd.shutdown()
    print(json.dumps(rows, ensure_ascii=False, indent=1))
    if bad:
        print("FAIL:", bad)
        return 1
    print("OK: 390px clean · intro + six areas + stay page + copy + print verified · no JS error · no broken image · no Hangul · no banned token · no affiliate")
    return 0


if __name__ == '__main__':
    sys.exit(main())
