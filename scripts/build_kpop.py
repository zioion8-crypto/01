#!/usr/bin/env python3
"""828 P2: K-Pop hub skeleton. Renders only status=verified places from
hub/data/kpop.json; unverified candidates never reach the page.
Legal rules: facts only, no IP/photos/lyrics, no private places, disclaimer fixed."""
import html, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
DISCLAIMER = {
 "en": "Unofficial travel information from Korea Travel 109 Checked Today; not affiliated with or endorsed by any artist or agency.",
 "ja": "Korea Travel 109 Checked Today の非公式旅行情報であり、アーティスト・所属事務所との提携・保証関係はありません。",
 "tw": "Korea Travel 109 Checked Today 的非官方旅遊資訊，與藝人或經紀公司無合作或背書關係。",
 "cn": "Korea Travel 109 Checked Today 的非官方旅游信息，与艺人或经纪公司无合作或背书关系。",
 "es": "Información de viaje no oficial de Korea Travel 109 Checked Today; sin afiliación ni respaldo de artistas o agencias."}
TITLE = {"en":"K-Pop places in Korea — checked, free","ja":"韓国のK-Popスポット — 確認済み・無料",
 "tw":"韓國 K-Pop 地點 — 已確認・免費","cn":"韩国 K-Pop 地点 — 已核查・免费",
 "es":"Lugares K-Pop en Corea — comprobados, gratis"}
PATHS = {"en":"picks/k-pop/index.html","ja":"ja/picks/k-pop/index.html","tw":"tw/picks/k-pop/index.html",
         "es":"es/picks/k-pop/index.html","cn":"cn/picks/k-pop/index.html"}
# 2026-12-28 (발견개선-1228): the five skeleton pages were the only served pages with no
# canonical at all. They stay noindex,follow while no place is verified (hub/data/kpop.json
# holds only unverified rows), but each still names itself as the canonical URL so the
# page's identity is settled before it is ever opened to indexing. The Chinese page's
# canonical home is the cn host, like every other /cn/ page (only the cn Worker rewrites
# a canonical; it never adds one, so the file must carry it itself). hreflang stays out
# until the pages are indexable — Google ignores alternates on a noindex page.
CANON = {"en":"https://koreatravelbible.com/picks/k-pop/",
         "ja":"https://koreatravelbible.com/ja/picks/k-pop/",
         "tw":"https://koreatravelbible.com/tw/picks/k-pop/",
         "es":"https://koreatravelbible.com/es/picks/k-pop/",
         "cn":"https://cn.koreatravelbible.com/picks/k-pop/"}
def esc(s): return html.escape(str(s), quote=True)
def build(lang, places):
    cards = "".join(
        f'<li><b>{esc(p["name"].get(lang) or p["name"]["en"])}</b> · {esc(p["cat"])}'
        f'<br>{esc(p["addrKo"])}<br><span>Checked {esc(p["verifiedDate"])}</span></li>'
        for p in places)
    empty = "" if places else "<p>Verified places are being checked one by one against official sources. No unverified address is listed here.</p>"
    return f"""<!DOCTYPE html>
<html lang="{'zh-Hant' if lang=='tw' else 'zh-Hans' if lang=='cn' else lang}">
<head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{CANON[lang]}">
<title>{esc(TITLE[lang])}</title>
<style>body{{font-family:system-ui,sans-serif;margin:0;background:#fff7f2;color:#223}}
main{{max-width:760px;margin:0 auto;padding:20px 16px 48px}} li{{margin:12px 0}}</style>
</head><body><main>
<h1>{esc(TITLE[lang])}</h1>
<p>{esc(DISCLAIMER[lang])}</p>
{empty}<ul>{cards}</ul>
<footer>Korea Travel Bible · 100% free · no sign-up · AI-assisted production.</footer>
</main></body></html>
"""
if __name__ == "__main__":
    data = json.loads((ROOT/"hub/data/kpop.json").read_text())
    verified = [p for p in data["places"] if p.get("status") == "verified"]
    for lang, path in PATHS.items():
        out = ROOT/path; out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build(lang, verified)); print("wrote", path, "verified", len(verified))
