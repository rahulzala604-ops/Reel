// 16:9 layout for the quiz films (projects 17, 18, 19), used when timing.json has "wide": a text panel on the left and, on the right,
// a window onto the same upright 1080x1920 picture, so every camera, tag and icon stays as tuned. Without "wide" nothing changes.
import { THREE, W, H, T, S, clamp, ease, pop, gl, out, g, renderer, cam, F, rr, label, proj as proj9, caption } from './kit.js';
export const WIDE = !!T.wide, PX = 690, SX = -80, SY = 130, SW = 1230, SH = 1080; // panel width; window into the upright picture
if (WIDE) { out.width = PX + SW; out.height = SH; renderer.setSize(SW, SH, false); }
export const proj = WIDE ? (x, y, z) => { const v = new THREE.Vector3(x, y, z).project(cam); return [(v.x + 1) / 2 * SW + SX, (1 - v.y) / 2 * SH + SY, v.z < 1]; } : proj9;
export const viewOffset = y => WIDE ? cam.setViewOffset(W, H, SX, SY + y, SW, SH) : cam.setViewOffset(W, H, 0, y, W, H);
export const stretch = f => { if (!WIDE) return f(); g.save(); g.translate(SX, 0); g.scale(SW / W, 1); f(); g.restore(); }; // for effects that must fill the picture (rain, wipes)
export function picture() { // the 3D frame; everything drawn after this uses the upright picture's coordinates
  if (!WIDE) return g.drawImage(gl, 0, 0); g.fillStyle = '#0b1b33'; g.fillRect(0, 0, out.width, out.height); g.drawImage(gl, PX, 0); g.save(); g.beginPath(); g.rect(PX, 0, SW, SH); g.clip(); g.translate(PX - SX, -SY); }

const fit = (s, max, size, w = 850) => { g.font = F(size, w); while (g.measureText(s).width > max && size > 18) g.font = F(size -= 1, w); return size; };
const text = (s, x, y, size, col, w = 850, al = 'left') => { g.font = F(size, w); g.textAlign = al; g.textBaseline = 'middle'; g.fillStyle = col; g.fillText(s, x, y); };
function wrap(s, max, size, w = 900) { g.font = F(size, w); const L = ['']; for (const x of s.split(' ')) { const n = L.length - 1, q = L[n] ? L[n] + ' ' + x : x; if (L[n] && g.measureText(q).width > max) L.push(x); else L[n] = q; } return L; }
function row(y, h, k, badge, s, size, bg, fg, bc, bf, al = 1) { if (k <= .01) return; g.save(); g.globalAlpha = al; g.translate(PX / 2, y); g.scale(k, k); rr(-305, -h / 2, 610, h, h * .22, bg); const z = h * .76, x = -305 + h * .12;
  if (typeof badge === 'object') g.drawImage(badge, x, -h * .45, h * .9, h * .9); else { rr(x, -z / 2, z, z, z * .25, bc); text(String(badge), x + z / 2, 2, z * (String(badge).length > 1 ? .52 : .62), bf, 900, 'center'); }
  const n = fit(s, 590 - h, size); text(s, -305 + h * 1.1, 2, n, fg); g.restore(); }
function agenda(t) { // the list of parts, scrolled so that the current one is in the middle
  const n = T.parts.length, D = 66, y0 = 142, vis = 13, c = T.open ? ease((t - 1.5) / (T.duration - 4)) * (n - vis) : clamp(T.part - 1 - (vis - 1) / 2, 0, n - vis);
  g.save(); g.beginPath(); g.rect(0, 102, PX, vis * D + 10); g.clip(); T.parts.forEach((p, i) => { const y = y0 + (i - c) * D, on = T.open || i + 1 === T.part; if (y < 60 || y > 1020) return; row(y, on && !T.open ? 62 : 56, 1, i + 1, p, 33, on ? 'rgba(255,255,255,.97)' : 'rgba(255,255,255,.1)', on ? '#0b1b33' : '#c9d6e6', on ? '#12a150' : 'rgba(255,255,255,.16)', '#fff'); }); g.restore();
  text(T.open ? `IN THIS VIDEO: ${n} PARTS` : `PART ${T.part} OF ${n}`, 40, 58, 40, '#ffd92e', 900); }
const BITS = Array.from({ length: 34 }, (_, i) => [i * 2.4, 300 + (i * 137) % 460, ['#ffd92e', '#2dff9a', '#ff5d73', '#5cc8ff'][i % 4], i]);

