// Clip 7: a bus that pulls out, a bus at a stop with people around it, a bus lane.
import { stage } from '../22_uk_road_signs_2/stage2.js';
import { wide, bus } from '../22_uk_road_signs_2/places.js';
import { L, R, lerp, orb, tags, go } from './ui.js';
export function world() {
  const [st, s] = stage(40), N = -5.5; wide(s, { lane: [152, 260], taper: 1, red: 1, words: [162, 196], dash: [[-50, 132]] }); s.busstop(-7.8, 55); s.busstop(-7.8, 110); s.post('bustimes', -8.6, 146, { h: 3, y: 3.4 }); for (const f of [52, 106]) { s.b(1.4, .1, 4, '#2b3b4c', -9.3, 2.7, f); s.b(.08, 2.4, 4, s.K.glass, -9.9, 1.4, f); }
  const me = s.act('me', go(L, [[-3, -26], [0, 2], [3, 24], [4.6, 33], [6.2, 39], [8, 49], [10, 67], [11.6, 82], [13, 91], [14.2, 96], [15, 97], [17.8, 97.2], [19, 103], [20.6, 116], [22, 129], [25, 158], [30, 212]])), b1 = bus(s, [[-3, N, 50], [4.4, N, 50], [5.6, -4.4, 53], [7, L, 62], [9, L, 80], [12, L, 118], [16, L, 170], [22, L, 250], [30, L, 360]], { sig: [['r', 1.6, 6.8]] });
  const b2 = bus(s, [[-3, N, 106], [18, N, 106], [30, N, 106]], { color: '#1f6fd1', sig: [['h', -9, 99]] }); bus(s, [[-3, N, -10], [18, N, 60], [22, N, 86], [25, N, 98]].slice(0, 0).concat([[-3, N, 170], [30, N, 420]]), { color: '#c0262d' });
  const kid = s.act('child', [[-3, -8, 112.6], [10, -8, 112.6], [12.6, -5, 112.8], [13.6, -3.7, 112.8], [15, -3.5, 112.8], [17.4, 2, 112.8], [18.8, 5, 112.8], [30, 6, 130]], { top: '#ff8a1f' }), mum = s.act('ped', [[-3, -8.4, 113.6], [10.4, -8.4, 113.6], [13, -5.4, 113.8], [15, -4.2, 113.8], [17.6, 2, 113.8], [19, 5, 113.8], [30, 6.4, 132]], { top: '#d6336c' });
  for (const [x, a, b, c] of [[-8.4, 100, 98, '#1f9e8f'], [-7.4, 109, 104, '#7a6fa3'], [-8.6, 60, 90, '#3f7ad6']]) s.act('ped', [[-3, x, a], [30, x, b]], { top: c });
  s.act('car', go(R, [[-3, 90], [3, 40], [10, -20]]), { color: '#d8232f' }); s.act('car', go(R, [[-3, 210], [9, 140], [13.6, 120], [18.6, 119.6], [21, 104], [30, 20]]), { color: '#8a4fbf' });
  const ans = [
    { t: [[0, 1.6], [.6, 6], [1, 8.4]], cam: c => orb(-3.2, 1.2, me.at(c).f + 8, 28, 27, 14), draw: tags([['Signal: pulling out', b1, .02, .42, 'y', 0, 60], ['Give priority', me, .34, 1, 'g', 60, 0]]) },
    { t: [[0, 11], [.5, 13.6], [1, 17]], cam: () => orb(-3, 1, 107, 23, 31, 20), draw: tags([['Slow, ready to stop', me, .05, 1, 'g', 60, 0], ['Hidden by the bus', kid, .32, 1, 'r', 130, -40]]) },
    { t: [[0, 20.4], [1, 25.4]], cam: c => orb(-3.4, 1.2, me.at(c).f + 11, 30, 27, 12), draw: tags([['Mon - Fri, 7 am - 7 pm', [-8.6, 5, 146], 0, .46, 'b', 150, 0], ['Buses only now', [N, .3, 172], .5, 1, 'r', -40, 0], ['You stay here', me, .08, .46, 'g', 90, 0]]) }];
  return { st, me, ans, look: { 1: [-4, 1.8, 108, 30], 2: [-7.6, 3.2, 146, 20] }, intro: { s: 1, x: -1.4, f: 10, d: 27, az: 8 }, end: { s: 20 } };
}
