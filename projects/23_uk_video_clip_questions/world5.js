// Clip 5: a dark country road. Dipped lights, a dazzling car, a walker in dark clothes.
import { g as G2 } from '../../tools/drive3d/kit.js';
import { stage, clamp, ease } from '../22_uk_road_signs_2/stage2.js';
import { L, R, lerp, orb, proj, tags, strip, tag, go } from './ui.js';
export function world() {
  const [st, s] = stage(40); s.country(); s.env('night'); const dip = c => lerp(62, 26, ease((c - 2.9) / .4));
  const me = s.act('me', go(L, [[-3, -36], [0, 0], [8, 100], [9.6, 116], [11.5, 129], [12.6, 135], [15, 158], [17, 176], [18.6, 187], [19.6, 192], [20.6, 197, -1], [22, 206, .5], [24, 220, .5], [26, 238, L], [30, 285, L]]), { beam: dip });
  const c1 = s.act('car', go(R, [[-3, 172], [5.6, 72], [10, 20], [16, -50]]), { color: '#d8232f', beam: () => 26 }), c2 = s.act('car', go(R, [[-3, 330], [11.8, 132], [18, 48], [26, -60]]), { color: '#e9edf1', beam: () => 60 });
  const walk = s.act('ped', go(-3, [[-3, 227], [20, 205.6], [30, 196]]), { top: '#20262e', leg: '#1b2028', hair: '#111' });
  st.clouds.forEach(o => { o.visible = false; }); for (const a of [me, c1, c2]) a.beams.forEach(b => b.material.color.set(a === me ? '#77715f' : '#a39d8c'));
  const ans = [
    { t: [[0, 1.4], [.5, 4], [1, 6.6]], cam: c => orb(-.2, .6, me.at(c).f + 8, 30, 24, -12), draw: tags([['Main beam', me, 0, .24, 'y', 40, -10], ['Dipped', me, .34, .75, 'g', 40, -10], ['Not dazzled', c1, .34, .62, 'w', 60, 0]]) },
    { t: [[0, 8.6], [.5, 10.8], [1, 13.2]], cam: c => orb(-.2, .7, me.at(c).f + 7, 24, 20, -14), draw: tags([['Slow down', me, .05, .55, 'g', 0, 0], ['Stop if you need to', me, .58, 1, 'y', 20, 0]]) },
    { t: [[0, 16], [.55, 19.4], [1, 23]], cam: c => orb(-1, .6, Math.min(me.at(c).f + 9, 204), 23, 27, 18), draw(c, u) { const f = me.at(c).f + 2.4; if (u < .8) strip(-3.6, -.2, f, Math.min(f + 26, 203), '#2dff9a', .28); tags([['Stop within this space', [L, .2, me.at(c).f + 8], .06, .5, 'g', 60, 50], ['Walker in dark clothes', walk, .3, 1, 'y', 0, -10]])(c, u); } }];
  return { st, me, ans, look: { 2: [-2.6, 1.2, 205, 26] }, intro: { s: 1.6, f: 9, d: 26, el: 21 }, end: { s: 14 },
    sky2d(c, t, B, out) { if (out) return; const q = c2.at(c), d = q.f - me.at(c).f; if (d < 3 || d > 90) return; const k = clamp((90 - d) / 45) * clamp((d - 3) / 6), p = proj(q.x, .9, q.f), r = 130 + 620 * k * k, z = G2.createRadialGradient(p[0], p[1], 0, p[0], p[1], r); z.addColorStop(0, `rgba(255,255,245,${.95 * k})`); z.addColorStop(.25, `rgba(255,250,225,${.6 * k})`); z.addColorStop(1, 'rgba(255,245,210,0)'); G2.fillStyle = z; G2.fillRect(...B); } };
}
