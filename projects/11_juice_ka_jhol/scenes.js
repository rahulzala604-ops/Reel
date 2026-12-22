// Every picture in the reel is drawn here on a 1080x1920 canvas. draw(t) paints the frame at t seconds.
const W=1080,H=1920,cv=document.getElementById('c');let g=cv.getContext('2d',{willReadFrequently:true});const TAU=Math.PI*2;
const INK='#1d1714',OR='#f28a1c',ORD='#c9620c',PAPER='#efe2c6',TAN='#cbb891',MID='#8d7c60',DARK='#4a3f33',RED='#b3261e';
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k,ease=x=>{x=cl(x);return x*x*(3-2*x)};
const pop=x=>{x=cl(x);return x===0?0:1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2)};
const rnd=n=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)};
function at(x,y,f,s=1,r=0){g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);f();g.restore()}
function fs(fill,lw=9,st=INK){g.lineJoin=g.lineCap='round';if(fill){g.fillStyle=fill;g.fill()}if(lw){g.lineWidth=lw;g.strokeStyle=st;g.stroke()}}
function ell(x,y,a,b,f,lw,r=0,st){g.beginPath();g.ellipse(x,y,a,b,r,0,TAU);fs(f,lw,st)}
function rr(x,y,w,h,r,f,lw,st){g.beginPath();g.roundRect(x,y,w,h,r);fs(f,lw,st)}
function poly(p,f,lw,close=true){g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));if(close)g.closePath();fs(f,lw)}
function pth(d,f,lw,st){const p=new Path2D(d);g.lineJoin=g.lineCap='round';if(f){g.fillStyle=f;g.fill(p)}if(lw){g.lineWidth=lw;g.strokeStyle=st||INK;g.stroke(p)}}
function tube(pts,r0,r1,f,lw=9){// tapered limb through 4 bezier points
  const P=[];for(let i=0;i<=40;i++){const u=i/40,v=1-u,c=[v*v*v,3*v*v*u,3*v*u*u,u*u*u];P.push([0,1].map(k=>pts.reduce((s,p,j)=>s+p[k]*c[j],0)).concat(mix(r0,r1,u)))}
  for(const[o,col]of[[lw*.9,INK],[0,f]]){g.fillStyle=col;for(const p of P){g.beginPath();g.arc(p[0],p[1],p[2]+o,0,TAU);g.fill()}}return P}
function txt(s,x,y,size,f=INK,font='Anton',ol=0,olc=INK,al='center'){g.font=`${size}px ${font}`;g.textAlign=al;g.textBaseline='middle';g.lineJoin='round';if(ol){g.lineWidth=ol;g.strokeStyle=olc;g.strokeText(s,x,y)}g.fillStyle=f;g.fillText(s,x,y)}
function cam(z,x,y,f){g.save();g.translate(W/2,H/2);g.scale(z,z);g.translate(-x,-y);f();g.restore()}
function stamp(s,x,y,size,r,k,col=RED){if(k<=0)return;g.save();g.globalAlpha*=cl(k*3);at(x,y,()=>{g.font=`${size}px Anton`;const w=g.measureText(s).width;rr(-w/2-34,-size*.72,w+68,size*1.44,14,'#efe2c6ee',10,col);txt(s,0,6,size,col)},mix(1.9,1,ease(k*1.6)),r);g.restore()}

// ---- props
function orange(x,y,r,face){ell(x,y,r,r,OR,r*.09);ell(x-r*.33,y-r*.36,r*.24,r*.15,'#ffc477',0,-.6);
  at(x,y-r*.9,()=>pth('M0 0 C20 -40 70 -40 80 -10 C50 20 20 15 0 0','#5d7a35',r*.07),r/100);
  g.fillStyle=ORD;for(let i=0;i<9;i++){g.beginPath();g.arc(x+(rnd(i)-.4)*r*1.1,y+(rnd(i+20)-.3)*r*1.0,r*.025,0,TAU);g.fill()}}
function glass(x,y,s,fill=.8,col=OR,t=0){at(x,y,()=>{const top=-150,b=150,wa=95,wb=70;
  const lv=mix(b-10,top+20,fill),wl=mix(wb,wa,(b-lv)/(b-top))-8;
  poly([[-wa,top],[wa,top],[wb,b],[-wb,b]],'#ffffff55',0);
  if(fill>.01){poly([[-wl,lv],[wl,lv],[wb-8,b-8],[-wb+8,b-8]],col,0);ell(0,lv,wl,13+Math.sin(t*5)*2,'#ffb552',0)}
  g.fillStyle='#ffffff77';g.fillRect(-wa+28,top+40,14,190);
  ell(0,top,wa,16,null,8);poly([[-wa,top],[-wb,b],[wb,b],[wa,top]],null,9,false)},s)}
function crate(x,y,s,label){at(x,y,()=>{for(let i=0;i<5;i++)orange(-120+i*60,-92-(i%2)*14,40);
  rr(-170,-80,340,160,6,TAN,9);for(const k of[-27,27]){g.beginPath();g.moveTo(-168,k);g.lineTo(168,k);fs(null,6)}
  if(label){rr(-118,-32,236,64,4,PAPER,5);txt(label,0,3,44)}},s)}
