// Shared kit for the UK driving films (Three.js): renderer, toy vehicles, houses, trees, people, 2D overlay.
// Taken from projects/15_uk_driving_roundabout/scene.js. The page needs <canvas id="c"> and window.TIMING.
import * as THREE from 'three';
const W = 1080, H = 1920, D = Math.PI / 180;
const T = window.TIMING;
const S = Object.fromEntries(T.lines.map(l => [l.key, l]));
// timing.json "at" can move an action onto its word, e.g. {"left:0.62": 0.8}
const at = (k, f0, f = T.at?.[k + ':' + f0] ?? f0) => S[k].start + (S[k].end - S[k].start) * f;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const pop = x => { x = clamp(x); return x === 0 ? 0 : 1 + 2.2 * Math.pow(x - 1, 3) + 1.2 * Math.pow(x - 1, 2); };
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

// ---------- renderer ----------
const gl = document.createElement('canvas'); const out = document.getElementById('c'); const g = out.getContext('2d');
const renderer = new THREE.WebGLRenderer({ canvas: gl, antialias: true, preserveDrawingBuffer: true });
renderer.setSize(W, H, false); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.12;
const scene = new THREE.Scene(); scene.background = new THREE.Color('#a9dcf7'); scene.fog = new THREE.Fog('#c4e6f7', 130, 330);
scene.add(new THREE.HemisphereLight('#e2f3ff', '#7f9a5c', 1.7));
const sun = new THREE.DirectionalLight('#fff0d2', 3.1); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.05; scene.add(sun, sun.target);
const cam = new THREE.PerspectiveCamera(50, W / H, 0.5, 700);
const mir = new THREE.PerspectiveCamera(28, 3.2, .3, 500);
const mat = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: .85, ...o });
const add = (geo, m, x = 0, y = 0, z = 0, p = scene, sh = true) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.castShadow = sh; o.receiveShadow = true; p.add(o); return o; };
const box = (w, h, d) => new THREE.BoxGeometry(w, h, d);
function rounded(w, h, d, r) { // body with rounded side profile, length along z
  const s = new THREE.Shape(), a = d / 2, b = h / 2; s.moveTo(-a + r, -b); s.lineTo(a - r, -b); s.quadraticCurveTo(a, -b, a, -b + r); s.lineTo(a, b - r); s.quadraticCurveTo(a, b, a - r, b); s.lineTo(-a + r, b); s.quadraticCurveTo(-a, b, -a, b - r); s.lineTo(-a, -b + r); s.quadraticCurveTo(-a, -b, -a + r, -b);
  const e = new THREE.ExtrudeGeometry(s, { depth: w - .16, bevelEnabled: true, bevelSize: .08, bevelThickness: .08, bevelSegments: 3 }); e.translate(0, 0, -(w - .16) / 2); e.rotateY(Math.PI / 2); return e;
}
function tex(w, h, f) { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }
const flat = (geo, m, y) => { geo.rotateX(-Math.PI / 2); return add(geo, m, 0, y, 0, scene, false); };

const white = mat('#f7f7f2', { roughness: .7 });
const trunk = mat('#7a5636'), leaves = ['#4f9a3f', '#5fae48', '#3f8a45', '#79b84a'].map(c => mat(c, { flatShading: true }));
function tree(x, z, s = 1, p = scene) { add(new THREE.CylinderGeometry(.22 * s, .34 * s, 2.6 * s, 8), trunk, x, 1.3 * s, z, p); const m = leaves[Math.floor(rnd() * 4)]; for (const [dx, y, dz, r] of [[0, 4, 0, 1.9], [1, 3.3, .5, 1.3], [-.9, 3.4, -.5, 1.4], [.1, 5.3, 0, 1.3]]) add(new THREE.IcosahedronGeometry(r * s, 1), m, x + dx * s, y * s, z + dz * s, p); }
const brick = ['#b9614a', '#c4775a', '#a95440', '#d8c3a0'].map(c => mat(c)), roof = [mat('#5b4a4c'), mat('#6d4038')], glass = mat('#bfe3f2', { roughness: .2 }), doorC = ['#1f5fa8', '#c8323a', '#2c7a4b', '#f0b429'].map(c => mat(c));
function house(x, z, ry, k) { const q = new THREE.Group(); q.position.set(x, 0, z); q.rotation.y = ry; scene.add(q); add(box(9, 5.6, 7.5), brick[k % 4], 0, 2.8, 0, q);
  const s = new THREE.Shape(); s.moveTo(-4.3, 0); s.lineTo(4.3, 0); s.lineTo(0, 3); const e = new THREE.ExtrudeGeometry(s, { depth: 9.6, bevelEnabled: false }); e.translate(0, 0, -4.8); e.rotateY(Math.PI / 2); add(e, roof[k % 2], 0, 5.6, 0, q); add(box(.9, 2.2, .9), brick[(k + 1) % 4], 3, 8.2, 0, q);
  for (const [a, y] of [[-2.6, 4.2], [0, 4.2], [2.6, 4.2], [-2.6, 1.7], [2.6, 1.7]]) { add(box(1.7, 1.4, .12), white, a, y, 3.78, q); add(box(1.4, 1.1, .14), glass, a, y, 3.8, q); } add(box(1.1, 2.2, .14), doorC[k % 4], 0, 1.1, 3.8, q); add(box(9.4, 1, .5), leaves[2], 0, .5, 7, q); return q; }
