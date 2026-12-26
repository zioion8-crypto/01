#!/usr/bin/env python3
"""828 P1-B: /beyond-seoul/ 17 provinces + KTX/SRT unified hub, 5 languages.
Only officially confirmed fares are printed; the rest say check on KORAIL.
Checked 2026-12-26 (instruction 828)."""
import html, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SITE = "https://koreatravelbible.com"; CN = "https://cn.koreatravelbible.com"
LANGS = {"en": ("beyond-seoul/index.html", "en", SITE+"/beyond-seoul/"),
         "ja": ("ja/beyond-seoul/index.html", "ja", SITE+"/ja/beyond-seoul/"),
         "tw": ("tw/beyond-seoul/index.html", "zh-Hant", SITE+"/tw/beyond-seoul/"),
         "es": ("es/beyond-seoul/index.html", "es", SITE+"/es/beyond-seoul/"),
         "cn": ("cn/beyond-seoul/index.html", "zh-Hans", CN+"/beyond-seoul/")}
ALT = [("en", SITE+"/beyond-seoul/"), ("ja", SITE+"/ja/beyond-seoul/"),
       ("zh-Hant", SITE+"/tw/beyond-seoul/"), ("zh-Hans", CN+"/beyond-seoul/"),
       ("es", SITE+"/es/beyond-seoul/"), ("x-default", SITE+"/beyond-seoul/")]
