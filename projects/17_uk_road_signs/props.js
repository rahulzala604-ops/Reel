// 3D traffic lights and a police officer for the signals episode. Poses follow the pictures in the Highway Code
// (gov.uk: "Light signals controlling traffic" and "Signals by authorised persons").
import { THREE, mat, add, box, person } from '../../tools/drive3d/kit.js';
const glow = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), r = x.createRadialGradient(64, 64, 8, 64, 64, 64); r.addColorStop(0, 'rgba(255,255,255,.75)'); r.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = r; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
const dark = mat('#14171b', { roughness: .6 }), white = mat('#f4f5f3'), grey = mat('#7d848c', { metalness: .3, roughness: .5 });
const flatM = (color, o = {}) => new THREE.MeshBasicMaterial({ color, toneMapped: false, fog: false, ...o });
function lamp(gr, x, y, r, on, arrow) { // returns set(lit)
  const off = '#3a3f45', m = flatM(off); add(new THREE.CircleGeometry(r, 40), arrow ? flatM('#22272c') : m, x, y, .2, gr, false);
  if (arrow) { const s = new THREE.Shape(); [[-.8, 0], [-.15, .55], [-.15, .2], [.75, .2], [.75, -.2], [-.15, -.2], [-.15, -.55]].forEach(([a, b], i) => s[i ? 'lineTo' : 'moveTo'](a * r, b * r)); add(new THREE.ShapeGeometry(s), m, x, y, .21, gr, false); }
  const h = add(new THREE.CylinderGeometry(r * 1.12, r * 1.12, .34, 32, 1, true, Math.PI / 2, Math.PI), new THREE.MeshStandardMaterial({ color: '#14171b', side: THREE.DoubleSide }), x, y, .33, gr); h.rotation.x = Math.PI / 2;
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: glow, color: on, transparent: true, depthWrite: false, toneMapped: false, blending: THREE.AdditiveBlending, opacity: .38 })); sp.position.set(x, y, .5); sp.scale.setScalar(r * 4.2); gr.add(sp);
  return l => { m.color.set(l ? on : off); sp.visible = !!l; }; }
const R = '#ff2a1a', A = '#ff9500', G = '#1ee06a';
function light(gr, lit, o = {}) { // lit = [red, amber, green]
  add(box(1.24, 2.72, .1), white, 0, 0, 0, gr); add(box(1.1, 2.58, .24), dark, 0, 0, .06, gr); const L = [lamp(gr, 0, .8, .33, R), lamp(gr, 0, 0, .33, A), lamp(gr, 0, -.8, .33, G)];
  if (o.arrow) { add(box(1.0, 1.02, .1), white, -1.05, -.8, 0, gr); add(box(.9, .9, .24), dark, -1.0, -.8, .06, gr); lamp(gr, -1.02, -.8, .33, G, true)(1); }
  return t => L.forEach((f, i) => f(lit[i] && !(o.flash && (t * 1.5) % 1 > .55))); }
function crossing(gr) { // level crossing board: two alternating reds, amber below
  const n = 7, w = 2.7, h = 1.95; for (let i = 0; i < n; i++) for (let j = 0; j < 5; j++) add(box(w / n, h / 5, .08), (i + j) % 2 ? white : mat('#c8141d'), (i + .5) * w / n - w / 2, (j + .5) * h / 5 - h / 2, 0, gr);
  add(box(2.02, 1.32, .24), dark, 0, 0, .05, gr); const a = lamp(gr, -.55, .25, .29, R), b = lamp(gr, .55, .25, .29, R); lamp(gr, 0, -.34, .24, A)(0); return t => { const k = (t * 1.6) % 1 < .5; a(k); b(!k); }; }
