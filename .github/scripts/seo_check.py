#!/usr/bin/env python3
"""SEO signal check for koreatravelbible.com (static GitHub Pages site).

Runs on every push and fails the run when the signals Google reads drift apart:

  1. every <loc> in sitemap.xml maps to a real file in the repo
  2. that page's <link rel="canonical"> is the page's own URL
  3. no unintended noindex  (/hub/ is exempt: the hub entry stub is noindex by design)
  4. hreflang alternates resolve to a real page, are declared back by their target,
     and the language roots carry one identical set in both the HTML and the sitemap
  5. every sitemap page has a <title> of 60 characters or fewer and a <meta
     name="description"> of 160 or fewer (a search result cuts a longer one)
  6. hub/data/spots.json still describes one public dataset: no meta field claims a
     paid or locked set of places (the pass ended on 2026-12-14)

Two hosts, two clusters (2026-12-02 onwards):

  * 2027-01-01 (index optimisation step 1): the apex root / is the English canonical
    home and the "en" member of the five-language cluster — /en/ was merged into /
    and is only a noindex redirect stub now, so en and x-default of every edition
    home point at https://koreatravelbible.com/
  * / /ja/, /tw/ and /es/, with the cn. host as their zh-Hans member, are the
    five-language edition cluster; https://cn.koreatravelbible.com/ is the canonical
    home of the Chinese edition and the cluster's x-default is the English root /

A URL on cn.koreatravelbible.com is not a separate file tree: the Cloudflare Worker
serves the Chinese pages from /cn/ on the origin, and serves a shared path (/hub/,
/tools/, /free/, …) from the same file as the apex. A cn URL therefore resolves to the
first of its two candidates that exists in the checkout.

No network access and no third-party packages: the check is done against the
files in the checkout, so it runs in a couple of seconds on the free runner.

Usage:  python .github/scripts/seo_check.py [--root .] [--verbose]
Exit:   0 = clean (warnings allowed), 1 = at least one error
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

SITE = "https://koreatravelbible.com"
CN = "https://cn.koreatravelbible.com"

# The five-language edition cluster: every one of these roots declares the same set,
# in both its HTML and its sitemap entry. zh-Hans lives on its own host, the canonical
# home of the Chinese edition, so the apex /cn/ directory is never the zh-Hans URL.
# 2027-01-01: the English root is / (the old /en/ is a noindex redirect stub and is no
# longer listed in sitemap.xml or part of any cluster).
LANG_ROOT_SET = {
    "en": SITE + "/",
    "ja": SITE + "/ja/",
    "zh-Hant": SITE + "/tw/",
    "zh-Hans": CN + "/",
    "es": SITE + "/es/",
    "x-default": SITE + "/",
}

CLUSTERS = {SITE + path: LANG_ROOT_SET for path in ("/", "/ja/", "/tw/", "/es/")}
CLUSTERS[CN + "/"] = LANG_ROOT_SET

# Paths the cn. host serves from the same file as the apex (worker ROOT_DIRS).
CN_SHARED_PREFIXES = ("/hub/", "/tools/", "/free/", "/cheat-sheet/", "/assets/",
                      "/icons/", "/img/")

# Paths allowed to carry <meta name="robots" content="noindex">: the hub stub at /hub/
# redirects to a language home with JS, so it is deliberately kept out of the index.
NOINDEX_EXEMPT_PREFIXES = ("/hub/",)

# A search result keeps roughly 60 characters of a <title> and 160 of a description;
# anything past that is cut mid-word. /hub/booking/ shipped at 61 and 188 on 2026-12-15.
MAX_TITLE = 60
MAX_DESC = 160

# Copy that described the pass era as if it were still true. The nine-free / 100-locked
# split ended on 2026-12-14 (#111224); a meta field that revives it tells outside readers
# (AI crawlers, scrapers) that most of the dataset is held back when none of it is.
STALE_DATASET_COPY = (
    "the paid 100",
    "keep name/area/address/map link only",
    "nine free places",
)

# Ordinary URLs that must stay out of every hreflang cluster. The cheat sheet is a
# standalone page in Simplified Chinese, not the zh-Hans entry of the language roots, so
# declaring it as an alternate (the 2026-11-27 GSC conflict) would split the signals again.
CLUSTER_EXCLUDED = ()  # 824: cheat-sheet is a formal EN/ES/CN cluster since 819 (b6cd0c2)

# A link a crawler can follow must be a URL, not a line of copy. The 2026-12-06 crawl
# produced five 404s of this shape (GSC, reported 2026-12-11): /ja/￼￼写真,
# /free/ja-1pager.pdf￼・ソウルの実用情報まとめ（日本語）, /cheat-sheet/; — a link label
# pasted into the href, and a bare URL in llms.txt followed directly by a semicolon.
# U+FFFC is what a copied rendered page leaves where an image or element boundary was.
HREF_RE = re.compile(r'(?:href|src)\s*=\s*"([^"]*)"', re.I)
# A bare URL at the end of a sentence is fine; one glued to ';' became its own 404 URL.
LLMS_URL_GLUE_RE = re.compile(r'https?://[^\s)>\)\]"\',;]+;')
LLMS_FILES = ("llms.txt", "llms-full.txt", "cn/llms.txt")

SM = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
XH = "{http://www.w3.org/1999/xhtml}"


class HeadParser(HTMLParser):
    """Collects the head-level signals we care about."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.canonical: list[str] = []
        self.alternates: list[tuple[str, str]] = []
        self.robots: list[str] = []
        self.title: str | None = None
        self.description: str | None = None
        self._in_title = False
        self.html_lang: str | None = None
        self._in_head = True

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "body":
            self._in_head = False
        if not self._in_head:
            return
        if tag == "html" and self.html_lang is None:
            self.html_lang = a.get("lang")
        elif tag == "link":
            rels = a.get("rel", "").lower().split()
            if "canonical" in rels and a.get("href"):
                self.canonical.append(a["href"].strip())
            if "alternate" in rels and a.get("hreflang") and a.get("href"):
                self.alternates.append((a["hreflang"].strip(), a["href"].strip()))
        elif tag == "meta":
            if a.get("name", "").lower() == "robots" and a.get("content"):
                self.robots.append(a["content"].lower())
            if a.get("name", "").lower() == "description" and self.description is None:
                self.description = a.get("content", "").strip()
        elif tag == "title" and self._in_head and self.title is None:
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title and self.title is None:
            self.title = data.strip()


