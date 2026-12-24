/* Renders the demos to ../moves/<key>.webp (12 frames, 4 x 3) and ../moves/t/<key>.webp (start and end).
   node render_demos.js            all, final quality
   node render_demos.js check OUT  start and end poses on contact sheets
   Needs playwright, and three@0.128.0: set THREE=/path/to/three.min.js */
const fs=require("fs"),path=require("path"),http=require("http"),{chromium}=require("playwright");
const PG=path.join(__dirname,"../../posture-guide"),OUT=path.join(__dirname,"../moves"),DEMOS=require("./demos.js");
const sub=(s,a,b)=>{if(!s.includes(a))throw Error("patch target missing: "+a.slice(0,60));return s.replace(a,()=>b)};
let H=fs.readFileSync(PG+"/human.js","utf8"),S=fs.readFileSync(PG+"/stage.js","utf8");
/* far leg may stand wider, trunk may bend sideways, shoulders may shrug, palms may rest on a wall */
H=sub(H,"si*(F?F.kz:P.kz??12.5)","si*(F?F.kz:(far?P.kzF??P.kz:P.kz)??12.5)");H=sub(H,"si*(F?F.az:P.az??12.5)","si*(F?F.az:(far?P.azF??P.az:P.az)??12.5)");
H=sub(H,"const sp1=(n,tt)=>{","const LB=(P.lb||0)*R_,lbp=(p,t)=>LB?A3(Hc,mv(rot([1,0,0],LB*t*.55),S3(p,Hc))):p,lbr=(B,t)=>LB?mm(rot([1,0,0],LB*t),B):B;const sp1=(n,tt)=>{");
H=sub(H,"set(n,tq(B,t),A3(bz(t),B[2],q[2]-(z0+(z1-z0)*clamp(t,0,1))))","set(n,lbr(tq(B,t),clamp(t,0,1)),lbp(A3(bz(t),B[2],q[2]-(z0+(z1-z0)*clamp(t,0,1))),clamp(t,0,1)))");
H=sub(H,"set(n,tq(base(D2(ua+(i===3?d2:d*[.4,.85,1.1][i]))),1),p)","set(n,lbr(tq(base(D2(ua+(i===3?d2:d*[.4,.85,1.1][i]))),1),1),p)");
H=sub(H,"a=A3(Ap,off,.85)}","a=A3(Ap,off,.85);if(P.sk){const u=far&&P.sk2||P.sk,w=far&&P.ss2||P.ss;k=A3(h,nm(u),L.t);a=A3(k,nm(w),L.s)}}");
H=sub(H,"*(P.ce??1),cf=","*(P.ce??1)+(P.sg||0),cf=");
H=sub(H,"G=[S[0]+rel[0],S[1]+rel[1],zS*hz];if(P.tw)","G=[S[0]+rel[0],S[1]+rel[1],zS*hz+(LB?S[2]-zS*L.sx:0)];if(P.tw)");
H=sub(H,'return fin(e,W,nm([1,-.12,zS*.12]),"down")}','return fin(e,W,P.wallh?[.1,1,0]:P.hdir?P.hdir:nm([1,-.12,zS*.12]),"down")}');
S=sub(S,"const k=(L.u+L.f)/58;let E,W;","if(P.hy!=null)gy=P.hy;const k=(L.u+L.f)/58;let E,W;");
S=sub(S,"const floor=P.air?","const floor=P0.fl!=null?P0.fl:P.air?");
S=sub(S,"B.position.y=-floor;pts.forEach(p=>{p.y-=floor});","if(P0.fx)P0.fx({T,m,G,h,J,mesh,rod,box,floor,mid,gr,v,pts,ox:P0.ox||0,oy:P0.oy||0});B.position.y=-floor;B.position.x=P0.ox||0;pts.forEach(p=>{p.y-=floor;p.x+=P0.ox||0});");
const page0=`<!doctype html><body><script src="/three.js"></script><script src="/human.js"></script><script src="/stage.js"></script><script src="/demos.js"></script><script src="/demo_stage.js"></script>`;
const srv=http.createServer((q,r)=>{const u=q.url.split("?")[0];const m={"/":[page0,"text/html"],"/human.js":[H,"text/javascript"],"/stage.js":[S,"text/javascript"],"/three.js":[()=>fs.readFileSync(process.env.THREE),"text/javascript"],"/demos.js":[()=>fs.readFileSync(__dirname+"/demos.js"),"text/javascript"],"/demo_stage.js":[()=>fs.readFileSync(__dirname+"/demo_stage.js"),"text/javascript"]}[u];
  try{r.setHeader("content-type",m?m[1]:"application/octet-stream");r.end(m?typeof m[0]==="function"?m[0]():m[0]:fs.readFileSync(PG+u))}catch(e){r.statusCode=404;r.end()}});