// ---------- vehicles ----------
const tyre = mat('#1d1f23'), rim = mat('#c9ced4', { metalness: .5, roughness: .35 }), glow = tex(64, 64, c => { const q = c.createRadialGradient(32, 32, 0, 32, 32, 32); q.addColorStop(0, 'rgba(255,190,60,1)'); q.addColorStop(.35, 'rgba(255,150,20,.55)'); q.addColorStop(1, 'rgba(255,140,0,0)'); c.fillStyle = q; c.fillRect(0, 0, 64, 64); });
function vehicle(color, o = {}) { // front faces -z
  const v = new THREE.Group(), L = o.bus ? 10.4 : 4.3, w = o.bus ? 2.5 : 1.85, paint = mat(color, { roughness: .32, metalness: .12 }), dark = mat('#26384a', { roughness: .12, metalness: .3 }); v.wheels = []; v.blink = { l: [], r: [] };
  if (o.bus) { add(rounded(w, 3.9, L, .3), paint, 0, 2.5, 0, v); for (const y of [1.95, 3.55]) { add(box(w + .06, .8, L - 1.2), dark, 0, y, 0, v); add(box(w - .3, .85, L + .04), dark, 0, y, 0, v); } add(box(w + .08, .1, L - .4), mat('#f2d9a0'), 0, 2.72, 0, v); }
  else { add(rounded(w, .78, L, .3), paint, 0, .76, 0, v); const cab = new THREE.Shape(); cab.moveTo(-1.0, 0); cab.lineTo(-.42, .68); cab.quadraticCurveTo(-.3, .78, -.1, .78); cab.lineTo(1.1, .78); cab.quadraticCurveTo(1.35, .76, 1.5, .55); cab.lineTo(1.85, 0);
    const ex = (sw, m, y, sc) => { const e = new THREE.ExtrudeGeometry(cab, { depth: sw, bevelEnabled: false }); e.translate(0, 0, -sw / 2); e.rotateY(-Math.PI / 2); const q = add(e, m, 0, y, .0, v); q.scale.set(1, sc, 1); return q; };
    const gm = o.clear ? new THREE.MeshStandardMaterial({ color: '#9fd0e6', transparent: true, opacity: .38, roughness: .1, depthWrite: false }) : dark; ex(w - .2, gm, 1.12, 1).castShadow = true; add(box(w - .22, .09, 1.35), paint, 0, 1.92, .5, v); for (const s of [-1, 1]) { add(box(.07, .78, .1), paint, s * (w / 2 - .14), 1.5, .42, v); add(box(.2, .16, .12), paint, s * (w / 2 + .1), 1.2, -.75, v); } }
  for (const s of [-1, 1]) for (const z of [-L * .31, L * .31]) { const r = o.bus ? .5 : .36, q = new THREE.Group(); q.position.set(s * (w / 2 - .08), r + .08, z); const a = add(new THREE.CylinderGeometry(r, r, .26, 20).rotateZ(Math.PI / 2), tyre, 0, 0, 0, q); add(new THREE.CylinderGeometry(r * .6, r * .6, .28, 6).rotateZ(Math.PI / 2), rim, 0, 0, 0, q); v.add(q); v.wheels.push([q, r]); }
  const hy = o.bus ? 1.1 : .86; for (const s of [-1, 1]) { add(box(.42, .2, .06), mat('#fffbe6', { emissive: '#fff3c0', emissiveIntensity: .9 }), s * (w / 2 - .34), hy, -L / 2 - .02, v); const br = mat('#c2141d', { emissive: '#ff1a1a', emissiveIntensity: .25 }); add(box(.36, .22, .06), br, s * (w / 2 - .3), hy + .04, L / 2 + .02, v); (v.brakes ??= []).push(br);
    for (const z of [-L / 2 - .05, L / 2 + .05]) { const m = mat('#a8640c', { emissive: '#ff9a00', emissiveIntensity: 0 }); add(box(.2, .22, .08), m, s * (w / 2 - .06), hy + .03, z, v); const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: glow, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); sp.scale.setScalar(o.clear ? 1.5 : 1.3); sp.position.set(s * (w / 2 + .02), hy + .05, z * 1.03); v.add(sp); v.blink[s < 0 ? 'l' : 'r'].push([m, sp]); } }
  if (!o.bus) for (const e of [-1, 1]) add(box(w + .04, .26, .16), mat('#2a2f36'), 0, .5, e * (L / 2 + .01), v);
  if (o.clear) { const lp = tex(128, 128, c => { c.fillStyle = '#fff'; c.fillRect(0, 0, 128, 128); c.fillStyle = '#d3131f'; c.fillRect(34, 20, 24, 88); c.fillRect(34, 84, 62, 24); }), lm = new THREE.MeshStandardMaterial({ map: lp }); const a = add(new THREE.PlaneGeometry(.5, .5), lm, -.32, 1.0, L / 2 + .1, v); const b = add(new THREE.PlaneGeometry(.42, .42), lm, .3, .92, -L / 2 - .1, v); b.rotation.y = Math.PI;
    for (const [x, sk, hair, top] of [[.42, '#b97a50', '#1d1512', '#ff8a3d'], [-.42, '#c98d63', '#2a1d16', '#3f7ad6']]) { add(new THREE.SphereGeometry(.23, 20, 16), mat(sk), x, 1.62, .25, v); const hh = add(new THREE.SphereGeometry(.25, 20, 12, 0, 6.3, 0, 1.6), mat(hair), x, 1.65, .29, v); hh.rotation.x = .35; add(new THREE.CapsuleGeometry(.24, .3, 6, 14), mat(top), x, 1.18, .32, v); } const sw = add(new THREE.TorusGeometry(.2, .03, 8, 24), tyre, .42, 1.22, -.22, v); sw.rotation.x = -.4; }
  scene.add(v); return v;
}
function pchip(K) { const n = K.length, d = [], m = Array(n).fill(0); for (let i = 0; i < n - 1; i++) d.push((K[i + 1][1] - K[i][1]) / (K[i + 1][0] - K[i][0])); for (let i = 1; i < n - 1; i++) m[i] = d[i - 1] * d[i] <= 0 ? 0 : 2 * d[i - 1] * d[i] / (d[i - 1] + d[i]); m[0] = d[0]; m[n - 1] = d[n - 2];
  return t => { if (t <= K[0][0]) return K[0][1] + m[0] * (t - K[0][0]); if (t >= K[n - 1][0]) return K[n - 1][1] + m[n - 1] * (t - K[n - 1][0]); let i = 0; while (t > K[i + 1][0]) i++; const h = K[i + 1][0] - K[i][0], x = (t - K[i][0]) / h, y = 1 - x; return K[i][1] * (1 + 2 * x) * y * y + m[i] * h * x * y * y + K[i + 1][1] * x * x * (3 - 2 * x) - m[i + 1] * h * x * x * y; }; }
