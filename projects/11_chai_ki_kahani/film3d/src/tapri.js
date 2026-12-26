// Present day: Kaka's night chai tapri on a city street (colour).
import * as THREE from 'three';
import {
  M, E, box, cyl, sph, mesh, woodTex, noiseTex, canvasTex, labelTex, rng, hash, clamp, smooth, ease, seg, lerp, V,
  person, pose, chaiGlass, steam, sky, Particles, DOT,
} from './core.js';

export function makeTapri() {
  const g = new THREE.Group();
  const upd = [];
  const parts = [];

  // ground: asphalt road + pavement
  const asphalt = noiseTex('#26252a', '#55545c', 4, [10, 10], 3000, 2);
  mesh(new THREE.PlaneGeometry(60, 60).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: asphalt, roughness: 0.55, metalness: 0.0 }), 0, 0, 0, g);
  const pave = noiseTex('#6b6258', '#8d8377', 5, [6, 2], 2500, 3);
  box(30, 0.14, 4.2, new THREE.MeshStandardMaterial({ map: pave, roughness: 0.9 }), 0, 0.07, -0.6, g);
  for (let i = -8; i <= 8; i++) box(1.4, 0.01, 0.12, E(0xd8d0a0, 0.25), i * 3, 0.005, 4.2, g, false);
  // wet patch reflections
  mesh(new THREE.CircleGeometry(1.2, 24).rotateX(-Math.PI / 2), M(0x1a1a22, 0.05, 0.6), 1.8, 0.006, 3.2, g);

  // ---- the stall
  const wood = woodTex('#7d4a24', 3, [1, 1], 7);
  const woodDark = woodTex('#5a3318', 4, [1, 1], 5);
  const woodM = new THREE.MeshStandardMaterial({ map: wood, roughness: 0.8 });
  const darkM = new THREE.MeshStandardMaterial({ map: woodDark, roughness: 0.8 });
  // counter (front face painted)
  const front = canvasTex(1024, 420, (c, w, h) => {
    c.fillStyle = '#1f6f5c'; c.fillRect(0, 0, w, h);
    c.fillStyle = '#e8b13a'; c.fillRect(0, 0, w, 26); c.fillRect(0, h - 26, w, 26);
    c.font = '900 170px "Noto Sans", sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle';
    c.lineWidth = 14; c.strokeStyle = '#3a1a08'; c.strokeText('CHAI', w / 2, h / 2 + 8);
    c.fillStyle = '#ffe9b0'; c.fillText('CHAI', w / 2, h / 2 + 8);
    c.font = '700 52px "Noto Sans", sans-serif'; c.fillStyle = '#ffd36b';
    c.fillText('☕', 120, h / 2 + 8); c.fillText('☕', w - 120, h / 2 + 8);
  });
  const counterMats = [darkM, darkM, woodM, darkM, new THREE.MeshStandardMaterial({ map: front, roughness: 0.7 }), darkM];
  mesh(new THREE.BoxGeometry(2.5, 1.0, 0.62), counterMats, 0, 0.5, -0.31, g);
  box(2.6, 0.05, 0.72, M(0x9a9a9a, 0.35, 0.8), 0, 1.0, -0.33, g); // steel top
  // back wall, posts, roof
  box(2.7, 2.7, 0.08, woodM, 0, 1.35, -1.65, g);
  for (const x of [-1.32, 1.32]) { box(0.1, 2.55, 0.1, darkM, x, 1.27, 0.12, g); box(0.1, 2.7, 0.1, darkM, x, 1.35, -1.6, g); }
  for (const x of [-1.32, 1.32]) box(0.06, 2.5, 1.8, darkM, x, 1.3, -0.75, g);
  // striped awning (bent plane)
  const stripes = canvasTex(512, 256, (c, w, h) => {
    for (let i = 0; i < 12; i++) { c.fillStyle = i % 2 ? '#f3e7cf' : '#c62f2f'; c.fillRect((i * w) / 12, 0, w / 12 + 1, h); }
    const rr = rng(8); c.fillStyle = 'rgba(0,0,0,0.12)'; for (let i = 0; i < 300; i++) c.fillRect(rr() * w, rr() * h, 2, 2);
  });
  const aw = new THREE.PlaneGeometry(3.0, 2.4, 20, 12);
  const ap = aw.attributes.position;
  for (let i = 0; i < ap.count; i++) { const y = ap.getY(i); ap.setZ(i, Math.sin(((y + 1.2) / 2.4) * Math.PI) * 0.12); }
  aw.computeVertexNormals();
  const awning = mesh(aw, new THREE.MeshStandardMaterial({ map: stripes, roughness: 0.9, side: THREE.DoubleSide }), 0, 2.55, -0.6, g);
  awning.rotation.x = -Math.PI / 2 + 0.16;
  // scalloped edge
  for (let i = 0; i < 14; i++) {
    const s = mesh(new THREE.CircleGeometry(0.11, 12, 0, Math.PI), new THREE.MeshStandardMaterial({ color: i % 2 ? 0xf3e7cf : 0xc62f2f, roughness: 0.9, side: THREE.DoubleSide }), -1.4 + i * 0.215, 2.37, 0.6, g);
    s.rotation.z = Math.PI;
  }
  // signboard on top
  const sign = labelTex([['KAKA KI TAPRI', 92, '#ffe9a8'], ['CUTTING CHAI  ₹10', 54, '#ffffff']], { w: 1024, h: 320, bg: '#7a1414', fg: '#ffcf4a', font: 'Noto Sans' });
  const signM = new THREE.MeshStandardMaterial({ map: sign, emissiveMap: sign, emissive: 0xffffff, emissiveIntensity: 0.55, roughness: 0.6 });
  box(2.4, 0.72, 0.06, [darkM, darkM, darkM, darkM, signM, darkM], 0, 3.05, 0.25, g);

  // shelf + jars on the back wall
  box(2.3, 0.04, 0.3, darkM, 0, 1.75, -1.47, g);
  box(2.3, 0.04, 0.3, darkM, 0, 2.15, -1.47, g);
  const jarGlass = new THREE.MeshStandardMaterial({ color: 0xcfe8ea, roughness: 0.05, transparent: true, opacity: 0.3, depthWrite: false });
  const fills = [0xd9a65a, 0xe6c27a, 0x8f5a2a, 0xf2d6a0, 0xc4823c];
  for (let i = 0; i < 5; i++) {
    const x = -0.9 + i * 0.45;
    cyl(0.1, 0.1, 0.22, M(fills[i], 0.8), x, 1.88, -1.47, g, 14);
    const j = cyl(0.12, 0.12, 0.3, jarGlass, x, 1.92, -1.47, g, 16); j.castShadow = false;
    cyl(0.125, 0.125, 0.05, M(0xd23a2a, 0.5), x, 2.09, -1.47, g, 16);
  }
  for (let i = 0; i < 6; i++) { // steel tumblers on top shelf
    cyl(0.05, 0.04, 0.12, M(0xcfcfcf, 0.25, 0.9), -0.95 + i * 0.38, 2.23, -1.47, g, 14);
  }
  // hanging snack packets on both posts
  const packCols = ['#e8312f', '#f4b400', '#1e88e5', '#43a047', '#ff7043', '#8e24aa'];
  for (const x of [-1.22, 1.22]) {
    for (let k = 0; k < 7; k++) {
      const tex = canvasTex(64, 96, (c) => { c.fillStyle = packCols[(k + (x > 0 ? 2 : 0)) % 6]; c.fillRect(0, 0, 64, 96); c.fillStyle = 'rgba(255,255,255,.85)'; c.beginPath(); c.arc(32, 50, 16, 0, 7); c.fill(); c.fillStyle = '#222'; c.fillRect(8, 8, 48, 8); });
      const p = mesh(new THREE.PlaneGeometry(0.13, 0.19), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.4, side: THREE.DoubleSide }), x, 2.2 - k * 0.2, 0.2, g, false);
      p.rotation.y = x > 0 ? -0.3 : 0.3;
      parts.push({ p, k });
    }
  }

  // bulb + light
  const bulbM = E(0xffd28a, 14);
  cyl(0.006, 0.006, 0.42, M(0x111111), 0.1, 2.3, -0.5, g);
  const bulb = sph(0.045, bulbM, 0.1, 2.07, -0.5, g); bulb.castShadow = false;
  const bulbLight = new THREE.PointLight(0xffb866, 2.4, 0, 2);
  bulbLight.position.set(0.1, 2.0, -0.5); bulbLight.castShadow = true;
  bulbLight.shadow.mapSize.set(1024, 1024); bulbLight.shadow.bias = -0.002; bulbLight.shadow.radius = 4;
  g.add(bulbLight);
  // string lights along the awning edge
  const cols = [0xffc04a, 0xff6a3a, 0x7ad0ff, 0xffe28a, 0xff5ab0];
  for (let i = 0; i < 18; i++) {
    const x = -1.45 + (i * 2.9) / 17;
    const y = 2.33 - Math.sin((i / 17) * Math.PI) * 0.12;
    const s = sph(0.022, E(cols[i % 5], 6), x, y, 0.62, g, 8, 6); s.castShadow = false;
    parts.push({ light: s, i });
  }

  // stove + pan (left), kettle (right), glasses
  cyl(0.13, 0.15, 0.12, M(0x2e5d3a, 0.5, 0.4), -0.65, 1.08, -0.45, g, 18);
  cyl(0.1, 0.1, 0.03, M(0x333333, 0.4, 0.8), -0.65, 1.155, -0.45, g, 18);
  const flameO = mesh(new THREE.ConeGeometry(0.07, 0.07, 16, 1, true), E(0xff7a20, 5), -0.65, 1.2, -0.45, g, false);
  const flameB = mesh(new THREE.ConeGeometry(0.075, 0.04, 16, 1, true), E(0x3a7bff, 6), -0.65, 1.18, -0.45, g, false);
  const fireLight = new THREE.PointLight(0xff8a30, 1.2, 3, 2); fireLight.position.set(-0.65, 1.25, -0.3); g.add(fireLight);
  const panM = M(0xb8b8b8, 0.3, 0.9, { side: THREE.DoubleSide });
  mesh(new THREE.CylinderGeometry(0.16, 0.14, 0.13, 24, 1, true), panM, -0.65, 1.3, -0.45, g);
  cyl(0.14, 0.14, 0.01, panM, -0.65, 1.235, -0.45, g, 24);
  const handle = box(0.32, 0.02, 0.035, M(0x222222, 0.6), -0.95, 1.33, -0.45, g);
  const chaiTop = mesh(new THREE.CircleGeometry(0.155, 24).rotateX(-Math.PI / 2), M(0xb06a2c, 0.25, 0, { emissive: 0x3a1500, emissiveIntensity: 0.5 }), -0.65, 1.33, -0.45, g, false);
  const panSteam = steam(-0.65, 1.38, -0.45, { n: 30, rise: 0.7, spread: 0.06, size: 0.08, grow: 0.25, alpha: 0.1, seed: 5 });
  g.add(panSteam.points); upd.push((t) => panSteam);
  // ginger + elaichi bits for shot 17
  const bits = [];
  for (let i = 0; i < 6; i++) {
    const b = i < 3 ? box(0.04, 0.025, 0.03, M(0xd8b872, 0.8), 0, 0, 0, g) : sph(0.016, M(0x6e8a3a, 0.7), 0, 0, 0, g, 8, 6);
    b.visible = false; bits.push(b);
  }

  // kettle, held by Kaka (built around its handle grip)
  const kettle = new THREE.Group();
  const kM = M(0xc9c9c9, 0.22, 0.95);
  const kb = mesh(new THREE.LatheGeometry([0, 0.07, 0.1, 0.105, 0.095, 0.06, 0.03, 0].map((r, i) => new THREE.Vector2(r, i * 0.026)), 20), kM, 0, -0.12, 0.13, kettle);
  sph(0.018, M(0x222222), 0, 0.075, 0.13, kettle);
  const spout = mesh(new THREE.CylinderGeometry(0.012, 0.022, 0.16, 10), kM, 0, -0.04, 0.27, kettle);
  spout.rotation.x = 0.9;
  const hdl = mesh(new THREE.TorusGeometry(0.07, 0.012, 8, 16, Math.PI), M(0x222222), 0, -0.02, 0.06, kettle);
  hdl.rotation.y = Math.PI / 2;
  const spoutTip = new THREE.Object3D(); spoutTip.position.set(0, 0.02, 0.33); kettle.add(spoutTip);
  const stream = mesh(new THREE.CylinderGeometry(0.008, 0.006, 1, 8), M(0xb3702e, 0.2, 0, { emissive: 0x4a1f05, emissiveIntensity: 0.6 }), 0, 0, 0, g, false);
  // glasses on the counter
  const hero = chaiGlass(g, -0.05, 1.025, -0.14, 1.0, 1);
  const pourGlass = chaiGlass(g, 0.12, 1.025, -0.36, 1.0, 0.2);
  const pourFill = pourGlass.children[0];
  const others = [[0.32, -0.3], [0.42, -0.42], [0.55, -0.28], [0.3, -0.5]].map(([x, z]) => chaiGlass(g, x, 1.025, z, 1, 1));
  const heroSteam = steam(-0.05, 1.12, -0.14, { n: 18, rise: 0.35, spread: 0.02, size: 0.035, grow: 0.1, alpha: 0.18, seed: 2 });
  g.add(heroSteam.points);

  // top hat that drops in shot 1
  const hat = new THREE.Group(); g.add(hat);
  const hm = M(0x121214, 0.4);
  cyl(0.22, 0.22, 0.016, hm, 0, 0.008, 0, hat, 28);
  cyl(0.12, 0.11, 0.26, hm, 0, 0.14, 0, hat, 24);
  cyl(0.113, 0.113, 0.05, M(0x6a1a1a, 0.5), 0, 0.04, 0, hat, 24);

  // bench
  box(1.4, 0.06, 0.35, woodM, 1.8, 0.45, 0.9, g);
  for (const x of [1.25, 2.35]) box(0.06, 0.45, 0.3, darkM, x, 0.22, 0.9, g);

  // city behind: buildings with lit windows, both sides of the street
  const winTex = (seed) => canvasTex(256, 512, (c, w, h) => {
    const r = rng(seed);
    c.fillStyle = '#18161f'; c.fillRect(0, 0, w, h);
    for (let y = 20; y < h - 20; y += 46) for (let x = 16; x < w - 16; x += 40) {
      const on = r() < 0.38;
      c.fillStyle = on ? (r() < 0.7 ? '#ffcf7a' : '#9fd4ff') : '#23212b';
      c.fillRect(x, y, 22, 28);
    }
  });
  const bRand = rng(21);
  for (const side of [-1, 1]) {
    for (let i = 0; i < 9; i++) {
      const w = 3 + bRand() * 3, h = 6 + bRand() * 9, x = -16 + i * 4 + bRand();
      const tex = winTex(i * 7 + (side > 0 ? 50 : 0));
      const mat = new THREE.MeshStandardMaterial({ map: tex, emissiveMap: tex, emissive: 0xffffff, emissiveIntensity: 0.9, roughness: 0.9 });
      box(w, h, 3, mat, x, h / 2, side < 0 ? -6.5 - bRand() * 2 : 9 + bRand() * 2, g, false);
    }
  }
  // far bokeh lights
  const bokeh = new Particles(40, (i, t, o) => {
    const side = i % 2 ? 1 : -1;
    o[0] = -15 + hash(i) * 30; o[1] = 0.8 + hash(i + 3) * 3.5; o[2] = side < 0 ? -5 - hash(i + 7) * 3 : 7 + hash(i + 9) * 3;
    o[3] = 0.25 + hash(i + 2) * 0.25; o[4] = 0.5 + 0.3 * Math.sin(t * 1.5 + i);
  }, { map: DOT, color: 0xffc070, additive: true });
  g.add(bokeh.points);
  // street lamp
  cyl(0.06, 0.08, 5, M(0x333333, 0.5, 0.7), -4.5, 2.5, 3.8, g);
  box(0.9, 0.08, 0.1, M(0x333333, 0.5, 0.7), -4.1, 4.95, 3.8, g);
  sph(0.12, E(0xffa64a, 10), -3.7, 4.85, 3.8, g).castShadow = false;
  const lamp = new THREE.PointLight(0xff9a40, 18, 14, 2); lamp.position.set(-3.7, 4.7, 3.8); g.add(lamp);

  // lights
  g.add(new THREE.HemisphereLight(0x3a4c8a, 0x1a1410, 0.55));
  const moon = new THREE.DirectionalLight(0x8fa8ff, 0.35); moon.position.set(-6, 10, 8); g.add(moon);
  const rim = new THREE.PointLight(0x6a8cff, 3, 8, 2); rim.position.set(1.5, 2.2, 2.5); g.add(rim);

  // people
  const kaka = person({ skin: 0x8a5a3a, shirt: 0xc9bea6, kurta: true, pants: 0xc9bea6, hairStyle: 'white', hat: 'cap', hatColor: 0xcfc8b8, mustache: true, mustacheColor: 0xdedad2, seed: 11 });
  kaka.g.position.set(0.25, 0, -0.98); g.add(kaka.g);
  // a gamchha towel on Kaka's shoulder
  const towel = box(0.12, 0.5, 0.05, M(0xc23b3b, 0.9), 0.2, 1.25, 0.12, kaka.g);
  towel.rotation.z = 0.15;
  const rohan = person({ skin: 0xa8734c, shirt: 0x2f8f8a, pants: 0x2b3a5a, hairStyle: 'puffy', backpack: true, seed: 4 });
  rohan.g.position.set(-0.5, 0, 0.92);
  rohan.g.rotation.y = Math.atan2(0.25 - -0.5, -0.98 - 0.92);
  g.add(rohan.g);
  kaka.arms[0].hand.add(kettle);
  kettle.rotation.set(0, 0, 0);

  const glassInHand = chaiGlass(rohan.arms[1].hand, 0, -0.03, 0.05, 1, 1); glassInHand.visible = false; glassInHand.rotation.x = 1.8;

  const tmpA = new THREE.Vector3(), tmpB = new THREE.Vector3();
  function update(lt, shot, T, talk) {
    // light flicker, string lights twinkle, packets sway
    bulbLight.intensity = 2.4 * (1 + Math.sin(T * 13) * 0.02 + Math.sin(T * 3.1) * 0.02);
    const fl = 1 + Math.sin(T * 31) * 0.12 + Math.sin(T * 17.3) * 0.08;
    flameO.scale.set(1, fl, 1); flameB.scale.set(1, 0.9 + 0.1 * fl, 1); fireLight.intensity = 1.2 * fl;
    for (const pt of parts) {
      if (pt.p) pt.p.rotation.z = Math.sin(T * 1.4 + pt.k) * 0.06;
      if (pt.light) pt.light.material.emissiveIntensity = 4 + 3 * (0.5 + 0.5 * Math.sin(T * 2 + pt.i * 1.3));
    }
    chaiTop.position.y = 1.33 + Math.sin(T * 9) * 0.002;
    panSteam.update(T, upd.scale); heroSteam.update(T, upd.scale); bokeh.update(T, upd.scale);

    // top hat only in shot 1
    hat.visible = shot === 1;
    if (shot === 1) {
      const u = seg(lt, 1.55, 2.05);
      const y = u < 1 ? lerp(1.6, 1.008, u * u) : 1.008 + Math.abs(Math.sin((lt - 2.05) * 9)) * 0.04 * Math.exp(-(lt - 2.05) * 5);
      hat.position.set(-0.3, y, -0.32); hat.rotation.set(0.25 * (1 - u), 0.4 + lt * 0.2, 0.18 * (1 - u));
    }
    hero.visible = shot <= 4 || shot >= 16;

    // Kaka: pouring in shot 3, else idle; stirring in 17
    kaka.mood = shot === 16 ? 0.3 : 0;
    const k = talk.who === 'kaka' ? talk.v : 0;
    const r = talk.who === 'rohan' ? talk.v : 0;
    kaka.update(T, k); rohan.update(T, r);
    let pour = 0;
    if (shot === 3) pour = smooth(seg(lt, 0.3, 1.0)) * (1 - smooth(seg(lt, 3.8, 4.4)));
    if (shot === 3) pose(kaka, { la: [-0.9 - 0.25 * pour, 0.15, -0.05], le: -0.5 - 0.5 * pour, ra: [-0.4, 0, 0.1], re: -0.8 });
    else pose(kaka, { la: [0, 0, -0.05], le: -0.25, ra: [0, 0, 0.05], re: -0.25 });
    kettle.rotation.x = -(kaka.arms[0].pivot.rotation.x + kaka.arms[0].elbow.rotation.x) + 0.1 + pour * 0.95;
    kaka.head.rotation.x = 0.12 + pour * 0.18;
    kaka.head.rotation.y = shot === 3 ? (pour > 0.5 ? -0.1 : 0.2) : shot === 17 ? 0.15 : 0.25 * Math.sin(T * 0.6);
    pourFill.scale.y = shot === 3 ? lerp(0.2, 1, seg(lt, 0.9, 3.8)) : shot > 3 ? 1 : 0.2;
    pourFill.position.y = 0.033 * pourFill.scale.y;
    stream.visible = pour > 0.85;
    if (stream.visible) {
      spoutTip.getWorldPosition(tmpA); g.worldToLocal(tmpA);
      tmpB.set(0.12, 1.1, -0.36);
      stream.position.copy(tmpA).add(tmpB).multiplyScalar(0.5);
      stream.scale.set(1, tmpA.distanceTo(tmpB), 1);
      stream.quaternion.setFromUnitVectors(V(0, 1, 0), tmpB.clone().sub(tmpA).normalize());
    }
    // Rohan
    rohan.mood = shot === 4 ? 0.9 : shot === 16 ? 1 : 0;
    rohan.head.rotation.z = shot === 4 ? 0.18 * smooth(seg(lt, 0.2, 0.7)) : 0;
    rohan.head.rotation.x = shot === 16 ? -0.05 : 0.08;
    const holding = shot >= 16;
    glassInHand.visible = holding;
    pose(rohan, holding ? { la: [0, 0, 0], ra: [-0.5, 0, -0.1], re: -1.3 } : { la: [0, 0, 0.05], ra: [0, 0, -0.05], re: shot === 2 ? -0.6 * Math.max(0, Math.sin(lt * 4)) : 0 });
    if (shot === 2) rohan.arms[1].pivot.rotation.x = -0.9 * smooth(seg(lt, 0.0, 0.4)); // raises a hand: "ek cutting"
    // ginger + elaichi fall into the pan (shot 17, on "adrak, elaichi")
    bits.forEach((b, i) => {
      const t0 = 1.75 + (i < 3 ? 0 : 0.7) + (i % 3) * 0.08;
      const u = seg(lt, t0, t0 + 0.45);
      b.visible = shot === 17 && lt > t0 && u < 1;
      b.position.set(-0.65 + (hash(i) - 0.5) * 0.12, lerp(1.75, 1.33, u * u), -0.45 + (hash(i + 5) - 0.5) * 0.12);
      b.rotation.set(lt * 5 + i, lt * 3, 0);
    });
  }

  const cams = {
    1: (u, lt) => ({ p: V(lerp(0.15, 0.25, ease(u)), lerp(1.3, 1.42, ease(u)), lerp(0.85, 1.35, ease(u))), l: V(-0.12, 1.12, -0.25), fov: 40 }),
    2: (u) => ({ p: V(lerp(0.55, 0.5, u), 1.62, lerp(-0.55, -0.45, u)), l: V(-0.45, 1.58, 0.92), fov: 40 }),
    3: (u) => ({ p: V(lerp(1.05, 0.85, ease(u)), lerp(1.6, 1.55, u), lerp(1.9, 1.6, ease(u))), l: V(0.05, 1.35, -0.75), fov: 46 }),
    4: (u) => ({ p: V(lerp(0.35, 0.3, u), 1.64, lerp(-0.5, -0.4, u)), l: V(-0.5, 1.58, 0.92), fov: 42 }),
    16: (u) => ({ p: V(lerp(0.85, 0.75, ease(u)), 1.74, lerp(-1.38, -1.3, ease(u))), l: V(-0.4, 1.5, 0.9), fov: 48 }),
    17: (u) => {
      const a = ease(seg(u, 0.55, 1));
      return { p: V(lerp(0.4, 0.6, a), lerp(1.62, 2.0, a), lerp(0.45, 2.9, a)), l: V(lerp(0.05, 0.0, a), lerp(1.5, 1.55, a), lerp(-0.95, -0.6, a)), fov: lerp(42, 50, a) };
    },
    18: (u) => ({ p: V(lerp(0.4, 0.0, ease(u)), lerp(2.0, 4.6, ease(u)), lerp(2.9, 8.5, ease(u))), l: V(0, lerp(1.6, 1.8, u), -0.6), fov: 50 }),
  };
  return {
    group: g, update, cams, upd,
    background: sky(0x05060f, 0x1c1a3a, 0x0a0a10), fog: new THREE.Fog(0x15132a, 9, 30),
    bloom: 0.5, exposure: 1.0, sepia: 0,
  };
}
