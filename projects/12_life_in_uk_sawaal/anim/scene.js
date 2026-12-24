// Q&A reel: each question = quiz card + thinking timer, answer, then an animated "kyun?" explanation.
const Q=[{q:3,a:4,e:5,t:'UK mein kitne desh?',o:['2','3','4','5'],c:2,p:1},
{q:6,a:7,e:8,t:'Henry VIII ki shaadiyan?',o:['4','5','6','8'],c:2,p:2},
{q:9,a:10,e:11,t:'Barabar vote ka haq kab?',o:['1918','1928','1945','1969'],c:1,p:0},
{q:12,a:13,e:14,t:'Janta kise chunti hai?',o:['Lords','Commons','Supreme Court','Royal Family'],c:1,p:1},
{q:15,a:16,e:17,t:'Scotland ke patron saint?',o:['George','David','Patrick','Andrew'],c:3,p:2},
{q:18,a:19,e:20,t:'NHS kab shuru hua?',o:['1928','1939','1948','1965'],c:2,p:2}];
const Lt=(x,y,s,txt,f=INK)=>`<text x="${x}" y="${y}" font-size="${s}" fill="${f}">${txt}</text>`;
const fade=(k,c)=>k<=0?'':`<g opacity="${cl(k)}">${c}</g>`;
const trick=(t,t0,txt)=>pop(t,t0,540,914,R(-450,-48,900,96,48,YEL,OUT)+T(0,18,50,txt),0);
// flags, 180x110, simplified cartoon versions
const FL=(c)=>`<clipPath id="fc"><rect x="-90" y="-55" width="180" height="110" rx="12"/></clipPath><g clip-path="url(#fc)">${c}</g>`+R(-90,-55,180,110,12,'none',`stroke="${INK}" stroke-width="7"`);
const flag={eng:FL(R(-90,-55,180,110,0,'#fff')+R(-12,-55,24,110,0,'#d6202c')+R(-90,-12,180,24,0,'#d6202c')),
sco:FL(R(-90,-55,180,110,0,'#1f5fb8')+P('M-90 -55L90 55M90 -55L-90 55','none','#fff',22)),
stp:FL(R(-90,-55,180,110,0,'#fff')+P('M-90 -55L90 55M90 -55L-90 55','none','#d6202c',20)),
dav:FL(R(-90,-55,180,110,0,'#23233f')+R(-12,-55,24,110,0,YEL)+R(-90,-12,180,24,0,YEL))};
const crown=(c=YEL)=>P('M-60 30L-70 -40L-32 -8L0 -58L32 -8L70 -40L60 30Z',c,INK,7)+C(0,-58,9,RED)+C(-70,-40,8,RED)+C(70,-40,8,RED)+R(-60,18,120,20,6,'#e0a51f',`stroke="${INK}" stroke-width="6"`);
const henry=()=>P('M-150 190Q-160 40 0 40Q160 40 150 190Z','#a3263a',INK,8)+P('M-46 44L0 190L46 44Z','#fff',INK,6)+P('M-100 50Q0 110 100 50','none',YEL,14)+C(0,-40,92,'#f0c4a0',OUT)+P('M-90 -26Q-86 84 0 84Q86 84 90 -26Q60 24 34 10Q0 -8 -34 10Q-60 24 -90 -26Z','#b5622c',INK,7)+C(-32,-50,9,INK)+C(32,-50,9,INK)+P('M-52 -76L-18 -70M52 -76L18 -70','none','#7a3d18',9)+P('M-22 26Q0 40 22 26','none',INK,7)+P('M-118 -92Q-104 -166 0 -166Q104 -166 118 -92Q0 -120 -118 -92Z','#2c2c54',INK,8)+P('M60 -140Q120 -210 150 -160Q120 -150 84 -120Z','#fff',INK,6);
const lady=(c,h,s=1)=>G(0,0,s,P('M-60 -30Q-80 60 -44 66L44 66Q80 60 60 -30Z',h,INK,7)+P('M-70 150Q-60 40 0 40Q60 40 70 150Z',c,INK,8)+C(0,-10,54,'#eebf98',OUT)+P('M-56 -10Q-60 -74 0 -74Q60 -74 56 -10Q30 -44 -56 -10Z',h,INK,7)+C(-19,-4,7,INK)+C(19,-4,7,INK)+P('M-14 18Q0 30 14 18','none',INK,6));
const man=(c,s=1)=>G(0,0,s,P('M-70 150Q-60 40 0 40Q60 40 70 150Z',c,INK,8)+C(0,-10,54,'#d9a071',OUT)+P('M-56 -14Q-66 -78 0 -76Q66 -78 56 -14Q40 -48 0 -46Q-40 -48 -56 -14Z','#2b1d1a',INK,7)+C(-19,-4,7,INK)+C(19,-4,7,INK)+P('M-14 18Q0 30 14 18','none',INK,6));
const ballot=()=>R(-110,-30,220,150,14,BLU,OUT)+R(-64,-14,128,16,8,INK)+T(0,88,58,'VOTE','#fff');
// ---------- explanations; f(x) is the time x of the way through the explanation line ----------
const EX=[
(t,f)=>{const pin=c=>P('M0 62C-14 34 -46 10 -46 -20A46 46 0 1 1 46 -20C46 10 14 34 0 62Z',c,INK,8)+C(0,-20,17,'#fff',`stroke="${INK}" stroke-width="6"`);
  const tile=(x,t0,c,n,cap)=>pop(t,t0,x,400,card(256,270)+G(0,-54,.95,pin(c))+T(0,60,50,n)+T(0,106,38,cap,'#666a88'));
  const br=ease((t-f(.4))/.35);
  return tile(190,f(.2),RED,'England','London')+tile(465,f(.25),BLU,'Scotland','Edinburgh')+tile(740,f(.3),GRN,'Wales','Cardiff')
   +fade(br,P('M70 552L70 580L860 580L860 552','none',INK,10)+label(465,625,560,'GREAT BRITAIN = 3',BLU,'#fff',56))
   +pop(t,f(.62),150,770,T(0,36,130,'+',INK))+pop(t,f(.66),540,770,card(620,180)+G(-225,0,.95,pin('#e08a00'))+T(60,0,54,'Northern Ireland')+T(60,52,40,'Belfast','#666a88'))
   +trick(t,f(.88),'GB = 3    |    UK = 3 + 1 = 4')},
(t,f)=>{const names=['Catherine A.','Anne B.','Jane S.','Anne C.','Catherine H.','Catherine P.'],cols=['#7a4bc2',GRN,BLU,'#e08a00','#d1497a','#2a9d9d'],hr=['#5a3420','#2b1d1a','#c98a2e','#d9a441','#8a3c1c','#5a3420'];
  const second=ease((t-f(.36))/.3);let s='';
  if(second<1)s+=fade(1-second,G(270,540,1.15,henry())+names.map((n,i)=>pop(t,f(.02)+i*.16,560+(i%3)*180,400+Math.floor(i/3)*280,card(166,250)+G(0,-26,.72,lady(cols[i],hr[i]))+T(0,110,24,n))).join('')+(t>f(.12)?G(270,240,1,label(0,0,340,'Beta chahiye!',INK,'#fff',46)):''));
  if(second>0){const sp=ease((t-f(.62))/.5),hx=mix(330,250,sp);
    s+=fade(second,G(mix(760,850,sp),500,1,P('M-120 200Q-120 40 0 40Q120 40 120 200Z','#fff',INK,8)+P('M-24 44L-24 200M24 44L24 200','none',YEL,12)+C(0,-30,84,'#f0c4a0',OUT)+P('M-74 -72Q-60 -190 0 -220Q60 -190 74 -72Z','#fff',INK,8)+P('M0 -196L0 -90M-34 -140L34 -140','none',YEL,12)+C(-28,-34,8,INK)+C(28,-34,8,INK)+P('M-24 12Q0 -4 24 12','none',INK,7)+T(0,260,48,'Pope (Rome)'))
     +G(hx,500,1.05,henry()+T(0,248,48,'Henry VIII')+(t>f(.78)?G(0,-186-(1-cl((t-f(.78))/.3))*160,1.1,crown()):'')))
     +(t>f(.45)&&t<f(.66)?pop(t,f(.45),600,390,cross(1.6)+label(0,-120,300,'Mana!',RED,'#fff',52)):'')
     +(sp>0?fade(sp,P('M560 240L520 380L590 480L530 620L580 760','none',INK,24)+P('M560 240L520 380L590 480L530 620L580 760','none','#fff',10)):'')
     +pop(t,f(.8),290,830,label(0,0,480,'Church of England',GRN,'#fff',50));}
  return s+trick(t,f(.9),'6 shaadiyan, 1 naya Church')},
(t,f)=>{const two=t>f(.57),col=(x,age,p,ok,t0)=>pop(t,t0,x,560,card(420,440)+G(0,-60,1.05,p)+label(0,148,320,age,ok?GRN:RED,'#fff',56));
  let s=pop(t,f(.14),540,265,label(0,0,330,'1918',INK,YEL,66));
  if(!two)s+=col(300,'21 saal +',man(BLU),1,f(.2))+col(780,'30 saal +',lady('#7a4bc2','#5a3420'),0,f(.28))+pop(t,f(.42),780,815,label(0,0,480,'aur property ki shart',INK,'#fff',42))+pop(t,f(.42),300,815,label(0,0,420,'lagbhag sab mard',INK,'#fff',42))+pop(t,f(.36),540,560,C(0,0,58,RED,OUT)+T(0,34,96,'≠','#fff'));
  else{const k=back((t-f(.57))/.4+.2);s=G(540,265,k,label(0,0,330,'1928',INK,YEL,66))+G(0,0,1,G(300,560,1,card(420,440)+G(0,-60,1.05,man(BLU))+label(0,148,320,'21 saal +',GRN,'#fff',56))+G(780,560,1,card(420,440)+G(0,-60,1.05,lady('#7a4bc2','#5a3420'))+label(0,148,320,'21 saal +',GRN,'#fff',56)))+G(540,560,k,C(0,0,62,GRN,OUT)+T(0,34,96,'=','#fff'))}
  return s+trick(t,f(.8),two&&t>f(.8)?'1918 = kuch  |  1928 = barabar':'')},
(t,f)=>{const k=cl((t-f(.3))/(f(.55)-f(.3)));const bench=(c)=>[0,1,2].map(i=>R(-190,20+i*50,380,40,10,c,`stroke="${INK}" stroke-width="6"`)).join('');
  let s=pop(t,f(.06),290,530,card(460,560)+R(-230,-280,460,100,36,GRN,OUT)+T(0,-210,64,'COMMONS','#fff')+[-120,0,120].map((x,i)=>G(x,-60,.62,i%2?lady('#e08a00','#2b1d1a'):man([BLU,0,'#7a4bc2'][i]))).join('')+bench('#3b8f5c')+T(0,228,48,'aam log → MP'));
  s+=pop(t,f(.66),790,530,card(460,560)+R(-230,-280,460,100,36,'#a3263a',OUT)+T(0,-210,64,'LORDS','#fff')+[-120,0,120].map((x,i)=>G(x,-60,.62,(i%2?lady('#a3263a','#ddd'):man('#a3263a'))+P('M-66 80Q0 110 66 80','none','#fff',20))).join('')+bench('#a3263a')+T(0,228,42,'janta nahi chunti')+G(200,-250,1.1,cross()));
  if(t>f(.28)&&t<f(.66))s+=pop(t,f(.28),790,560,ballot()+G(0,mix(-190,-50,ease((k*2)%1)),1,R(-40,-50,80,70,6,'#fff',`stroke="${INK}" stroke-width="6"`)+P('M-18 -18L-4 -2L20 -34','none',GRN,10)),0);
  if(t>f(.42))s+=pop(t,f(.42),88,268,tick(1.1));
  return s+trick(t,f(.86),'Commons = common log = VOTE')},
(t,f)=>{const it=[[flag.sco,'St Andrew','Scotland','30 Nov',.05],[flag.stp,'St Patrick','N. Ireland','17 March',.3],[flag.dav,'St David','Wales','1 March',.58],[flag.eng,'St George','England','23 April',.78]];
  return it.map((x,i)=>pop(t,f(x[4]),540,300+i*160,card(900,140,i==0?'#fff1b8':CREAM)+G(-340,0,.95,x[0])+Lt(-220,-4,54,x[1])+Lt(-220,46,42,x[2],'#666a88')+label(285,0,270,x[3],i==0?GRN:INK,'#fff',48))).join('')+trick(t,f(.9),'Andrew ka X = Scotland ka flag')},
(t,f)=>{const g=ease((t-f(.12))/.9),X=v=>180+(v-1945)*240;let s=pop(t,f(.02),540,310,card(940,250)+P('M-360 20L360 20','none','#c9c2b0',16)+P(`M-360 20L${-360+720*g} 20`,'none',GRN,16)+[0,1,2,3].map(i=>C(-360+i*240,20,i%3?14:30,i==0?RED:i==3?GRN:'#fff',`stroke="${INK}" stroke-width="6"`)).join('')+T(-340,-42,60,'1945')+T(-290,96,40,'War khatam')+(g>.95?T(340,-42,72,'1948',GRN)+T(335,96,40,'NHS shuru'):'')+T(0,-30,46,'+ 3 saal',BLU));
  s+=pop(t,f(.33),540,660,R(-210,-150,420,320,16,'#fff',OUT)+R(-250,-170,500,40,12,BLU,OUT)+R(-120,-270,240,110,18,BLU,OUT)+T(0,-190,76,'NHS','#fff')+[-140,0,140].map(x=>R(x-38,-96,76,70,8,'#bfe4ff',`stroke="${INK}" stroke-width="6"`)).join('')+R(-52,30,104,140,8,'#8fc9f0',OUT)+G(-130,70,1,R(-14,-42,28,84,4,RED)+R(-42,-14,84,28,4,RED))+G(130,70,1,R(-14,-42,28,84,4,RED)+R(-42,-14,84,28,4,RED)));
  s+=pop(t,f(.72),175,640,G(0,0,.95,man('#2a9d9d'))+label(0,180,240,'Ameer',INK,'#fff',44)+T(0,-92,60,'£££','#fff'))+pop(t,f(.8),905,640,G(0,0,.95,lady('#d1497a','#2b1d1a'))+label(0,180,240,'Gareeb',INK,'#fff',44));
  return s+trick(t,f(.88),'War khatam 1945 + 3 = NHS 1948')}];