// ---------- 2D overlay ----------
const F = (s, w = 800) => `${w} ${s}px "Inter Display","Inter",sans-serif`;
function rr(x, y, w, h, r, c) { g.fillStyle = c; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); }
function label(txt, x, y, size, fg, bg, sc = 1, al = 'center') { if (sc <= .01) return; g.save(); g.translate(x, y); g.scale(sc, sc); g.font = F(size, 900); const w = g.measureText(txt).width + size * 1.1, h = size * 1.65; const ox = al === 'center' ? -w / 2 : 0; g.shadowColor = 'rgba(0,0,0,.35)'; g.shadowBlur = 18; g.shadowOffsetY = 6; rr(ox, -h / 2, w, h, size * .45, bg); g.shadowColor = 'transparent'; g.fillStyle = fg; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText(txt, ox + size * .55, size * .05); g.restore(); }
const proj = (x, y, z) => { const v = new THREE.Vector3(x, y, z).project(cam); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H, v.z < 1]; };
function pin(txt, p, fg, bg, sc, size = 44, x0 = 0, y1 = 1290, edge = 300) { const q = proj(...p); if (!q[2] || sc <= .01) return; sc *= clamp((Math.min(q[0], W - q[0]) + edge) / 60);  if (sc <= .01) return; g.font = F(size, 900); const hw = g.measureText(txt).width / 2 + size * .6; const x = clamp(q[0], x0 + hw + 30, W - hw - 30), y = clamp(q[1], 545, y1); g.save(); g.globalAlpha = clamp(sc); g.fillStyle = bg; g.beginPath(); g.moveTo(q[0], y + 40 * sc + 34); g.lineTo(x - 20, y + 20); g.lineTo(x + 20, y + 20); g.fill(); g.restore(); label(txt, x, y, size, fg, bg, sc); }
function caption(t, CAP) { const l = T.lines.find(l => t >= l.start && t < l.end + .18); if (!l) return; const c = CAP[l.key], n = c.map(s => s.replace(/\*/g, '').length + 3), tot = n.reduce((a, b) => a + b); const cu = l.cues; let i, st; if (cu) { i = 0; while (i < c.length - 1 && t >= cu[i + 1]) i++; st = cu[i]; } else { let u = (t - l.start) / (l.end - l.start) * tot; i = 0; let ac = 0; while (i < c.length - 1 && u > n[i]) { u -= n[i]; ac += n[i]; i++; } st = l.start + ac / tot * (l.end - l.start); }
  let size = 68; const parts = c[i].split('*'); g.font = F(size, 900); let w = parts.reduce((a, p) => a + g.measureText(p).width, 0); if (w > 900) { size *= 900 / w; g.font = F(size, 900); w = 900; } const s = .86 + .14 * pop((t - st) / .22), y = 1450; g.save(); g.translate(W / 2, y); g.scale(s, s); let x = -w / 2; g.textAlign = 'left'; g.textBaseline = 'middle'; g.lineJoin = 'round'; for (const pass of [0, 1]) { x = -w / 2; parts.forEach((p, j) => { if (!pass) { g.strokeStyle = 'rgba(8,16,30,.95)'; g.lineWidth = 18; g.strokeText(p, x, 0); } else { g.fillStyle = j % 2 ? '#ffd92e' : '#fff'; g.fillText(p, x, 0); } x += g.measureText(p).width; }); } g.restore(); }