function tree(x,y,s,n=0,tilt=0){at(x,y,()=>{poly([[-22,0],[-14,-150],[14,-150],[22,0]],DARK,8);
  for(const[a,b,r]of[[-75,-190,80],[75,-190,80],[0,-270,95]])ell(a,b,r,r,INK,8);
  for(const[a,b,r]of[[-75,-190,80],[75,-190,80],[0,-270,95],[0,-190,70]])ell(a,b,r,r,MID,0);
  for(let i=0;i<11;i++)ell(-120+rnd(i+n)*240,-315+rnd(i*3+n+5)*180,15,15,OR,4)},s,tilt)}
function can(x,y,s,lab=true){at(x,y,()=>{rr(-70,-90,140,180,8,'#d8cdb4',8);if(lab){g.fillStyle=OR;g.fillRect(-66,-45,132,90);ell(0,0,26,26,PAPER,5)}ell(0,-90,70,18,'#f3ead6',8)},s)}
let PC;function paper(t){if(!PC){PC=document.createElement('canvas');PC.width=W;PC.height=H;const o=g;g=PC.getContext('2d',{willReadFrequently:true});paper0();g=o}g.drawImage(PC,0,0)}
function paper0(){g.fillStyle=PAPER;g.fillRect(-300,-300,W+600,H+600);g.fillStyle='#c9b58a';
  for(let y=0;y<54;y++)for(let x=0;x<30;x++){const px=x*38+(y%2)*19,py=y*37,d=Math.hypot((px-540)/640,(py-900)/1080);const r=cl((d-.62)*20,0,12);if(r>0){g.beginPath();g.arc(px,py,r,0,TAU);g.fill()}}}

// ---- Gappu: innocent elephant, red checked gamcha
function gappu(x,y,s,o){const{t,m=0,sad=0,glassUp=0}=o,GR='#8fa0b3',GD='#73859a',br=Math.sin(t*2.2)*6;at(x,y+br,()=>{
  pth('M-330 900 C-380 520 -300 300 -150 230 L150 230 C300 300 380 520 330 900 Z','#e9d9b4',11);
  pth('M0 300 L0 900',null,6);for(const b of[430,560])ell(22,b,11,11,DARK,0);
  tube([[250,380],[420,520],[400,650],[330,690]],70,56,'#e9d9b4');ell(315,700,62,55,GR,9);
  for(const q of[-1,1])at(q*165,-30,()=>{ell(q*130,20,170,215,GR,11);ell(q*130,30,118,158,'#d49a9a',0)},1,q*(Math.sin(t*3+q)*.05+sad*.22));
  ell(0,0,225,240,GR,11);ell(0,-205,60,24,GD,0);
  pth('M-30 -238 C-40 -290 -10 -300 0 -262 C10 -300 45 -285 28 -236',null,9);
  // gamcha
  pth('M-190 215 C-90 300 90 300 190 215 C210 270 170 330 0 335 C-170 330 -210 270 -190 215 Z',RED,10);
  for(let i=-4;i<5;i++)pth(`M${i*38} ${262-Math.abs(i)*5} L${i*36} ${330-Math.abs(i)*7}`,null,6,'#f4e6cc');
  pth('M-110 305 L-150 520 L-60 510 L-50 325 Z',RED,10);for(const b of[380,440])pth(`M-128 ${b} L-58 ${b}`,null,6,'#f4e6cc');
  // mouth, tusks
  const mo=8+m*62;g.beginPath();if(sad){g.ellipse(-95,178,46,10+m*34,0,0,TAU)}else{g.moveTo(-165,128);g.quadraticCurveTo(-95,150+mo*.35,-20,140);g.quadraticCurveTo(-60,170+mo*1.5,-110,162+mo*1.2);g.quadraticCurveTo(-150,150+mo,-165,128)}fs('#5a1f22',9);
  if(m>.35)ell(-92,170+mo*.55,26,mo*.2,'#d9686b',0);
  pth('M-150 95 C-165 140 -160 165 -130 185 C-125 150 -118 130 -112 100 Z','#fff7e2',8);
  pth('M120 95 C140 140 140 170 112 190 C104 150 98 130 88 100 Z','#fff7e2',8);
  const sw=Math.sin(t*2.6)*18+m*10,ty=sad?120:0;
  tube([[8,30],[15,230],[70+sw,330+ty*.4],[175+sw,235+ty*1.4]],82,38,GR);ell(0,-28,88,60,GR,0);
  for(let i=0;i<4;i++)pth(`M${-40+i*9} ${100+i*42} Q${20+i*10} ${122+i*42} ${76+i*7} ${96+i*42}`,null,6,GD);
  // eyes
  const bl=(t%3.1)<.13?.08:1;for(const q of[-1,1]){ell(q*92,-45,44,56*bl,'#fff',8);if(bl>.5){ell(q*92+(sad?0:14),-35+sad*18,21,27,INK,0);ell(q*92+(sad?7:21),-47+sad*18,8,9,'#fff',0)}
    pth(sad?`M${q*145} -98 Q${q*95} -130 ${q*52} -142`:`M${q*140} -125 Q${q*95} ${-158-m*14} ${q*50} -128`,null,14)}
  if(sad)ell(-125,28+((t*50)%60),11,17,'#9ad4f5',5);
  // raised arm with juice
  const gy=mix(520,90,glassUp),gx=mix(-240,-330,glassUp);if(!sad)glass(gx,gy-20,.95,.8,OR,t);
  tube([[-250,390],[-420,480],[gx-90,gy+190],[gx-20,gy+75]],70,54,'#e9d9b4');ell(gx-6,gy+48,66,54,GR,9);
  for(let i=0;i<3;i++)pth(`M${gx+40} ${gy+28+i*18} l18 0`,null,6);
 },s)}

