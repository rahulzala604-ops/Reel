// Part 4 shots (finale). Uses the pieces of projects 12, 13 and 14.
const part4 = g(60, 130, 1, -2, R(0, 0, 330, 80, GOLD, 14, 7) + TX(165, 60, 54, 'AAKHRI PART', '#1b1420', 400, 'middle', 'A'));
const egB = (o, t) => bride({ id: 'eg', shadowEyes: 1, noblink: 1, pupil: 9, wide: 1.12, brow: [-.4, -.4], browA: [14, -14], ...o }, t);
const blank = P('M-160,-40 C-160,-140 -90,-176 0,-176 C90,-176 160,-140 160,-40 C160,90 84,176 0,180 C-84,176 -160,90 -160,-40Z', '#07060d', 7) + L('M-70,-20 q30,-30 60,0 t60,0 M-50,60 q40,26 90,0', '#1e1a33', 7);
const camUI = t => { const c = [[70, 230, 1, 1], [1010, 230, -1, 1], [70, 1290, 1, -1], [1010, 1290, -1, -1]].map(([x, y, a, b]) => L(`M${x},${y + 90 * b} V${y} H${x + 90 * a}`, '#fff', 9)).join(''); return c + L('M360,150 V1360 M720,150 V1360 M0,560 H1080 M0,960 H1080', '#fff', 3, 'opacity=".22"') + (S(t * 6) > -.3 ? C(120, 290, 17, '#ff3b4f') : '') + TX(152, 304, 40, 'REC', '#fff', 900) + TX(960, 304, 40, '2:07', '#fff', 900, 'end') };
const selfRiya = (o, t) => person({ who: 'riya', x: 540, y: 960, s: 1.25, seed: 2, look: [0, .1], glow: 1, brow: [.9, .9], browA: [-16, 16], wide: 1.15, pupil: 12, mouth: 'wobble', ...o }, t);
const kd = '#d39a76', handPhone = (t, x, y, s, r) => g(x, y, s, r, g(0, 0, 2.3, 0, phoneBack()) + g(0, 250, 1.7, 0, fist(kd, 1)) + arm('M0,330 Q30,600 120,1100', '#8e2f48', 0, 150) + L('M-74,330 L74,330', GOLD, 16));
const crackPhone = (x, y, s, r, scr, k) => g(x, y, s, r, bigPhone(0, 0, 1, 0, scr) + (k > 0 ? `<g clip-path="url(#phoneClip)">` + cracks(12, k * 1.1, .9) + '</g>' : ''));
const sky2 = (a, b) => R(-200, -200, 1480, 1300, a) + E(540, 960, 1100, 420, b, 0, 'opacity=".7"');
function bend(t, day, on) {     // the turn where Aarav fell, with the new street light
  let s = day ? sky2('#f0a56a', '#ffe0a3') + C(300, 640, 260, 'url(#warm)') + C(300, 640, 84, '#fff1c4') : R(-200, -200, 1480, 2400, 'url(#night)') + [...Array(34)].map((_, i) => C(rnd(i) * 1080, rnd(i + 90) * 700, 2 + rnd(i + 7) * 2.5, '#fff', 0, OUT, `opacity="${.5 + .5 * Math.abs(S(t + i))}"`)).join('') + moon(200, 330, 50);
  s += P('M-200,900 Q100,790 300,870 T760,840 T1280,880 V1200 H-200Z', day ? '#a06a55' : '#171c38', 0) + R(-200, 960, 1480, 1300, day ? '#7f8a55' : '#1c2540') + P('M430,960 L620,960 L1250,2200 L-520,2200Z', day ? '#5a5668' : 'url(#road)', 8);
  for (let i = 0; i < 5; i++) { const k = Math.pow((i + .4) / 5, 2); s += P(`M${522 - 14 * k - 30 * k},${960 + 1150 * k} h${10 + 46 * k} l${6 * k},${24 + 120 * k} h${-14 - 58 * k}Z`, '#e4e0c8', 0, OUT, 'opacity=".75"') }
  s += (on > 0 ? `<g opacity="${on}">` + P('M700,420 L330,1420 H1090Z', '#ffe2a0', 0, OUT, 'opacity=".28"') + E(710, 1420, 390, 80, '#ffe2a0', 0, 'opacity=".32"') + C(700, 410, 330, 'url(#warm)') + '</g>' : '');
  return s + L('M930,1330 V360 Q930,300 860,300 H730', OUT, 40) + L('M930,1330 V360 Q930,300 860,300 H730', '#6a7390', 22) + P('M610,330 Q700,240 790,330 L770,372 H630Z', '#6a7390', 9) + E(700, 376, 62, 20, on > 0 ? '#fff6cf' : '#3a4058', 7) + R(884, 1300, 92, 60, '#4c536d', 10, 8);
}
const motes = (t, n = 24) => { let f = ''; for (let i = 0; i < n; i++) f += C(rnd(i + 9) * 1080 + S(t + i) * 24, 1500 - ((rnd(i) * 1500 + t * (60 + 50 * rnd(i + 3))) % 1500), 5 + 7 * rnd(i + 5), '#ffe2a0', 0, OUT, `opacity="${.4 + .5 * Math.abs(S(t * 2 + i))}"`); return f };
Object.assign(SH, {
  open4(t, u, p, T) {
    const c = t > T.n2[0] + .5, SHP = 'M-150,-260 L70,-330 L190,-70 L120,250 L-60,330 L-200,60Z';
    return cam(bedroom(t, .28), 1.12) + `<clipPath id="sh"><path d="${SHP}"/></clipPath>` + g(845, 760, .82, 7, P(SHP, '#1b2c50', 18, '#8fb0dc') + `<g clip-path="url(#sh)">` + egB({ x: 0, y: 20, s: .9, mouth: 'grin', look: [-.8, .4] }, t) + '</g>' + P(SHP, 'none', 8)) + cam(person({ who: 'riya', x: 400, y: 930, s: 1.18, mouth: 'wobble', look: c ? [-.1, .8] : [S(t * 5) > .3 ? .9 : .2, 0], wide: 1.2, pupil: 11, brow: [.9, .9], browA: [-16, 16], sweat: 1, shake: 2.5, glow: c, seed: 2, front: g(-40, lerp(1100, 400, ease((t - T.n2[0] + .1) / .6)), 1.15, -4, phoneBack() + g(-10, 90, .95, 0, fist(kd, 1)) + arm('M-10,140 Q-60,330 -210,560', '#8e2f48')) }, t), 1 + .06 * p) + big(540, 318, 92, 'MUD KAR', '#fff', pop(u + .2)) + big(540, 424, 92, 'MAT DEKHNA!', '#ff5367', pop(u + .1)) + part4 + dark(.1);
  },
  selfie(t, u, p, T) {
    const h = lerp(T.n3[0], T.n3[1], .58), v = t - h, k = clamp(v / .12), j = v > 0 && v < .4 ? S(t * 95) * 20 * (1 - v / .4) : 0, sh = clamp((t - lerp(T.n3[0], T.n3[1], .28)) / .4);
    return cam(bedroom(t, .5), 1.2, 540, 860, j) + (k > 0 ? cam(egB({ x: 760, y: 640, s: 1.05 * (.9 + .1 * pop(v)), mouth: 'smile', look: [-.4, .4] }, t), 1 + .05 * v, 540, 860, j) : `<g opacity="${.45 * sh}">` + g(760, 640, 1, 0, P('M-250,460 C-280,60 -262,-272 0,-272 C262,-272 280,60 250,460 L330,1400 H-330Z', '#0a0612', 0)) + '</g>') + cam(selfRiya({ x: 420, look: v > 0 ? [.5, -.3] : [0, .1], mouth: v > 0 ? 'scream' : 'wobble', shake: v > 0 ? 5 : 1, noblink: 1 }, t), 1.02, 540, 860, j) + dark(.1) + camUI(t);
  },
  whisper(t, u, p, T, M) { return cam(bedroom(t, .35), 1.3) + cam(selfRiya({ x: 350, y: 940, s: 1.3, look: [clamp(p * 1.2) * .95, 0], tear: .2, sweat: 1, shake: 3, noblink: 1 }, t) + egB({ x: 800, y: 800, s: 1.2, mouth: 'talk', mo: M, look: [-1, .25], tilt: -12 }, t), 1.04 + .1 * p) + dark(.14) + camUI(t) },
  rule(t, u, p, T) {
    const c = lerp(T.n4[0], T.n4[1], .3), v = t - c; if (v < 0) return cam(bedroom(t, .35), 1.3) + cam(selfRiya({ s: 1.45, y: 900, mouth: 'flat', look: [0, 0], brow: [.1, .1], browA: [6, -6], noblink: 1 }, t), 1 + .08 * p) + dark(.1) + camUI(t);
    const q = ease((v - .7) / .5), lock = pop(v - 1.2), bars = [-220, -75, 75, 220].map(x => R(x - 17, -560, 34, 1120 * q, '#8b93ac', 8, 7)).join('');
    const inn = glass + R(-420, -720, 840, 1440, '#060b1c', 0, 0, OUT, 'opacity=".4"') + inner({ x: 0, y: -40, s: 1, mouth: 'scream', look: [lerp(-1, .9, clamp(v / .5)), 0], wide: 1.2, pupil: 10, brow: [1, 1], browA: [-14, 14], noblink: 1 }, t) + bars;
    return R(0, 0, 1080, 1920, '#1a1030') + cam(mirrorFrame(540, 830, 720, 1060, inn), 1.02 + .04 * v, 540, 830) + (v > 1.2 ? g(540, 1200, lock, 0, L('M-52,-60 V-110 Q0,-190 52,-110 V-60', OUT, 40) + L('M-52,-60 V-110 Q0,-190 52,-110 V-60', '#cfd6de', 20) + R(-88, -66, 176, 150, GOLD, 22, 10) + C(0, -2, 17, OUT) + L('M0,0 V40', OUT, 14)) : '');
  },
  flip(t, u, p, T) {
    const q = ease((t - T.n5[0] - .1) / .7), z = 1 + .06 * p;
    return cam(bedroom(t, .4), 1.1) + cam(egB({ x: 640, y: 760, s: 1.12, mouth: q > .6 ? 'flat' : 'smile', look: [lerp(-.4, -.5, q), lerp(0, .5, q)], brow: q > .6 ? [.7, .7] : [-.4, -.4], browA: q > .6 ? [-10, 10] : [14, -14], glow: q > .5 }, t), z) + (q > .5 ? C(420, 900, 420 * q, 'url(#cold)', 0, OUT, 'opacity=".7"') : '') + g(lerp(200, 330, q), 1010, 1, lerp(24, -5, q), handPhone(t, 0, 0, 1, 0).replace('scale(1)', `scale(${Math.max(.08, Math.abs(1 - 2 * q))} 1)`)) + riyaBack(20, 1490, 1.25, -12, t) + dark(.08);
  },
  noface(t, u, p, T) {
    const scr = `<g transform="scale(.62) translate(-540 -860)">` + bedroom(t, .75) + '</g>' + g(0, 30, .74, 0, egB({ x: 0, y: 0, s: 1, look: [0, 0], over: veil(RED, GOLD) + blank }, t)) + R(-212, -452, 424, 904, '#0a1230', 0, 0, OUT, 'opacity=".15"') + L('M-180,-300 v-60 h60 M180,-300 v-60 h-60 M-180,300 v60 h60 M180,300 v60 h-60', '#fff', 6) + (p > .45 ? g(0, -250, pop((p - .45) * 2.4), 0, R(-170, -34, 340, 68, '#d8324a', 16, 5) + TX(0, 14, 34, 'CHEHRA NAHI MILA', '#fff', 400, 'middle', 'A')) : '');
    return cam(bedroom(t, .25), 1.15) + cam(bigPhone(540, 800, 1.18, -3 + S(t * 2), scr), 1 + .09 * p, 540, 800) + g(540, 1470, 1.9, 0, fist(kd, 1));
  },
  empty(t, u, p, T, M) {
    const c = t > lerp(T.b2[0], T.b2[1], .42), fl = c ? (Math.floor(t * 11) % 3 ? 1 : 0) : 0, h1 = 6 * S(t * 40);
    return cam(bedroom(t, .22), 1.1) + cam(egB({ x: 540, y: 830, s: 1.34, mouth: c ? 'scream' : 'talk', mo: M, look: [S(t * 9) * .8, .3], wide: 1.25, brow: [1, 1], browA: [-16, 16], shake: c ? 7 : 3, over: veil(RED, GOLD) + (c ? `<g opacity="${fl ? .96 : .3}">` + blank + '</g>' : nath + bindis), front: g(-205, 190 + h1, .95, 22, palm(t, { mud: 1 })) + g(205, 190 - h1, .95, -22, palm(t, { mud: 1 })) }, t), 1 + .1 * p) + (c && !fl ? R(0, 0, 1080, 1920, '#9fc4ff', 0, 0, OUT, 'opacity=".14"') : '') + dark(.12);
  },
  gone(t, u, p, T, M, J) {
    const v = t - J.suck, q = ease(v / .8), dn = v > .8, k = clamp((v - .8) / .15), w = dn ? S(t * 95) * 20 * clamp(1 - (v - .8) / .4) : 0;
    const face = R(-212, -452, 424, 904, dn ? '#05060d' : '#0f1a34') + (dn ? '' : C(0, 0, 220 + 160 * q, 'url(#cold)') + [0, 1, 2, 3].map(i => { const r = ((1 - ((t * 1.3 + i / 4) % 1)) * 260); return C(0, 0, r, 'none', 9, '#9fc4ff', `opacity="${r / 260}"`) }).join(''));
    let s = cam(bedroom(t, dn ? .7 : .25), 1.08);
    s += crackPhone(540 + w, 830, 1.05, -3 + 2 * S(t * 2), face, k);
    if (!dn) s += g(540, lerp(760, 830, q), lerp(1.16, .03, q), S(t * 5) * 5 + 420 * q * q, egB({ x: 0, y: 0, s: 1, look: [0, 0], shake: 3, over: veil(RED, GOLD) + blank }, t));
    if (dn) s += shards(540, 830, v - .8, 26, 800); return s + (dn && v < .9 ? R(0, 0, 1080, 1920, '#fff', 0, 0, OUT, 'opacity=".85"') : '');
  },
  roadday(t, u, p) {
    let fl = ''; for (let i = 0; i < 7; i++) fl += g(-66 + i * 22, -40 - 26 * S(i * .52), 1, 0, C(0, 0, 21, i % 2 ? '#ff9d2e' : '#ffc23f', 5) + C(0, 0, 7, '#d9711f'));
    return cam(bend(t, 1, 0), 1.02 + .04 * p) + g(850, 1215, .82, 0, R(-120, -150, 240, 280, '#8b5a33', 10, 9) + R(-96, -126, 192, 232, '#6e93a0', 0, 6) + g(0, -10, .42, 0, head({ who: 'aarav', id: 'mk', mouth: 'smile', noblink: 1, look: [0, 0], brow: [.3, .3] }, 0)) + [...Array(13)].map((_, i) => { const q = i / 6 - 1; return C(q * 122, -130 + 230 * (1 - q * q), 16, i % 2 ? '#ff9d2e' : '#ffc23f', 5) }).join('')) + cam(person({ who: 'riya', x: 380, y: 790, s: 1.1, mouth: 'smile', look: [.9, .6], lid: .25, brow: [.7, .7], browA: [-14, 14], tear: .3, seed: 2, front: arm('M-285,600 Q-260,640 -70,450', '#8e2f48') + arm('M285,600 Q260,640 70,450', '#8e2f48') + g(0, 360, 1.35, 0, P('M-60,-20 L0,90 L60,-20Z', '#f1ecd4', 7) + fl) + g(-52, 435, .8, 14, fist(kd, 1)) + g(52, 435, .8, -14, fist(kd, 1)) }, t), 1 + .05 * p);
  },
  lamp(t, u, p, T) {
    const h = lerp(T.n9[0], T.n9[1], .62), v = t - h, on = v > 0 ? (v < .35 && Math.floor(v * 20) % 2 ? .25 : 1) : 0, q = clamp((t - T.n10[0]) / (T.n10[1] - T.n10[0]));
    let s = bend(t, 0, on); if (t > T.n10[0]) s += truck(lerp(505, 380, q), lerp(955, 1090, q), .2 + .3 * q, .6);
    return cam(s, 1.02 + .05 * p) + cam(person({ who: 'riya', x: 800, y: 1010, s: .86, mouth: on ? 'smile' : 'flat', look: [-.4, -.9], brow: [.8, .8], browA: [-10, 10], tear: on ? .4 : null, seed: 2 }, t), 1.02 + .05 * p) + (on ? motes(t, 12) : dark(.25));
  },
  msg4(t, u, p, T) {
    const m = T.g1[0] - .35, on = t > m, bz = on && t - m < .45 ? S(t * 170) * 7 : 0;
    let c = R(-212, -452, 424, 904, 'url(#scr)') + R(-212, -452, 424, 150, '#24515a') + tinyAarav(-150, -362, .15, t) + TX(-100, -365, 34, 'Aarav') + TX(-100, -328, 21, on ? 'online' : 'typing...', '#7ff0b5') + cracks(12, .55, .55, '#8fb0c4');
    c += on ? g(-190, -210, pop(t - m), 0, R(0, 0, 366, 150, '#f1ecd4', 24, 5) + TX(24, 54, 33, 'Bahut khoobsurat', '#23202e', 900) + TX(24, 96, 33, 'lag rahi ho', '#23202e', 900) + TX(344, 132, 18, '2:07 AM', '#7b7a76', 700, 'end')) : R(-190, -210, 130, 66, '#e9e3c9', 26, 5) + [0, 1, 2].map(i => C(-158 + i * 33, -177 - 9 * Math.max(0, S(t * 9 - i * .9)), 9, '#54606a')).join('');
    c += R(-192, 384, 300, 52, '#24515a', 26) + TX(-166, 419, 22, 'Message', '#9fc0c2') + C(158, 410, 28, '#2fae86');
    return cam(bedroom(t, .7), 1.12) + (on ? C(120, 700, 700, 'url(#warm)', 0, OUT, `opacity="${.6 * clamp((t - m) / 1.2)}"`) : '') + cam(person({ who: 'riya', x: 315, y: 1010, s: .98, mouth: on ? 'smile' : 'flat', look: [.9, -.3], brow: [.7, .7], browA: on ? [-14, 14] : [0, 0], glow: !on, tear: on ? .4 : null, blush: on, seed: 2 }, t) + bigPhone(790 + bz, 790, .94, 5 + bz * .3, c), 1 + .05 * p, 600, 830);
  },
  turned(t, u, p, T) {
    const q = ease((t - lerp(T.n12[0], T.n12[1], .35)) / .6);
    return cam(bedroom(t, .8), 1.15, 540 + 130 * q) + C(1080, 700, 900 * q, 'url(#warm)') + cam(person({ who: 'riya', x: lerp(480, 520, q), y: 850, s: 1.42, mouth: q > .8 ? 'smile' : 'flat', look: [lerp(-.3, 1.05, q), lerp(.5, -.1, q)], wide: 1.1, brow: [.8, .8], browA: [-14, 14], tear: .3, blush: q > .8, tilt: 9 * q, seed: 2 }, t), 1 + .07 * p) + `<g opacity="${q}">` + motes(t, 16) + '</g>';
  },
  bye(t, u, p, T) {
    const f = clamp(1 - (t - T.n13[1] + .1) / 1.1), w = S(t * 7) * 16, fr = arm('M262,420 Q400,360 330,150', '#5b8bb1') + g(326, 60, .8, w * .8, L('M0,40 V120', OUT, 96) + L('M0,40 V120', '#a86f4b', 80) + [[-62, -60, -84, -170], [-24, -80, -30, -210], [18, -80, 24, -204], [56, -62, 76, -160], [-66, 20, -130, -40]].map(a => L(`M${a[0]},${a[1]} L${a[2]},${a[3]}`, OUT, 56)).join('') + R(-82, -80, 164, 168, OUT, 56) + [[-62, -60, -84, -170], [-24, -80, -30, -210], [18, -80, 24, -204], [56, -62, 76, -160], [-66, 20, -130, -40]].map(a => L(`M${a[0]},${a[1]} L${a[2]},${a[3]}`, '#a86f4b', 40)).join('') + R(-74, -72, 148, 152, '#a86f4b', 50));
    return cam(bend(t, 0, 1), 1.03) + C(560, 780, 760, 'url(#warm)', 0, OUT, `opacity="${1 - .5 * f}"`) + `<g opacity="${f}">` + cam(person({ who: 'aarav', id: 'ok', x: 520, y: 730 - 60 * (1 - f), s: 1.05, mouth: 'smile', look: [0, .05], brow: [.6, .6], browA: [-8, 8], front: fr, seed: 7 }, t), 1 + .04 * p) + '</g>' + [...Array(26)].map((_, i) => C(520 + (rnd(i) - .5) * 560, 1200 - 900 * ((rnd(i + 4) + (1 - f) * .8) % 1), 6 + 9 * rnd(i + 8), '#ffe9b0', 0, OUT, `opacity="${.9 * (1 - f)}"`)).join('') + motes(t, 22) + riyaBack(80, 1500, 1.1, -6, t);
  },
  send(t, u, p, T) {
    const f0 = T.n16[0] + .5, a = T.n15[0] + .1, fly = ease((t - T.n15[0] - .7) / .6), se = t > T.n15[0] + .5;
    let s = cam(R(-200, -200, 1480, 2400, '#191731') + C(540, 760, 900, 'url(#warm)', 0, OUT, 'opacity=".35"') + garland(t, -40, 40, 1160, 60) + mirrorFrame(540, 830, 800, 1140, glass), 1 + .03 * p) + motes(t, 14) + big(540, 370, 88, 'KISI APNE SE', '#fff', pop(u)) + big(540, 476, 98, 'NAARAZ HO?', '#ffd057', pop(u - .1));
    const pl = (x, y, k, r) => g(x, y, k, r, P('M-60,10 L64,-52 L22,58 L-4,20Z', '#fff', 8) + L('M-4,20 L64,-52', OUT, 6));
    if (t > a) s += g(540, 700, pop(t - a), -2, R(-310, -110, 620, 220, '#1c7a63', 40, 11) + TX(-262, -20, 62, 'Chal, baat', '#fff', 900) + TX(-262, 56, 62, 'karte hain?', '#fff', 900) + TX(280, 88, 28, se ? '✓✓' : '✓', se ? '#8fd0ff' : '#bfeee0', 900, 'end')) + g(540, 915, pop(t - a - .15), 0, R(-230, -58, 460, 116, '#2f6fd8', 58, 9) + TX(-20, 24, 64, 'REEL BHEJO', '#fff', 400, 'middle', 'A')) + pl(lerp(712, 1240, fly), lerp(915, 420, fly), 1.05, -20 * fly);
    return s + (t > f0 ? cta2(t, f0) : '');
  }
});
