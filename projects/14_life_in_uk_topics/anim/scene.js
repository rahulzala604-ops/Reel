// Data-driven Q&A reel: everything topic-specific comes from topics/*.json (as TOPIC) and the timeline (TL).
const Q=TOPIC.q.map((d,i)=>({...d,q:TL.qn[i][0],a:TL.qn[i][1],e:TL.qn[i][2]})),NQ=Q.length,END=TL.end,COL={RED,GRN,BLU,INK,YEL};
const icon=(n,s)=>`<svg x="${-s/2}" y="${-s/2}" width="${s}" height="${s}" viewBox="0 0 128 128" overflow="hidden">${ICON[n]}</svg>`;
const chunkT=(ln,c)=>{const i=Math.floor(c),k=ln.caps,a=k[i][0][1],b=i+1<k.length?k[i+1][0][1]:ln.t1;return mix(a,b,c-i)};
const wrap=(s,max)=>{const w=s.split(' ');if(s.length<=max||w.length<2)return[s];let best=null;for(let i=1;i<w.length;i++){const a=w.slice(0,i).join(' '),b=w.slice(i).join(' '),m=Math.max(a.length,b.length);if(!best||m<best[0])best=[m,a,b]}return best.slice(1)};
const trick=(t,t0,txt)=>pop(t,t0,540,914,R(-470,-48,940,96,48,YEL,OUT)+T(0,17,txt.length>36?42:48,txt));
function beat(t,b,ln,sw){
  const t0=Math.max(sw+.1,chunkT(ln,b.c)),t1=b.o!=null?chunkT(ln,b.o):1e9;if(t<t0||t>t1+.2)return'';
  const u=t-t0,gone=1-cl((t-t1)/.18);let x=b.x,y=b.y,s=1,r=0,k=back(u/.4),ph=b.x*.01;
  if(b.m=='bob')y+=Math.sin(t*3+ph)*9;if(b.m=='shake')r=Math.sin(t*16)*7*Math.exp(-u*.7)+Math.sin(t*4)*3;
  if(b.m=='flicker')s=1+.06*Math.sin(t*11+ph)+.04*Math.sin(t*17+ph);if(b.m=='fromL'){x=mix(-250,b.x,ease(u/1.1));y+=Math.sin(t*4)*8;r=Math.sin(t*3)*4;k=1}
  if(b.m=='drop'){y=mix(b.y-330,b.y,back(u/.55));k=1}
  const c=b.i?icon(b.i,b.s):b.p?G(0,0,b.s||1,PROP[b.p]()):label(0,0,b.w,b.l,COL[b.f||'INK'],b.f=='YEL'?INK:'#fff',b.sz||50);
  return G(x,y,k*s*gone,c,r);
}
function explain(t,q,sw){
  const ln=L[q.e],k=ease((t-sw)/.35),gr=q.bg;
  return G(540,mix(1150,522,k),1,`<clipPath id="st"><rect x="-490" y="-327" width="980" height="654" rx="40"/></clipPath>`+R(-480,-313,980,654,40,'#23233f33')
    +`<g clip-path="url(#st)">`+R(-490,-327,980,654,0,gr[0])+`<ellipse cx="0" cy="330" rx="760" ry="190" fill="${gr[1]}"/>`+`<g transform="translate(-540 -522)">`+q.b.map(b=>beat(t,b,ln,sw)).join('')+'</g></g>'+R(-490,-327,980,654,40,'none',OUT))
    +trick(t,Math.max(sw+1,ln.t1-1.5),q.trick);
}
function quiz(t,q,t0){
  const pick=t>at(q.a,.25),same=q.c==q.p,rev=t>(same?at(q.a,.9):at(q.e)+.05),H2=wrap(q.card,25);
  let s=G(540,540,back((t-t0-.1)/.4),card(970,650)+R(-485,-325,970,180,36,INK)+(H2.length>1?T(0,-250,60,H2[0],'#fff')+T(0,-180,60,H2[1],'#fff'):T(0,-208,72,H2[0],'#fff'))
   +q.o.map((x,j)=>{const X=j%2?232:-232,Y=-58+Math.floor(j/2)*158,ok=rev&&j==q.c,bad=pick&&j==q.p&&!same&&t>at(q.a,1),sel=pick&&j==q.p&&!ok&&!bad,w=wrap(x,12),f=ok||bad?'#fff':INK,z=x.length<9?56:x.length<13?44:40;
     return G(X,Y,ok?1.05+.02*Math.sin(t*12):sel?1.04:1,R(-216,-64,432,128,30,ok?GRN:bad?RED:sel?YEL:'#fff',OUT)+C(-160,0,36,ok||bad?'#fff':YEL,`stroke="${INK}" stroke-width="6"`)+T(-160,16,46,'ABCD'[j])
       +(w.length>1?T(44,-8,z,w[0],f)+T(44,36,z,w[1],f):T(44,z*.34,z,x,f)),bad?Math.sin(t*40)*2*cl(1-(t-at(q.a,1))*3):0,rev&&!ok&&!bad?'opacity=".45"':'')}).join(''));
  const w=L[q.q].t1+.1,z=L[q.a].t0;
  if(t>w&&t<z+.2){const u=cl((t-w)/(z-w));s+=G(540,768,1,R(-400,-18,800,36,18,'#fff',OUT)+R(-394,-12,788*(1-u),24,12,u>.66?RED:GRN)+T(0,68,46,`Think... ${Math.max(1,3-Math.floor(u*3))}`))}
  return s;
}
const scoreBar=t=>Q.map((q,i)=>{const same=q.c==q.p,done=t>(same?at(q.a,.9):at(q.a,1)),now=t>=TL.scenes[i+1]&&t<TL.scenes[i+2];
  return G(540+(i-(NQ-1)/2)*104,118,now?1.12:1,C(0,0,38,done?(same?GRN:RED):now?YEL:'#ffffffaa',`stroke="${INK}" stroke-width="7"`)+(done?(same?P('M-16 2L-4 14L18 -13','none','#fff',10):P('M-13 -13L13 13M13 -13L-13 13','none','#fff',10)):T(0,15,42,i+1)))}).join('');
