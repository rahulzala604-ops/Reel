const T=THREE,PI=Math.PI,V3=T.Vector3,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),L=(a,b,k)=>a+(b-a)*k,sm=x=>{x=cl(x);return x*x*(3-2*x)},S=(t,a,b)=>sm((t-a)/(b-a));
const qs=new URLSearchParams(location.search),W=+qs.get('w'),H=+qs.get('h');
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const R=new T.WebGLRenderer({canvas:document.getElementById('c'),antialias:false,powerPreference:'high-performance'});R.setPixelRatio(1);R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.shadowMap.autoUpdate=false;R.autoClear=true;
// ---------- post: HDR -> bloom + streak + dof + ACES + grade
const HF={type:T.HalfFloatType,depthBuffer:false},rt=(w,h,o=HF)=>new T.WebGLRenderTarget(w|0,h|0,o);
const main=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4});main.depthTexture=new T.DepthTexture(W,H);main.depthTexture.type=T.UnsignedIntType;
const b1=rt(W/4,H/4),b2=rt(W/4,H/4),b3=rt(W/12,H/12),b4=rt(W/12,H/12),s1=rt(W/8,H/8),s2=rt(W/8,H/8),d1=rt(W/2,H/2),d2=rt(W/2,H/2);
const qc=new T.OrthographicCamera(-1,1,1,-1,0,1),qm=new T.Mesh(new T.PlaneGeometry(2,2)),qsn=new T.Scene();qm.frustumCulled=false;qsn.add(qm);
const VS='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const mk=(f,un)=>new T.ShaderMaterial({vertexShader:VS,fragmentShader:'varying vec2 u;'+f,uniforms:Object.fromEntries(Object.entries(un).map(([k,v])=>[k,{value:v}])),depthTest:false,depthWrite:false});
const mBright=mk('uniform sampler2D t;uniform vec2 p;uniform float th;void main(){vec3 c=vec3(0.);for(int i=0;i<4;i++){vec2 o=vec2(float(i%2)-.5,float(i/2)-.5)*2.;c+=min(texture2D(t,u+o*p).rgb,vec3(12.));}c*=.25;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*max(l-th,0.)/max(l,1e-4),1.);}',{t:null,p:new T.Vector2(1/W,1/H),th:.75});
const mBlur=mk('uniform sampler2D t;uniform vec2 d;void main(){vec3 c=vec3(0.);float w=0.;for(int i=-6;i<=6;i++){float g=exp(-float(i*i)/14.);c+=texture2D(t,u+d*float(i)).rgb*g;w+=g;}gl_FragColor=vec4(c/w,1.);}',{t:null,d:new T.Vector2()});
const mCopy=mk('uniform sampler2D t;void main(){gl_FragColor=texture2D(t,u);}',{t:null});
const mFin=mk(`uniform sampler2D t,b,g,s,df,dz;uniform float T,ex,bl,st,vg,gr,sat,foc,rngd,nr,fr,fade,ab;uniform vec3 sh,hi,lift;
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec2 q=u-.5;float r2=dot(q*vec2(1.,.62),q*vec2(1.,.62));vec2 a=q*r2*ab;vec3 c=vec3(texture2D(t,u+a).r,texture2D(t,u).g,texture2D(t,u-a).b);
if(foc>0.){float z=texture2D(dz,u).r*2.-1.;z=2.*nr*fr/(fr+nr-z*(fr-nr));float k=smoothstep(0.,1.,(abs(z-foc)-rngd*.35)/rngd/(z<foc?1.:1.6));c=mix(c,texture2D(df,u).rgb,k);}
c+=texture2D(b,u).rgb*bl+texture2D(g,u).rgb*bl*.9+texture2D(s,u).rgb*vec3(.55,.8,1.25)*st;c*=ex;c*=1.-vg*smoothstep(.06,.42,r2);c=aces(c);
float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,sat);c*=mix(sh,hi,smoothstep(.02,.7,l));c+=lift*(1.-l)*(1.-l);c=pow(max(c,0.),vec3(1./2.2));
c+=(h(u*vec2(917.,613.)+fract(T*7.13)*31.)-.5)*gr*(1.-.6*l);gl_FragColor=vec4(c*fade,1.);}`,{t:null,b:null,g:null,s:null,df:null,dz:null,T:0,ex:1,bl:.55,st:.18,vg:.75,gr:.045,sat:1.02,foc:0,rngd:4,nr:.1,fr:400,fade:1,ab:.012,sh:new T.Vector3(.86,.98,1.12),hi:new T.Vector3(1.05,1,.94),lift:new T.Vector3(.0015,.003,.006)});
const PD={ex:1,bl:.55,st:.18,vg:.75,gr:.045,sat:1.02,foc:0,rngd:4,fade:1,th:.75};
function pass(m,o){qm.material=m;R.setRenderTarget(o);R.render(qsn,qc)}
function blur(a,b,n=1,k=1){for(let i=0;i<n;i++){mBlur.uniforms.t.value=a.texture;mBlur.uniforms.d.value.set(k/a.width,0);pass(mBlur,b);mBlur.uniforms.t.value=b.texture;mBlur.uniforms.d.value.set(0,k/a.height);pass(mBlur,a)}}
function present(scene,cam,p,time){const u=mFin.uniforms;R.setRenderTarget(main);R.render(scene,cam);p={...PD,...p};
 mBright.uniforms.t.value=main.texture;mBright.uniforms.th.value=p.th;pass(mBright,b1);
 mCopy.uniforms.t.value=b1.texture;pass(mCopy,s1);for(const k of[1,3]){mBlur.uniforms.t.value=s1.texture;mBlur.uniforms.d.value.set(k*1.6/s1.width,0);pass(mBlur,s2);mCopy.uniforms.t.value=s2.texture;pass(mCopy,s1)}
 blur(b1,b2);mCopy.uniforms.t.value=b1.texture;pass(mCopy,b3);blur(b3,b4,2,1.3);
 if(p.foc){mCopy.uniforms.t.value=main.texture;pass(mCopy,d1);blur(d1,d2,2,p.dr||.9)}
 for(const k of['ex','bl','st','vg','gr','sat','foc','rngd','fade'])u[k].value=p[k];if(p.sh)u.sh.value.set(...p.sh);else u.sh.value.set(.86,.98,1.12);if(p.hi)u.hi.value.set(...p.hi);else u.hi.value.set(1.05,1,.94);
 u.T.value=time;u.nr.value=cam.near;u.fr.value=cam.far;u.t.value=main.texture;u.b.value=b1.texture;u.g.value=b3.texture;u.s.value=s1.texture;u.df.value=d1.texture;u.dz.value=main.depthTexture;pass(mFin,null)}
