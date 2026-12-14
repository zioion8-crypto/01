#!/usr/bin/env python3
"""Stage 2 · append the place-detail sheet's stage-2 block to ktb-spot-detail.css once."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
CSS = ROOT / "assets" / "ktb-spot-detail.css"
BLOCK = pathlib.Path(__file__).resolve().parent / "sheet_stage2.css"
MARK = "Stage 2 (#112016 · 3_design_system.md §1.5⑥"

def main() -> int:
    css = CSS.read_text(encoding="utf-8")
    if MARK in css:
        print("already appended")
        return 0
    CSS.write_text(css.rstrip("\n") + "\n" + BLOCK.read_text(encoding="utf-8"), encoding="utf-8")
    print("appended")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
