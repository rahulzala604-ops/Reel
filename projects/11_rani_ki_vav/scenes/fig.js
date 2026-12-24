// Carved figures as height maps: every limb is stacked shrinking blobs, so it comes out rounded like stone.
const q=(a,b,c,t)=>a*(1-t)*(1-t)+2*b*t*(1-t)+c*t*t;
const F={
 apsara:{l:[[.1,7.9,.18,8.2,.24,8.5,.36,.32],[-.1,7.5,0,6.6,.15,6.0,.92,.56],[.15,6.1,.3,5.6,.4,5.0,.56,1.02],[.05,4.9,-.35,3.2,.05,.7,.68,.27],[.8,4.9,1.5,3.2,.55,.6,.68,.27],[.1,.45,-.3,.2,-.7,.2,.24,.16],[.6,.4,1.0,.2,1.3,.2,.24,.16],
   [-.95,7.65,-2.2,6.9,-2.0,6.2,.36,.27],[-2.0,6.2,-1.5,5.6,-.75,5.35,.27,.18],[.8,7.7,1.7,7.4,2.1,8.1,.36,.27],[2.1,8.1,2.1,9.1,1.35,9.7,.26,.17]],
  c:[[.32,9.25,.64],[.33,8.95,.5],[-.25,9.65,.5],[-.45,7.05,.45],[.38,7.1,.45],[1.25,10.15,.5]]},
 vishnu:{l:[[0,7.9,0,8.2,0,8.5,.42,.36],[-.45,7.6,-.3,6.7,-.2,6.1,.85,.6],[.45,7.6,.3,6.7,.2,6.1,.85,.6],[0,6.1,0,5.6,0,5.0,.72,.98],[-.45,4.9,-.6,3,-.45,.6,.68,.34],[.45,4.9,.6,3,.45,.6,.68,.34],[-.5,.4,-.8,.2,-1.1,.2,.26,.18],[.5,.4,.8,.2,1.1,.2,.26,.18],
   [0,9.7,0,10.4,0,11.3,.62,.26],[-1,7.7,-2,7.9,-2.35,8.5,.36,.27],[-2.35,8.5,-2.5,9.1,-2.45,9.5,.26,.18],[1,7.7,2,7.9,2.35,8.5,.36,.27],[2.35,8.5,2.5,9.1,2.45,9.5,.26,.18],
   [-1.05,7.5,-1.9,6.7,-1.95,5.8,.36,.27],[-1.95,5.8,-2.1,5.2,-2.1,4.8,.26,.18],[1.05,7.5,1.9,6.7,1.95,5.8,.36,.27],[1.95,5.8,2.1,5.2,2.1,4.8,.26,.18],[2.15,4.7,2.15,2.6,2.15,.5,.16,.42]],
  c:[[0,9.25,.66],[0,8.95,.52],[-2.45,10.1,.58],[2.45,10,.4],[2.45,10.4,.22],[-2.1,4.4,.36]],halo:1},
 devi:{l:[[0,7.9,0,8.2,.04,8.5,.36,.32],[-.05,7.5,0,6.7,.05,6.05,.95,.56],[.05,6.1,.1,5.6,.1,5,.56,1.05],[-.3,4.9,-.7,3,-.35,.6,.72,.3],[.55,4.9,.8,3,.45,.6,.72,.3],[-.35,.4,-.7,.2,-1,.2,.24,.16],[.45,.4,.8,.2,1.1,.2,.24,.16],[0,9.7,0,10.2,0,10.8,.56,.2],
   [-.95,7.6,-1.9,6.9,-1.9,6.4,.36,.27],[-1.9,6.4,-2,7,-1.75,7.6,.26,.2],[.95,7.6,1.8,6.8,1.75,5.9,.36,.27],[1.75,5.9,1.8,5.3,1.7,4.9,.26,.18],[1.7,4.7,1.9,3.4,1.75,2.4,.1,.08]],
  c:[[.05,9.25,.64],[.05,8.95,.5],[-.42,7.1,.45],[.45,7.1,.45],[1.7,4.6,.4],[-1.75,7.9,.28]],halo:1}};
