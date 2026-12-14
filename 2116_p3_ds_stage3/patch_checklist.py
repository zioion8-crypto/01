#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Stage 3 · /tools/arrival-checklist/ becomes the design system's answer card
(3_design_system §2.8, 2_subpages §6).

What changes, and nothing else:

  * the design system's sheet and body classes — the panels, the inputs, the
    picker, the twelve checks and the coral bar all read from ktb-ds.css now;
  * one **conclusion card** above everything: "K-ETA … · e-Arrival Card from
    D-3", with the passport, the arrival date and the two reminder buttons in
    it. The form panel moves under it, so the answer is read before the typing;
  * the check states, the passport, the date, the age and the transit card are
    saved in localStorage (ktb.arrival.v1) and restored on the next visit;
  * a share link that carries the passport and the date (?nat=&d=&age=), so the
    person you send it to lands on the same answer;
  * two calendar buttons (D-3, D-0) inside the card, built in the browser from
    the arrival date — same rules as assets/ktb-ics.js, one event each;
  * once the twelve are ticked, "see day 1's route" appears and goes to
    /tools/day-route/.

Everything the page already computed stays: the K-ETA / e-Arrival verdicts, the
transit-card picker, the FAQ, the Trip.com rows and the affiliate notice.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "tools" / "arrival-checklist" / "index.html"
src = PAGE.read_text()

# ---------------------------------------------------------------- 1 · the sheet
src = src.replace(
    '<link rel="stylesheet" href="/assets/ktb-chat.css?v=20261214a">',
    '<link rel="stylesheet" href="/assets/ktb-chat.css?v=20261214a">\n'
    '<link rel="stylesheet" href="/assets/ktb-ds.css?v=20261215e">', 1)
src = src.replace("<body>", '<body class="ds-page ds-tool">', 1)

# the page now keeps the answers on the phone, so the old "nothing is saved" line
# would be untrue — say what actually happens
src = src.replace('noSave:"Nothing is saved or sent: the answer is computed on your phone.",',
                  'noSave:"Nothing leaves your phone: the answer is computed here, and what you tick is kept in this browser only.",', 1)
src = src.replace('noSave:"No se guarda ni se envía nada: la respuesta se calcula en tu teléfono.",',
                  'noSave:"Nada sale de tu teléfono: la respuesta se calcula aquí y lo que marcas queda solo en este navegador.",', 1)
src = src.replace("(its automatic link switching is off, so no link on the page is rewritten); nothing you type into this tool is stored or sent anywhere.",
                  "(its automatic link switching is off, so no link on the page is rewritten); nothing you type into this tool leaves your phone — the passport, the date and the ticks are kept in this browser's local storage so the page opens where you left it.")
src = src.replace("(la sustitución automática está desactivada, así que no se reescribe ningún enlace) (ver /privacy.html); nada de lo que escribes aquí se guarda ni se envía.",
                  "(la sustitución automática está desactivada, así que no se reescribe ningún enlace) (ver /privacy.html); nada de lo que escribes aquí sale de tu teléfono: el pasaporte, la fecha y las marcas quedan en el almacenamiento local de este navegador para que la página se abra donde la dejaste.")

# the placeholder option is painted by paintI18n, so it belongs in T
src = src.replace('noSave:"Nothing is saved or sent: the answer is computed on your phone.",',
                  'noSave:"Nothing is saved or sent: the answer is computed on your phone.",optPick:"Choose your passport",', 1)
src = src.replace('noSave:"No se guarda ni se envía nada: la respuesta se calcula en tu teléfono.",',
                  'noSave:"No se guarda ni se envía nada: la respuesta se calcula en tu teléfono.",optPick:"Elige tu pasaporte",', 1)

# ---------------------------------------------------- 2 · a passport is chosen
src = src.replace(
    '    <select id="nat">\n      <option value="exempt:JP" data-i18n="optJP">Japan</option>',
    '    <select id="nat">\n'
    '      <option value="" data-i18n="optPick">Choose your passport</option>\n'
    '      <option value="exempt:JP" data-i18n="optJP">Japan</option>', 1)

# ------------------------------------------------- 3 · lift the two link blocks
m3 = re.search(r'\n  <p class="ktb-3day">.*?</p>\n', src, re.S)
three_day = m3.group(0)
src = src.replace(three_day, "\n", 1)
mbr = re.search(r'\n  <section class="bridge".*?</section>\n', src, re.S)
bridge = mbr.group(0)
src = src.replace(bridge, "\n", 1)

