#!/usr/bin/env python3
"""Append the stage-3 block to assets/ktb-ds.css once (idempotent).

Same pattern as stage 1 and 2: the design system is one file, and each stage
adds its numbered sections to the end of it instead of shipping a second sheet.
Running it twice is a no-op, so a page can be patched and re-checked freely.
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
CSS = ROOT / "assets" / "ktb-ds.css"
BLOCK = HERE / "stage3.css"
MARK = "/* ---------- 18 · the tool hub"

css = CSS.read_text()
block = BLOCK.read_text()
if MARK in css:
    # replace the whole stage-3 tail with the current file (keeps it in sync)
    i = css.index(MARK)
    css = css[:i].rstrip() + "\n" + block.lstrip("\n")
else:
    css = css.rstrip() + "\n" + block
CSS.write_text(css)
print("ktb-ds.css", len(css.splitlines()), "lines")
