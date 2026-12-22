/* 3D stage: lights, gym props and drawing for the posture guide. Needs three.js r128 and human.js. */
const STAGE=(()=>{
const V={ok:false,tex:{}};const PI=Math.PI;
const dir=a=>[Math.cos(a*PI/180),Math.sin(a*PI/180)];
/* ---- joints of one pose, y up, in centimetres of the real body ---- */
function joints(P){const L=HUMAN.L,add=(p,l,a)=>{const d=dir(a);return[p[0]+l*d[0],p[1]+l*d[1],0]};
  if(P.front){const d=P.d||0;P={...P,s:90-28*d,t:90+80*d,b:90-26*d,n:90-16*d,u:-90+92*d,f:-90+92*d}}
  const auto=s=>P.sp?0:P.hand!=null||P.fore!=null?(Math.abs(s)<4?-168:s-84):P.kn||Math.abs(s)<4&&!P.air?-168:P.air?s-128:s<-30?s-105:s<30?s-150:s>150?s-105:0;
  const ft=P.ft??auto(P.s),A=[0,0,0],K=add(A,L.s,P.s),H=add(K,L.t,P.t),S=add(H,L.b,P.b),N=add(S,L.n,P.n??P.b),C=add(N,14,P.n??P.b);
  const low=[];const foot=(a,f)=>{const c=dir(f),u=[-c[1],c[0]],q=(x,y)=>low.push(a[1]+c[1]*x+u[1]*y);q(13,-L.ah+.8);if(f>-20)q(-5,-L.ah);if(f<-120)low.push(a[1]-4.5)};
  if(!P.sp)foot(A,ft);else low.push(-5-L.hx*.85);
  let K2,A2,ft2;if(P.l2){K2=add(H,L.t,P.l2[0]);A2=add(K2,L.s,P.l2[1]);ft2=P.l2[2]??0;foot(A2,ft2);low.push(K2[1]-5.5)}
  low.push(K[1]-5.5,H[1]-(P.sp?L.hx+7:9.5),C[1]-9.5);if(!P.sp)low.push(S[1]-9);
  let gy=Math.min(...low);if(P.drop!=null)gy=H[1]-L.s-L.ah-2;if(P.sp)gy=S[1]-L.sx-L.u-4.5+(P.sd||0);
  const k=(L.u+L.f)/58;let E,W;
  const ik=(G,side)=>{const a=L.u,b=L.f;let dx=G[0]-S[0],dy=G[1]-S[1],d=Math.hypot(dx,dy)||1,D=Math.min(d,a+b-.4),t=Math.atan2(dy,dx),c=Math.acos(Math.max(-1,Math.min(1,(a*a+D*D-b*b)/(2*a*D))));const e=t+side*c;return[[S[0]+a*Math.cos(e),S[1]+a*Math.sin(e),0],[S[0]+dx*D/d,S[1]+dy*D/d,0]]};
  if(P.hand!=null){[E]=ik([S[0]+P.hand,gy+6],-1);W=[S[0]+P.hand,gy,0]}
  else if(P.fore!=null){E=[S[0]+P.fore,gy+4,0];W=[E[0]+L.fa,gy+4,0]}
  else if(P.ht)[E,W]=ik([S[0]+P.ht[0]*k,S[1]-P.ht[1]*k],P.es??(P.ht[1]<0?-1:1));
  else{E=add(S,L.u,P.u);W=add(E,L.f,P.f)}
  let E2,W2;if(P.a2){E2=add(S,L.u,P.a2[0]);W2=add(E2,L.f,P.a2[1])}
  if(P.air)gy-=P.air;
  return{J:{A,K,H,S,N,C,E,W,K2,A2,E2,W2,gy,ft,ft2},P}}
/* ---- renderer, light, materials ---- */
function room(){const T=THREE,s=new T.Scene(),bx=new T.BoxGeometry(1,1,1);const add=(c,k,p,z)=>{const m=new T.Mesh(bx,new T.MeshBasicMaterial({color:new T.Color(c).convertSRGBToLinear().multiplyScalar(k),side:T.DoubleSide}));m.position.set(...p);m.scale.set(...z);s.add(m)};
  s.background=new T.Color(0x0d0f14);add(0x2a2f3a,.7,[0,-4,0],[20,.1,20]);add(0xffffff,9,[2,6,2],[4,.1,3]);add(0xfff0e0,7,[6,2,4],[.1,4,3]);add(0xcfe0ff,4,[-6,2,2],[.1,5,2]);add(0xff5a4a,1.1,[-3,2,-6],[3,4,.1]);add(0xffffff,3,[4,3,-6],[2,4,.1]);return s}
function init(){if(V.ok)return true;if(!window.THREE||!HUMAN.L)return false;const T=THREE;
  let r;try{r=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true})}catch(e){return false}
  r.setPixelRatio(1);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;r.outputEncoding=T.sRGBEncoding;r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=.92;V.r=r;
  const pm=new T.PMREMGenerator(r),env=pm.fromScene(room(),.03).texture;const S=new T.Scene();S.environment=env;V.sc=S;
  const M=(c,o={})=>new T.MeshStandardMaterial({color:new T.Color(c).convertSRGBToLinear(),roughness:.6,metalness:0,envMapIntensity:.8,...o});
  /* red heat map on sore areas + soft light bleeding through skin */
  const heat=(m,sss)=>{m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace("#include <common>","#include <common>\nattribute float hot;varying float vHot;").replace("#include <begin_vertex>","#include <begin_vertex>\nvHot=hot;");
      s.fragmentShader=s.fragmentShader.replace("#include <common>","#include <common>\nvarying float vHot;").replace("#include <roughnessmap_fragment>","#include <roughnessmap_fragment>\ndiffuseColor.rgb=mix(diffuseColor.rgb,vec3(.92,.035,.06),vHot*.82);")
        .replace("#include <emissivemap_fragment>",`#include <emissivemap_fragment>\ntotalEmissiveRadiance+=vec3(1.,.05,.07)*vHot*.34;${sss?"float fz=1.-abs(dot(normalize(vViewPosition),normal));totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.,.42,.28)*(.05+.22*fz*fz);":""}`)};return m};
  const tx=(n,srgb=1)=>{const t=V.tex[n];if(!t)return null;const x=new T.Texture(t);x.flipY=true;x.encoding=srgb?T.sRGBEncoding:T.LinearEncoding;x.anisotropy=4;x.needsUpdate=true;return x};
  const cv=document.createElement("canvas");cv.width=cv.height=128;const g=cv.getContext("2d");g.fillStyle="#808080";g.fillRect(0,0,128,128);for(let y=0;y<128;y+=4)for(let x=0;x<128;x+=4){g.fillStyle=(x/4+y/4)%2?"#8f8f8f":"#6c6c6c";g.fillRect(x,y,3,3)}
  const knit=new T.CanvasTexture(cv);knit.wrapS=knit.wrapT=T.RepeatWrapping;knit.repeat.set(2.4,2.4);
  V.m={skin:heat(M(0xffffff,{map:tx("skin"),bumpMap:tx("bump",0),bumpScale:.16,roughness:.5,envMapIntensity:.9}),1),
    tank:heat(M(0x1c2230,{bumpMap:knit,bumpScale:.09,roughness:.86,side:T.DoubleSide,envMapIntensity:.7})),shorts:heat(M(0x15161b,{bumpMap:knit,bumpScale:.07,roughness:.78,side:T.DoubleSide,envMapIntensity:.75})),
    shoe:heat(M(0xffffff,{map:tx("shoe"),roughness:.62})),hair:heat(M(0xffffff,{map:tx("hair"),alphaTest:.35,side:T.DoubleSide,roughness:.5})),brow:heat(M(0xffffff,{map:tx("brow"),alphaTest:.3,side:T.DoubleSide,roughness:.8})),lash:heat(M(0xffffff,{map:tx("lash"),alphaTest:.3,side:T.DoubleSide})),eye:heat(M(0xffffff,{map:tx("eye"),alphaTest:.5,roughness:.12})),
    metal:M(0xc3c7ce,{metalness:1,roughness:.24,envMapIntensity:1.3}),plate:M(0x17181c,{roughness:.62,metalness:.1}),plateR:M(0xb3162a,{roughness:.5}),ring:M(0x8d929b,{metalness:1,roughness:.35}),
    pad:M(0x191b20,{roughness:.55}),frame:M(0x343841,{metalness:.7,roughness:.42}),band:M(0xffb400,{roughness:.55}),kb:M(0x1b1c20,{metalness:.35,roughness:.5}),
    dotOk:new T.MeshBasicMaterial({color:0x2ee58a,depthTest:false,transparent:true,opacity:.95,toneMapped:false}),dotBad:new T.MeshBasicMaterial({color:0xff4a5c,depthTest:false,transparent:true,opacity:.95,toneMapped:false})};
  const fc=document.createElement("canvas");fc.width=fc.height=256;const f=fc.getContext("2d"),gr=f.createRadialGradient(128,128,10,128,128,127);gr.addColorStop(0,"#fff");gr.addColorStop(.55,"#bbb");gr.addColorStop(1,"#000");f.fillStyle=gr;f.fillRect(0,0,256,256);
  const fl=new T.Mesh(new T.CircleGeometry(1,64),M(0x1a1c22,{roughness:.8,transparent:true,alphaMap:new T.CanvasTexture(fc),envMapIntensity:.5}));fl.rotation.x=-PI/2;fl.scale.setScalar(210);fl.receiveShadow=true;S.add(fl);V.fl=fl;
  V.g={cyl:new T.CylinderGeometry(1,1,1,36),sph:new T.SphereGeometry(1,28,20),box:new T.BoxGeometry(1,1,1),tor:new T.TorusGeometry(1,.2,14,36)};
  S.add(new T.HemisphereLight(0xdfe8ff,0x2a2024,.28));
  const key=new T.DirectionalLight(0xfff3e6,1.9);key.castShadow=true;key.shadow.mapSize.set(2048,2048);Object.assign(key.shadow.camera,{left:-125,right:125,top:125,bottom:-125,near:10,far:620});key.shadow.bias=-.0006;key.shadow.normalBias=.35;key.shadow.radius=3;S.add(key,key.target);V.key=key;
  const rim=new T.DirectionalLight(0xffffff,1.25);S.add(rim,rim.target);V.rim=rim;
  V.cam=new T.PerspectiveCamera(26,1.2,5,3000);V.ok=true;return true}
