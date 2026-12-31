#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Seori check stamp (서리 확인 도장) — Seori & World stage 1 pilot, 2026-12-31.

A tiny inline-SVG 'verdict stamp' for /alerts/, /open-today/ and /changelog/
(5 languages + the cn. script-free mirror):

  * one hidden <svg> sprite with four <symbol> stamps (no request, no image file),
  * ~1 KB of CSS, colour via currentColor + prefers-color-scheme,
  * the state is decided at BUILD time (no runtime JS, so cn. stays script-free),
  * a stale guard: when the data's own date is not today's KST date the state is
    forced to 'unknown' (neutral grey — never a green 'checked today' on old data),
  * a small AI disclosure line on every badge (Stylized AI-assisted mascot badge).

States:
  checked    warm mint   today's check is in (open-today / quiet alerts day)
  alert      soft amber  live advisories / notices (alerts page on an alert day)
  corrected  soft blue   the verified change log ledger
  unknown    grey        data is not today's; nothing is stamped 'checked today'

Usage (from a builder):
    import seori_stamp
    state = seori_stamp.resolve('checked', data_date, today_kst)   # -> 'checked' | 'unknown'
    css   = seori_stamp.CSS       # append to the page's <style>
    svg   = seori_stamp.SPRITE    # once, right after <body>
    html  = seori_stamp.render(lang, state, date, time='09:40', sub='105/109 ...')
