/* wasla.dk forside */
(function(){
var d=document,w=window;
/* Rail: knapper + træk med musen */
var rail=d.querySelector('.rail');
if(rail){
  d.querySelectorAll('.rb').forEach(function(b){b.addEventListener('click',function(){rail.scrollBy({left:(+b.dataset.d)*Math.min(rail.clientWidth*.8,640),behavior:'smooth'})})});
  var down=false,sx=0,sl=0,moved=false;
  rail.addEventListener('mousedown',function(e){down=true;moved=false;sx=e.pageX;sl=rail.scrollLeft;rail.classList.add('drag')});
  w.addEventListener('mouseup',function(){down=false;rail.classList.remove('drag')});
  rail.addEventListener('mousemove',function(e){if(!down)return;var dx=e.pageX-sx;if(Math.abs(dx)>5)moved=true;rail.scrollLeft=sl-dx});
  rail.addEventListener('click',function(e){if(moved){e.preventDefault();moved=false}},true);
}
/* Tråden i "Sådan foregår det" tegnes, når man scroller */
var wire=d.querySelector('.wire path'),steps=d.querySelector('.steps');
function draw(){if(!wire)return;var r=steps.getBoundingClientRect(),vh=w.innerHeight;var p=Math.min(1,Math.max(0,(vh-r.top)/(vh*.8)));wire.style.setProperty('--draw',1-p)}
w.addEventListener('scroll',draw,{passive:true});draw();
/* Tal tæller op */
var nums=d.querySelectorAll('.nums .cnt');
if('IntersectionObserver' in w&&nums.length){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;io.unobserve(e.target);var el=e.target,n=+el.textContent,t0=null;
  function st(t){if(!t0)t0=t;var p=Math.min(1,(t-t0)/1300);el.textContent=Math.round(n*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(st)}requestAnimationFrame(st)})},{threshold:.4});nums.forEach(function(n){io.observe(n)})}
})();
