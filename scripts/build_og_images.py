# -*- coding: utf-8 -*-
"""OG share cards (1200x630) for the five language landings.

Why: the language homes had no og:image at all, so Threads/X/Facebook picked a
random in-page image as the preview — on /tw/ that was one of the affiliate
QR codes. Each card carries the brand, the mascot (Seori) and the three things
the landing answers, so a shared link renders as a branded card.

Output: assets/og/ktb-og-<lang>-1200x630.png
        (assets/ is a path the cn. Cloudflare Worker also serves, so the
        zh-Hans card resolves on both hosts)

Run:  python3 scripts/build_og_images.py
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "og"
MASCOT = ROOT / "assets" / "seori-logo.png"

W, H = 1200, 630
CREAM = (252, 250, 247)
CARD = (255, 255, 255)
INK = (43, 38, 32)
INK2 = (92, 83, 72)
LINE = (236, 227, 215)
BRAND = (63, 107, 85)      # green
BRAND_BG = (238, 244, 236)
ACCENT = (169, 81, 44)     # terracotta
ACCENT2 = (138, 60, 7)

FONT_DIRS = [
    Path("/workspace/.fonts"),
    Path("/workspace/downloads"),
    Path("/workspace/fonts"),
    Path("/usr/share/fonts/pickle-hwp"),
    Path("/usr/share/fonts/truetype/liberation"),
]


def find(*names: str) -> str | None:
    for name in names:
        p = Path(name)
        if p.is_file():
            return str(p)
        for d in FONT_DIRS:
            q = d / name
            if q.is_file():
                return str(q)
    return None


SANS_B = find("LiberationSans-Bold.ttf", "DejaVuSans-Bold.ttf")
CJK = {
    # language -> (path, variation name)
    "tc": (find("NotoSansTC-VF.ttf", "NotoSansSC-Bold.otf",
                "NotoSansCJKkr-Regular.otf"), "Bold"),
    "sc": (find("NotoSansSC-Bold.otf", "NotoSansTC-VF.ttf",
                "NotoSansCJKkr-Regular.otf"), "Bold"),
    "jp": (find("NotoSansJP-var.ttf", "NotoSansCJKkr-Regular.otf"), "Bold"),
}

STRINGS = {
    "en": dict(
        overline="KOREA TRAVEL BIBLE",
        head=["Seoul, in one page."],
        sub="Airport rail · T-money · Tax refund · 2026 fares",
        chip="22 free places · 109 verified spots",
        url="koreatravelbible.com",
        cjk=None,
    ),
    "ja": dict(
        overline="KOREA TRAVEL BIBLE · ソウル攻略",
        head=["ソウルを1ページで。"],
        sub="空港鉄道・T-money・免税・2026年運賃",
        chip="無料22か所・109か所を検証",
        url="koreatravelbible.com",
        cjk="jp",
    ),
    "tw": dict(
        overline="KOREA TRAVEL BIBLE · 首爾攻略",
        head=["首爾自由行，", "一頁搞定。"],
        sub="機場交通・T-money・退稅 — 2026 票價複核",
        chip="22 個免費景點・109 個已驗證",
        url="koreatravelbible.com",
        cjk="tc",
    ),
    "cn": dict(
        overline="KOREA TRAVEL BIBLE · 首尔攻略",
        head=["首尔自由行，", "一页搞定。"],
        sub="仁川机场・T-money・退税 — 2026 票价复核",
        chip="22 个免费景点・109 个已验证",
        url="cn.koreatravelbible.com",
        cjk="sc",
    ),
    "es": dict(
        overline="KOREA TRAVEL BIBLE",
        head=["Seúl,", "en una página."],
        sub="Aeropuerto · T-money · Devolución de IVA",
        chip="22 gratis · 109 lugares verificados",
        url="koreatravelbible.com",
        cjk=None,
    ),
}


def font(path: str, size: int, variation: str | None = None) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(path, size)
    if variation:
        try:
            f.set_variation_by_name(variation)
        except Exception:
            pass
    return f


def pick(lang: str, size: int) -> ImageFont.FreeTypeFont:
    key = STRINGS[lang]["cjk"]
    if key:
        path, var = CJK[key]
        return font(path, size, var)
    return font(SANS_B, size)


def fit(lang: str, lines, size, max_w, floor=40):
    """Shrink the headline until every line fits max_w."""
    while size > floor:
        f = pick(lang, size)
        if all(ImageDraw.Draw(Image.new("RGB", (10, 10))).textlength(t, font=f) <= max_w
               for t in lines):
            return f, size
        size -= 2
    return pick(lang, floor), floor


def wrap(draw: ImageDraw.ImageDraw, text: str, f, max_w: int):
    """Greedy wrap; CJK lines have no spaces, so fall back to per-character."""
    words = text.split(" ")
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=f) <= max_w:
            cur = trial
            continue
        if cur:
            lines.append(cur)
        cur = w_
    if cur:
        lines.append(cur)
    out = []
    for line in lines:
        if draw.textlength(line, font=f) <= max_w:
            out.append(line)
            continue
        part = ""
        for ch in line:
            if draw.textlength(part + ch, font=f) <= max_w:
                part += ch
            else:
                out.append(part)
                part = ch
        if part:
            out.append(part)
    return out


def spaced(draw: ImageDraw.ImageDraw, xy, text: str, f, fill, tracking=1.6):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=f, fill=fill)
        x += draw.textlength(ch, font=f) + tracking
    return x


def spaced_len(draw, text: str, f, tracking=1.6):
    return sum(draw.textlength(c, font=f) for c in text) + tracking * max(0, len(text) - 1)


def rounded(draw, box, r, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def build(lang: str) -> Path:
    s = STRINGS[lang]
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img, "RGBA")

    # top accent rule
    d.rectangle([0, 0, W, 8], fill=ACCENT)

    # soft paper card
    rounded(d, [40, 40, W - 40, H - 40], 30, fill=CARD, outline=LINE, width=2)

    # mascot: circular avatar, ring, right side
    dia = 300
    cx, cy = 946, 296
    box = [cx - dia // 2, cy - dia // 2, cx + dia // 2, cy + dia // 2]
    d.ellipse([box[0] - 14, box[1] - 14, box[2] + 14, box[3] + 14], fill=BRAND_BG)
    mascot = Image.open(MASCOT).convert("RGB")
    side = int(dia * 0.88)
    mascot = mascot.resize((side, side), Image.LANCZOS)
    mask = Image.new("L", (side * 4, side * 4), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, side * 4 - 1, side * 4 - 1], fill=255)
    mask = mask.resize((side, side), Image.LANCZOS)
    img.paste(mascot, (cx - side // 2, cy - side // 2 + 6), mask)
    d.ellipse(box, outline=LINE, width=3)

    left, right = 92, cx - dia // 2 - 64
    max_w = right - left

    # overline
    f_over = pick(lang, 25) if s["cjk"] else font(SANS_B, 24)
    spaced(d, (left, 118), s["overline"], f_over, ACCENT)

    # --- vertical flow: shrink the headline until sub + chip + url all fit
    head_top, chip_max_bottom = 172, 520
    for hsize in range(74, 42, -2):
        f_head = pick(lang, hsize)
        if not all(d.textlength(t, font=f_head) <= max_w for t in s["head"]):
            continue
        f_sub = pick(lang, 31) if s["cjk"] else font(SANS_B, 30)
        lines = wrap(d, s["sub"], f_sub, max_w)
        if len(lines) > 2:
            f_sub = pick(lang, 27) if s["cjk"] else font(SANS_B, 26)
            lines = wrap(d, s["sub"], f_sub, max_w)
        block = len(s["head"]) * hsize * 1.26 + 54 + 44 * len(lines) + 16 + 58
        if head_top + block <= chip_max_bottom:
            break

    y = head_top
    for line in s["head"]:
        d.text((left, y), line, font=f_head, fill=INK)
        y += int(hsize * 1.26)

    # green rule
    d.rectangle([left, y + 14, left + 76, y + 20], fill=BRAND)
    y += 54
    for i, line in enumerate(lines[:2]):
        d.text((left, y + i * 44), line, font=f_sub, fill=INK2)

    # chip, below whatever the sub wrapped to
    chip_y = y + 44 * len(lines[:2]) + 16
    f_chip = pick(lang, 28) if s["cjk"] else font(SANS_B, 25)
    tw_ = d.textlength(s["chip"], font=f_chip)
    rounded(d, [left, chip_y, left + tw_ + 52, chip_y + 58], 29, fill=BRAND_BG)
    d.text((left + 26, chip_y + 14), s["chip"], font=f_chip, fill=BRAND)

    # url
    f_url = font(SANS_B, 27)
    d.text((left, H - 92), s["url"], font=f_url, fill=ACCENT2)
    d.line([(left, H - 56), (left + d.textlength(s["url"], font=f_url), H - 56)],
           fill=(230, 217, 198), width=2)

    # small stamp bottom-right inside the card
    f_stamp = font(SANS_B, 20)
    stamp = "Seoul · Busan · Jeju"
    d.text((cx - d.textlength(stamp, font=f_stamp) / 2, H - 92), stamp,
           font=f_stamp, fill=(200, 189, 174))

    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"ktb-og-{lang}-1200x630.png"
    img.save(out, "PNG", optimize=True)
    return out


if __name__ == "__main__":
    langs = sys.argv[1:] or list(STRINGS)
    for lang in langs:
        p = build(lang)
        print(f"{lang}: {p.relative_to(ROOT)} {p.stat().st_size // 1024} KB")
