#!/usr/bin/env python3
"""Stage 2 · append the day-route N-day-plan block's paint to assets/ktb-ds.css (once)."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
CSS = ROOT / "assets" / "ktb-ds.css"
BLOCK = pathlib.Path(__file__).resolve().parent / "route_extra.css"
MARK = "18 · day-route · the N-day plan block"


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
