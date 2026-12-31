#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build partners/index.html — 「Verified Korea eSIM & Stay」 선등재 추천 페이지 (EN only).

A free, independent listing of Korea eSIM / SIM / Wi-Fi sellers and stays whose
official websites were opened and matched on 2026-12-31 (KST).

Design rules (2026-12-31 chairman approval):
  * name · area or country · one line · official website link · Checked date only
  * no photo or logo copied — every card keeps its photo/logo slot blank
  * no paid placement — links are rel="noopener" (never rel="sponsored")
  * English only, no Hangul, no personal data; signature is Korea Travel Bible

Source of facts: global/research/2026-12-31-b2b2c-travel-card-20-candidates.md
(re-checked live on 2026-12-31 21:45 KST: 18 official URLs answered HTTP 200).

Run:  python3 scripts/build_partners_page.py
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import seori_stamp  # noqa: E402  (Seori check stamp CSS — 2026-12-31)

KST = timezone(timedelta(hours=9))
SITE = 'https://koreatravelbible.com'
CANON = SITE + '/partners/'
OUT = ROOT / 'partners' / 'index.html'

CHECKED = '2026-12-31'          # every official URL opened and matched that day
NOW = datetime.now(KST)
BUILD_ISO = NOW.strftime('%Y-%m-%dT%H:%M:00+09:00')

TITLE = 'Verified Korea eSIM & Stay — Korea Travel Bible'
DESC = ('Korea eSIM, SIM, Wi-Fi and stays picked for international travelers: '
        '18 independent listings in six areas, checked 2026-12-31 KST. Free, no paid placement.')
OG_DESC = ('Selected by Korea Travel Bible for international travelers — free, independent '
           'listings with no paid placement. Checked 2026-12-31 KST.')

# ---------------------------------------------------------------------------
# A. Connectivity — Korea eSIM, SIM & Wi-Fi (6)
# ---------------------------------------------------------------------------
PLACES = [
    {
        'id': '7fly', 'name': '7Fly eSIM',
        'lane': 'Taiwan → Korea · Chinese-language support',
        'note': 'Daily, total-allowance and unlimited Korea eSIM plans, sold direct from Taiwan.',
        'url': 'https://7fly.tw/destinations/kr',
    },
    {
        'id': 'kt-japan', 'name': 'KT Japan (KTジャパン)',
        'lane': 'Japan → Korea · Japanese-language support',
        'note': 'KT eSIM and USIM plans with a Korean 010 number, for travellers from Japan.',
        'url': 'https://ktjapan.co.jp/ja/business/sim/',
    },
    {
        'id': 'songwifi', 'name': 'SongWiFi (爽WiFi)',
        'lane': 'Hong Kong → Korea · Traditional Chinese support',
        'note': '12-year Hong Kong brand for Korea eSIM and Wi-Fi; 24-hour counter at Hong Kong Airport (A02).',
        'url': 'https://songwifi.com.hk/esim/KR',
    },
    {
        'id': 'imc-networks', 'name': 'IMC Networks Limited',
        'lane': 'Hong Kong → Korea · wholesale and retail',
        'note': 'Hong Kong MVNO since 2003: SKT eSIM and USIM, with a wholesale line.',
        'url': 'https://www.imcnetworks.com/',
    },
    {
        'id': 'jeko-esim', 'name': 'Jeko eSIM',
        'lane': 'Taiwan → Korea · Traditional Chinese support',
        'note': 'LG U+ eSIM for 1–90 days; a T-money card is included on plans of 3 days or more.',
        'url': 'https://www.jeko-esim.com.tw/product/korea/korea-lgu-plus-esim/',
    },
    {
        'id': 'widemobile', 'name': 'WIDEMOBILE (WiFi Dosirak)',
        'lane': 'Korea inbound · airport counters',
        'note': 'eSIM, USIM and pocket Wi-Fi, with counters at Incheon T1/T2, Gimpo, Gimhae, Daegu and '
                'Cheongju airports; hotel Wi-Fi service for guest rooms and front desks.',
        'url': 'https://www.wifidosirak.com/',
    },
]

