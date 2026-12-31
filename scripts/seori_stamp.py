#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Seori check stamp (서리 확인 도장) — Seori & World stage 1 pilot, 2026-12-31.

A tiny 'verdict stamp' for /alerts/, /open-today/ and /changelog/
(5 languages + the cn. script-free mirror):

  * the real Seori face — /assets/seori-badge.webp (128×128, ~5 KB, one request),
    drawn at a fixed 56×56 inside a round state-coloured ring (border 2.5px,
    border-radius 50%, object-fit cover → no layout shift, CLS 0),
  * a small state disk on the bottom-right of the badge:
      mint ✓  checked    today's check is in (open-today / quiet alerts day)
      amber ! alert      live advisories / notices (alerts page on an alert day)
      blue ↻  corrected  the verified change log ledger
      grey ?  unknown    data is not today's; the face goes grey-scale + dashed
                         ring — never a green 'checked today' on old data,
  * ~1.5 KB of CSS — no inline SVG, no JS (cn. stays script-free), colour via
    prefers-color-scheme,
  * the state is decided at BUILD time,
  * the date/time/KST chunk never breaks across lines (white-space: nowrap),
  * a small grey AI caption on every badge (AI 선언 원칙 유지).

Usage (from a builder):
    import seori_stamp
    state = seori_stamp.resolve('checked', data_date, today_kst)   # -> 'checked' | 'unknown'
    css   = seori_stamp.CSS       # append to the page's <style>
    html  = seori_stamp.render(lang, state, date, time='09:40', sub='105/109 ...')
