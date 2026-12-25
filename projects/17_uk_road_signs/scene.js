// UK road signs quiz. One scene for every episode: timing_N.json carries the signs, options, captions and place.
import { prop } from './props.js';
import { marking, focus, junction, carAt } from './marks.js';
import { THREE, W, H, T, S, clamp, ease, pop, rnd, gl, g, renderer, scene, sun, cam, mat, add, flat, box, white, leaves, tree, house, vehicle, F, rr, label, caption, lerp, mix } from '../../tools/drive3d/kit.js';
import { WIDE, SX as WX, SY as WY, picture, viewOffset, panel } from '../../tools/drive3d/wide.js';
const Q = T.signs, GAP = 30, SX = -6.7, SY = 2.75, zs = i => -40 - i * GAP, town = T.place === 'town', mway = T.place === 'motorway', MX = mway ? -.8 : -1.9, // learner car's lane
   GUESS = T.guess;
scene.fog.near = 60; scene.fog.far = town ? 200 : 260;
const imgs = Q.map(q => { if (q.prop || q.mark) { const c = document.createElement('canvas'); c.width = c.height = 540; return c; } const im = new Image(); im.src = q.img; return im; }); // props get their picture from the 3D scene, see ready

// ---------- place ----------
const strip = (w, x, y, m) => { const o = flat(new THREE.PlaneGeometry(w, 620), m, y); o.position.set(x, y, -150); return o; };
strip(760, 0, 0, mat(town ? '#7fbf57' : '#86c25a')); strip(10.9, 0, .06, mat('#4a4f57', { roughness: .95 }));
if (mway) motorway();
const road = !!Q[0].mark, side = Q.flatMap((q, i) => junction[q.mark] ? [zs(i) - (junction[q.mark][0] + junction[q.mark][1]) / 2] : []), free = z => side.every(s => Math.abs(z - s) > 11); // markings episode: keep houses out of side roads
for (let z = 140; z > -420; z -= 6) if (!mway && (!road || z > zs(0) + 16 || z < zs(7) - 16)) add(new THREE.PlaneGeometry(.14, 2.6).rotateX(-Math.PI / 2), white, 0, .08, z, scene, false);
function motorway() { // hard shoulder, three lanes, central barrier, three lanes the other way
  const tar = mat('#4a4f57', { roughness: .95 }), rail = mat('#aab0b5', { metalness: .4, roughness: .4 }); strip(18, 14, .055, tar); strip(1.6, 9.4, .07, mat('#8f9a78')); strip(.2, -2.7, .085, white); strip(.2, 8.3, .085, white); strip(.2, 10.5, .085, white); strip(.2, 21.3, .085, white);
  for (const y of [.55, .8]) { add(box(.08, .16, 620), rail, 9.25, y, -150); add(box(.08, .16, 620), rail, 9.55, y, -150); } for (let z = 130; z > -420; z -= 5) { add(box(.12, .9, .12), rail, 9.4, .45, z, scene, false); for (const x of [1, 4.6, 14.1, 17.7]) if (z % 10 === 0) add(new THREE.PlaneGeometry(.15, 2.4).rotateX(-Math.PI / 2), white, x, .09, z, scene, false); } }
const cull = [], G = z => { const q = new THREE.Group(); scene.add(q); cull.push([q, z]); return q; }; let n = 0;
if (town) { for (const s of [-1, 1]) { add(box(.3, .16, 620), mat('#cfd2d0'), s * 5.6, .08, -150); add(box(3, .13, 620), mat('#c9c0b2'), s * 7.2, .065, -150); }
  for (let z = 110; z > -400; z -= 12.5) for (const s of [-1, 1]) if (free(z)) { cull.push([house(s * 18, z, s < 0 ? Math.PI / 2 : -Math.PI / 2, n++), z]); if (n % 2) tree(s * 11, z + 6, .7, G(z)); } }