def to_paths(url: str) -> list[str]:
    """URL -> the repo paths that can serve it, best candidate first.

    '/' -> ['index.html'], '/en/' -> ['en/index.html'], and a cn. URL -> the /cn/ file,
    or the apex file when the path is one the worker shares between the two hosts.
    """
    parts = urlsplit(url.strip())
    host = parts.netloc.lower()
    path = parts.path
    if path == "" or path.endswith("/"):
        path += "index.html"
    rel = path.lstrip("/")
    if host in ("", "koreatravelbible.com", "www.koreatravelbible.com"):
        return [rel]
    if host == "cn.koreatravelbible.com":
        if rel == "index.html":
            return ["cn/index.html"]
        if path.startswith(CN_SHARED_PREFIXES):
            return [rel, "cn/" + rel]
        return ["cn/" + rel, rel]
    return [rel]


def to_path(url: str) -> str:
    """The first repo path for a URL, as shown in messages."""
    return to_paths(url)[0]


def page_file(root: Path, url: str) -> Path:
    """The file that serves this URL: the first candidate that exists."""
    candidates = [root / p for p in to_paths(url)]
    for f in candidates:
        if f.is_file():
            return f
    return candidates[0]


def norm_url(url: str) -> str:
    """Site-absolute URL of a href, without query or fragment, host kept.

    The host is part of the identity: https://cn.koreatravelbible.com/arrival/ and
    https://koreatravelbible.com/arrival/ are different pages. Collapsing them onto the
    apex is what made this checker call every cn. alternate a missing page.
    """
    parts = urlsplit(url.strip())
    host = (parts.netloc or "").lower()
    if host in ("", "www.koreatravelbible.com"):
        host = "koreatravelbible.com"
    path = parts.path or "/"
    if not path.startswith("/"):
        path = "/" + path
    return "https://" + host + path