function officer(pose) { // built facing -z, like kit.person; turned to face the viewer unless the pose is seen from behind
  const hi = '#d9f21c', q = person(hi, '#c98f66', 1.12, '#2a1c14', '#1b2030'), jac = mat(hi, { roughness: .7 }), sil = mat('#dfe4e6', { metalness: .2, roughness: .4 }), skin = mat('#c98f66'), blk = mat('#15181c'); q.limbs[2][0].visible = q.limbs[3][0].visible = false;
  const cyl = (r, h, m, y, r2 = r) => add(new THREE.CylinderGeometry(r, r2, h, 28), m, 0, y, 0, q);
  cyl(.225, .62, jac, 1.08, .25); cyl(.254, .055, sil, .9); cyl(.24, .055, sil, 1.14); for (const x of [-.12, .12]) for (const z of [-1, 1]) add(box(.045, .36, .02), sil, x, 1.31, z * .2, q);
  cyl(.232, .05, blk, 1.79); for (let i = 0; i < 22; i++) for (let j = 0; j < 2; j++) if ((i + j) % 2) { const a = i / 22 * 6.283; add(box(.034, .025, .012), white, Math.sin(a) * .233, 1.7775 + j * .025, Math.cos(a) * .233, q, false).rotation.y = a; }
  const top = cyl(.285, .09, white, 1.86, .235); top.scale.z = 1.05; const pk = add(new THREE.CylinderGeometry(.21, .21, .02, 28, 1, false, Math.PI / 2, Math.PI), blk, 0, 1.765, -.14, q); pk.rotation.x = -.18; add(box(.05, .06, .02), sil, 0, 1.85, -.29, q);
  for (const x of [-.07, .07]) add(new THREE.SphereGeometry(.022, 12, 10), blk, x, 1.7, -.19, q); add(box(.09, .014, .012), mat('#8d4a3a'), 0, 1.615, -.18, q); cyl(.12, .07, blk, 1.5);
  const c = document.createElement('canvas'); c.width = 256; c.height = 80; const x = c.getContext('2d'); x.fillStyle = '#1f3f8f'; x.fillRect(0, 0, 256, 80); x.fillStyle = '#fff'; x.font = '900 58px sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('POLICE', 128, 44); const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; add(new THREE.PlaneGeometry(.32, .1), new THREE.MeshBasicMaterial({ map: tx, toneMapped: false }), 0, 1.27, .245, q, false);
  const arm = side => { const s = new THREE.Group(), e = new THREE.Group(); s.position.set(side * .25, 1.38, 0); q.add(s); add(new THREE.SphereGeometry(.09, 16, 12), jac, 0, 0, 0, s); add(new THREE.CapsuleGeometry(.078, .2, 6, 14), jac, 0, -.15, 0, s); e.position.y = -.3; s.add(e); add(new THREE.CapsuleGeometry(.07, .18, 6, 14), jac, 0, -.12, 0, e); add(new THREE.CylinderGeometry(.079, .079, .05, 18), sil, 0, -.13, 0, e);
    add(box(.1, .11, .04), skin, 0, -.32, 0, e); for (let i = 0; i < 4; i++) add(new THREE.CapsuleGeometry(.0125, .075, 4, 8), skin, (i - 1.5) * .026, -.41, 0, e); const th = add(new THREE.CapsuleGeometry(.015, .05, 4, 8), skin, -side * .062, -.33, 0, e); th.rotation.z = side * .6; return [s, e]; };
  const [rs, re] = arm(1), [ls, le] = arm(-1); rs.rotation.z = .12; ls.rotation.z = -.12; let up = () => {};
  if (pose === 'stopfront') { rs.rotation.z = 2.75; re.rotation.z = .3; } // right arm up, palm to the traffic
  if (pose === 'stopback') { ls.rotation.z = -1.55; } // left arm straight out
  if (pose === 'beckon') { rs.rotation.z = 1.75; up = t => { const k = .5 - .5 * Math.cos(t * 5.2); re.rotation.z = .55 + k * 1.15; }; }
  q.rotation.y = pose === 'stopback' ? 0 : Math.PI; return [q, up]; }
export function prop(name, gr, sy) { // fills gr (centred at sign height sy); returns {update(t), person}
  const post = h => add(new THREE.CylinderGeometry(.09, .09, h, 14), grey, 0, -h / 2, -.12, gr);
  if (['stopfront', 'stopback', 'beckon'].includes(name)) { const [q, up] = officer(name); gr.add(q); q.position.set(0, -sy + .13, 0); return { person: true, update: up }; }
  post(sy * 1.2); if (name === 'flashred') return { update: crossing(gr) };
  return { update: light(gr, { redamber: [1, 1, 0], amber: [0, 1, 0], arrow: [1, 0, 0], pelican: [0, 1, 0] }[name], { arrow: name === 'arrow', flash: name === 'pelican' }) }; }
