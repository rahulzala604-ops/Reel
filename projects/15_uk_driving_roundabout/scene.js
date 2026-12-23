// 3D roundabout lesson (Three.js). UK: drive on the left, circulate clockwise.
// Axes: +x east, +z south (the learner arrives from the south), y up. 1 unit = 1 metre.
// Ring angle a: 0 = south, 90 = west, 180 = north, 270 = east (clockwise seen from above).
import * as THREE from 'three';
const W = 1080, H = 1920, D = Math.PI / 180;
const R_IN = 13, R_OUT = 24.6, HALF = 7.8, LL = 5.9, RL = 2.4, WAIT = 28.4;
const T = window.TIMING, seg = k => T.lines.find(l => l.key === k);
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

// ---------- ground, road, markings ----------
const grass = mat('#7fbf57'), road = mat('#4a4f57', { roughness: .95 }), kerb = mat('#cfd2d0'), white = mat('#f7f7f2', { roughness: .7 }), path = mat('#c9c0b2');
flat(new THREE.PlaneGeometry(700, 700), grass, 0);
const arms = new THREE.Group(); scene.add(arms);
function roadShape(o) { const s = new THREE.Shape(), h = HALF + o, r = R_OUT + o, q = 38 * D; s.moveTo(h, -240); s.lineTo(h, -44); s.quadraticCurveTo(h, -30, r * Math.sin(q), -r * Math.cos(q)); s.lineTo(-r * Math.sin(q), -r * Math.cos(q)); s.quadraticCurveTo(-h, -30, -h, -44); s.lineTo(-h, -240); return s; }
for (let i = 0; i < 4; i++) for (const [o, y, m] of [[2.6, .02, path], [.35, .05, kerb], [0, .08, road]]) { const e = flat(new THREE.ShapeGeometry(roadShape(o), 16), m, y); e.rotation.y = i * Math.PI / 2; }
flat(new THREE.CircleGeometry(R_OUT + 2.6, 72), path, .021); flat(new THREE.CircleGeometry(R_OUT + .35, 72), kerb, .051); flat(new THREE.CircleGeometry(R_OUT, 72), road, .081);
const mark = (w, l, x, z, y = .1, ry = 0, m = white, p = scene) => { const o = add(new THREE.PlaneGeometry(w, l).rotateX(-Math.PI / 2), m, x, y, z, p, false); o.rotation.y = ry; return o; };
const arrowTex = kind => tex(256, 512, (c, w, h) => { c.fillStyle = c.strokeStyle = '#f7f7f2'; c.lineWidth = 34; c.beginPath(); c.moveTo(128, 500); c.lineTo(128, kind === 'right' ? 190 : 120); if (kind === 'right') c.lineTo(180, 190); c.stroke();
  const tri = (a, b, d) => { c.beginPath(); c.moveTo(...a); c.lineTo(...b); c.lineTo(...d); c.fill(); };
  if (kind === 'right') tri([170, 110], [170, 270], [250, 190]); else { tri([70, 130], [186, 130], [128, 14]); c.beginPath(); c.moveTo(128, 300); c.lineTo(76, 300); c.stroke(); tri([86, 225], [86, 375], [8, 300]); } });
