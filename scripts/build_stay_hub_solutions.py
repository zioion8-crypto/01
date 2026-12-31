#!/usr/bin/env python3
"""Stay-hub solution modules: 5 Seoul hubs x 5 languages (지뮤 patch pack v2).

The module HTML is rendered into the normal /near/ pages by scripts/gen_pages.py
(inside the page shell, so the daily 04:40 rebuild keeps it). This file owns the
copy and the module template; its main() checks the uniqueness gate and then
re-runs gen_pages.py, so `python3 scripts/build_stay_hub_solutions.py` is the
one command that applies the pack and is idempotent.

Facts come from hub/data/spots.json + spot-status.json (109 verified places
only); unverified blocks render a pending note, never invented data. CN pages
get no script tags. Links use the live per-language hub / help URLs.
"""
import json
import os
import re
import sys
import html
import subprocess

LANGS = ["en", "ja", "tw", "cn", "es"]
ROOT = None  # set by load_hubs()

# Live per-language entries (same values gen_pages.py uses for the hub CTA).
HUB_URL = {
    "en": "https://koreatravelbible.com/hub/nearby/",
    "ja": "https://koreatravelbible.com/hub/nearby/ja/",
    "tw": "https://koreatravelbible.com/hub/nearby/tw/",
    "cn": "https://cn.koreatravelbible.com/hub/nearby/cn/",
    "es": "https://koreatravelbible.com/hub/nearby/es/",
}
HELP_URL = {
    "en": "https://koreatravelbible.com/help/",
    "ja": "https://koreatravelbible.com/ja/help/",
    "tw": "https://koreatravelbible.com/tw/help/",
    "cn": "https://cn.koreatravelbible.com/help/",
    "es": "https://koreatravelbible.com/es/help/",
}
# Today's verification state (spot-status.json) in the page's language.
STATUS_T = {
    "en": {"open": "Open today", "closed_today": "Closed today", "notice": "Notice", "unknown": "Check hours"},
    "ja": {"open": "本日営業", "closed_today": "本日休み", "notice": "お知らせ", "unknown": "営業時間を確認"},
    "tw": {"open": "今日營業", "closed_today": "今日公休", "notice": "公告", "unknown": "請確認營業時間"},
    "cn": {"open": "今日营业", "closed_today": "今日公休", "notice": "公告", "unknown": "请确认营业时间"},
    "es": {"open": "Abierto hoy", "closed_today": "Cerrado hoy", "notice": "Aviso", "unknown": "Confirmar horario"},
}

