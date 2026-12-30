#!/usr/bin/env python3
"""Generate sitemap-images.xml from sitemap.xml + sitemap-pseo.xml pages.
For each listed page, collect <img src> (absolute-ized, query kept) and og:image,
emit image:image entries with image:title from img alt when present.
Run from repo root: python3 scripts/build_image_sitemap.py
"""
import os, re, sys
from urllib.parse import urljoin, urlparse
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://koreatravelbible.com"

def locs(path):
    if not os.path.exists(path): return []
    return re.findall(r"<loc>([^<]+)</loc>", open(path, encoding="utf-8").read())

def page_file(url):
    p = urlparse(url).path
    if p.endswith("/"): p += "index.html"
    return os.path.join(ROOT, p.lstrip("/"))

def images_for(url):
    f = page_file(url)
    if not os.path.exists(f): return []
    html = open(f, encoding="utf-8", errors="ignore").read()
    out, seen = [], set()
    for m in re.finditer(r'<img[^>]+src="([^"]+)"[^>]*>', html):
        tag, src = m.group(0), m.group(1)
        if any(c in src for c in "'+{}") or src.startswith('data:'): continue
        alt = re.search(r'alt="([^"]*)"', tag)
        absu = urljoin(url, src)
        if absu in seen: continue
        seen.add(absu); out.append((absu, alt.group(1) if alt else ""))
    og = re.search(r'property="og:image" content="([^"]+)"', html)
    if og and og.group(1) not in seen:
        out.append((og.group(1), ""))
    return out

def main():
    urls = []
    for name in ("sitemap.xml", "sitemap-pseo.xml"):
        urls += [u for u in locs(os.path.join(ROOT, name)) if u.startswith(BASE)]
    urls = list(dict.fromkeys(urls))
    rows, total = [], 0
    for u in urls:
        imgs = images_for(u)
        if not imgs: continue
        total += len(imgs)
        body = "".join(
            f"    <image:image><image:loc>{escape(i)}</image:loc>"
            + (f"<image:title>{escape(a)}</image:title>" if a else "")
            + "</image:image>\n" for i, a in imgs)
        rows.append(f"  <url>\n    <loc>{escape(u)}</loc>\n{body}  </url>\n")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
           '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
           + "".join(rows) + "</urlset>\n")
    out = os.path.join(ROOT, "sitemap-images.xml")
    open(out, "w", encoding="utf-8").write(xml)
    print(f"sitemap-images.xml: {len(rows)} pages, {total} images, from {len(urls)} sitemap URLs")

if __name__ == "__main__":
    main()
