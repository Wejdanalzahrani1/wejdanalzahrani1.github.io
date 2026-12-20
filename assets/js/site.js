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

  // bridge: travelling dot
  var arc=d.getElementById('arcPath'), dot=d.getElementById('arcDot');
  if(arc&&dot&&!reduce){
    var L=arc.getTotalLength(), t0=null;
    (function loop(t){t0=t0||t;var p=((t-t0)/5200)%1, e=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;
      var pt=arc.getPointAtLength(e*L); dot.setAttribute('cx',pt.x); dot.setAttribute('cy',pt.y);
      requestAnimationFrame(loop)})(performance.now());
  }

  // floating social dock: only between hero and footer
  var dock=d.querySelector('.dock'),foot=d.querySelector('footer');
  if(dock){var dk=function(){var past=scrollY>innerHeight*.85,nearEnd=foot&&foot.getBoundingClientRect().top<innerHeight;dock.classList.toggle('show',past&&!nearEnd)};addEventListener('scroll',dk,{passive:true});dk();}

  var y=d.getElementById('yr'); if(y)y.textContent=new Date().getFullYear();
})();
