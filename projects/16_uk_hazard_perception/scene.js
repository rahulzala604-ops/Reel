// Hazard perception lesson: two original clips seen from the driver's seat. +x east, -z ahead, UK left-hand traffic.
import { THREE, W, H, T, S, at, clamp, ease, pop, rnd, gl, g, renderer, scene, sun, cam, mat, add, box, rounded, tex, flat, white, leaves, tree, house, vehicle, person, pchip, F, rr, label, proj, pin, caption, lerp, mix } from '../../tools/drive3d/kit.js';
const X = -1.9, KERB = -4.25, V = 8.9; // our lane, parked cars, 20 mph
scene.fog.near = 70; scene.fog.far = 210;

// ---------- street ----------
const strip = (w, x, y, m) => { const o = flat(new THREE.PlaneGeometry(w, 760), m, y); o.position.set(x, y, -170); return o; };
strip(760, 0, 0, mat('#7fbf57')); strip(10.9, 0, .06, mat('#4a4f57', { roughness: .95 }));
for (const s of [-1, 1]) { const k = add(box(.3, .16, 760), mat('#cfd2d0'), s * 5.6, .08, -170); add(box(2.6, .13, 760), mat('#c9c0b2'), s * 7.05, .065, -170); }
for (let z = 190; z > -540; z -= 6) { const o = add(new THREE.PlaneGeometry(.14, 2.6).rotateX(-Math.PI / 2), white, 0, .08, z, scene, false); }
const cull = []; let n = 0;
for (let z = 180; z > -470; z -= 12.5) for (const s of [-1, 1]) { const q = house(s * 16.5, z, s < 0 ? Math.PI / 2 : -Math.PI / 2, n++); cull.push([q, z]); const t = new THREE.Group(); scene.add(t); if (n % 3 === 0) tree(s * 9.6, z + 6, .62, t); if (n % 4 === 1) { add(new THREE.CylinderGeometry(.07, .11, 6, 8), mat('#6b7178'), s * 6.1, 3, z - 5, t); add(box(1.5, .12, .26), mat('#6b7178'), s * 5.4, 6, z - 5, t); } cull.push([t, z]); }
const cloudM = new THREE.MeshBasicMaterial({ color: '#fff', fog: false }), clouds = new THREE.Group(); scene.add(clouds);
for (let i = 0; i < 9; i++) for (let j = 0; j < 4; j++) { const o = add(new THREE.SphereGeometry(8 + rnd() * 6, 14, 10), cloudM, (i - 4) * 48 + j * 10, 62 + (i % 3) * 20 + rnd() * 5, -260, clouds, false); o.scale.y = .55; o.receiveShadow = false; }

// ---------- cast ----------
const me = vehicle('#ffc31f', { clear: true }); const inside = new THREE.Group(); scene.add(inside);
{ const y = mat('#ffc31f', { roughness: .32 }), d = mat('#23272e', { roughness: .7 }); add(rounded(1.8, .34, 1.7, .16), y, 0, .62, -1.6, inside); add(box(1.9, .16, .5), d, 0, 1.08, -.95, inside); const w = add(new THREE.TorusGeometry(.19, .022, 10, 36), d, .34, 1.17, -.78, inside); w.rotation.x = -.35; }
const blue = vehicle('#2f7de0'), onc = vehicle('#8a56d8'), onc2 = vehicle('#33a06f');
const parked = [['#dfe5ea', 118], ['#c8443c', 74], ['#33a06f', 40], ['#dfe5ea', -10], ['#b0563f', -26], ['#1fb5b0', -98], ['#dfe5ea', -232], ['#8a56d8', -262]].map(([c, z]) => { const v = vehicle(c); v.position.set(KERB, .08, z); return v; });
const HZ = -66, BZ = -300;
const van = new THREE.Group(); van.position.set(KERB + .05, .08, BZ); scene.add(van);
{ const cream = mat('#fff3dc'), pink = mat('#ff7fae'), dk = mat('#26384a', { roughness: .15 }); add(rounded(2, 1.5, 5, .25), cream, 0, 1.75, 0, van); add(rounded(2.04, .75, 5.04, .2), pink, 0, .72, 0, van); add(box(1.75, .7, .1), dk, 0, 1.95, 2.52, van); add(box(1.8, .75, .1), dk, 0, 1.95, -2.5, van); add(box(.1, .8, 1.9), dk, 1.01, 1.9, .2, van); add(box(.55, .06, 2), pink, 1.25, 2.4, .2, van);
  for (const s of [-1, 1]) for (const z of [-1.55, 1.55]) add(new THREE.CylinderGeometry(.38, .38, .26, 20).rotateZ(Math.PI / 2), mat('#1d1f23'), s * .93, .42, z, van); for (const s of [-1, 1]) add(box(.3, .22, .08), mat('#c2141d', { emissive: '#ff1a1a', emissiveIntensity: .2 }), s * .75, .9, 2.54, van);
  add(new THREE.ConeGeometry(.42, 1.1, 20).rotateX(Math.PI), mat('#e0a458'), 0, 3.05, .9, van); add(new THREE.SphereGeometry(.44, 20, 16), mat('#fffaf0'), 0, 3.75, .9, van); add(new THREE.SphereGeometry(.3, 20, 16), pink, 0, 4.2, .9, van); }
