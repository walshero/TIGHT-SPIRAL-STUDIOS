/* TSP word web v0.2. The first layer: plain words on thin lines, small dots where the lines branch.
   Knows nothing about books, themes or objectives. Give it a middle and a list of things tied to it:
     var ww = WordWeb(stageElement, svgElement);
     ww.show({ key, node },                                  the middle: its key and its element
             [{ key, node, kind:'dot'|'word', to:parentKey, dash:bool, last:n }],   last: on a crowded screen the highest goes first
             { from:key, more:[[keyA,keyB,dash]] });   from: what was picked, so the web glides from there
   A dot's element must hold one child with class "dot" and one with class "nm".
   Everything is placed by rule from the keys and the size, so the same middle always draws the same web. */
(function(){
'use strict';
var SV='http://www.w3.org/2000/svg';
function rng(s){var h=2166136261;for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}
 return function(){h+=0x6D2B79F5;var t=Math.imul(h^h>>>15,1|h);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
/* how much of the line a-b runs through box r (0 if it misses) */
function through(ax,ay,bx,by,r,p){var t0=0,t1=1,dx=bx-ax,dy=by-ay,P=[-dx,dx,-dy,dy],Q=[ax-(r.l-p),r.r+p-ax,ay-(r.t-p),r.b+p-ay];
 for(var i=0;i<4;i++){if(P[i]===0){if(Q[i]<0)return 0}else{var t=Q[i]/P[i];if(P[i]<0){if(t>t1)return 0;if(t>t0)t0=t}else{if(t<t0)return 0;if(t<t1)t1=t}}}
 return(t1-t0)*Math.sqrt(dx*dx+dy*dy)}
function cross(a,b,c,d){function o(p,q,r){return(q.x-p.x)*(r.y-p.y)-(q.y-p.y)*(r.x-p.x)}return o(a,b,c)*o(a,b,d)<0&&o(c,d,a)*o(c,d,b)<0}
/* n[0] is the middle. Each node: w,h (words) or s:[{w,h,dx,dy}] (a dot with its name on one of four sides), up: parent index */
function layout(n,W,H,seed){
 var N=n.length,R=rng(seed),kids=n.map(function(){return[]}),i,j,M=5,narrow=W<700,Z=Math.max(1,Math.min(1.7,Math.min(W/1265,H/616)));
 for(i=1;i<N;i++)kids[n[i].up].push(i);
 function box(v){var s=v.s?v.s[v.side]:v,cx=v.x+(v.s?s.dx:0),cy=v.y+(v.s?s.dy:0);v.l=cx-s.w/2;v.r=cx+s.w/2;v.t=cy-s.h/2;v.b=cy+s.h/2}
 function edgeCost(e){ /* one line against every word, and against every other line */
  var v=n[e],u=n[v.up],c=0,k,dx=v.x-u.x,dy=v.y-u.y,d=Math.sqrt(dx*dx+dy*dy)||1;
  for(k=0;k<N;k++)if(k!==e&&k!==v.up){var q=through(u.x,u.y,v.x,v.y,n[k],2);if(q)c+=400+q*8}
  var own=0;if(v.s)own+=through(u.x,u.y,v.x,v.y,nameBox(v),0);else own=through(u.x,u.y,v.x,v.y,v,0);
  var par=u.s?through(u.x,u.y,v.x,v.y,nameBox(u),0):v.up===0?through(u.x,u.y,v.x,v.y,u,0):0;
  if(v.s&&own>3)c+=160+own*4;if(u.s&&par>3)c+=160+par*4;
  var seen=d-(v.s?12:own)-(u.s?12:par),lo=(v.up===0?(narrow?26:46):(narrow?16:30))*(narrow?1:Z*Z),hi=(v.up===0?(v.s?(narrow?150:230):(narrow?230:360)):(narrow?120:150))*Z;
  if(seen<lo)c+=(lo-seen)*(lo-seen)*.9+40;if(d-(v.s?0:own*.6)>hi)c+=(d-(v.s?0:own*.6)-hi)*1.3;
  if(v.up){var p=n[u.up],ax=u.x-p.x,ay=u.y-p.y,co=(ax*dx+ay*dy)/((Math.sqrt(ax*ax+ay*ay)||1)*d);if(co<.15)c+=(.15-co)*170}
  for(k=1;k<N;k++)if(k!==e&&n[k].up!==v.up&&k!==v.up&&n[k].up!==e&&cross(u,v,n[n[k].up],n[k]))c+=500;
  return c}
 function nameBox(v){var s=v.s[v.side];return{l:v.x+s.nx-s.nw/2,r:v.x+s.nx+s.nw/2,t:v.y+s.ny-s.nh/2,b:v.y+s.ny+s.nh/2}}
 function nodeCost(i){var v=n[i],c=0,k;
  if(v.l<M)c+=300+(M-v.l)*30;if(v.r>W-M)c+=300+(v.r-W+M)*30;if(v.t<M)c+=300+(M-v.t)*30;if(v.b>H-M)c+=300+(v.b-H+M)*30;
  for(k=0;k<N;k++)if(k!==i){var o=n[k],gx=Math.max(o.l-v.r,v.l-o.r),gy=Math.max(o.t-v.b,v.t-o.b);
   if(gx<5&&gy<4)c+=400+Math.min(5-gx,60)*Math.min(4-gy,60);
   else{var g=Math.max(gx,0)+Math.max(gy,0);if(g<44*Z)c+=(44*Z-g)*.35}}
  return c}
 function touch(S){ /* everything the moved nodes S can change */
  var c=0,k,done={};S.forEach(function(i){c+=nodeCost(i);if(i&&!done[i]){done[i]=1;c+=edgeCost(i)}kids[i].forEach(function(q){if(!done[q]){done[q]=1;c+=edgeCost(q)}})});
  for(k=1;k<N;k++)if(!done[k]){var v=n[k],u=n[v.up];S.forEach(function(i){if(i!==v.up){var q=through(u.x,u.y,v.x,v.y,n[i],2);if(q)c+=400+q*8}})}
  return c}
 function total(){var c=0;for(var i=0;i<N;i++){c+=nodeCost(i);if(i)c+=edgeCost(i)}return c}
 function start(turn){ /* each branch gets its own slice of the circle, wider for bigger branches */
  n[0].x=W/2;n[0].y=H/2;box(n[0]);var top=kids[0],wt=top.map(function(i){return 1+kids[i].length*.8}),sum=wt.reduce(function(a,b){return a+b},0),a=turn;
  top.forEach(function(i,q){var sl=wt[q]/sum*Math.PI*2,m=a+sl/2,f=n[i].s?.52:.72;a+=sl;
   n[i].x=W/2+Math.cos(m)*W*.5*f;n[i].y=H/2+Math.sin(m)*H*.5*f;if(n[i].s)n[i].side=Math.cos(m)>0?0:1;box(n[i]);
   kids[i].forEach(function(c,z){var K=kids[i].length,b=m+sl*((z+.5)/K-.5)*.9;n[c].x=W/2+Math.cos(b)*W*.4;n[c].y=H/2+Math.sin(b)*H*.44;box(n[c])})})}
 function run(steps){var cost=total(),best=cost,keep=n.map(function(v){return[v.x,v.y,v.side]}),T;
  for(var s=0;s<steps;s++){T=1-s/steps;var i=1+Math.floor(R()*(N-1)),v=n[i],S=[i],old,mode=R();
   if(v.s&&mode<.45)S=S.concat(kids[i]);
   old=S.map(function(k){return[n[k].x,n[k].y,n[k].side]});var before=touch(S);
   if(v.s&&mode>.8){v.side=Math.floor(R()*4);box(v)}
   else{var amp=(narrow?90:150)*T*T+5,dx=(R()-.5)*2*amp,dy=(R()-.5)*2*amp;S.forEach(function(k){n[k].x+=dx;n[k].y+=dy;box(n[k])})}
   var d=touch(S)-before;
   if(d<=0||R()<Math.exp(-d/(60*T*T+.5)))cost+=d;
   else S.forEach(function(k,q){n[k].x=old[q][0];n[k].y=old[q][1];n[k].side=old[q][2];box(n[k])});
   if(s>steps*.6&&cost<best-1){best=cost;keep=n.map(function(v){return[v.x,v.y,v.side]})}}
  n.forEach(function(v,q){v.x=keep[q][0];v.y=keep[q][1];v.side=keep[q][2];box(v)});return total()}
 function faults(){ /* what a reader would see as wrong */
  var c=0,i,k;for(i=0;i<N;i++){var v=n[i];if(v.l<0||v.t<0||v.r>W||v.b>H)c++;for(k=0;k<i;k++){var o=n[k];if(Math.min(v.r,o.r)-Math.max(v.l,o.l)>1&&Math.min(v.b,o.b)-Math.max(v.t,o.t)>1)c++}
   if(i){var u=n[v.up];for(k=0;k<N;k++)if(k!==i&&k!==v.up&&through(u.x,u.y,v.x,v.y,n[k],0)>2)c++;
    var d=Math.hypot(v.x-u.x,v.y-u.y)-(v.s?12:through(u.x,u.y,v.x,v.y,v,0))-(u.s?12:through(u.x,u.y,v.x,v.y,u,0));if(d<13)c++;
    if(v.s&&through(u.x,u.y,v.x,v.y,nameBox(v),0)>4)c++;if(u.s&&through(u.x,u.y,v.x,v.y,nameBox(u),0)>4)c++;
    for(k=1;k<i;k++)if(n[k].up!==v.up&&k!==v.up&&n[k].up!==i&&cross(u,v,n[n[k].up],n[k]))c++}}
  return c}
 var good=null;
 for(var t=0;t<8;t++){start(-Math.PI/2+t*.45+R()*.3);var c=run(1500+N*110),f=faults();c+=f*1000;if(!good||c<good.c)good={c:c,f:f,p:n.map(function(v){return[v.x,v.y,v.side]})};if(!good.f&&(t||good.c<330))break}
 n.forEach(function(v,q){v.x=good.p[q][0];v.y=good.p[q][1];v.side=good.p[q][2];box(v)});
 return good.f}
window.WordWeb=function(stage,svg){
 var pos={},live={},lines=[],raf=0,mid=null;
 var still=function(){return matchMedia('(prefers-reduced-motion:reduce)').matches};
 function sides(el){var d=el.querySelector('.dot'),nm=el.querySelector('.nm'),D=d.offsetWidth,w=nm.offsetWidth,h=nm.offsetHeight,g=3,m=Math.max;
  /* name to the right, left, above, below. The whole of it is one target at least 48 high */
  function flat(k){var W=D+g+w,Hh=m(48,h,D);return{w:W+8,h:Hh,dx:k*(W/2-D/2),dy:0,nx:k*(D/2+g+w/2),ny:0,nw:w,nh:h}}
  function tall(k){var Hh=m(48,D+g+h),W=m(48,w,D);return{w:W,h:Hh,dx:0,dy:k*(Hh/2-D/2),nx:0,ny:k*(D/2+g+h/2),nw:w,nh:h}}
  return[flat(1),flat(-1),tall(-1),tall(1)]}
 function place(k,x,y,sc,op){var L=live[k],v=L.v,s=v.s?v.s[v.side]:null,w=s?s.w:v.w,h=s?s.h:v.h,X=x+(s?s.dx:0)-w/2,Y=y+(s?s.dy:0)-h/2;
  L.el.style.transform='translate('+X.toFixed(1)+'px,'+Y.toFixed(1)+'px)'+(sc!==1?' scale('+sc.toFixed(3)+')':'');L.el.style.opacity=op}
 function wire(P){lines.forEach(function(l){var a=P[l.a],b=P[l.b];if(!a||!b)return;l.el.setAttribute('x1',a[0]);l.el.setAttribute('y1',a[1]);l.el.setAttribute('x2',b[0]);l.el.setAttribute('y2',b[1]);l.el.style.opacity=Math.min(a[2],b[2])})}
 function show(m,list,opt){opt=opt||{};cancelAnimationFrame(raf);
  var W=stage.clientWidth,H=stage.clientHeight,old=pos,oldLive=live,oldMid=mid,idx={},n;
  Object.keys(oldLive).forEach(function(k){if(oldLive[k].gone){oldLive[k].el.remove();delete oldLive[k]}});
  live={};mid=m.key;
  var all=[m].concat(list),cost,shy=0;all.forEach(function(x,i){idx[x.key]=i;x.node.style.transform='none';stage.appendChild(x.node)});
  /* shrink each wrapped name to the words themselves, so a line runs all the way up to the text */
  var tight=[];all.forEach(function(x){x.node.querySelectorAll('.nm,h2,p').forEach(function(e){var g=document.createRange(),c=getComputedStyle(e);g.selectNodeContents(e);tight.push([e,Math.ceil(g.getBoundingClientRect().width+parseFloat(c.paddingLeft)+parseFloat(c.paddingRight)+.5)])})});
  tight.forEach(function(q){q[0].style.width=q[1]+'px'});
  n=all.map(function(x,i){var v={up:i?idx[x.to]:-1};if(x.kind==='dot'){v.s=sides(x.node);v.side=0}else{v.w=x.node.offsetWidth;v.h=x.node.offsetHeight}return v});
  /* too crowded for this screen: let the last words go, one at a time */
  while((cost=layout(n,W,H,m.key+'|'+all.map(function(x){return x.key}).join()+'|'+Math.round(W/4)))&&shy<5){var z=-1;for(var q=all.length-1;q>0;q--)if(all[q].kind==='word'&&(z<0||all[q].last>all[z].last))z=q;if(z<0||all.length<7)break;
   shy++;all[z].node.remove();all.splice(z,1);n.splice(z,1);n.forEach(function(v){if(v.up>z)v.up--});idx={};all.forEach(function(x,i){idx[x.key]=i})}
  list=all.slice(1);
  pos={};all.forEach(function(x,i){live[x.key]={el:x.node,v:n[i]};pos[x.key]=[n[i].x,n[i].y];
   if(n[i].s){var s=n[i].s[n[i].side];x.node.dataset.side='rlab'[n[i].side];x.node.style.width=s.w+'px';x.node.style.height=s.h+'px'}});
  /* lines */
  svg.setAttribute('viewBox','0 0 '+W+' '+H);svg.textContent='';lines=[];
  function line(a,b,dash,cls){var e=document.createElementNS(SV,'line');e.dataset.a=a;e.dataset.b=b;if(dash)e.setAttribute('stroke-dasharray','8 8');if(cls)e.setAttribute('class',cls);svg.appendChild(e);lines.push({a:a,b:b,el:e})}
  list.forEach(function(x){line(x.to,x.key,x.dash)});
  /* extra ties, only where they stay clear of every word and of every other line */
  var extra=0;(opt.more||[]).forEach(function(q){if(extra>=(W<700?2:4))return;if(idx[q[0]]===undefined||idx[q[1]]===undefined)return;var a=n[idx[q[0]]],b=n[idx[q[1]]];
   if(Math.hypot(a.x-b.x,a.y-b.y)>(W<700?190:330))return;
   for(var i=0;i<n.length;i++){if(n[i]!==a&&n[i]!==b&&through(a.x,a.y,b.x,b.y,n[i],5))return;if(i&&n[i]!==a&&n[i]!==b&&n[n[i].up]!==a&&n[n[i].up]!==b&&cross(a,b,n[n[i].up],n[i]))return}
   [a,b].forEach(function(v){if(v.s&&!b.bad){var s=v.s[v.side];if(through(a.x,a.y,b.x,b.y,{l:v.x+s.nx-s.nw/2,r:v.x+s.nx+s.nw/2,t:v.y+s.ny-s.nh/2,b:v.y+s.ny+s.nh/2},0)>4)b.bad=1}});
   if(b.bad){b.bad=0;return}
   if(lines.some(function(l){return l.also&&l.a!==q[0]&&l.b!==q[1]&&cross(a,b,n[idx[l.a]],n[idx[l.b]])}))return;
   extra++;line(q[0],q[1],q[2],'also');lines[lines.length-1].also=1});
  var keys=Object.keys(live),pick=opt.from&&old[opt.from]?old[opt.from]:old[m.key],P={};
  if(still()||!oldMid||opt.still){stage.classList.remove('gliding');Object.keys(oldLive).forEach(function(k){if(!live[k]||live[k].el!==oldLive[k].el)oldLive[k].el.remove()});
   keys.forEach(function(k){place(k,pos[k][0],pos[k][1],1,1);P[k]=[pos[k][0],pos[k][1],1]});wire(P);return{faults:cost,words:list.filter(function(x){return x.kind==='word'}).length}}
  /* glide: what stays slides to its new place, what is new grows out of the line it hangs from, what leaves drifts off with the old web */
  var sx=pick?W/2-pick[0]:0,sy=pick?H/2-pick[1]:0,from={},t0=0,D=950;
  keys.forEach(function(k){var i=idx[k],up=i?all[i].to:null;from[k]=old[k]||(up&&(old[up]||from[up]))||pick||[W/2,H/2]});
  Object.keys(oldLive).forEach(function(k){var L=oldLive[k];if(live[k]){L.el.remove();return}L.gone=1;L.el.setAttribute('aria-hidden','true');L.el.tabIndex=-1;L.el.style.pointerEvents='none';L.el.removeAttribute('data-k');L.p=old[k];live['x'+k]=L});
  var big=old[m.key]?.5:.6;
  function frame(t){t0=t0||t;var u=Math.min(1,(t-t0)/D),e=u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2,dip=1-.7*Math.sin(Math.PI*u),f=Math.max(0,1-u*2.4),P={};
   keys.forEach(function(k){var a=from[k],b=pos[k],o=old[k]?(k===mid?1:dip):Math.min(1,Math.max(0,(u-.5)*2.2)),x=a[0]+(b[0]-a[0])*e,y=a[1]+(b[1]-a[1])*e;P[k]=[x,y,k===mid?1:o];place(k,x,y,k===mid?big+(1-big)*Math.min(1,e):1,k===mid?1:o)});
   Object.keys(live).forEach(function(k){var L=live[k];if(L.gone)place(k,L.p[0]+sx*Math.min(1,e),L.p[1]+sy*Math.min(1,e),1,f*.8)});
   wire(P);
   if(u<1)raf=requestAnimationFrame(frame);else{stage.classList.remove('gliding');Object.keys(live).forEach(function(k){if(live[k].gone){live[k].el.remove();delete live[k]}})}}
  stage.classList.add('gliding');keys.forEach(function(k){place(k,from[k][0],from[k][1],1,old[k]||k===mid?1:0)});raf=requestAnimationFrame(frame);
  return{faults:cost,words:list.filter(function(x){return x.kind==='word'}).length}}
 return{show:show,lines:function(){return lines},reset:function(){pos={};mid=null},layout:layout}};
})();