# ---------------------------------------------------------------------------
# B. Stay — Seoul · Busan · Jeju (12 stays, 2 per area of the /stay/ pilot)
# ---------------------------------------------------------------------------
AREAS = [
    {
        'key': 'hongdae', 'name': 'Hongdae & Mapo', 'city': 'Seoul',
        'stays': [
            {
                'id': 'da-woo-house', 'name': 'Da-woo House Hongdae',
                'note': 'Guesthouse 5 minutes from Hongik Univ. Station, in Seogyo-dong.',
                'url': 'https://dawoohouse.com/en',
                'stay': '/stay/?h=Da-woo%20House%20Hongdae&amp;area=hongdae',
            },
            {
                'id': 'baroato', 'name': 'Baroato',
                'note': 'Boutique hotel in Hongdae (Donggyo-ro), with contact pages in English, Japanese and Chinese.',
                'url': 'https://www.baroato.com/contact-eng',
                'stay': '/stay/?h=Baroato%20Hongdae&amp;area=hongdae',
            },
        ],
    },
    {
        'key': 'myeongdong', 'name': 'Myeongdong & Namdaemun', 'city': 'Seoul',
        'stays': [
            {
                'id': '57-myeongdong', 'name': '57 Myeongdong Hostel',
                'note': "Hostel on Myeongdong 2-gil, 3 minutes' walk from Myeongdong Station and 5 minutes from the airport bus stop.",
                'url': 'http://57hostel.com/',
                'stay': '/stay/?h=57%20Myeongdong%20Hostel&amp;area=myeongdong',
            },
            {
                'id': 'b-my-guesthouse', 'name': 'B my guesthouse',
                'note': 'Guesthouse in Hoehyeon-dong, within walking distance of Namdaemun Market and Myeongdong.',
                'url': 'https://bmyguesthouse.com/',
                'stay': '/stay/?h=B%20my%20guesthouse&amp;area=myeongdong',
            },
        ],
    },
    {
        'key': 'euljiro', 'name': 'Euljiro', 'city': 'Seoul',
        'stays': [
            {
                'id': 'moogm', 'name': 'MOOGM Cabin Hotel Euljiro',
                'note': "Private capsule-style cabins for solo travellers, men's and women's floors apart; 2 minutes from Euljiro 4-ga Station Exit 4.",
                'url': 'https://moogm.co.kr/en/',
                'stay': '/stay/?h=MOOGM%20Euljiro&amp;area=euljiro',
            },
            {
                'id': 'hotel-arrive-tum', 'name': 'Hotel Arrive Euljiro TUM',
                'note': 'Boutique hotel in Euljiro 3-ga (Chungmu-ro 5-gil), with English and Japanese contact pages.',
                'url': 'http://www.hotelarriveeuljirotum.kr/',
                'stay': '/stay/?h=Hotel%20Arrive%20Euljiro%20TUM&amp;area=euljiro',
            },
        ],
    },
    {
        'key': 'seongsu', 'name': 'Seongsu', 'city': 'Seoul',
        'stays': [
            {
                'id': 'seoul-forest-stay', 'name': 'Seoul Forest Stay',
                'note': 'Hostel beside Seoul Forest, 3 minutes from Ttukseom Station Exit 8; dormitory beds and private rooms.',
                'url': 'https://www.seoulforeststay.com/',
                'stay': '/stay/?h=Seoul%20Forest%20Stay&amp;area=seongsu',
            },
            {
                'id': 'pointtwofive-second', 'name': 'POINTTWOFIVE·SECOND Seongsu Haus',
                'note': 'Boutique stay on Wangsimni-ro 14-gil, run from Tokyo; English and Japanese.',
                'url': 'https://www.pointtwofivesecond.com/space-korea-seongsu-haus.html',
                'stay': '/stay/?h=POINTTWOFIVE%20Second%20Seongsu%20Haus&amp;area=seongsu',
            },
        ],
    },
    {
        'key': 'haeundae', 'name': 'Haeundae & Suyeong', 'city': 'Busan',
        'stays': [
            {
                'id': 'beach-stay', 'name': 'Beach Stay Haeundae',
                'note': "Guesthouse on Gunam-ro 41beon-gil, 5 minutes' walk from Haeundae Beach; 12 rooms.",
                'url': 'https://beachstaybusan.com/',
                'stay': '/stay/?h=Beach%20Stay%20Haeundae&amp;area=haeundae',
            },
            {
                'id': 'pobi-house', 'name': 'Pobi House',
                'note': "Guesthouse on Jungdong 1-ro, 3 minutes' walk from Haeundae Beach.",
                'url': 'https://pobihouse.wixsite.com/pobi',
                'stay': '/stay/?h=Pobi%20House&amp;area=haeundae',
            },
        ],
    },
    {
        'key': 'jeju', 'name': 'Jeju City', 'city': 'Jeju',
        'stays': [
            {
                'id': 'cozy-stay-jeju', 'name': 'Cozy Stay Jeju',
                'note': 'Guesthouse near Dongmun Market (Jungang-ro 15-gil); English and Chinese guidance available.',
                'url': 'https://cozystayjeju.com/guesthouse/',
                'stay': '/stay/?h=Cozy%20Stay%20Jeju&amp;area=jeju',
            },
            {
                'id': 'ikkoi-jeju', 'name': 'ikkoi JEJU',
                'note': 'Guesthouse in Ildo 1-dong, Jeju City centre near Dongmun Market; Japanese and English.',
                'url': 'http://www.ikkoi.co.kr/',
                'stay': '/stay/?h=ikkoi%20Jeju&amp;area=jeju',
            },
        ],
    },
]

