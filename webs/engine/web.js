/* TSP web engine v0.1. One thing in the middle, its ties around it.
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
/* a page of neighbors: k items past each theme, never the same item twice */
function pageOf(a,page,perView,k){
 var th=I[a].l.map(function(l){return l[0]}),used={},res=null,R=th.map(function(t){return ranked(a,t)});
 for(var p=0;p<=page;p++){
  var idx=th.map(function(_,i){return i});if(th.length>perView){var r=(p*perView)%th.length;idx=idx.slice(r).concat(idx.slice(0,r)).slice(0,perView)}
  res=[];var names={};
  for(var j=0;j<k;j++)idx.forEach(function(ix){var c=R[ix].filter(function(b){return!used[b]}),pick=c.filter(function(b){return!names[I[b].by]})[0];if(pick===undefined)pick=c[0];if(pick!==undefined){used[pick]=1;names[I[pick].by]=1;res.push([pick,th[ix]])}});
  res.th=idx.map(function(ix){return th[ix]});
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
function spine(i){var t=I[i].l[0][0];return'<span class="sp" style="'+vars(T[t].f)+'"><svg viewBox="0 0 100 100" class="cut" aria-hidden="true" focusable="false">'+use(t,0,0,100)+'</svg></span>'}
/* ---- state ---- */
var cur=null,page=0,where={},wide=false,busy=0;
function name(k){return k[0]==='i'?I[+k.slice(1)].t:T[+k.slice(1)].n}
function slug(k){return k[0]==='i'?I[+k.slice(1)].id:'theme-'+T[+k.slice(1)].e}
function bookBtn(i,via){var w=I[i];return'<button class="node book" data-k="i'+i+'" aria-label="'+esc(w.t+(w.by?', by '+w.by:'')+'. Linked by '+via.map(function(t){return T[t].n}).join(' and ')+'.')+'">'+spine(i)+'<span class="tx"><b>'+esc(w.t)+'</b>'+(w.by?'<i>'+esc(w.by)+'</i>':'')+'</span></button>'}
function themeBtn(t,px){return'<button class="node motif" data-k="t'+t+'" aria-label="'+esc(T[t].n)+', links '+members[t].length+' '+esc(C.items)+'">'+tile(t,px)+'<span class="nm">'+esc(T[t].n)+'</span></button>'}
function show(k,opt){opt=opt||{};cur=k;page=opt.page||0;draw(opt.from);read();
 document.title=name(k)+' · '+C.title+' '+C.version;
 var b=$('back'),s=history.state;if(s&&s.prev){b.hidden=false;b.textContent='Back to '+s.prev}else b.hidden=true;
 var h=stage.querySelector('.mid h2');if(opt.focus!==false&&h)h.focus({preventScroll:true});
 if(opt.say!==false)$('live').textContent=name(k)+' is in the middle. Around it: '+[].map.call(stage.querySelectorAll('.node.book b'),function(b){return b.textContent}).join(', ')+'.'}
function go(k,opt){if(k===cur&&!(opt&&opt.page!=null))return;opt=opt||{};
 history.pushState({k:k,p:opt.page||0,prev:cur===k?(history.state||{}).prev:name(cur)},'','#'+slug(k));show(k,opt)}
/* ---- draw the web ---- */
function draw(from){
 var W=stage.clientWidth,old=where,o=from&&old[from]||null;wide=W>=1240;where={};
 stage.querySelectorAll('.node').forEach(function(n){n.remove()});
 var html='',themes=[],books=[],strands=[],midH,total,shownN,nextLabel,isI=cur[0]==='i',id=+cur.slice(1);
 if(isI){var w=I[id],P=pageOf(id,page,wide?5:4,wide?2:1);if(!P.length){page=0;P=pageOf(id,0,wide?5:4,wide?2:1)}themes=P.th;books=P;total=tied(id).length;shownN=books.length;
  midH='<section class="node mid" data-k="'+cur+'" aria-label="In the middle"><span class="jk">'+jacket(id)+'</span><div><p class="kick">'+esc([w.k,w.when].filter(Boolean).join(', '))+'</p><h2 tabindex="-1" class="'+(w.t.length>30?'lng':'')+'">'+esc(w.t)+'</h2>'+(w.by?'<p>'+esc(w.by)+'</p>':'')+'</div></section>';
 }else{var t=T[id],per=wide?10:8,ord=themeOrder(id,per),mx=Math.ceil(ord.length/per);page=page%mx;
  books=ord.slice(page*per,page*per+per).map(function(b){return[b,id]});themes=wide?kin(id):[];total=ord.length;shownN=books.length;
  midH='<section class="node mid" data-k="'+cur+'" aria-label="In the middle"><span class="jk">'+tile(id)+'</span><div><p class="kick">'+esc(cap(C.themeWord))+'</p><h2 tabindex="-1">'+esc(t.n)+'</h2><p>'+esc(t.m)+'</p></div></section>'}
 html=midH;
 var tp=wide?92:58;
 if(isI)themes.forEach(function(t){html+=themeBtn(t,tp);books.forEach(function(b){if(b[1]===t)html+=bookBtn(b[0],shared(id,b[0]))})});
 else{books.forEach(function(b){html+=bookBtn(b[0],[id])});themes.forEach(function(t){html+=themeBtn(t,72)})}
 stage.insertAdjacentHTML('beforeend',html);
 var el={};stage.querySelectorAll('.node').forEach(function(n){el[n.dataset.k]=n});
 var mid=el[cur],H=0;
 function put(k,cx,cy){var n=el[k];where[k]={x:cx,y:cy,w:n.offsetWidth,h:n.offsetHeight}}
 if(!wide){
  var full=Math.min(W,620),L=(W-full)/2,g=8,cw=(full-3*g)/2,X=[L+g+cw/2,L+2*g+cw*1.5];
  mid.style.width=(full-2*g)+'px';
  var y=10,rows;
  function rowAt(keys,wd){var h=0;keys.forEach(function(k){el[k].style.width=wd?wd+'px':'';if(!wd)el[k].style.maxWidth=cw+'px'});keys.forEach(function(k){h=Math.max(h,el[k].offsetHeight)});
   keys.forEach(function(k,j){put(k,keys.length===1?W/2:X[j],y+h/2)});y+=h+g}
  if(isI){var tk=themes.map(function(t){return't'+t}),bk=themes.map(function(t){var b=books.filter(function(b){return b[1]===t})[0];return b?'i'+b[0]:null});
   var up=[0,1].filter(function(j){return tk[j]}),dn=[2,3].filter(function(j){return tk[j]});
   rowAt(up.map(function(j){return bk[j]}).filter(Boolean),cw);rowAt(up.map(function(j){return tk[j]}));rowAt([cur],full-2*g);
   rowAt(dn.map(function(j){return tk[j]}));rowAt(dn.map(function(j){return bk[j]}).filter(Boolean),cw);
  }else{var ks=books.map(function(b){return'i'+b[0]}),half=Math.ceil(ks.length/4)*2,r;
   for(r=0;r<half;r+=2)rowAt(ks.slice(r,r+2).filter(Boolean),cw);rowAt([cur],full-2*g);for(r=half;r<ks.length;r+=2)rowAt(ks.slice(r,r+2),cw)}
  H=y+4;
 }else{
  H=Math.max(610,Math.min(900,window.innerHeight-56-84));var mw=isI?Math.min(330,W*.27):Math.min(360,W*.3),gap=0;
  mid.style.width=mw+'px';
  var bw=Math.min(300,isI?(W-mw)/2-222:(W-mw)/2-80);gap=mw/2+((W-mw)/2-bw-14)/2;
  if(isI){var nL=Math.ceil(themes.length/2);
   books.forEach(function(b){el['i'+b[0]].style.width=bw+'px'});var slot=[],need=[0,0];themes.forEach(function(t,j){var h=2;books.forEach(function(b){if(b[1]===t)h+=el['i'+b[0]].offsetHeight+12});slot[j]=Math.max(h,150);need[j<nL?0:1]+=slot[j]});H=Math.max(H,need[0]+4,need[1]+4);var used=[0,0];
   themes.forEach(function(t,j){var left=j<nL,c=left?nL:themes.length-nL,r=left?j:j-nL,s=left?-1:1,d=left?0:1,g=(H-need[d])/c,cy=used[d]+(slot[j]+g)/2,u=c<3?.5:Math.abs(r-(c-1)/2)/((c-1)/2);
    var bs=books.filter(function(b){return b[1]===t});bs.forEach(function(b){el['i'+b[0]].style.width=bw+'px'});
    el['t'+t].style.maxWidth='176px';put('t'+t,W/2+s*(gap-u*12),cy);used[d]+=slot[j]+g;
    var hs=bs.map(function(b){return el['i'+b[0]].offsetHeight}),sum=hs.reduce(function(a,b){return a+b},0)+12*(bs.length-1),yy=cy-sum/2;
    bs.forEach(function(b,q){put('i'+b[0],W/2+s*(W/2-bw/2-14-u*Math.max(0,Math.min(26,W/2-gap-bw-84))),yy+hs[q]/2);yy+=hs[q]+12})});
  }else{H=Math.max(H,mid.offsetHeight+272);books.forEach(function(b,j){var k='i'+b[0],left=j%2===0,r=j>>1,c=left?Math.ceil(books.length/2):books.length>>1,s=left?-1:1;el[k].style.width=bw+'px';var u=c>1?Math.abs(r-(c-1)/2)/((c-1)/2):0;
     put(k,W/2+s*(mw/2+bw/2+14+(1-u)*Math.max(0,Math.min(110,(W-mw)/2-bw-28))),H*(r+.5)/c)});
   var XX=[-1,1,-1,1];themes.forEach(function(t,j){el['t'+t].style.maxWidth='170px';put('t'+t,W/2+XX[j]*mw*.27,j<2?66:H-66)})}
  mid.style.width=mw+'px';put(cur,W/2,H/2);
 }
 stage.style.height=H+'px';
 if(!wide&&!where[cur])put(cur,W/2,H/2);
 /* strings */
 function sw(t){return F[T[t].f].string}
 if(isI){themes.forEach(function(t){strands.push([cur,'t'+t,t,wide?9:7,I[id].m[t].loose])});
  books.forEach(function(b){strands.push(['t'+b[1],'i'+b[0],b[1],wide?7:6,I[b[0]].m[b[1]].loose]);
   if(wide)themes.forEach(function(t){if(t!==b[1]&&I[b[0]].m[t]&&where['t'+t])strands.unshift(['t'+t,'i'+b[0],t,3,I[b[0]].m[t].loose])})})
 }else{books.forEach(function(b){strands.push([cur,'i'+b[0],id,wide?7:6,I[b[0]].m[id].loose])});themes.forEach(function(t){strands.push([cur,'t'+t,t,5,false])})}
 var sv=$('strings');sv.setAttribute('viewBox','0 0 '+W+' '+H);
 sv.innerHTML=strands.map(function(s){var a=where[s[0]],b=where[s[1]];if(!a||!b)return'';var dx=b.x-a.x,dy=b.y-a.y,d;
  if(wide)d='M'+a.x+' '+a.y+'C'+(a.x+dx*.55)+' '+a.y+' '+(a.x+dx*.5)+' '+b.y+' '+b.x+' '+b.y;
  else d='M'+a.x+' '+a.y+'C'+(a.x+dx*.9)+' '+(a.y+dy*.35)+' '+b.x+' '+(a.y+dy*.6)+' '+b.x+' '+b.y;
  var dash=s[4]?' stroke-dasharray="'+(s[3]*1.2)+' '+(s[3]*2.2)+'"':'';
  return(s[3]>3?'<path class="sh" d="'+d+'" stroke-width="'+s[3]+'" transform="translate(1.5 3)"'+dash+'/>':'')+'<path'+(s[3]===3?' class="xs"':'')+' d="'+d+'" style="--d:'+sw(s[2])+';--l:'+F[T[s[2]].f].ground+'" stroke-width="'+s[3]+'"'+dash+' data-a="'+s[0]+'" data-b="'+s[1]+'"/>'}).join('');
 /* move the pieces */
 var tr=function(p,sc){return'translate('+(p.x-p.w/2)+'px,'+(p.y-p.h/2)+'px)'+(sc?' scale('+sc+')':'')};
 var keys=Object.keys(where);sv.style.transition='none';sv.style.opacity=0;
 keys.forEach(function(k){var n=el[k],p=where[k],q=old[k]||o;n.style.transition='none';if(q)n.style.transform=tr({x:q.x,y:q.y,w:p.w,h:p.h},old[k]?1:.3);else n.style.transform=tr(p);n.style.opacity=old[k]||!q?1:0});
 stage.offsetWidth;keys.forEach(function(k){var n=el[k];n.style.transition='';n.style.transform=tr(where[k]);n.style.opacity=1});
 sv.style.transition='opacity .3s '+(q0(old)?'.32s':'0s');sv.style.opacity=1;
 function q0(x){return Object.keys(x).length}
 var left=isI?total:total;
 $('count').textContent='Showing '+shownN+' of '+total+' '+C.items+(isI?' tied to '+I[id].t:' on '+T[id].n)+(isI&&themes.length<I[id].l.length?', by '+themes.length+' of its '+I[id].l.length+' '+C.themes:'')+'.';
 $('next').textContent=isI?'Show others':'Show more';$('next').hidden=total<=shownN;
 loose()}
function loose(){$('looseNote').hidden=!stage.querySelector('.strings path[stroke-dasharray]')}
/* ---- the same web in words ---- */
function li(i,t,extra){var m=I[i].m[t];return'<li><button data-go="i'+i+'"><b>'+esc(I[i].t)+'</b><span>'+esc([I[i].by,I[i].when].filter(Boolean).join(', '))+'</span>'+(m?'<span>'+(m.loose?'<em class="loose">Looser link:</em> ':'')+esc(cap(m.why))+'.</span>':'')+'</button></li>'}
function read(){var h='',id=+cur.slice(1);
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
function hint(k){var on=k&&k!==cur?k:null;stage.querySelectorAll('.strings path[data-a]').forEach(function(p){var hit=p.dataset.a===on||p.dataset.b===on,x=p.classList.contains('xs');p.style.opacity=x?(on&&hit?1:0):(!on||hit?1:.3)});
 if(on&&on[0]==='i'&&cur[0]==='i'){var s=shared(+cur.slice(1),+on.slice(1));$('tip').textContent=name(cur)+' and '+name(on)+' share '+s.map(function(t){return T[t].n}).join(' and ')+'.'}else $('tip').textContent=''}
stage.addEventListener('mouseover',function(e){var b=e.target.closest('.node');hint(b&&b.dataset.k)});stage.addEventListener('mouseleave',function(){hint()});
stage.addEventListener('focusin',function(e){var b=e.target.closest('button.node');hint(b&&b.dataset.k)});
var M=[['night','Dark'],['day','Light'],['sharp','Sharp']],mi=0;try{mi=Math.max(0,M.map(function(m){return m[0]}).indexOf(localStorage.getItem('tsp-web-light')))}catch(e){}
function setMode(){document.documentElement.setAttribute('data-light',M[mi][0]);$('mode').setAttribute('aria-label','Mode: '+M[mi][1]+'. Next: '+M[(mi+1)%3][1]+'.')}
$('mode').onclick=function(){mi=(mi+1)%3;setMode();try{localStorage.setItem('tsp-web-light',M[mi][0])}catch(e){}};setMode();
var rw=0,rt;window.addEventListener('resize',function(){if(window.innerWidth===rw)return;rw=window.innerWidth;clearTimeout(rt);rt=setTimeout(function(){where={};draw();},120)});rw=window.innerWidth;
var k0=by[decodeURIComponent(location.hash.slice(1))]||by[C.start];history.replaceState({k:k0,p:0},'','#'+slug(k0));show(k0,{focus:false,say:false});
window.__web={score:score,shared:shared,pageOf:pageOf,themeOrder:themeOrder,members:members,ranked:ranked,go:go,by:by};
})();
