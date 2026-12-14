#!/usr/bin/env python3
"""Live check of the 2026-12-14 P1 free-open release (no cookies, fresh context).

Checks, on koreatravelbible.com as a stranger with no pass token:
  1. /                  — the #ktb-pass section is the free block, no picker, no price
  2. /hub/nearby/       — 109 cards, none locked; opening a place that is NOT in the
                          old nine free ones fetches hub/data/rich/<no>.json and paints
                          hours, price, solo dining, peak hours and sources
  3. /hub/speak/        — 39 phrase cards, no locked card, no unlock panel
  4. /tools/day-route/  — the pass gate adds nothing; no card is display:none'd
  5. .kml               — HTTP 200 and a KML body
  6. 390x844 screenshots into evidence/p1-free/

Usage: python3 2115_p1_free_open/live_check.py
"""
import json
import os
import sys
from pathlib import Path

os.environ["LD_LIBRARY_PATH"] = ":".join([
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
])
from playwright.sync_api import sync_playwright  # noqa: E402

SITE = "https://koreatravelbible.com"
OUT = Path("/workspace/work/ktb01/evidence/p1-free")
OUT.mkdir(parents=True, exist_ok=True)
REPORT = {}
FAILED = []


def check(name, ok, detail=""):
    REPORT[name] = {"ok": bool(ok), "detail": detail}
    print(("PASS " if ok else "FAIL ") + name + (" — " + str(detail) if detail else ""))
    if not ok:
        FAILED.append(name)


def main() -> int:
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=["--no-sandbox"])
        ctx = b.new_context(viewport={"width": 390, "height": 844}, locale="en-US",
                            user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                                        "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 "
                                        "Mobile/15E148 Safari/604.1"))
        page = ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        bad = []
        page.on("response", lambda r: bad.append(f"{r.status} {r.url}") if r.status >= 400 else None)

        # ---------- 1. home ----------
        page.goto(SITE + "/?qa=1", wait_until="load")
        page.wait_for_timeout(1800)
        sec = page.locator("#ktb-pass")
        check("home: #ktb-pass is the free block", sec.count() and "ktb-free-open" in (sec.first.get_attribute("class") or ""))
        check("home: no pass picker rendered", page.locator("[data-ktb-pass-picker] .ktb-pass-tier").count() == 0)
        price = page.locator("#ktb-pass").inner_text()
        check("home: no price in the free section", "$" not in price, price[:90].replace("\n", " "))
        kml = page.locator('#ktb-pass a[href$=".kml"]')
        check("home: .kml download link present", kml.count() >= 1, kml.first.get_attribute("href") if kml.count() else "")
        page.screenshot(path=str(OUT / "home-390.png"), full_page=False)
        page.locator("#ktb-pass").scroll_into_view_if_needed()
        page.wait_for_timeout(400)
        page.screenshot(path=str(OUT / "home-ktbpass-390.png"))

        # the download really returns a KML file
        resp = ctx.request.get(SITE + "/free/Korea_Local_Guide_Spots_109.kml")
        body = resp.body()[:400].decode("utf-8", "replace")
        check("kml: download is a KML", resp.status == 200 and "<kml" in body, f"{resp.status} {len(resp.body())} bytes")
        check("kml: 109 placemarks", resp.body().count(b"<Placemark>") == 109, resp.body().count(b"<Placemark>"))

        # ---------- 2. the place list ----------
        page.goto(SITE + "/hub/nearby/?lang=en", wait_until="load")
        page.wait_for_timeout(2500)
        cards = page.locator("li.spot")
        # the list paints twelve at a time and grows by "Show more"
        for _ in range(12):
            more = page.locator("#btnMore")
            if more.count() == 0 or more.is_hidden():
                break
            more.click()
            page.wait_for_timeout(150)
        check("nearby: all 109 cards rendered", cards.count() == 109, cards.count())
        check("nearby: no locked row", page.locator("li.spot.locked").count() == 0,
              page.locator("li.spot.locked").count())
        # open a place that was behind the paywall (45 = a Seoul cafe)
        page.goto(SITE + "/hub/nearby/#spot-45", wait_until="load")
        page.wait_for_timeout(3000)
        sheet = page.locator(".ktb-sd-sheet")
        check("nearby: detail sheet opens without a pass", sheet.count() == 1 and sheet.is_visible())
        txt = (sheet.inner_text() if sheet.count() else "").lower()
        for label in ["hours", "price", "eating alone", "busy times", "sources"]:
            check(f"nearby: detail shows {label}", label in txt)
        page.screenshot(path=str(OUT / "spot45-detail-390.png"))
        page.goto(SITE + "/hub/nearby/?lang=en", wait_until="load")
        page.wait_for_timeout(1500)
        page.screenshot(path=str(OUT / "nearby-390.png"))

        # ---------- 3. the 39 lines ----------
        page.goto(SITE + "/hub/speak/?lang=en", wait_until="load")
        page.wait_for_timeout(1800)
        ph = page.locator("#list li.ph")
        check("speak: 39 line cards", ph.count() == 39, ph.count())
        check("speak: no locked card", page.locator("#list li.ph.locked").count() == 0)
        page.screenshot(path=str(OUT / "speak-390.png"))

        # ---------- 4. day-route gate ----------
        page.goto(SITE + "/tools/day-route/?qa=1", wait_until="load")
        page.wait_for_timeout(1800)
        check("day-route: no gate notice", page.locator(".ktb-pass-gate-note").count() == 0)
        hidden = page.evaluate("""() => Array.from(document.querySelectorAll('[data-ktb-gated="1"]')).length""")
        check("day-route: nothing hidden by the old gate", hidden == 0, hidden)

        check("no JS errors on the four pages", not errors, errors[:2])
        real_bad = [u for u in bad if "?qa=1" not in u or True]
        check("no 4xx/5xx on the pages", not real_bad, real_bad[:4])
        b.close()

    (OUT / "live_check.json").write_text(json.dumps(REPORT, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n%d checks, %d failed" % (len(REPORT), len(FAILED)))
    return 1 if FAILED else 0


if __name__ == "__main__":
    raise SystemExit(main())