/* ---- one figure with its props ---- */
function build(P0,kind){const T=THREE,m=V.m,G=V.g,{J,P}=joints(P0),g=new T.Group(),B=new T.Group();g.add(B);const pp=P.p||[],has=x=>pp.includes(x);
  const o={};if(P0.front)o.front={hz:9,kz:10.8+(P0.w-24||0)*.5+(P0.k>0?6+P0.k*.7:P0.k*.42),az:(P0.w||22)-5};
  const h=HUMAN.pose(P,J,o),v=a=>new T.Vector3(a[0],a[1],a[2]),pts=[];
  for(const p of h.parts){const q=new T.BufferGeometry();q.setAttribute("position",new T.BufferAttribute(p.pos,3));q.setAttribute("normal",new T.BufferAttribute(p.nor,3));q.setAttribute("uv",new T.BufferAttribute(p.uv,2));q.setAttribute("hot",new T.BufferAttribute(p.hot,1));q.setIndex(new T.BufferAttribute(p.idx,1));
    const x=new T.Mesh(q,m[p.n]);x.castShadow=p.n!=="lash"&&p.n!=="eye";x.receiveShadow=true;x.frustumCulled=false;B.add(x);
    if(p.n==="skin"||p.n==="shoe"||p.n==="tank")for(let i=0;i<p.pos.length;i+=3*(p.n==="skin"?23:41))pts.push(new T.Vector3(p.pos[i],p.pos[i+1],p.pos[i+2]))}
  const mesh=(geo,mat)=>{const x=new T.Mesh(geo,mat);x.castShadow=x.receiveShadow=true;B.add(x);return x};
  const rod=(a,b,r,mat,far)=>{const d=new T.Vector3().subVectors(b,a),L=d.length();if(L<.01)return;const x=mesh(G.cyl,mat);x.position.copy(a).addScaledVector(d,.5);x.scale.set(r,L,r);x.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize());if(!far)pts.push(a.clone(),b.clone());return x};
  const box=(x0,y0,z0,sx,sy,sz,mat)=>{const x=mesh(G.box,mat);x.position.set(x0,y0,z0);x.scale.set(sx,sy,sz);return x};
  const floor=P.air?h.my-P.air:P.drop!=null?J.gy:h.my,gr=h.gr.map(v),mid=gr[0].clone().add(gr[1]).multiplyScalar(.5);
  if(has("bar")&&!has("pull")){const at=z=>mid.clone().setZ(z);rod(at(-82),at(82),1.45,m.metal);for(const s of[-1,1]){rod(at(s*56),at(s*82),2.4,m.ring);rod(at(s*58),at(s*63),17,m.plate);rod(at(s*63),at(s*63.6),15,m.plate);rod(at(s*62.8),at(s*64),7,m.ring);rod(at(s*64),at(s*67.6),12,m.plateR);rod(at(s*67.6),at(s*68.4),5.5,m.ring)}}
  if(has("db"))gr.forEach((w,i)=>{const ax=v(h[i?"axL":"axR"]).normalize(),q=k=>w.clone().addScaledVector(ax,k);rod(q(-7.5),q(7.5),1.5,m.metal);for(const s of[-1,1]){rod(q(s*7),q(s*14.5),5.6,m.plate);rod(q(s*14.5),q(s*15),3.4,m.ring)}});
  if(has("kb")){const d=v(HUMAN_dir(h)),c=mid.clone().addScaledVector(d,13.5),k=mesh(G.sph,m.kb);k.position.copy(c);k.scale.setScalar(10.5);const t=mesh(G.tor,m.kb);t.position.copy(mid).addScaledVector(d,3.5);t.scale.set(7,6.5,7);t.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(new T.Vector3(0,0,1),d.clone().negate(),new T.Vector3().crossVectors(new T.Vector3(0,0,1),d.clone().negate())));pts.push(c)}
  if(has("pull")){const at=(z,y=0)=>new T.Vector3(mid.x,mid.y+y,z);if(P.sit){rod(at(-52),at(52),1.6,m.metal);rod(at(0),at(0,120),.5,m.ring,1);const w=gr[0].z+3;for(const s of[-1,1])rod(at(s*w),at(s*(w-14)),2,m.pad)}else{rod(at(-62),at(62),1.8,m.metal);for(const s of[-1,1])rod(new T.Vector3(mid.x,floor,s*62),at(s*62,4),3.2,m.frame)}}
  if(has("dipbar"))for(const w of gr){rod(new T.Vector3(w.x-30,w.y,w.z),new T.Vector3(w.x+30,w.y,w.z),2,m.metal);for(const s of[-1,1])rod(new T.Vector3(w.x+s*28,floor,w.z),new T.Vector3(w.x+s*28,w.y,w.z),2.6,m.frame)}
  if(has("bench")){const xs=h.head[0]-14,xe=h.hipc[0]+(P0.be??14);const top=P0.bt!=null?J.S[1]-P0.bt:h.backY2??Math.max(h.my+20,backOf(h));box((xs+xe)/2,top-3.2,0,xe-xs,6.4,29,m.pad);box((xs+xe)/2,top-8,0,xe-xs-6,3.4,9,m.frame);for(const x of[xs+14,xe-12]){box(x,(top-8+floor)/2,0,6,top-8-floor,7,m.frame);box(x,floor+1.6,0,7,3.2,46,m.frame)}pts.push(new T.Vector3(xs,top,0),new T.Vector3(xe,top,0))}
  if(P.sit){const top=h.seatY+1.4,x=h.hipc[0]+4;box(x,top-3,0,38,6,34,m.pad);box(x,(top-6+floor)/2,0,8,top-6-floor,8,m.frame);box(x,floor+1.5,0,40,3,40,m.frame);pts.push(new T.Vector3(x,floor,0))}
  if(P0.band){const a=v(h.kn[0]),b=v(h.kn[1]),c=a.clone().add(b).multiplyScalar(.5),w=Math.abs(a.z-b.z)/2,n=64,ps=[],ix=[];for(let i=0;i<=n;i++){const t=i/n*2*PI,cz=Math.cos(t),z=(Math.abs(cz)>.02?Math.sign(cz)*w:0)+cz*7.4,x=Math.sin(t)*7.6;for(const y of[6,11])ps.push(c.x+x-(y-6)*.18-2.2,c.y+y,z);if(i<n){const q=i*2;ix.push(q,q+1,q+2,q+1,q+3,q+2)}}
    const q=new T.BufferGeometry();q.setAttribute("position",new T.Float32BufferAttribute(ps,3));q.setIndex(ix);q.computeVertexNormals();mesh(q,m.band)}
  if(has("cable")){const at=(z,y=0)=>new T.Vector3(mid.x,mid.y+y,z);rod(at(-19),at(19),1.5,m.metal);rod(at(0),new T.Vector3(mid.x+6,floor+260,0),.45,m.ring,1)}
  if(has("face")){const e=new T.Vector3(mid.x+30,mid.y-2,0);for(const w of gr)rod(w.clone(),e,1,m.pad);rod(e,new T.Vector3(mid.x+200,mid.y-8,0),.45,m.ring,1)}
  if(has("roller")){const a=v(h.an[0]).add(v(h.an[1])).multiplyScalar(.5),k=v(h.kn[0]).add(v(h.kn[1])).multiplyScalar(.5),d=a.clone().sub(k).normalize(),u=new T.Vector3(-d.y,d.x,0),c=a.clone().addScaledVector(d,-7).addScaledVector(u,9.5);rod(c.clone().setZ(-20),c.clone().setZ(20),4.4,m.pad);const e=k.clone().addScaledVector(d,2).setZ(-24);rod(c.clone().setZ(-24),e,1.8,m.frame);rod(c.clone().setZ(-24),c.clone().setZ(-19),1.6,m.frame)}
  const dots=(a,b,mat)=>{const n=Math.max(2,Math.round(a.distanceTo(b)/6));for(let i=0;i<=n;i++){const x=new T.Mesh(G.sph,mat);x.position.lerpVectors(a,b,i/n);x.scale.setScalar(1.25);x.renderOrder=9;B.add(x)}};
  const jw=k=>k==="C"?v(h.head):k==="N"?v(J.N):k==="H"?v(h.hipc):k==="S"?v(h.shc):k==="W"?mid.clone():k==="K"?v(h.kn[0]):k==="T"||k==="A"?v(h.an[0]):v(J[k]);
  if(P.ln&&P.ln.length){const a=jw(P.ln[0]),b=jw(P.ln[1]);a.z=b.z=P.sp?14:22;dots(a,b,kind==="bad"?m.dotBad:m.dotOk)}
  if(P0.front)for(const i of[0,1]){const a=v(h.hip[i]),b=v(h.an[i]),k=v(h.kn[i]);if(kind==="ok"){a.x=k.x+7;b.x+=9;a.z=k.z;dots(k.clone().setX(k.x+7.5),b,m.dotOk)}else dots(k.clone().setX(k.x+7.5),b.setX(b.x+9),m.dotBad)}
  B.position.y=-floor;pts.forEach(p=>{p.y-=floor});g.userData={pts,front:!!P0.front||P.sp,flat:Math.abs(J.S[1]-J.H[1])<24,h};return g}
