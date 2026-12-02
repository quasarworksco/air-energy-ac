/*!
 * Air Energy A/C & Heating · medición (Google Analytics 4 y Google Ads).
 * Para activarla, escribe los IDs abajo y publica. Si están vacíos no se carga nada de Google.
 *  ga4        ID de Google Analytics 4, ej. 'G-XXXXXXXXXX'
 *  ads        ID de la cuenta de Google Ads, ej. 'AW-123456789'
 *  adsLead    Etiqueta de la conversión "Formulario enviado" (se registra en /thank-you/)
 *  adsCall    Etiqueta de la conversión "Clic para llamar" (clic en cualquier teléfono del sitio)
 *  adsCallSwap Etiqueta de la conversión "Llamadas desde el sitio web" (Google cambia el número por uno de reenvío)
 * Eventos que se envían siempre a dataLayer (para GTM o GA4): phone_call_click, whatsapp_click, generate_lead.
 */
(function(){
  var C={ ga4:'', ads:'', adsLead:'', adsCall:'', adsCallSwap:'' };
  var PHONE='(713) 777-9000';
  window.dataLayer=window.dataLayer||[];
  function gtag(){window.dataLayer.push(arguments);}
  var on=!!(C.ga4||C.ads);
  if(on){
    window.gtag=gtag;
    var s=document.createElement('script'); s.async=true; s.src='https://www.googletagmanager.com/gtag/js?id='+(C.ga4||C.ads);
    document.head.appendChild(s);
    gtag('js',new Date());
    if(C.ga4) gtag('config',C.ga4);
    if(C.ads) gtag('config',C.ads);
    if(C.ads&&C.adsCallSwap) gtag('config',C.ads+'/'+C.adsCallSwap,{phone_conversion_number:PHONE});
  }
  window.aeTrack=function(name,params){
    params=params||{};
    var e={event:name}; for(var k in params) e[k]=params[k];
    window.dataLayer.push(e);
    if(!on) return;
    gtag('event',name,params);
    if(name==='phone_call_click'&&C.ads&&C.adsCall) gtag('event','conversion',{send_to:C.ads+'/'+C.adsCall});
    if(name==='generate_lead'&&C.ads&&C.adsLead) gtag('event','conversion',{send_to:C.ads+'/'+C.adsLead});
  };
})();