// ---------- textures
const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t};
const once=f=>{let v;return()=>v||(v=f())};
const glowT=once(()=>cv(256,256,(x,w)=>{const g=x.createRadialGradient(128,128,0,128,128,128);for(let i=0;i<=12;i++){const q=i/12;g.addColorStop(q,`rgba(255,255,255,${Math.pow(1-q,2.6)})`)}x.fillStyle=g;x.fillRect(0,0,w,w)}));
const smokeT=once(()=>cv(256,256,(x,w)=>{const r=rng(5);for(let i=0;i<90;i++){const a=r()*7,d=Math.pow(r(),.8)*78,s=18+r()*42,X=128+Math.cos(a)*d,Y=128+Math.sin(a)*d,g=x.createRadialGradient(X,Y,0,X,Y,s);g.addColorStop(0,'rgba(255,255,255,.10)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,w,w)}}));
const woodT=once(()=>cv(512,512,(x,w)=>{const r=rng(3);for(let i=0;i<8;i++){const b=52+r()*34;x.fillStyle=`rgb(${b*1.12},${b*.92},${b*.72})`;x.fillRect(i*64,0,64,w);for(let k=0;k<70;k++){x.strokeStyle=`rgba(${r()<.5?20:130},${r()<.5?14:105},${r()<.5?10:80},${.05+r()*.13})`;x.beginPath();const X=i*64+r()*62;x.moveTo(X,0);x.bezierCurveTo(X+r()*8-4,170,X+r()*8-4,340,X+r()*5-2,512);x.stroke()}x.fillStyle='rgba(0,0,0,.75)';x.fillRect(i*64,0,2.5,w)}}));
const thatchT=once(()=>cv(512,512,(x,w)=>{const r=rng(8);x.fillStyle='#3d3222';x.fillRect(0,0,w,w);for(let y=0;y<w+60;y+=26)for(let i=0;i<420;i++){const X=r()*w,b=50+r()*75;x.strokeStyle=`rgba(${b*1.15},${b*.95},${b*.62},.6)`;x.lineWidth=1+r()*1.6;x.beginPath();x.moveTo(X,y-34);x.lineTo(X+r()*8-4,y+r()*16);x.stroke()}}));
const fringeT=once(()=>cv(512,64,(x,w,h)=>{const r=rng(9);for(let i=0;i<900;i++){const b=45+r()*60;x.strokeStyle=`rgb(${b*1.15},${b*.95},${b*.62})`;x.lineWidth=1.5+r()*2;const X=r()*w;x.beginPath();x.moveTo(X,0);x.lineTo(X+r()*8-4,h*(.3+r()*.7));x.stroke()}}));
const frondT=once(()=>cv(256,512,(x,w,h)=>{const r=rng(4);x.strokeStyle='#5c7a3c';x.lineWidth=7;x.beginPath();x.moveTo(128,0);x.lineTo(128,h);x.stroke();for(let s of[-1,1])for(let i=0;i<46;i++){const y=14+i*10.6,l=Math.sin(PI*cl((i+3)/50,.06,1))**.6*118;const b=.7+r()*.5;x.strokeStyle=`rgb(${62*b},${98*b},${48*b})`;x.lineWidth=5.2;x.beginPath();x.moveTo(128,y);x.quadraticCurveTo(128+s*l*.6,y+6,128+s*l,y+34+r()*12);x.stroke()}}));
const groundT=once(()=>{const t=cv(512,512,(x,w)=>{const r=rng(6);x.fillStyle='#6a5d49';x.fillRect(0,0,w,w);for(let i=0;i<9000;i++){const b=60+r()*80;x.fillStyle=`rgba(${b*1.1},${b*.95},${b*.72},.3)`;x.beginPath();x.arc(r()*w,r()*w,r()*4,0,7);x.fill()}});t.wrapS=t.wrapT=T.RepeatWrapping;return t});
const rep=(t,a,b)=>{t=t.clone();t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(a,b);t.needsUpdate=true;return t};
const M=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.88,...o}),glow=(c,i=1)=>{const m=new T.MeshBasicMaterial({color:c,fog:false});m.color.multiplyScalar(i);return m};
const mesh=(g,m,x=0,y=0,z=0)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o},box=(w,h,d,m,x,y,z)=>mesh(new T.BoxGeometry(w,h,d),m,x,y,z),cyl=(a,b,h,m,x,y,z,n=20)=>mesh(new T.CylinderGeometry(a,b,h,n),m,x,y,z);
const spr=(c,s,o=1,x=0,y=0,z=0,add=true,t)=>{const p=new T.Sprite(new T.SpriteMaterial({map:t||glowT(),color:c,transparent:true,opacity:o,depthWrite:false,blending:add?T.AdditiveBlending:T.NormalBlending,fog:!add}));p.scale.setScalar(s);p.position.set(x,y,z);return p};
const NOI=`float hh(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}float fb(vec3 p){return ns(p)*.55+ns(p*2.1)*.28+ns(p*4.3)*.17;}`;
// volumetric beam from A to B: soft-edged, with drifting dust
function beam(A,B,ra,rb,col,I=1){const len=A.distanceTo(B),g=new T.CylinderGeometry(ra,rb,len,40,1,true);const m=new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,uniforms:{c:{value:new T.Color(col)},I:{value:I},T:{value:0},cut:{value:1},len:{value:len}},
 vertexShader:'varying vec3 n,v,w;varying float y;void main(){y=1.-uv.y;vec4 p=modelViewMatrix*vec4(position,1.);n=normalize(normalMatrix*normal);v=normalize(-p.xyz);w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*p;}',
 fragmentShader:NOI+'uniform vec3 c;uniform float I,T,cut,len;varying vec3 n,v,w;varying float y;void main(){float e=pow(abs(dot(normalize(n),normalize(v))),3.2);float d=.25+1.15*fb(w*vec3(1.3,.5,1.3)+vec3(T*.12,T*.25,0.));float f=smoothstep(cut,cut-.04,y)*mix(1.,.55,y);gl_FragColor=vec4(c*I*e*d*f,1.);}'});
 const o=new T.Mesh(g,m);o.position.copy(A).add(B).multiplyScalar(.5);o.quaternion.setFromUnitVectors(new V3(0,1,0),A.clone().sub(B).normalize());o.frustumCulled=false;o.set=(i,t,cut=1)=>{m.uniforms.I.value=i;m.uniforms.T.value=t;m.uniforms.cut.value=cut;o.visible=i>.001};return o}
