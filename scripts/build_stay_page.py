#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build stay/index.html — 「내 숙소 원페이지 생성기」 Hongdae · Myeongdong No.1 pilot (EN only).

A free one-page stay guide. The visitor types a stay name and picks an area
(?h=&area= in the link only — no account, no database, no server) and the page
reads the same daily files as /open-today/ and /en/alerts/:

    hub/data/spots.json · spot-status.json · spot-closures.json · today-alerts.json

to show today's open places nearby, live alerts, map searches for a convenience
store and pharmacy, a one-tap check-in message (EN · ZH · JA) and an A4
welcome card (@media print).

Run:  python3 scripts/build_stay_page.py
"""
from __future__ import annotations

import json
import re
import sys
import urllib.parse
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import seori_stamp  # noqa: E402  (서리 확인 도장 — Seori & World stage 1, 2026-12-31)

KST = timezone(timedelta(hours=9))
SITE = 'https://koreatravelbible.com'
CANON = SITE + '/stay/'
OUT = ROOT / 'stay' / 'index.html'

TITLE = 'Stay one-page: today\'s open places, alerts, print card'
DESC = ('Enter a stay name and area: a free page with today\'s open places nearby, '
        'live alerts, maps, a check-in message in EN, ZH and JA, and an A4 print card.')
OG_DESC = ('Type your stay name and area and get a free one-page guide: today\'s '
           'open places nearby, live alerts, maps, a check-in message for guests '
           'and an A4 welcome card to print.')

# Six pilot areas. `group` matches hub/data/spots.json `grp` exactly.
# `ko_anchor` is percent-encoded into the Naver Map search links at build time
# (the generated page carries no Hangul).
AREA_DEFS = [
    {
        'key': 'hongdae', 'name': 'Hongdae & Mapo', 'short': 'Hongdae', 'city': 'Seoul',
        'group': 'Hongdae & Mapo',
        'station': 'Hongik Univ. Station (Line 2 · AREX · Gyeongui–Jungang)',
        'anchor_en': 'Hongik Univ. Station, Seoul', 'ko_anchor': '홍대입구역',
        'near': '/near/seoul/hongdae-mapo/', 'night': '/near/seoul/night/',
        'default_stay': 'My Hongdae stay',
    },
    {
        'key': 'myeongdong', 'name': 'Myeongdong & Namdaemun', 'short': 'Myeongdong', 'city': 'Seoul',
        'group': 'Myeongdong & Namdaemun',
        'station': 'Myeongdong Station (Line 4)',
        'anchor_en': 'Myeongdong Station, Seoul', 'ko_anchor': '명동역',
        'near': '/near/seoul/myeongdong-namdaemun/', 'night': '/near/seoul/night/',
        'default_stay': 'My Myeongdong stay',
    },
    {
        'key': 'euljiro', 'name': 'Euljiro', 'short': 'Euljiro', 'city': 'Seoul',
        'group': 'Euljiro',
        'station': 'Euljiro 3-ga Station (Line 2 · Line 3)',
        'anchor_en': 'Euljiro 3-ga Station, Seoul', 'ko_anchor': '을지로3가역',
        'near': '/near/seoul/euljiro/', 'night': '/near/seoul/night/',
        'default_stay': 'My Euljiro stay',
    },
    {
        'key': 'seongsu', 'name': 'Seongsu', 'short': 'Seongsu', 'city': 'Seoul',
        'group': 'Seongsu',
        'station': 'Seongsu Station (Line 2)',
        'anchor_en': 'Seongsu Station, Seoul', 'ko_anchor': '성수역',
        'near': '/near/seoul/seongsu/', 'night': '/near/seoul/night/',
        'default_stay': 'My Seongsu stay',
    },
    {
        'key': 'haeundae', 'name': 'Haeundae & Suyeong', 'short': 'Haeundae', 'city': 'Busan',
        'group': 'Haeundae & Suyeong',
        'station': 'Haeundae Station (Busan Line 2)',
        'anchor_en': 'Haeundae Station, Busan', 'ko_anchor': '해운대역',
        'near': '/near/busan/haeundae-suyeong/', 'night': '/near/busan/night/',
        'default_stay': 'My Haeundae stay',
    },
    {
        'key': 'jeju', 'name': 'Jeju City', 'short': 'Jeju City', 'city': 'Jeju',
        'group': 'Jeju City',
        'station': 'Jeju City Hall / Jeju International Airport',
        'anchor_en': 'Jeju City Hall, Jeju', 'ko_anchor': '제주시청',
        'near': '/near/jeju/jeju-city/', 'night': '/near/jeju/night/',
        'default_stay': 'My Jeju City stay',
    },
]

# The two finished "No.1" pilot cards.
PILOT_CARDS = [
    ('hongdae', 'Hongdae No.1', 'Hongdae Stay No.1'),
    ('myeongdong', 'Myeongdong No.1', 'Myeongdong Stay No.1'),
]


def q(s: str) -> str:
    """Percent-encode a query string (ASCII only — seo_check forbids raw non-ASCII hrefs)."""
    return urllib.parse.quote(s, safe='')


def esc(s: str) -> str:
    return (str(s or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def load_json(rel: str):
    return json.loads((ROOT / rel).read_text(encoding='utf-8'))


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
<link rel="canonical" href="https://koreatravelbible.com/stay/">
<meta property="og:title" content="@@TITLE@@">
<meta property="og:description" content="@@OGDESC@@">
<meta property="og:type" content="website">
<meta property="og:url" content="https://koreatravelbible.com/stay/">
<meta property="og:site_name" content="Korea Travel Bible">
<meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-en-1200x630.png">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="@@TITLE@@">
<meta name="twitter:description" content="@@OGDESC@@">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32x32.png">
<link rel="apple-touch-icon" href="/icons/apple-touch-icon.png">
<link rel="manifest" href="/manifest.json">
<script type="application/ld+json">@@LDJSON@@</script>
<style>
:root{--ink:#2b2620;--ink2:#5c5348;--ink3:#83786a;--line:#ece3d7;--bg:#fcfaf7;--card:#fff;--brand:#3f6b55;--brand2:#4f8167;--sage:#f2f7f3;--action:#f0643c;--warn:#8c3f18;--warnbg:#fff4ec;--red:#9b2c20;--redbg:#fdeeea;--amber:#7a5400;--amberbg:#fff6d9;--grey:#5c5348;--greybg:#f1ede6;--ok:#2f5744;--okbg:#eaf1ec;--mono:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
*{box-sizing:border-box}
[hidden]{display:none!important}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-size:16px;line-height:1.5;
font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Hiragino Sans","PingFang SC","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased;overflow-wrap:anywhere}
.wrap{max-width:620px;margin:0 auto;padding:0 14px}
.top{padding:10px 0 2px;font-size:12.5px}
.top a{color:var(--brand);text-decoration:none;font-weight:700}
header{background:linear-gradient(168deg,#fdf9f3 0%,#faf1e5 58%,#f6e9d8 100%);border-bottom:1px solid #f0e4d3;padding:16px 0 15px;margin-top:8px}
.brandrow{display:flex;align-items:center;gap:9px;margin:0 0 10px}
.brandrow a{display:block;line-height:0}
.brandrow img{display:block;border-radius:9px}
.kicker{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:#a9512c;font-weight:800;margin:0}
h1{font-size:22px;line-height:1.28;margin:5px 0 6px;letter-spacing:-.01em}
header p.lede{margin:0;font-size:13.5px;color:var(--ink2);max-width:38em}
main{padding:14px 0 26px}
h2{font-size:17px;line-height:1.3;margin:0 0 4px;letter-spacing:-.005em}
.box{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px;margin:0 0 14px}
.box-warn{border:2px solid var(--action);background:#fff7f2}
.box-ok{border:2px solid #9cc2ab;background:var(--sage)}
.box-err{border:2px solid #e2b4a6;background:var(--redbg)}
.hint{margin:4px 0 0;font-size:13px;line-height:1.5;color:var(--ink2)}
.stamp{margin:0;font-size:12px;color:var(--ink3);font-weight:700}
.fld-l{display:block;font-size:13px;font-weight:800;color:var(--ink);margin:10px 0 5px}
.fld{display:block;width:100%;max-width:100%;min-height:48px;padding:10px 12px;border-radius:12px;border:1.5px solid #e6d3c6;background:#fffdfb;color:var(--ink);font-family:inherit;font-weight:700;font-size:16px;line-height:1.25}
.fld:focus{outline:2px solid var(--brand);outline-offset:1px;border-color:var(--brand)}
.go,.shareb,.printbtn,.msgbtn{display:flex;align-items:center;justify-content:center;width:100%;min-height:50px;border:0;border-radius:14px;font-family:inherit;font-weight:800;font-size:15px;line-height:1.2;cursor:pointer;-webkit-tap-highlight-color:transparent}
.go{margin-top:14px;background:var(--brand);color:#fff;box-shadow:0 2px 8px rgba(63,107,85,.18)}
.go:active,.shareb:active{background:#35604b}
.err{margin:10px 0 0;padding:8px 10px;border-radius:10px;background:var(--amberbg);border:1px solid #ead595;color:var(--amber);font-size:12.5px;font-weight:700}
.samples{display:grid;gap:9px;margin:10px 0 0}
.samples a{display:block;padding:12px 13px;border:1px solid #dfd2bf;border-radius:13px;background:#fffdfa;text-decoration:none;color:var(--ink);font-weight:700;font-size:14px;line-height:1.35;-webkit-tap-highlight-color:transparent}
.samples a:active{background:#fbf1e3}
.samples small{display:block;margin-top:3px;font-size:12px;font-weight:600;color:var(--ink2)}
.tagn{display:inline-block;margin-right:5px;font-size:11px;font-weight:800;color:#a9512c;letter-spacing:.03em;text-transform:uppercase}
.areagrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:10px 0 0}
.areagrid a{display:block;padding:10px 11px;border:1px solid #dfd2bf;border-radius:12px;background:#fffdfa;text-decoration:none;color:var(--ink);font-size:13.5px;line-height:1.3;font-weight:800;-webkit-tap-highlight-color:transparent}
.areagrid a:active{background:#fbf1e3}
.areagrid small{display:block;margin-top:3px;font-size:11.5px;font-weight:600;color:var(--ink2)}
.areagrid .acard{display:flex;flex-direction:column;gap:4px;min-width:0}
.areagrid a.anear{display:block;padding:0 2px;border:0;border-radius:0;background:none;text-decoration:underline;font-size:11.5px;font-weight:700;color:var(--brand);line-height:1.3}
.how{margin:8px 0 0;padding-left:18px;font-size:13px;line-height:1.55;color:var(--ink2)}
.how li{margin:3px 0}
.how code{font-family:var(--mono);font-size:11.5px;background:#f6f1e8;border-radius:5px;padding:1px 4px}
.how a,.fine a,.errp a,.errlinks a{color:var(--brand);font-weight:700}
.stayname{font-size:23px;line-height:1.22;margin:2px 0 4px;letter-spacing:-.01em}
.acts{margin:10px 0 0}
.shareb{min-height:48px;background:var(--brand);color:#fff;box-shadow:0 2px 8px rgba(63,107,85,.18)}
.copynote{margin:8px 0 0;font-size:12.5px;font-weight:700;color:var(--ok);text-align:center}
.copynote.bad{color:var(--warn)}
.urld{margin:8px 0 0}
.urld summary,.msgprev summary{font-size:11.5px;font-weight:700;color:var(--ink3);cursor:pointer;padding:2px 0}
.urld input{display:block;width:100%;margin:5px 0 0;font-family:var(--mono);font-size:11.5px;color:var(--ink2);background:#fff;border:1px solid #e6dbc9;border-radius:9px;padding:8px 9px;min-height:38px}
.sum-line{margin:8px 0 0;font-size:13px;color:var(--ink2)}
.lag{margin:8px 0 0;padding:7px 9px;border-radius:9px;background:var(--amberbg);border:1px solid #ead595;color:var(--amber);font-size:12.5px;font-weight:700}
.weather{margin:8px 0 0;font-size:12.5px;line-height:1.45;color:var(--ink2)}
.badge{display:inline-block;flex:0 0 auto;font-size:11px;font-weight:800;letter-spacing:.02em;border-radius:999px;padding:2px 8px;line-height:1.5;white-space:nowrap;margin-top:2px}
.b-closed{color:var(--red);background:var(--redbg);border:1px solid #f0c2b8}
.b-notice{color:var(--amber);background:var(--amberbg);border:1px solid #ead595}
.b-open{color:var(--ok);background:var(--okbg);border:1px solid #cfe0d6}
.b-unknown{color:var(--grey);background:var(--greybg);border:1px solid #ddd6ca}
.spots{list-style:none;margin:10px 0 0;padding:0;display:grid;gap:8px}
.spot{background:#fff;border:1px solid var(--line);border-radius:14px;padding:11px 12px;box-shadow:0 1px 1px rgba(35,30,24,.03)}
.spot-h{display:flex;gap:8px;align-items:flex-start;flex-wrap:wrap}
.spot h3{margin:0;font-size:15px;line-height:1.32;letter-spacing:-.005em;flex:1 1 200px;min-width:0}
.spot .cat{margin:2px 0 0;font-size:12px;color:var(--ink3);font-weight:700}
.spot .hrs,.spot .det{margin:4px 0 0;font-size:12.5px;line-height:1.45;color:var(--ink2)}
.spot .lk{margin:6px 0 0;font-size:12px;font-weight:700}
.spot .lk a{color:var(--brand);text-decoration:none;margin-right:10px}
.tomorrow{margin:10px 0 0;padding:8px 10px;border-radius:10px;background:#f7f4ee;border:1px dashed #d9cdb9;font-size:12.5px;line-height:1.45;color:var(--ink2)}
.fine{margin:12px 0 0;font-size:12px;line-height:1.5;color:var(--ink3)}
.fine a{color:var(--brand);font-weight:700}
.ok-line{margin:8px 0 0;font-size:14.5px;line-height:1.5;font-weight:700;color:var(--ok)}
.alertlist{list-style:none;margin:10px 0 0;padding:0;display:grid;gap:8px}
.alertlist li{padding:9px 10px;border:1px solid var(--line);border-radius:12px;background:#fff}
.alertlist .abrief{margin:0;font-size:13.5px;line-height:1.45}
.alertlist .awhen{margin:4px 0 0;font-size:12px;line-height:1.45;color:var(--ink3)}
.alertlist a{color:var(--brand);font-weight:700;text-decoration:none}
.quickgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:10px 0 0}
.qbtn{display:block;padding:10px 11px;border:1px solid #cfe0d6;border-radius:12px;background:var(--sage);text-decoration:none;color:var(--ink);font-size:13px;font-weight:800;line-height:1.3;-webkit-tap-highlight-color:transparent}
.qbtn b{display:block;margin-top:3px;font-size:11.5px;font-weight:700;color:var(--brand)}
.msgs{display:grid;gap:8px;margin:10px 0 0}
.msgbtn{min-height:46px;border:1px solid #cfe0d6;border-radius:12px;background:#fff;color:var(--brand);font-size:14px}
.briefbtns{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 0}
.briefb{min-height:46px;flex:1 1 104px;border:1px solid #cfe0d6;border-radius:12px;background:#fff;color:var(--brand);font-size:14px;font-weight:800;cursor:pointer;-webkit-tap-highlight-color:transparent}
.briefb:active{background:var(--sage)}
.briefnote{margin:8px 0 0;font-size:12.5px;line-height:1.45;color:var(--ink2);background:#f7f4ee;border:1px dashed #d9cdb9;border-radius:10px;padding:7px 9px}
.msgbtn:active{background:var(--sage)}
.msgprev{margin:8px 0 0}
.msgprev pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:12px;line-height:1.5;color:var(--ink2);background:#fffdf9;border:1px solid var(--line);border-radius:10px;padding:8px 10px;margin:6px 0 0;font-family:inherit}
.printbtn{margin-top:12px;background:var(--action);color:#fff;box-shadow:0 2px 8px rgba(240,100,60,.18)}
.printbtn:active{background:#d9532f}
.printcard{margin:0 0 14px;padding:16px;border:1.5px dashed #b9a98f;border-radius:14px;background:#fff;color:#1f1a15}
.pchead{margin:14px 0 6px;font-size:13px;font-weight:800;color:var(--ink2)}
.pc-brand{margin:0;font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;font-weight:800;color:#a9512c}
.pc-k{margin:8px 0 0;font-size:11px;letter-spacing:.14em;text-transform:uppercase;font-weight:800;color:#8a7a66}
.pc-stay{margin:1px 0 2px;font-size:26px;line-height:1.15;letter-spacing:-.02em}
.pc-area{margin:0;font-size:12.5px;color:#5c5348;font-weight:700}
.pc-cols{display:flex;gap:14px;align-items:flex-start;margin-top:14px}
.pc-left{flex:1;min-width:0}
.pc-l{display:flex;align-items:baseline;gap:8px;margin:0 0 11px;font-size:12.5px;font-weight:800;color:#2b2620}
.pc-l span{flex:0 0 96px;font-size:11.5px;letter-spacing:.02em;color:#5c5348}
.pc-l .blank{flex:1;border-bottom:1.5px solid #b9a98f;height:18px}
.pc-qr{flex:0 0 92px;width:92px;height:92px}
.qrbox{display:flex;flex-direction:column;align-items:center;justify-content:center;width:92px;height:92px;border:1.5px dashed #b9a98f;border-radius:8px;background:#faf7f1;text-align:center}
.qrbox b{font-size:22px;line-height:1;color:#b9a98f;letter-spacing:.05em}
.qrbox small{display:block;font-size:8px;line-height:1.25;color:#8a7a66;padding:0 5px;margin-top:4px}
.pc-live{margin-top:12px;padding-top:10px;border-top:1.5px solid #e0d5c3}
.pc-liveh{margin:0 0 2px;font-size:11px;letter-spacing:.1em;text-transform:uppercase;font-weight:800;color:#a9512c}
.pc-url{margin:0;font-size:14px;font-weight:800;line-height:1.3;overflow-wrap:anywhere}
.pc-check{margin:2px 0 0;font-size:11.5px;color:#5c5348;font-weight:700}
.pc-near{margin:8px 0 0;font-size:12px;line-height:1.4;color:#2b2620}
.pc-foot{margin:10px 0 0;font-size:10.5px;color:#8a7a66}
.loading{margin:14px 0;font-size:14px;color:var(--ink2);text-align:center}
.foot{padding:0 14px 26px;font-size:11.5px;line-height:1.55;color:var(--ink3)}
.foot a{color:var(--brand);font-weight:700;text-decoration:none}
@@SEORI_CSS@@
@media (max-width:359px){
.pc-cols{flex-wrap:wrap}
.pc-qr{flex-basis:auto}
.areagrid,.quickgrid{grid-template-columns:1fr}
}
@media print{
  @page{size:A4 portrait;margin:12mm}
  body{background:#fff}
  .top,header,footer,.foot,#stateLoading,#stateIntro,#stateError,#stateStay>:not(#printCard){display:none!important}
  main{padding:0}
  .wrap{max-width:none;padding:0}
  #printCard{display:block!important;margin:0;padding:18px 20px;border:2px solid #1f1a15;border-radius:0;page-break-inside:avoid}
  a{color:inherit;text-decoration:none}
}
</style>
</head>
<body>
<div class="wrap top"><a href="/">Korea Travel Bible</a> › Stay one-page</div>
<header>
  <div class="wrap">
    <div class="brandrow">
      <a href="/" aria-label="Korea Travel Bible"><img src="/assets/seori-logo.png" alt="" width="42" height="42" decoding="async"></a>
      <div class="kicker">Korea Travel Bible · stay one-page · EN pilot</div>
    </div>
    @@SEORI@@
    <h1>One page for your guests: what is open near your stay today</h1>
    <p class="lede">Type a stay name and an area. The page shows today's open places nearby, live alerts, maps for the nearest convenience store and pharmacy, a one-tap check-in message in English, Chinese and Japanese, and an A4 welcome card to print.</p>
  </div>
</header>
<main class="wrap">

  <p class="loading" id="stateLoading" hidden>Loading today's check…</p>

  <!-- no area yet: the generator + two pilot cards + six areas + how it works -->
  <section id="stateIntro" hidden>
    <div class="box">
      <h2>Make your stay page</h2>
      <p class="hint">Free, no sign-up. Nothing you type is stored — the stay name and the area live only in the link.</p>
      <form id="makerForm" novalidate>
        <label class="fld-l" for="stayName">Stay name</label>
        <input class="fld" id="stayName" name="h" type="text" maxlength="60" placeholder="e.g. Hongdae Stay No.1" autocomplete="off">
        <label class="fld-l" for="areaSel">Area or nearest station</label>
        <select class="fld" id="areaSel">
@@AREA_OPTIONS@@
        </select>
        <button class="go" type="submit" id="makeBtn">Make my one-page</button>
      </form>
      <p class="err" id="introBad" hidden>This pilot covers six areas only. Pick one of the six areas below.</p>
    </div>

    <div class="box">
      <h2>Pilot cards — Hongdae No.1 and Myeongdong No.1</h2>
      <p class="hint">Two finished cards from the pilot. Open one to see exactly what a guest sees.</p>
      <div class="samples">
@@PILOT_CARDS@@
      </div>
    </div>

    <div class="box">
      <h2>Six pilot areas</h2>
      <p class="hint">Open a card straight away, or pick an area above and add your stay name.</p>
      <div class="areagrid">
@@AREA_CARDS@@
      </div>
    </div>

    <div class="box">
      <h2>How it works</h2>
      <ol class="how">
        <li>Type a stay name and pick the area or nearest station. The page is made at once: the name and area travel in the link (<code>?h=&amp;area=</code>) — no account, no database, no cost.</li>
        <li>It reads the same morning check as <a href="/open-today/">Open today</a> and <a href="/en/alerts/">Travel alerts</a>: nearby places open today, any notice, the weekly-checked ones, today's live notices, and map searches for a convenience store and pharmacy.</li>
        <li>Hosts can copy a one-line check-in message in English, Simplified Chinese or Japanese, and print an A4 welcome card with Wi-Fi blanks, a QR space and the live link.</li>
      </ol>
      <p class="fine">Pilot: English only, six areas — Hongdae, Myeongdong, Euljiro, Seongsu, Haeundae and Jeju City. Also on Korea Travel Bible: <a href="/open-today/">Open today</a> · <a href="/en/alerts/">Travel alerts</a> · <a href="/hub/nearby/">109-place list</a> · <a href="/route/">Live companion link</a> · <a href="/changelog/">Changelog &amp; corrections</a> · <a href="/partners/">Verified eSIM &amp; Stay</a></p>
    </div>
  </section>

  <!-- the daily files could not be loaded -->
  <section id="stateError" hidden>
    <div class="box box-err">
      <h2>Today's check could not load</h2>
      <p class="hint errp">This page reads the daily check files when it opens. The network blocked them just now — open the live pages instead, or try this link again in a minute:</p>
      <p class="errlinks"><a href="/open-today/">Open today &amp; tomorrow — 109 places ↗</a><br><a href="/en/alerts/">Today's alerts and changes ↗</a></p>
    </div>
  </section>

  <!-- the generated stay page -->
  <section id="stateStay" hidden>
    <div class="box" id="stayHead">
      <p class="kicker">Stay one-page</p>
      <h2 class="stayname" id="stayTitle"></h2>
      <p class="stamp" id="stayArea"></p>
      <p class="stamp" id="stayDate"></p>
      <div class="acts">
        <button type="button" class="shareb" id="copyLinkBtn"><span aria-hidden="true">📋</span><span>Copy this page's link</span></button>
        <p class="copynote" id="copyNote" hidden aria-live="polite"></p>
        <details class="urld"><summary>Or copy this link:</summary><input type="text" id="urlBox" readonly aria-label="This stay page's link"></details>
      </div>
    </div>

    <div class="box" id="briefBox" hidden>
      <h2>Today's briefing — 3-second listen</h2>
      <p class="stamp" id="briefStamp"></p>
      <div class="briefbtns" role="group" aria-label="Listen to today's briefing in your language">
        <button type="button" class="briefb" data-lg="en">English</button>
        <button type="button" class="briefb" data-lg="zh">简体中文</button>
        <button type="button" class="briefb" data-lg="tw">繁體中文</button>
        <button type="button" class="briefb" data-lg="ja">日本語</button>
        <button type="button" class="briefb" data-lg="es">Español</button>
      </div>
      <p class="briefnote" id="briefNote" hidden aria-live="polite"></p>
    </div>

    <div class="box" id="todayBox">
      <h2>Open near you today</h2>
      <p class="stamp" id="todayStamp"></p>
      <p class="sum-line" id="todaySum"></p>
      <p class="lag" id="todayLag" hidden></p>
      <p class="weather" id="weatherLine" hidden></p>
      <ul class="spots" id="spotList"></ul>
      <p class="tomorrow" id="tomorrowLine" hidden></p>
      <p class="fine" id="moreLinks"></p>
    </div>

    <div class="box" id="alertBox">
      <h2>Alerts today</h2>
      <p class="stamp" id="alertStamp"></p>
      <ul class="alertlist" id="alertList"></ul>
      <p class="fine"><a id="alertAll" href="/en/alerts/">All today's alerts and sources ↗</a></p>
    </div>

    <div class="box" id="quickBox">
      <h2>Around your stay</h2>
      <p class="hint" id="quickHint"></p>
      <div class="quickgrid" id="quickGrid"></div>
      <p class="fine" id="quickFine"></p>
    </div>

    <div class="box" id="hostBox">
      <h2>For the host</h2>
      <p class="hint">One-tap check-in messages — your stay name and this page's live link are already inside.</p>
      <div class="msgs">
        <button type="button" class="msgbtn" data-lang="en">Copy English message</button>
        <button type="button" class="msgbtn" data-lang="zh">复制中文消息</button>
        <button type="button" class="msgbtn" data-lang="ja">日本語メッセージをコピー</button>
      </div>
      <p class="copynote" id="msgNote" hidden aria-live="polite"></p>
      <details class="msgprev"><summary>Preview the check-in messages</summary><pre id="msgPreview"></pre></details>
      <button type="button" class="printbtn" id="printBtn"><span aria-hidden="true">🖨</span><span>Print the A4 welcome card</span></button>
      <p class="fine">In the print dialog choose A4 and turn “headers and footers” off.</p>
    </div>

    <p class="pchead" id="pcHead">A4 welcome card — print preview</p>
    <div class="printcard" id="printCard">
      <p class="pc-brand">Korea Travel Bible · stay one-page</p>
      <p class="pc-k">Welcome</p>
      <h2 class="pc-stay" id="pcStay"></h2>
      <p class="pc-area" id="pcArea"></p>
      <div class="pc-cols">
        <div class="pc-left">
          <p class="pc-l"><span>Wi-Fi name</span><i class="blank"></i></p>
          <p class="pc-l"><span>Wi-Fi password</span><i class="blank"></i></p>
          <p class="pc-l"><span>Check-out</span><i class="blank"></i></p>
          <p class="pc-l"><span>Host contact</span><i class="blank"></i></p>
        </div>
        <div class="pc-qr"><div class="qrbox"><b>QR</b><small>place your stay-page QR here</small></div></div>
      </div>
      <div class="pc-live">
        <p class="pc-liveh">Live today — open places, alerts and maps</p>
        <p class="pc-url" id="pcUrl"></p>
        <p class="pc-check" id="pcChecked"></p>
      </div>
      <p class="pc-near" id="pcNear"></p>
      <p class="pc-foot">Free, no account · checked every morning by Korea Travel Bible</p>
    </div>

    <p class="fine"><a href="/stay/">Make another stay page ↻</a> · <a href="/open-today/">Open today</a> · <a href="/en/alerts/">Travel alerts</a> · <a href="/hub/nearby/">109-place list</a> · <a href="/route/">Live companion link</a> · <a href="/changelog/">Changelog &amp; corrections</a> · <a href="/partners/">Verified eSIM &amp; Stay</a></p>
  </section>
</main>
<footer class="wrap foot">
  <p>Korea Travel Bible — free, no account. This page reads the same public daily files as <a href="/open-today/">Open today</a> and <a href="/en/alerts/">Travel alerts</a>: spots.json, spot-status.json, spot-closures.json and today-alerts.json. 105 of the 109 places are checked daily; 4 street-level anchors weekly. Nothing you type is stored — the stay name and area stay in the link.</p>
</footer>

<script defer src="/assets/ktb-analytics.js?v=20261231a"></script>
<script>
(function () {
  'use strict';
  var DATA = '/hub/data/';
  var HREF_ALERTS = '/en/alerts/';
  var WD = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  var CAT = { food: 'Eat & Drink', cafe: 'Cafe', beauty: 'Beauty', transit: 'Transit', culture: 'Sights & culture', kpop: 'K-pop', market: 'Market', indoor: 'Rain-proof indoors' };
  var AREAS = @@AREAS_JSON@@;
  var BRIEF = @@BRIEF_JSON@@;
  var BRIEF_STAMP = @@BRIEF_STAMP@@;
  var VOICE_LANG = { en: 'en-US', zh: 'zh-CN', tw: 'zh-TW', ja: 'ja-JP', es: 'es-ES' };
  /* 3-second briefing: the browser's own speechSynthesis only (0 won, nothing sent). */
  function speakBrief(lg) {
    var txt = (BRIEF && BRIEF[lg]) || '';
    var note = $('briefNote');
    if (!txt) return;
    if (typeof window.speechSynthesis === 'undefined' || typeof window.SpeechSynthesisUtterance === 'undefined') {
      if (note) { note.hidden = false; note.className = 'briefnote'; note.textContent = 'This browser has no built-in voice. Briefing: ' + txt; }
      return;
    }
    try {
      window.speechSynthesis.cancel();
      var u = new window.SpeechSynthesisUtterance(txt);
      u.lang = VOICE_LANG[lg] || 'en-US';
      u.rate = 0.98;
      var vs = window.speechSynthesis.getVoices() || [];
      var base = u.lang.toLowerCase().split('-')[0];
      for (var i = 0; i < vs.length; i++) {
        if ((vs[i].lang || '').toLowerCase().indexOf(base) === 0) { u.voice = vs[i]; break; }
      }
      window.speechSynthesis.speak(u);
      if (note) { note.hidden = false; note.className = 'briefnote'; note.textContent = 'Reading (' + u.lang + '): ' + txt; }
    } catch (e) {
      if (note) { note.hidden = false; note.className = 'briefnote'; note.textContent = 'Voice failed on this browser. Briefing: ' + txt; }
    }
  }

  var $ = function (id) { return document.getElementById(id); };
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }
  function clean(s, n) {
    return String(s == null ? '' : s).replace(/[\u0000-\u001f\u007f]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, n);
  }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function parseYmd(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || '');
    return m ? new Date(+m[1], +m[2] - 1, +m[3]) : null;
  }
  function ymd(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function shiftDay(d, n) { return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n); }
  function nthOfMonth(d) { return Math.floor((d.getDate() - 1) / 7) + 1; }
  function kstToday() {
    try {
      var p = new Intl.DateTimeFormat('en-US', { timeZone: 'Asia/Seoul', year: 'numeric', month: '2-digit', day: '2-digit' })
        .formatToParts(new Date()).reduce(function (o, x) { o[x.type] = x.value; return o; }, {});
      return p.year + '-' + p.month + '-' + p.day;
    } catch (e) { return ymd(new Date()); }
  }
  function fmtLong(ds) {
    var d = parseYmd(ds); if (!d) return ds;
    try { return new Intl.DateTimeFormat('en-GB', { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' }).format(d); }
    catch (e) { return ds; }
  }
  function fmtShort(ds) {
    var d = parseYmd(ds); if (!d) return ds || '';
    try { return new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'short', year: 'numeric' }).format(d); }
    catch (e) { return ds; }
  }
  function stampText(checkedAt, dataDate) {
    var m = /^(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2})/.exec(checkedAt || '');
    if (m) return m[1] + ' ' + m[2] + ' KST';
    return (dataDate || '') + ' KST';
  }
  function firstSentence(txt, max) {
    txt = String(txt || '').replace(/\s+/g, ' ').trim();
    if (!txt) return '';
    var m = txt.match(/^.*?[.!?](\s|$)/);
    var s = m ? m[0].trim() : txt;
    if (s.length > max) s = s.slice(0, max - 1).replace(/\s+\S*$/, '') + '…';
    return s;
  }
  function clip(txt, max) {
    var t = String(txt || '').replace(/\s+/g, ' ').trim();
    if (t.length <= max) return t;
    var cut = t.slice(0, max - 1);
    var sp = cut.lastIndexOf(' ');
    if (sp > max * 0.6) cut = cut.slice(0, sp);
    return cut.replace(/[\s,.;:]+$/, '') + '…';
  }

  /* ---- closing-day rules (same file and rule as /hub/nearby/ and /route/) ---- */
  var CLOS = null;
  function holidayOf(ds) {
    var a = (CLOS && CLOS.holidays) || [];
    for (var i = 0; i < a.length; i++) if (a[i].date === ds) return a[i];
    return null;
  }
  function holMatch(list, h) {
    if (!list || !h) return false;
    for (var i = 0; i < list.length; i++) {
      var k = list[i];
      if (k === 'ph') return true;
      if (k === 'lunar' && h.kind.indexOf('lunar') === 0) return true;
      if (k === h.kind) return true;
    }
    return false;
  }
  function spotClos(no) { return (CLOS && CLOS.spots && CLOS.spots[String(no)]) || null; }
  function shiftedTo(c, d) {
    if (!c.w) return false;
    for (var k = 1; k <= 6; k++) {
      var h = shiftDay(d, -k);
      if (!holidayOf(ymd(h))) continue;
      if (c.w.indexOf(h.getDay()) === -1) continue;
      if (c.nth && c.nth.indexOf(nthOfMonth(h)) === -1) continue;
      var all = true;
      for (var j = 1; j < k; j++) { if (!holidayOf(ymd(shiftDay(d, -j)))) { all = false; break; } }
      return all;
    }
    return false;
  }
  function closureOf(no, ds) {
    var c = spotClos(no); if (!c) return null;
    var d = parseYmd(ds); if (!d) return null;
    var wd = d.getDay(), h = holidayOf(ds);
    if (h && holMatch(c.hol, h)) return { k: 'hol', h: h };
    if (c.w && c.w.indexOf(wd) !== -1 && (!c.nth || c.nth.indexOf(nthOfMonth(d)) !== -1)) {
      if (c.shift && h) return null;
      return { k: 'wk', wd: wd };
    }
    if (c.shift && !h && shiftedTo(c, d)) return { k: 'wk', wd: wd, moved: true };
    return null;
  }
  function holNameByKind(kind) {
    var a = (CLOS && CLOS.holidays) || [];
    for (var i = 0; i < a.length; i++) if (a[i].kind === kind) return (a[i].n && a[i].n.en) || kind;
    return kind;
  }
  function noticeActive(n, ds) {
    if (!n) return false;
    var f = n.from, t = n.to;
    if (f && ds < f) return false;
    if (t && ds > t) return false;
    return !!(f || t);
  }
  function reasonText(r) {
    if (!r) return '';
    if (r === 'hours_change') return 'Hours changed';
    if (r === 'notice') return 'Has a notice';
    if (r.indexOf('holiday_') === 0) return 'Public holiday: ' + holNameByKind(r.slice(8));
    if (r.indexOf('regular_') === 0) {
      var w = r.slice(8);
      if (/_shift$/.test(w)) return 'Regular closing day moved by a public holiday (' + w.replace('_shift', '') + ')';
      return 'Regular closing day (' + w + ')';
    }
    return '';
  }
  function alertForSpot(no, target, alerts) {
    for (var i = 0; i < alerts.length; i++) {
      var a = alerts[i];
      if (a.spotNo !== no) continue;
      if (a.from && target < a.from) continue;
      if (a.to && target > a.to) continue;
      return a;
    }
    return null;
  }

  /* ---- URL parameters: ?h= (stay name) and ?area= (pilot area key) ---- */
  var qs = new URLSearchParams(location.search);
  var RAW_H = clean(qs.get('h'), 60);
  var RAW_AREA = clean(qs.get('area'), 40).toLowerCase();
  var AREA_ALIAS = {
    'hongik univ': 'hongdae', 'hongik univ station': 'hongdae', 'hongik univ. station': 'hongdae',
    'hongik univ. station, seoul': 'hongdae', 'hongik university': 'hongdae', 'hongik univ. station (line 2 · arex · gyeongui–jungang)': 'hongdae',
    'hongdae station': 'hongdae', 'mapo': 'hongdae', 'yeonnam': 'hongdae', 'mangwon': 'hongdae',
    'myeongdong station': 'myeongdong', 'myeong-dong': 'myeongdong', 'namdaemun': 'myeongdong', 'namdaemun market': 'myeongdong',
    'euljiro 1-ga': 'euljiro', 'euljiro 1-ga station': 'euljiro', 'euljiro 3-ga': 'euljiro', 'euljiro 3-ga station': 'euljiro', 'euljiro station': 'euljiro',
    'seongsu station': 'seongsu', 'seongsu-dong': 'seongsu',
    'haeundae station': 'haeundae', 'suyeong': 'haeundae', 'gwangalli': 'haeundae', 'busan': 'haeundae',
    'jeju city hall': 'jeju', 'jeju airport': 'jeju', 'jeju international airport': 'jeju', 'jeju island': 'jeju'
  };
  function resolveArea(s) {
    if (!s) return null;
    if (Object.prototype.hasOwnProperty.call(AREAS, s)) return s;
    if (Object.prototype.hasOwnProperty.call(AREA_ALIAS, s)) return AREA_ALIAS[s];
    for (var k in AREAS) {
      if (!Object.prototype.hasOwnProperty.call(AREAS, k)) continue;
      var a = AREAS[k];
      if (String(a.group).toLowerCase() === s || String(a.name).toLowerCase() === s || String(a.short).toLowerCase() === s) return k;
    }
    return null;
  }
  var AREA_KEY = resolveArea(RAW_AREA);
  var STAY_URL = '';
  function buildStayUrl() {
    var u = location.origin + '/stay/?';
    if (RAW_H) u += 'h=' + encodeURIComponent(RAW_H) + '&';
    return u + 'area=' + AREA_KEY;
  }

  function show(id, on) { var el = $(id); if (el) el.hidden = !on; }
  function copyText(txt, done) {
    function legacy() {
      var i = document.createElement('textarea');
      i.value = txt; i.setAttribute('readonly', '');
      i.style.cssText = 'position:fixed;top:-1000px;left:0;opacity:0';
      document.body.appendChild(i); i.select();
      var ok = false;
      try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
      document.body.removeChild(i);
      return ok;
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(txt).then(function () { done(true); }, function () { done(legacy()); });
    } else { done(legacy()); }
  }

  function render(docs) {
    var spotsDoc = docs[0], stDoc = docs[1], closDoc = docs[2], alDoc = docs[3];
    CLOS = closDoc;
    var area = AREAS[AREA_KEY];
    var spots = (spotsDoc.spots || []).filter(function (s) { return s.grp === area.group; });
    var stAll = stDoc.spots || {};
    var meta = stDoc.meta || {};
    var dataDate = meta.updated || (spotsDoc.meta || {}).verifiedDate || '';
    var checkedAt = meta.checkedAt || '';
    var stamp = stampText(checkedAt, dataDate);
    var todayK = kstToday();
    var isToday = dataDate === todayK;
    var stayName = RAW_H || area.defaultStay;
    var alerts = (alDoc && alDoc.alerts) || [];

    /* ---- nearby places for today (spot-status is the morning synthesis of closures + notices) ---- */
    var ROWS = spots.map(function (s) {
      var st = stAll[String(s.no)] || {};
      var row = { s: s, state: 'open', label: 'Open today', detail: '' };
      if (st.status === 'closed_today') {
        row.state = 'closed'; row.label = 'Closed today';
        row.detail = reasonText(st.reason) || 'Published closing day';
      } else if (st.status === 'notice') {
        row.state = 'notice';
        row.label = (st.reason === 'hours_change') ? 'Hours changed' : 'Notice';
        var n = s.notice;
        if (n && noticeActive(n, dataDate)) row.detail = firstSentence(n.en, 170);
        else { var al = alertForSpot(s.no, dataDate, alerts); if (al) row.detail = firstSentence(al.brief && al.brief.en, 170); }
      } else if (st.status === 'unknown') {
        row.state = 'unknown'; row.label = 'Checked weekly';
        row.detail = 'Last checked ' + fmtShort(st.verified || s.verified || '') + ' — re-check before you go';
      }
      return row;
    });
    var n = { open: 0, notice: 0, unknown: 0, closed: 0 };
    ROWS.forEach(function (r) { n[r.state]++; });
    var counts = [];
    if (n.open) counts.push(n.open + ' open today');
    if (n.notice) counts.push(n.notice + ' with a notice');
    if (n.closed) counts.push(n.closed + ' closed today');
    if (n.unknown) counts.push(n.unknown + ' checked weekly');

    /* ---- stay head ---- */
    STAY_URL = buildStayUrl();
    $('stayTitle').textContent = stayName;
    $('stayArea').textContent = 'Area: ' + area.name + ' · ' + area.city + ' · ' + area.station;
    $('stayDate').textContent = 'Today is ' + fmtLong(todayK) + ' (KST). Checked ' + stamp + '.';
    $('urlBox').value = STAY_URL;

    /* ---- today's briefing: one tap, a 3-second sentence, the browser's own voice ---- */
    if (BRIEF && Object.keys(BRIEF).length) {
      show('briefBox', true);
      $('briefStamp').textContent = BRIEF_STAMP || ('Checked ' + stamp + ' · /wire/');
      Array.prototype.forEach.call(document.querySelectorAll('.briefb'), function (b) {
        b.addEventListener('click', function () { speakBrief(b.getAttribute('data-lg')); });
      });
      try { if (window.speechSynthesis && window.speechSynthesis.getVoices) window.speechSynthesis.getVoices(); } catch (e) {}
    }

    /* ---- open near you today ---- */
    $('todayStamp').textContent = 'Checked ' + stamp + ' · ' + ROWS.length + ' place' + (ROWS.length === 1 ? '' : 's') + ' in ' + area.name;
    $('todaySum').textContent = (counts.length ? counts.join(' · ') : 'No place in this area is in the daily check yet') + '.';
    if (!isToday) {
      show('todayLag', true);
      $('todayLag').textContent = "Today's morning check has not been published yet — the latest list is dated " + fmtShort(dataDate) + '. This card shows that check.';
    }
    var w = alDoc && alDoc.weather;
    if (w && w.today && area.city === 'Seoul') {
      var ww = (w.today.word && w.today.word.en) || w.today.condition || '';
      if (ww) ww = ww.charAt(0).toUpperCase() + ww.slice(1);
      var wline = 'Seoul weather today: ' + ww;
      if (w.today.high != null) wline += ' · high ' + w.today.high + '°C';
      if (w.today.low != null) wline += ', low ' + w.today.low + '°C';
      var fm = /T(\d{2}:\d{2})/.exec(w.fetched || '');
      if (fm) wline += ' (fetched ' + fm[1] + ' KST)';
      show('weatherLine', true);
      $('weatherLine').textContent = wline;
    }
    $('spotList').innerHTML = ROWS.map(function (r) {
      var s = r.s;
      var cat = [CAT[s.cat] || '', s.area || ''].filter(Boolean).join(' · ');
      var hrs = (s.hours && s.hours.en) || '';
      var links = '';
      if (s.google) links += '<a href="' + esc(s.google) + '" target="_blank" rel="noopener">Google Maps ↗</a>';
      if (s.naver) links += '<a href="' + esc(s.naver) + '" target="_blank" rel="noopener">Naver Map ↗</a>';
      links += '<a href="/open-today/#spot-' + s.no + '">Details ↗</a>';
      return '<li class="spot"><div class="spot-h"><span class="badge b-' + r.state + '">' + esc(r.label) + '</span>' +
        '<h3>' + esc(s.en) + '</h3></div>' +
        (cat ? '<p class="cat">' + esc(cat) + '</p>' : '') +
        (hrs ? '<p class="hrs">' + esc(hrs) + '</p>' : '') +
        (r.detail ? '<p class="det">' + esc(r.detail) + '</p>' : '') +
        '<p class="lk">' + links + '</p></li>';
    }).join('');

    /* tomorrow: spot-closures.json closes the next day early for guests checking in tonight */
    var td = parseYmd(dataDate) || new Date();
    var tds = ymd(shiftDay(td, 1));
    var closedT = ROWS.filter(function (r) { return !!closureOf(r.s.no, tds); });
    var holT = holidayOf(tds);
    var tlabel = fmtShort(tds) + (holT && holT.n && holT.n.en ? ' (' + holT.n.en + ')' : '');
    show('tomorrowLine', true);
    if (closedT.length) {
      $('tomorrowLine').textContent = 'Tomorrow, ' + tlabel + ': ' + closedT.length + ' closed — ' +
        closedT.map(function (r) { return r.s.en; }).join(', ') + '. Closing days follow each operator\'s published rule.';
    } else {
      $('tomorrowLine').textContent = 'Tomorrow, ' + tlabel + ': no published closing day among these ' + ROWS.length +
        ' places (closing days follow each operator\'s published rule — reopened on the day for the morning check).';
    }
    $('moreLinks').innerHTML = 'More: <a href="' + esc(area.near) + '">' + esc(area.name) + ' nearby guide ↗</a> · ' +
      '<a href="/open-today/">Open today page ↗</a> · <a href="/hub/nearby/">109-place list ↗</a>';

    /* ---- alerts live today (today-alerts.json) ---- */
    var active = alerts.filter(function (a) {
      return (!a.from || a.from <= dataDate) && (!a.to || dataDate <= a.to);
    }).sort(function (p, q2) { return (p.priority || 0) - (q2.priority || 0); });
    var top = active.slice(0, 4);
    if (active.length) {
      $('alertBox').className = 'box box-warn';
      $('alertStamp').textContent = 'Live on ' + dataDate + ' · ' + active.length + ' notice' + (active.length === 1 ? '' : 's') +
        (active.length > top.length ? ' — top ' + top.length + ' shown' : '');
      $('alertList').innerHTML = top.map(function (a) {
        var brief = clip((a.brief && a.brief.en) || (a.title && a.title.en) || '', 260);
        var when = (a.when && a.when.en) || '';
        var href = (a.href && (a.href.en || a.href)) || HREF_ALERTS;
        if (typeof href !== 'string') href = HREF_ALERTS;
        var lt = (a.linkText && a.linkText.en) || 'details';
        return '<li><p class="abrief">' + esc(brief) + '</p><p class="awhen">' + esc(when) + (when ? ' · ' : '') +
          '<a href="' + esc(href) + '">' + esc(lt) + ' ↗</a></p></li>';
      }).join('');
      $('alertAll').textContent = "All today's alerts and sources (" + active.length + ') ↗';
    } else {
      $('alertBox').className = 'box box-ok';
      $('alertStamp').textContent = 'Checked ' + stamp;
      $('alertList').innerHTML = '<li><p class="abrief">No dated alert is active today.</p></li>';
      $('alertAll').textContent = "Today's alerts and changes ↗";
    }
    $('alertAll').setAttribute('href', HREF_ALERTS);

    /* ---- around your stay: Google / Naver map searches for a convenience store and pharmacy ---- */
    $('quickHint').textContent = 'Map searches near ' + area.anchorEn + '. They open in your map app and use your current location.';
    $('quickGrid').innerHTML =
      '<a class="qbtn" href="' + esc(area.googleStore) + '" target="_blank" rel="noopener">Convenience store<b>Google Maps ↗</b></a>' +
      '<a class="qbtn" href="' + esc(area.naverStore) + '" target="_blank" rel="noopener">Convenience store<b>Naver Map ↗</b></a>' +
      '<a class="qbtn" href="' + esc(area.googlePharm) + '" target="_blank" rel="noopener">Pharmacy<b>Google Maps ↗</b></a>' +
      '<a class="qbtn" href="' + esc(area.naverPharm) + '" target="_blank" rel="noopener">Pharmacy<b>Naver Map ↗</b></a>';
    $('quickFine').innerHTML = 'More: <a href="' + esc(area.night) + '">Places open late ↗</a> · ' +
      '<a href="/hub/nearby/">109-place map list ↗</a>';

    /* ---- host: one-line check-in messages (EN · ZH · JA) ---- */
    var MSGS = {
      en: 'Welcome to ' + stayName + '! What is open near us today, live alerts and maps: ' + STAY_URL + ' (updated every morning, free)',
      zh: '欢迎入住' + stayName + '！附近今日营业情况、实时提醒和地图都在这里：' + STAY_URL + '（每天早上更新，免费）',
      ja: 'ようこそ ' + stayName + ' へ！近くの今日の営業状況・注意報・地図はこちら：' + STAY_URL + '（毎朝更新・無料）'
    };
    var MSG_LABEL = { en: 'English', zh: 'Chinese', ja: 'Japanese' };
    $('msgPreview').textContent = MSGS.en + '\n\n' + MSGS.zh + '\n\n' + MSGS.ja;

    /* ---- print card ---- */
    $('pcStay').textContent = stayName;
    $('pcArea').textContent = area.name + ' · ' + area.city;
    $('pcUrl').textContent = STAY_URL.replace(/^https?:\/\//, '');
    $('pcChecked').textContent = 'Checked ' + stamp;
    var openNames = ROWS.filter(function (r) { return r.state === 'open'; }).map(function (r) { return r.s.en; });
    $('pcNear').textContent = openNames.length
      ? 'Open near you today: ' + openNames.slice(0, 4).join(' · ') + (openNames.length > 4 ? ' and ' + (openNames.length - 4) + ' more' : '') + '.'
      : 'See the link for today\'s open places.';

    /* ---- buttons ---- */
    $('copyLinkBtn').addEventListener('click', function () {
      copyText(STAY_URL, function (ok) {
        var note = $('copyNote'); note.hidden = false;
        note.className = 'copynote' + (ok ? '' : ' bad');
        note.textContent = ok ? 'Link copied — send it to your guests.' : 'Copy the link from the box below.';
      });
    });
    Array.prototype.forEach.call(document.querySelectorAll('.msgbtn'), function (b) {
      b.addEventListener('click', function () {
        var lg = b.getAttribute('data-lang');
        copyText(MSGS[lg], function (ok) {
          var note = $('msgNote'); note.hidden = false;
          note.className = 'copynote' + (ok ? '' : ' bad');
          note.textContent = ok ? ('Copied the ' + MSG_LABEL[lg] + ' check-in message.') : 'Copy failed — select the message in the preview and copy it.';
        });
      });
    });
    $('printBtn').addEventListener('click', function () { window.print(); });

    show('stateLoading', false); show('stateIntro', false); show('stateError', false); show('stateStay', true);
  }

  function fail() {
    show('stateLoading', false); show('stateStay', false); show('stateIntro', false); show('stateError', true);
  }

  function init() {
    var form = $('makerForm');
    if (form) form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var nm = clean($('stayName').value, 60);
      var k = $('areaSel').value;
      var u = location.origin + '/stay/?';
      if (nm) u += 'h=' + encodeURIComponent(nm) + '&';
      u += 'area=' + encodeURIComponent(k);
      location.href = u;
    });
    if (!AREA_KEY) {
      show('stateLoading', false);
      show('stateIntro', true);
      if (RAW_AREA) show('introBad', true);
      if ($('stayName') && RAW_H) $('stayName').value = RAW_H;
      return;
    }
    if ($('areaSel')) $('areaSel').value = AREA_KEY;
    if ($('stayName') && RAW_H) $('stayName').value = RAW_H;
    show('stateLoading', true);
    var v = kstToday().replace(/-/g, '');
    Promise.all([
      fetch(DATA + 'spots.json?v=' + v).then(okJson),
      fetch(DATA + 'spot-status.json?v=' + v).then(okJson),
      fetch(DATA + 'spot-closures.json?v=' + v).then(okJson),
      fetch(DATA + 'today-alerts.json?v=' + v).then(okJson)
    ]).then(function (docs) { render(docs); }).catch(fail);
  }

  function okJson(r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
</script>
</body>
</html>
"""


