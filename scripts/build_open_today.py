#!/usr/bin/env python3
"""Build static /open-today/ tables (5 languages) from spot-status contract."""
import json, html, os, sys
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
L={
'en':dict(path='open-today',lang='en',name='en',title='Korea 109 places: open today, tomorrow & hours (2026)',h1='Korea today — where to go? 109 places, open today & tomorrow',unk='Not confirmed',open='Open',closed='Closed',notice='Notice',heads=['Place','City · area','Today','Tomorrow','Hours','Regular closing','Solo','Weather','Subway · bus','Checked','Nearby together'],search='Search a place name…',faq='FAQ',note='Future notices can change this — re-check the night before.'),
'ja':dict(path='ja/open-today',lang='ja',name='ja',title='韓国109スポット：今日・明日開いてる？営業時間（2026）',h1='韓国旅行、今日はどこ行く？109スポット今日・明日',unk='未確認',open='営業',closed='休み',notice='告知',heads=['スポット','都市・エリア','今日','明日','営業時間','定休日','一人','天気','地下鉄・バス','確認日','近くで一緒に'],search='スポット名で検索…',faq='よくある質問',note='今後の告知で変わる場合があります。前夜に再確認を。'),
'tw':dict(path='tw/open-today',lang='zh-Hant',name='zh',title='韓國109景點：今天明天有開嗎？營業時間（2026）',h1='韓國旅行，今天去哪裡？109景點今天與明天',unk='未確認',open='營業',closed='公休',notice='公告',heads=['景點','城市・區域','今天','明天','營業時間','固定公休','一個人','天氣','地鐵・公車','確認日','附近一起去'],search='搜尋景點名稱…',faq='常見問題',note='未來公告可能變更，出發前一晚請再確認。'),
'cn':dict(path='cn/open-today',lang='zh-Hans',name='cn',title='韩国109个地点：今天明天开吗？营业时间（2026）',h1='韩国旅行，今天去哪？109个地点今天与明天',unk='未确认',open='营业',closed='休息',notice='公告',heads=['地点','城市·区域','今天','明天','营业时间','固定休息','一个人','天气','地铁·公交','确认日','附近一起去'],search='搜索地点名称…',faq='常见问题',note='未来公告可能变更，出发前一晚请再确认。'),
'es':dict(path='es/open-today',lang='es',name='es',title='Corea 109 lugares: ¿abierto hoy y mañana? Horarios (2026)',h1='Corea hoy, ¿a dónde ir? 109 lugares hoy y mañana',unk='Sin confirmar',open='Abierto',closed='Cerrado',notice='Aviso',heads=['Lugar','Ciudad · zona','Hoy','Mañana','Horario','Cierre regular','Sola','Tiempo','Metro · bus','Comprobado','Cerca, para combinar'],search='Busca un lugar…',faq='Preguntas frecuentes',note='Un aviso futuro puede cambiarlo: revísalo la noche anterior.')}

# 757: language paths, localized summary/description/FAQ/footer (P3 5건)
X={
'en':dict(nb='/hub/nearby/',home='/',crumb='109 places free · 105 daily + 4 weekly',stats='109 places in numbers',nbl='Nearby & 14-day schedules',
 desc='Checked {checked} ({cov}/109): {o} open today, {c} closed, {n} notice, {u} not confirmed; {tn} closed tomorrow. Hours for all 109 places.',
 head='Checked {checked} ({cov}/109). Today: {o} open, {c} closed, {n} notice, {u} not confirmed.',tom='Tomorrow closed ({tn}/109): ',
 faq='Not confirmed = not observed; never shown as open. Tomorrow follows published closing rules and is confirmed by the dawn check.'),
'ja':dict(nb='/hub/nearby/ja/',home='/ja/',crumb='109スポット無料 · 毎日105＋週1回4',stats='数字で見る109スポット',nbl='近くを探す・14日間の予定',
 desc='確認{checked}（{cov}/109）。今日は営業{o}・休み{c}・告知{n}・未確認{u}。明日の定休は{tn}/109。109スポットの営業時間。',
 head='確認 {checked}（{cov}/109）。今日は営業{o}・休み{c}・告知{n}・未確認{u}。',tom='明日の定休（{tn}/109）：',
 faq='未確認＝観測できていないもの。営業中とは表示しません。明日は公表された定休ルールに基づき、早朝確認で確定します。'),
'tw':dict(nb='/hub/nearby/tw/',home='/tw/',crumb='109景點免費 · 每日105＋每週4',stats='用數字看109景點',nbl='找附近・14天行程',
 desc='核對{checked}（{cov}/109）。今天營業{o}・公休{c}・公告{n}・未確認{u}。明天公休{tn}/109。109景點營業時間。',
 head='核對 {checked}（{cov}/109）。今天營業{o}・公休{c}・公告{n}・未確認{u}。',tom='明天公休（{tn}/109）：',
 faq='未確認＝尚未觀測到，絕不顯示為營業中。明天依已公布的公休規則，並由清晨核對確認。'),
'cn':dict(nb='/hub/nearby/cn/',home='/cn/',crumb='109个地点免费 · 每日105＋每周4',stats='用数字看109个地点',nbl='找附近·14天安排',
 desc='核对{checked}（{cov}/109）。今天营业{o}·休息{c}·公告{n}·未确认{u}。明天休息{tn}/109。109个地点营业时间。',
 head='核对 {checked}（{cov}/109）。今天营业{o}·休息{c}·公告{n}·未确认{u}。',tom='明天休息（{tn}/109）：',
 faq='未确认＝尚未观测到，绝不显示为营业中。明天按已公布的休息规则，并由清晨核对确认。'),
'es':dict(nb='/hub/nearby/es/',home='/es/',crumb='109 lugares gratis · 105 a diario + 4 semanal',stats='Los 109 lugares en cifras',nbl='Cerca de ti y horarios de 14 días',
 desc='Comprobado el {checked} ({cov}/109): hoy {o} abiertos, {c} cerrados, {n} avisos, {u} sin confirmar; mañana cierran {tn}. Horarios de los 109.',
 head='Comprobado el {checked} ({cov}/109). Hoy: {o} abiertos, {c} cerrados, {n} avisos, {u} sin confirmar.',tom='Mañana cerrados ({tn}/109): ',
 faq='Sin confirmar = no observado; nunca se muestra como abierto. Mañana sigue las reglas de cierre publicadas y se confirma en la revisión del amanecer.')}