// ---- Kaalu: sly crow, round glasses, maroon waistcoat, kulhad
function kaalu(x,y,s,o){const{t,m=0,sly=0,give=0}=o,BK='#2b2c3d',BL='#43466a',br=Math.sin(t*1.9+1)*5;at(x,y+br,()=>{
  pth('M-250 900 C-290 600 -240 330 -110 210 L130 210 C250 330 300 600 260 900 Z',BK,11,'#0e0d13');
  pth('M-190 900 C-220 620 -180 400 -80 270 L20 420 L110 270 C200 400 240 620 210 900 Z','#7a2430',10);
  pth('M-80 270 L20 420 L110 270 L20 300 Z','#f1e5cb',9);pth('M20 420 L20 900',null,7);for(const b of[500,600])ell(46,b,12,12,'#e3b34c',5);
  tube([[215,380],[330,520],[290,650],[210,690]],62,40,BK);for(let i=0;i<3;i++)pth(`M${205} ${665+i*24} l-50 8`,null,16,BK);
  for(const[a,b,c]of[[-30,-235,-.35],[15,-255,0],[62,-235,.35]])at(a,b+70,()=>pth('M-26 10 C-20 -70 0 -110 14 -125 C26 -70 26 -20 22 14 Z',BK,9),1,c+Math.sin(t*2)*.03);
  ell(10,20,205,205,BK,11);ell(85,-65,70,34,BL,0,.5);pth('M150 130 C175 90 185 50 180 10',null,9,BL);
  // beak
  const op=m*.36;at(-120,65,()=>{pth('M20 -8 C-60 10 -170 26 -235 22 C-170 66 -60 78 40 56 Z','#6d6a72',10);ell(-50,30,60,11,'#c25a5a',0)},1,-op*.95);
  at(-120,50,()=>{pth('M45 -72 C-60 -88 -210 -40 -290 44 C-190 26 -60 40 50 34 Z','#8b8791',10);pth('M-70 -40 q-26 2 -40 14',null,7);pth('M-262 26 C-180 6 -60 14 40 6',null,6,'#b7b3bc')},1,op*.35);
  if(sly>.3)pth('M-80 88 Q-45 100 -38 70',null,8);
  // eyes + glasses
  const bl=(t+1.3)%3.7<.12;for(const[q,r]of[[-72,62],[72,66]]){ell(q,-35,r,r,'#fff6df',0);
    ell(q-16,-28,20,24,INK,0);ell(q-9,-38,7,8,'#fff',0);
    g.save();g.beginPath();g.arc(q,-35,r,0,TAU);g.clip();const lid=bl?140:mix(50,72,sly);g.translate(q,-35-r);g.rotate(q<0?.12:-.12);g.fillStyle=BL;g.fillRect(-90,-40,180,40+lid*.72);g.fillStyle=INK;g.fillRect(-90,lid*.72-4,180,9);g.restore();
    ell(q,-35,r,r,null,11,0,'#d9a63a')}pth('M-12 -40 Q0 -54 8 -40',null,10,'#d9a63a');
  pth(`M-140 ${-118-sly*4} Q-80 ${-138+sly*18} -20 ${-112+sly*10}`,null,13,'#0e0d13');pth(`M30 ${-120-sly*26} Q85 ${-150-sly*30} 142 ${-112-sly*16}`,null,13,'#0e0d13');
  // hand: kulhad or orange
  const hx=mix(-190,-300,give),hy=mix(520,330,give);
  tube([[-200,400],[-330,520],[hx-60,hy+130],[hx,hy+70]],62,40,BK);
  if(give>.5)orange(hx,hy-40,84);else{pth(`M${hx-62} ${hy-80} L${hx+62} ${hy-80} L${hx+44} ${hy+60} L${hx-44} ${hy+60} Z`,'#b9653a',9);ell(hx,hy-80,62,15,'#8a4a22',8);
    for(let i=0;i<2;i++)pth(`M${hx-20+i*36} ${hy-110} q${Math.sin(t*3+i)*24} -40 0 -80 q${-Math.sin(t*3+i)*24} -30 0 -60`,null,8,'#ffffff66')}
  for(let i=0;i<3;i++)pth(`M${hx-50} ${hy+8+i*24} l62 4`,null,18,BK);
 },s)}

