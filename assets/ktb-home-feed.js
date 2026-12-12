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
   새로 만들지 않는다(기존 4장을 복제하고 배경·그림만 바꾼다). */
var grid=feed.querySelector('.ktb-feed-grid');
var cards=grid?grid.querySelectorAll('.ktb-fcard'):[];
var locked=grid?grid.querySelectorAll('.ktb-fcard--locked'):[];
if(locked.length && cards.length<12){
  var PAL=[['linear-gradient(150deg,#DCE8D8,#A9C6A4)','📸'],['linear-gradient(150deg,#FFE9B8,#FFD27A)','🧺'],['linear-gradient(150deg,#FCE0EC,#F6B8D0)','💄'],['linear-gradient(150deg,#EAD9C2,#D3B48C)','☕']];
  var base=locked[locked.length-1],need=12-cards.length,i;
  for(i=0;i<need;i++){
    var c=base.cloneNode(true),m=c.querySelector('.ktb-fcard-media');
    if(m){var p=PAL[i%PAL.length];m.style.background=p[0];var g=m.firstElementChild;if(g)g.textContent=p[1]}
    grid.appendChild(c);
  }
}
/* 저장 버튼: 글리프를 span으로 감싸 눌림을 코랄 채움 + 흰 글리프로 선명하게 */
feed.querySelectorAll('.ktb-fsave').forEach(function(btn){
  if(!btn.querySelector('.ktb-fsave-g')){var g=document.createElement('span');g.className='ktb-fsave-g';g.setAttribute('aria-hidden','true');g.textContent=btn.textContent.trim();btn.textContent='';btn.appendChild(g)}
});
var favs=get(FAV,[]);if(!Array.isArray(favs))favs=[];
feed.querySelectorAll('.ktb-fsave').forEach(function(btn){var no=Number(btn.getAttribute('data-no'));
 function paint(){btn.setAttribute('aria-pressed',favs.indexOf(no)>-1?'true':'false')}
 paint();btn.addEventListener('click',function(){var i=favs.indexOf(no);if(i>-1)favs.splice(i,1);else favs.push(no);set(FAV,favs);paint()})});
})();