const aMat = k => new THREE.MeshStandardMaterial({ map: arrowTex(k), transparent: true, roughness: .8, polygonOffset: true, polygonOffsetFactor: -2 });
const mR = aMat('right'), mL = aMat('left');
for (let i = 0; i < 4; i++) {
  const A = new THREE.Group(); A.rotation.y = i * Math.PI / 2; scene.add(A);
  for (let z = 46; z < 235; z += 7) { mark(.16, 3.2, -4.15, z, .1, 0, white, A); mark(.16, 3.2, 4.15, z, .1, 0, white, A); }
  for (let z = 30; z < 44; z += 3) { mark(.16, 1.7, -4.15, z, .1, 0, white, A); }
  mark(.14, 190, .12, 145, .1, 0, white, A); mark(.14, 190, -.12 - .1, 145, .1, 0, white, A);
  for (const s of [-1, 1]) mark(.14, 195, s * (HALF - .35), 142, .1, 0, white, A);
  for (let x = -.9; x > -10.6; x -= 1.5) mark(1, .42, x, Math.sqrt(R_OUT * R_OUT - x * x) + .35, .1, 0, white, A); // give way line
  const t = new THREE.Shape(); t.moveTo(-.8, 0); t.lineTo(.8, 0); t.lineTo(0, 3.2); t.lineTo(-.8, 0); const h = new THREE.Path(); h.moveTo(-.45, .25); h.lineTo(0, 2.3); h.lineTo(.45, .25); t.holes.push(h);
  const tg = new THREE.ShapeGeometry(t); tg.rotateX(-Math.PI / 2); const tm = add(tg, white, -4.15, .1, 33.5, A, false); tm.rotation.y = Math.PI; tm.position.z = 34; tm.visible = false;
  for (const z of [40, 72]) { mark(2, 5.4, -RL, z, .11, 0, mR, A); mark(2, 5.4, -LL, z, .11, 0, mL, A); }
  const isl = new THREE.Shape(); isl.moveTo(-.75, -27.2); isl.lineTo(.75, -27.2); isl.lineTo(.3, -40); isl.lineTo(-.3, -40);
  const e = new THREE.ExtrudeGeometry(isl, { depth: .16, bevelEnabled: false }); e.rotateX(-Math.PI / 2); add(e, kerb, 0, .08, 0, A);
  add(new THREE.CylinderGeometry(.12, .12, 1.1, 12), white, 0, .75, 28.2, A); add(new THREE.SphereGeometry(.24, 16, 12), mat('#ffd23f', { emissive: '#ffb300', emissiveIntensity: .5 }), 0, 1.4, 28.2, A);
  // black and white chevron board on the central island, facing the entry (points left)
  const ch = tex(768, 192, (c, w, hh) => { c.fillStyle = '#111'; c.fillRect(0, 0, w, hh); c.strokeStyle = '#fff'; c.lineWidth = 44; for (let k = 0; k < 5; k++) { const x = 60 + k * 160; c.beginPath(); c.moveTo(x + 70, -10); c.lineTo(x - 20, 96); c.lineTo(x + 70, 202); c.stroke(); } });
  const b = add(box(4.6, 1.15, .1), [mat('#222'), mat('#222'), mat('#222'), mat('#222'), new THREE.MeshStandardMaterial({ map: ch }), mat('#222')], -2.8, 1.55, 11.4, A); add(box(.12, 1.2, .12), mat('#777'), -4.4, .7, 11.3, A); add(box(.12, 1.2, .12), mat('#777'), -1.2, .7, 11.3, A);
  // roundabout-ahead warning sign (red triangle)
  const st = tex(256, 256, (c) => { c.clearRect(0, 0, 256, 256); const tr = (m, f) => { c.fillStyle = f; c.beginPath(); c.moveTo(128, 14 + m * 1.9); c.lineTo(248 - m * 1.6, 226 - m); c.lineTo(8 + m * 1.6, 226 - m); c.closePath(); c.fill(); }; tr(0, '#d3202b'); tr(24, '#fff'); c.strokeStyle = c.fillStyle = '#111'; c.lineWidth = 13;
    for (let k = 0; k < 3; k++) { const s = k * 2.094 - 1.2; c.beginPath(); c.arc(128, 158, 32, s, s + 1.35); c.stroke(); const q = s + 1.45, x = 128 + 32 * Math.cos(q), y = 158 + 32 * Math.sin(q); c.save(); c.translate(x, y); c.rotate(q + Math.PI / 2); c.beginPath(); c.moveTo(-7, -14); c.lineTo(15, 0); c.lineTo(-7, 14); c.fill(); c.restore(); } });
  const sg = add(new THREE.PlaneGeometry(2.1, 2.1), new THREE.MeshStandardMaterial({ map: st, transparent: true, alphaTest: .4, side: 2 }), -9.5, 3.4, 78, A); add(new THREE.CylinderGeometry(.06, .06, 3, 8), mat('#8b8f94'), -9.5, 1.5, 77.9, A);
}
for (let a = 0; a < 360; a += 9) { const o = mark(.16, 1.7, -19.1 * Math.sin(a * D), 19.1 * Math.cos(a * D)); o.rotation.y = Math.PI / 2 - a * D; }
// central island with flowers and a tree
add(new THREE.CylinderGeometry(R_IN, R_IN + .2, .3, 64), kerb, 0, .15, 0); add(new THREE.CylinderGeometry(R_IN - .6, R_IN - .6, .36, 64), mat('#69ad47'), 0, .2, 0);
const dome = add(new THREE.SphereGeometry(20, 40, 16, 0, 7, 0, .5), mat('#74b84f'), 0, -17.2, 0);
const trunk = mat('#7a5636'), leaves = ['#4f9a3f', '#5fae48', '#3f8a45', '#79b84a'].map(c => mat(c, { flatShading: true }));
function tree(x, z, s = 1, p = scene) { add(new THREE.CylinderGeometry(.22 * s, .34 * s, 2.6 * s, 8), trunk, x, 1.3 * s, z, p); const m = leaves[Math.floor(rnd() * 4)]; for (const [dx, y, dz, r] of [[0, 4, 0, 1.9], [1, 3.3, .5, 1.3], [-.9, 3.4, -.5, 1.4], [.1, 5.3, 0, 1.3]]) add(new THREE.IcosahedronGeometry(r * s, 1), m, x + dx * s, y * s, z + dz * s, p); }
const cen = new THREE.Group(); cen.position.y = 2.3; scene.add(cen); tree(0, 0, 1.05, cen);
for (let i = 0; i < 90; i++) { const a = rnd() * 6.28, r = 7.8 + rnd() * 2.8; add(new THREE.IcosahedronGeometry(.28 + rnd() * .14, 0), mat(['#ff5d73', '#ffd23f', '#ffffff', '#c86bff'][i % 4]), Math.cos(a) * r, .65, Math.sin(a) * r); }
// houses, trees, lamps, hedges
const brick = ['#b9614a', '#c4775a', '#a95440', '#d8c3a0'].map(c => mat(c)), roof = [mat('#5b4a4c'), mat('#6d4038')], glass = mat('#bfe3f2', { roughness: .2 }), doorC = ['#1f5fa8', '#c8323a', '#2c7a4b', '#f0b429'].map(c => mat(c));
function house(x, z, ry, k) { const q = new THREE.Group(); q.position.set(x, 0, z); q.rotation.y = ry; scene.add(q); add(box(9, 5.6, 7.5), brick[k % 4], 0, 2.8, 0, q);
  const s = new THREE.Shape(); s.moveTo(-4.3, 0); s.lineTo(4.3, 0); s.lineTo(0, 3); const e = new THREE.ExtrudeGeometry(s, { depth: 9.6, bevelEnabled: false }); e.translate(0, 0, -4.8); e.rotateY(Math.PI / 2); add(e, roof[k % 2], 0, 5.6, 0, q); add(box(.9, 2.2, .9), brick[(k + 1) % 4], 3, 8.2, 0, q);
  for (const [a, y] of [[-2.6, 4.2], [0, 4.2], [2.6, 4.2], [-2.6, 1.7], [2.6, 1.7]]) { add(box(1.7, 1.4, .12), white, a, y, 3.78, q); add(box(1.4, 1.1, .14), glass, a, y, 3.8, q); } add(box(1.1, 2.2, .14), doorC[k % 4], 0, 1.1, 3.8, q); add(box(9.4, 1, .5), leaves[2], 0, .5, 7, q); }