"""
from datetime import date as _date, datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))
STATES = ('checked', 'alert', 'corrected', 'unknown')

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
        'ai': 'Stylized AI-assisted mascot badge',
        'aria_ai': 'Stylized AI-assisted mascot badge',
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
        'ai': 'AI 支援で制作したキャラクター風バッジ',
        'aria_ai': 'AI 支援で制作したキャラクター風バッジ',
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
        'ai': 'AI 輔助製作的吉祥物風格印章',
        'aria_ai': 'AI 輔助製作的吉祥物風格印章',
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
        'ai': 'AI 辅助制作的吉祥物风格印章',
        'aria_ai': 'AI 辅助制作的吉祥物风格印章',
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
        'ai': 'Insignia de mascota estilizada creada con ayuda de IA',
        'aria_ai': 'Insignia de mascota estilizada creada con ayuda de IA',
    },
}

# ── inline SVG sprite (4 stamps, 56×56) ──────────────────────────────────────
# Own drawing (no third-party IP): a round seal ring, a simple round baby-tiger
# face (ears + forehead stripes + dot eyes) and a small state disk at bottom right.
# shared pieces (defined once in <defs>, referenced by every state symbol)
_DEFS = (
    '<g id="ktb-sr-ring"><circle cx="28" cy="28" r="25" fill="none" stroke="currentColor" stroke-width="2.6"/>'
    '<circle cx="28" cy="28" r="21" fill="none" stroke="currentColor" stroke-width="1" stroke-dasharray="2 2.6" opacity=".45"/></g>'
    '<g id="ktb-sr-ring-dash"><circle cx="28" cy="28" r="25" fill="none" stroke="currentColor" stroke-width="2.6" stroke-dasharray="3.4 2.8"/></g>'
    '<g id="ktb-sr-face">'
    '<circle cx="19.8" cy="20.4" r="4.2" fill="currentColor" fill-opacity=".18" stroke="currentColor" stroke-width="1.5"/>'
    '<circle cx="36.2" cy="20.4" r="4.2" fill="currentColor" fill-opacity=".18" stroke="currentColor" stroke-width="1.5"/>'
    '<circle cx="28" cy="29" r="11.5" fill="currentColor" fill-opacity=".14" stroke="currentColor" stroke-width="1.6"/>'
    '<path d="M24.3 21.3l1.4 2.4M28 20.3v2.7M31.7 21.3l-1.4 2.4" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/>'
    '<circle cx="23.9" cy="28.7" r="1.7" fill="currentColor"/><circle cx="32.1" cy="28.7" r="1.7" fill="currentColor"/>'
    '<path d="M26.6 31.3h2.8l-1.4 1.6z" fill="currentColor"/></g>'
    '<g id="ktb-sr-disk"><circle cx="42.6" cy="42.6" r="8.4" fill="var(--ktb-sr-disk,#fff)" stroke="currentColor" stroke-width="1.9"/></g>'
    '<g id="ktb-sr-mouth-happy"><path d="M28 32.9c0 1.5-1.5 1.8-2.4 1.3M28 32.9c0 1.5 1.5 1.8 2.4 1.3" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"/></g>'
    '<g id="ktb-sr-mouth-o"><circle cx="28" cy="34.2" r="1.5" fill="none" stroke="currentColor" stroke-width="1.2"/></g>'
)


def _sym(name, body):
    return (f'<symbol id="ktb-sr-stamp-{name}" viewBox="0 0 56 56">{body}</symbol>')


_SPRITE_BODY = (
    '<defs>' + _DEFS + '</defs>'
    # checked: full ring + happy face + check disk
    + _sym('checked', '<use href="#ktb-sr-ring"/><use href="#ktb-sr-face"/>'
           '<use href="#ktb-sr-mouth-happy"/><use href="#ktb-sr-disk"/>'
           '<path d="M38.6 42.9l2.7 2.7 5-5.3" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>')
    # alert: full ring + open-mouth face + exclamation disk
    + _sym('alert', '<use href="#ktb-sr-ring"/><use href="#ktb-sr-face"/>'
           '<use href="#ktb-sr-mouth-o"/><use href="#ktb-sr-disk"/>'
           '<path d="M42.6 38.2v5.3" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round"/>'
           '<circle cx="42.6" cy="46.4" r="1.35" fill="currentColor"/>')
    # corrected: full ring + happy face + refresh arrow disk
    + _sym('corrected', '<use href="#ktb-sr-ring"/><use href="#ktb-sr-face"/>'
           '<use href="#ktb-sr-mouth-happy"/><use href="#ktb-sr-disk"/>'
           '<path d="M46.1 41.1a4.3 4.3 0 1 0 .6 3.4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'
           '<path d="M45.9 38.7l.3 2.6-2.6.3" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    # unknown: dashed ring + face + question-mark disk (never green)
    + _sym('unknown', '<use href="#ktb-sr-ring-dash"/><use href="#ktb-sr-face"/>'
           '<use href="#ktb-sr-disk"/>'
           '<path d="M40.2 40.6a2.4 2.4 0 1 1 3.6 2.1c-.8.5-1.2 1-1.2 1.9" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'
           '<circle cx="42.6" cy="46.5" r="1.3" fill="currentColor"/>')
)

SPRITE = ('<svg class="ktb-sr-defs" width="0" height="0" aria-hidden="true" '
          'focusable="false">' + _SPRITE_BODY + '</svg>')

CSS = """
.ktb-sr-defs{position:absolute;width:0;height:0;overflow:hidden}
.ktb-sr{--ktb-sr-disk:#fff;display:flex;align-items:center;gap:10px;margin:0 0 12px;padding:8px 12px 8px 9px;border:1px solid #e6dccb;border-radius:14px;background:#fffdf9;color:#2b2620;max-width:100%}
.ktb-sr-stamp{flex:0 0 56px;width:56px;height:56px}
.ktb-sr-txt{display:flex;flex-direction:column;min-width:0;gap:1px}
.ktb-sr-main{font-size:14.5px;font-weight:800;line-height:1.3}
.ktb-sr-sub{font-size:12px;line-height:1.35;color:#5c5348;overflow-wrap:anywhere}
.ktb-sr-ai{font-size:10.5px;line-height:1.3;color:#8a8175}
.ktb-sr--checked{border-color:#cfe7d9;background:#f4faf6;--ktb-sr-disk:#f4faf6}
.ktb-sr--checked .ktb-sr-stamp{color:#2a8a66}
.ktb-sr--alert{border-color:#f2d3ba;background:#fef6ee;--ktb-sr-disk:#fef6ee}
.ktb-sr--alert .ktb-sr-stamp{color:#b45a1f}
.ktb-sr--corrected{border-color:#cddced;background:#f3f8fd;--ktb-sr-disk:#f3f8fd}
.ktb-sr--corrected .ktb-sr-stamp{color:#356a9e}
.ktb-sr--unknown{border-color:#ddd8cf;background:#f6f4f0;--ktb-sr-disk:#f6f4f0}
.ktb-sr--unknown .ktb-sr-stamp{color:#7f786e}
@media (prefers-color-scheme:dark){
.ktb-sr{background:#1c1a17;border-color:#3a352e;color:#f1ece4}
.ktb-sr-sub{color:#bdb5a8}.ktb-sr-ai{color:#938b7f}
.ktb-sr--checked{background:#16231d;border-color:#264a3a;--ktb-sr-disk:#16231d}
.ktb-sr--checked .ktb-sr-stamp{color:#59c795}
.ktb-sr--alert{background:#241b14;border-color:#54371f;--ktb-sr-disk:#241b14}
.ktb-sr--alert .ktb-sr-stamp{color:#f0a05a}
.ktb-sr--corrected{background:#151e2a;border-color:#2a415a;--ktb-sr-disk:#151e2a}
.ktb-sr--corrected .ktb-sr-stamp{color:#82b3e3}
.ktb-sr--unknown{background:#1d1c1a;border-color:#3a3833;--ktb-sr-disk:#1d1c1a}
.ktb-sr--unknown .ktb-sr-stamp{color:#a9a196}
}
@media (prefers-reduced-motion:no-preference){
.ktb-sr-stamp{animation:ktb-sr-in .24s ease-out}
@keyframes ktb-sr-in{from{transform:scale(1.2);opacity:0}to{transform:scale(1);opacity:1}}
}
@media (max-width:359px){.ktb-sr-stamp{flex-basis:48px;width:48px;height:48px}}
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
    """Return the badge HTML for one page (the sprite must be on the page once)."""
    if lang not in COPY:
        lang = 'en'
    if state not in STATES:
        state = 'unknown'
    c = COPY[lang]
    main = c['main'][state]
    stamp = f"{date} {time} KST" if time else f"{date} KST"
    if state == 'unknown':
        when = f"{c['last_checked']} {stamp}{c['recheck']}"
    elif state == 'corrected':
        when = f"{c['updated_on']} {stamp}"
    else:
        when = f"{c['checked_on']} {stamp}"
    sub_txt = (f"{sub} · {when}" if sub else when)
    ai = c['ai']
    aria = f"{main} {sub_txt}. {c['aria_ai']}."
    return (
        f'<div class="ktb-sr ktb-sr--{state}" role="img" aria-label="{_esc(aria)}">'
        f'<svg class="ktb-sr-stamp" width="56" height="56" viewBox="0 0 56 56" '
        f'aria-hidden="true" focusable="false"><use href="#ktb-sr-stamp-{state}"></use></svg>'
        f'<span class="ktb-sr-txt"><strong class="ktb-sr-main">{_esc(main)}</strong>'
        f'<span class="ktb-sr-sub">{_esc(sub_txt)}</span>'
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
                + CSS + '</style><body>' + SPRITE + rows + '</body>')
    print('wrote', out)
