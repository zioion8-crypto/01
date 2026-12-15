#!/usr/bin/env python3
"""Rewrite every in-site ?lang= link as its canonical address (2026-12-15, P0-1).

robots.txt disallows /*?lang=, yet the site's own pages linked to tools with the
language stuck on the end (/tools/order-card/?lang=ja) — the homepage alone carried
21 such links, and Search Console reported the paths as "blocked by robots.txt"
(Red Team audit 2026-12-15, 병목 1).

This script writes what the audit asked for:

  * a page that has one address per language (/hub/nearby/, /hub/booking/) is now
    linked by that address: /hub/nearby/ja/, /hub/booking/cn/, …
  * a page that keeps a single address (/tools/…, /hub/speak/, /hub/around/, /free/,
    /korea-japan/) is linked by the clean address plus data-lang="ja", and
    /assets/ktb-lang-link.js remembers that label when the link is tapped — the
    tool itself reads the stored value between ?lang= and navigator.language.
  * the edition homes (/?lang=cn, /?lang=tw) become /cn/ and /tw/.

Nothing else in the file is touched: only <a> tags whose href carries ?lang=, and
one <script> line added for the files that gained a data-lang. Every rewrite is
printed, so the diff is auditable line by line.

Usage:  python scripts/strip_lang_links.py [--root .] [--dry-run]
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

LANGS = ("en", "es", "ja", "tw", "cn")
HOME = {"en": "/", "ja": "/ja/", "tw": "/tw/", "cn": "/cn/", "es": "/es/"}
# The two hub screens that have one address per language (hub.js langbar "paths").
PATHED = {"/hub/nearby/", "/hub/booking/"}
# A target that only speaks some of the five languages: a label it cannot honour is
# not written. Since 2026-12-16 the arrival checklist has all five tables (the
# Japanese and Traditional Chinese tables were added that morning), so nothing is
# withheld any more; the set is kept so a future single-address page can name the
# languages it really carries.
LIMITED = {"/tools/arrival-checklist/": {"en", "es", "ja", "tw", "cn"}}
ORIGIN = "https://koreatravelbible.com"
SCRIPT_TAG = '<script src="/assets/ktb-lang-link.js?v=20261215a" defer></script>'
# The Chinese edition is script-free by design (mainland China: every blocked asset
# is simply absent) and is checked to carry zero <script> tags — the alerts build
# fails a cn page with one. A data-lang label is only read by ktb-lang-link.js, so
# on these paths the link stays a plain static address: no label, no script.
SCRIPT_FREE = ("cn/", "_cn-worker/", "hub/nearby/cn/")

A_TAG = re.compile(r"<a\b[^>]*>", re.I | re.S)
HREF = re.compile(r'(href=")([^"]*)(")', re.I)
URL = re.compile(r"^(?P<path>[^?#]*)\?(?P<q>[^#]*)(?P<hash>#.*)?$")
SEP = re.compile(r"(&amp;|&)")


def clean_url(path: str) -> str:
    """Target path without origin/trailing slash differences → the PATHED key form."""
    p = path
    if p.startswith(ORIGIN):
        p = p[len(ORIGIN):] or "/"
    if not p.startswith("/"):
        return ""  # relative link: leave it to the templates that build them
    if p in ("", "/index.html"):
        return "/"
    if not p.endswith("/"):
        p += "/"
    return p


def rewrite(href: str):
    """→ (new href or None if unchanged, data-lang value or '')

    The language may sit anywhere in the query: /tools/day-route/?mode=saved&days=3
    &lang=ja keeps its other parameters and loses only the lang one, because the rest
    of the query is a real state (?saved=1, ?course=day1) the tool reads.
    """
    m = URL.match(href)
    if not m:
        return None, ""
    raw_path, query, hash_ = m.group("path"), m.group("q"), m.group("hash") or ""
    parts = SEP.split(query)
    params, seps = parts[0::2], parts[1::2]
    hit = None
    for i, kv in enumerate(params):
        key, _eq, val = kv.partition("=")
        if key == "lang":
            hit = (i, val)
            break
    if hit is None:
        return None, ""
    lang = hit[1].lower().replace("_", "-")
    lang = {"zh": "tw", "zh-hant": "tw", "zh-tw": "tw", "zh-hans": "cn",
            "zh-cn": "cn"}.get(lang, lang)
    if lang not in LANGS:
        return None, ""

    target = clean_url(raw_path)
    if not target:
        return None, ""

    rest = params[:hit[0]] + params[hit[0] + 1:]
    sep = seps[0] if seps else "&"
    kept = sep.join(rest)
    suffix = ("?" + kept if kept else "") + hash_

    if target == "/":
        return HOME[lang] + hash_, ""
    if target in PATHED:
        return (target if lang == "en" else target + lang + "/") + suffix, ""
    allowed = LIMITED.get(target)
    if allowed is not None and lang not in allowed:
        return raw_path + suffix, ""
    return raw_path + suffix, lang


def process(path: Path, root: Path, dry: bool) -> list[str]:
    text = path.read_text(encoding="utf-8")
    out: list[str] = []
    gained = 0
    rel = path.relative_to(root).as_posix()
    script_free = any(rel.startswith(p) for p in SCRIPT_FREE)

    def fix_tag(match: re.Match) -> str:
        nonlocal gained
        tag = match.group(0)
        hm = HREF.search(tag)
        if not hm or "lang=" not in hm.group(2):
            return tag
        new, label = rewrite(hm.group(2))
        if new is None:
            return tag
        tag = tag[:hm.start(2)] + new + tag[hm.end(2):]
        if label and not script_free and not re.search(r"\bdata-lang=", tag):
            tag = tag.replace('href="', f'data-lang="{label}" href="', 1)
            gained += 1
        out.append(f'    {hm.group(2)}\n      -> {new}'
                   + (f'  [data-lang="{label}"]' if label and not script_free else ""))
        return tag

    new_text = A_TAG.sub(fix_tag, text)
    if script_free:
        # a label with nothing to read it, and the script itself, both leave the
        # Chinese page: the address alone is the link. Only the <a> labels go —
        # the lead form carries its own data-lang for ktb-leadmagnet.js, and the
        # language switch of a script-free page is plain text or a static link.
        cleaned = A_TAG.sub(
            lambda mm: re.sub(r'\s+data-lang="(?:en|es|ja|tw|cn)"', "", mm.group(0)),
            new_text)
        cleaned = re.sub(r'\n?<script src="[^"]*ktb-lang-link\.js[^"]*"[^>]*></script>',
                         "", cleaned)
        if cleaned != new_text:
            out.append("    - script-free: data-lang labels / ktb-lang-link.js removed")
        new_text = cleaned
    if new_text == text:
        return []

    # the label is only useful if something stores it on the tap
    if gained and "ktb-lang-link.js" not in new_text:
        if "</body>" in new_text:
            new_text = new_text.replace("</body>", SCRIPT_TAG + "\n</body>", 1)
            out.append("    + /assets/ktb-lang-link.js (defer)")
        else:
            out.append("    ! no </body> — script not added, check this file")

    if not dry:
        path.write_text(new_text, encoding="utf-8")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    root = Path(args.root).resolve()

    files = sorted(p for p in root.rglob("*.html")
                   if ".git" not in p.parts and "__pycache__" not in p.parts)
    changed = 0
    for f in files:
        lines = process(f, root, args.dry_run)
        if lines:
            changed += 1
            print(f"{f.relative_to(root)}")
            for line in lines:
                print(line)
    print(f"\n{changed} file(s) {'would change' if args.dry_run else 'changed'} "
          f"of {len(files)} html files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