def has_query(url: str) -> bool:
    return bool(urlsplit(url.strip()).query)


def cn_worker_paths(root: Path) -> set[str] | None:
    """The paths the cn. host's own sitemap lists (worker CN_PAGES), or None.

    cn.koreatravelbible.com/sitemap.xml is generated by the Worker, so its pages are not
    in the apex sitemap.xml. Reading the list here keeps "is this alternate listed?"
    honest instead of warning about every Chinese page once a day.
    """
    f = root / "_cn-worker" / "worker.js"
    if not f.is_file():
        return None
    m = re.search(r"const CN_PAGES = \[(.*?)\n\];",
                  f.read_text(encoding="utf-8", errors="replace"), re.S)
    if not m:
        return None
    return set(re.findall(r"path:\s*'([^']+)'", m.group(1)))


def parse_page(path: Path) -> HeadParser:
    p = HeadParser()
    p.feed(path.read_text(encoding="utf-8", errors="replace"))
    p.close()
    return p


def describe_diff(have: dict[str, str], want: dict[str, str]) -> str:
    missing = {k: v for k, v in want.items() if have.get(k) != v}
    extra = {k: v for k, v in have.items() if want.get(k) != v}
    return f"missing/wrong: {missing or {}} extra: {extra or {}}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".", help="repository root (default: .)")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    errors: list[str] = []
    warnings: list[str] = []

    def err(msg: str) -> None:
        errors.append(msg)

    def warn(msg: str) -> None:
        warnings.append(msg)

    sitemap_path = root / "sitemap.xml"
    if not sitemap_path.is_file():
        print("ERROR: sitemap.xml not found")
        return 1

    try:
        tree = ET.parse(sitemap_path)
    except ET.ParseError as exc:
        print(f"ERROR: sitemap.xml is not valid XML: {exc}")
        return 1

    entries: list[tuple[str, list[tuple[str, str]]]] = []
    seen: set[str] = set()
    for url_el in tree.getroot().findall(f"{SM}url"):
        loc_el = url_el.find(f"{SM}loc")
        if loc_el is None or not (loc_el.text or "").strip():
            err("sitemap: <url> without <loc>")
            continue
        loc = loc_el.text.strip()
        if loc in seen:
            err(f"sitemap: duplicate <loc> {loc}")
        seen.add(loc)
        if not loc.startswith(SITE + "/"):
            err(f"sitemap: <loc> is not on {SITE}: {loc}")
        alts = []
        for link in url_el.findall(f"{XH}link"):
            if (link.get("rel") or "").lower() != "alternate":
                continue
            lang = (link.get("hreflang") or "").strip()
            href = (link.get("href") or "").strip()
            if not lang or not href:
                err(f"sitemap: alternate without hreflang/href under {loc}")
                continue
            alts.append((lang, href))
        langs = [lang for lang, _ in alts]
        dupes = {x for x in langs if langs.count(x) > 1}
        if dupes:
            err(f"sitemap: duplicate hreflang {sorted(dupes)} under {loc}")
        entries.append((loc, alts))

    if len(entries) < 10:
        err(f"sitemap: only {len(entries)} URLs parsed, the sitemap looks broken")

    pages: dict[str, HeadParser] = {}
    file_of: dict[str, Path] = {}

    # 1) file exists, 2) canonical is self, 3) no unintended noindex
    for loc, _alts in entries:
        f = page_file(root, loc)
        file_of[loc] = f
        if not f.is_file():
            err(f"[file] {loc} -> {to_path(loc)} not found in the repo")
            continue
        head = parse_page(f)
        pages[loc] = head

        if not head.canonical:
            err(f"[canonical] {loc} has no <link rel=\"canonical\">")
        elif len(head.canonical) > 1:
            err(f"[canonical] {loc} declares {len(head.canonical)} canonicals")
        elif norm_url(head.canonical[0]) != loc:
            err(f"[canonical] {loc} declares {head.canonical[0]}")

        noindex = any("noindex" in r for r in head.robots)
        exempt = loc.removeprefix(SITE).startswith(NOINDEX_EXEMPT_PREFIXES)
        if noindex and not exempt:
            err(f"[robots] {loc} is in the sitemap but has noindex")

        if not head.title:
            err(f"[title] {loc} has no <title>")
        elif len(head.title) > MAX_TITLE:
            err(f"[title] {loc} is {len(head.title)} characters (> {MAX_TITLE}): "
                f"{head.title}")

        if not head.description:
            err(f"[desc] {loc} has no <meta name=\"description\">")
        elif len(head.description) > MAX_DESC:
            err(f"[desc] {loc} is {len(head.description)} characters (> {MAX_DESC}): "
                f"{head.description}")

    # 4) hreflang: exists, declared back, roots identical in HTML and sitemap
    sitemap_alts = dict(entries)
    cn_paths = cn_worker_paths(root)

    def listed(url: str) -> bool:
        """Is this alternate target in a sitemap of its own host?"""
        if url in sitemap_alts:
            return True
        if cn_paths is not None and url.startswith(CN + "/"):
            return (url[len(CN):] or "/") in cn_paths
        return url == SITE + "/"

    checked_clusters: set[str] = set()
    for loc, alts in entries:
        if loc not in pages:
            continue
        html_alts = pages[loc].alternates
        html_map = {lang: norm_url(href) for lang, href in html_alts}

        for lang, href in html_alts:
            if has_query(href):
                warn(
                    f"[hreflang] {loc} -> {href} is a ?lang= variant of the same file; "
                    "Google ignores hreflang that does not point to a separate URL"
                )
        for lang, href in alts:
            if has_query(href):
                warn(
                    f"[sitemap] {loc} -> {href} is a ?lang= variant of the same file; "
                    "Google ignores hreflang that does not point to a separate URL"
                )

        # ordinary pages that must not join a cluster
        rel = loc.removeprefix(SITE)
        if rel in CLUSTER_EXCLUDED and (html_alts or alts):
            err(f"[hreflang] {rel} must stay out of the hreflang cluster "
                f"(HTML {len(html_alts)} / sitemap {len(alts)} alternates)")

        # the language roots must agree exactly, page <-> sitemap
        want = CLUSTERS.get(norm_url(loc))
        if want is not None:
            checked_clusters.add(norm_url(loc))
            if html_map != want:
                err(f"[hreflang] {loc} HTML set != its cluster "
                    f"({describe_diff(html_map, want)})")
            sm_map = {lang: norm_url(href) for lang, href in alts}
            if sm_map != want:
                err(f"[hreflang] {loc} sitemap set != its cluster "
                    f"({describe_diff(sm_map, want)})")
        elif html_map and alts:
            sm_map = {lang: norm_url(href) for lang, href in alts}
            if sm_map != html_map:
                err(f"[hreflang] {loc} sitemap alternates != HTML alternates "
                    f"(sitemap {sm_map} / html {html_map})")

        # every alternate must land on a page that links back (mutual confirmation)
        for lang, href in list(html_alts) + list(alts):
            target = norm_url(href)
            target_path = page_file(root, target)
            if not target_path.is_file():
                err(f"[hreflang] {loc} -> {href} ({lang}) does not exist "
                    f"({to_path(target)})")
                continue
            if target_path == file_of.get(loc):
                continue
            if target not in pages:
                pages[target] = parse_page(target_path)
                file_of[target] = target_path
                if not listed(target):
                    warn(f"[hreflang] {loc} -> {target} is not listed in sitemap.xml")
            back = {norm_url(h) for _l, h in pages[target].alternates}
            if loc not in back:
                err(
                    f"[hreflang] one-way: {loc} declares {lang} -> {target} "
                    f"but {target} does not declare {loc} back"
                )

    # Cluster roots that no sitemap lists (the cn. home) are checked from the file.
    for cluster_url, want in CLUSTERS.items():
        if cluster_url in checked_clusters:
            continue
        f = page_file(root, cluster_url)
        if not f.is_file():
            err(f"[file] {cluster_url} -> {to_path(cluster_url)} not found in the repo")
            continue
        head = pages.get(cluster_url) or parse_page(f)
        pages[cluster_url] = head
        html_map = {lang: norm_url(href) for lang, href in head.alternates}
        if html_map != want:
            err(f"[hreflang] {cluster_url} HTML set != its cluster "
                f"({describe_diff(html_map, want)})")
        if head.canonical and norm_url(head.canonical[0]) != cluster_url:
            err(f"[canonical] {cluster_url} declares {head.canonical[0]}")

    # 6) the place dataset still describes one public set (the pass ended 2026-12-14)
    spots_path = root / "hub" / "data" / "spots.json"
    if not spots_path.is_file():
        err("[spots] hub/data/spots.json not found")
    else:
        try:
            dataset = json.loads(spots_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            err(f"[spots] hub/data/spots.json is not valid JSON: {exc}")
        else:
            meta = dataset.get("meta") or {}
            places = dataset.get("spots") or []

            def walk(node, where: str) -> None:
                if isinstance(node, dict):
                    for k, v in node.items():
                        walk(v, f"{where}.{k}" if where else str(k))
                elif isinstance(node, list):
                    for i, v in enumerate(node):
                        walk(v, f"{where}[{i}]")
                elif isinstance(node, str):
                    low = node.lower()
                    for marker in STALE_DATASET_COPY:
                        if marker in low:
                            err(f"[spots] meta.{where} still describes the pass era "
                                f"(\"{marker}\"), but all {len(places)} places are public")

            for key, value in meta.items():
                walk(value, str(key))

            free = meta.get("freeOpen") or {}
            if places and free.get("count") not in (None, len(places)):
                err(f"[spots] meta.freeOpen.count is {free.get('count')}, "
                    f"the file holds {len(places)} places")
            if places and free.get("locked") not in (None, 0):
                err(f"[spots] meta.freeOpen.locked is {free.get('locked')}, "
                    "but no place is locked")

    # 7) every href/src on a served page is a URL a crawler can follow
    for f in sorted(root.rglob("*.html")):
        rel = f.relative_to(root).as_posix()
        if rel.startswith("deliverables/"):
            continue                      # screenshots kept as evidence, not served pages
        text = f.read_text(encoding="utf-8", errors="replace")
        for value in HREF_RE.findall(text):
            bad = ("\ufffc" in value
                   or any(ord(c) > 127 for c in value)
                   or value.rstrip().endswith(";"))
            if bad:
                err(f"[href] {rel} links to {value!r}, which is copy in a URL "
                    "(crawlers turn it into a 404)")

    for name in LLMS_FILES:
        f = root / name
        if not f.is_file():
            continue
        for glued in LLMS_URL_GLUE_RE.findall(f.read_text(encoding="utf-8", errors="replace")):
            if not glued.endswith("&#59;") and not glued.endswith("%3B"):
                err(f"[llms] {name}: a URL is followed directly by ';' ({glued}) "
                    "— that whole string is crawled as its own 404 URL")

    for w in dict.fromkeys(warnings):
        print(f"WARN  {w}")
    for e in dict.fromkeys(errors):
        print(f"ERROR {e}")
    print(
        f"\nchecked {len(entries)} sitemap URLs / {len(pages)} pages: "
        f"{len(errors)} error(s), {len(warnings)} warning(s)"
    )
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
