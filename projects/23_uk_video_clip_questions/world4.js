// Clip 4: a level crossing with two trains and a queue on the far side.
import { stage } from '../22_uk_road_signs_2/stage2.js';
import { rail } from '../22_uk_road_signs_2/acts2.js';
import { L, R, lerp, orb, tags, go } from './ui.js';
export function world() {
  const [st, s] = stage(40), X = 100; rail(s, X, { two: 1, bar: 8, off: 19 });
  for (const x of [-5.3, 5.3]) s.flash(x, X - 4.6, 6.6, 19, { amber: [4, 6.6] });
  const me = s.act('me', go(L, [[-3, -24], [0, 10], [4, 52], [6, 71], [7.6, 84.5], [8.6, 90], [9.2, 91], [27, 91.2], [28.4, 97], [30, 110]])), C = ['#d8232f', '#8a4fbf', '#e9edf1', '#1fa36b'];
  C.forEach((color, i) => s.act('car', go(L, [[-3, 113.8 + i * 6], [24.4 - i * .5, 113.8 + i * 6], [26, 119 + i * 7], [30, 150 + i * 9]]), { color })); s.act('van', go(L, [[-3, -44], [8, 72], [10, 83.4], [28, 83.6], [30, 91]]), {});
  s.act('car', go(R, [[-3, 74], [3, 18], [9, -50]]), { color: '#2f7de0' }); s.act('car', go(R, [[-3, 210], [6, 138], [9.4, 118.6], [20, 118.3], [22, 108], [25, 78], [30, 10]]), { color: '#f0b429' });
  const tr = (f, x0, v, a) => s.act('train', [[-9, x0 + v * (-9 - a), f], [31, x0 + v * (31 - a), f]], { y: .1 }), t1 = tr(X, -36, 28, 9.4), t2 = tr(X + 4.6, 42, -28, 14.6);
  const far = orb(-.4, 1.4, 97, 27, 20, 16);
  const ans = [
    { t: [[0, 3.6], [.55, 9], [1, 10.4]], cam: (c, u) => orb(-1.4, 1.2, lerp(86, 92, u), lerp(30, 21, u), 21, 18), draw: tags([['Amber: get ready to stop', [-5.3, 4, 95.4], 0, .3, 'y', 60, -30], ['Behind the white line', me, .42, 1, 'g', 60, -10]]) },
    { t: [[0, 13], [.55, 16.4], [1, 18.8]], cam: () => far, draw: tags([['One has gone', [8, 3.6, X], 0, .28, 'y'], ['Another train!', [2, 5, X + 4.6], .36, .8, 'r', 0, -30], ['Keep waiting', me, .1, 1, 'g', 0, 40]]) },
    { t: [[0, 21], [.45, 25], [1, 30]], cam: () => orb(-1, .8, 101, 31, 30, 22), draw: tags([['No room yet', [L, 2.2, 113.4], 0, .42, 'r'], ['Now there is room', [L, .3, 113], .56, 1, 'g']]) }];
  return { st, me, ans, look: { 0: [-4.4, 2.6, 95.4, 24] }, intro: { s: 9.5, f: 6, d: 25, az: 14 }, end: { s: 13, at: [-.4, 1.2, 98], d: 32, az: -14 } };
}