function backOf(h){let y=1e9;for(const p of h.parts)if(p.n==="tank")for(let i=1;i<p.pos.length;i+=3)if(p.pos[i]<y)y=p.pos[i];return y+1.2}
const HUMAN_dir=h=>{const a=h.wr[0],b=h.gr[0],c=h.wr[1],d=h.gr[1];const q=[b[0]-a[0]+d[0]-c[0],b[1]-a[1]+d[1]-c[1],0],l=Math.hypot(q[0],q[1])||1;return[q[0]/l,q[1]/l,0]};
function free(g){g.traverse(x=>{if(x.isMesh&&x.geometry.attributes.hot)x.geometry.dispose()})}
function draw(it,cv,W,Hh){const T=THREE,r=V.r,sc=V.sc,cam=V.cam,U=it.g.userData;r.setSize(W,Hh,false);sc.add(it.g);
  const box=new T.Box3().setFromPoints(U.pts),c=box.getCenter(new T.Vector3()),sz=box.getSize(new T.Vector3()),el=it.el??(U.flat?.34:.14),az=it.az;
  cam.aspect=W/Hh;cam.updateProjectionMatrix();let dist=Math.max(sz.x,sz.y,sz.z)*.5/Math.sin(cam.fov*PI/360)+40;const tg=c.clone();
  const place=()=>{cam.position.set(tg.x+dist*Math.sin(az)*Math.cos(el),tg.y+dist*Math.sin(el),tg.z+dist*Math.cos(az)*Math.cos(el));cam.lookAt(tg);cam.updateMatrixWorld()};
  for(let n=0;n<4;n++){place();let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(const p of U.pts){const v=p.clone().project(cam);x0=Math.min(x0,v.x);x1=Math.max(x1,v.x);y0=Math.min(y0,v.y);y1=Math.max(y1,v.y)}
    const right=new T.Vector3().setFromMatrixColumn(cam.matrixWorld,0),up=new T.Vector3().setFromMatrixColumn(cam.matrixWorld,1),hw=Math.tan(cam.fov*PI/360)*dist;tg.addScaledVector(right,(x0+x1)/2*hw*cam.aspect).addScaledVector(up,(y0+y1)/2*hw);dist*=Math.max((x1-x0)/2,(y1-y0)/2)/(it.fill||.88)}
  place();V.fl.position.set(c.x,0,c.z);
  const s=Math.sin(az),k=Math.cos(az);V.key.position.set(c.x+150*k+130*s,270,c.z-150*s+130*k);V.key.target.position.copy(c);V.key.target.updateMatrixWorld();
  V.rim.position.set(c.x-120*k-190*s,150,c.z+120*s-190*k);V.rim.target.position.copy(c);V.rim.target.updateMatrixWorld();V.rim.color.set(it.k==="bad"?0xff4256:0x9fc4ff);
  r.setClearColor(0,0);r.render(sc,cam);sc.remove(it.g);const x=cv.getContext("2d");x.clearRect(0,0,W,Hh);x.drawImage(r.domElement,0,0)}
async function load(dir="human/"){const im=n=>new Promise(ok=>{const i=new Image();i.onload=()=>{V.tex[n]=i;ok()};i.onerror=()=>ok();i.src=dir+n+".webp"});await Promise.all([HUMAN.load(dir),...["skin","bump","shoe","hair","brow","lash","eye"].map(im)]);return init()}
return{load,init,build,draw,free,joints,V}})();