function dust(n,bx,by,bz,col,size,op=.7,seed=1){const r=rng(seed),p=new Float32Array(n*3),q=new Float32Array(n);for(let i=0;i<n;i++){p[i*3]=(r()-.5)*bx;p[i*3+1]=(r()-.5)*by;p[i*3+2]=(r()-.5)*bz;q[i]=r()}const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(p,3));g.setAttribute('q',new T.BufferAttribute(q,1));
 const m=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{T:{value:0},c:{value:new T.Color(col)},s:{value:size*H},o:{value:op},b:{value:new V3(bx,by,bz)},vy:{value:.05}},vertexShader:'attribute float q;uniform float T,s,vy;uniform vec3 b;varying float a;void main(){vec3 p=position;p.y=mod(p.y+b.y*.5+T*vy*(.5+q),b.y)-b.y*.5;p.x+=sin(T*.4+q*40.)*.12;p.z+=cos(T*.33+q*31.)*.12;vec4 v=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*v;gl_PointSize=min(s*(.5+q)/-v.z,40.);a=(.4+.6*sin(T*(1.+q*2.)+q*50.))*smoothstep(.1,.6,-v.z);}',fragmentShader:'uniform vec3 c;uniform float o;varying float a;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(c*o*a*pow(max(0.,1.-d),1.8),1.);}'});const o=new T.Points(g,m);o.frustumCulled=false;o.t=t=>m.uniforms.T.value=t;return o}
