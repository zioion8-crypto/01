# -*- coding: utf-8 -*-
"""Stage 2 (#112016) · the strings the two tool pages were still printing in English.

The retest of 2026-12-15 (JQ · 5 markets) found the same three blocks under
/tools/day-route/ and /tools/order-card/ in English on the Japanese, Traditional
Chinese and Spanish screens: the house banner above the legal footer, the legal
footer itself, and (on day-route) the checklist form. Every string below is the
same claim the English one makes — nothing new is promised, and no price appears.

Keys:
  hb*    the free-109 house banner
  lf*    the legal footer (privacy/terms/about/contact + the two notices)
  lead*  the checklist form on day-route
"""

HB = {
    "en": {
        "hbK": "109 places · 39 lines · all free",
        "hbT": "Seoul, Busan, Jeju — every place open, no sign-up",
        "hbS": "No pass · no account · the 109-pin map file (.kml) is free too",
        "hbGo": "Open the 109 →",
    },
    "ja": {
        "hbK": "109か所 · 韓国語39フレーズ · すべて無料",
        "hbT": "ソウル・釜山・済州 — どの場所もそのまま開けます。登録なし",
        "hbS": "パス不要 · アカウント不要 · 109ピン地図ファイル（.kml）も無料",
        "hbGo": "109か所を開く →",
    },
    "tw": {
        "hbK": "109 處 · 39 句韓語 · 全部免費",
        "hbT": "首爾、釜山、濟州 — 每個地方都能直接打開，免註冊",
        "hbS": "免通行證 · 免帳號 · 109 釘點地圖檔（.kml）也免費",
        "hbGo": "打開 109 處 →",
    },
    "cn": {
        "hbK": "109 处 · 39 句韩语 · 全部免费",
        "hbT": "首尔、釜山、济州 — 每个地方都能直接打开，免注册",
        "hbS": "免通行证 · 免账号 · 109 钉点地图文件（.kml）也免费",
        "hbGo": "打开 109 处 →",
    },
    "es": {
        "hbK": "109 lugares · 39 frases · todo gratis",
        "hbT": "Seúl, Busan y Jeju — cada lugar se abre completo, sin registro",
        "hbS": "Sin pase · sin cuenta · el archivo de mapa con 109 pines (.kml) también es gratis",
        "hbGo": "Abrir los 109 →",
    },
}

LEGAL = {
    "en": {
        "lfPriv": "Privacy Policy", "lfTerms": "Terms", "lfAbout": "About", "lfContact": "Contact",
        "lfAffT": "Affiliate disclosure:",
        "lfAff": "some booking links on this page (Klook, KKday, Trip.com, GetYourGuide, Creatrip, "
                 "Rakuten Advertising) are affiliate links — if you book through one, we may earn a small "
                 "commission and the price you pay stays the same. All 109 places, the 39 Korean lines and "
                 "the map file are free.",
        "lfAdsT": "No ad scripts:",
        "lfAds": "this site carries no advertising network and writes no ad cookie — no page loads an ad "
                 "script. It stays free through the affiliate links, each marked as sponsored where it "
                 "appears. Details in the",
        "lfPrivL": "Privacy Policy", "leadPriv": "Privacy policy",
    },
    "ja": {
        "lfPriv": "プライバシーポリシー", "lfTerms": "利用規約", "lfAbout": "運営について",
        "lfContact": "お問い合わせ",
        "lfAffT": "アフィリエイト表記：",
        "lfAff": "このページの予約リンク（Klook・KKday・Trip.com・GetYourGuide・Creatrip・Rakuten "
                 "Advertising）はアフィリエイトリンクです。そこから予約すると当サイトに紹介料が入ることが"
                 "ありますが、支払う金額は変わりません。109か所・韓国語39フレーズ・地図ファイルはすべて無料です。",
        "lfAdsT": "広告スクリプトなし：",
        "lfAds": "当サイトは広告配信ネットワークを読み込まず、広告 Cookie も書きません。収益はスポンサー"
                 "表記のあるアフィリエイトリンクで支えています。詳細は",
        "lfPrivL": "プライバシーポリシー", "leadPriv": "プライバシーポリシー",
    },
    "tw": {
        "lfPriv": "隱私政策", "lfTerms": "服務條款", "lfAbout": "關於我們", "lfContact": "聯絡我們",
        "lfAffT": "聯盟行銷說明：",
        "lfAff": "本頁的預訂連結（Klook、KKday、Trip.com、GetYourGuide、Creatrip、Rakuten Advertising）"
                 "為聯盟連結；透過連結預訂時本站可能獲得少量佣金，你支付的價格不變。109 處地點、39 句韓語與"
                 "地圖檔全部免費。",
        "lfAdsT": "沒有廣告腳本：",
        "lfAds": "本站不載入廣告聯播網、不寫廣告 Cookie；營運靠標示為贊助的聯盟連結。詳見",
        "lfPrivL": "隱私政策", "leadPriv": "隱私政策",
    },
    "cn": {
        "lfPriv": "隐私政策", "lfTerms": "服务条款", "lfAbout": "关于我们", "lfContact": "联系我们",
        "lfAffT": "联盟营销说明：",
        "lfAff": "本页的预订链接（Klook、KKday、Trip.com、GetYourGuide、Creatrip、Rakuten Advertising）"
                 "为联盟链接；通过链接预订时本站可能获得少量佣金，你支付的价格不变。109 处地点、39 句韩语与"
                 "地图文件全部免费。",
        "lfAdsT": "没有广告脚本：",
        "lfAds": "本站不加载广告联播网、不写广告 Cookie；运营靠标注为赞助的联盟链接。详见",
        "lfPrivL": "隐私政策", "leadPriv": "隐私政策",
    },
    "es": {
        "lfPriv": "Política de privacidad", "lfTerms": "Términos", "lfAbout": "Sobre nosotros",
        "lfContact": "Contacto",
        "lfAffT": "Divulgación de afiliados:",
        "lfAff": "algunos enlaces de reserva de esta página (Klook, KKday, Trip.com, GetYourGuide, "
                 "Creatrip, Rakuten Advertising) son enlaces de afiliado: si reservas por uno, podemos ganar "
                 "una pequeña comisión y el precio que pagas no cambia. Los 109 lugares, las 39 frases y el "
                 "archivo de mapa son gratis.",
        "lfAdsT": "Sin scripts de anuncios:",
        "lfAds": "este sitio no carga ninguna red publicitaria ni escribe cookies de anuncios; se mantiene "
                 "gratis con los enlaces de afiliado, marcados como patrocinados donde aparecen. Detalles en la",
        "lfPrivL": "Política de privacidad", "leadPriv": "Política de privacidad",
    },
}

