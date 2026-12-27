#!/usr/bin/env python3
"""818: generate G2N Transfer pages (5 langs) into the stage dir.
Static text only; the converter logic lives in assets/ktb-g2n-transfer.js.
"""
import json, os, html

# Cache-bust stamp derived from run date (same rule as gen_pages ASSET_VER);
# a hardcoded stamp regresses pages when regenerated after the daily bump.
VER = __import__('datetime').date.today().strftime('%Y%m%d') + 'a'


STAGE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://koreatravelbible.com"
CNBASE = "https://cn.koreatravelbible.com"

LANGS = {
 "en": dict(html_lang="en", path="/tools/map-bridge/", home="/en/",
   official="Korea Google Maps → Naver Map Transfer",
   title="Korea Google Maps → Naver Map Transfer (Free CSV)",
   desc="Move Google Maps saved places to Naver Map in bulk: drop a Takeout CSV and get Naver, Kakao, Amap and Baidu buttons. Free, no login.",
   trust="100% Free · No Login · Zero Server Upload (Your list stays on your phone)",
   intro="Google Maps saved places do not open well for walking in Korea. Drop your Google Takeout CSV (Saved Places.csv) or paste place names, and move each pin to Naver Map with one tap.",
   drop="Drop your Saved Places.csv here, or tap to choose a file",
   paste_label="Or paste place names / Google Maps links (one per line)",
   paste_ph="Myeongdong Kyoja\nOnion Seongsu\nhttps://www.google.com/maps/place/...",
   convert="Convert my list", demo="Try 5 popular Seoul spots",
   save_list="Keep & Use Inside Web App (Save to My Trip List)",
   share="Share my progress", share_list="Share this list with a friend", reset="Reset progress",
   clear_list="Clear all",
   short_note="Short maps.app.goo.gl links cannot be read here — open the link, copy the place name, paste it above.",
   how_title="How it works (1 minute)",
   how=[("Export from Google Takeout","Go to Google Takeout, choose Maps (your places), and download the archive."),
        ("Find Saved Places.csv","Unzip it and find Saved Places.csv or Want to go.csv."),
        ("Drop it here","Drop the CSV on this page — you get a checklist with one-tap Naver, Kakao, Amap and Baidu buttons for every place.")],
   q1='<p class="ktb-q1" id="maps-status"><strong>Google Maps in Korea — status 2026-12-27:</strong> On 2026-11-13 the Ministry of Land, Infrastructure and Transport confirmed the security conditions were met; Google&#x27;s target is to start walking and driving directions in Q1 2027, and they are not live yet. Even after launch, check the hours, break times and public-holiday closures we verify daily on Korea Travel Bible.</p>',
   guide_title="Will Google Maps work in Korea in 2027?",
   guide=["Not yet for walking or driving directions. On 2026-02-27 Korea conditionally approved exporting 1:5,000 high-precision map data, and on 2026-11-13 the transport ministry confirmed the security conditions were met. Google&#x27;s target is to launch walking and driving directions in Q1 2027 — not live yet as of 2026-12-27.",
          "Until then, Naver Map and KakaoMap remain the walking apps in Korea, which is why moving your saved pins matters."],
   faq=[("Is it free?","Yes — 100% free, no login, no account."),
        ("Does my list go to a server?","No. Everything runs in your browser (Zero Server Upload). Your CSV never leaves your phone."),
        ("How do I get my Google Maps saved places as CSV?","Use Google Takeout: select Maps (your places), download, unzip, and use Saved Places.csv."),
        ("Does it open in Naver and KakaoMap?","Yes — every row has Naver, Kakao, Amap and Baidu one-tap buttons."),
        ("Will Google Maps work in Korea in 2027?","Map data export was conditionally approved on 2026-02-27 and security conditions were confirmed on 2026-11-13. Google's target is to launch walking and driving directions in Q1 2027; as of 2026-12-27 they are not live yet. After launch, check daily-verified hours, break times and public-holiday closures on Korea Travel Bible."),
        ("What if a place matches the 109 checked spots?","You also get its Korean name, today's open/closed badge, and a link to the spot details.")],
   cards_title="More Free Seoul Tools — Korea Travel Bible",
   home_card="Open the Korea Travel Bible web app", add_home="Tip: Add to Home Screen to use it like an app — free, no install.",
   cards=["109 checked spots & open today","Korean order card · 39 phrases","Climate Card 1-day calculator (iOS)","Incheon Airport last-train checker","Seoul transit & quarantine alerts","Booking · affiliate hub (incl. Korea Grand Sale 2027)","Theme KML packs (Google My Maps import)","Free embed widget"],
   brand="Korea Travel Bible"),
 "ja": dict(html_lang="ja", path="/ja/tools/map-bridge/", home="/ja/",
   official="韓国 Googleマップ → Naverマップ 転送",
   title="韓国 Googleマップ → Naverマップ 転送（CSV一括・無料）",
   desc="Googleマップの保存スポットをNaverマップへ一括転送。Google TakeoutのCSVをドロップするだけで、Naver・Kakao・高德・百度ボタン付きチェックリストに。100%無料・ログイン不要・サーバー送信ゼロ。",
   trust="100%無料・ログイン不要・サーバー送信ゼロ（リストは端末内だけで処理）",
   intro="韓国ではGoogleマップの保存スポットが徒歩案内で使いにくいことがあります。Google TakeoutのCSV（Saved Places.csv）をドロップするか場所名を貼り付けて、ワンタップでNaverマップへ移しましょう。",
   drop="Saved Places.csvをここにドロップ、またはタップしてファイルを選択",
   paste_label="または場所名・Googleマップリンクを貼り付け（1行に1件）",
   paste_ph="明洞餃子\nオニオン聖水\nhttps://www.google.com/maps/place/...",
   convert="リストを変換", demo="ソウルの人気5スポットで試す",
   save_list="ウェブアプリ内で使う（My Trip Listに保存）",
   share="進み具合をシェア", share_list="このリストを友だちに送る", reset="進み具合をリセット",
   clear_list="全部消す",
   short_note="maps.app.goo.gl の短縮リンクはここでは読めません。リンクを開いて場所名をコピーし、上に貼り付けてください。",
   how_title="使い方（1分）",
   how=[("Google Takeoutで書き出す","Google Takeoutでマップ（保存した場所）を選んでダウンロードします。"),
        ("Saved Places.csvを探す","解凍して Saved Places.csv または Want to go.csv を探します。"),
        ("ここにドロップ","CSVをこのページにドロップすると、Naver・Kakao・高德・百度ボタン付きチェックリストになります。")],
   q1='<p class="ktb-q1" id="maps-status"><strong>韓国のGoogleマップ — 2026-12-27 時点の状況：</strong>2026-11-13 に国土交通部がセキュリティ条件の履行を確認しました。徒歩・車のルート案内は 2027 年第1四半期の開始目標で、まだ未提供です。開始後も、毎日確認している営業時間・休憩時間・祝日の休業は Korea Travel Bible での確認がおすすめです。</p>',
   guide_title="2027年に韓国でGoogleマップは使える？",
   guide=["徒歩・車のルート案内はまだです。2026-02-27に1:5,000高精度地図データの国外持ち出しが条件付きで許可され、2026-11-13に国土交通部がセキュリティ条件の履行を最終確認しました。徒歩・車のルート案内は2027年第1四半期の開始目標で、2026-12-27時点ではまだ未提供です。",
          "それまではNaverマップとKakaoMapが韓国の徒歩アプリです。だから保存ピンの転送が役立ちます。"],
   faq=[("無料ですか？","はい、100%無料・ログイン不要です。"),
        ("リストはサーバーに送られますか？","いいえ。すべてブラウザ内で処理します（サーバー送信ゼロ）。CSVは端末から出ません。"),
        ("保存スポットのCSVはどう取得しますか？","Google Takeoutでマップ（保存した場所）を選び、ダウンロード・解凍して Saved Places.csv を使います。"),
        ("NaverやKakaoMapで開けますか？","はい。各行にNaver・Kakao・高德・百度のワンタップボタンがあります。"),
        ("2027年に韓国でGoogleマップは使えますか？","2026-02-27に条件付き許可、2026-11-13にセキュリティ条件の履行確認。徒歩・車のルート案内は2027年第1四半期の開始目標で、2026-12-27時点ではまだ未提供です。開始後も、毎日確認している営業時間・休憩時間・祝日の休業は Korea Travel Bible で確認してください。"),
        ("109の検証スポットに一致すると？","韓国語名・本日の営業/休みバッジ・スポット詳細リンクが付きます。")],
   cards_title="無料ソウルツールをもっと — Korea Travel Bible",
   home_card="Korea Travel Bibleウェブアプリを開く", add_home="ヒント：ホーム画面に追加するとアプリのように使えます（無料・インストール不要）。",
   cards=["109スポット検証＆本日営業","韓国語注文カード・39フレーズ","気候同行カード1日券計算機（iOS）","仁川空港 終電チェッカー","ソウル交通・検疫アラート","予約・提携ハブ（2027コリアグランドセール含む）","テーマKML（Google My Maps取込）","無料埋め込みウィジェット"],
   brand="Korea Travel Bible"),
 "tw": dict(html_lang="zh-Hant", path="/tw/tools/map-bridge/", home="/tw/",
   official="韓國 Google地圖 → Naver地圖 一鍵轉入",
   title="韓國 Google地圖 → Naver地圖 一鍵轉入（CSV批量・免費）",
   desc="把 Google地圖 儲存地點批量轉到 Naver地圖：拖入 Google Takeout CSV，即得附 Naver、Kakao、高德、百度 按鈕的清單。100%免費・免登入・零上傳。",
   trust="100%免費・免登入・零伺服器上傳（你的清單只留在手機裡）",
   intro="在韓國，Google地圖的儲存地點步行導航不好用。拖入 Google Takeout CSV（Saved Places.csv）或貼上地點名稱，一鍵把每個圖釘轉到 Naver地圖。",
   drop="把 Saved Places.csv 拖到這裡，或點選檔案",
   paste_label="或貼上地點名稱 / Google地圖連結（一行一個）",
   paste_ph="明洞餃子\nOnion 聖水\nhttps://www.google.com/maps/place/...",
   convert="轉換我的清單", demo="試試首爾人氣 5 個地點",
   save_list="在網頁 App 內繼續用（存到 My Trip List）",
   share="分享我的進度", share_list="把這份清單傳給朋友", reset="重設進度",
   clear_list="全部清除",
   short_note="maps.app.goo.gl 短連結無法在此讀取 — 請開啟連結、複製地點名稱，再貼到上方。",
   how_title="使用方法（1分鐘）",
   how=[("從 Google Takeout 匯出","到 Google Takeout 選擇地圖（你的地點）並下載。"),
        ("找到 Saved Places.csv","解壓縮後找到 Saved Places.csv 或 Want to go.csv。"),
        ("拖到這裡","把 CSV 拖到本頁，即得附 Naver、Kakao、高德、百度 一鍵按鈕的清單。")],
   q1='<p class="ktb-q1" id="maps-status"><strong>韓國 Google地圖 — 2026-12-27 狀態：</strong>2026-11-13 國土交通部確認安全條件已履行；步行與開車路線導航目標在 2027 年第一季開通，目前尚未上線。開通後，每天核對的營業時間、休息時間與公休日休息，仍建議在 Korea Travel Bible 確認。</p>',
   guide_title="2027年韓國能用 Google地圖嗎？",
   guide=["步行與開車路線導航還不行。2026-02-27 韓國有條件批准 1:5,000 高精度地圖資料輸出，2026-11-13 國土交通部確認安全條件已履行。步行與開車路線導航的目標是在 2027 年第一季開通，截至 2026-12-27 尚未上線。",
          "在此之前，Naver地圖與 KakaoMap 仍是韓國步行主力，所以先把儲存圖釘轉過去最實用。"],
   faq=[("免費嗎？","是的，100%免費・免登入。"),
        ("我的清單會傳到伺服器嗎？","不會。全部在瀏覽器內處理（零上傳），CSV 不會離開你的手機。"),
        ("如何取得儲存地點 CSV？","用 Google Takeout 選擇地圖（你的地點），下載解壓後使用 Saved Places.csv。"),
        ("能在 Naver、KakaoMap 開啟嗎？","可以，每列都有 Naver、Kakao、高德、百度 一鍵按鈕。"),
        ("2027年韓國能用 Google地圖嗎？","2026-02-27 有條件批准、2026-11-13 安全條件確認；步行與開車路線導航的目標是在 2027 年第一季開通，截至 2026-12-27 尚未上線。開通後，每天核對的營業時間、休息時間與公休日休息，仍建議在 Korea Travel Bible 確認。"),
        ("若與 109 個驗證地點相符？","會附上韓文名稱、今日營業/休息標籤與地點詳情連結。")],
   cards_title="更多免費首爾工具 — Korea Travel Bible",
   home_card="開啟 Korea Travel Bible 網頁 App", add_home="小提示：加入主畫面就能像 App 一樣用（免費・免安裝）。",
   cards=["109 個驗證地點＆今日營業","韓文點餐卡・39 句會話","氣候同行卡 1 日券計算機（iOS）","仁川機場末班車檢查","首爾交通・檢疫提醒","預訂・合作中心（含 2027 韓國大促）","主題 KML（匯入 Google My Maps）","免費嵌入小工具"],
   brand="Korea Travel Bible"),
 "cn": dict(html_lang="zh-CN", path="/tools/map-bridge/", home="/",
   official="小红书清单 → 高德/百度 一键转入",
   title="小红书清单 → 高德/百度 一键转入（CSV批量・免费）",
   desc="把小红书收藏清单整段粘贴，或拖入 Google Takeout CSV，一键用高德、百度、Naver 打开每个地点。100%免费・免登录・零上传。",
   trust="100%免费・免登录・零服务器上传（你的清单只留在手机里）",
   intro="小红书收藏清单粘贴 → 高德/百度/Naver 一键打开。在韩国，Google地图的保存地点步行导航不好用：把小红书收藏的店名整段粘贴进来，或拖入 Google Takeout CSV（Saved Places.csv），一键把每个地点转到高德、百度或 Naver地图打开。",
   drop="把 Saved Places.csv 拖到这里，或点选文件",
   paste_label="或粘贴小红书收藏清单 / 地点名称 / Google地图链接（一行一家）",
   paste_ph="把小红书收藏的店名清单整段粘贴到这里（一行一家）→ 一键打开高德・百度・Naver\n明洞饺子\nOnion 圣水",
   convert="一键转入我的清单", demo="试试首尔热门 5 个地点",
   save_list="在网页 App 内继续用（存到 My Seoul List）",
   share="分享我的进度", share_list="把这份清单发给朋友", reset="重置进度",
   clear_list="全部清除",
   short_note="maps.app.goo.gl 短链接无法在此读取 — 请打开链接、复制地点名称，再贴到上方。",
   how_title="使用方法（1分钟）",
   how=[("从 Google Takeout 导出","到 Google Takeout 选择地图（你的地点）并下载。"),
        ("找到 Saved Places.csv","解压后找到 Saved Places.csv 或 Want to go.csv。"),
        ("拖到这里","把 CSV 拖到本页，即得附 Naver、Kakao、高德、百度 一键按钮的清单。")],
   q1='<p class="ktb-q1" id="maps-status"><strong>韩国地图数据开放状态（2026-12-27）：</strong>2026-11-13 韩国国土交通部确认安全条件已履行；步行・驾车路线导航目标在 2027 年第一季度开通，目前尚未开通。开通后，每天核验的营业时间・休息时间・公休日休息，仍建议在首尔攻略确认。</p>',
   guide_title="2027年韩国能用 Google地图吗？",
   guide=["步行与驾车路线导航还不行。2026-02-27 韩国有条件批准 1:5,000 高精度地图数据输出，2026-11-13 国土交通部确认安全条件已履行。步行与驾车路线导航目标在 2027 年第一季度开通，截至 2026-12-27 尚未开通。",
          "在此之前，Naver地图与 KakaoMap 仍是韩国步行主力，所以先把保存图钉转过去最实用。"],
   faq=[("免费吗？","是的，100%免费・免登录。"),
        ("我的清单会传到服务器吗？","不会。全部在浏览器内处理（零上传），CSV 不会离开你的手机。"),
        ("如何取得保存地点 CSV？","用 Google Takeout 选择地图（你的地点），下载解压后使用 Saved Places.csv。"),
        ("能在 Naver、KakaoMap 打开吗？","可以，每列都有 Naver、Kakao、高德、百度 一键按钮。"),
        ("2027年韩国能用 Google地图吗？","2026-02-27 有条件批准、2026-11-13 安全条件确认；步行与驾车路线导航目标在 2027 年第一季度开通，截至 2026-12-27 尚未开通。开通后，每天核验的营业时间・休息时间・公休日休息，仍建议在首尔攻略确认。"),
        ("若与 109 个验证地点相符？","会附上韩文名称、今日营业/休息标签与地点详情链接。")],
   cards_title="更多免费首尔工具 — 首尔攻略",
   home_card="打开首尔攻略网页 App", add_home="小提示：加入主屏幕就能像 App 一样用（免费・免安装）。",
   cards=["109 个验证地点＆今日营业","韩文点餐卡・39 句会话","气候同行卡 1 日券计算器（iOS）","仁川机场末班车检查","首尔交通・检疫提醒","预订・合作中心（含 2027 韩国大促）","主题 KML（导入 Google My Maps）","免费嵌入小工具"],
   brand="首尔攻略"),
 "es": dict(html_lang="es", path="/es/tools/map-bridge/", home="/es/",
   official="Transferir Google Maps → Naver Map Corea",
   title="Transferir Google Maps → Naver Map Corea (CSV gratis)",
   desc="Pasa tus lugares guardados de Google Maps a Naver Map en lote: suelta un CSV de Google Takeout y abre Naver, Kakao, Amap y Baidu. Gratis.",
   trust="100% gratis · Sin registro · Cero subida al servidor (tu lista se queda en tu móvil)",
   intro="En Corea, los lugares guardados de Google Maps no sirven bien para caminar. Suelta tu CSV de Google Takeout (Saved Places.csv) o pega nombres y pasa cada pin a Naver Map con un toque.",
   drop="Suelta tu Saved Places.csv aquí, o toca para elegir un archivo",
   paste_label="O pega nombres / enlaces de Google Maps (uno por línea)",
   paste_ph="Myeongdong Kyoja\nOnion Seongsu\nhttps://www.google.com/maps/place/...",
   convert="Convertir mi lista", demo="Probar 5 lugares populares de Seúl",
   save_list="Seguir dentro de la web app (Guardar en My Trip List)",
   share="Compartir mi progreso", share_list="Compartir esta lista con una amiga", reset="Reiniciar progreso",
   clear_list="Borrar todo",
   short_note="Los enlaces cortos maps.app.goo.gl no se pueden leer aquí: abre el enlace, copia el nombre y pégalo arriba.",
   how_title="Cómo funciona (1 minuto)",
   how=[("Exporta desde Google Takeout","En Google Takeout elige Maps (tus lugares) y descarga el archivo."),
        ("Busca Saved Places.csv","Descomprímelo y busca Saved Places.csv o Want to go.csv."),
        ("Suéltalo aquí","Suelta el CSV en esta página y obtén una lista con botones de Naver, Kakao, Amap y Baidu.")],
   q1='<p class="ktb-q1" id="maps-status"><strong>Google Maps en Corea — estado al 2026-12-27:</strong> El 2026-11-13 el Ministerio de Tierra, Infraestructura y Transporte confirmó las condiciones de seguridad; las direcciones a pie y en coche tienen como objetivo abrir en el primer trimestre de 2027 y todavía no están disponibles. Aun después de abrir, conviene confirmar en Korea Travel Bible los horarios, las pausas y los cierres en festivos que verificamos a diario.</p>',
   guide_title="¿Funcionará Google Maps en Corea en 2027?",
   guide=["Todavía no para direcciones a pie ni en coche. El 2026-02-27 Corea aprobó condicionalmente exportar datos de mapas 1:5,000, y el 2026-11-13 el ministerio confirmó las condiciones de seguridad. El objetivo es abrir las direcciones a pie y en coche en el primer trimestre de 2027; al 2026-12-27 todavía no están disponibles.",
          "Hasta entonces, Naver Map y KakaoMap siguen siendo las apps para caminar en Corea, por eso conviene mover tus pines guardados."],
   faq=[("¿Es gratis?","Sí — 100% gratis, sin registro."),
        ("¿Mi lista va a un servidor?","No. Todo funciona en tu navegador (cero subida). Tu CSV nunca sale de tu móvil."),
        ("¿Cómo consigo el CSV de lugares guardados?","Con Google Takeout: elige Maps (tus lugares), descarga, descomprime y usa Saved Places.csv."),
        ("¿Se abre en Naver y KakaoMap?","Sí — cada fila tiene botones de Naver, Kakao, Amap y Baidu."),
        ("¿Funcionará Google Maps en Corea en 2027?","Exportación aprobada condicionalmente el 2026-02-27 y seguridad confirmada el 2026-11-13. El objetivo es abrir las direcciones a pie y en coche en el primer trimestre de 2027; al 2026-12-27 todavía no están disponibles. Después de abrir, conviene confirmar en Korea Travel Bible los horarios, las pausas y los cierres en festivos que verificamos a diario."),
        ("¿Y si coincide con los 109 lugares verificados?","Verás su nombre en coreano, si abre hoy, y un enlace al detalle.")],
   cards_title="Más herramientas gratis de Seúl — Korea Travel Bible",
   home_card="Abrir la web app Korea Travel Bible", add_home="Consejo: Añadir a pantalla de inicio para usarla como app — gratis, sin instalar.",
   cards=["109 lugares verificados y abiertos hoy","Tarjeta de pedido en coreano · 39 frases","Calculadora Climate Card 1 día (iOS)","Último tren desde Incheon","Alertas de transporte y cuarentena","Reservas · hub de afiliados (incl. Korea Grand Sale 2027)","KML por temas (importar a Google My Maps)","Widget gratis para incrustar"],
   brand="Korea Travel Bible"),
}

