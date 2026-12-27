#!/usr/bin/env python3
"""Replace the last of the paid-PDF wording (Creem) with the 2026-12-14 model.

The site stopped selling anything on 2026-12-14: every guide, the 109 places, the
thirty-nine Korean phrases, the map file and every tool are free, and what pays for
them is the affiliate partner links. The footers, the per-page affiliate notices
and the legal pages still said "digital guides are sold through Creem", which the
09:50 blind QA on 2026-12-15 raised as P1-2.

This script does the mechanical part (one exact string per variant, per language)
and prints whatever still mentions Creem so a human reads it rather than guessing.
It is a one-off patch: re-running it changes nothing (each replacement is exact).

Usage:  python scripts/patch_creem_free_20261215.py [--root .] [--dry-run]
"""

from __future__ import annotations

import argparse
from pathlib import Path

EN = ("Everything is free: all 109 places, the 39 Korean phrases, the map file and every "
      "tool — no pass, no account, no payment. The site runs on the affiliate partner links above.")
ES = ("Todo es gratis: los 109 lugares, las 39 frases en coreano, el archivo de mapa y todas "
      "las herramientas — sin pase, sin cuenta y sin pago. El sitio funciona con los enlaces "
      "de afiliado de arriba.")
JA = ("すべて無料です。109か所、韓国語39フレーズ、地図ファイル、すべてのツール——パス不要・"
      "アカウント不要・支払い不要。運営は上のアフィリエイトリンクで成り立っています。")
TW = ("全部免費：109 處、39 句韓語、地圖檔與所有工具——免通行證、免帳號、免付款。"
      "本站靠上方的聯盟連結維持運作。")
CN = ("全部免费：109 处、39 句韩语、地图文件与所有工具——免通行证、免账号、免付款。"
      "本站依靠上方的联盟链接维持运营。")

# exact old text -> new text.  Every entry must be found at least once.
PAIRS = [
    # --- English footers -----------------------------------------------------------
    ("Digital guides are sold through Creem; the web app, all 109 places and the map file are free.", EN),
    ("Digital guides are sold through Creem; all 109 places, the 39 Korean phrases and the map file are free.", EN),
    ("The digital guides are sold through Creem; all 109 places, the 39 lines and the map file are free.", EN),
    ("All 109 places, the 39 Korean phrases and the map file are free.", EN),
    ("All 109 places, the 39 lines and the map file are free.", EN),
    # --- Japanese ------------------------------------------------------------------
    ("デジタル商品の販売は Creem が行います。", JA),
    ("デジタルガイドは Creem で販売しています。", JA),
    ("109か所、韓国語39フレーズ、地図ファイルは無料です。", JA),
    # --- Traditional Chinese -------------------------------------------------------
    ("數位商品與72 小時通行證由 Creem 販售。", TW),
    ("數位指南由 Creem 販售。", TW),
    ("數位指南由 Creem 販售；109 處、39 句與地圖檔都免費。", TW),
    ("109 處地點、39 句韓語與地圖檔皆為免費。", TW),
    # --- Simplified Chinese --------------------------------------------------------
    ("数字 PDF 指南由 Creem 销售。", CN),
    ("数字指南由 Creem 销售。", CN),
    ("109 处地点、39 句韩语与地图文件均免费。", CN),
    # --- Spanish -------------------------------------------------------------------
    ("Las guías digitales y el mapa se venden a través de Creem.", ES),
    ("Las guías digitales se venden a través de Creem.", ES),
    ("Los 109 lugares, las 39 frases en coreano y el archivo de mapa son gratis.", ES),
]

# Whole lines that only exist to describe the retired paid checkout: they go away.
DROP_LINES = [
    '<p class="ktb-jn-fine">Creem のデジタル商品・税込。使用後の返金はありません。二重決済やファイル不備は7日以内に補填または返金します。</p>',
    '<p class="ktb-jn-fine">Creem 數位商品・含稅。使用後不退；重複扣款或檔案損壞，7 天內補檔或退款。</p>',
    '<p class="ktb-jn-fine">Creem 数字商品·含税。使用后不退；重复扣款或文件损坏，7 天内补档或退款。</p>',
]

# Stale comments that name the retired checkout (never rendered, but a reader of the
# source should not find a price or a Creem address that no longer exists).
COMMENT_FIX = [
    ("所以是纯 <a target=\"_blank\" rel=\"noopener\"> 直连 Creem，与 assets/ktb-tool-pass-cta.js 同价同文案。 -->",
     "所以直接指向免费页面（2026-12-14 起全站免费，Creem 结账已下线）。 -->"),
    ("Three live tiers, straight to Creem in a new tab; copy in assets/ktb-tool-pass-cta.js. -->",
     "The three tiers that used to live here opened a Creem checkout; since 2026-12-14\n     the slot is a free card (assets/ktb-tool-pass-cta.js). -->"),
    ("sat below, and goes straight to Creem in a new tab, so the numbers on this",
     "sat below, and opened a Creem checkout in a new tab (retired 2026-12-14), so the numbers on this"),
    ("Creem in a new tab, so the route built above is never navigated away.",
     "a new tab while that checkout existed (retired 2026-12-14), so the route built above is never navigated away."),
]

SKIP_DIRS = {".git", "node_modules", "__pycache__", "2115_p1_free_open", "2116_p2_ds_stage2",
             "2116_p2_ds_stage1", "2116_p3_ds_stage3"}


def targets(root: Path):
    for p in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if p.suffix.lower() in (".html", ".js", ".json", ".txt", ".xml") and p.is_file():
            yield p


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    root = Path(args.root).resolve()

    seen = {old: 0 for old, _ in PAIRS}
    changed = []
    for p in targets(root):
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if "Creem" not in text and "creem.io" not in text:
            continue
        before = text
        for old, new in PAIRS:
            n = text.count(old)
            if n:
                seen[old] += n
                text = text.replace(old, new)
        for line in DROP_LINES:
            if line in text:
                text = text.replace(line + "\n", "").replace(line, "")
        for old, new in COMMENT_FIX:
            text = text.replace(old, new)
        if text != before:
            changed.append(p)
            if not args.dry_run:
                p.write_text(text, encoding="utf-8")

    for old, n in seen.items():
        print(f"{n:3d}  {old[:90]}")
    missing = [old for old, n in seen.items() if n == 0]
    print(f"\n{len(changed)} files {'would change' if args.dry_run else 'changed'}")
    for p in changed:
        print("  " + str(p.relative_to(root)))
    if missing:
        print("\nnot found anywhere (fine if that variant was already replaced):")
        for old in missing:
            print("  " + old[:100])

    print("\nstill mentioning Creem / creem.io:")
    for p in targets(root):
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for i, line in enumerate(text.splitlines(), 1):
            if "Creem" in line or "creem.io" in line:
                print(f"  {p.relative_to(root)}:{i}: {line.strip()[:150]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
