#!/usr/bin/env python3
"""Alert card generator (816 / 812 A-2).

JSON 1 item -> 1080x1350 + 1200x630 PNG in 5 languages.
Stdlib only (own PNG encoder + 5x7 bitmap font; non-ASCII is transliterated
to '?' in the bitmap layer, full text lives in alerts/feed.xml + /alerts/).
Fails hard when source URL or checkedAt is missing. Sample mode only:
real posting stays behind the 지피/회장님 gate.
"""
import json, struct, sys, zlib
from pathlib import Path

AI_NOTE = {
    "en": "AI-assisted summary checked against the official notice · Korea Travel Bible",
    "ja": "AI補助で整理し公式発表と照合 · Korea Travel Bible",
    "tw": "內容由 AI 輔助整理並對照官方公告 · Korea Travel Bible",
    "cn": "AI辅助整理并核对官方公告 · 首尔攻略 / Korea Travel Bible",
    "es": "Resumen asistido por IA contrastado con el aviso oficial · Korea Travel Bible",
}
# 5x7 font, ASCII 32-126 rows as bit strings (compact subset via hex rows)
FONT = {}
def _glyph(rows): return rows
# Minimal readable glyphs for A-Z 0-9 and punctuation; others fall back to box.
_RAW = {
"A":"01110 10001 10001 11111 10001 10001 10001","B":"11110 10001 10001 11110 10001 10001 11110",
"C":"01110 10001 10000 10000 10000 10001 01110","D":"11100 10010 10001 10001 10001 10010 11100",
"E":"11111 10000 10000 11110 10000 10000 11111","F":"11111 10000 10000 11110 10000 10000 10000",
"G":"01110 10001 10000 10111 10001 10001 01111","H":"10001 10001 10001 11111 10001 10001 10001",
"I":"01110 00100 00100 00100 00100 00100 01110","J":"00111 00010 00010 00010 00010 10010 01100",
"K":"10001 10010 10100 11000 10100 10010 10001","L":"10000 10000 10000 10000 10000 10000 11111",
"M":"10001 11011 10101 10101 10001 10001 10001","N":"10001 11001 10101 10011 10001 10001 10001",
"O":"01110 10001 10001 10001 10001 10001 01110","P":"11110 10001 10001 11110 10000 10000 10000",
"Q":"01110 10001 10001 10001 10101 10010 01101","R":"11110 10001 10001 11110 10100 10010 10001",
"S":"01111 10000 10000 01110 00001 00001 11110","T":"11111 00100 00100 00100 00100 00100 00100",
"U":"10001 10001 10001 10001 10001 10001 01110","V":"10001 10001 10001 10001 10001 01010 00100",
"W":"10001 10001 10001 10101 10101 11011 10001","X":"10001 01010 00100 00100 00100 01010 10001",
"Y":"10001 01010 00100 00100 00100 00100 00100","Z":"11111 00001 00010 00100 01000 10000 11111",
"0":"01110 10001 10011 10101 11001 10001 01110","1":"00100 01100 00100 00100 00100 00100 01110",
"2":"01110 10001 00001 00010 00100 01000 11111","3":"11111 00010 00100 00010 00001 10001 01110",
"4":"00010 00110 01010 10010 11111 00010 00010","5":"11111 10000 11110 00001 00001 10001 01110",
"6":"00110 01000 10000 11110 10001 10001 01110","7":"11111 00001 00010 00100 01000 01000 01000",
"8":"01110 10001 10001 01110 10001 10001 01110","9":"01110 10001 10001 01111 00001 00010 01100",
" ":"00000 00000 00000 00000 00000 00000 00000",".":"00000 00000 00000 00000 00000 01100 01100",
",":"00000 00000 00000 00000 01100 00100 01000","-":"00000 00000 00000 01110 00000 00000 00000",
":":"00000 01100 01100 00000 01100 01100 00000","/":"00001 00010 00010 00100 01000 01000 10000",
"!":"00100 00100 00100 00100 00100 00000 00100","?":"01110 10001 00001 00110 00100 00000 00100",
"(":"00010 00100 01000 01000 01000 00100 00010",")":"01000 00100 00010 00010 00010 00100 01000",
}
for k, v in _RAW.items():
    FONT[k] = v.split()
BOX = ["11111","10001","10001","10001","10001","10001","11111"]

def png(width, height, pixels):
    raw = b"".join(b"\x00" + pixels[y * width * 3:(y + 1) * width * 3] for y in range(height))
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 6))
            + chunk(b"IEND", b""))

def render(width, height, lines):
    bg, fg, accent = (252, 250, 247), (28, 25, 23), (255, 90, 60)
    px = bytearray(bytes(bg) * width * height)
    def rect(x0, y0, x1, y1, col):
        for y in range(max(0, y0), min(height, y1)):
            base = y * width * 3
            for x in range(max(0, x0), min(width, x1)):
                px[base + x * 3:base + x * 3 + 3] = bytes(col)
    rect(0, 0, width, 18, accent)
    scale = max(4, width // 160)
    y = 90
    for line in lines:
        text = "".join(c if c.upper() in FONT else (" " if c == " " else "?") for c in line.upper())
        max_chars = max(8, (width - 120) // (6 * scale))
        while text:
            chunk_text, text = text[:max_chars], text[max_chars:]
            x = 60
            for c in chunk_text:
                glyph = FONT.get(c, BOX)
                for gy, row in enumerate(glyph):
                    for gx, bit in enumerate(row):
                        if bit == "1":
                            rect(x + gx * scale, y + gy * scale,
                                 x + (gx + 1) * scale, y + (gy + 1) * scale, fg)
                x += 6 * scale
            y += 10 * scale
        y += 4 * scale
    return png(width, height, bytes(px))

def build(item, outdir):
    if not item.get("sourceUrl") or not item.get("checkedAt"):
        raise SystemExit("FAIL: sourceUrl and checkedAt are required (no source, no card)")
    outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    written = []
    for lang in ("en", "ja", "tw", "cn", "es"):
        title = item.get("title", {}).get(lang) or item.get("title", {}).get("en", "")
        body = item.get("body", {}).get(lang) or item.get("body", {}).get("en", "")
        lines = [("SAMPLE " if item.get("sample") else "") + title, body,
                 "Checked " + item["checkedAt"],
                 ("Valid until " + item["validUntil"]) if item.get("validUntil") else "",
                 item["sourceUrl"], AI_NOTE[lang], "Korea Travel Bible"]
        for w, h, tag in ((1080, 1350, "feed"), (1200, 630, "og")):
            p = outdir / f"alert-{item['id']}-{lang}-{tag}-{w}x{h}.png"
            p.write_bytes(render(w, h, [l for l in lines if l]))
            written.append(str(p))
    return written

if __name__ == "__main__":
    item = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = sys.argv[2] if len(sys.argv) > 2 else "alert-cards"
    for p in build(item, out):
        print(p)