let k = 0; for (let i = 0; i < 4; i++) for (const s of [-1, 1]) for (let d = 48; d < 150; d += 13.5) { const a = i * Math.PI / 2, x = s * 21.5, z = d; const c = Math.cos(a), n = Math.sin(a); if (d < 50 && s) { } house(x * c + z * n, -x * n + z * c, a + (s < 0 ? Math.PI / 2 : -Math.PI / 2), k++); }
const pole = mat('#6b7178'); for (let i = 0; i < 4; i++) for (const s of [-1, 1]) for (let d = 41; d < 150; d += 27) { const a = i * Math.PI / 2, x = s * 11.6, z = d, c = Math.cos(a), n = Math.sin(a); const X = x * c + z * n, Z = -x * n + z * c; tree(x * c * 1 + (z + 13) * n, -x * n + (z + 13) * c, .75 + rnd() * .3); const q = new THREE.Group(); q.position.set(X, 0, Z); q.rotation.y = a; scene.add(q); add(new THREE.CylinderGeometry(.08, .13, 7, 8), pole, 0, 3.5, 0, q); add(box(1.8, .14, .3), pole, -s * .9, 7, 0, q); }
for (let i = 0; i < 90; i++) { const a = rnd() * 6.28, r = 42 + rnd() * 150, x = Math.cos(a) * r, z = Math.sin(a) * r; if (Math.min(Math.abs(x), Math.abs(z)) > 30) tree(x, z, 1 + rnd() * .7); }
const cloudM = new THREE.MeshBasicMaterial({ color: '#ffffff', fog: false }); for (let i = 0; i < 14; i++) { const a = i / 14 * 6.28 + rnd(), r = 230 + rnd() * 60, q = new THREE.Group(); q.position.set(Math.cos(a) * r, 62 + rnd() * 45, Math.sin(a) * r); for (let j = 0; j < 5; j++) { const o = add(new THREE.SphereGeometry(8 + rnd() * 6, 14, 10), cloudM, (j - 2) * 10, rnd() * 5, rnd() * 6, q, false); o.scale.y = .6; o.receiveShadow = false; } scene.add(q); }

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
const me = vehicle('#ffc31f', { clear: true }), blue = vehicle('#2f7de0'), bus = vehicle('#d8232f', { bus: true }), green = vehicle('#33a06f'), silver = vehicle('#dfe5ea'), purple = vehicle('#8a56d8'), teal = vehicle('#1fb5b0');

// ---------- routes ----------
const rot = (p, deg) => { const c = Math.cos(deg * D), s = Math.sin(deg * D); return [p[0] * c - p[1] * s, p[0] * s + p[1] * c]; }; // south -> west for +90
const ring = (r, a) => [-r * Math.sin(a * D), r * Math.cos(a * D)], tang = a => [-Math.cos(a * D), -Math.sin(a * D)];
function bez(P, a, da, b, db, n = 30) { const d = Math.hypot(b[0] - a[0], b[1] - a[1]) * .4; for (let i = 1; i <= n; i++) { const t = i / n, u = 1 - t, q = [u * u * u, 3 * u * u * t, 3 * u * t * t, t * t * t]; P.push([0, 1].map(j => q[0] * a[j] + q[1] * (a[j] + da[j] * d) + q[2] * (b[j] - db[j] * d) + q[3] * b[j])); } }
class Route { constructor(P) { this.P = P; this.L = [0]; for (let i = 1; i < P.length; i++) this.L.push(this.L[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1])); this.len = this.L.at(-1); }
  pt(s) { s = clamp(s, 0, this.len - 1e-3); let a = 0, b = this.L.length - 1; while (b - a > 1) { const m = (a + b) >> 1; this.L[m] <= s ? a = m : b = m; } const f = (s - this.L[a]) / (this.L[b] - this.L[a] || 1); return [0, 1].map(j => this.P[a][j] + (this.P[b][j] - this.P[a][j]) * f); }
  pose(s, wb = 1.3) { const f = this.pt(s + wb), r = this.pt(s - wb); return { x: (f[0] + r[0]) / 2, z: (f[1] + r[1]) / 2, ry: Math.atan2(-(f[0] - r[0]), -(f[1] - r[1])) }; }
  near(q) { let b = 0, m = 1e9; this.P.forEach((p, i) => { const d = Math.hypot(p[0] - q[0], p[1] - q[1]); if (d < m) { m = d; b = i; } }); return this.L[b]; } }
