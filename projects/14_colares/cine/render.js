// node render.js still OUTDIR name@k[,name@k..]  |  node render.js film OUTDIR name[,name..]   (env W,H)
const http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process'),{chromium}=require('playwright');
const [,,mode,out,list]=process.argv,W=+(process.env.W||1920),H=+(process.env.H||864),D=__dirname,P=path.join(D,'..');fs.mkdirSync(out,{recursive:true});
const plan=fs.readFileSync(P+'/build/plan.json','utf8'),TH=process.env.HOME+'/.claude/skills/make-3d-video/studio/node_modules/three/build/three.min.js';
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);let f=u=='/three.min.js'?TH:u.startsWith('/img/')?P+'/images/'+path.basename(u):D+'/'+path.basename(u=='/'?'page.html':u);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}
 if(u=='/'){r.writeHead(200,{'Content-Type':'text/html'});return r.end(fs.readFileSync(f,'utf8').replace('__PLAN__',plan))}r.writeHead(200,{'Content-Type':f.endsWith('.js')?'text/javascript':f.endsWith('.png')?'image/png':'image/jpeg'});fs.createReadStream(f).pipe(r)});
(async()=>{await new Promise(r=>srv.listen(0,r));const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),pg=await b.newPage({viewport:{width:W,height:H}});let bad=0;
 pg.on('pageerror',e=>{bad++;console.log('ERR',e.message,(e.stack||'').split('\n')[1])});pg.on('console',m=>{if(/error/i.test(m.type()))console.log('CON',m.text().slice(0,600))});
 await pg.goto(`http://localhost:${srv.address().port}/?w=${W}&h=${H}`);await pg.waitForFunction('window.READY',null,{timeout:60000});
 for(const it of list.split(',')){const [n,k]=it.split('@'),N=await pg.evaluate(async n=>{await PREP(n);return INFO(n)},n);
  if(mode=='still'){await pg.evaluate(([n,f])=>DRAW(n,f),[n,Math.min(N-1,Math.round(N*(k||.5)))]);await pg.screenshot({path:`${out}/${n}_${k||.5}.jpg`,type:'jpeg',quality:88})}
  else{const t0=Date.now(),o=`${out}/${n}.mp4`,e=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',o+'.tmp.mp4'],{stdio:['pipe','inherit','inherit']}),d=new Promise(r=>e.on('exit',r));
   for(let f=0;f<N;f++){await pg.evaluate(([n,f])=>DRAW(n,f),[n,f]);if(!e.stdin.write(await pg.screenshot({type:'jpeg',quality:95})))await new Promise(r=>e.stdin.once('drain',r))}
   e.stdin.end();if(await d||bad){console.log('FAIL',n);process.exit(1)}fs.renameSync(o+'.tmp.mp4',o);console.log(n,N,'frames',((Date.now()-t0)/1000).toFixed(0)+'s')}
  await pg.evaluate(n=>FREE(n),n)}
 await b.close();srv.close();process.exit(bad?1:0)})().catch(e=>{console.log('DIE',e.message);process.exit(1)});
