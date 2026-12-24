/* Click counter: no cookies, no personal data. Sends only the button name and the page. */
(function(){
  var END='https://api.drwejdanalzahrani.com/e';
  function send(e){
    var body=JSON.stringify({e:e,p:location.pathname});
    try{ if(navigator.sendBeacon&&navigator.sendBeacon(END,new Blob([body],{type:'text/plain'})))return; }catch(x){}
    try{ fetch(END,{method:'POST',body:body,keepalive:true,mode:'cors',headers:{'Content-Type':'text/plain'}}); }catch(x){}
  }
  function name(a){
    var h=a.getAttribute('href')||'';
    if(/^mailto:/i.test(h)) return 'contact_email';
    if(/wa\.me|whatsapp/i.test(h)) return 'contact_whatsapp';
    if(/\.pdf(\?|#|$)/i.test(h)){ var f=h.split('/').pop().split(/[?#]/)[0].replace(/\.pdf$/i,''); return (/media-kit/i.test(f)?'mediakit_':'download_')+f; }
    if(/^https?:\/\/(www\.)?(x|twitter)\.com\/drwejdanh\/?$/i.test(h)) return 'social_x';
    if(/linkedin\.com\/in\/drwejdanh\/?$/i.test(h)) return 'social_linkedin';
    if(/credly|verify|certificates?\./i.test(h)) return 'badge_verify';
    if(/^https?:\/\//i.test(h) && h.indexOf(location.host)<0) return 'out_'+(h.split('/')[2]||'').replace(/^www\./,'');
    return '';
  }
  document.addEventListener('click',function(ev){
    var t=ev.target; if(!t||!t.closest) return;
    var y=t.closest('.yt button'); if(y){ var b=y.closest('.yt'); send('video_'+((b&&b.dataset.id)||'play')); return; }
    var a=t.closest('a[href]'); if(!a) return;
    var n=name(a); if(n) send(n);
  },true);
})();
