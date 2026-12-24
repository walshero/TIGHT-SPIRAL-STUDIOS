/* TSP web engine v0.2. One thing in the middle, its ties around it, drawn by wordweb.js as plain words on thin lines.
   Data comes in as window.WEB (see webs/README.md). Nothing here names a book. */
(function(){
'use strict';
var D=window.WEB,C=D.cfg,T=D.themes,I=D.items,F=D.families,N=I.length;
var $=function(q){return document.getElementById(q)},stage=$('stage'),SV='http://www.w3.org/2000/svg';
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
var cap=function(s){return s.charAt(0).toUpperCase()+s.slice(1)};
var by={},members=T.map(function(){return[]});
I.forEach(function(w,i){by[w.id]='i'+i;w.m={};w.l.forEach(function(l,p){w.m[l[0]]={why:l[1],loose:l[2],p:p};members[l[0]].push(i)})});
T.forEach(function(t,i){by['theme-'+t.e]='t'+i});
var idf=members.map(function(m){return Math.log(N/m.length)});
/* ---- how strongly two items are tied: rare shared themes count for more ---- */
function hash(a,b){var h=(Math.min(a,b)*7919+Math.max(a,b)*104729)%997;return h/997}
function score(a,b){var s=0,A=I[a].m,B=I[b].m;for(var t in A)if(B[t]){var x=idf[t]*idf[t]*(1.25-.1*A[t].p)*(1.25-.1*B[t].p);if(A[t].loose||B[t].loose)x*=.6;s+=x}
 if(I[a].by&&I[a].by===I[b].by)s*=.7;return s+hash(a,b)*.4}
function shared(a,b){return I[a].l.filter(function(l){return I[b].m[l[0]]}).map(function(l){return l[0]})}
function tied(a){var o=[];for(var b=0;b<N;b++)if(b!==a&&shared(a,b).length)o.push(b);return o}
var FIT=[1,.88,.7,.55,.45]; /* how central the theme is to the other item */
function ranked(a,t){return members[t].filter(function(b){return b!==a}).map(function(b){return[score(a,b)*FIT[I[b].m[t].p]*(I[b].m[t].loose?.6:1),b]}).sort(function(x,y){return y[0]-x[0]||x[1]-y[1]}).map(function(x){return x[1]})}
/* a page of neighbors: n items dealt out one theme at a time, never the same item twice */
function pageOf(a,page,n){
 var th=I[a].l.map(function(l){return l[0]}),used={},res=[],R=th.map(function(t){return ranked(a,t)});
 for(var p=0;p<=page;p++){res=[];var names={},more=true;
  while(res.length<n&&more){more=false;R.forEach(function(r,ix){if(res.length>=n)return;var c=r.filter(function(b){return!used[b]}),pick=c.filter(function(b){return!names[I[b].by]})[0];if(pick===undefined)pick=c[0];if(pick!==undefined){used[pick]=1;names[I[pick].by]=1;res.push([pick,th[ix]]);more=true}})}
 }return res}
function themeOrder(t,per){ /* strongest first, then spread across time so one page runs old to new */
 var m=members[t].slice(),strong=function(i){var x=I[i].m[t];return x.loose?9:x.p};
 m.sort(function(a,b){return strong(a)-strong(b)||I[a].y-I[b].y});
 var pages=Math.ceil(m.length/per),out=[],a=[],i;var first=m.filter(function(x){return strong(x)<2}),rest=m.filter(function(x){return strong(x)>=2});
 function deal(list){list.sort(function(x,y){return I[x].y-I[y].y});var P=Math.ceil(list.length/per);for(var p=0;p<P;p++)for(var j=p;j<list.length;j+=P)out.push(list[j])}
 deal(first);deal(rest);return out}
function kin(t){var o=T.map(function(_,u){if(u===t)return[-1,u];var c=members[t].filter(function(i){return I[i].m[u]}).length;return[c/Math.sqrt(members[u].length),u]});return o.sort(function(a,b){return b[0]-a[0]||a[1]-b[1]}).slice(0,4).map(function(x){return x[1]})}
/* ---- paper ---- */
var SH=(function(){function ring(n,f){var s='';for(var i=0;i<n;i++){s+=f(i)}return s+'Z'}
 function pt(a,r){return(50+Math.cos(a)*r).toFixed(1)+' '+(50+Math.sin(a)*r).toFixed(1)}
 return{round:'M50 2A48 48 0 1 1 49.9 2Z',
 petal:'M'+pt(0,42)+ring(10,function(i){return'Q'+pt((i+.5)*Math.PI/5,60)+' '+pt((i+1)*Math.PI/5,42)}),
 eight:'M30 2H70L98 30V70L70 98H30L2 70V30Z',
 star:'M'+ring(18,function(i){return(i?'L':'')+pt(i*2*Math.PI/18,49)+'L'+pt((i+.5)*2*Math.PI/18,41)}),
 six:'M50 0L94 25V75L50 100 6 75V25Z',
 ticket:'M14 3H86Q86 14 97 14V86Q86 86 86 97H14Q14 86 3 86V14Q14 14 14 3Z'}})();
function vars(f){return'--g:'+F[f].ground+';--c:'+F[f].accent}
function use(t,x,y,s){return'<use href="#e-'+T[t].e+'" x="'+x+'" y="'+y+'" width="'+s+'" height="'+s+'"/>'}
function tile(t,px){var f=T[t].f;return'<span class="tile" style="'+vars(f)+(px?';width:'+px+'px;height:'+px+'px':'')+'"><svg viewBox="0 0 100 100" class="cut" aria-hidden="true" focusable="false"><path class="a" d="'+SH[F[f].shape]+'"/><path class="g" transform="translate(6 6) scale(.88)" d="'+SH[F[f].shape]+'"/>'+use(t,22,22,56)+'</svg></span>'}
function jacket(i){var l=I[i].l,a=l[0][0],b=l[1][0],c=l[2][0],fa=T[a].f,fb=T[b].f,fc=T[c].f;
 var G=function(f){return F[f].ground};
 return'<svg viewBox="0 0 240 340" class="cut" aria-hidden="true" focusable="false" style="'+vars(fa)+'"><path class="g" d="M0 0H240V340H0Z"/><path d="M0 0H16V340H0Z" fill="#17131f" opacity=".35"/>'+
 '<path d="M36 250V116Q40 26 128 20 216 26 220 116V250Z" fill="'+(fb===fa?'#17324a':G(fb))+'"/><g style="'+vars(fa)+'">'+use(a,54,48,148)+'</g>'+
 '<path d="M16 226Q70 204 128 226 190 248 240 222V340H16Z" fill="#fbf3e2"/><path d="M16 236Q70 214 128 236 190 258 240 232V340H16Z" fill="'+(fc===fa?'#3a2a3f':G(fc))+'"/>'+
 '<g style="'+vars(fb)+'">'+use(b,34,250,78)+'</g><g style="'+vars(fc)+'">'+use(c,142,254,74)+'</g></svg>'}
/* ---- state ---- */
var cur=null,page=0,ww=window.WordWeb(stage,$('strings'));
function name(k){return k[0]==='i'?I[+k.slice(1)].t:T[+k.slice(1)].n}
function slug(k){return k[0]==='i'?I[+k.slice(1)].id:'theme-'+T[+k.slice(1)].e}
function el(html){var d=document.createElement('div');d.innerHTML=html;return d.firstChild}
function word(i,via){var w=I[i];return el('<button class="node word" data-k="i'+i+'" aria-label="'+esc(w.t+(w.by?', by '+w.by:'')+'. Linked by '+via.map(function(t){return T[t].n}).join(' and ')+'.')+'"><span class="nm">'+esc(w.t)+'</span></button>')}
function big(x){return x.length>22||x.split(/[\s-]/).some(function(p){return p.length>10})?'lng':''}
function hue(t){var f=F[T[t].f];return'--l:'+(f.text||f.ground)+';--d:'+f.string+';--g:'+f.ground}
function dot(t){return el('<button class="node knot" data-k="t'+t+'" style="'+hue(t)+'" aria-label="'+esc(T[t].n)+', links '+members[t].length+' '+esc(C.items)+'"><span class="dot"></span><span class="nm">'+esc(T[t].n)+'</span></button>')}
var trail='';
function show(k,opt){opt=opt||{};var was=cur;trail='';if(was&&was!==k&&was[0]==='i'&&k[0]==='i'){var sh=shared(+was.slice(1),+k.slice(1));if(sh.length)trail='Tied by '+T[sh[0]].n+': '+I[+k.slice(1)].m[sh[0]].why+'.'}else if(was&&was!==k&&was[0]==='t'&&k[0]==='i'&&I[+k.slice(1)].m[+was.slice(1)])trail='Tied by '+name(was)+': '+I[+k.slice(1)].m[+was.slice(1)].why+'.';
 cur=k;page=opt.page||0;
 var b=$('back'),s=history.state;if(s&&s.prev){b.hidden=false;b.textContent='Back to '+s.prev}else b.hidden=true;
 draw(opt.from);read();
 document.title=name(k)+' · '+C.title+' '+C.version;
 var h=stage.querySelector('.mid[data-k] h2');if(opt.focus!==false&&h)h.focus({preventScroll:true});
 if(opt.say!==false)$('live').textContent=name(k)+' is in the middle. Around it: '+[].map.call(stage.querySelectorAll('.word[data-k]'),function(b){return b.textContent}).join(', ')+'.'}
function go(k,opt){if(k===cur&&!(opt&&opt.page!=null))return;opt=opt||{};
 history.pushState({k:k,p:opt.page||0,prev:cur===k?(history.state||{}).prev:name(cur)},'','#'+slug(k));show(k,opt)}
/* ---- draw the web: how many words fit, then hand them to the word web ---- */
function room(){var W=stage.clientWidth,top=stage.offsetTop,dock=document.querySelector('.dock').offsetHeight,H=Math.round(Math.max(440,Math.min(940,window.innerHeight-top-dock-50))),A=W*H;
 stage.style.height=H+'px';return W<700?Math.max(5,Math.min(12,Math.round(A/31000))):Math.max(10,Math.min(18,Math.round(A/46000)))}
function draw(from){
 var n=room(),isI=cur[0]==='i',id=+cur.slice(1),list=[],more=[],total,shown,mid,narrow=stage.clientWidth<700;
 if(isI){var w=I[id],P=pageOf(id,page,n);if(!P.length){page=0;P=pageOf(id,0,n)}total=tied(id).length;shown=P.length;
  mid=el('<section class="node mid" data-k="'+cur+'" aria-label="In the middle"><h2 tabindex="-1" class="'+big(w.t)+'">'+esc(w.t)+'</h2>'+(w.by?'<p>'+esc(w.by)+'</p>':'')+'</section>');
  w.l.forEach(function(l){var t=l[0];list.push({key:'t'+t,node:dot(t),kind:'dot',to:cur,dash:!!l[2]});
   P.forEach(function(b,z){if(b[1]===t)list.push({last:z,key:'i'+b[0],node:word(b[0],shared(id,b[0])),kind:'word',to:'t'+t,dash:!!I[b[0]].m[t].loose})})});
  P.forEach(function(b){shared(id,b[0]).forEach(function(t){if(t!==b[1])more.push(['t'+t,'i'+b[0],!!I[b[0]].m[t].loose])})});
 }else{var t=T[id],ord=themeOrder(id,n),mx=Math.ceil(ord.length/n);page=page%mx;
  var bs=ord.slice(page*n,page*n+n),K=kin(id).slice(0,narrow?3:4),load={},under={};total=ord.length;shown=bs.length;K.forEach(function(u){load[u]=0});
  /* a book that also sits on a close theme hangs from that theme, so the web branches */
  bs.forEach(function(b){var c=K.filter(function(u){return I[b].m[u]&&load[u]<(narrow?2:3)}).sort(function(x,y){return load[x]-load[y]})[0];if(c!==undefined){load[c]++;under[b]=c}});
  mid=el('<section class="node mid th" data-k="'+cur+'" aria-label="In the middle" style="'+hue(id)+'"><h2 tabindex="-1" class="'+big(t.n)+'">'+esc(t.n)+'</h2><p>'+esc(cap(C.themeWord))+'</p></section>');
  K.forEach(function(u){list.push({key:'t'+u,node:dot(u),kind:'dot',to:cur,dash:true});bs.forEach(function(b,z){if(under[b]===u)list.push({last:z,key:'i'+b,node:word(b,[id,u]),kind:'word',to:'t'+u,dash:!!I[b].m[u].loose})})});
  bs.forEach(function(b,z){if(under[b]===undefined)list.push({last:z,key:'i'+b,node:word(b,[id]),kind:'word',to:cur,dash:!!I[b].m[id].loose})});
  bs.forEach(function(b){K.forEach(function(u){if(I[b].m[u]&&under[b]!==u)more.push(['t'+u,'i'+b,!!I[b].m[u].loose])})})}
 var got=ww.show({key:cur,node:mid},list,{from:from,more:more});
 shown=got.words;stage.dataset.faults=got.faults;
 $('count').textContent='Showing '+shown+' of '+total+' '+C.items+(isI?' tied to '+I[id].t:' on '+T[id].n)+'.';
 $('next').textContent='More '+C.items;$('next').hidden=total<=shown;$('tip').textContent=trail;
 var loose=isI&&ww.lines().some(function(l){return l.el.hasAttribute('stroke-dasharray')});
 $('looseNote').hidden=isI&&!loose;$('looseNote').textContent=isI?'A dashed line is a looser link.':'Dashed lines run to close themes. A '+C.item+' on that branch has both.'}
/* ---- the same web in words ---- */
function li(i,t,extra){var m=I[i].m[t];return'<li><button data-go="i'+i+'"><b>'+esc(I[i].t)+'</b><span>'+esc([I[i].by,I[i].when].filter(Boolean).join(', '))+'</span>'+(m?'<span>'+(m.loose?'<em class="loose">Looser link:</em> ':'')+esc(cap(m.why))+'.</span>':'')+'</button></li>'}
function read(){var h='',id=+cur.slice(1);
 $('plate').innerHTML=cur[0]==='i'?jacket(id):tile(id);$('plate').className='jk'+(cur[0]==='i'?'':' em');$('pt').textContent=name(cur);$('ps').textContent=cur[0]==='i'?[I[id].by,I[id].by?I[id].k.toLowerCase():I[id].k,I[id].when].filter(Boolean).join(', '):F[T[id].f].name+', '+members[id].length+' '+C.items;
 if(cur[0]==='i'){var w=I[id];
  h='<p class="lead">'+esc(w.about)+'</p><dl>'+w.facts.map(function(f){return'<div><dt>'+esc(f[0])+'</dt><dd>'+esc(f[1])+'</dd></div>'}).join('')+'</dl><h2>Why these '+esc(C.items)+' connect</h2>';
  w.l.forEach(function(l){var t=l[0],R=ranked(id,t);h+='<section class="thr"><h3>'+tile(t)+'<span>'+esc(T[t].n)+'</span></h3><p class="why">'+(l[2]?'<em class="loose">Looser link:</em> ':'')+'In '+esc(w.t)+': '+esc(l[1])+'.</p><ul class="lk">'+R.slice(0,4).map(function(b){return li(b,t)}).join('')+'</ul><button class="big more" data-go="t'+t+'">All '+members[t].length+' '+esc(C.items)+' on '+esc(T[t].n)+'</button></section>'});
 }else{var t=T[id];h='<p class="lead">'+esc(t.m)+'</p><h2>Close themes</h2><ul class="lk">'+kin(id).map(function(u){return'<li><button data-go="t'+u+'"><b>'+esc(T[u].n)+'</b><span>'+esc(T[u].m)+'</span></button></li>'}).join('')+'</ul><h2>All '+members[id].length+' '+esc(C.items)+', oldest first</h2><ul class="lk">'+members[id].slice().sort(function(a,b){return I[a].y-I[b].y}).map(function(b){return li(b,id)}).join('')+'</ul>'}
 $('words').innerHTML=h}
/* ---- find ---- */
var dlg=$('find'),mode='az';
var fold=function(s){return s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[’']/g,'').toLowerCase()};
var key=I.map(function(w){return fold(w.t+' '+w.by+' '+w.facts.map(function(f){return f[1]}).join(' '))});
var sortT=function(s){return fold(s).replace(/^["]?(the|a|an) /,'').replace(/^\W+/,'')};
function ent(i,x){return'<li><button data-go="i'+i+'"><b>'+esc(I[i].t)+'</b><span>'+esc(x||[I[i].by,I[i].when].filter(Boolean).join(', '))+'</span></button></li>'}
function list(){var q=fold($('q').value.trim()),h='',all=I.map(function(_,i){return i});
 document.querySelectorAll('.tabs button').forEach(function(b){b.setAttribute('aria-pressed',String(!q&&b.dataset.m===mode))});
 if(q){var tq=T.map(function(_,i){return i}).filter(function(i){return fold(T[i].n).indexOf(q)>=0}),bq=all.filter(function(i){return q.split(/\s+/).every(function(p){return key[i].indexOf(p)>=0})});
  bq.sort(function(a,b){return(fold(I[b].t).indexOf(q)===0)-(fold(I[a].t).indexOf(q)===0)||(fold(I[b].t).indexOf(q)>=0)-(fold(I[a].t).indexOf(q)>=0)||(sortT(I[a].t)<sortT(I[b].t)?-1:1)});
  h='<p class="n" role="status">'+(bq.length+tq.length?(bq.length||!tq.length?bq.length+' '+(bq.length===1?C.item:C.items):'')+(tq.length?(bq.length?' and ':'')+tq.length+' '+(tq.length===1?C.themeWord:C.themes):'')+' found.':'Nothing here by that name yet.')+'</p><ul class="lk">'+tq.map(function(t){return'<li><button data-go="t'+t+'"><b>'+esc(T[t].n)+'</b><span>'+esc(cap(C.themeWord))+', '+members[t].length+' '+C.items+'</span></button></li>'}).join('')+bq.map(function(i){return ent(i)}).join('')+'</ul>';
 }else if(mode==='th')h=F.map(function(f,fi){return'<h3>'+esc(f.name)+'</h3><ul class="lk">'+T.map(function(t,i){return t.f===fi?'<li><button data-go="t'+i+'"><b>'+esc(t.n)+'</b><span>'+esc(t.m)+' '+members[i].length+' '+C.items+'.</span></button></li>':''}).join('')+'</ul>'}).join('');
 else if(mode==='gr')h=D.groups.map(function(g){return'<h3>'+esc(g.name)+'</h3>'+(g.note?'<p class="n">'+esc(g.note)+'</p>':'')+'<ul class="lk">'+g.rows.map(function(r){return ent(r[1],r[0])}).join('')+'</ul>'}).join('');
 else{all.sort(mode==='yr'?function(a,b){return I[a].y-I[b].y}:function(a,b){return sortT(I[a].t)<sortT(I[b].t)?-1:1});h='<ul class="lk">'+all.map(function(i){return ent(i)}).join('')+'</ul>'}
 $('hits').innerHTML=h;$('hits').scrollTop=0}
function openFind(){list();dlg.showModal();$('q').focus()}
/* ---- wiring ---- */
stage.addEventListener('click',function(e){var b=e.target.closest('button.node');if(b)go(b.dataset.k,{from:b.dataset.k})});
$('words').addEventListener('click',function(e){var b=e.target.closest('[data-go]');if(b){window.scrollTo(0,0);go(b.dataset.go,{from:b.dataset.go})}});
$('hits').addEventListener('click',function(e){var b=e.target.closest('[data-go]');if(b){dlg.close();window.scrollTo(0,0);go(b.dataset.go)}});
$('openFind').onclick=openFind;$('closeFind').onclick=function(){dlg.close()};$('q').oninput=list;
document.querySelectorAll('.tabs button').forEach(function(b){b.onclick=function(){mode=b.dataset.m;$('q').value='';list()}});
$('next').onclick=function(){go(cur,{page:page+1,focus:false})};
$('luck').onclick=function(){var k;do{k='i'+Math.floor(Math.random()*N)}while(k===cur);window.scrollTo(0,0);go(k)};
$('back').onclick=function(){window.scrollTo(0,0);history.back()};
window.addEventListener('popstate',function(e){var k=e.state&&e.state.k||by[decodeURIComponent(location.hash.slice(1))]||by[C.start];show(k,{page:e.state&&e.state.p||0})});
document.addEventListener('keydown',function(e){if(e.key==='/'&&!dlg.open&&!/INPUT/.test(e.target.tagName)){e.preventDefault();openFind()}});
function hint(k){var on=k&&k!==cur?k:null,x=null;stage.classList.toggle('pick',!!on);
 ww.lines().forEach(function(l){var hit=on&&(l.a===on||l.b===on);if(hit&&on[0]==='i'&&l.a[0]==='t')x=l.a;l.el.classList.toggle('on',!!hit)});
 if(x)ww.lines().forEach(function(l){if(l.b===x&&l.a===cur)l.el.classList.add('on')});
 var s='';if(on&&on[0]==='i'){var i=+on.slice(1),w=I[i],V=(cur[0]==='i'?shared(+cur.slice(1),i):[+cur.slice(1)]);s=[w.t,w.by,w.when].filter(Boolean).join(', ')+'. '+V.slice(0,1).map(function(t){return T[t].n+': '+w.m[t].why}).join('. ')+'.'}else if(on)s=T[+on.slice(1)].n+': '+T[+on.slice(1)].m;
 $('tip').textContent=s||trail;$('count').parentNode.classList.toggle('tipping',!!s)}
stage.addEventListener('mouseover',function(e){if(matchMedia('(hover:hover)').matches){var b=e.target.closest('button.node');hint(b&&b.dataset.k)}});stage.addEventListener('mouseleave',function(){hint()});
stage.addEventListener('focusin',function(e){var b=e.target.closest('button.node');hint(b&&b.dataset.k)});stage.addEventListener('focusout',function(){hint()});
var M=[['day','Light'],['night','Dark'],['sharp','Sharp']],mi=0;try{mi=Math.max(0,M.map(function(m){return m[0]}).indexOf(localStorage.getItem('tsp-web-light')))}catch(e){}
function setMode(){document.documentElement.setAttribute('data-light',M[mi][0]);$('mode').setAttribute('aria-label','Mode: '+M[mi][1]+'. Next: '+M[(mi+1)%3][1]+'.')}
$('mode').onclick=function(){mi=(mi+1)%3;setMode();try{localStorage.setItem('tsp-web-light',M[mi][0])}catch(e){}};setMode();
var rw=0,rt;window.addEventListener('resize',function(){if(window.innerWidth===rw)return;rw=window.innerWidth;clearTimeout(rt);rt=setTimeout(function(){ww.reset();draw();},120)});rw=window.innerWidth;
var k0=by[decodeURIComponent(location.hash.slice(1))]||by[C.start];history.replaceState({k:k0,p:0},'','#'+slug(k0));show(k0,{focus:false,say:false});
window.__web={score:score,shared:shared,pageOf:pageOf,themeOrder:themeOrder,members:members,ranked:ranked,go:go,by:by};
})();