STAYS = [s for a in AREAS for s in a['stays']]
TOTAL = len(PLACES) + len(STAYS)


def esc(s: str) -> str:
    return (str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('"', '&quot;'))


def card(p: dict) -> str:
    """One listing card — photo/logo slot stays blank (no image copied)."""
    extra = ''
    if p.get('stay'):
        extra = f' · <a href="{p["stay"]}">Guest one-page ↗</a>'
    return (
        f'      <article class="card" id="{p["id"]}">\n'
        f'        <div class="slot" aria-hidden="true"><span>photo<br>logo<br>blank</span></div>\n'
        f'        <div class="who">\n'
        f'          <h3>{esc(p["name"])}</h3>\n'
        f'          <p class="lane">{esc(p["lane"])}</p>\n'
        f'          <p class="note">{esc(p["note"])}</p>\n'
        f'          <p class="meta"><a href="{esc(p["url"])}" target="_blank" rel="noopener">Official site ↗</a>{extra}'
        f'<span class="chk">Checked {CHECKED} KST</span></p>\n'
        f'        </div>\n'
        f'      </article>'
    )


def build_html() -> str:
    # connectivity cards
    conn_cards = '\n'.join(card(p) for p in PLACES)

    # stay area blocks
    blocks = []
    for a in AREAS:
        cards = '\n'.join(card({**s, 'lane': f'Stay · {a["name"]} · {a["city"]}'})
                          for s in a['stays'])
        blocks.append(
            f'    <div class="area-h">\n'
            f'      <h3 id="area-{a["key"]}">{esc(a["name"])}</h3>\n'
            f'      <span class="city">{esc(a["city"])}</span>\n'
            f'      <a href="/stay/?area={a["key"]}">Stay page for this area →</a>\n'
            f'    </div>\n'
            f'    <div class="cards">\n{cards}\n    </div>'
        )
    stay_blocks = '\n'.join(blocks)

    seori_html = (
        '<div class="ktb-sr ktb-sr--checked" role="img" '
        f'aria-label="Seori checked — {TOTAL} verified listings, checked {CHECKED} KST. '
        'Stylized AI-assisted mascot badge.">'
        '<span class="ktb-sr-ph"><img class="ktb-sr-img" src="/assets/seori-badge.webp" '
        'width="56" height="56" alt="Seori mascot" decoding="async">'
        '<span class="ktb-sr-dot" aria-hidden="true">✓</span></span>'
        f'<span class="ktb-sr-txt"><strong class="ktb-sr-main">Seori checked — {TOTAL} verified listings</strong>'
        f'<span class="ktb-sr-sub"><span>{len(PLACES)} connectivity · {len(STAYS)} stays</span> '
        f'<span class="ktb-sr-when">· Checked {CHECKED} KST</span></span>'
        '<span class="ktb-sr-ai">AI-assisted mascot</span></span></div>'
    )

    # JSON-LD — WebPage + BreadcrumbList + ItemList (name + official URL only)
    items = []
    for i, p in enumerate(PLACES, 1):
        items.append({'@type': 'ListItem', 'position': i,
                      'item': {'@type': 'Organization', 'name': p['name'], 'url': p['url']}})
    for j, s in enumerate(STAYS, len(PLACES) + 1):
        items.append({'@type': 'ListItem', 'position': j,
                      'item': {'@type': 'LodgingBusiness', 'name': s['name'], 'url': s['url']}})
    ld = {
        '@context': 'https://schema.org',
        '@graph': [
            {
                '@type': 'WebPage', '@id': CANON + '#page', 'url': CANON,
                'name': TITLE, 'description': DESC, 'inLanguage': 'en',
                'dateModified': BUILD_ISO, 'lastReviewed': CHECKED + 'T00:00:00+09:00',
                'isAccessibleForFree': True,
                'isPartOf': {'@type': 'WebSite', 'name': 'Korea Travel Bible', 'url': SITE + '/'},
                'publisher': {'@type': 'Organization', 'name': 'Korea Travel Bible', 'url': SITE + '/'},
                'mainEntity': {'@id': CANON + '#list'},
            },
            {
                '@type': 'BreadcrumbList',
                'itemListElement': [
                    {'@type': 'ListItem', 'position': 1, 'name': 'Korea Travel Bible', 'item': SITE + '/'},
                    {'@type': 'ListItem', 'position': 2, 'name': 'Verified Korea eSIM & Stay', 'item': CANON},
                ],
            },
            {
                '@type': 'ItemList', '@id': CANON + '#list',
                'name': 'Verified Korea eSIM & Stay',
                'description': 'Independent listings of Korea eSIM, SIM, Wi-Fi sellers and stays, checked 2026-12-31 KST.',
                'numberOfItems': len(items),
                'itemListOrder': 'https://schema.org/ItemListOrderAscending',
                'itemListElement': items,
            },
        ],
    }
    ld_json = json.dumps(ld, ensure_ascii=False, separators=(',', ':'))

    html = HTML_TEMPLATE
    for key, val in (
        ('@@TITLE@@', esc(TITLE)),
        ('@@DESC@@', esc(DESC)),
        ('@@OGDESC@@', esc(OG_DESC)),
        ('@@SEORI@@', seori_html),
        ('@@SEORI_CSS@@', seori_stamp.CSS.strip()),
        ('@@LDJSON@@', ld_json),
        ('@@CONN@@', conn_cards),
        ('@@STAYS@@', stay_blocks),
        ('@@TOTAL@@', str(TOTAL)),
        ('@@NCONN@@', str(len(PLACES))),
        ('@@NSTAY@@', str(len(STAYS))),
        ('@@CHECKED@@', CHECKED),
        ('@@BUILDISO@@', BUILD_ISO),
        ('@@BUILDTIME@@', NOW.strftime('%Y-%m-%d %H:%M KST')),
    ):
        html = html.replace(key, val)
    return html


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<!-- Google tag (gtag.js) — GA4 stream "Korea Travel Bible (koreatravelbible.com)" -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-LZJCQWM2YS"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  /* ?qa=1 — a test load (390 px checks, screenshots) must not land in GA4 */
  if (!/[?&]qa=1(?:&|$)/.test(location.search)) gtag('config', 'G-LZJCQWM2YS');