const ball = add(new THREE.SphereGeometry(.24, 24, 18), new THREE.MeshStandardMaterial({ roughness: .4, map: tex(128, 64, c => { c.fillStyle = '#ff2b2b'; c.fillRect(0, 0, 128, 64); c.fillStyle = '#fff'; for (let i = 0; i < 4; i++) c.fillRect(i * 32, 0, 14, 64); }) }), 0, .3, 0);
const child = person('#ffd23f', '#b97a50', .68, '#1d1512', '#c8323a');
const walkers = [['#2563eb', -7, 60, -1.2, '#c98d63'], ['#c8323a', 7, 20, 1.1, '#8a5a3b'], ['#12a150', -7.2, -44, -1.1, '#e0b08c'], ['#ff8a3d', 7.1, -262, 1.2, '#b97a50'], ['#8a56d8', 7, -330, 1.1, '#c98d63']].map(([c, x, z, v, s]) => { const q = person(c, s); q.position.set(x, .13, z); q.rotation.y = v < 0 ? 0 : Math.PI; return [q, z, v]; });

// ---------- motion inside each clip (c = clip seconds) ----------
const SIG = 4.2, MOVE = 5.2, BALL = 3.35;
const zA = pchip([[-40, 40 * V], [4.8, -4.8 * V], [6, -50.2], [7.1, -54.5], [8.6, -61], [10, -70]]);
const hz = pchip([[MOVE - .01, 0], [6.2, -1.2], [7.2, -5.2], [8.6, -14], [10, -25]]), hx = c => lerp(KERB, X, ease((c - MOVE) / 2.4));
const zB0 = -274; const zB = pchip([[-20, zB0 + (20 + BALL) * V], [4, zB0 - (4 - BALL) * V], [5, -286.3], [6.1, -288.6], [12, -288.62]]);
const ballX = pchip([[BALL - .4, -6.2], [BALL + 1.2, -2.2], [BALL + 2.6, .1], [BALL + 3.4, .4], [14, .42]]);
const kidX = pchip([[4.2, -7], [5, -4.6], [6.4, -.35], [7.6, -.3], [8, -.5], [10.6, -6.6], [14, -6.7]]);

