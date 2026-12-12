/* 홈 카드 피드: 2열/1열 토글 + 저장(nearby와 같은 ktbhub.favs.v1 계약) */
(function(){'use strict';
var feed=document.querySelector('.ktb-feed');if(!feed)return;
var KEY='ktb.homeFeedCols',FAV='ktbhub.favs.v1';
function get(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v):d}catch(e){return d}}
function set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function paintCols(c){feed.setAttribute('data-cols',c);feed.querySelectorAll('.ktb-feed-toggle button').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-cols')===c?'true':'false')})}
paintCols(get(KEY,'2')==='1'?'1':'2');
feed.querySelectorAll('.ktb-feed-toggle button').forEach(function(b){b.addEventListener('click',function(){var c=b.getAttribute('data-cols');set(KEY,c);paintCols(c)})});
/* 2026-12-12 #100206 ④ — 2열 마지막 행이 비지 않도록 잠금 티저를 5장까지 채워
   총 12장(무료 7 + 잠금 5). 잠금 티저는 이름·주소·좌표·data-no·data-photo-slot을
   새로 만들지 않는다(기존 4장을 복제하고 배경·그림만 바꾼다).
   2026-12-12 색조화: 복제분의 배경도 살구-크림 1종(#FFE3D3 → #FFC9AE)으로 통일. */
var grid=feed.querySelector('.ktb-feed-grid');
var cards=grid?grid.querySelectorAll('.ktb-fcard'):[];
var locked=grid?grid.querySelectorAll('.ktb-fcard--locked'):[];
if(locked.length && cards.length<12){
  var PH='linear-gradient(150deg,#FFE3D3,#FFC9AE)',ICON=['📸','🧺','💄','☕'];
  var base=locked[locked.length-1],need=12-cards.length,i;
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
feed.querySelectorAll('.ktb-fsave').forEach(function(btn){var no=Number(btn.getAttribute('data-no'));
 function paint(){btn.setAttribute('aria-pressed',favs.indexOf(no)>-1?'true':'false')}
 paint();btn.addEventListener('click',function(){var i=favs.indexOf(no);if(i>-1)favs.splice(i,1);else favs.push(no);set(FAV,favs);paint()})});
})();
