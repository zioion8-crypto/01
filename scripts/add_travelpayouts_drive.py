#!/usr/bin/env python3
"""Insert the Travelpayouts Drive snippet into the <head> of main-domain pages.

Skips the script-free China structure (top-level cn/, _cn-worker/, hub/nearby/cn/)
and the search-engine verification files. Idempotent: a page that already
carries tp-em.com is left alone.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

SNIPPET = (
    '<!-- Travelpayouts Drive (affiliate link automation, account 613450) -->\n'
    '<script nowprocket data-noptimize="1" data-cfasync="false" data-wpfc-render="false" '
    'seraph-accel-crit="1" data-no-defer="1" data-cmp-ab="2"> (function () { '
    'var script = document.createElement("script"); script.async = 1; '
    'script.setAttribute("data-cmp-ab","2"); '
    "script.src = 'https://tp-em.com/NjEzNDUw.js?t=613450'; "
    'document.head.appendChild(script); })(); </script>\n'
)

SKIP_DIRS = {"cn", "_cn-worker", ".git"}
SKIP_FILES = {
    "googlec7c51f87847ef511.html",
    "naverc8c1fc36b23c8080ca20fee0a0c26d1a.html",
}
SKIP_RELATIVE = {"hub/nearby/cn"}


def is_skipped(rel: pathlib.PurePath) -> bool:
    parts = rel.parts
    if any(p in SKIP_DIRS for p in parts[:-1]):
        return True
    if rel.name in SKIP_FILES:
        return True
    if "/".join(parts[:-1]) in SKIP_RELATIVE:
        return True
    return False


def main(apply: bool) -> int:
    changed, already, missing_head = [], [], []
    for path in sorted(ROOT.rglob("*.html")):
        rel = path.relative_to(ROOT)
        if is_skipped(rel):
            continue
        text = path.read_text(encoding="utf-8")
        if "tp-em.com/NjEzNDUw.js" in text:
            already.append(str(rel))
            continue
        lowered = text.lower()
        idx = lowered.rfind("</head>")
        if idx == -1:
            missing_head.append(str(rel))
            continue
        new = text[:idx] + SNIPPET + text[idx:]
        changed.append(str(rel))
        if apply:
            path.write_text(new, encoding="utf-8")
    verb = "inserted" if apply else "would insert"
    print(f"{verb} into {len(changed)} page(s):")
    for c in changed:
        print("  +", c)
    print(f"already had snippet: {len(already)}")
    for a in already:
        print("  =", a)
    if missing_head:
        print("NO </head> found (skipped):")
        for m in missing_head:
            print("  !", m)
    return 0


if __name__ == "__main__":
    sys.exit(main(apply="--apply" in sys.argv))