function arrowI(x, y, dir, on, sc = 1) { g.save(); g.translate(x, y); g.scale(dir * sc, sc); g.fillStyle = on ? '#2dff7c' : 'rgba(255,255,255,.18)'; if (on) { g.shadowColor = '#2dff7c'; g.shadowBlur = 40; } g.beginPath(); g.moveTo(52, 0); g.lineTo(0, -48); g.lineTo(0, -20); g.lineTo(-44, -20); g.lineTo(-44, 20); g.lineTo(0, 20); g.lineTo(0, 48); g.closePath(); g.fill(); g.restore(); }
const lerp = (a, b, f) => a + (b - a) * f, mix = (a, b, f) => ({ p: a.p.map((v, i) => lerp(v, b.p[i], f)), l: a.l.map((v, i) => lerp(v, b.l[i], f)), f: lerp(a.f, b.f, f) });

function person(top, skin = '#b97a50', s = 1, hair = '#1d1512', leg = '#2c3e63') { // faces -z
  const q = new THREE.Group(); q.scale.setScalar(s); add(new THREE.CapsuleGeometry(.2, .46, 6, 14), mat(top), 0, 1.12, 0, q); add(new THREE.SphereGeometry(.2, 20, 16), mat(skin), 0, 1.72, 0, q); add(new THREE.SphereGeometry(.215, 20, 12, 0, 6.3, 0, 1.7), mat(hair), 0, 1.75, .03, q); q.limbs = [];
  for (const [x, y, l, c, d] of [[-.1, .85, .8, leg, 1], [.1, .85, .8, leg, -1], [-.27, 1.38, .55, top, -1], [.27, 1.38, .55, top, 1]]) { const p = new THREE.Group(); p.position.set(x, y, 0); add(new THREE.CapsuleGeometry(l > .6 ? .085 : .065, l - .15, 4, 10), mat(c), 0, -l / 2, 0, p); q.add(p); q.limbs.push([p, d]); }
  q.walk = (ph, amp = .55) => { for (const [p, d] of q.limbs) p.rotation.x = Math.sin(ph) * amp * d; }; scene.add(q); return q; }
export { THREE, W, H, D, T, S, at, clamp, ease, pop, rnd, gl, out, g, renderer, scene, sun, cam, mat, add, box, rounded, tex, flat, white, leaves, tree, house, vehicle, person, pchip, F, rr, label, proj, pin, caption, arrowI, lerp, mix };