# 830 Make Yours share-loop pilot: EN/TW exposed, JA/ES/CN design-ready (switch off).
MAKE_YOURS_PILOT = {"en", "tw"}
MAKE_YOURS = {
 "en": dict(badge="Seoul trip prep · 2 min", headline="Google Maps not working in Korea?",
   result="My list: {n} places → Naver ✓ · {k} are among 109 checked spots · {o} open today",
   trust="Free · No login · Your list never leaves your phone",
   watermark="koreatravelbible.com · Korea Travel Bible", checked="checked {date}",
   copy="Copy link", download="Download card", share_card="Share card",
   cta="Make yours →", cta_sub="Google Maps → Naver in 1 tap · free, no login"),
 "tw": dict(badge="首爾行前準備 · 2分鐘", headline="韓國 Google 地圖不能導航？",
   result="我的清單：{n} 個地點 → Naver ✓ ・{k} 個在 109 個實測景點內・今天營業 {o} 個",
   trust="免費・免登入・清單只存在你的手機",
   watermark="koreatravelbible.com · 首爾攻略", checked="確認日 {date}",
   copy="複製連結", download="下載卡片", share_card="分享卡片",
   cta="我也來做一份 →", cta_sub="Google 地圖 → Naver 一鍵轉入 · 免費・免登入"),
 "ja": dict(badge="ソウル旅行準備 · 2分", headline="韓国でGoogleマップが使えない？",
   result="私のリスト：{n}件 → Naver ✓ ・{k}件は109検証スポット内・本日営業 {o}件",
   trust="無料・ログイン不要・リストは端末内だけ",
   watermark="koreatravelbible.com · ソウル攻略", checked="確認日 {date}",
   copy="リンクをコピー", download="カードを保存", share_card="カードをシェア",
   cta="私も作る →", cta_sub="Googleマップ → Naver ワンタップ転送 · 無料・ログイン不要"),
 "es": dict(badge="Preparación Seúl · 2 min", headline="¿Google Maps no funciona en Corea?",
   result="Mi lista: {n} lugares → Naver ✓ · {k} están entre los 109 verificados · {o} abiertos hoy",
   trust="Gratis · Sin registro · Tu lista nunca sale de tu móvil",
   watermark="koreatravelbible.com · Korea Travel Bible", checked="verificado {date}",
   copy="Copiar enlace", download="Descargar tarjeta", share_card="Compartir tarjeta",
   cta="Haz la tuya →", cta_sub="Google Maps → Naver en 1 toque · gratis, sin registro"),
 "cn": dict(badge="首尔行前必做 · 1分钟", headline="小红书收藏的店，到了首尔怎么导航？",
   result="我的清单：{n} 家 → 一键转入 ✓ ・{k} 家在 109 个验证地点内・今天营业 {o} 家",
   trust="免费・免登录・清单只留在手机里",
   watermark="首尔攻略", checked="确认日 {date}",
   copy="复制链接", download="下载卡片", share_card="分享卡片",
   cta="我也来做一份 →", cta_sub="小红书清单 → 高德/百度 一键转入 · 免费・免登录"),
}
for _k, _v in MAKE_YOURS.items():
    LANGS[_k]["make_yours"] = _v

