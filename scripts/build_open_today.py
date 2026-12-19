#!/usr/bin/env python3
"""Build static /open-today/ tables (5 languages) from spot-status contract."""
import json, html, os
from datetime import date, timedelta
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
 if d==today:return st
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
def esc(x):return html.escape(str(x or ''),quote=True)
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
  cells=[f'<a href="/hub/nearby/#spot-{s["no"]}">{esc(name)}</a><br><small>{esc(s["kr"])}</small>',
   f"{esc(s['city'])} · {esc(s['grp'])}<br><small>{esc(s.get('area',''))}</small>",
   esc(cfg[status_on(s,today)] if status_on(s,today) in cfg else cfg['unk']),
   esc(cfg[status_on(s,tomorrow)] if status_on(s,tomorrow) in cfg else cfg['unk']),
   esc(field(r.get('hours'),lg) or cfg['unk']),esc(field(r.get('closed'),lg) or cfg['unk']),
   esc(solo or cfg['unk']),esc(wx(s['city'],lg)),esc(field(r.get('subway'),lg) or cfg['unk']),
   esc(s.get('verified') or checked),near or cfg['unk']]
  rows.append(f'<tr id="spot-{s["no"]}" data-search="{esc((name+" "+tags).lower())}">' + ''.join(f'<td>{x}</td>' for x in cells)+'</tr>')
 assert len(rows)==109
 tom_names=', '.join(esc(s.get(cfg['name']) or s['en']) for s in tom_closed)
 summary=f"Checked {checked} ({cov}/109). Today: {counts['open']} open, {counts['closed']} closed, {counts['notice']} notice, {counts['unknown']} {cfg['unk']}. Tomorrow closed ({len(tom_closed)}/109): {tom_names}. {cfg['note']}"
 page=f'''<!doctype html><html lang="{cfg['lang']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(cfg['title'])}</title><meta name="description" content="{esc(summary[:150])}">
<link rel="canonical" href="https://koreatravelbible.com/{cfg['path']}/">
<link rel="manifest" href="/manifest.json"><link rel="icon" href="/favicon.ico" sizes="any">
<style>body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;margin:0 auto;max-width:1180px;padding:24px 16px 48px;line-height:1.55}}input{{width:100%;padding:12px;font-size:16px;box-sizing:border-box}}.tw{{overflow-x:auto;max-width:100%}}table{{border-collapse:collapse;width:100%;min-width:980px;font-size:14px}}th,td{{border:1px solid #ddd;padding:7px;text-align:left;vertical-align:top}}th{{background:#fff1e8;position:sticky;top:0}}@media(max-width:520px){{table{{min-width:860px;font-size:13px}}h1{{font-size:1.35rem}}}}</style></head>
<body><p><a href="/">Korea Travel Bible</a> · 109 places free · 105 daily + 4 weekly</p>
<h1>{esc(cfg['h1'])}</h1><p>{esc(summary)}</p>
<input id="q" type="search" placeholder="{esc(cfg['search'])}" aria-label="{esc(cfg['search'])}">
<div class="tw"><table><thead><tr>{''.join(f'<th>{esc(h)}</th>' for h in cfg['heads'])}</tr></thead><tbody>{''.join(rows)}</tbody></table></div>
<h2>{esc(cfg['faq'])}</h2><p>{esc(cfg['unk'])} = not observed; never shown as open. Tomorrow follows published closing rules and is confirmed by the dawn check. {esc(cfg['note'])}</p>
<p><a href="/stats/">109 places in numbers</a> · <a href="/hub/nearby/">Nearby &amp; 14-day schedules</a></p>
<script>document.getElementById('q').addEventListener('input',function(e){{var q=e.target.value.toLowerCase();document.querySelectorAll('tbody tr').forEach(function(r){{r.style.display=r.dataset.search.includes(q)?'':'none'}})}});</script>
</body></html>'''
 out=os.path.join(ROOT,cfg['path'],'index.html');os.makedirs(os.path.dirname(out),exist_ok=True)
 open(out,'w',encoding='utf-8').write(page)
 print(cfg['path'],len(rows),counts,'tomorrow_closed',len(tom_closed))