# --------------------------------------------------------- 4 · the answer card
VERDICT = '''
  <section class="ds-verdict" id="verdictCard" aria-live="polite">
    <div class="ds-vd-top">
      <p class="ds-vd-k" data-i18n="vdK">Your answer</p>
      <span class="ds-vd-tag" id="vdTag">—</span>
    </div>
    <p class="ds-vd-h" id="vdH">K-ETA: exempt to 31 Dec 2027 · e-Arrival Card from D-3</p>
    <ul class="ds-vd-list">
      <li><b data-i18n="vdPassport">Passport</b><span id="vdPassport">—</span></li>
      <li><b data-i18n="vdArrive">You land</b><span id="vdArrive">—</span></li>
      <li><b data-i18n="vdEarr">e-Arrival</b><span id="vdEarr">—</span></li>
    </ul>
    <div class="ds-vd-btnrow">
      <button type="button" class="ds-vd-b ds-vd-b--solid" id="vdD3">
        <span aria-hidden="true">📅</span><span data-i18n="vdD3">D-3 reminder</span></button>
      <button type="button" class="ds-vd-b" id="vdD0">
        <span aria-hidden="true">📅</span><span data-i18n="vdD0">D-0 reminder</span></button>
      <button type="button" class="ds-vd-b" id="vdShare">
        <span aria-hidden="true">🔗</span><span data-i18n="vdShare">Send this answer</span></button>
    </div>
    <p class="ds-vd-note" id="vdMsg" role="status"></p>
    <a class="ds-vd-route" id="vdRoute" href="/tools/day-route/" hidden>
      <i aria-hidden="true">🧭</i>
      <span><b data-i18n="vdRouteT">Next: day 1's route</b><span data-i18n="vdRouteS">2–5 places in the right order, the ride between them and the last train home</span></span>
      <em aria-hidden="true">→</em>
    </a>
  </section>
'''
src = src.replace('<main class="wrap">\n', '<main class="wrap">\n' + VERDICT, 1)

# ------------------------------- 5 · the two link blocks go under the verdicts
out_anchor = '    <div id="out"></div>\n  </section>\n'
assert out_anchor in src
src = src.replace(out_anchor, out_anchor + three_day + bridge, 1)

# ------------------------------------------- 6 · the coral progress + route row
src = src.replace('    <div class="bar"><i id="barFill"></i></div>\n    <div id="checks"></div>',
                  '    <div class="ds-prog"><i id="barFill"></i></div>\n    <div id="checks"></div>', 1)