// Q: questions with a (start), q (text), opts, ok, hint; end: rows [text, picture?] for the summary; chart(d): draws a summary over the picture as well
export function panel(t, { Q, G, CAP, ask, end, head, chart }) {
  const N = Q.length, OUT = S.outro.start, bye = !T.open && T.part === T.parts.length ? pop((t - S.outro.end - 1) / .35) : 0; let qi = -1; if (!T.open) Q.forEach((q, i) => { if (t > q.a - .1 && t < (i < N - 1 ? Q[i + 1].a - .1 : OUT - .4)) qi = i; });
  const q = Q[qi], d = q ? t - q.a : 0, r = d - G, known = !!q && r > 0;
  if (known && r < 1) for (const [a, v, c, sp] of BITS) { g.save(); g.globalAlpha = 1 - r; g.translate(535 + Math.cos(a) * v * ease(r * 1.3), 660 + Math.sin(a) * v * ease(r * 1.3) + 220 * r * r); g.rotate(sp + r * 6); g.fillStyle = c; g.fillRect(-13, -8, 26, 16); g.restore(); }
  if (chart && !T.open && t > OUT - .35) { g.save(); g.translate(535, 250); g.scale(.82, .82); g.translate(-540, -250); chart(t - OUT + .35); g.restore(); }
  if (bye > 0) { g.save(); g.translate(535, 1070); g.scale(bye, bye); g.font = F(160, 900); g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = 32; g.strokeStyle = 'rgba(8,16,30,.95)'; g.strokeText('GOOD LUCK!', 0, 0); g.fillStyle = '#ffd92e'; g.fillText('GOOD LUCK!', 0, 0); g.restore(); }
  g.translate(-5, SY + 1005 - 1450); caption(t, CAP); g.restore(); // closes picture()
  g.fillStyle = '#ffd92e'; g.fillRect(PX - 6, 0, 6, SH);
  if (q) { const s = `PART ${T.part} · ${T.parts[T.part - 1]}`; text(s, 40, 58, fit(s, 610, 34), '#c9d6e6'); label(`QUESTION ${T.first + qi} / ${T.total}`, 40, 142, 40, '#fff', '#2563eb', qi ? 1 : pop((d + .1) / .3), 'left');
    for (let k = 0; k < N; k++) { g.beginPath(); g.arc(54 + k * 42, 222, 12, 0, 7); g.fillStyle = k < qi || (k === qi && known) ? '#2dff9a' : k === qi ? '#ffd92e' : 'rgba(255,255,255,.25)'; g.fill(); }
    if (d > .2 && !known) { const x = 602, y = 168; g.fillStyle = 'rgba(255,255,255,.08)'; g.beginPath(); g.arc(x, y, 60, 0, 7); g.fill(); g.strokeStyle = '#ffd92e'; g.lineWidth = 11; g.lineCap = 'round'; g.beginPath(); g.arc(x, y, 46, -Math.PI / 2, -Math.PI / 2 + 6.283 * (1 - clamp(d / G))); g.stroke(); text(String(Math.max(1, Math.ceil(G - d))), x, y + 3, 56, '#fff', 900, 'center'); }
    const qt = q.q || ask; let z = 66, L = wrap(qt, 610, z); while (L.length > 3 || L.some(x => g.measureText(x).width > 610)) L = wrap(qt, 610, z -= 2); const k = ease((d + .05) / .25); g.globalAlpha = k; L.forEach((x, i) => text(x, 40 - 30 * (1 - k), 312 + i * z * 1.12, z, '#ffd92e', 900)); g.globalAlpha = 1;
    const y = 312 + L.length * z * 1.12 + 50; q.opts.forEach((x, j) => { const ok = j === q.ok, on = known && ok; row(y + j * 128, 108, pop((d - .3 - j * .13) / .28) * (on ? 1.03 : 1), on ? '✓' : 'ABC'[j], x, 46, on ? '#12a150' : '#fff', on ? '#fff' : '#0b1b33', on ? '#fff' : '#2563eb', on ? '#12a150' : '#fff', known && !ok ? .35 : 1); });
    if (q.hint && !known) { const p = pop((d - .1) / .3), n = fit(q.hint, 540, 36, 900); g.save(); g.globalAlpha = 1; label(q.hint, PX / 2, y + 392, n, '#0b1b33', '#ffd92e', p); g.restore(); } }
  else if (!T.open && t >= OUT - .4) { const P = 112; text(head, 40, 58, fit(head, 610, 46, 900), '#ffd92e', 900); end.forEach(([s, im], i) => row(100 + P * (i + .5), 98, pop((t - OUT + .3 - i * .1) / .3), im || i + 1, s, 40, 'rgba(255,255,255,.97)', '#0b1b33', '#12a150', '#fff')); }
  else agenda(t);
  const n = wrap(T.note, 610, 17, 600); n.forEach((x, i) => text(x, 40, 1066 - (n.length - 1 - i) * 21, 17, '#8fa3bd', 600)); return true; }