(async()=>{await new Promise(k=>srv.listen(0,k));const port=srv.address().port,check=process.argv[2]==="check",only=(process.env.ONLY||"").split(",").filter(Boolean);
  const list=DEMOS.filter(d=>!only.length||only.includes(d[0])),w=+(process.env.JOBS||3),t0=Date.now(),b=await chromium.launch({args:["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]});
  if(!check)fs.mkdirSync(OUT,{recursive:true});const cells={};
  await Promise.all(Array.from({length:w},async(_,j)=>{const p=await b.newPage();p.on("pageerror",e=>console.log("ERR",e.message));await p.goto(`http://localhost:${port}/`);await p.evaluate(()=>STAGE.load("/human/"));
    for(let i=j;i<list.length;i+=w){const d=list[i];if(!check&&!only.length&&fs.existsSync(`${OUT}/${d[0]}.webp`)&&process.env.RESUME)continue;
      try{const r=await p.evaluate(([k,check])=>{const d=DEMOS.find(x=>x[0]===k),N=check?2:12,W=check?230:480,Hh=W,fr=DEMO.frames(d,N),o=document.createElement("canvas");o.width=check?W*N:W*4;o.height=check?Hh:Hh*3;const x=o.getContext("2d");if(!check){x.fillStyle="#14161b";x.fillRect(0,0,o.width,o.height)}const c=document.createElement("canvas");const th=document.createElement("canvas");th.width=448;th.height=224;const tx=th.getContext("2d");tx.fillStyle="#14161b";tx.fillRect(0,0,448,224);tx.imageSmoothingQuality="high";
        c.width=W;c.height=Hh;fr.forEach((f,i)=>{STAGE.draw(f,c,W,Hh);check?x.drawImage(c,i*W,0):x.drawImage(c,i%4*W,Math.floor(i/4)*Hh);if(!check&&(i===0||i===N-1))tx.drawImage(c,i?224:0,0,224,224)});fr.forEach(f=>STAGE.free(f.g));
        return check?[o.toDataURL("image/png")]:[o.toDataURL("image/webp",.72),th.toDataURL("image/webp",.8)]},[d[0],check]);
        const buf=u=>Buffer.from(u.split(",")[1],"base64");if(check)cells[d[0]]=r[0];else{fs.writeFileSync(`${OUT}/${d[0]}.webp`,buf(r[0]));fs.mkdirSync(OUT+"/t",{recursive:true});fs.writeFileSync(`${OUT}/t/${d[0]}.webp`,buf(r[1]))}}catch(e){console.log("FAIL",d[0],e.message.slice(0,200))}}}));
  if(check){const o=process.argv[3];fs.mkdirSync(o,{recursive:true});const ks=list.map(d=>d[0]).filter(k=>cells[k]);const p=await b.newPage({viewport:{width:1880,height:1000}});for(let i=0;i<ks.length;i+=16){await p.setContent(`<body style="margin:0;background:#2a2d35;color:#fff;font:15px sans-serif;display:grid;grid-template-columns:repeat(4,1fr);gap:4px">${ks.slice(i,i+16).map(k=>`<div style="background:#14161c">${k}<br><img src="${cells[k]}" style="display:block"></div>`).join("")}`);await p.screenshot({path:`${o}/s${i/16}.png`,fullPage:true})}}
  await b.close();srv.close();console.log(list.length,"demos",((Date.now()-t0)/1e3).toFixed(0)+"s")})();
