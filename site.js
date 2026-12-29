(function(){
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s){return [].slice.call(document.querySelectorAll(s))};
// Games drop-down and phone menu
var gb=$('.gbtn'),drop=$('#games-menu'),burger=$('.burger'),menu=$('.menu'),nav=$('.nav'),timer,wide=matchMedia('(min-width:1001px)'),hoverOK=matchMedia('(hover:hover) and (pointer:fine)');
function games(o){gb.setAttribute('aria-expanded',o);drop.hidden=!o;if(!o)openedByHover=0}
function phone(o){menu.classList.toggle('open',o);burger.setAttribute('aria-expanded',o);burger.textContent=o?'Close':'Menu';if(!o)games(false)}
var openedByHover=0; // the first click after hovering keeps it open
gb.addEventListener('click',function(){if(drop.hidden)games(true);else if(openedByHover)openedByHover=0;else games(false)});
[gb,drop].forEach(function(el){
  el.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse'&&wide.matches&&hoverOK.matches){clearTimeout(timer);if(drop.hidden){games(true);openedByHover=1}}});
  el.addEventListener('pointerleave',function(e){if(e.pointerType==='mouse'&&wide.matches)timer=setTimeout(function(){games(false)},220)});
});
burger.addEventListener('click',function(){phone(!menu.classList.contains('open'))});
document.addEventListener('keydown',function(e){if(e.key!=='Escape')return;if(!drop.hidden){games(false);gb.focus()}else if(menu.classList.contains('open')){phone(false);burger.focus()}});
document.addEventListener('click',function(e){if(!nav.contains(e.target)){games(false);phone(false)}});
nav.addEventListener('focusout',function(e){if(wide.matches&&e.relatedTarget&&!nav.contains(e.relatedTarget))games(false)});
$$('.nav a').forEach(function(a){a.addEventListener('click',function(){phone(false)})});
// Moving pictures: only while on screen, and never if the visitor has asked for less motion
var calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
if(!calm&&'IntersectionObserver'in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){if(!v.src)v.src=v.dataset.src;var p=v.play();if(p)p.catch(function(){})}else if(v.src)v.pause()})},{rootMargin:'150px'});$$('video[data-src]').forEach(function(v){io.observe(v)})}
// Films on the home page move while the mouse or keyboard is on them. Phones and reduced motion keep the still
if(!calm&&matchMedia('(hover:hover)').matches)$$('video[data-hover]').forEach(function(v){var b=v.closest('button'),on=false;
function go(){on=true;if(!v.src)v.src=v.dataset.hover;var p=v.play();if(p)p.then(function(){if(on)v.classList.add('on');else v.pause()}).catch(function(){})}
function stop(){on=false;v.classList.remove('on');setTimeout(function(){if(!on){v.pause();if(v.src)v.currentTime=0}},260)}
b.addEventListener('mouseenter',go);b.addEventListener('mouseleave',stop);b.addEventListener('focus',function(){if(b.matches(':focus-visible'))go()});b.addEventListener('blur',stop);b.addEventListener('click',stop)});
// Videos play in a pop-up
var dlg=$('#player');
if(dlg){$$('[data-yt]').forEach(function(b){b.addEventListener('click',function(){dlg.className=b.classList.contains('w')?'w':'';var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+b.dataset.yt+'?autoplay=1&rel=0&playsinline=1';f.title=b.dataset.title;f.allow='autoplay; encrypted-media; fullscreen; picture-in-picture';f.referrerPolicy='strict-origin-when-cross-origin';dlg.appendChild(f);dlg.showModal()})});
dlg.addEventListener('close',function(){var f=$('iframe',dlg);if(f)f.remove()});$('button',dlg).addEventListener('click',function(){dlg.close()});dlg.addEventListener('click',function(e){if(e.target===dlg)dlg.close()})}
// True or False
var box=$('#q');
if(box){var Q=JSON.parse($('#qdata').textContent),i=0,score=0;
function el(t,c,x){var n=document.createElement(t);n.className=c;n.textContent=x;return n}
function btn(x,fn){var b=el('button','btn',x);b.type='button';b.onclick=fn;return b}
function show(kids,focus){box.replaceChildren.apply(box,kids);if(focus){focus.tabIndex=-1;focus.focus({preventScroll:true})}}
function ask(f){var q=Q[i],s=el('p','s',q[0]),r=el('div','btns','');r.append(btn('True',function(){ans(true)}),btn('False',function(){ans(false)}));show([el('p','n',(i+1)+' of '+Q.length),s,r],f&&s)}
function ans(v){var q=Q[i],ok=v===q[1];if(ok)score++;var s=el('p','s',(ok?'Right. ':'Wrong. ')+'It\u2019s '+(q[1]?'true.':'false.'));var last=i===Q.length-1;show([el('p','n',(i+1)+' of '+Q.length+' \u00b7 score '+score),s,el('p','a',q[2]),btn(last?'See your score':'Next one',function(){if(last)done();else{i++;ask(true)}})],s)}
function done(){var s=el('p','s','You got '+score+' out of '+Q.length+'.');show([s,btn('Play again',function(){i=score=0;ask(true)})],s)}
ask(false)}
// Play pages
// Screenshots open large, with next and previous
var sd=$('#shot'),all=$$('[data-shot]');
if(sd&&all.length){var at=0,group=[],im=$('img',sd);function put(n){at=(n+group.length)%group.length;var b=group[at],g=$('img',b);im.src=g.srcset.split(', ').pop().split(' ')[0];im.alt=b.dataset.shot;$('p',sd).textContent=b.dataset.shot}
all.forEach(function(b){b.addEventListener('click',function(){group=[].slice.call(b.parentNode.children);put(group.indexOf(b));sd.showModal()})});
$('.x',sd).onclick=function(){sd.close()};$('.pv',sd).onclick=function(){put(at-1)};$('.nx',sd).onclick=function(){put(at+1)};
sd.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')put(at-1);if(e.key==='ArrowRight')put(at+1)});sd.addEventListener('click',function(e){if(e.target===sd)sd.close()})}
var st=$('.stage');
if(st){var cover=$('.cover',st),fs=$('#full'),exit=$('.exit',st);
function start(){if($('iframe',st))return;var f=document.createElement('iframe');f.src=st.dataset.game;f.title=st.dataset.title;f.allow='autoplay; fullscreen; gamepad';f.onload=function(){f.focus();try{f.contentWindow.focus()}catch(e){}};st.appendChild(f);cover.remove();if(!small.matches){snap();addEventListener('resize',snap)}}
function fill(o){st.classList.toggle('full',o);document.documentElement.style.overflow=o?'hidden':''}
var small=matchMedia('(pointer:coarse) and (max-width:950px)');
// Dusk Forager only grows in whole steps of 320 pixels, so fit the frame to it and avoid black edges
function snap(){var k=+st.dataset.step;if(!k)return;st.style.width='';var d=devicePixelRatio||1,w=Math.floor(st.offsetWidth*d/k)*k/d;if(w>=300)st.style.width=w+'px'}
cover.addEventListener('click',function(){if(small.matches)fs.click();else start()});
fs.addEventListener('click',function(){start();if(st.requestFullscreen)st.requestFullscreen().catch(function(){fill(true)});else fill(true);var f=$('iframe',st);f.focus()});
exit.addEventListener('click',function(){fill(false)})}
})();