else { const hedge = mat('#4f8f3f', { flatShading: true }), hill = ['#79b552', '#8fca60', '#6aa84c', '#b9c95a'].map(c => mat(c)); if (!mway) { strip(.16, -5.2, .08, white); strip(.16, 5.2, .08, white); }
  for (let z = 110; z > -400; z -= 7) for (const s of [-1, 1]) { const q = G(z); if (s > 0 || Math.abs(((z + 40) % GAP + GAP) % GAP) > 0) add(box(1.3, 1.1 + rnd() * .3, 6.6), hedge, s > 0 && mway ? 27 : s * 11, .6, z, q); if (rnd() < .55) tree((s > 0 && mway ? 16 : 0) + s * (13 + rnd() * 12), z, .9 + rnd() * .8, q); if (rnd() < .3) tree(s * (28 + rnd() * 25), z, 1.3 + rnd() * .6, q); }
  for (let i = 0; i < 16; i++) { const o = add(new THREE.SphereGeometry(40, 28, 14), hill[i % 4], (i % 2 ? 1 : -1) * (75 + rnd() * 50), -26 + rnd() * 6, 60 - i * 32, scene, false); o.scale.set(1.5, .8, 1.3); }
  const farm = house(34, -120, -Math.PI / 2, 3); cull.push([farm, -120]); cull.push([house(-36, -230, Math.PI / 2, 1), -230]); }
const cloudM = new THREE.MeshBasicMaterial({ color: '#fff', fog: false }), clouds = new THREE.Group(); scene.add(clouds);
for (let i = 0; i < 9; i++) for (let j = 0; j < 4; j++) { const o = add(new THREE.SphereGeometry(8 + rnd() * 6, 14, 10), cloudM, (i - 4) * 48 + j * 10, 66 + (i % 3) * 20 + rnd() * 5, -260, clouds, false); o.scale.y = .55; o.receiveShadow = false; }

// ---------- signs ----------
const post = mat('#8b9198', { metalness: .3, roughness: .5 }), signs = Q.map((q, i) => { const gr = new THREE.Group(); gr.position.set(SX, SY, zs(i)); scene.add(gr); if (q.mark) { gr.userData.mark = marking(q.mark, zs(i), scene); return gr; } if (q.prop) { gr.userData.prop = prop(q.prop, gr, SY); return gr; }
  add(new THREE.CylinderGeometry(.09, .09, SY + .9, 14), post, SX, (SY + .9) / 2 - .3, zs(i) - .12);
  const t = new THREE.Texture(imgs[i]); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; const pl = new THREE.PlaneGeometry(2.5, 2.5), raw = (map, z) => add(pl, new THREE.MeshBasicMaterial({ map, transparent: true, alphaTest: .4, toneMapped: false, fog: false }), 0, 0, z, gr); // unlit: official colours stay exact
  raw(t, .03); const bc = document.createElement('canvas'); bc.width = bc.height = 540; const bt = new THREE.CanvasTexture(bc); bt.colorSpace = THREE.SRGBColorSpace; raw(bt, -.03).rotation.y = Math.PI; gr.userData.back = () => { const x = bc.getContext('2d'); x.drawImage(imgs[i], 0, 0); x.globalCompositeOperation = 'source-in'; x.fillStyle = '#9aa1a8'; x.fillRect(0, 0, 540, 540); bt.needsUpdate = true; };
  gr.userData.t = t; return gr; });
const me = vehicle('#ffc31f', { clear: true }), others = [['#2f7de0', 1.9, 1], ['#d8232f', 1.9, 1]].map(([c, x]) => { const v = vehicle(c); v.position.x = x; v.rotation.y = Math.PI; return v; });
const lampsOff = v => { for (const s of ['l', 'r']) for (const [m, sp] of v.blink[s]) { m.emissiveIntensity = 0; sp.visible = false; } }; [me, ...others].forEach(lampsOff);