# ------------------------------------------------------------ 7 · the language
EXTRA = r'''
/* ---- stage 3 · the answer card, the saved state and the two reminders ---- */
var VD={
en:{vdK:"Your answer",
 optPick:"Choose your passport",
 vdNoPick:"not chosen yet",
 vdNoDate:"add your date",
 vdPassport:"Passport",vdArrive:"You land",vdEarr:"e-Arrival",
 tagPick:"Pick your passport",tagOk:"K-ETA not needed",tagCheck:"Check the date",tagNeed:"K-ETA needed",tagVisa:"Visa, not K-ETA",
 vdHgn:"K-ETA exempt to 31 Dec 2027 · e-Arrival Card from D-3",
 vdHok:"No K-ETA for this trip · the e-Arrival Card opens 3 days before",
 vdHage:"No K-ETA by age · the e-Arrival Card opens 3 days before",
 vdHneed:"A K-ETA before you board · the e-Arrival Card still opens 3 days before",
 vdHvisa:"A Korean visa, not a K-ETA · the e-Arrival Card still opens 3 days before",
 vdHafter:"Your date is past the exemption · the e-Arrival Card still opens at D-3",
 vdEarrD3:"from {d} (3 days before)",
 vdEarrRule:"from D-3 · free · valid 72 hours",
 vdD3:"D-3 reminder",vdD0:"D-0 reminder",vdShare:"Send this answer",
 vdMsgNeedDate:"Add your arrival date first — the reminders are built from it.",
 vdMsgIcs:"Saved. Open the file and the reminder goes into your calendar.",
 vdMsgIcsFail:"This browser blocked the download. Try Safari or Chrome.",
 vdMsgShare:"Link copied — it opens this page with your passport and date.",
 vdMsgShareFail:"Copy the address in the bar and send that.",
 vdRouteT:"Next: day 1's route",vdRouteS:"2–5 places in the right order, the ride between them and the last train home",
 vdRouteMsg:"All 12 ticked — day 1 is one tap away."},
es:{vdK:"Tu respuesta",
 optPick:"Elige tu pasaporte",
 vdNoPick:"sin elegir",
 vdNoDate:"añade tu fecha",
 vdPassport:"Pasaporte",vdArrive:"Llegas",vdEarr:"Tarjeta de llegada",
 tagPick:"Elige tu pasaporte",tagOk:"K-ETA innecesaria",tagCheck:"Revisa la fecha",tagNeed:"K-ETA obligatoria",tagVisa:"Visado, no K-ETA",
 vdHgn:"K-ETA exenta hasta el 31 dic 2027 · tarjeta de llegada desde D-3",
 vdHok:"Sin K-ETA para este viaje · la tarjeta de llegada se abre 3 días antes",
 vdHage:"Sin K-ETA por edad · la tarjeta de llegada se abre 3 días antes",
 vdHneed:"K-ETA antes de embarcar · la tarjeta de llegada se abre igualmente 3 días antes",
 vdHvisa:"Visado coreano, no K-ETA · la tarjeta de llegada se abre igualmente 3 días antes",
 vdHafter:"Tu fecha queda fuera de la exención · la tarjeta de llegada se abre igual en D-3",
 vdEarrD3:"desde el {d} (3 días antes)",
 vdEarrRule:"desde D-3 · gratis · vale 72 horas",
 vdD3:"Recordatorio D-3",vdD0:"Recordatorio D-0",vdShare:"Enviar esta respuesta",
 vdMsgNeedDate:"Añade primero la fecha de llegada: los recordatorios se construyen con ella.",
 vdMsgIcs:"Guardado. Abre el archivo y el recordatorio entra en tu calendario.",
 vdMsgIcsFail:"Este navegador bloqueó la descarga. Prueba con Safari o Chrome.",
 vdMsgShare:"Enlace copiado: abre esta página con tu pasaporte y tu fecha.",
 vdMsgShareFail:"Copia la dirección de la barra y envía esa.",
 vdRouteT:"Siguiente: la ruta del día 1",vdRouteS:"2–5 lugares en el orden correcto, el trayecto entre ellos y el último tren",
 vdRouteMsg:"Los 12 puntos están — el día 1 está a un toque."}
};
function vd(k){return (VD[lang]&&VD[lang][k]!=null)?VD[lang][k]:(VD.en[k]||"");}

var SAVEKEY="ktb.arrival.v1";
function savedState(){
  try{var o=JSON.parse(localStorage.getItem(SAVEKEY)||"{}");return (o&&typeof o==="object")?o:{};}catch(e){return {};}
}
function saveState(){
  var st={nat:natEl.value,date:dateEl.value,age:ageValue(),pick:chosen,checks:[]};
  var ins=document.querySelectorAll("#checks input");
  for(var i=0;i<ins.length;i++)st.checks.push(!!ins[i].checked);
  try{localStorage.setItem(SAVEKEY,JSON.stringify(st));}catch(e){}
}

function isoAdd(iso,days){
  var m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(iso||"");if(!m)return "";
  var d=new Date(Date.UTC(+m[1],+m[2]-1,+m[3]+days));
  return d.getUTCFullYear()+"-"+("0"+(d.getUTCMonth()+1)).slice(-2)+"-"+("0"+d.getUTCDate()).slice(-2);
}

function verdictState(){
  var c=classify();
  var s={tag:"tagOk",head:"vdHgn",tagCls:""};
  if(!natEl.value){s.tag="tagPick";s.tagCls="ds-vd-tag--none";return s;}                                   /* nothing chosen: the rule, not a verdict */
  if(c.age==="minor"||c.age==="senior"){s.head="vdHage";return s;}
  if(c.visa){s.tag="tagVisa";s.head="vdHvisa";s.tagCls="ds-vd-tag--need";return s;}
  if(!c.exempt){s.tag="tagNeed";s.head="vdHneed";s.tagCls="ds-vd-tag--need";return s;}
  if(c.date&&c.date>EXEMPT_END){s.tag="tagCheck";s.head="vdHafter";s.tagCls="ds-vd-tag--check";return s;}
  s.head="vdHok";return s;
}

function paintVerdict(){
  var c=classify(),st=verdictState();
  var tag=document.getElementById("vdTag");
  if(tag){tag.textContent=vd(st.tag);tag.className="ds-vd-tag "+(st.tagCls||"");}
  var h=document.getElementById("vdH");
  if(h)h.textContent=vd(st.head);
  var pass=document.getElementById("vdPassport");
  if(pass){
    var opt=natEl.options[natEl.selectedIndex];
    pass.textContent=(natEl.value&&opt)?opt.textContent:vd("vdNoPick");
  }
  var arr=document.getElementById("vdArrive");
  if(arr)arr.textContent=c.date?fmtDate(c.date):vd("vdNoDate");
  var ea=document.getElementById("vdEarr");
  if(ea)ea.textContent=c.date?vd("vdEarrD3").replace("{d}",fmtDate(isoAdd(c.date,-3))):vd("vdEarrRule");
  var route=document.getElementById("vdRoute"),language_path=true;
  if(route){
    var n=0,ins=document.querySelectorAll("#checks input");
    for(var i=0;i<ins.length;i++)if(ins[i].checked)n++;
    route.hidden=n<12;
    if(n>=12&&!route.__said){route.__said=true;}
  }
  var labels=document.querySelectorAll("#verdictCard [data-i18n]");
  for(var L=0;L<labels.length;L++){
    var k=labels[L].getAttribute("data-i18n");
    if(VD[lang]&&VD[lang][k]!=null)labels[L].textContent=vd(k);
  }
  if(route && language_path)route.setAttribute("href","/tools/day-route/"+(lang==="es"?"?lang=es":""));
}

/* ---------- the two reminders, built here (same rules as assets/ktb-ics.js) ---------- */
function pad2(n){return (n<10?"0":"")+n;}
function icsFold(line){return line;}
function icsEsc(s){return String(s).replace(/\\/g,"\\\\").replace(/;/g,"\\;").replace(/,/g,"\\,").replace(/\r?\n/g,"\\n");}
function icsStamp(y,mo,d,hour){
  var t=new Date(Date.UTC(y,mo-1,d,hour-9,0,0));
  return t.getUTCFullYear()+pad2(t.getUTCMonth()+1)+pad2(t.getUTCDate())+"T"+pad2(t.getUTCHours())+pad2(t.getUTCMinutes())+"00Z";
}
function makeIcs(dateStr,which){
  var m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(dateStr||"");if(!m)return null;
  var y=+m[1],mo=+m[2],d=+m[3];
  var start=(which==="d3")?icsStamp(y,mo,d-3,9):icsStamp(y,mo,d,7);
  var end=(which==="d3")?icsStamp(y,mo,d-3,10):icsStamp(y,mo,d,8);
  var url="https://koreatravelbible.com/tools/arrival-checklist/"+(lang==="es"?"?lang=es":"");
  var title=(which==="d3")?vd("icsD3T"):vd("icsD0T");
  var desc=(which==="d3")?vd("icsD3D"):vd("icsD0D");
  var lines=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//Korea Travel Bible//arrival reminders//EN",
    "CALSCALE:GREGORIAN","METHOD:PUBLISH","X-WR-CALNAME:"+icsEsc(vd("icsCal")),
    "BEGIN:VEVENT","UID:ktb-"+which+"-"+dateStr+"-"+pad2(new Date().getUTCHours())+pad2(new Date().getUTCMinutes())+"@koreatravelbible.com",
    "DTSTAMP:"+icsStamp(new Date().getUTCFullYear(),new Date().getUTCMonth()+1,new Date().getUTCDate(),12),
    "DTSTART:"+start,"DTEND:"+end,
    "SUMMARY:"+icsEsc(title),"DESCRIPTION:"+icsEsc(desc+"\n"+url),"URL:"+icsEsc(url),
    "TRANSP:TRANSPARENT","BEGIN:VALARM","TRIGGER:PT0M","ACTION:DISPLAY",
    "DESCRIPTION:"+icsEsc(title),"END:VALARM","END:VEVENT","END:VCALENDAR",""];
  return lines.map(icsFold).join("\r\n");
}
function saveIcs(which){
  var dateStr=dateEl.value;
  var msg=document.getElementById("vdMsg");
  if(!dateStr){
    if(msg)msg.textContent=vd("vdMsgNeedDate");
    dateEl.focus();dateEl.scrollIntoView({block:"center"});
    return;
  }
  var txt=makeIcs(dateStr,which);
  try{
    var blob=new Blob([txt],{type:"text/calendar;charset=utf-8"});
    var a=document.createElement("a");
    a.href=URL.createObjectURL(blob);
    a.download="ktb-korea-"+which+"-"+dateStr+".ics";
    a.rel="noopener";document.body.appendChild(a);a.click();
    setTimeout(function(){URL.revokeObjectURL(a.href);a.parentNode&&a.parentNode.removeChild(a);},4000);
    if(msg)msg.textContent=vd("vdMsgIcs");
  }catch(e){ if(msg)msg.textContent=vd("vdMsgIcsFail"); }
  if(window.gtag){try{gtag("event","ics_download",{lang:lang,page_path:location.pathname,which:which,events:1});}catch(e){}}
}

function shareAnswer(){
  var msg=document.getElementById("vdMsg");
  var u=location.origin+"/tools/arrival-checklist/?";
  var q=[];
  if(natEl.value)q.push("nat="+encodeURIComponent(natEl.value));
  if(dateEl.value)q.push("d="+encodeURIComponent(dateEl.value));
  q.push("age="+ageValue());
  if(lang==="es")q.push("lang=es");
  var link=u+q.join("&");
  if(navigator.share){
    navigator.share({title:document.title,url:link}).catch(function(){});
    return;
  }
  function done(){if(msg)msg.textContent=vd("vdMsgShare");}
  if(navigator.clipboard&&navigator.clipboard.writeText){
    navigator.clipboard.writeText(link).then(done,function(){if(msg)msg.textContent=link;});
  }else{
    if(msg){msg.textContent=link;}
  }
}
'''

