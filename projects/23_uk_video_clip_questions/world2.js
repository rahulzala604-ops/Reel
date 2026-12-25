// Clip 2: motorway. A lorry to overtake, then a gantry with a red X and 50 limits.
import { rnd, tree, stage, face } from '../22_uk_road_signs_2/stage2.js';
import * as M from '../22_uk_road_signs_2/models.js';
import { lerp, orb, tags, go } from './ui.js';
export function world() {
  const [st, s] = stage(40), G = 150, X1 = -3.7; s.mway(); for (let f = 300; f < 440; f += 13) { tree(-21 - rnd() * 14, -f, 1 + rnd() * .6, s.G); tree(29 + rnd() * 14, -f, 1 + rnd() * .6, s.G); }
  const cross = face('#101215', (c, w, h) => { c.strokeStyle = '#ff2a1a'; c.lineWidth = w * .15; c.lineCap = 'round'; c.beginPath(); c.moveTo(w * .22, h * .22); c.lineTo(w * .78, h * .78); c.moveTo(w * .78, h * .22); c.lineTo(w * .22, h * .78); c.stroke(); }), fifty = s.limit('50');
  s.gantry(G, [[X1, [[-99, cross]], 2.9, 2.9], [0, [[-99, fifty]], 2.9, 2.9], [3.7, [[-99, fifty]], 2.9, 2.9]]);
  const me = s.act('me', [[-3, X1, -131], [0, X1, -80], [.8, X1, -66.4], [2.6, 0, -35.8], [7.8, 0, 52.6], [9.6, X1, 83.2], [11.4, X1, 113.8], [12.9, 0, 138], [15, 0, 169], [21, 0, 253], [30, 0, 379]], { sig: [['r', -.2, 2.4], ['l', 6.9, 9.4], ['r', 10.6, 12.8]] });
  const lorry = s.act('lorry', go(X1, [[-3, -78], [6, 21], [11, 74], [14, 96, X1], [16.4, 118, 0], [20, 152, 0], [30, 250, 0]]), { color: '#1f8a5b', sig: [['r', 12.6, 16.2]] });
  s.act('car', go(3.7, [[-3, -150], [30, 540]]), { color: '#d8232f' }); s.act('car', go(3.7, [[-3, -230], [30, 440]]), { color: '#2f7de0' }); s.act('car', go(0, [[-3, 40], [14, 262], [30, 500]]), { color: '#e9edf1' }); s.act('van', go(0, [[-3, 90], [9, 230], [13, 275], [30, 520]]));
  const stop = s.act('car', [[0, X1, 222]], { yaw: 0, color: '#8a4fbf', sig: [['h', -9, 99]] }); s.put(M.beaconVan(), X1, 204, 0); for (let i = 0; i < 6; i++) s.cone(X1 - 1.5 + i * .55, 186 + i * 2.6);
  for (let i = 0; i < 12; i++) s.act(i % 4 === 3 ? 'lorry' : 'car', go([11.3, 15, 19][i % 3], [[-3, 60 + i * 62], [30, 60 + i * 62 - 560]]), { color: ['#f0b429', '#3b4754', '#d6336c', '#1f6fd1'][i % 4] });
  const ans = [
    { t: [[0, 3.6], [.45, 7], [1, 11]], cam: (c, u) => { const f = me.at(c).f; return orb(-1.6, 1, f + 1, 27, 29, 17); }, draw: tags([['Overtaking', me, 0, .38, 'y'], ['Back to the left lane', me, .5, 1, 'g']]) },
    { t: [[0, 11.2], [.55, 14], [1, 18.4]], cam: (c, u) => orb(-1.6, lerp(3.4, 1.6, u), lerp(150, 190, u), lerp(38, 34, u), lerp(9, 20, u), -8), draw: tags([['Closed lane', [X1, 8.6, G], 0, .4, 'r', -20, 30], ['Stopped vehicles ahead', [X1, 2.6, 206], .42, 1, 'r', 0, -20], ['Move to an open lane', me, .5, 1, 'g', 70, 0]]) },
    { t: [[0, 11], [1, 14.2]], cam: () => orb(.4, 3.7, 150, 30, 8, 7), draw: tags([['50 mph or less', me, .15, 1, 'y', 60, -10]]) }];
  return { st, me, ans, look: { 1: [X1 + .4, 6.1, G, 17], 2: [1.8, 6.1, G, 17] }, intro: { s: 1, x: 1, az: -24 }, end: { s: 14, d: 30 } };
}