// ---------- camera ----------
const near = i => Q[i].mark ? (([x, f, k]) => ({ p: [x * .75, 11 * k, zs(i) - f + 10 * k], l: [x, 0, zs(i) - f + 2.4 * k], f: 56 }))(focus[Q[i].mark]) : signs[i].userData.prop?.person ? { p: [SX + .9, 1.7, zs(i) + 6.3], l: [SX, 1.02, zs(i)], f: 44 } : ({ p: [SX + 1.5, 2.15, zs(i) + 9.3], l: [SX, SY - 1.0, zs(i)], f: 44 });
const drift = (i, d) => { const c = near(i), u = clamp(d / 7); if (Q[i].mark === 'hazard') { c.p[2] -= u * 8; c.l[2] -= u * 8; } else c.p[2] -= u * .9; return c; }; // slow push-in while a sign is on screen
const CX = mway ? 1.4 : 0, chase = (z, u) => ({ p: [CX + lerp(4.2, 2.6, u), lerp(5.4, 4.3, u), z + lerp(12, 10, u)], l: [CX - 2.2, 1.3, z - 6], f: 52 });
function state(t) { // camera and car
  if (t < Q[0].a - .9) { const z = 30 - t * 6.5; return [chase(z, ease(t / 5)), z]; }
  const zi = 30 - (Q[0].a - .9) * 6.5; let i = 0; while (i < 7 && t >= Q[i + 1].a - .75) i++;
  if (i === 0 && t < Q[0].a + .55) return [mix(chase(zi, 1), near(0), ease((t - Q[0].a + .9) / 1.45)), zi - (t - Q[0].a + .9) * 9];
  if (t > S.outro.start - .5) { const z = zs(7) - 6 - (t - S.outro.start + .5) * 6; const u = ease((t - S.outro.start + .5) / 1.2); return [mix(drift(7, S.outro.start - Q[7].a - .5 - .6), { p: [CX + 1.6, 4.6, z + 12], l: [CX - 2.2, 3.4, z - 6], f: 54 }, u), z]; }
  const c = near(i); if (i) { const u = ease((t - Q[i].a + .75) / 1.35); if (u < 1) { const m = mix(drift(i - 1, Q[i].a - Q[i - 1].a - .75 - .6), c, u); if (road) return [m, zs(i) - 4]; m.p[0] += Math.sin(u * Math.PI) * 3; m.l[0] += Math.sin(u * Math.PI) * 3.4; m.l[2] -= Math.sin(u * Math.PI) * 6; return [m, zs(i) - 4]; } }
  return [drift(i, t - Q[i].a - .6), zs(i) - 4 - (t - Q[i].a) * 5];
}
window.signals = { a: Q.map(q => q.a), r: Q.map(q => q.a + GUESS), outro: S.outro.start };
window.checkCollisions = () => ({ n: imgs.filter(i => !(i.naturalWidth || i.width)).length + (Q.length === 8 ? 0 : 1) });