function line(P, a, b, n = 40) { for (let i = 1; i <= n; i++) P.push([a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n]); }
function other(from, exit, r = 21.9) { const P = [[-LL, 170]]; line(P, P[0], [-LL, 36]); bez(P, [-LL, 36], [0, -1], ring(r, 36), tang(36)); for (let a = 38; a <= exit - 36; a += 2) P.push(ring(r, a)); const e = exit - 36; bez(P, ring(r, e), tang(e), rot([LL, 36], exit), rot([0, 1], exit)); line(P, rot([LL, 36], exit), rot([LL, 200], exit)); return new Route(P.map(p => rot(p, from))); }
const mine = (() => { const P = [[-LL, 170]]; line(P, P[0], [-LL, 58]); bez(P, [-LL, 58], [0, -1], [-RL, 40], [0, -1]); line(P, [-RL, 40], [-RL, 27.5], 8); bez(P, [-RL, 27.5], [0, -1], ring(16.3, 40), tang(40)); for (let a = 42; a <= 196; a += 2) P.push(ring(16.3, a)); for (let a = 198; a <= 236; a += 2) P.push(ring(16.3 + 5.4 * ease((a - 196) / 40), a)); bez(P, P.at(-1), [P.at(-1)[0] - P.at(-2)[0], P.at(-1)[1] - P.at(-2)[1]].map((v, i, q) => v / Math.hypot(...q)), rot([LL, 37], 270), rot([0, 1], 270)); line(P, rot([LL, 37], 270), rot([LL, 200], 270)); return new Route(P); })();
function pchip(K) { const n = K.length, d = [], m = Array(n).fill(0); for (let i = 0; i < n - 1; i++) d.push((K[i + 1][1] - K[i][1]) / (K[i + 1][0] - K[i][0])); for (let i = 1; i < n - 1; i++) m[i] = d[i - 1] * d[i] <= 0 ? 0 : 2 * d[i - 1] * d[i] / (d[i - 1] + d[i]); m[0] = d[0]; m[n - 1] = d[n - 2];
  return t => { if (t <= K[0][0]) return K[0][1] + m[0] * (t - K[0][0]); if (t >= K[n - 1][0]) return K[n - 1][1] + m[n - 1] * (t - K[n - 1][0]); let i = 0; while (t > K[i + 1][0]) i++; const h = K[i + 1][0] - K[i][0], x = (t - K[i][0]) / h, y = 1 - x; return K[i][1] * (1 + 2 * x) * y * y + m[i] * h * x * y * y + K[i + 1][1] * x * x * (3 - 2 * x) - m[i + 1] * h * x * x * y; }; }
// the world is paused while the theory question is on screen
const p0 = S.quiz.start - .1, p1 = S.approach.start - .15, pause = p1 - p0, wt = t => t < p0 ? t : t < p1 ? p0 : t - pause;
const s0 = q => mine.near(q), sWait = s0([-RL, WAIT]);
const NORTH = 182, sigL = at('left', .62);
const meS = pchip([[0, s0([-LL, 90])], [p0, s0([-LL, 72])], [p1, s0([-LL, 72]) + .01], [at('approach', .62), s0([-LL, 57])], [S.approach.end, s0([-RL, 41])], [S.giveway.start + 1.5, sWait], [S.go.start + .55, sWait + .01], [S.left.start, s0(ring(16.3, 146))], [sigL, s0(ring(16.3, NORTH + 10))], [S.exit.start, s0(ring(19.8, 221))], [S.exit.end, s0([28, -LL])], [S.recap.start + 1, s0([42, -LL])], [T.duration + 1, s0([118, -LL])]]);
const cross = S.giveway.start; const E2W = other(270, 180), N2S = other(180, 180), W2E = other(90, 180), sSouth = E2W.near([0, 21.9]);
const V = 8.2; const cruise = (r, tc, ref) => t => ref + V * (wt(t) - wt(tc));
const busS = cruise(E2W, cross + 4.0, sSouth), blueS = cruise(E2W, cross + 2.0, sSouth);
const W2N = other(90, 90), hold = W2N.near(rot([-LL, WAIT + .3], 90));
const traffic = [[blue, E2W, blueS, 'l'], [bus, E2W, busS, 'l'], [silver, W2N, pchip([[0, hold - 60], [p0, hold - 38], [p1, hold - 37.9], [S.giveway.start + 1.5, hold], [S.recap.start + .8, hold + .01], [S.recap.start + 5, hold + 34], [T.duration + 1, hold + 90]]), 'l'],
  [green, N2S, t => N2S.near([21.9, 0]) + V * (wt(t) - 1.2), ''], [purple, W2E, t => W2E.near([0, -21.9]) + V * (wt(t) - 2.9), ''], [teal, E2W, t => sSouth + V * (wt(t) - 1.6), '']];
window.checkCollisions = () => { const bad = []; for (let t = 0; t < T.duration; t += .1) { const c = [[me, mine.pose(meS(t)), 2.2, 'me'], ...traffic.filter(([, r, f]) => f(t) < r.len - 6).map(([v, r, f]) => [v, r, f, [blue, bus, silver, green, purple, teal].indexOf(v)]).map(([v, r, f, i]) => [v, r.pose(f(t)), v === bus ? 5.2 : 2.2, ['blue', 'bus', 'silver', 'green', 'purple', 'teal'][i]])]; for (let i = 0; i < c.length; i++) for (let j = 0; j < i; j++) { let m = 1e9; for (let a = -1; a <= 1; a += .25) for (let b = -1; b <= 1; b += .25) { const q = (o, f) => [o[1].x - Math.sin(o[1].ry) * f * (o[2] - 1), o[1].z - Math.cos(o[1].ry) * f * (o[2] - 1)]; const A = q(c[i], a), B = q(c[j], b); m = Math.min(m, Math.hypot(A[0] - B[0], A[1] - B[1])); } if (m < 2.4) bad.push([t.toFixed(1), c[i][3], c[j][3], m.toFixed(1)]); } } let mv = 0; for (let t = 0; t < T.duration - .1; t += .1) mv = Math.max(mv, (meS(t + .1) - meS(t)) * 10); return { bad: bad.slice(0, 12), n: bad.length, maxSpeed: mv.toFixed(1) }; };

