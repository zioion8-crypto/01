/* Korea Travel Bible tool top verdict modules (816 / 812 A-1).
   Data injected by generator from scripts/transit_fare_data.py.
   No raw landing time ever leaves the browser (bucket only). */
(function(){
"use strict";
var DATA=window.KTB_TRANSIT_DATA||{baseFare:1550,climate1Day:5000,breakEvenRides:4,asOf:"2026-12-25",source:"official fare notice (check before travel)"};
var T={
en:{ios:"iPhone 1-day verdict",rides:"Rides today",card:"I have a physical card",share:"Share verdict",
 climate:"Climate Card 1-day wins at this ride count.",tmoney:"Pay per ride (T-money) is cheaper today.",
 iosNote:"iPhone: a physical card is needed for the Climate Card; Apple Wallet T-money is the tap-and-go alternative.",
 last:"Last-train verdict",term:"Terminal",land:"Landing time",bag:"Exit + baggage",min:"min",
 ok:"You should make the train — still check your station's own last train in the official app.",
 tight:"Tight. Check the official last-train time for your station before you rely on it.",
 late:"Plan on the night bus or a taxi; do not count on the last train.",
 checked:"Checked "},
ja:{ios:"iPhone 1日判定",rides:"今日の乗車回数",card:"実物カードを持っている",share:"判定を共有",
 climate:"この回数なら気候同行カード1日券が得です。",tmoney:"今日は都度払い（T-money）が安いです。",
 iosNote:"iPhone：気候同行カードは実物カードが必要。Apple WalletのT-moneyが代替です。",
 last:"終電判定",term:"ターミナル",land:"着陸時刻",bag:"入国＋荷物",min:"分",
 ok:"電車に間に合う見込みです。各駅の終電は公式アプリで確認を。",
 tight:"際どいです。公式の終電時刻を先に確認してください。",
 late:"深夜バスかタクシーを前提にしてください。終電は当てにしないで。",
 checked:"確認 "},
tw:{ios:"iPhone 一日判定",rides:"今天搭乘次數",card:"我有實體卡",share:"分享判定",
 climate:"這個次數買氣候同行卡一日券較划算。",tmoney:"今天逐次付費（T-money）較便宜。",
 iosNote:"iPhone：氣候同行卡需要實體卡；Apple Wallet T-money 是替代方案。",
 last:"末班車判定",term:"航廈",land:"降落時間",bag:"入境＋行李",min:"分鐘",
 ok:"應該趕得上電車 — 仍請在官方 App 確認該站末班車。",
 tight:"很趕。請先確認官方末班車時間。",
 late:"請以深夜巴士或計程車為前提，不要指望末班車。",
 checked:"核對 "},
es:{ios:"Veredicto iPhone 1 día",rides:"Viajes hoy",card:"Tengo tarjeta física",share:"Compartir veredicto",
 climate:"La Climate Card de 1 día gana con estos viajes.",tmoney:"Pagar por viaje (T-money) sale más barato hoy.",
 iosNote:"iPhone: la Climate Card necesita tarjeta física; T-money en Apple Wallet es la alternativa.",
 last:"Veredicto último tren",term:"Terminal",land:"Hora de aterrizaje",bag:"Salida + equipaje",min:"min",
 ok:"Deberías llegar al tren; confirma el último tren de tu estación en la app oficial.",
 tight:"Justo. Confirma la hora oficial del último tren antes de confiar.",
 late:"Cuenta con el bus nocturno o un taxi; no cuentes con el último tren.",
 checked:"Comprobado "}};
function lang(){var p=location.pathname;if(p.indexOf("/ja/")===0)return"ja";if(p.indexOf("/tw/")===0)return"tw";if(p.indexOf("/es/")===0)return"es";
 var q=new URLSearchParams(location.search).get("lang");return T[q]?q:"en";}
function track(tool,bucket){try{if(window.gtag)gtag("event","tool_result",{tool_id:tool,lang:lang(),result_bucket:bucket,placement:"top_module"});}catch(e){}}
function shareBtn(text,campaign){var b=document.createElement("button");b.type="button";b.textContent=T[lang()].share;
 b.style.cssText="min-height:44px;padding:0 16px;border-radius:999px;border:0;background:#ff5a3c;color:#fff;font-weight:700;cursor:pointer";
 b.addEventListener("click",function(){var url=location.origin+location.pathname+"?utm_source=share&utm_campaign="+campaign;
  if(window.KTBShare&&KTBShare.share)KTBShare.share({title:document.title,text:text(),url:url,campaign:campaign});
  else if(navigator.share)navigator.share({title:document.title,text:text(),url:url});
  else if(navigator.clipboard)navigator.clipboard.writeText(text()+" "+url);});return b;}
function box(title){var s=document.createElement("section");s.setAttribute("data-tool-top","");
 s.style.cssText="max-width:720px;margin:16px auto;padding:16px;border:2px solid #ff5a3c;border-radius:16px;font-size:18px;line-height:1.5";
 var h=document.createElement("h2");h.textContent=title;h.style.cssText="font-size:22px;margin:0 0 12px";s.appendChild(h);return s;}
function verdictEl(){var v=document.createElement("p");v.setAttribute("aria-live","polite");
 v.style.cssText="font-size:20px;font-weight:800;margin:12px 0";return v;}
function mountIos(host){var t=T[lang()],s=box(t.ios),rides=4,card=false;
 var lab=document.createElement("label");lab.textContent=t.rides+" ";
 var input=document.createElement("input");input.type="number";input.min="0";input.max="12";input.value="4";
 input.style.cssText="min-height:44px;font-size:20px;width:80px";lab.appendChild(input);s.appendChild(lab);
 var lab2=document.createElement("label");lab2.style.cssText="display:flex;gap:8px;align-items:center;min-height:44px";
 var chk=document.createElement("input");chk.type="checkbox";chk.style.cssText="width:24px;height:24px";
 lab2.appendChild(chk);lab2.appendChild(document.createTextNode(t.card));s.appendChild(lab2);
 var v=verdictEl(),note=document.createElement("p");note.textContent=t.iosNote;
 var meta=document.createElement("p");meta.textContent=t.checked+DATA.asOf+" · "+DATA.source;meta.style.fontSize="14px";
 function upd(){rides=Math.max(0,Math.min(12,parseInt(input.value||"0",10)));card=chk.checked;
  var win=rides>=DATA.breakEvenRides;v.textContent=win?t.climate:t.tmoney;
  track("subway-cost-calc",win?"climate_1day":"pay_per_ride");}
 input.addEventListener("input",upd);chk.addEventListener("change",upd);
 s.appendChild(v);s.appendChild(note);s.appendChild(meta);
 s.appendChild(shareBtn(function(){return v.textContent;},"climate_1day"));host.prepend(s);upd();}
function mountLast(host){var t=T[lang()],s=box(t.last);
 var term=document.createElement("select");term.setAttribute("aria-label",t.term);
 term.style.cssText="min-height:44px;font-size:18px";["T1","T2"].forEach(function(x){var o=document.createElement("option");o.textContent=x;term.appendChild(o);});
 var lab=document.createElement("label");lab.textContent=t.land+" ";
 var time=document.createElement("input");time.type="time";time.value="21:30";time.style.cssText="min-height:44px;font-size:20px";
 lab.appendChild(time);
 var bag=document.createElement("div");bag.setAttribute("role","group");bag.setAttribute("aria-label",t.bag);
 var mins=60,chips=[];
 [40,60,90].forEach(function(m){var b=document.createElement("button");b.type="button";b.textContent=m+" "+t.min;
  b.style.cssText="min-height:44px;padding:0 14px;margin:4px;border-radius:999px;border:1px solid #d8cfc4;background:transparent;cursor:pointer";
  b.addEventListener("click",function(){mins=m;upd();});chips.push(b);bag.appendChild(b);});
 var v=verdictEl(),meta=document.createElement("p");meta.textContent=t.checked+DATA.asOf+" · "+DATA.source;meta.style.fontSize="14px";
 function upd(){var p=(time.value||"21:30").split(":"),ready=(+p[0])*60+(+p[1])+mins+(term.value==="T2"?15:0);
  var bucket=ready<=22*60+30?"ok":(ready<=23*60+30?"tight":"late");
  v.textContent=t[bucket];track("night-arrival",bucket);}
 term.addEventListener("change",upd);time.addEventListener("input",upd);
 s.appendChild(term);s.appendChild(lab);s.appendChild(bag);s.appendChild(v);s.appendChild(meta);
 s.appendChild(shareBtn(function(){return v.textContent;},"incheon_last_train"));host.prepend(s);upd();}
function init(){var mode=new URLSearchParams(location.search).get("mode");
 var host=document.querySelector("main")||document.body;
 if(mode==="ios-1day")mountIos(host);
 else if(mode==="last-train")mountLast(host);}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",init);else init();
})();
