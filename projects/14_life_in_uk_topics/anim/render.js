// node anim/render.js TOPIC stills t1 t2 ...  |  node anim/render.js TOPIC video
const {chromium}=require('playwright'),{spawn}=require('child_process'),fs=require('fs');const FPS=30,WK=4,[,,T,mode,...ts]=process.argv,B=`build/${T}`;
const WIDE=JSON.parse(fs.readFileSync(`topics/${T}.json`)).wide,VP=WIDE?{width:1920,height:1080}:{width:1080,height:1920};
const html=`<!DOCTYPE html><meta charset="utf-8"><style>@font-face{font-family:B;src:url(../../anim/baloo2-800.woff2)}html,body{margin:0}svg{display:block}text{font-family:B;font-weight:800}</style><div id="r"></div>`+['timeline.js','../../anim/icons.js','../../anim/lib.js','../../anim/props.js','../../anim/scene.js',...(WIDE?['../../anim/wide.js']:[])].map(s=>`<script src="${s}"></script>`).join('');
fs.writeFileSync(`${B}/index.html`,html);
(async()=>{const b=await chromium.launch(),mk=async()=>{const p=await b.newPage({viewport:VP});p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto(`file://${process.cwd()}/${B}/index.html`);await p.evaluate(()=>document.fonts.load('800 40px B'));return p};
const shot=(p,t,o)=>p.evaluate(t=>draw(t),t).then(()=>p.screenshot(o));
if(mode=='thumb'){const p=await mk();await p.evaluate(()=>thumb());fs.mkdirSync('final',{recursive:true});await p.screenshot({path:`final/life_in_uk_${T}_thumbnail.jpg`,type:'jpeg',quality:90})}
else if(mode=='stills'){const p=await mk();const auto=await p.evaluate(()=>[1,...Q.flatMap(q=>[L[q.a].t0-.6,...q.b.map(b=>b.o).filter(o=>o!=null).filter((o,i,a)=>a.indexOf(o)==i).map(o=>chunkT(L[q.e],o)-.12),L[q.e].t1-.05]),TL.D-2]);let i=0;for(const t of ts.length?ts:auto)await shot(p,+t,{path:`${B}/s${String(i++).padStart(2,'0')}.png`});console.log(i,'stills')}
else{const D=await(await mk()).evaluate(()=>TL.D),N=Math.floor(D*FPS);await Promise.all([...Array(WK).keys()].filter(w=>!process.env.PARTS||process.env.PARTS.includes(w)).map(async w=>{   // PARTS=3 : make only that quarter again
const p=await mk(),a=Math.floor(N*w/WK),z=Math.floor(N*(w+1)/WK);
const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-threads','1',`${B}/p${w}.mp4`],{stdio:['pipe',1,2]});
for(let i=a;i<z;i++){const j=await shot(p,i/FPS,{type:'jpeg',quality:94});if(!f.stdin.write(j))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r))}));
fs.writeFileSync(`${B}/list.txt`,[...Array(WK).keys()].map(w=>`file p${w}.mp4`).join('\n'))}
await b.close()})();