// glowing route ribbon
const RN = 260, ribS = s0([-LL, 69]), ribE = s0([70, -LL]); const rg = new THREE.BufferGeometry(), rp = [], ri = [];
for (let i = 0; i <= RN; i++) { const s = ribS + (ribE - ribS) * i / RN, a = mine.pt(s - .4), b = mine.pt(s + .4), p = mine.pt(s), n = [-(b[1] - a[1]), b[0] - a[0]], l = Math.hypot(...n) || 1; for (const q of [-.55, .55]) rp.push(p[0] + n[0] / l * q, .2, p[1] + n[1] / l * q); if (i < RN) { const o = i * 2; ri.push(o, o + 1, o + 2, o + 1, o + 3, o + 2); } }
rg.setAttribute('position', new THREE.Float32BufferAttribute(rp, 3)); rg.setIndex(ri); const ribbon = new THREE.Mesh(rg, new THREE.MeshBasicMaterial({ color: '#19e3c2', side: 2, transparent: true, opacity: .9 })); ribbon.frustumCulled = false; scene.add(ribbon);
const head = new THREE.Mesh(new THREE.ShapeGeometry(new THREE.Shape([[-1.7, 0], [1.7, 0], [0, 3]].map(p => new THREE.Vector2(...p)))).rotateX(-Math.PI / 2), ribbon.material); scene.add(head);
const laneHi = mark(3.3, 34, -RL, 45, .125, 0, new THREE.MeshBasicMaterial({ color: '#2bff9a', transparent: true, opacity: .4, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4 })); laneHi.renderOrder = 3;

// ---------- 2D overlay ----------
const F = (s, w = 800) => `${w} ${s}px "Inter Display","Inter",sans-serif`;
function rr(x, y, w, h, r, c) { g.fillStyle = c; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); }
function label(txt, x, y, size, fg, bg, sc = 1, al = 'center') { txt = tr(txt); if (sc <= .01) return; g.save(); g.translate(x, y); g.scale(sc, sc); g.font = F(size, 900); const w = g.measureText(txt).width + size * 1.1, h = size * 1.65; const ox = al === 'center' ? -w / 2 : 0; g.shadowColor = 'rgba(0,0,0,.35)'; g.shadowBlur = 18; g.shadowOffsetY = 6; rr(ox, -h / 2, w, h, size * .45, bg); g.shadowColor = 'transparent'; g.fillStyle = fg; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText(txt, ox + size * .55, size * .05); g.restore(); }
const proj = (x, y, z) => { const v = new THREE.Vector3(x, y, z).project(cam); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H, v.z < 1]; };
function pin(txt, p, fg, bg, sc, size = 44, x0 = 0, y1 = 1290, edge = 300) { txt = tr(txt); const q = proj(...p); if (!q[2] || sc <= .01) return; sc *= clamp((Math.min(q[0], W - q[0]) + edge) / 60);  if (sc <= .01) return; g.font = F(size, 900); const hw = g.measureText(txt).width / 2 + size * .6; const x = clamp(q[0], x0 + hw + 30, W - hw - 30), y = clamp(q[1], 545, y1); g.save(); g.globalAlpha = clamp(sc); g.fillStyle = bg; g.beginPath(); g.moveTo(q[0], y + 40 * sc + 34); g.lineTo(x - 20, y + 20); g.lineTo(x + 20, y + 20); g.fill(); g.restore(); label(txt, x, y, size, fg, bg, sc); }
// English edition: timing file has "lang": "en"; every on-screen string goes through tr()
const EN = T.lang === 'en', TR = { 'Right jaana hai? 3 baatein': 'Turning right? 3 things', 'Left lane, koi signal nahi': 'Left lane, no signal', 'AAP YAHAN': 'YOU', 'PEHLE ISE JAANE DO': 'LET THIS GO FIRST', 'BUS KO BHI': 'AND THE BUS', 'EXIT 2 · seedha': 'EXIT 2 · ahead', 'AAPKA EXIT': 'YOUR EXIT', '3 BAATEIN YAAD RAKHO': 'REMEMBER 3 THINGS', '2  RIGHT WALE KO PEHLE': '2  GIVE WAY TO THE RIGHT', 'AGLA TOPIC?': 'NEXT TOPIC?', 'Highway Code Rules 185-186 · jab tak signs ya markings kuch aur na kahein': 'Highway Code Rules 185-186 · unless signs or markings say otherwise' };
const tr = x => EN ? TR[x] || x : x;
const CAP = EN ? { hook: ['Scared of *ROUNDABOUTS*', 'on your UK driving test?', 'Just remember *3 things*'], quiz: ['Theory question:', 'You want to turn *RIGHT*', 'Which lane? Which signal?'], answer: ['The answer is *B*', '*Right lane*, *signal right*'], approach: ['Now the *PRACTICAL*', 'First, check your *MIRRORS*', 'then *SIGNAL RIGHT*', 'then move to the *RIGHT LANE*'], giveway: ['Stop at the *GIVE WAY* line', 'Let traffic from your *RIGHT*', 'go *FIRST*'], go: ['All clear?', 'Go, *CLOCKWISE*', 'Keep your right signal *ON*'], left: ['Pass the exit *BEFORE* yours', 'check your *MIRRORS*, and', '*SIGNAL LEFT*'], exit: ['Then *EXIT*,', 'nice and smoothly'], recap: ['Remember:', '*Right-hand lane*', '*GIVE WAY* to the right', '*SIGNAL LEFT* before you leave'], cta: ['Which topic next?', 'Tell us in the *COMMENTS*'] } : { hook: ['UK driving test mein', '*ROUNDABOUT* se darr lagta hai?', 'Bas *3 baatein* yaad rakho'], quiz: ['Theory ka sawaal:', 'Aapko *RIGHT* jaana hai', 'Kaunsi lane? Kaunsa signal?'], answer: ['Sahi jawab hai *B*', '*Right lane*, *right signal*'], approach: ['Ab *PRACTICAL*', 'Pehle *MIRROR* dekho', 'phir *RIGHT SIGNAL* do', 'phir *RIGHT LANE* mein aao'], giveway: ['*GIVE WAY* line par ruko', 'Right se aane wali gaadi', 'ko *PEHLE* jaane do'], go: ['Rasta saaf?', 'Ab chalo, *CLOCKWISE*', 'Right signal *CHALU* rakho'], left: ['Seedha wala exit nikalte hi', '*MIRROR* dekho, aur', '*LEFT SIGNAL* do'], exit: ['Aur aaram se apne', '*EXIT* se bahar'], recap: ['Yaad rakho:', '*Right lane*', 'Right wale ko *PRIORITY*', 'Nikalne se pehle *LEFT SIGNAL*'], cta: ['Agla topic kaunsa chahiye?', '*COMMENT* mein batao'] };
function caption(t) { const l = T.lines.find(l => t >= l.start && t < l.end + .18); if (!l) return; const c = CAP[l.key], n = c.map(s => s.replace(/\*/g, '').length + 3), tot = n.reduce((a, b) => a + b); const cu = l.cues; let i, st; if (cu) { i = 0; while (i < c.length - 1 && t >= cu[i + 1]) i++; st = cu[i]; } else { let u = (t - l.start) / (l.end - l.start) * tot; i = 0; let ac = 0; while (i < c.length - 1 && u > n[i]) { u -= n[i]; ac += n[i]; i++; } st = l.start + ac / tot * (l.end - l.start); }
  let size = 68; const parts = c[i].split('*'); g.font = F(size, 900); let w = parts.reduce((a, p) => a + g.measureText(p).width, 0); if (w > 900) { size *= 900 / w; g.font = F(size, 900); w = 900; } const s = .86 + .14 * pop((t - st) / .22), y = 1450; g.save(); g.translate(W / 2, y); g.scale(s, s); let x = -w / 2; g.textAlign = 'left'; g.textBaseline = 'middle'; g.lineJoin = 'round'; for (const pass of [0, 1]) { x = -w / 2; parts.forEach((p, j) => { if (!pass) { g.strokeStyle = 'rgba(8,16,30,.95)'; g.lineWidth = 18; g.strokeText(p, x, 0); } else { g.fillStyle = j % 2 ? '#ffd92e' : '#fff'; g.fillText(p, x, 0); } x += g.measureText(p).width; }); } g.restore(); }
