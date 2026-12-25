// Clip 3: a school road. Flashing ambers, a school crossing patrol, zigzag markings.
import { mat, stage, signMat, say, face, K, ease, lampGlow } from '../22_uk_road_signs_2/stage2.js';
import * as M from '../22_uk_road_signs_2/models.js';
import { L, R, lerp, orb, tags, go } from './ui.js';
export function world() {
  const [st, s] = stage(40), yel = '#ffd21a', Z = 122, PF = 94; s.street({ clear: [78, 160] });
  s.b(13, 6, 34, mat('#a8553f'), -19, 3, 128); s.b(13.8, .5, 34.8, mat('#5d6a75'), -19, 6.2, 128); for (let i = 0; i < 8; i++) for (const y of [1.8, 4.4]) s.b(.1, 1.4, 2, K.glass, -12.45, y, 114 + i * 4); s.card(-12.4, 5.5, 128, 9, 1, [[-99, face('#1f6fd1', say(['OAKFIELD SCHOOL', .55, .72, '#fff']))]], { yaw: -90 }); for (let f = 106; f < 152; f += 2) s.b(.08, 1.1, .08, '#2d5fa8', -7.4, .7, f); s.b(.08, .08, 46, '#2d5fa8', -7.4, 1.2, 129);
  s.zigzag(-3, Z - 14.5, Z - 6, yel, .5); s.zigzag(-3, Z + 6, Z + 14.5, yel, .5); s.words('SCHOOL KEEP CLEAR', -3, Z, 11.6, 1, yel, { yaw: 90 }); s.slab(-2.35, Z, .13, 29, .088, mat(yel)); s.card(-4.6, 2.5, Z - 9, 1.6, 1.5, [[-99, face('#ffd21a', say(['NO STOPPING', .24, .15], ['ON ZIGZAGS', .44, .15], ['Mon - Fri', .66, .14], ['8 am - 5 pm', .84, .14]))]], { dark: 1 }); s.b(.1, 2, .1, K.grey, -4.6, 1, Z - 9);
  s.post('545', -5.2, 60, { h: 1.7, y: 3.3 }); s.b(1.7, .55, .2, K.black, -5.2, 1.95, 60); for (const k of [0, 1]) { const x = -5.7 + k, m = s.basic('#4a3a1a'), d = s.pool(x, 60, .2, .2, m, 1.95); d.rotation.x = Math.PI / 2; d.position.z = -59.85; const h = lampGlow(s.G, '#ffa21a', x, 1.95, -59.7, 1.6); s.tick(g => { const on = ((g + 20) * 1.1 + k * .5) % 1 < .5; m.color.set(on ? '#ffb01f' : '#4a3a1a'); h.visible = on; }); }
  const me = s.act('me', go(L, [[-3, -20], [0, 10], [3.4, 44], [6, 64], [8, 79], [9.4, 85.6], [10, 86.3], [14.8, 86.4], [16.4, 92], [18.4, 104], [20, 114.5], [21, 119.5, -1.2], [22, 124.5, .5], [24, 138, .7], [25.6, 152, L], [30, 196, L]]), { sig: [['r', 20, 21.8]] });
  const pat = s.mob(M.guard({ hat: 'cap', board: signMat('patrol'), pole: 1, r: .5 }), [[-3, -4.8, PF], [6.4, -4.8, PF], [8.4, -.6, PF], [14, -.5, PF], [16, -4.8, PF], [30, -4.8, PF]], { yaw: 180 });
  const kid = (x, f, c, d = 0) => s.act('child', [[-3, x, f], [9 + d, x, f], [13.8 + d, x + 9.6, f], [18, x + 14, f + 6], [30, x + 14, f + 20]], { top: c }); kid(-5.2, PF + 2.6, '#ff8a1f'); kid(-6, PF + 3.2, '#2f7de0', .3); kid(-6.7, PF + 2.2, '#d6336c', .5); s.act('ped', [[-3, -7.4, PF + 3.6], [9.4, -7.4, PF + 3.6], [14.4, 4.9, PF + 3.6], [30, 5.4, PF + 28]], { top: '#7a6fa3' });
  const park = s.act('car', [[0, -2.75, 133]], { yaw: 0, color: '#d8232f', sig: [['h', -9, 99]] }), hid = s.act('child', [[-3, -4.4, 137], [21.6, -3.6, 137], [22.2, -3.3, 137], [30, -3.5, 137.4]], { top: '#ff8a1f' });
  s.act('car', go(R, [[-3, 190], [6, 116], [8.6, 101.6], [15.6, 101], [18, 86], [30, -40]]), { color: '#2f7de0' }); s.act('ped', [[-3, 5.3, 20], [30, 5.3, 58]], { top: '#1f9e8f' }); s.act('child', [[-3, -5.4, 10], [30, -5.6, 88]], { top: '#1fa36b' });
  const ans = [
    { t: [[0, 1], [.5, 4.4], [1, 7]], cam: c => orb(-2.2, 1.4, me.at(c).f + 10, 23, 15, 16), draw: tags([['Drive very slowly', me, .05, .46, 'g', 60, -10], ['Children ahead', [-5.2, 3.7, 60], .5, 1, 'y', 30, -20]]) },
    { t: [[0, 7.6], [.35, 10], [1, 15]], cam: () => orb(-.6, 1.2, PF - 1, 20, 18, 16), draw: tags([['You MUST stop', me, .05, 1, 'r', 40, 0], ['Wait until all are across', [1.6, 2, PF + 3], .55, 1, 'y', 0, -50]]) },
    { t: [[0, 20.4], [.55, 23], [1, 25.4]], cam: (c, u) => orb(-2.4, .9, lerp(128, 135, u), lerp(24, 17, u), 25, lerp(24, 40, u)), draw: tags([['Not here!', park, .04, .5, 'r'], ['Child hidden by the car', hid, .55, 1, 'y', 0, -30]]) }];
  return { st, me, ans, look: { 0: [-5, 2.8, 60, 23], 1: [-.3, 1.85, PF, 40] }, intro: { s: 11, f: 5, d: 19, az: 14 }, end: { s: 9, at: [-.6, 1, PF], d: 24, az: -20 } };
}