T = {
 "en": dict(stay="Staying near {n}? Start here", checked="Checked {d} · 105 daily + 4 weekly = 109 total",
   taxi="Show a taxi driver / paste into Naver Map", transfer="Airport & transit (rail and bus separated)",
   blocks=["1. Restaurants", "2. Coffee shops", "3. Attractions & closure fallback", "4. Walking"],
   pending="Verified entries for this block are still being checked — nothing unverified is listed here.",
   faq="Quick answers", hotel="Staying at a hotel in this area?",
   hotel_a="Use the blocks above for your first meal, morning coffee, sights and a walk. Hotel names are absorbed here as anchors only; no separate hotel pages are created, and prices or check-in times are never asserted — confirm them with your hotel.",
   q1="I just checked in near {n}. What should I do first?",
   a1="Start with {f}. Then check today's open/closed status on the linked place cards before you leave.",
   q2="What if a place near {n} is closed today?",
   a2="Use the indoor fallback in block 3 and the open-today board; closures are re-checked daily for 105 of 109 places.",
   q3="Late-night pharmacy or emergency help near {n}?",
   a3="Call 119 (ambulance) or 112 (police), or 1330 (07:00-24:00 KST), and open the emergency guide.",
   map="All 109 verified spots map", help="Emergency & pharmacy guide", ai="Compiled with AI assistance · official links verified"),
 "ja": dict(stay="{n}に泊まるなら、まずここから", checked="{d} 確認 · 毎日105 + 毎週4 = 合計109",
   taxi="タクシー運転手に見せる／Naver Mapに貼る", transfer="空港・交通（鉄道とバスを分けて確認）",
   blocks=["1. 食事", "2. カフェ", "3. 観光・休業時の代替", "4. 散歩"],
   pending="このブロックは公式確認中です。未確認の店は載せません。",
   faq="すぐ分かる答え", hotel="このエリアのホテルに泊まっていますか？",
   hotel_a="上のブロックで最初の食事・朝のコーヒー・観光・散歩を確認してください。ホテル名はこのページ内のアンカーとしてのみ扱い、個別ページは作りません。料金やチェックイン時刻は断定しません。",
   q1="{n}近くにチェックインしました。まず何をすればいいですか？",
   a1="まず{f}から始めてください。出かける前にリンク先カードで本日の営業状況を確認してください。",
   q2="{n}近くの店が今日休みだったら？",
   a2="ブロック3の室内代替と本日の営業ボードを使ってください。109か所中105か所は毎日再確認しています。",
   q3="{n}近くの深夜薬局・緊急時は？",
   a3="119（救急）または112（警察）、1330（07:00-24:00 KST）に電話し、緊急ガイドを開いてください。",
   map="検証済み109か所マップ", help="緊急・薬局ガイド", ai="AI支援で編集 · 公式リンク確認済み"),
 "tw": dict(stay="住在{n}附近？先從這裡開始", checked="{d} 核對 · 每日105 + 每週4 = 共109",
   taxi="給計程車司機看／貼到 Naver Map", transfer="機場與交通（鐵路與巴士分開確認）",
   blocks=["1. 餐廳", "2. 咖啡店", "3. 景點與公休替代", "4. 散步"],
   pending="此區塊仍在官方核對中，未核對的店家不會列出。",
   faq="快速解答", hotel="住在這一區的飯店嗎？",
   hotel_a="用上方區塊安排第一餐、早晨咖啡、景點與散步。飯店名稱只作為本頁錨點，不建立個別飯店頁面，也不保證價格或入住時間，請向飯店確認。",
   q1="剛在{n}附近入住，先做什麼？",
   a1="先從{f}開始。出門前請點開連結卡片確認今天是否營業。",
   q2="{n}附近的店今天公休怎麼辦？",
   a2="使用區塊3的室內替代與今日營業看板；109處中有105處每日重新核對。",
   q3="{n}附近深夜藥局或緊急協助？",
   a3="撥打119（救護）或112（警察），或1330（07:00-24:00 KST），並打開緊急指南。",
   map="109處核對地圖", help="緊急與藥局指南", ai="AI協助編輯 · 官方連結已核對"),
 "cn": dict(stay="住在{n}附近？先从这里开始", checked="{d} 核对 · 每日105 + 每周4 = 共109",
   taxi="给出租车司机看／粘贴到 Naver Map", transfer="机场与交通（铁路与巴士分开确认）",
   blocks=["1. 餐厅", "2. 咖啡店", "3. 景点与公休替代", "4. 散步"],
   pending="此区块仍在官方核对中，未核对的店家不会列出。",
   faq="快速解答", hotel="住在这一区的酒店吗？",
   hotel_a="用上方区块安排第一餐、早晨咖啡、景点与散步。酒店名称只作为本页锚点，不建立个别酒店页面，也不保证价格或入住时间，请向酒店确认。",
   q1="刚在{n}附近入住，先做什么？",
   a1="先从{f}开始。出门前请打开链接卡片确认今天是否营业。",
   q2="{n}附近的店今天公休怎么办？",
   a2="使用区块3的室内替代与今日营业看板；109处中有105处每日重新核对。",
   q3="{n}附近深夜药局或紧急协助？",
   a3="拨打119（救护）或112（警察），或1330（07:00-24:00 KST），并打开紧急指南。",
   map="109处核对地图", help="紧急与药局指南", ai="AI协助编辑 · 官方链接已核对"),
 "es": dict(stay="¿Te alojas cerca de {n}? Empieza aquí", checked="Revisado {d} · 105 diarios + 4 semanales = 109 en total",
   taxi="Muéstralo al taxista / pégalo en Naver Map", transfer="Aeropuerto y transporte (tren y autobús por separado)",
   blocks=["1. Restaurantes", "2. Cafés", "3. Atracciones y alternativa si cierra", "4. Paseo"],
   pending="Este bloque sigue en verificación oficial; no se lista nada sin verificar.",
   faq="Respuestas rápidas", hotel="¿Te alojas en un hotel de esta zona?",
   hotel_a="Usa los bloques de arriba para tu primera comida, café de la mañana, visitas y paseo. Los nombres de hoteles solo aparecen como anclas en esta página; no se crean páginas por hotel ni se afirman precios u horarios de registro.",
   q1="Acabo de registrarme cerca de {n}. ¿Qué hago primero?",
   a1="Empieza por {f}. Antes de salir, revisa en las tarjetas enlazadas si hoy abre o cierra.",
   q2="¿Y si un lugar cerca de {n} cierra hoy?",
   a2="Usa la alternativa interior del bloque 3 y el tablero de hoy; 105 de 109 lugares se revisan a diario.",
   q3="¿Farmacia nocturna o emergencia cerca de {n}?",
   a3="Llama al 119 (ambulancia) o 112 (policía), o al 1330 (07:00-24:00 KST), y abre la guía de emergencia.",
   map="Mapa de los 109 lugares verificados", help="Guía de emergencia y farmacia", ai="Editado con ayuda de IA · enlaces oficiales verificados"),
}
FOCUS = {  # localized one-line focus per hub, keyed by hub_id then lang
 "seoul-myeongdong-euljiro": {"en":"walkable shopping and central sights, with Euljiro food alleys in the evening","ja":"徒歩圏の買い物と中心部の観光、夜は乙支路の食堂路地","tw":"步行可達的購物與市中心景點，晚上去乙支路美食巷","cn":"步行可达的购物与市中心景点，晚上去乙支路美食巷","es":"compras y visitas centrales a pie, con los callejones de comida de Euljiro por la noche"},
 "seoul-hongdae-yeonnam": {"en":"direct AREX access and late-evening streets, with Yeonnam for a calmer morning","ja":"AREX直通と夜の通り、朝は静かな延南","tw":"AREX直達與夜晚街道，早上到延南放慢步調","cn":"AREX直达与夜晚街道，早上到延南放慢步调","es":"acceso directo AREX y calles nocturnas, con Yeonnam para una mañana tranquila"},
 "seoul-jongno-insadong": {"en":"palaces, Insadong and Ikseon alleys, checking Monday/Tuesday palace closures first","ja":"宮殿・仁寺洞・益善洞の路地。月・火の休宮を先に確認","tw":"宮殿、仁寺洞與益善洞巷弄，先確認週一週二休宮","cn":"宫殿、仁寺洞与益善洞巷弄，先确认周一周二休宫","es":"palacios, Insadong e Ikseon, revisando primero los cierres de lunes y martes"},
 "seoul-gangnam-yeoksam": {"en":"Line 2 transport and late services; verified solo-dining density here is thinner, so check conditions first","ja":"2号線の交通と遅い時間のサービス。検証済み一人食事の密度は薄いので条件を先に確認","tw":"2號線交通與晚間服務；此區已核對的一人用餐較少，請先確認條件","cn":"2号线交通与晚间服务；此区已核对的一人用餐较少，请先确认条件","es":"transporte de la línea 2 y servicios tardíos; la oferta verificada para comer solo es menor, revisa las condiciones"},
 "seoul-samseong-coex": {"en":"COEX events and an indoor backup on Line 2, with the river park outdoors","ja":"2号線のCOEXイベントと室内代替、屋外は漢江公園","tw":"2號線COEX活動與室內替代，戶外可去漢江公園","cn":"2号线COEX活动与室内替代，户外可去汉江公园","es":"eventos en COEX y alternativa interior en la línea 2, con el parque del río al aire libre"},
}
ESS = {
 "en": "Convenience stores: use the Korean name of this area in Naver Map and check opening hours on the pin — individual stores are not listed here until verified. Pharmacy & clinic: open the emergency guide for late-night pharmacies and foreign-language care. Police & emergency: 112 police, 119 ambulance/fire, 1330 tourist helpline (07:00-24:00 KST).",
 "ja": "コンビニ：Naver Mapでこのエリアの韓国語名を検索し、ピンの営業時間を確認してください。個別店舗は公式確認まで載せません。薬局・病院：深夜薬局と外国語診療は緊急ガイドへ。警察・緊急：112警察、119救急・消防、1330観光案内（07:00-24:00 KST）。",
 "tw": "便利商店：在 Naver Map 搜尋本區韓文名並確認圖釘營業時間；個別店家未核對前不列出。藥局與診所：深夜藥局與外語醫療請看緊急指南。警察與緊急：112警察、119救護消防、1330旅遊諮詢（07:00-24:00 KST）。",
 "cn": "便利店：在 Naver Map 搜索本区韩文名并确认图钉营业时间；个别店家未核对前不列出。药局与诊所：深夜药局与外语医疗请看紧急指南。警察与紧急：112警察、119救护消防、1330旅游咨询（07:00-24:00 KST）。",
 "es": "Tiendas de conveniencia: busca el nombre coreano de esta zona en Naver Map y revisa el horario en el pin; no se listan tiendas sin verificar. Farmacia y clínica: abre la guía de emergencia para farmacias nocturnas y atención en idiomas. Policía y emergencia: 112 policía, 119 ambulancia/bomberos, 1330 ayuda turística (07:00-24:00 KST).",
}
ESS_T = {
 "en": "5. Everyday essentials near your hotel",
 "ja": "5. ホテル近くの生活必需",
 "tw": "5. 飯店附近生活必需",
 "cn": "5. 酒店附近生活必需",
 "es": "5. Esenciales cerca de tu hotel"
}
CSS = ("<style>.stay-hub{max-width:720px;margin:0 auto;padding:16px;box-sizing:border-box}"
 ".stay-hub *{box-sizing:border-box;max-width:100%}.stay-hub h2{font-size:1.25rem;line-height:1.35}"
 ".stay-hub .card{border:1px solid #ddd;border-radius:12px;padding:12px;margin:12px 0;overflow-wrap:anywhere}"
 ".stay-hub pre{white-space:pre-wrap;overflow-wrap:anywhere}.stay-hub a{overflow-wrap:anywhere}</style>")


