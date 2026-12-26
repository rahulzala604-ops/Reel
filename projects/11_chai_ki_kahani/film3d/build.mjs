// Bundles src/film.js with three.js into ONE self-contained HTML file: film.html
import * as esbuild from 'esbuild';
import fs from 'fs';
const r = await esbuild.build({ entryPoints: ['src/film.js'], bundle: true, format: 'iife', minify: true, write: false, loader: { '.json': 'json' }, target: 'es2020' });
let audio = '__AUDIO__';
if (fs.existsSync('audio_mix.m4a')) audio = 'data:audio/mp4;base64,' + fs.readFileSync('audio_mix.m4a').toString('base64');
const html = fs.readFileSync('page.html', 'utf8').replace('__AUDIO__', audio).replace('<script>__BUNDLE__</script>', () => '<script>' + r.outputFiles[0].text.replace(/<\/script/g, '<\\/script') + '</script>');
fs.writeFileSync('film.html', html);
console.log('film.html', (html.length / 1e6).toFixed(2), 'MB');