GA = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-LZJCQWM2YS"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}
gtag('js',new Date());if(!/[?&]qa=1(?:&|$)/.test(location.search))gtag('config','G-LZJCQWM2YS');</script>"""
# name, gateway station, note key
PROV = [
 ("Seoul","서울","Seoul · Yongsan · Suseo","ktx"), ("Busan","부산","Busan","ktx"),
 ("Daegu","대구","Dongdaegu","ktx"), ("Incheon","인천","Incheon Airport (AREX)","noktx"),
 ("Gwangju","광주","GwangjuSongjeong","ktx"), ("Daejeon","대전","Daejeon","ktx"),
 ("Ulsan","울산","Ulsan (Tongdosa)","ktx"), ("Sejong","세종","Osong / Jochiwon nearby","near"),
 ("Gyeonggi","경기","Suwon · Gwangmyeong","ktx"), ("Gangwon","강원","Gangneung (KTX-Eum)","ktx"),
 ("Chungbuk","충북","Osong · Cheongju","ktx"), ("Chungnam","충남","Cheonan-Asan","ktx"),
 ("Jeonbuk","전북","Jeonju · Iksan","ktx"), ("Jeonnam","전남","Suncheon · Yeosu EXPO","ktx"),
 ("Gyeongbuk","경북","Pohang · Gyeongju (Singyeongju)","ktx"),
 ("Gyeongnam","경남","Changwon Jungang · Jinju","ktx"), ("Jeju","제주","flight / ferry","noRail")]
FARES = [("Seoul → Busan","서울→부산","₩54,400","2h15–2h45"),
         ("Yongsan → GwangjuSongjeong","용산→광주송정","₩42,000","check"),
         ("Seoul → Daejeon","서울→대전","check","check"),
         ("Seoul → Dongdaegu","서울→동대구","check","check"),
         ("Seoul → Gangneung","서울→강릉","check","check"),
         ("Seoul → Jeonju","서울→전주","check","check"),
         ("Seoul → Yeosu EXPO","서울→여수EXPO","check","check"),
         ("Suseo → Busan","수서→부산","check","check")]
T = {
"en": dict(title="Beyond Seoul: 17 provinces by KTX, fares checked",
 desc="KTX and SRT unified from 1 Sep 2026: Seoul to Busan ₩54,400, booking opens 2 months ahead at 07:00 KST. All 17 provinces, gateway stations, free.",
 h1="Beyond Seoul — all 17 provinces by train",
 ans="From 1 September 2026 KTX and SRT run as one KTX (former SRT trains are KTX-Sancheon), with Seoul and Suseo departures in one KORAIL+ app and fares about 10% lower on average. Seoul → Busan is ₩54,400 and takes 2h15–2h45. Booking opens 2 months before departure at 07:00 KST on korail.com/global (guest booking with email, Visa/Mastercard), or via Trip.com and Klook.",
 fareH="KTX fares (confirmed only)", route="Route", fare="Fare", time="Time", check="check on KORAIL",
 fareNote="Source: KORAIL KTX fare table, 1 Sep 2026 · Checked 2026-12-26. Routes without a confirmed fare are marked check on KORAIL — no guessed numbers.",
 provH="17 provinces and their gateway", prov="Province", gate="Gateway", rail="High-speed rail",
 ktx="KTX", noktx="no KTX — AREX airport rail", near="no KTX station in the city", noRail="no railway",
 otherH="Other ways to move",
 other="ITX-Saemaeul and Mugunghwa trains (KORAIL) reach smaller cities. Express buses (Kobus / T-money) often beat the train on price. Domestic flights cover Gimpo → Jeju and other long hops. AREX links Incheon Airport with Seoul Station.",
 ctaH="Plan the move, free",
 g2n="Google Maps list → Naver Map, one tap (free)",
 booking="Booking hub: KTX tickets and stays →",
 tools="Airport transfer · night arrival (free) →",
 foot="Korea Travel Bible · 100% free · no sign-up · AI-assisted production. Checked 2026-12-26."),
"ja": dict(title="ソウル以外へ：17の広域自治体とKTX運賃",
 desc="2026年9月1日からKTXとSRTが統合。ソウル→釜山54,400ウォン、予約は2か月前7時開始。17の広域自治体の玄関駅を無料で。",
 h1="ソウル以外へ — 17の広域自治体を列車で",
 ans="2026年9月1日からKTXとSRTは一つのKTXとして運行します（旧SRT車両はKTX-山川）。ソウル・水西発はコーレイル+アプリで統合照会でき、運賃は平均約10%下がりました。ソウル→釜山は54,400ウォン、2時間15分〜2時間45分。予約は出発2か月前の7:00（KST）にkorail.com/global（メールで非会員予約、Visa/Mastercard可）、Trip.com、Klookでも可能です。",
 fareH="KTX運賃（確認済みのみ）", route="区間", fare="運賃", time="所要", check="KORAILで確認",
 fareNote="出典：KORAIL KTX運賃表（2026年9月1日基準）· 確認 2026-12-26。確認できない区間は推測せず「KORAILで確認」と表示します。",
 provH="17の広域自治体と玄関駅", prov="広域自治体", gate="玄関", rail="高速鉄道",
 ktx="KTX", noktx="KTXなし — AREX空港鉄道", near="市内にKTX駅なし", noRail="鉄道なし",
 otherH="その他の移動",
 other="ITX-セマウル・ムグンファ号（KORAIL）は小都市へ。高速バス（コーバス／T-money）は価格で有利なことが多いです。国内線は金浦→済州など長距離に。AREXは仁川空港とソウル駅を結びます。",
 ctaH="移動を無料で計画",
 g2n="Googleマップのリスト → Naverマップへ一括変換（無料）",
 booking="予約ハブ：KTX切符と宿 →",
 tools="空港移動・夜到着（無料）→",
 foot="Korea Travel Bible · 100%無料 · 登録なし · AI補助制作。確認 2026-12-26。"),
"tw": dict(title="首爾以外：17 個行政區與 KTX 票價",
 desc="2026年9月1日起 KTX 與 SRT 整合。首爾→釜山 54,400 韓元，訂票於出發前 2 個月 07:00 開放。17 個行政區門戶站，免費。",
 h1="首爾以外 — 搭火車走遍 17 個行政區",
 ans="2026 年 9 月 1 日起，KTX 與 SRT 以單一 KTX 運行（原 SRT 車輛改稱 KTX-山川），首爾與水西出發可在 KORAIL+ App 統一查詢訂票，票價平均約降 10%。首爾→釜山 54,400 韓元，約 2 小時 15 分至 2 小時 45 分。訂票於出發前 2 個月 07:00（KST）在 korail.com/global 開放（電子郵件非會員訂票，Visa/Mastercard），也可用 Trip.com 與 Klook。",
 fareH="KTX 票價（僅確認值）", route="區間", fare="票價", time="時間", check="請至 KORAIL 確認",
 fareNote="來源：KORAIL KTX 票價表（2026 年 9 月 1 日基準）· 確認 2026-12-26。未確認區間不猜測，標示請至 KORAIL 確認。",
 provH="17 個行政區與門戶站", prov="行政區", gate="門戶", rail="高鐵",
 ktx="KTX", noktx="無 KTX — AREX 機場鐵路", near="市內無 KTX 站", noRail="無鐵路",
 otherH="其他移動方式",
 other="ITX-새마을 與 무궁화號（KORAIL）可達小城市。高速巴士（Kobus／T-money）價格常更低。國內線適合金浦→濟州等長程。AREX 連接仁川機場與首爾站。",
 ctaH="免費規劃移動",
 g2n="Google 地圖清單 → Naver 地圖一鍵轉換（免費）",
 booking="訂票中心：KTX 車票與住宿 →",
 tools="機場接送・夜間抵達（免費）→",
 foot="Korea Travel Bible · 100% 免費 · 免註冊 · AI 輔助製作。確認 2026-12-26。"),
"cn": dict(title="首尔以外：17 个行政区与 KTX 票价",
 desc="2026年9月1日起 KTX 与 SRT 整合。首尔→釜山 54,400 韩元，订票于出发前 2 个月 07:00 开放。17 个行政区门户站，免费。",
 h1="首尔以外 — 坐火车走遍 17 个行政区",
 ans="2026 年 9 月 1 日起，KTX 与 SRT 以单一 KTX 运行（原 SRT 车辆改称 KTX-山川），首尔与水西出发可在 KORAIL+ App 统一查询订票，票价平均约降 10%。首尔→釜山 54,400 韩元，约 2 小时 15 分至 2 小时 45 分。订票于出发前 2 个月 07:00（KST）在 korail.com/global 开放（邮箱非会员订票，Visa/Mastercard），也可用 Trip.com 与 Klook，中文支付可用支付宝、微信。",
 fareH="KTX 票价（仅确认值）", route="区间", fare="票价", time="时间", check="请至 KORAIL 确认",
 fareNote="来源：KORAIL KTX 票价表（2026 年 9 月 1 日基准）· 核查 2026-12-26。未确认区间不猜测，标示请至 KORAIL 确认。",
 provH="17 个行政区与门户站", prov="行政区", gate="门户", rail="高铁",
 ktx="KTX", noktx="无 KTX — AREX 机场铁路", near="市内无 KTX 站", noRail="无铁路",
 otherH="其他移动方式",
 other="ITX-새마을 与 무궁화号（KORAIL）可达小城市。高速巴士（Kobus／T-money）价格常更低。国内航班适合金浦→济州等长程。AREX 连接仁川机场与首尔站。",
 ctaH="免费规划移动",
 g2n="小红书清单 → 高德/百度 一键转入",
 booking="订票中心：KTX 车票与住宿 →",
 tools="机场接送・夜间抵达（免费）→",
 foot="首尔攻略 · 100% 免费 · 免注册 · AI 辅助制作。核查 2026-12-26。"),
"es": dict(title="Más allá de Seúl: 17 provincias en KTX",
 desc="KTX y SRT unificados desde el 1 sep 2026: Seúl a Busan ₩54.400, reserva 2 meses antes a las 07:00 KST. Las 17 provincias, gratis.",
 h1="Más allá de Seúl — las 17 provincias en tren",
 ans="Desde el 1 de septiembre de 2026, KTX y SRT funcionan como un solo KTX (los antiguos trenes SRT son KTX-Sancheon), con salidas de Seúl y Suseo en una sola app KORAIL+ y tarifas ~10% más bajas de media. Seúl → Busan cuesta ₩54.400 y tarda 2h15–2h45. La reserva abre 2 meses antes a las 07:00 KST en korail.com/global (sin cuenta, con email, Visa/Mastercard), o en Trip.com y Klook.",
 fareH="Tarifas KTX (solo confirmadas)", route="Ruta", fare="Tarifa", time="Tiempo", check="consultar en KORAIL",
 fareNote="Fuente: tabla de tarifas KTX de KORAIL, 1 sep 2026 · Comprobado 2026-12-26. Sin tarifa confirmada se marca consultar en KORAIL, sin inventar cifras.",
 provH="17 provincias y su puerta de entrada", prov="Provincia", gate="Puerta", rail="Alta velocidad",
 ktx="KTX", noktx="sin KTX — tren AREX al aeropuerto", near="sin estación KTX en la ciudad", noRail="sin ferrocarril",
 otherH="Otras formas de moverse",
 other="Los ITX-Saemaeul y Mugunghwa (KORAIL) llegan a ciudades pequeñas. El bus exprés (Kobus / T-money) suele ganar en precio. Los vuelos internos cubren Gimpo → Jeju. El AREX une el aeropuerto de Incheon con la estación de Seúl.",
 ctaH="Planifica el trayecto, gratis",
 g2n="Lista de Google Maps → Naver Map, un toque (gratis)",
 booking="Centro de reservas: billetes KTX y alojamiento →",
 tools="Traslado aeropuerto · llegada nocturna (gratis) →",
 foot="Korea Travel Bible · 100% gratis · sin registro · producción asistida por IA. Comprobado 2026-12-26."),
}
def esc(s): return html.escape(s, quote=True)
def build(lang):
    path, hl, canon = LANGS[lang]; t = T[lang]
    alts = "\n".join(f'<link rel="alternate" hreflang="{h}" href="{u}">' for h, u in ALT)
    fares = "".join(f"<tr><td>{esc(r[0])} <span lang='ko'>{esc(r[1])}</span></td>"
                    f"<td>{esc(t['check']) if r[2]=='check' else esc(r[2])}</td>"
                    f"<td>{esc(t['check']) if r[3]=='check' else esc(r[3])}</td></tr>" for r in FARES)
    prov = "".join(f"<tr><td>{esc(p[0])} <span lang='ko'>{esc(p[1])}</span></td><td>{esc(p[2])}</td><td>{esc(t[p[3]])}</td></tr>" for p in PROV)
    prefix = {"en":"","ja":"/ja","tw":"/tw","es":"/es","cn":""}[lang]
    g2n = "/cn/tools/map-bridge/" if lang=="cn" else f"{prefix}/tools/map-bridge/"
    book = "/hub/booking/cn/" if lang=="cn" else ("/hub/booking/" if lang=="en" else f"/hub/booking/{lang}/")
    extra = '<p><a href="/cn/ktx-korail-booking-2026/">KTX 订票中文指南 →</a></p>' if lang=="cn" else ""
    home_url, home_name = {"en": (SITE+"/", "Korea Travel Bible"), "ja": (SITE+"/ja/", "Korea Travel Bible"),
                           "tw": (SITE+"/tw/", "Korea Travel Bible"), "es": (SITE+"/es/", "Korea Travel Bible"),
                           "cn": (CN+"/", "首尔攻略")}[lang]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": t['title'], "url": canon, "description": t['desc'],
         "inLanguage": hl, "isAccessibleForFree": True,
         "isPartOf": {"@type": "WebSite", "name": "Korea Travel Bible", "url": SITE+"/"},
         "publisher": {"@type": "Organization", "name": "Korea Travel Bible"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": home_name, "item": home_url},
            {"@type": "ListItem", "position": 2, "name": t['h1'], "item": canon}]}]}
    ld_json = ('<script type="application/ld+json">'
               + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + '</script>')
    return f"""<!DOCTYPE html>
