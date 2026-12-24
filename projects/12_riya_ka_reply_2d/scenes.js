// Riya Ka Reply, 2D: every frame is drawn as SVG from the time t. draw(t) is called by render.js.
const OUT = '#17121f', S = Math.sin, PI = Math.PI;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, p) => a + (b - a) * p;
const ease = p => { p = clamp(p); return p * p * (3 - 2 * p) };
const pop = u => { u = clamp(u / .38); return u >= 1 ? 1 : 1 + 2.2 * Math.pow(u - 1, 3) + 1.2 * Math.pow(u - 1, 2) };  // overshoot
const rnd = i => { const x = S(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x) };
const g = (x, y, s, r, b, sy) => `<g transform="translate(${x} ${y}) rotate(${r || 0}) scale(${s} ${sy ?? s})">${b}</g>`;
const P = (d, f, w = 8, st = OUT, x = '') => `<path d="${d}" fill="${f}" stroke="${st}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${x}/>`;
const L = (d, st, w, x = '') => P(d, 'none', w, st, x);
const C = (x, y, r, f, w = 0, st = OUT, e = '') => `<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" stroke="${st}" stroke-width="${w}" ${e}/>`;
const E = (x, y, rx, ry, f, w = 0, e = '') => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${f}" stroke="${OUT}" stroke-width="${w}" ${e}/>`;
const R = (x, y, w, h, f, r = 0, sw = 0, st = OUT, e = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" stroke="${st}" stroke-width="${sw}" ${e}/>`;
const TX = (x, y, s, t, f = '#fff', w = 700, a = 'start', fam = 'M', e = '') => `<text x="${x}" y="${y}" font-family="${fam}" font-weight="${w}" font-size="${s}" fill="${f}" text-anchor="${a}" ${e}>${t}</text>`;
const LG = (id, a, b, x2 = 0, y2 = 1) => `<linearGradient id="${id}" x1="0" y1="0" x2="${x2}" y2="${y2}">${[[0, a], [1, b]].map(([o, c]) => `<stop offset="${o}" stop-color="${c.slice(0, 7)}" stop-opacity="${c.length > 7 ? parseInt(c.slice(7), 16) / 255 : 1}"/>`).join('')}</linearGradient>`;
const RG = (id, c, a) => `<radialGradient id="${id}"><stop offset="0" stop-color="${c}" stop-opacity="${a}"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient>`;
const DEFS = '<defs>' + LG('night', '#20204a', '#3d3566') + LG('plum', '#3a2547', '#5a3b5e') + LG('fade', '#12101c00', '#12101cf2') + LG('maroon', '#a23a52', '#6b2038') + LG('green', '#2f8a6d', '#1c5548') + LG('blue', '#6f9fc4', '#446f96')
  + LG('road', '#262a44', '#14162a') + LG('storm', '#141a36', '#33406a') + LG('scr', '#1c3b45', '#152733') + LG('mirror', '#2b4468', '#152238') + LG('teal', '#2f6a68', '#1d4249') + LG('dark', '#07080f', '#101422')
  + RG('warm', '#ffc56b', .75) + RG('white', '#ffffff', 1) + RG('cold', '#8fc4ff', .6) + RG('red', '#ff3b3b', .8)
  + `<clipPath id="hR"><path d="${'M-178,-20 C-180,-150 -100,-208 0,-208 C100,-208 180,-150 178,-20 C176,90 92,192 0,196 C-92,192 -176,90 -178,-20Z'}"/></clipPath><clipPath id="hA"><path d="M-176,-20 C-180,-150 -100,-208 0,-208 C100,-208 180,-150 176,-20 C176,110 118,186 0,190 C-118,186 -176,110 -176,-20Z"/></clipPath></defs>`;

// ---------- characters ----------
const HEAD = { riya: 'M-178,-20 C-180,-150 -100,-208 0,-208 C100,-208 180,-150 178,-20 C176,90 92,192 0,196 C-92,192 -176,90 -178,-20Z', aarav: 'M-176,-20 C-180,-150 -100,-208 0,-208 C100,-208 180,-150 176,-20 C176,110 118,186 0,190 C-118,186 -176,110 -176,-20Z' };
function blinkAt(t, seed) { const c = 2.7 + rnd(seed) * 1.2, u = (t + rnd(seed + 5) * c) % c; return u < .16 ? S(u / .16 * PI) : 0 }
function eye(x, o, t, skin) {
  const id = 'e' + Math.round(x + 500) + (o.id || o.who), b = Math.max(o.lid || 0, o.noblink ? 0 : blinkAt(t, o.seed || 1)), rr = 42 * (o.wide || 1), lk = o.look || [0, 0];
  let s = `<clipPath id="${id}"><circle cx="${x}" cy="-8" r="${rr}"/></clipPath>` + C(x, -8, rr, o.eyeCol || '#fdf8ef', 7);
  s += `<g clip-path="url(#${id})">` + C(x + lk[0] * 17, -8 + lk[1] * 17, (o.pupil || 17), '#1b1420') + C(x + lk[0] * 17 + 6, -14 + lk[1] * 17, 5.5, '#fff');
  if (b > 0) s += R(x - 60, -8 - rr - 6, 120, (rr * 2 + 8) * b, skin, 0, 6);
  s += '</g>' + C(x, -8, rr, 'none', 7);
  if (o.who == 'riya') { const d = x < 0 ? -1 : 1; s += L(`M${x - rr * .98},-14 Q${x},${-20 - rr * 1.28} ${x + rr * .98},-14`, OUT, 11) + L(`M${x + d * rr * .95},-16 l${d * 22},-14 M${x + d * rr * .72},-38 l${d * 20},-20`, OUT, 7) }
  return s;
}
function mouth(m, o) {
  const y = 112;
  if (m == 'talk') { const k = clamp(o, .0, 1); if (k < .12) return L(`M-26,${y} Q0,${y + 5} 26,${y}`, OUT, 8); return `<g>${E(0, y + 4, 24 + 10 * k, 7 + 27 * k, '#5b1622', 7)}${k > .45 ? E(0, y + 12 + 14 * k, 15 + 6 * k, 9 * k, '#d9646e') + R(-15, y - 22 * k, 30, 9, '#fff', 3) : ''}</g>` }
  if (m == 'smile') return L(`M-46,${y - 6} Q0,${y + 40} 50,${y - 14}`, OUT, 8) + L(`M50,${y - 14} l10,-7`, OUT, 7);
  if (m == 'grin') return P(`M-52,${y - 12} Q0,${y - 2} 52,${y - 12} Q36,${y + 46} 0,${y + 46} Q-36,${y + 46} -52,${y - 12}Z`, '#5b1622', 7) + P(`M-42,${y - 7} Q0,${y} 42,${y - 7} L36,${y + 9} Q0,${y + 15} -36,${y + 9}Z`, '#fff', 0);
  if (m == 'smirk') return L(`M-34,${y + 8} Q6,${y + 18} 44,${y - 14}`, OUT, 8);
  if (m == 'sad') return L(`M-38,${y + 20} Q0,${y - 16} 38,${y + 20}`, OUT, 8);
  if (m == 'angry') return P(`M-42,${y + 18} Q0,${y - 18} 42,${y + 18} Q0,${y + 6} -42,${y + 18}Z`, '#fff', 7) + L(`M-14,${y - 1} v13 M14,${y - 1} v13`, OUT, 4);
  if (m == 'scream') return E(0, y + 10, 46, 62 + 5 * S(o * 60), '#4a0f1c', 8) + P(`M-30,${y - 30} Q0,${y - 42} 30,${y - 30} L26,${y - 18} Q0,${y - 26} -26,${y - 18}Z`, '#fff', 0) + E(0, y + 48, 26, 18, '#d9646e');
  if (m == 'wobble') return L(`M-34,${y + 8} q8.5,${-14 - 3 * S(o * 30)} 17,0 t17,0 t17,0 t17,0`, OUT, 8);
  return L(`M-28,${y} h56`, OUT, 8);
}
function head(o, t) {
  const f = o.who == 'riya', ghost = o.ghost, skin = ghost ? '#8fa3ad' : (o.skin || (f ? '#d39a76' : '#a86f4b')), hair = o.hair || (f ? '#3a2130' : '#1f1a2b'), cl = f ? 'hR' : 'hA', br = o.brow || [0, 0];
  let s = '';
  for (const d of [-1, 1]) s += E(d * 180, 8, 28, 38, skin, 8) + L(`M${d * 178},-6 q${d * 16},14 ${d * 2},28`, OUT, 5);
  s += P(HEAD[o.who == 'riya' ? 'riya' : 'aarav'], skin, 9);
  s += `<g clip-path="url(#${cl})">` + P('M70,-230 C40,-60 60,90 20,220 L240,220 L240,-230Z', '#1a0d1e', 0, OUT, 'opacity=".20"');
  if (!f && !o.clean) s += P('M-200,44 C-150,70 -84,70 -52,74 Q0,52 52,74 C84,70 150,70 200,44 L200,230 L-200,230Z', '#241a22', 0, OUT, 'opacity=".33"');
  if (o.blush) s += E(-104, 62, 34, 20, '#e0605f', 0, 'opacity=".35"') + E(104, 62, 34, 20, '#e0605f', 0, 'opacity=".35"');
  if (o.glow) s += E(0, 190, 210, 190, 'url(#cold)', 0, 'opacity=".8"');
  if (ghost) s += P('M-150,20 q40,-10 52,22 q26,20 4,48 q-10,40 -50,30 q-50,-30 -40,-60Z', '#5a4232', 0) + C(-60, 118, 10, '#5a4232') + C(112, -90, 13, '#5a4232') + L('M96,40 l26,34 l-12,22', '#4d626c', 6);
  s += '</g>';
  if (o.shadowEyes) s += E(-74, 4, 60, 58, '#2b3943', 0, 'opacity=".6"') + E(74, 4, 60, 58, '#2b3943', 0, 'opacity=".6"');
  s += eye(-74, o, t, skin) + eye(74, o, t, skin);
  const bw = f ? 13 : 21;
  s += g(-74, -82 - br[0] * 24, 1, (o.browA || [0, 0])[0], L('M-44,6 Q-4,-16 42,2', f ? OUT : hair, bw)) + g(74, -82 - br[1] * 24, 1, (o.browA || [0, 0])[1], L('M-42,2 Q4,-16 44,6', f ? OUT : hair, bw));
  if (!f) s += L('M88,-104 l12,28', skin, 9);
  s += L('M4,14 C20,44 26,66 2,68', OUT, 7) + mouth(o.mouth, o.mo ?? t);
  if (f && o.mole !== 0) s += C(o.mole ? 104 : -104, 84, o.mole ? 9 : 7, '#2b1520');
  if (o.tear != null) { const k = (t * .8 + o.tear) % 1; s += P(`M${-92},${36 + k * 110} q-16,28 0,36 q16,-8 0,-36Z`, '#a9e0ff', 5, OUT, `opacity="${k > .85 ? (1 - k) / .15 : 1}"`) + L('M-112,44 q18,12 38,6', '#a9e0ff', 6) }
  if (o.sweat) { const k = (t * .7) % 1; s += P(`M132,${-120 + k * 80} q-16,28 0,36 q16,-8 0,-36Z`, '#a9e0ff', 5) }
  if (f) {
    s += P('M0,-168 C-60,-160 -140,-110 -160,40 C-186,90 -214,60 -206,-20 C-214,-170 -110,-236 0,-228Z', hair, 9) + P('M0,-168 C60,-160 140,-110 160,40 C186,90 214,60 206,-20 C214,-170 110,-236 0,-228Z', hair, 9);
    s += L('M-160,-80 C-140,-150 -90,-190 -40,-200 M150,-90 C134,-150 90,-186 60,-196', '#74506a', 8, 'opacity=".7"') + L('M0,-226 V-150', '#ffcf5a', 6) + C(0, -140, 13, '#ffcf5a', 5) + C(0, -140, 5, '#c22f45');
    for (const d of [-1, 1]) s += g(d * 186, 52, 1, S(t * 3 + d) * 7, L('M0,0 v14', '#ffcf5a', 5) + P('M-18,38 Q-18,12 0,12 Q18,12 18,38Z', '#ffcf5a', 5) + C(-11, 45, 5, '#ffcf5a', 3) + C(0, 47, 5, '#ffcf5a', 3) + C(11, 45, 5, '#ffcf5a', 3));
  } else {
    s += P('M-190,-26 C-206,-120 -176,-206 -120,-224 C-130,-250 -92,-262 -72,-240 C-52,-274 -6,-268 4,-244 C34,-272 80,-256 84,-230 C126,-240 150,-206 146,-190 C190,-160 200,-90 186,-26 C172,-60 168,-92 148,-116 C120,-92 96,-128 74,-128 C52,-96 22,-134 0,-130 C-26,-98 -52,-140 -78,-128 C-104,-100 -130,-120 -148,-112 C-168,-90 -174,-56 -190,-26Z', hair, 9);
    s += L('M-130,-176 q24,-30 62,-34 M-20,-214 q36,-14 66,4', ghost ? '#5b7683' : '#4d4566', 8, 'opacity=".8"');
    if (ghost) s += P('M-60,-130 C-70,-70 -40,-60 -44,-26 C-24,-60 -30,-90 -22,-126Z M20,-130 C12,-90 34,-84 30,-54 C48,-84 46,-100 52,-124Z', hair, 7);
    if (ghost) for (let i = 0; i < 3; i++) { const k = (t * .9 + i * .37) % 1; s += P(`M${[-44, 30, 140][i]},${[-26, -54, -100][i] + k * 260} q-11,20 0,26 q11,-6 0,-26Z`, '#a9e0ff', 4, OUT, `opacity="${1 - k}"`) }
  }
  return s;
}
function hairBack(t, c = '#3a2130') { const w = S(t * 1.6) * 12, v = S(t * 1.6 + 1) * 10; return P(`M-196,-60 C-250,80 -190,170 -238,290 C-262,370 ${-216 + w},440 ${-190 + w},478 C${-120 + w},500 -60,450 0,440 C60,450 ${120 + v},500 ${190 + v},478 C${216 + v},440 262,370 238,290 C190,170 250,80 196,-60 C150,-230 -150,-230 -196,-60Z`, c, 9) }
function body(o, t) {
  const f = o.who == 'riya', c = o.cloth || (f ? 'url(#maroon)' : 'url(#blue)');
  let s = P('M-54,150 L-58,240 Q0,280 58,240 L54,150Z', o.ghost ? '#7f939d' : (f ? '#c48a67' : '#97613f'), 8);
  s += P('M-62,222 C-190,236 -292,300 -312,520 L-330,1400 L330,1400 L312,520 C292,300 190,236 62,222 Q0,292 -62,222Z', c, 9);
  s += P('M150,262 C250,300 300,360 312,520 L330,1400 L190,1400 C210,900 220,480 150,262Z', '#120a1c', 0, OUT, 'opacity=".25"');
  if (f) { s += L('M-66,226 Q0,304 66,226', '#ffcf5a', 12) + L('M0,280 V520', '#ffcf5a', 9); for (let i = 0; i < 6; i++) s += C(0, 306 + i * 40, 8, '#fff1c4', 4); for (let i = 0; i < 9; i++) for (let j = 0; j < 5; j++) s += C(-240 + i * 60 + (j % 2) * 30, 380 + j * 130, 5, '#ffcf5a', 0, OUT, 'opacity=".5"') }
  else { s += P('M-62,220 L-104,262 L-46,330 L0,276 L46,330 L104,262 L62,220 Q0,290 -62,220Z', o.ghost ? '#54778f' : '#86b3d3', 8) + L('M0,290 V1000', OUT, 6); for (let i = 0; i < 7; i++) s += C(16, 350 + i * 90, 8, '#e8f1f7', 4); s += L('M70,470 h110 v100 q-55,30 -110,0Z', OUT, 6) + L('M-50,232 Q0,282 50,232', OUT, 6);
    if (o.ghost) s += P('M-200,420 q60,-40 100,20 q30,60 -30,80 q-90,10 -70,-100Z M90,640 q70,-20 80,40 q-20,70 -80,30Z', '#5a4232', 0) }
  return s;
}
function arm(d, c, skin, w = 92) { return L(d, OUT, w + 16) + L(d, c, w) }
const cf = o => o.cloth == 'url(#green)' ? '#287a61' : (o.who == 'riya' ? '#8e2f48' : '#5b8bb1');
// open palm, fingers up
function palm(t, o = {}) {
  const sk = o.skin || '#d39a76', f = [[-62, -60, -84, -190], [-24, -80, -30, -232], [18, -80, 24, -226], [56, -62, 76, -178], [-66, 20, -138, -50]], q = w => c => f.map(a => `M${a[0]},${a[1]} L${a[2]},${a[3]}`).join(' '), d = q()();
  let s = L('M0,40 V170', OUT, 96) + L(d, OUT, 56) + R(-82, -80, 164, 168, OUT, 56) + L('M0,40 V170', sk, 80) + L(d, sk, 40) + R(-74, -72, 148, 152, sk, 50);
  const m = o.mud ? '#4a3324' : '#7a2a1c';
  if (o.mud) { s += P('M-60,-40 q50,-50 110,10 q20,60 -30,80 q-80,20 -80,-90Z', m, 0) + f.map(a => C(a[2], a[3], 17, m)).join(''); for (let i = 0; i < 4; i++) s += L(`M${-50 + i * 34},60 v${60 + 90 * ((t * .3 + i * .27) % 1)}`, m, 12) }
  else { s += f.map(a => L(`M${lerp(a[0], a[2], .82)},${lerp(a[1], a[3], .82)} L${a[2]},${a[3]}`, m, 38) + C(lerp(a[0], a[2], .55), lerp(a[1], a[3], .55), 6, m)).join('') + C(0, 6, 34, 'none', 7, m) + C(0, 6, 15, m); for (let i = 0; i < 10; i++) s += C(S(i * PI / 5) * 50, 6 + Math.cos(i * PI / 5) * 50, 6, m); s += L('M-40,118 h80 M-40,136 h80', m, 8) }
  if (o.ring) { const k = 1 + .25 * S(t * 7); s += L('M34,-128 L6,-130', '#ffcf5a', 12) + g(20, -150, 1.15, 0, P('M-22,-6 L-12,-22 L12,-22 L22,-6 L0,20Z', '#d9f6ff', 6) + L('M-22,-6 H22 M-8,-6 L0,18 L8,-6', OUT, 3)) + g(40, -186, k, t * 40, P('M0,-52 L8,-8 L52,0 L8,8 L0,52 L-8,8 L-52,0 L-8,-8Z', '#fff', 0)) }
  return s;
}
function fist(sk, mehndi) { return R(-56, -48, 112, 96, sk, 40, 8) + L('M-24,-44 v34 M4,-46 v36 M30,-42 v30', OUT, 6) + (mehndi ? C(-38, -34, 8, '#7a2a1c') + C(-10, -38, 8, '#7a2a1c') + C(18, -38, 8, '#7a2a1c') + L('M-40,18 h80', '#7a2a1c', 8) : '') }
const phoneBack = () => R(-62, -108, 124, 216, '#1b2233', 24, 8) + C(-30, -72, 14, '#3b4866', 4) + C(-30, -36, 14, '#3b4866', 4);
const gift = (x = 0) => R(-70, -46, 140, 100, '#d23b45', 10, 8) + R(-80, -66, 160, 36, '#e5525a', 8, 8) + R(-12, -66, 24, 120, '#ffcf5a', 0, 6) + P('M0,-66 C-50,-120 -70,-80 0,-66 C50,-120 70,-80 0,-66Z', '#ffcf5a', 7);
function person(o, t) {  // o.x,o.y = head centre
  const br = S(t * 2.1 + (o.seed || 0)) * 5, tl = (o.tilt || 0) + S(t * 1.2 + (o.seed || 0)) * 1.6, sh = o.shake ? S(t * 70) * o.shake : 0;
  return g(o.x + sh, o.y, o.s, o.lean || 0, (o.who == 'riya' ? g(0, br, 1, tl * .5, hairBack(t, o.hair)) : '') + g(0, br * .4, 1, 0, body(o, t)) + g(0, br, 1, tl, head(o, t) + (o.over || '')) + (o.front || ''));
}

// ---------- sets ----------
const moon = (x, y, r) => C(x, y, r * 2.6, 'url(#cold)') + C(x, y, r, '#e9e6d6') + C(x - r * .3, y - r * .2, r * .2, '#cfcab8') + C(x + r * .35, y + r * .3, r * .14, '#cfcab8');
function lights(t, y, n, sag, c = '#ffd98a', x0 = -60, x1 = 1140) { let s = L(`M${x0},${y} Q${(x0 + x1) / 2},${y + sag * 2} ${x1},${y}`, OUT, 5); for (let i = 0; i <= n; i++) { const p = i / n, x = lerp(x0, x1, p), yy = y + 4 * sag * p * (1 - p) + 14, k = .65 + .35 * S(t * 3 + i * 1.9); s += C(x, yy + 8, 46, 'url(#warm)', 0, OUT, `opacity="${k}"`) + E(x, yy + 8, 11, 15, c, 4) } return s }
function garland(t, x, y, w, h) { let s = ''; for (let i = 0; i < 15; i++) { const p = i / 14; s += C(x + w * p, y + 4 * h * p * (1 - p) + S(t * 1.5 + i * .5) * 3, 21, i % 2 ? '#ff9d2e' : '#ffbf3f', 5) } return s }
function bedroom(t, on = 1) {
  let s = R(-200, -200, 1480, 2400, 'url(#plum)'); for (let i = 0; i < 8; i++) s += L(`M${-60 + i * 170},-200 V1300`, '#6d4a70', 3, 'opacity=".35"');
  s += R(70, 330, 330, 470, '#1b1e44', 14, 12, '#7a4b5d') + moon(180, 470, 48) + L('M235,336 V794 M76,565 H394', '#7a4b5d', 12); for (let i = 0; i < 9; i++) s += C(90 + rnd(i) * 290, 350 + rnd(i + 40) * 420, 3, '#fff', 0, OUT, `opacity="${.4 + .6 * Math.abs(S(t * 2 + i))}"`);
  s += P('M40,300 C110,480 60,700 90,860 L20,860 L20,300Z M430,300 C370,480 420,700 380,860 L450,860 L450,300Z', '#8c3550', 8) + L('M10,300 H460', '#ffcf5a', 14);
  s += L('M800,300 q0,-30 20,-34', OUT, 7) + L('M700,360 L800,300 L900,360', OUT, 9) + g(800, 350, 1, S(t * .9) * 1.4, P('M-70,0 L70,0 L62,150 L-62,150Z', '#c22f45', 8) + P('M-62,170 L62,170 C120,330 170,470 180,620 Q0,680 -180,620 C-170,470 -120,330 -62,170Z', '#c22f45', 8) + L('M-174,580 Q0,640 174,580', '#ffcf5a', 16) + L('M-110,400 Q0,440 110,400', '#ffcf5a', 7) + [...Array(9)].map((_, i) => C(-120 + i * 30, 520 + S(i) * 14, 8, '#ffcf5a')).join(''));
  s += lights(t, 150, 12, 60) + garland(t, -40, 60, 560, 40) + garland(t, 540, 60, 580, 40);
  s += P('M-200,1180 H1280 V2200 H-200Z', '#3a2a4d', 8) + P('M-60,1090 Q540,1000 1140,1090 V1500 H-60Z', '#e9d9c8', 9) + P('M-60,1230 Q540,1150 1140,1230 V2000 H-60Z', '#77405e', 9);
  return s + (on < 1 ? R(-200, -200, 1480, 2400, '#05060d', 0, 0, OUT, `opacity="${1 - on}"`) : '');
}
function skyline(y, c, w, t) { let s = ''; for (let i = 0; i < 13; i++) { const h = 120 + rnd(i + 3) * 300, x = -120 + i * 105; s += R(x, y - h, 100, h + 40, c, 0, 0); for (let a = 0; a < 3; a++) for (let b = 0; b < Math.floor(h / 48); b++) if (rnd(i * 31 + a * 7 + b) > .5) s += R(x + 16 + a * 26, y - h + 18 + b * 46, 13, 20, w, 0, 0, OUT, `opacity="${.5 + .3 * S(t + i + b)}"`) } return s }
function rooftop(t) { let s = R(-200, -200, 1480, 2400, 'url(#night)'); for (let i = 0; i < 40; i++) s += C(rnd(i) * 1080, rnd(i + 90) * 640, 2 + rnd(i + 7) * 2, '#fff', 0, OUT, 'opacity=".7"'); return s + moon(860, 330, 56) + skyline(920, '#292550', '#ffd98a', t) + R(-200, 900, 1480, 1400, '#4a3454') + R(-200, 880, 1480, 36, '#6e4d70', 0, 8) }
const strings = t => lights(t, 210, 11, 80) + lights(t + 2, 430, 12, 60, '#ffb3a0');
function rain(t, n, a = .5) { let s = ''; for (let i = 0; i < n; i++) { const v = 2100 + rnd(i) * 1100, y = (rnd(i + 200) * 2300 + v * t) % 2300 - 200, x = rnd(i + 400) * 1250 - 80 + y * .06, l = 50 + rnd(i + 9) * 70; s += `M${x.toFixed()},${y.toFixed()} l${(-l * .06).toFixed()},${(-l).toFixed()} ` } return L(s, '#b9d2f5', 4, `opacity="${a}"`) }
function road(t, p) { let s = R(-200, -200, 1480, 2400, 'url(#storm)'); for (let i = 0; i < 4; i++) { const x = (i * 420 + t * 30) % 1700 - 300; s += P(`M${x},300 q40,-90 130,-70 q60,-80 160,-20 q110,-20 110,90Z`, '#28325a', 0) } s += P('M-200,900 Q100,800 300,870 T760,850 T1280,880 V1100 H-200Z', '#10152c', 0) + R(-200, 960, 1480, 1300, '#1b2038') + P('M430,960 L650,960 L1500,2200 L-420,2200Z', 'url(#road)', 8); for (let i = 0; i < 6; i++) { const k = Math.pow((i + p * 2) / 6 % 1, 2); s += P(`M${540 - 5 - 26 * k},${960 + 1150 * k} h${10 + 52 * k} l${8 * k + 2},${24 + 130 * k} h${-14 - 68 * k}Z`, '#c9c7b5', 0, OUT, 'opacity=".7"') } return s }
const flame = (t, x, y, s) => g(x, y, s, S(t * 9) * 5, C(0, -30, 170, 'url(#warm)', 0, OUT, `opacity="${.75 + .25 * S(t * 13)}"`) + P(`M0,0 C-40,-20 -26,-60 ${S(t * 11) * 8},${-108 - 9 * S(t * 17)} C26,-60 40,-20 0,0Z`, '#ff9d2e', 6) + P('M0,-4 C-18,-14 -12,-34 0,-56 C12,-34 18,-14 0,-4Z', '#fff0a8', 0));
function truck(x, y, s, gl) { return g(x, y, s, 0, C(-150, 60, 420 * gl, 'url(#white)', 0, OUT, 'opacity=".85"') + C(150, 60, 420 * gl, 'url(#white)', 0, OUT, 'opacity=".85"') + R(-230, -330, 460, 470, '#b5533c', 24, 10) + R(-190, -270, 380, 150, '#22304f', 12, 8) + R(-230, -390, 460, 66, '#e0a52f', 12, 10) + R(-180, -90, 360, 90, '#5a2c2a', 8, 8) + L('M-170,-66 h340 M-170,-44 h340 M-170,-22 h340', '#e0a52f', 7) + C(-150, 60, 52, '#fff9d8', 9) + C(150, 60, 52, '#fff9d8', 9) + R(-90, 40, 180, 50, '#e0a52f', 8, 7)) }
// big phone, screen 420x860 around its centre
function bigPhone(x, y, s, r, scr) { return g(x, y, s, r, R(-236, -476, 472, 952, '#0e1220', 66, 12, '#aab4d6') + `<clipPath id="phoneClip"><rect x="-212" y="-452" width="424" height="904" rx="48"/></clipPath><g clip-path="url(#phoneClip)">` + scr + '</g>' + R(-62, -440, 124, 26, '#0e1220', 13)) }
const tinyAarav = (x, y, s, t) => `<clipPath id="tA"><circle cx="0" cy="-10" r="215"/></clipPath>` + g(x, y, s, 0, C(0, -10, 222, '#ffcf5a') + `<g clip-path="url(#tA)">` + R(-230, -240, 460, 460, '#4f8a8a') + body({ who: 'aarav' }, 0) + head({ who: 'aarav', id: 'tiny', mouth: 'smile', noblink: 1 }, 0) + '</g>');
function mirrorFrame(x, y, w, h, inside) { return g(x, y, 1, 0, `<clipPath id="mi"><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="${w * .3}"/></clipPath>` + R(-w / 2 - 46, -h / 2 - 46, w + 92, h + 92, '#b07a35', w * .34, 10) + R(-w / 2 - 22, -h / 2 - 22, w + 44, h + 44, '#e0ae55', w * .32, 6) + [...Array(18)].map((_, i) => { const a = i / 18 * 2 * PI; return '' }).join('') + g(0, -h / 2 - 52, 1, 0, P('M-120,10 C-90,-60 -40,-30 0,-90 C40,-30 90,-60 120,10Z', '#e0ae55', 9) + C(0, -22, 18, '#c22f45', 6)) + `<g clip-path="url(#mi)">${inside}</g>` + R(-w / 2, -h / 2, w, h, 'none', w * .3, 9)) }

// ---------- shots ----------
const cam = (b, z, fx = 540, fy = 860, dx = 0, dy = 0, r = 0) => `<g transform="translate(${540 + dx} ${860 + dy}) rotate(${r}) scale(${z}) translate(${-fx} ${-fy})">${b}</g>`;
const tag = (s, x = 60, y = 300) => g(x, y, 1, -2, R(0, 0, 60 + s.length * 28, 76, '#141226', 12, 5, '#ffcf5a') + TX(28, 52, 40, s, '#ffcf5a', 900));
const SH = {
  ring(t, u, p, T) {
    const snap = 3, a = u < snap, k = pop(u + .15), z = a ? 1 + .05 * u / snap : 1.75 + .14 * (u - snap) / 3;
    const fr = g(-205, 262, .95, 0, phoneBack()) + g(-215, 320, .9, 8, fist('#d39a76', 1)) + arm('M-218,420 Q-300,700 -290,1300', '#8e2f48') + L('M-262,398 L-176,408', '#ffcf5a', 14) + g(280, 170, .92, 8 + S(t * 2.4) * 3, palm(t, { ring: 1 })) + arm('M262,345 Q330,700 300,1300', '#8e2f48') + L('M218,322 L304,328', '#ffcf5a', 14);
    let s = cam(bedroom(t), lerp(1, z, .55)) + cam(person({ who: 'riya', x: 520, y: 880, s: 1.3 * k, mouth: a ? 'smile' : 'grin', look: a ? [-.5, .5] : [.7, .4], brow: [.35, .8], browA: [-4, 4], blush: 1, front: fr, seed: 2 }, t), z, a ? 540 : 800, a ? 860 : 1010);
    const fl = (u - snap) / .3; if (fl > 0 && fl < 1) s += R(0, 0, 1080, 1920, '#fff', 0, 0, OUT, `opacity="${1 - fl}"`);
    if (a) s += g(540, 330, pop(u + .2), 0, TX(0, 0, 76, 'USNE GAREEB BOLKE', '#fff', 400, 'middle', 'A', OL) + TX(0, 92, 76, 'CHHOD DIYA...', '#fff', 400, 'middle', 'A', OL) + TX(0, 192, 80, 'PAR REPLY ABHI BHI AAYA', '#ffd057', 400, 'middle', 'A', OL)); return s;
  },
  chat(t, u, p, T) {
    const m = T.v1c[0] - .12, ty = t > .35 + t - u && t < m, on = t >= m, bz = on && t - m < .45 ? S(t * 170) * 7 : 0;
    let c = R(-212, -452, 424, 904, 'url(#scr)') + R(-212, -452, 424, 150, '#24515a') + tinyAarav(-150, -362, .15, t) + TX(-100, -365, 34, 'Aarav') + TX(-100, -328, 21, ty ? 'typing...' : on ? 'online' : 'last seen 24 June', ty || on ? '#7ff0b5' : '#b9cfd2');
    c += R(-70, -270, 256, 330, '#1c7a63', 22, 5) + R(-56, -256, 228, 264, '#5a3b5e', 14) + `<clipPath id="pc"><rect x="-56" y="-256" width="228" height="264" rx="14"/></clipPath><g clip-path="url(#pc)">${g(56, -86, .62, 0, palm(0, { ring: 1 }))}</g>` + TX(170, 44, 18, '2:07 AM ✓✓', '#bfeee0', 700, 'end');
    if (ty) c += R(-190, 90, 130, 66, '#e9e3c9', 26, 5) + [0, 1, 2].map(i => C(-158 + i * 33, 123 - 9 * Math.max(0, S(t * 9 - i * .9)), 9, '#54606a')).join('');
    if (on) c += g(-190, 84, pop(t - m), 0, R(0, 0, 366, 150, '#f1ecd4', 24, 5) + TX(24, 54, 33, 'Bahut khoobsurat', '#23202e', 900) + TX(24, 96, 33, 'lag rahi ho', '#23202e', 900) + TX(344, 132, 18, '2:07 AM', '#7b7a76', 700, 'end'));
    c += R(-192, 384, 300, 52, '#24515a', 26) + TX(-166, 419, 22, 'Message', '#9fc0c2') + C(158, 410, 28, '#2fae86');
    const sc = on; return cam(bedroom(t, .55), 1.12) + cam(person({ who: 'riya', x: 315, y: 1010, s: .98, mouth: sc ? 'flat' : 'smirk', look: [.9, -.3], brow: sc ? [.7, .7] : [.2, .8], wide: sc ? 1.18 : 1, glow: 1, seed: 2 }, t) + bigPhone(790 + bz, 790 - 10 * S(t * 1.5), .94 * pop(u + .08), 5 + bz * .3, c), 1 + .05 * p, 600, 830);
  },
  black: () => R(0, 0, 1080, 1920, '#000'),
  garland(t, u, p, T) {
    let s = R(-200, -200, 1480, 2400, 'url(#teal)'); for (let i = 0; i < 7; i++) s += P(`M${rnd(i) * 1080},${200 + rnd(i + 5) * 1100} q40,-20 70,10 q-10,40 -50,30 q-40,0 -20,-40Z`, '#3f8582', 0, OUT, 'opacity=".5"');
    s += L('M540,250 L340,430 M540,250 L740,430', OUT, 7) + C(540, 250, 12, '#b9b9b9', 5);
    let f = R(-290, -330, 580, 700, '#8b5a33', 12, 11) + R(-250, -290, 500, 620, '#f3e8cf', 0, 7) + `<clipPath id="fr"><rect x="-222" y="-262" width="444" height="564"/></clipPath><g clip-path="url(#fr)">` + R(-222, -262, 444, 564, '#6e93a0') + g(0, 30, .92, 0, body({ who: 'aarav' }, 0) + head({ who: 'aarav', id: 'fr', mouth: 'smile', noblink: 1, look: [0, 0], brow: [.3, .3] }, 0)) + '</g>' + P('M-222,-262 L-60,-262 L-222,120Z', '#fff', 0, OUT, 'opacity=".12"');
    for (let i = 0; i < 25; i++) { const q = i / 24 * 2 - 1; f += C(q * 290, -290 + 560 * (1 - q * q) + S(t * 1.6 + i * .4) * 4, 27, i % 2 ? '#ff9d2e' : '#ffc23f', 6) }
    s += g(540, 770, 1, S(t * .8) * .7, f) + R(270, 1290, 540, 40, '#7a4b2b', 8, 9) + P('M430,1240 h220 q-20,52 -80,54 h-60 q-60,-2 -80,-54Z', '#d9a441', 9) + flame(t, 540, 1240, 1.05);
    for (let j = 0; j < 2; j++) { let d = `M${350 + j * 30},1180 `; for (let i = 1; i < 9; i++) d += `L${350 + j * 30 + S(t * 1.8 + i * .7 + j) * i * 5},${1180 - i * 75} `; s += L(`M${350 + j * 30},1290 V1180`, '#5a3521', 7) + L(d, '#dfe8ea', 9, 'opacity=".25"') }
    const h = T.v2a[0] + (T.v2a[1] - T.v2a[0]) * .62, z = t > h ? 1.28 : 1 + .06 * p, k = t > h && t - h < .3 ? S(t * 90) * 10 * (1 - (t - h) / .3) : 0; return cam(s, z, 540, lerp(870, 900, z > 1.2 ? 1 : 0), k) + R(0, 0, 1080, 1920, '#0a0a18', 0, 0, OUT, `opacity="${.18 + .05 * S(t * 11)}"`);
  },
  party(t, u, p, T) {
    let s = cam(rooftop(t), 1.03);
    const gs = [{ x: 130, h: '#241a2c', c: '#31365e', sk: '#b57c58' }, { x: 575, h: '#1d1626', c: '#6b2d55', sk: '#c98d6c' }, { x: 985, h: '#2b1c22', c: '#3c4a3e', sk: '#a86f4b' }], G = gs.map((o, i) => g(o.x, 625 + (i == 1 ? -20 : 0) + Math.abs(S(t * 7 + i * 1.3)) * -16, .52, S(t * 7 + i) * 3, body({ who: 'aarav', cloth: o.c }, t) + head({ who: 'aarav', id: 'g' + i, hair: o.h, skin: o.sk, clean: 1, mouth: 'grin', lid: .45, look: [i == 2 ? -.8 : .8, .6], brow: [.6, .6], seed: i + 11 }, t) + (i != 1 ? g(i ? -225 : 225, 220, .8, 0, phoneBack()) + g(i ? -225 : 225, 270, .8, 0, fist(o.sk)) + arm(i ? 'M-225,350 Q-290,600 -260,1200' : 'M225,350 Q290,600 260,1200', o.c) + (S(t * 5 + i * 2) > .93 ? C(i ? -225 : 225, 160, 260, 'url(#white)') : '') : ''))).join('');
    s += cam(G, 1.03 + .02 * p) + strings(t);
    const cr = arm('M-262,560 Q-250,700 40,650', '#287a61', 0, 86) + arm('M262,560 Q250,720 -60,690', '#287a61', 0, 86) + g(-110, 668, .8, 90, fist('#d39a76')) + g(90, 634, .8, -90, fist('#d39a76'));
    s += cam(person({ who: 'riya', x: 330, y: 900, s: .98, cloth: 'url(#green)', mouth: 'smirk', lid: .38, look: [.8, .2], brow: [-.1, .7], browA: [12, -4], front: cr, seed: 4 }, t), 1 + .05 * p);
    const hf = arm('M-280,620 Q-240,820 -80,740', '#5b8bb1', 0, 92) + arm('M280,620 Q240,820 80,740', '#5b8bb1', 0, 92) + g(0, 690, 1.05, S(t * 14) * 1.5, gift()) + g(-86, 720, .85, 0, fist('#a86f4b')) + g(86, 720, .85, 0, fist('#a86f4b'));
    s += cam(person({ who: 'aarav', x: lerp(860, 800, ease(u / .5)), y: 990, s: 1.12 * pop(u), mouth: 'sad', look: [-.4, .8], brow: [.5, .5], browA: [-20, 20], tear: .3, tilt: 5, front: hf, seed: 7 }, t), 1 + .08 * p); return s + tag('6 MAHINE PEHLE');
  },
  cold(t, u, p, T, M) {
    const b = t >= T.v3b[0] - .1, z = b ? 1.42 + .05 * p : 1.02 + .06 * p, k = pop(b ? t - T.v3b[0] + .1 : u);
    const pt = b ? '' : L('M205,330 L70,268', OUT, 58) + g(215, 338, .95, -10, fist('#d39a76')) + L('M200,328 L70,268', '#d39a76', 42) + arm('M262,420 Q340,700 310,1300', '#287a61') + L('M216,402 L304,392', '#ffcf5a', 14);
    return cam(rooftop(t), 1.15) + cam(strings(t), 1.2) + cam(person({ who: 'riya', x: 610, y: 830, s: 1.36 * (.94 + .06 * k), cloth: 'url(#green)', mouth: 'talk', mo: M, lid: b ? .46 : .34, look: [-.7, .7], brow: [-.2, 1], browA: [14, -8], tilt: -4 + 3 * M, front: pt, seed: 4 }, t), z, 560, 800) + g(130, 1290, 1.5, 4 + S(t * 2), P('M-54,150 L-58,260 H58 L54,150Z', '#7d5039', 8) + P('M-62,222 C-190,236 -292,300 -312,520 L-330,1400 L330,1400 L312,520 C292,300 190,236 62,222Z', '#456f96', 9) + E(182, 8, 28, 38, '#8a5a3e', 8) + P('M-190,-26 C-206,-120 -176,-206 -120,-224 C-130,-250 -92,-262 -72,-240 C-52,-274 -6,-268 4,-244 C34,-272 80,-256 84,-230 C126,-240 150,-206 146,-190 C190,-160 200,-90 180,-10 C176,110 110,186 0,190 C-118,186 -176,110 -190,-26Z', '#1f1a2b', 9) + L('M-110,-150 q40,-50 110,-50 M40,-190 q50,6 80,40', '#4d4566', 8));
  },
  rain(t, u, p) {
    const q = Math.pow(p, 3.2), w = Math.abs(S(t * 5.2)) * -14, sh = p > .6 ? S(t * 80) * 9 * (p - .6) : 0;
    let s = cam(road(t, p) + truck(820 - 220 * q, 900 + 100 * q, .34 + 1.7 * q, .75 + 1.3 * p), 1 + .1 * p);
    const fr = arm('M-280,560 Q-250,740 -80,640', '#5b8bb1') + arm('M280,560 Q250,740 80,640', '#5b8bb1') + g(0, 590, 1.05, S(t * 14) * 1.5, gift()) + g(-86, 620, .85, 0, fist('#a86f4b')) + g(86, 620, .85, 0, fist('#a86f4b'));
    s += cam(person({ who: 'aarav', x: 400 + sh, y: 900 + w, s: 1.12, mouth: 'sad', look: [-.2, .8], brow: [.4, .4], browA: [-20, 20], tear: .1, tilt: 6 + S(t * 5.2) * 2, front: fr, seed: 7 }, t), 1 + .16 * p) + rain(t, 130, .5);
    const f = clamp((p - .86) / .13); return s + (f ? R(0, 0, 1080, 1920, '#fff', 0, 0, OUT, `opacity="${f}"`) : '');
  },
  mud(t, u, p) {
    if (u < .3) return SH.black(); const v = u - .3;
    let s = R(-200, -200, 1480, 2400, 'url(#storm)') + R(-200, 620, 1480, 1700, '#1b2038') + P('M640,620 L760,620 L2100,1900 L300,1900Z', 'url(#road)', 8) + P('M-200,900 Q60,830 330,880 T800,860 T1280,880 V2200 H-200Z', '#5b4130', 9) + E(840, 1420, 260, 60, '#33406a') + E(130, 1290, 190, 44, '#33406a') + P('M-100,1120 q180,-60 300,40 M60,1400 q160,-40 300,60', 'none', 8, '#33241b');
    const c = 1 - .35 * ease(v / 2); s += g(740 + 30 * v, 640, 1.0 * c, 0, C(-90, 0, 150, 'url(#red)') + C(90, 0, 150, 'url(#red)') + R(-150, -110, 300, 150, '#23283f', 34, 9) + R(-104, -94, 208, 60, '#0f1426', 14) + R(-128, -18, 60, 30, '#ff4040', 8, 6) + R(68, -18, 60, 30, '#ff4040', 8, 6));
    s += g(380, 1010, .84, -24, R(-150, -270, 300, 540, '#10141f', 40, 12, '#aab4d6') + R(-126, -236, 252, 472, (S(t * 17) > -.6 ? '#cfe9ff' : '#5f7f9a'), 20) + L('M-20,-60 L-126,-190 M-20,-60 L90,-236 M-20,-60 L126,20 M-20,-60 L30,236 M-20,-60 L-126,110 M-70,-122 L30,-140 L60,-20 L0,60 L-80,20Z', '#1b2233', 7)) + TX(0, 0, 0, '');
    s += g(790, 1130, 1.25, 12, gift()) + g(640, 1230, 1, 0, E(0, 0, 44, 30, 'none', 26) + `<ellipse rx="44" ry="30" fill="none" stroke="#dfe6ee" stroke-width="13"/>` + C(0, -32, 13, '#ff8fb0', 6) + g(26, -44, .5 + .3 * S(t * 6), 0, P('M0,-52 L8,-8 L52,0 L8,8 L0,52 L-8,8 L-52,0 L-8,-8Z', '#fff', 0)));
    for (let i = 0; i < 7; i++) s += g(250 + rnd(i) * 520, 1250 + rnd(i + 3) * 110, .7 + rnd(i) * .5, rnd(i) * 360, P('M-24,10 L0,-28 L22,14Z', '#bfe3ff', 6, OUT, 'opacity=".9"')); return cam(s, 1.16 - .1 * p, 540, 900) + rain(t, 90, .42);
  },
  angry(t, u, p, T) {
    const b = t >= T.v4d[0] - .08, tp = b ? Math.max(0, S(t * 13)) * 16 : 0;
    const fr = arm('M-280,580 Q-300,800 -90,700', '#8e2f48') + g(-20, 600, 1.05, -4, phoneBack()) + g(-80, 660, .95, 10, fist('#d39a76', 1)) + arm('M280,580 Q330,790 110,690', '#8e2f48') + g(74, 640 + tp, .95, -12, fist('#d39a76', 1));
    const q = b ? '' : [0, 1].map(i => { const k = pop(u - .3 - i * .25); return u > .3 + i * .25 ? g([190, 890][i], [560, 470][i] + S(t * 3 + i) * 10, k, [-14, 12][i], TX(0, 0, 190, '?', '#ffd057', 400, 'middle', 'A', OL)) : '' }).join('');
    const st = b ? g(800, 560, 1 + .12 * S(t * 12), 0, L('M-34,-12 Q-10,-10 -12,-34 M12,-34 Q10,-10 34,-12 M34,12 Q10,10 12,34 M-12,34 Q-10,10 -34,12', '#ff4b4b', 15)) : '';
    return cam(bedroom(t, .72), 1.1) + cam(person({ who: 'riya', x: 540, y: b ? 830 : 860, s: b ? 1.45 : 1.2, mouth: b ? 'angry' : 'flat', look: [0, .8], brow: b ? [-.7, -.7] : [-.3, .7], browA: b ? [22, -22] : [12, -4], glow: 1, shake: b ? 4 : 0, front: fr, seed: 2 }, t), 1 + .05 * p) + q + st;
  },
  calling(t, u, p, T) { return callScene(t, u, p, T, 1) },
  callblack(t, u, p, T) { return callScene(t, u, p, T, 1 + .85 * ease(p)) },
  dread(t, u, p) {
    const e = clamp((p - .38) / .1), bl = blinkAt(t, 33) > .5 ? .08 : 1, yy = 520;
    let s = cam(bedroom(t, .12), 1.1);
    s += cam(g(850, yy + 20, 1.0, 0, `<g opacity="${.55 + .45 * e}">` + [['#3a4d7c', 12], ['#04050b', 0]].map(([c, w]) => P('M-80,150 L-62,222 C-190,236 -292,300 -312,520 L-330,1400 L330,1400 L312,520 C292,300 190,236 62,222 L80,150Z', c, w, c) + P(HEAD.aarav, c, w, c) + P('M-190,-26 C-206,-120 -176,-206 -120,-224 C-130,-250 -92,-262 -72,-240 C-52,-274 -6,-268 4,-244 C34,-272 80,-256 84,-230 C126,-240 190,-160 186,-26Z', c, w, c)).join('') + '</g>' + (e ? [-66, 66].map(x => E(x, -8, 34, 34 * e * bl, '#f4f7ff') + (bl > .5 ? C(x - 12, 2, 9 * e, '#000') : '')).join('') : '')), 1 + .1 * p);
    s += cam(person({ who: 'riya', x: 420, y: 930, s: 1.22, mouth: 'wobble', look: [.1 + (p > .75 ? .8 : 0), p > .75 ? -.3 : .8], wide: 1.2, pupil: 11, brow: [.9, .9], browA: [-16, 16], glow: 1, sweat: 1, tear: .5, shake: 3.5, noblink: 1, seed: 2, front: arm('M-280,580 Q-300,800 -60,690', '#5d2236') + g(0, 600, 1.05, 0, phoneBack()) + g(-60, 660, .95, 10, fist('#a97659', 1)) }, t), 1 + .06 * p); return s + R(0, 0, 1080, 1920, '#0a1230', 0, 0, OUT, 'opacity=".28"');
  },
  aarav(t, u, p, T, M) {
    const r = clamp(u / 1), z = 1 + .3 * ease(p), fl = .88 + .12 * rnd(Math.floor(t * 12)), nr = Math.min(Math.abs(u - .5), Math.abs(t - T.v6b[0]), Math.abs(1 - p) * 8) < .14;
    let s = R(0, 0, 1080, 1920, 'url(#dark)') + C(540, 800, 800, 'url(#cold)', 0, OUT, 'opacity=".28"');
    s += cam(person({ who: 'aarav', ghost: 1, shadowEyes: 1, cloth: '#466a83', hair: '#10131d', x: 540, y: 850, s: 1.42, mouth: 'talk', mo: M * .7, look: [0, 0], pupil: 12, brow: [.1, .1], browA: [-12, 12], tilt: -3, noblink: 1, seed: 7 }, t), z, 540, 830);
    let n = ''; for (let i = 0; i < 26; i++) n += `M0,${((i * 76 + t * 120) % 1980).toFixed()} H1080 `; s += L(n, '#9fc4ff', 3, 'opacity=".10"') + R(0, 0, 1080, 1920, '#000', 0, 0, OUT, `opacity="${1 - r * fl}"`);
    s += TX(540, 215, 54, 'Aarav', '#fff', 900, 'middle') + TX(540, 268, 32, '00:' + String(Math.floor(t - T.v5b[0] - .15) + 1).padStart(2, '0'), '#c7d2e6', 700, 'middle');
    if (nr) { const o = (rnd(Math.floor(t * 20)) - .5) * 130; s = `<g transform="translate(${o} 0)">${s}</g>`; for (let i = 0; i < 9; i++) { const y = rnd(i + Math.floor(t * 20)) * 1900; s += R(0, y, 1080, 14 + rnd(i) * 60, ['#ff3b6b', '#3bd0ff', '#fff'][i % 3], 0, 0, OUT, 'opacity=".35"') } } return s;
  },
  lightsoff(t, u, p, T, M, J) {
    const lo = J.lightOut;
    if (t >= lo) { const v = t - lo; if (v < .18) return SH.black(); const b = v > .55 && v < .68 ? .08 : 1; return R(0, 0, 1080, 1920, '#020308') + [-105, 105].map(x => E(540 + x, 850, 62, 62 * b, '#fdf8ef') + (b > .5 ? C(540 + x + clamp((v - .7) * 6, 0, 1) * 26, 850, 17, '#111') : '')).join('') }
    const k = t - (lo - .75), on = k > 0 && Math.floor(k * 17) % 3 == 0 ? .2 : 1;
    return cam(bedroom(t, on), 1.1) + cam(person({ who: 'riya', x: 540, y: 880, s: 1.3, mouth: 'wobble', look: [k > 0 ? S(t * 6) * .9 : 0, -.7], wide: 1.15, pupil: 13, brow: [.9, .9], browA: [-14, 14], sweat: 1, shake: 2.5, noblink: 1, seed: 2 }, t), 1 + .05 * p) + (on < 1 ? R(0, 0, 1080, 1920, '#05060d', 0, 0, OUT, 'opacity=".72"') : '');
  },
  mirror(t, u, p, T) {
    const h = T.v7b[0] + .95, v = t - h, hit = v > 0, k = hit ? pop(v + .12) : 0, q = hit && v < .4 ? S(t * 95) * 26 * (1 - v / .4) : 0;
    const inn = R(-420, -640, 840, 1280, 'url(#mirror)') + P('M-420,-300 L120,-640 L300,-640 L-420,-100Z', '#fff', 0, OUT, 'opacity=".07"') + person({ who: 'riya', id: 'rf', x: hit ? -30 : -10, y: hit ? -120 : -60, s: hit ? 1.18 : .92, mouth: hit ? 'scream' : 'flat', look: [0, hit ? 0 : .1], wide: hit ? 1.3 : 1, pupil: hit ? 9 : 17, brow: hit ? [1, 1] : [0, 0], browA: hit ? [-14, 14] : [0, 0], noblink: 1, seed: 2 }, t) + (hit ? g(225, 190, 1.25 * k, 6, palm(t, { mud: 1 })) + arm('M205,440 Q260,700 250,1300', '#8e2f48', 0, 112) + L('M150,410 L264,420', '#ffcf5a', 14) + L('M225,190 m-150,-230 l-40,-60 M225,-90 v-70 M390,-20 l50,-50', '#fff', 9, `opacity="${clamp(1 - v)}"`) : '') + R(-420, -640, 840, 1280, '#0b1a3a', 0, 0, OUT, `opacity="${hit ? .12 : .42}"`);
    let s = cam(R(-200, -200, 1480, 2400, '#1c1a35') + garland(t, -40, 60, 1160, 60) + mirrorFrame(610, 850, 720, 1120, inn), hit ? 1.14 + .06 * v : 1 + .04 * p, 620, 850, q, q * .6);
    s += g(150 + (hit ? -70 : 0) + S(t * 60) * (hit ? 6 : 2), 1270, 1.2, hit ? -8 : 0, P('M-62,222 C-190,236 -292,300 -312,520 L-330,1400 L330,1400 L312,520 C292,300 190,236 62,222Z', '#5d2236', 9) + g(196, 60, 1, S(t * 9) * 9, L('M0,0 v14', '#ffcf5a', 5) + P('M-18,38 Q-18,12 0,12 Q18,12 18,38Z', '#ffcf5a', 5)) + hairBack(t, '#2b1826') + P('M-196,-60 C-206,-170 -110,-236 0,-228 C110,-236 206,-170 196,-60 L170,300 H-170Z', '#2b1826', 0) + L('M-90,-160 C-120,-40 -100,120 -120,260 M10,-180 C10,-40 20,120 0,280 M100,-150 C120,-20 100,120 110,240', '#5a3b52', 9)); return s + R(0, 0, 1080, 1920, '#0a1230', 0, 0, OUT, `opacity="${hit ? .1 : .35}"`);
  },
  cta(t, u, p, T) {
    let inn = R(-420, -720, 840, 1440, 'url(#mirror)') + P('M-420,-300 L120,-720 L300,-720 L-420,-100Z', '#fff', 0, OUT, 'opacity=".07"') + g(0, 250, .98, 0, muds(t));
    const c0 = lerp(T.v7d[0], T.v7d[1], .55), f0 = T.v7e[0] + .9, tp = f0 + .95, done = t > tp;
    let s = cam(R(-200, -200, 1480, 2400, '#191731') + garland(t, -40, 40, 1160, 60) + mirrorFrame(540, 860, 760, 1180, inn), 1 + .05 * p);
    if (t >= c0) { const k = pop(t - c0), b = 1 + .03 * S(t * 7); s += g(540, 520, k, 0, TX(0, 0, 62, 'AAGE KI KAHANI', '#fff', 400, 'middle', 'A', OL)) + g(540, 640, k * b, -2, R(-235, -86, 470, 172, '#ffcf3f', 26, 10) + TX(0, 66, 150, 'PART 2', '#1b1420', 400, 'middle', 'A')) }
    if (t >= f0) { const pr = 1 - .1 * Math.max(0, 1 - Math.abs(t - tp) / .12);  // a fingertip taps FOLLOW and it turns into FOLLOWING
      s += g(540, 805, pop(t - f0) * pr * (done ? 1 : 1 + .03 * S(t * 9)), 0, R(-205, -52, 410, 104, done ? '#2fae86' : '#d8324a', 52, 8) + TX(0, 21, 56, done ? 'FOLLOWING ✓' : '+ FOLLOW KARO', '#fff', 400, 'middle', 'A'));
      const h = clamp((t - f0 - .25) / .6), o = done ? clamp(1 - (t - tp - .25) / .3) : clamp(h * 3); if (o > 0) s += `<g opacity="${o}">` + g(lerp(860, 690, ease(h)), lerp(1130, 905, ease(h)) + (Math.abs(t - tp) < .1 ? -14 : 0), 1, -28, L('M0,0 V150', OUT, 62) + R(-62, 80, 124, 130, OUT, 46) + L('M0,0 V150', '#d39a76', 46) + R(-54, 88, 108, 114, '#d39a76', 40) + L('M0,-4 v14', '#7a2a1c', 40)) + '</g>' }
    return s + R(0, 0, 1080, 1920, '#000', 0, 0, OUT, `opacity="${1 - clamp(u / .3)}"`);
  }
};
function muds(t) { const f = [[-62, -60, -96, -178], [-24, -80, -34, -224], [18, -80, 26, -220], [56, -62, 90, -170], [-66, 20, -146, -40]], c = '#6b4a33'; return L(f.map(a => `M${a[0]},${a[1]} L${a[2]},${a[3]}`).join(' '), c, 42) + R(-76, -74, 152, 150, c, 54) + C(8, 4, 30, '#3d5170', 0, OUT, 'opacity=".55"') + [0, 1, 2, 3].map(i => L(`M${-54 + i * 36},60 v${70 + 60 * rnd(i) + 50 * clamp(t % 60 / 60)}`, c, 11)).join('') }
function callScene(t, u, p, T, z) {
  const con = t >= T.v5b[0] + .15, rg = !con && (u % 1.35) < .7 ? 1 : 0, bz = rg ? S(t * 150) * 6 : 0;
  let c = R(-212, -452, 424, 904, con ? '#020306' : 'url(#scr)');
  if (!con) for (let i = 0; i < 3; i++) { const k = (t * .8 + i / 3) % 1; c += C(0, -80, 110 + 130 * k, 'none', 6, '#9ff0d8', `opacity="${1 - k}"`) }
  if (!con) c += tinyAarav(0, -80, .5, t);
  c += TX(0, -300, 58, 'Aarav', '#fff', 900, 'middle') + TX(0, -250, 30, con ? '00:' + String(Math.floor(t - T.v5b[0] - .15) + 1).padStart(2, '0') : 'Ringing...', '#c5d6da', 700, 'middle');
  if (con) c += `<g opacity="${1 - clamp((t - T.v5b[0] - .7) / .3)}">`; for (const [x, f] of [[-130, '#3a4660'], [0, '#e23b4a'], [130, '#3a4660']]) c += C(x, 340, 46, f, 6); c += R(-24, 332, 48, 16, '#fff', 8) + R(-150, 324, 30, 32, '#fff', 6) + P('M-114,340 l16,-13 v26Z', '#fff', 0) + R(121, 316, 18, 34, '#fff', 9) + L('M112,340 q18,28 36,0 M130,356 v12', '#fff', 5); if (con) c += '</g>';
  const s = person({ who: 'riya', x: 315, y: 1010, s: .98, mouth: con ? 'flat' : 'angry', look: [.9, -.3], wide: con ? 1.2 : 1, pupil: con ? 13 : 17, brow: con ? [.8, .8] : [-.6, -.6], browA: con ? [-10, 10] : [18, -18], glow: 1, seed: 2 }, t) + bigPhone(790 + bz, 790, .94 * (z > 1 ? 1 : pop(u + .08)), 5 + bz * .3, c);
  return cam(bedroom(t, con ? .35 : .55), 1.12) + cam(s, (1.03 + .03 * p) * z, lerp(600, 760, clamp((z - 1) * 1.4)), lerp(830, 790, clamp(z - 1)));
}
const OL = `stroke="${OUT}" stroke-width="18" stroke-linejoin="round" paint-order="stroke"`;
let J, cv;
const meas = s => { cv ||= document.createElement('canvas').getContext('2d'); cv.font = '900 62px M'; return cv.measureText(s).width };
function caption(t) {
  const c = J.cap.find(c => t >= c[0] && t < c[1] - .01); if (!c) return '';
  const ws = c[2].split(' '), tot = ws.reduce((a, w) => a + w.length + 1, 0), p = (t - c[0]) / (c[1] - c[0]); let acc = 0, hi = 0; ws.forEach((w, i) => { if (p >= acc / tot) hi = i; acc += w.length + 1 });
  const full = meas(c[2]), nl = full <= 840 ? 1 : full <= 1500 ? 2 : 3, wd = q => meas(q.map(i => ws[i]).join(' ')), id = ws.map((_, i) => i); let lines = [id], best = 1e9;
  if (nl == 2) for (let i = 1; i < ws.length; i++) { const q = [id.slice(0, i), id.slice(i)], m = Math.max(...q.map(wd)); if (m < best) best = m, lines = q }
  if (nl == 3) for (let i = 1; i < ws.length - 1; i++) for (let j = i + 1; j < ws.length; j++) { const q = [id.slice(0, i), id.slice(i, j), id.slice(j)], m = Math.max(...q.map(wd)); if (m < best) best = m, lines = q }
  const y0 = 1400 - (lines.length - 1) * 37; return g(540, y0, pop(t - c[0] + .16), 0, lines.map((l, j) => `<text x="0" y="${j * 74}" text-anchor="middle" font-family="M" font-weight="900" font-size="62" ${OL}>` + l.map(i => `<tspan fill="${i == hi ? '#ffd057' : '#fff'}">${ws[i].replace('&', '&amp;')}</tspan>`).join(' ') + '</text>').join(''));
}
function draw(t) {
  let i = 0; J.shots.forEach((x, k) => { if (t >= x[1] - 1e-6) i = k }); const [n, a] = J.shots[i], b = J.ends[i], u = t - a;
  let s = DEFS + SH[n](t, u, u / (b - a), J.T, J.mouth[Math.min(J.mouth.length - 1, Math.round(t * J.fps))], J);
  if (n != 'black') s += R(0, 1150, 1080, 780, 'url(#fade)');
  s += caption(t); if (J.end - t < .35) s += R(0, 0, 1080, 1920, '#000', 0, 0, OUT, `opacity="${1 - (J.end - t) / .35}"`);
  document.getElementById('s').innerHTML = s;
}