HREFLANG='''<link rel="alternate" hreflang="en" href="https://koreatravelbible.com/open-today/">
<link rel="alternate" hreflang="ja" href="https://koreatravelbible.com/ja/open-today/">
<link rel="alternate" hreflang="zh-Hant" href="https://koreatravelbible.com/tw/open-today/">
<link rel="alternate" hreflang="zh-Hans" href="https://cn.koreatravelbible.com/open-today/">
<link rel="alternate" hreflang="es" href="https://koreatravelbible.com/es/open-today/">
<link rel="alternate" hreflang="x-default" href="https://koreatravelbible.com/open-today/">'''
# 759 D4 3-step CTA + D2 cn brand + JSON-LD labels
CTA={
'en':dict(near='Find nearby places',tool='Order in Korean (free card)',book='Booking & tickets',brand='Korea Travel Bible — 105 places checked daily + 4 weekly.',faq_q='What does “Not confirmed” mean?'),
'ja':dict(near='近くを探す',tool='韓国語で注文（無料カード）',book='予約・チケット',brand='Korea Travel Bible — 105スポットを毎日確認＋4スポットを毎週確認。',faq_q='「未確認」とは？'),
'tw':dict(near='找附近景點',tool='用韓文點餐（免費卡）',book='預訂與門票',brand='Korea Travel Bible — 105景點每日核對＋4景點每週核對。',faq_q='「未確認」是什麼意思？'),
'cn':dict(near='找附近地点',tool='用韩语点餐（免费卡）',book='预订与门票',brand='首尔攻略（Korea Travel Bible）— 105个地点每日核对＋4个地点每周核对。首尔攻略只写核对过的营业与休息信息。',faq_q='「未确认」是什么意思？'),
'es':dict(near='Buscar lugares cercanos',tool='Pedir en coreano (tarjeta gratis)',book='Reservas y entradas',brand='Korea Travel Bible — 105 lugares comprobados a diario + 4 semanales.',faq_q='¿Qué significa «Sin confirmar»?')}

def esc(x):return html.escape(html.unescape(str(x or '')),quote=True)  # name data may already carry &amp; — never double-escape
def field(v,lg):
 if isinstance(v,dict):return v.get(lg) or v.get('en') or ''
 return v or ''
weather=alerts.get('weather') or {}
def wx(city,lg):
 if city!='Seoul' or not weather:return L[lg]['unk']
 t=weather.get('today') or {}; w=field(t.get('word'),lg)
 return f"{t.get('icon','')} {w} {t.get('low')}–{t.get('high')}°C".strip()
