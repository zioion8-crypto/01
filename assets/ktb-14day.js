/* KTB next-14-days schedule: today/tomorrow on cards, 14-day table in detail.
   Rules only (spot-closures) + dated notices/alerts; unobserved = unknown.
   Future days are a published-rule projection, never a guarantee. */
(function(){'use strict';if(window.KTB14)return;
var L={en:{today:'Today',tom:'Tomorrow',open:'Open',closed:'Closed',notice:'Notice',unk:'Not confirmed',title:'Next 14 days',note:'Published closing rules as checked {d} · coverage {c}/109. Future notices can change this — re-check the night before.',hol:'Holiday',shift:'Palace shift',reg:'Regular closing'},
ja:{today:'今日',tom:'明日',open:'営業',closed:'休み',notice:'告知',unk:'未確認',title:'今後14日',note:'{d}確認の公表休業ルール · {c}/109か所。今後の告知で変わる場合があります。前夜に再確認を。',hol:'祝日',shift:'宮殿の振替',reg:'定休日'},
zh:{today:'今天',tom:'明天',open:'營業',closed:'公休',notice:'公告',unk:'未確認',title:'未來14天',note:'依{d}查核的公布公休規則 · {c}/109處。未來公告可能變更，出發前一晚請再確認。',hol:'假日',shift:'宮殿順延',reg:'固定公休'},
cn:{today:'今天',tom:'明天',open:'营业',closed:'休息',notice:'公告',unk:'未确认',title:'未来14天',note:'按{d}核实的公布休息规则 · {c}/109处。未来公告可能变更，出发前一晚请再确认。',hol:'假日',shift:'宫殿顺延',reg:'固定休息'},
es:{today:'Hoy',tom:'Mañana',open:'Abierto',closed:'Cerrado',notice:'Aviso',unk:'Sin confirmar',title:'Próximos 14 días',note:'Reglas publicadas verificadas el {d} · cobertura {c}/109. Un aviso futuro puede cambiarlo: revísalo la noche anterior.',hol:'Feriado',shift:'Palacio: se corre',reg:'Cierre regular'}};
function lang(){var m=location.pathname.match(/^\/(ja|tw|cn|es)(?:\/|$)/);if(m)return m[1]==='tw'?'zh':m[1];var h=document.documentElement.lang||'';if(h.indexOf('ja')===0)return'ja';if(h.indexOf('zh-Hant')===0||h.indexOf('zh-TW')===0)return'zh';if(h.indexOf('zh')===0)return'cn';if(h.indexOf('es')===0)return'es';return'en'}
function ymd(d){return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')}
function kstToday(){var n=new Date(),u=n.getTime()+n.getTimezoneOffset()*60000;var k=new Date(u+9*3600000);return new Date(k.getFullYear(),k.getMonth(),k.getDate())}
function add(d,n){var x=new Date(d);x.setDate(x.getDate()+n);return x}
var DATA=null,loading=null;
function load(){if(DATA)return Promise.resolve(DATA);if(loading)return loading;
loading=Promise.all(['/hub/data/spot-closures.json','/hub/data/today-alerts.json','/hub/data/spot-status.json'].map(function(u){return fetch(u).then(function(r){if(!r.ok)throw 0;return r.json()})}))
.then(function(a){DATA={closures:a[0],alerts:a[1],status:a[2]};return DATA}).catch(function(){return null});return loading}
function reason(rule,d,holidays){if(!rule)return null;var ds=ymd(d),kinds={};holidays.forEach(function(h){if(h.date===ds)kinds[h.kind]=1});
if(rule.shift){var w=rule.w||[];if(w.indexOf(d.getDay())>-1&&Object.keys(kinds).length)return null;
var p=add(d,-1),ph=holidays.some(function(h){return h.date===ymd(p)});if(w.indexOf(p.getDay())>-1&&ph&&!Object.keys(kinds).length)return'shift'}
var hol=rule.hol||[];for(var i=0;i<hol.length;i++){if(hol[i]==='ph'&&Object.keys(kinds).length)return'hol';if(kinds[hol[i]])return'hol'}
if((rule.w||[]).indexOf(d.getDay())>-1){if(rule.nth&&rule.nth.indexOf(Math.floor((d.getDate()-1)/7)+1)<0)return null;return'reg'}return null}
function statusOn(no,d,notice){if(!DATA)return'unk';var st=(DATA.status.spots||{})[String(no)];
if(st&&st.status==='unknown')return'unk';
var r=reason((DATA.closures.spots||{})[String(no)],d,DATA.closures.holidays||[]);if(r)return'closed:'+r;
var ds=ymd(d),al=(DATA.alerts.alerts||[]).some(function(a){return a.spotNo===Number(no)&&(!a.from||a.from<=ds)&&(!a.to||ds<=a.to)});
if(al)return'notice';
if(notice&&(notice.from||notice.to)&&(!notice.from||notice.from<=ds)&&(!notice.to||ds<=notice.to))return'notice';
return'open'}
function label(s,t){var p=s.split(':');return p[0]==='closed'?t.closed+(p[1]?' · '+t[p[1]]:''):t[p[0]]||t.unk}
function chip(no){var t=L[lang()]||L.en,d=kstToday();
return '<span class="ktb-14chip" style="display:block;margin-top:6px;font-size:12px;line-height:1.5">'+
esc(t.today)+' '+esc(label(statusOn(no,d),t))+' · '+esc(t.tom)+' '+esc(label(statusOn(no,add(d,1)),t))+'</span>'}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function paintCards(){load().then(function(){if(!DATA)return;
document.querySelectorAll('.ktb-fcard').forEach(function(card){if(card.querySelector('.ktb-14chip'))return;
var b=card.querySelector('.ktb-fsave[data-no]');if(!b)return;var host=card.querySelector('.ktb-fcard-body')||card;
host.insertAdjacentHTML('beforeend',chip(Number(b.getAttribute('data-no'))))})})}
function detailHTML(no,notice,lg){var t=L[lg]||L[lang()]||L.en;if(!DATA)return'';
var d0=kstToday(),rows='';
for(var i=0;i<14;i++){var d=add(d0,i),s=statusOn(no,d,notice);
rows+='<tr><td style="padding:6px 8px;white-space:nowrap">'+esc(ymd(d).slice(5))+'</td><td style="padding:6px 8px">'+esc(d.toLocaleDateString(lg==='zh'?'zh-TW':lg,{weekday:'short'}))+'</td><td style="padding:6px 8px">'+esc(label(s,t))+'</td></tr>'}
var meta=DATA.status.meta||{},cov=(meta.coverage||{}).checked||105;
return '<section class="ktb-sd-sec ktb-14day"><h3>📅 '+esc(t.title)+'</h3>'+
'<div style="overflow-x:auto;max-width:100%"><table style="width:100%;border-collapse:collapse;font-size:14px">'+rows+'</table></div>'+
'<p class="ktb-sd-orig">'+esc(t.note.replace('{d}',meta.updated||'').replace('{c}',cov))+'</p></section>'}
window.KTB14={load:load,detailHTML:detailHTML,paintCards:paintCards,statusOn:statusOn};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',paintCards);else paintCards();
})();
