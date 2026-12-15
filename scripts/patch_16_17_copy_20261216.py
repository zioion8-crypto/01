#!/usr/bin/env python3
"""P3-MAPPACK-COPY (2026-12-16, 해피 QA 3회차): the two spot titles lose their
misleading parenthesis, and the day-1 course stops saying the love-lock terrace
is outside the 2027 works.

#16  N Seoul Tower — the title carried "(Namsan Cable Car & Love Locks until
     2027)" / "사랑의 자물쇠(2027년까지)" / "愛情鎖（至2027年）" / "愛の鍵は2027年まで".
     What the operator actually announced is a renovation closure of the
     observatory from 2027-01-01 to 2027-03-31, and that the love-lock fence is
     removed in the same works (notice, asOf 2026-12-13). The parenthesis turned
     that schedule into a dangling "until 2027" on a place name, which reads as
     "the locks are there until 2027" — or worse, as a closing date for the
     tower. The name goes back to the place; the dated fact stays in `notice`
     and `closed`, where the schedule is stated in full.
#17  The Hyundai Seoul — the Korean title still carried "(퀸즈백화점)", a leftover
     of the English note "the 'Queen of Tears' department-store scene": a drama
     title was read as a department-store name. The store is The Hyundai Seoul;
     there is no Queens department store in the title. The word goes.

The same edit also fixes one sentence in the day-1 course, which told readers the
cable car *and the love-lock terrace* were not part of the 2027 closure — the
notice says the fence is removed in that same work, so the sentence contradicted
the place's own card.

Every form is replaced exactly: raw JSON/JS strings and their HTML-escaped copies
(& -> &amp;) inside the pre-rendered pages.

Usage (repository root):
    python3 scripts/patch_16_17_copy_20261216.py --dry-run
    python3 scripts/patch_16_17_copy_20261216.py
"""
import argparse
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RENAMES = [
    # #16 — English, raw and HTML-escaped
    ("N Seoul Tower (Namsan Cable Car &amp; Love Locks until 2027)",
     "N Seoul Tower &amp; Namsan Cable Car"),
    ("N Seoul Tower (Namsan Cable Car & Love Locks until 2027)",
     "N Seoul Tower & Namsan Cable Car"),
    # #16 — Korean (the title is used as the "show this to a taxi driver" line)
    ("N서울타워 &amp; 남산 케이블카 사랑의 자물쇠(2027년까지)",
     "N서울타워 &amp; 남산 케이블카"),
    ("N서울타워 & 남산 케이블카 사랑의 자물쇠(2027년까지)",
     "N서울타워 & 남산 케이블카"),
    # #16 — Simplified / Traditional Chinese
    ("N首尔塔 &amp; 南山缆车 爱情锁（至2027年）", "N首尔塔 &amp; 南山缆车"),
    ("N首尔塔 & 南山缆车 爱情锁（至2027年）", "N首尔塔 & 南山缆车"),
    ("N首爾塔 &amp; 南山纜車 愛情鎖（至2027年）", "N首爾塔 &amp; 南山纜車"),
    ("N首爾塔 & 南山纜車 愛情鎖（至2027年）", "N首爾塔 & 南山纜車"),
    # #16 — Japanese
    ("Nソウルタワー＆南山ケーブルカー（愛の鍵は2027年まで）",
     "Nソウルタワー＆南山ケーブルカー"),
    # #17 — Korean title
    ("더현대 서울 사운즈 포레스트 (퀸즈백화점)", "더현대 서울 사운즈 포레스트"),
]

# day-1 course: "the cable car and the lock terrace are not part of it" -> the
# notice's own wording (cable car = another operator; the fence is removed).
PROSE = [
    ("the tower's own notice, and the cable car and the lock terrace are not part of it.",
     "the tower's own notice; the cable car is a separate operator and outside it, "
     "and the love-lock fence is removed in the same works."),
    ("（タワー運営者の発表。ケーブルカーと愛の鍵テラスは対象外）",
     "（タワー運営者の発表。ケーブルカーは別運営で対象外、愛の鍵フェンスは同じ工事で撤去されます）"),
    ("（塔方公告；纜車與愛情鎖露台不在範圍內）",
     "（塔方公告；纜車另由他人營運、不在範圍內，愛情鎖圍欄會在同一工程中拆除）"),
    ("（塔方公告；缆车与爱情锁露台不受影响）",
     "（塔方公告；缆车另由他人运营、不在范围内，爱情锁围栏会在同一工程中拆除）"),
    ("(aviso de la propia torre; el teleférico y la terraza de los candados no entran en él).",
     "(aviso de la propia torre; el teleférico es otro operador y no entra en él, "
     "y la valla de los candados se retira en la misma obra)."),
]

SKIP_DIRS = {".git", "node_modules"}
BINARY_EXT = {".webp", ".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip", ".ico",
              ".woff", ".woff2", ".ttf", ".mp4", ".mp3", ".xlsx"}


def tracked_files():
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True,
                         text=True, check=True).stdout.splitlines()
    for rel in out:
        if any(part in SKIP_DIRS for part in rel.split("/")):
            continue
        if os.path.splitext(rel)[1].lower() in BINARY_EXT:
            continue
        yield rel


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--include-untracked", action="store_true",
                    help="also walk files not yet committed (the new day-route page)")
    args = ap.parse_args()

    total = {}
    changed = []
    rows = [(a, b, "rename") for a, b in RENAMES] + [(a, b, "prose") for a, b in PROSE]
    for rel in tracked_files():
        path = os.path.join(ROOT, rel)
        try:
            with open(path, encoding="utf-8") as fh:
                src = fh.read()
        except (UnicodeDecodeError, IsADirectoryError, FileNotFoundError):
            continue
        out = src
        hits = 0
        for old, new, kind in rows:
            n = out.count(old)
            if n:
                out = out.replace(old, new)
                hits += n
                total[kind] = total.get(kind, 0) + n
        if out != src:
            changed.append((rel, hits))
            if not args.dry_run:
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(out)

    for rel, n in changed:
        print(f"{n:4d}  {rel}")
    print(f"\n{len(changed)} files · {total} replacements"
          + (" (dry run: nothing written)" if args.dry_run else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
