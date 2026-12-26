/* 2098 lead magnet: checklist_view + lead_submit (qa=1 never fires)
   2026-12-12: the inline form now hands the email to the Google Form, so the reader
   does not type it twice. entry.1741963952 is the "Email address" question of the
   checklist form (form id 1uWJrdwRnhZyD7knGj8_Jp99zsl-PYU41ZZQOFlEw_bk); verified by
   loading the published form with ?entry.1741963952= and reading data-is-prepopulated.
   2026-12-13 (jije audit B): this form sends only the checklist — the 24-hour trial
   is the native button in the pass panel (ktb-pass-ui.js), so has_trial is now false
   and the label no longer promises a trial. */
(function(){
  var qa=/[?&]qa=1(?:&|$)/.test(location.search);
  var ENTRY_EMAIL="1741963952";
  function fire(name,params){ if(qa||typeof gtag!=="function")return; gtag("event",name,params||{}); }
  /* 836 google-zero: CN never opens Google Forms. */
  if(location.hostname.indexOf("cn.")===0||location.pathname.indexOf("/cn/")===0)return;
  document.querySelectorAll("form[data-ktb-lead]").forEach(function(f){
    if(f.dataset.source==="checklist_page") fire("checklist_view",{lang:f.dataset.lang,source_page:location.pathname});
    f.addEventListener("submit",function(e){
      e.preventDefault();
      if(!f.checkValidity()){ f.reportValidity(); return; }
      var lang=f.dataset.lang||"en";
      fire("lead_submit",{lang:lang,source_page:f.dataset.source||location.pathname,has_trial:false});
      var field=f.querySelector('input[type="email"]');
      var email=field&&field.value?field.value.trim():"";
      var q="usp=pp_url";
      if(email) q+="&entry."+ENTRY_EMAIL+"="+encodeURIComponent(email);
      q+="&utm_source=email&utm_medium=leadmagnet&utm_campaign=checklist_"+lang;
      var base=f.dataset.formUrl||"";
      var u=base+(base.indexOf("?")>-1?"&":"?")+q;
      window.open(u,"_blank","noopener");
    });
  });
})();