"""
from datetime import date as _date, datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))
STATES = ('checked', 'alert', 'corrected', 'unknown')

# badge path — absolute so it resolves the same from /en/alerts/, /changelog/,
# /open-today/ and the cn. mirror (which proxies /assets/ to the origin)
IMG_SRC = '/assets/seori-badge.webp'
IMG_W = 56
IMG_H = 56

COPY = {
    'en': {
        'main': {
            'checked': 'Seori checked. Today.',
            'alert': 'Seori checked — alerts active today.',
            'corrected': 'Seori updated the log.',
            'unknown': 'Not confirmed for today.',
        },
        'checked_on': 'Checked', 'updated_on': 'Updated', 'last_checked': 'Last checked',
        'recheck': ' — re-check before you go',
        'ai': 'AI-assisted mascot',
        'aria_ai': 'Stylized AI-assisted mascot badge',
        'alt': 'Seori mascot',
    },
    'ja': {
        'main': {
            'checked': 'ソリが本日確認',
            'alert': 'ソリが本日確認 — 発令中の注意報あり',
            'corrected': 'ソリが記録を更新しました',
            'unknown': '本日は未確認です',
        },
        'checked_on': '確認', 'updated_on': '更新', 'last_checked': '最終確認',
        'recheck': ' — 出発前に再確認を',
        'ai': 'AI支援のキャラクター',
        'aria_ai': 'AI 支援で制作したキャラクター風バッジ',
        'alt': 'ソリのキャラクター',
    },
    'tw': {
        'main': {
            'checked': '瑞里今日已確認',
            'alert': '瑞里今日已確認 — 目前有生效中的特報',
            'corrected': '瑞里已更新紀錄',
            'unknown': '今天尚未確認',
        },
        'checked_on': '核對', 'updated_on': '更新', 'last_checked': '最後核對',
        'recheck': ' — 出發前請再確認',
        'ai': 'AI 輔助吉祥物',
        'aria_ai': 'AI 輔助製作的吉祥物風格印章',
        'alt': '瑞里吉祥物',
    },
    'cn': {
        'main': {
            'checked': '瑞里今日已确认',
            'alert': '瑞里今日已确认 — 目前有生效中的特报',
            'corrected': '瑞里已更新记录',
            'unknown': '今天尚未确认',
        },
        'checked_on': '核对', 'updated_on': '更新', 'last_checked': '最后核对',
        'recheck': ' — 出发前请再确认',
        'ai': 'AI 辅助吉祥物',
        'aria_ai': 'AI 辅助制作的吉祥物风格印章',
        'alt': '瑞里吉祥物',
    },
    'es': {
        'main': {
            'checked': 'Seori lo verificó hoy',
            'alert': 'Seori lo verificó hoy — hay avisos activos',
            'corrected': 'Seori actualizó el registro',
            'unknown': 'Sin confirmar para hoy',
        },
        'checked_on': 'Comprobado', 'updated_on': 'Actualizado',
        'last_checked': 'Última comprobación',
        'recheck': ' — vuelve a comprobar antes de salir',
        'ai': 'Mascota con ayuda de IA',
        'aria_ai': 'Insignia de mascota estilizada creada con ayuda de IA',
        'alt': 'Mascota Seori',
    },
}

# the tiny state disk on the badge (bottom-right)
DISK = {'checked': '✓', 'alert': '!', 'corrected': '↻', 'unknown': '?'}

# no inline SVG sprite any more — the badge is a real WebP photograph. The
# builders still append seori_stamp.SPRITE, so keep the name as an empty string.
SPRITE = ''

CSS = """
.ktb-sr{--ktb-sr-c:#2a8a66;display:flex;align-items:center;gap:11px;margin:0 0 12px;padding:9px 13px 9px 10px;border:1px solid #cfe7d9;border-radius:14px;background:#f4faf6;color:#2b2620;max-width:100%}
.ktb-sr-ph{position:relative;display:block;flex:0 0 56px;width:56px;height:56px}
.ktb-sr-img{display:block;width:56px;height:56px;border-radius:50%;object-fit:cover;border:2.5px solid var(--ktb-sr-c);box-sizing:border-box;background:#fff}
.ktb-sr-dot{position:absolute;right:-2px;bottom:-2px;display:flex;align-items:center;justify-content:center;width:21px;height:21px;border-radius:50%;background:var(--ktb-sr-c);border:2px solid #fff;box-sizing:border-box;color:#fff;font-size:12px;font-weight:900;line-height:1;padding-bottom:1px}
.ktb-sr-txt{display:flex;flex-direction:column;min-width:0;gap:1px}
.ktb-sr-main{font-size:14.5px;font-weight:800;line-height:1.3}
.ktb-sr-sub{font-size:12px;line-height:1.4;color:#5c5348;overflow-wrap:anywhere}
.ktb-sr-when{white-space:nowrap}
.ktb-sr-ai{font-size:10px;line-height:1.3;color:#8a8175}
.ktb-sr--checked{--ktb-sr-c:#2a8a66;border-color:#cfe7d9;background:#f4faf6}
.ktb-sr--alert{--ktb-sr-c:#c2701f;border-color:#f2d3ba;background:#fef6ee}
.ktb-sr--corrected{--ktb-sr-c:#356a9e;border-color:#cddced;background:#f3f8fd}
.ktb-sr--unknown{--ktb-sr-c:#8d867b;border-color:#c9c3b8;border-style:dashed;background:#f6f4f0}
.ktb-sr--unknown .ktb-sr-img{filter:grayscale(.85) opacity(.75);border-color:#a9a196;border-style:dashed}
@media (prefers-color-scheme:dark){
.ktb-sr{background:#16231d;border-color:#264a3a;color:#f1ece4}
.ktb-sr-sub{color:#bdb5a8}.ktb-sr-ai{color:#938b7f}
.ktb-sr--checked{background:#16231d;border-color:#264a3a;--ktb-sr-c:#59c795}
.ktb-sr--alert{background:#241b14;border-color:#54371f;--ktb-sr-c:#f0a05a}
.ktb-sr--corrected{background:#151e2a;border-color:#2a415a;--ktb-sr-c:#82b3e3}
.ktb-sr--unknown{background:#1d1c1a;border-color:#3a3833;--ktb-sr-c:#a9a196}
.ktb-sr--unknown .ktb-sr-img{border-color:#6f6a62}
}
@media (prefers-reduced-motion:no-preference){
.ktb-sr-ph{animation:ktb-sr-in .24s ease-out}
@keyframes ktb-sr-in{from{transform:scale(1.18);opacity:0}to{transform:scale(1);opacity:1}}
}
@media (max-width:359px){
.ktb-sr-ph{flex-basis:48px;width:48px;height:48px}
.ktb-sr-img{width:48px;height:48px}
}
"""


def kst_today(now=None):
    """Today's date in KST (ISO string)."""
    if now is None:
        now = datetime.now(KST)
    elif now.tzinfo is None:
        now = now.replace(tzinfo=KST)
    return now.astimezone(KST).date().isoformat()


def resolve(kind, data_date, today_kst=None):
    """Return `kind` only when the data's own date is today's KST date.

    A stale date can never carry a 'checked today' stamp: it falls back to 'unknown'
    (neutral grey). `kind` must be one of checked/alert/corrected.
    """
    if kind not in ('checked', 'alert', 'corrected'):
        kind = 'unknown'
    today_kst = today_kst or kst_today()
    if str(data_date or '') != str(today_kst):
        return 'unknown'
    return kind


def _esc(s):
    return (str(s or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def render(lang, state, date, time=None, sub=None):
    """Return the badge HTML for one page."""
    if lang not in COPY:
        lang = 'en'
    if state not in STATES:
        state = 'unknown'
    c = COPY[lang]
    main = c['main'][state]
    stamp = f"{date} {time} KST" if time else f"{date} KST"
    if state == 'unknown':
        prefix = c['last_checked']
        suffix = c['recheck']
    elif state == 'corrected':
        prefix, suffix = c['updated_on'], ''
    else:
        prefix, suffix = c['checked_on'], ''
    when = f"{prefix} {stamp}{suffix}"
    plain_sub = f"{sub} · {when}" if sub else when
    ai = c['ai']
    aria = f"{main} {plain_sub}. {c['aria_ai']}."
    # only the date + time + KST chunk is nowrap — 'KST' never drops alone, yet the
    # long 'unknown' suffix ('— re-check before you go') can still wrap on 390px
    dot = '· ' if sub else ''
    if state == 'unknown':
        when_html = (f'{dot}{_esc(prefix)} <span class="ktb-sr-when">{_esc(stamp)}</span>'
                     + (_esc(suffix) if suffix else ''))
    else:
        # the middle dot rides with the date so a wrapped line starts '· Checked …'
        when_html = f'<span class="ktb-sr-when">{dot}{_esc(prefix)} {_esc(stamp)}</span>'
    if sub:
        sub_html = (f'<span class="ktb-sr-sub"><span>{_esc(sub)}</span> '
                    f'{when_html}</span>')
    else:
        sub_html = f'<span class="ktb-sr-sub">{when_html}</span>'
    alt = c.get('alt') or 'Seori'
    sym = DISK.get(state, '?')
    return (
        f'<div class="ktb-sr ktb-sr--{state}" role="img" aria-label="{_esc(aria)}">'
        f'<span class="ktb-sr-ph"><img class="ktb-sr-img" src="{IMG_SRC}" '
        f'width="{IMG_W}" height="{IMG_H}" alt="{_esc(alt)}" decoding="async">'
        f'<span class="ktb-sr-dot" aria-hidden="true">{_esc(sym)}</span></span>'
        f'<span class="ktb-sr-txt"><strong class="ktb-sr-main">{_esc(main)}</strong>'
        + sub_html +
        f'<span class="ktb-sr-ai">{_esc(ai)}</span></span></div>'
    )


if __name__ == '__main__':
    # tiny preview writer for a local visual check
    import os
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       'seori_stamp_preview.html')
    rows = ''.join(render('en', st, '2026-12-31', '09:40', '105/109 confirmed today')
                   for st in STATES)
    with open(out, 'w', encoding='utf-8') as f:
        f.write('<!doctype html><meta charset="utf-8"><meta name="viewport" '
                'content="width=device-width,initial-scale=1"><style>body{margin:12px;'
                'font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}'
                + CSS + '</style><body>' + rows + '</body>')
    print('wrote', out)