// ---------- sky, water
function sky(o={}){o={top:0x03060f,mid:0x0b1a30,hor:0x27465c,moon:[.3,.35,-1],mc:0xcfe0ff,mi:1,stars:1,cloud:.5,rot:0,...o};const m=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{a:{value:new T.Color(o.top)},b:{value:new T.Color(o.mid)},h:{value:new T.Color(o.hor)},md:{value:new V3(...o.moon).normalize()},mc:{value:new T.Color(o.mc)},mi:{value:o.mi},st:{value:o.stars},cd:{value:o.cloud},T:{value:0},rt:{value:0}},
 vertexShader:'varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(modelViewMatrix))*vec4(position,1.);gl_Position=p.xyww;}',
 fragmentShader:NOI+`uniform vec3 a,b,h,md,mc;uniform float mi,st,cd,T,rt;varying vec3 d;void main(){vec3 n=normalize(d);float y=max(n.y,0.);vec3 c=mix(h,b,smoothstep(0.,.22,y));c=mix(c,a,smoothstep(.15,.75,y));
 float m=dot(n,md);float cr=cos(rt),sr=sin(rt);vec3 q=vec3(n.x*cr-n.y*sr,n.x*sr+n.y*cr,n.z);vec3 g=q*190.;vec3 id=floor(g);float s=hh(id);float sp=step(.991,s)*smoothstep(.34,.0,length(fract(g)-.5));float tw=.7+.3*sin(T*3.+s*900.);
 float mw=smoothstep(.35,.0,abs(dot(q,normalize(vec3(.6,.5,.35)))))*fb(q*7.);c+=st*smoothstep(.02,.25,y)*(vec3(.8,.9,1.1)*sp*tw*(.35+1.9*pow(fract(s*7919.),3.))*1.3+vec3(.10,.12,.18)*mw*.55);
 float k=fb(vec3(n.xz/(n.y+.16)*1.3+T*.006,T*.01))*smoothstep(.0,.12,n.y);k=smoothstep(.5,.85,k)*cd;c=mix(c,h*.55+mc*mi*.5*pow(max(m,0.),6.),k*.85);
 c+=mc*mi*(smoothstep(.99974,.99982,m)*2.4*(.75+.35*fb(n*60.))+pow(max(m,0.),900.)*.7+pow(max(m,0.),60.)*.16+pow(max(m,0.),8.)*.045)*(1.-k*.7);gl_FragColor=vec4(c,1.);}`});
 const s=new T.Mesh(new T.SphereGeometry(300,48,32),m);s.frustumCulled=false;s.renderOrder=-10;s.t=t=>{m.uniforms.T.value=t;m.uniforms.rt.value=o.rot*t};return s}
