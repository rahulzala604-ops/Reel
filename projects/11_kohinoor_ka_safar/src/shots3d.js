const K = KAZ, T3 = K.THREE, PI = Math.PI;
K.config({ hud: false });
const D = __DUR__;
const spot = (s, col, I, p, tgt, ang = .5) => { const l = new T3.SpotLight(col, I, 60, ang, .6, 1.2); l.position.set(...p); l.target.position.set(...tgt); l.castShadow = true; l.shadow.mapSize.set(1024, 1024); s.add(l, l.target); return l; };
function gemGeo(old) { // brilliant or taller Mughal dome
  const n = old ? 9 : 16, g = [], ring = (r, y, o, m = n) => [...Array(m)].map((_, i) => { const a = (i + o) / m * PI * 2, w = old ? 1 + .09 * Math.sin(i * 2.7) : 1; return [Math.cos(a) * r * w, y, Math.sin(a) * r * w]; });
  const A = old ? [ring(.3, .95, 0), ring(.72, .6, .5), ring(1, 0, 0), ring(.86, -.32, .5)] : [ring(.56, .36, 0), ring(.84, .2, .5), ring(1.08, 0, 0), ring(.6, -.42, .5)];
  const tri = (...p) => p.forEach(q => g.push(...q));
  for (let k = 0; k < A.length - 1; k++) for (let i = 0; i < n; i++) { const a = A[k], b = A[k + 1], j = (i + 1) % n, e = k % 2 ? 1 : 0; if (!e) { tri(a[i], a[j], b[i]); tri(a[j], b[j], b[i]); } else { tri(a[i], b[j], b[i]); tri(a[i], a[j], b[j]); } }
  const top = [0, A[0][0][1] + (old ? .1 : 0), 0], bot = [0, old ? -.42 : -.85, 0], z = A[A.length - 1];
  for (let i = 0; i < n; i++) { const j = (i + 1) % n; tri(top, A[0][j], A[0][i]); tri(bot, z[i], z[j]); }
  const b = new T3.BufferGeometry(); b.setAttribute('position', new T3.Float32BufferAttribute(g, 3)); const cs = [], R = K.rng(old ? 5 : 3); for (let i = 0; i < g.length / 9; i++) { const v = R(), q = [.16 + .74 * v * v, .34 + .6 * v * v, .62 + .38 * v]; for (let j = 0; j < 3; j++) cs.push(...q); } b.setAttribute('color', new T3.Float32BufferAttribute(cs, 3)); b.computeVertexNormals(); return b;
}
const gemMat = () => new T3.MeshStandardMaterial({ color: 0x9db4cc, metalness: 0, roughness: .32, flatShading: true, side: T3.DoubleSide, emissive: 0x16305c, emissiveIntensity: .35 });
const gem = (s = 1, old = false) => { const mt = gemMat(); mt.vertexColors = true; const m = new T3.Mesh(gemGeo(old), mt); m.add(new T3.LineSegments(new T3.EdgesGeometry(m.geometry, 4), new T3.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: .5 }))); m.scale.setScalar(s); m.castShadow = true; return m; };
const sparkle = (n = 5) => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.12, 'rgba(220,238,255,.55)'); g.addColorStop(1, 'rgba(180,215,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); x.fillStyle = '#fff'; x.beginPath(); for (let i = 0; i < 8; i++) { const r = i % 2 ? 3 : 62, a = i * PI / 4; x.lineTo(64 + r * Math.cos(a), 64 + r * Math.sin(a)); } x.fill(); const t = new T3.CanvasTexture(c); return [...Array(n)].map(() => { const s = new T3.Sprite(new T3.SpriteMaterial({ map: t, transparent: true, depthTest: false, blending: T3.AdditiveBlending })); s.scale.setScalar(.001); return s; }); };
const twinkle = (sp, t, r, o) => sp.forEach((s, i) => { const v = Math.pow(Math.max(0, Math.sin(t * 1.5 + i * 1.9)), 6); s.scale.setScalar(.001 + v * r * 1.1); s.position.set(o[0] + Math.cos(i * 2.4) * r * .55, o[1] + Math.sin(i * 1.7) * r * .4, o[2] + r * .7); });
function crown3() {
  const g = new T3.Group(), si = new T3.MeshStandardMaterial({ color: 0xdfe3ea, metalness: .75, roughness: .28, flatShading: true }), pu = K.mat(0x4a1a5c);
  const cap = new T3.Mesh(new T3.SphereGeometry(.62, 14, 8, 0, PI * 2, 0, PI / 2), pu); cap.position.y = .12; g.add(cap);
  const band = new T3.Mesh(new T3.CylinderGeometry(.74, .72, .22, 24, 1, true), si.clone()); band.material.side = T3.DoubleSide; g.add(band);
  for (let i = 0; i < 24; i++) { const a = i / 24 * PI * 2, b = new T3.Mesh(new T3.IcosahedronGeometry(i % 2 ? .035 : .055, 0), gemMat()); b.position.set(Math.sin(a) * .75, 0, Math.cos(a) * .75); g.add(b); }
  for (let i = 0; i < 4; i++) { const h = new T3.Mesh(new T3.TorusGeometry(.66, .045, 6, 18, PI), si); h.rotation.y = i * PI / 4; h.position.y = .16; if (i % 2 === 0) g.add(h); }
  for (let i = 1; i < 8; i++) { const a = i / 8 * PI * 2, d = new T3.Mesh(new T3.OctahedronGeometry(i % 2 ? .1 : .15, 0), si); d.position.set(Math.sin(a) * .74, .26, Math.cos(a) * .74); g.add(d); }
  const orb = new T3.Mesh(new T3.IcosahedronGeometry(.11, 1), si); orb.position.y = .9; g.add(orb);
  const cr = new T3.Mesh(new T3.BoxGeometry(.4, .5, .05), si); cr.position.set(0, .28, .76); g.add(cr);
  const st = gem(.17); st.rotation.x = PI / 2; st.position.set(0, .28, .84); g.add(st); g.stone = st; return g;
}
function room() {
  const s = new T3.Scene(); s.background = new T3.Color(0x0b0f1c); s.fog = new T3.Fog(0x0b0f1c, 11, 32); s.add(new T3.HemisphereLight(0x8c9cd0, 0x2a2018, 1.5));
  s.add(K.box(40, .2, 40, 0x1c1a22, 0, -.1, 0));
  for (let i = -4; i <= 4; i++) { s.add(K.box(.7, 9, .7, 0x2b2c3a, i * 3.2, 4.5, -7)); if (i < 4) s.add(K.box(2.5, 9, .3, 0x14151f, i * 3.2 + 1.6, 4.5, -7.6)); }
  for (const x of [-3, 3]) for (const z of [-1.5, 1.8]) { s.add(K.cyl(.05, .08, 1, 0xb08a3c, x, .5, z)); } for (const x of [-3, 3]) s.add(K.box(.05, .05, 3.3, 0x7a1f28, x, .92, .15));
  s.add(K.box(1.9, .25, 1.9, 0x3a2c22, 0, .12, 0), K.box(1.5, 1.05, 1.5, 0x241a18, 0, .75, 0), K.cyl(.85, .95, .16, 0x6b1420, 0, 1.36, 0, 20));
  const cr = crown3(); cr.position.set(0, 1.58, 0); s.add(cr);
  for (const x of [-6.4, 6.4]) spot(s, 0x6f8cff, 60, [x, .4, -4.5], [x * .75, 7, -7], .5); const gl = new T3.Mesh(new T3.BoxGeometry(1.95, 2.1, 1.95), new T3.MeshPhysicalMaterial({ color: 0xbfd8ff, transparent: true, opacity: .07, roughness: 0, depthWrite: false })); gl.position.set(0, 2.32, 0); s.add(gl);
  const ed = new T3.LineSegments(new T3.EdgesGeometry(gl.geometry), new T3.LineBasicMaterial({ color: 0x9fb8e0, transparent: true, opacity: .55 })); ed.position.copy(gl.position); s.add(ed);
  spot(s, 0xfff0d0, 60, [0, 8, 2.6], [0, 1.7, 0], .3); spot(s, 0x86a8ff, 34, [-5, 5, 4], [0, 1.6, 0], .35);
  const sp = sparkle(4); sp.forEach(q => s.add(q)); return { s, cr, sp };
}
K.shot({ dur: D[0], hud: false, setup() { const { s, cr, sp } = room(), cam = K.camera(36); return { scene: s, camera: cam, update(t, k) { K.dolly(cam, k, [2.6, 2.5, 9.5], [.35, 1.98, 3.15], [0, 1.85, 0]); cr.rotation.y = -.12 + k * .16; twinkle(sp, t, .32, [0, 1.86, .85]); } }; } });
K.shot({ dur: D[1], hud: false, setup() {
  const s = new T3.Scene(); s.background = K.skyGradient('#2a1430', '#8a4a34'); s.fog = new T3.Fog(0x5a3030, 14, 40); s.add(new T3.HemisphereLight(0xffd9b0, 0x3a1a1a, 1.0)); const cam = K.camera(38);
  const gold = () => new T3.MeshStandardMaterial({ color: 0xe8b23c, metalness: .55, roughness: .35, flatShading: true, emissive: 0x5a3500, emissiveIntensity: .35 }), M = (g, m, x, y, z) => K.mesh(g, m, x, y, z);
  s.add(K.box(40, .2, 40, 0x7a2f2a, 0, -.1, 0)); for (let i = -4; i <= 4; i++) s.add(K.cyl(.32, .42, 7, 0xd8b48a, i * 3, 3.5, -6, 10), M(new T3.TorusGeometry(1.35, .2, 5, 14, PI), K.mat(0xc99a6e), i * 3 + 1.5, 6.2, -6));
  s.add(M(new T3.BoxGeometry(5, .35, 3.6), gold(), 0, .18, 0), M(new T3.BoxGeometry(4.3, .35, 3), gold(), 0, .52, 0), K.box(3.2, .3, 2.1, 0x9c1c34, 0, .84, 0), K.cyl(.34, .34, 2.4, 0x1f6e5a, 0, 1.15, -.7, 10)); s.children[s.children.length - 1].rotation.z = PI / 2;
  const jc = [0xc8203a, 0x1fa06a, 0xf4f0e4, 0x2a5fc0], r = K.rng(4);
  for (const x of [-1.95, 1.95]) for (const z of [-1.2, 1.2]) { s.add(M(new T3.CylinderGeometry(.12, .15, 2.7, 8), new T3.MeshStandardMaterial({ color: 0x18a06c, metalness: .3, roughness: .25, flatShading: true, emissive: 0x06402a }), x, 2.05, z), M(new T3.IcosahedronGeometry(.22, 0), gold(), x, 3.45, z)); }
  s.add(M(new T3.BoxGeometry(4.7, .28, 3.2), gold(), 0, 3.6, 0)); const dome = M(new T3.SphereGeometry(1.7, 14, 7, 0, PI * 2, 0, PI / 2), gold(), 0, 3.72, 0); dome.scale.y = .62; s.add(dome);
  for (let i = 0; i < 46; i++) { const a = r(), e = Math.floor(r() * 4), top = i % 2; const j = M(new T3.OctahedronGeometry(.075, 0), new T3.MeshStandardMaterial({ color: jc[e], emissive: jc[e], emissiveIntensity: .35, roughness: .2, flatShading: true }), (a - .5) * (top ? 4.5 : 4.8), top ? 3.6 : .2 + (i % 3) * .16, top ? 1.62 : 1.82 - (i % 3) * .1); s.add(j); }
  const pk = new T3.Group(), blue = () => new T3.MeshStandardMaterial({ color: 0x1b6fc8, metalness: .35, roughness: .35, flatShading: true, emissive: 0x0a2a60, emissiveIntensity: .5 });
  const body = M(new T3.IcosahedronGeometry(.34, 1), blue(), 0, .36, 0); body.scale.set(.85, 1, 1.15); const neck = M(new T3.CylinderGeometry(.09, .19, .62, 8), blue(), 0, .78, .2), hd = M(new T3.IcosahedronGeometry(.17, 1), blue(), 0, 1.14, .24), bk = M(new T3.ConeGeometry(.05, .18, 5), gold(), 0, 1.1, .45); bk.rotation.x = PI / 2; pk.add(body, neck, hd, bk);
  const fan = new T3.Group(); for (let q = 0; q < 2; q++) for (let i = 0; i < 13 - q * 2; i++) { const a = (i / (12 - q * 2) - .5) * 2.7, L = 1.55 - q * .45, f = new T3.Group(), st = M(new T3.BoxGeometry(.14, L, .03), K.mat(q ? 0x2aa87a : 0x177a5c), 0, L / 2, 0), ey = M(new T3.IcosahedronGeometry(.15, 0), gold(), 0, L, .03), e2 = M(new T3.IcosahedronGeometry(.085, 0), new T3.MeshStandardMaterial({ color: jc[i % 4], emissive: jc[i % 4], emissiveIntensity: .5, flatShading: true }), 0, L, .13); f.add(st, ey, e2); f.rotation.z = a; f.position.z = q * .06; fan.add(f); } fan.position.set(0, .35, -.25); pk.add(fan);
  const st = gem(.13); st.rotation.x = PI / 2; st.position.set(0, 1.24, .4); pk.add(st); pk.position.set(0, 4.72, 0); s.add(pk);
  spot(s, 0xffe2b0, 120, [5, 11, 9], [0, 3, 0], .5); spot(s, 0x9ab8ff, 40, [-7, 8, 5], [0, 5, 0], .4); const sp = sparkle(4); sp.forEach(q => s.add(q));
  const Z = __ZOOM__;
  return { scene: s, camera: cam, update(t, k) { const a = K.smooth(t / Z), b = K.smooth((t - Z) / 2.2), L = K.lerp; cam.position.set(L(L(5.5, 3.2, a), .9, b), L(L(2.6, 4.3, a), 6.15, b), L(L(11.5, 9.2, a), 3.3, b)); cam.lookAt(0, L(L(2.4, 3.9, a), 5.72, b), 0); fan.scale.setScalar(.35 + .65 * K.ramp(t, .4, 1.6)); twinkle(sp, t, .1 + .28 * b, [0, 5.96, .42]); } };
} });
K.shot({ dur: D[2], hud: false, setup() {
  const s = new T3.Scene(); s.background = K.skyGradient('#0a0f1f', '#1f2d4a'); s.add(new T3.HemisphereLight(0x9fc0ff, 0x1a1420, .9)); const cam = K.camera(36);
  s.add(K.cyl(2.6, 2.9, .3, 0x1a2036, 0, -1.6, 0, 28), K.cyl(2.2, 2.6, .12, 0xb58b3a, 0, -1.4, 0, 28));
  const A = gem(1.35, true), B = gem(.92); s.add(A, B); const wheel = K.cyl(1.1, 1.1, .12, 0x8a8f9c, 0, 0, 0, 26); wheel.rotation.x = PI / 2; const wg = new T3.Group(); wg.add(wheel); for (let i = 0; i < 6; i++) { const b = K.box(.1, .9, .14, 0x5d626e, 0, 0, 0); b.rotation.z = i * PI / 6; wg.add(b); } s.add(wg);
  const r = K.rng(9), C = __CUT__, sh = [...Array(46)].map(() => { const m = new T3.Mesh(new T3.TetrahedronGeometry(.05 + r() * .12, 0), gemMat()); m.v = [(r() - .35) * 4.2, r() * 3.2, (r() - .2) * 2.6]; m.t0 = C[0] + .6 + r() * (C[1] - C[0]); m.q = r() * 6; s.add(m); return m; });
  spot(s, 0xffffff, 60, [4, 7, 6], [0, 0, 0], .5); spot(s, 0x7aa0ff, 80, [-6, 3, 4], [0, 0, 0], .5); spot(s, 0xffc890, 60, [2, -3, 6], [0, 0, 0], .5); const sp = sparkle(6); sp.forEach(q => s.add(q));
  return { scene: s, camera: cam, update(t, k) { const c = K.smooth((t - C[0]) / (C[1] - C[0])), on = K.ramp(t, C[0], .7) * (1 - K.ramp(t, C[1] - .2, .7)); A.visible = c < .98; B.visible = c > .5; A.scale.setScalar(1.35 - .4 * c); B.scale.setScalar(.92 * K.smooth((c - .5) * 2) + .001); A.rotation.set(.35, t * .7, 0); B.rotation.set(.55, t * .8, 0);
    wg.position.set(K.lerp(5, 2.0, on), .5, 0); wg.rotation.z = -t * 14; sh.forEach(m => { const u = t - m.t0; m.visible = u > 0 && u < 1.8; if (m.visible) { m.position.set(.9 + m.v[0] * u * .7, .4 + m.v[1] * u - 2.4 * u * u, .6 + m.v[2] * u * .6); m.rotation.set(u * 7 + m.q, u * 5, 0); } });
    cam.position.set(Math.sin(t * .1) * 1.6, 1.7, K.lerp(8.2, 6.6, k)); cam.lookAt(0, -.1, 0); twinkle(sp, t * 1.2, .5 + .75 * c, [0, .1, .6]); } };
} });
K.shot({ dur: D[3], hud: false, setup() { const { s, cr, sp } = room(), cam = K.camera(36); const p = K.person({ shirt: 0x2a3550, pants: 0x1a1c26, skin: 0x9a6a45, hair: 0x14100e }); p.position.set(-1.7, 0, 3.4); p.rotation.y = PI - .45; s.add(p); return { scene: s, camera: cam, update(t, k) { K.idle(p, t); K.dolly(cam, K.smooth(k), [.4, 2.0, 3.3], [2.4, 2.9, 11.5], [0, 1.8, 0]); cr.rotation.y = .05 - k * .12; twinkle(sp, t, .3, [0, 1.86, .85]); } }; } });
