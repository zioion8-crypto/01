#!/usr/bin/env python3
"""Parse every JS file this release touched, without running it.

new Function(src) compiles the source: a syntax error throws before anything executes,
so a broken IIFE is caught here rather than by a visitor's console.
"""
import os
from pathlib import Path

os.environ["LD_LIBRARY_PATH"] = ":".join([
    "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
    "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
])
from playwright.sync_api import sync_playwright  # noqa: E402

FILES = [
 "assets/ktb-day-plan.js", "assets/ktb-home-phases.js", "assets/ktb-home-p2.js", "assets/ktb-pass-config.js",
 "assets/ktb-pass-gate.js", "assets/ktb-spot-detail.js", "assets/ktb-tabbar.js",
 "assets/ktb-tool-pass-cta.js", "hub/nearby/nearby.js", "hub/speak/speak.js",
 "hub/hub.js", "hub/lang.js",
]
ROOT = Path(__file__).resolve().parent.parent

with sync_playwright() as pw:
    b = pw.chromium.launch(args=["--no-sandbox"])
    p = b.new_page()
    p.goto("https://koreatravelbible.com/robots.txt", wait_until="domcontentloaded")
    bad = 0
    for rel in FILES:
        src = (ROOT / rel).read_text(encoding="utf-8")
        err = p.evaluate("""(src) => { try { new Function(src); return null; }
                                        catch (e) { return String(e && e.message || e); } }""", src)
        print(("OK   " if not err else "FAIL ") + rel + ("" if not err else "  -> " + err))
        bad += 1 if err else 0
    b.close()
print(f"\n{len(FILES)} files, {bad} syntax errors")
