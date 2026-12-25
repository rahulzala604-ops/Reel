// Landscape 1920x1080 long video. Loaded after scene.js, reuses its quiz(), explain() and beat().
function worldWide(t,si,k){
  const a=SKY[Math.max(0,si-1)%10],b=SKY[si%10],c0=hex(a[0],b[0],k),c1=hex(a[1],b[1],k),px=(si-1+k)*420+t*6;
  let s=`<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c0}"/><stop offset=".75" stop-color="${c1}"/></linearGradient></defs>`+R(0,0,W,H,0,'url(#s)')+'<g transform="translate(0 -470)">';
  for(let i=0;i<9;i++)s+=P(`M960 1050L${960+2200*Math.cos(i*Math.PI/4.5+t*.05)} ${1050+2200*Math.sin(i*Math.PI/4.5+t*.05)}L${960+2200*Math.cos(i*Math.PI/4.5+.33+t*.05)} ${1050+2200*Math.sin(i*Math.PI/4.5+.33+t*.05)}Z`,'#ffffff','none',0,'opacity=".12"');
  for(let i=0;i<6;i++){const x=((i*430-px*.25-t*10)%2580+2580)%2580-300,y=560+(i%2)*110;s+=G(x,y,.8+(i%3)*.2,C(0,0,46,'#fff')+C(52,-22,58,'#fff')+C(112,0,44,'#fff')+R(-40,-4,196,48,24,'#fff'),0,'opacity=".85"')}
  const far=hex(c0,'#3b4a7a',.35),mid=hex(c0,'#2c3866',.55);
  for(let i=0;i<14;i++){const x=((i*170-px*.35)%2380+2380)%2380-240,h=[210,330,180,270,390,230][i%6];s+=R(x,1330-h,150,h+60,i%6==4?60:8,far);if(i%6==1)s+=P(`M${x} ${1330-h}L${x+75} ${1230-h}L${x+150} ${1330-h}Z`,far,'none',0);for(let j=0;j<Math.floor(h/70);j++)s+=R(x+30,1350-h+j*66,26,34,4,'#fff','opacity=".25"')+R(x+92,1350-h+j*66,26,34,4,'#fff','opacity=".25"')}
  for(let i=0;i<8;i++){const x=((i*300-px*.7)%2400+2400)%2400-300;s+=R(x,1190,250,240,0,mid)+P(`M${x-16} 1190L${x+125} 1100L${x+266} 1190Z`,mid,'none',0)+R(x+34,1236,54,64,6,YEL,'opacity=".7"')+R(x+160,1236,54,64,6,YEL,'opacity=".7"')+R(x+190,1080,32,80,0,mid)}
  // bus
  const bx=((t*150+500)%2600)-700;s+=G(bx,1330,.78,R(-230,-250,460,250,34,'#d6342c',OUT)+[0,1,2,3].map(i=>R(-202+i*104,-224,88,66,10,'#cfeeff',`stroke="${INK}" stroke-width="5"`)+R(-202+i*104,-124,88,62,10,'#cfeeff',`stroke="${INK}" stroke-width="5"`)).join('')+R(-230,-148,460,16,0,'#fff')+[-130,130].map(x=>C(x,0,42,INK)+C(x,0,18,'#ccd')+P(`M${x} -14L${x} 14`,'none','#889',6,`transform="rotate(${t*300} ${x} 0)"`)).join(''));
  s+=R(0,1356,W,600,0,'#6fbf5f')+R(0,1356,W,14,0,'#58a44b')+R(0,1400,W,130,0,'#e6d3a8')+R(0,1400,W,8,0,'#cdb684');
  for(let i=0;i<14;i++){const x=((i*150-px*1.1)%2100+2100)%2100-100;s+=R(x,1404,6,122,0,'#cdb684')}
  for(let i=0;i<16;i++){const x=((i*137-px*1.1)%1500+1500)%1500-150,y=1690+(i*83)%200;s+=P(`M${x} ${y+26}L${x} ${y}`,'none','#4c9540',6)+(i%3?P(`M${x-14} ${y+4}L${x} ${y+26}L${x+14} ${y+4}`,'none','#4c9540',6):[0,1,2,3,4].map(j=>C(x+11*Math.cos(j*1.257),y+11*Math.sin(j*1.257),8,i%2?'#fff':'#ff9fb0')).join('')+C(x,y,7,YEL))}
  return s+'</g>';
}
function captionWide(t){
  let ch,l;for(l of TL.lines){if(t<l.t0-.05)break;if(t<l.t1+.35)for(const c of l.caps)if(t>=c[0][1]-.05)ch=[c,l]}
  if(!ch)return'';const [c,ln]=ch,sz=68,ctx=captionWide.c||(captionWide.c=document.createElement('canvas').getContext('2d'));ctx.font=`800 ${sz}px B`;
  const rows=[[]];let w=0;const wd=c.map(x=>ctx.measureText(x[0]).width+22),tot=wd.reduce((a,b)=>a+b),max=1700;
  c.forEach((x,i)=>{if(w+wd[i]>max&&rows.length<2){rows.push([]);w=0}rows[rows.length-1].push(i);w+=wd[i]});
  const k=back((t-c[0][1]+.05)/.18+.35);let s='';
  rows.forEach((r,j)=>{let x=-r.reduce((a,i)=>a+wd[i],0)/2;const y=(j-(rows.length-1)/2)*82+24;
    r.forEach(i=>{const on=t>=c[i][1]-.04,up=/[A-Z0-9]{2,}|%/.test(c[i][0]),f=!on?'#ffffffcc':up?YEL:'#fff';s+=`<text x="${x+11}" y="${y}" font-size="${sz}" fill="${f}" stroke="${INK}" stroke-width="16" stroke-linejoin="round" paint-order="stroke">${c[i][0]}</text>`;x+=wd[i]})});
  return G(960,1010,k,s);
}

