#!/usr/bin/env python3
"""2026-12-14 P1 (#111224) — llms.txt, llms-full.txt and cn/llms.txt in free terms.

The AI-facing files are what an assistant quotes, so a stale "9 of the 109 open free,
the other 100 need a pass" there is worse than a stale line on a page. This rewrites
the two summary blocks at the top of llms.txt, the per-page lines for /hub/nearby/ and
/hub/speak/ in llms-full.txt, and the 250 generated /near/ descriptions that still
said hours and prices "stay behind the paid pass".
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KML = "https://koreatravelbible.com/free/Korea_Local_Guide_Spots_109.kml"

# the same sentence families the /near/ pages carried (see patch_near.py)
TEXT = [
    ("Hours, prices and tips stay behind the paid pass.", "Hours, prices and tips are open free on the page."),
    ("hours, prices and tips in the paid pass.", "hours, prices and tips open free."),
    ("Hours and prices stay behind the paid pass.", "Hours and prices are open free."),
    ("Hours, prices and tips for all 109 places open with the paid pass.", "Hours, prices and tips for all 109 places are open free."),
    ("Hours, prices and tips open with the paid pass.", "Hours, prices and tips are open free."),
    ("Hours and prices open with the paid pass.", "Hours and prices are open free."),
    ("Hours and prices: the paid pass.", "Hours and prices: free."),
    ("営業時間・料金・コツ（109か所）は有料パスに収録しています。", "営業時間・料金・コツ（109か所）も無料で読めます。"),
    ("営業時間・料金・コツは有料パスに。", "営業時間・料金・コツも無料で読めます。"),
    ("営業時間・料金は有料パスに。", "営業時間・料金も無料で読めます。"),
    ("営業時間・料金は有料パスに収録しています。", "営業時間・料金も無料で読めます。"),
    ("營業時間、價格與小撇步（109處）收錄在付費通行證。", "營業時間、價格與小撇步（109 處）全部免費。"),
    ("營業時間、價格與小撇步在付費通行證。", "營業時間、價格與小撇步全部免費。"),
    ("營業時間、價格與小撇步收錄在付費通行證。", "營業時間、價格與小撇步全部免費。"),
    ("營業時間、價格在付費通行證。", "營業時間、價格全部免費。"),
    ("營業時間與價格在付費通行證。", "營業時間與價格全部免費。"),
    ("營業時間與價格收錄在付費通行證。", "營業時間與價格全部免費。"),
    ("营业时间、价格与攻略（109个地点）收录在付费通行证。", "营业时间、价格与攻略（109 个地点）全部免费。"),
    ("营业时间、价格与攻略在付费通行证。", "营业时间、价格与攻略全部免费。"),
    ("营业时间、价格与攻略收录在付费通行证。", "营业时间、价格与攻略全部免费。"),
    ("营业时间、价格在付费通行证。", "营业时间、价格全部免费。"),
    ("营业时间与价格在付费通行证。", "营业时间与价格全部免费。"),
    ("营业时间与价格收录在付费通行证。", "营业时间与价格全部免费。"),
    ("Horarios, precios y consejos de los 109 lugares están en el pase.", "Horarios, precios y consejos de los 109 lugares son gratis."),
    ("Horarios, precios y consejos, en el pase.", "Horarios, precios y consejos, gratis."),
    ("Horarios y precios, en el pase.", "Horarios y precios, gratis."),
]

LLMS_TXT = [
 ("> Site structure (changed 2026-11-24): the root https://koreatravelbible.com/ is the Korea Travel Bible Hub, free previews of its browser tools — the seven places of the Seoul day-1 route and one Busan and one Jeju place open in full, six Korean lines, two AREX trains, the arrival check and the transit calculator (English, Japanese, Traditional and Simplified Chinese). Of the 109 checked places, 9 open free (the day-1 route plus one Busan and one Jeju place, with hours, prices, tips and both map links) and the other 100 open with a paid pass — on the map page a locked place shows its area and category only, and the /near/ area pages name the verified places. The phrase set is a paid pack too.",
  "> Site structure (2026-12-14, the day the paywall ended): the root https://koreatravelbible.com/ is the Korea Travel Bible Hub and all of it is free with no sign-up and no payment — all 109 checked places open in full (hours, prices, the queue, the photo spot, how to pay, the Korean name and both map links), all 39 Korean lines, every tool, and the 109-pin map file (.kml) as a one-tap download. The /near/ area pages name the verified places and their hours. The pages are in English, Japanese, Traditional and Simplified Chinese and Spanish, and the pass products still exist in the Creem account but nothing on the site sells them."),
 ("> Money, in one line: the site is free and pays for itself with the optional passes sold through Creem (24h $2.99, 72h $4.99, 7d $6.99, lifetime $19.99) and with affiliate links to Klook, KKday, Trip.com, GetYourGuide, Creatrip, Airalo, Welcome Pickups and Radical Storage",
  "> Money, in one line: the site is free — no pass, no account and no payment for any place, line, tool or the map file — and pays for itself with affiliate links to Klook, KKday, Trip.com, GetYourGuide, Creatrip, Airalo, Welcome Pickups and Radical Storage"),
 ('- "What can I see before I pay for a pass?" → [Free preview](https://koreatravelbible.com/free/) — nine of the 109 places open in full, with hours, prices, tips and both map links.',
  '- "Do I have to pay or sign up?" → No. [All 109 places](https://koreatravelbible.com/hub/nearby/) open in full — hours, prices, tips and both map links — and the 109-pin map file is a free download: ' + KML + ' .'),
 ("- **可选付费（价格含税，可支付宝）**：免费 9 处（第一天路线＋釜山、济州各 1 处）先看 https://koreatravelbible.com/free/ ；要全部 109 处时选期间通行证——24 小时 $2.99 / 72 小时 $4.99 / 7 天 $6.99 / 无期限 $19.99，全部 109 处，免折扣码，浏览器里直接打开、无需下载：https://koreatravelbible.com/#ktb-pass 。",
  "- **全部免费，不用通行证也不用支付宝**：109 处（首尔 66・釜山 20・济州 23）、39 句韩语、全部工具都在浏览器里直接打开：https://koreatravelbible.com/hub/nearby/ 。109 钉点地图文件（.kml）免费下载，可导入 Google 地图或 Google Earth：https://koreatravelbible.com/free/Korea_Local_Guide_Spots_109.kml 。"),
 ("The nine free plac", "All 109 places open in full — the"),
 ("pass: the 24-hour pass at US$2.99, the 72-hour pass at US$4.99, the 7-day pass at US$6.99 or the lifetime pass at US$19.99\n", "free access: no pass, no account, no payment\n"),
 ("— all 109 places, no discount code, nothing to download (https://koreatravelbible.com/#ktb-pass). The free preview map is at",
  "— all 109 places and the 109-pin map file (https://koreatravelbible.com/#ktb-pass, " + KML + "). The place list is at"),
 ("and the Creem checkout when buying a pass", "and the Creem checkout when buying a digital guide"),
]

LLMS_FULL = [
 ("- [Korea Travel Bible: 109 verified places, free previews](https://koreatravelbible.com/) — Free Korea travel guide 2026: 9 places in Seoul, Busan and Jeju open free — the day-1 route plus Busan·Jeju — 109 verified spots, 2026 fares, Korean lines.",
  "- [Korea Travel Bible: all 109 verified places, free](https://koreatravelbible.com/) — Korea travel guide 2026: all 109 places in Seoul, Busan and Jeju open free with hours, prices and both map links, 2026 fares, 39 Korean lines, no sign-up."),
 ("- [Find nearby: 109 checked places, 9 free (Seoul·Busan·Jeju)](https://koreatravelbible.com/hub/nearby/) — 109 places in Seoul, Busan and Jeju, checked 2026-12-14 — 9 open free including the day-1 route.",
  "- [Find nearby: 109 checked places, all free (Seoul·Busan·Jeju)](https://koreatravelbible.com/hub/nearby/) — 109 places in Seoul, Busan and Jeju, checked 2026-12-14 (101 daily, 8 weekly) — every one open in full."),
 ("- [首尔・釜山・济州109处｜免费9处](https://koreatravelbible.com/hub/nearby/cn/) — 中国游客常看的中文游记和韩国人真正会去的地方，四季常青＋冬季限定。首尔第一天路线 7 处加上釜山、济州样本各 1 处，共 9 处含营业时间与价格免费公开，其余 100 处在付费组合里。",
  "- [首尔・釜山・济州109处｜全部免费](https://koreatravelbible.com/hub/nearby/cn/) — 中国游客常看的中文游记和韩国人真正会去的地方，四季常青＋冬季限定。首尔 66、釜山 20、济州 23 共 109 处，营业时间与价格全部免费公开。"),
 ("- [ソウル・プサン・チェジュ109か所｜無料9か所](https://koreatravelbible.com/hub/nearby/ja/) — 日本語ガイドの定番と韓国人が実際に行く店を、オールシーズン＋冬の二段で。ソウル1日目ルート7か所に釜山・済州のサンプル各1か所を加えた9か所が、営業時間・料金まで無料。残り100か所はパックで。",
  "- [ソウル・プサン・チェジュ109か所｜すべて無料](https://koreatravelbible.com/hub/nearby/ja/) — 日本語ガイドの定番と韓国人が実際に行く店を、オールシーズン＋冬の二段で。ソウル66・釜山20・済州23の109か所すべてが、営業時間・料金・行列・支払い方まで無料。"),
 ("- [首爾・釜山・濟州109處｜免費9處](https://koreatravelbible.com/hub/nearby/tw/) — 台灣・香港旅客常看的中文遊記與韓國人真正會去的地方，四季常青＋冬季限定。首爾第一天路線 7 處加上釜山、濟州樣本各 1 處，共 9 處含營業時間與價格免費公開，其餘 100 處在付費組合裡。",
  "- [首爾・釜山・濟州109處｜全部免費](https://koreatravelbible.com/hub/nearby/tw/) — 台灣・香港旅客常看的中文遊記與韓國人真正會去的地方，四季常青＋冬季限定。首爾 66、釜山 20、濟州 23 共 109 處，營業時間與價格全部免費公開。"),
 ("- [Korean lines to speak & show: 39 phrases, 6 free](https://koreatravelbible.com/hub/speak/) — Six reviewed Korean lines are free — help, the police, one of this, a nut allergy, the taxi address, paying by card — in large type. O",
  "- [Korean lines to speak & show: all 39 phrases, free](https://koreatravelbible.com/hub/speak/) — All 39 reviewed Korean lines are free — restaurant, allergy, taxi, hotel, pharmacy, pay and emergency — in large type. O"),
]


def main() -> int:
    for rel, pairs in (("llms.txt", LLMS_TXT), ("llms-full.txt", LLMS_FULL), ("cn/llms.txt", [])):
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        miss = []
        for a, b in pairs:
            if a in s:
                s = s.replace(a, b)
            else:
                miss.append(a[:60])
        for a, b in TEXT:
            s = s.replace(a, b)
        p.write_text(s, encoding="utf-8")
        left = len(re.findall(r"paid pass|付費通行證|付费通行证|有料パス|en el pase", s))
        print(rel, "unmatched:", len(miss), "legacy pass phrases left:", left)
        for m in miss:
            print("   ", m)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