ins = '''
/* the D-3 / D-0 copy the calendar file carries */
VD.en.icsD3T="e-Arrival Card window opens — 3 days to Korea";
VD.en.icsD3D="The free e-Arrival Card can be filed from today: e-arrivalcard.go.kr. It is valid 72 hours after you submit, so file it after this reminder. K-ETA holders and registered residents skip it.";
VD.en.icsD0T="Landing in Korea today — before you switch the phone on";
VD.en.icsD0D="Have ready: the accommodation address in Korean, your ride in (AREX or bus), the transit card you picked, and the order card if you eat out tonight.";
VD.en.icsCal="Korea trip — e-Arrival and landing";
VD.es.icsD3T="Se abre la tarjeta de llegada: faltan 3 días para Corea";
VD.es.icsD3D="La tarjeta de llegada gratuita ya se puede enviar hoy en e-arrivalcard.go.kr. Vale 72 horas desde que la envías, así que hazlo después de este aviso. Quienes tienen K-ETA o residencia no la necesitan.";
VD.es.icsD0T="Hoy aterrizas en Corea: antes de encender el teléfono";
VD.es.icsD0D="Ten a mano: la dirección del alojamiento en coreano, cómo vas al centro (AREX o bus), la tarjeta de transporte que elegiste y la tarjeta de pedido si cenas fuera.";
VD.es.icsCal="Viaje a Corea — tarjeta de llegada y aterrizaje";
'''