// ---------- film time -> clip + clip time ----------
const A0 = S.try.end + .1, Aend = S.replay.start - .35, B0 = S.two.end + .7, Bend = S.ball.start - .35;
const rA = pchip([[S.replay.start - .35, 1.9], [S.replay.end, 3.5], [S.parked.end, 3.75], [at('develop', .2), 4.35], [at('develop', .62), 5.5], [S.develop.end, 6.3], [S.score.end, 7.5], [S.warn.end + .5, 7.9]]);
const rB = pchip([[Bend, 3.1], [at('ball', .25), 4.05], [S.ball.end, 6.2], [S.pass.start, 6.8], [S.pass.end, 9.6], [T.duration, 12]]);
const where = t => t < Aend ? ['A', t - A0, 'live'] : t < S.two.start - .3 ? ['A', rA(t), 'replay'] : t < Bend ? ['B', t - B0, 'live'] : t < S.pass.start - .2 ? ['B', rB(t), 'replay'] : ['B', rB(t), 'out'];
window.signals = { a0: A0, tapA: at('develop', .9), b0: B0, tapB: at('ball', .62), replay: Aend, replayB: Bend, flags: at('warn', .1), five: at('score', .55), move: [A0 + SIG, B0 + BALL], play: [A0, Aend, B0, Bend] };
window.checkCollisions = () => { let a = 1e9, b = 1e9, vmax = 0; for (let c = 0; c < 10; c += .05) { a = Math.min(a, zA(c) - 2.2 - (HZ + hz(c) + 2.2)); vmax = Math.max(vmax, -(zA(c + .05) - zA(c)) / .05); } for (let c = 0; c < 11; c += .05) if (kidX(c) > -3.4) b = Math.min(b, zB(c) - 2.2 - (BZ - 4)); return { n: a < 5 || b < 4 ? 1 : 0, gapBlue: a.toFixed(1), gapChild: b.toFixed(1), vmax: vmax.toFixed(1) }; };

// ---------- cameras ----------
const pov = (z, f = 60, look = -.2) => ({ p: [X + .3, 1.78, z + .1], l: [X + look, .55, z - 14], f });
function camera(t, k, c, z) {
  if (t < S.rule.start - .1) return pov(z);
  const out = u => ({ p: [lerp(5.5, 3.4, u), lerp(6.5, 4.8, u), z + lerp(12, 9.5, u)], l: [X, .4, z - 5], f: 52 });
  if (t < S.try.start - .4) return out(ease((t - S.rule.start) / 6));
  if (t < S.try.start + .5) return mix(out(1), pov(z), ease((t - S.try.start + .4) / .9));
  if (t < Aend) return pov(z);
  if (k === 'A') { const u = ease((t - S.parked.start + .2) / .8) * (1 - ease((t - S.score.start) / 1.2) * .55), q = pov(z), fz = HZ + hz(c); return { p: q.p, l: [lerp(q.l[0], hx(c), u), lerp(q.l[1], .2, u), lerp(q.l[2], fz, u)], f: lerp(60, 34, u) }; }
  if (t < Bend) return pov(z);
  if (t < S.pass.start - .2) { const u = ease((t - Bend - .1) / .8), q = pov(z); return { p: q.p, l: [lerp(q.l[0], -2.2, u), lerp(q.l[1], .3, u), lerp(q.l[2], BZ - 3, u)], f: lerp(60, 40, u) }; }
  const a = ease((t - S.pass.start) / 5); const p1 = { p: [lerp(7.5, 6, a), lerp(6.4, 5.4, a), BZ + lerp(24, 22, a)], l: [-1.6, -.2, BZ + 4], f: 50 }; const b = ease((t - S.cta.start) / 1.2); return b > 0 ? mix(p1, { p: [1.6, 2.7, z - 8.2], l: [X, 1.9, z], f: 50 }, b) : p1;
}