</script>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#fcfaf7">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>@@TITLE@@</title>
<meta name="description" content="@@DESC@@">
<link rel="canonical" href="https://koreatravelbible.com/partners/">
<meta property="og:title" content="@@TITLE@@">
<meta property="og:description" content="@@OGDESC@@">
<meta property="og:type" content="website">
<meta property="og:url" content="https://koreatravelbible.com/partners/">
<meta property="og:site_name" content="Korea Travel Bible">
<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-en-1200x630.png">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="@@TITLE@@">
<meta name="twitter:description" content="@@OGDESC@@">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/icons/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png">
<link rel="manifest" href="/manifest.json">
<script type="application/ld+json">@@LDJSON@@</script>
<style>
:root{--ink:#2b2620;--ink2:#5c5348;--ink3:#83786a;--line:#ece3d7;--bg:#fcfaf7;--card:#fff;--brand:#3f6b55;--sage:#f2f7f3;--action:#f0643c;--mono:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-size:16px;line-height:1.5;
font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Hiragino Sans","PingFang SC","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased;overflow-wrap:anywhere}
.wrap{max-width:720px;margin:0 auto;padding:0 14px}
.top{padding:10px 0 2px;font-size:12.5px}
.top a{color:var(--brand);text-decoration:none;font-weight:700}
header{background:linear-gradient(168deg,#fdf9f3 0%,#faf1e5 58%,#f6e9d8 100%);border-bottom:1px solid #f0e4d3;padding:16px 0 15px;margin-top:8px}
.brandrow{display:flex;align-items:center;gap:9px;margin:0 0 10px}
.brandrow a{display:block;line-height:0}
.brandrow img{display:block;border-radius:9px}
.kicker{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:#a9512c;font-weight:800;margin:0}
h1{font-size:24px;line-height:1.22;margin:5px 0 6px;letter-spacing:-.015em}
header p.lede{margin:0;font-size:13.5px;line-height:1.55;color:var(--ink2)}
main{padding:14px 0 26px}
h2{font-size:18px;line-height:1.3;margin:0 0 4px;letter-spacing:-.005em}
.box{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px;margin:0 0 14px}
.hint{margin:4px 0 0;font-size:13px;line-height:1.5;color:var(--ink2)}
.facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:0 0 14px}
.fact{background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 12px}
.fact b{display:block;font-size:19px;line-height:1.15;color:var(--brand);letter-spacing:-.01em}
.fact span{display:block;margin-top:2px;font-size:12px;font-weight:700;color:var(--ink2);line-height:1.35}
.rules{margin:8px 0 0;padding-left:18px;font-size:13px;line-height:1.55;color:var(--ink2)}
.rules li{margin:5px 0}
.rules b{color:var(--ink)}
.rules a,.hint a,.fine a,.card a{color:var(--brand);font-weight:700;text-decoration:none}
.jump{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:0 0 14px}
.jump a{display:flex;flex-direction:column;padding:10px 12px;border:1px solid #cfe0d6;border-radius:13px;background:var(--sage);text-decoration:none;color:var(--ink);font-size:13.5px;font-weight:800;line-height:1.3}
.jump b{font-size:11.5px;color:var(--brand);font-weight:800;margin-top:2px}
.sech{font-size:19px;margin:16px 0 3px}
.area-h{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 8px;margin:16px 0 2px;padding-top:10px;border-top:1px dashed #d9cdb9}
.area-h h3{margin:0;font-size:16px;line-height:1.3}
.area-h .city{font-size:11px;font-weight:800;letter-spacing:.04em;text-transform:uppercase;color:#a9512c}
.area-h a{margin-left:auto;font-size:12px;font-weight:800;color:var(--brand);text-decoration:none;white-space:nowrap}
.cards{display:grid;grid-template-columns:1fr;gap:9px;margin:8px 0 0}
.card{display:flex;gap:10px;align-items:flex-start;background:#fff;border:1px solid var(--line);border-radius:14px;padding:11px 12px;box-shadow:0 1px 1px rgba(35,30,24,.03)}
.slot{flex:0 0 50px;width:50px;height:50px;border:1.5px dashed #c9bca6;border-radius:10px;background:#fbf8f2;display:flex;align-items:center;justify-content:center;text-align:center;font-size:8px;line-height:1.25;letter-spacing:.05em;text-transform:uppercase;color:#a39781;font-weight:800}
.who{min-width:0;flex:1}
.card h3{margin:0;font-size:15.5px;line-height:1.3;letter-spacing:-.005em}
.lane{margin:2px 0 0;font-size:12px;font-weight:800;color:var(--brand);line-height:1.35}
.note{margin:4px 0 0;font-size:13px;line-height:1.45;color:var(--ink2)}
.meta{margin:6px 0 0;font-size:12px;font-weight:700;line-height:1.55}
.meta a{white-space:nowrap}
.chk{display:block;margin-top:1px;font-weight:700;color:var(--ink3);font-size:11.5px}
.fine{margin:10px 0 0;font-size:12.5px;line-height:1.6;color:var(--ink3)}
.foot{padding:0 14px 26px;font-size:11.5px;line-height:1.55;color:var(--ink3)}
.foot a{color:var(--brand);font-weight:700;text-decoration:none}
@media (min-width:640px){.cards{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:359px){.facts{grid-template-columns:1fr}}
@@SEORI_CSS@@
</style>
</head>
<body>
<div class="wrap top"><a href="/">Korea Travel Bible</a> › Verified Korea eSIM &amp; Stay</div>
<header>
  <div class="wrap">
    <div class="brandrow">
      <a href="/" aria-label="Korea Travel Bible"><img src="/assets/seori-logo.png" alt="" width="42" height="42" decoding="async"></a>
      <div class="kicker">Korea Travel Bible · Verified Korea eSIM &amp; Stay · EN</div>
    </div>
    @@SEORI@@
    <h1>Verified Korea eSIM &amp; Stay</h1>
    <p class="lede">Selected by Korea Travel Bible for international travelers — a free, independent listing with no paid placement. We left the photo and logo slots blank to respect copyright; owners can reply to send an official photo or logo, or request an update.</p>
  </div>
</header>
<main class="wrap">

  <div class="facts" aria-label="This list in numbers">
    <div class="fact"><b>@@TOTAL@@</b><span>independent listings</span></div>
    <div class="fact"><b>@@NCONN@@</b><span>Korea eSIM · SIM · Wi-Fi</span></div>
    <div class="fact"><b>@@NSTAY@@</b><span>stays in six areas</span></div>
    <div class="fact"><b>@@CHECKED@@</b><span>checked KST · free, no account</span></div>
  </div>

  <div class="box" id="how">
    <h2>How to read this list</h2>
    <ul class="rules">
      <li><b>Checked @@CHECKED@@ KST.</b> We opened each official website that day and matched the name, area or country and the link shown. "Verified" means that check only — it is not a rating, a review score or a certification.</li>
      <li><b>Free, independent listing — no paid placement.</b> Nobody paid to be here and no link here earns a commission. Every official link opens the operator's own website in a new tab with <code>rel="noopener"</code>, not a sponsored or affiliate link.</li>
      <li><b>No photos or logos copied.</b> Each card shows the name, the area or country, one line of facts and the official link. The photo and logo slot stays blank on purpose to respect copyright.</li>
      <li><b>Owners: send an official photo or logo, or ask for a correction.</b> Write to <a href="mailto:support@koreatravelbible.com">support@koreatravelbible.com</a> with an image you are allowed to share, or a fix to the name, area, one line or link. We update the entry and note the change in the <a href="/changelog/">public changelog</a>; an entry is removed on request.</li>
    </ul>
  </div>

  <nav class="jump" aria-label="Jump to a section">
    <a href="#connectivity">Connectivity — eSIM · SIM · Wi-Fi<b>@@NCONN@@ providers</b></a>
    <a href="#stay">Stay — Seoul · Busan · Jeju<b>@@NSTAY@@ stays</b></a>
  </nav>

  <section id="connectivity" aria-labelledby="conn-h">
    <h2 class="sech" id="conn-h">Connectivity — Korea eSIM, SIM &amp; Wi-Fi</h2>
    <p class="hint">Sellers whose official pages are written for travellers coming to Korea. The arrow shows the market each seller's pages speak to; prices and plans are always on the seller's own site.</p>
    <div class="cards">
@@CONN@@
    </div>
  </section>

  <section id="stay" aria-labelledby="stay-h">
    <h2 class="sech" id="stay-h">Stay — Seoul · Busan · Jeju</h2>
    <p class="hint">Two stays in each of the six areas of our <a href="/stay/">Stay one-page</a>. Every stay has a free guest page: today's open places nearby, live travel alerts and a printable A4 welcome card — open <em>Guest one-page</em> to see it.</p>
@@STAYS@@
  </section>

  <div class="box" id="owners">
    <h2>For owners — the photo and logo slot is yours</h2>
    <p class="hint">If you run one of the places above, the blank square is held for your official photo or logo. Send an image you are allowed to share (or a correction, or a request to remove the entry) to <a href="mailto:support@koreatravelbible.com">support@koreatravelbible.com</a> and we will place it here with the checked date. There is no fee for a listing.</p>
    <p class="fine">Want a guest page with your own name on it? Our free <a href="/stay/">Stay one-page</a> makes one link for your stay and area — today's open places nearby, live alerts, a check-in message and an A4 welcome card to print.</p>
  </div>

  <div class="box" id="more">
    <h2>More from Korea Travel Bible</h2>
    <p class="fine"><a href="/stay/">Stay one-page</a> · <a href="/open-today/">Open today — 109 places</a> · <a href="/en/alerts/">Travel alerts</a> · <a href="/hub/nearby/">109-place list</a> · <a href="/changelog/">Changelog &amp; corrections</a> · <a href="/contact.html">Contact</a></p>
  </div>
</main>
<footer class="wrap foot">
  <p>Korea Travel Bible — free, no account. This page is an independent listing of eSIM, SIM, Wi-Fi and stay providers whose official websites were opened on @@CHECKED@@ (KST). It carries no paid placement, copies no photo or logo, and is not a rating or a certification. Page built @@BUILDTIME@@. <a href="/contact.html">Contact</a></p>
</footer>

<script defer src="/assets/ktb-analytics.js?v=20261231a"></script>
</body>
</html>
"""


def main() -> int:
    html = build_html()

    errs = []
    if len(TITLE) > 60:
        errs.append(f'title is {len(TITLE)} chars (> 60)')
    if len(DESC) > 160:
        errs.append(f'description is {len(DESC)} chars (> 160)')
    if re.search(r'[\uac00-\ud7a3]', html):
        errs.append('Hangul on the EN page')
    for pat, name in ((r'(?<![A-Za-z0-9_/-])KTB(?![A-Za-z0-9_/-])', 'standalone KTB'),
                      (r'圣经|聖經', 'banned religious hanzi'),
                      (r'(?<![A-Za-z0-9])G-2-N(?![A-Za-z0-9])', 'old project code'),
                      (r'rel="sponsored"', 'rel=sponsored on an independent listing')):
        if re.search(pat, html):
            errs.append(f'forbidden token: {name}')
    if html.count('<link rel="canonical"') != 1:
        errs.append('canonical count != 1')
    if 'href="https://koreatravelbible.com/partners/"' not in html:
        errs.append('canonical url missing')
    if '@@' in html:
        errs.append('unfilled @@ token in output')
    # every listing carries an official link with rel="noopener" + a checked stamp
    n_art = len(re.findall(r'<article class="card"', html))
    if n_art != TOTAL:
        errs.append(f'card count {n_art} != {TOTAL}')
    n_noopener = len(re.findall(r'rel="noopener"', html))
    if n_noopener < TOTAL:
        errs.append(f'rel="noopener" count {n_noopener} < {TOTAL}')
    if html.count(f'Checked {CHECKED} KST') < TOTAL:
        errs.append('a card is missing its checked stamp')
    if 'data:image' in html or '<img src="http' in html:
        errs.append('an external or embedded image slipped in')
    ext_imgs = re.findall(r'<img[^>]+src="(?!\/assets\/)([^"]+)"', html)
    if ext_imgs:
        errs.append(f'non-site image: {ext_imgs[:3]}')
    if 'target="_blank" rel="noopener"' not in html:
        errs.append('official links must open in a new tab with rel=noopener')
    if errs:
        for e in errs:
            print('FAIL', e)
        return 1

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding='utf-8')
    print(f'wrote {OUT.relative_to(ROOT)} · {len(html):,} bytes · title {len(TITLE)} · desc {len(DESC)}')
    print(f'listings: {TOTAL} ({len(PLACES)} connectivity + {len(STAYS)} stays) · checked {CHECKED}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
