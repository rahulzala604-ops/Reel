// Clip 1: a town road with a cyclist, a zebra crossing and a roundabout with two approach lanes. Times s = seconds in the clip; actors use c = s - S0.
const W = 1080;
import { THREE, clamp, ease, pop, rnd, mat, add, box, white, tree, house, stage, F, K } from '../22_uk_road_signs_2/stage2.js';
import { L, R, lerp, map, orb, proj, tag, bar } from './ui.js';
import { lamp } from '../22_uk_road_signs_2/places.js';
const S0 = 8.5, C = 205, Z = 118;
const D = Math.PI / 180, P = p => p.map(([s, x, f]) => [s - S0, x, f]);
const board = (c, w, h) => { // the direction sign: our own places
  c.fillStyle = '#fff'; c.fillRect(0, 0, w, h); c.strokeStyle = '#111'; c.lineWidth = w * .016; c.beginPath(); c.roundRect(w * .025, w * .025, w * .95, h - w * .05, w * .05); c.stroke();
  const x = w * .5, y = h * .67, r = w * .085; c.lineWidth = w * .05; c.beginPath(); c.moveTo(x, h * .9); c.lineTo(x, y + r); c.moveTo(x, y - r); c.lineTo(x, h * .29); c.stroke(); c.lineWidth = w * .035; c.beginPath(); c.moveTo(x - r, y); c.lineTo(w * .22, y); c.moveTo(x + r, y); c.lineTo(w * .78, y); c.stroke(); c.lineWidth = w * .04; c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke();
  c.fillStyle = '#111'; const t = (a, X, Y, z, al) => { c.font = F(w * z, 800); c.textAlign = al; c.fillText(a, X, Y); }; t('Norbrook', x, h * .17, .135, 'center'); t('Elmford', w * .05, h * .5, .108, 'left'); t('Hillford', w * .955, h * .5, .108, 'right'); };
