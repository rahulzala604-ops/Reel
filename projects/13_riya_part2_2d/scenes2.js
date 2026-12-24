// Part 2 shots. Characters, sets, captions and draw() come from ../12_riya_ka_reply_2d/scenes.js.
const RED = '#b3203a', GOLD = '#ffcf5a', veilShape = 'M-236,420 C-280,60 -262,-272 0,-272 C262,-272 280,60 236,420 L186,420 C222,80 206,-70 152,-150 C92,-214 -92,-214 -152,-150 C-206,-70 -222,80 -186,420Z';
const veil = (c, tr) => P(veilShape, c, 9) + L('M-186,420 C-222,80 -206,-70 -152,-150 C-92,-214 92,-214 152,-150 C206,-70 222,80 186,420', tr, 13) + [...Array(9)].map((_, i) => C(-200 + i * 50, -225 + Math.pow((i - 4) / 4, 2) * 120, 6, tr)).join('');
const nath = C(-20, 80, 17, 'none', 6, GOLD) + L('M-36,72 Q-110,60 -168,20', GOLD, 4), bindis = [-1, 1].map(d => [0, 1, 2].map(i => C(d * (46 + i * 26), -112 - i * 2, 5, '#fff')).join('')).join('') + C(0, -96, 11, '#c22f45');
const bride = (o, t) => person({ who: 'riya', cloth: RED, mole: 1, blush: 1, over: veil(RED, GOLD) + nath + bindis, seed: 3, ...o }, t);
const maa = (o, t) => person({ who: 'riya', id: 'maa', hair: '#8d8794', skin: '#bd8662', cloth: '#5d4a86', mole: 0, over: veil('#6f5a9c', '#e7d9a8') + L('M-126,44 q-12,24 -4,46 M126,44 q12,24 4,46 M-40,-128 h80 M-32,-142 h64', '#8f5f43', 5), seed: 8, ...o }, t);
const turban = P('M-204,-70 C-230,-250 -100,-316 10,-306 C140,-304 226,-220 204,-70 C120,-140 -110,-140 -204,-70Z', '#e0a52f', 9) + L('M-190,-110 C-90,-220 60,-240 190,-190 M-150,-200 C-50,-270 60,-280 150,-250', '#a8641f', 7) + C(0, -170, 22, '#c22f45', 7) + P('M0,-196 C-34,-270 -10,-330 10,-356 C40,-310 30,-250 0,-196Z', '#fff4d8', 7);
const seh = [-1, 1].map(d => [0, 1, 2].map(i => L(`M${d * (120 + i * 28)},-120 V${40 + i * 40}`, '#ffbf3f', 9)).join('')).join('');
function mandap(t) {
  let s = R(-200, -200, 1480, 2400, '#6b2142'); for (let i = 0; i < 9; i++) s += P(`M${-120 + i * 160},-200 q50,700 0,1500 h84 q50,-800 0,-1500Z`, '#7f2b4e', 0);
  for (const x of [40, 960]) { s += R(x, 200, 80, 1300, '#e0ae55', 10, 9); for (let i = 0; i < 16; i++) s += C(x + 40 + S(i * 1.1 + t) * 26, 230 + i * 74, 26, i % 2 ? '#ff9d2e' : '#ffc23f', 5) }
  s += P('M-60,120 H1140 V250 Q990,340 840,250 T540,250 T240,250 T-60,250Z', '#c22f45', 9) + L('M-60,250 Q90,340 240,250 T540,250 T840,250 T1140,250', GOLD, 14) + garland(t, -20, 130, 1120, 26) + lights(t, 370, 11, 40);
  return s + R(-200, 1260, 1480, 1000, '#4a1a34', 0, 8);
}
const havan = (t, x, y, k) => g(x, y, k, 0, flame(t, -40, 0, 1.1) + flame(t + 3, 44, 4, 1) + flame(t + 1, 0, -6, 1.6) + P('M-130,0 H130 L96,96 H-96Z', '#9b4a2b', 9) + L('M-118,30 H118', GOLD, 8));
const hugeRing = (k, t) => `<ellipse rx="62" ry="66" fill="none" stroke="${OUT}" stroke-width="34"/><ellipse rx="62" ry="66" fill="none" stroke="#cfd6de" stroke-width="18"/>` + L('M-56,30 q20,40 56,34 M40,-54 q24,14 22,44', '#6b4a33', 16) + C(0, -76, 20, '#ff8fb0', 8) + g(24, -98, k * (.6 + .3 * S(t * 6)), 0, P('M0,-52 L8,-8 L52,0 L8,8 L0,52 L-8,8 L-52,0 L-8,-8Z', '#fff', 0));
const glass = R(-420, -720, 840, 1440, 'url(#mirror)') + P('M-420,-300 L120,-720 L300,-720 L-420,-100Z', '#fff', 0, OUT, 'opacity=".07"');
const riyaBack = (x, y, s, r, t) => g(x, y, s, r, P('M-62,222 C-190,236 -292,300 -312,520 L-330,1400 L330,1400 L312,520 C292,300 190,236 62,222Z', '#7a2940', 9) + hairBack(t, '#2b1826') + P('M-196,-60 C-206,-170 -110,-236 0,-228 C110,-236 206,-170 196,-60 L170,300 H-170Z', '#2b1826', 0) + L('M-90,-160 C-120,-40 -100,120 -120,260 M10,-180 C10,-40 20,120 0,280 M100,-150 C120,-20 100,120 110,240', '#5a3b52', 9));
const dark = a => R(0, 0, 1080, 1920, '#0a1230', 0, 0, OUT, `opacity="${a}"`);
const big = (x, y, sz, s, c = '#fff', k = 1) => g(x, y, k, 0, TX(0, 0, sz, s, c, 400, 'middle', 'A', OL));
const cta2 = (t, f0) => { const tp = f0 + .95, done = t > tp, pr = 1 - .1 * Math.max(0, 1 - Math.abs(t - tp) / .12), h = clamp((t - f0 - .25) / .6), o = done ? clamp(1 - (t - tp - .25) / .3) : clamp(h * 3);
  return g(540, 1090, pop(t - f0) * pr, 0, R(-205, -52, 410, 104, done ? '#2fae86' : '#d8324a', 52, 8) + TX(0, 21, 56, done ? 'FOLLOWING ✓' : '+ FOLLOW KARO', '#fff', 400, 'middle', 'A')) + (o > 0 ? `<g opacity="${o}">` + g(lerp(880, 700, ease(h)), lerp(1330, 1180, ease(h)), .9, -28, L('M0,0 V150', OUT, 62) + R(-62, 80, 124, 130, OUT, 46) + L('M0,0 V150', '#d39a76', 46) + R(-54, 88, 108, 114, '#d39a76', 40) + L('M0,-4 v14', '#7a2a1c', 40)) + '</g>' : '') };