// ---- tapri (tea stall) set
function tapri(t,dim=0){const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,'#5a2f1d');gr.addColorStop(.5,'#b96a33');gr.addColorStop(1,'#7a4122');g.fillStyle=gr;g.fillRect(-400,-400,W+800,H+800);
  for(let i=-2;i<9;i++)pth(`M${i*160} -400 L${i*160} 2300`,null,7,'#4a241555');
  rr(210,250,660,150,16,'#1f4d46',11);txt('KAALU TEA STALL',540,328,84,'#f7d98a');
  g.fillStyle='#3d2013';g.fillRect(-300,690,W+600,34);
  for(let i=0;i<7;i++){const x=70+i*160;if(i==3)continue;rr(x-55,545,110,142,18,'#f6e2b377',8);g.fillStyle=['#c98a3e','#a5562a','#e0b060'][i%3];g.fillRect(x-46,590+((i*37)%30),92,90-((i*37)%30));rr(x-48,520,96,30,8,RED,7)}
  g.save();g.globalCompositeOperation='screen';const b=g.createRadialGradient(540,500,10,540,500,760);const f=.62+Math.sin(t*9)*.02;b.addColorStop(0,`rgba(255,205,120,${f})`);b.addColorStop(1,'rgba(255,160,60,0)');g.fillStyle=b;g.fillRect(-400,-400,W+800,H+800);g.restore();
  pth('M540 400 L540 440',null,8);at(540,440,()=>{rr(-20,-14,40,36,6,DARK,6);ell(0,58,40,46,'#fff0b8',7)},1,0)}
function counter(){g.fillStyle='#6b3a20';g.fillRect(-400,1560,W+800,900);g.fillStyle='#8d5230';g.fillRect(-400,1560,W+800,46);pth('M-400 1560 L1500 1560',null,11);for(let i=0;i<4;i++)pth(`M-400 ${1680+i*90} L1500 ${1690+i*90}`,null,5,'#4a2415')}

// ---- people for the old-newspaper part
function farmer(x,y,s,arm=0){at(x,y,()=>{for(const q of[-1,1])pth(`M${q*20} 20 L${q*50} 260 L${q*105} 260 L${q*82} 10 Z`,DARK,9);
  pth('M-90 40 L-80 -150 Q0 -190 80 -150 L90 40 Z',TAN,9);pth('M-60 -160 L-45 40 M60 -160 L45 40',null,14,DARK);
  ell(0,-235,62,70,'#e3cfa8',9);pth('M-120 -270 Q0 -300 120 -270 Q70 -285 58 -345 Q0 -370 -58 -345 Q-70 -285 -120 -270 Z',MID,9);
  ell(26,-238,7,9,INK,0);ell(-14,-238,7,9,INK,0);pth('M-20 -196 Q5 -212 30 -196',null,7);pth('M-28 -262 L-4 -254 M40 -262 L16 -254',null,7);
  at(50,-125,()=>{tube([[0,0],[60,10],[110,-10],[150,-30]],30,22,TAN);at(150,-30,()=>{rr(-12,-150,24,250,8,'#a07a4a',8);pth('M12 -150 L110 -185 L110 -70 L12 -100 Z','#d9d3c5',9)},1,.5)},1,mix(-1.25,.25,arm))},s)}
function helmet(x,y,s,t){at(x,y,()=>{pth('M-110 260 C-110 120 -60 90 0 90 C60 90 110 120 110 260 Z',MID,9);ell(0,20,72,82,'#e3cfa8',9);pth('M-100 -5 C-95 -120 95 -120 100 -5 Q0 -40 -100 -5 Z',DARK,9);pth('M-62 20 Q-55 95 0 100 Q55 95 62 20',null,6);ell(-25,20,7,9,INK,0);ell(25,20,7,9,INK,0);pth('M-20 62 Q0 52 20 62',null,7)},s)}
function star(x,y,r,f,rot=0){const p=[];for(let i=0;i<10;i++){const a=i*Math.PI/5-Math.PI/2+rot,q=i%2?r*.45:r;p.push([x+Math.cos(a)*q,y+Math.sin(a)*q])}poly(p,f,7)}
function rays(x,y,t,col){g.fillStyle=col;for(let i=0;i<14;i++){const a=i/14*TAU+t*.12;g.beginPath();g.moveTo(x,y);g.arc(x,y,1900,a,a+TAU/28);g.fill()}}

