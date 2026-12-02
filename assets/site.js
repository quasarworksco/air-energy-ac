/* Air Energy A/C & Heating · shared behavior. Texts per page come from window.T (written by _src/build.py) */
(function(){
  var d=document, root=d.documentElement, T=window.T||{en:{},es:{}};
  var calm=window.matchMedia('(prefers-reduced-motion:reduce)').matches;
  function track(n,p){ if(window.aeTrack) window.aeTrack(n,p); }

  /* Language: English by default, the visitor's choice is remembered */
  var lang='en';
  function setLang(l,save){
    lang=T[l]?l:'en'; var t=T[lang];
    root.lang=lang; if(t.title) d.title=t.title;
    var m=d.querySelector('meta[name=description]'); if(m&&t.desc) m.content=t.desc;
    d.querySelectorAll('[data-t]').forEach(function(e){var v=t[e.dataset.t]; if(v!=null) e.innerHTML=v;});
    d.querySelectorAll('[data-t-aria]').forEach(function(e){var v=t[e.dataset.tAria]; if(v!=null) e.setAttribute('aria-label',v);});
    d.querySelectorAll('[data-t-alt]').forEach(function(e){var v=t[e.dataset.tAlt]; if(v!=null) e.alt=v;});
    d.querySelectorAll('[data-t-ph]').forEach(function(e){var v=t[e.dataset.tPh]; if(v!=null) e.placeholder=v;});
    d.querySelectorAll('[data-wa]').forEach(function(e){e.href='https://wa.me/12813029085?text='+encodeURIComponent(t.waMsg||'');});
    d.querySelectorAll('[data-lang]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.lang===lang));});
    if(save){try{localStorage.setItem('lang',lang);}catch(e){}}
  }
  var saved=null; try{saved=localStorage.getItem('lang');}catch(e){}
  var q=new URLSearchParams(location.search);
  setLang(q.get('lang')||saved||'en',false);
  d.querySelectorAll('[data-lang]').forEach(function(b){b.addEventListener('click',function(){
    if(b.dataset.lang===lang) return;
    if(d.startViewTransition&&!calm) d.startViewTransition(function(){setLang(b.dataset.lang,true);}); else setLang(b.dataset.lang,true);
  });});

  /* Where the visitor came from (Google Ads, Yelp, Google, etc.), sent with the form */
  try{
    var keys=['utm_source','utm_medium','utm_campaign','utm_term','gclid','gbraid','wbraid','msclkid'], got={};
    keys.forEach(function(k){var v=q.get(k); if(v) got[k]=v;});
    if(Object.keys(got).length){ got.landing=location.pathname; got.when=new Date().toISOString().slice(0,10); localStorage.setItem('ae_src',JSON.stringify(got)); }
    else if(!localStorage.getItem('ae_src')&&d.referrer&&d.referrer.indexOf(location.host)<0){
      localStorage.setItem('ae_src',JSON.stringify({referrer:new URL(d.referrer).hostname,landing:location.pathname,when:new Date().toISOString().slice(0,10)}));
    }
  }catch(e){}
  function source(){try{var s=JSON.parse(localStorage.getItem('ae_src')||'null'); if(!s) return 'Direct';
    return Object.keys(s).map(function(k){return k+': '+s[k];}).join(' · ');}catch(e){return '';}}

  /* Header */
  var hdr=d.getElementById('hdr'), raf=0;
  function frame(){raf=0; if(hdr) hdr.classList.toggle('stuck',window.scrollY>24);}
  frame(); window.addEventListener('scroll',function(){if(!raf) raf=requestAnimationFrame(frame);},{passive:true});

  /* Mobile menu */
  var mnav=d.getElementById('mnav'), burger=d.getElementById('burger');
  if(mnav&&burger){
    var close=d.getElementById('mclose');
    function openMenu(o){
      mnav.classList.toggle('open',o); root.classList.toggle('menu-open',o);
      burger.setAttribute('aria-expanded',String(o)); mnav.setAttribute('aria-hidden',String(!o));
      if(o){mnav.removeAttribute('inert'); setTimeout(function(){close.focus();},50);} else {mnav.setAttribute('inert',''); burger.focus();}
    }
    burger.addEventListener('click',function(){openMenu(true);});
    close.addEventListener('click',function(){openMenu(false);});
    d.addEventListener('keydown',function(e){if(e.key==='Escape'&&mnav.classList.contains('open')) openMenu(false);});
    mnav.querySelectorAll('.tog').forEach(function(b){b.addEventListener('click',function(){
      var s=d.getElementById(b.getAttribute('aria-controls')), o=b.getAttribute('aria-expanded')!=='true';
      b.setAttribute('aria-expanded',String(o)); s.classList.toggle('open',o);
    });});
    mnav.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){ if(mnav.classList.contains('open')){mnav.classList.remove('open');root.classList.remove('menu-open');mnav.setAttribute('inert','');burger.setAttribute('aria-expanded','false');} });});
  }

  /* Scroll reveals */
  var els=d.querySelectorAll('[data-r]');
  if('IntersectionObserver' in window&&!calm){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px',threshold:.1});
    els.forEach(function(e){io.observe(e);});
  } else els.forEach(function(e){e.classList.add('in');});

  var yr=d.getElementById('yr'); if(yr) yr.textContent=new Date().getFullYear();

  /* Click tracking */
  d.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a'); if(!a) return;
    var h=a.getAttribute('href')||'';
    if(h.indexOf('tel:')===0) track('phone_call_click',{link_url:h,page_path:location.pathname});
    else if(a.hasAttribute('data-wa')) track('whatsapp_click',{page_path:location.pathname});
    var pre=a.getAttribute('data-pre');
    if(pre){var f=d.getElementById('form'); if(f){var p=pre.split('|'); if(p[0]) {var r=f.querySelector('input[name=Request][value="'+p[0]+'"]'); if(r) r.checked=true;} if(p[1]) f.Service.value=p[1];}}
  });

  /* Schedule / estimate form */
  var form=d.getElementById('form');
  if(form){
    var status=d.getElementById('status'), send=d.getElementById('send'), date=d.getElementById('f-date');
    if(date){var n=new Date(); date.min=n.getFullYear()+'-'+('0'+(n.getMonth()+1)).slice(-2)+'-'+('0'+n.getDate()).slice(-2);}
    var check=function(id,ok){var f=d.getElementById(id); f.parentNode.classList.toggle('bad',!ok); f.setAttribute('aria-invalid',String(!ok)); return ok;};
    form.addEventListener('submit',function(ev){
      ev.preventDefault();
      var t=T[lang], nm=form.Name.value.trim(), p=form.Phone.value.replace(/\D/g,''), m=form.email.value.trim();
      var a=check('f-name',nm.length>1), b=check('f-tel',p.length>=10), c=check('f-mail',!m||/^\S+@\S+\.\S+$/.test(m));
      if(!(a&&b&&c)){d.querySelector('.field.bad input').focus(); return;}
      if(form._honey.value) return;
      var data={}; new FormData(form).forEach(function(v,k){ if(k!=='_honey'&&String(v).trim()) data[k]=v; });
      data.Page=location.pathname; data.Source=source(); data.Language=lang==='es'?'Español':'English';
      send.disabled=true; var lbl=send.querySelector('[data-t]'); lbl.textContent=t.sending; status.className='status';
      fetch('https://formsubmit.co/ajax/airenergyac@gmail.com',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(data)})
        .then(function(r){return r.json().then(function(j){if(!r.ok||String(j.success)==='false') throw 0;});})
        .then(function(){ try{sessionStorage.setItem('ae_lead',data.Request||'lead');}catch(e){} location.href='/thank-you/'; })
        .catch(function(){status.textContent=t.fail; status.className='status fail'; send.disabled=false; lbl.textContent=t.send;});
    });
    form.querySelectorAll('input').forEach(function(i){i.addEventListener('input',function(){i.parentNode.classList.remove('bad'); i.removeAttribute('aria-invalid');});});
  }

  /* Thank-you page: count the lead once */
  if(d.body.hasAttribute('data-thanks')){ try{var l=sessionStorage.getItem('ae_lead'); if(l){track('generate_lead',{request_type:l}); sessionStorage.removeItem('ae_lead');}}catch(e){} }
})();