Object.assign(SH, {
  bride(t, u, p, T) {
    const c = lerp(T.n2[0], T.n2[1], .04), z = t > c, v = t - c, hit = t > lerp(T.n2[0], T.n2[1], .5), k = z ? 1.55 + .12 * ease(v / 2.4) : 1 + .05 * u;
    let s = cam(mandap(t), z ? 1.25 : 1 + .03 * u, 540, 860);
    if (!z) s += maa({ x: 845, y: 800, s: .82, mouth: 'wobble', look: [-.9, .25], wide: 1.2, pupil: 12, brow: [.9, .9], browA: [-14, 14], sweat: 1 }, t);
    s += cam(bride({ x: z ? 500 : 400, y: 900, s: 1.22, mouth: 'smile', look: z ? [0, 0] : [-.2, .4], brow: [.3, .3], lid: z ? .12 : .2, noblink: z }, t), k, z ? 560 : 540, z ? 930 : 860);
    if (z) { const q = pop(v - .15), px = 540 + (500 + 104 * 1.22 - 560) * k, py = 860 + (900 + 84 * 1.22 - 930) * k; s += g(px, py, q * (1 + .06 * S(t * 9)), 0, C(0, 0, 58, 'none', 13, hit ? '#ff3b4f' : GOLD)) + g(px + 74, py - 78, q, 0, L('M96,-96 L6,-6 M6,-6 l58,-6 M6,-6 l6,-58', OUT, 30) + L('M96,-96 L6,-6 M6,-6 l58,-6 M6,-6 l6,-58', hit ? '#ff3b4f' : GOLD, 15)); if (hit) s += R(0, 0, 1080, 1920, '#7a0018', 0, 0, OUT, `opacity="${.22 + .1 * S(t * 12)}"`) }
    else s += big(540, 318, 84, 'SHEESHE SE BAHAR', '#fff', pop(u + .2)) + big(540, 420, 92, 'KAUN AAYA?', '#ffd057', pop(u + .1));
    return s + g(60, 130, 1, -2, R(0, 0, 200, 80, GOLD, 14, 7) + TX(100, 60, 54, 'PART 2', '#1b1420', 400, 'middle', 'A'));
  },
  back(t, u, p, T) {   // continues Part 1's last frame: hand on the glass, light comes back, Riya steps away
    const lt = lerp(T.n3[0], T.n3[1], .64), on = t > lt && !(t - lt < .5 && Math.floor((t - lt) * 16) % 3 == 1), st = ease((t - T.n4[0] + .1) / .6), al = t > lt;
    const inn = glass + person({ who: 'riya', id: 'rf', mole: 1, x: -30, y: -120, s: 1.12, mouth: al ? 'flat' : 'scream', look: al ? [-.5, .3] : [0, 0], wide: 1.2, pupil: al ? 14 : 9, brow: [.8, .8], browA: [-10, 10], noblink: 1 }, t) + g(225, 190, 1.2, 6, palm(t, { mud: 1 })) + arm('M205,430 Q260,700 250,1300', '#8e2f48', 0, 112) + (on ? '' : R(-420, -720, 840, 1440, '#0b1a3a', 0, 0, OUT, 'opacity=".45"'));
    return cam(bedroom(t, on ? 1 : .12), 1.05) + cam(mirrorFrame(610, 830, 720, 1080, inn), 1.02 + .04 * p) + riyaBack(170 - 60 * st + S(t * 50) * 2 * st, 1250 + 150 * st, 1.2 + .25 * st, -4 - 8 * st, t) + (on ? '' : dark(.35)) + tag('PICHLI RAAT', 60, 120);
  },
  stays(t, u, p, T) {
    const h = lerp(T.n5[0], T.n5[1], .5), hit = t > h, z = hit ? 1.5 + .1 * clamp(t - h) : 1.06 + .05 * p;
    const inn = glass + person({ who: 'riya', id: 'rf', mole: 1, x: 0, y: -90, s: 1.12, mouth: hit ? 'smile' : 'flat', look: [0, 0], pupil: hit ? 10 : 15, wide: hit ? 1.12 : 1, lid: 0, brow: hit ? [-.3, -.3] : [0, 0], browA: hit ? [12, -12] : [0, 0], noblink: 1, shadowEyes: hit, tilt: hit ? 9 : 0 }, t);
    return cam(bedroom(t, hit ? .4 : .9), 1.05) + cam(mirrorFrame(540, 830, 760, 1100, inn), z, 540, 760) + dark(hit ? .22 : .05);
  },
  ring(t, u, p, T) {
    const c = lerp(T.n6[0], T.n6[1], .36), up = ease((t - T.n6[0]) / 1.3), cl = t > c + .15;
    if (cl) { const v = t - c - .15; return R(0, 0, 1080, 1920, 'url(#mirror)') + cam(g(560, 1010, 2.5, S(t * 2) * 2, palm(t, { mud: 1 })) + g(540, 850, 1.7 * pop(v), S(t * 3) * 5, hugeRing(1, t)), 1 + .06 * v) + P('M-420,900 L720,-100 L960,-100 L-420,1160Z', '#fff', 0, OUT, 'opacity=".06"') + dark(.12) }
    const inn = glass + person({ who: 'riya', id: 'rf', mole: 1, x: -60, y: -110, s: 1.08, mouth: 'smile', look: [.5, .5], pupil: 11, brow: [0, 0], browA: [10, -10], noblink: 1, tilt: 7 }, t) + g(215, lerp(640, 170, up), 1.1, 8, palm(t, { mud: 1 })) + arm(`M200,${lerp(860, 390, up)} Q250,900 250,1400`, '#8e2f48', 0, 104) + g(215, lerp(620, 150, up), .6, 0, hugeRing(1, t));
    return cam(bedroom(t, .35), 1.05) + cam(mirrorFrame(540, 830, 760, 1100, inn), 1.08 + .05 * p, 540, 800) + riyaBack(60, 1420, 1.3, -12, t) + dark(.15);
  },
  rainring(t, u, p) {
    const o = ease((u - .3) / .6), box = R(-80, -40, 160, 104, '#d23b45', 10, 8) + R(-12, -40, 24, 104, GOLD, 0, 6) + g(0, -52 - 20 * o, 1, -28 * o, R(-90, -34, 180, 42, '#e5525a', 8, 8)) + (o > .3 ? C(0, -90, 130, 'url(#warm)') + g(0, -106, .62 * o, 0, hugeRing(1, t)) : '');
    const fr = arm('M-290,620 Q-270,700 -100,520', '#5b8bb1') + arm('M290,620 Q270,700 100,520', '#5b8bb1') + g(0, 430, 1.3, 0, box) + g(-104, 480, .85, 0, fist('#a86f4b')) + g(104, 480, .85, 0, fist('#a86f4b'));
    return cam(road(t, .2 + p * .2), 1.05) + cam(person({ who: 'aarav', x: 540, y: 660, s: 1.12, mouth: 'smile', look: [0, .9], brow: [.7, .7], browA: [-14, 14], tear: .2, front: fr, seed: 7 }, t), 1 + .08 * p) + rain(t, 110, .45) + tag('6 MAHINE PEHLE', 60, 120);
  },
  mudbox(t, u, p) {
    const s = R(-200, -200, 1480, 2400, '#5b4130') + P('M-200,300 Q200,200 560,330 T1280,280 V-200 H-200Z', '#4a3324', 0) + E(560, 1060, 470, 190, '#33406a', 10) + E(480, 1020, 210, 60, '#4c5c90') + P('M60,560 q160,-60 280,30 M760,480 q120,-40 240,30 M40,1350 q200,-60 320,30', 'none', 9, '#3b291d') + g(380, 850, 1.9, -14, gift()) + P('M250,930 q130,50 280,-10 l10,60 q-160,60 -300,10Z', '#4a3324', 0) + g(760, 960, 1.35, 20, hugeRing(1, t));
    let q = ''; for (let i = 0; i < 9; i++) { const k = (t * 1.4 + rnd(i)) % 1; q += `<ellipse cx="${200 + rnd(i + 3) * 720}" cy="${950 + rnd(i + 7) * 220}" rx="${50 * k}" ry="${18 * k}" fill="none" stroke="#b9d2f5" stroke-width="5" opacity="${1 - k}"/>` }
    return cam(s + q, 1.05 + .1 * p) + rain(t, 110, .4) + dark(.2);
  },
  msg(t, u, p, T, M) {
    const m = T.n9[1] + .2, on = t > m, bz = u < 1.1 && (u % .6) < .45 ? S(t * 170) * 7 : 0;
    let c = R(-212, -452, 424, 904, 'url(#scr)') + R(-212, -452, 424, 150, '#24515a') + tinyAarav(-150, -362, .15, t) + TX(-100, -365, 34, 'Aarav') + TX(-100, -328, 21, on ? 'online' : 'recording audio...', '#7ff0b5');
    c += R(-190, -270, 330, 96, '#f1ecd4', 20, 5) + TX(-168, -232, 25, 'Bahut khoobsurat', '#23202e', 900) + TX(-168, -198, 25, 'lag rahi ho', '#23202e', 900);
    if (on) { const pl = clamp((t - T.a1[0]) / (T.a2[1] - T.a1[0])); let w = ''; for (let i = 0; i < 22; i++) { const h = 12 + 46 * rnd(i + 2) * (i / 22 < pl ? .8 + .5 * M : .8); w += R(-88 + i * 11.4, -h / 2, 6, h, i / 22 < pl ? '#2fae86' : '#9b988c', 3) } c += g(-192, -90, pop(t - m), 0, R(0, 0, 384, 150, '#f1ecd4', 24, 5) + C(46, 66, 30, '#2fae86', 5) + P('M38,50 l24,16 l-24,16Z', '#fff', 0) + g(186, 66, 1, 0, w) + TX(92, 130, 18, '0:07', '#7b7a76') + TX(364, 130, 18, '2:07 AM', '#7b7a76', 700, 'end')) }
    c += R(-192, 384, 300, 52, '#24515a', 26) + TX(-166, 419, 22, 'Message', '#9fc0c2') + C(158, 410, 28, '#2fae86');
    return cam(bedroom(t, .45), 1.12) + cam(person({ who: 'riya', x: 315, y: 1010, s: .98, mouth: on ? 'sad' : 'flat', look: [.9, -.3], brow: [.8, .8], browA: on ? [-18, 18] : [0, 0], wide: 1.12, glow: 1, tear: on ? .4 : null, seed: 2 }, t) + bigPhone(790 + bz, 790, .94, 5 + bz * .3, c), 1 + .05 * p, 600, 830);
  },
  ghost(t, u, p, T, M) {   // he is standing right behind her
    const gh = person({ who: 'aarav', id: 'gh', ghost: 1, shadowEyes: 1, cloth: '#466a83', hair: '#10131d', x: 760, y: 640, s: 1.12, mouth: 'talk', mo: M * .7, look: [-.6, .7], pupil: 12, brow: [.4, .4], browA: [-18, 18], tilt: -4, noblink: 1, tear: .2, seed: 7 }, t);
    return cam(bedroom(t, .25), 1.12) + C(760, 660, 560, 'url(#cold)', 0, OUT, 'opacity=".5"') + `<g opacity="${.94 * clamp(u / .35)}">` + cam(gh, 1 + .1 * p) + '</g>' + cam(person({ who: 'riya', x: 340, y: 1000, s: 1.12, mouth: 'wobble', look: [0, .8], wide: 1.15, pupil: 13, brow: [.9, .9], browA: [-16, 16], glow: 1, tear: .5, seed: 2, front: arm('M-280,580 Q-300,800 -60,690', '#5d2236') + g(0, 600, 1.05, 0, phoneBack()) + g(-60, 660, .95, 10, fist('#a97659', 1)) }, t), 1 + .04 * p) + dark(.18);
  },
  turn(t, u, p, T) {
    const q = ease((t - lerp(T.n10[0], T.n10[1], .45)) / .45);
    return cam(bedroom(t, .3), 1.15, 540 + 120 * q) + cam(person({ who: 'riya', x: lerp(480, 560, q), y: 850, s: 1.4, mouth: 'wobble', look: [lerp(-.2, 1.1, q), lerp(.7, -.05, q)], wide: 1.2, pupil: 11, brow: [.9, .9], browA: [-16, 16], sweat: 1, tear: .3, tilt: 9 * q, shake: 2.5, noblink: 1, seed: 2 }, t), 1 + .08 * p) + dark(.24);
  },
  prints(t, u, p, T) {
    let s = R(-200, -200, 1480, 2400, '#241a38') + R(-200, 740, 1480, 1500, '#3b2c46') + L('M-200,740 H1280', '#5b4568', 18); for (let i = -7; i < 8; i++) s += L(`M${540 + i * 90},740 L${540 + i * 420},2000`, '#2f2239', 6);
    s += R(350, 170, 380, 570, '#0a0f24', 6, 16, '#6e4d3a') + `<clipPath id="dr"><rect x="358" y="178" width="364" height="560"/></clipPath><g clip-path="url(#dr)">` + moon(600, 330, 38) + rain(t, 60, .4) + '</g>' + P('M350,170 L170,110 L170,850 L350,740Z', '#7a5440', 10) + C(200, 490, 13, GOLD, 5) + P('M362,740 H718 L980,1500 H100Z', '#8fc4ff', 0, OUT, 'opacity=".10"');
    for (let i = 0; i < 8; i++) { const w = clamp((u - .15 - i * .36) / .12); if (!w) continue; const k = Math.pow(i / 7, 1.35), y = 800 + 480 * k, z = .42 + .95 * k, d = i % 2 ? 1 : -1; s += g(540 + d * (34 + 74 * k), y, z * (1 + .25 * (1 - w)), -d * 5, `<g opacity="${w * .9}">` + P('M-26,-52 C-34,-10 -16,8 -30,36 C-34,66 36,66 32,34 C24,6 32,-14 24,-52 C16,-78 -18,-78 -26,-52Z', '#7fb2dc', 5, '#1c2f4a') + [-26, -11, 3, 16, 27].map((x, j) => C(x, 74 - Math.abs(j - 1.5) * 3, 9 - j, '#7fb2dc', 4, '#1c2f4a')).join('') + E(-6, -20, 7, 22, '#e4f3ff', 0, 'opacity=".7"') + '</g>', z * .74) }
    const e = t > T.n12[0]; return cam(s, 1.02 + .06 * p + (e ? .12 * ease((t - T.n12[0]) / .5) : 0), 540, e ? 700 : 860) + dark(.12);
  },
  grab(t, u, p, T, M, J) {
    const v = t - J.grab, w = t - J.pull, b = v > .75;
    if (w > .12) return SH.black();
    if (v < 0) return cam(bedroom(t, .25), 1.05) + cam(mirrorFrame(540, 800, 700, 1060, glass + [1, 2, 3].map(i => `<ellipse rx="${(u * 190 + i * 110) % 420}" ry="${(u * 210 + i * 120) % 460}" fill="none" stroke="#9fc4ff" stroke-width="7" opacity=".4"/>`).join('')), 1.05 + .16 * p, 540, 800) + riyaBack(120, 1420, 1.3, -8, t) + dark(.2);
    if (!b) { const k = pop(v + .05), q = S(t * 95) * 24 * clamp(1 - v / .5); let sp = ''; for (let i = 0; i < 14; i++) { const a = rnd(i) * 6.28, d = 160 + v * 900 * (.6 + rnd(i + 5)); sp += g(540 + Math.cos(a) * d, 800 + S(a) * d, .8 + rnd(i), a * 60 + t * 200, P('M-24,10 L0,-28 L22,14Z', '#bfe3ff', 6)) }
      return cam(bedroom(t, .3), 1.05) + cam(mirrorFrame(540, 800, 700, 1060, glass), 1.2, 540, 800, q, q * .6) + g(540 + q, 1000, 1.2 + 2.1 * k, -6, arm('M0,130 V900', '#8e2f48', 0, 116) + palm(t, { mud: 1 })) + sp + (v < .1 ? R(0, 0, 1080, 1920, '#fff', 0, 0, OUT, 'opacity=".8"') : '') }
    const z = v - .75, d = Math.max(.2, J.pull - J.grab - .75), q = ease(z / d), hand = (x, r) => g(x, 330, .8, r, palm(t, { mud: 1 }));
    return cam(bedroom(t, .3), 1.05) + cam(mirrorFrame(540, 800, 700, 1060, glass), 1.15, 540, 800) + g(lerp(540, 540, q), lerp(880, 800, q), lerp(1.42, .12, q * q), S(t * 40) * 5 + 60 * q * q, person({ who: 'riya', x: 0, y: 0, s: 1, mouth: 'scream', wide: 1.3, pupil: 8, brow: [1, 1], browA: [-14, 14], noblink: 1, shake: 9, seed: 2, front: hand(-190, 24) + hand(190, -24) }, t)) + dark(.15 + .5 * q);
  },
  wedding(t, u, p, T) {
    let f = ''; for (let i = 0; i < 26; i++) { const y = (rnd(i) * 1900 + t * (150 + 90 * rnd(i + 4))) % 1900; f += g(rnd(i + 9) * 1080 + S(t * 2 + i) * 30, y, .8 + rnd(i) * .5, t * 90 + i * 50, P('M0,-16 C16,-8 14,12 0,18 C-14,12 -16,-8 0,-16Z', i % 3 ? '#ff5d7a' : '#ffb03a', 4)) }
    const b = t > lerp(T.n14[0], T.n14[1], .42) - .05, z = b ? 1.12 + .08 * ease((t - T.n14[0]) / 3) : 1.02;
    return cam(mandap(t), z * .92) + cam(person({ who: 'aarav', id: 'gr', clean: 1, skin: '#c08a66', x: 790, y: 800, s: 1, cloth: '#e8d6ae', mouth: 'grin', look: [-.7, .2], brow: [.4, .4], over: turban + seh, seed: 12 }, t) + bride({ x: 370, y: 850, s: 1.05, mouth: b ? 'smile' : 'flat', look: b ? [0, 0] : [.3, .7], lid: b ? 0 : .3, noblink: b, pupil: b ? 12 : 17 }, t), z, b ? 440 : 540, 850) + havan(t, 700, 1300, .95) + f;
  },
  inside(t, u, p, T, M) {
    const sp = t > T.r1[0] - .1, v = t - T.r1[0], z = sp ? 1.22 + .05 * v / 3 : .92 + .06 * u, hb = a => sp ? Math.max(0, S(t * 12.5 + a)) : 0;
    const inn = glass + R(-420, -720, 840, 1440, '#060b1c', 0, 0, OUT, 'opacity=".45"') + person({ who: 'riya', id: 'rl', x: 0, y: -80, s: 1.08, mouth: sp ? 'talk' : 'sad', mo: M, look: sp ? [clamp(v / 2 - .3, -.3, .9), .1] : [0, .1], wide: 1.2, pupil: 12, brow: [1, 1], browA: [-18, 18], tear: .3, noblink: 1, shake: sp ? 2 : 0, seed: 2 }, t) + g(-245, 190 - 10 * hb(0), 1.0 + .14 * hb(0), -6, palm(t)) + g(245, 190 - 10 * hb(PI), 1.0 + .14 * hb(PI), 6, palm(t)) + [-245, 245].map((x, i) => C(x, 150, 90 + 90 * hb(i * PI), 'none', 6, '#cfe6ff', `opacity="${.5 * hb(i * PI)}"`)).join('') + P('M-420,-300 L120,-720 L200,-720 L-420,-200Z', '#fff', 0, OUT, 'opacity=".10"');
    let s = cam(bedroom(t, .95), 1.05) + cam(mirrorFrame(540, 800, 760, 1100, inn), z, 540, 760);
    if (sp) s += g(lerp(-160, 1130, clamp((v + .1) / 4)), 1330 + Math.abs(S(t * 5)) * -14, 1.15, 0, P('M-62,222 C-190,236 -292,300 -312,520 L-330,1400 L330,1400 L312,520 C292,300 190,236 62,222Z', '#5d4a86', 9) + P('M-236,460 C-280,60 -262,-272 0,-272 C262,-272 280,60 236,460 Q0,540 -236,460Z', '#6f5a9c', 9) + L('M-236,440 Q0,520 236,440', '#e7d9a8', 14) + L('M-120,-150 C-150,60 -130,240 -140,400 M20,-190 C20,60 30,240 10,430 M130,-130 C150,60 130,240 140,390', '#584684', 9));
    return s;
  },
  night(t, u, p, T) {
    const m = T.g1[0] - .2, on = t > m, bz = on && t - m < .45 ? S(t * 170) * 7 : 0;
    let c = R(-212, -452, 424, 904, '#0c1430') + C(90, -40, 260, 'url(#cold)', 0, OUT, 'opacity=".35"') + TX(0, -230, 150, '2:07', '#fff', 700, 'middle') + TX(0, -180, 27, 'har raat', '#a9b9dc', 700, 'middle');
    if (on) c += g(0, -40, pop(t - m), 0, R(-194, -70, 388, 160, '#f1ecd4', 26, 5) + tinyAarav(-146, -22, .15, t) + TX(-100, -26, 28, 'Aarav', '#23202e', 900) + TX(-172, 34, 27, 'Bahut khoobsurat lag', '#23202e', 700) + TX(-172, 68, 27, 'rahi ho', '#23202e', 700));
    const inn = glass + R(-420, -720, 840, 1440, '#060b1c', 0, 0, OUT, 'opacity=".55"') + person({ who: 'riya', id: 'rl', x: -10, y: -60, s: .92, mouth: 'sad', look: [1, .3], wide: 1.1, pupil: 13, brow: [.9, .9], browA: [-18, 18], tear: .3, glow: on, seed: 2 }, t) + g(190, 250, .85, 6, palm(t));
    return cam(bedroom(t, .22), 1.05) + cam(mirrorFrame(330, 800, 560, 980, inn), 1 + .04 * p) + g(800 + bz, 800, .86, 5 + bz * .3, bigPhone(0, 0, 1, 0, c)) + dark(.12);
  },
  vote(t, u, p, T) {
    const a = lerp(T.n17[0], T.n17[1], .18), b = lerp(T.n17[0], T.n17[1], .62), f0 = T.n19[0] + .5, bt = (y, k, c, em, s, r) => g(540, y, k, r, R(-300, -88, 600, 176, c, 34, 11) + C(-212, 0, 56, '#fff', 8) + em + TX(56, 42, 116, s, '#fff', 400, 'middle', 'A'));
    const inn = glass + `<g opacity=".35">` + g(0, 330, .9, 0, muds(t)) + '</g>';
    let s = cam(R(-200, -200, 1480, 2400, '#191731') + garland(t, -40, 40, 1160, 60) + mirrorFrame(540, 830, 800, 1140, inn), 1 + .03 * p) + big(540, 400, 88, 'RIYA KO KYA MILE?', '#ffd057', pop(u));
    if (t > a) s += bt(570, pop(t - a) * (1 + .02 * S(t * 7)), '#d8324a', L('M-236,-22 l48,44 M-188,-22 l-48,44', '#d8324a', 17), 'SAZA', -2);
    if (t > b) s += bt(800, pop(t - b) * (1 + .02 * S(t * 7 + 2)), '#2f8a6d', P('M-212,30 C-262,-6 -238,-40 -212,-14 C-186,-40 -162,-6 -212,30Z', '#2f8a6d', 0), 'MAAFI', 2);
    if (t > T.n18[0]) s += big(540, 965, 56, 'COMMENT KARO', '#fff', pop(t - T.n18[0]));
    return s + (t > f0 ? cta2(t, f0) : '');
  }
});