// ---------- overlay bits ----------
const CAP = { hook: ['Can you spot', 'the *HAZARD* in time?'], rule: ['In the hazard perception test', 'you watch *14 VIDEO CLIPS*', 'Click *AS SOON AS* a hazard', 'starts to *DEVELOP*'], try: ['*YOUR TURN*', 'Watch the road, and', '*TAP* when you see it'], replay: ['Did you *CATCH* it?', "Let's watch it again"], parked: ['This parked car is', 'doing *NOTHING*', '*NOT* a developing hazard yet'], develop: ['But now its right', '*INDICATOR* flashes', 'and it starts to *MOVE*', 'You have to *SLOW DOWN*', '*CLICK!*'], score: ['Click *EARLY*, and you can', 'score up to *5 POINTS*'], warn: ['But never click *NON-STOP*', 'or in a *PATTERN*', 'You will score *ZERO*'], two: ['*ROUND TWO*', 'Ready?'], ball: ['A *BALL!*', 'A *CHILD* could run', 'out after it', '*CLICK*, and slow down'], pass: ['To pass, you need', '*44* out of *75*'], cta: ['Did you catch *BOTH?*', 'Tell us in the *COMMENTS*'] };
function ring(p, r, c, t, a = 1) { const q = proj(...p), e = proj(p[0] + r, p[1], p[2]), R = Math.abs(e[0] - q[0]) * (1 + .05 * Math.sin(t * 9)); if (!q[2] || a <= 0) return; g.save(); g.globalAlpha = clamp(a); g.lineWidth = 13; g.strokeStyle = 'rgba(8,16,30,.6)'; g.beginPath(); g.arc(q[0], q[1], R + 2, 0, 7); g.stroke(); g.strokeStyle = c; g.lineWidth = 9; g.beginPath(); g.arc(q[0], q[1], R, 0, 7); g.stroke(); g.restore(); }
function flag(x, y, s) { if (s <= .01) return; g.save(); g.translate(x, y); g.scale(s, s); g.shadowColor = 'rgba(0,0,0,.4)'; g.shadowBlur = 10; g.fillStyle = '#fff'; g.fillRect(-26, -44, 8, 88); g.fillStyle = '#e11d2e'; g.beginPath(); g.moveTo(-18, -44); g.lineTo(36, -22); g.lineTo(-18, 2); g.fill(); g.restore(); }
function tap(x, y, d) { if (d < 0 || d > .9) return; for (const o of [0, .14]) { const u = clamp((d - o) / .6); if (u <= 0 || u >= 1) continue; g.save(); g.globalAlpha = 1 - u; g.strokeStyle = '#ffd92e'; g.lineWidth = 16 * (1 - u) + 4; g.beginPath(); g.arc(x, y, 30 + 190 * u, 0, 7); g.stroke(); g.restore(); } }
function big(txt, y, size, col, s) { if (s <= .01) return; g.save(); g.translate(W / 2, y); g.scale(s, s); g.font = F(size, 900); g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = size * .2; g.strokeStyle = 'rgba(8,16,30,.95)'; g.strokeText(txt, 0, 0); g.fillStyle = col; g.fillText(txt, 0, 0); g.restore(); }
function note(n) { g.font = F(27, 700); g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.strokeStyle = 'rgba(8,16,30,.9)'; g.lineWidth = 8; g.strokeText(n, W / 2, 1540); g.fillStyle = '#fff'; g.fillText(n, W / 2, 1540); }

