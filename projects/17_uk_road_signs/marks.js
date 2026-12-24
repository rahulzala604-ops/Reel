// Road markings drawn on the road surface. Shapes follow gov.uk "Road markings" (Highway Code); lines are a little wider than real so they read on a phone.
// Units are metres: x = across the road (0 = centre, left lane is negative), f = forward distance from the middle of the 30 m piece.
import { THREE, mat, add, box, person, flat } from '../../tools/drive3d/kit.js';
const P = 90, RW = 10.9, L = 30, W = '#f6f6f2', Y = '#ffd21a';
export const focus = { giveway: [-1.9, -1.7, 1.08], solid: [-1.2, 0, 1], broken: [-1.2, 0, 1], hazard: [-1.2, -6, 1.1], chevron: [0, 0, 1.2], box: [0, .4, 1.35], yellow: [-3.4, 0, 1], zigzag: [-.9, -1.4, 1.3] }; // x, f, camera distance
export const junction = { giveway: [2.2, 10.2], box: [-4, 4] }; // side road from f0 to f1
const withCar = { solid: 1, broken: 1, hazard: 1, chevron: 1 };
export const carAt = (m, d) => m === 'hazard' ? 9.4 - d * 1.35 : withCar[m] ? 3.6 - d * .75 : null; // z offset of the learner car, null = hidden
export function marking(name, z, scene) {
  const c = document.createElement('canvas'); c.width = RW * P; c.height = L * P; const g = c.getContext('2d'); g.fillStyle = '#4a4f57'; g.fillRect(0, 0, c.width, c.height);
  const X = x => (x + RW / 2) * P, F = f => (L / 2 - f) * P, rect = (x, f, w, h, col = W) => { g.fillStyle = col; g.fillRect(X(x - w / 2), F(f + h / 2), w * P, h * P); }; // centred
  const poly = (pts, col, w) => { g.strokeStyle = col; g.lineWidth = w * P; g.lineJoin = 'miter'; g.lineCap = 'butt'; g.beginPath(); pts.forEach(([x, f], i) => g[i ? 'lineTo' : 'moveTo'](X(x), F(f))); g.stroke(); };
  const dash = (x, a, b, on, off, w = .16, ph = 0) => { for (let f = a + ph; f < b - .01; f += on + off) { const e = Math.min(b, f + on); rect(x, (f + e) / 2, w, e - f); } };
  const j = junction[name], extra = [];
  if (name === 'giveway') { dash(0, -15, 1, 2, 1.2); dash(0, 11.4, 15, 2, 1.2); for (const [s, f] of [[-1, .5], [1, 11.35]]) for (const k of [0, .55]) for (let x = .25; x < 5.2; x += .95) rect(s * (x + .3), f + k, .62, .24);
    g.fillStyle = W; const tri = (y0, h, w) => { g.beginPath(); g.moveTo(X(-2.7 - w), F(y0 + h)); g.lineTo(X(-2.7 + w), F(y0 + h)); g.lineTo(X(-2.7), F(y0)); g.closePath(); }; tri(-5.4, 4.2, .72); g.fill(); g.fillStyle = '#4a4f57'; tri(-4.2, 2.35, .4); g.fill(); }
  else if (name === 'solid') { rect(-.2, 0, .2, 30); rect(.2, 0, .2, 30); }
  else if (name === 'broken') { dash(-.2, -15, 15, 1, 2, .2, .5); rect(.2, 0, .2, 30); }
  else if (name === 'hazard') { dash(0, -15, -3, 1.3, 2.7, .18); dash(0, -3, 15, 4.4, 1.6, .18, .3); }
  else if (name === 'chevron') { const hw = f => Math.max(.05, 1.45 - Math.max(0, Math.abs(f) - 8) * .24); for (const s of [-1, 1]) poly(Array.from({ length: 31 }, (_, i) => [s * hw(i - 15), i - 15]), W, .2); g.save(); g.beginPath(); for (let i = 0; i <= 30; i++) g[i ? 'lineTo' : 'moveTo'](X(-hw(i - 15)), F(i - 15)); for (let i = 30; i >= 0; i--) g.lineTo(X(hw(i - 15)), F(i - 15)); g.clip(); for (let f = -15; f < 15; f += 2.1) poly([[-1.6, f + 0], [0, f + 1.6], [1.6, f]], W, .5); g.restore(); }
  else if (name === 'box') { dash(0, -15, -5, 2, 4, .16, 2); dash(0, 5, 15, 2, 4, .16, 2); const a = 4.9, b = 3.8; g.save(); g.beginPath(); g.rect(X(-a), F(b), 2 * a * P, 2 * b * P); g.clip(); for (let k = -14; k < 14; k += 1.75) { poly([[k - 8, -8], [k + 8, 8]], Y, .16); poly([[k - 8, 8], [k + 8, -8]], Y, .16); } g.restore(); poly([[-a, -b], [a, -b], [a, b], [-a, b], [-a, -b], [a, -b]], Y, .2); rect(-2.55, -5, 4.7, .24); rect(2.55, 5, 4.7, .24); }
  else if (name === 'yellow') { dash(0, -15, 15, 2, 4, .16, 2); for (const x of [-5.05, -4.68]) rect(x, 0, .18, 30, Y); for (const x of [5.05, 4.68]) rect(x, 0, .18, 30, Y); }
  else if (name === 'zigzag') { const z0 = 1.6, zz = (x, a, b, w) => { const pts = [], n = Math.round(Math.abs(b - a) / 1.4); for (let i = 0; i <= n; i++) pts.push([x + (i % 2 ? w : -w), a + (b - a) * i / n]); poly(pts, W, .15); }; for (const x of [-4.95, 0, 4.95]) { zz(x, z0 - 1.2, -13.5, .27); zz(x, z0 + 4.2, 15, .27); }
    rect(0, z0 + 1.5, 10.6, 3, '#2d3136'); for (let x = -4.7; x < 5; x += 1.34) rect(x + .3, z0 + 1.5, .67, 3); for (const [s, f] of [[-1, z0 - .7], [1, z0 + 3.7]]) for (let x = .3; x < 5; x += .95) rect(s * (x + .25), f, .5, .16);
    for (const s of [-1, 1]) { const p = new THREE.Group(); p.position.set(s * 6.2, 0, z - z0 + (s < 0 ? .4 : -3.4)); scene.add(p); for (let i = 0; i < 7; i++) add(new THREE.CylinderGeometry(.1, .1, .42, 14), mat(i % 2 ? '#f4f5f3' : '#1b1e22'), 0, .3 + i * .42, 0, p); add(new THREE.SphereGeometry(.26, 20, 16), mat('#ff9a1a', { emissive: '#ff8a00', emissiveIntensity: .5 }), 0, 3.35, 0, p); }
    const w = person('#d6336c'); w.rotation.y = -Math.PI / 2; extra.push(t => { const u = (t * 1.25) % 13 - 6.5; w.position.set(u, .08, z - z0 - 1.5); w.walk(t * 7); }); }
  const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 16; const m = flat(new THREE.PlaneGeometry(RW, L), new THREE.MeshStandardMaterial({ map: tx, roughness: .95 }), .075); m.position.set(0, .075, z);
  if (j) for (const s of [-1, 1]) { const w = j[1] - j[0], o = flat(new THREE.PlaneGeometry(60, w), mat('#4a4f57', { roughness: .95 }), .18); o.position.set(s * (RW / 2 + 30), .18, z - (j[0] + j[1]) / 2); for (let x = 7; x < 50; x += 6) add(box(2, .01, .16), mat(W), s * x, .19, z - (j[0] + j[1]) / 2, scene, false); }
  return t => extra.forEach(f => f(t)); }