const KD=i=>TL.kinds[i],RQ=TOPIC.rapid||[],LW=TOPIC.lw||120,RC=TOPIC.rapid_card||['I say the year.','You shout the event!','8 dates. Ready?'];
const board=c=>G(960,474,.96,G(-540,-522,1,c));      // the portrait picture card, placed in the middle
const timeline=t=>P('M150 58L1770 58','none','#ffffff',10)+Q.map((q,i)=>{const same=q.c==q.p,done=t>(same?at(q.a,.9):at(q.e)+.05),now=t>=L[q.q].t0-.35&&t<L[q.e].t1,x=150+i*(1620/(NQ-1));
  return G(x,58,(now?1.2:1)*(NQ>12?.86:1),C(0,0,30,done?GRN:now?YEL:'#fff',`stroke="${INK}" stroke-width="6"`)+(done?P('M-13 2L-3 12L15 -11','none','#fff',8):T(0,12,34,i+1)))+(done&&NQ<=12?`<text x="${x}" y="126" font-size="${fit(q.yr,36,138)}" fill="#fff" stroke="${INK}" stroke-width="9" paint-order="stroke" stroke-linejoin="round" text-anchor="middle">${q.yr}</text>`:'')}).join('');
const confetti=(t,o)=>{let s='';for(let i=0;i<60;i++){const u=t-o-(i%5)*.12;if(u>0){const y=-60+u*(330+i*37%240);if(y<1150){const x=(i*157)%W+Math.sin(u*3+i)*40;s+=R(x,y,20,32,4,[RED,YEL,GRN,BLU,'#fff'][i%5],`transform="rotate(${u*200+i*40} ${x} ${y})"`)}}}return s};
const fit=(s,z,w)=>Math.min(z,w/(s.length*.56));
function panel(t,si){
  const [k,n]=KD(si),o=TL.scenes[si];
  if(k=='intro'){const h=ease((t-at(2)+.35)/.6);return G(mix(1180,960,h),390,(1+.01*Math.sin(t*5))*mix(1,.92,h),card(1080,470,BLU)+T(0,-120,64,'LIFE IN THE UK TEST','#fff')+T(0,36,fit(TOPIC.title,168,1010),TOPIC.title,YEL)+T(0,140,58,TOPIC.sub,'#fff')+TOPIC.icons.map((x,i)=>G(-450+i*180,300+Math.sin(t*3+i)*12,back((t+.3-i*.06)/.4),icon(x,150),Math.sin(t*2.5+i)*8)).join(''),Math.sin(t*3)*.8)}
  if(k=='half'){const m=ease((t-L[TL.half+1].t0)/.4);return G(960,470,back((t-o)/.4),card(980,600,CREAM)+T(0,-160,120,'HALF TIME',RED)+G(-220,60+Math.sin(t*3)*8,1,icon('hot-beverage',280))+T(190,20,NQ>12?124:150,`${NQ/2} / ${NQ}`)+T(190,110,56,'What is your score?')+[0,1,2].map(i=>P(`M${-270+i*46} ${-70+Math.sin(t*4+i)*8}q-14 -20 0 -38`,'none','#b9b2a4',8,`opacity="${m}"`)).join('')+R(-420,215,840,30,15,'#fff',OUT)+R(-414,221,414,18,9,GRN))}
  if(k=='rapid'){
    let j=-1;RQ.forEach((r,i)=>{if(t>=L[TL.rap+1+2*i].t0-.25)j=i});
    if(j<0)return G(960,470,back((t-o)/.4),card(980,600,INK)+T(0,-90,140,'FAST ROUND',YEL)+T(0,20,64,RC[0],'#fff')+T(0,110,64,RC[1],'#fff')+T(0,220,52,RC[2],YEL));
    const y=L[TL.rap+1+2*j],a=L[TL.rap+2+2*j],r=RQ[j],yr=r[3]||r[0].match(/\d+/)[0],an=r[1].replace(/\{([^|]*)\|[^}]*\}/g,'$1').replace(/^It's /,''),rev=t>a.t0+.05,u=cl((t-y.t1)/(a.t0-y.t1));
    return G(960,470,back((t-y.t0+.25)/.3),card(980,640,rev?'#e9f9ec':CREAM)+T(0,-65,fit(yr,220,860),yr,rev?GRN:INK)+(rev?G(0,95,back((t-a.t0)/.35),icon(r[2],190))+T(0,262,fit(an,84,880),an):T(0,155,190,'?',RED)+R(-400,220,800,40,20,'#fff',OUT)+R(-394,226,788*(1-u),28,14,u>.66?RED:GRN))
      +RQ.map((_,i)=>C(-196+i*56,-275,15,i<j||(i==j&&rev)?GRN:'#fff',`stroke="${INK}" stroke-width="5"`)).join(''));}
  if(k=='end'&&TOPIC.pass){const two=(x,c,f,a,b,ic,d)=>pop(t,at(TL.end+1,d),x,40,R(-225,-190,450,380,36,f,OUT)+T(0,-100,74,a,c)+G(0,22+Math.sin(t*3+x)*8,1,icon(ic,170))+T(0,158,58,b,c));   // mock test: pass or try again
    return G(960,470,back((t-o)/.4),card(1010,700)+T(0,-235,96,'Your score?',RED)+two(-245,'#fff',GRN,`${TOPIC.pass} to ${NQ}`,'PASS!','trophy',.12)+two(245,INK,YEL,`0 to ${TOPIC.pass-1}`,'Try again!','open-book',.3)+pop(t,at(TL.end+1,.55),0,290,label(0,0,860,`Write your score:   __ / ${NQ}`,RED,'#fff',48)))+confetti(t,o)}
  if(k=='end')return G(960,480,back((t-o)/.4),card(1010,680)+T(0,-250,76,'Take a screenshot!')+Q.map((q,i)=>pop(t,o+.3+i*.08,0,0,Lt(-470+Math.floor(i/6)*480,-165+(i%6)*72,fit(q.yr,42,LW),q.yr,RED)+Lt(-460+LW+Math.floor(i/6)*480,-165+(i%6)*72,fit(q.rc,42,450-LW),q.rc))).join('')+pop(t,at(TL.end+1,.12),0,285,label(0,0,860,`Your score?   __ / ${NQ}   Comment below!`,RED,'#fff',48)))+confetti(t,o);
  const q=Q[n],sw=L[q.e].t0+(q.c==q.p?.75:1.15);
  return board((t<sw+.35?quiz(t,q,o):'')+(t>sw?explain(t,q,sw):''));
}
function frame(t){
  let si=0;TL.scenes.forEach((s,i)=>{if(t>=s)si=i});const k=si?ease((t-TL.scenes[si])/.7):1,[kd,n]=KD(si);
  const tr=talkOf(t,'R'),tc=talkOf(t,'C'),tw=Math.sin(t*9),cIn=ease((t-at(2)+.3)/.45),jump=Math.abs(Math.sin(t*7))*38;
  const r={talk:tr,mood:'ok',lh:[-138,-180],rh:[138,-180]},c={talk:tc,lh:[-178,-170],rh:[178,-170]};
  if(TL.lines.some(l=>l.s=='C'&&t>=l.t0&&t<l.t1)){const g=Math.floor(t/1.5)%3,e=Math.sin(t*4.5)*18;c.lh=g==1?[-205,-330+e]:[-215,-430+e];c.rh=g==2?[215,-430-e]:[178,-170]}
  if(tr>0)c.look=[-1,.2];
  if(kd=='intro'&&t<at(2))Object.assign(r,{mood:'panic',lh:[-128,-452+tw*8],rh:[128,-452-tw*8],look:[Math.sin(t*5),-.3]});
  if(kd=='half')Object.assign(r,t<L[TL.half].t1+.3?{mood:'panic',lh:[-128,-452+tw*6],rh:[128,-452-tw*6]}:{mood:'happy',rh:[150,-330+tw*4]});
  if(kd=='rapid'){let a=null;RQ.forEach((_,i)=>{const l=L[TL.rap+2+2*i];if(t>=l.t0&&t<l.t1+.25)a=l});Object.assign(r,a?{mood:'happy',hop:jump*.7,lh:[-170,-560],rh:[170,-560]}:{look:[.6,-.6]})}
  if(kd=='q'){const q=Q[n],ok=q.c==q.p,z=L[q.a].t0;
    if(t>L[q.q].t1&&t<z)Object.assign(r,{look:[.6,-.9],rh:[70,-345+Math.sin(t*8)*5]});
    else if(t>=z&&t<L[q.a].t1)r.rh=[180,-520+tw*8];
    else if(t>=L[q.a].t1&&t<at(q.e)+1.5)Object.assign(r,ok?{mood:'happy',hop:jump,lh:[-170,-560],rh:[170,-560]}:{mood:'sad',lh:[-128,-440],look:[.2,.4]});
    else if(t>at(q.e)+1.5)Object.assign(r,{look:[1,-.6],mood:t>at(q.e,.75)?'happy':'ok'})}
  if(kd=='end'){Object.assign(r,{mood:'happy',rh:[175,-520+tw*22]});if(t<at(TL.end,1))Object.assign(r,{hop:jump,lh:[-170,-560],rh:[170,-560]});Object.assign(c,{rh:[215,-440+tw*24],look:[0,0]})}
  const h=ease((t-at(2)+.35)/.6),out=si?1-cl((t-TL.scenes[si])/.2):0;
  let s=worldWide(t,si,k);if(out>0)s+=G(960,480,out,G(-960,-480,1,panel(TL.scenes[si]-.001,si-1)),0,`opacity="${out}"`);
  s+=panel(t,si)+(si?timeline(t):'')+G(mix(2200,1690,back(cIn)),945,.7,chacha(t,c))+G(mix(330,232,h),945,mix(1,.84,h),raju(t,r))+captionWide(t);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${s}`+R(0,H-10,W*cl(t/TL.D),10,0,RED)+'</svg>';
}
const thumb=()=>{document.getElementById('r').innerHTML=`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">`+worldWide(3,6,1)+G(1250,190,1,R(-590,-110,1180,220,40,RED,OUT)+T(0,48,150,'LIFE IN THE UK','#fff'),-2)
  +`<text x="1250" y="570" font-size="${fit(TOPIC.thumb||"HISTORY",300,1180)}" fill="${YEL}" stroke="${INK}" stroke-width="36" paint-order="stroke" stroke-linejoin="round" text-anchor="middle">${TOPIC.thumb||TOPIC.title.replace('UK ','')}</text>`+G(1250,730,1,R(-520,-85,1040,170,40,'#fff',OUT)+T(0,38,108,'Can you get '+NQ+'/'+NQ+'?'),1.5)
  +[0,1,3,5].map(i=>TOPIC.icons[i]).map((n,i)=>G(800+i*300,930,1,icon(n,230),i%2?6:-6)).join('')+G(350,1050,1.5,raju(1.2,{talk:.7,mood:'panic',lh:[-128,-452],rh:[128,-452],look:[.8,-.3]}))+'</svg>'};