def load_hubs(root):
    """Read data/stay-hubs-seoul5.json under the repo root."""
    global ROOT
    ROOT = root
    return json.load(open(os.path.join(root, "data", "stay-hubs-seoul5.json"), encoding="utf-8"))


def spot_name(s, lang):
    return s.get({"en": "en", "ja": "ja", "tw": "zh", "cn": "cn", "es": "en"}[lang]) or s.get("en", "")


def module(hub, lang, spots, status, checked, with_ld=True):
    t, n = T[lang], hub["names"][lang]
    f = FOCUS[hub["hub_id"]][lang]
    out = [f'<!-- stay-hub:{hub["hub_id"]}:{lang} -->', CSS,
           f'<section class="stay-hub" id="stay-hub" data-hub-id="{hub["hub_id"]}">',
           f'<p>{html.escape(t["checked"].format(d=checked))}</p>',
           f'<h2>{html.escape(t["stay"].format(n=n))}</h2>',
           f'<div class="card" id="taxi-card"><h3>{html.escape(t["taxi"])}</h3><pre>{html.escape(hub["taxi"])}</pre></div>',
           f'<div class="card" id="transfer"><h3>{html.escape(t["transfer"])}</h3><p>{html.escape(hub["transfer"][lang])}</p></div>']
    for i, key in enumerate(["restaurants", "coffee_shops", "attractions", "walking_trails"]):
        out.append(f'<div class="card" id="{key.replace("_", "-")}"><h3>{html.escape(t["blocks"][i])}</h3>')
        ids = hub["spots"][key]
        if not ids:
            out.append(f'<p>{html.escape(t["pending"])}</p>')
        for sid in ids:
            s = spots.get(sid)
            if not s:
                continue
            raw = status.get(str(sid), {}).get("status", "unknown")
            st = STATUS_T[lang].get(raw, STATUS_T[lang]["unknown"])
            out.append(f'<p><a href="{HUB_URL[lang]}#spot-{sid}">{html.escape(spot_name(s, lang))}</a> · {html.escape(s.get("kr", ""))} · {html.escape(st)}</p>')
        out.append('</div>')
    out.append(f'<div class="card" id="essentials"><h3>{html.escape(ESS_T[lang])}</h3><p>{html.escape(ESS[lang])}</p></div>')
    qa = [(t["q1"].format(n=n), t["a1"].format(f=f)), (t["q2"].format(n=n), t["a2"].format(n=n)),
          (t["q3"].format(n=n), t["a3"].format(n=n)), (t["hotel"], t["hotel_a"])]
    out.append(f'<div class="card" id="faq"><h3>{html.escape(t["faq"])}</h3>')
    for q, a in qa:
        out.append(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>')
    out.append('</div>')
    out.append(f'<div class="card" id="stay-near-hotels"><h3>{html.escape(t["hotel"])}</h3><p>{html.escape(t["hotel_a"])}</p></div>')
    out.append(f'<p><a href="{HUB_URL[lang]}">{html.escape(t["map"])}</a> · '
               f'<a href="{HELP_URL[lang]}">{html.escape(t["help"])}</a></p>')
    out.append(f'<p>{html.escape(t["ai"])}</p></section>')
    if lang != "cn" and with_ld:
        ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}
        out.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>')
    elif lang == "cn":
        out.append('<!-- cn script-free: FAQ JSON-LD omitted on cn. host; visible FAQ above is canonical -->')
    out.append(f'<!-- /stay-hub:{hub["hub_id"]}:{lang} -->')
    return "\n".join(out)


