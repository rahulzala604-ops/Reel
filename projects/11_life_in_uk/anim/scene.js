// Deterministic 2D animation: draw(t) paints the whole frame for time t (seconds).
const W=1080,H=1920,INK='#23233f',CREAM='#fff8e7',RED='#e8453c',GRN='#27a561',YEL='#ffc83d',BLU='#2f6fde';
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ease=x=>{x=cl(x);return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
const back=x=>{x=cl(x);const c=1.9;return x<=0?0:1+(c+1)*(x-1)**3+c*(x-1)**2};
const L={};TL.lines.forEach(l=>L[l.n]=l);
const at=(n,f=0)=>L[n].t0+(L[n].t1-L[n].t0)*f;
const T=(x,y,s,txt,fill=INK,o='')=>`<text x="${x}" y="${y}" font-size="${s}" fill="${fill}" text-anchor="middle" ${o}>${txt}</text>`;
const R=(x,y,w,h,r,f,o='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${o}/>`;
const C=(x,y,r,f,o='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" ${o}/>`;
const P=(d,f='none',s=INK,w=8,o='')=>`<path d="${d}" fill="${f}" stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${o}/>`;
const G=(x,y,s,c,r=0,o='')=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})" ${o}>${c}</g>`;
const OUT=`stroke="${INK}" stroke-width="8"`;
const pop=(t,t0,x,y,c,r=0)=>t<t0?'':G(x,y,back((t-t0)/.4),c,r+(1-cl((t-t0)/.4))*-12);
const tick=(s=1)=>G(0,0,s,C(0,0,44,GRN,OUT)+P('M-20 2L-5 18L22 -16','none','#fff',12));
const cross=(s=1)=>G(0,0,s,C(0,0,44,RED,OUT)+P('M-16 -16L16 16M16 -16L-16 16','none','#fff',12));
const card=(w,h,f=CREAM)=>R(-w/2+10,-h/2+14,w,h,36,'#23233f33')+R(-w/2,-h/2,w,h,36,f,OUT);

// ---------- characters ----------
function mouth(open,smile,w=34){ // open 0..1, smile -1..1
  if(open<.12)return P(`M${-w} ${-smile*6}Q0 ${smile*22} ${w} ${-smile*6}`,'none',INK,8);
  const h=14+open*34;return P(`M${-w} -4Q0 ${-4+smile*4} ${w} -4Q${w*.8} ${h} 0 ${h}Q${-w*.8} ${h} ${-w} -4Z`,'#7c1f2d',INK,7)+`<ellipse cx="0" cy="${h-7}" rx="${w*.5}" ry="${Math.min(9,h*.25)}" fill="#ff7d88"/>`;
}
function eyes(t,dx,r,look,seed,wide=1){
  const b=((t+seed)%3.3)<.13?.1:1,one=x=>`<ellipse cx="${x}" cy="0" rx="${r}" ry="${r*1.2*b*wide}" fill="#fff" stroke="${INK}" stroke-width="6"/>`+(b>.5?C(x+look[0]*r*.4,look[1]*r*.4,r*.48,INK)+C(x+look[0]*r*.4+4,look[1]*r*.4-5,r*.15,'#fff'):'');
  return one(-dx)+one(dx);
}
const arm=(x,y,hx,hy,bend,col,w,hand)=>{const mx=(x+hx)/2+bend,my=(y+hy)/2+Math.abs(bend)*.6,d=`M${x} ${y}Q${mx} ${my} ${hx} ${hy}`;return P(d,'none',INK,w+14)+P(d,'none',col,w)+C(hx,hy,w*.62,hand,`stroke="${INK}" stroke-width="7"`)};
function raju(t,o){ // origin: between the feet
  const {talk=0,mood='ok',look=[.6,-.3],lh=[-150,-190],rh=[150,-190],hop=0}=o,br=Math.sin(t*2.6)*4,sk='#c98a5b';
  const panic=mood=='panic',sad=mood=='sad',happy=mood=='happy';
  const tilt=Math.sin(t*(panic?17:2.2))*(panic?3:2.2)+talk*2;
  let s=`<ellipse cx="0" cy="4" rx="${130-hop*.3}" ry="18" fill="#23233f33"/><g transform="translate(0 ${-hop})">`;
  s+=R(-118,-330+br,236,190,60,'#7a4bc2',OUT);                                   // backpack
  s+=P('M-45 -120L-48 -22','none',INK,66)+P('M45 -120L48 -22','none',INK,66)+P('M-45 -120L-48 -22','none','#3f5fa8',52)+P('M45 -120L48 -22','none','#3f5fa8',52);
  s+=R(-98,-34,84,38,18,'#fff',OUT)+R(14,-34,84,38,18,'#fff',OUT);
  s+=arm(-88,-285+br,lh[0],lh[1]+br,-34,'#f2a51f',42,sk);
  s+=P(`M-92 ${-300+br}Q-100 -200 -88 -112Q0 -92 88 -112Q100 -200 92 ${-300+br}Q0 ${-345+br} -92 ${-300+br}Z`,'#f2a51f',INK,8);
  s+=P('M-46 -168Q0 -182 46 -168L56 -120Q0 -110 -56 -120Z','#dd9012',INK,6);
  s+=arm(88,-285+br,rh[0],rh[1]+br,34,'#f2a51f',42,sk);
  s+=`<g transform="translate(0 ${-330+br}) rotate(${tilt})">`;
  s+=P('M34 8L62 92L98 82L80 0Z',RED,INK,7);
  s+=C(-112,-104,24,sk,OUT)+C(112,-104,24,sk,OUT);
  s+=P('M-112 -120Q-118 -8 0 0Q118 -8 112 -120Q110 -232 0 -232Q-110 -232 -112 -120Z',sk,INK,8);
  s+=P('M-120 -112Q-140 -228 -52 -250Q-30 -288 22 -262Q80 -286 104 -228Q142 -196 118 -112Q104 -150 92 -178Q30 -160 -20 -186Q-66 -160 -96 -168Q-108 -140 -120 -112Z','#2b1d1a',INK,7);
  const bw=panic||sad?-13:happy?4:0;
  s+=P(`M-74 ${-150+(panic?-10:0)}L-28 ${-150+bw+(panic?-10:0)}M28 ${-150+bw+(panic?-10:0)}L74 ${-150+(panic?-10:0)}`,'none','#2b1d1a',11);
  s+=G(0,-108,1,eyes(t,48,23,look,.7,panic?1.25:1));
  s+=P('M-4 -88Q12 -72 -6 -70','none','#8f5a35',6);
  s+=C(-78,-62,15,'#e86a5a88')+C(78,-62,15,'#e86a5a88');
  s+=G(0,-42,1,mouth(talk,happy?1.2:panic||sad?-.8:.8,30));
  if(panic||sad)for(let i=0;i<2;i++){const k=(t*1.3+i*.5)%1;s+=P(`M${i?140:-140} ${-170+k*70}q-13 22 0 30q13 -8 0 -30Z`,'#7fd0ff',INK,5,`opacity="${1-k}"`)}
  s+=R(-98,-14,196,46,23,RED,OUT)+P('M-50 -10L-42 26M0 -10L0 28M50 -10L42 26','none','#fff',9);
  return s+'</g></g>';
}
function chacha(t,o){
  const {talk=0,look=[-.6,-.2],lh=[-190,-190],rh=[190,-190],hop=0,wink=0}=o,br=Math.sin(t*2.1+1)*4,st='#e9c98d',sd='#cfa765',sway=Math.sin(t*1.7)*1.4+talk*1.2;
  let s=`<ellipse cx="0" cy="4" rx="150" ry="20" fill="#23233f33"/><g transform="translate(0 ${-hop}) rotate(${sway})">`;
  s+=P('M-50 -60L-52 -18M50 -60L52 -18','none',INK,44)+P('M-50 -60L-52 -18M50 -60L52 -18','none',sd,28);
  s+=P('M-112 4Q-116 -34 -66 -34Q-24 -34 -22 4Z','#5b3a29',INK,8)+P('M112 4Q116 -34 66 -34Q24 -34 22 4Z','#5b3a29',INK,8);
  s+=arm(-122,-225+br,lh[0],lh[1]+br,-40,st,38,'#fff');
  s+=P(`M-118 -52L-122 ${-300+br}L122 ${-300+br}L118 -52Z`,st,INK,8);
  for(const x of [-70,0,70])s+=R(x-20,-240,40,150,20,'#8a6a3d',`stroke="${INK}" stroke-width="6"`)+R(x-9,-226,18,122,9,YEL,`opacity="${.65+.3*Math.sin(t*2+x)}"`);
  s+=R(-130,-78,260,34,10,sd,OUT);
  s+=`<g transform="translate(0 ${br})">`+R(-152,-566,304,280,18,st,OUT)+R(-166,-302,332,34,10,sd,OUT)+R(-166,-586,332,36,10,sd,OUT);
  s+=P('M-140 -586L-84 -690L84 -690L140 -586Z','#3f8f78',INK,8)+R(-62,-742,124,54,8,st,OUT)+P('M-74 -742L0 -858L74 -742Z','#3f8f78',INK,8)+C(0,-868,15,YEL,OUT);
  s+=R(-26,-732,52,40,20,YEL,`stroke="${INK}" stroke-width="5"`);
  s+=C(0,-428,126,YEL,OUT)+C(0,-428,110,'#fffdf4',`stroke="${INK}" stroke-width="6"`);
  for(let i=0;i<12;i++){const a=i*Math.PI/6,r=i%3?100:96;s+=C(Math.sin(a)*r,-428-Math.cos(a)*r,i%3?4:7,INK)}
  s+=P(`M-66 ${-490-talk*5}Q-42 ${-508-talk*5} -20 ${-492-talk*5}M66 ${-490-talk*5}Q42 ${-508-talk*5} 20 ${-492-talk*5}`,'none','#fff',17)+P(`M-66 ${-490-talk*5}Q-42 ${-508-talk*5} -20 ${-492-talk*5}M66 ${-490-talk*5}Q42 ${-508-talk*5} 20 ${-492-talk*5}`,'none',INK,7);
  s+=G(0,-452,1,eyes(t,40,20,look,2.1))+P('M-14 -424Q0 -404 14 -424','#f0a07a',INK,6);
  s+=C(-78,-412,14,'#f58b7a99')+C(78,-412,14,'#f58b7a99');
  s+=G(0,-376,1,mouth(talk,1,24));
  const mv=talk*5;s+=P(`M0 ${-398-mv}Q-34 ${-416-mv} -62 ${-394-mv}Q-84 ${-380-mv} -92 ${-402-mv}Q-92 ${-360-mv} -54 ${-366-mv}Q-20 ${-370-mv} 0 ${-384-mv}Q20 ${-370-mv} 54 ${-366-mv}Q92 ${-360-mv} 92 ${-402-mv}Q84 ${-380-mv} 62 ${-394-mv}Q34 ${-416-mv} 0 ${-398-mv}Z`,'#fff',INK,6);
  s+='</g>'+arm(122,-225+br,rh[0],rh[1]+br,40,st,38,'#fff');
  return s+'</g>';
}
// ---------- world ----------
const SKY=[['#ffb36b','#ffe1a8'],['#6ec6ff','#d9f3ff'],['#8fd8b8','#e8fbe4'],['#a593f2','#e9e1ff'],['#ffc36a','#fff0c4'],['#f59bb0','#ffe6e4'],['#5b7be8','#cfe0ff'],['#6fd0d6','#e2fbf6'],['#8e9bb8','#dfe5f0'],['#ffb05c','#fff1b8']];
const hex=(a,b,k)=>'#'+[1,3,5].map(i=>Math.round(mix(parseInt(a.substr(i,2),16),parseInt(b.substr(i,2),16),k)).toString(16).padStart(2,'0')).join('');
function world(t,si,k){
  const a=SKY[Math.max(0,si-1)],b=SKY[si],c0=hex(a[0],b[0],k),c1=hex(a[1],b[1],k),px=(si-1+k)*420+t*6;
  let s=`<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c0}"/><stop offset=".75" stop-color="${c1}"/></linearGradient></defs>`+R(0,0,W,H,0,'url(#s)');
  for(let i=0;i<9;i++)s+=P(`M540 1050L${540+2200*Math.cos(i*Math.PI/4.5+t*.05)} ${1050+2200*Math.sin(i*Math.PI/4.5+t*.05)}L${540+2200*Math.cos(i*Math.PI/4.5+.33+t*.05)} ${1050+2200*Math.sin(i*Math.PI/4.5+.33+t*.05)}Z`,'#ffffff','none',0,'opacity=".12"');
  for(let i=0;i<4;i++){const x=((i*430-px*.25-t*10)%1720+1720)%1720-300,y=150+(i%2)*110;s+=G(x,y,.8+(i%3)*.2,C(0,0,46,'#fff')+C(52,-22,58,'#fff')+C(112,0,44,'#fff')+R(-40,-4,196,48,24,'#fff'),0,'opacity=".85"')}
  const far=hex(c0,'#3b4a7a',.35),mid=hex(c0,'#2c3866',.55);
  for(let i=0;i<12;i++){const x=((i*170-px*.35)%2040+2040)%2040-240,h=[210,330,180,270,390,230][i%6];s+=R(x,1330-h,150,h+60,i%6==4?60:8,far);if(i%6==1)s+=P(`M${x} ${1330-h}L${x+75} ${1230-h}L${x+150} ${1330-h}Z`,far,'none',0);for(let j=0;j<Math.floor(h/70);j++)s+=R(x+30,1350-h+j*66,26,34,4,'#fff','opacity=".25"')+R(x+92,1350-h+j*66,26,34,4,'#fff','opacity=".25"')}
  for(let i=0;i<7;i++){const x=((i*300-px*.7)%2100+2100)%2100-300;s+=R(x,1190,250,240,0,mid)+P(`M${x-16} 1190L${x+125} 1100L${x+266} 1190Z`,mid,'none',0)+R(x+34,1236,54,64,6,YEL,'opacity=".7"')+R(x+160,1236,54,64,6,YEL,'opacity=".7"')+R(x+190,1080,32,80,0,mid)}
  // bus
  const bx=((t*150+500)%2600)-700;s+=G(bx,1330,.78,R(-230,-250,460,250,34,'#d6342c',OUT)+[0,1,2,3].map(i=>R(-202+i*104,-224,88,66,10,'#cfeeff',`stroke="${INK}" stroke-width="5"`)+R(-202+i*104,-124,88,62,10,'#cfeeff',`stroke="${INK}" stroke-width="5"`)).join('')+R(-230,-148,460,16,0,'#fff')+[-130,130].map(x=>C(x,0,42,INK)+C(x,0,18,'#ccd')+P(`M${x} -14L${x} 14`,'none','#889',6,`transform="rotate(${t*300} ${x} 0)"`)).join(''));
  s+=R(0,1356,W,600,0,'#6fbf5f')+R(0,1356,W,14,0,'#58a44b')+R(0,1400,W,130,0,'#e6d3a8')+R(0,1400,W,8,0,'#cdb684');
  for(let i=0;i<9;i++){const x=((i*150-px*1.1)%1350+1350)%1350-100;s+=R(x,1404,6,122,0,'#cdb684')}
  for(let i=0;i<16;i++){const x=((i*137-px*1.1)%1500+1500)%1500-150,y=1690+(i*83)%200;s+=P(`M${x} ${y+26}L${x} ${y}`,'none','#4c9540',6)+(i%3?P(`M${x-14} ${y+4}L${x} ${y+26}L${x+14} ${y+4}`,'none','#4c9540',6):[0,1,2,3,4].map(j=>C(x+11*Math.cos(j*1.257),y+11*Math.sin(j*1.257),8,i%2?'#fff':'#ff9fb0')).join('')+C(x,y,7,YEL))}
  return s;
}
// ---------- information scenes (centre ~540,600) ----------
const person=(x,s,col,hair,extra='')=>G(x,0,s,P('M-60 130Q-66 20 0 20Q66 20 60 130Z',col,INK,8)+C(0,-36,58,'#d9a071',OUT)+hair+C(-20,-34,7,INK)+C(20,-34,7,INK)+P('M-16 -10Q0 4 16 -10','none',INK,6)+extra);
const label=(x,y,w,txt,f=INK,c='#fff',s=46)=>R(x-w/2,y-38,w,72,36,f)+T(x,y+15,s,txt,c);
const V=[
t=>{let s='';const k=back(t/.35+.25);s+=G(540,500,k*(1+.015*Math.sin(t*5)),P('M-10 150L-10 330M10 150L10 330','none',INK,22)+card(880,330,RED)+R(-416,-141,832,282,24,'none','stroke="#fff" stroke-width="6"')+T(0,-22,112,'LIFE IN THE UK','#fff')+T(0,98,112,'TEST ?!',YEL),-2+Math.sin(t*3)*1.2);
  for(let i=0;i<7;i++){const y=((i*300+t*330)%1150)-60;s+=G(90+i*150+Math.sin(t*2+i)*30,y+150,.7,R(-34,-44,68,88,6,'#fff',`stroke="${INK}" stroke-width="5"`)+T(0,22,60,'?',RED),t*60+i*50,'opacity=".9"')}
  return s},
t=>{const door=(x,c,a,b)=>G(x,0,1,R(-190,-250,380,500,24,'#fff',OUT)+R(-160,-222,320,470,14,c,OUT)+C(122,20,16,YEL,OUT)+R(-140,-180,280,150,16,CREAM,`stroke="${INK}" stroke-width="6"`)+T(0,-112,a.length>9?46:54,a)+T(0,-58,a.length>9?44:46,b));
  let s=pop(t,at(3,.08),300,600,door(0,BLU,'Settlement','(ILR)'))+pop(t,at(3,.33),780,600,door(0,'#7a4bc2','British','citizenship'));
  s+=pop(t,at(3,.62),540,720,R(-240,-70,480,140,30,YEL,OUT)+T(0,26,76,'TEST PASS')+G(230,-60,1,tick()),-4);
  return s},
t=>{const c=(t0,x,p,l,ok,sub)=>pop(t,t0,x,600,card(306,500)+G(0,-90,1,p)+label(0,108,250,l,INK,'#fff',44)+T(0,194,40,sub,ok?GRN:RED)+G(128,-226,1,ok?tick():cross()));
  const kid=person(0,.9,'#ff8f5a',P('M-58 -44Q-50 -108 0 -104Q50 -108 58 -44Q20 -72 -58 -44Z','#3a2418',INK,7)),ad=person(0,1.1,BLU,P('M-60 -30Q-76 -112 0 -108Q76 -112 60 -30Q44 -72 0 -70Q-44 -72 -60 -30Z','#2b1d1a',INK,7)),old=person(0,1.05,'#7a4bc2',P('M-60 -30Q-88 -60 -50 -84Q0 -110 50 -84Q88 -60 60 -30Q50 -70 0 -76Q-50 -70 -60 -30Z','#eee',INK,7),C(-20,-34,17,'none',`stroke="${INK}" stroke-width="5"`)+C(20,-34,17,'none',`stroke="${INK}" stroke-width="5"`));
  return T(540,322,64,'Test kisko dena hai?',INK)+c(at(4,.05),200,kid,'18 se kam',0,'Test nahi')+c(at(4,.4),880,old,'65 +',0,'Test nahi')+c(at(4,-.05),540,ad,'18 – 64',1,'Test dena hai')+pop(t,at(4,.7),540,930,label(0,0,900,'Medical condition? Exemption form / doctor letter',INK,'#fff',38))},
t=>{const a=cl((t-at(6))/(at(6,.42)-at(6))),n=Math.round(45*ease(a)),p6=at(6,.42),g=cl((t-at(6,.68))/(at(6,.95)-at(6,.68)));let s='';
  if(t<at(6)){return G(540,590,back((t-TL.scenes[3])/.4),card(420,480)+[0,1,2,3].map(i=>C(-130,-130+i*90,18,'none',`stroke="${INK}" stroke-width="7"`)+R(-90,-142+i*90,220,24,12,'#c9c2b0')).join('')+T(150,-160,190,'?',RED,`transform="rotate(${Math.sin(t*6)*10} 150 -220)"`),-4)}
  const an=n/60*Math.PI*2-Math.PI/2,r=104,big=n>30?1:0;
  s+=pop(t,at(6,.0),300,500,card(440,420)+T(0,40,230,'24',BLU)+T(0,150,70,'sawaal'));
  s+=pop(t,at(6,.2),780,500,card(440,420)+C(0,-50,122,'#fff',OUT)+(n?P(`M0 -50L0 ${-50-r}A${r} ${r} 0 ${big} 1 ${r*Math.cos(an)} ${-50+r*Math.sin(an)}Z`,YEL,'none',0):'')+T(0,-12,110,n)+T(0,152,70,'minute'));
  if(t>p6){let d='';for(let i=0;i<24;i++){const on=i<Math.round(g*18);d+=C(-385+(i%12)*70,-10+Math.floor(i/12)*72,26,on?GRN:'#fff',`stroke="${INK}" stroke-width="6"`)+(on?P(`M${-397+(i%12)*70} ${-9+Math.floor(i/12)*72}l8 9l15 -18`,'none','#fff',6):'')}
    s+=pop(t,p6,540,850,card(900,250)+T(0,-56,58,`Pass = 75% = ${Math.round(g*18)} / 24 sahi`)+G(0,0,1,d))}
  return s},
t=>{let s='';const f=at(8),sp=Math.cos(Math.max(0,1-(t-f)/.9)*9);
  if(t<f)return pop(t,TL.scenes[4]+.1,540,590,P('M-160 -80Q-160 -120 -120 -120L120 -120Q160 -120 160 -80L160 100Q160 140 120 140L-120 140Q-160 140 -160 100Z','#8b5a3c',INK,9)+R(60,-30,120,80,20,'#a8714f',OUT)+C(95,10,12,YEL,OUT)+T(-50,50,140,'?','#fff'),Math.sin(t*5)*4);
  s+=G(225,480,back((t-f)/.35),`<g transform="scale(${Math.max(.08,Math.abs(sp))} 1)">`+C(0,0,150,YEL,OUT)+C(0,0,122,'#ffdc7a',`stroke="${INK}" stroke-width="6"`)+T(0,52,144,'£50')+'</g>');
  s+=pop(t,at(8,.68),225,790,R(-140,-120,280,250,26,'#fff',OUT)+P('M-140 -50L-140 -94Q-140 -120 -114 -120L114 -120Q140 -120 140 -94L140 -50Z',RED,INK,8)+T(0,-66,44,'kam se kam','#fff')+T(0,46,100,'3 din')+T(0,102,48,'pehle'));
  s+=pop(t,at(8,.3),715,640,card(640,560,'#fff')+P('M-320 -200L-320 -244Q-320 -280 -284 -280L284 -280Q320 -280 320 -244L320 -200Z','#d8def0',INK,8)+C(-276,-240,13,RED)+C(-236,-240,13,YEL)+C(-196,-240,13,GRN)+R(-286,-176,572,80,40,'#eef1fa',`stroke="${INK}" stroke-width="6"`)+T(0,-123,40,'gov.uk/life-in-the-uk-test',BLU)+T(0,-30,50,'Life in the UK Test')+T(0,28,40,'Official booking yahin','#666a88')+G(0,120,1+.05*Math.sin(t*7),R(-170,-50,340,100,24,GRN,OUT)+T(0,20,60,'Book now','#fff'))+G(110+Math.sin(t*2)*10,165+Math.sin(t*7)*6,1,P('M0 0L0 70L18 54L32 84L48 76L34 48L58 46Z','#fff',INK,6)));
  s+=pop(t,at(8,.8),715,960,R(-310,-38,620,76,38,INK)+T(0,13,35,'eVisa hai? Share code se book karo','#fff'));
  return s},
t=>{const o=ease((t-at(10,.12))/.6);let s=G(540,610,back((t-TL.scenes[5])/.4),
  R(-290*o-150*(1-o)+12,-216,(580*o+300*(1-o)),464,20,'#23233f33')
  +(o>.02?R(0,-222,280,444,14,'#fff',OUT)+[0,1,2,3,4].map((i)=>{const n=['Values','History','Traditions','Govt & law','Modern society'][i];return t>at(10,.5)+i*.22?C(36,-164+i*82,13,[RED,YEL,GRN,BLU,'#7a4bc2'][i])+`<text x="62" y="${-151+i*82}" font-size="${n.length>12?30:36}" fill="${INK}">${n}</text>`:''}).join(''):'')
  +`<g transform="translate(${-150*(1-o)} 0) scale(${1} 1)">`+R(o>.5?-280:0,-222,o>.5?280:300,444,14,BLU,OUT)+G(o>.5?-140:150,0,1,R(-114,-196,228,392,10,'none','stroke="#fff" stroke-width="5"')+T(0,-110,42,'OFFICIAL',YEL)+T(0,-36,60,'Guide','#fff')+T(0,24,46,'for New','#fff')+T(0,78,46,'Residents','#fff')+G(0,140,.6,C(0,0,44,'#fff')+T(0,24,68,'i',BLU)))+'</g>');
  s+=pop(t,at(10,.62),540,930,label(0,0,760,'Book • eBook • Audio • Official app',INK,'#fff',42));return s},
t=>{const q2=t>=at(13,.45),q=q2?14:12,t0=q2?at(13,.45):TL.scenes[6]+.1,ans=t>at(q,q==12?.55:.2),cor=q2?2:1;
  const txt=q2?'Magna Carta kis saal?':'Wales ki capital?',op=q2?['1066','1485','1215','1945']:['Swansea','Cardiff','Edinburgh','Belfast'];
  let s=G(540,620,back((t-t0)/.4),card(940,620)+R(-470,-310,940,150,36,INK)+T(0,-208,78,txt,'#fff')
   +op.map((x,i)=>{const X=i%2?222:-222,Y=-60+Math.floor(i/2)*170,on=ans&&i==cor;return G(X,Y,on?1.06+.03*Math.sin(t*12):1,R(-205,-66,410,132,30,on?GRN:'#fff',OUT)+C(-150,0,38,on?'#fff':YEL,`stroke="${INK}" stroke-width="6"`)+T(-150,17,48,'ABCD'[i],INK)+T(42,20,58,x,on?'#fff':INK),0,ans&&i!=cor?'opacity=".45"':'')}).join('')
   +T(0,268,42,'Practice sawaal: aap bhi socho!','#666a88'));
  const w=at(q)-1.15;if(t>w&&!ans)s+=pop(t,w,930,900,C(0,0,80,RED,OUT)+T(0,38,110,Math.max(1,3-Math.floor((t-w)/.42)),'#fff'));
  return s},
t=>{const id=(gray,l)=>card(430,300,gray?'#d5d5d5':'#dff1ff')+R(-190,-100,140,170,14,gray?'#aaa':'#9fd0f5',`stroke="${INK}" stroke-width="6"`)+G(-120,-6,.62,person(0,1,gray?'#777':'#f2a51f',P('M-60 -30Q-76 -112 0 -108Q76 -112 60 -30Q44 -72 0 -70Q-44 -72 -60 -30Z','#2b1d1a',INK,7)))+T(80,-60,50,'RAJU')+R(0,-30,160,20,10,'#8a93ad')+R(0,8,120,20,10,'#8a93ad')+R(0,46,150,20,10,'#8a93ad')+(gray?T(0,30,84,'COPY','#23233f88','transform="rotate(-18)"'):'');
  return pop(t,at(15,.13),300,480,id(0))+pop(t,at(15,.3),300,700,G(170,-210,1.1,tick())+label(0,10,420,'Original ID',GRN,'#fff',52))+pop(t,at(15,.55),300,805,T(0,0,46,'wahi, jisse book kiya'))
   +pop(t,at(15,.68),780,480,id(1),3)+pop(t,at(15,.78),780,700,G(170,-210,1.1,cross())+label(0,10,420,'Photocopy',RED,'#fff',52))+pop(t,at(15,.82),780,805,T(0,0,46,'screenshot bhi nahi'))},
t=>{let s=pop(t,TL.scenes[8]+.1,300,560,card(400,480)+[0,1,2,3].map(i=>R(-130,-160+i*74,260,24,12,'#c9c2b0')).join('')+(t>at(16,.35)?G(0,30,mix(2,1,ease((t-at(16,.35))/.15)),R(-160,-64,320,128,18,'#fff0',`stroke="${RED}" stroke-width="12"`)+T(0,38,112,'FAIL',RED),-14):''));
  s+=pop(t,at(17,.05),780,540,G(0,0,1,P('M120 -70A140 140 0 1 0 140 20','none',INK,46)+P('M120 -70A140 140 0 1 0 140 20','none',GRN,30)+P('M150 -140L138 -44L46 -78Z',GRN,INK,8),0,`style="rotate:${0}deg"`)+T(0,-4,56,'Dobara')+T(0,52,56,'do'));
  for(let i=0;i<3;i++)s+=pop(t,at(17,.58)+i*.22,600+i*180,850,C(0,0,72,YEL,OUT)+T(0,24,66,'£50'));
  if(t>at(17,.55))s+=pop(t,at(17,.55),285,860,label(0,0,390,'Har baar fees',INK,'#fff',52));return s},
t=>{const it=[['24 sawaal, 45 minute',BLU],['Pass: 18 / 24 sahi (75%)',GRN],['Fees £50, 3 din pehle book',RED],['Sirf GOV.UK se booking','#7a4bc2'],['Wahi original ID laao','#e08a00']];
  let s=G(540,600,back((t-TL.scenes[9])/.4),card(900,640)+T(0,-226,78,'Yaad rakho!')+it.map((x,i)=>pop(t,TL.scenes[9]+.35+i*.2,0,-138+i*84,G(-376,0,.66,C(0,0,44,x[1],OUT)+P('M-20 2L-5 18L22 -16','none','#fff',12))+`<text x="-324" y="17" font-size="54" fill="${INK}">${x[0]}</text>`)).join('')+T(0,290,34,'Source: GOV.UK (24 Dec 2026 ko check kiya)','#666a88'));
  s+=pop(t,at(19,.05),540,985,G(-215,0,1+.04*Math.sin(t*8),R(-195,-50,390,100,50,RED,OUT)+T(20,20,60,'SAVE','#fff')+P('M-120 -26L-120 26L-98 8L-76 26L-76 -26Z','#fff','#fff',4))+(t>at(19,.4)?G(215,0,1+.04*Math.sin(t*8+2),R(-195,-50,390,100,50,BLU,OUT)+T(26,20,60,'SHARE','#fff')+P('M-130 24L-74 0L-130 -24L-118 0Z','#fff','#fff',4)):''));
  for(let i=0;i<46;i++){const u=t-TL.scenes[9]-(i%5)*.12;if(u>0){const y=-60+u*(330+i*37%240);if(y<1900)s+=R((i*157)%W+Math.sin(u*3+i)*40,y,20,32,4,[RED,YEL,GRN,BLU,'#fff'][i%5],`transform="rotate(${u*200+i*40} ${(i*157)%W} ${y})"`)}}
  return s}];
// ---------- captions ----------
function caption(t){
  let ch,l;for(l of TL.lines){if(t<l.t0-.05)break;if(t<l.t1+.35)for(const c of l.caps)if(t>=c[0][1]-.05)ch=[c,l]}
  if(!ch)return'';const [c,ln]=ch,sz=74,ctx=caption.c||(caption.c=document.createElement('canvas').getContext('2d'));ctx.font=`800 ${sz}px B`;
  const rows=[[]];let w=0;const wd=c.map(x=>ctx.measureText(x[0]).width+22),tot=wd.reduce((a,b)=>a+b),max=tot>960?Math.max(tot*.56,480):960;
  c.forEach((x,i)=>{if(w+wd[i]>max&&rows.length<2){rows.push([]);w=0}rows[rows.length-1].push(i);w+=wd[i]});
  const k=back((t-c[0][1]+.05)/.18+.35);let s='';
  rows.forEach((r,j)=>{let x=-r.reduce((a,i)=>a+wd[i],0)/2;const y=(j-(rows.length-1)/2)*82+24;
    r.forEach(i=>{const on=t>=c[i][1]-.04,up=/[A-Z0-9]{2,}|%/.test(c[i][0]),f=!on?'#ffffffcc':up?YEL:'#fff';s+=`<text x="${x+11}" y="${y}" font-size="${sz}" fill="${f}" stroke="${INK}" stroke-width="16" stroke-linejoin="round" paint-order="stroke">${c[i][0]}</text>`;x+=wd[i]})});
  return G(540,1572,k,s);
}
function talkOf(t,who){for(const l of TL.lines)if(l.s==who&&t>=l.t0&&t<l.t1){const f=(t-l.t0)*30,i=Math.floor(f);return cl(mix(l.env[i]||0,l.env[i+1]||0,f-i)*.95)}return 0}
function frame(t){
  let si=0;TL.scenes.forEach((s,i)=>{if(t>=s)si=i});const k=si?ease((t-TL.scenes[si])/.7):1;
  const tr=talkOf(t,'R'),tc=talkOf(t,'C'),tw=Math.sin(t*9),cIn=ease((t-at(2)+.25)/.45);
  // Raju
  const r={talk:tr,mood:'ok',lh:[-138,-180],rh:[138,-180]};
  if(t<at(2))Object.assign(r,{mood:'panic',lh:[-128,-452+tw*8],rh:[128,-452-tw*8],look:[Math.sin(t*5),-.3]});
  else if(tr>0||[5,7,9].some(n=>t>at(n)&&t<at(n,1)))r.rh=[180,-330+tw*10];
  if(t>at(11)&&t<at(14,1.2)){r.look=[0,-.9];r.rh=t<at(12,.5)||(t>at(13)&&t<at(14,.15))?[70,-345]:[170,-560]}
  if((t>at(12,.5)&&t<at(13,.4))||(t>at(14,.15)&&t<at(15,.15))||si==9)Object.assign(r,{mood:'happy',hop:Math.abs(Math.sin(t*7))*42,lh:[-170,-560],rh:[170,-560]});
  if(si==9&&t>at(19))Object.assign(r,{hop:0,lh:[-138,-180],rh:[175,-520+tw*22]});
  if(si==8)Object.assign(r,{mood:'sad',look:[.4,.5],lh:[-128,-440],rh:[138,-180]});
  if(si==7&&t>at(15,.13))r.rh=[165,-400];
  // Chacha
  const c={talk:tc,lh:[-178,-170],rh:[178,-170]};
  if(tc>0||TL.lines.some(l=>l.s=='C'&&t>=l.t0&&t<l.t1)){const g=Math.floor(t/1.5)%3;const e=Math.sin(t*4.5)*18;c.lh=g==1?[-205,-330+e]:[-215,-430+e];c.rh=g==2?[215,-430-e]:[178,-170]}
  if(si==9)Object.assign(c,{rh:[215,-440+tw*24],look:[0,0]});if(t<at(3))c.lh=[-215,-430+tw*26];
  if(tr>0)c.look=[-1,.2];
  const out=si?1-cl((t-TL.scenes[si])/.22):0;
  const h=ease((t-at(2)+.35)/.6),rx=mix(540,270,h),rs=mix(1.12,.72,h),ry=1470;
  let s=world(t,si,k);
  if(out>0)s+=G(540,600,out,G(-540,-700,1,V[si-1](TL.scenes[si]-.001)),0,`opacity="${out}"`);
  s+=G(0,-100,1,V[si](t))+G(mix(1400,810,back(cIn)),1474,.6,chacha(t,c))+G(rx,ry,rs,raju(t,r))+caption(t);
  const zoom=1+.05*Math.exp(-Math.max(0,t)*4);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><g transform="translate(540 960) scale(${zoom}) translate(-540 -960)">${s}</g>`+R(0,H-12,W*cl(t/TL.D),12,0,RED)+'</svg>';
}
const draw=t=>{document.getElementById('r').innerHTML=frame(t)};
if(!location.hash)(function f(a){draw((a/1000)%TL.D);requestAnimationFrame(f)})(0);
