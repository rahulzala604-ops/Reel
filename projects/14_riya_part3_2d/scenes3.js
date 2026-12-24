// Part 3 shots. Uses the characters/sets from project 12 and the bride, Maa, ring and mirror pieces from project 13.
const ink = { M: [[[0, 1], [0, 0], [.5, .6], [1, 0], [1, 1]]], A: [[[0, 1], [.5, 0], [1, 1]], [[.2, .62], [.8, .62]]], F: [[[.9, 0], [0, 0], [0, 1]], [[0, .5], [.7, .5]]], K: [[[0, 0], [0, 1]], [[.9, 0], [0, .55], [.95, 1]]], R: [[[0, 1], [0, 0], [.75, .06], [.85, .3], [.6, .5], [0, .52], [.95, 1]]], D: [[[0, 0], [0, 1], [.6, .95], [.95, .5], [.6, .05], [0, 0]]], O: [[[.5, 0], [.05, .3], [.05, .7], [.5, 1], [.95, .7], [.95, .3], [.5, 0]]] };
// finger-writing on fogged glass: strokes appear one after another, then drip
function write(rows, w, h, gap, p, t) {
  const st = []; rows.forEach((row, j) => [...row].forEach((c, i) => { if (ink[c]) ink[c].forEach(s => st.push(s.map(([x, y]) => [(i - row.length / 2) * (w + gap) + gap / 2 + x * w + 5 * S(i * 3 + j), j * h * 1.36 + y * h + 7 * S(i * 5 + j)]))) }));
  const ln = s => s.slice(1).reduce((a, q, i) => a + Math.hypot(q[0] - s[i][0], q[1] - s[i][1]), 0), tot = st.reduce((a, s) => a + ln(s), 0); let left = tot * clamp(p), d = '', tip = null, dr = '';
  st.forEach((s, k) => { if (left <= 0) return; d += `M${s[0]} `; for (let i = 1; i < s.length && left > 0; i++) { const l = Math.hypot(s[i][0] - s[i - 1][0], s[i][1] - s[i - 1][1]), q = Math.min(1, left / l); tip = [lerp(s[i - 1][0], s[i][0], q), lerp(s[i - 1][1], s[i][1], q)]; d += `L${tip} `; left -= l } const e = s[s.length - 1]; if (p >= 1 && k % 2 == 0) dr += `M${e} v${30 + 60 * rnd(k) * (1 + .4 * S(t))} ` });
  return L(d, '#16233f', 25) + L(dr, '#16233f', 9) + (p > 0 && p < 1 && tip ? g(tip[0], tip[1], 1, 24, L('M0,8 V140', OUT, 60) + L('M0,8 V140', '#c08c6b', 44) + L('M0,0 v12', '#7a2a1c', 38)) : '');
}
const fogged = a => R(-420, -720, 840, 1440, '#c9d8ea', 0, 0, OUT, `opacity="${a}"`);
function cracks(seed, k, sc = 1, col = '#e8f4ff') { let d = ''; for (let i = 0; i < 11; i++) { const a = i / 11 * 2 * PI + rnd(seed + i) * .5; let x = 0, y = 0; d += 'M0,0 '; for (let j = 1; j < 5; j++) { const r = j * 95 * sc * k; x = Math.cos(a + (rnd(seed + i * 7 + j) - .5) * .4) * r; y = S(a + (rnd(seed + i * 5 + j) - .5) * .4) * r * 1.3; d += `L${x.toFixed()},${y.toFixed()} ` } } return L(d, OUT, 13 * sc + 4) + L(d, col, 6 * sc + 1) }
function shards(x, y, v, n, sp = 900, seed = 0) { let s = ''; for (let i = 0; i < n; i++) { const a = rnd(i + seed) * 6.28, d = 40 + v * sp * (.4 + rnd(i + seed + 5)); s += g(x + Math.cos(a) * d, y + S(a) * d + 700 * v * v, .9 + 1.6 * rnd(i + 2), a * 60 + v * 260, P('M-26,14 L-4,-34 L26,12 L4,26Z', i % 3 ? '#bfe3ff' : '#eaf6ff', 6)) } return s }
const wallRoom = (t, on) => { let s = R(-200, -200, 1480, 2400, '#4a2f4f'); for (let i = 0; i < 9; i++) s += L(`M${-60 + i * 150},-200 V1400`, '#5b3c60', 26, 'opacity=".5"'); return s + R(-200, 1300, 1480, 900, '#2f2036', 0, 8) + (on < 1 ? R(-200, -200, 1480, 2400, '#05060d', 0, 0, OUT, `opacity="${1 - on}"`) : '') };
const part3 = g(60, 130, 1, -2, R(0, 0, 200, 80, GOLD, 14, 7) + TX(100, 60, 54, 'PART 3', '#1b1420', 400, 'middle', 'A'));
const inner = (o, t) => person({ who: 'riya', id: 'rl', seed: 2, ...o }, t);
const tick = L('M-26,2 l18,20 l36,-44', OUT, 30) + L('M-26,2 l18,20 l36,-44', '#5fe08f', 16);
Object.assign(SH, {
  smash(t, u, p) {
    let s = cam(wallRoom(t, .9), 1.02);
    [[205, 740, .46], [875, 740, .46], [215, 1170, .4], [865, 1170, .4]].forEach(([x, y, k], i) => { const h = [.5, 1.35, 2.2, 3.05][i], v = t - h; s += g(x, y, k, 0, mirrorFrame(0, 0, 560, 760, (v < .06 ? glass : R(-420, -720, 840, 1440, '#17121f')) + (v > 0 && v < .06 ? cracks(i * 9, 1) : ''))) + (v > 0 && v < 1.3 ? shards(x, y, v, 14, 620, i * 20) : '') });
    const hit = [.5, 1.35, 2.2, 3.05].some(h => t > h && t < h + .14), k = hit ? S(t * 90) * 12 : 0;
    return cam(s, 1.02 + .02 * p, 540, 860, k, k * .5) + cam(bride({ x: 540, y: 900, s: 1.12, mouth: 'smile', look: [0, 0], lid: .22, brow: [-.2, -.2], browA: [8, -8], pupil: 13, noblink: 1 }, t), 1 + .1 * p) + big(540, 318, 80, 'DULHAN SHEESHON SE', '#fff', pop(u + .2)) + big(540, 420, 92, 'KYUN DARTI HAI?', '#ffd057', pop(u + .1)) + part3;
  },
  hide(t, u, p) {
    const fr = g(0, 405, .5, 0, mirrorFrame(0, 0, 560, 640, glass)) + arm('M-290,560 Q-330,700 -150,490', '#5d4a86', 0, 86) + arm('M290,560 Q330,700 150,490', '#5d4a86', 0, 86) + g(-150, 460, .9, 14, fist('#bd8662')) + g(150, 460, .9, -14, fist('#bd8662'));
    return cam(wallRoom(t, .5), 1.05) + cam(maa({ x: 540, y: 690, s: 1.2, mouth: 'wobble', look: [S(t * 3.2) * .95, .1], wide: 1.1, pupil: 13, brow: [.8, .8], browA: [-12, 12], sweat: 1, front: fr }, t), 1 + .07 * p) + dark(.12);
  },
  fog(t, u, p, T, M, J) {
    const f = clamp((t - lerp(T.n3[0], T.n3[1], .5)) / 1.1), w = (t - J.write) / 1.7, z = t > J.write - .4 ? 1.28 : 1.02 + .05 * u / 3;
    const inn = glass + R(-420, -720, 840, 1440, '#060b1c', 0, 0, OUT, 'opacity=".5"') + (f > .1 ? `<g opacity="${.75 * f}">` + inner({ x: 0, y: 10, s: 1.02, mouth: 'sad', look: [0, .1], brow: [.8, .8], browA: [-16, 16], wide: 1.1, noblink: 1 }, t) + '</g>' : '') + fogged(.72 * f) + g(0, -300, 1, 0, write(['MAA'], 150, 230, 46, w, t));
    return cam(wallRoom(t, .4), 1.05) + cam(mirrorFrame(540, 800, 760, 1080, inn), z, 540, 700) + (u < 3.6 && t < J.write ? g(540, 170, pop(u - .3), 0, R(-150, -62, 300, 116, '#0c1430', 22, 8, '#7fa0dc') + TX(0, 28, 88, '2:07', '#8fd0ff', 900, 'middle')) : '') + dark(.1);
  },
  ask(t, u, p, T, M) {
    const inn = glass + R(-420, -720, 840, 1440, '#060b1c', 0, 0, OUT, 'opacity=".4"') + inner({ x: 0, y: -60, s: .92, mouth: 'wobble', look: [-.8, .1], tear: .3, brow: [.9, .9], browA: [-18, 18] }, t) + g(-170, 200, .8, -5, palm(t)) + fogged(.18);
    return cam(wallRoom(t, .45), 1.05) + cam(mirrorFrame(770, 760, 520, 900, inn), 1 + .04 * p) + cam(maa({ x: 280, y: 960, s: 1.08, mouth: 'talk', mo: M, look: [.95, -.15], wide: 1.12, brow: [.9, .9], browA: [-16, 16], tear: .1, tilt: 4 }, t), 1 + .05 * p) + dark(.1);
  },
  real(t, u, p, T) {
    const h = lerp(T.n5[0], T.n5[1], .5), v = t - h, k = v > 0 ? 1.42 + .08 * v : 1.05 + .04 * p, nod = v > 0 ? Math.abs(S(t * 6)) * 14 : 0, hx = 540, hy = 780 + nod, sc = 1.22;
    const inn = glass + R(-420, -720, 840, 1440, '#060b1c', 0, 0, OUT, 'opacity=".25"') + inner({ x: 0, y: hy - 800, s: sc, mouth: 'sad', look: [0, 0], tear: .3, brow: [.9, .9], browA: [-18, 18], wide: 1.08 }, t) + fogged(.1);
    let s = cam(wallRoom(t, .45), 1.05) + cam(mirrorFrame(540, 800, 760, 1080, inn), k, 540, 800);
    if (v > .1) { const px = 540 + (hx - 104 * sc - 540) * k, py = 860 + (hy + 84 * sc - 800) * k; s += g(px, py, pop(v - .1) * (1 + .05 * S(t * 9)), 0, C(0, 0, 50, 'none', 13, '#5fe08f')) + g(px - 86, py + 70, pop(v - .3) * 1.4, 0, tick) } return s;
  },
  behind(t, u, p, T, M) {
    const b = t > T.b1[0] - .1, o = clamp((t - T.b1[0] + .35) / .3);
    return cam(wallRoom(t, .22), 1.05) + (o ? `<g opacity="${o}">` + cam(bride({ id: 'eg', x: 740, y: 610, s: 1.1, mouth: b ? 'talk' : 'smile', mo: M, look: [-.5, .6], pupil: 10, wide: 1.1, brow: [-.4, -.4], browA: [12, -12], shadowEyes: 1, noblink: 1, tilt: -7 }, t), 1 + .12 * p) + '</g>' : '') + cam(maa({ x: 350, y: 980, s: 1.14, mouth: 'wobble', look: [b ? .9 : 0, b ? -.4 : .2], wide: b ? 1.25 : 1.1, pupil: b ? 9 : 14, brow: [1, 1], browA: [-16, 16], sweat: 1, shake: b ? 4 : 0, noblink: b }, t), 1 + .05 * p) + dark(.16);
  },
  face(t, u, p, T, M) {
    return cam(wallRoom(t, .45), 1.05) + cam(bride({ id: 'eg', x: 830, y: 780, s: 1.02, mouth: 'smirk', look: [-.9, .1], pupil: 11, brow: [-.4, .2], browA: [12, -6], shadowEyes: 1, noblink: 1 }, t), 1 + .06 * p) + cam(maa({ x: 330, y: 860, s: 1.18 * pop(u + .1), mouth: 'talk', mo: M, look: [.9, 0], brow: [-.6, -.6], browA: [20, -20], shake: 2, tear: .4, tilt: 5, front: L('M205,330 L300,250', OUT, 58) + g(215, 338, .95, -10, fist('#bd8662')) + L('M205,330 L300,250', '#bd8662', 42) + arm('M262,430 Q340,700 310,1300', '#5d4a86') }, t), 1 + .06 * p) + dark(.08);
  },
  ego(t, u, p, T, M) {
    const h = lerp(T.b2[0], T.b2[1], .32), v = t - h, on = v > 0, sh = on && v < .4 ? S(t * 95) * 18 * (1 - v / .4) : 0;
    let r = ''; for (let i = 0; i < 18; i++) r += P(`M540,820 L${540 + Math.cos(i * PI / 9 + t * .2) * 1800},${820 + S(i * PI / 9 + t * .2) * 1800} L${540 + Math.cos(i * PI / 9 + .17 + t * .2) * 1800},${820 + S(i * PI / 9 + .17 + t * .2) * 1800}Z`, '#7a0f26', 0, OUT, 'opacity=".55"');
    const crown = P('M-120,-258 L-150,-380 L-74,-322 L0,-420 L74,-322 L150,-380 L120,-258 Q0,-292 -120,-258Z', GOLD, 10) + C(0, -330, 17, '#c22f45', 6) + C(-88, -300, 11, '#8fd0ff', 5) + C(88, -300, 11, '#8fd0ff', 5);
    return R(0, 0, 1080, 1920, on ? '#3a0714' : '#150a1c') + (on ? r : '') + cam(bride({ id: 'eg', x: 540, y: 850, s: 1.32, mouth: 'talk', mo: M, look: [0, 0], pupil: on ? 8 : 12, eyeCol: on ? '#ffd9d9' : null, wide: 1.12, brow: [-.5, -.5], browA: [16, -16], shadowEyes: 1, noblink: 1, tilt: 4 * S(t * 1.4), over: veil(RED, GOLD) + nath + bindis + (on ? g(0, 0, 1, 0, g(0, -40 * (1 - pop(v)), 1, 0, crown)) : '') }, t), 1 + .1 * p, 540, 860, sh, sh * .5) + (on ? big(540, 270, 150, 'GHAMAND', '#ff5367', pop(v)) : '');
  },
  wear(t, u, p, T) {
    const c = t > T.n8[0] - .1, v = t - T.n8[0] + .1;
    if (!c) return R(0, 0, 1080, 1920, '#0b1430') + C(540, 900, 760, 'url(#cold)', 0, OUT, 'opacity=".35"') + cam(inner({ x: 540, y: 740, s: 1.16, mouth: 'sad', look: [0, .95], tear: .2, brow: [.9, .9], browA: [-18, 18], glow: 1, front: arm('M-290,600 Q-270,720 -100,540', '#8e2f48') + arm('M290,600 Q270,720 100,540', '#8e2f48') + C(0, 400, 190, 'url(#warm)') + g(0, 420, 1.1 * pop(u - .3), S(t * 2) * 6, hugeRing(1, t)) + g(-76, 505, .9, 16, fist('#d39a76', 1)) + g(76, 505, .9, -16, fist('#d39a76', 1)) }, t), 1 + .08 * p);
    const q = ease(v / .8), y = lerp(-420, -148, q); return R(0, 0, 1080, 1920, '#0b1430') + C(540, 700, 900, 'url(#warm)', 0, OUT, `opacity="${.25 + .45 * q}"`) + cam(g(540, 1000, 2.3, S(t * 2) * 2, palm(t) + g(-29, y, .42, 0, hugeRing(1, t)) + L(`M-29,${y - 62} V${y - 14}`, '#d39a76', q < 1 ? 0 : 0)), 1 + .05 * v);
  },
  sorry(t, u, p, T, M, J) {
    const w = (t - J.sorry) / 1.8, inn = glass + R(-420, -720, 840, 1440, '#060b1c', 0, 0, OUT, 'opacity=".3"') + inner({ x: 0, y: 130, s: 1, mouth: 'wobble', look: [S(t * 2) * .4, -.7], tear: .3, brow: [.9, .9], browA: [-18, 18] }, t) + fogged(.5) + g(0, -440, 1, 0, write(['MAAF', 'KAR DO'], 78, 150, 24, w, t));
    return cam(wallRoom(t, .4), 1.05) + cam(mirrorFrame(540, 800, 800, 1100, inn), 1.04 + .06 * p, 540, 700) + dark(.06);
  },
  forgive(t, u, p, T, M) {
    let f = ''; for (let i = 0; i < 22; i++) { const y = 1500 - ((rnd(i) * 1500 + t * (60 + 50 * rnd(i + 3))) % 1500); f += C(rnd(i + 9) * 1080 + S(t + i) * 24, y, 5 + 7 * rnd(i + 5), '#ffe2a0', 0, OUT, `opacity="${.4 + .5 * Math.abs(S(t * 2 + i))}"`) }
    return R(0, 0, 1080, 1920, '#1c2b55') + C(700, 700, 900, 'url(#warm)', 0, OUT, `opacity="${.8 * clamp(u / .8)}"`) + `<g opacity="${clamp(u / .5)}">` + cam(person({ who: 'aarav', id: 'ok', x: 740, y: 720, s: 1.08, mouth: 'talk', mo: M * .7, look: [-.8, .3], brow: [.5, .5], browA: [-12, 12], tear: .4, seed: 7 }, t), 1 + .05 * p) + '</g>' + cam(inner({ x: 350, y: 850, s: 1.08, mouth: p > .75 ? 'smile' : 'wobble', look: [.9, -.35], tear: .2, brow: [.9, .9], browA: [-18, 18], tilt: 5 }, t), 1 + .05 * p) + f;
  },
  shatter(t, u, p, T, M, J) {
    const v = t - J.brk, k = clamp((t - J.brk + 1) / 1);
    if (v > 0) { const q = clamp(1 - v / .5); return cam(wallRoom(t, .6), 1.05) + C(540, 820, 900 * clamp(v * 3), 'url(#white)', 0, OUT, `opacity="${clamp(1 - v / 1.4)}"`) + (v > .8 ? `<g opacity="${clamp((v - .8) / .7)}">` + C(540, 800, 700, 'url(#warm)', 0, OUT, 'opacity=".6"') + inner({ x: 540, y: 850, s: 1.15, mouth: 'flat', lid: v > 2 ? 0 : .92, noblink: 1, look: [0, 0], brow: [.7, .7], browA: [-10, 10] }, t) + '</g>' : '') + shards(540, 820, v, 46, 1000) + [...Array(12)].map((_, i) => g(540 + (rnd(i) - .5) * 700 * clamp(v * 1.5), 700 + rnd(i + 3) * 300 + 500 * v * v, 1.2 + rnd(i), v * 200 + i * 40, P('M-30,20 L-6,-40 L30,14 L6,30Z', i % 2 ? RED : GOLD, 6))).join('') + (v < .12 ? R(0, 0, 1080, 1920, '#fff', 0, 0, OUT, `opacity="${.5 + .5 * q}"`) : '') }
    const x = 540, y = 850; return cam(wallRoom(t, .35), 1.05) + cam(bride({ id: 'eg', x, y, s: 1.3, mouth: 'scream', look: [0, 0], pupil: 7, wide: 1.25, brow: [1, 1], browA: [-14, 14], shake: 3 + 9 * k, noblink: 1, over: veil(RED, GOLD) + nath + bindis + g(40, -10, .62, 0, cracks(4, .25 + .8 * k)) }, t), 1.02 + .12 * k) + C(540, 850, 700, 'url(#white)', 0, OUT, `opacity="${.5 * k * k}"`);
  },
  hug(t, u, p) {
    return cam(bedroom(t, 1), 1.08) + C(540, 800, 800, 'url(#warm)', 0, OUT, 'opacity=".5"') + cam(maa({ x: 690, y: 800, s: 1.1, mouth: 'smile', lid: .92, brow: [.6, .6], browA: [-12, 12], tear: .1, tilt: -9 }, t) + person({ who: 'riya', x: 385, y: 880, s: 1.1, mouth: 'smile', lid: .92, brow: [.6, .6], browA: [-12, 12], tear: .5, tilt: 9, seed: 2, front: '' }, t) + arm('M1010,1330 Q760,1420 420,1330', '#5d4a86', 0, 104) + g(395, 1328, 1.05, 90, fist('#bd8662')), 1.02 + .08 * p, 540, 860);
  },
  photo(t, u, p, T) {
    const c = t > lerp(T.n12[0], T.n12[1], .5); return SH.garland(t, u, p * .5, { v2a: [t + 50, t + 51] }) + C(540, 760, 700, 'url(#warm)', 0, OUT, 'opacity=".28"') + riyaBack(150, 1440, 1.15, -4, t) + (c ? g(800, 1130, 1.5 * pop(t - lerp(T.n12[0], T.n12[1], .5)), 5, palm(t) + g(-29, -148, .42, 0, hugeRing(1, t)) + arm('M4,176 Q20,420 40,800', '#8e2f48', 0, 96) + L('M-46,176 L50,176', GOLD, 12)) : '');
  },
  last(t, u, p, T) {
    const m = T.n15[0] - .4, on = t > m, bz = t > lerp(T.n13[0], T.n13[1], .55) && t < T.n13[1] + .3 ? S(t * 170) * 7 : 0, x = t - T.n15[1] - .32;
    const she = (k, l) => bride({ id: 'eg', x: 0, y: 10, s: k, mouth: l ? 'grin' : 'smile', look: [0, 0], pupil: 8, wide: 1.15, brow: [-.5, -.5], browA: [16, -16], shadowEyes: 1, noblink: 1, tilt: 8 }, t), SHP = 'M-150,-260 L70,-330 L190,-70 L120,250 L-60,330 L-200,60Z';
    if (x > 0) return R(0, 0, 1080, 1920, '#05060f') + cam(g(540, 830, 2.35 + .12 * x, 0, P(SHP, '#1b2c50', 16, '#cfe6ff') + `<clipPath id="sh"><path d="${SHP}"/></clipPath><g clip-path="url(#sh)">` + she(.86, 1) + '</g>' + P(SHP, 'none', 7)), 1, 540, 860, x < .35 ? S(t * 95) * 22 * (1 - x / .35) : 0) + dark(.1);
    let c = R(-212, -452, 424, 904, 'url(#scr)') + R(-212, -452, 424, 150, '#24515a') + tinyAarav(-150, -362, .15, t) + TX(-100, -365, 34, 'Aarav') + TX(-100, -328, 21, on ? 'last seen: hamesha' : 'typing...', '#7ff0b5');
    c += on ? g(-190, -230, pop(t - m), 0, R(0, 0, 372, 190, '#f1ecd4', 24, 5) + TX(24, 58, 36, 'Is baar...', '#23202e', 900) + TX(24, 106, 36, 'mud kar mat', '#c22f45', 900) + TX(24, 150, 36, 'dekhna', '#c22f45', 900) + TX(350, 172, 18, '2:07 AM', '#7b7a76', 700, 'end')) : R(-190, -230, 130, 66, '#e9e3c9', 26, 5) + [0, 1, 2].map(i => C(-158 + i * 33, -197 - 9 * Math.max(0, S(t * 9 - i * .9)), 9, '#54606a')).join('');
    c += R(-192, 384, 300, 52, '#24515a', 26) + TX(-166, 419, 22, 'Message', '#9fc0c2') + C(158, 410, 28, '#2fae86');
    return cam(bedroom(t, .32), 1.12) + g(210, 560, .5, -8, P(SHP, '#1b2c50', 20, '#8fb0dc') + (t > m + .7 ? `<clipPath id="sh"><path d="${SHP}"/></clipPath><g clip-path="url(#sh)" opacity="${.8 * clamp((t - m - .7) / .6)}">` + she(.86, 0) + '</g>' : '') + P(SHP, 'none', 8)) + cam(person({ who: 'riya', x: 315, y: 1010, s: .98, mouth: on ? 'wobble' : 'flat', look: on && t > T.n15[0] + 1.3 ? [-.95, -.3] : [.9, -.3], wide: on ? 1.22 : 1.05, pupil: on ? 10 : 16, brow: [.9, .9], browA: on ? [-16, 16] : [0, 0], sweat: on, glow: 1, shake: on ? 2.5 : 0, seed: 2 }, t) + bigPhone(790 + bz, 790, .94, 5 + bz * .3, c), 1 + .05 * p, 600, 830);
  },
  ask2(t, u, p, T) {
    const a = T.n17[0], b = lerp(T.n17[0], T.n17[1], .3), cm = lerp(T.n17[0], T.n17[1], .55), f0 = T.n18[0] + .45, bt = (y, k, c, em, s, r) => g(540, y, k, r, R(-300, -88, 600, 176, c, 34, 11) + C(-212, 0, 56, '#fff', 8) + em + TX(56, 42, 116, s, '#fff', 400, 'middle', 'A'));
    let s = cam(R(-200, -200, 1480, 2400, '#191731') + garland(t, -40, 40, 1160, 60) + mirrorFrame(540, 830, 800, 1140, glass + `<g opacity=".35">` + g(0, 330, .9, 0, muds(t)) + '</g>'), 1 + .03 * p) + big(540, 340, 78, 'RIYA MUD KAR', '#fff', pop(u)) + big(540, 438, 92, 'DEKHE YA NAHI?', '#ffd057', pop(u - .1));
    if (t > a) s += bt(590, pop(t - a) * (1 + .02 * S(t * 7)), '#2f8a6d', g(-212, 0, 1, 0, L('M-26,2 l18,20 l36,-44', '#2f8a6d', 17)), 'HAAN', -2);
    if (t > b) s += bt(810, pop(t - b) * (1 + .02 * S(t * 7 + 2)), '#d8324a', L('M-236,-22 l48,44 M-188,-22 l-48,44', '#d8324a', 17), 'NAHI', 2);
    if (t > cm) s += big(540, 970, 56, 'COMMENT KARO', '#fff', pop(t - cm)); return s + (t > f0 ? cta2(t, f0) : '');
  }
});
