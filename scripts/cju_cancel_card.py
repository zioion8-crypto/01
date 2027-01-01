#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Jeju Airport (CJU) cancellation — 3-step survival card (2027-01-01).

Shown at the very top of the five /alerts/ editions and the five /near/jeju/
hub pages (the cn. edition included, script-free). The chairman approved the
recommended three steps after the 1 January 2027 Jeju cancellations:

  1. check the official flight board (KAC) and the airline app before leaving
     — do not head to the airport until the flight is confirmed;
  2. rebook, and ask the airline for a Flight Cancellation Certificate
     (결항확인서) when no same-day alternative is left — it is what a hotel,
     an insurer or a cancellation desk asks for;
  3. getting into the city and the weather — strong-wind advisory and
     mid-mountain heavy-snow advisory in effect; 119 · 112 · 1330, linked to
     /help/.

Copy rules: fact-based, no claim that any reader's own flight is cancelled;
no bare "KTB", no 圣经/聖經, no Korean on the non-Korean pages except the one
token 결항확인서 in parentheses (the word a visitor shows at the airline desk).

The component carries its own CSS and explicit colours, so it renders the same
on the alerts pages (cream) and on the /near/ design (light or dark system
theme). Usage (from a builder):

    import cju_cancel_card
    css  = cju_cancel_card.CSS
    html = cju_cancel_card.render(lang, cju_cancel_card.HELP_REL[lang])
"""

KAC_URL = "https://www.airport.co.kr/jeju/"

# /help/ links as each builder writes them: the alerts pages use root-relative
# paths (cn stays on the cn. host root), the /near/ pages use absolute URLs.
HELP_REL = {
    "en": "/en/help/",
    "ja": "/ja/help/",
    "tw": "/tw/help/",
    "cn": "/help/",
    "es": "/es/help/",
}
HELP_ABS = {
    "en": "https://koreatravelbible.com/help/",
    "ja": "https://koreatravelbible.com/ja/help/",
    "tw": "https://koreatravelbible.com/tw/help/",
    "cn": "https://cn.koreatravelbible.com/help/",
    "es": "https://koreatravelbible.com/es/help/",
}

# 1-card group-chat share (2027-01-01): the four non-cn editions load the
# canvas card module, which mounts its button right under this box. The cn.
# edition stays script-free: it links the pre-rendered static PNG instead.
SHARE_SCRIPT = '<script src="/assets/ktb-onecard-share.js?v=20270101a" defer></script>'
SHARE_PNG_CN = "https://cn.koreatravelbible.com/assets/share-cards/cju-jeju-cn.png"
SHARE_LABEL_CN = "保存一图版 · 发给同行朋友"

CSS = """
.cju3{margin:0 0 14px;padding:13px 14px 12px;border:1.5px solid #f3c9b3;border-left:6px solid #d9481f;
  border-radius:16px;background:#fff7f1;color:#3a2b22;box-shadow:0 2px 10px rgba(120,60,30,.08);
  font-family:inherit;text-align:left;overflow-wrap:anywhere}