def uniqueness(hubs):
    sets = {h["hub_id"]: set(sum(h["spots"].values(), [])) for h in hubs}
    res = {}
    for h in hubs:
        others = set().union(*[v for k, v in sets.items() if k != h["hub_id"]]) if len(sets) > 1 else set()
        mine = sets[h["hub_id"]]
        res[h["hub_id"]] = round(1 - (len(mine & others) / len(mine) if mine else 0), 3)
    return res


def main():
    root = os.getcwd()
    data = load_hubs(root)
    uniq = uniqueness(data["hubs"])
    print("uniqueness:", uniq)
    for hub in data["hubs"]:  # sequential order 1..5
        if uniq[hub["hub_id"]] < data["meta"].get("uniqueness_gate", 0.6):
            print(f'GATE FAIL uniqueness {hub["hub_id"]} {uniq[hub["hub_id"]]}')
            return 1
    # Render through the site's own near-page generator so each module sits in
    # the normal page shell and survives the daily rebuild.
    rc = subprocess.run([sys.executable, os.path.join(root, "scripts", "gen_pages.py")], cwd=root).returncode
    if rc != 0:
        print("gen_pages.py failed:", rc)
        return rc
    # Same follow-up as the 04:40 daily lane: keep the cn. pages script/label
    # clean (removes the data-lang label gen_pages adds on cn. pages).
    rc = subprocess.run([sys.executable, os.path.join(root, "scripts", "strip_lang_links.py")], cwd=root).returncode
    if rc != 0:
        print("strip_lang_links.py failed:", rc)
        return rc
    missing = []
    for hub in data["hubs"]:
        for lang in LANGS:
            d = {"en": "", "ja": "ja", "tw": "tw", "cn": "cn", "es": "es"}[lang]
            p = os.path.join(root, d, "near", "seoul", hub["slug"], "index.html")
            body = open(p, encoding="utf-8").read() if os.path.exists(p) else ""
            mark = f'<!-- stay-hub:{hub["hub_id"]}:{lang} -->'
            if mark not in body or f'<!-- /stay-hub:{hub["hub_id"]}:{lang} -->' not in body:
                missing.append(os.path.relpath(p, root))
    print(f"stay-hub modules present: {25 - len(missing)}/25")
    if missing:
        print("MISSING:", ", ".join(missing))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