// ---------- quiz card ----------
function quiz(t,q,i,t0){
  const pick=t>at(q.a,.25),rev=t>(q.c==q.p?at(q.a,.9):at(q.e)+.05),lg=q.o.some(x=>x.length>9);
  let s=G(540,560,back((t-t0-.1)/.4),card(960,620)+R(-480,-310,960,150,36,INK)+T(0,-210,q.t.length>21?72:80,q.t,'#fff')
   +q.o.map((x,j)=>{const X=j%2?228:-228,Y=-50+Math.floor(j/2)*170,ok=rev&&j==q.c,bad=pick&&j==q.p&&(q.p!=q.c)&&t>at(q.a,1),sel=pick&&j==q.p&&!ok&&!bad;
     return G(X,Y,ok?1.06+.03*Math.sin(t*12):sel?1.04:1,R(-212,-66,424,132,30,ok?GRN:bad?RED:sel?YEL:'#fff',OUT)+C(-155,0,38,ok||bad?'#fff':YEL,`stroke="${INK}" stroke-width="6"`)+T(-155,17,48,'ABCD'[j])+T(42,lg?16:22,lg?42:64,x,ok||bad?'#fff':INK),bad?Math.sin(t*40)*2*cl(1-(t-at(q.a,1))*3):0,rev&&!ok&&!bad?'opacity=".45"':'')}).join(''));
  const w=L[q.q].t1+.1,z=L[q.a].t0;
  if(t>w&&t<z+.2){const u=cl((t-w)/(z-w));s+=G(540,784,1,R(-400,-20,800,40,20,'#fff',OUT)+R(-394,-14,788*(1-u),28,14,u>.66?RED:GRN)+T(0,68,48,`Socho... ${Math.max(1,3-Math.floor(u*3))}`))}
  return s;
}
function scoreBar(t){ // progress pips across the six questions
  return Q.map((q,i)=>{const done=t>(q.c==q.p?at(q.a,.9):at(q.a,1)),now=t>=TL.scenes[i+1]&&t<TL.scenes[i+2];
    return G(540+(i-2.5)*104,130,now?1.12:1,C(0,0,38,done?(q.c==q.p?GRN:RED):now?YEL:'#ffffffaa',`stroke="${INK}" stroke-width="7"`)+(done?(q.c==q.p?P('M-16 2L-4 14L18 -13','none','#fff',10):P('M-13 -13L13 13M13 -13L-13 13','none','#fff',10)):T(0,15,42,i+1)))}).join('');
}
function info(t,si){
  if(si==0){let s=G(540,480,back(t/.35+.3)*(1+.015*Math.sin(t*5)),card(900,400,BLU)+T(0,-66,96,'LIFE IN THE UK','#fff')+T(0,64,130,'6 SAWAAL',YEL)+T(0,142,56,'samajh ke yaad karo','#fff'),Math.sin(t*3)*1.2);
    for(let i=0;i<8;i++){const y=(i*170+t*190)%1000;s+=G(70+i*134,y+60,.9,T(0,0,90,'?','#fff'),Math.sin(t*3+i)*25,'opacity=".55"')}return s}
  if(si==7){const it=['UK = 4 desh, GB = 3','Henry VIII = 6 shaadiyan','Barabar vote = 1928','Commons = janta chunti hai','Scotland = St Andrew (30 Nov)','NHS = 1948'];
    let s=G(540,555,back((t-TL.scenes[7])/.4),card(920,650)+T(0,-236,76,'Screenshot le lo!')+it.map((x,i)=>pop(t,TL.scenes[7]+.3+i*.14,0,-160+i*78,G(-386,0,.6,tick())+Lt(-336,17,53,x))).join(''));
    s+=pop(t,at(22,.05),540,922,label(0,0,820,'Aapka score?   __ / 6   Comment karo!',RED,'#fff',46));
    for(let i=0;i<40;i++){const u=t-TL.scenes[7]-(i%5)*.12;if(u>0){const y=-60+u*(330+i*37%240);if(y<1900)s+=R((i*157)%W+Math.sin(u*3+i)*40,y,20,32,4,[RED,YEL,GRN,BLU,'#fff'][i%5],`transform="rotate(${u*200+i*40} ${(i*157)%W} ${y})"`)}}return s}
  const q=Q[si-1],t0=TL.scenes[si],sw=L[q.e].t0+(q.c==q.p?.75:1.15),ln=L[q.e],k=ease((t-sw)/.3);
  const f=x=>Math.max(sw+.12,ln.t0+(ln.t1-ln.t0)*x);
  return (k<1?G(-1150*k,0,1,quiz(t,q,si-1,t0)):'')+(k>0?EX[si-1](t,f):'');
}
function frame(t){
  let si=0;TL.scenes.forEach((s,i)=>{if(t>=s)si=i});const k=si?ease((t-TL.scenes[si])/.7):1;
  const tr=talkOf(t,'R'),tc=talkOf(t,'C'),tw=Math.sin(t*9),cIn=ease((t-at(2)+.3)/.45);
  const r={talk:tr,mood:'ok',lh:[-138,-180],rh:[138,-180]},c={talk:tc,lh:[-178,-170],rh:[178,-170]};
  if(t<at(2))Object.assign(r,{mood:'panic',lh:[-128,-452+tw*8],rh:[128,-452-tw*8],look:[Math.sin(t*5),-.3]});
  if(TL.lines.some(l=>l.s=='C'&&t>=l.t0&&t<l.t1)){const g=Math.floor(t/1.5)%3,e=Math.sin(t*4.5)*18;c.lh=g==1?[-205,-330+e]:[-215,-430+e];c.rh=g==2?[215,-430-e]:[178,-170]}
  if(tr>0)c.look=[-1,.2];
  if(si>=1&&si<=6){const q=Q[si-1],ok=q.c==q.p,z=L[q.a].t0;
    if(t>L[q.q].t1&&t<z)Object.assign(r,{look:[Math.sin(t*2.4),-.9],rh:[70,-345+Math.sin(t*8)*5]});
    else if(t>=z&&t<L[q.a].t1)r.rh=[180,-520+tw*8];
    else if(t>=L[q.a].t1&&t<at(q.e)+1.5)Object.assign(r,ok?{mood:'happy',hop:Math.abs(Math.sin(t*7))*38,lh:[-170,-560],rh:[170,-560]}:{mood:'sad',lh:[-128,-440],look:[.2,.4]});
    else if(t>at(q.e)+1.5)Object.assign(r,{look:[.3,-1],mood:t>at(q.e,.75)?'happy':'ok',hop:0});
  }
  if(si==7){Object.assign(r,{mood:'happy',rh:[175,-520+tw*22]});if(t<at(21,1))Object.assign(r,{hop:Math.abs(Math.sin(t*7))*38,lh:[-170,-560],rh:[170,-560]});Object.assign(c,{rh:[215,-440+tw*24],look:[0,0]})}
  const h=ease((t-at(2)+.35)/.6),out=si?1-cl((t-TL.scenes[si])/.2):0;
  let s=world(t,si,k);
  if(out>0)s+=G(540,560,out,G(-540,-560,1,info(TL.scenes[si]-.001,si-1)),0,`opacity="${out}"`);
  s+=info(t,si)+(si?scoreBar(t):'')+G(mix(1400,810,back(cIn)),1474,.58,chacha(t,c))+G(mix(540,270,h),1470,mix(1.0,.7,h),raju(t,r))+caption(t);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${s}`+R(0,H-12,W*cl(t/TL.D),12,0,RED)+'</svg>';
}
const draw=t=>{document.getElementById('r').innerHTML=frame(t)};
if(!location.hash)(function f(a){draw((a/1000)%TL.D);requestAnimationFrame(f)})(0);