function arrowI(x, y, dir, on, sc = 1) { g.save(); g.translate(x, y); g.scale(dir * sc, sc); g.fillStyle = on ? '#2dff7c' : 'rgba(255,255,255,.18)'; if (on) { g.shadowColor = '#2dff7c'; g.shadowBlur = 40; } g.beginPath(); g.moveTo(52, 0); g.lineTo(0, -48); g.lineTo(0, -20); g.lineTo(-44, -20); g.lineTo(-44, 20); g.lineTo(0, 20); g.lineTo(0, 48); g.closePath(); g.fill(); g.restore(); }
function steps(list, t) { list.forEach(([txt, t0], i) => { const a = pop((t - t0) / .3); if (a > 0) { label('✓', 92, 380 + i * 96, 40, '#0b1b33', '#ffd92e', a); label(txt, 138, 380 + i * 96, 40, '#fff', '#0b1b33', a, 'left'); } }); }

// ---------- camera ----------
const lerp = (a, b, f) => a + (b - a) * f, mix = (a, b, f) => ({ p: a.p.map((v, i) => lerp(v, b.p[i], f)), l: a.l.map((v, i) => lerp(v, b.l[i], f)), f: lerp(a.f, b.f, f) });
function rel(t, back, up, side, fwd, ly = 1, f = 50, smooth = .35) { let x = 0, z = 0, sx = 0, sz = 0; for (const d of [-smooth, 0, smooth]) { const o = mine.pose(meS(t + d)); x = d ? x : o.x; z = d ? z : o.z; sx += Math.sin(o.ry); sz += Math.cos(o.ry); } const n = Math.hypot(sx, sz); sx /= n; sz /= n; return { p: [x + sx * back + sz * side, up, z + sz * back - sx * side], l: [x - sx * fwd, ly, z - sz * fwd], f }; }
const shots = [ // [start, blend seconds, fn]
  [0, 0, t => { const u = t / S.hook.end, a = (30 + 50 * u) * D, r = lerp(66, 58, u); return { p: [Math.sin(a) * r, lerp(46, 40, u), Math.cos(a) * r], l: [0, -4, 0], f: 52 }; }],
  [S.quiz.start - .35, 1.1, t => { const u = ease((t - S.quiz.start) / 4); return { p: [3, lerp(50, 54, u), lerp(114, 108, u)], l: [.5, 0, 30], f: 52 }; }],
  [S.approach.start - .3, .9, t => rel(t, 12, 6.6, 1.6, 5, -.9, 52)],
  [S.giveway.start + .4, 1.1, t => rel(t, 14, 10.5, -1.6, 6.5, -1.6, 60)],
  [S.go.start + .1, 1.2, t => rel(t, 14, 11.5, -1.5, 5, -1, 56, .6)],
  [S.left.start - .2, 1.2, t => rel(t, 13, 10, -2.5, 5.5, -1, 56, .6)],
  [S.exit.start + .2, 1, t => rel(t, 12.5, 7, -1.5, 5, -.9, 52, .4)],
  [S.recap.start - .2, 1.2, t => { const u = ease((t - S.recap.start) / 6); return { p: [6, lerp(94, 86, u), lerp(46, 42, u)], l: [6, 0, 6], f: 52 }; }],
  [S.cta.start - .2, 1.1, t => { const u = (t - S.cta.start) / 4; return rel(t, -8.5, 3, lerp(4.5, 3, u), 0, 2.1, 50); }]];
