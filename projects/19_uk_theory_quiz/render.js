// node render.js info | still <t,t,...> <outdir> | video <from> <to> <out.mp4>   (30 fps)
const { chromium } = require('playwright'), fs = require('fs'), { spawn } = require('child_process');
(async () => {
  const [mode, a, b, c] = process.argv.slice(2), br = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await br.newPage();
  p.on('pageerror', e => console.log('PAGEERR', e.stack.slice(0, 500))); p.on('console', m => m.type() === 'error' && console.log(m.text().slice(0, 300)));
  await p.goto('file://' + __dirname + '/index.html'); await p.evaluate(t => { window.TIMING = t; }, JSON.parse(fs.readFileSync(__dirname + '/' + (process.env.TIMING || 'timing.json'))));
  await p.addScriptTag({ path: __dirname + '/' + (process.env.BUNDLE || 'bundle.js') }); await p.evaluate(() => window.ready);
  const shot = async (t, q) => Buffer.from((await p.evaluate(([t, q]) => { window.draw(t); return document.getElementById('c').toDataURL('image/jpeg', q); }, [t, q])).split(',')[1], 'base64');
  if (mode === 'info') console.log(JSON.stringify(await p.evaluate(() => ({ signals: window.signals, cutin: [0, 1, 2, 3, 3.5].map(s => +window.gapAt(window.signals.r[5] + s).toFixed(2)), col: window.checkCollisions() }))));
  if (mode === 'still') { fs.mkdirSync(b, { recursive: true }); const t0 = Date.now(), L = a.split(','); for (const t of L) fs.writeFileSync(`${b}/${(+t).toFixed(2).padStart(5, '0')}.jpg`, await shot(+t, .85)); console.log(((Date.now() - t0) / L.length).toFixed(0), 'ms per frame'); }
  if (mode === 'video') { const f = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '15', '-pix_fmt', 'yuv420p', '-r', '30', c], { stdio: ['pipe', 'inherit', 'inherit'] }); const end = new Promise(r => f.on('close', r)); for (let i = +a; i < +b; i++) { if (!f.stdin.write(await shot(i / 30, .95))) await new Promise(r => f.stdin.once('drain', r)); if (i % 100 === 0) console.log('frame', i); } f.stdin.end(); console.log('done', await end); }
  await br.close();
})();
