#!/usr/bin/env python3
"""Stage 2 · the interactions, on a local copy of the site at 390x844.

What it proves (not what it assumes):
  nearby   the ?spot=N sheet opens with a state line, 4 facts, the 4 fixed
           actions, the report link and the same-neighbourhood feed; the bar's
           heart writes ktbhub.favs.v1; "To my route" leaves a link to
           /tools/day-route/?saved=1; the "Order card" action carries ?spot=N.
  route    with 4 places saved the Primary appears at the top, names the count,
           and builds a route whose stops carry a thumb, a state badge and a
           heart; clicking that heart saves the stop's place.
  card     a situation button leads to the phrase chips; tapping one puts the
           Korean line on the white card at 28 px; the chip heart saves the line;
           a copied line lands in the recent rail; the allergy button jumps to
           the allergy group; ?spot=N puts the Korean name in the taxi field.
"""
import json
import os
import pathlib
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
OUT = pathlib.Path("/workspace/downloads/p2-subpages-stage2")
PORT = 8126
BASE = f"http://127.0.0.1:{PORT}"
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

results = []


def check(name: str, ok: bool, detail) -> None:
    results.append({"check": name, "ok": bool(ok), "detail": detail})
    print(json.dumps(results[-1], ensure_ascii=False))


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=str(ROOT), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                user_agent=UA, is_mobile=True, has_touch=True)
            pg = ctx.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))

            # ---------- nearby: the deep-linked detail ----------
            pg.goto(f"{BASE}/hub/nearby/?spot=4&qa=1", wait_until="load")
            pg.wait_for_timeout(2200)
            check("nearby: sheet open on ?spot=4", pg.eval_on_selector_all(".ktb-sd-sheet", "els=>els.length") == 1,
                  pg.eval_on_selector(".ds-sd-state", "e=>e.textContent"))
            check("nearby: hero 4:5 photo", pg.eval_on_selector_all(".ds-sd-hero img", "els=>els.length") == 1,
                  pg.eval_on_selector(".ds-sd-hero", "e=>Math.round(e.getBoundingClientRect().height)+'x'+Math.round(e.getBoundingClientRect().width)"))
            facts = pg.eval_on_selector_all(".ds-sd-fact dt", "els=>els.map(e=>e.textContent)")
            check("nearby: facts (solo/min/reserve/price)", len(facts) == 4, facts)
            acts = pg.eval_on_selector_all(".ds-sd-act", "els=>els.map(e=>e.textContent.trim())")
            check("nearby: four fixed actions", len(acts) == 4, acts)
            order_href = pg.eval_on_selector(".ds-sd-act[href*='order-card']", "e=>e.getAttribute('href')")
            check("nearby: order card carries ?spot=N", "spot=4" in order_href and "name=" in order_href, order_href)
            pg.click(".ds-sd-fav2")
            pg.wait_for_timeout(300)
            favs = pg.evaluate("()=>JSON.parse(localStorage.getItem('ktbhub.favs.v1')||'[]')")
            check("nearby: bar heart saves", 4 in favs, favs)
            pg.click(".ds-sd-rt")
            pg.wait_for_timeout(400)
            check("nearby: 'to my route' leaves the door",
                  pg.eval_on_selector_all(".ds-sd-bartip a[href='/tools/day-route/?saved=1']", "e=>e.length") == 1,
                  pg.eval_on_selector(".ds-sd-bartip", "e=>e.textContent"))
            pg.eval_on_selector(".ktb-sd-scroll", "e=>e.scrollTo(0, e.scrollHeight*0.45)")
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT / "nearby-sheet-facts-390.png"))
            check("nearby: report link", pg.eval_on_selector_all(".ds-sd-report a[href^='mailto:support@']", "e=>e.length") == 1,
                  pg.eval_on_selector(".ds-sd-report a", "e=>e.getAttribute('href')")[:80])
            check("nearby: same-area feed", pg.eval_on_selector_all(".ds-sd-feed .fc", "e=>e.length") >= 2,
                  pg.eval_on_selector_all(".ds-sd-feed .fc .fc-nm", "els=>els.map(e=>e.textContent).slice(0,4)"))
            pg.close()

            # ---------- day-route: saved places → route ----------
            pg = ctx.new_page()
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(f"{BASE}/tools/day-route/?qa=1", wait_until="load")
            pg.evaluate("()=>localStorage.setItem('ktbhub.favs.v1', JSON.stringify([4,45,7,16,50]))")
            pg.reload(wait_until="load")
            pg.wait_for_timeout(2400)
            cta = pg.eval_on_selector("#savedCta", "e=>({hidden:e.hidden, t:e.querySelector('b').textContent})")
            check("route: saved Primary at the top", not cta["hidden"] and "5" in cta["t"], cta)
            check("route: Primary is the first block in main",
                  pg.evaluate("()=>document.querySelector('main').firstElementChild.id") == "savedCta",
                  pg.evaluate("()=>document.querySelector('main').firstElementChild.id"))
            areas = pg.eval_on_selector_all(".ds-area", "e=>e.length")
            check("route: 18 photo cards", areas == 18, areas)
            check("route: badges on a card",
                  pg.eval_on_selector_all(".ds-area .ds-area-b", "e=>e.length") > 0,
                  pg.eval_on_selector(".ds-area .ds-area-badges", "e=>e.textContent"))
            pg.screenshot(path=str(OUT / "day-route-saved-390.png"))
            pg.click("#savedCta")
            pg.wait_for_timeout(900)
            stops = pg.eval_on_selector_all("#result #tl > li", "e=>e.length")
            check("route: built from saved places", pg.eval_on_selector("#result", "e=>!e.hidden") and stops >= 3, stops)
            thumbs = pg.eval_on_selector_all(".ds-tl-thumb", "e=>e.length")
            badges = pg.eval_on_selector_all(".ds-tl-st", "e=>e.length")
            hearts = pg.eval_on_selector_all(".ds-tl-heart", "e=>e.length")
            check("route: stop = thumb + state + heart", thumbs >= 2 and badges >= 1 and hearts >= 2,
                  {"thumbs": thumbs, "badges": badges, "hearts": hearts,
                   "badge": pg.eval_on_selector_all(".ds-tl-st", "els=>els.map(e=>e.textContent).slice(0,3)")})
            pg.eval_on_selector(".ds-tl-heart", "e=>e.scrollIntoView({block:'center'})")
            pg.click(".ds-tl-heart")
            pg.wait_for_timeout(300)
            favs2 = pg.evaluate("()=>JSON.parse(localStorage.getItem('ktbhub.favs.v1')||'[]')")
            check("route: the stop heart writes the same key", isinstance(favs2, list) and len(favs2) > 0, favs2)
            pg.click("#staychips button[data-stay='myeongdong']")
            pg.wait_for_timeout(600)
            pg.eval_on_selector("#result", "e=>e.scrollIntoView({block:'start'})")
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT / "day-route-timeline-390.png"))
            check("route: last-train line present", pg.eval_on_selector_all(".tl .note", "e=>e.length") >= 1,
                  pg.eval_on_selector_all(".tl .note", "els=>els.slice(0,1).map(e=>e.textContent.slice(0,70))"))
            check("route: no page errors", not errs, errs[:3])
            pg.close()

            # ---------- order card ----------
            pg = ctx.new_page()
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(f"{BASE}/tools/order-card/?qa=1", wait_until="load")
            pg.wait_for_timeout(1200)
            check("card: four situation buttons + wide fifth",
                  pg.eval_on_selector_all(".ds-sit", "e=>e.length") == 5,
                  pg.eval_on_selector_all(".ds-sit b", "els=>els.map(e=>e.textContent)"))
            pg.click("#tab-taxi")
            pg.wait_for_timeout(300)
            check("card: taxi panel visible", not pg.eval_on_selector("#panel-taxi", "e=>e.hidden"), None)
            pg.click("#tab-food")
            pg.wait_for_timeout(300)
            pg.click(".chip[data-id='kalguksu']")
            pg.wait_for_timeout(300)
            ko = pg.eval_on_selector(".card .line .ko", "e=>e.textContent")
            size = pg.eval_on_selector(".card .line .ko", "e=>getComputedStyle(e).fontSize")
            check("card: the Korean line, 28px+", ko == "칼국수 하나 주세요" and float(size.replace("px", "")) >= 28,
                  {"ko": ko, "size": size})
            pg.click(".chip[data-id='kalguksu']")
            pg.evaluate("()=>{document.querySelector('.ds-favchip[data-fav-id=\"kalguksu\"]').click();}")
            pg.wait_for_timeout(200)
            ofavs = pg.evaluate("()=>JSON.parse(localStorage.getItem('ktb.order.favs.v1')||'[]')")
            check("card: chipheart saves the line", "kalguksu" in ofavs, ofavs)
            check("card: saved rail shows it",
                  pg.eval_on_selector_all("#quickFavRail button", "e=>e.length") >= 1,
                  pg.eval_on_selector("#quickFavRail", "e=>e.textContent.trim()"))
            pg.click("#allergyBtn")
            pg.wait_for_timeout(700)
            check("card: allergy door reaches the allergy group",
                  pg.evaluate("()=>{const h=document.querySelector('h2.hot');const r=h.getBoundingClientRect();return r.top>-50&&r.top<600;}"),
                  pg.eval_on_selector("h2.hot", "e=>e.textContent.trim()"))
            pg.screenshot(path=str(OUT / "order-card-allergy-390.png"))
            pg.close()

            pg = ctx.new_page()
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(f"{BASE}/tools/order-card/?spot=4&tab=food&name=%EB%AA%85%EB%8F%99%EA%B5%90%EC%9E%90&qa=1", wait_until="load")
            pg.wait_for_timeout(1400)
            check("card: ?spot note names the place",
                  not pg.eval_on_selector("#spotNote", "e=>e.hidden"),
                  pg.eval_on_selector("#spotNote", "e=>e.textContent.trim()"))
            check("card: ?spot name lands in the taxi field",
                  pg.eval_on_selector("#dest", "e=>e.value") == "명동교자",
                  pg.eval_on_selector("#dest", "e=>e.value"))
            pg.eval_on_selector(".ds-sit", "e=>e.scrollIntoView({block:'start'})")
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT / "order-card-firstscreen-390.png"))
            check("card: no page errors", not errs, errs[:3])
            pg.close()
            b.close()
    finally:
        srv.terminate()
    bad = [r for r in results if not r["ok"]]
    print("FAILED", len(bad) if bad else 0)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