function camera(t) { let c = null; for (const [s, b, f] of shots) { if (t < s) break; const n = f(t); c = c && t < s + b ? mix(c, n, ease((t - s) / b)) : n; } return c; }

// ---------- frame ----------
const sigR = at('approach', .46); const blinkOn = t => Math.floor(t * 3.0) % 2 === 0;
window.signals = { right: sigR, left: sigL, off: S.exit.end + .3, bus: cross + 4, pause: [p0, p1], answer: S.answer.start };
function lamp(v, side, on) { for (const s of ['l', 'r']) for (const [m, sp] of v.blink[s]) { const o = on && s === side; m.emissiveIntensity = o ? 3 : 0; sp.visible = !!o; } }
window.draw = t => {
  const bl = blinkOn(t), side = t < sigR ? '' : t < sigL ? 'r' : t < window.signals.off ? 'l' : '';
  const s = meS(t), o = mine.pose(s); me.position.set(o.x, .08, o.z); me.rotation.y = o.ry; const v = (meS(t + .05) - meS(t - .05)) * 10, acc = (meS(t + .2) - 2 * meS(t) + meS(t - .2)) / .04; me.rotation.x = 0; for (const [w, r] of me.wheels) w.rotation.x = -s / r; for (const b of me.brakes) b.emissiveIntensity = acc < -1.2 || (v < .3 && t > S.giveway.start) ? 3 : .25; lamp(me, side, bl);
  for (const [c, r, f, sg] of traffic) { const q = r.pose(f(t), c === bus ? 3 : 1.3); c.position.set(q.x, .08, q.z); c.visible = f(t) < r.len - 6 && f(t) > 6; c.rotation.y = q.ry; for (const [w, rad] of c.wheels) w.rotation.x = -f(t) / rad; lamp(c, sg, sg && blinkOn(wt(t) + .1) && f(t) > (c === silver ? hold - 30 : sSouth - 18) && f(t) < (c === silver ? hold + 40 : sSouth + 55)); }
  const C = camera(t); cam.position.set(...C.p); cam.lookAt(...C.l); cam.fov = C.f; cam.updateProjectionMatrix();
  const wide = t < S.approach.start || (t > S.recap.start - .2 && t < S.cta.start), e = wide ? 80 : 34, fx = wide ? 0 : o.x, fz = wide ? 20 : o.z; const c = sun.shadow.camera; c.left = c.bottom = -e; c.right = c.top = e; c.near = 1; c.far = 260; c.updateProjectionMatrix(); sun.position.set(fx - 50, 90, fz + 42); sun.target.position.set(fx, 0, fz); sun.target.updateMatrixWorld();
  let gr = 0; if (t > S.answer.start + .3 && t < S.approach.start) gr = ease((t - S.answer.start - .3) / 1.8); if (t > S.recap.start && t < S.cta.start) gr = ease((t - S.recap.start) / 3.2);
  ribbon.visible = head.visible = gr > .01; if (gr > .01) { const n = Math.max(1, Math.floor(gr * RN)); rg.setDrawRange(0, n * 6); const q = ribS + (ribE - ribS) * n / RN, p = mine.pt(q), z = mine.pose(q, .5); head.position.set(p[0], .21, p[1]); head.rotation.y = z.ry; }
  laneHi.visible = (t > S.answer.start && t < S.answer.end + .3) || (t > at('approach', .55) && t < S.giveway.start + .6) || (t > at('recap', .2) && t < S.cta.start - .1); laneHi.material.opacity = .3 + .16 * Math.sin(t * 7);
  renderer.render(scene, cam); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.drawImage(gl, 0, 0);
  // rear-view mirror inset while the narrator says "mirror"
  for (const [a, b] of [[at('approach', .2), sigR + .15], [at('left', .36), sigL + .1]]) if (t > a && t < b) { const q = Math.min(pop((t - a) / .25), ease((b - t) / .15)), w = 640, h = 200, X = Math.sin(o.ry), Z = Math.cos(o.ry); mir.position.set(o.x + X * 2.6, 2, o.z + Z * 2.6); mir.lookAt(o.x + X * 40, .8, o.z + Z * 40); renderer.setViewport(0, H - h, w, h); renderer.setScissor(0, H - h, w, h); renderer.setScissorTest(true); renderer.render(scene, mir); renderer.setScissorTest(false); renderer.setViewport(0, 0, W, H);
    g.save(); g.translate(W / 2, 650); g.scale(q, q); rr(-w / 2 - 16, -h / 2 - 16, w + 32, h + 32, 64, '#10151d'); g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 50); g.clip(); g.scale(-1, 1); g.drawImage(gl, 0, 0, w, h, -w / 2, -h / 2, w, h); g.restore(); }
  // top title
  const isT = t >= S.quiz.start && t < S.approach.start, isP = t >= S.approach.start && t < S.recap.start;
  if (t < S.quiz.start - .1) { const a = pop((t + .25) / .35); g.save(); g.translate(W / 2, 420); g.scale(a, a); g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; for (const [x, y, z, f] of [['ROUNDABOUT', 0, 138, '#ffd92e'], ['Right jaana hai? 3 baatein', 118, 62, '#fff']]) { g.font = F(z, 900); g.strokeStyle = 'rgba(8,16,30,.95)'; g.lineWidth = 26; g.strokeText(tr(x), 0, y); g.fillStyle = f; g.fillText(tr(x), 0, y); } g.restore(); label('UK DRIVING TEST', W / 2, 292, 44, '#fff', '#d3202b', a); }
  if (isT) label('THEORY TEST', W / 2, 280, 50, '#fff', '#2563eb', pop((t - S.quiz.start) / .3));
  if (isP) label('PRACTICAL TEST', W / 2, 280, 50, '#0b1b33', '#2dff9a', pop((t - S.approach.start) / .3));
  if (isT) { const Q = [['A', 'Left lane, koi signal nahi'], ['B', 'Right lane, right signal'], ['C', 'Left lane, left signal']], a = ease((t - at('quiz', .1)) / .35), ans = t > S.answer.start + .15; g.save(); g.globalAlpha = a; g.translate(0, (1 - a) * 60);
    Q.forEach(([k, x], i) => { const ai = pop((t - at('quiz', .32 + i * .16)) / .3); if (ai <= 0) return; const ok = k === 'B', y = 400 + i * 116; g.save(); g.globalAlpha = a * (ans && !ok ? .45 : 1); g.translate(W / 2, y); const sc = ai * (ans && ok ? 1.04 : 1); g.scale(sc, sc); g.shadowColor = 'rgba(0,0,0,.35)'; g.shadowBlur = 20; rr(-430, -50, 860, 100, 26, ans && ok ? '#12a150' : '#ffffff'); g.shadowColor = 'transparent'; rr(-414, -36, 72, 72, 18, ans && ok ? '#fff' : '#2563eb'); g.font = F(46, 900); g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = ans && ok ? '#12a150' : '#fff'; g.fillText(k, -378, 2); g.textAlign = 'left'; g.fillStyle = ans && ok ? '#fff' : '#0b1b33'; g.font = F(46, 800); g.fillText(tr(x), -316, 2); if (ans && ok) { g.strokeStyle = '#fff'; g.lineWidth = 12; g.lineCap = 'round'; g.lineJoin = 'round'; g.beginPath(); g.moveTo(340, 2); g.lineTo(362, 24); g.lineTo(402, -24); g.stroke(); } g.restore(); }); g.restore();
    pin('AAP YAHAN', [o.x, 7.5, o.z], '#0b1b33', '#ffd92e', pop((t - S.quiz.start - .7) / .3) * (ans ? 0 : 1), 38, 0, 1660); }
  if (isP) { if (t > S.giveway.start && t < S.go.start) steps([['GIVE WAY', S.giveway.start]], t); else if (t < S.go.start) steps([['MIRROR', at('approach', .24)], ['RIGHT SIGNAL', sigR], ['RIGHT LANE', at('approach', .74)]], t); else steps([['CLOCKWISE', at('go', .3)], ['MIRROR', at('left', .4)], ['LEFT SIGNAL', sigL], ['EXIT', S.exit.start + .3]], t);
    const a = pop((t - sigR) / .3); if (a > 0) { g.save(); g.translate(850, 420); g.scale(a, a); rr(-150, -66, 300, 132, 66, 'rgba(8,16,30,.88)'); arrowI(-72, 0, -1, side === 'l' && bl); arrowI(72, 0, 1, side === 'r' && bl); g.restore(); }
    const gw = S.giveway.start + .9, ge = cross + 2.7; if (t > gw && t < ge) pin('PEHLE ISE JAANE DO', [blue.position.x, 2.6, blue.position.z], '#fff', '#2563eb', pop((t - gw) / .3), 42); if (t > ge && t < cross + 4.7 && t < S.go.start + .2) pin('BUS KO BHI', [bus.position.x, 5, bus.position.z], '#fff', '#d3202b', pop((t - ge) / .3), 42);
    if (t > S.go.start + .5 && t < S.exit.start) { pin('EXIT 2 · seedha', [-LL, 1.2, -36], '#0b1b33', '#fff', t < sigL ? pop((t - at('go', .55)) / .3) * clamp((at('left', .36) - t) / .2) : 0, 38, 0, 1290, -20); }
    if (t > sigL && t < S.exit.start + .7) pin('AAPKA EXIT', [40, 1.2, -LL], '#0b1b33', '#2dff9a', pop((t - sigL - .1) / .3), 42, 440); }
  if (t > S.recap.start && t < S.cta.start - .1) { label('3 BAATEIN YAAD RAKHO', W / 2, 280, 52, '#0b1b33', '#ffd92e', pop((t - S.recap.start) / .3)); const c = S.recap.cues || [0, .22, .48, .72].map(f => at('recap', f)); const tags = [['1  RIGHT LANE', [-RL, 0, 46], c[1]], ['2  RIGHT WALE KO PEHLE', [21, 0, 9], c[2]], ['3  LEFT SIGNAL', [6, 0, -21], c[3]]]; for (const [x, p, t0] of tags) pin(x, p, '#fff', '#0b1b33', pop((t - t0) / .3), 40); }
  if (t > S.cta.start - .1) { const a = pop((t - S.cta.start) / .35); label('AGLA TOPIC?', W / 2, 300, 72, '#0b1b33', '#ffd92e', a); [['Hazard Perception', '#2563eb'], ['Parallel Parking', '#12a150'], ['Road Signs', '#d3202b']].forEach(([x, c], i) => label(x, W / 2, 440 + i * 112, 52, '#fff', c, pop((t - S.cta.start - .35 - i * .22) / .3))); }
  if (t > S.answer.start && t < S.approach.start || t > S.recap.start && t < S.cta.start) { g.font = F(27, 700); g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.strokeStyle = 'rgba(8,16,30,.9)'; g.lineWidth = 8; const n = tr('Highway Code Rules 185-186 · jab tak signs ya markings kuch aur na kahein'); g.strokeText(n, W / 2, 1540); g.fillStyle = '#fff'; g.fillText(n, W / 2, 1540); }
  caption(t); return true;
};
window.ready = document.fonts.ready.then(() => { window.draw(0); return true; });
