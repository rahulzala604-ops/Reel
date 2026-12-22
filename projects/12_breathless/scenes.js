// Paper-collage lyric reel on a 1080x1920 canvas. draw(t) paints the frame at t seconds.
const W=1080,H=1920,cv=document.getElementById('c'),g=cv.getContext('2d',{willReadFrequently:true}),TAU=Math.PI*2,I={},CREAM='#faf6ec';
let END=28.5;const BEAT=.5109,B0=.023;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k,ease=x=>{x=cl(x);return x*x*(3-2*x)},out=x=>1-Math.pow(1-cl(x),3);
const pop=x=>{x=cl(x);return x===0?0:1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2)};
const rnd=n=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)},st=t=>Math.floor(t*12)/12;// 12 fps stop-motion clock
const pulse=t=>Math.exp(-(((t-B0)%BEAT+BEAT)%BEAT)*7);
async function init(src){await Promise.all(Object.entries(src).map(async([k,u])=>{const i=new Image();i.src=u;await i.decode();I[k]=i}));}
function at(x,y,f,s=1,r=0,sy=s){g.save();g.translate(x,y);g.rotate(r);g.scale(s,sy);f();g.restore()}
function shadow(b=18,o=10,a=.35){g.shadowColor=`rgba(25,12,25,${a})`;g.shadowBlur=b;g.shadowOffsetX=o*.6;g.shadowOffsetY=o}
const nosh=()=>{g.shadowColor='transparent';g.shadowBlur=g.shadowOffsetX=g.shadowOffsetY=0};
function fillp(p,c,sh=0){g.save();if(sh)shadow(sh);g.fillStyle=c;g.fill(p);g.restore()}
// sticker: x,y = anchor (bottom centre by default), h = height in px
function stk(n,x,y,h,k=1,r=0,ay=1){if(k<=0)return;const i=I['s_'+n],w=h*i.width/i.height;at(x,y,()=>g.drawImage(i,-w/2,-h*ay,w,h),k,r)}
const sway=(t,n,a=.018)=>Math.sin(st(t)*2.4+n)*a;
function torn(w,h,seed,j=9){const p=new Path2D(),P=[],n=Math.max(4,Math.round(w/26)),m=Math.max(4,Math.round(h/26)),o=i=>(rnd(seed+i*1.37)-.5)*2*j;
  for(let i=0;i<n;i++)P.push([-w/2+w*i/n,-h/2+o(i)]);for(let i=0;i<m;i++)P.push([w/2+o(i+90),-h/2+h*i/m]);
  for(let i=0;i<n;i++)P.push([w/2-w*i/n,h/2+o(i+200)]);for(let i=0;i<m;i++)P.push([-w/2+o(i+300),h/2-h*i/m]);
  P.forEach((q,i)=>i?p.lineTo(...q):p.moveTo(...q));p.closePath();return p}
// torn photo card. c = crop [x,y,w] in photo pixels, height follows the card
function card(n,x,y,w,h,r=0,k=1,c=[0,0,768],seed=1){if(k<=0)return;at(x,y,()=>{fillp(torn(w+34,h+34,seed+5,11),CREAM,26);g.save();g.clip(torn(w,h,seed,9));const i=I['p_'+n],s=w/c[2];
  g.drawImage(i,-w/2-c[0]*s,-h/2-c[1]*s,i.width*s,i.height*s);g.restore()},k,r)}