def main() -> int:
    spots_doc = load_json('hub/data/spots.json')
    status_doc = load_json('hub/data/spot-status.json')
    alerts_doc = load_json('hub/data/today-alerts.json')
    load_json('hub/data/spot-closures.json')  # present in the repo (fetched client-side)

    spots = spots_doc.get('spots') or []
    meta = status_doc.get('meta') or {}
    data_date = meta.get('updated') or (spots_doc.get('meta') or {}).get('verifiedDate') or ''
    checked_at = meta.get('checkedAt') or ''
    m = re.match(r'^\d{4}-\d{2}-\d{2}T(\d{2}:\d{2})', checked_at)
    stamp_time = m.group(1) if m else ''
    coverage = (meta.get('coverage') or {})
    cov_checked = coverage.get('checked', 105)
    cov_total = coverage.get('total', 109)

    active = [a for a in (alerts_doc.get('alerts') or [])
              if (not a.get('from') or a['from'] <= data_date)
              and (not a.get('to') or data_date <= a['to'])]

    sr_kind = 'alert' if active else 'checked'
    sr_state = seori_stamp.resolve(sr_kind, data_date, seori_stamp.kst_today())
    sr_sub = (f'{len(active)} active notices' if active
              else f'{cov_checked}/{cov_total} confirmed today')
    seori_html = seori_stamp.render('en', sr_state, data_date, stamp_time or None, sr_sub)

    # ---- areas (counts from spots.json + map search links, ASCII hrefs) ----
    areas_js = {}
    opts, cards = [], []
    for a in AREA_DEFS:
        cnt = sum(1 for s in spots if s.get('grp') == a['group'])
        if cnt == 0:
            raise SystemExit(f"area group not in spots.json: {a['group']}")
        g_store = 'https://www.google.com/maps/search/?api=1&query=' + q('convenience store near ' + a['anchor_en'])
        g_pharm = 'https://www.google.com/maps/search/?api=1&query=' + q('pharmacy near ' + a['anchor_en'])
        n_store = 'https://map.naver.com/p/search/' + q(a['ko_anchor'] + ' 편의점')
        n_pharm = 'https://map.naver.com/p/search/' + q(a['ko_anchor'] + ' 약국')
        areas_js[a['key']] = {
            'key': a['key'], 'name': a['name'], 'short': a['short'], 'city': a['city'],
            'group': a['group'], 'station': a['station'], 'anchorEn': a['anchor_en'],
            'defaultStay': a['default_stay'], 'count': cnt,
            'near': a['near'], 'night': a['night'],
            'googleStore': g_store, 'googlePharm': g_pharm,
            'naverStore': n_store, 'naverPharm': n_pharm,
        }
        opts.append(f'          <option value="{a["key"]}">{esc(a["name"])} — {esc(a["station"])}</option>')
        cards.append(
            f'        <div class="acard"><a href="/stay/?area={a["key"]}"><b>{esc(a["name"])}</b>'
            f'<small>{esc(a["station"].split(" (")[0])} · {cnt} place{"s" if cnt != 1 else ""}</small></a>'
            f'<a class="anear" href="{esc(a["near"])}">More open places in {esc(a["name"])} →</a></div>'
        )

    pilot_cards = []
    for key, tag, stay in PILOT_CARDS:
        a = next(x for x in AREA_DEFS if x['key'] == key)
        cnt = sum(1 for s in spots if s.get('grp') == a['group'])
        href = '/stay/?h=' + q(stay) + '&amp;area=' + key
        pilot_cards.append(
            f'        <a href="{href}"><span class="tagn">{esc(tag)}</span>{esc(stay)}'
            f'<small>{esc(a["name"])} · {cnt} place{"s" if cnt != 1 else ""} · {esc(a["station"].split(" (")[0])}</small></a>'
        )

    # ---- today's briefing: the freshest /wire/ item's `speak` (3-second sentence) ----
    # scripts/build_wire.py writes /wire/{lang}.json; items[0] is the latest fact of the day.
    # Embedded at build time so the tap speaks inside the same user gesture (iOS Safari).
    brief, brief_checked = {}, ''
    for wl, bkey in (('en', 'en'), ('cn', 'zh'), ('tw', 'tw'), ('ja', 'ja'), ('es', 'es')):
        try:
            wdoc = json.loads((ROOT / 'wire' / f'{wl}.json').read_text(encoding='utf-8'))
        except (OSError, ValueError):
            continue
        witems = wdoc.get('items') or []
        if not witems:
            continue
        sp = (witems[0].get('speak') or '').strip()
        if sp:
            brief[bkey] = sp
        if not brief_checked:
            brief_checked = (wdoc.get('_wire') or {}).get('checked') or ''
    bm = re.match(r'^(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2})', brief_checked)
    brief_stamp = ('Today\'s briefing from /wire/ · checked ' + bm.group(1) + ' ' + bm.group(2) + ' KST') if bm else ''

    ld = {
        '@context': 'https://schema.org',
        '@type': 'WebApplication',
        'name': 'Stay one-page generator — Korea Travel Bible',
        'url': CANON,
        'description': DESC,
        'applicationCategory': 'TravelApplication',
        'operatingSystem': 'Any (web browser)',
        'inLanguage': ['en'],
        'isAccessibleForFree': True,
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'KRW'},
        'dateModified': (re.sub(r'(T\d{2}:\d{2})(?!:)', r'\1:00', checked_at)
                         if checked_at else data_date),
        'isBasedOn': ['https://koreatravelbible.com/open-today/', 'https://koreatravelbible.com/en/alerts/'],
        'publisher': {'@type': 'Organization', 'name': 'Korea Travel Bible'},
        'featureList': [
            'One-page stay guide from a stay name and an area (?h=&area= in the link only)',
            'Today\'s open places nearby from the daily check — 109 places checked every morning, with the checked time shown',
            'Live alerts from today-alerts.json with the checked time',
            'Google Maps and Naver Map searches for a convenience store and pharmacy',
            'One-tap check-in message in English, Simplified Chinese and Japanese',
            'Today\'s briefing — a 3-second spoken sentence (EN · ZH · TW · JA · ES) with the browser\'s own voice; no API, no account',
            'A4 welcome card to print: Wi-Fi blanks, QR space and the live link (no cost, no account)',
        ],
    }
    ld_json = json.dumps(ld, ensure_ascii=False, separators=(',', ':'))

    html = (HTML_TEMPLATE
            .replace('@@TITLE@@', esc(TITLE))
            .replace('@@DESC@@', esc(DESC))
            .replace('@@OGDESC@@', esc(OG_DESC))
            .replace('@@SEORI@@', seori_html)
            .replace('@@SEORI_CSS@@', seori_stamp.CSS.strip())
            .replace('@@LDJSON@@', ld_json)
            .replace('@@AREAS_JSON@@', json.dumps(areas_js, ensure_ascii=True, separators=(',', ':')))
            .replace('@@BRIEF_JSON@@', json.dumps(brief, ensure_ascii=True, separators=(',', ':')))
            .replace('@@BRIEF_STAMP@@', json.dumps(brief_stamp, ensure_ascii=True))
            .replace('@@AREA_OPTIONS@@', '\n'.join(opts))
            .replace('@@AREA_CARDS@@', '\n'.join(cards))
            .replace('@@PILOT_CARDS@@', '\n'.join(pilot_cards)))

    # ---- guards (same rules as the other builders) ----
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
                      (r'109\s+(?:spots|places)\s+daily', 'stale 109 daily copy')):
        if re.search(pat, html):
            errs.append(f'forbidden token: {name}')
    if html.count('<link rel="canonical"') != 1:
        errs.append('canonical count != 1')
    if 'href="https://koreatravelbible.com/stay/"' not in html:
        errs.append('canonical url missing')
    if '@@' in html:
        errs.append('unfilled @@ token in output')
    if errs:
        for e in errs:
            print('FAIL', e)
        return 1

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding='utf-8')
    print(f'wrote {OUT.relative_to(ROOT)} · {len(html):,} bytes · title {len(TITLE)} · desc {len(DESC)}')
    print(f'stamp: {sr_state} · {data_date} {stamp_time} KST · {sr_sub}')
    print(f'areas: ' + ' · '.join(f"{a['key']}={areas_js[a['key']]['count']}" for a in AREA_DEFS))
    print(f'active alerts: {len(active)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