function info(t,si){
  if(si==0)return G(540,470,back(t/.35+.3)*(1+.012*Math.sin(t*5)),card(960,440,BLU)+T(0,-108,62,'LIFE IN THE UK TEST','#fff')+T(0,24,Math.min(128,TOPIC.title.length>13?Math.min(98,1590/TOPIC.title.length):128),TOPIC.title,YEL)+T(0,110,58,TOPIC.sub,'#fff'),Math.sin(t*3)*1.1)
    +TOPIC.icons.map((n,i)=>G(180+i*240,i%2?240:205,1,G(0,Math.sin(t*3+i)*12,back((t+.25-i*.06)/.4),icon(n,165),Math.sin(t*2.5+i)*8))).join('')+(t<at(2)?'':TOPIC.icons.map((n,i)=>'').join(''));
  if(si==NQ+1){const o=TL.scenes[si];let s=G(540,540,back((t-o)/.4),card(980,650)+T(0,-226,76,'Take a screenshot!')+Q.map((q,i)=>pop(t,o+.3+i*.15,0,-138+i*92,G(-432,0,.62,tick())+Lt(-384,16,q.trick.length>36?41:47,q.trick.replace(/  /g,' ')))).join(''));
    s+=pop(t,at(END+1,.05),540,922,label(0,0,820,`Your score?   __ / ${NQ}   Comment below!`,RED,'#fff',46));
    for(let i=0;i<40;i++){const u=t-o-(i%5)*.12;if(u>0){const y=-60+u*(330+i*37%240);if(y<1900)s+=R((i*157)%W+Math.sin(u*3+i)*40,y,20,32,4,[RED,YEL,GRN,BLU,'#fff'][i%5],`transform="rotate(${u*200+i*40} ${(i*157)%W} ${y})"`)}}return s}
  const q=Q[si-1],sw=L[q.e].t0+(q.c==q.p?.75:1.15);
  return (t<sw+.35?quiz(t,q,TL.scenes[si]):'')+(t>sw?explain(t,q,sw):'');
}
function frame(t){
  let si=0;TL.scenes.forEach((s,i)=>{if(t>=s)si=i});const k=si?ease((t-TL.scenes[si])/.7):1;
  const tr=talkOf(t,'R'),tc=talkOf(t,'C'),tw=Math.sin(t*9),cIn=ease((t-at(2)+.3)/.45),last=si==NQ+1;
  const r={talk:tr,mood:'ok',lh:[-138,-180],rh:[138,-180]},c={talk:tc,lh:[-178,-170],rh:[178,-170]};
  if(t<at(2))Object.assign(r,{mood:'panic',lh:[-128,-452+tw*8],rh:[128,-452-tw*8],look:[Math.sin(t*5),-.3]});
  if(TL.lines.some(l=>l.s=='C'&&t>=l.t0&&t<l.t1)){const g=Math.floor(t/1.5)%3,e=Math.sin(t*4.5)*18;c.lh=g==1?[-205,-330+e]:[-215,-430+e];c.rh=g==2?[215,-430-e]:[178,-170]}
  if(tr>0)c.look=[-1,.2];
  if(si>=1&&!last){const q=Q[si-1],ok=q.c==q.p,z=L[q.a].t0;
    if(t>L[q.q].t1&&t<z)Object.assign(r,{look:[Math.sin(t*2.4),-.9],rh:[70,-345+Math.sin(t*8)*5]});
    else if(t>=z&&t<L[q.a].t1)r.rh=[180,-520+tw*8];
    else if(t>=L[q.a].t1&&t<at(q.e)+1.5)Object.assign(r,ok?{mood:'happy',hop:Math.abs(Math.sin(t*7))*38,lh:[-170,-560],rh:[170,-560]}:{mood:'sad',lh:[-128,-440],look:[.2,.4]});
    else if(t>at(q.e)+1.5)Object.assign(r,{look:[.3,-1],mood:t>at(q.e,.75)?'happy':'ok'});}
  if(last){Object.assign(r,{mood:'happy',rh:[175,-520+tw*22]});if(t<at(END,1))Object.assign(r,{hop:Math.abs(Math.sin(t*7))*38,lh:[-170,-560],rh:[170,-560]});Object.assign(c,{rh:[215,-440+tw*24],look:[0,0]})}
  const h=ease((t-at(2)+.35)/.6),out=si?1-cl((t-TL.scenes[si])/.2):0;
  let s=world(t,si,k);
  if(out>0)s+=G(540,560,out,G(-540,-560,1,info(TL.scenes[si]-.001,si-1)),0,`opacity="${out}"`);
  s+=info(t,si)+(si?scoreBar(t):'')+G(mix(1400,810,back(cIn)),1474,.58,chacha(t,c))+G(mix(540,270,h),1470,mix(1.0,.7,h),raju(t,r))+caption(t);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${s}`+R(0,H-12,W*cl(t/TL.D),12,0,RED)+'</svg>';
}
const draw=t=>{document.getElementById('r').innerHTML=frame(t)};