counts=Counter(status_on(s,today) for s in spots); tom_closed=[s for s in spots if status_on(s,tomorrow)=='closed']
for lg,cfg in L.items():
 rows=[]
 for s in spots:
  r=rich[s['no']]; name=s.get(cfg['name']) or s['en']
  solo=field(r.get('soloDining'),lg)
  if s['no']==29:solo=''  # 돔베돈 solo unconfirmed: never label possible
  nearby=r.get('nearbyNos') or [x['no'] for x in spots if x['grp']==s['grp'] and x['no']!=s['no']][:3]
  near=' · '.join(f'<a href="#spot-{n}">{esc(next(x.get(cfg["name"]) or x["en"] for x in spots if x["no"]==n))}</a>' for n in nearby[:3])
  tags=f"{s['city']} {s['grp']} {s.get('area','')} {s['kr']} {s['en']}"
  cells=[f'<a href="{X[lg]['nb']}#spot-{s["no"]}">{esc(name)}</a><br><small>{esc(s["kr"])}</small>',
   f"{esc(s['city'])} · {esc(s['grp'])}<br><small>{esc(s.get('area',''))}</small>",
   esc(cfg[status_on(s,today)] if status_on(s,today) in cfg else cfg['unk']),
   esc(cfg[status_on(s,tomorrow)] if status_on(s,tomorrow) in cfg else cfg['unk']),
   esc(field(r.get('hours'),lg) or cfg['unk']),esc(field(r.get('closed'),lg) or cfg['unk']),
   esc(solo or cfg['unk']),esc(wx(s['city'],lg)),esc(field(r.get('subway'),lg) or cfg['unk']),
   esc(s.get('verified') or checked),near or cfg['unk']]
  rows.append(f'<tr id="spot-{s["no"]}" data-search="{esc((name+" "+tags).lower())}">' + ''.join(f'<td>{x}</td>' for x in cells)+'</tr>')
 assert len(rows)==109
 tom_names=', '.join(html.unescape(s.get(cfg['name']) or s['en']) for s in tom_closed)
 vals=dict(checked=checked,cov=cov,o=counts['open'],c=counts['closed'],n=counts['notice'],u=counts['unknown'],tn=len(tom_closed))
 summary=X[lg]['head'].format(**vals)+' '+X[lg]['tom'].format(**vals)+tom_names+'. '+cfg['note']
 desc=X[lg]['desc'].format(**vals); assert len(desc)<=160,desc
 canon='https://cn.koreatravelbible.com/open-today/' if lg=='cn' else f"https://koreatravelbible.com/{cfg['path']}/"
 _nb=X[lg]['nb']; _bk='/hub/booking/' if lg=='en' else f'/hub/booking/{lg}/'
 _cta=(f'<aside class="ktb-flow-cta" style="display:flex;flex-wrap:wrap;gap:8px;margin:16px 0">'
       f'<a href="{_nb}">{esc(CTA[lg]["near"])}</a> · '
       f'<a href="/tools/order-card/?lang={lg}">{esc(CTA[lg]["tool"])}</a> · '
       f'<a href="{_bk}">{esc(CTA[lg]["book"])}</a></aside>')
 _ld=json.dumps({"@context":"https://schema.org","@graph":[
   {"@type":"WebPage","name":cfg['title'],"url":canon,"inLanguage":cfg['lang'],"dateModified":checked,
    "isPartOf":{"@type":"WebSite","name":"Korea Travel Bible","alternateName":["首尔攻略","首尔自由行攻略"],"url":"https://koreatravelbible.com/"}},
   {"@type":"FAQPage","inLanguage":cfg['lang'],"mainEntity":[{"@type":"Question","name":CTA[lg]['faq_q'],
    "acceptedAnswer":{"@type":"Answer","text":X[lg]['faq']+' '+cfg['note']}}]}]},ensure_ascii=False)
 page=f'''<!doctype html><html lang="{cfg['lang']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(cfg['title'])}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
{HREFLANG}
<script type="application/ld+json">{_ld}</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-LZJCQWM2YS"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-LZJCQWM2YS');</script><link rel="manifest" href="/manifest.json"><link rel="icon" href="/favicon.ico" sizes="any">
<style>body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;margin:0 auto;max-width:1180px;padding:24px 16px 48px;line-height:1.55}}input{{width:100%;padding:12px;font-size:16px;box-sizing:border-box}}.tw{{overflow-x:auto;max-width:100%}}table{{border-collapse:collapse;width:100%;min-width:980px;font-size:14px}}th,td{{border:1px solid #ddd;padding:7px;text-align:left;vertical-align:top}}th{{background:#fff1e8;position:sticky;top:0}}@media(max-width:520px){{table{{min-width:860px;font-size:13px}}h1{{font-size:1.35rem}}}}</style></head>
<body><p><a href="{X[lg]['home']}">Korea Travel Bible</a> · {esc(X[lg]['crumb'])}</p>
<h1>{esc(cfg['h1'])}</h1><p>{esc(summary)}</p><p>{esc(CTA[lg]['brand'])}</p>{_cta}
<input id="q" type="search" placeholder="{esc(cfg['search'])}" aria-label="{esc(cfg['search'])}">
<div class="tw"><table><thead><tr>{''.join(f'<th>{esc(h)}</th>' for h in cfg['heads'])}</tr></thead><tbody>{''.join(rows)}</tbody></table></div>
{_cta}<h2>{esc(cfg['faq'])}</h2><p>{esc(X[lg]['faq'])} {esc(cfg['note'])}</p>
<p><a href="/stats/">{esc(X[lg]['stats'])}</a> · <a href="{X[lg]['nb']}">{esc(X[lg]['nbl'])}</a></p>
<script>document.getElementById('q').addEventListener('input',function(e){{var q=e.target.value.toLowerCase();document.querySelectorAll('tbody tr').forEach(function(r){{r.style.display=r.dataset.search.includes(q)?'':'none'}})}});</script>
</body></html>'''
 out=os.path.join(ROOT,cfg['path'],'index.html');os.makedirs(os.path.dirname(out),exist_ok=True)
 open(out,'w',encoding='utf-8').write(page)
 print(cfg['path'],len(rows),counts,'tomorrow_closed',len(tom_closed))