export function figure(g,x,y,h,kind='apsara',flip=1,lo=70,hi=250,N=14){
 const f=F[kind],u=h/11.5;g.save();g.translate(x,y);g.scale(u*flip,-u);
 if(f.halo){for(let k=0;k<3;k++){g.fillStyle=`rgb(${[lo+22,lo+45,lo+18].map(v=>v)[k]},${[lo+22,lo+45,lo+18][k]},${[lo+22,lo+45,lo+18][k]})`;g.beginPath();g.ellipse(0,9.3,[1.75,1.6,1.3][k],[1.9,1.75,1.45][k],0,0,7);g.fill()}}
 for(let k=0;k<N;k++){const v=k/N,s=Math.sqrt(1-v*v),c=Math.round(lo+30+(hi-lo-30)*v);g.fillStyle=`rgb(${c},${c},${c})`;
  for(const[a,b,c1,d,e,i,r0,r1]of f.l){for(let t=0;t<=1.001;t+=.05){g.beginPath();g.arc(q(a,c1,e,t),q(b,d,i,t),(r0+(r1-r0)*t)*s,0,7);g.fill()}}
  for(const[a,b,r]of f.c){g.beginPath();g.arc(a,b,r*s,0,7);g.fill()}}
 // ornament: necklace, girdle, bands, skirt folds, face
 g.lineCap='round';const line=(w,c,...p)=>{g.lineWidth=w;g.strokeStyle=`rgb(${c},${c},${c})`;g.beginPath();g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=4)g.quadraticCurveTo(p[i],p[i+1],p[i+2],p[i+3]);g.stroke()};
 const o=kind=='apsara'?.35:0;
 for(const[d,w]of[[0,.1],[.28,.08],[.75,.07]])line(w,hi*.98,-.62,7.95-d*.25,0,7.5-d*1.3,.62,7.95-d*.25);
 for(let i=0;i<3;i++)line(.1,i%2?lo+60:hi*.99,-.95+o,5.3-i*.17,o,4.95-i*.2,1.0+o,5.35-i*.17);
 for(let i=-4;i<=4;i++)line(.06,lo+50,o+i*.2,4.7,o*.8+i*.24,3.6,o*.4+i*.22,2.6);
 const hx=kind=='apsara'?.32:0;line(.05,lo+130,hx-.36,9.16,hx-.22,9.1,hx-.1,9.16);line(.05,lo+130,hx+.36,9.16,hx+.22,9.1,hx+.1,9.16);line(.07,hi,hx,9.3,hx,9.1,hx,9.02); // worn stone face
 line(.12,hi,hx-.55,9.5,hx,9.75,hx+.55,9.5);
 if(kind=='vishnu'){g.lineWidth=.12;for(const r of[.45,.25]){g.strokeStyle=`rgb(${lo+60},${lo+60},${lo+60})`;g.beginPath();g.arc(-2.45,10.1,r,0,7);g.stroke()}for(let i=0;i<4;i++)line(.08,lo+80,-.5+i*.06,9.9+i*.33,0,10.05+i*.33,.5-i*.06,9.9+i*.33);line(.14,hi*.95,-.9,6.4,-1.2,4,0,3.2,1.2,4,.9,6.4)}
 g.restore()}
// a carved wall: cols of niches between moulded pillars
export function wall(G0,w,h,...a){const c=document.createElement('canvas');c.width=w;c.height=h;wall0(c.getContext('2d'),w,h,...a);G0.filter=`blur(${h/420}px)`;G0.drawImage(c,0,0);G0.filter='none'}
function wall0(g,w,h,cols=4,kinds=['vishnu','apsara','devi','apsara']){
 const G=v=>`rgb(${v},${v},${v})`;g.fillStyle=G(120);g.fillRect(0,0,w,h);const e=h/512;
 for(const[y,hh,v]of[[0,14,190],[14,10,90],[24,20,165],[h/e-52,14,170],[h/e-38,10,90],[h/e-28,28,200]]){g.fillStyle=G(v);g.fillRect(0,y*e,w,hh*e)}
 for(let x=0;x<w;x+=22*e){g.fillStyle=G(215);g.beginPath();g.arc(x+11*e,34*e,8*e,0,7);g.fill();g.fillStyle=G(110);g.beginPath();g.arc(x+11*e,34*e,3.5*e,0,7);g.fill();
  g.fillStyle=G(150);g.beginPath();g.moveTo(x+2*e,h-4*e);g.lineTo(x+11*e,h-24*e);g.lineTo(x+20*e,h-4*e);g.fill()}
 for(let i=0;i<cols;i++){const cw=w/cols,x=i*cw,m=x+cw/2,big=i%2==0,nw=cw*(big?.36:.31),t=big?62*e:84*e,b=h-56*e;
  for(let k=0;k<5;k++){g.fillStyle=G(130+k*16);const pw=cw*.07*(1-k/6);for(const s of[x,x+cw])g.fillRect(s-pw,48*e,pw*2,h-100*e)}
  for(let y=70*e;y<h-70*e;y+=38*e)for(const s of[x,x+cw]){g.fillStyle=G(225);g.fillRect(s-cw*.085,y,cw*.17,6*e);g.fillStyle=G(100);g.fillRect(s-cw*.08,y+6*e,cw*.16,3*e)}
  const arch=(p,v)=>{g.fillStyle=G(v);g.beginPath();g.moveTo(m-nw-p,b);g.lineTo(m-nw-p,t+70*e);g.bezierCurveTo(m-nw-p,t+20*e,m-nw*.3,t+18*e,m,t-p);g.bezierCurveTo(m+nw*.3,t+18*e,m+nw+p,t+20*e,m+nw+p,t+70*e);g.lineTo(m+nw+p,b);g.fill()};
  arch(9*e,205);arch(4*e,150);arch(0,42);g.fillStyle=G(175);g.fillRect(m-nw*.7,b-12*e,nw*1.4,12*e);
  figure(g,m,b-12*e,(b-t)*(big?.9:.86),kinds[i%kinds.length],i%4==3?-1:1,46,245)}}
