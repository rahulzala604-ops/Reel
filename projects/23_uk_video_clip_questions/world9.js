// Clip 9: a country road. A horse, a solid white line behind a tractor, a sharp bend.
import { stage, face, white } from '../22_uk_road_signs_2/stage2.js';
import { L, R, lerp, orb, tags, bar, proj, tag, go } from './ui.js';
import { ease, pop } from '../22_uk_road_signs_2/stage2.js';
export function world() {
  const [st, s] = stage(40), X = f => f < 176 ? 0 : f < 214 ? .012 * (f - 176) ** 2 : 17.33 + .912 * (f - 214); s.lane(X, { to: 250, gap: [[132, 150, -1]] }); s.slab(-.24, 118, .13, 84, .088, white); s.spur(141, -1, { w: 6, mark: 0 }); s.post('512', -5.1, 160, { h: 2 });
  for (const f of [188, 193.5, 199, 204.5]) { const x = X(f) - 6.2; s.card(x, 1.35, f + 5, 1.7, 1.5, [[-99, face('#14171b', (c, w, h) => { c.fillStyle = '#fff'; c.beginPath(); c.moveTo(w * .28, h * .08); c.lineTo(w * .55, h * .08); c.lineTo(w * .82, h * .5); c.lineTo(w * .55, h * .92); c.lineTo(w * .28, h * .92); c.lineTo(w * .55, h * .5); c.fill(); })]], { dark: 1, yaw: 12 }); s.b(.1, 1, .1, s.K.grey, x, .4, f + 5.1); }
  const on = (f, off = L) => s.P(f, off), me = s.act('me', [...go(L, [[-3, -20], [0, 5], [2.4, 25], [3.6, 32], [5, 38.4, -.7], [6, 43.4, .9], [8, 55, .9], [9.4, 64.5, 0], [10.6, 74], [12, 85], [14, 99], [16, 111], [17.6, 122], [19.4, 137], [21.4, 151], [23, 159.5]]), [25, ...on(171)], [27, ...on(184)], [28.8, ...on(197)], [30.6, ...on(213)]]);
  const horse = s.act('horse', go(-2.9, [[-3, 35], [0, 40], [30, 92]])), trac = s.act('tractor', [[-3, L, 40], [0, L, 57], [10, L, 98.5], [16.6, L, 130], [18, L, 137.4], [19.4, -5, 141], [22, -14, 142], [30, -40, 142]], { sig: [] });
  s.act('car', go(R, [[-3, 140], [2.8, 40], [9, -66]]), { color: '#d8232f' }); s.act('car', [[-3, ...on(240, R)], [21, ...on(240, R)], [24.6, ...on(205, R)], [26, ...on(190, R)], [27.4, ...on(176, R)], [30, R, 146]], { color: '#2f7de0' }); for (const [f, x] of [[60, 14], [66, 18], [72, 13]]) s.act('horse', [[-3, x, f], [30, x + 1.5, f + 3]], { color: '#d9c7a4' }).v.children.slice(-1);
  const ans = [
    { t: [[0, 3], [.35, 6.2], [.8, 7.4], [1, 9]], cam: (c, u) => orb(-1, 1, (me.at(c).f + horse.at(c).f) / 2 + 1, 17, 26, -10), draw(c, u) { const q = horse.at(c), k = Math.min(pop((u - .34) / .05), 1 - ease((u - .84) / .04)); if (k > .01) { const a = proj(q.x + .45, .3, q.f), b = proj(q.x + 2.45, .3, q.f); bar(a, b, k); tag('at least 2 m', (a[0] + b[0]) / 2, a[1] + 56, 46, 'y', k); } tags([['10 mph at most', me, .04, .32, 'g', 60, 0]])(c, u); } },
    { t: [[0, 10.4], [1, 16.4]], cam: c => orb(-.8, .8, me.at(c).f + 9, 24, 27, 14), draw: tags([['Solid line: do not cross', [-.24, .1, 106], .04, .5, 'r', 190, 20], ['Stay behind', me, .54, 1, 'g', 50, 0]]) },
    { t: [[0, 20.6], [.5, 25], [1, 29.4]], cam: (c, u) => orb(lerp(-1, 4, u), .8, lerp(164, 188, u), lerp(28, 34, u), 30, -10), draw: tags([['Slow down here', me, .03, .42, 'g', 50, 0], ['Hidden from you', [X(206) - 1, 1, 206], .5, .8, 'y', 0, 0]]) }];
  return { st, me, ans, look: { 0: [-2.4, 1.7, 48, 40], 2: [-4.7, 2.8, 160, 24] }, intro: { s: 4.6, f: 5, d: 20, az: -14 }, end: { s: 21.4, d: 30, az: -10 } };
}
