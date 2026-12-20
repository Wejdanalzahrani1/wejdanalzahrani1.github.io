(function(){
  var d=document, root=d.documentElement;
  root.classList.remove('no-js');
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // header
  var top=d.querySelector('.top');
  function onScroll(){top.classList.toggle('solid',window.scrollY>30)}
  onScroll(); window.addEventListener('scroll',onScroll,{passive:true});

  // mobile menu
  var btn=d.querySelector('.menu-btn'), nav=d.getElementById('nav');
  if(btn){
    btn.addEventListener('click',function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
    nav.addEventListener('click',function(e){if(e.target.tagName==='A'){nav.classList.remove('open');btn.setAttribute('aria-expanded','false')}});
  }

  // reveal + counters
  var fmt=new Intl.NumberFormat('en-US');
  function count(el){
    var to=+el.dataset.to, pre=el.dataset.pre||'', suf=el.dataset.suf||'';
    if(reduce){el.innerHTML=pre+fmt.format(to)+'<span>'+suf+'</span>';return}
    var t0=null, dur=1600;
    function step(t){t0=t0||t;var p=Math.min((t-t0)/dur,1),e=1-Math.pow(1-p,3);
      el.innerHTML=pre+fmt.format(Math.round(to*e))+'<span>'+suf+'</span>'; if(p<1)requestAnimationFrame(step)}
    requestAnimationFrame(step);
  }
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){
      if(!e.isIntersecting)return; e.target.classList.add('in');
      e.target.querySelectorAll('[data-to]').forEach(count); io.unobserve(e.target);
    })},{rootMargin:'0px 0px -8% 0px',threshold:.08});
    d.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
  } else {
    d.querySelectorAll('.rv').forEach(function(el){el.classList.add('in')});
    d.querySelectorAll('[data-to]').forEach(count);
  }

  // YouTube: load player only when asked (fast page, no tracking until click)
  d.querySelectorAll('.yt').forEach(function(box){
    var id=box.dataset.id;
    box.querySelector('button').addEventListener('click',function(){
      var f=d.createElement('iframe');
      f.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0';
      f.title=box.dataset.title||'YouTube';
      f.allow='accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture';
      f.allowFullscreen=true; box.innerHTML=''; box.appendChild(f);
    });
  });

  // lightbox
  var items=[].slice.call(d.querySelectorAll('.gallery button'));
  var lb=d.querySelector('.lb');
  if(lb&&items.length){
    var img=lb.querySelector('img'), cap=lb.querySelector('p'), i=0, last=null;
    function show(n){i=(n+items.length)%items.length;var b=items[i];img.src=b.dataset.full;img.alt=b.querySelector('img').alt;cap.textContent=b.querySelector('figcaption').textContent}
    function open(n){last=d.activeElement;show(n);lb.classList.add('open');d.body.style.overflow='hidden';lb.querySelector('.x').focus()}
    function close(){lb.classList.remove('open');d.body.style.overflow='';if(last)last.focus()}
    items.forEach(function(b,n){b.addEventListener('click',function(){open(n)})});
    lb.querySelector('.x').addEventListener('click',close);
    lb.querySelector('.prev').addEventListener('click',function(){show(i-1)});
    lb.querySelector('.next').addEventListener('click',function(){show(i+1)});
    lb.addEventListener('click',function(e){if(e.target===lb)close()});
    d.addEventListener('keydown',function(e){if(!lb.classList.contains('open'))return;
      var rtl=root.dir==='rtl';
      if(e.key==='Escape')close();
      if(e.key==='ArrowRight')show(rtl?i-1:i+1);
      if(e.key==='ArrowLeft')show(rtl?i+1:i-1);
    });
  }

  // journey: step-by-step timeline
  var tl=d.getElementById('tl');
  if(tl&&!reduce){
    var items=[].slice.call(tl.querySelectorAll('.tl-item')), shown=1, act=0, tdot=tl.querySelector('.tl-dot'), fill=tl.querySelector('.tl-fill'), allBtn=d.getElementById('tlAll'), ctrl=allBtn.parentNode;
    tl.classList.add('tl-js');
    var mob=matchMedia('(max-width:760px)');
    var nodeY=function(it){return it.offsetTop+(mob.matches?4:24)+9};
    var paint=function(){items.forEach(function(it,i){it.classList.toggle('tl-hide',i>=shown);it.classList.toggle('tl-on',i===act);it.classList.toggle('tl-more',i===act&&shown<items.length&&i===shown-1)});
      var y=nodeY(items[act]); tdot.style.top=(y-9)+'px'; fill.style.height=Math.max(0,y-8)+'px'; ctrl.classList.toggle('done',shown>=items.length)};
    items.forEach(function(it,i){it.classList.add('in');var c=it.querySelector('.tl-card');c.setAttribute('data-next',tl.dataset.next);c.setAttribute('tabindex','0');
      var go=function(){ if(i===shown-1&&shown<items.length){var nx=items[shown];nx.classList.add('tl-new');shown++;act=i+1;paint();
          setTimeout(function(){nx.classList.remove('tl-new')},1100);
          setTimeout(function(){var r=nx.getBoundingClientRect();if(r.bottom>innerHeight-40)scrollBy({top:r.bottom-innerHeight+80,behavior:'smooth'})},350);}
        else {act=i;paint()} };
      c.addEventListener('click',go); c.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}});});
    allBtn.addEventListener('click',function(){items.forEach(function(it,i){if(i>=shown){it.classList.add('tl-new');it.style.animationDelay=(.08*(i-shown)+.1)+'s'}});shown=items.length;act=items.length-1;paint();
      setTimeout(function(){items.forEach(function(it){it.classList.remove('tl-new');it.style.animationDelay=''})},2000)});
    paint(); addEventListener('resize',paint);
  }

  // bridge: plane flying Jeddah -> Gothenburg
  var trail=d.getElementById('flyTrail'), plane=d.getElementById('plane'), bmap=d.getElementById('brMap');
  if(trail&&plane){
    var TL=trail.getTotalLength(), raf=0, card=bmap.closest('.bridge-card');
    trail.style.strokeDasharray=TL; trail.style.strokeDashoffset=TL;
    var place=function(e){var a=trail.getPointAtLength(e*TL), b=trail.getPointAtLength(Math.min(TL,e*TL+1)), c=e*TL>=TL-1?trail.getPointAtLength(TL-1):a;
      var ang=Math.atan2(b.y-c.y,b.x-c.x)*180/Math.PI; plane.setAttribute('transform','translate('+a.x+' '+a.y+') rotate('+ang+')');
      trail.style.strokeDashoffset=TL*(1-e)};
    var fly=function(){cancelAnimationFrame(raf); card.classList.remove('landed'); var t0=null;
      (function step(t){t0=t0||t; var p=Math.min(1,(t-t0)/4600), e=p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2; place(e);
        if(p<1) raf=requestAnimationFrame(step); else {card.classList.add('landed'); raf=setTimeout(function(){raf=requestAnimationFrame(function(){fly()})},5200)}})(performance.now())};
    if(reduce){place(1);card.classList.add('landed')}
    else{place(0);
      var io=new IntersectionObserver(function(en){if(en[0].isIntersecting){fly();io.disconnect()}},{threshold:.35}); io.observe(bmap);
      d.getElementById('brReplay').addEventListener('click',function(){clearTimeout(raf);fly()});
      bmap.addEventListener('click',function(){clearTimeout(raf);fly()});}
    [].forEach.call(card.querySelectorAll('.br-row'),function(r){
      var on=function(){bmap.classList.add('hl-'+r.dataset.hl)}, off=function(){bmap.classList.remove('hl-'+r.dataset.hl)};
      r.addEventListener('mouseenter',on); r.addEventListener('mouseleave',off);});
  }


  var y=d.getElementById('yr'); if(y)y.textContent=new Date().getFullYear();
})();
