#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the /help/ pages — 深夜药局 · 外語診所 · 緊急安心 카드 (5 languages).

  en/help/index.html   canonical https://koreatravelbible.com/en/help/
  ja/help/index.html   canonical https://koreatravelbible.com/ja/help/
  tw/help/index.html   canonical https://koreatravelbible.com/tw/help/
  es/help/index.html   canonical https://koreatravelbible.com/es/help/
  cn/help/index.html   canonical https://cn.koreatravelbible.com/help/ (cn. host)
  help/index.html      noindex meta-refresh to /en/help/ (like /alerts/)

Static, script-free (JSON-LD only). Content sources (all HTTP 200 verified 2026-12-31):
  Seoul public night pharmacies — news.seoul.go.kr/welfare/archives/567003
  Busan public night pharmacies — busan.go.kr news/snsbusan04 (dataNo=72417)
  Jeju 2026 public night pharmacies — jeju.go.kr/safe/healthCare/healthCareInfo/nightPharmacy.htm
  HOLIDAY/late-night pharmacy search — pharm114.or.kr
  Emergency numbers, 1330 and the international clinics — VISITKOREA 「Emergency Situations」
    (vcontsId=140042, updated 11 Sep 2026); Hanyang University Medical Center (hyumc.com),
    Jeju National University Hospital (medicalkorea.or.kr).
  1330 hours — KTO 관광데이터랩 meta (365 days 07:00–24:00 KST) — not described as 24h.
Advisory from 해피 (2026-12-31): 112 police / 119 ambulance-fire (110·120 belong to other
countries), 救急外来 / 急诊 / 急診 (not 緊急室 / 应急室), 薬局 vs ドラッグストア, no medical
verdicts or guarantee wording.

