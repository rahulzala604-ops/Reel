/* Runs in the page after stage.js and demos.js: turns one demo into frames with a fixed camera and gym props. */
const DEMO=(()=>{
const R=Math.PI/180,cl=(x,a,b)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>typeof a==="number"&&typeof b==="number"?a+(b-a)*t:Array.isArray(a)&&Array.isArray(b)&&typeof a[0]==="number"?a.map((x,i)=>x+(b[i]-x)*t):a;
const FLATH=new Set(["wallpush","incpush","decpush","pike","pikebox","benchdip","benchdip2","handstand"]);
const DEF={kz:12.5,az:12.5,tw:0,lb:0,sg:0,c:0,es:-1};
const two=(p,q,a,b,side)=>{const dx=q[0]-p[0],dy=q[1]-p[1],D=cl(Math.hypot(dx,dy),Math.abs(a-b)+.1,a+b-.05),t=Math.atan2(dy,dx),k=Math.acos(cl((a*a+D*D-b*b)/(2*a*D),-1,1)),e=t+side*k,m=[p[0]+a*Math.cos(e),p[1]+a*Math.sin(e)],w=[p[0]+D*Math.cos(t),p[1]+D*Math.sin(t)];return[e/R,Math.atan2(w[1]-m[1],w[0]-m[0])/R]};
function solve(key,a,b,t){const B={...a,...b},P={};for(const k in B){const x=k in a?a[k]:DEF[k]??(k==="ft"?0:B[k]);P[k]=lerp(x,B[k],t)}
  const L=HUMAN.L;if(P.hip){[P.s,P.t]=two([0,0],P.hip,L.s,L.t,-1);if(P.t<P.s-170)P.t+=360}
  const d=x=>[Math.cos(x*R),Math.sin(x*R)],K=[L.s*d(P.s)[0],L.s*d(P.s)[1]],H=[K[0]+L.t*d(P.t)[0],K[1]+L.t*d(P.t)[1]],S=[H[0]+L.b*d(P.b)[0],H[1]+L.b*d(P.b)[1]];
  if(P.a){const q=two(H,P.a,L.t,L.s,1);P.l2=[q[0],q[1],P.f2??0]}
  if(P.H){if(FLATH.has(key)){P.hand=P.H[0]-S[0];P.hy=P.H[1]}else{const k=(L.u+L.f)/58;P.ht=[(P.H[0]-S[0])/k,(S[1]-P.H[1])/k]}}
  if(P.es==null)P.es=-1;if(P.u==null&&P.ht==null&&P.hand==null&&P.fore==null){P.u=P.f=-90}
  return P}
const ball=(J,L)=>{const a=J.ft*R;return[J.A[0]+13*Math.cos(a)+(L.ah-.8)*Math.sin(a),J.A[1]+13*Math.sin(a)-(L.ah-.8)*Math.cos(a)]};
const VERT={tooth:0};
/* props that only the library needs; c comes from stage.js build() */
function fx(c,P,pr,mem){const{T,m,G,h,J,mesh,rod,box,floor,mid,gr,v,pts}=c,V3=(x,y,z)=>new T.Vector3(x,y,z),L=HUMAN.L,A=J.A,H=v(h.hipc),S=v(h.shc),dir=S.clone().sub(H).normalize(),bk=V3(dir.y>0||Math.abs(dir.x)>.9?-dir.y:-dir.y,dir.x,0);
  const once=(k,f)=>mem[k]??(mem[k]=f()),W=v=>v.clone().add(V3(c.ox,c.oy,0)),U=v=>v.clone().sub(V3(c.ox,c.oy,0));  /* world of frame 0 <-> this frame */
  const slab=(a,b,th,w,mat)=>{const d=b.clone().sub(a),x=mesh(G.box,mat);x.position.copy(a).addScaledVector(d,.5);x.scale.set(d.length(),th,w);x.rotation.z=Math.atan2(d.y,d.x);return x};
  const post=(x,y,z=0,w=7)=>{if(y-floor<4)return;box(x,(y+floor)/2,z,w,y-floor,w,m.frame);box(x,floor+1.5,z,w+22,3,26,m.frame)};
  const str=(a,b,metal)=>rod(a,b,metal?.5:1.05,metal?m.ring:m.band,1);
  const db=(p,ax,r=6)=>{const q=k=>p.clone().addScaledVector(ax,k);rod(q(-8),q(8),1.5,m.metal);for(const s of[-1,1]){rod(q(s*7),q(s*15),r,m.plate);rod(q(s*15),q(s*15.5),r*.6,m.ring)}};
  const an=h.an.map(v),kn=h.kn.map(v),hand=i=>gr[i].clone();
  const glass=new T.MeshStandardMaterial({color:0x3a404c,transparent:true,opacity:.42,roughness:.9});
  const bandM=m.band.clone();bandM.side=T.DoubleSide;const D={
   wall:([x])=>box(x+2,floor+92,-22,4,184,120,glass),
   wallb:()=>{const x=once("wb",()=>W(V3(Math.min(S.x,H.x)-16,0,0)).x)-c.ox;box(x,floor+100,0,4,200,150,glass)},
   wallf:()=>box(A[0]-13,floor+100,0,4,200,150,glass),
   wallt:()=>box(gr[0].x+7,floor+92,-22,4,184,120,glass),
   box:([x,hh,w])=>box(x,floor+hh/2,0,w,hh,62,m.pad),
   hbox:([dx,w])=>{const q=once("hb",()=>[W(V3((h.wr[0][0]+h.wr[1][0])/2+dx,0,0)).x,W(V3(0,J.gy,0)).y]),y=q[1]-c.oy;box(q[0]-c.ox,(y+floor)/2,0,w,y-floor,74,m.pad)},
   cop:()=>{const q=once("cp",()=>W(an[0].clone().add(V3(12,-6.5,0)))),p=U(q);box(p.x-6,p.y-2.5,p.z,44,5,34,m.pad);for(const z of[-14,14])for(const x of[-22,10])box(p.x+x,(p.y-5+floor)/2,p.z+z,4,p.y-5-floor,4,m.frame)},
   loop:()=>{const f=.24,a=[0,1].map(i=>kn[i].clone().lerp(v(h.hip[i]),f)),d=[0,1].map(i=>v(h.hip[i]).sub(kn[i]).normalize()),ps=[],ix=[],N=72,ce=a[0].clone().lerp(a[1],.5),w=a[0].distanceTo(a[1])/2,ax=a[0].clone().sub(a[1]).normalize(),dm=d[0].clone().add(d[1]).normalize(),nn=new T.Vector3().crossVectors(ax,dm).normalize();
     for(let i=0;i<=N;i++){const t=i/N*2*Math.PI,cz=Math.cos(t),p=ce.clone().addScaledVector(ax,(Math.abs(cz)>.02?Math.sign(cz)*w:0)+cz*8.6).addScaledVector(nn,Math.sin(t)*8.8);for(const k of[-2.6,2.6]){const q=p.clone().addScaledVector(dm,k);ps.push(q.x,q.y,q.z)}if(i<N){const q=i*2;ix.push(q,q+1,q+2,q+2,q+1,q+3)}}
     const g=new T.BufferGeometry();g.setAttribute("position",new T.Float32BufferAttribute(ps,3));g.setIndex(ix);g.computeVertexNormals();mesh(g,bandM)},
   sled2:()=>{const d=an[0].clone().sub(kn[0]).setZ(0).normalize(),t=V3(-d.y,d.x,0),b=ball(J,L),q=V3(b[0],b[1],0).addScaledVector(d,3);slab(q.clone().addScaledVector(t,-30),q.clone().addScaledVector(t,22),4,60,m.frame);for(const z of[-40,40])rod(V3(q.x,q.y,z).addScaledVector(d,6),V3(q.x,q.y,z).addScaledVector(d,11),17,m.plate)},
   under:([x,w])=>{const y=A[1]-L.ah;const p=once("un",()=>[W(V3(x,0,0)).x,W(V3(0,y,0)).y]);const top=p[1]-c.oy,xx=p[0]-c.ox;box(xx,(top+floor)/2,0,w,top-floor,58,m.pad)},
   step:()=>{const b=ball(J,L);box(b[0]+7,(b[1]-1.5+floor)/2,0,22,b[1]-1.5-floor,52,m.pad)},
   line:([dx,dy,metal])=>{const q=once("ln",()=>W(mid.clone().add(V3(dx,dy,0)))),e=U(q);for(const i of[0,1])str(hand(i),V3(e.x,e.y,metal?0:hand(i).z*.35),metal)},
   side:([dx,dy])=>{const q=once("sd",()=>W(mid.clone().add(V3(dx,dy,-190))));str(mid,U(q))},
   feet:()=>{for(const i of[0,1]){const f=an[i].clone();f.y-=L.ah-1;f.x+=6;str(hand(i),f)}},
   feetb:()=>{for(const i of[0,1]){const s=S.clone().add(V3(-15,-6,hand(i).z*1.5)),f=an[i].clone();f.y-=L.ah-1;f.x-=2;str(hand(i),s);str(s,V3(f.x-9,f.y,f.z))}},
   hands:()=>str(hand(0),hand(1)),
   handles:()=>{for(const i of[0,1]){const p=hand(i);rod(p.clone().add(V3(0,-7,0)),p.clone().add(V3(0,9,0)),1.7,m.metal);rod(p.clone().add(V3(0,9,0)),V3(p.x-6,p.y+34,p.z*1.25),1.7,m.frame);rod(V3(p.x-6,p.y+34,p.z*1.25),V3(H.x-22,p.y+44,p.z*1.1),1.7,m.frame)}},
   back:()=>{const o=bk.clone().multiplyScalar(15.5),a=H.clone().addScaledVector(dir,3).add(o),b=S.clone().addScaledVector(dir,16).add(o);slab(a,b,6.5,32,m.pad);const q=a.clone().lerp(b,.4).addScaledVector(bk,5);rod(q,V3(q.x,floor,0),3,m.frame);box(q.x,floor+1.5,0,40,3,30,m.frame)},
   seat:()=>{const top=H.y-11.5;box(H.x+8,top-3,0,42,6,32,m.pad);post(H.x+8,top-6)},
   pelvis:()=>{const top=h.seatY+1.2;box(H.x+4,top-3,0,40,6,34,m.pad);post(H.x+4,top-6)},
   db1:()=>{const p=mid.clone(),up=P.b>60&&gr[0].y>S.y-20?V3(0,1,0):V3(0,1,0);db(p.clone().add(V3(0,gr[0].y>S.y-20?2:-6,0)),up,8)},
   db1n:()=>db(hand(0),v(h.axR).normalize()),
   wheel:()=>{rod(V3(mid.x,mid.y,-15),V3(mid.x,mid.y,15),1.5,m.metal);rod(V3(mid.x,mid.y,-2.5),V3(mid.x,mid.y,2.5),9.5,m.plate);rod(V3(mid.x,mid.y,-2.8),V3(mid.x,mid.y,2.8),4,m.plateR)},
   stick:()=>rod(V3(mid.x,mid.y,-24),V3(mid.x,mid.y,24),1.5,m.metal),
   mine:()=>{const b=once("mi",()=>W(V3(mid.x+88,floor+4,0)));const e=U(b),d=e.clone().sub(mid).normalize();rod(mid.clone().addScaledVector(d,-12),e,1.6,m.metal);rod(mid.clone().addScaledVector(d,10),mid.clone().addScaledVector(d,15),14,m.plate)},
   sled:()=>{const a=J.ft*R,n=V3(Math.sin(a),-Math.cos(a),0),t=V3(Math.cos(a),Math.sin(a),0),q=an[0].clone().setZ(0).addScaledVector(n,L.ah+2).addScaledVector(t,5);slab(q.clone().addScaledVector(t,-26),q.clone().addScaledVector(t,26),4,60,m.frame);for(const z of[-24,24])rod(V3(q.x,q.y,z),V3(q.x,q.y,z).addScaledVector(n,34),2,m.metal);for(const z of[-40,40])rod(V3(q.x,q.y,z).addScaledVector(n,6),V3(q.x,q.y,z).addScaledVector(n,11),17,m.plate)},
   ankleb:()=>{for(const i of[0,1])str(an[i].clone().add(V3(0,3,0)),V3(H.x+8,floor+6,an[i].z))},
   ankle:([dx,both,me])=>{const q=once("ak",()=>W(an[1].clone().add(V3(dx,both?4:-6,0))));for(const i of both?[0,1]:[1])str(an[i].clone().add(V3(0,3,0)),U(q),me)},
   anklez:([z,me])=>{const q=once("az",()=>W(V3(an[1].x,floor+10,z)));str(an[1].clone().add(V3(0,3,0)),U(q),me);const p=an[1].clone();rod(p.clone().add(V3(0,1,0)),p.clone().add(V3(0,6,0)),6.2,m.band)},
   shin:()=>roll(1),shin2:()=>roll(-1),
   ball:()=>{const p=kn[0].clone().lerp(kn[1],.5),w=Math.abs(kn[0].z-kn[1].z)/2;const x=mesh(G.sph,m.plateR);x.position.copy(p).add(V3(3,2,0));x.scale.set(9.5,9.5,Math.max(4,w-4.5))},
   kneepads:([s])=>{for(const k of kn){const z=k.z+Math.sign(k.z)*(s>0?9.5:-9);if(s<0&&Math.abs(k.z)<10)continue;box(k.x-3,k.y+1,z,19,17,5,m.pad)}for(const k of kn)rod(V3(k.x-6,k.y-4,k.z+Math.sign(k.z)*(s>0?12:-11)),V3(H.x+4,floor+10,k.z*.2),1.8,m.frame)},
   post:([x])=>{const X=once("po",()=>W(V3(mid.x+3,0,0)).x)-c.ox;box(X,floor+105,0,9,210,9,m.frame)},
   rod:()=>{rod(V3(mid.x,mid.y,-62),V3(mid.x,mid.y,62),1.9,m.metal);for(const z of[-62,62])rod(V3(mid.x,floor,z),V3(mid.x,mid.y+3,z),3,m.frame)},
   hipbar:()=>{const p=H.clone().addScaledVector(bk,-15).addScaledVector(dir,-3);rod(V3(p.x,p.y,-82),V3(p.x,p.y,82),1.45,m.metal);rod(V3(p.x,p.y,-17),V3(p.x,p.y,17),4.2,m.pad);for(const s of[-1,1]){rod(V3(p.x,p.y,s*58),V3(p.x,p.y,s*63),17,m.plate);rod(V3(p.x,p.y,s*64),V3(p.x,p.y,s*67.6),12,m.plateR)}},
   bench2:()=>{const p=once("b2",()=>{const q=S.clone().addScaledVector(bk,13);return W(V3(q.x-9,0,0)).x});const top=mem.b2y??(mem.b2y=W(V3(0,S.y-15,0)).y),x=p-c.ox,y=top-c.oy;box(x-4,(y+floor)/2,0,34,y-floor,110,m.pad)},
   prone:()=>{const top=h.parts.filter(p=>p.n==="tank").reduce((m,p)=>{for(let i=1;i<p.pos.length;i+=3)if(p.pos[i]<m)m=p.pos[i];return m},1e9)+1.4;box((S.x+H.x)/2+6,top-3,0,S.x-H.x+58,6,32,m.pad);for(const x of[H.x-8,S.x+18])post(x,top-6)},
   heel:()=>{const p=an[0].clone().lerp(an[1],.5);rod(V3(p.x+3,p.y+9,-26),V3(p.x+3,p.y+9,26),5,m.pad);for(const z of[-24,24])rod(V3(p.x+3,floor,z),V3(p.x+3,p.y+9,z),2,m.frame)},
   shpads:()=>{for(const i of[0,1]){const p=v(h.sh[i]);slab(V3(p.x-12,p.y+10,p.z),V3(p.x+14,p.y+10,p.z),6,12,m.pad)}const q=v(h.sh[0]);rod(V3(q.x-12,q.y+12,0),V3(q.x-34,q.y+12,0),2.5,m.frame);rod(V3(q.x-34,floor,0),V3(q.x-34,q.y+14,0),3,m.frame);rod(V3(q.x-12,q.y+12,-22),V3(q.x-12,q.y+12,22),2.2,m.frame)},
   towel:()=>{const p=an[0];box(p.x+2,floor+.9,0,34,1.6,46,m.band)},
   roman:()=>{const td=H.clone().sub(kn[0].clone().setZ(0)).normalize(),f=V3(td.y,-td.x,0),q=H.clone().addScaledVector(td,-15).addScaledVector(f,14.5);slab(q.clone().addScaledVector(td,-13),q.clone().addScaledVector(td,13),7,38,m.pad);rod(q.clone().addScaledVector(f,3),V3(q.x+4,floor,0),3,m.frame);const a=an[0].clone().setZ(0);rod(V3(a.x-7,a.y+8,-22),V3(a.x-7,a.y+8,22),4.2,m.pad);rod(V3(a.x-7,a.y+8,0),V3(a.x-12,floor,0),2.4,m.frame);rod(V3(a.x-12,floor+2,0),V3(q.x+8,floor+2,0),2.6,m.frame);const s=an[0].clone();slab(V3(s.x-4,s.y-L.ah-2,0),V3(s.x+22,s.y-L.ah-2,0),3,44,m.frame)},
   far:()=>{const p=hand(1),y=p.y-4;box(p.x-4,y-3,-26,70,6,30,m.pad);for(const x of[p.x-32,p.x+24])box(x,(y-6+floor)/2,-26,6,y-6-floor,6,m.frame)}};
  function roll(s){const a=an[0].clone().lerp(an[1],.5),k=kn[0].clone().lerp(kn[1],.5),d=a.clone().sub(k).normalize(),n=V3(-d.y,d.x,0).multiplyScalar(s),p=a.clone().addScaledVector(d,-5).addScaledVector(n,9.5);rod(p.clone().setZ(-20),p.clone().setZ(20),4.4,m.pad);const e=k.clone().addScaledVector(n,3);rod(p.clone().setZ(-22),e.clone().setZ(-22),1.6,m.frame);rod(p.clone().setZ(22),e.clone().setZ(22),1.6,m.frame)}
  for(const[n,...a]of pr)D[n](a)}
const FIST=new Set(["line","side","feet","feetb","hands","handles","wheel","stick","rod","post","db1","db1n","mine"]);
function frames(d,n){const[key,a,b,o]=d,T=THREE,pr=o.pr||[],mem={},L=HUMAN.L,out=[];let f0=null,a0=null;
  const up=pr.some(p=>["pelvis","prone"].includes(p[0]))?34:pr.some(p=>p[0]==="step")?0:0;
  for(let i=0;i<n;i++){const t=n<2?0:i/(n-1),e=o.hold?0:t*t*(3-2*t),P=solve(key,a,b,e);
    if(o.hold)P.c=(P.c||0)+Math.sin(t*Math.PI)*1.1;
    if(pr.some(p=>FIST.has(p[0])))P.fist=1;if(key==="wallpush"||key==="wallslide"||key==="calf")P.wallh=1;
    const J=STAGE.joints(P).J;let q=pr.some(p=>p[0]==="step")||o.ballfix?ball(J,L):o.an?J[o.an]:null;if(o.an==="W"&&P.hand!=null)q=J.W;
    if(!i){const g=STAGE.build(P,"ok");f0=(P.air?g.userData.h.my-P.air:g.userData.h.my)-up-(o.dn||0);if(pr.some(p=>p[0]==="step"))f0=ball(J,L)[1]-15;STAGE.free(g);a0=q}
    if(q){P.ox=a0[0]-q[0];P.oy=a0[1]-q[1];P.fl=f0-P.oy}else{P.ox=0;P.oy=0;P.fl=o.dn?f0:null;if(up&&!q)P.fl=f0}
    P.fx=c=>fx(c,P,pr,mem);out.push(STAGE.build(P,"ok"))}
  const pts=out.flatMap(g=>g.userData.pts);const flat=out.some(g=>g.userData.flat);
  return out.map(g=>{g.userData.pts=pts;return{g,az:o.az??.42,el:o.el??(flat?.26:.13),fill:.9,k:"ok"}})}
return{frames,solve}})();
