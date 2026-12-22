// node render.js            -> build/video.mp4 (4 browsers in parallel)
// node render.js 1.2 7 ...  -> build/look/*.jpg stills at those seconds
const fs=require('fs'),{spawn}=require('child_process'),{chromium}=require('playwright');
const B=__dirname+'/build',FPS=30,N=Math.round(28.5*FPS),b64=f=>fs.readFileSync(f,'base64');
const src=Object.fromEntries(fs.readdirSync(B+'/a').filter(f=>/(jpg|png)$/.test(f)).map(f=>[f.slice(0,-4),`data:image/${f.endsWith('png')?'png':'jpeg'};base64,${b64(`${B}/a/${f}`)}`]));
const html=`<style>@font-face{font-family:Yatra;src:url(data:font/woff2;base64,${b64(B+'/fonts/yatra.woff2')})}</style><canvas id=c width=1080 height=1920></canvas><script>${fs.readFileSync(__dirname+'/scenes.js','utf8')}</script>`;
async function page(b){const p=await b.newPage();p.on('pageerror',e=>{console.error(e.message);process.exit(1)});await p.setContent(html);await p.evaluate(async d=>{await document.fonts.load('50px Yatra');await init(d)},src);return p}
const shot=(p,t)=>p.evaluate(t=>{draw(t);return cv.toDataURL('image/jpeg',.94).slice(23)},t).then(s=>Buffer.from(s,'base64'));
(async()=>{const T=process.argv.slice(2).map(Number);
 if(T.length){fs.rmSync(B+'/look',{recursive:true,force:true});fs.mkdirSync(B+'/look');const b=await chromium.launch(),p=await page(b);for(const t of T)fs.writeFileSync(`${B}/look/${t.toFixed(2).padStart(5,'0')}.jpg`,await shot(p,t));return b.close()}
 const K=4;await Promise.all([...Array(K).keys()].map(async j=>{const b=await chromium.launch(),p=await page(b),f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-c:v','libx264','-preset','medium','-crf','19','-maxrate','11M','-bufsize','22M','-pix_fmt','yuv420p','-threads','1',`${B}/seg${j}.mp4`],{stdio:['pipe','inherit','inherit']});
  const done=new Promise(r=>f.on('close',r));for(let i=Math.floor(N*j/K);i<Math.floor(N*(j+1)/K);i++)if(!f.stdin.write(await shot(p,i/FPS)))await new Promise(r=>f.stdin.once('drain',r));f.stdin.end();if(await done)process.exit(1);await b.close()}));
 fs.writeFileSync(B+'/segs.txt',[...Array(K).keys()].map(j=>`file seg${j}.mp4`).join('\n'));
 spawn('ffmpeg',['-v','error','-y','-f','concat','-i',B+'/segs.txt','-c','copy',B+'/video.mp4'],{stdio:'inherit'})})();