src = src.replace('var lang="en";\ntry{var q=', EXTRA + '\nvar lang="en";\ntry{var q=', 1)

# append the calendar copy after the two language dicts are closed
src = src.replace('    paintI18n();\nbuildChecks();\nevaluate();\nupdateCount();',
                  '    paintI18n();\nbuildChecks();\nevaluate();\nupdateCount();', 1)

# VD calendar strings must exist before paintVerdict runs; add them right after VD
src = src.replace("function vd(k){return (VD[lang]&&VD[lang][k]!=null)?VD[lang][k]:(VD.en[k]||\"\");}",
                  "function vd(k){return (VD[lang]&&VD[lang][k]!=null)?VD[lang][k]:(VD.en[k]||\"\");}\n" + ins.strip(), 1)

# -------------------------------------------- 8 · paint + wire + restore state
src = src.replace('''  if(!chosen){document.getElementById("verdict").textContent=t("pickEmpty");}
  else{document.getElementById("verdict").textContent=t("v"+chosen.charAt(0).toUpperCase()+chosen.slice(1));}
  updateCount();''','''  if(!chosen){document.getElementById("verdict").textContent=t("pickEmpty");}
  else{document.getElementById("verdict").textContent=t("v"+chosen.charAt(0).toUpperCase()+chosen.slice(1));}
  updateCount();
  paintVerdict();''', 1)

# an empty passport must not be read as "K-ETA needed"
src = src.replace('''function evaluate(){
  var c=classify(),html="";''','''function evaluate(){
  var c=classify(),html="";
  if(!natEl.value){
    /* nothing chosen yet: say the rule, not a verdict about a passport we do not know */
    outEl.innerHTML='<div class="res ok"><div class="ic" aria-hidden="true">✓</div><div><span class="tag">'+t("tagNow")+'</span><h3>'+t("kTitle")+'</h3><p>'+t("kNow")+'</p></div></div>'+
      '<div class="res warn"><div class="ic" aria-hidden="true">▲</div><div><span class="tag">'+t("tagCheck")+'</span><h3>'+t("eTitle")+'</h3><p>'+t("eAlways")+'</p></div></div>';
    paintVerdict();
    return;
  }''', 1)