LEAD = {
    "en": {
        "leadT": "Free Korea trip checklist",
        "leadP": "Get the free checklist by email — one page for the last days before you fly. One email, "
                 "no spam, delete on request.",
        "leadL": "Your email address",
        "leadBtn": "Email me the free checklist",
        "leadNote": "Final step opens our secure Google Form to confirm — your email is only stored after "
                    "you submit there.",
        "leadConsent": "I agree Korea Travel Bible may store my email to send the checklist and occasional "
                       "Korea travel tips. I can withdraw or ask for deletion any time.",
    },
    "ja": {
        "leadT": "韓国旅行の無料チェックリスト",
        "leadP": "出発前の最後の数日に使う1ページをメールで無料配信します。メールは1通、しつこい配信は"
                 "しません。削除の依頼もいつでもどうぞ。",
        "leadL": "メールアドレス",
        "leadBtn": "無料チェックリストを受け取る",
        "leadNote": "最後の画面で安全な Google フォームが開きます。メールの保存はそこで送信した後だけです。",
        "leadConsent": "Korea Travel Bible が、チェックリストと韓国旅行のヒントを送るためにメールアドレスを"
                       "保存することに同意します。配信停止や削除の依頼はいつでもできます。",
    },
    "tw": {
        "leadT": "免費韓國旅遊清單",
        "leadP": "用 email 免費寄出清單——出發前最後幾天用的一頁。只寄一封，不騷擾，可隨時要求刪除。",
        "leadL": "你的 email",
        "leadBtn": "把免費清單寄給我",
        "leadNote": "最後一步會開啟安全的 Google 表單確認——email 只在你送出後才儲存。",
        "leadConsent": "我同意 Korea Travel Bible 儲存我的 email，用來寄送清單與偶爾的韓國旅遊提示；"
                       "我隨時可以取消或要求刪除。",
    },
    "cn": {
        "leadT": "免费韩国旅行清单",
        "leadP": "用 email 免费寄出清单——出发前最后几天用的一页。只寄一封，不骚扰，可随时要求删除。",
        "leadL": "你的 email",
        "leadBtn": "把免费清单寄给我",
        "leadNote": "最后一步会打开安全的 Google 表单确认——email 只在你提交后才保存。",
        "leadConsent": "我同意 Korea Travel Bible 保存我的 email，用来寄送清单与偶尔的韩国旅行建议；"
                       "我随时可以取消或要求删除。",
    },
    "es": {
        "leadT": "Checklist de Corea gratis",
        "leadP": "Recibe el checklist gratis por email: una página para los últimos días antes de volar. "
                 "Un solo correo, sin spam, y puedes pedir que lo borremos.",
        "leadL": "Tu email",
        "leadBtn": "Mándame el checklist gratis",
        "leadNote": "El último paso abre nuestro formulario de Google para confirmar: tu email solo se "
                    "guarda cuando lo envías allí.",
        "leadConsent": "Acepto que Korea Travel Bible guarde mi email para enviarme el checklist y consejos "
                       "de viaje por Corea. Puedo darme de baja o pedir que lo borren en cualquier momento.",
    },
}


def js_dict(var_name: str, table: dict, indent: str = "  ") -> str:
    """A JS object literal with the same keys, one language per line."""
    out = [f"var {var_name}={{"]
    for lg in ("en", "ja", "tw", "cn", "es"):
        pairs = []
        for k, v in table[lg].items():
            pairs.append(f'{k}:"{v.replace(chr(92), chr(92) * 2).replace(chr(34), chr(92) + chr(34))}"')
        out.append(f"{indent}{lg}:{{{','.join(pairs)}}},")
    out[-1] = out[-1].rstrip(",")
    out.append("};")
    return "\n".join(out)
