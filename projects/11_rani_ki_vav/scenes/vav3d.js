// 3D stepwell, drawn in code. Units = metres. A simplified illustration, not a survey model.
import * as T from 'three';
import{wall,figure}from'./fig.js';
export function makeVav(W=1920,H=1080){
 const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true}); r.setSize(W,H,false);
 r.shadowMap.enabled=true; r.shadowMap.type=T.PCFShadowMap; r.toneMapping=T.ACESFilmicToneMapping;
 r.outputColorSpace=T.SRGBColorSpace;
 const s=new T.Scene(), cam=new T.PerspectiveCamera(50,W/H,.1,600);
 let seed=7; const R=()=>(seed=(seed*16807)%2147483647)/2147483647;
 // stone and carved textures
 const tex=(w,h,f,rep)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);
  const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;if(rep)t.repeat.set(...rep);t.anisotropy=8;return t};
 const grit=(g,w,h,n)=>{for(let i=0;i<n;i++){g.fillStyle=`rgba(${R()<.5?'0,0,0':'255,235,200'},${R()*.09})`;const k=1+R()*7;g.fillRect(R()*w,R()*h,k*2,k)}};
 const stoneF=(g,w,h)=>{g.fillStyle='#b9a283';g.fillRect(0,0,w,h);grit(g,w,h,5000);g.strokeStyle='rgba(40,25,10,.45)';g.lineWidth=3;
  for(let y=0;y<h;y+=64){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke();for(let x=(y/64%2)*64;x<w;x+=128){g.beginPath();g.moveTo(x,y);g.lineTo(x,y+64);g.stroke()}}};
 const carveH=(g,w,h)=>{wall(g,w,h,4)};
 const carveC=(g,w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const k=c.getContext('2d');wall(k,w,h,4);const d=k.getImageData(0,0,w,h),p=d.data;
  for(let i=0;i<p.length;i+=4){const v=p[i]/255,f=.42+.62*Math.min(1,v*1.25);p[i]=205*f;p[i+1]=172*f;p[i+2]=130*f}g.putImageData(d,0,0);grit(g,w,h,6000)};
 const st=tex(512,512,stoneF), ca=(()=>{const a=tex(2048,1024,carveC),b=tex(2048,1024,carveH);b.colorSpace=T.NoColorSpace;return[a,b]})();
 st.colorSpace=ca[0].colorSpace=T.SRGBColorSpace;
 const M=new T.MeshStandardMaterial({map:st,bumpMap:st,bumpScale:1.5,roughness:.95});
 const C=new T.MeshStandardMaterial({map:ca[0],bumpMap:ca[1],bumpScale:5,roughness:.9});
 const box=(w,h,d,x,y,z,m=M)=>{const g=new T.BoxGeometry(w,h,d);const uv=g.attributes.uv,n=g.attributes.normal; // world-scale uv
  for(let i=0;i<uv.count;i++){const nx=Math.abs(n.getX(i)),ny=Math.abs(n.getY(i));const a=nx>.5?d:w,b=ny>.5?d:h;const q=m===C?[7.2,3.6]:[4,4];uv.setXY(i,uv.getX(i)*a/q[0],uv.getY(i)*b/q[1])}
  const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;s.add(o);return o};
 const L=52,D=23,LV=3.6; const fl=x=>{ // floor height at x (0..-52), flights with landings
  const u=T.MathUtils.clamp(-x/47,0,1)*4,k=Math.min(3,Math.floor(u)),f=T.MathUtils.clamp((u-k)/.72,0,1);return -D*(k+f)/4};
 const hw=k=>10-k*.85;
 for(let x=-.25;x>-L;x-=.5){const y=fl(x);const k=Math.min(6,Math.floor(-y/LV));box(.5,1.2,2*hw(k)+1.6,x,y-.6,0)}
 for(let k=0;k<7;k++){ // terraced side walls, only where the floor lies below them
  let x0=0;while(x0>-L&&fl(x0)>-k*LV-.6)x0-=.5;const len=L+x0,mid=(x0-L)/2;if(len<1)continue;
  for(const z of[-1,1]){box(len,LV,3,mid,-k*LV-LV/2,z*(hw(k)+1.5),C);box(len,.35,3.5,mid,-k*LV-.12,z*(hw(k)+1.55))}}
 for(const px of[-13.5,-25,-36.5,-47.5]){ // pillared pavilions
  const y0=fl(px),n=Math.max(1,Math.round(-y0/LV));
  for(let k=0;k<n;k++){const top=-k*LV,wz=hw(k)-.2,h=(k==n-1?top-y0:LV);
   for(const dx of[-2,0,2])for(let j=0;j<4;j++){const z=-wz+wz*2*(j+.5)/4;box(.55,h,.55,px+dx,top-h/2,z);box(1,.35,1,px+dx,top-.75,z);box(.8,.5,.8,px+dx,top-h+.25,z);box(.75,.3,.75,px+dx,top-h*.5,z)}
   box(5.6,.55,2*wz+.6,px,top-.28,0)}}
 // well shaft
 const wx=-57.6;{const c1=ca[0].clone(),c2=ca[1].clone();for(const t of[c1,c2]){t.repeat.set(4.4,8.3);t.needsUpdate=true}
  const g=new T.CylinderGeometry(5,5,30,72,1,true,Math.PI/2+.62,Math.PI*2-1.24);const o=new T.Mesh(g,new T.MeshStandardMaterial({map:c1,bumpMap:c2,bumpScale:5,side:T.DoubleSide,roughness:.9}));o.position.set(wx,-15,0);o.receiveShadow=true;s.add(o);
  for(let k=0;k<8;k++){const q=new T.Mesh(new T.TorusGeometry(5,.16,6,72),M);q.rotation.x=Math.PI/2;q.position.set(wx,-k*LV,0);s.add(q)}}
 for(const z of[-1,1])box(2.4,30,8,-53.0,-15,z*7.0);
 // land
 const tops=[];s.traverse(o=>{if(o.isMesh&&o.geometry.type=='BoxGeometry'&&o.position.y>-.4&&o.geometry.parameters.height<.6)tops.push(o)});
 const sh=new T.Shape([[-400,-300],[300,-300],[300,300],[-400,300]].map(a=>new T.Vector2(...a)));
 sh.holes.push(new T.Path([[0,-10],[0,10],[-52,10],[-52,-10]].map(a=>new T.Vector2(...a))));const wp=new T.Path();wp.absarc(wx,0,5,0,Math.PI*2);sh.holes.push(wp);
 const gt=tex(1024,1024,(g,w,h)=>{g.fillStyle='#7a6a4b';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){g.fillStyle=`rgba(${R()<.5?'50,58,28':R()<.5?'150,125,85':'60,45,28'},${R()*.35})`;g.beginPath();g.arc(R()*w,R()*h,1+R()*9,0,7);g.fill()}});gt.colorSpace=T.SRGBColorSpace;gt.repeat.set(.04,.04);
 const land=new T.Mesh(new T.ShapeGeometry(sh,48),new T.MeshStandardMaterial({map:gt,roughness:1}));land.rotation.x=-Math.PI/2;land.receiveShadow=true;s.add(land);
 // silt / water surfaces
 const sg=new T.PlaneGeometry(53,20,120,46),sp=sg.attributes.position;for(let i=0;i<sp.count;i++){const x=sp.getX(i),y=sp.getY(i);sp.setZ(i,(Math.sin(x*.55+y*.4)+Math.sin(x*.21-y*.7)+Math.sin(x*1.3+y*1.1)*.4)*.28+Math.abs(y)*.09)}sg.computeVertexNormals();
 const gt2=gt.clone();gt2.repeat.set(3,1.2);gt2.needsUpdate=true;
 const silt=new T.Mesh(sg,new T.MeshStandardMaterial({map:gt2,color:0xd8b98a,roughness:1}));silt.rotation.x=-Math.PI/2;silt.position.x=-26;silt.receiveShadow=true;s.add(silt);
 const water=new T.Mesh(new T.PlaneGeometry(63,20,160,60),new T.MeshStandardMaterial({color:0x0d3038,roughness:.12,metalness:.55,transparent:true,opacity:.93}));water.rotation.x=-Math.PI/2;water.position.x=-31.4;s.add(water);
 const wb=water.geometry.attributes.position;
 // trees and two far figures
 const tr=new T.MeshStandardMaterial({color:0x2a3318,roughness:1});for(let i=0;i<70;i++){const a=R()*6.28,d=75+R()*140,o=new T.Group();for(let j=0;j<7;j++){const b=new T.Mesh(new T.IcosahedronGeometry(1.2+R()*2,2),tr);b.position.set((R()-.5)*7,(R()-.3)*3.5,(R()-.5)*7);o.add(b)}o.position.set(-26+Math.cos(a)*d,2.6,Math.sin(a)*d);s.add(o)}
 const ppl=new T.Group(),pm=new T.MeshStandardMaterial({color:0x14110e,roughness:1});for(const[x,z]of[[-60,-9.5],[-58.4,-10.4]]){const b=new T.Mesh(new T.CylinderGeometry(.17,.27,1.5,12),pm),h=new T.Mesh(new T.SphereGeometry(.17,12,10),pm),br=new T.Mesh(new T.CylinderGeometry(.34,.34,.05,16),pm);b.position.set(x,.75,z);h.position.set(x,1.66,z);br.position.set(x,1.78,z);b.castShadow=true;ppl.add(b,h,br)}s.add(ppl);
 const rs=new T.Scene(),rl=new T.PointLight(0xffb060,60,0,1.5),ra=new T.DirectionalLight(0x6f8fd0,.35);ra.position.set(-3,6,5);rs.add(rl,ra);
 const RK=['apsara','vishnu','devi','apsara','vishnu','apsara'];
 const rh=tex(4096,1536,(g,w,h)=>wall(g,w,h,6,RK)),rc=tex(4096,1536,(g,w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const k=c.getContext('2d');wall(k,w,h,6,RK);const d=k.getImageData(0,0,w,h),p=d.data;for(let i=0;i<p.length;i+=4){const f=.3+.75*Math.min(1,p[i]/215);p[i]=214*f;p[i+1]=184*f;p[i+2]=146*f}g.putImageData(d,0,0);grit(g,w,h,16000)}),rst=st.clone();rst.repeat.set(5,2);rst.needsUpdate=true;rh.colorSpace=T.NoColorSpace;rc.colorSpace=T.SRGBColorSpace;
 const rm=new T.Mesh(new T.PlaneGeometry(16,6,1024,384),new T.MeshStandardMaterial({color:0xffffff,displacementMap:rh,displacementScale:.42,map:rc,bumpMap:rh,bumpScale:3,roughness:.85}));rm.castShadow=rm.receiveShadow=true;rl.castShadow=true;rl.shadow.mapSize.set(1024,1024);rl.shadow.bias=-.004;rl.shadow.normalBias=.03;rs.add(rm);
 const rq=new T.Mesh(new T.PlaneGeometry(40,8,200,20),undefined);rq.material=new T.MeshStandardMaterial({color:0x8a6c45,roughness:1});rq.position.z=1.1;{const p=rq.geometry.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i);if(y>3.9)p.setY(i,y+Math.sin(x*1.3)*.16+Math.sin(x*3.1)*.07);p.setZ(i,(4-y)*.35+Math.sin(x*2+y)*.05)}rq.geometry.computeVertexNormals()}rs.add(rq);
 const sun=new T.DirectionalLight(0xffffff,3);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);const sc=sun.shadow.camera;sc.left=-50;sc.right=50;sc.top=50;sc.bottom=-50;sc.far=220;sun.shadow.bias=-.0006;sun.shadow.normalBias=.06;sun.target.position.set(-28,-8,0);s.add(sun,sun.target);
 const hemi=new T.HemisphereLight(0xffffff,0x40301c,1);s.add(hemi);
 const lamps=[[-9,-1],[-20,-1],[-31,1],[-43,-1],[-50,1]].map(([x,z])=>{const l=new T.PointLight(0xffa040,0,22,1.6);l.position.set(x,fl(x)+2.4,z*4);s.add(l);return l});
 const MOOD={dusk:{top:'#1c2440',bg:0xc98452,sun:0xffb070,i:4.6,p:[-95,22,38],h:1.1,hc:0x9fb0d8,l:30,f:[70,330]},
  night:{top:'#04070f',bg:0x0b1320,sun:0x8fb0ff,i:1.3,p:[-50,60,30],h:.28,hc:0x5070a8,l:95,f:[40,190]},
  day:{top:'#6f94b8',bg:0xcfd6d8,sun:0xfff0d5,i:4.2,p:[-5,62,34],h:1.0,hc:0xbfd4ff,l:14,f:[110,420]},
  grim:{top:'#15120f',bg:0x3a3128,sun:0xc8a070,i:1.5,p:[-60,60,20],h:.5,hc:0x9a8a78,l:16,f:[25,150]}};
 const sk={};const sky=m=>sk[m.bg]??=(()=>{const t=tex(16,512,(g,w,h)=>{const a=g.createLinearGradient(0,0,0,h),c=new T.Color(m.bg);a.addColorStop(0,m.top);a.addColorStop(.5,'#'+c.getHexString());a.addColorStop(1,'#'+c.getHexString());g.fillStyle=a;g.fillRect(0,0,w,h)});t.colorSpace=T.SRGBColorSpace;return t})();
 return {canvas:r.domElement,draw(o){const m=MOOD[o.mood||'day'];s.background=sky(m);s.fog=new T.Fog(m.bg,...m.f);
  sun.color.set(m.sun);sun.intensity=m.i;sun.position.set(...m.p);hemi.intensity=m.h;hemi.color.set(m.hc);
  lamps.forEach((l,i)=>l.intensity=m.l*(o.lamp??1)*(.9+.1*Math.sin((o.t||0)*9+i*2)+.05*Math.sin((o.t||0)*23+i)));
  tops.forEach(q=>q.visible=!o.ruin);silt.visible=o.silt!=null;if(silt.visible)silt.position.y=o.silt;water.visible=o.water!=null;
  if(water.visible){water.position.y=o.water;for(let i=0;i<wb.count;i++){const x=wb.getX(i),y=wb.getY(i),k=o.wave??.05;wb.setZ(i,k*(Math.sin(x*1.1+(o.t||0)*2)+Math.sin(y*1.7-(o.t||0)*1.6+x*.4)))}wb.needsUpdate=true;water.geometry.computeVertexNormals();water.material.color.set(o.muddy?0x5a4326:0x0d3038);water.material.metalness=o.muddy?.1:.55}
  ppl.visible=!!o.people;r.toneMappingExposure=o.exp??1;cam.fov=o.fov??50;cam.updateProjectionMatrix();cam.position.set(...o.pos);cam.up.set(...(o.up||[0,1,0]));cam.lookAt(...o.at);r.render(s,cam);return r.domElement},
 relief(o){rl.position.set(...o.light);rl.intensity=o.i??60;ra.intensity=o.amb??.35;rq.visible=o.fill!=null;if(rq.visible)rq.position.y=o.fill-4;r.toneMappingExposure=o.exp??1;cam.fov=o.fov??40;cam.updateProjectionMatrix();cam.up.set(0,1,0);cam.position.set(...o.pos);cam.lookAt(...o.at);rs.background=new T.Color(0x0b1320);r.render(rs,cam);return r.domElement}}
}