.cju3 *{box-sizing:border-box}
.cju3 .cju3-k{display:block;margin:0;font-size:10.6px;font-weight:800;letter-spacing:.08em;
  text-transform:uppercase;color:#b34a20;line-height:1.4}
.cju3 .cju3-h{display:block;margin:3px 0 10px;font-size:16.4px;line-height:1.32;font-weight:800;
  letter-spacing:-.01em;color:#7a2a10}
.cju3 .cju3-steps{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:9px}
.cju3 .cju3-steps>li{display:grid;grid-template-columns:26px minmax(0,1fr);gap:9px;align-items:start;
  margin:0;padding:0;border:0;background:none}
.cju3 .cju3-n{display:inline-flex;align-items:center;justify-content:center;width:26px;height:26px;
  margin-top:1px;border-radius:50%;background:#d9481f;color:#fff;font-size:13px;font-weight:800;
  line-height:1;font-variant-numeric:tabular-nums}
.cju3 .cju3-b{min-width:0}
.cju3 .cju3-t{display:block;font-size:13.8px;font-weight:800;line-height:1.42;color:#3a2b22}
.cju3 .cju3-x{display:block;margin:3px 0 0;padding:0;font-size:13px;line-height:1.55;color:#4a3a30}
.cju3 .cju3-a{display:inline-block;max-width:100%;margin:6px 0 0;padding:6px 11px;border-radius:999px;
  background:#fff;border:1px solid #cfe3d6;color:#14563a;font-size:12.4px;font-weight:800;
  line-height:1.35;text-decoration:none}
.cju3 .cju3-a:hover{text-decoration:underline}
.cju3-sh{margin:-4px 0 14px;padding:0}
.cju3-sha{display:inline-flex;align-items:center;gap:7px;max-width:100%;padding:9px 15px;border-radius:16px;
  border:1.5px solid #f0a984;background:#fff;color:#b3401a;font-size:13.4px;font-weight:800;
  line-height:1.4;text-decoration:none}
.cju3-sha:hover{background:#fff3ea}
@media (prefers-color-scheme:dark){
  .cju3-sha{background:#2a211c;border-color:#8a5a3d;color:#ffb893}
  .cju3-sha:hover{background:#352922}
}
@media (max-width:400px){
  .cju3{padding:12px 12px 11px}
  .cju3 .cju3-h{font-size:15.4px}
  .cju3 .cju3-t{font-size:13.4px}
  .cju3 .cju3-x{font-size:12.7px}
}
"""

# One entry per language: kicker, heading, then the three steps as
# (title, text, link-key, link-text). link-key: 'kac' | 'help' | None.
COPY = {
    "en": {
        "kicker": "Jeju Airport (CJU) · if your flight is cancelled",
        "h": "\u2708\ufe0f Jeju Airport (CJU) flight cancelled? 3 steps to get through it",
        "steps": [
            ("Check the official board and your airline's app before you leave",
             "Re-check your flight number on the Korea Airports Corporation (KAC) Jeju flight board or "
             "in your airline's app before you leave. Do not head to the airport until your flight is "
             "confirmed.",
             "kac", "KAC Jeju flight board \u2197"),
            ("Rebook \u2014 and ask for a Flight Cancellation Certificate",
             "If no alternative flight is left today, ask the airline for a Flight Cancellation "
             "Certificate (\uacb0\ud56d\ud655\uc778\uc11c). It is what you show when asking a hotel to "
             "extend your stay or waive a cancellation fee, or when you claim on travel insurance.",
             None, None),
            ("Getting into the city, and the weather",
             "A strong-wind advisory and a mid-mountain heavy-snow advisory are in effect: take care on "
             "Hallasan and mid-mountain roads. In the city, take the bus or Kakao T. Emergency numbers: "
             "119 (ambulance\u00b7fire), 112 (police), 1330 (tourist interpretation, 07:00\u201324:00).",
             "help", "Emergency help \u2014 night pharmacies, 119 \u2192"),
        ],
    },
    "ja": {
        "kicker": "済州空港（CJU）・欠航したとき",
        "h": "\u2708\ufe0f 済州空港（CJU）が欠航 \u2014 乗り切る3ステップ",
        "steps": [
            ("出発前に公式の運航ボードと航空会社アプリで確認",
             "空港へ向かう前に、韓国空港公社（KAC）の済州空港運航ボードか航空会社のアプリでご自身の"
             "便名を再確認してください。運航が確認できるまで空港へ向かわないでください。",
             "kac", "KAC 済州空港 運航ボード \u2197"),
            ("振り替えと欠航証明書の依頼",
             "当日の代替便がないときは、航空会社に欠航証明書（\uacb0\ud56d\ud655\uc778\uc11c）の発行を"
             "依頼してください。ホテルに延泊やキャンセル料の免除を相談するとき、旅行保険を請求するときに"
             "提示できます。",
             None, None),
            ("市内への移動と天気",
             "強風注意報と中山間大雪注意報が発令中です。漢拏山・中山間の道路は注意してください。市内は"
             "バスか Kakao T をご利用ください。緊急番号：119（救急・消防）、112（警察）、1330"
             "（観光通訳 07:00〜24:00）。",
             "help", "緊急時の案内（夜間の薬局・119） \u2192"),
        ],
    },
    "tw": {
        "kicker": "濟州機場（CJU）・航班取消時",
        "h": "\u2708\ufe0f 濟州機場（CJU）航班取消 \u2014 3個步驟",
        "steps": [
            ("出發前先查官方航班看板與航空公司App",
             "前往機場前，請先在韓國機場公社（KAC）濟州機場看板或航空公司App再次確認自己的航班編號。"
             "確認航班前，不要直接前往機場。",
             "kac", "KAC 濟州機場 航班看板 \u2197"),
            ("改訂航班，並索取航班取消證明",
             "當天沒有替代航班時，請向航空公司索取航班取消證明（\uacb0\ud56d\ud655\uc778\uc11c）。"
             "與飯店協商延住或免除取消費，以及申請旅遊保險理賠時都可出示。",
             None, None),
            ("前往市區與天氣注意",
             "強風注意報與中山間大雪注意報發布中：漢拏山與中山間道路請小心。市區可搭公車或 Kakao T。"
             "緊急電話：119（救護・消防）、112（警察）、1330（旅遊翻譯 07:00〜24:00）。",
             "help", "緊急求助（夜間藥局・119） \u2192"),
        ],
    },
    "cn": {
        "kicker": "济州机场（CJU）・航班取消时",
        "h": "\u2708\ufe0f 济州机场（CJU）航班取消 \u2014 3个步骤",
        "steps": [
            ("出发前先查官方航班看板与航空公司App",
             "前往机场前，请先在韩国机场公社（KAC）济州机场看板或航空公司App再次确认自己的航班号。"
             "确认航班前，不要直接前往机场。",
             "kac", "KAC 济州机场 航班看板 \u2197"),
            ("改签，并索取航班取消证明",
             "当天没有替代航班时，请向航空公司索取航班取消证明（\uacb0\ud56d\ud655\uc778\uc11c）。"
             "与酒店协商延住或免除取消费，以及申请旅游保险理赔时都可出示。",
             None, None),
            ("前往市区与天气注意",
             "强风注意报与中山间大雪注意报发布中：汉拏山与中山间道路请小心。市区可乘公交或 Kakao T、"
             "支付宝。紧急电话：119（急救・消防）、112（警察）、1330（旅游翻译 07:00〜24:00）。",
             "help", "紧急求助（夜间药店・119） \u2192"),
        ],
    },
    "es": {
        "kicker": "Aeropuerto de Jeju (CJU) · si cancelan tu vuelo",
        "h": "\u2708\ufe0f \u00bfCancelaron tu vuelo en Jeju (CJU)? 3 pasos para salir del apuro",
        "steps": [
            ("Antes de salir, mira el panel oficial y la app de tu aerolínea",
             "Comprueba otra vez tu número de vuelo en el panel de Korea Airports Corporation (KAC) "
             "del aeropuerto de Jeju o en la app de tu aerolínea antes de salir. No vayas al aeropuerto "
             "hasta que tu vuelo esté confirmado.",
             "kac", "Panel de vuelos de KAC Jeju \u2197"),
            ("Cambia el vuelo y pide el certificado de cancelación",
             "Si hoy ya no queda ningún vuelo alternativo, pide a la aerolínea un certificado de "
             "cancelación de vuelo (\uacb0\ud56d\ud655\uc778\uc11c). Lo puedes mostrar al pedir al hotel "
             "una noche más o que te perdonen la penalización, o al reclamar al seguro de viaje.",
             None, None),
            ("Ir a la ciudad y el tiempo",
             "Hay aviso de viento fuerte y aviso de nevadas fuertes en la media montaña: precaución en "
             "las carreteras del Hallasan y de la media montaña. En la ciudad, usa el autobús o Kakao T. "
             "Emergencias: 119 (ambulancia\u00b7bomberos), 112 (policía), 1330 (interpretación "
             "turística, 07:00\u201324:00).",
             "help", "Ayuda de emergencia \u2014 farmacias nocturnas, 119 \u2192"),
        ],
    },
}


def _e(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


def render(lang, help_href, kac_url=KAC_URL):
    """The 3-step card as one <section> — top of the page, above the alert rows."""
    c = COPY[lang]
    items = []
    for i, (t, x, link, lt) in enumerate(c["steps"], 1):
        anchor = ""
        if link == "kac":
            anchor = ('<a class="cju3-a" href="%s" rel="noopener">%s</a>'
                      % (_e(kac_url), _e(lt)))
        elif link == "help":
            anchor = ('<a class="cju3-a" href="%s">%s</a>'
                      % (_e(help_href), _e(lt)))
        items.append(
            '<li><span class="cju3-n" aria-hidden="true">%d</span>'
            '<div class="cju3-b"><span class="cju3-t">%s</span>'
            '<p class="cju3-x">%s</p>%s</div></li>' % (i, _e(t), _e(x), anchor))
    if lang == "cn":
        tail = ('<p class="cju3-sh"><a class="cju3-sha" href="%s" download="cju-jeju-cn.png">'
                '<span aria-hidden="true">\U0001F5BC\uFE0F</span> %s</a></p>'
                % (_e(SHARE_PNG_CN), _e(SHARE_LABEL_CN)))
    else:
        tail = SHARE_SCRIPT
    return (
        '<section class="cju3" id="cju-cancel-3step" aria-labelledby="cju3-h">'
        '<span class="cju3-k">%s</span>'
        '<h2 class="cju3-h" id="cju3-h">%s</h2>'
        '<ol class="cju3-steps">%s</ol>'
        '</section>%s' % (_e(c["kicker"]), _e(c["h"]), "".join(items), tail))
