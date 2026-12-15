/* 홈 카드 피드: 2열/1열 토글 + 저장(nearby와 같은 ktbhub.favs.v1 계약) */
(function(){'use strict';
var feed=document.querySelector('.ktb-feed');if(!feed)return;
var KEY='ktb.homeFeedCols',FAV='ktbhub.favs.v1';
function get(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v):d}catch(e){return d}}
function set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function paintCols(c){feed.setAttribute('data-cols',c);feed.querySelectorAll('.ktb-feed-toggle button').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-cols')===c?'true':'false')})}
paintCols(get(KEY,'2')==='1'?'1':'2');
feed.querySelectorAll('.ktb-feed-toggle button').forEach(function(b){b.addEventListener('click',function(){var c=b.getAttribute('data-cols');set(KEY,c);paintCols(c)})});
/* 2026-12-12 잠금 비율 30% — 2열 × 5행=10장(무료 7 + 잠금 3)으로 고정한다.
   잠금 티저는 전체의 정확히 1/3(30%)이고 마지막 행도 비지 않는다.
   HTML이 이미 10장이면 아무것도 만들지 않고, 어떤 로케일이 모자랄 때만 아래 복제가
   채운다 — 잠금 티저는 이름·주소·좌표·data-no·data-photo-slot을 새로 만들지 않는다
   (기존 잠금분을 복제하고 배경·그림만 바꾼다).
   2026-12-12 색조화: 복제분의 배경도 살구-크림 1종(#FFE3D3 → #FFC9AE)으로 통일. */
var grid=feed.querySelector('.ktb-feed-grid');
var cards=grid?grid.querySelectorAll('.ktb-fcard'):[];
var locked=grid?grid.querySelectorAll('.ktb-fcard--locked'):[];
if(locked.length && cards.length<10){
  var PH='linear-gradient(150deg,#FFE3D3,#FFC9AE)',ICON=['📸','🧺','💄','☕'];
  var base=locked[locked.length-1],need=10-cards.length,i;
  for(i=0;i<need;i++){
    var c=base.cloneNode(true),m=c.querySelector('.ktb-fcard-media');
    if(m){m.style.background=PH;var g=m.firstElementChild;if(g)g.textContent=ICON[i%ICON.length]}
    grid.appendChild(c);
  }
}
/* 저장 버튼: 글리프는 인라인 SVG 하트 (2026-12-12 #100714). 안드로이드가 🔖 를
   빨간 꼬리표로 그려 카드마다 다른 그림이 됐다 — 이제 OS 폰트와 무관한 같은 하트다.
   HTML이 이미 하트를 들고 있으면 그대로 두고, 옛 글리프만 있으면 교체한다. */
var HEART='<svg class="ic-heart" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 20.3c-.3 0-.58-.1-.8-.3C7.2 16.7 3.4 13.5 3.4 9.7c0-2.6 2-4.6 4.5-4.6 1.4 0 2.8.7 3.7 1.9 1.1-1.2 2.4-1.9 3.8-1.9 2.5 0 4.5 2 4.5 4.6 0 3.8-3.8 7-7.8 10.3-.22.2-.5.3-.8.3z"/></svg>';
feed.querySelectorAll('.ktb-fsave').forEach(function(btn){
  if(!btn.querySelector('.ktb-fsave-g')){var g=document.createElement('span');g.className='ktb-fsave-g';g.setAttribute('aria-hidden','true');g.innerHTML=HEART;btn.textContent='';btn.appendChild(g)}
});
var favs=get(FAV,[]);if(!Array.isArray(favs))favs=[];
favs=favs.map(Number).filter(function(n){return !isNaN(n)});
feed.querySelectorAll('.ktb-fsave').forEach(function(btn){var no=Number(btn.getAttribute('data-no'));
 function paint(){btn.setAttribute('aria-pressed',favs.indexOf(no)>-1?'true':'false')}
 paint();btn.addEventListener('click',function(){var i=favs.indexOf(no);if(i>-1)favs.splice(i,1);else favs.push(no);set(FAV,favs);paint();savedPaint()})});

/* ---------------------------------------------------------------- saved chip
   2026-12-12 회장님 지시 (#101076·#101084) — 검색창 아래 상황 칩의 첫 자리에
   "❤️ Saved (N)"을 두고, 누르면 이 피드를 찜한 카드만 남긴다(다시 누르면 전체).
   N은 카드의 하트를 누르거나 해제할 때 그 자리에서 다시 읽는다. 저장은
   ktbhub.favs.v1 하나뿐이라 /hub/nearby/ 의 Saved 필터와 늘 같은 수를 센다. */
var chip=document.getElementById('ktbSavedChip');
var bar=document.getElementById('ktbSavedBar');
var numEl=chip?chip.querySelector('.kb-n'):null;
var moreLink=bar?bar.querySelector('[data-saved-more]'):null;
var planLink=bar?bar.querySelector('[data-saved-plan]'):null;
var only=false;
/* 2026-12-15 — "See all N saved on the map" was hard-wired to /hub/nearby/?saved=1,
   so a Spanish, Japanese, Traditional or Simplified Chinese home sent the reader to
   the English list. The language comes from the address, the same way the footer
   label code reads it. */
var LANGP=(function(){
  var q=(location.search.match(/[?&]lang=(en|ja|tw|cn|es)\b/)||[])[1];
  if(q) return q;
  var m=location.pathname.match(/^\/(ja|tw|cn|es)(?:\/|$)/);
  return m?m[1]:'en';
})();

function feedNos(){
  var m={},list=grid?grid.querySelectorAll('.ktb-fcard'):[];
  for(var i=0;i<list.length;i++){
    var b=list[i].querySelector('.ktb-fsave[data-no]');
    if(b)m[Number(b.getAttribute('data-no'))]=list[i];
  }
  return m;
}
function savedPaint(){
  if(!chip)return;
  favs=get(FAV,[]);if(!Array.isArray(favs))favs=[];
  favs=favs.map(Number).filter(function(n){return !isNaN(n)});
  var n=favs.length;
  if(numEl)numEl.textContent=String(n);
  chip.setAttribute('aria-pressed',only?'true':'false');
  chip.classList.toggle('has',n>0);
  chip.classList.toggle('on',only);
  var map=feedNos(),inFeed=0;
  for(var i=0;i<favs.length;i++)if(map[favs[i]])inFeed++;
  grid.querySelectorAll('.ktb-fcard').forEach(function(card){
    var b=card.querySelector('.ktb-fsave[data-no]');
    var on=!!(b&&favs.indexOf(Number(b.getAttribute('data-no')))>-1);
    if(on)card.setAttribute('data-saved','1');else card.removeAttribute('data-saved');
  });
  if(bar){
    bar.hidden=!only;
    if(moreLink){
      var tpl=moreLink.getAttribute(n===1?'data-tpl1':'data-tpl')||moreLink.getAttribute('data-tpl')||'';
      moreLink.textContent=tpl.replace('{n}',String(n));
      moreLink.href=LANGP==='en'?'/hub/nearby/?saved=1':'/hub/nearby/'+LANGP+'/?saved=1';
    }
    if(planLink){
      var d=n<=3?1:(n<=8?3:7);
      /* one day is singular in Spanish: the page can carry data-tpl1 for it */
      planLink.textContent=(planLink.getAttribute(d===1?'data-tpl1':'data-tpl')||planLink.getAttribute('data-tpl')||'').replace('{n}',String(d));
      planLink.href='/tools/day-route/?mode=saved&days='+d;
    }
  }
  feed.classList.toggle('ktb-feed--saved',only);
  var empty=grid.querySelector('.ktb-feed-emptynote');
  if(only&&inFeed===0){
    if(!empty&&grid){
      empty=document.createElement('p');
      empty.className='ktb-feed-emptynote';
      empty.innerHTML=chip.getAttribute('data-none')||'';
      grid.appendChild(empty);
    }
  }else if(empty){empty.parentNode.removeChild(empty)}
  return n;
}
var toastEl=null,toastT=0;
function toast(msg){
  if(!msg)return;
  if(!toastEl){toastEl=document.createElement('div');toastEl.className='ktb-toast';toastEl.setAttribute('role','status');toastEl.setAttribute('aria-live','polite');document.body.appendChild(toastEl)}
  toastEl.textContent=msg;toastEl.classList.add('show');
  clearTimeout(toastT);toastT=setTimeout(function(){toastEl.classList.remove('show')},2600);
}
if(chip){
  chip.addEventListener('click',function(){
    var n=savedPaint();
    if(!n){only=false;feed.classList.remove('ktb-feed--saved');toast(chip.getAttribute('data-empty'));return}
    only=!only;savedPaint();
    if(only&&feed.scrollIntoView)feed.scrollIntoView({block:'start',behavior:'smooth'});
  });
  /* 옆 탭이나 /hub/nearby/ 에서 저장하고 돌아온 경우 */
  window.addEventListener('storage',function(e){if(e.key===FAV)savedPaint()});
  window.addEventListener('pageshow',function(){savedPaint()});
  savedPaint();
}
})();