Run:  python3 scripts/build_help_pages.py
"""
from __future__ import annotations

import re
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://koreatravelbible.com"
CN = "https://cn.koreatravelbible.com"
CHECKED = "2026-12-31"

LANGS = ("en", "ja", "tw", "cn", "es")
HTML_LANG = {"en": "en", "ja": "ja", "tw": "zh-Hant", "cn": "zh-CN", "es": "es"}
LOCALE = {"en": "en_US", "ja": "ja_JP", "tw": "zh_TW", "cn": "zh_CN", "es": "es_ES"}
CANON = {"en": BASE + "/en/help/", "ja": BASE + "/ja/help/", "tw": BASE + "/tw/help/",
         "es": BASE + "/es/help/", "cn": CN + "/help/"}
HREFLANG = [
    ("en", BASE + "/en/help/"),
    ("ja", BASE + "/ja/help/"),
    ("zh-Hant", BASE + "/tw/help/"),
    ("zh-Hans", CN + "/help/"),
    ("es", BASE + "/es/help/"),
    ("x-default", BASE + "/en/help/"),
]
LANG_LINK = {"en": BASE + "/en/help/", "ja": BASE + "/ja/help/", "tw": BASE + "/tw/help/",
             "es": BASE + "/es/help/", "cn": CN + "/help/"}
LANG_LABEL = {"en": "English", "ja": "日本語", "tw": "繁體中文", "es": "Español", "cn": "简体中文"}
ALERTS_LINK = {"en": "/en/alerts/", "ja": "/ja/alerts/", "tw": "/tw/alerts/", "es": "/es/alerts/", "cn": "/alerts/"}
CHANGELOG_LINK = {"en": "/changelog/", "ja": "/ja/changelog/", "tw": "/tw/changelog/", "es": "/es/changelog/", "cn": "/changelog/"}
OPEN_TODAY_LINK = {"en": "/open-today/", "ja": "/ja/open-today/", "tw": "/tw/open-today/", "es": "/es/open-today/", "cn": "/open-today/"}

# ---- checked data (all from official pages, re-read 2026-12-31) ----
SEOUL_PHARMACIES = [
    ("대풍약국 Daepung", "Myeongdong · Jung-gu", "중구 동호로11길 43", "02-2252-3944", "22:00–01:00", "Mon · Sat · Sun"),
    ("셀약국 Cell", "Hongdae · Mapo-gu", "마포구 양화로72 118호", "02-337-7959", "22:00–01:00", "Daily"),
    ("새인선약국 Saeinseon", "Seongsu · Seongdong-gu", "성동구 광나루로11길 41-1", "02-466-4159", "22:00–01:00", "Daily"),
]
JEJU_PHARMACIES = [
    ("현재약국 Hyeonjae", "한림읍 한림로 650", "064-796-9333", "20:00–23:00", "Sun closed"),
    ("영재약국 Yeongjae", "조천읍 신북로 510-1", "064-783-1959", "20:00–23:00", "Sun closed"),
    ("세화약국 Sehwa", "구좌읍 세화10길 1", "064-784-8442", "20:00–23:00", "Sat closed · Sun open"),
    ("국민약국 Gukmin", "천제연로 209 (중문동)", "064-738-8575", "21:00–24:00", "Sun closed"),
    ("시계탑약국 Sigyetap", "대정읍 신영로 115", "064-794-1763", "20:00–23:00", "Sun closed"),
    ("태양약국 Taeyang", "성산읍 고성오조로 67", "064-784-7817", "20:00–23:00", "Sat closed · Sun open"),
]
# VISITKOREA 「Emergency Situations」 (updated 2026-09-11) + Hanyang + Jeju National Univ.
CLINICS = [
    ("Seoul National University Hospital", "101 Daehak-ro, Jongno-gu, Seoul", "+82-2-2072-0505",
     "English, Chinese, Russian, Arabic, Mongolian", "Mon–Fri 09:00–17:30", "https://snuh.org/global/en/find/findDeptView.do?dp_code=IHC&hsp_cd=1"),
    ("Severance Hospital (Sinchon)", "50-1 Yonsei-ro, Seodaemun-gu, Seoul", "+82-2-2228-5800",
     "English, Japanese, Chinese, Russian, Arabic", "Mon–Fri 08:30–17:30", None),
    ("Seoul Asan Medical Center", "88 Olympic-ro 43-gil, Songpa-gu, Seoul", "+82-2-3010-5001",
     "English (also Chinese, Russian, Arabic, Mongolian, Vietnamese)", "Mon–Fri 08:30–17:30", None),
    ("Samsung Medical Center", "81 Irwon-ro, Gangnam-gu, Seoul", "+82-2-3410-0200",
     "English, Chinese, Mongolian, Arabic", "Mon–Fri 08:00–17:00", None),
    ("Catholic Univ. of Korea Seoul St. Mary's Hospital", "222 Banpo-daero, Seocho-gu, Seoul", "+82-2-2258-5745",
     "English, Japanese, Chinese, Russian, Arabic", "Mon–Fri 08:30–17:00", None),
    ("Korea University Medical Center (Anam)", "73 Goryeodae-ro, Seongbuk-gu, Seoul", "+82-2-920-5677",
     "English (also Russian, Mongolian, Arabic)", "Mon–Fri 08:30–17:30", None),
    ("Kyung Hee University Medical Center", "23 Kyungheedae-ro, Dongdaemun-gu, Seoul", "+82-2-958-9644",
     "English, Japanese, Chinese, Russian", "Mon–Fri 08:30–12:00, 13:30–16:30", None),
    ("Hanyang University Medical Center (Seongsu)", "222-1 Wangsimni-ro, Seongdong-gu, Seoul", "+82-2-2290-9553",
     "English", "Mon–Fri 08:30–17:30", "https://seoul.hyumc.com/eng/conts/105004001000000.do"),
    ("Inje University Paik Hospital (Haeundae, Busan)", "875 Haeun-daero, Haeundae-gu, Busan", "+82-51-797-0566",
     "English, Japanese, Chinese, Russian", "Mon–Fri 08:30–17:00", "https://www.paik.ac.kr/haeundae_eng/user/contents/view.do?menuNo=600021"),
    ("Inha University Hospital (Incheon)", "27 Inhang-ro, Jung-gu, Incheon", "+82-32-890-2080",
     "English, Chinese", "Mon–Fri 08:30–12:00, 13:00–16:30", None),
    ("Gachon University Gil Medical Center (Incheon)", "21 Namdong-daero 774beon-gil, Namdong-gu, Incheon", "+82-32-460-3213",
     "English, Mongolian", "Mon–Fri 08:00–17:00", None),
    ("Kyungpook National University Hospital (Daegu)", "130 Dongdeok-ro, Jung-gu, Daegu", "+82-53-200-6114",
     "English", "Mon–Fri 08:30–17:30", None),
    ("Jeju National University Hospital (Jeju)", "15 Aran 13-gil, Jeju-si, Jeju", "+82-64-717-1942",
     "English, Chinese, Japanese (interpretation)", "Call to confirm", "https://www.medicalkorea.or.kr/en/mostvisitedmedicalinstitutions/view?medicalProviderNo=57&curPage=10"),
]

L = {}

L["en"] = dict(
    title="Night pharmacies, clinics and 119 — Korea after 10 PM",
    desc="Late-night public pharmacies, foreign-language clinics and 112 / 119 in Korea, in one card: Korean phrases to show, call before you go. Checked 2026-12-31.",
    h1="Open this when you feel unwell or stuck after 10 PM",
    lead="Start from your situation — no panic needed. This page is general travel information, not a medical diagnosis.",
    stamp="Korea Travel Bible · Checked 2026-12-31 KST · free, no sign-up",
    call_h="Call now — the numbers in Korea",
    n119="Ambulance · fire · urgent medical",
    n112="Police · lost · threat",
    num_warn="Warning: 110 and 120 are other countries' numbers (Japan, China and Taiwan use 110 for police; China uses 120 for an ambulance). In Korea police is 112 and ambulance and fire are 119.",
    aux_h="Other numbers",
    aux_rows=[
        ("1330", "Korea Travel Helpline — interpretation and travel help, +82-2-1330. KTO lists its hours as 07:00–24:00 KST (it may change); it is not an emergency line — at night call 119 or 112 first."),
        ("1339", "Infectious-disease hotline (KDCA) only — not general medical advice."),
        ("+82-2-182", "LOST112 lost-and-found centre (lost112.go.kr)."),
    ],
    sit_h="Start from your situation",
    sit=[
        ("Mild — headache, cold, indigestion",
         "A 24-hour convenience store sells 안전상비의약품 (the 13 safe OTC items: cold medicine, painkillers, digestive medicine and more). Sales to under-12s are restricted and stock differs by shop. If it is not on the shelf, go to a night pharmacy below."),
        ("Moderate — high fever, severe pain, injury",
         "Go to a hospital emergency room (Korean sign: 응급실) or wait for a foreign-language clinic below the next morning. Emergency rooms treat first and bill afterwards."),
        ("Urgent — trouble breathing, unconscious, heavy bleeding",
         "Call 119 now. Say your address, or show the Korean address line you wrote down. English interpretation is available on request."),
    ],
    pharm_h="Night pharmacies (공공심야약국) — call before you go",
    pharm_intro="Public late-night pharmacies keep a pharmacist on duty after 22:00. Opening days change and a shop can close early — call first. On the door look for the Korean word 약국 (pharmacy). Convenience stores and Olive Young are not pharmacies (a drugstore is not a 薬局 / yakguk); prescription medicine needs a pharmacy.",
    pharm_seoul_h="Seoul — 39 public night pharmacies, 22:00–01:00 (Seoul Metropolitan Government)",
    pharm_seoul_intro="Three near the tourist areas (address, phone, hours and days from the city list):",
    pharm_busan_h="Busan — 18 public night pharmacies (21:00–24:00 or 22:00–01:00)",
    pharm_busan_intro="Haeundae: 365 하나약국 — 달맞이길 30, 포디움동 2013–2014호 · 051-741-2301 · 21:00–24:00. The city notice (14 Feb 2026) lists all 18 and says to call before visiting.",
    pharm_jeju_h="Jeju — 6 designated public night pharmacies for 2026 (all in 읍·면, not downtown)",
    pharm_jeju_intro="From the Jeju provincial list (default closing day Sunday; 세화 and 태양 open Sunday closed Saturday):",
    pharm_other_h="Any other area",
    pharm_other="Find a pharmacy open late or on a holiday at pharm114.or.kr (Holiday Pharmacy, Korean) or ask at your hotel front desk; 1330 can interpret for you. Convenience stores carry only the safe OTC list.",
    th_pharm=["Pharmacy", "Area", "Address (Korean)", "Phone", "Hours", "Days"],
    th_jeju=["Pharmacy", "Address (Korean)", "Phone", "Hours", "Closed"],
    th_clinic=["Hospital", "Address", "Phone", "Languages", "Outpatient hours"],
    link_seoul="Seoul Metropolitan Government — public night pharmacies (Korean) ↗",
    link_busan="Busan Metropolitan City — public night pharmacies notice (Korean) ↗",
    link_jeju="Jeju Province — 2026 public night pharmacies (Korean) ↗",
    link_pharm114="pharm114.or.kr — holiday / late-night pharmacy search (Korean) ↗",
    clin_h="Foreign-language clinics and hospitals",
    clin_intro="International Health Care Centers at large hospitals offer interpretation from booking to follow-up. Outpatient hours are weekdays only — closed weekends and public holidays. Call first to confirm the language you need and the hours. For an emergency at night, go to the emergency room or call 119 — do not wait for clinic hours.",
    clin_source="Source: VISITKOREA 「Emergency Situations」 (updated 11 Sep 2026) and the hospitals' own pages — checked 2026-12-31.",
    clin_note="Seoul National University Hospital's International Healthcare Center also lists an emergency contact, +82-10-8831-2890 (VISITKOREA).",
    card_h="Show this card — Korean in large type",
    card_pharm_cap="At the pharmacy — point to one line",
    card_pharm=["열이 나요", "배가 아파요", "목이 아파요", "알레르기가 있어요", "복용 중인 약이 있어요"],
    card_pay_cap="At the cashier or for travel-insurance papers",
    card_pay=["진료비 영수증과 진단서(소견서) 부탁드립니다."],
    card_sign_cap="Signs to look for",
    card_sign=["약국", "응급실"],
    card_note="No text entry on this page: nothing you type leaves your phone because nothing is sent.",
    lost_h="Lost, stolen or in trouble",
    lost_p="Call 112 (police) or go to the nearest police station (파출소). Lost property: LOST112, +82-2-182, lost112.go.kr. Freeze bank cards in your banking app, then report your passport to the police and contact your embassy for an emergency travel document.",
    cost_h="Cost and insurance papers",
    cost_p="Short-term visitors are not covered by Korea's National Health Insurance: hospitals charge general (non-covered) rates and you pay at the desk. Ask for an itemised receipt (진료비 영수증) and a medical certificate or opinion (진단서 / 소견서) for your travel-insurance claim. A hospital emergency visit is not free.",
    foot_disc="General travel information only — not medical diagnosis, treatment or prescription, and not an official government source. Opening days and supported languages can change: call before you go. When this page and the operator differ, the operator is right.",
    foot_links=["Today's alerts", "Change log", "Open today"],
    other_lang="Other languages",
    home_label="Korea Travel Bible",
    checked_label="Checked",
)

L["ja"] = dict(
    title="夜10時以降に体調不良 — 深夜薬局・外国語診療・119",
    desc="夜10時以降に困ったときの1枚ガイド。韓国の公共深夜薬局、外国語対応の病院、112・119の電話番号、そのまま見せる韓国語カード。2026-12-31確認。",
    h1="夜10時以降に体調不良やトラブルが起きた時の1枚ガイド",
    lead="今の状況から選ぶだけで大丈夫です。このページは一般的な旅行情報で、診断や治療の指示ではありません。",
    stamp="Korea Travel Bible · 2026-12-31 KST確認 · 無料・登録不要",
    call_h="まず電話 — 韓国の緊急番号",
    n119="救急・火災・急な病気",
    n112="警察・紛失・危険",
    num_warn="注意：110・120は海外の番号です（日本・中国・台湾の警察は110、中国の救急車は120）。韓国では警察が112、救急車と消防が119です。",
    aux_h="その他の番号",
    aux_rows=[
        ("1330", "韓国観光公社 1330 観光通訳案内（+82-2-1330）。公式資料の営業時間は07:00〜24:00 KST（変更の可能性あり）で、24時間・緊急用ではありません。夜間の緊急時はまず119・112へ。"),
        ("1339", "感染症相談ホットライン（疾病管理庁）専用 — 一般の医療相談ではありません。"),
        ("+82-2-182", "LOST112 遺失物センター（lost112.go.kr）。"),
    ],
    sit_h="今の状況から選ぶ",
    sit=[
        ("軽い — 頭痛・風邪・消化不良",
         "24時間のコンビニで안전상비의약품（安全常備医薬品13種：風邪薬・鎮痛剤・胃腸薬など）を買えます。12歳未満は販売制限があり、在庫は店ごとに違います。棚になければ下の深夜薬局へ。"),
        ("中くらい — 高熱・強い痛み・けが",
         "病院の救急外来（韓国語の看板：응급실）へ。または翌朝に下の外国語対応クリニックへ。救急外来は治療後に会計します。"),
        ("緊急 — 息苦しい・意識がない・ひどい出血",
         "今すぐ119へ。住所を伝えるか、下に書いた韓国語の住所を見せてください。英語の通訳も依頼できます。"),
    ],
    pharm_h="深夜薬局（공공심야약국）— 行く前に電話を",
    pharm_intro="公共深夜薬局は22:00以降も薬剤師がいます。営業日は変わることがあり、早く閉まる店もあるので、まず電話で確認を。店の看板の韓国語「약국（ヤックク）」が目印です。コンビニやオリーブヤングは薬局ではありません（ドラッグストア≠薬局）。処方薬は薬局で。",
    pharm_seoul_h="ソウル — 公共深夜薬局39か所、22:00〜01:00（ソウル特別市）",
    pharm_seoul_intro="観光地の近くの3か所（住所・電話・時間・営業日は市の一覧どおり）：",
    pharm_busan_h="釜山 — 公共深夜薬局18か所（21:00〜24:00 または 22:00〜01:00）",
    pharm_busan_intro="海雲台：365 하나약국 — 달맞이길 30, 포디움동 2013–2014호 · 051-741-2301 · 21:00〜24:00。市の告知（2026年2月14日）に18か所の一覧があり、訪問前の電話確認を求めています。",
    pharm_jeju_h="済州 — 2026年 指定公共深夜薬局6か所（中心部ではなく邑・面）",
    pharm_jeju_intro="済州道の一覧より（定休は日曜。세화・태양は日曜営業・土曜休み）：",
    pharm_other_h="その他の地域",
    pharm_other="遅くまで・休日に開いている薬局は pharm114.or.kr（휴일지킴이약국、韓国語）で探すか、ホテルのフロントに聞いてください。1330で通訳できます。コンビニは安全常備医薬品のみです。",
    th_pharm=["薬局", "地域", "住所（韓国語）", "電話", "時間", "営業日"],
    th_jeju=["薬局", "住所（韓国語）", "電話", "時間", "休み"],
    th_clinic=["病院", "住所", "電話", "対応言語", "外来時間"],
    link_seoul="ソウル特別市 — 公共深夜薬局（韓国語）↗",
    link_busan="釜山広域市 — 公共深夜薬局の告知（韓国語）↗",
    link_jeju="済州特別自治道 — 2026年 公共深夜薬局（韓国語）↗",
    link_pharm114="pharm114.or.kr — 休日・深夜薬局検索（韓国語）↗",
    clin_h="外国語対応のクリニック・病院",
    clin_intro="大病院の国際診療センターは、予約から診療後のフォローまで通訳が付きます。外来は平日のみ（土日・祝日休み）。必要な言語と時間を電話で確認してください。夜間の急な症状は救急外来か119へ — 外来の時間を待たないでください。",
    clin_source="出典：VISITKOREA「Emergency Situations」（2026年9月11日更新）と各病院の公式ページ — 2026-12-31確認。",
    clin_note="ソウル大学病院 国際診療センターは救急連絡先 +82-10-8831-2890 も案内しています（VISITKOREA）。",
    card_h="そのまま見せるカード — 韓国語の大きな文字",
    card_pharm_cap="薬局で — 1行を指さす",
    card_pharm=["열이 나요", "배가 아파요", "목이 아파요", "알레르기가 있어요", "복용 중인 약이 있어요"],
    card_pay_cap="会計・旅行保険の書類用",
    card_pay=["진료비 영수증과 진단서(소견서) 부탁드립니다."],
    card_sign_cap="探す看板の言葉",
    card_sign=["약국", "응급실"],
    card_note="入力欄はありません。何も送信しないので、入力した文字が外に出ることもありません。",
    lost_h="紛失・盗難・トラブル",
    lost_p="112（警察）へ電話、または最寄りの交番（파출소）へ。遺失物は LOST112（+82-2-182、lost112.go.kr）。銀行のカードはアプリで停止し、パスポートは警察に紛失届を出して大使館・領事館に緊急渡航文書を相談してください。",
    cost_h="費用と保険の書類",
    cost_p="短期旅行者は韓国の国民健康保険の対象外です。病院では一般（非給付）料金になり、窓口で支払います。旅行保険の請求用に、明細付きの領収書（진료비 영수증）と診断書または所見書（진단서 / 소견서）をもらってください。救急外来も無料ではありません。",
    guide_h="韓国のあかすり（セシン）の入り方",
    guide_p="銭湯・サウナで垢すりを頼むときの流れと注意、指さし韓国語。",
    guide_link_text="セシンガイドを見る →",
    guide_url="/ja/guide/seshin/",
    foot_disc="一般的な旅行情報であり、診断・治療・処方ではありません。公式の政府情報でもありません。営業日や対応言語は変わることがあるので、行く前に電話で確認してください。このページと施設の案内が違う場合は施設の案内が正しいです。",
    foot_links=["今日のアラート", "変更履歴", "今日の営業"],
    other_lang="他の言語",
    home_label="Korea Travel Bible",
    checked_label="確認",
)

L["tw"] = dict(
    title="晚上10點後不適 — 深夜藥局·外語診所·119",
    desc="晚上10點後身體不適或遇突發狀況時先看這頁：韓國公共深夜藥局、外語診所、112與119，以及可直接出示的韓語字卡。2026-12-31核對。",
    h1="晚上10點後身體不適或遇到突發狀況時先看這頁",
    lead="依情況點選即可，不用慌。本頁是一般旅遊資訊，不是診斷或治療指示。",
    stamp="Korea Travel Bible · 2026-12-31 KST 核對 · 免費、免註冊",
    call_h="先打電話 — 韓國的緊急號碼",
    n119="救護車·消防·緊急醫療",
    n112="警察·遺失·危險",
    num_warn="注意：110、120是其他國家的號碼（日本、中國、台灣的警察是110，中國的救護車是120）。韓國警察是112，救護車與消防是119。",
    aux_h="其他號碼",
    aux_rows=[
        ("1330", "韓國觀光公社 1330 觀光通譯案內（+82-2-1330）。官方資料的服務時間為07:00–24:00 KST（可能變動），不是24小時、也不是緊急專線；深夜緊急請先打119或112。"),
        ("1339", "傳染病諮詢專線（疾病管理廳）專用 — 不是一般醫療諮詢。"),
        ("+82-2-182", "LOST112 遺失物中心（lost112.go.kr）。"),
    ],
    sit_h="依你的情況選擇",
    sit=[
        ("輕微 — 頭痛、感冒、消化不良",
         "24小時便利商店販售안전상비의약품（安全常備醫藥品13種：感冒藥、止痛藥、腸胃藥等）。未滿12歲購買受限，各店庫存不同。架上沒有就往下找深夜藥局。"),
        ("中等 — 高燒、劇痛、受傷",
         "到醫院急診（韓文招牌：응급실），或等隔天早上到下方的外語診所。急診先治療、後結帳。"),
        ("緊急 — 呼吸困難、意識不清、大量出血",
         "立刻打119。說出地址，或出示下方寫下的韓文地址。可要求英語通譯。"),
    ],
    pharm_h="深夜藥局（공공심야약국）— 出發前先打電話",
    pharm_intro="公共深夜藥局在22:00後仍有藥師值班。營業日會變動，也可能提早打烊，出發前請先電話確認。看招牌上的韓文「약국」就是藥局。便利商店和Olive Young不是藥局（藥妝店≠藥局）；處方藥要到藥局。",
    pharm_seoul_h="首爾 — 公共深夜藥局39處，22:00–01:00（首爾特別市）",
    pharm_seoul_intro="觀光區附近3處（地址、電話、時間、營業日依市府公告）：",
    pharm_busan_h="釜山 — 公共深夜藥局18處（21:00–24:00 或 22:00–01:00）",
    pharm_busan_intro="海雲台：365 하나약국 — 달맞이길 30, 포디움동 2013–2014호 · 051-741-2301 · 21:00–24:00。市府公告（2026年2月14日）列出全部18處，並提醒出發前先電話確認。",
    pharm_jeju_h="濟州 — 2026年指定公共深夜藥局6處（都在邑·面，不在市中心）",
    pharm_jeju_intro="依濟州道公告（基本公休日為週日；세화、태양週日營業、週六公休）：",
    pharm_other_h="其他地區",
    pharm_other="要查深夜或假日營業的藥局，可上 pharm114.or.kr（휴일지킴이약국，韓文）或詢問飯店櫃台；1330可協助通譯。便利商店只有安全常備醫藥品。",
    th_pharm=["藥局", "地區", "地址（韓文）", "電話", "時間", "營業日"],
    th_jeju=["藥局", "地址（韓文）", "電話", "時間", "公休"],
    th_clinic=["醫院", "地址", "電話", "語言", "門診時間"],
    link_seoul="首爾特別市 — 公共深夜藥局（韓文）↗",
    link_busan="釜山廣域市 — 公共深夜藥局公告（韓文）↗",
    link_jeju="濟州特別自治道 — 2026年公共深夜藥局（韓文）↗",
    link_pharm114="pharm114.or.kr — 休假日·深夜藥局查詢（韓文）↗",
    clin_h="外語診所與醫院",
    clin_intro="大型醫院的國際醫療中心從預約到回診都有通譯協助。門診僅平日（週末與公眾假期休診），請先電話確認需要的語言與時間。夜間緊急請到急診或打119 — 不要等門診時間。",
    clin_source="來源：VISITKOREA「Emergency Situations」（2026-09-11更新）與各醫院官網 — 2026-12-31核對。",
    clin_note="首爾大學醫院國際醫療中心也提供緊急聯絡 +82-10-8831-2890（VISITKOREA）。",
    card_h="直接出示這張卡 — 韓文大字",
    card_pharm_cap="在藥局 — 指其中一行",
    card_pharm=["열이 나요", "배가 아파요", "목이 아파요", "알레르기가 있어요", "복용 중인 약이 있어요"],
    card_pay_cap="結帳或旅行保險文件用",
    card_pay=["진료비 영수증과 진단서(소견서) 부탁드립니다."],
    card_sign_cap="要找的招牌字",
    card_sign=["약국", "응급실"],
    card_note="本頁沒有輸入欄：不送出任何資料，什麼都不會離開你的手機。",
    lost_h="遺失、遭竊或遇到麻煩",
    lost_p="打112（警察）或到最近的派出所（파출소）。遺失物：LOST112，+82-2-182，lost112.go.kr。先在銀行App停卡，護照遺失請向警方報案並聯繫駐韓代表處申請緊急旅行文件。",
    cost_h="費用與保險文件",
    cost_p="短期旅客不適用韓國國民健康保險：醫院以一般（非給付）費率收費，在櫃檯付款。請索取明細收據（진료비 영수증）與診斷書或意見書（진단서 / 소견서）以供旅遊保險理賠。急診也不是免費。",
    guide_h="藥局怎麼用 — 症狀韓文卡・營業時間・退稅",
    guide_p="白天想自己走進藥局買藥（不是深夜、也不是急診）：感冒、頭痛、腸胃、OK繃、水泡貼的韓文指向卡，以及 Olive Young 退稅。",
    guide_link_text="韓國藥局使用指南 →",
    guide_url="/tw/guide/pharmacy/",
    foot_disc="僅為一般旅遊資訊，不是醫療診斷、治療或處方，也不是政府官方資料。營業日與支援語言可能變動，出發前請電話確認。本頁與院所公告不同時，以院所為準。",
    foot_links=["今日警示", "變更紀錄", "今日營業"],
    other_lang="其他語言",
    home_label="Korea Travel Bible",
    checked_label="核對",
)

L["cn"] = dict(
    title="晚上10点后不适 — 深夜药店·外语诊所·119",
    desc="晚上10点后身体不适或遇到突发状况时先看这页：韩国公共深夜药店、外语诊所、112与119，以及可直接出示的韩语字卡。2026-12-31核对。",
    h1="晚上10点后身体不适或遇到突发状况时先看这页",
    lead="按情况点选即可，不必慌。本页是一般旅行信息，不是诊断或治疗指示。",
    stamp="首尔攻略（Korea Travel Bible）· 2026-12-31 KST 核对 · 免费、免注册",
    call_h="先打电话 — 韩国的紧急号码",
    n119="救护车·消防·紧急医疗",
    n112="警察·遗失·危险",
    num_warn="注意：110、120是其他国家的号码（日本、中国、台湾的警察是110，中国的救护车是120）。韩国警察是112，救护车和消防是119。",
    aux_h="其他号码",
    aux_rows=[
        ("1330", "韩国观光公社 1330 观光翻译咨询（+82-2-1330）。官方资料的服务时间为07:00–24:00 KST（可能变动），不是24小时、也不是紧急专线；夜间紧急请先打119或112。"),
        ("1339", "传染病咨询专线（疾病管理厅）专用 — 不是一般医疗咨询。"),
        ("+82-2-182", "LOST112 失物中心（lost112.go.kr）。"),
    ],
    sit_h="按你的情况选择",
    sit=[
        ("轻微 — 头痛、感冒、消化不良",
         "24小时便利店出售안전상비의약품（安全常备医药品13种：感冒药、止痛药、肠胃药等）。未满12岁购买受限，各店库存不同。架上没有就往下找深夜药店。"),
        ("中等 — 高烧、剧痛、受伤",
         "到医院急诊（韩文招牌：응급실），或等次日上午到下方的外语诊所。急诊先治疗后结账。"),
        ("紧急 — 呼吸困难、意识不清、大量出血",
         "立刻打119。说出地址，或出示下方写下的韩文地址。可要求英语翻译。"),
    ],
    pharm_h="深夜药店（공공심야약국）— 出发前先打电话",
    pharm_intro="公共深夜药店在22:00后仍有药师值班。营业日会变动，也可能提前关门，出发前请先电话确认。看招牌上的韩文「약국」就是药店。便利店和Olive Young不是药店（药妆店≠药店）；处方药要到药店。",
    pharm_seoul_h="首尔 — 公共深夜药店39处，22:00–01:00（首尔特别市）",
    pharm_seoul_intro="观光区附近3处（地址、电话、时间、营业日依市政府公告）：",
    pharm_busan_h="釜山 — 公共深夜药店18处（21:00–24:00 或 22:00–01:00）",
    pharm_busan_intro="海云台：365 하나약국 — 달맞이길 30, 포디움동 2013–2014호 · 051-741-2301 · 21:00–24:00。市政府公告（2026年2月14日）列出全部18处，并提醒出发前先电话确认。",
    pharm_jeju_h="济州 — 2026年指定公共深夜药店6处（都在邑·面，不在市中心）",
    pharm_jeju_intro="依济州道公告（基本公休为周日；세화、태양周日营业、周六公休）：",
    pharm_other_h="其他地区",
    pharm_other="要查深夜或假日营业的药店，可上 pharm114.or.kr（휴일지킴이약국，韩文）或询问酒店前台；1330可协助翻译。便利店只有安全常备医药品。",
    th_pharm=["药店", "地区", "地址（韩文）", "电话", "时间", "营业日"],
    th_jeju=["药店", "地址（韩文）", "电话", "时间", "公休"],
    th_clinic=["医院", "地址", "电话", "语言", "门诊时间"],
    link_seoul="首尔特别市 — 公共深夜药店（韩文）↗",
    link_busan="釜山广域市 — 公共深夜药店公告（韩文）↗",
    link_jeju="济州特别自治道 — 2026年公共深夜药店（韩文）↗",
    link_pharm114="pharm114.or.kr — 休假日·深夜药店查询（韩文）↗",
    clin_h="外语诊所与医院",
    clin_intro="大型医院的国际医疗中心从预约到复诊都有翻译协助。门诊仅工作日（周末与公众假期休诊），请先电话确认需要的语言与时间。夜间紧急请到急诊或打119 — 不要等门诊时间。",
    clin_source="来源：VISITKOREA「Emergency Situations」（2026-09-11更新）与各医院官网 — 2026-12-31核对。",
    clin_note="首尔大学医院国际医疗中心也提供紧急联络 +82-10-8831-2890（VISITKOREA）。",
    card_h="直接出示这张卡 — 韩文大字",
    card_pharm_cap="在药店 — 指其中一行",
    card_pharm=["열이 나요", "배가 아파요", "목이 아파요", "알레르기가 있어요", "복용 중인 약이 있어요"],
    card_pay_cap="结账或旅行保险文件用",
    card_pay=["진료비 영수증과 진단서(소견서) 부탁드립니다."],
    card_sign_cap="要找的招牌字",
    card_sign=["약국", "응급실"],
    card_note="本页没有输入栏：不送出任何数据，什么都不会离开你的手机。",
    lost_h="遗失、被盗或遇到麻烦",
    lost_p="打112（警察）或到最近的派出所（파출소）。失物：LOST112，+82-2-182，lost112.go.kr。先在银行App停卡，护照丢失请向警方报案并联系中国驻韩使领馆申请紧急旅行证件。",
    cost_h="费用与保险文件",
    cost_p="短期旅客不适用韩国国民健康保险：医院按一般（非给付）费率收费，在柜台付款。请索取明细收据（진료비 영수증）与诊断书或意见书（진단서 / 소견서）供旅行保险理赔。急诊也不免费。",
    guide_h="药店怎么用 — 症状韩文卡、营业时间、退税",
    guide_p="白天想自己走进药店买药（不是深夜、也不是急诊）：感冒、头痛、肠胃、创可贴、水泡贴的韩文指向卡，以及 Olive Young 退税。",
    guide_link_text="韩国药店使用指南 →",
    guide_url="https://cn.koreatravelbible.com/guide/pharmacy/",
    foot_disc="仅为一般旅行信息，不是医疗诊断、治疗或处方，也不是政府官方资料。营业日与支持语言可能变动，出发前请电话确认。本页与机构公告不同时，以机构为准。",
    foot_links=["今日警报", "变更记录", "今日营业"],
    other_lang="其他语言",
    home_label="首尔攻略（Korea Travel Bible）",
    checked_label="核对",
)

L["es"] = dict(
    title="Malestar de noche en Corea — farmacias, clínicas, 119",
    desc="Farmacias públicas nocturnas, clínicas con atención en varios idiomas y 112 / 119 en Corea: tarjeta con frases en coreano. Comprobado 2026-12-31.",
    h1="Abre esta página si te sientes mal o atascado después de las 22:00",
    lead="Empieza por tu situación: no hace falta entrar en pánico. Es información general de viaje, no un diagnóstico médico.",
    stamp="Korea Travel Bible · comprobado 2026-12-31 KST · gratis, sin registro",
    call_h="Llama ahora — los números en Corea",
    n119="Ambulancia · bomberos · urgencia médica",
    n112="Policía · pérdida · amenaza",
    num_warn="Aviso: 110 y 120 son números de otros países (en Japón, China y Taiwán la policía es 110; en China la ambulancia es 120). En Corea la policía es 112 y ambulancia y bomberos son 119.",
    aux_h="Otros números",
    aux_rows=[
        ("1330", "Korea Travel Helpline — interpretación y ayuda al viajero, +82-2-1330. La KTO indica un horario de 07:00 a 24:00 KST (puede cambiar); no es una línea de emergencia: de noche llama primero al 119 o al 112."),
        ("1339", "Solo línea de enfermedades infecciosas (KDCA), no asesoría médica general."),
        ("+82-2-182", "Centro de objetos perdidos LOST112 (lost112.go.kr)."),
    ],
    sit_h="Empieza por tu situación",
    sit=[
        ("Leve — dolor de cabeza, resfriado, indigestión",
         "Una tienda de conveniencia abierta 24 h vende 안전상비의약품 (13 productos seguros de venta libre: resfriado, analgésicos, digestivos y más). Hay restricción para menores de 12 años y el surtido varía por tienda. Si no está en la estantería, ve a una farmacia nocturna de abajo."),
        ("Moderada — fiebre alta, dolor fuerte, lesión",
         "Ve a urgencias del hospital (letrero en coreano: 응급실) o espera a la mañana para una clínica con atención en varios idiomas de abajo. En urgencias se atiende primero y se cobra después."),
        ("Urgente — dificultad para respirar, inconsciencia, sangrado abundante",
         "Llama al 119 ahora. Di tu dirección o muestra la línea de dirección en coreano que anotaste. Puedes pedir interpretación en inglés."),
    ],
    pharm_h="Farmacias nocturnas (공공심야약국) — llama antes de ir",
    pharm_intro="Las farmacias públicas nocturnas tienen farmacéutico después de las 22:00. Los días de apertura cambian y una tienda puede cerrar antes: llama primero. En la puerta busca la palabra coreana 약국 (farmacia). Las tiendas de conveniencia y Olive Young no son farmacias (droguería ≠ farmacia); los medicamentos con receta se compran en la farmacia.",
    pharm_seoul_h="Seúl — 39 farmacias públicas nocturnas, 22:00–01:00 (Ayuntamiento de Seúl)",
    pharm_seoul_intro="Tres cerca de las zonas turísticas (dirección, teléfono, horario y días según la lista de la ciudad):",
    pharm_busan_h="Busán — 18 farmacias públicas nocturnas (21:00–24:00 o 22:00–01:00)",
    pharm_busan_intro="Haeundae: 365 하나약국 — 달맞이길 30, 포디움동 2013–2014호 · 051-741-2301 · 21:00–24:00. El aviso de la ciudad (14 feb 2026) lista las 18 y pide llamar antes de ir.",
    pharm_jeju_h="Jeju — 6 farmacias públicas nocturnas designadas para 2026 (todas en 읍·면, no en el centro)",
    pharm_jeju_intro="De la lista de la provincia de Jeju (cierre habitual el domingo; 세화 y 태양 abren el domingo y cierran el sábado):",
    pharm_other_h="Otras zonas",
    pharm_other="Busca una farmacia abierta tarde o en festivo en pharm114.or.kr (Holiday Pharmacy, en coreano) o pregunta en la recepción del hotel; el 1330 puede interpretar. Las tiendas de conveniencia solo tienen la lista segura de venta libre.",
    th_pharm=["Farmacia", "Zona", "Dirección (coreano)", "Teléfono", "Horario", "Días"],
    th_jeju=["Farmacia", "Dirección (coreano)", "Teléfono", "Horario", "Cierre"],
    th_clinic=["Hospital", "Dirección", "Teléfono", "Idiomas", "Consulta externa"],
    link_seoul="Ayuntamiento de Seúl — farmacias públicas nocturnas (coreano) ↗",
    link_busan="Ciudad de Busán — aviso de farmacias públicas nocturnas (coreano) ↗",
    link_jeju="Provincia de Jeju — farmacias públicas nocturnas 2026 (coreano) ↗",
    link_pharm114="pharm114.or.kr — buscador de farmacias de guardia (coreano) ↗",
    clin_h="Clínicas y hospitales con atención en varios idiomas",
    clin_intro="Los Centros de Atención Internacional de los grandes hospitales ofrecen intérpretes de la reserva al seguimiento. La consulta externa es solo de lunes a viernes (cerrado fines de semana y festivos). Llama antes para confirmar el idioma y el horario. De noche, si es una urgencia, ve a urgencias o llama al 119: no esperes al horario de consulta.",
    clin_source="Fuente: VISITKOREA «Emergency Situations» (actualizado 11 sep 2026) y las páginas de cada hospital — comprobado 2026-12-31.",
    clin_note="El Centro de Atención Internacional del Hospital Nacional de la Universidad de Seúl indica también un contacto de urgencias, +82-10-8831-2890 (VISITKOREA).",
    card_h="Muestra esta tarjeta — coreano en letra grande",
    card_pharm_cap="En la farmacia — señala una línea",
    card_pharm=["열이 나요", "배가 아파요", "목이 아파요", "알레르기가 있어요", "복용 중인 약이 있어요"],
    card_pay_cap="En caja o para papeles del seguro de viaje",
    card_pay=["진료비 영수증과 진단서(소견서) 부탁드립니다."],
    card_sign_cap="Letreros que buscar",
    card_sign=["약국", "응급실"],
    card_note="Esta página no tiene campos de texto: no se envía nada, así que nada sale de tu teléfono.",
    lost_h="Perdido, robado o en problemas",
    lost_p="Llama al 112 (policía) o ve a la comisaría más cercana (파출소). Objetos perdidos: LOST112, +82-2-182, lost112.go.kr. Bloquea las tarjetas en la app de tu banco, denuncia el pasaporte en la policía y contacta con tu embajada para un documento de viaje de emergencia.",
    cost_h="Coste y papeles del seguro",
    cost_p="Los visitantes a corto plazo no tienen cobertura del Seguro Nacional de Salud de Corea: el hospital cobra tarifa general (no cubierta) y se paga en caja. Pide el recibo detallado (진료비 영수증) y un certificado o informe médico (진단서 / 소견서) para reclamar al seguro de viaje. Una visita a urgencias no es gratuita.",
    foot_disc="Solo información general de viaje: no es diagnóstico, tratamiento ni receta, ni una fuente oficial del gobierno. Los días de apertura y los idiomas pueden cambiar: llama antes de ir. Si esta página y el operador difieren, vale lo que dice el operador.",
    foot_links=["Alertas de hoy", "Registro de cambios", "Abierto hoy"],
    other_lang="Otros idiomas",
    home_label="Korea Travel Bible",
    checked_label="Comprobado",
)

CSS = """
:root{--ink:#2b2620;--mut:#5c5348;--bg:#fcfaf7;--line:#e2d6c3;--acc:#14563a;--warn:#a23b1e;--warnbg:#fdf1ea;--ok:#eaf1ec}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"PingFang SC","Hiragino Sans","Noto Sans CJK KR","Microsoft YaHei",sans-serif;line-height:1.55;font-size:16px}
a{color:var(--acc)}
header,main{max-width:680px;margin:0 auto;padding:0 14px}
header{padding-top:14px}
.bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:6px;font-size:13px}
.bar .brand{font-weight:800;color:var(--ink);text-decoration:none}
.lang a{display:inline-block;margin-left:6px;padding:3px 6px;border-radius:6px;text-decoration:none;font-weight:700}
.lang a.on{background:#eaf1ec;color:#14563a}
h1{font-size:22px;line-height:1.3;margin:12px 0 6px}
.lead{font-size:15px;color:var(--ink);margin:0 0 8px}
.stamp{font-size:12px;color:#14563a;font-weight:700;margin:0 0 10px}
h2{font-size:18px;margin:24px 0 8px;line-height:1.3}
h3{font-size:15px;margin:16px 0 4px}
p,li{font-size:14.5px;color:var(--mut);margin:6px 0}
.urgent{background:var(--warnbg);border:1.5px solid #e9b9a5;border-radius:14px;padding:12px 12px 10px;margin:12px 0 4px}
.urgent h2{margin:0 0 8px;color:var(--warn);font-size:17px}
.nums{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.num{display:block;text-decoration:none;background:#fff;border:2px solid #d9815f;border-radius:12px;padding:8px 10px;color:#8c2f12}
.num b{display:block;font-size:34px;line-height:1.05;letter-spacing:.01em}
.num span{display:block;font-size:12.5px;font-weight:700;color:#7a3a22;line-height:1.3}
.warn{background:#fff;border-radius:10px;padding:8px 10px;font-size:13px;color:#7a2a12;margin:8px 0 0;font-weight:600}
table{width:100%;border-collapse:collapse;font-size:12.8px;margin:6px 0 4px}
th,td{border:1px solid var(--line);padding:5px 6px;text-align:left;vertical-align:top}
th{background:#f4efe6;font-size:12px}
td a{word-break:break-all}
.cards{display:grid;gap:6px;margin:6px 0}
.ko{background:#fff;border:1.5px solid #b9c9bd;border-radius:10px;padding:10px 12px;font-size:24px;font-weight:800;line-height:1.35;color:#1a1a1a;letter-spacing:.01em}
.ko.small{font-size:19px}
.cap{font-size:12px;color:var(--mut);margin:8px 0 0;font-weight:700}
.tri{list-style:none;padding:0;margin:6px 0;display:grid;gap:8px}
.tri li{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px}
.tri h3{margin:0 0 4px;font-size:15.5px;color:var(--ink)}
.tri p{margin:0}
.box{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:8px 0}
.box.guide h3{margin:0 0 4px;font-size:15.5px;color:var(--ink)}
footer{border-top:1px solid var(--line);margin:26px 0 0;padding:12px 0 30px;font-size:12.5px;color:var(--mut)}
footer p{font-size:12.5px}
nav.foot a{display:inline-block;margin:4px 10px 0 0;font-weight:700}
footer p.pn{margin:8px 0 0;font-size:12.5px}
footer p.pn a{font-weight:700}
@media(max-width:560px){
thead{display:none}
table,tbody,tr,td{display:block;width:100%}
tr{border:1px solid var(--line);border-radius:10px;margin:8px 0;padding:6px 8px;background:#fff}
td{border:0;padding:2px 0;font-size:13px}
td:before{content:attr(data-l);display:block;font-size:11px;font-weight:800;color:var(--ink);letter-spacing:.01em}
td[data-l=""]:before{display:none}
}
@media(max-width:360px){.num b{font-size:29px}.ko{font-size:21px}}
"""


def esc(s: str) -> str:
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def build_page(lang: str) -> str:
    d = L[lang]
    canon = CANON[lang]
    alt = "\n".join(f'<link rel="alternate" hreflang="{hl}" href="{href}">' for hl, href in HREFLANG)
    ld = {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": d["title"],
        "url": canon,
        "description": d["desc"],
        "inLanguage": HTML_LANG[lang],
        "dateModified": CHECKED,
        "lastReviewed": CHECKED,
        "isAccessibleForFree": True,
        "publisher": {"@type": "Organization", "name": "Korea Travel Bible"},
    }
    langbar = []
    for l2 in ("en", "ja", "tw", "cn", "es"):
        cls = ' class="on"' if l2 == lang else ""
        langbar.append(f'<a{cls} href="{LANG_LINK[l2]}" hreflang="{HTML_LANG[l2]}">{LANG_LABEL[l2]}</a>')
    home = "/" if lang != "cn" else "/"
    out = []
    out.append('<!DOCTYPE html>')
    out.append(f'<html lang="{HTML_LANG[lang]}">')
    out.append('<head>')
    out.append('<meta charset="utf-8">')
    out.append('<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">')
    out.append('<meta name="theme-color" content="#fcfaf7">')
    out.append('<meta name="robots" content="index,follow,max-image-preview:large">')
    out.append(f'<title>{esc(d["title"])}</title>')
    out.append(f'<meta name="description" content="{esc(d["desc"])}">')
    out.append('<link rel="icon" href="/favicon.ico" sizes="any">')
    out.append(f'<link rel="canonical" href="{canon}">')
    out.append(alt)
    out.append(f'<meta property="og:title" content="{esc(d["title"])}">')
    out.append(f'<meta property="og:description" content="{esc(d["desc"])}">')
    out.append('<meta property="og:type" content="article">')
    out.append(f'<meta property="og:url" content="{canon}">')
    out.append(f'<meta property="og:locale" content="{LOCALE[lang]}">')
    out.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(",", ":")) + '</script>')
    out.append('<style>' + CSS.strip() + '</style>')
    if lang != 'cn':
        out.append('<!-- Google tag (gtag.js) — GA4 stream "Korea Travel Bible (koreatravelbible.com)" -->')
        out.append('<script async src="https://www.googletagmanager.com/gtag/js?id=G-LZJCQWM2YS"></script>')
        out.append('<script>')
        out.append('  window.dataLayer = window.dataLayer || [];')
        out.append('  function gtag(){dataLayer.push(arguments);}')
        out.append("  gtag('js', new Date());")
        out.append("  if (!/[?&]qa=1(?:&|$)/.test(location.search)) gtag('config', 'G-LZJCQWM2YS');")
        out.append('</script>')
    out.append('<script defer src="/assets/ktb-analytics.js?v=20261231a"></script>')
    out.append('</head>')
    out.append('<body>')
    out.append('<header>')
    out.append(f'<div class="bar"><a class="brand" href="{home}">{esc(d["home_label"])}</a>'
               f'<span class="lang" aria-label="{esc(d["other_lang"])}">{"".join(langbar)}</span></div>')
    out.append(f'<h1>{esc(d["h1"])}</h1>')
    out.append(f'<p class="lead">{esc(d["lead"])}</p>')
    out.append(f'<p class="stamp">{esc(d["stamp"])}</p>')
    out.append('</header>')
    out.append('<main>')
    # ---- call block ----
    out.append('<section class="urgent" id="call">')
    out.append(f'  <h2>{esc(d["call_h"])}</h2>')
    out.append('  <div class="nums">')
    out.append(f'    <a class="num" href="tel:119"><b>119</b><span>{esc(d["n119"])}</span></a>')
    out.append(f'    <a class="num" href="tel:112"><b>112</b><span>{esc(d["n112"])}</span></a>')
    out.append('  </div>')
    out.append(f'  <p class="warn">{esc(d["num_warn"])}</p>')
    out.append('</section>')
    out.append(f'<h3>{esc(d["aux_h"])}</h3>')
    out.append('<div class="box"><table><tbody>')
    for num, tx in d["aux_rows"]:
        out.append(f'<tr><td data-l=""><b>{esc(num)}</b></td><td data-l="">{esc(tx)}</td></tr>')
    out.append('</tbody></table></div>')
    # ---- situation ----
    out.append(f'<h2 id="situation">{esc(d["sit_h"])}</h2>')
    out.append('<ol class="tri">')
    for h, p in d["sit"]:
        out.append(f'<li><h3>{esc(h)}</h3><p>{esc(p)}</p></li>')
    out.append('</ol>')
    # ---- pharmacies ----
    out.append(f'<h2 id="pharmacy">{esc(d["pharm_h"])}</h2>')
    out.append(f'<p>{esc(d["pharm_intro"])}</p>')
    out.append(f'<h3>{esc(d["pharm_seoul_h"])}</h3>')
    out.append(f'<p>{esc(d["pharm_seoul_intro"])}</p>')
    th_ = d["th_pharm"]
    out.append('<table><thead><tr>' + ''.join(f'<th>{esc(x)}</th>' for x in th_) + '</tr></thead><tbody>')
    for nm, area, addr, tel, hrs, days in SEOUL_PHARMACIES:
        out.append(f'<tr><td data-l="{esc(th_[0])}"><b>{esc(nm)}</b></td><td data-l="{esc(th_[1])}">{esc(area)}</td>'
                   f'<td data-l="{esc(th_[2])}">{esc(addr)}</td>'
                   f'<td data-l="{esc(th_[3])}"><a href="tel:{esc(tel)}">{esc(tel)}</a></td>'
                   f'<td data-l="{esc(th_[4])}">{esc(hrs)}</td><td data-l="{esc(th_[5])}">{esc(days)}</td></tr>')
    out.append('</tbody></table>')
    out.append(f'<p><a href="https://news.seoul.go.kr/welfare/archives/567003" rel="noopener">{esc(d["link_seoul"])}</a></p>')
    out.append(f'<h3>{esc(d["pharm_busan_h"])}</h3>')
    out.append(f'<p>{esc(d["pharm_busan_intro"])}</p>')
    out.append(f'<p><a href="https://www.busan.go.kr/news/snsbusan04/view?dataNo=72417&amp;gugun=Prev" rel="noopener">{esc(d["link_busan"])}</a></p>')
    out.append(f'<h3>{esc(d["pharm_jeju_h"])}</h3>')
    out.append(f'<p>{esc(d["pharm_jeju_intro"])}</p>')
    th_j = d["th_jeju"]
    out.append('<table><thead><tr>' + ''.join(f'<th>{esc(x)}</th>' for x in th_j) + '</tr></thead><tbody>')
    for nm, addr, tel, hrs, closed in JEJU_PHARMACIES:
        out.append(f'<tr><td data-l="{esc(th_j[0])}"><b>{esc(nm)}</b></td><td data-l="{esc(th_j[1])}">{esc(addr)}</td>'
                   f'<td data-l="{esc(th_j[2])}"><a href="tel:{esc(tel)}">{esc(tel)}</a></td>'
                   f'<td data-l="{esc(th_j[3])}">{esc(hrs)}</td><td data-l="{esc(th_j[4])}">{esc(closed)}</td></tr>')
    out.append('</tbody></table>')
    out.append(f'<p><a href="https://www.jeju.go.kr/safe/healthCare/healthCareInfo/nightPharmacy.htm" rel="noopener">{esc(d["link_jeju"])}</a></p>')
    out.append(f'<h3>{esc(d["pharm_other_h"])}</h3>')
    out.append(f'<p>{esc(d["pharm_other"])}</p>')
    out.append(f'<p><a href="https://www.pharm114.or.kr/" rel="noopener">{esc(d["link_pharm114"])}</a></p>')
    # ---- clinics ----
    out.append(f'<h2 id="clinics">{esc(d["clin_h"])}</h2>')
    out.append(f'<p>{esc(d["clin_intro"])}</p>')
    th_c = d["th_clinic"]
    out.append('<table><thead><tr>' + ''.join(f'<th>{esc(x)}</th>' for x in th_c) + '</tr></thead><tbody>')
    for nm, addr, tel, langs, hrs, link in CLINICS:
        nm_html = esc(nm)
        if link:
            nm_html = f'<a href="{esc(link)}" rel="noopener">{esc(nm)}</a>'
        out.append(f'<tr><td data-l="{esc(th_c[0])}"><b>{nm_html}</b></td><td data-l="{esc(th_c[1])}">{esc(addr)}</td>'
                   f'<td data-l="{esc(th_c[2])}"><a href="tel:{esc(tel.replace(" ", ""))}">{esc(tel)}</a></td>'
                   f'<td data-l="{esc(th_c[3])}">{esc(langs)}</td><td data-l="{esc(th_c[4])}">{esc(hrs)}</td></tr>')
    out.append('</tbody></table>')
    out.append(f'<p>{esc(d["clin_note"])} <a href="https://english.visitkorea.or.kr/svc/contents/infoHtmlView.do?vcontsId=140042" rel="noopener">{esc(d["clin_source"])}</a></p>')
    # ---- Korean card ----
    out.append(f'<h2 id="card">{esc(d["card_h"])}</h2>')
    out.append('<div class="cards">')
    out.append(f'  <p class="cap">{esc(d["card_pharm_cap"])}</p>')
    for x in d["card_pharm"]:
        out.append(f'  <div class="ko">{esc(x)}</div>')
    out.append(f'  <p class="cap">{esc(d["card_pay_cap"])}</p>')
    for x in d["card_pay"]:
        out.append(f'  <div class="ko small">{esc(x)}</div>')
    out.append(f'  <p class="cap">{esc(d["card_sign_cap"])}</p>')
    for x in d["card_sign"]:
        out.append(f'  <div class="ko">{esc(x)}</div>')
    out.append(f'  <p class="cap">{esc(d["card_note"])}</p>')
    out.append('</div>')
    # ---- lost & cost ----
    out.append(f'<h2 id="lost">{esc(d["lost_h"])}</h2>')
    out.append(f'<p>{esc(d["lost_p"])}</p>')
    out.append(f'<h2 id="cost">{esc(d["cost_h"])}</h2>')
    out.append(f'<p>{esc(d["cost_p"])}</p>')
    if d.get("guide_url"):
        out.append(f'<div class="box guide" id="guide"><h3>{esc(d["guide_h"])}</h3>'
                   f'<p>{esc(d["guide_p"])} <a href="{d["guide_url"]}">{esc(d["guide_link_text"])}</a></p></div>')
    out.append('<footer>')
    out.append(f'  <p>{esc(d["foot_disc"])}</p>')
    links = [f'<a href="{ALERTS_LINK[lang]}">{esc(d["foot_links"][0])}</a>',
             f'<a href="{CHANGELOG_LINK[lang]}">{esc(d["foot_links"][1])}</a>',
             f'<a href="{OPEN_TODAY_LINK[lang]}">{esc(d["foot_links"][2])}</a>']
    out.append('  <nav class="foot">' + ''.join(links) + '</nav>')
    out.append(f'  <p class="stamp">{esc(d["checked_label"])} {CHECKED} KST</p>')
    if lang == "en":
        # Red Team 2026-12-31 §1-1(3): /partners/ entry at the bottom of /en/help/ (no CTA, just the directory)
        out.append('  <p class="pn"><a href="/partners/">Backup eSIM &amp; airport pickup directory \u2192</a></p>')
    out.append('</footer>')
    out.append('</main>')
    out.append('</body>')
    out.append('</html>')
    return "\n".join(out) + "\n"


def redirect_page() -> str:
    alts = "\n".join(f'<link rel="alternate" hreflang="{hl}" href="{href}">' for hl, href in HREFLANG)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, follow">
<title>Help — night pharmacies, clinics, 119 — Korea Travel Bible</title>
<link rel="canonical" href="https://koreatravelbible.com/en/help/">
{alts}
<meta http-equiv="refresh" content="0; url=/en/help/">
<style>
body{{margin:0;background:#fcfaf7;color:#2b2620;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"PingFang SC","Microsoft YaHei",sans-serif;line-height:1.6}}
main{{max-width:520px;margin:0 auto;padding:48px 18px}}
h1{{font-size:20px;line-height:1.35;margin:0 0 8px}}
p{{color:#5c5348;font-size:14px;margin:0 0 16px}}
p.em{{color:#7a2a10;font-weight:800;font-size:14px;margin:0 0 18px;padding:10px 12px;border:1px solid #f3c9b3;border-left:5px solid #d9481f;border-radius:10px;background:#fff7f1;overflow-wrap:anywhere}}
ul{{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}}
a{{display:inline-block;padding:10px 15px;border-radius:999px;background:#fff;border:1px solid #cfe3d6;color:#14563a;text-decoration:none;font-weight:700;font-size:14px}}
</style>
</head>
<body>
<main>
<h1>Korea Travel Bible — help after 10 PM: night pharmacies, clinics, 119</h1>
<p class="em">119 Fire/EMS · 112 Police · 1330 Korea Travel Helpline (07:00–24:00 KST)</p>
<p>Taking you to the English page. Other languages:</p>
<ul>
<li><a href="/ja/help/">日本語</a></li>
<li><a href="/tw/help/">繁體中文</a></li>
<li><a href="https://cn.koreatravelbible.com/help/">简体中文</a></li>
<li><a href="/es/help/">Español</a></li>
</ul>
</main>
</body>
</html>
"""


def main() -> int:
    errs = []
    for lg in LANGS:
        html = build_page(lg)
        # guards
        d = L[lg]
        if len(d["title"]) > 60:
            errs.append(f"{lg}: title {len(d['title'])} > 60")
        if len(d["desc"]) > 160:
            errs.append(f"{lg}: desc {len(d['desc'])} > 160")
        if "@@" in html:
            errs.append(f"{lg}: unfilled @@ token")
        _stripped = html.replace('<script type="application/ld+json">', "")
        _stripped = re.sub(r'<script async src="https://www\.googletagmanager\.com/gtag/js\?id=G-LZJCQWM2YS"></script>', "", _stripped)
        _stripped = re.sub(r'<script>\s*window\.dataLayer.*?</script>', "", _stripped, flags=re.S)
        _stripped = _stripped.replace('<script defer src="/assets/ktb-analytics.js?v=20261231a"></script>', "")
        if "<script" in _stripped:
            errs.append(f"{lg}: unexpected <script>")
        if "fonts.googleapis" in html or ("googletagmanager" in html and lg == "cn"):
            errs.append(f"{lg}: external script/font reference")
        out = ROOT / lg / "help" / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)} · {len(html):,} chars · title {len(d['title'])} · desc {len(d['desc'])}")
    rp = ROOT / "help" / "index.html"
    rp.parent.mkdir(parents=True, exist_ok=True)
    rp.write_text(redirect_page(), encoding="utf-8")
    print(f"wrote {rp.relative_to(ROOT)}")
    if errs:
        print("\n".join("FAIL " + e for e in errs))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
