var fs=19,current='inicio',lang='es',curSec='';
var BOOKS=/*BOOKS*/;
var ORDER=/*ORDER*/;
var UI=/*UI*/;
function $(id){return document.getElementById(id);}
function letra(d){fs=Math.min(26,Math.max(15,fs+d));document.documentElement.style.setProperty('--fs',fs+'px');}
function headerH(){return document.querySelector('header.bar').offsetHeight;}
function setHdr(){document.documentElement.style.setProperty('--hdr',(headerH()+14)+'px');}
function bookName(b){return BOOKS[b][lang];}
function secTitle(sec){return lang==='en'?(sec.getAttribute('data-title-en')||sec.getAttribute('data-title')):sec.getAttribute('data-title');}
function jumpTo(el){
  var de=document.documentElement,prev=de.style.scrollBehavior;
  de.style.scrollBehavior='auto';
  var y=el.getBoundingClientRect().top+window.scrollY-headerH()-12;
  window.scrollTo(0,Math.max(0,y));
  de.style.scrollBehavior=prev;
  el.classList.remove('flash');void el.offsetWidth;el.classList.add('flash');
}
function show(book,target){
  current=book;curSec=target||'';
  ORDER.concat(['inicio']).forEach(function(b){$('view-'+b).hidden=b!==book;});
  closeDrawer();
  var sw=$('searchwrap');if(!sw.hidden){sw.hidden=true;$('btn-search').setAttribute('aria-expanded','false');}
  setHdr();
  $('tab-inicio').classList.toggle('activo',book==='inicio');
  $('where').textContent=book==='inicio'?UI[lang].home:bookName(book);
  if(target){
    var el=$(target);
    if(el){jumpTo(el);var t=secTitle(el);if(t)$('where').textContent=bookName(book)+' · '+t;return;}
  }
  window.scrollTo(0,0);
}
function parseHash(h){
  h=(h||'').replace(/^#/,'');
  if(!h||h==='inicio')return['inicio',null];
  var sorted=ORDER.slice().sort(function(a,b){return b.length-a.length;});
  for(var i=0;i<sorted.length;i++){
    if(h===sorted[i])return[sorted[i],null];
    if(h.indexOf(sorted[i]+'-')===0)return[sorted[i],h];
  }
  return['inicio',null];
}
function route(){var r=parseHash(location.hash);show(r[0],r[1]);}
addEventListener('hashchange',route);
/* Todos los enlaces internos se manejan aquí: funcionan aunque el hash ya sea el mismo */
document.addEventListener('click',function(e){
  var a=e.target.closest?e.target.closest('a[href^="#"]'):null;
  if(!a)return;
  var href=a.getAttribute('href');
  if(href.length<2)return;
  e.preventDefault();
  var r=parseHash(href);
  try{history.pushState(null,'',href);}catch(err){}
  show(r[0],r[1]);
});
/* Cajón: Libros e Índice */
var drawer=$('drawer');
function closeDrawer(){drawer.hidden=true;}
$('btn-close').onclick=closeDrawer;
drawer.addEventListener('click',function(e){if(e.target===drawer)closeDrawer();});
function booksHTML(){
  var groups={},out='';
  ORDER.forEach(function(b){var g=BOOKS[b]['g_'+lang];(groups[g]=groups[g]||[]).push(b);});
  Object.keys(groups).forEach(function(g){
    out+='<h3>'+g+'</h3>';
    groups[g].forEach(function(b){out+='<a href="#'+b+'">'+bookName(b)+'<small>'+BOOKS[b]['m_'+lang]+'</small></a>';});
  });
  return out;
}
$('btn-books').onclick=function(){
  $('drawer-title').textContent=UI[lang].books;
  $('drawer-body').innerHTML=booksHTML();
  drawer.hidden=false;
};
$('btn-index').onclick=function(){
  var body=$('drawer-body');
  if(current==='inicio'){
    $('drawer-title').textContent=UI[lang].books;
    body.innerHTML=booksHTML();
  }else{
    $('drawer-title').textContent=UI[lang].index+' · '+bookName(current);
    var s='';
    document.querySelectorAll('#view-'+current+' .sec').forEach(function(sec){
      s+='<a href="#'+sec.id+'">'+secTitle(sec)+'</a>';
    });
    body.innerHTML=s;
  }
  drawer.hidden=false;
};
/* Idioma */
function setLang(l){
  lang=l;
  document.documentElement.lang=l;
  document.title=UI[l].title;
  document.querySelectorAll('.lx-es').forEach(function(el){el.hidden=l!=='es';});
  document.querySelectorAll('.lx-en').forEach(function(el){el.hidden=l!=='en';});
  document.querySelectorAll('[data-en]').forEach(function(el){
    if(!el.getAttribute('data-es'))el.setAttribute('data-es',el.textContent);
    el.textContent=l==='en'?el.getAttribute('data-en'):el.getAttribute('data-es');
  });
  $('q').placeholder=UI[l].ph;
  $('btn-close').textContent=UI[l].close;
  $('lang-es').classList.toggle('activo',l==='es');
  $('lang-en').classList.toggle('activo',l==='en');
  $('results').hidden=true;
  closeDrawer();setHdr();
  $('where').textContent=current==='inicio'?UI[l].home:bookName(current);
  if(curSec&&$(curSec))jumpTo($(curSec));
}
$('lang-es').onclick=function(){setLang('es');};
$('lang-en').onclick=function(){setLang('en');};
/* Buscador en el idioma actual: por título/referencia («yasna 30») y por texto */
function norm(s){return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');}
var index=[];
document.querySelectorAll('.view .sec').forEach(function(sec){
  var view=sec.closest('.view').id.replace('view-','');
  function txt(cls){var d=sec.querySelector('.'+cls),t='';if(d)d.querySelectorAll('p,li').forEach(function(p){t+=p.textContent+' ';});return t.replace(/\s+/g,' ');}
  function pgs(cls){var d=sec.querySelector('.'+cls+' .pages');return d?d.textContent:'';}
  var es=txt('lx-es'),en=txt('lx-en');
  var tes=sec.getAttribute('data-title')||'',ten=sec.getAttribute('data-title-en')||tes;
  index.push({id:sec.id,book:view,tes:tes,ten:ten,es:es,en:en,nes:norm(es),nen:norm(en),hes:norm(tes+' '+pgs('lx-es')),hen:norm(ten+' '+pgs('lx-en'))});
});
var q=$('q'),res=$('results');
$('btn-search').onclick=function(){
  var w=$('searchwrap');
  w.hidden=!w.hidden;
  this.setAttribute('aria-expanded',String(!w.hidden));
  setHdr();
  if(!w.hidden)q.focus();
};
q.addEventListener('input',function(){
  var term=norm(q.value.trim());
  if(term.length<3){res.hidden=true;res.innerHTML='';return;}
  var out='',n=0,seen={};
  function add(it,snip){
    if(seen[it.id]||n>=30)return;seen[it.id]=1;
    out+='<a href="#'+it.id+'"><b>'+bookName(it.book)+'</b> · '+(lang==='en'?it.ten:it.tes)+'<span class="snip">'+snip+'</span></a>';n++;
  }
  var i,it;
  for(i=0;i<index.length&&n<30;i++){
    it=index[i];
    if((lang==='en'?it.hen:it.hes).indexOf(term)>=0)add(it,(lang==='en'?it.en:it.es).slice(0,140)+'…');
  }
  for(i=0;i<index.length&&n<30;i++){
    it=index[i];
    var hay=lang==='en'?it.nen:it.nes,src=lang==='en'?it.en:it.es;
    var pos=hay.indexOf(term);
    if(pos<0)continue;
    var s=Math.max(0,pos-55);
    add(it,'…'+src.slice(s,pos+term.length+75)+'…');
  }
  res.innerHTML=out||'<div class="none">'+UI[lang].none(q.value.trim())+'</div>';
  res.hidden=false;
});
/* Progreso, botón arriba y sección actual */
var topbtn=$('topbtn'),ticking=false;
topbtn.onclick=function(){window.scrollTo({top:0,behavior:'smooth'});};
addEventListener('scroll',function(){
  if(ticking)return;ticking=true;
  requestAnimationFrame(function(){
    ticking=false;
    var h=document.documentElement,max=h.scrollHeight-h.clientHeight;
    $('progress').style.width=(max>0?(h.scrollTop/max*100):0)+'%';
    topbtn.hidden=h.scrollTop<700;
    if(current!=='inicio'){
      var secs=document.querySelectorAll('#view-'+current+' .sec'),cur='',cid='';
      for(var i=0;i<secs.length;i++){
        if(secs[i].getBoundingClientRect().top<headerH()+30){cur=secTitle(secs[i]);cid=secs[i].id;}
        else break;
      }
      curSec=cid;
      $('where').textContent=bookName(current)+(cur?' · '+cur:'');
    }
  });
},{passive:true});
addEventListener('resize',setHdr);
setHdr();

/* ===== Kit de lectura: adaptador de Textos zoroástricos ===== */
(function(){
 var f0=KIT.pref("fs",null);
 if(f0>=15&&f0<=26){fs=f0;document.documentElement.style.setProperty("--fs",fs+"px")}
 var _letra=letra;letra=function(d){_letra(d);KIT.setPref("fs",fs)};
 function slot(){
  var home=$("view-inicio");if(!home)return;
  var s=document.getElementById("kit-resume-slot");
  if(!s){s=document.createElement("div");s.id="kit-resume-slot";var hero=home.querySelector(".hero");
   if(hero)hero.insertAdjacentElement("afterend",s);else home.insertBefore(s,home.firstChild)}
  s.innerHTML=KIT.resumeHTML();
 }
 var _show=show;show=function(){_show.apply(this,arguments);slot();KIT.refresh();KIT.track()};
 var _setLang=setLang;setLang=function(l){_setLang(l);KIT.setPref("lang",l);slot();KIT.relabel();KIT.refresh()};
 if(KIT.pref("lang","es")==="en")_setLang("en");
 function here(){
  if(current==="inicio")return null;
  return {href:"#"+(curSec||current),label:$("where").textContent};
 }
 function unit(el){
  var lx=el.closest(".lx"),sec=el.closest(".sec");
  if(!lx||!sec||lx.hidden)return null;
  var ps=lx.querySelectorAll("p"),i=[].indexOf.call(ps,el);
  var view=sec.closest(".view"),book=view?view.id.replace("view-",""):current;
  return {key:sec.id+":"+lang+":"+i,ref:bookName(book)+" · "+secTitle(sec),text:el.textContent,href:"#"+sec.id};
 }
 KIT.init({units:".sec .lx p",unit:unit,here:here,lang:function(){return lang},
   scope:function(){return $("view-"+current)},observe:"main",mount:".bar-in",
   search:function(){var w=$("searchwrap");if(w.hidden)$("btn-search").click();else $("q").focus()}});
})();
route();