export function world() {
  const [st, s] = stage(40), G = s.G, M = s.M;
  s.slab(0, 100, 900, 900, 0, M.grass);
  const road = pts => { const q = new THREE.Shape(); pts.forEach(([x, f], i) => q[i ? 'lineTo' : 'moveTo'](x, f)); s.A(new THREE.ShapeGeometry(q).rotateX(-Math.PI / 2), M.tar, 0, .06, 0); };
  road([[-3.8, -60], [3.8, -60], [3.8, 190], [-7.4, 190], [-7.4, 142], [-3.8, 128]]);
  const disc = (r, y, m) => s.A(new THREE.CircleGeometry(r, 72).rotateX(-Math.PI / 2), m, 0, y, C);
  s.slab(0, C + 70, 7.6, 110, .055, M.tar); for (const k of [-1, 1]) { s.slab(k * 70, C, 110, 7.6, .055, M.tar); for (let x = 24; x < 110; x += 6) s.line(k * x, C, 2, .14); } s.dash(0, C + 22, C + 110);
  disc(19.6, .064, M.tar); disc(8.3, .1, white); s.A(new THREE.CylinderGeometry(8, 8.1, .3, 60), M.hills[1], 0, .15, C); tree(0, -C, .9, G); for (const [x, f] of [[-3, 2.6], [3.2, -2], [-2.4, -3]]) s.A(new THREE.IcosahedronGeometry(1, 1), M.hedge, x, .8, C + f, true);
  // give way lines at the four entries, a kerbed island on our side
  for (const q of [0, .5]) { for (let x = -7; x < -.5; x += .95) s.line(x + .3, 185.6 - q, .6, .22); for (let x = .6; x < 3.6; x += .95) s.line(x + .3, C + 19.9 + q, .6, .22); for (let i = 0; i < 4; i++) { s.line(-19.9 - q, C + .7 + i * .95, .22, .6); s.line(19.9 + q, C - .7 - i * .95, .22, .6); } }
  s.b(.9, .2, 9, M.kerb, 0, .1, 178); s.b(.7, 1.1, .3, s.basic('#fff7d0'), 0, .75, 174.2);
  s.dash(0, -45, 103); s.dash(0, 132, 172); for (let f = 143; f < 184; f += 5) s.line(-3.75, f + 1, .14, 2);
  for (const f of [149, 169]) { s.arrow(-5.6, f, 'sl', 1.05); s.arrow(-1.95, f, 'r', 1.05); }
  // pavements
  s.b(2.6, .16, 188, M.kerb, -5.1, .08, 34); s.b(2.6, .16, 236, M.kerb, 5.1, .08, 58); s.b(2.6, .16, 40, M.kerb, -8.7, .08, 160); { const o = s.b(2.6, .16, 15, M.kerb, -6.9, .08, 135); o.rotation.y = Math.atan(3.6 / 14); }
  s.zebra(Z); for (const x of [-3.45, 0, 3.45]) { s.zigzag(x, Z - 13, Z - 3.6, '#f7f7f2', .2); s.zigzag(x, Z + 3.6, Z + 13, '#f7f7f2', .2); }
  for (let i = 0; i < 13; i++) for (const k of [-1, 1]) { const f = i * 13 - 24 + (k > 0 ? 5 : 0); if (f < 128) G.add(house(k * 17, -f, -k * Math.PI / 2, i + (k > 0 ? 2 : 0))); else tree(k * (16 + rnd() * 4), -f, 1, G); }
  for (let f = -14; f < 180; f += 17) for (const k of [-1, 1]) if (Math.abs(f - Z) > 9 && !(k < 0 && f > 118)) tree(k * 8.8, -f, .62 + rnd() * .2, G);
  for (const f of [12, 46, 80]) lamp(s, 6, f + 6, 0); for (let i = 0; i < 26; i++) { const a = i / 26 * 6.283 + .1; if (Math.min(Math.abs(Math.sin(a)), Math.abs(Math.cos(a))) > .3) tree(Math.cos(a) * 33, -C + Math.sin(a) * 33, 1, G); }
  s.card(-11.6, 4.7, 171, 7.4, 5.6, [[-99, board]], { yaw: 6 }); for (const x of [-13.8, -9.4]) s.b(.16, 2.2, .16, K.grey, x, 1.1, 170.7);
  s.sky();
  // the action
  const ring = (a, r) => [r * Math.sin(a * D), C - r * Math.cos(a * D)]; // a = degrees around the island from our entry, clockwise is negative x first
  const me = s.act('me', P([[-3, L, -33], [0, L, 0], [2, L, 22], [3, L, 30.5], [6, L, 47], [6.8, -1.2, 53], [7.6, .3, 61.5], [8.8, .4, 75], [9.6, -1, 84], [10.4, L, 91], [11.6, L, 102], [13, L, 111.6], [13.7, L, 112.6], [16.8, L, 112.6], [17.6, L, 115.6], [18.6, L, 124], [20, L, 132.5], [21.5, L, 140], [23, L, 151], [24.5, L, 166], [25.6, -2.1, 178], [26.3, -4, 185.6], [27.2, ...ring(-50, 12.2)], [28.2, ...ring(-95, 12)], [29.2, ...ring(-140, 12)], [30.1, ...ring(-180, 12.2)], [31, 8.3, C + 9.8], [32, 16.6, C + 5], [33.2, 27, C + 2.2], [35, 46, C + 2], [38, 80, C + 2]]), { sig: [['r', 6.2 - S0, 7.4 - S0], ['r', 21.8 - S0, 29.9 - S0], ['l', 29.9 - S0, 32.8 - S0]] });
  const bike = s.act('bike', P([[-3, -2.9, 13], [0, -2.9, 28], [10, -2.9, 78], [13, -2.9, 92], [15, -2.9, 100], [16.5, -2.9, 105], [18, -2.9, 110], [21, -2.9, 124], [26, -3.4, 150], [30, -5, 168]]), { top: '#e8590c' });
  s.act('car', P([[-3, R, 125], [4.2, R, 38], [9, R, -20]]), { color: '#d8232f' }); s.act('car', P([[-3, R, 146], [5.7, R, 45], [11, R, -20]]), { color: '#2f7de0' });
  s.act('car', P([[-3, R, 172], [8, R, 160], [11, R, 137], [13, R, 125.2], [14, R, 123.4], [19.4, R, 123.4], [21, R, 116], [24, R, 84], [30, R, 10]]), { color: '#8a4fbf' });
  s.act('car', P([[-3, -80, C - 2], [14, -30, C - 2], [16, -22.6, C - 2], [40, -22.4, C - 2]]), { color: '#f4f6f8' });
  const ped = s.act('ped', P([[-3, -9, 113.6], [6, -5.6, 116.6], [9, -4.55, Z], [13.3, -4.5, Z], [14.2, -3.4, Z], [19.2, 4.7, Z], [22, 5.6, Z + 4], [30, 5.6, Z + 16]]), { top: '#d6336c' });
  s.act('ped', P([[-3, 5.4, 20], [30, 5.4, 58]]), { top: '#1f9e8f', hair: '#6b4a2b' }); s.act('ped', P([[-3, -5.3, 74], [30, -5.3, 36]]), { top: '#3f7ad6' });
  const n0 = G.children.length; s.path([[L, 142], [L, 166], [-2.1, 178], [-4, 185.6], ring(-50, 12.2), ring(-95, 12), ring(-140, 12), ring(-180, 12.2), [8.3, C + 9.8], [16.6, C + 5], [27, C + 2.2], [40, C + 2]], '#2dff9a', -99, 99, { w: 1.5, op: .6 });
  const ans = [ // t: [part of the answer time, clip time]
    { t: [[0, 3.4], [.3, 6], [.5, 8.35], [.84, 8.75], [1, 10]], cam: (c, u) => { const q = me.at(c), z = ease((u - .3) / .2); return orb(lerp(1, -1.2, z), .8, lerp(q.f + 7, (q.f + bike.at(c).f) / 2 - .6, z), lerp(23, 10.5, z), lerp(20, 34, z), lerp(-14, -4, z)); },
      draw(c, u) { const q = bike.at(c); if (u < .32) tag('No room to pass', ...proj(R, 2.4, me.at(c).f + 12).slice(0, 2), 46, 'r', pop(u / .05)); if (u > .5 && u < .86) { const k = pop((u - .5) / .06), a = proj(q.x + .38, .3, q.f), b = proj(q.x + .38 + 1.5, .3, q.f); bar(a, b, k); tag('at least 1.5 m', (a[0] + b[0]) / 2, a[1] + 60, 50, 'y', k); } } },
    { t: [[0, 11.6], [.3, 13.2], [.62, 14], [1, 17.2]], cam: () => orb(-1.4, .9, Z - 2.2, 17.5, 24, 22), draw(c, u) { const p = ped.at(c), a = proj(p.x, 2.3, p.f), on = c + S0 > 13.75; tag(on ? 'On the crossing: you MUST give way' : 'Waiting: you SHOULD give way', clamp(a[0], 360, 720), a[1] - 46, 42, on ? 'r' : 'y', pop(u / .05)); } },
    { t: [[0, 20.6], [.2, 22.4], [.42, 25.4], [.75, 30], [1, 33.4]], cam: c => { const q = me.at(c), z = ease((q.f - 156) / 42); return orb(lerp(-2.5, 1, z), 0, lerp(q.f + 5, C - 5, z), lerp(27, 64, z), lerp(34, 50, z), lerp(-8, 0, z), 50); },
      draw(c, u) { const q = me.at(c), a = proj(q.x, 2.2, q.f), s = c + S0; tag(s < 22 ? 'Right-hand lane' : s < 29.9 ? 'Signal right' : 'Signal left', clamp(a[0], 200, W - 200), a[1] - 74, 46, s < 22 ? 'g' : 'y', pop(u / .05)); const h = proj(31, 0, C - 7); tag('Hillford', clamp(h[0], 150, W - 140), h[1], 44, 'w', ease((u - .3) / .06)); } }];
  return { st, S0, me, path: G.children.slice(n0), look: { 2: [-9.6, 4.2, 171, 32] }, ans, end: { s: 24, at: [0, 0, C], d: 62, el: 38, az: 30, turn: 5 } };
}
