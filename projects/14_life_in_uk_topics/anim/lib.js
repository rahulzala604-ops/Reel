// Deterministic 2D animation: draw(t) paints the whole frame for time t (seconds).
const WIDE=!!TOPIC.wide,W=WIDE?1920:1080,H=WIDE?1080:1920,INK='#23233f',CREAM='#fff8e7',RED='#e8453c',GRN='#27a561',YEL='#ffc83d',BLU='#2f6fde';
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
const label=(x,y,w,txt,f=INK,c='#fff',s=46)=>{const h=s>64?s*1.2:72;return R(x-w/2,y-h/2-2,w,h,h/2,f)+T(x,y+(s>64?s*.31:15),s,txt,c)};
