#!/usr/bin/env python3
"""Stage 2 (#112016) · append the stage-2 block to assets/ktb-ds.css once.

The block lives in 2116_p2_ds_stage2/ds_stage2.css so the review reads it as one
piece; this script appends it after the stage-1 rules and does nothing on a
second run (the marker line is the check).
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
CSS = ROOT / "assets" / "ktb-ds.css"
BLOCK = pathlib.Path(__file__).resolve().parent / "ds_stage2.css"
MARK = "12 · stage 2 · the two tools"

def main() -> int:
    css = CSS.read_text(encoding="utf-8")
    if MARK in css:
        print("already appended")
        return 0
    add = BLOCK.read_text(encoding="utf-8")
    CSS.write_text(css.rstrip("\n") + "\n" + add, encoding="utf-8")
    print("appended", len(add), "chars")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
