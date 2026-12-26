// Renders film.html frame by frame in headless Chromium.
//   node render.js stills OUTDIR W H t1 t2 ...     -> PNG stills
//   node render.js video OUT.mp4 W H [fps] [t0] [t1] -> silent H.264 video (piped to ffmpeg)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs'), path = require('path');
(async () => {
  const [mode, out, W, H, ...rest] = process.argv.slice(2);
  const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: 400, height: 400 } });
  const errors = [];
  page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') errors.push(m.text()); });
  page.on('pageerror', (e) => errors.push('PAGEERROR ' + e.message));
  await page.goto('file://' + path.resolve('film.html') + `?render&w=${W}&h=${H}`);
  await page.waitForFunction(() => window.FILM, null, { timeout: 120000 }).catch(() => {});
  if (errors.length) console.log('console:', errors.slice(0, 10).join('\n'));
  const grab = async (t) => {
    const url = await page.evaluate((t) => { window.FILM.renderAt(t); return window.FILM.canvas.toDataURL('image/jpeg', 0.94); }, t);
    return Buffer.from(url.split(',')[1], 'base64');
  };
  if (mode === 'stills') {
    fs.mkdirSync(out, { recursive: true });
    for (const t of rest.map(Number)) {
      const s = Date.now(); const b = await grab(t);
      fs.writeFileSync(path.join(out, `t${t.toFixed(2).padStart(6, '0')}.jpg`), b);
      console.log('t', t, (Date.now() - s) + 'ms');
    }
  } else {
    const fps = +(rest[0] || 30), total = await page.evaluate(() => window.FILM.DATA.total);
    const t0 = +(rest[1] || 0), t1 = Math.min(+(rest[2] || total), total);
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
      '-vf', 'scale=1080:1920:flags=lanczos', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    const n0 = Math.round(t0 * fps), n1 = Math.round(t1 * fps);
    const start = Date.now();
    for (let n = n0; n < n1; n++) {
      const b = await grab(n / fps);
      if (!ff.stdin.write(b)) await new Promise((r) => ff.stdin.once('drain', r));
      if ((n - n0) % 60 === 0) { const el = (Date.now() - start) / 1000, per = el / (n - n0 + 1); console.log(`frame ${n}/${n1}  ${per.toFixed(2)} s/frame  eta ${((n1 - n) * per / 60).toFixed(1)} min`); }
    }
    ff.stdin.end(); await new Promise((r) => ff.on('close', r));
    console.log('done', out);
  }
  if (errors.length) console.log('console (end):', [...new Set(errors)].slice(0, 10).join('\n'));
  await browser.close();
})();
