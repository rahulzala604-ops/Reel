// node anim/render.js stills t1 t2 ...   |   node anim/render.js video
const {chromium}=require('playwright'),{spawn,execFileSync}=require('child_process'),fs=require('fs');const FPS=30,WK=4;
(async()=>{const b=await chromium.launch(),mk=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+__dirname+'/index.html#r');await p.evaluate(()=>document.fonts.load('800 40px B'));return p};
const shot=(p,t,o)=>p.evaluate(t=>draw(t),t).then(()=>p.screenshot(o));
if(process.argv[2]=='stills'){const p=await mk();let i=0;for(const t of process.argv.slice(3))await shot(p,+t,{path:`build/s${String(i++).padStart(2,'0')}.png`})}
else{const D=await(await mk()).evaluate(()=>TL.D),N=Math.floor(D*FPS);await Promise.all([...Array(WK).keys()].map(async w=>{const p=await mk(),a=Math.floor(N*w/WK),z=Math.floor(N*(w+1)/WK);
const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-threads','1',`build/p${w}.mp4`],{stdio:['pipe',1,2]});
for(let i=a;i<z;i++){const j=await shot(p,i/FPS,{type:'jpeg',quality:94});if(!f.stdin.write(j))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r))}));
fs.writeFileSync('build/list.txt',[...Array(WK).keys()].map(w=>`file p${w}.mp4`).join('\n'));}
await b.close()})();