// ---------- frame ----------
const lampSet = (v, side, on) => { for (const s of ['l', 'r']) for (const [m, sp] of v.blink[s]) { const o = on && s === side; m.emissiveIntensity = o ? 3 : 0; sp.visible = !!o; } };
const roll = (v, z) => { for (const [w, r] of v.wheels) w.rotation.x = z / r; };
window.draw = t => {
  const [k, c, mode] = where(t), z = k === 'A' ? zA(c) : zB(c), isOut = mode === 'out' || (t > S.rule.start - .1 && t < S.try.start + .28);
  me.visible = isOut; inside.visible = !isOut; me.position.set(X, .08, z); inside.position.set(X, .08, z); roll(me, z); lampSet(me, '', false); const dv = k === 'A' ? c > 4.8 : c > 4; for (const b of me.brakes) b.emissiveIntensity = dv ? 3 : .25;
  blue.position.set(k === 'A' ? hx(c) : KERB, .08, HZ + (k === 'A' ? hz(c) : 0)); blue.rotation.y = k === 'A' ? -Math.atan2(hx(c + .1) - hx(c - .1), Math.max(.12, -(hz(c + .1) - hz(c - .1)))) * .8 : 0; roll(blue, hz(Math.min(c, 10))); lampSet(blue, 'r', k === 'A' && c > SIG && c < 8 && Math.floor((c - SIG) * 3) % 2 === 0);
  onc.position.set(1.9, .08, k === 'A' ? -30 + (c - 2.2) * 8 : -290 + (c - .2) * 8); onc.rotation.y = Math.PI; roll(onc, -c * 8); onc2.position.set(1.9, .08, k === 'A' ? 70 + (c + 7) * 8 : 400); onc2.rotation.y = Math.PI; for (const v of [onc, onc2, ...parked]) lampSet(v, '', false);
  const bx = ballX(c), kx = kidX(c), back = c > 7.8; ball.visible = k === 'B' && bx > -6.1; const carry = c > 7.4; ball.position.set(carry ? kx + (back ? -.3 : .2) : bx, carry ? .85 : .32 + Math.abs(Math.sin((bx + 6) * 1.5)) * .5 * clamp((BALL + 1.8 - c) / 1.8), BZ - 4); ball.rotation.z = -bx / .24;
  child.visible = k === 'B'; child.position.set(kx, .1, BZ - 4); child.rotation.y = back ? Math.PI / 2 : -Math.PI / 2; child.walk(kx * 4.2, Math.abs(kidX(c + .05) - kidX(c - .05)) > .03 ? .9 : .05);
  for (const [q, z0, v] of walkers) { const cc = c + (k === 'B' ? 0 : 0); q.position.z = z0 + v * cc; q.walk(cc * 4.2); }
  const C = camera(t, k, c, z); cam.position.set(...C.p); cam.lookAt(...C.l); cam.fov = C.f; cam.updateProjectionMatrix(); clouds.position.z = z;
  for (const [q, qz] of cull) q.visible = qz < C.p[2] + 30 && qz > C.p[2] - 190;
  const fz = z - 14, e = 34, sc = sun.shadow.camera; sc.left = sc.bottom = -e; sc.right = sc.top = e; sc.near = 1; sc.far = 220; sc.updateProjectionMatrix(); sun.position.set(38, 80, fz + 34); sun.target.position.set(0, 0, fz); sun.target.updateMatrixWorld();
  renderer.render(scene, cam); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.drawImage(gl, 0, 0);
  const isTry = t > S.try.start && t < Aend, isTry2 = t > S.two.start - .3 && t < Bend, rep = mode === 'replay';
  if (t < S.rule.start - .1) { const a = pop((t + .25) / .35); label('UK THEORY TEST', W / 2, 292, 44, '#fff', '#d3202b', a); big('SPOT THE', 410, 120, '#fff', a); big('HAZARD', 545, 170, '#ffd92e', a); }
  else if (t < S.pass.start - .2) label(isTry || isTry2 ? 'TAP WHEN YOU SEE IT' : 'HAZARD PERCEPTION', W / 2, 280, 50, isTry || isTry2 ? '#0b1b33' : '#fff', isTry || isTry2 ? '#ffd92e' : '#2563eb', pop((t - S.rule.start + .1) / .3) * (isTry || isTry2 ? 1 + .03 * Math.sin(t * 6) : 1));
  if (t > S.rule.start && t < S.try.start - .3) { const a = at('rule', .4), b = at('rule', .62); label('14 video clips', W / 2, 400, 54, '#0b1b33', '#fff', pop((t - a) / .3)); label('up to 5 points per hazard', W / 2, 510, 54, '#fff', '#12a150', pop((t - b) / .3)); }
  for (const [a, b, nme] of [[A0, Aend, 'CLIP 1'], [B0, Bend, 'CLIP 2']]) if (t > a && t < b) { const u = (t - a) / (b - a); rr(140, 372, 800, 20, 10, 'rgba(8,16,30,.55)'); rr(140, 372, Math.max(20, 800 * u), 20, 10, '#ffd92e'); label(nme, W / 2, 440, 34, '#fff', 'rgba(8,16,30,.8)'); }
  if (rep) { if (t < S.score.start) label('◀◀  REPLAY', W / 2, 385, 40, '#fff', '#0b1b33', .9 + .1 * Math.sin(t * 5)); }
  if (k === 'A' && rep) { const bp = [hx(c), .85, HZ + hz(c)]; if (t > S.parked.start && t < S.develop.start) { ring(bp, 1.9, '#ffd92e', t, (t - S.parked.start) / .3); pin('PARKED · NOT YET', [bp[0], 2.4, bp[2]], '#0b1b33', '#ffd92e', pop((t - at('parked', .3)) / .3), 44); } if (t > S.develop.start && t < S.warn.start) { ring(bp, 1.9, '#ff3b3b', t, c > SIG ? 1 : 0); if (t < S.score.start) pin('DEVELOPING HAZARD', [bp[0], 2.4, bp[2]], '#fff', '#e11d2e', pop((t - at('develop', .22)) / .3), 44); const q = proj(...bp); tap(q[0], q[1], t - window.signals.tapA); if (t < S.score.start) flag(W / 2, 1290, pop((t - window.signals.tapA) / .25) * 1.3); } }
  if (t > S.score.start && t < S.warn.start) { const cur = clamp((t - S.score.start - .2) / 1.4) * 5; ['#12a150', '#5cbf3a', '#ffc31f', '#ff8a3d', '#e1532e'].forEach((col, i) => { const a = pop((t - S.score.start - i * .08) / .3); if (a <= 0) return; g.save(); g.translate(172 + i * 184, 430); const on = i === 0 && t > at('score', .5); g.scale(a * (on ? 1.18 : 1), a * (on ? 1.18 : 1)); g.globalAlpha = t > at('score', .5) && i ? .55 : 1; g.shadowColor = 'rgba(0,0,0,.35)'; g.shadowBlur = 18; rr(-80, -80, 160, 160, 30, col); g.shadowColor = 'transparent'; g.font = F(100, 900); g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#fff'; g.fillText(5 - i, 0, 6); g.restore(); }); label('EARLY', 172, 585, 38, '#fff', '#12a150', pop((t - S.score.start - .3) / .3)); label('LATE', 908, 585, 38, '#fff', '#e1532e', pop((t - S.score.start - .6) / .3)); }
  if (t > S.warn.start && t < S.two.start - .3) { g.fillStyle = `rgba(8,16,30,${.5 * ease((t - S.warn.start) / .3)})`; g.fillRect(0, 0, W, H); label('HAZARD PERCEPTION', W / 2, 280, 50, '#fff', '#2563eb'); for (let i = 0; i < 18; i++) flag(170 + (i % 6) * 150, 440 + Math.floor(i / 6) * 135, pop((t - window.signals.flags - i * .11) / .16)); big('0', 1060, 420, '#ff4040', pop((t - at('warn', .72)) / .3)); }
  if (k === 'B' && rep) { const bp = [ball.position.x, ball.position.y, BZ - 4]; ring(bp, .75, '#ff3b3b', t, c > BALL + .3 ? 1 : 0); if (kx > -5) ring([kx, .75, BZ - 4], 1.05, '#ff3b3b', t, (kx + 5)); const q = proj(...bp); tap(q[0], q[1], t - window.signals.tapB); flag(W / 2, 1290, pop((t - window.signals.tapB) / .25) * 1.3); pin('DEVELOPING HAZARD', [-2.4, 3.6, BZ - 4], '#fff', '#e11d2e', pop((t - at('ball', .3)) / .3), 44); }
  if (t > S.pass.start && t < S.cta.start - .1) { const a = pop((t - S.pass.start) / .3); label('HAZARD PERCEPTION PASS MARK', W / 2, 280, 44, '#fff', '#2563eb', a); big('44 / 75', 450, 190, '#ffd92e', pop((t - at('pass', .35)) / .3)); }
  if (t > S.cta.start - .1) { label('DID YOU CATCH BOTH?', W / 2, 290, 58, '#0b1b33', '#ffd92e', pop((t - S.cta.start) / .3)); [['2 / 2  Sharp eyes!', '#12a150'], ['1 / 2  Nearly there', '#ff8a3d'], ['0 / 2  Watch again', '#d3202b']].forEach(([x, col], i) => label(x, W / 2, 420 + i * 108, 48, '#fff', col, pop((t - S.cta.start - .4 - i * .2) / .3))); }
  if (t > S.rule.start && t < S.try.start - .3 || t > S.score.start && t < S.two.start - .3 || t > S.pass.start && t < S.cta.start) note(t > S.pass.start ? 'gov.uk/theory-test · you must also pass the multiple-choice part' : 'Source: gov.uk/theory-test · these are original practice clips');
  for (const x of [Aend, S.two.start - .3, Bend]) { const f = 1 - Math.abs(t - x) / .16; if (f > 0) { g.fillStyle = `rgba(255,255,255,${f * .85})`; g.fillRect(0, 0, W, H); } }
  caption(t, CAP); return true;
};
window.ready = document.fonts.ready.then(() => { window.draw(0); return true; });
