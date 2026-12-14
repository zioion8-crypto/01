#!/usr/bin/env python3
"""2026-12-14 P1 (#111224) — the 250 generated /near/ pages stop saying "paid pass".

Each area page carried three pass artefacts: the meta description and the lead
paragraph said hours, prices and tips "stay behind the paid pass", and the two links
at the foot sold the 24-hour trial and the pass. Hours, prices and tips are free now,
so the sentences say so and both links point at the free 109-pin map file.

Both the generator (scripts/gen_pages.py) and the pages it already produced are
patched, so the next regeneration cannot bring the old copy back.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# exact sentence fragments, per language; they appear in DESC, LEAD and STR packs
TEXT = [
    # English
    ("Hours, prices and tips stay behind the paid pass.", "Hours, prices and tips are open free."),
    ("hours, prices and tips in the paid pass.", "hours, prices and tips open free."),
    ("Hours and prices stay behind the paid pass.", "Hours and prices are open free."),
    ("Hours, prices and tips for all 109 places open with the paid pass.", "Hours, prices and tips for all 109 places are open free."),
    ("Hours, prices and tips open with the paid pass.", "Hours, prices and tips are open free."),
    ("Hours and prices open with the paid pass.", "Hours and prices are open free."),
    # Japanese
    ("営業時間・料金・コツ（109か所）は有料パスに収録しています。", "営業時間・料金・コツ（109か所）も無料で読めます。"),
    ("営業時間・料金・コツは有料パスに。", "営業時間・料金・コツも無料で読めます。"),
    ("営業時間・料金は有料パスに。", "営業時間・料金も無料で読めます。"),
    # Traditional Chinese
    ("營業時間、價格與小撇步（109處）收錄在付費通行證。", "營業時間、價格與小撇步（109 處）全部免費。"),
    ("營業時間、價格與小撇步在付費通行證。", "營業時間、價格與小撇步全部免費。"),
    ("營業時間、價格與小撇步收錄在付費通行證。", "營業時間、價格與小撇步全部免費。"),
    ("營業時間、價格在付費通行證。", "營業時間、價格全部免費。"),
    # Simplified Chinese
    ("营业时间、价格与攻略（109个地点）收录在付费通行证。", "营业时间、价格与攻略（109 个地点）全部免费。"),
    ("营业时间、价格与攻略在付费通行证。", "营业时间、价格与攻略全部免费。"),
    ("营业时间、价格与攻略收录在付费通行证。", "营业时间、价格与攻略全部免费。"),
    ("营业时间、价格在付费通行证。", "营业时间、价格全部免费。"),
    # Spanish
    ("Horarios, precios y consejos de los 109 lugares están en el pase.", "Horarios, precios y consejos de los 109 lugares son gratis."),
    ("Horarios, precios y consejos, en el pase.", "Horarios, precios y consejos, gratis."),
    ("Horarios y precios, en el pase.", "Horarios y precios, gratis."),
    # variants that only the holiday / rainy / night templates use
    ("Hours and prices: the paid pass.", "Hours and prices: free."),
    ("営業時間・料金は有料パスに収録しています。", "営業時間・料金も無料で読めます。"),
    ("營業時間與價格在付費通行證。", "營業時間與價格全部免費。"),
    ("營業時間與價格收錄在付費通行證。", "營業時間與價格全部免費。"),
    ("营业时间与价格在付费通行证。", "营业时间与价格全部免费。"),
    ("营业时间、价格在付费通行证。", "营业时间、价格全部免费。"),
    ("营业时间与价格收录在付费通行证。", "营业时间与价格全部免费。"),
    ("營業時間、價格與小撇步在付費通行證。", "營業時間、價格與小撇步全部免費。"),
]

DOC = "https://koreatravelbible.com"
KML = DOC + "/free/Korea_Local_Guide_Spots_109.kml"

LINK = {
    "en": ('<a class="trial" href="{kml}" download="Korea_Local_Guide_Spots_109.kml">Download the 109-pin map file (.kml) — free</a>\n'
           '<p class="pack"><a href="{kml}" download="Korea_Local_Guide_Spots_109.kml">All 109 places, hours and prices included — free</a></p>'),
    "ja": ('<a class="trial" href="{kml}" download="Korea_Local_Guide_Spots_109.kml">109ピンの地図ファイル（.kml）を無料ダウンロード</a>\n'
           '<p class="pack"><a href="{kml}" download="Korea_Local_Guide_Spots_109.kml">109か所の営業時間・料金もすべて無料</a></p>'),
    "tw": ('<a class="trial" href="{kml}" download="Korea_Local_Guide_Spots_109.kml">免費下載 109 釘點地圖檔（.kml）</a>\n'
           '<p class="pack"><a href="{kml}" download="Korea_Local_Guide_Spots_109.kml">109 處的營業時間、價格全部免費</a></p>'),
    "cn": ('<a class="trial" href="{kml}" download="Korea_Local_Guide_Spots_109.kml">免费下载 109 钉点地图文件（.kml）</a>\n'
           '<p class="pack"><a href="{kml}" download="Korea_Local_Guide_Spots_109.kml">109 处的营业时间、价格全部免费</a></p>'),
    "es": ('<a class="trial" href="{kml}" download="Korea_Local_Guide_Spots_109.kml">Descargar el archivo de mapa con los 109 pines (.kml), gratis</a>\n'
           '<p class="pack"><a href="{kml}" download="Korea_Local_Guide_Spots_109.kml">Los 109 lugares, con horarios y precios, gratis</a></p>'),
}

# the old foot links, per language (href is the same on every page)
TRIAL_RE = {
    "en": r'<a class="trial" href="[^"]*#ktb-pass-trial">Try the pass free for 24 hours — no card, no sign-up</a>\s*<p class="pack"><a href="[^"]*#paid-packs">Hours, prices &amp; tips for all 109 places: the pass</a></p>',
    "ja": r'<a class="trial" href="[^"]*#ktb-pass-trial">パスを24時間無料で試す（カード登録なし）</a>\s*<p class="pack"><a href="[^"]*#paid-packs">109か所の営業時間・料金・コツはパスで</a></p>',
    "tw": r'<a class="trial" href="[^"]*#ktb-pass-trial">通行證24小時免費試用（免信用卡、免註冊）</a>\s*<p class="pack"><a href="[^"]*#paid-packs">109處的營業時間、價格與小撇步：通行證</a></p>',
    "cn": r'<a class="trial" href="[^"]*#ktb-pass-trial">通行证24小时免费试用（免信用卡、免注册）</a>\s*<p class="pack"><a href="[^"]*#paid-packs">109个地点的营业时间、价格与攻略：通行证</a></p>',
    "es": r'<a class="trial" href="[^"]*#ktb-pass-trial">Prueba el pase gratis 24 horas, sin tarjeta ni registro</a>\s*<p class="pack"><a href="[^"]*#paid-packs">Horarios, precios y consejos de los 109 lugares: el pase</a></p>',
}

GEN_TEXT = [
    # gen_pages.py dictionaries, so a regeneration writes the same thing
    ('"pack": "Hours, prices & tips for all 109 places: the pass"',
     '"pack": "All 109 places, hours and prices included — free"'),
    ('"trial": "Try the pass free for 24 hours — no card, no sign-up"',
     '"trial": "Download the 109-pin map file (.kml) — free"'),
    ('"pack": "109か所の営業時間・料金・コツはパスで"',
     '"pack": "109か所の営業時間・料金もすべて無料"'),
    ('"trial": "パスを24時間無料で試す（カード登録なし）"',
     '"trial": "109ピンの地図ファイル（.kml）を無料ダウンロード"'),
    ('"pack": "109處的營業時間、價格與小撇步：通行證"',
     '"pack": "109 處的營業時間、價格全部免費"'),
    ('"trial": "通行證24小時免費試用（免信用卡、免註冊）"',
     '"trial": "免費下載 109 釘點地圖檔（.kml）"'),
    ('"pack": "109个地点的营业时间、价格与攻略：通行证"',
     '"pack": "109 处的营业时间、价格全部免费"'),
    ('"trial": "通行证24小时免费试用（免信用卡、免注册）"',
     '"trial": "免费下载 109 钉点地图文件（.kml）"'),
    ('"pack": "Horarios, precios y consejos de los 109 lugares: el pase"',
     '"pack": "Los 109 lugares, con horarios y precios, gratis"'),
    ('"trial": "Prueba el pase gratis 24 horas, sin tarjeta ni registro"',
     '"trial": "Descargar el archivo de mapa con los 109 pines (.kml), gratis"'),
]


def main() -> int:
    import re
    gen = ROOT / "scripts/gen_pages.py"
    g = gen.read_text(encoding="utf-8")
    for a, b in GEN_TEXT:
        g = g.replace(a, b)
    for a, b in TEXT:
        g = g.replace(a, b)
    g = g.replace('TRIAL = {"en": HOME["en"] + "#ktb-pass-trial", "ja": HOME["ja"] + "#ktb-pass-trial",',
                  'TRIAL = {"en": KML_URL, "ja": KML_URL,')
    gen.write_text(g, encoding="utf-8")

    n = 0
    for p in sorted(ROOT.glob("**/near/**/index.html")):
        s = p.read_text(encoding="utf-8")
        orig = s
        for a, b in TEXT:
            s = s.replace(a, b)
        lang = "en"
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith("ja/") or "/ja/" in rel:
            lang = "ja"
        elif rel.startswith("tw/") or "/tw/" in rel:
            lang = "tw"
        elif rel.startswith("cn/"):
            lang = "cn"
        elif rel.startswith("es/"):
            lang = "es"
        m = re.search(TRIAL_RE[lang], s)
        if m:
            s = s[:m.start()] + LINK[lang].format(kml=KML) + s[m.end():]
        if s != orig:
            p.write_text(s, encoding="utf-8")
            n += 1
    print(f"patched {n} near pages and scripts/gen_pages.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
