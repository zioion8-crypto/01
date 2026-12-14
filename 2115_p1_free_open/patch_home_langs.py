#!/usr/bin/env python3
"""2026-12-14 P1 (#111224) — the ja / tw / cn / es home pages in free terms.

Same job as patch_home_en.py, per language: the feed header, the locked feed cards,
the "free preview map" rows, the paid pitch under "once you are in Seoul", the
noscript block and the footer sentence that said the site lives on the 24-hour pass.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KML = "/free/Korea_Local_Guide_Spots_109.kml"


def card(no, name, area, emoji, photo, ph_alt, status, href):
    ph = (f'<div class="ktb-fcard-media" style="background:linear-gradient(150deg,#FFE3D3,#FFC9AE)" data-photo-slot="spot-{no}">'
          f'<img class="ktb-fcard-photo" src="{photo}" alt="{ph_alt}" width="720" height="900" loading="lazy" decoding="async">'
          f'<span aria-hidden="true">{emoji}</span></div>') if photo else \
         f'<div class="ktb-fcard-media" style="background:linear-gradient(150deg,#FFE3D3,#FFC9AE)"><span aria-hidden="true">{emoji}</span></div>'
    return (f'<article class="ktb-fcard">{ph}<div class="ktb-fcard-body">'
            f'<div class="ktb-fcard-name">{name}</div><div class="ktb-fcard-status">{status}</div>'
            f'<span class="ktb-fcard-tag">#{area}</span></div>'
            f'<a class="ktb-fcard-link" href="{href}" aria-label="{name}"></a></article>')


LOCKED = {
 "ja": '<article class="ktb-fcard ktb-fcard--locked"><div class="ktb-fcard-media" style="background:linear-gradient(150deg,#FFE3D3,#FFC9AE)"><span aria-hidden="true">🍜</span><span class="ktb-fcard-lock" aria-hidden="true">🔒</span></div><div class="ktb-fcard-body"><div class="ktb-fcard-name">パス限定の場所</div><div class="ktb-fcard-status">パスで解放</div></div><a class="ktb-fcard-link" href="#ktb-pass" aria-label="残り100か所を開くパスを見る"></a></article>',
 "tw": '<article class="ktb-fcard ktb-fcard--locked"><div class="ktb-fcard-media" style="background:linear-gradient(150deg,#FFE3D3,#FFC9AE)"><span aria-hidden="true">🍜</span><span class="ktb-fcard-lock" aria-hidden="true">🔒</span></div><div class="ktb-fcard-body"><div class="ktb-fcard-name">通行證限定地點</div><div class="ktb-fcard-status">用通行證解鎖</div></div><a class="ktb-fcard-link" href="#ktb-pass" aria-label="看解鎖其餘 100 處的通行證"></a></article>',
 "cn": '<article class="ktb-fcard ktb-fcard--locked"><div class="ktb-fcard-media" style="background:linear-gradient(150deg,#FFE3D3,#FFC9AE)"><span aria-hidden="true">🍜</span><span class="ktb-fcard-lock" aria-hidden="true">🔒</span></div><div class="ktb-fcard-body"><div class="ktb-fcard-name">通行证限定地点</div><div class="ktb-fcard-status">用通行证解锁</div></div><a class="ktb-fcard-link" href="#ktb-pass" aria-label="看解锁其余 100 处的通行证"></a></article>',
 "es": '<article class="ktb-fcard ktb-fcard--locked"><div class="ktb-fcard-media" style="background:linear-gradient(150deg,#FFE3D3,#FFC9AE)"><span aria-hidden="true">🍜</span><span class="ktb-fcard-lock" aria-hidden="true">🔒</span></div><div class="ktb-fcard-body"><div class="ktb-fcard-name">Lugar solo con pase</div><div class="ktb-fcard-status">Se abre con el pase</div></div><a class="ktb-fcard-link" href="#ktb-pass" aria-label="Ver los pases que abren los otros 100 lugares"></a></article>',
}

NEWCARDS = {
 "ja": [card(1, "乙支路（ウルジロ）サンスカプサン＆路地サムギョプサル", "Euljiro", "🍜",
             "/img/ktb/spot-01-euljiro-samgyeopsal-alley.webp", "夜の乙支路（ウルジロ）サムギョプサル横丁", "✓ 12月14日確認済み", "/hub/nearby/ja/#spot-1"),
        card(62, "通仁（トンイン）市場（銅銭の弁当）", "Seochon", "🧺",
             "/img/ktb/spot-62-tongin-market.webp", "西村（ソチョン）通仁市場の弁当カフェ通り", "✓ 12月14日確認済み", "/hub/nearby/ja/#spot-62"),
        card(7, "聖水洞（ソンスドン）カフェ通り", "Seongsu", "☕",
             "/img/ktb/seongsu-original.webp", "聖水洞のカフェ通り", "✓ 12月14日確認済み", "/hub/nearby/ja/#spot-7")],
 "tw": [card(1, "乙支路 山水甲山 & 小巷五花肉", "Euljiro", "🍜",
             "/img/ktb/spot-01-euljiro-samgyeopsal-alley.webp", "夜晚的乙支路五花肉巷", "✓ 12月14日核對", "/hub/nearby/tw/#spot-1"),
        card(62, "通仁市場（銅錢盒飯）", "Seochon", "🧺",
             "/img/ktb/spot-62-tongin-market.webp", "西村的通仁市場盒飯咖啡街", "✓ 12月14日核對", "/hub/nearby/tw/#spot-62"),
        card(7, "聖水洞 咖啡街", "Seongsu", "☕",
             "/img/ktb/seongsu-original.webp", "聖水洞咖啡街", "✓ 12月14日核對", "/hub/nearby/tw/#spot-7")],
 "cn": [card(1, "乙支路 山水甲山 & 小巷五花肉", "Euljiro", "🍜",
             "/img/ktb/spot-01-euljiro-samgyeopsal-alley.webp", "夜晚的乙支路五花肉巷", "✓ 12月14日核对", "/hub/nearby/cn/#spot-1"),
        card(62, "通仁市场（铜钱盒饭）", "Seochon", "🧺",
             "/img/ktb/spot-62-tongin-market.webp", "西村的通仁市场盒饭咖啡街", "✓ 12月14日核对", "/hub/nearby/cn/#spot-62"),
        card(7, "圣水洞 咖啡街", "Seongsu", "☕",
             "/img/ktb/seongsu-original.webp", "圣水洞咖啡街", "✓ 12月14日核对", "/hub/nearby/cn/#spot-7")],
 "es": [card(1, "Callejón de samgyeopsal de Euljiro", "Euljiro", "🍜",
             "/img/ktb/spot-01-euljiro-samgyeopsal-alley.webp", "El callejón de samgyeopsal de Euljiro de noche", "✓ Revisado 14 dic", "/hub/nearby/es/#spot-1"),
        card(62, "Mercado de Tongin (fiambrera de monedas)", "Seochon", "🧺",
             "/img/ktb/spot-62-tongin-market.webp", "La calle de la fiambrera del mercado de Tongin, en Seochon", "✓ Revisado 14 dic", "/hub/nearby/es/#spot-62"),
        card(7, "Calle de cafés de Seongsu-dong", "Seongsu", "☕",
             "/img/ktb/seongsu-original.webp", "La calle de cafés de Seongsu-dong", "✓ Revisado 14 dic", "/hub/nearby/es/#spot-7")],
}

PAIRS = {
 "ja/index.html": [
  ("パックの冬時間はその確認に沿っています。", "各地点の冬時間・料金・コツはその確認に沿っています。"),
  ("<p>109か所 · 9か所無料</p>", "<p>109か所 · すべて無料</p>"),
  ("<small>無料9か所・109か所</small>", "<small>109か所すべて無料</small>"),
  ("and the sentence says what the $2.99 saves. */", "and the sentence says what the free map file gives. */"),
  ("<span class=\"kfr-tx\"><b>無料プレビューマップ（9か所）</b><small>1日目ルート・韓国語名とNaverリンクつき</small></span>",
   "<span class=\"kfr-tx\"><b>109ピン地図ファイル</b><small>全109か所・.kmlでGoogleマップに・無料・登録不要</small></span>"),
  ("<p class=\"ktb-jn-cs\">今夜の店だけなら、下の無料マップツールで1日目ルート（1日目ルート7か所＋釜山・済州のサンプル2か所で全109か所中9か所）を料理・カフェ・市場・エリアで絞れます（登録不要）。有料パックは109か所すべてをいつもの地図アプリに持ち込むためのものです。</p>",
   "<p class=\"ktb-jn-cs\">今夜の店だけなら、下のマップツールで全109か所（ソウル・釜山・済州）を料理・カフェ・市場・エリアで絞れます。1か所ごとに営業時間・行列・支払い方が読めます。登録不要、そして109ピン地図ファイルなら、いつもの地図アプリに全部のピンを持ち込めます。</p>"),
  ("<b class=\"ktb-jn-l\">無料の9か所をいま見る&nbsp;↗</b><span class=\"ktb-jn-v\">1日目ルート＋釜山・済州 · 2026-12-14 確認</span>",
   "<b class=\"ktb-jn-l\">109か所をいま開く&nbsp;↗</b><span class=\"ktb-jn-v\">無料 · 2026-12-14 確認</span>"),
  ("<a data-ktb-placement=\"card\" class=\"ktb-jn-b\" href=\"/#ktb-pass\" target=\"_blank\" rel=\"noopener sponsored\"><b class=\"ktb-jn-l\">まず小さく：24時間・全109か所&nbsp;↗</b><span class=\"ktb-jn-v\">$2.99 · 各地点を記事として · 地図ファイル · Creem</span></a>",
   "<a class=\"ktb-jn-b\" href=\"" + KML + "\" download=\"Korea_Local_Guide_Spots_109.kml\"><b class=\"ktb-jn-l\">109ピン地図ファイル（.kml）&nbsp;↗</b><span class=\"ktb-jn-v\">GoogleマップかGoogle Earth · 無料・メール不要</span></a>"),
  ("<p class=\"ktb-jn-more\"><b>パスは4種類、どれも任意です：</b>24時間 <b>$2.99</b>・72時間 <b>$4.99</b>・7日 <b>$6.99</b>・無期限 <b>$19.99</b> — 全109か所を1か所ずつ記事として、動線と地図ファイルまで。 <a href=\"#paid-packs\">実物のページと支払い方法</a>。</p>",
   "<p class=\"ktb-jn-more\"><b>すべて無料、買うものはありません：</b>全109か所の記事（営業時間・料金・韓国語名・2つの地図リンク）と、109ピン地図ファイル（.kml）。 <a href=\"#ktb-pass\">地図ファイルを受け取る</a>。</p>"),
  ("<div class=\"t\">プレビューマップ · 9か所を無料公開</div>", "<div class=\"t\">109か所 · すべて無料で公開中</div>"),
  ("<div class=\"m\">1日目ルート、韓国語名とNaverリンクつき。全109か所は期間パスで開きます。</div>",
   "<div class=\"m\">ソウル・釜山・済州の109か所、1か所ずつ営業時間・料金・地図リンクまで。登録も支払いもありません。</div>"),
  ("<div class=\"m\">入国チェック・交通費計算・1日目ルートの無料プレビュー。毎日確認している全109地点と韓国語フレーズ集はパックで解放。登録もインストールも不要です。</div>",
   "<div class=\"m\">入国チェック・交通費計算・109か所・韓国語39フレーズまで、ぜんぶ無料。登録もインストールも不要です。</div>"),
  ("無料で読めるのは、任意の24時間パス（$2.99〜）と、表示箇所に「sponsored」と記した提携リンクによるものです。",
   "無料で使えるのは、表示箇所に「sponsored」と記した提携リンクによるものです。"),
 ],
 "tw/index.html": [
  ("組合包內的冬季時間依此次核對更新。", "各處的冬季時間、價格與小撇步也依此次核對更新。"),
  ("<p>109 處 · 9 處免費</p>", "<p>109 處 · 全部免費</p>"),
  ("<small>免費 9 處・已核對 109 處</small>", "<small>109 處全部免費</small>"),
  ("and the sentence says what the $2.99 saves. */", "and the sentence says what the free map file gives. */"),
  ("<span class=\"kfr-tx\"><b>免費預覽地圖（9 處）</b><small>第一天路線・附韓文名與 Naver 連結</small></span>",
   "<span class=\"kfr-tx\"><b>109 釘點地圖檔</b><small>全部 109 處・.kml 匯入 Google 地圖・免費、免註冊</small></span>"),
  ("<p class=\"ktb-jn-cs\">只想知道今晚吃什麼，用下面的免費地圖工具，把第一天路線（第一天路線 7 處＋釜山、濟州樣本 2 處，109 處中共 9 處）按餐飲、咖啡、市場、區域篩選（免註冊）。付費72 小時通行證是給想把 109 個點全部放進自己地圖 App 的人。</p>",
   "<p class=\"ktb-jn-cs\">只想知道今晚吃什麼，用下面的地圖工具把全部 109 處（首爾、釜山、濟州）按餐飲、咖啡、市場、區域篩選，每一處都能看到營業時間、排隊與怎麼付錢。免註冊；109 釘點地圖檔還能全部放進自己的地圖 App。</p>"),
  ("<b class=\"ktb-jn-l\">現在看免費的 9 處&nbsp;↗</b><span class=\"ktb-jn-v\">第一天路線＋釜山・濟州 · 2026-12-14 核對</span>",
   "<b class=\"ktb-jn-l\">現在打開 109 處&nbsp;↗</b><span class=\"ktb-jn-v\">免費 · 2026-12-14 核對</span>"),
  ("<a data-ktb-placement=\"card\" class=\"ktb-jn-b\" href=\"/#ktb-pass\" target=\"_blank\" rel=\"noopener sponsored\"><b class=\"ktb-jn-l\">先從小份開始：24 小時・全部 109 處&nbsp;↗</b><span class=\"ktb-jn-v\">US$2.99 · 每一處都是完整條目 · 地圖檔 · Creem</span></a>",
   "<a class=\"ktb-jn-b\" href=\"" + KML + "\" download=\"Korea_Local_Guide_Spots_109.kml\"><b class=\"ktb-jn-l\">109 釘點地圖檔（.kml）&nbsp;↗</b><span class=\"ktb-jn-v\">Google 地圖或 Google Earth · 免費、免信箱</span></a>"),
  ("<p class=\"ktb-jn-more\"><b>通行證共 4 種，都可以不買：</b>24 小時 <b>$2.99</b>・72 小時 <b>$4.99</b>・7 天 <b>$6.99</b>・無期限 <b>$19.99</b> — 全部 109 處完整條目，含動線與地圖檔。 <a href=\"#paid-packs\">真實頁面與結帳方式</a>。</p>",
   "<p class=\"ktb-jn-more\"><b>全部免費，沒有東西要買：</b>109 處的完整條目（營業時間、價格、韓文名、兩個地圖連結）與 109 釘點地圖檔（.kml）。 <a href=\"#ktb-pass\">下載地圖檔</a>。</p>"),
  ("<p class=\"grp\">免費：9 處地點地圖（首爾 7＋釜山・濟州 2）</p>", "<p class=\"grp\">免費：109 處地點全部開放</p>"),
  ("<div class=\"t\">免費預覽地圖 · 9 處</div>", "<div class=\"t\">109 處 · 全部免費公開</div>"),
  ("<div class=\"m\">第一天路線，附韓文名與 Naver 連結。全部 109 處用期間通行證打開。</div>",
   "<div class=\"m\">首爾、釜山、濟州 109 處，每一處都有營業時間、價格與地圖連結。免註冊、免付費。</div>"),
  ("<div class=\"m\">入境檢查・交通費計算・第一天路線免費預覽。每天核對的 109 處與韓語句型組用付費組合解鎖。免註冊、免安裝。</div>",
   "<div class=\"m\">入境檢查・交通費計算・109 處・39 句韓語，全部免費。免註冊、免安裝。</div>"),
  ("本站免費，靠的是自選的 24 小時通行證（$2.99 起）與標示為贊助的聯盟連結。",
   "本站免費，靠的是標示為贊助的聯盟連結。"),
 ],
 "cn/index.html": [
  ("109 处已于 2026年12月14日 重新核对（当天上午重读 101 处）；组合包内的冬季时间依此次核对更新。",
   "109 处已于 2026年12月14日 重新核对（当天上午重读 101 处）；各处的冬季时间、价格与攻略也依此次核对更新。"),
  ("<p>109个地点 · 9个免费</p>", "<p>109 个地点 · 全部免费</p>"),
  ("<small>免费 9 处・已核对 109 处</small>", "<small>109 处全部免费</small>"),
  ("<span class=\"kfr-tx\"><b>免费预览地图（9 处・页面为英文）</b><small>第一天路线・附韩文名和 Naver 链接</small></span>",
   "<span class=\"kfr-tx\"><b>109 钉点地图文件</b><small>全部 109 处・.kml 导入 Google 地图・免费、免注册</small></span>"),
  ("<p class=\"ktb-jn-cs\">只想知道今晚吃什么，用下面的免费地图工具，把第一天路线（第一天路线 7 处＋釜山、济州样本 2 处，109 处中共 9 处）按餐饮、咖啡、市场、区域筛选（免注册）。付费72 小时通行证是给想把 109 个点全部放进自己地图 App 的人。</p>",
   "<p class=\"ktb-jn-cs\">只想知道今晚吃什么，用下面的地图工具把全部 109 处（首尔、釜山、济州）按餐饮、咖啡、市场、区域筛选，每一处都能看到营业时间、排队和怎么付钱。免注册；109 钉点地图文件还能全部放进自己的地图 App。</p>"),
  ("<b class=\"ktb-jn-l\">现在看免费的 9 处&nbsp;↗</b><span class=\"ktb-jn-v\">第一天路线＋釜山・济州 · 2026-12-14 核对</span>",
   "<b class=\"ktb-jn-l\">现在打开 109 处&nbsp;↗</b><span class=\"ktb-jn-v\">免费 · 2026-12-14 核对</span>"),
  ("<p class=\"ktb-jn-more\"><b>通行证共 4 种，都可以不买：</b>24 小时 <b>$2.99</b>·72 小时 <b>$4.99</b>·7 天 <b>$6.99</b>·无限期 <b>$19.99</b> — 全部 109 处完整条目，含动线与地图文件。 <a href=\"#paid-packs\">真实页面与结账方式</a>。</p>",
   "<p class=\"ktb-jn-more\"><b>全部免费，没有东西要买：</b>109 处的完整条目（营业时间、价格、韩文名、两个地图链接）与 109 钉点地图文件（.kml）。 <a href=\"#ktb-pass\">下载地图文件</a>。</p>"),
  ("下面先看 <b>9 处免费</b>（第一天路线 7 处＋釜山、济州各 1 处），全部 109 处用期间通行证在浏览器打开。",
   "<b>109 处全部免费</b>在浏览器里打开，每一处都有营业时间、价格和两个地图链接。"),
  ("<a class=\"tcard\" href=\"/free/\"><b>免费预览地图（第一天路线＋釜山・济州・共 9 处免费）</b><span>不用邮箱、不用注册，中国大陆可直接打开。每处带韩文名与 Naver、谷歌地图链接；加上釜山、济州共 9 处免费，其余 100 处用期间通行证打开。</span></a>",
   "<a class=\"tcard\" href=\"/hub/nearby/cn/\"><b>109 处地点（首尔 66・釜山 20・济州 23）</b><span>不用邮箱、不用注册，中国大陆可直接打开。每处带韩文名与 Naver、谷歌地图链接，营业时间、价格、排队和怎么付钱都写在条目里。</span></a>"),
  ("<a href=\"/hub/nearby/cn/\">附近 109 处（9 处免费）</a>", "<a href=\"/hub/nearby/cn/\">附近 109 处（全部免费）</a>"),
 ],
 "es/index.html": [
  ("<p>109 lugares · 9 gratis</p>", "<p>109 lugares · todos gratis</p>"),
  ("<p class=\"ktb-jn-more\"><b>Cuatro pases, todos opcionales:</b>", "<p class=\"ktb-jn-more\"><b>Todo gratis, nada que comprar:</b>"),
  ("<p class=\"ktb-jn-fine\">Pases digitales con Creem, impuestos incluidos; sin reembolso tras usar el pase (un cobro duplicado o un archivo roto se repone o se reembolsa en 7 días).</p>",
   "<p class=\"ktb-jn-fine\">Sin cuenta y sin pagos en esta página; los enlaces de afiliado están marcados y el precio que pagas es el mismo.</p>"),
  ("Se mantiene gratis con el pase opcional de 24 horas desde $2.99 y con los enlaces de afiliado, m",
   "Se mantiene gratis con los enlaces de afiliado, m"),
  ("and the sentence says what the $2.99 saves. */", "and the sentence says what the free map file gives. */"),
 ],
}


def main() -> int:
    for rel, pairs in PAIRS.items():
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        miss = []
        for a, b in pairs:
            if a in s:
                s = s.replace(a, b)
            else:
                miss.append(a[:70])
        lang = rel.split("/")[0]
        # the three locked feed cards become three real places
        old = LOCKED[lang]
        while old in s and NEWCARDS[lang]:
            s = s.replace(old, NEWCARDS[lang].pop(0), 1)
        if "ktb-fcard--locked" in s:
            miss.append("locked feed card left over")
        p.write_text(s, encoding="utf-8")
        print(rel, "unmatched:", len(miss))
        for m in miss:
            print("   ", m)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
