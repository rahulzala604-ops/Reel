// node render.js            -> final/reel_11_protein_signals.mp4
// node render.js sheet a b n -> build/sheet.jpg, n frames between a and b seconds
const { chromium } = require('playwright'), { spawn, execFileSync } = require('child_process'), fs = require('fs'), path = require('path');
const D = __dirname, FPS = 30, B = path.join(D, 'build');
(async () => {
  const br = await chromium.launch();
  const open = async () => { const p = await br.newPage(); p.on('pageerror', e => { console.error(e); process.exit(1) }); await p.goto('file://' + path.join(D, 'anim.html')); await p.evaluate(() => ready); return p };
  const shot = async (p, t) => Buffer.from((await p.evaluate(t => frame(t), t)).split(',')[1], 'base64');
  if (process.argv[2] === 'sheet') {
    const list = process.argv.slice(3).join(' ').split(/[ ,]+/).map(Number), p = await open(), dir = path.join(B, 'sheet'); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
    for (const [i, t] of list.entries()) fs.writeFileSync(`${dir}/${String(i).padStart(3, '0')}.jpg`, await shot(p, t));
    const cols = Math.min(5, list.length); execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', `${dir}/%03d.jpg`, '-vf', `scale=400:-1,tile=${cols}x${Math.ceil(list.length / cols)}`, '-frames:v', '1', path.join(B, 'sheet.jpg')]);
    return br.close();
  }
  const p0 = await open(), total = await p0.evaluate(() => TL.total), N = Math.round(total * FPS), K = 4, per = Math.ceil(N / K);
  await Promise.all([...Array(K).keys()].map(async k => {
    const p = await open(), ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', FPS, '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-threads', '1', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', `${B}/seg${k}.mp4`], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = k * per; f < Math.min(N, (k + 1) * per); f++) if (!ff.stdin.write(await shot(p, f / FPS))) await new Promise(r => ff.stdin.once('drain', r));
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }));
  await br.close();
  fs.writeFileSync(`${B}/segs.txt`, [...Array(K).keys()].map(k => `file seg${k}.mp4`).join('\n'));
  fs.mkdirSync(path.join(D, 'final'), { recursive: true });
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-i', `${B}/segs.txt`, '-i', `${B}/mix.wav`, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-ac', '2', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', String(N / FPS), path.join(D, 'final/reel_11_protein_signals.mp4')], { stdio: 'inherit' });
})();
