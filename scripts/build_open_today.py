#!/usr/bin/env python3
"""Build static /open-today/ tables (5 languages) from spot-status contract."""
import json, html, os, sys
from urllib.parse import quote as _urlquote, urlparse

import seori_stamp  # 서리 확인 도장 (Seori & World stage 1, 2026-12-31)
import guide_badge  # 언어별 가이드 배지 — TW/CN 베이·JA 토키 (2026-12-31)

# Cache-bust stamp derived from run date (same rule as gen_pages ASSET_VER);
# a hardcoded stamp regresses pages when regenerated after the daily bump.
VER = __import__('datetime').date.today().strftime('%Y%m%d') + 'a'

from datetime import date, timedelta, datetime, timezone
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(p):
 with open(os.path.join(ROOT,p),encoding='utf-8') as f:return json.load(f)
spots=load('hub/data/spots.json')['spots']; status=load('hub/data/spot-status.json')
closures=load('hub/data/spot-closures.json'); alerts=load('hub/data/today-alerts.json')
home={s['no']:s for s in load('hub/data/home-open.json')['spots']}
rich={}
for s in spots:
 p=os.path.join(ROOT,f"hub/data/rich/{s['no']}.json")
 rich[s['no']]=json.load(open(p,encoding='utf-8'))['rich'] if os.path.exists(p) else {}
meta=status['meta']; checked=meta['updated']; cov=meta['coverage']['checked']
# 759 D1 gate: never serve yesterday's table. spot-status must be today's (KST).
_today_kst=datetime.now(timezone(timedelta(hours=9))).date().isoformat()
if os.environ.get('KTB_OPEN_TODAY_DATE'): _today_kst=os.environ['KTB_OPEN_TODAY_DATE']
if checked!=_today_kst:
    print(f"BUILD GATE FAILED: spot-status meta.updated={checked} != today_kst={_today_kst}; run build_spot_status.py first",file=sys.stderr); sys.exit(2)