function full(n,z=1,cx=.5,cy=.5,a=1){const i=I['p_'+n],s=Math.max(W/i.width,H/i.height)*z,w=i.width*s,h=i.height*s;g.save();g.globalAlpha*=a;g.drawImage(i,(W-w)*cx,(H-h)*cy,w,h);g.restore()}
function bg(c1,c2){const q=g.createLinearGradient(0,0,0,H);q.addColorStop(0,c1);q.addColorStop(1,c2||c1);g.fillStyle=q;g.fillRect(0,0,W,H)}
function layer(y,c,seed,amp=26,wave=0,ph=0,dx=0){// torn paper hill/wave with a white lip
  const mk=o=>{const p=new Path2D();p.moveTo(-60,H+80);for(let x=-60;x<=W+60;x+=18){const X=x+dx;p.lineTo(x,y+o+Math.sin(X*.0065+ph)*amp+Math.sin(X*.017+seed+ph*.6)*amp*.35+(rnd(seed+Math.round(X/18)*2.1)-.5)*9)}p.lineTo(W+60,H+80);p.closePath();return p};
  fillp(mk(-11),CREAM,24);fillp(mk(0),c)}
function rays(x,y,c,n,rot,a=.5){g.save();g.globalAlpha*=a;g.fillStyle=c;for(let i=0;i<n;i++){const b=rot+i*TAU/n;g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(b)*2400,y+Math.sin(b)*2400);g.lineTo(x+Math.cos(b+TAU/n/2)*2400,y+Math.sin(b+TAU/n/2)*2400);g.fill()}g.restore()}
// ---- paper props, all with the same white cut border
function paper(path,c,s=1,b=16){g.save();shadow(14);g.lineJoin='round';g.lineWidth=b;g.strokeStyle=CREAM;g.stroke(path);nosh();g.fillStyle=c;g.fill(path);g.restore()}
const HEART=new Path2D('M0 78 C-120 -10 -92 -92 -42 -90 C-16 -88 -4 -68 0 -52 C4 -68 16 -88 42 -90 C92 -92 120 -10 0 78 Z');
const STAR=(()=>{const p=new Path2D();for(let i=0;i<10;i++){const r=i%2?38:90,a=-Math.PI/2+i*TAU/10;p[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}p.closePath();return p})();
const NOTE=new Path2D('M-18 70 C-60 60 -78 100 -48 116 C-18 126 6 104 6 78 L6 -50 L74 -68 L74 44 C36 34 16 72 44 90 C74 102 98 78 98 52 L98 -120 L-18 -88 Z');
const heart=(x,y,s,r=0,c='#d9243f')=>at(x,y,()=>paper(HEART,c),s,r),star=(x,y,s,r=0,c='#ffcf4a')=>at(x,y,()=>paper(STAR,c,1,20),s,r),note=(x,y,s,r=0,c='#7c1f3c')=>at(x,y,()=>paper(NOTE,c),s,r);
function flower(x,y,s,r,c,mid,n=12){if(s<=0)return;at(x,y,()=>{const p=new Path2D();for(let i=0;i<n;i++){const e=new Path2D();e.ellipse(0,-66,19*12/n,44,0,0,TAU);p.addPath(e,new DOMMatrix().rotate(i*360/n))}
  paper(p,c);const m=new Path2D();m.arc(0,0,32,0,TAU);fillp(m,mid,6)},s,r)}
function rose(x,y,s,r=0,c='#c81e3a'){if(s<=0)return;at(x,y,()=>{const p=new Path2D();for(let i=0;i<6;i++){const a=i*TAU/6;p.moveTo(Math.cos(a)*48+48,Math.sin(a)*48);p.arc(Math.cos(a)*48,Math.sin(a)*48,48,0,TAU)}paper(p,c);
  g.strokeStyle='#7d1026';g.lineWidth=7;g.lineCap='round';g.beginPath();for(let a=0;a<15;a+=.25){const R=5+a*4.6;g.lineTo(Math.cos(a)*R,Math.sin(a)*R)}g.stroke()},s,r)}
function cloud(x,y,s,c='#fff'){at(x,y,()=>{const p=new Path2D();for(const[a,b,r]of[[-190,10,80],[-90,-45,105],[40,-70,125],[165,-20,95],[240,25,65]]){p.moveTo(a+r,b);p.arc(a,b,r,0,TAU)}p.rect(-200,0,440,88);paper(p,c,1,18)},s)}
function diya(x,y,s,t,k){if(s<=0)return;at(x,y,()=>{const f=1+Math.sin(t*17+x)*.08;if(k>0){const q=g.createRadialGradient(0,-60,5,0,-60,210);q.addColorStop(0,'rgba(255,205,90,.75)');q.addColorStop(1,'rgba(255,170,40,0)');g.fillStyle=q;g.fillRect(-210,-270,420,420);
  at(0,-18,()=>{fillp(new Path2D('M0 0 C-34 -30 -16 -66 0 -100 C16 -66 34 -30 0 0'),'#ff9c1f');fillp(new Path2D('M0 -4 C-15 -22 -8 -40 0 -60 C8 -40 15 -22 0 -4'),'#fff0a8')},k,0,k*f)}
  paper(new Path2D('M-90 -22 L90 -22 C80 50 40 66 0 66 C-40 66 -80 50 -90 -22 Z'),'#b9502a');g.strokeStyle='#ffd36b';g.lineWidth=6;g.setLineDash([2,16]);g.lineCap='round';g.beginPath();g.moveTo(-68,6);g.lineTo(72,6);g.stroke();g.setLineDash([])},s)}
function stars(t,n,y1,seed=0){for(let i=0;i<n;i++){const x=rnd(i+seed)*W,y=rnd(i*3.3+seed+7)*y1,a=.45+.55*Math.sin(t*3+i*2.3);g.globalAlpha=.35+.6*Math.abs(a);g.fillStyle='#fff3c9';g.beginPath();g.arc(x,y,1.5+rnd(i+50)*3.5,0,TAU);g.fill()}g.globalAlpha=1}
function petals(t,n,c=['#e0475f','#f07f93','#c81e3a']){const T=st(t);for(let i=0;i<n;i++){const x=(rnd(i)*W+Math.sin(T*1.6+i)*60+T*40)%(W+80)-40,y=(rnd(i+40)*H+T*(150+rnd(i)*140))%(H+80)-40;at(x,y,()=>{const p=new Path2D('M0 -20 C22 -14 18 18 0 24 C-18 18 -22 -14 0 -20');fillp(p,c[i%c.length],5)},.8+rnd(i+9)*.6,T*2+i)}}
function damask(c){g.save();g.globalAlpha=.22;for(let r=0;r<9;r++)for(let q=0;q<5;q++)at(q*270+(r%2)*135-30,r*230+60,()=>{g.fillStyle=c;for(let i=0;i<8;i++){g.save();g.rotate(i*TAU/8);g.beginPath();g.ellipse(0,-52,14,40,0,0,TAU);g.fill();g.restore()}g.beginPath();g.arc(0,0,14,0,TAU);g.fill()},1);g.restore()}

// ---- scenes: [start, draw(t, u = seconds since start)]
const EYES=[['eyes',[215,395,330]],['shades',[205,420,440]],['hair',[200,300,330]],['fairy',[290,355,195]],['jhumka',[170,300,330]],['lantern',[205,390,330]],['garden',[270,455,250]],['laugh',[330,370,260]]];
const S=[
[0,(t,u)=>{bg('#f3c9a8','#e58f86');rays(540,900,'#fbe3bd',22,st(t)*.12,.55);// hothon pe nagmein / aankhon mein sapne
  for(let i=0;i<4;i++)rose([70,1010,120,985][i],[330,250,1290,1180][i],.95+pulse(t)*.08,i+st(t)*.2,i%2?'#e2607a':'#c81e3a');
  stk('jhumka',540,1700,1330,mix(1.02,1.08,u/2)+pulse(t)*.012,sway(t,0,.012));
  for(let i=0;i<5;i++){const k=(u*.75+i*.2)%1;g.globalAlpha=cl(k*8)*cl((1-k)*4);note(mix(430,[190,860,120,930,300][i],out(k)),mix(1010,[420,330,700,640,230][i],k),.62,Math.sin(st(t)*5+i)*.3,['#7c1f3c','#1f6f78','#d9243f'][i%3]);g.globalAlpha=1}
  layer(1610,'#8d2f4c',4);if(u>1.02){const k=pop((u-1.02)/.3);card('eyes',540,690,900,300,-.05,k,[205,425,350],3);star(150,560,.7*k,st(t));star(945,840,.8*k,-st(t),'#ff9fb0')}}],
[2.07,(t,u)=>{bg('#5a2338','#2c1327');damask('#ffb3a0');// sapno mein beete hue / saare woh lamhe: photos slapped on a pile, one per half beat
  const P=[['daisy',[60,340,680]],['book',[30,420,720]],['lake',[70,300,690]],['garden',[130,360,520]],['sky',[40,330,700]],['rose',[190,240,560]],['stars',[120,440,560]],['lantern',[40,170,690]]];
  P.forEach(([n,c],i)=>{const v=u-i*BEAT/2;if(v<0)return;const k=out(v/.14);card(n,540+(rnd(i+3)-.5)*170,800+(rnd(i+8)-.5)*190,760,860,(rnd(i+21)-.5)*.34,mix(1.45,1,k),c,i*7+2)})}],
[4.11,(t,u)=>{bg('#2b3f73','#e59a62');stars(t,40,700);// jab koi aaya tha / nazron pe chaaya / dil mein samaaya
  card('streetbg',540,760,1000,1250,.015,1,[0,150,768],9);layer(1390,'#6b3f33',3);layer(1530,'#4b2a2b',8);
  const k=out(u/.95);if(u<1.25)stk('street',mix(1350,560,k),1560-Math.abs(Math.sin(st(t)*9))*16*(1-k),1130,1+pulse(t)*.012,sway(t,1)+(1-k)*.05);
  if(u>1.08){const q=pop((u-1.08)/.32);stk('shades',540,1980,1330,q,sway(t,2,.014));}
  if(u>2.12){for(let i=0;i<9;i++){const q=pop((u-2.12-i*.06)/.28);heart([150,930,250,850,95,1000,540,110,980][i],[420,380,215,190,800,760,150,1240,1250][i],(.7+rnd(i)*.7)*q*(1+pulse(t)*.16),(rnd(i+4)-.5)*.7,i%3?'#d9243f':'#ff7d92')}}}],
[7.2,(t,u)=>{bg('#0f5560','#0a3640');damask('#6fc0b8');// kaise main bataun tumhe / kaise usse paaya tha
  layer(1420,'#1c7a6d',5);const k=pop(u/.35),e=ease((u-1.02)/.3),X=mix(560,330,e),h=mix(1060,860,e);stk('rose',X,1600,h,k,sway(t,1));at(X-h*.262,1600-h*.51,()=>{g.lineCap='round';g.lineWidth=20;g.strokeStyle=CREAM;g.beginPath();g.moveTo(0,-70);g.lineTo(6,75);g.stroke();g.lineWidth=10;g.strokeStyle='#3f7d3a';g.stroke();rose(0,-110,.8,st(t)*.2)},k*h/1060,-.15);
  layer(1560,'#0d4a48',12);for(let i=0;i<7;i++)rose(60+i*165,1600+(i%2)*60,.85,i,i%2?'#e2607a':'#c81e3a');
  if(u<1.05)for(let i=0;i<3;i++){const q=pop((u-.25-i*.2)/.25);if(q>0)at([230,860,560][i],[420,470,250][i],()=>{g.font='230px Yatra';g.textAlign='center';g.lineJoin='round';shadow(12);g.lineWidth=30;g.strokeStyle=CREAM;g.strokeText('?',0,70);nosh();g.fillStyle=['#ffcf4a','#ff7d92','#ffcf4a'][i];g.fillText('?',0,70)},q,Math.sin(st(t)*6+i)*.18)}
  else{const q=pop((u-1.05)/.3);card('window',745,620,560,720,.045,q,[235,330,360],4);heart(470,300,.95*q*(1+pulse(t)*.15),-.2);heart(980,1040,.7*q*(1+pulse(t)*.15),.25,'#ff7d92')}}],
[9.32,(t,u)=>{bg('#f08a86','#7d2b52');rays(560,760,'#ffb79a',26,-st(t)*.14,.5);// pyaare se chehre pe / bikhri jo zulfein
  g.lineCap='round';for(let i=0;i<16;i++){const y=330+i*66,a=cl((u-1.05-i*.02)/.5);if(a<=0)continue;g.beginPath();for(let x=0;x<=24*a;x++)g.lineTo(560+x*26,y+Math.sin(x*.32-st(t)*5+i*.5)*(16+x*1.7));g.strokeStyle='#1d1320';g.lineWidth=15-(i%4)*2;g.stroke()}
  stk('hair',mix(1500,590,out(u/.4)),1800,1500,1+pulse(t)*.012,sway(t,0,.013));
  layer(1650,'#5a1f42',7);for(let i=0;i<6;i++)flower([110,960,150,1000,80,930][i],[300,230,760,1010,1180,1290][i],pop((u-.3-i*.09)/.3)*.85,st(t)*.5+i,'#fff',i%2?'#f5a623':'#ffcf4a')}],
[11.26,(t,u)=>{const i=Math.min(3,Math.floor(u/(BEAT/2))),c=EYES[[0,1,3,2][i]],v=u-i*BEAT/2;bg(['#e58f86','#12545e','#3c2a66','#f0b45a'][i]);damask('#fff4dd');// toh aisa lagta tha jaise
  card(c[0],540,790,980,820,[-.04,.05,-.03,.04][i],mix(1.12,1,out(v/.12)),c[1],i*11+1)}],
[12.3,(t,u)=>{full('dawnbg',1.12-u*.05,.5,.4);// kohre ke peechhe
  stk('dawn',540,1560,980,1+u*.05,0);const a=1-ease((u-.15)/1);
  for(let i=0;i<8;i++)cloud(540+(i%2?1:-1)*mix(120+(i%4)*110,900,ease((u-.2)/.85)),760+i*110-(i%3)*70,1.35,['#ffffff','#fdeee6','#f3e7f0'][i%3]);
  g.save();g.globalAlpha=.55*a;g.fillStyle='#fff';g.fillRect(0,0,W,H);g.restore()}],
[13.32,(t,u)=>{bg('#8fd0f0','#e8f7ff');rays(860,300,'#fff6cf',18,st(t)*.1,.55);// ek os mein dhula hua / phool khila hai / jaise baadal mein
  cloud(200+u*30,330,.8);cloud(900-u*30,560,.65);layer(1130,'#6fae52',4);
  const fl=(r,y,s,o)=>{for(let i=0;i<7;i++){const d=(rnd(i+r*9)-.5)*60;flower(i*190-40+d+Math.sin(st(t)*2+i)*8,y+(i%2)*70+d*.6,s*pop((u-.02*i-o)/.35),st(t)*.25*(i%2?1:-1)+i,'#fff','#f7b521',14)}};
  fl(1,1180,.9,0);stk('laugh',540,mix(2700,1760,out((u-.95)/.5)),1330,1+pulse(t)*.012,sway(t,1));layer(1500,'#4f8f3f',9);fl(2,1530,1.35,.1);
  if(u<1.35)for(let i=0;i<12;i++){const k=(u*1.1+rnd(i))%1,x=80+i*85;at(x,mix(250,1150,k*k),()=>{g.save();g.shadowColor='rgba(20,60,90,.35)';g.shadowBlur=10;const p=new Path2D('M0 -46 C26 -8 30 14 0 30 C-30 14 -26 -8 0 -46');g.lineWidth=9;g.strokeStyle='#fff';g.stroke(p);g.fillStyle='#4db4e6';g.fill(p);g.restore()},.9)}
  if(u>1.95){const k=out((u-1.95)/.9);for(let i=0;i<8;i++){const L=i%2?1:-1;cloud(540+L*mix(1150,130+(i%4)*110,k),250+i*205,2.0,i%3?'#fff':'#e9f1fb')}}}],
[16.2,(t,u)=>{bg('#0c1240','#3a2b78');stars(t,110,1500,4);// ek chaand chhupa hai / aur jhaank raha hai
  const k=out(u/1.1),my=mix(1250,720,k),R=410+pulse(t)*8;g.save();const q=g.createRadialGradient(540,my,R*.7,540,my,R*1.9);q.addColorStop(0,'rgba(255,230,160,.55)');q.addColorStop(1,'rgba(255,230,160,0)');g.fillStyle=q;g.fillRect(0,0,W,H);
  g.beginPath();g.arc(540,my,R+15,0,TAU);g.fillStyle=CREAM;g.fill();g.beginPath();g.arc(540,my,R,0,TAU);g.clip();const z=R/186;g.drawImage(I.p_moon,540-385*z,my-355*z,768*z,1376*z);g.restore();
  stk('fairy',540,mix(2350,1610,out((u-.55)/.5)),1090,1,sway(t,1));
  for(let i=0;i<6;i++){const L=i%2?1:-1;cloud(540+L*mix(150,640,ease((u-.35)/1.1))+(i-2)*30,900+i*120,1.45,i%2?'#cfd2f2':'#eef0ff')}layer(1560,'#1d1a52',5)}],
[18.2,(t,u)=>{bg('#140f33');// jaise raat ke parde mein / ek savera hai: curtains open on night, night turns to dawn
  const d=ease((u-1.15)/.7);g.save();g.beginPath();g.rect(110,200,860,1330);g.clip();full('stars',1.05,.5,.35);if(d>0){full('sun',1.12-d*.07,.5,.62,d)}g.restore();
  g.save();shadow(20);g.lineWidth=34;g.strokeStyle='#8a5a34';g.strokeRect(110,200,860,1330);g.lineWidth=12;g.strokeStyle='#c98f55';g.strokeRect(110,200,860,1330);g.restore();
  const o=mix(545,170,out((u-.12)/.9));for(const L of[0,1]){g.save();if(L){g.translate(W,0);g.scale(-1,1)}for(let i=7;i>=0;i--){const w=o/7.2,x=i*w+Math.sin(st(t)*2+i)*4;const p=new Path2D(`M${x-12} 120 L${x+w+6} 120 C${x+w+24} 700 ${x+w-12} 1200 ${x+w+10} 1600 L${x-14} 1600 Z`);fillp(p,i%2?'#a3213f':'#7d1733',i==7?22:0);g.fillStyle='#ffcf4a';g.fillRect(x-8,1530,w+16,16)}g.restore()}
  fillp(new Path2D('M-20 60 L1100 60 L1100 170 Q1035 260 970 170 Q900 260 830 170 Q760 260 690 170 Q615 260 540 170 Q465 260 390 170 Q320 260 250 170 Q180 260 110 170 Q45 260 -20 170 Z'),'#5e1029',22);
  if(d<1)for(let i=0;i<4;i++)star([330,760,480,640][i],[430,380,620,760][i],pop((u-.6-i*.08)/.3)*.42*(1-d),st(t)+i)}],
[20.44,(t,u)=>{bg('#4a1330','#1c0a24');rays(540,1080,'#ffb93e',20,st(t)*.16,.16+.2*cl(u*2));// roshan roshan / aankhon mein sapnon ka
  const q=g.createRadialGradient(540,1080,40,540,1080,900);q.addColorStop(0,`rgba(255,190,80,${.6*cl(u*2)+pulse(t)*.1})`);q.addColorStop(1,'rgba(255,150,40,0)');g.fillStyle=q;g.fillRect(0,0,W,H);
  stk('lantern',540,1700,1190,pop(u/.35)*(1+pulse(t)*.01),sway(t,1,.012));layer(1580,'#5e1a33',6);
  for(let i=0;i<9;i++)diya([80,1000,230,850,380,700,150,930,540][i],[1290,1290,1420,1420,1540,1540,1560,1560,1600][i],.62,t,out((u-.1-i*.07)/.2));
  if(u>1.08){const k=pop((u-1.08)/.3);card('fairy',540,400,900,310,.04,k,[300,365,180],6);star(130,250,.7*k,st(t));star(960,560,.75*k,-st(t),'#ff9fb0');heart(930,230,.5*k)}}],
[22.5,(t,u)=>{bg('#0a1a4f','#2f5fa8');stars(t,90,1000,9);// saagar jisme prem sitaron ki
  for(let i=0;i<7;i++){const y=[330,210,420,250,520,160,470][i]+Math.sin(st(t)*2+i)*14,x=90+i*150;g.strokeStyle='#ffffff77';g.lineWidth=3;g.beginPath();g.moveTo(x,-10);g.lineTo(x,y-60);g.stroke();(i%2?heart:star)(x,y,.5+pulse(t+i*.1)*.05,Math.sin(st(t)*2+i)*.2)}
  layer(1090,'#3f8fcf',2,34,0,t*2,0);layer(1190,'#2f77bd',6,38,0,-t*2.3);
  const by=Math.sin(st(t)*2.6)*16,bx=mix(420,650,u/2.3),rr=Math.sin(st(t)*2.6+1)*.045;at(bx,1330+by,()=>{stk('lake',0,190,900);paper(new Path2D('M-400 -70 L400 -70 L250 170 L-250 170 Z'),'#fff4e0');g.fillStyle='#e9cfae';g.fill(new Path2D('M-400 -70 L0 -70 L-90 170 L-250 170 Z'));heart(150,50,.5)},1,rr);
  layer(1410,'#225fa5',9,40,0,t*2.7);layer(1540,'#174a86',13,36,0,-t*3)}],
[24.79,(t,u)=>{full('daisybg',1.25-u*.06,.5,.55);// chaadar jaise jhalak rahi hai: a cloth of stars ripples over the dance
  const c=(o,col,lip)=>{const p=new Path2D(),f=x=>470+o+Math.sin(x*.006+st(t)*3.2)*85+Math.sin(x*.013-st(t)*2)*28;p.moveTo(-40,f(-40));for(let x=-40;x<=W+40;x+=20)p.lineTo(x,f(x));for(let x=W+40;x>=-40;x-=20)p.lineTo(x,f(x)-270-Math.sin(x*.005+st(t)*2.4)*60);p.closePath();fillp(p,col,lip);return p};
  c(14,CREAM,24);const p=c(0,'#2a2f86',0);g.save();g.clip(p);for(let i=0;i<46;i++){g.globalAlpha=.5+.5*Math.sin(t*6+i*1.7);at(rnd(i+2)*W,120+rnd(i+60)*520,()=>fillp(STAR,i%5?'#ffe9a0':'#ff9fb0'),.12+rnd(i)*.17,i+st(t))}g.restore();
  stk('daisy',540,1560,1040,pop(u/.35)*(1+pulse(t)*.02),sway(t,1,.03));for(let i=0;i<6;i++)flower(i*215,1650+(i%2)*50,1.15,st(t)*.3+i,'#fff','#f7b521',14)}],
[26.6,(t,u)=>{// lehron lehron baat kare toh: last flips, then the sunset
  if(u<BEAT*1.5){const i=Math.floor(u/(BEAT/2)),c=[['garden',[110,300,560]],['sky',[60,330,680]],['lake',[60,290,700]]][i],v=u-i*BEAT/2;bg(['#d98a94','#23306e','#e79a5b'][i]);damask('#fff4dd');card(c[0],540,800,860,1060,[.035,-.04,.03][i],mix(1.1,1,out(v/.12)),c[1],i*5+30);return}
  const v=u-BEAT*1.5;full('sun',1.18-v*.06,.5,.75);layer(1640,'#3a1230',4,30,0,t*2);layer(1740,'#260a26',9,30,0,-t*2.4);for(let i=0;i<7;i++){const k=out((v-i*.05)/.8);heart(540+(i-3)*140*k,900-(rnd(i)*430+130)*k,.35+rnd(i+2)*.35,(i-3)*.12,i%2?'#ff7d92':'#ffcf4a')}petals(t,10)}],
];
// ---- lyrics: [start, line, key word]
const L=[[0,'Hothon Pe Nagmein Hain','Nagmein'],[1.02,'Aankhon Mein Sapne Hain','Sapne'],[2.07,'Sapno Mein Beete Hue','Beete'],[3.12,'Saare Woh Lamhe Hain','Lamhe'],[4.11,'Jab Koi Aaya Tha','Aaya'],[5.15,'Nazron Pe Chhaya Tha','Nazron'],[6.2,'Dil Mein Samaya Tha','Dil'],
[7.3,'Kaise Main Bataun Tumhe','Bataun'],[8.2,'Kaise Use Paya Tha','Paya'],[9.36,'Pyare Se Chehre Pe','Chehre'],[10.38,'Bikhri Jo Zulfein','Zulfein'],[11.2,'Toh Aisa Lagta Tha','Aisa'],[12.3,'Jaise Kohre Ke Peechhe','Kohre'],[13.35,'Ek Os Mein Dhula Hua','Os'],[14.4,'Phool Khila Hai','Phool'],[15.3,'Jaise Badal Mein','Badal'],
[16.2,'Ek Chand Chhupa Hai','Chand'],[17.2,'Aur Jhaank Raha Hai','Jhaank'],[18.2,'Jaise Raat Ke Parde Mein','Parde'],[19.4,'Ek Savera Hai','Savera'],[20.44,'Roshan Roshan','Roshan'],[21.45,'Aankhon Mein Sapno Ka','Sapno'],[22.5,'Sagar Jisme','Sagar'],[23.5,'Prem Sitaron Ki','Sitaron'],[24.75,'Chadar Jaise','Chadar'],[25.7,'Jhalak Rahi Hai','Jhalak'],[26.65,'Lehron Lehron','Lehron'],[27.5,'Baat Kare Toh','Baat']];
function lyric(t){let i=L.length-1;while(L[i][0]>t)i--;const[s,line,key]=L[i],u=t-s;g.font='82px Yatra';const ws=line.split(' '),sp=24,wd=ws.map(w=>g.measureText(w).width),tot=wd.reduce((a,b)=>a+b,0)+sp*(ws.length-1),k=Math.min(1,880/tot);
  at(540,1440,()=>{const w=tot*k+110;fillp(torn(w,150,i*3+1,8),'#7c1f3c',22);fillp(torn(w-16,132,i*3+2,7),CREAM);g.scale(k,k);let x=-tot/2;g.textAlign='left';g.textBaseline='middle';ws.forEach((q,j)=>{const a=i?out((u-j*.07)/.14):1;g.save();g.globalAlpha=a;g.fillStyle=q===key?'#d01f3c':'#2a1526';g.fillText(q,x,8+(1-a)*26);g.restore();x+=wd[j]+sp})},i?mix(.86,1,pop(u/.2)):1,(i%2?1:-1)*.012)}
function draw(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;nosh();g.globalCompositeOperation='source-over';let i=S.length-1;while(S[i][0]>t)i--;const[s,f]=S[i];g.save();f(t,t-s);g.restore();
  g.globalCompositeOperation='multiply';g.globalAlpha=.8;g.drawImage(I.paper,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';lyric(t);
  const a=cl((t-END+.45)/.45);if(a){g.fillStyle=`rgba(18,6,18,${a})`;g.fillRect(0,0,W,H)}}
