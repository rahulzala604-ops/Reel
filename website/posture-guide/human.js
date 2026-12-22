/* Realistic posture model: bends one human mesh into any pose of the guide.
   Mesh, skin and shoes come from MakeHuman (CC0 1.0). Units are centimetres. */
const HUMAN=(()=>{
const A3=(a,b,k=1)=>[a[0]+b[0]*k,a[1]+b[1]*k,a[2]+b[2]*k],S3=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],M3=(a,k)=>[a[0]*k,a[1]*k,a[2]*k];
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],X3=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const len=a=>Math.hypot(a[0],a[1],a[2]),nm=a=>{const l=len(a)||1;return[a[0]/l,a[1]/l,a[2]/l]},mix=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t];
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),R_=Math.PI/180;
/* matrices are three column vectors */
const mv=(m,v)=>[m[0][0]*v[0]+m[1][0]*v[1]+m[2][0]*v[2],m[0][1]*v[0]+m[1][1]*v[1]+m[2][1]*v[2],m[0][2]*v[0]+m[1][2]*v[1]+m[2][2]*v[2]];
const mm=(a,b)=>[mv(a,b[0]),mv(a,b[1]),mv(a,b[2])],tr=m=>[[m[0][0],m[1][0],m[2][0]],[m[0][1],m[1][1],m[2][1]],[m[0][2],m[1][2],m[2][2]]];
const rot=(ax,an)=>{const[x,y,z]=nm(ax),c=Math.cos(an),s=Math.sin(an),t=1-c;return[[t*x*x+c,t*x*y+s*z,t*x*z-s*y],[t*x*y-s*z,t*y*y+c,t*y*z+s*x],[t*x*z+s*y,t*y*z-s*x,t*z*z+c]]};
const fr=(d,h)=>{const y=nm(d),x=nm(A3(h,y,-dot(h,y)));return[x,y,X3(x,y)]};           /* frame: y along d, x near h */
const minrot=(a,b)=>{const c=X3(a,b),s=len(c),k=dot(a,b);if(s<1e-5)return k>0?[[1,0,0],[0,1,0],[0,0,1]]:rot(Math.abs(a[0])<.9?X3(a,[1,0,0]):X3(a,[0,1,0]),Math.PI);return rot(c,Math.atan2(s,k))};
const twist=(from,to,ax)=>{const r=mm(to,tr(from)),p=nm(Math.abs(ax[0])<.8?X3(ax,[1,0,0]):X3(ax,[0,1,0])),q=mv(r,p);return Math.atan2(dot(X3(p,q),ax),dot(p,q))};
const D2=a=>[Math.cos(a*R_),Math.sin(a*R_),0];
let H=null;
async function load(dir){if(H)return H;const b=Uint8Array.from(atob((await(await fetch(dir+"body.json")).json()).b64),c=>c.charCodeAt(0)).buffer;const n=new DataView(b).getUint32(0,true),h=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n))),o=4+n;
  const I={};h.bones.forEach((x,i)=>I[x]=i);const r=k=>h.rest[I[k]];
  for(const p of h.parts){const g=(T,[s,c])=>new T(b.slice(o+s,o+s+c*T.BYTES_PER_ELEMENT));p.pos=Float32Array.from(g(Int16Array,p.p),x=>x/100);p.nor=Float32Array.from(g(Int8Array,p.nr),x=>x/127);p.uvs=p.uf?g(Float32Array,p.uv):Float32Array.from(g(Uint16Array,p.uv),x=>x/65535);p.bi=g(Uint8Array,p.bi);p.bw=g(Uint8Array,p.bw);p.idx=g(Uint16Array,p.t)}
  const L={u:len(S3(r("lowerarm01.L"),r("upperarm01.L"))),fa:len(S3(r("wrist.L"),r("lowerarm01.L"))),t:len(S3(r("lowerleg01.L"),r("upperleg01.L"))),s:len(S3(r("foot.L"),r("lowerleg01.L"))),b:r("upperarm01.L")[1]-r("upperleg01.L")[1],hx:r("upperleg01.L")[0],sx:r("upperarm01.L")[0],ah:r("foot.L")[1]+.6};
  L.g=8;L.f=L.fa+L.g;L.n=9;H={...h,I,r,L};return H}