// ---- shots: [start line id, draw(k = seconds into shot, t, mouth, duration)]
const S=[
['01',(k,t,m,d)=>cam(mix(1,1.09,ease(k/d)),540,960,()=>{tapri(t);gappu(590,840,1.02,{t,m,glassUp:ease((k-.7)/.5)});counter()})],
['02',(k,t,m,d)=>cam(mix(1.02,1.08,k/d),540,960,()=>{tapri(t);kaalu(610,860,1.08,{t,m,sly:.5});counter()})],
['03',(k,t,m,d)=>cam(mix(1.12,1.05,ease(k/d)),560,930,()=>{tapri(t);gappu(590,840,1.02,{t,m,glassUp:.85+.15*Math.sin(t*5)});counter()})],
['04',(k,t,m,d)=>{const p=ease((k-(d-1.0))/.25);cam(mix(mix(1.1,1.25,k/d),1.75,p),mix(560,560,p),mix(930,860,p),()=>{tapri(t);kaalu(610,860,1.08,{t,m,sly:1});counter()});g.fillStyle=`rgba(10,5,0,${.35*p})`;g.fillRect(0,0,W,H)}],
['05',(k,t,m,d)=>{paper(t);cam(mix(1.12,1,ease(k/d)),540,960,()=>{ell(800,470,130,130,'#e8d2a0',8);pth('M-200 820 Q200 700 540 790 T1300 760 L1300 2200 L-200 2200 Z','#ddcba4',8);
  for(let r=0;r<4;r++)for(let c=-3;c<4;c++)tree(540+c*(150+r*62)+(r%2)*40,880+r*r*42+r*50,.42+r*.2,r*7+c);
  const n=Math.floor(cl(k/(d*.75))*9);for(let i=0;i<9;i++){if(i>=n+1)continue;const a=cl((k-(i/9)*d*.75)/.3),row=i<4?0:i<7?1:2,cx=[150,410,670,930,280,540,800,410,670][i];crate(cx,mix(300,1720-row*190,ease(a)),.78)}});
  stamp('AMERICA, 1900s',540,300,104,-.05,k/.5)}],
['06',(k,t,m,d)=>{paper(t);const sw=(k*1.6)%1,hit=sw>.55?1:ease(sw/.55),shake=sw>.5&&sw<.65?10:0,fall=ease((k-d*.6)/.8);cam(mix(1.05,1.15,k/d),560+shake*Math.sin(t*90),1000,()=>{pth('M-200 1450 Q540 1390 1300 1450 L1300 2300 L-200 2300 Z','#ddcba4',9);
  for(let i=0;i<4;i++){const x=[90,960,1010,40][i];rr(x-34,1400+i*28,68,60,6,DARK,8);ell(x,1400+i*28,34,12,TAN,7)}
  rr(700,1390,76,80,8,DARK,9);tree(738,1400,1.75,3,fall*1.35);farmer(370,1240,1.12,fall>.05?1:hit);
  if(sw>.52&&sw<.8&&fall<.05)for(let i=0;i<6;i++)poly([[0,0],[26,8],[10,22]].map(([a,b])=>[a+660-(sw-.5)*500*rnd(i),b+1240-(sw-.5)*600*rnd(i+9)]),TAN,5)})}],
['07',(k,t,m,d)=>{paper(t);const on=ease((k-1.0)/.2);cam(mix(1,1.1,ease(k/d)),540,980,()=>{if(on)rays(540,520,t,`rgba(242,138,28,${.28*on})`);
  rr(110,420,250,420,6,'#e6d6b0',9);pth('M235 420 L235 840 M110 630 L360 630',null,8);
  pth('M250 1700 C230 1300 330 1130 470 1080 L610 1080 C750 1130 850 1300 830 1700 Z',DARK,11);pth('M470 1080 L540 1330 L610 1080 Z',PAPER,8);pth('M525 1120 L555 1120 L572 1270 L540 1320 L508 1270 Z',OR,7);
  rr(492,1000,96,110,30,'#e3cfa8',9);ell(540,890,138,165,'#e3cfa8',10);for(const q of[-1,1])ell(540+q*140,900,24,38,'#e3cfa8',8);
  pth('M400 860 C395 700 480 680 560 690 C660 690 690 760 682 860 C660 800 640 775 600 770 C520 790 440 780 400 860 Z',INK,8);
  for(const q of[-1,1]){ell(540+q*56,885-on*6,20,14+on*10,'#fff',7);ell(540+q*56,885-on*8,9,10,INK,0);pth(`M${540+q*90} ${842-on*22} Q${540+q*55} ${822-on*22} ${540+q*24} ${846-on*20}`,null,11)}
  pth('M540 895 Q568 945 535 950',null,7);pth(`M490 ${985} Q545 ${990+on*32} 595 ${975}`,null,9);
  at(540,500,()=>{ell(0,0,100,110,on?'#ffc24d':'#e6d6b0',10);rr(-42,100,84,60,8,MID,8);pth('M-34 40 L-20 -20 L0 24 L20 -20 L34 40',null,7);if(on)orange(0,-8,46)},pop((k-.6)/.4)||.001);
  rr(-100,1560,1280,500,0,'#8b6d45',11);rr(300,1600,480,110,8,PAPER,9);txt('ALBERT LASKER',540,1659,66);
  at(910,1500,()=>{pth('M-90 60 L-60 -30 L60 -30 L90 60 Z',INK,8);ell(0,14,30,30,PAPER,6);rr(-110,-80,220,44,22,INK,8)})})}],
['08',(k,t,m,d)=>{paper(t);const a=ease(k/.55);cam(mix(1,1.07,k/d),540,960,()=>at(540,760,()=>{rr(-440,-690,880,1330,6,'#f7ecd2',11);txt('THE DAILY NEWS',0,-600,92);pth('M-400 -540 L400 -540 M-400 -525 L400 -525',null,5);txt('1916',0,-487,48,DARK);
  txt('DRINK AN',0,-375,150);txt('ORANGE',0,-215,190,OR,'Anton',14);
  orange(0,140,215);pth('M60 -40 L170 -250 L250 -270',null,40);pth('M60 -40 L170 -250 L250 -270',null,24,'#fff');
  for(let i=0;i<5;i++)for(const q of[-1,1])pth(`M${q*400} ${0+i*42} L${q*265} ${0+i*42}`,null,7,'#a8987a');
  txt('KHAO',-215,515,130,DARK);if(k>1.7){g.save();g.globalAlpha=cl((k-1.7)*6);pth('M-345 520 L-85 512',null,16,RED);g.restore()}
  const p=cl((k-2.1)/.3);if(p>0)at(215,510,()=>txt('PIYO!',0,0,165,OR,'Bangers',18),pop(p),-.07)},mix(.1,.88,a),(1-a)*-7))}],
['09',(k,t,m,d)=>{paper(t);cam(1,540,960,()=>{const h=d*.42;g.fillStyle='#ddcba4';g.fillRect(-50,1290,1200,800);pth('M-50 1290 L1200 1290',null,10);
  at(270,1130,()=>{ell(0,150,200,38,'#fff8e6',9);orange(0,30,125)},pop(k/.35));if(k>.3)at(270,730,()=>txt('1',0,0,300,OR,'Anton',22),pop((k-.3)/.3));
  pth('M520 520 L520 1230',null,6,MID);
  if(k>h-.3){const q=k-h;glass(790,1110,1.15,ease(q/1.3)*.86,OR,t);
   for(let i=0;i<3;i++){const u=q/.42-i;if(u>0&&u<1)orange(790,mix(600,960,u*u),84*(1-.45*Math.max(0,u-.7)/.3))}
   const c=q<.4?0:q<.82?1:q<1.2?2:3;if(c>1)at(790,730,()=>txt(c==3?'2-3':'2',0,0,270,OR,'Anton',22),1)}
  txt('KHAANA',270,470,96);if(k>h-.2)txt('PEENA',790,470,96)})}],
['10',(k,t,m,d)=>{paper(t);cam(mix(1,1.08,k/d),540,1000,()=>{g.fillStyle='#d3c199';g.fillRect(-300,990,1700,1400);
  for(let i=0;i<4;i++)at(((k*150+i*330)%1500)-200,400+(i%2)*120+Math.sin(t*2+i)*8,()=>{pth('M-110 0 Q0 -28 110 -6 L130 -46 L140 0 Q60 26 -110 0 Z',DARK,7);ell(-30,2,24,74,MID,6,.12);pth(`M-118 ${-44*Math.sin(t*60+i)} L-118 ${44*Math.sin(t*60+i)}`,null,9)});
  for(let i=0;i<6;i++)pth(`M${i*220-60} 1000 q30 -${120+rnd(i)*120} 90 -${150+rnd(i)*90} q70 60 60 ${240}`,'#b7a57e',0);
  for(let i=0;i<4;i++)helmet(150+i*260,800+Math.abs(Math.sin(t*5+i))*-16,1.0,t);
  const a=pop((k-1.5)/.4);if(k>1.5)at(540,1185,()=>{rr(-330,-130,660,300,10,TAN,11);pth('M-330 -70 L330 -70 M-330 110 L330 110',null,7);rr(-250,-46,500,136,6,PAPER,7);txt('VITAMIN C',0,26,108,OR,'Anton',12)},a)});
  stamp('WORLD WAR II',540,250,100,-.04,k/.45,INK)}],
['11',(k,t,m,d)=>{const h=d*.46;paper(t);if(k<h){cam(mix(1,1.06,k/h),540,960,()=>{const c=(k*1.1)%1,p=c<.5?ease(c*2):1-ease(c*2-1);
   g.fillStyle='#ddcba4';g.fillRect(-60,1390,1200,900);rr(190,1330,700,70,10,DARK,10);
   at(540,1210,()=>{g.scale(1+p*.35,1-p*.42);orange(0,0,150)});for(let i=0;i<8;i++)if(p>.5)ell(540+(i-3.5)*(70+p*30),1300-rnd(i)*120*p,11,16,OR,5);
   rr(330,mix(700,985,p),420,90,14,MID,11);rr(495,330,90,mix(370,655,p),0,'#d8cdb4',10);rr(250,290,580,90,14,DARK,10);
   txt('100% JUICE',540,540,0);can(890,1300,.95)})}
  else{const q=k-h;cam(mix(1.02,1.1,q/(d-h)),540,1000,()=>{g.fillStyle='#d3c199';g.fillRect(-300,1500,1700,900);
   for(let r=0;r<5;r++)for(let c=0;c<7-(r%2);c++){const u=cl((q-(r*7+c)*.018)/.25);if(u>0)can(120+c*140+(r%2)*70,mix(-100,1480-r*182,ease(u)),.98)}});
   stamp('JUNG KHATAM!',540,440,150,-.08,(q-(d-h)*.5)/.4)}}],
['12',(k,t,m,d)=>{paper(t);const p=pop((k-d*.55)/.3);rays(540,900,t*3,'rgba(242,138,28,.35)');cam(1,540,960,()=>{
  if(k<d*.55)at(540,860,()=>{glass(0,170,1.95,.84,OR,t);at(0,-420,()=>txt('?',0,0,360,INK,'Bangers'),1+Math.sin(t*8)*.05)},pop(k/.3));
  else{at(540,930,()=>{// hand pointing straight at the viewer
    pth('M-190 560 L-170 200 L170 200 L190 560 Z',DARK,12);rr(-185,170,370,80,12,PAPER,10);
    ell(0,30,205,185,'#e3cfa8',12);for(let i=0;i<3;i++)rr(-10+i*66,-50,72,190,34,'#e3cfa8',10);
    tube([[-190,70],[-230,-20],[-190,-90],[-110,-60]],46,34,'#e3cfa8',10);
    ell(-60,-60,98,104,'#e3cfa8',12);ell(-60,-70,66,70,'#f0dfbb',8);pth('M-92 -96 Q-60 -124 -28 -96',null,7)},1.25*p);
   at(540,470,()=>txt('AAP!',0,0,330,OR,'Bangers',30),p,-.05)}})}],
['13',(k,t,m,d)=>{const h=d*.42;paper(t);if(k<h){cam(mix(1,1.07,k/h),540,960,()=>{for(let i=0;i<4;i++){const r=((k*.9+i/4)%1);g.globalAlpha=1-r;ell(540,930,330+r*420,330+r*420,null,14,0,OR);g.globalAlpha=1}
   pth('M240 1290 L240 900 C240 640 840 640 840 900 L840 1290 Z','#9a6b3c',12);pth('M300 1240 L300 910 C300 710 780 710 780 910 L780 1240 Z','#b98650',6);
   pth('M370 1030 L370 910 C370 790 710 790 710 910 L710 1030 Z',DARK,9);for(let i=0;i<6;i++)pth(`M${410+i*52} 1020 L${410+i*52} 850`,null,8,TAN);
   rr(400,1070,280,60,8,'#ffe3a0',7);pth(`M${430+((k*90)%210)} 1075 L${430+((k*90)%210)} 1125`,null,7,RED);for(const x of[380,540,700])ell(x,1190,32,32,PAPER,8);rr(200,1285,680,46,8,DARK,10);
   for(let i=0;i<5;i++)star(160+i*190,[470,390,350,390,470][i]+Math.sin(t*4+i)*14,64,OR,Math.sin(t*2+i)*.3)})}
  else{const q=k-h;cam(mix(1.12,1,ease(q/(d-h))),540,1000,()=>{rr(330,330,420,480,8,'#e6d6b0',10);pth('M540 330 L540 810 M330 570 L750 570',null,8);ell(655,440,46,46,'#ffc24d',0);
   pth('M-100 1180 L1180 1180 L1300 2300 L-220 2300 Z','#fff3d8',11);for(let i=0;i<9;i++)for(let j=0;j<6;j++)if((i+j)%2){g.fillStyle='#f28a1c33';g.fillRect(i*130-60,1190+j*120,130,120)}
   for(const[x,y,n]of[[250,1330,0],[800,1330,1]]){ell(x,y+100,180,54,'#fff',9);rr(x-105,y+16,150,84,18,'#d99a55',9);rr(x-20,y+34,140,72,18,'#e8b26f',9)}
   for(let i=0;i<3;i++){const u=pop((q-.2-i*.25)/.3);if(u>0)glass([150,540,930][i],[1080,1240,1080][i],[.9,1.15,.9][i]*u,.82,OR,t)}});
   stamp('HAR SUBAH',540,250,104,-.04,(q-.7)/.4,INK)}}],
['14',(k,t,m,d)=>{paper(t);const h=d*.46;cam(1,540,960,()=>{g.fillStyle='#ddcba4';g.fillRect(-60,1330,1200,900);pth('M-60 1330 L1200 1330',null,10);
  if(k<h){glass(540,1000,2.15,.84,OR,t);const a=1-ease((k-1.1)/.9);txt('FIBRE',540,430,190,DARK,'Anton');g.save();g.globalAlpha=a;for(let i=0;i<16;i++)at(400+rnd(i)*280+Math.sin(t+i)*12,840+rnd(i+30)*420-(1-a)*260*rnd(i+5),()=>pth('M-30 0 Q-10 -22 8 0 T44 0',null,11,'#fff3cf'),1,rnd(i+60)*3);g.restore();
    if(k>1.5){g.save();g.globalAlpha=cl((k-1.5)*5);pth('M330 440 L750 420',null,24,RED);g.restore()}}
  else{const q=k-h;glass(290,1130,1.3,.84,OR,t);at(790,1130,()=>{pth('M-48 -330 L48 -330 L48 -230 C52 -170 100 -130 100 -60 L92 200 L-92 200 L-100 -60 C-100 -130 -52 -170 -48 -230 Z','#3a1d14',11);rr(-56,-372,112,50,8,'#c9c1b0',9);g.fillStyle=PAPER;g.fillRect(-97,-50,194,120);txt('COLA',0,12,84,DARK);pth('M-70 -100 L-66 160',null,10,'#ffffff44')});
    txt('CHEENI',540,330,150,INK);txt('1 cup (240 ml), lagbhag',540,440,50,DARK);
    const n=Math.floor(cl(q/1.1)*6)+1;for(const[x,c]of[[290,6],[790,7]])for(let i=0;i<c&&i<n;i++)at(x-86+(i%4)*58,1600+(i>3?64:0),()=>rr(-26,-26,52,52,8,'#fff',7));
    if(q>.5){at(290,700,()=>txt('21-24 g',0,0,118,OR,'Anton',16),pop((q-.5)/.3));at(790,660,()=>txt('26 g',0,0,118,RED,'Anton',16,PAPER),pop((q-.8)/.3))}}})}],
['15',(k,t,m,d)=>cam(mix(1.02,1.1,k/d),540,960,()=>{tapri(t);gappu(570,860,1.02,{t,m,sad:1});counter();glass(200,1490,.9,.3,OR,t)})],
['16',(k,t,m,d)=>{const p=ease((k-1.2)/3.2),e=k-(DATA.lines[15].end-DATA.lines[15].start)-.15;cam(mix(1.02,1.5,p),mix(540,570,p),mix(960,880,p),()=>{tapri(t);kaalu(620,860,1.08,{t,m,sly:mix(.4,1,p),give:k<1.6?ease(k/.3)-ease((k-1.3)/.3):0});counter()});
  if(e>0){g.fillStyle=`rgba(12,6,2,${.72*cl(e*4)})`;g.fillRect(0,0,W,H);at(540,800,()=>{txt('BECH KAUN',0,-110,210,'#fff','Bangers',26);txt('RAHA HAI?',0,110,230,OR,'Bangers',26)},pop(e/.35),-.04);if(e>.35)txt('Follow karo, agla jhol jaldi',540,1090,62,'#f7d98a')}}],
];
let DATA,CH=[];
function init(d){DATA=d;d.lines.forEach((l,i)=>{const n=d.lines[i-1];S[i][2]=n?Math.max(n.end+.05,l.start-.25):0});
  for(const l of d.lines){let c=[];const flush=()=>{if(c.length)CH.push(c);c=[]};for(const w of l.words){c.push(w);if(c.length==3||/[.,!?]$/.test(w[0])||c.map(x=>x[0]).join(' ').length>13)flush()}flush()}
  CH.forEach((c,i)=>{c.end=CH[i+1]?Math.min(CH[i+1][0][1],c[c.length-1][2]+.35,...S.map(s=>s[2]).filter(x=>x>c[0][1])):c[c.length-1][2]+.1})}
