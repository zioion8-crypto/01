#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Seori & World language guide badges (서리앤월드 언어별 가이드 배지), 2026-12-31.

The 'checked today' verdict stamp stays Seori's alone (scripts/seori_stamp.py,
5 languages). These are the light *guide* badges — one per language area,
placed at the top of the language's /open-today/ page:

  * TW / CN : Bei the panda  — /assets/bei-badge.webp  (128×128, ~2.6 KB)
  * JA      : Toki the shiba — /assets/toki-badge.webp (128×128, ~2.4 KB)

Newie (golden retriever, EN area) is kept on file only: /assets/newie-badge.webp,
not shown live yet (뉴이 출연 보류).

Pure HTML + ~1 KB CSS, no JS (cn. stays script-free), round 48 px face,
one local-language line, tiny AI caption (AI 선언 원칙).
"""
from html import escape as _esc

IMG = {
    'tw': '/assets/bei-badge.webp',
    'cn': '/assets/bei-badge.webp',
    'ja': '/assets/toki-badge.webp',
}

COPY = {
    'tw': {
        'line': '貝伊帶你逛首爾 · 美食・購物・退稅',
        'ai': 'AI 輔助吉祥物',
        'alt': '貝伊吉祥物',
    },
    'cn': {
        'line': '贝伊带你逛首尔 · 美食・购物・退税',
        'ai': 'AI 辅助吉祥物',
        'alt': '贝伊吉祥物',
    },
    'ja': {
        'line': 'トキのソウル案内 · 交通・駅・待ち時間',
        'ai': 'AI支援のキャラクター',
        'alt': 'トキのキャラクター',
    },
}

SIZE = 48

CSS = """
.ktb-gd{display:flex;align-items:center;gap:9px;margin:0 0 12px;padding:5px 13px 5px 6px;border:1px solid #f0dcc8;border-radius:999px;background:#fffaf4;color:#2b2620;width:fit-content;max-width:100%;box-sizing:border-box}
.ktb-gd-img{display:block;flex:0 0 48px;width:48px;height:48px;border-radius:50%;object-fit:cover;border:2px solid #f3c99a;box-sizing:border-box;background:#fff}
.ktb-gd-txt{display:flex;flex-direction:column;min-width:0;gap:0}
.ktb-gd-line{font-size:13.5px;font-weight:800;line-height:1.3}
.ktb-gd-ai{font-size:10px;line-height:1.3;color:#8a8175}
@media (prefers-color-scheme:dark){
.ktb-gd{background:#241c14;border-color:#54391f;color:#f1ece4}
.ktb-gd-img{border-color:#c98a4e}
.ktb-gd-ai{color:#938b7f}
}
@media (max-width:359px){
.ktb-gd-img{flex-basis:44px;width:44px;height:44px}
.ktb-gd-line{font-size:12.5px}
}
"""


def has(lang):
    return lang in COPY


def render(lang):
    """Return the guide badge HTML for one language, or '' if the language has none."""
    if not has(lang):
        return ''
    c = COPY[lang]
    aria = f"{c['line']}. {c['ai']}."
    return (
        f'<div class="ktb-gd" role="img" aria-label="{_esc(aria)}">'
        f'<img class="ktb-gd-img" src="{IMG[lang]}" width="{SIZE}" height="{SIZE}" '
        f'alt="{_esc(c["alt"])}" decoding="async">'
        f'<span class="ktb-gd-txt"><strong class="ktb-gd-line">{_esc(c["line"])}</strong>'
        f'<span class="ktb-gd-ai">{_esc(c["ai"])}</span></span></div>'
    )