/* ---- pose ---- J: 2D joints from skel() turned to y-up; P: pose; o: {front:{hz,kz,az}} */
function pose(P,J,o){const{I,r,L,mark}=H,T=[],sp=!!P.sp,pp=P.p||[],has=x=>pp.includes(x);
  const fwOf=u=>sp?[0,0,1]:[u[1],-u[0],0],base=u=>{const f=fwOf(u);return[X3(u,f),u,f]};
  const set=(n,R,p,rp)=>{T[I[n]]={R,p,r:rp||r(n)}},at=(n,v)=>{const b=T[I[n]];return A3(mv(b.R,S3(v,b.r)),b.p)};
  /* spine */
  const Hc=J.H,Sc=J.S,dv=S3(Sc,Hc),up=nm(dv),n2=[-up[1],up[0],0],ct=A3(mix(Hc,Sc,.5),n2,(P.c||0)*1.15);
  const bz=t=>t<=1&&t>=0?A3(A3(M3(Hc,(1-t)*(1-t)),ct,2*t*(1-t)),Sc,t*t):t>1?A3(Sc,nm(S3(Sc,ct)),(t-1)*L.b):A3(Hc,nm(S3(ct,Hc)),t*L.b);
  const tg=t=>nm(A3(M3(S3(ct,Hc),2*(1-clamp(t,0,1))),S3(Sc,ct),2*clamp(t,0,1)));
  const y0=r("upperleg01.L")[1],z0=r("upperleg01.L")[2],z1=r("upperarm01.L")[2];
  const sp1=(n,tt)=>{const q=r(n),t=(q[1]-y0)/L.b,B=base(tg(Math.max(.2,tt??t)));set(n,tq(B,t),A3(bz(t),B[2],q[2]-(z0+(z1-z0)*clamp(t,0,1))))};
  const tq=(n,t)=>P.tw?mm(rot(tg(t),-P.tw*R_*clamp(t,0,1)),n):n;const B0=base(tg(.2));set("root",B0,Hc,[0,y0,z0]);["spine05","spine04","spine03","spine02","spine01"].forEach(n=>sp1(n));
  /* neck and head */
  const ua=Math.atan2(tg(1)[1],tg(1)[0])/R_,na=P.n??ua,d=((na-ua+540)%360)-180,hd=P.hd??na,d2=((hd-ua+540)%360)-180;
  let pr="spine01";["neck01","neck02","neck03","head"].forEach((n,i)=>{const p=at(pr,r(n));set(n,tq(base(D2(ua+(i===3?d2:d*[.4,.85,1.1][i]))),1),p);pr=n});
  const Ch=T[I.spine01].R,cUp=Ch[1],cF=Ch[2],out={sh:[],el:[],gr:[],kn:[],an:[],hip:[],wr:[]};
  /* arms */
  const kind=P.hand!=null?"floor":P.fore!=null?"fore":has("pull")?"pull":has("dipbar")?"dip":has("cable")?"cable":has("face")?"face":has("kb")?"kb":has("bar")?"bar":has("db")?"db":"free";
  const grip=P.g||(kind==="pull"||kind==="bar"?"pron":kind==="kb"||kind==="cable"?"pron":"neut");
  const arm=(s,i)=>{const sg=s==="L"?1:-1,lat=M3(Ch[0],sg),n=x=>x+"."+s,far=(s==="L")!==!!P.sw;
    const Je=far&&J.E2?J.E2:J.E,Jw=far&&J.W2?J.W2:J.W;let rel=S3(Jw,J.S),rele=S3(Je,J.S);
    let hz=P.hz??{pull:has("seat")?33:29,bar:P.ht&&!has("pull")?31:27,dip:27,kb:3.5,cable:13,face:33,floor:27,fore:21,db:28,free:27}[kind];
    if(sp){rel=i?[0,0,0]:rel}
    const s0=A3(at("spine01",r(n("upperarm01"))),[0,0,0]);
    let dir=nm(sp?(i?[0,1,0]:[0,-1,0]):[rel[0],rel[1],0]);
    const el=Math.acos(clamp(-dot(dir,cUp),-1,1))/R_,fw=dot(dir,cF);
    const ce=clamp((el-35)*.2,0,26)*(P.ce??1),cf=clamp(fw*len(rel)/50*9,-9,12)*(kind==="floor"||kind==="fore"?1.1:1);
    const Rc=mm(mm(rot(Ch[2],sg*ce*R_),rot(Ch[1],-sg*cf*R_)),Ch);set(n("clavicle"),Rc,at("spine01",r(n("clavicle"))));
    const S=at(n("clavicle"),r(n("upperarm01")));
    let G,W=null,hDir=null,pn=null;const zS=-sg; /* left side is -z */
    if(sp){ if(!i){}else{} }
    if(sp){const top=lat[1]>0;if(top){G=A3(A3(at("root",[sg*(L.hx+7),y0+7,z0+3]),[0,0,0]),[0,0,0])}else{const e=[S[0]+1,J.gy+4.5,S[2]+2];const w=[e[0]+L.fa*.87,J.gy+3.6,e[2]+L.fa*.5];return fin(e,w,nm(S3(w,e)),"down")}
      G=A3(G,lat,3);return ik(S,G,A3([0,0,0],[0,.6,.9]),"hip")}
    if(kind==="fore"){const e=[Je[0],J.gy+4.4,zS*20],w=[e[0]+L.fa-.5,J.gy+3.4,zS*17];return fin(e,w,[1,0,0],"neutdown")}
    if(kind==="floor"&&!(far&&J.E2)){W=[Jw[0],J.gy+6.2,zS*hz];const e=el2(S,W,L.u,L.fa,A3(A3([0,0,0],[-1,.1,0]),[0,0,zS],.75));return fin(e,W,nm([1,-.12,zS*.12]),"down")}
    const k=L.b/56;G=[S[0]+rel[0],S[1]+rel[1],zS*hz];if(P.tw){const q=mv(rot(cUp,-P.tw*R_),S3(G,Sc));G=A3(Sc,q)};
    if(far&&J.E2){G=[S[0]+rel[0],S[1]+rel[1]+2,zS*(P.hz2??20)]}
    const po=P.po??{pull:15,bar:P.ht?15:5,dip:3,kb:7,cable:6,face:34,db:P.ht?16:5,free:5}[kind];
    const mid=mix([0,0,0],rel,.5);let pole=A3(A3(S3(rele,mid),[0,0,zS],po),cF,-3);pole=A3(pole,cUp,-3);
    return ik(S,G,pole,grip);
    function el2(S,W,a,b,pole){const v=S3(W,S),D=Math.min(len(v),a+b-.35),u=nm(v),x=(a*a+D*D-b*b)/(2*D),hh=Math.sqrt(Math.max(0,a*a-x*x)),p=nm(A3(pole,u,-dot(pole,u)));return A3(A3(S,u,x),p,hh)}
    function ik(S,G,pole,gk){const v=S3(G,S),mx=L.u+L.f-.5;if(len(v)>mx)G=A3(S,nm(v),mx);const e=el2(S,G,L.u,L.f,pole),f=nm(S3(G,e));return fin(e,A3(e,f,L.fa),f,gk,pole)}
    function fin(e,w,hd_,gk,pole){const u=nm(S3(e,S)),f=nm(S3(w,e));
      let hx=X3(u,f);if(len(hx)<.12){const p=pole||[-1,0,0];hx=A3(M3(nm(X3(u,M3(p,-1))),.12-len(hx)),hx)}hx=nm(hx);
      const ru=nm(S3(r(n("lowerarm01")),r(n("upperarm01")))),rf=nm(S3(r(n("wrist")),r(n("lowerarm01")))),rh=nm(X3(ru,rf));
      const Ru=mm(fr(u,hx),tr(fr(ru,rh))),Rf=mm(fr(f,hx),tr(fr(rf,rh)));
      const sw=mm(minrot(mv(Rc,ru),u),Rc),tw=twist(sw,Ru,u);
      set(n("upperarm01"),mm(rot(u,tw*.45),sw),S);set(n("upperarm02"),Ru,A3(S,u,len(S3(r(n("upperarm02")),r(n("upperarm01"))))));
      /* hand */
      const mk=mark[s],rd=nm(S3(mk.mid,r(n("wrist")))),rg=nm(S3(mk.ix,mk.pk));let g;
      if(gk==="pron")g=[0,0,-zS];else if(gk==="sup")g=[0,0,zS];else if(gk==="down")g=sp?[-.5,0,.86]:[0,0,-zS];else if(gk==="neutdown")g=nm([0,1,-zS*.9]);
      else if(gk==="hip")g=nm([.2,0,1]);
      else{const tf=kind==="dip"?[1,0,0]:Math.abs(f[1])>.7?(f[1]<0?nm([1,0,-zS*.25]):nm([-1,0,-zS*.4])):[0,1,0];g=P.gd?P.gd:tf}
      if(P.wr)hd_=mv(rot([0,0,1],P.wr*R_),hd_);
      const Rh=mm(fr(hd_,g),tr(fr(rd,rg)));let ta=twist(mm(minrot(mv(Rf,rd),hd_),Rf),Rh,hd_);
      set(n("lowerarm01"),mm(rot(f,ta*.22),Rf),e);set(n("lowerarm02"),mm(rot(f,ta*.68),Rf),mix(e,w,len(S3(r(n("lowerarm02")),r(n("lowerarm01"))))/L.fa));set(n("wrist"),Rh,w);
      const fist=["pron","sup","neut"].includes(gk)&&(kind!=="free"&&!(kind==="floor")||P.fist),cu=fist?[62,88,52]:gk==="down"||gk==="hip"?[4,5,4]:gk==="neutdown"?[55,70,40]:[22,26,16];
      const ax=mv(Rh,rg);for(let q=2;q<6;q++){let pb=n("wrist"),R=Rh;for(let j=1;j<4;j++){const b=n(`finger${q}-${j}`),p=at(pb,r(b));R=mm(rot(ax,-sg*cu[j-1]*R_*(q===5&&!fist?1.15:1)),R);set(b,R,p);pb=b}}
      {let pb=n("wrist"),R=Rh;const pal=nm(X3(M3(ax,sg),mv(Rh,rd)));for(let j=1;j<4;j++){const b=n(`finger1-${j}`),p=at(pb,r(b));const t=fist?[34,30,40]:[6,8,6];R=mm(j===1?mm(rot(mv(Rh,rd),-sg*t[0]*R_),rot(ax,-sg*(fist?18:4)*R_)):rot(nm(A3(ax,mv(Rh,rd),fist?-.9:-.5)),-sg*t[j-1]*R_),R);set(b,R,p);pb=b}}
      const gp=A3(A3(w,hd_,L.g),nm(X3(M3(ax,sg),hd_)),-2.2);
      out.sh.push(S);out.el.push(e);out.wr.push(w);out.gr.push(gp);out["ax"+s]=ax;return}
  };
  ["R","L"].forEach((s,i)=>arm(s,i));
  /* legs: near side (R, +z) first */
  ["R","L"].forEach((s,i)=>{const sg=s==="L"?1:-1,n=x=>x+"."+s,far=s==="L",lt=sp?[0,1,0]:[0,0,1],si=sp?B0[0][1]*sg:-sg;
    const l2=far&&J.K2,Kp=l2?J.K2:J.K,Ap=l2?J.A2:J.A,F=o.front;
    const h=at("root",r(n("upperleg01")));let k,a;
    if(sp){const off=S3(h,Hc);k=A3(Kp,off,i?1:1);a=A3(Ap,off,.85)}
    else{k=[Kp[0],Kp[1],si*(F?F.kz:P.kz??12.5)];a=[Ap[0],Ap[1],si*(F?F.az:P.az??12.5)];}
    /* keep bone lengths */
    let td=nm(S3(k,h));k=A3(h,td,L.t);let sd=nm(S3(a,k));a=A3(k,sd,L.s);
    const hl=M3(sp?B0[0]:[0,0,-1],1),f0=nm(S3(r(n("lowerleg01")),r(n("upperleg01")))),f1=nm(S3(r(n("foot")),r(n("lowerleg01"))));
    const out_=F?(F.kz-L.hx)*.012:.06,hx=nm(A3(hl,sp?[0,0,1]:nm([td[0],td[1],0]),0));
    const Rt=mm(fr(td,hx),tr(fr(f0,[1,0,0]))),Rs=mm(fr(sd,hx),tr(fr(f1,[1,0,0])));
    const sw=mm(minrot(mv(B0,f0),td),B0);set(n("upperleg01"),mm(rot(td,twist(sw,Rt,td)*.5),sw),h);set(n("upperleg02"),Rt,A3(h,td,len(S3(r(n("upperleg02")),r(n("upperleg01"))))));
    set(n("lowerleg01"),Rs,k);set(n("lowerleg02"),Rs,A3(k,sd,len(S3(r(n("lowerleg02")),r(n("lowerleg01"))))));
    const ft=l2?J.ft2:J.ft;let Rf;if(sp){const u=M3(sd,-1);const fz=nm(A3([0,-.12,1],u,-dot([0,-.12,1],u)));Rf=[X3(u,fz),u,fz]}
    else{const fx=[Math.cos(ft*R_),Math.sin(ft*R_),0],u=[-fx[1],fx[0],0];Rf=mm(rot(u,(F?-si*14:-si*5)*R_),[[0,0,-1],u,fx])}
    set(n("foot"),Rf,a);
    const tp=at(n("foot"),r(n("toe"))),bend=P.air||sp||P.nt?0:clamp(-(ft)-4,0,58)*(ft>-120?1:0);
    set(n("toe"),mm(rot(Rf[0],-bend*R_),Rf),tp);out.hip.push(h);out.kn.push(k);out.an.push(a)});
  /* heat map targets */
  const hs=[];for(const n of P.hl||[]){const s=(a,b,q)=>hs.push([a,b,q]);if(n==="knee")s(out.kn[0],out.kn[0],15);if(n==="knees")out.kn.forEach(k=>s(k,k,15));if(n==="hip")out.hip.forEach(k=>s(k,k,18));if(n==="shoulder")out.sh.forEach(k=>s(k,k,16));
    if(n==="neck")s(at("neck01",r("neck01")),at("head",r("head")),12);if(n==="foot")s(out.an[0],A3(out.an[0],mv(T[I["foot.R"]].R,[0,-5,14])),13);if(n==="torso")s(A3(bz(.12),fwOf(tg(.12)),-5),A3(bz(.62),fwOf(tg(.62)),-5),19);
    if(n==="ua")out.sh.forEach((q,i)=>s(q,out.el[i],11));if(n==="l2"){s(out.hip[1],out.kn[1],14);s(out.kn[1],out.an[1],11)}if(n==="lback")s(A3(bz(.2),fwOf(tg(.2)),-7),A3(bz(.36),fwOf(tg(.36)),-7),12);if(n==="ham")out.hip.forEach((q,i)=>s(A3(mix(q,out.kn[i],.3),cF,-4),A3(mix(q,out.kn[i],.85),cF,-4),11));if(n==="wrist")out.wr&&out.wr.forEach(k=>s(k,k,9));if(n==="elbow")out.el.forEach(k=>s(k,k,12))}
  /* skin every part */
  const nb=T.length,Mx=new Float32Array(nb*12);for(let i=0;i<nb;i++){const b=T[i]||T[I.head],R=b.R,q=S3(b.p,mv(R,b.r));Mx.set([...R[0],...R[1],...R[2],...q],i*12)}
  let my=1e9,by=1e9,sy=1e9;const mv12=new Float32Array(12),torso=new Set(["root","spine05","spine04","spine03","spine02","spine01"].map(x=>I[x]));
  const parts=H.parts.map(p=>{const N=p.v,Pn=new Float32Array(N*3),Nn=new Float32Array(N*3),hot=new Float32Array(N);
    for(let i=0,j=0;i<N;i++,j+=3){mv12.fill(0);for(let k=0;k<4;k++){const w=p.bw[i*4+k]/255;if(w){const b=p.bi[i*4+k]*12;for(let q=0;q<12;q++)mv12[q]+=Mx[b+q]*w}}
      const x=p.pos[j],y=p.pos[j+1],z=p.pos[j+2],a=p.nor[j],b=p.nor[j+1],c=p.nor[j+2],m=mv12;
      const X=Pn[j]=m[0]*x+m[3]*y+m[6]*z+m[9],Y=Pn[j+1]=m[1]*x+m[4]*y+m[7]*z+m[10],Z=Pn[j+2]=m[2]*x+m[5]*y+m[8]*z+m[11];
      const u=m[0]*a+m[3]*b+m[6]*c,v=m[1]*a+m[4]*b+m[7]*c,w=m[2]*a+m[5]*b+m[8]*c,l=Math.hypot(u,v,w)||1;Nn[j]=u/l;Nn[j+1]=v/l;Nn[j+2]=w/l;
      if(Y<my)my=Y;if(p.n==="tank"&&Y<by)by=Y;if(p.n==="shorts"&&torso.has(p.bi[i*4])&&Y<sy)sy=Y;
      let h=0;for(const[s,e,q]of hs){const ex=e[0]-s[0],ey=e[1]-s[1],ez=e[2]-s[2],L2=ex*ex+ey*ey+ez*ez,t=L2?clamp(((X-s[0])*ex+(Y-s[1])*ey+(Z-s[2])*ez)/L2,0,1):0,D=Math.hypot(X-s[0]-ex*t,Y-s[1]-ey*t,Z-s[2]-ez*t),k=clamp((1-D/q)*2.2,0,1);if(k>h)h=k}hot[i]=h*h*(3-2*h)}
    return{n:p.n,pos:Pn,nor:Nn,hot,uv:p.uvs,idx:p.idx}});
  out.head=at("head",[0,r("head")[1]+8,r("head")[2]]);out.shc=Sc;out.hipc=Hc;out.my=my;out.backY=Math.min(by,has("bench")?1e9:by);out.seatY=sy;out.parts=parts;out.fwd=cF;return out}
return{load,pose,get L(){return H&&H.L}}})();
if(typeof module!=="undefined")module.exports=HUMAN;