const refl=rt(W/2,H/2,{type:T.HalfFloatType,samples:0});
function water(o={}){o={c:0x04090d,y:0,amp:1,md:[.3,.35,-1],fogc:0x101d2a,fd:.012,mi:1,...o};const m=new T.ShaderMaterial({uniforms:{r:{value:refl.texture},tm:{value:new T.Matrix4()},T:{value:0},c:{value:new T.Color(o.c)},amp:{value:o.amp},e:{value:new V3()},md:{value:new V3(...o.md).normalize()},fc:{value:new T.Color(o.fogc)},fd:{value:o.fd},mi:{value:o.mi}},
 vertexShader:'uniform mat4 tm;varying vec4 q;varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;q=tm*p;gl_Position=projectionMatrix*viewMatrix*p;}',
 fragmentShader:NOI+`uniform sampler2D r;uniform vec3 c,e,md,fc;uniform float T,amp,fd,mi;varying vec4 q;varying vec3 w;float hgt(vec2 p){return ns(vec3(p*.9+vec2(T*.35,T*.12),T*.3))*.6+ns(vec3(p*2.7-vec2(T*.4,T*.3),T*.55))*.28+ns(vec3(p*7.+T*.6,T))*.12;}
 void main(){float D=length(w-e);float s=.09;float h0=hgt(w.xz),hx=hgt(w.xz+vec2(s,0.)),hz=hgt(w.xz+vec2(0.,s));vec3 n=normalize(vec3(-(hx-h0)/s*.10*amp,1.,-(hz-h0)/s*.10*amp));n=normalize(mix(n,vec3(0.,1.,0.),smoothstep(20.,130.,D)*.8));vec3 v=normalize(e-w);
 vec2 uv=q.xy/q.w+n.xz*vec2(.35,.9)*clamp(6./D+.12,0.,.5);vec3 rr=texture2D(r,clamp(uv,.002,.998)).rgb;float f=.03+.97*pow(1.-max(dot(n,v),0.),4.2);vec3 k=mix(c,rr,clamp(f*1.15,0.,1.));vec3 hv=normalize(v+md);k+=vec3(.75,.88,1.1)*mi*pow(max(dot(n,hv),0.),420.)*1.6;
 k=mix(k,fc,1.-exp(-fd*fd*D*D));gl_FragColor=vec4(k,1.);}`});
 const w=new T.Mesh(new T.PlaneGeometry(700,700),m);w.rotation.x=-PI/2;w.position.y=o.y;w.isWater=true;w.y0=o.y;return w}
const vc=new T.PerspectiveCamera(),clipP=[new T.Plane(new V3(0,1,0),0)];
function mirror(s,w,cam,t){cam.updateMatrixWorld();const p=new V3().setFromMatrixPosition(cam.matrixWorld),y=w.y0,q=new V3(p.x,2*y-p.y,p.z),d=new V3(0,0,-1).applyQuaternion(cam.getWorldQuaternion(new T.Quaternion())),up=new V3(0,1,0).applyQuaternion(cam.quaternion);
 vc.position.copy(q);vc.up.set(-up.x,up.y,-up.z).multiplyScalar(1);vc.up.set(up.x,-up.y,up.z);vc.lookAt(q.x+d.x,q.y-d.y,q.z+d.z);vc.near=cam.near;vc.far=cam.far;vc.updateMatrixWorld();vc.projectionMatrix.copy(cam.projectionMatrix);vc.projectionMatrixInverse.copy(cam.projectionMatrixInverse);
 const u=w.material.uniforms;u.tm.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(vc.projectionMatrix).multiply(vc.matrixWorldInverse);u.e.value.copy(p);u.T.value=t;w.visible=false;clipP[0].constant=-y+.02;R.clippingPlanes=clipP;R.setRenderTarget(refl);R.clear();R.render(s,vc);R.clippingPlanes=[];w.visible=true}
// ---------- shots
const SH={},ACT={},IMG={};const SHOT=(n,f)=>SH[n]=f;
const film=t=>{let a=0;for(const[g,d]of PLAN.gaps)if(t>=g)a+=d;return t+a};
const PH=n=>IMG[n];
window.PREP=async n=>{const need=(SH[n].img||[]);for(const i of need)if(!IMG[i])IMG[i]=await new T.TextureLoader().loadAsync('/img/'+i).then(t=>{t.colorSpace=T.SRGBColorSpace;return t})};
window.INFO=n=>{const p=PLAN.shots[n];return Math.round(p[1]*30)-Math.round(p[0]*30)};
window.DRAW=(n,f)=>{const p=PLAN.shots[n],dur=p[1]-p[0];let a=ACT[n];if(!a){a=ACT[n]=SH[n](x=>film(x)-p[0],dur);R.shadowMap.needsUpdate=true}const t=f/30;const po=a.up(t,t/dur)||{};if(a.dyn)R.shadowMap.needsUpdate=true;a.s.traverse(o=>{if(o.t)o.t(t+(a.t0||0))});a.c.aspect=W/H;a.c.updateProjectionMatrix();if(a.w)mirror(a.s,a.w,a.c,t+(a.t0||0));present(a.s,a.c,{...(a.post||{}),...po},t)};
window.FREE=n=>{const a=ACT[n];if(a)a.s.traverse(o=>{if(o.geometry)o.geometry.dispose()});delete ACT[n]};
const cam=(f,near=.1,far=400)=>new T.PerspectiveCamera(f,W/H,near,far);
const hand=(c,t,a=1)=>{c.position.x+=Math.sin(t*.7)*.012*a+Math.sin(t*1.9)*.004*a;c.position.y+=Math.sin(t*.9+1)*.01*a};
