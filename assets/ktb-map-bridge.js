/* Korea Travel Bible map bridge (816): one folded sheet, every map app.
   No server, no paid API. Amap/Baidu use name search (coordinate offset). */
(function(){
"use strict";
var L={en:{open:"Open in maps",copy:"Copy Korean address",copied:"Copied",pins:"Move your Google pins →"},
ja:{open:"地図で開く",copy:"韓国語住所をコピー",copied:"コピーしました",pins:"Googleのピンを移す →"},
tw:{open:"用地圖開啟",copy:"複製韓文地址",copied:"已複製",pins:"把 Google 圖釘轉過來 →"},
cn:{open:"用地图打开",copy:"复制韩文地址",copied:"已复制",pins:"把 Google 图钉转过来 →"},
es:{open:"Abrir en mapas",copy:"Copiar dirección en coreano",copied:"Copiado",pins:"Mueve tus pines de Google →"}};
function bridgeUrl(){var l=lang();return l==="en"?"/tools/map-bridge/":l==="cn"?"https://cn.koreatravelbible.com/tools/map-bridge/":"/"+l+"/tools/map-bridge/";}
function pinsLink(placement){var a=document.createElement("a");a.href=bridgeUrl();a.textContent=L[lang()].pins;
 a.setAttribute("data-g2n-pins-link","");
 a.style.cssText="min-height:44px;display:inline-flex;align-items:center;padding:0 14px;border-radius:999px;border:1px solid #ffd9c9;background:#fff3ec;text-decoration:none;color:inherit;font-weight:700";
 a.addEventListener("click",function(){try{if(window.gtag&&!/[?&]qa=1(?:&|$)/.test(location.search))gtag("event","cta_click",{placement:placement,destination:"map_bridge",lang:lang()});}catch(e){}});
 return a;}
function lang(){var p=location.pathname;if(p.indexOf("/ja/")===0)return"ja";if(p.indexOf("/tw/")===0)return"tw";if(p.indexOf("/es/")===0)return"es";if(location.hostname.indexOf("cn.")===0||p.indexOf("/cn/")===0)return"cn";var q=new URLSearchParams(location.search).get("lang");return L[q]?q:"en";}
function enc(s){return encodeURIComponent(s||"");}
function links(spot){
 var name=spot.kr||spot.en||spot.name||"",addr=spot.addrKo||spot.addr||"";
 return [
  ["Naver","https://map.naver.com/p/search/"+enc(name)],
  ["Google","https://www.google.com/maps/search/?api=1&query="+enc(name+" "+addr)],
  ["Kakao","https://map.kakao.com/?q="+enc(name)],
  ["高德","https://uri.amap.com/search?keyword="+enc(name)+"&src=koreatravelbible"],
  ["百度","https://map.baidu.com/search/"+enc(name)]];
}
function track(dest,surface){try{if(window.gtag&&!/[?&]qa=1(?:&|$)/.test(location.search))gtag("event","cta_click",{placement:"map_bridge_"+surface,destination:dest,lang:lang(),page_path:location.pathname});}catch(e){}}
function sheet(spot,surface){
 var t=L[lang()],d=document.createElement("details");
 d.className="ktb-map-bridge";d.setAttribute("data-map-bridge-sheet","");if(spot&&spot.no)d.setAttribute("data-spot-no",spot.no);
 d.style.cssText="margin:8px 0;font-size:15px";
 var sum=document.createElement("summary");sum.textContent="🗺 "+t.open;
 sum.style.cssText="min-height:44px;display:flex;align-items:center;cursor:pointer;font-weight:700";
 d.appendChild(sum);
 var row=document.createElement("div");row.style.cssText="display:flex;flex-wrap:wrap;gap:8px;padding:8px 0";
 links(spot).forEach(function(pair,i){
  var a=document.createElement("a");a.href=pair[1];a.target="_blank";a.rel="noopener";a.textContent=pair[0];
  a.style.cssText="min-height:44px;display:inline-flex;align-items:center;padding:0 14px;border-radius:999px;border:1px solid #d8cfc4;text-decoration:none;color:inherit"+(i===0?";background:#ff5a3c;color:#fff;border-color:#ff5a3c;font-weight:700":"");
  a.addEventListener("click",function(){track(pair[0],surface);});row.appendChild(a);});
 var addr=spot.addrKo||((spot.kr||"")+" "+(spot.addr||"")).trim();
 if(addr){var b=document.createElement("button");b.type="button";b.textContent=t.copy;
  b.style.cssText="min-height:44px;padding:0 14px;border-radius:999px;border:1px solid #d8cfc4;background:transparent;color:inherit;cursor:pointer";
  b.setAttribute("data-addr-copy",surface);if(spot&&spot.no)b.setAttribute("data-spot-no",spot.no);
  b.addEventListener("click",function(){try{if(window.ktbTrack){var p={surface:surface};if(spot&&spot.no)p.spotNo=spot.no;window.ktbTrack("addr_copy",p);}}catch(e){}
   function done(){b.textContent=t.copied;}
   if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(addr).then(done,done);
   else{var ta=document.createElement("textarea");ta.value=addr;document.body.appendChild(ta);ta.select();try{document.execCommand("copy");}catch(e){}ta.remove();done();}});
  row.appendChild(b);}
 row.appendChild(pinsLink("g2n_map_sheet_link"));
 d.appendChild(row);return d;
}
function surfaceOf(){var p=location.pathname;
 if(p.indexOf("open-today")>-1)return"open_today";
 if(p.indexOf("day-route")>-1)return"day_route";
 if(p.indexOf("order-card")>-1)return"order_card";
 if(p.indexOf("/near/")>-1)return"near";return"detail";}
function init(){
 var p=location.pathname;
 if((p.indexOf("/hub/nearby/")>-1||p.indexOf("/near/")>-1)&&!document.querySelector("[data-g2n-pins-link]")){
  var wrap=document.createElement("div");
  wrap.style.cssText="max-width:760px;margin:16px auto;padding:0 16px";
  wrap.appendChild(pinsLink("g2n_nearby_link"));
  document.body.appendChild(wrap);}
 if(document.querySelector("[data-map-bridge-sheet]"))return;
 var surface=surfaceOf(),seen=[];
 document.querySelectorAll('a[href*="map.naver.com"],a[href*="google.com/maps"]').forEach(function(a){
  var host=a.closest("li,tr,article,section,div")||a.parentElement;
  if(!host||seen.indexOf(host)>-1)return;seen.push(host);
  var label=(host.querySelector("h1,h2,h3,strong,b")||{}).textContent||a.textContent||"";
  host.appendChild(sheet({name:label.trim()},surface));});
 document.querySelectorAll("[data-map-bridge]").forEach(function(el){
  try{el.appendChild(sheet(JSON.parse(el.getAttribute("data-map-bridge")),surface));}catch(e){}});
}
window.KTBMapBridge={sheet:sheet,links:links,init:init};
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",init);else init();
})();
