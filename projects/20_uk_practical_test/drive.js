// drive(): a car that really steers. segs = [[from g, to g, metres (minus = reverse), steering degrees (plus = left), ease in, ease out], ...]
import { THREE, clamp, ease } from '../../tools/drive3d/kit.js';
import { lampGlow } from '../19_uk_theory_quiz/actors.js';
const WB = 2.67, B = 1.333, D = Math.PI / 180, DT = 1 / 60, G0 = -9;
export function drive(s, type, p, segs, o = {}) {
  const a = s.act(type, [[0, p.x, p.f]], { yaw: 0, ...o }), n = a.X.length, st = a.steer = new Float32Array(n), dir = a.dir = new Int8Array(n);
  let y = (p.yaw || 0) * D, rx = p.x + Math.sin(y) * B, rf = p.f - Math.cos(y) * B, d = 0, last = 0;
  const S = segs.map(([g0, g1, m, w = 0, ei = .25, eo = .25]) => { const A = clamp(ei, .0001, .999), O = clamp(eo, .0001, .999), top = 1 / (1 - A / 2 - O / 2); const pos = u => u < A ? top * u * u / (2 * A) : u < 1 - O ? top * (u - A / 2) : 1 - top * (1 - u) ** 2 / (2 * O); return { g0, g1, m, w, pos }; });
  for (let i = 0; i < n; i++) { const g = G0 + i * DT; let k = S.findIndex(q => g < q.g1); let w = last, ds = 0; const prev = k > 0 ? S[k - 1].w : k === 0 ? S[0].w : S[S.length - 1].w;
    if (k >= 0) { const q = S[k]; w = prev + (q.w - prev) * ease((g - q.g0 + .55) / .55); if (g >= q.g0) ds = q.m * (q.pos((g - q.g0) / (q.g1 - q.g0)) - q.pos(clamp((g - DT - q.g0) / (q.g1 - q.g0)))); } else w = prev;
    y += ds * Math.tan(w * D) / WB; rx -= Math.sin(y) * ds; rf += Math.cos(y) * ds; d += ds; last = w;
    a.X[i] = rx - Math.sin(y) * B; a.Z[i] = rf + Math.cos(y) * B; a.Y[i] = y; a.D[i] = d; a.V[i] = Math.abs(ds) / DT; st[i] = w; dir[i] = ds < -1e-6 ? -1 : ds > 1e-6 ? 1 : 0; }
  const R = [-.62, .62].map(x => lampGlow(a.v, '#ffffff', x, .78, 2.3, 1.1)); a.steerAt = g => st[clamp(Math.round((g - G0) / DT), 0, n - 1)]; a.dirAt = g => dir[clamp(Math.round((g - G0) / DT), 0, n - 1)];
  s.tick(g => { const w = a.steerAt(g) * D, r = (o.rev || []).some(([p, q]) => g > p && g < q) || a.dirAt(g) < 0; a.v.wheels.forEach(([q], j) => { if (j % 2 === 0) { q.rotation.order = 'YXZ'; q.rotation.y = w; } }); R.forEach(m => { m.visible = r; }); });
  return a;
}
// moves sideways by dx (plus = right) while driving df metres: two equal arcs. Returns [metres, steering] twice.
export function shift(dx, df) { const L = Math.abs(dx), a = 2 * Math.atan(L / Math.abs(df)), R = Math.abs(df) / (2 * Math.sin(a)), st = Math.atan(WB / R) / D * -Math.sign(dx), m = R * a * Math.sign(df); return [[m, st], [m, -st]]; }