def card_links(lang):
    p = {"en":"", "ja":"/ja", "tw":"/tw", "es":"/es"}.get(lang, "")
    if lang == "cn":
        return [CNBASE+"/open-today/", CNBASE+"/tools/order-card/",
                CNBASE+"/tools/subway-cost-calc/?mode=ios-1day",
                CNBASE+"/tools/night-arrival/?mode=last-train",
                CNBASE+"/alerts/", CNBASE+"/hub/booking/",
                BASE+"/free/", CNBASE+"/embed/"]
    order = f"{p}/tools/order-card/" if p else "/tools/order-card/"
    return [f"{p}/open-today/" if p else "/open-today/", order,
            f"{p}/tools/subway-cost-calc/?mode=ios-1day",
            f"{p}/tools/night-arrival/?mode=last-train",
            f"{p}/alerts/" if p else "/alerts/",
            f"/hub/booking/{lang}/" if p else "/hub/booking/",
            "/free/", "/embed/"]

CSS = """body{font-family:system-ui,-apple-system,sans-serif;margin:0;background:#fdf8f3;color:#241d16;line-height:1.55}
main{max-width:760px;margin:0 auto;padding:20px 16px 56px;box-sizing:border-box}
h1{font-size:28px;line-height:1.25;margin:8px 0}
.badge{display:inline-block;background:#ff5a3c;color:#fff;font-weight:700;border-radius:999px;padding:4px 12px;font-size:14px}
.trust{font-size:19px;font-weight:800;background:#fff3ec;border:1px solid #ffd9c9;border-radius:14px;padding:12px 14px}
.drop{display:flex;align-items:center;justify-content:center;min-height:88px;border:2px dashed #e8b79d;border-radius:16px;background:#fff;padding:16px;text-align:center;cursor:pointer;font-size:17px;font-weight:700}
.drop.is-over{background:#fff0e6;border-color:#ff5a3c}
textarea{width:100%;min-height:110px;font-size:17px;padding:12px;border:1px solid #d8cfc4;border-radius:14px;box-sizing:border-box}
label{font-weight:700;display:block;margin:18px 0 8px}
.btnrow{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0}
button.big,a.big{min-height:52px;display:inline-flex;align-items:center;padding:0 20px;border-radius:999px;border:1px solid #d8cfc4;background:#fff;color:inherit;font-size:17px;font-weight:700;cursor:pointer;text-decoration:none}
button.go{background:#ff5a3c;color:#fff;border:0}
.g2n-row{background:#fff;border:1px solid #eadfce;border-radius:16px;padding:14px;margin:10px 0}
.g2n-row.is-done{opacity:.55}.g2n-row.is-done strong{text-decoration:line-through}
.g2n-sub{display:block;color:#6b5d4f;font-size:15px}
.g2n-note{display:block;color:#8a7a68;font-size:14px}
.g2n-badge{display:inline-block;border-radius:999px;padding:2px 10px;font-size:13px;font-weight:700;margin-top:6px;background:#eee}
.g2n-badge-open{background:#e2f4e4}.g2n-badge-closed_today{background:#fbe3e0}.g2n-badge-notice{background:#fff1cf}
.g2n-btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.g2n-btn{min-height:44px;display:inline-flex;align-items:center;padding:0 16px;border-radius:999px;border:1px solid #d8cfc4;background:#fff;color:inherit;text-decoration:none;font-size:16px;cursor:pointer}
.g2n-btn-main{background:#03c75a;color:#fff;border-color:#03c75a;font-weight:800}
.progress{height:12px;background:#f0e4d6;border-radius:999px;overflow:hidden;margin:8px 0}
#g2n-progress-bar{height:100%;width:0;background:#ff5a3c;transition:width .3s}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media(max-width:520px){.cards{grid-template-columns:1fr}}
.card{display:block;background:#fff;border:1px solid #eadfce;border-radius:16px;padding:16px;min-height:44px;color:inherit;text-decoration:none;font-weight:700;font-size:17px}
table{border-collapse:collapse;width:100%;background:#fff}
td,th{border:1px solid #eadfce;padding:10px;text-align:left}
.tblwrap{overflow-x:auto}
footer{color:#8a7a68;font-size:14px;margin-top:36px}
.my-banner{display:flex;align-items:center;gap:10px;max-height:72px;box-sizing:border-box;background:#3f6b55;color:#fff;border-radius:16px;padding:10px 14px;margin:0 0 14px}
.my-banner[hidden]{display:none}
.my-banner button{font:inherit;color:inherit;background:none;border:0;cursor:pointer;padding:0;text-align:left}
.my-cta{font-size:19px;font-weight:800;min-height:44px}
.my-sub{display:block;font-size:13px;font-weight:600;opacity:.92}
.my-close{margin-left:auto;font-size:20px;min-width:44px;min-height:44px;text-align:center}
.my-card{background:#FAF7F2;border:2px solid #3f6b55;border-radius:22px;padding:20px;max-width:350px;width:calc(100% - 40px);box-sizing:border-box;overflow-wrap:anywhere;margin:14px 0}
.my-card .my-badge{display:inline-block;background:#3f6b55;color:#fff;font-weight:700;border-radius:999px;padding:4px 12px;font-size:14px}
.my-card h2{font-size:24px;line-height:1.3;margin:12px 0 8px;color:#241d16}
.my-result{color:#a9512c;font-weight:700;font-size:17px;display:flex;flex-wrap:wrap;gap:4px}
.my-trust{color:#3f6b55;font-weight:600;font-size:15px}
.my-checked{color:#6b5d4f;font-size:14px}
.my-watermark{font-weight:800;font-size:15px;color:#241d16}
.my-btns{display:flex;flex-wrap:wrap;gap:10px;margin:10px 0}
.my-btns button{min-height:48px;padding:0 18px;border-radius:999px;border:1px solid #3f6b55;background:#fff;color:#3f6b55;font-size:16px;font-weight:700;cursor:pointer}
.my-btns button.my-primary{background:#a9512c;border-color:#a9512c;color:#fff}
.ktb-q1{margin:12px 0 0;padding:10px 14px;border:1px solid #ffd9c9;border-left:4px solid #ff5a3c;border-radius:12px;background:#fff6f0;font-size:15px;line-height:1.55}"""