# the verdict is repainted on every path of evaluate(), not only the empty one
src = src.replace('''  outEl.innerHTML=html;
}''','''  outEl.innerHTML=html;
  paintVerdict();
}''', 1)

# every input change now saves and repaints the card
src = src.replace('''natEl.addEventListener("change",evaluate);
dateEl.addEventListener("change",evaluate);
dateEl.addEventListener("input",evaluate);
ageBox.addEventListener("change",evaluate);''','''function changed(){evaluate();saveState();}
natEl.addEventListener("change",changed);
dateEl.addEventListener("change",changed);
dateEl.addEventListener("input",changed);
ageBox.addEventListener("change",changed);

(function(){
  var d3=document.getElementById("vdD3"),d0=document.getElementById("vdD0"),sh=document.getElementById("vdShare");
  if(d3)d3.addEventListener("click",function(){saveIcs("d3");});
  if(d0)d0.addEventListener("click",function(){saveIcs("d0");});
  if(sh)sh.addEventListener("click",shareAnswer);
})();

/* a link someone sent carries the passport and the date (?nat=&d=&age=) */
(function(){
  var q=location.search;
  var m;
  if((m=/(?:^|[?&])nat=([^&]+)/.exec(q))){var nv=decodeURIComponent(m[1]);
    for(var i=0;i<natEl.options.length;i++)if(natEl.options[i].value===nv){natEl.value=nv;break;}}
  if((m=/(?:^|&)d=(\\d{4}-\\d{2}-\\d{2})/.exec(q)))dateEl.value=m[1];
  if((m=/(?:^|[?&])age=(adult|minor|senior)/.exec(q))){
    var r=document.querySelector('input[name="age"][value="'+m[1]+'"]');if(r)r.checked=true;}
})();

/* the saved state of the last visit (ktb.arrival.v1) */
(function(){
  var st=savedState();
  if(!/nat=/.test(location.search)&&st.nat!==undefined){
    var ok=false;
    for(var i=0;i<natEl.options.length;i++)if(natEl.options[i].value===st.nat){ok=true;break;}
    if(ok)natEl.value=st.nat;
  }
  if(!/[?&]d=/.test(location.search)&&st.date)dateEl.value=st.date;
  if(st.age){var r=document.querySelector('input[name="age"][value="'+st.age+'"]');if(r)r.checked=true;}
  if(st.pick){
    var b=document.querySelector('#pick button[data-k="'+st.pick+'"]');
    if(b){b.setAttribute("aria-pressed","true");chosen=st.pick;
      document.getElementById("verdict").textContent=t("v"+chosen.charAt(0).toUpperCase()+chosen.slice(1));}
  }
  window.__checksWanted=st.checks||null;
})();''', 1)

# the picker and the checks save too
src = src.replace('''  b.setAttribute("aria-pressed","true");chosen=k;
  document.getElementById("verdict").textContent=t("v"+k.charAt(0).toUpperCase()+k.slice(1));''','''  b.setAttribute("aria-pressed","true");chosen=k;
  document.getElementById("verdict").textContent=t("v"+k.charAt(0).toUpperCase()+k.slice(1));
  saveState();''', 1)

src = src.replace('''    inp.addEventListener("change",function(e){
      this.parentNode.classList.toggle("done",this.checked);updateCount();
    });''','''    inp.addEventListener("change",function(e){
      this.parentNode.classList.toggle("done",this.checked);updateCount();saveState();paintVerdict();
    });''', 1)

# restore the ticks after the twelve are built
src = src.replace('''paintI18n();
buildChecks();
evaluate();
updateCount();''','''paintI18n();
buildChecks();
if(window.__checksWanted&&window.__checksWanted.length){
  var _ins=document.querySelectorAll("#checks input");
  for(var _i=0;_i<_ins.length;_i++){
    if(window.__checksWanted[_i]){_ins[_i].checked=true;_ins[_i].parentNode.classList.add("done");}
  }
}
evaluate();
updateCount();
paintVerdict();''', 1)

# the language switch repaints the twelve without losing the ticks (already there)
PAGE.write_text(src)
print("arrival-checklist", len(src.splitlines()), "lines")