// ---------- overlay ----------
const CAP = Object.fromEntries(T.lines.map(l => [l.key, l.cap]));
const conf = Array.from({ length: 34 }, () => [rnd() * 6.283, 300 + rnd() * 460, ['#ffd92e', '#2dff9a', '#ff5d73', '#5cc8ff'][Math.floor(rnd() * 4)], rnd() * 6]);
function fit(txt, max, size, w = 800) { g.font = F(size, w); while (g.measureText(txt).width > max && size > 18) { size -= 1; g.font = F(size, w); } return size; }
function note(y = 1545) { if (WIDE) return; g.font = F(25, 700); g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.strokeStyle = 'rgba(8,16,30,.9)'; g.lineWidth = 8; const n = T.note; g.strokeText(n, W / 2, y); g.fillStyle = '#fff'; g.fillText(n, W / 2, y); }
window.draw = t => {
  const [C, z] = state(t); cam.position.set(...C.p); cam.lookAt(...C.l); cam.fov = C.f; if (WIDE) viewOffset(260 * (1 - ease((t - Q[0].a + 1.3) / 1)) + 420 * ease((t - S.outro.start + .5) / 1.1)); cam.updateProjectionMatrix(); clouds.position.z = C.p[2];
  me.position.set(MX, .08, z); for (const [w, r] of me.wheels) w.rotation.x = z / r; if (road && t > Q[0].a + .3 && t < S.outro.start - .5) { let i = 0; while (i < 7 && t >= Q[i + 1].a - .1) i++; const o = carAt(Q[i].mark, clamp(t - Q[i].a, 0, 12)); me.visible = o !== null; me.position.set(-2.9, .08, zs(i) + (o || 0)); } else me.visible = true;
  others.forEach((v, i) => { v.visible = !road || t < Q[0].a - .4 || t > S.outro.start; if (mway) { v.rotation.y = i ? Math.PI : 0; v.position.set(i ? 15.9 : 2.8, .08, i ? ((t * 24 + 40) % 260) - 290 : 60 - ((t * 15 + 20) % 330)); } else v.position.set(1.9, .08, ((t * 9 + i * 130) % 300) - 330); for (const [w, r] of v.wheels) w.rotation.x = -t * 9 / r; });
  for (const [q, qz] of cull) q.visible = qz < C.p[2] + 20 && qz > C.p[2] - 170;
  Q.forEach((q, i) => { const o = signs[i], d = t - q.a - GUESS; o.visible = true; const pr = o.userData.prop; if (q.mark) { o.userData.mark(t); return; } if (pr) { pr.update(t); if (!pr.person) o.scale.setScalar(.87 * (d > 0 ? 1 + .08 * Math.sin(clamp(d / .7) * Math.PI) : 1)); return; } o.rotation.y = d > 0 && d < .7 ? ease(d / .7) * Math.PI * 2 : Math.sin(t * 1.6) * .05; const k = d > 0 ? 1 + .1 * Math.sin(clamp(d / .7) * Math.PI) : 1; o.scale.setScalar(k); });
  const e = 24, sc = sun.shadow.camera, fz = C.p[2] - 12; sc.left = sc.bottom = -e; sc.right = sc.top = e; sc.near = 1; sc.far = 200; sc.updateProjectionMatrix(); sun.position.set(30, 70, fz + 44); sun.target.position.set(-3, 0, fz); sun.target.updateMatrixWorld();
  renderer.render(scene, cam); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; picture();
  if (t < Q[0].a - .55) { const a = pop((t + .25) / .35), o = 1 - ease((t - Q[0].a + .85) / .3); g.save(); g.globalAlpha = o; label(`UK THEORY TEST · ROAD ${T.word}S`, W / 2, 262, 42, '#fff', '#d3202b', a);
    g.save(); g.translate(W / 2, 395); g.scale(a, a); g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; const s1 = fit(T.title, 960, 150, 900); g.lineWidth = 28; g.strokeStyle = 'rgba(8,16,30,.95)'; g.strokeText(T.title, 0, 0); g.fillStyle = '#ffd92e'; g.fillText(T.title, 0, 0); const s2 = fit(T.sub, 900, 62, 900); g.lineWidth = 18; g.strokeText(T.sub, 0, 118); g.fillStyle = '#fff'; g.fillText(T.sub, 0, 118); g.restore();
    [0, 3, 5].forEach((k, i) => { const p = pop((t - .5 - i * .18) / .35); if (p > 0) g.drawImage(imgs[k], 240 + i * 300 - 130 * p, 740 - 130 * p, 260 * p, 260 * p); }); g.restore(); note(); }
  if (WIDE) return panel(t, { Q, G: GUESS, CAP, ask: `What does this ${T.word.toLowerCase()} mean?`, end: Q.map((q, i) => [q.opts[q.ok], imgs[i]]), head: `ALL 8 ${T.word}S` });
  Q.forEach((q, i) => { const on = t > q.a - .1 && t < (i < 7 ? Q[i + 1].a - .6 : S.outro.start - .4); if (!on) return; const d = t - q.a, r = d - GUESS, known = r > 0;
    label(`${T.word} ${i + 1} / 8`, W / 2, 262, 50, '#fff', '#2563eb', pop((d + .1) / .3)); rr(W / 2 - 190, 314, 380, 48, 24, 'rgba(8,16,30,.72)'); for (let k = 0; k < 8; k++) { g.beginPath(); g.arc(W / 2 + (k - 3.5) * 44, 338, 13, 0, 7); g.fillStyle = k < i || (k === i && known) ? '#2dff9a' : k === i ? '#ffd92e' : 'rgba(255,255,255,.35)'; g.fill(); }
    if (d > .2 && !known) { const u = clamp(d / GUESS), x = 930, y = 440; g.fillStyle = 'rgba(8,16,30,.85)'; g.beginPath(); g.arc(x, y, 70, 0, 7); g.fill(); g.strokeStyle = '#ffd92e'; g.lineWidth = 14; g.lineCap = 'round'; g.beginPath(); g.arc(x, y, 54, -Math.PI / 2, -Math.PI / 2 + 6.283 * (1 - u)); g.stroke(); g.font = F(66, 900); g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(String(Math.max(1, Math.ceil(GUESS - d))), x, y + 4); }
    if (q.hint && !known) label(q.hint, W / 2, 1448, 44, '#0b1b33', '#ffd92e', pop((d - .1) / .3));
    if (known && r < 1) for (const [a, v, c, sp] of conf) { const u = r / 1; g.save(); g.globalAlpha = 1 - u; g.translate(W / 2 + Math.cos(a) * v * ease(u * 1.3), 660 + Math.sin(a) * v * ease(u * 1.3) + 220 * u * u); g.rotate(sp + u * 6); g.fillStyle = c; g.fillRect(-13, -8, 26, 16); g.restore(); }
    q.opts.forEach((x, k) => { const a = pop((d - .3 - k * .13) / .28); if (a <= 0) return; const ok = k === q.ok; g.save(); g.translate(W / 2, 1040 + k * 122); const sc = a * (known && ok ? 1.05 : 1); g.scale(sc, sc); g.globalAlpha = known && !ok ? .42 : 1; g.shadowColor = 'rgba(0,0,0,.35)'; g.shadowBlur = 20; rr(-440, -52, 880, 104, 26, known && ok ? '#12a150' : '#fff'); g.shadowColor = 'transparent'; rr(-424, -37, 74, 74, 18, known && ok ? '#fff' : '#2563eb'); g.font = F(46, 900); g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = known && ok ? '#12a150' : '#fff'; g.fillText('ABC'[k], -387, 2); g.textAlign = 'left'; g.fillStyle = known && ok ? '#fff' : '#0b1b33'; fit(x, known && ok ? 640 : 730, 48); g.fillText(x, -324, 2); if (known && ok) { g.strokeStyle = '#fff'; g.lineWidth = 12; g.lineCap = g.lineJoin = 'round'; g.beginPath(); g.moveTo(346, 2); g.lineTo(368, 24); g.lineTo(408, -24); g.stroke(); } g.restore(); }); });
  if (t > S.outro.start - .35) { const d = t - S.outro.start + .35; label(`ALL 8 ${T.word}S`, W / 2, 262, 54, '#0b1b33', '#ffd92e', pop(d / .3)); Q.forEach((q, i) => { const a = pop((d - .15 - i * .07) / .3); if (a <= 0) return; const x = 300 + (i % 2) * 480, y = 440 + Math.floor(i / 2) * 252; g.save(); g.translate(x, y); g.scale(a, a); g.shadowColor = 'rgba(0,0,0,.3)'; g.shadowBlur = 18; rr(-228, -112, 456, 236, 28, 'rgba(255,255,255,.95)'); g.shadowColor = 'transparent'; g.drawImage(imgs[i], -78, -104, 156, 156); fit(q.opts[q.ok], 420, 34); g.fillStyle = '#0b1b33'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(q.opts[q.ok], 0, 88); g.restore(); }); note(); }
  caption(t, CAP); return true;
};
const DX = WIDE ? WX : 0, DY = WIDE ? WY : 0;
window.ready = Promise.all([document.fonts.ready, ...imgs.map(i => i.decode?.())]).then(() => { signs.forEach((s, i) => { if (Q[i].mark) { const v = me.visible; window.draw(Q[i].a + 2); me.visible = false; renderer.render(scene, cam); me.visible = v; const x = imgs[i].getContext('2d'); x.beginPath(); x.roundRect(0, 0, 540, 540, 60); x.clip(); x.drawImage(gl, W / 2 - 330 - DX, 365 - DY, 660, 660, 0, 0, 540, 540); return; } if (!s.userData.prop) { s.userData.t.needsUpdate = true; s.userData.back(); return; }
  window.draw(Q[i].a + 2.2 + (Q[i].prop === 'pelican' ? .1 : 0)); const per = s.userData.prop.person; if (Q[i].prop === 'pelican') s.userData.prop.update(0); renderer.render(scene, cam); const x = imgs[i].getContext('2d'); x.beginPath(); x.roundRect(0, 0, 540, 540, 60); x.clip(); x.drawImage(gl, W / 2 - 330 - DX, (per ? 400 : 365) - DY, 660, 660, 0, 0, 540, 540); }); window.draw(0); return true; });