<html lang="{hl}">
<head>
<meta charset="utf-8">
{GA}
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>{esc(t['title'])}</title>
<meta name="description" content="{esc(t['desc'])}">
<link rel="canonical" href="{canon}">
{alts}
<meta property="og:title" content="{esc(t['title'])}">
<meta property="og:description" content="{esc(t['desc'])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:site_name" content="Korea Travel Bible">
<meta name="twitter:card" content="summary">
{ld_json}
<style>
body{{font-family:system-ui,-apple-system,sans-serif;margin:0;background:#fff7f2;color:#223}}
main{{max-width:760px;margin:0 auto;padding:20px 16px 48px}}
h1{{font-size:26px;line-height:1.3}} h2{{font-size:19px;margin-top:28px}}
.ans{{background:#fff;border:1px solid #ead9c8;border-radius:14px;padding:14px 16px;line-height:1.6}}
.tblwrap{{overflow-x:auto;background:#fff;border:1px solid #ead9c8;border-radius:14px}}
table{{border-collapse:collapse;width:100%;min-width:340px}}
th,td{{text-align:left;padding:9px 12px;border-bottom:1px solid #f0e4d6;font-size:14px}}
a{{color:#0b6e4f}} .cta a{{display:block;min-height:44px;line-height:44px}}
.note{{font-size:13px;color:#667}} footer{{font-size:13px;color:#667;margin-top:32px}}
</style>
</head>
<body>
<main>
<h1>{esc(t['h1'])}</h1>
<p class="ans">{esc(t['ans'])}</p>
<h2>{esc(t['fareH'])}</h2>
<div class="tblwrap"><table><tr><th>{esc(t['route'])}</th><th>{esc(t['fare'])}</th><th>{esc(t['time'])}</th></tr>{fares}</table></div>
<p class="note">{esc(t['fareNote'])}</p>
<h2>{esc(t['provH'])}</h2>
<div class="tblwrap"><table><tr><th>{esc(t['prov'])}</th><th>{esc(t['gate'])}</th><th>{esc(t['rail'])}</th></tr>{prov}</table></div>
<h2>{esc(t['otherH'])}</h2>
<p>{esc(t['other'])}</p>
<h2>{esc(t['ctaH'])}</h2>
<p class="cta">
<a href="{g2n}">{esc(t['g2n'])}</a>
<a href="{book}">{esc(t['booking'])}</a>
<a href="{prefix}/tools/airport-transfer/">{esc(t['tools'])}</a>
</p>
{extra}
<footer>{esc(t['foot'])}</footer>
</main>
<script src="/assets/ktb-analytics.js?v=20261226b" defer></script>
</body>
</html>
"""
if __name__ == "__main__":
    data = {"updated": "2026-12-26", "fares": FARES, "provinces": PROV}
    (ROOT/"hub/data/beyond-seoul.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))
    for lang, (path, _, _) in LANGS.items():
        out = ROOT/path; out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build(lang)); print("wrote", path)
