// Clip 6: heavy rain. Following a lorry, spray, deep water.
import { g } from '../../tools/drive3d/kit.js';
import { stage, mat, clamp, ease, rnd } from '../22_uk_road_signs_2/stage2.js';
import { L, R, lerp, orb, tags, strip, go, proj, tag } from './ui.js';
const drops = Array.from({ length: 80 }, () => [rnd(), rnd(), .6 + rnd() * .8]), glass = Array.from({ length: 46 }, () => [rnd(), rnd(), rnd()]);
export function world() {
  const [st, s] = stage(40); s.country(); s.env('rain'); const wet = mat('#5a6a78', { roughness: .15, metalness: .35 }); for (const [x, f, a, b] of [[-3, 30, .7, 3], [2.8, 48, .8, 4], [-2.9, 88, .6, 4], [2.6, 120, .9, 3]]) s.pool(x, f, a, b, wet, .075); s.pool(-1.9, 168, 2.1, 11, mat('#7e97aa', { roughness: .08, metalness: .4 }), .09);
  const me = s.act('me', go(L, [[-3, -30], [0, 2], [8, 88], [14, 152], [15, 161], [17, 175], [19, 187], [21, 199], [30, 260]]), { beam: () => 24 }), lorry = s.act('lorry', go(L, [[-3, 18], [0, 50], [8, 136], [14, 206], [30, 400]]), { color: '#d97706' });
  s.puff(lorry, -1, .5, 6.4, '#dfe8ee', 16, -9, 40, 1.5); s.puff(lorry, 1, .5, 6.8, '#dfe8ee', 16, -9, 40, 1.5); s.water(me, 14.6, 17.6); s.water(lorry, 12, 13.8);
  const on = s.act('car', go(R, [[-3, 160], [7, 92], [11, 60], [20, -20]]), { color: '#d8232f', beam: () => 24 }), dark = s.act('car', go(R, [[-3, 260], [10.6, 128], [20, 40], [26, -20]]), { color: '#7e8b96' }); s.act('van', go(R, [[-3, 360], [13, 196], [17.4, 134], [30, -40]]), {});
  st.clouds.forEach(o => { o.visible = false; }); for (const a of [me, on]) a.beams.forEach(b => b.material.color.set('#38372f'));
  const ans = [
    { t: [[0, 1.6], [1, 6.6]], cam: c => orb(-1.6, .6, me.at(c).f + 18, 40, 26, -22), draw(c, u) { const a = me.at(c).f + 2.3, b = lorry.at(c).f - 5.6; strip(-3.5, -.3, a, a + (b - a) / 2, '#ffd92e', .55); if (u > .3) strip(-3.5, -.3, a + (b - a) / 2, a + (b - a) * (.5 + .5 * ease((u - .3) / .12)), '#2dff9a', .6); tags([['Dry road', [L, .2, a + (b - a) * .25], .05, 1, 'y', -170, 40], ['Wet road: double it', [L, .2, a + (b - a) * .75], .42, 1, 'g', 190, 30]])(c, u); } },
    { t: [[0, 6.6], [1, 11.4]], cam: c => orb(-.4, .8, me.at(c).f + 14, 27, 13, -8), draw: tags([['Headlights on: seen early', on, .02, .34, 'g', 0, -10], ['No lights: hard to see', dark, .42, 1, 'r', 0, -10]]) },
    { t: [[0, 13.4], [.5, 16], [1, 19.6]], cam: c => orb(-1.4, .5, me.at(c).f + 2, 16, 20, 34), draw: tags([['Tyres lose their grip', me, .06, .42, 'r', 0, -20], ['Off the accelerator', me, .48, 1, 'g', 0, -20]]) }];
  return { st, me, ans, look: {}, intro: { s: 2, f: 9, d: 26 }, end: { s: 12 },
    sky2d(c, t, B, out) { const [x, y, w, h] = B, m = out ? .1 : .16 + .26 * ease((c - 6) / 2) * (1 - ease((c - 12.4) / 2)); g.fillStyle = `rgba(206,218,226,${m})`; g.fillRect(...B); g.strokeStyle = 'rgba(232,242,250,.5)'; g.lineWidth = 3.5; g.lineCap = 'round'; for (const [a, b, q] of drops) { const Y = y + ((b + (t + 20) * 1.3 * q) % 1) * (h + 80) - 50, X = x + a * (w + 160) - (Y - y) * .12; g.beginPath(); g.moveTo(X, Y); g.lineTo(X - 6, Y + 40 * q); g.stroke(); }
      if (out) return; const k = ((t * .75) % 1), up = k < .5 ? k * 2 : 2 - k * 2; g.fillStyle = 'rgba(240,248,255,.42)'; for (const [a, b, q] of glass) { const life = (t * .75 + a) % 1; g.beginPath(); g.ellipse(x + a * w, y + b * h * .92, 3 + 5 * q, 4 + 7 * q, 0, 0, 7); if (life > .3) g.fill(); }
      if (c > 14.6 && c < 17.4) { const z = Math.min(ease((c - 14.6) / .3), 1 - ease((c - 16.6) / .8)); g.fillStyle = `rgba(214,232,242,${.75 * z})`; for (let i = 0; i < 26; i++) { const p = (c * 1.9 + glass[i][0]) % 1, side = i % 2 ? 1 : -1; g.beginPath(); g.ellipse(x + w / 2 + side * w * (.3 + .28 * p + .1 * glass[i][1]), y + h - h * .5 * 4 * p * (1 - p) * (.5 + glass[i][2]), 12 + 16 * glass[i][2], 12 + 12 * glass[i][1], 0, 0, 7); g.fill(); } }
      g.strokeStyle = '#1b1e23'; g.lineWidth = 11; for (const px of [.18, .62]) { const a = -Math.PI + .12 + up * 1.75, r = Math.min(w * .44, h * .85); g.beginPath(); g.moveTo(x + w * px, y + h + 6); g.lineTo(x + w * px + Math.cos(a) * r, y + h + 6 + Math.sin(a) * r); g.stroke(); } } };
}
