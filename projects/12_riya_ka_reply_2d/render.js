// node render.js            -> build/video.mp4 (4 browsers at once)
// node render.js 3.2 7 ...  -> build/still_<t>.jpg
const { chromium } = require('playwright'), { spawn, execFileSync } = require('child_process'), fs = require('fs'), os = require('os');
const D = process.env.REEL_DIR ? require('path').resolve(process.env.REEL_DIR) : __dirname;  // another project can reuse this renderer
const J = JSON.parse(fs.readFileSync(D + '/timeline.json')), N = Math.floor(J.end * J.fps), B = D + '/build/';
async function page() { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => { console.error(e); process.exit(1) }); await p.goto('file://' + D + '/reel.html'); await p.evaluate(async j => { J = j; await Promise.all(['700 20px M', '900 20px M', '20px A'].map(f => document.fonts.load(f))) }, J); return [b, p] }
const shot = async (p, t) => { await p.evaluate(t => draw(t), t); return p.screenshot({ type: 'jpeg', quality: 93 }) };
(async () => {
  const st = process.argv.slice(2).map(Number);
  if (st.length) { const [b, p] = await page(); for (const t of st) fs.writeFileSync(`${B}still_${t}.jpg`, await shot(p, t)); return b.close() }
  const W = os.cpus().length, f = k => Math.floor(N * k / W);
  await Promise.all([...Array(W)].map(async (_, k) => {
    const [b, p] = await page(), ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', J.fps, '-i', '-', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '15', '-pix_fmt', 'yuv420p', '-vf', 'scale=in_range=full:out_range=tv', `${B}p${k}.mp4`], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let n = f(k); n < f(k + 1); n++) if (!ff.stdin.write(await shot(p, n / J.fps))) await new Promise(r => ff.stdin.once('drain', r));
    ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
  }));
  fs.writeFileSync(B + 'l.txt', [...Array(W)].map((_, k) => `file 'p${k}.mp4'\n`).join(''));
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', B + 'l.txt', '-i', D + '/audio/mix.wav', '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', D + '/final/' + (J.name || 'Riya_Ka_Reply_2D') + '.mp4']);
})();