def esc(s): return html.escape(s, quote=True)

def page(lang, d):
    url = (CNBASE if lang == "cn" else BASE) + d["path"]
    alt = "".join(
        f'<link rel="alternate" hreflang="{h}" href="{u}">'
        for h, u in [("en", BASE+"/tools/map-bridge/"), ("ja", BASE+"/ja/tools/map-bridge/"),
                     ("zh-Hant", BASE+"/tw/tools/map-bridge/"), ("es", BASE+"/es/tools/map-bridge/"),
                     ("zh-Hans", CNBASE+"/tools/map-bridge/"), ("x-default", BASE+"/tools/map-bridge/")])
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": d["official"],
             "totalTime": "PT1M",
             "step": [{"@type": "HowToStep", "name": n, "text": t} for n, t in d["how"]]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}
    links = card_links(lang)
    card_ids = ["open_today","order_card","subway_calc","night_arrival","alerts","booking_hub","kml","embed"]
    cards = "".join(
        f'<a class="card" href="{esc(u)}" data-g2n-card="{cid}">{esc(label)}</a>'
        for u, label, cid in zip(links, d["cards"], card_ids))
    home_url = (CNBASE + "/") if lang == "cn" else d["home"]
    faq_html = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in d["faq"])
    how_html = "".join(f"<li><strong>{esc(n)}</strong> — {esc(t)}</li>" for n, t in d["how"])
    guide_html = "".join(f"<p>{esc(g)}</p>" for g in d["guide"])
    static_only = False  # 819: CN is interactive too
    my = d["make_yours"] if lang in MAKE_YOURS_PILOT else None
    banner_html = f"""
<div class="my-banner" id="g2n-make-yours" hidden>
<button class="my-cta" id="g2n-make-yours-cta" type="button">{esc(my['cta'])}<span class="my-sub">{esc(my['cta_sub'])}</span></button>
<button class="my-close" id="g2n-make-yours-close" type="button" aria-label="Close">×</button>
</div>""" if my else ""
    card_html = f"""
<section id="g2n-result-card" hidden data-result-template="{esc(my['result'])}" data-checked-template="{esc(my['checked'])}">
<div class="my-card">
<span class="my-badge">{esc(my['badge'])}</span>
<h2>{esc(my['headline'])}</h2>
<p class="my-result" id="g2n-card-result"></p>
<p class="my-trust">{esc(my['trust'])}</p>
<p class="my-checked" id="g2n-card-checked"></p>
<p class="my-watermark">{esc(my['watermark'])}</p>
</div>
<div class="my-btns">
<button class="my-primary" id="g2n-copy-link" type="button">{esc(my['copy'])}</button>
<button id="g2n-download-card" type="button">{esc(my['download'])}</button>
<button id="g2n-share-card" type="button" hidden>{esc(my['share_card'])}</button>
</div></section>""" if my else ""
    share_list_btn = "" if my else f'<button class="big" id="g2n-share-list" type="button">{esc(d["share_list"])}</button>'
    converter = f"""{banner_html}
<p class="trust">{esc(d['trust'])}</p>
<p>{esc(d['intro'])}</p>
<label class="drop" id="g2n-drop" for="g2n-file">{esc(d['drop'])}</label>
<input id="g2n-file" data-clarity-mask="true" type="file" accept=".csv,text/csv" style="position:absolute;left:-9999px">
<label for="g2n-paste">{esc(d['paste_label'])}</label>
<textarea id="g2n-paste" data-clarity-mask="true" placeholder="{esc(d['paste_ph'])}"></textarea>
<p style="font-size:14px">{esc(d['short_note'])}</p>
<div class="btnrow">
<button class="big go" id="g2n-convert" type="button">{esc(d['convert'])}</button>
<button class="big" id="g2n-demo" type="button">{esc(d['demo'])}</button>
</div>
<p id="g2n-msg" role="status"></p>
<div id="g2n-actions" hidden>
<p id="g2n-count" style="font-weight:800;font-size:19px"></p>
<div class="progress"><div id="g2n-progress-bar"></div></div>
<div class="btnrow">
<button class="big go" id="g2n-save-list" type="button">{esc(d['save_list'])}</button>
<button class="big" id="g2n-share" type="button">{esc(d['share'])}</button>
{share_list_btn}
<button class="big" id="g2n-reset" type="button">{esc(d['reset'])}</button>
</div></div>{card_html}
<div id="g2n-results" data-clarity-mask="true" aria-live="polite"></div>
<section id="g2n-my-list-wrap" data-clarity-mask="true" hidden>
<h2 id="g2n-my-list-count">My Seoul List</h2>
<div id="g2n-my-list"></div>
<div class="btnrow"><button class="big" id="g2n-clear-list" type="button">{esc(d['clear_list'])}</button></div>
</section>"""
    if static_only:
        converter = f"""
<p class="trust">{esc(d['trust'])}</p>
<p>{esc(d['intro'])}</p>
<p>{esc(d['drop'])} · {esc(d['demo'])}</p>
<p>{esc(d['short_note'])}</p>
<p><a class="big go" href="{BASE}/tools/map-bridge/">{esc(d['convert'])} →</a></p>"""
    card_script = f'\n<script src="/assets/ktb-share-card.js?v={VER}" defer></script>' if my else ""
    scripts = "" if static_only else f"""
<script src="/assets/ktb-share.js?v={VER}" defer></script>{card_script}
<script src="/assets/ktb-g2n-transfer.min.js?v={VER}" defer></script>
<script>document.addEventListener('click',function(e){{var a=e.target.closest('[data-g2n-card]');if(a&&window.gtag&&!/[?&]qa=1/.test(location.search))gtag('event','cta_click',{{placement:'g2n_bottom_cards',destination:a.getAttribute('data-g2n-card'),lang:'{lang}'}});}});</script>"""
    ga = f"""
<link rel="stylesheet" href="/assets/ktb-tabbar.css?v={VER}">
<script defer src="/assets/ktb-analytics.js?v={VER}"></script>
<script defer src="/assets/ktb-install.js?v={VER}"></script>
<script defer src="/assets/ktb-tabbar.js?v={VER}"></script>
<script defer src="/assets/ktb-lang-link.js?v={VER}"></script>"""
    return f"""<!DOCTYPE html>
<html lang="{d['html_lang']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(d['title'] if lang in ('en','es') else d['title'] + ' | ' + d['brand'])}</title>
<meta name="description" content="{esc(d['desc'])}">
<link rel="canonical" href="{url}">{alt}
<meta property="og:title" content="{esc(d['title'] if lang in ('en','es') else d['title'] + ' | ' + d['brand'])}">
<meta property="og:site_name" content="{esc(d['brand'])}">
<meta name="twitter:title" content="{esc(d['title'] if lang in ('en','es') else d['title'] + ' | ' + d['brand'])}">
<meta name="twitter:description" content="{esc(d['desc'])}">
<meta property="og:description" content="{esc(d['desc'])}">
<meta property="og:url" content="{url}"><meta property="og:type" content="website">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">{json.dumps(howto, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faq, ensure_ascii=False)}</script>{ga}
<style>{CSS}</style>
</head><body><main>
<span class="badge">{"高德 / 百度 / Naver" if lang == "cn" else "G2N Transfer"}</span>
<h1>{esc(d['official'])}</h1>
{d['q1']}
{converter}
<h2>{esc(d['how_title'])}</h2>
<ol>{how_html}</ol>
<h2>{esc(d['guide_title'])}</h2>
{guide_html}
<div class="tblwrap"><table>
<tr><th>Google Maps</th><th>Naver Map / KakaoMap</th></tr>
<tr><td>Directions targeted for Q1 2027; not live yet (checked 2026-12-27)</td><td>Walking directions available now in Korea</td></tr>
</table></div>
{faq_html}
<h2>{esc(d['cards_title'])}</h2>
<p><a class="big go" href="{esc(home_url)}">{esc(d['home_card'])} →</a></p>
<p>{esc(d['add_home'])}</p>
<div class="cards">{cards}</div>
<footer>{esc(d['official'])} — {esc(d['brand'])} · koreatravelbible.com · 109 · 100% free · no login</footer>
</main>{scripts}
</body></html>
"""

def main():
    out_paths = {"en": "tools/map-bridge/index.html", "ja": "ja/tools/map-bridge/index.html",
                 "tw": "tw/tools/map-bridge/index.html", "es": "es/tools/map-bridge/index.html",
                 "cn": "cn/tools/map-bridge/index.html"}
    for lang, rel in out_paths.items():
        p = os.path.join(STAGE, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(page(lang, LANGS[lang]))
        print(rel, os.path.getsize(p))
    # min.js: header comment stripped, blank lines removed (source stays readable)
    src = open(os.path.join(STAGE, "assets/ktb-g2n-transfer.js"), encoding="utf-8").read()
    body = src.split("*/", 1)[1] if "*/" in src else src
    lines = [ln.rstrip() for ln in body.splitlines() if ln.strip()]
    minjs = "/* Korea Travel Bible G2N Transfer — koreatravelbible.com */\n" + "\n".join(lines) + "\n"
    with open(os.path.join(STAGE, "assets/ktb-g2n-transfer.min.js"), "w", encoding="utf-8") as f:
        f.write(minjs)
    print("min.js", len(minjs.encode()))

if __name__ == "__main__":
    main()