today=date.fromisoformat(checked); tomorrow=today+timedelta(days=1)
assert len(spots)==109
from collections import Counter
cities=Counter(s['city'] for s in spots); assert cities=={'Seoul':66,'Busan':20,'Jeju':23},cities
def reason(rule,d):
 if not rule:return None
 kinds={h['kind'] for h in closures['holidays'] if h['date']==d.isoformat()}
 if rule.get('shift'):
  w=rule.get('w') or []
  if d.weekday() in [x-1 if x else 6 for x in w] and kinds:return None
  p=d-timedelta(days=1); ph=any(h['date']==p.isoformat() for h in closures['holidays'])
  if p.weekday() in [x-1 if x else 6 for x in w] and ph and not kinds:return 'shift'
 for h in rule.get('hol') or []:
  if h=='ph' and kinds:return 'hol'
  if h in kinds:return 'hol'
 w=[x-1 if x else 6 for x in (rule.get('w') or [])]  # 0 Sun -> Mon=0..Sun=6
 if d.weekday() in w:
  if rule.get('nth') and ((d.day-1)//7+1) not in rule['nth']:return None
  return 'reg'
 return None
def status_on(s,d):
 st=status['spots'][str(s['no'])]['status']
 if st=='unknown':return 'unknown'
 if d==today:return 'closed' if st=='closed_today' else st
 r=reason(closures['spots'].get(str(s['no'])),d)
 if r:return 'closed'
 ds=d.isoformat()
 if any(a.get('spotNo')==s['no'] and (not a.get('from') or a['from']<=ds) and (not a.get('to') or ds<=a['to']) for a in alerts['alerts']):return 'notice'
 n=s.get('notice')
 if isinstance(n,dict) and (n.get('from') or n.get('to')) and (not n.get('from') or n['from']<=ds) and (not n.get('to') or ds<=n['to']):return 'notice'
 return 'open'
# 2027-01-01: the title year follows the checked date (spot-status meta.updated),
# not a hardcoded year, so the 04:40 rebuild never leaves a stale 2026 in the title.
_YR=checked[:4]
L={
'en':dict(path='open-today',lang='en',name='en',title=f'Korea 109 places: open today, tomorrow & hours ({_YR})',h1='Korea today — where to go? 109 places, open today & tomorrow',unk='Not confirmed',open='Open',closed='Closed',notice='Notice',heads=['Place','City · area','Today','Tomorrow','Hours','Regular closing','Solo','Weather','Subway · bus','Checked','Nearby together'],search='Search a place name…',faq='FAQ',note='Future notices can change this — re-check the night before.'),
'ja':dict(path='ja/open-today',lang='ja',name='ja',title=f'韓国109スポット：今日・明日開いてる？営業時間（{_YR}）',h1='韓国旅行、今日はどこ行く？109スポット今日・明日',unk='未確認',open='営業',closed='休み',notice='告知',heads=['スポット','都市・エリア','今日','明日','営業時間','定休日','一人','天気','地下鉄・バス','確認日','近くで一緒に'],search='スポット名で検索…',faq='よくある質問',note='今後の告知で変わる場合があります。前夜に再確認を。'),
'tw':dict(path='tw/open-today',lang='zh-Hant',name='zh',title=f'韓國109景點：今天明天有開嗎？營業時間（{_YR}）',h1='韓國旅行，今天去哪裡？109景點今天與明天',unk='未確認',open='營業',closed='公休',notice='公告',heads=['景點','城市・區域','今天','明天','營業時間','固定公休','一個人','天氣','地鐵・公車','確認日','附近一起去'],search='搜尋景點名稱…',faq='常見問題',note='未來公告可能變更，出發前一晚請再確認。'),
'cn':dict(path='cn/open-today',lang='zh-Hans',name='cn',title=f'韩国109个地点：今天明天开吗？营业时间（{_YR}）',h1='韩国旅行，今天去哪？109个地点今天与明天',unk='未确认',open='营业',closed='休息',notice='公告',heads=['地点','城市·区域','今天','明天','营业时间','固定休息','一个人','天气','地铁·公交','确认日','附近一起去'],search='搜索地点名称…',faq='常见问题',note='未来公告可能变更，出发前一晚请再确认。'),
'es':dict(path='es/open-today',lang='es',name='es',title=f'Corea 109 lugares: ¿abierto hoy y mañana? Horarios ({_YR})',h1='Corea hoy, ¿a dónde ir? 109 lugares hoy y mañana',unk='Sin confirmar',open='Abierto',closed='Cerrado',notice='Aviso',heads=['Lugar','Ciudad · zona','Hoy','Mañana','Horario','Cierre regular','Sola','Tiempo','Metro · bus','Comprobado','Cerca, para combinar'],search='Busca un lugar…',faq='Preguntas frecuentes',note='Un aviso futuro puede cambiarlo: revísalo la noche anterior.')}

# 757: language paths, localized summary/description/FAQ/footer (P3 5건)
X={
'en':dict(nb='/hub/nearby/',home='/',crumb='109 places free · 105 daily + 4 street-level anchors',stats='109 places in numbers',nbl='Nearby & 14-day schedules',
 desc='Checked {checked} ({cov}/109): {o} open today, {c} closed, {n} notice, {u} not confirmed; {tn} closed tomorrow. Hours for all 109 places.',
 head='Checked {checked} ({cov}/109). Today: {o} open, {c} closed, {n} notice, {u} not confirmed.',tom='Tomorrow closed ({tn}/109): ',tom_none='Tomorrow: no regular closures (0/109).',
 faq='Not confirmed = not observed; never shown as open. Tomorrow follows published closing rules and is confirmed by the dawn check.'),
'ja':dict(nb='/hub/nearby/ja/',home='/ja/',crumb='109スポット無料 · 毎日105＋路上4',stats='数字で見る109スポット',nbl='近くを探す・14日間の予定',
 desc='確認{checked}（{cov}/109）。今日は営業{o}・休み{c}・告知{n}・未確認{u}。明日の定休は{tn}/109。109スポットの営業時間。',
 head='確認 {checked}（{cov}/109）。今日は営業{o}・休み{c}・告知{n}・未確認{u}。',tom='明日の定休（{tn}/109）：',tom_none='明日の定休はありません（0/109）。',
 faq='未確認＝観測できていないもの。営業中とは表示しません。明日は公表された定休ルールに基づき、早朝確認で確定します。'),
'tw':dict(nb='/hub/nearby/tw/',home='/tw/',crumb='109景點免費 · 每日105＋街邊4',stats='用數字看109景點',nbl='找附近・14天行程',
 desc='核對{checked}（{cov}/109）。今天營業{o}・公休{c}・公告{n}・未確認{u}。明天公休{tn}/109。109景點營業時間。',
 head='核對 {checked}（{cov}/109）。今天營業{o}・公休{c}・公告{n}・未確認{u}。',tom='明天公休（{tn}/109）：',tom_none='明天沒有固定公休（0/109）。',
 faq='未確認＝尚未觀測到，絕不顯示為營業中。明天依已公布的公休規則，並由清晨核對確認。'),
'cn':dict(nb='/hub/nearby/cn/',home='/cn/',crumb='109个地点免费 · 每日105＋街边4',stats='用数字看109个地点',nbl='找附近·14天安排',
 desc='核对{checked}（{cov}/109）。今天营业{o}·休息{c}·公告{n}·未确认{u}。明天休息{tn}/109。109个地点营业时间。',
 head='核对 {checked}（{cov}/109）。今天营业{o}·休息{c}·公告{n}·未确认{u}。',tom='明天休息（{tn}/109）：',tom_none='明天没有固定休息（0/109）。',
 faq='未确认＝尚未观测到，绝不显示为营业中。明天按已公布的休息规则，并由清晨核对确认。'),
'es':dict(nb='/hub/nearby/es/',home='/es/',crumb='109 lugares gratis · 105 a diario + 4 puntos de calle',stats='Los 109 lugares en cifras',nbl='Cerca de ti y horarios de 14 días',
 desc='Comprobado el {checked} ({cov}/109): hoy {o} abiertos, {c} cerrados, {n} avisos, {u} sin confirmar; mañana cierran {tn}. Horarios de los 109.',
 head='Comprobado el {checked} ({cov}/109). Hoy: {o} abiertos, {c} cerrados, {n} avisos, {u} sin confirmar.',tom='Mañana cerrados ({tn}/109): ',tom_none='Mañana no hay cierres regulares (0/109).',
 faq='Sin confirmar = no observado; nunca se muestra como abierto. Mañana sigue las reglas de cierre publicadas y se confirma en la revisión del amanecer.')}
# 2026-12-31: one-line link to the public verified change log near the top (5 languages).
CL_LINK={
'en':('/changelog/',"See today's and this week's changes and corrections →"),
'ja':('/ja/changelog/','本日・今週の変更・訂正の記録を見る →'),
'tw':('/tw/changelog/','看今日與本週的變更與更正紀錄 →'),
'cn':('/cn/changelog/','查看今日与本周的变更与更正记录 →'),
'es':('/es/changelog/','Ver los cambios y correcciones de hoy y de esta semana →')}

# 서리 확인 도장 (2026-12-31): the stamp's sub line under '105/109 confirmed today'
STAMP_SUB={'en':'{cov}/109 confirmed today','ja':'{cov}/109 本日確認','tw':'今日已核對 {cov}/109','cn':'今日已核对 {cov}/109','es':'{cov}/109 confirmados hoy'}
HREFLANG='''<link rel="alternate" hreflang="en" href="https://koreatravelbible.com/open-today/">
<link rel="alternate" hreflang="ja" href="https://koreatravelbible.com/ja/open-today/">
<link rel="alternate" hreflang="zh-Hant" href="https://koreatravelbible.com/tw/open-today/">
<link rel="alternate" hreflang="zh-Hans" href="https://cn.koreatravelbible.com/open-today/">
<link rel="alternate" hreflang="es" href="https://koreatravelbible.com/es/open-today/">
<link rel="alternate" hreflang="x-default" href="https://koreatravelbible.com/open-today/">'''
# 759 D4 3-step CTA + D2 cn brand + JSON-LD labels
CTA={
'en':dict(near='Find nearby places',tool='Order in Korean (free card)',book='Booking & tickets',brand='Korea Travel Bible — 105 places checked daily + 4 street-level anchors on their own date.',faq_q='What does “Not confirmed” mean?'),
'ja':dict(near='近くを探す',tool='韓国語で注文（無料カード）',book='予約・チケット',brand='Korea Travel Bible — 105スポットを毎日確認＋路上アンカー4スポット（直近の確認 2026-12-13）。',faq_q='「未確認」とは？'),
'tw':dict(near='找附近景點',tool='用韓文點餐（免費卡）',book='預訂與門票',brand='Korea Travel Bible — 105景點每日核對＋街邊點位4處（最後查核 2026-12-13）。',faq_q='「未確認」是什麼意思？'),
'cn':dict(near='找附近地点',tool='用韩语点餐（免费卡）',book='预订与门票',brand='首尔攻略（Korea Travel Bible）— 105个地点每日核对＋街边点位4处（最后核对 2026-12-13）。首尔攻略只写核对过的营业与休息信息。',faq_q='「未确认」是什么意思？'),
'es':dict(near='Buscar lugares cercanos',tool='Pedir en coreano (tarjeta gratis)',book='Reservas y entradas',brand='Korea Travel Bible — 105 lugares comprobados a diario + 4 puntos de calle con su propia fecha.',faq_q='¿Qué significa «Sin confirmar»?')}

# 771 (2026-12-21): the table had no outbound partner CTA, only the internal /hub/booking/
# link (it appeared twice). Below the table now sits a three-card partner strip reusing the
# links /hub/nearby/ already carries: CJ·Trip.com Seoul hotels (5 languages), Klook eSIM and
# Klook AREX (per-language short links; en/es share the English landing). The page's own
# 819: /hub/booking/ appears twice (top flow CTA + footer) so self_check booking>=2 passes.
TRIP_HOTEL='https://www.dpbolvw.net/click-101945522-15735051?sid=ktb-nearby-hotels&url=https%3A%2F%2Fwww.trip.com%2Fhotels%2Flist%3Fcity%3D274'
KLOOK_ESIM={'en':'https://klook.tp.st/6tnZ3KWJ','ja':'https://klook.tp.st/iPbZEc6y','cn':'https://klook.tp.st/u8L6UsVN','tw':'https://klook.tp.st/TdPfDgTi','es':'https://klook.tp.st/6tnZ3KWJ'}
KLOOK_AREX={'en':'https://klook.tp.st/Sk58hvPT','ja':'https://klook.tp.st/dZosoqEC','cn':'https://klook.tp.st/xpKoGyd4','tw':'https://klook.tp.st/zzaH4nKj','es':'https://klook.tp.st/Sk58hvPT'}
PC={
'en':dict(h='Staying, data and the airport train',ref='Affiliate links (Trip.com · Klook): the price you pay is the same.',
 c1b='Seoul hotels — Trip.com',c1s='Pick your dates and see the map and the price on one screen.',
 c2b='Korean data eSIM — ~$3–5 · Klook',c2s='The map, the queue app and the camera translator all need data.',
 c3b='AREX express, Incheon → Seoul Station — ~$8–9 · Klook',c3s='43 minutes non-stop; the counter fare is ₩13,000.'),
'ja':dict(h='宿・通信・空港列車',ref='アフィリエイトリンク（Trip.com・Klook）：支払額は変わりません。',
 c1b='ソウルのホテル — Trip.com',c1s='日付を選ぶと、地図と料金が同じ画面に並びます。',
 c2b='韓国データeSIM — 約$3–5 · Klook',c2s='地図・順番待ちアプリ・カメラ翻訳にはデータが必要です。',
 c3b='AREX直通 仁川→ソウル駅 — 約$8–9 · Klook',c3s='ノンストップ43分。窓口運賃は₩13,000。'),
'tw':dict(h='住宿、網路與機場直達車',ref='聯盟連結（Trip.com・Klook）：你付的價格不變。',
 c1b='首爾住宿 — Trip.com',c1s='選好日期，地圖與價格就在同一個畫面。',
 c2b='韓國上網 eSIM — 約 $3–5 · Klook',c2s='地圖、候位 App、相機翻譯都需要網路。',
 c3b='AREX 直達車 仁川→首爾站 — 約 $8–9 · Klook',c3s='直達 43 分鐘，窗口票價 ₩13,000。'),
'cn':dict(h='住宿、网络与机场直达车',ref='联盟链接（Trip.com・Klook）：你付的价格不变。',
 c1b='首尔住宿 — Trip.com',c1s='选好日期，地图和价格就在同一个画面。',
 c2b='韩国上网 eSIM — 约 $3–5 · Klook',c2s='地图、排队 App、相机翻译都需要网络。',
 c3b='AREX 直达列车 仁川→首尔站 — 约 $8–9 · Klook',c3s='直达 43 分钟，窗口票价 ₩13,000。'),
'es':dict(h='Alojamiento, datos y el tren del aeropuerto',ref='Enlaces de afiliado (Trip.com · Klook): pagas el mismo precio.',
 c1b='Hoteles en Seúl — Trip.com',c1s='Elige las fechas y el mapa y el precio aparecen en la misma pantalla.',
 c2b='eSIM de datos para Corea — unos US$3–5 · Klook',c2s='El mapa, la app de cola y el traductor de cámara necesitan datos.',
 c3b='AREX exprés, Incheon → Estación de Seúl — unos US$8–9 · Klook',c3s='43 minutos sin paradas; en taquilla ₩13.000.')}
PC_CSS='''.ktb-pc-sec{margin:22px 0 8px}.ktb-pc-sec h2{font-size:1.15rem;margin:0 0 10px}.ktb-pc{display:grid;gap:8px}.ktb-pc a{display:block;border:1px solid #f0d8c8;border-radius:12px;padding:12px 14px;text-decoration:none;color:inherit;background:#fff8f3}.ktb-pc a b{display:block;font-size:15px;line-height:1.35;margin-bottom:4px}.ktb-pc a span{display:block;font-size:13px;line-height:1.45;opacity:.82}.ktb-pc-ref{font-size:12px;opacity:.78;margin:6px 0 0}@media(min-width:720px){.ktb-pc{grid-template-columns:repeat(3,1fr)}.ktb-pc a{padding:14px 16px}}'''
# 771 P3-3: same Travelpayouts Drive snippet as /hub/booking/ and /hub/nearby/ (account 613450);
# cn stays without it (existing cn-exclusion policy — Baidu does not wait on blocked domains).
TP_SCRIPT='''<script nowprocket data-noptimize="1" data-cfasync="false" data-wpfc-render="false" seraph-accel-crit="1" data-no-defer="1" data-cmp-ab="2"> (function () { var script = document.createElement("script"); script.async = 1; script.setAttribute("data-cmp-ab","2"); script.src = 'https://tp-em.com/NjEzNDUw.js?t=613450'; document.head.appendChild(script); })(); </script>'''


# 838 P0-2: question-form H2 + first-sentence answer per spot (AI search), 5 languages.
# 838 P1-2: public hub/data/open-today.json (CC BY 4.0) generated below after the loop.
QA={
'en':dict(city_q='Which {city} places are open today?',city_a='Of {total} {city} places, {o} are open today, {c} closed, {n} with a notice, {u} not confirmed.',
 q='Is {name} open today?',open='Yes \u2014 open today, {date}.',closed='No \u2014 closed today, {date}.',
 notice='Open today, with a notice \u2014 {date}.',unknown='Not confirmed for today, {date} \u2014 we have not observed it; it is never shown as open.',
 hours='Hours',closed_lbl='Regular closing',tom='Tomorrow, {date}: {status}.',source='Source',checked='Checked'),
'ja':dict(city_q='{city}で今日開いているスポットは？',city_a='{city}の{total}スポットのうち、今日は営業{o}・休み{c}・告知{n}・未確認{u}です。',
 q='{name}は今日開いていますか？',open='はい \u2014 {date}は営業しています。',closed='いいえ \u2014 {date}は休みです。',
 notice='営業していますが告知があります \u2014 {date}。',unknown='{date}は未確認です \u2014 観測できていないため、営業中とは表示しません。',
 hours='営業時間',closed_lbl='定休日',tom='明日{date}：{status}。',source='出典',checked='確認'),
'tw':dict(city_q='{city}今天有哪些景點有開？',city_a='{city}{total}個景點中，今天營業{o}・公休{c}・公告{n}・未確認{u}。',
 q='{name}今天有開嗎？',open='有 \u2014 {date}營業中。',closed='沒有 \u2014 {date}公休。',
 notice='今天營業，但有公告 \u2014 {date}。',unknown='{date}尚未確認 \u2014 尚未觀測到，絕不顯示為營業中。',
 hours='營業時間',closed_lbl='固定公休',tom='明天{date}：{status}。',source='來源',checked='核對'),
'cn':dict(city_q='{city}今天有哪些地点开门？',city_a='{city}{total}个地点中，今天营业{o}·休息{c}·公告{n}·未确认{u}。',
 q='{name}今天开门吗？',open='开 \u2014 {date}营业中。',closed='不开 \u2014 {date}休息。',
 notice='今天营业，但有公告 \u2014 {date}。',unknown='{date}尚未确认 \u2014 尚未观测到，绝不显示为营业中。',
 hours='营业时间',closed_lbl='固定休息',tom='明天{date}：{status}。',source='来源',checked='核对'),
'es':dict(city_q='\u00bfQu\u00e9 lugares de {city} abren hoy?',city_a='De {total} lugares de {city}, hoy {o} est\u00e1n abiertos, {c} cerrados, {n} con aviso y {u} sin confirmar.',
 q='\u00bfAbre hoy {name}?',open='S\u00ed \u2014 abre hoy, {date}.',closed='No \u2014 hoy est\u00e1 cerrado, {date}.',
 notice='Abre hoy, con un aviso \u2014 {date}.',unknown='Sin confirmar para hoy, {date} \u2014 no lo hemos observado; nunca se muestra como abierto.',
 hours='Horario',closed_lbl='Cierre regular',tom='Ma\u00f1ana, {date}: {status}.',source='Fuente',checked='Comprobado')}
CITY_L={'en':{'Seoul':'Seoul','Busan':'Busan','Jeju':'Jeju'},'ja':{'Seoul':'\u30bd\u30a6\u30eb','Busan':'\u91dc\u5c71','Jeju':'\u6e08\u5dde'},
 'tw':{'Seoul':'\u9996\u723e','Busan':'\u91dc\u5c71','Jeju':'\u6fdf\u5dde'},'cn':{'Seoul':'\u9996\u5c14','Busan':'\u91dc\u5c71','Jeju':'\u6d4e\u5dde'},
 'es':{'Seoul':'Se\u00fal','Busan':'Bus\u00e1n','Jeju':'Jeju'}}
def qa_date(d,lg):
 wd=d.weekday()  # Mon=0
 if lg=='en':return d.strftime('%A %-d %B %Y')
 if lg=='ja':return f"{d.year}\u5e74{d.month}\u6708{d.day}\u65e5\uff08{'\u6708\u706b\u6c34\u6728\u91d1\u571f\u65e5'[wd]}\uff09"
 if lg=='tw':return f"{d.year}\u5e74{d.month}\u6708{d.day}\u65e5\uff08\u9031{'\u4e00\u4e8c\u4e09\u56db\u4e94\u516d\u65e5'[wd]}\uff09"
 if lg=='cn':return f"{d.year}\u5e74{d.month}\u6708{d.day}\u65e5\uff08\u5468{'\u4e00\u4e8c\u4e09\u56db\u4e94\u516d\u65e5'[wd]}\uff09"
 months=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre']
 days=['lunes','martes','mi\u00e9rcoles','jueves','viernes','s\u00e1bado','domingo']
 return f"{days[wd]} {d.day} de {months[d.month-1]} de {d.year}"
def qa_section(lg,cfg):
 from urllib.parse import urlparse
 q=QA[lg]; parts=['<section class="ktb-ot-qa">']
 for city in ('Seoul','Busan','Jeju'):
  cs=[s for s in spots if s['city']==city]
  cc=Counter(status_on(s,today) for s in cs)
  parts.append(f'<h2>{esc(q["city_q"].format(city=CITY_L[lg][city]))}</h2><p>'
   +esc(q['city_a'].format(city=CITY_L[lg][city],total=len(cs),o=cc['open'],c=cc['closed'],n=cc['notice'],u=cc['unknown'])
        +f" {q['checked']} {checked} KST.")+'</p>')
 for s in spots:
  r=rich[s['no']]; name=s.get(cfg['name']) or s['en']
  st=status_on(s,today); tom_st=status_on(s,tomorrow)
  first=q[st].format(date=qa_date(today,lg))
  stale=is_stale(s); kind=spot_kind(s); stl=STL[lg]
  if kind=='street':first+=stl['q_street']
  elif kind=='market':first+=stl['q_market']
  hrs=loc_out(field(r.get('hours'),lg),lg); cls=loc_out(field(r.get('closed'),lg),lg)
  extra=''
  if hrs:extra+=f" {stl['q_src_hours'] if stale else q['hours']}: {hrs}."
  if cls:extra+=f" {q['closed_lbl']}{stl['src_tag'] if stale else ''}: {cls}."
  if stale:first=first+extra+f" {stl['q_last'].format(date=verified_of(s),days=age_days(s))}"
  else:first=first+extra+f" {q['checked']} {checked} KST."
  tom_lbl=cfg[tom_st] if tom_st in cfg else cfg['unk']
  second=q['tom'].format(date=qa_date(tomorrow,lg),status=tom_lbl)
  src=_urlquote(r.get('sourceUrl') or '', safe=":/?#[]@!$&'()*+,;=%")
  src_html=''
  if src and not (lg=='cn' and 'google.' in urlparse(src).netloc):
   src_html=f' {esc(q["source"])}: <a href="{esc(src)}" rel="noopener">{esc(urlparse(src).netloc)}</a>'
  parts.append(f'<article class="ktb-ot-a" id="spot-{s["no"]}-a"><h2>{esc(q["q"].format(name=name))}</h2>'
   f'<p>{esc(first)}</p><p>{esc(second)}{src_html} <a href="#spot-{s["no"]}">#{s["no"]}</a></p></article>')
 parts.append('</section>')
 return ''.join(parts)
QA_CSS='.ktb-ot-qa{margin:28px 0}.ktb-ot-qa h2{font-size:1.05rem;margin:18px 0 6px}.ktb-ot-a{border-top:1px solid #f0d8c8;padding:2px 0 8px}.ktb-ot-a p{margin:4px 0}'

def esc(x):return html.escape(html.unescape(str(x or '')),quote=True)  # name data may already carry &amp; — never double-escape
def field(v,lg):
 if isinstance(v,dict):return v.get(lg) or v.get('en') or ''
 return v or ''
weather=alerts.get('weather') or {}
def wx(city,lg):
 if city!='Seoul' or not weather:return L[lg]['unk']
 t=weather.get('today') or {}; w=field(t.get('word'),lg)
 return f"{t.get('icon','')} {w} {t.get('low')}–{t.get('high')}°C".strip()

JA_CITY={'Seoul':'ソウル','Busan':'釜山','Jeju':'済州'}
JA_GRP={'Euljiro':'乙支路','Jongno & Gwanghwamun':'鍾路・光化門','Yeouido':'汝矣島',
 'Myeongdong & Namdaemun':'明洞・南大門','Seongsu':'聖水','Hongdae & Mapo':'弘大・麻浦',
 'Gangnam & Seocho':'江南・瑞草','Itaewon & Yongsan':'梨泰院・龍山','Bukchon & Insadong':'北村・仁寺洞',
 'Dongdaemun':'東大門','Jamsil & Songpa':'蚕室・松坡','Nampo':'南浦','Haeundae & Suyeong':'海雲台・水営',
 'Yeongdo':'影島','Jeju City':'済州市','Seogwipo':'西帰浦','East Jeju':'済州東部','West Jeju':'済州西部'}
JA_AREA={'Euljiro Hipjiro':'ヒップジロ'}
def area_cell(s,lg):
 if lg=='ja':
  city=JA_CITY.get(s['city'],s['city']); grp=JA_GRP.get(s['grp'],s['grp'])
  area=JA_AREA.get(s.get('area',''),s.get('area',''))
  return f"{esc(city)}・{esc(grp)}<br><small>{esc(area)}</small>"
 return f"{esc(s['city'])} · {esc(s['grp'])}<br><small>{esc(s.get('area',''))}</small>"
def loc_out(v,lg):
 # 819 CN-2: simplified-Chinese output mapping only (TW untouched)
 if lg=='cn' and isinstance(v,str):
  return v.replace('公休日','休息日').replace('營業狀態','营业状态').replace('一人用餐','一个人吃饭')
 return v
SOLO_LBL={'en':('Fine for one','Better for 2+','Not confirmed'),'ja':('一人でもOK','2人以上がおすすめ','未確認'),'tw':('可1人用餐','建議2人以上','資訊確認中'),'cn':('可1人用餐','建议2人以上','信息确认中'),'es':('Bien para uno','Mejor para 2+','Sin confirmar')}

# ── 2027-01-02 지하 1528행 (데이터 해자 정합성 3건) ─────────────────────────────
# (1) Stale check date: a place whose own `verified` is STALE_DAYS (7) or more
#     days behind the daily stamp keeps that date — it is never rolled up to
#     today — and its row shows the last-checked date, the days elapsed, and
#     its hours as source hours (not re-checked today).
# (2) Street / market type: the street itself is a public space open to walk at
#     any time (source hours) while the shops on it vary by shop. The type is
#     read from the data (hours sentence / cat == 'market'), never a hand list,
#     with the 2027-01-02 baseline printed (never fatal) when the data moves:
#     street = #6·7·15·47·52·76·77·86 (6 open, 2 not confirmed),
#     market = #10·25·33·42·62·71·90·99 (7 open, 1 notice). That is the 13 open
#     + 2 not-confirmed street places of the report, judged by one rule now.
#     The street layer is never shown as Open unless the place was checked
#     today: an unchecked street stays Not confirmed + its last-checked date.
_STREET_RE=__import__('re').compile(r'(?i)(street open at all times|always open \(street\)|passable 24 hours \(street\)|street itself is always passable|open at all times \(caf)')
def spot_kind(s):
 h=field(rich[s['no']].get('hours'),'en')
 if _STREET_RE.search(h):return 'street'
 if ' Street' in s['en'] and s['cat']!='market' and __import__('re').search(r'(?i)varies by',h):return 'street'
 if s['cat']=='market':return 'market'
 return ''
_STREET_IDS=sorted(s['no'] for s in spots if spot_kind(s)=='street')
_MARKET_IDS=sorted(s['no'] for s in spots if spot_kind(s)=='market')
# baseline recorded 2027-01-02 (지하 1528행: 13 open + 2 not-confirmed street). A change is
# printed for the log, not fatal — the daily lane must keep publishing if spot data moves.
if _STREET_IDS!=[6,7,15,47,52,76,77,86] or _MARKET_IDS!=[10,25,33,42,62,71,90,99]:
 print('NOTE street/market classification changed:',_STREET_IDS,_MARKET_IDS,file=sys.stderr)
STALE_DAYS=7
def verified_of(s):return s.get('verified') or checked
def age_days(s):return (today-date.fromisoformat(verified_of(s))).days
def is_stale(s):return age_days(s)>=STALE_DAYS

# 2027-01-02: stale-date + two-layer wording (5 languages). md = MM-DD.
STL={
'en':dict(days='{age}d ago',last='Last checked {md} · {age}d ago',src='Source hours · not re-checked today',src_tag=' (source)',
 street='Street · passable at all times, shops vary',market='Market · stalls vary by shop',
 rule='Street & market places are judged in two layers: the street itself is open to walk at any time (source hours); individual shops vary by shop and are not checked shop by shop. “Open” on a street means the street layer only, and “Not confirmed” means we have not re-checked it today (last-checked date shown) — not that the street is closed.',
 stale_line=' The {n} not-confirmed street-level anchors were last checked {sdate} ({sd} days ago) and are never shown as open.',
 brand='Korea Travel Bible — 105 places checked daily + 4 street-level anchors last checked {sdate} ({sd} days ago).',
 faq=' Street and market places are judged in two layers: the street itself is passable at all times (source), while individual shops vary by shop and are not checked shop by shop.',
 q_src_hours='Source hours (not re-checked today)',q_last='Last checked {date} ({days} days ago).',
 q_street=' Street layer: the street itself is passable at all times (source); individual shops vary by shop and are not checked shop by shop.',
 q_market=' Market layer: open today per its published closing rule; individual stalls vary by stall.'),
'ja':dict(days='{age}日前',last='最終確認 {md}・{age}日前',src='出典の営業時間（本日未確認）',src_tag='（出典）',
 street='通り・常時通行可／店舗により異なる',market='市場・店舗ごとに異なる',
 rule='通り・市場型は2層で判定します：通り自体はいつでも通行可能（出典の営業時間）、個々の店舗は店ごとに異なり一店ずつは確認しません。通り型の「営業」は通りとしての層だけを指し、「未確認」は本日再確認していない（最終確認日を表示）という意味で、閉まっているという意味ではありません。',
 stale_line=' 未確認の路上アンカー{n}か所は最終確認 {sdate}（{sd}日前）で、営業中とは表示しません。',
 brand='Korea Travel Bible — 105か所は毎日確認＋路上アンカー4か所は最終確認 {sdate}（{sd}日前）。',
 faq=' 通り・市場型は2層で判定します：通り自体は常時通行可能（出典）、個々の店舗は店ごとに異なり一店ずつは確認しません。',
 q_src_hours='出典の営業時間（本日未確認）',q_last='最終確認 {date}（{days}日前）。',
 q_street=' 通り層：通り自体は常時通行可能（出典）、個々の店舗は店ごとに異なり一店ずつは確認しません。',
 q_market=' 市場層：公表された定休ルールでは本日営業、個々の店舗は店ごとに異なります。'),
'tw':dict(days='{age}天前',last='最後核對 {md}・{age}天前',src='來源營業時間（今日未核對）',src_tag='（來源）',
 street='街道・全天可通行／店家各異',market='市場・各攤位不同',
 rule='街道・市場型以兩層判定：街道本身全天可通行（來源營業時間），個別店家因店而異、不逐店核對。街道型標示「營業」只指街道層，標示「未確認」表示今天尚未重新核對（顯示最後核對日），不是街道封閉。',
 stale_line=' 未確認的 {n} 處街邊點位最後查核為 {sdate}（{sd} 天前），絕不顯示為營業中。',
 brand='Korea Travel Bible — 105 處每日核對＋街邊點位4處最後查核 {sdate}（{sd} 天前）。',
 faq=' 街道與市場型以兩層判定：街道本身全天可通行（來源），個別店家因店而異，不逐店核對。',
 q_src_hours='來源營業時間（今日未核對）',q_last='最後核對 {date}（{days} 天前）。',
 q_street=' 街道層：街道本身全天可通行（來源），個別店家因店而異，不逐店核對。',
 q_market=' 市場層：依公告公休規則今日營業，各攤位營業情況不同。'),
'cn':dict(days='{age}天前',last='最后核对 {md}·{age}天前',src='来源营业时间（今日未核对）',src_tag='（来源）',
 street='街道·全天可通行／店家各异',market='市场·各摊位不同',
 rule='街道·市场型按两层判定：街道本身全天可通行（来源营业时间），个别店家因店而异、不逐店核对。街道型标注“营业”只指街道层，标注“未确认”表示今天尚未重新核对（显示最后核对日），不是街道封闭。',
 stale_line=' 未确认的 {n} 处街边点位最后核对为 {sdate}（{sd} 天前），绝不显示为营业中。',
 brand='首尔攻略（Korea Travel Bible）— 105个地点每日核对＋街边点位4处最后核对 {sdate}（{sd} 天前）。首尔攻略只写核对过的营业与休息信息。',
 faq=' 街道与市场型按两层判定：街道本身全天可通行（来源），个别店家因店而异，不逐店核对。',
 q_src_hours='来源营业时间（今日未核对）',q_last='最后核对 {date}（{days} 天前）。',
 q_street=' 街道层：街道本身全天可通行（来源），个别店家因店而异，不逐店核对。',
 q_market=' 市场层：按已公布的休息规则今日营业，各摊位情况不同。'),
'es':dict(days='hace {age} días',last='Última revisión {md} · hace {age} días',src='Horario de la fuente · sin confirmar hoy',src_tag=' (fuente)',
 street='Calle · siempre transitable, tiendas varían',market='Mercado · varía por puesto',
 rule='Calles y mercados se juzgan en dos capas: la calle se puede recorrer a cualquier hora (horario de la fuente); cada tienda varía y no se comprueba tienda por tienda. «Abierto» en una calle se refiere solo a la calle; «Sin confirmar» significa que hoy no se ha vuelto a comprobar (se muestra la última fecha), no que esté cerrada.',
 stale_line=' Los {n} puntos de calle sin confirmar se revisaron por última vez el {sdate} (hace {sd} días) y nunca se muestran como abiertos.',
 brand='Korea Travel Bible — 105 lugares comprobados a diario + 4 puntos de calle, última revisión {sdate} (hace {sd} días).',
 faq=' Calles y mercados se juzgan en dos capas: la calle siempre es transitable (fuente); las tiendas varían y no se comprueban una por una.',
 q_src_hours='Horario de la fuente (sin confirmar hoy)',q_last='Última revisión {date} (hace {days} días).',
 q_street=' Capa calle: la calle es transitable a cualquier hora (fuente); cada tienda varía y no se comprueba tienda por tienda.',
 q_market=' Capa mercado: hoy abierto según su regla de cierre publicada; cada puesto varía.')}
OT_CSS='.ktb-ot-rule{font-size:13.5px;color:#5c4a3a;background:#fff8f2;border-left:3px solid #f0b48a;padding:6px 10px;margin:8px 0}.ktb-ot-stale{color:#b4532a;font-weight:600}.ktb-ot-type{color:#6b5a4a}.ktb-ot-src{color:#8a5a36}'
counts=Counter(status_on(s,today) for s in spots); tom_closed=[s for s in spots if status_on(s,tomorrow)=='closed']
stale_rows=[s for s in spots if is_stale(s)]
_sdate=min(verified_of(s) for s in stale_rows) if stale_rows else ''
_sdays=(today-date.fromisoformat(_sdate)).days if _sdate else 0
for lg,cfg in L.items():
 rows=[]
 for s in spots:
  r=rich[s['no']]; name=s.get(cfg['name']) or s['en']
  _sd=r.get('soloDining') or {}
  solo=SOLO_LBL[lg][0] if _sd.get('ok') is True else (SOLO_LBL[lg][1] if _sd.get('ok') is False else SOLO_LBL[lg][2])
  if s['no']==29:solo=SOLO_LBL[lg][2]  # 돔베돈 solo unconfirmed: never label possible
  nearby=r.get('nearbyNos') or [x['no'] for x in spots if x['grp']==s['grp'] and x['no']!=s['no']][:3]
  near=' · '.join(f'<a href="#spot-{n}">{esc(next(x.get(cfg["name"]) or x["en"] for x in spots if x["no"]==n))}</a>' for n in nearby[:3])
  tags=f"{s['city']} {s['grp']} {s.get('area','')} {s['kr']} {s['en']}"
  st_today=status_on(s,today); st_tom=status_on(s,tomorrow)
  vdate=verified_of(s); age=age_days(s); stale=is_stale(s); kind=spot_kind(s); stl=STL[lg]
  c_today=esc(cfg[st_today] if st_today in cfg else cfg['unk'])
  if stale:c_today+=f'<br><small class="ktb-ot-stale">{esc(stl["last"].format(md=vdate[5:],age=age))}</small>'
  if kind=='street':c_today+=f'<br><small class="ktb-ot-type">{esc(stl["street"])}</small>'
  elif kind=='market':c_today+=f'<br><small class="ktb-ot-type">{esc(stl["market"])}</small>'
  c_tom=esc(cfg[st_tom] if st_tom in cfg else cfg['unk'])
  _hrs=loc_out(field(r.get('hours'),lg),lg) or cfg['unk']
  c_hours=esc(_hrs)
  if stale and _hrs!=cfg['unk']:c_hours=f'<small class="ktb-ot-src">{esc(stl["src"])}</small><br>'+c_hours
  c_checked=esc(vdate)
  if stale:c_checked+=f'<br><small class="ktb-ot-stale">{esc(stl["days"].format(age=age))}</small>'
  cells=[f'<a href="{X[lg]['nb']}#spot-{s["no"]}">{esc(name)}</a><br><small>{esc(s["kr"])}</small>',
   area_cell(s,lg),c_today,c_tom,c_hours,esc(loc_out(field(r.get('closed'),lg),lg) or cfg['unk']),
   esc(solo or cfg['unk']),esc(wx(s['city'],lg)),esc(field(r.get('subway'),lg) or cfg['unk']),
   c_checked,near or cfg['unk']]
  rows.append(f'<tr id="spot-{s["no"]}" data-search="{esc((name+" "+tags).lower())}">' + ''.join(f'<td>{x}</td>' for x in cells)+'</tr>')
 assert len(rows)==109
 tom_names=', '.join(html.unescape(s.get(cfg['name']) or s['en']) for s in tom_closed)
 vals=dict(checked=checked,cov=cov,o=counts['open'],c=counts['closed'],n=counts['notice'],u=counts['unknown'],tn=len(tom_closed))
 stl=STL[lg]
 summary=X[lg]['head'].format(**vals)
 if stale_rows:summary+=stl['stale_line'].format(n=len(stale_rows),sdate=_sdate,sd=_sdays)
 summary+=' '+((X[lg]['tom'].format(**vals)+tom_names+'.') if tom_closed else X[lg]['tom_none'])+' '+cfg['note']
 _brand=stl['brand'].format(sdate=_sdate,sd=_sdays) if stale_rows else CTA[lg]['brand']
 _faq=X[lg]['faq']+stl['faq']
 desc=X[lg]['desc'].format(**vals); assert len(desc)<=160,desc
 canon='https://cn.koreatravelbible.com/open-today/' if lg=='cn' else f"https://koreatravelbible.com/{cfg['path']}/"
 _nb=X[lg]['nb']; _bk='/hub/booking/' if lg=='en' else f'/hub/booking/{lg}/'
 _cta=(f'<aside class="ktb-flow-cta" style="display:flex;flex-wrap:wrap;gap:8px;margin:16px 0">'
       f'<a href="{_nb}">{esc(CTA[lg]["near"])}</a> · '
       f'<a href="/tools/order-card/?lang={lg}">{esc(CTA[lg]["tool"])}</a> · '
       f'<a href="{_bk}">{esc(CTA[lg]["book"])}</a></aside>')
 _pc=(f'<section class="ktb-pc-sec" aria-labelledby="ktb-pc-h"><h2 id="ktb-pc-h">{esc(PC[lg]["h"])}</h2><div class="ktb-pc">'
      f'<a href="{esc(TRIP_HOTEL)}" target="_blank" rel="sponsored noopener" data-ktb-partner="trip"><b>{esc(PC[lg]["c1b"])}</b><span>{esc(PC[lg]["c1s"])}</span></a>'
      f'<a href="{esc(KLOOK_ESIM[lg])}" target="_blank" rel="sponsored noopener" data-ktb-partner="klook"><b>{esc(PC[lg]["c2b"])}</b><span>{esc(PC[lg]["c2s"])}</span></a>'
      f'<a href="{esc(KLOOK_AREX[lg])}" target="_blank" rel="sponsored noopener" data-ktb-partner="klook"><b>{esc(PC[lg]["c3b"])}</b><span>{esc(PC[lg]["c3s"])}</span></a>'
      f'</div><p class="ktb-pc-ref">{esc(PC[lg]["ref"])}</p></section>')
 _tp='' if lg=='cn' else TP_SCRIPT+'\n'
 _stay=' · <a href="/stay/">Hosts: put today\'s check on one page</a>' if lg=='en' else ''  # 지하 L4 (2026-12-31)
 _qa=qa_section(lg,cfg)
 _gtag='' if lg=='cn' else '<script async src="https://www.googletagmanager.com/gtag/js?id=G-LZJCQWM2YS"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag(\'js\',new Date());gtag(\'config\',\'G-LZJCQWM2YS\');</script>'
 # 836 google-zero removes gtag on cn only; first-party /assets/ktb-*.js stays on every language (838 regression fix).
 _ext=f'<script defer src="/assets/ktb-analytics.js?v={VER}"></script><script defer src="/assets/ktb-share.js?v={VER}"></script><script defer src="/assets/ktb-save-bundle.js?v={VER}"></script>'
 # 2026-12-31 (1332·1336·1337·1338): fact-type 1-tap pilot mount (4 languages; cn stays without it)
 _fv_mount='' if lg=='cn' else '<div data-ktb-fact-vote="open-today"></div>'
 _fv_script='' if lg=='cn' else f'<script defer src="/assets/ktb-fact-vote.js?v={VER}"></script>'
 # 서리 확인 도장 (2026-12-31): build-time state; a stale data date (checked != today KST) forces 'unknown'
 _sr_state=seori_stamp.resolve('checked', checked, _today_kst)
 _ca=str(meta.get('checkedAt') or '')
 _sr_time=_ca[11:16] if len(_ca)>=16 and _ca[:10]==checked else None
 _sr_html=seori_stamp.render(lg, _sr_state, checked, _sr_time, STAMP_SUB[lg].format(cov=cov))
 _sr_css=seori_stamp.CSS
 _sr_sprite=seori_stamp.SPRITE
 # 서리앤월드 언어별 가이드 배지 (TW/CN 베이·JA 토키; 판정 도장은 서리 1개 유지)
 _gd_html=guide_badge.render(lg)
 _gd_css=guide_badge.CSS if _gd_html else ''
 _ld=json.dumps({"@context":"https://schema.org","@graph":[
   {"@type":"WebPage","name":cfg['title'],"url":canon,"inLanguage":cfg['lang'],"dateModified":checked,
    "isPartOf":{"@type":"WebSite","name":"Korea Travel Bible","alternateName":["首尔攻略","首尔自由行攻略"],"url":"https://koreatravelbible.com/"}},
   {"@type":"FAQPage","inLanguage":cfg['lang'],"mainEntity":[{"@type":"Question","name":CTA[lg]['faq_q'],
    "acceptedAnswer":{"@type":"Answer","text":_faq+' '+cfg['note']}}]}]},ensure_ascii=False)
 page=f'''<!doctype html><html lang="{cfg['lang']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(cfg['title'])}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{esc(cfg['title'])}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}"><meta property="og:image" content="https://koreatravelbible.com/assets/og/ktb-og-{lg}-1200x630.png"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(cfg['title'])}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="https://koreatravelbible.com/assets/og/ktb-og-{lg}-1200x630.png">
{HREFLANG}
<script type="application/ld+json">{_ld}</script>
{_gtag}<link rel="manifest" href="/manifest.json"><link rel="icon" href="/favicon.ico" sizes="any">
{_tp}{_ext}{_fv_script}<style>body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;margin:0 auto;max-width:1180px;padding:24px 16px 48px;line-height:1.55}}input{{width:100%;padding:12px;font-size:16px;box-sizing:border-box}}.tw{{overflow-x:auto;max-width:100%}}.ktb-cl-link a{{display:inline-block;padding:7px 12px;border-radius:999px;background:#fff;border:1px solid #cfe3d6;color:#14563a;text-decoration:none;font-weight:700;font-size:13.5px}}table{{border-collapse:collapse;width:100%;min-width:980px;font-size:14px}}th,td{{border:1px solid #ddd;padding:7px;text-align:left;vertical-align:top}}th{{background:#fff1e8;position:sticky;top:0}}@media(max-width:520px){{table{{min-width:860px;font-size:13px}}h1{{font-size:1.35rem}}}}{PC_CSS}{QA_CSS}{OT_CSS}{_sr_css}{_gd_css}</style></head>
<body>{_sr_sprite}<p><a href="{X[lg]['home']}">Korea Travel Bible</a> · {esc(X[lg]['crumb'])}</p>
<h1>{esc(cfg['h1'])}</h1><p class="ktb-cl-link"><a href="{CL_LINK[lg][0]}">{esc(CL_LINK[lg][1])}</a></p>{_sr_html}{_gd_html}<p>{esc(summary)}</p><p class="ktb-ot-rule">{esc(stl['rule'])}</p><p>{esc(_brand)}</p>{_cta}{_fv_mount}
<input id="q" type="search" placeholder="{esc(cfg['search'])}" aria-label="{esc(cfg['search'])}">
<div class="tw"><table><thead><tr>{''.join(f'<th>{esc(h)}</th>' for h in cfg['heads'])}</tr></thead><tbody>{''.join(rows)}</tbody></table></div>
{_qa}{_pc}<h2>{esc(cfg['faq'])}</h2><p>{esc(_faq)} {esc(cfg['note'])}</p>
<p><a href="/stats/">{esc(X[lg]['stats'])}</a> · <a href="{X[lg]['nb']}">{esc(X[lg]['nbl'])}</a> · <a href="{_bk}">{esc(CTA[lg]['book'])}</a>{_stay}</p>
<script>document.getElementById('q').addEventListener('input',function(e){{var q=e.target.value.toLowerCase();document.querySelectorAll('tbody tr').forEach(function(r){{r.style.display=r.dataset.search.includes(q)?'':'none'}})}});</script>
<script>(function(){{var d=new URLSearchParams(location.search).get('day');if(!d)return;var days=['sun','mon','tue','wed','thu','fri','sat'];var i=days.indexOf(d.toLowerCase().slice(0,3));if(i<0)return;var wd=new Intl.DateTimeFormat('en-US',{{timeZone:'Asia/Seoul',weekday:'short'}}).format(new Date()).toLowerCase();var today=days.indexOf(wd);var col=i===today?3:(i===(today+1)%7?4:0);var t=document.querySelector('table');if(!t)return;t.setAttribute('data-day-selected',days[i]);if(col){{t.querySelectorAll('tr').forEach(function(r){{var c=r.children[col-1];if(c){{c.style.background='#ffe9d6';c.style.fontWeight='700';}}}});}}}})();</script>
</body></html>'''
 out=os.path.join(ROOT,cfg['path'],'index.html');os.makedirs(os.path.dirname(out),exist_ok=True)
 open(out,'w',encoding='utf-8').write(page)
 print(cfg['path'],len(rows),counts,'tomorrow_closed',len(tom_closed))


# 838 P1-2: public open-today.json (CC BY 4.0), regenerated daily with the pages.
import re as _re
def _slug(en):
 base=_re.sub(r'\([^)]*\)','',en).lower()
 return _re.sub(r'[^a-z0-9]+','-',base).strip('-')
_ot={"meta":{"title":"Korea Travel Bible \u2014 109 places open today",
 "source":"https://koreatravelbible.com/open-today/","updated":checked,
 "checkedAt":meta.get('checkedAt'),"timezone":"Asia/Seoul","total":109,
 "coverage":{"checked":cov,"daily":105,"weekly":4},
 "license":"CC BY 4.0","licenseUrl":"https://creativecommons.org/licenses/by/4.0/",
 "citation":f"Korea Travel Bible \u2014 109 places open today (checked {checked} KST). https://koreatravelbible.com/open-today/",
 "rule":"open|closed_today|notice|unknown; unknown = not observed, never shown as open. Tomorrow follows published closing rules.",
 "staleVerified":{"thresholdDays":STALE_DAYS,"count":len(stale_rows),"lastChecked":_sdate,"ageDays":_sdays},
 "twoLayerRule":"placeType street: the street itself is passable at all times (source hours); individual shops vary by shop and are not checked shop by shop. placeType market: open per its published closing rule; stalls vary by shop. verifiedAgeDays = days since this place's own last check (verified); stale=true when 7+ days, and a stale place is never shown as open."},
 "spots":[]}
for s in spots:
 r=rich[s['no']]
 def _f(key):
  v=r.get(key) or {}
  return {"en":v.get('en',''),"ja":v.get('ja',''),"zh":v.get('tw',''),"cn":v.get('cn',''),"es":v.get('es','')} if isinstance(v,dict) else {"en":str(v)}
 _ot['spots'].append({"no":s['no'],"slug":_slug(s['en']),"city":s['city'],"grp":s['grp'],"area":s.get('area',''),
  "name":{"en":s.get('en',''),"ja":s.get('ja',''),"zh":s.get('zh',''),"cn":s.get('cn',''),"es":s.get('es','')},
  "statusToday":status['spots'][str(s['no'])]['status'],
  "statusTomorrow":'closed_today' if status_on(s,tomorrow)=='closed' else status_on(s,tomorrow),
  "hours":_f('hours'),"closed":_f('closed'),"verified":s.get('verified') or checked,
  "sourceUrl":r.get('sourceUrl',''),
  "placeType":spot_kind(s),
  "verifiedAgeDays":age_days(s),
  "stale":is_stale(s),
  "page":f"https://koreatravelbible.com/open-today/#spot-{s['no']}"})
assert len(_ot['spots'])==109
with open(os.path.join(ROOT,'hub/data/open-today.json'),'w',encoding='utf-8') as _fh:
 json.dump(_ot,_fh,ensure_ascii=False,indent=1)
print('hub/data/open-today.json',len(_ot['spots']))