function caption(t){const c=CH.find(c=>t>=c[0][1]&&t<c.end);if(!c)return;let size=112;const f=()=>{g.font=`${size}px Bangers`;return c.map(w=>g.measureText(w[0].toUpperCase()).width)};
  let ws=f(),sp=30,tot=ws.reduce((a,b)=>a+b)+sp*(c.length-1);if(tot>880){size*=880/tot;ws=f();tot=ws.reduce((a,b)=>a+b)+sp*(c.length-1)}
  at(540,1440,()=>{let x=-tot/2;c.forEach((w,i)=>{const on=t>=w[1]&&t<w[2];txt(w[0].toUpperCase(),x+ws[i]/2,0,size,on?'#ffb02e':'#fff','Bangers',24);x+=ws[i]+sp})},mix(.8,1,pop((t-c[0][1])/.12)))}
const noise=(()=>{const n=document.createElement('canvas');n.width=n.height=256;const x=n.getContext('2d'),d=x.createImageData(256,256);for(let i=0;i<65536;i++){const v=rnd(i)*255;d.data.set([v,v,v,22],i*4)}x.putImageData(d,0,0);return n})();
function draw(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;let i=S.length-1;while(i&&t<S[i][2])i--;const l=DATA.lines[i],k=t-S[i][2],end=S[i+1]?S[i+1][2]:DATA.total;
  const mi=Math.floor((t-l.start)*30),m=l.mouth[mi]>.12?l.mouth[mi]:0;g.save();S[i][1](k,t,m||0,end-S[i][2]);g.restore();
  const f=0;g.fillStyle=g.createPattern(noise,'repeat');g.save();const ox=-rnd(f)*256,oy=-rnd(f+7)*256;g.translate(ox,oy);g.fillRect(0,0,W+256,H+256);g.restore();
  const v=g.createRadialGradient(540,900,700,540,960,1250);v.addColorStop(0,'rgba(20,8,0,0)');v.addColorStop(1,'rgba(20,8,0,.5)');g.fillStyle=v;g.fillRect(0,0,W,H);
  if(k<.1&&i&&(i==4||i==14)){g.fillStyle=`rgba(255,245,220,${1-k*10})`;g.fillRect(0,0,W,H)}
  caption(t)}
