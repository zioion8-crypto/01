#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""JSON-LD for the four Simplified-Chinese static tool pages (GEO-First P0 #2).

2027-01-02: cn.koreatravelbible.com/airport-transfer/, /night-arrival/,
/locker-fit/ and /booking-app-check/ are the zh-Hans canonical pages of those
tools (the /tools/<slug>/ URLs on that host 301 here), and they carried no
structured data at all — the GEO audit's "중화권 스키마 0".  Each page already
shows its FAQ in Chinese; this module turns the same (q, a) pairs into a
FAQPage graph next to a WebPage + BreadcrumbList for the page's own canonical.

The questions and answers passed in must be the ones the page renders: the
FAQPage is built from the same list the visible FAQ list is built from.
"""
import json


def graph(canon: str, name: str, desc: str, faqs: list, crumbs: list,
          date_modified: str = "2027-01-02") -> dict:
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "name": name,
                "url": canon,
                "description": desc,
                "inLanguage": "zh-CN",
                "dateModified": date_modified,
                "isAccessibleForFree": True,
                "publisher": {"@type": "Organization", "name": "Korea Travel Bible"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                    for i, (n, u) in enumerate(crumbs)
                ],
            },
            {
                "@type": "FAQPage",
                "inLanguage": "zh-CN",
                "mainEntity": [
                    {"@type": "Question", "name": q,
                     "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in faqs
                ],
            },
        ],
    }


def script_tag(**kw) -> str:
    """`<script type="application/ld+json">{…}</script>` for the given page."""
    raw = json.dumps(graph(**kw), ensure_ascii=False)
    if "</" in raw:
        raise SystemExit("cn_tool_schema: '</' inside JSON-LD would close the script tag")
    return '<script type="application/ld+json">' + raw + "</script>"
