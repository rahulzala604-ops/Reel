// 1930s flashback sets (graded sepia in post) plus the colour "today" shot.
import * as THREE from 'three';
import {
  M, E, box, cyl, sph, mesh, woodTex, noiseTex, canvasTex, labelTex, rng, hash, clamp, smooth, ease, seg, lerp, V,
  person, pose, chaiGlass, steam, smoke, sky, Particles, DOT, PUFF, godRay, text3d, keys, chestGeo, chestMat,
} from './core.js';

const OLD = { sepia: 1, bloom: 0.45, exposure: 1.05 };
function base(extra) { return { upd: {}, ...OLD, ...extra }; }
function sunLight(g, dir, color = 0xffe2b0, intensity = 2.6, size = 30, map = 2048) {
  const d = new THREE.DirectionalLight(color, intensity);
  d.position.copy(dir.clone().normalize().multiplyScalar(60));
  d.castShadow = true;
  d.shadow.mapSize.set(map, map);
  Object.assign(d.shadow.camera, { left: -size, right: size, top: size, bottom: -size, near: 1, far: 200 });
  d.shadow.camera.updateProjectionMatrix();
  d.shadow.bias = -0.0006; d.shadow.normalBias = 0.03;
  g.add(d); g.add(d.target);
  return d;
}
const stoneTex = (seed = 1) => noiseTex('#b9ab92', '#e2d6bf', seed, [8, 8], 2600, 3);

// ===================================================================== 5: Calcutta street, 1930
export function makeCalcutta() {
  const g = new THREE.Group();
  mesh(new THREE.PlaneGeometry(120, 120).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: stoneTex(3), roughness: 0.95 }), 0, 0, 0, g);
  const facade = canvasTex(1024, 360, (c, w, h) => {
    c.fillStyle = '#e8dcc2'; c.fillRect(0, 0, w, h);
    for (let row = 0; row < 2; row++) for (let i = 0; i < 16; i++) {
      const x = 20 + i * 63, y = 40 + row * 160;
      c.fillStyle = '#3a2c1e'; c.fillRect(x, y + 25, 34, 90); c.beginPath(); c.arc(x + 17, y + 25, 17, Math.PI, 0); c.fill();
      c.fillStyle = '#cdbf9f'; c.fillRect(x - 4, y + 115, 42, 8);
    }
    c.fillStyle = '#cdbf9f'; c.fillRect(0, 170, w, 10);
  });
  const wallM = new THREE.MeshStandardMaterial({ map: facade, roughness: 0.9 });
  const plain = M(0xe2d5bb, 0.9);
  box(30, 9, 6, [plain, plain, plain, plain, wallM, plain], 0, 4.5, -15, g);
  box(31, 0.6, 7, plain, 0, 9.2, -15, g);
  for (let i = 0; i < 6; i++) box(14 - i * 0.6, 0.25, 1.2, plain, 0, 0.12 + i * 0.25, -10.4 + i * 0.5 - 2.5 + 2.5, g);
  for (let i = 0; i < 8; i++) {
    const x = -6.3 + i * 1.8;
    cyl(0.36, 0.42, 6.6, M(0xeee4cf, 0.7), x, 4.3, -11.3, g, 18);
    box(0.95, 0.35, 0.95, plain, x, 7.75, -11.3, g); box(1.0, 0.5, 1.0, plain, x, 0.95, -11.3, g);
  }
  box(15.5, 0.9, 1.6, plain, 0, 8.3, -11.3, g);
  const ped = new THREE.Shape(); ped.moveTo(-7.8, 0); ped.lineTo(7.8, 0); ped.lineTo(0, 2.6); ped.closePath();
  const pm = mesh(new THREE.ExtrudeGeometry(ped, { depth: 1.4, bevelEnabled: false }), plain, 0, 8.75, -12, g);
  cyl(3.3, 3.3, 2.2, plain, 0, 10.6, -15, g, 32);
  for (let i = 0; i < 16; i++) { const a = (i / 16) * Math.PI * 2; box(0.25, 2.2, 0.3, M(0xcfc2a5), Math.cos(a) * 3.35, 10.6, -15 + Math.sin(a) * 3.35, g).rotation.y = -a; }
  mesh(new THREE.SphereGeometry(3.4, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), M(0xd8ccb0, 0.6), 0, 11.7, -15, g);
  cyl(0.5, 0.6, 1.4, plain, 0, 15.6, -15, g); sph(0.45, plain, 0, 16.6, -15, g);
  // side blocks
  for (const s of [-1, 1]) box(14, 7, 6, [plain, plain, plain, plain, wallM, plain], s * 23, 3.5, -16, g);
  // tram on rails with overhead wire
  for (const z of [-1.3, -0.3]) box(120, 0.06, 0.12, M(0x555555, 0.4, 0.8), 0, 0.03, z - 1, g);
  const tram = new THREE.Group(); g.add(tram);
  const tWin = canvasTex(512, 128, (c, w, h) => { c.fillStyle = '#c9b48a'; c.fillRect(0, 0, w, h); for (let i = 0; i < 8; i++) { c.fillStyle = '#2a2018'; c.fillRect(14 + i * 62, 18, 44, 60); } c.fillStyle = '#6a4a2a'; c.fillRect(0, 96, w, 32); });
  const tM = new THREE.MeshStandardMaterial({ map: tWin, roughness: 0.7 });
  box(8, 2.4, 2.3, [plain, plain, plain, plain, tM, tM], 0, 1.75, 0, tram);
  box(8.4, 0.25, 2.5, M(0x4a3a2a), 0, 3.05, 0, tram);
  for (const x of [-2.8, 2.8]) for (const z of [-0.9, 0.9]) cyl(0.38, 0.38, 0.15, M(0x222222, 0.5, 0.7), x, 0.4, z, tram, 16).rotation.x = Math.PI / 2;
  const pole = cyl(0.03, 0.03, 3.2, M(0x222222), 0.8, 4.4, 0, tram, 6); pole.rotation.z = -0.5;
  cyl(0.02, 0.02, 120, M(0x222222), 0, 5.75, -1.8, g, 4).rotation.z = Math.PI / 2;
  // gas lamps
  for (const x of [-9, -3, 3, 9]) {
    cyl(0.08, 0.12, 4, M(0x2a2a2a, 0.5, 0.6), x, 2, 2.4, g);
    sph(0.22, E(0xfff0c0, 2), x, 4.15, 2.4, g).castShadow = false;
  }
  // trees
  for (const [x, z] of [[-13, -5], [12, -4], [17, 1]]) { cyl(0.35, 0.5, 4, M(0x4a3524), x, 2, z, g); sph(2.6, M(0x6d7a4a, 0.95), x, 5.3, z, g, 14, 10).scale.set(1, 0.8, 1); }
  // people + a hand-pulled rickshaw
  const walkers = [];
  const outfits = [
    { shirt: 0xf2efe6, dhoti: true, hat: 'turban', hatColor: 0xe9e1cf, mustache: true },
    { shirt: 0x7a6a55, pants: 0x3a332a, hat: 'cap', hatColor: 0xf3efe6 },
    { saree: 0xb8885a, hairStyle: 'bun' }, { shirt: 0xf0ece2, kurta: true, mustache: true, hat: 'cap', hatColor: 0xffffff },
    { shirt: 0x2a2a2a, pants: 0x222222, skin: 0xf0c8a8, hat: 'tophat', mustache: true, mustacheColor: 0x6a4a2a, hairStyle: 'short', hair: 0x6a4a2a },
    { shirt: 0xe8e2d2, dhoti: true },
  ];
  outfits.forEach((o, i) => {
    const P = person({ skin: 0x8c5e3c, ...o, seed: 30 + i });
    P.g.position.set(-8 + i * 3.4, 0, 1.2 + (i % 3) * 1.1); P.g.rotation.y = i % 2 ? Math.PI / 2 : -Math.PI / 2;
    if (i === 1) { const u = new THREE.Group(); cyl(0.012, 0.012, 0.9, M(0x222222), 0, 0.45, 0, u, 6); mesh(new THREE.ConeGeometry(0.55, 0.3, 12, 1, true), M(0x1a1a1a, 0.8, 0, { side: THREE.DoubleSide }), 0, 0.95, 0, u); u.position.set(0, -0.05, 0); P.arms[1].hand.add(u); }
    g.add(P.g); walkers.push(P);
  });
  const rick = new THREE.Group(); g.add(rick);
  for (const z of [-0.55, 0.55]) { const w = mesh(new THREE.TorusGeometry(0.6, 0.04, 6, 20), M(0x2a2018), 0, 0.62, z, rick); for (let k = 0; k < 6; k++) { const sp = cyl(0.012, 0.012, 1.2, M(0x2a2018), 0, 0.62, z, rick, 4); sp.rotation.x = Math.PI / 2; sp.rotation.y = (k / 6) * Math.PI; sp.rotation.order = 'YXZ'; } }
  box(0.9, 0.12, 1.0, M(0x5a3a22), 0, 1.0, 0, rick); box(0.12, 0.8, 1.0, M(0x5a3a22), -0.45, 1.4, 0, rick);
  for (const z of [-0.45, 0.45]) box(2.2, 0.06, 0.06, M(0x5a3a22), 1.4, 0.95, z, rick);
  const puller = person({ skin: 0x7a4e30, shirt: 0xe8e2d2, dhoti: true, hat: 'turban', hatColor: 0xd8cdb5, seed: 41 }); puller.g.position.set(2.5, 0, 0); puller.g.rotation.y = Math.PI / 2; rick.add(puller.g);
  pose(puller, { la: [-0.4, 0, 0.3], ra: [-0.4, 0, -0.3] });
  const rider = person({ skin: 0x8c5e3c, shirt: 0xf6f2ea, kurta: true, seed: 42 }); rider.g.position.set(-0.1, 0.3, 0); rider.g.rotation.y = Math.PI / 2; rick.add(rider.g);

  g.add(new THREE.HemisphereLight(0xfff2dc, 0x6a5a48, 0.9));
  sunLight(g, V(-0.6, 0.8, 0.5), 0xfff0d0, 2.8, 30);
  function update(lt, shot, T) {
    tram.position.set(lerp(-14, -6, lt / 3), 0, -1.8);
    walkers.forEach((P, i) => {
      const dir = i % 2 ? 1 : -1;
      P.g.position.x = -8 + i * 3.4 + dir * lt * 0.9;
      const sw = Math.sin(lt * 6 + i) * 0.35;
      pose(P, { la: [sw, 0, 0], ra: [i === 1 ? -0.6 : -sw, 0, 0], re: i === 1 ? -1.0 : 0 });
      P.g.position.y = Math.abs(Math.sin(lt * 6 + i)) * 0.03;
      P.update(T, 0);
    });
    rick.position.set(lerp(7, 2, lt / 3), 0, 3.6); rick.rotation.y = Math.PI;
    puller.g.position.y = Math.abs(Math.sin(lt * 8)) * 0.04; puller.update(T); rider.update(T);
  }
  return base({
    group: g, update,
    cams: { 5: (u) => ({ p: V(lerp(5, 2, ease(u)), lerp(1.0, 5.5, ease(u)), lerp(9, 19, ease(u))), l: V(0, lerp(3.5, 6.5, ease(u)), -12), fov: 52 }) },
    background: sky(0xbfd4e6, 0xf2e8d2, 0xd8ccb5), fog: new THREE.Fog(0xe8dcc4, 25, 90),
  });
}

// ===================================================================== 6: tea garden hills
const Hh = (x, z) => 2.4 * Math.sin(x * 0.08) * Math.cos(z * 0.06) + 1.4 * Math.sin(x * 0.17 + z * 0.05) + Math.max(0, -z) * 0.22 + 0.6 * Math.sin(z * 0.21);
export function makeGarden() {
  const g = new THREE.Group();
  const terrain = new THREE.PlaneGeometry(160, 160, 160, 160).rotateX(-Math.PI / 2);
  const tp = terrain.attributes.position;
  for (let i = 0; i < tp.count; i++) tp.setY(i, Hh(tp.getX(i), tp.getZ(i)));
  terrain.computeVertexNormals();
  mesh(terrain, new THREE.MeshStandardMaterial({ map: noiseTex('#6b5a3a', '#8a7a52', 12, [30, 30], 3000, 3), roughness: 1 }), 0, 0, 0, g);
  // bushes in contour rows, leaving a path to the worker at the end
  const rnd = rng(77);
  const mats = [];
  for (let r = 0; r < 44; r++) {
    const z0 = 30 - r * 1.35;
    for (let x = -42; x <= 42; x += 0.72) {
      const z = z0 + Math.sin(x * 0.12 + r * 0.4) * 0.8;
      if (Math.abs(x - 1.4) < 1.1 && z > 18.5 && z < 25) continue;
      const s = 0.85 + rnd() * 0.35;
      const slope = Math.atan(0.12 * 0.8 * Math.cos(x * 0.12 + r * 0.4));
      const m = new THREE.Matrix4().compose(V(x + (rnd() - 0.5) * 0.15, Hh(x, z) + 0.22 * s, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, -slope + (rnd() - 0.5) * 0.3, 0)), V(1.15 * s, 0.62 * s, 0.7 * s));
      mats.push(m);
    }
  }
  const bushes = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.55, 1), M(0xffffff, 0.85), mats.length);
  const col = new THREE.Color();
  mats.forEach((m, i) => { bushes.setMatrixAt(i, m); bushes.setColorAt(i, col.setHSL(0.26 + hash(i) * 0.06, 0.45, 0.26 + hash(i + 1) * 0.12)); });
  bushes.castShadow = bushes.receiveShadow = true; g.add(bushes);
  // shade trees
  for (let i = 0; i < 16; i++) {
    const x = -30 + hash(i) * 60, z = 25 - hash(i + 9) * 60;
    if (Math.abs(x - 1.4) < 4 && z > 14) continue;
    const y = Hh(x, z);
    cyl(0.1, 0.16, 6, M(0x5a4a3a), x, y + 3, z, g, 8);
    sph(2.4, M(0x5f7a45, 0.95), x, y + 6.2, z, g, 12, 8).scale.set(1.2, 0.35, 1.2);
  }
  // workers
  const workers = [];
  const spots = [[1.4, 20, 0], [-2.2, 17.2, 1], [4.6, 15.4, 2], [-5.5, 12.5, 3], [7.5, 11, 4], [-1, 9, 5]];
  for (const [x, z, i] of spots) {
    const woman = i % 2 === 1;
    const P = person(woman ? { skin: 0x7a4e30, saree: [0xc0624a, 0xd8a040, 0x5a7ac0][i % 3], hairStyle: 'bun', seed: 50 + i }
      : { skin: 0x74492c, shirt: 0xe8e0cc, dhoti: true, hat: 'turban', hatColor: 0xe0d6c0, mustache: true, seed: 50 + i });
    P.g.position.set(x, Hh(x, z), z);
    P.g.rotation.y = i === 0 ? 0.15 : hash(i) * 6;
    const basket = mesh(new THREE.ConeGeometry(0.32, 0.65, 14, 1, true), M(0xa8844e, 0.95, 0, { side: THREE.DoubleSide }), 0, 1.2, -0.32, P.g);
    basket.rotation.x = Math.PI + 0.15;
    g.add(P.g); workers.push(P);
  }
  const W0 = workers[0];
  const coins = [0, 1, 2].map(() => cyl(0.04, 0.04, 0.01, M(0xe0b050, 0.25, 1), 0, 0, 0, g, 18));
  // sun beams + morning mist
  const sunDir = V(-0.35, 0.22, -1).normalize();
  for (let i = 0; i < 5; i++) {
    const from = sunDir.clone().multiplyScalar(120).add(V(0, 0, 0));
    g.add(godRay(from, V(-20 + i * 10, 0, 10 - i * 4), 0.5, 7 + i, 0xffe2b0, 0.07));
  }
  const mist = new Particles(30, (i, t, o) => {
    o[0] = -40 + hash(i) * 80 + Math.sin(t * 0.2 + i) * 2; o[2] = 10 - hash(i + 2) * 60;
    o[1] = Hh(o[0], o[2]) + 1.2 + hash(i + 4) * 1.5; o[3] = 14 + hash(i + 5) * 10; o[4] = 0.18;
  }, { color: 0xfff2dd });
  g.add(mist.points);
  g.add(new THREE.HemisphereLight(0xfff0d8, 0x4a4a30, 1.0));
  sunLight(g, sunDir.clone().setY(0.45), 0xffd9a0, 3.0, 40);
  const fill = new THREE.DirectionalLight(0xffe8d0, 1.2); fill.position.set(2, 5, 30); g.add(fill);
  const set = base({ group: g, background: sky(0x9fb8cc, 0xffe6c0, 0xb0a080, sunDir, 0xffd890, 0.0012), fog: new THREE.Fog(0xf0dcc0, 28, 120), bloom: 0.5 });
  const tmp = new THREE.Vector3();
  set.update = (lt, shot, T) => {
    workers.forEach((P, i) => {
      const pick = Math.sin(lt * 3 + i * 1.7);
      if (i === 0) {
        const give = smooth(seg(lt, 5.1, 5.7));
        pose(P, { la: [-0.2 - 0.6 * (1 - give) * Math.max(0, pick), 0, 0], le: -0.3, ra: [-1.15 * give - 0.3 * (1 - give), 0, 0.05], re: -0.35 * give });
        P.head.rotation.x = 0.35 * give; P.head.rotation.y = -0.1;
      } else {
        pose(P, { la: [-0.9 - 0.3 * pick, 0, 0.2], le: -0.6, ra: [-0.7 + 0.3 * pick, 0, -0.2], re: -0.8 });
        P.head.rotation.x = 0.3;
      }
      P.update(T, 0);
    });
    W0.arms[1].hand.getWorldPosition(tmp); g.worldToLocal(tmp);
    coins.forEach((c, k) => {
      const t0 = 5.95 + k * 0.35;
      const u = seg(lt, t0, t0 + 0.4);
      c.visible = lt > t0;
      c.position.set(tmp.x + (hash(k) - 0.5) * 0.03, lerp(tmp.y + 0.9, tmp.y + 0.065 + k * 0.011, u * u), tmp.z + 0.02);
      c.rotation.set(u < 1 ? lt * 9 : 0, 0, u < 1 ? lt * 5 : 0);
    });
    mist.update(T, set.upd.scale);
  };
  const y0 = Hh(1.4, 20);
  set.cams = {
    6: (u, lt) => keys(lt, [
      [0, [-9, y0 + 9, 36], [2, y0 + 1, 4], 50],
      [4.4, [-2, y0 + 3.5, 28], [1.4, y0 + 1.2, 16], 46],
      [6.0, [1.2, y0 + 1.5, 22.8], [1.55, y0 + 1.3, 20.3], 46],
      [7.9, [1.25, y0 + 1.45, 22.5], [1.6, y0 + 1.22, 20.3], 44],
    ]),
  };
  return set;
}

// ===================================================================== 7: the port, chests to England
export function makePort() {
  const g = new THREE.Group();
  const sunDir = V(0.8, 0.18, -1).normalize();
  const water = new THREE.ShaderMaterial({
    uniforms: { uTime: { value: 0 }, sunDir: { value: sunDir }, deep: { value: new THREE.Color(0x0e2028) }, skyC: { value: new THREE.Color(0x7a8c96) }, far: { value: new THREE.Color(0xc8b89a) } },
    vertexShader: `varying vec3 vW; void main(){ vec4 w = modelMatrix*vec4(position,1.0); vW = w.xyz; gl_Position = projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `uniform float uTime; uniform vec3 sunDir, deep, skyC, far; varying vec3 vW;
      vec2 wave(vec2 p, vec2 d, float f, float a, float s){ float ph = dot(p, d)*f + uTime*s; return d * cos(ph) * a * f; }
      void main(){
        vec2 p = vW.xz; vec2 g = vec2(0.0);
        g += wave(p, normalize(vec2(1.0,0.3)), 0.35, 0.25, 1.1); g += wave(p, normalize(vec2(-0.4,1.0)), 0.7, 0.1, 1.7);
        g += wave(p, normalize(vec2(0.7,-0.8)), 1.6, 0.04, 2.6); g += wave(p, normalize(vec2(-1.0,-0.2)), 3.1, 0.015, 3.3);
        vec3 n = normalize(vec3(-g.x, 1.0, -g.y));
        vec3 v = normalize(cameraPosition - vW);
        float fr = 0.03 + 0.97 * pow(1.0 - max(dot(n, v), 0.0), 5.0);
        vec3 r = reflect(-v, n);
        vec3 refl = mix(skyC, vec3(0.55,0.7,0.85), clamp(r.y*1.5,0.0,1.0)*0.4);
        float sp = pow(max(dot(r, sunDir), 0.0), 220.0) * 18.0 + pow(max(dot(r, sunDir), 0.0), 20.0) * 0.4;
        vec3 c = mix(deep, refl, fr) + vec3(1.0,0.85,0.6) * sp;
        float d = length(cameraPosition.xz - vW.xz);
        c = mix(c, far, smoothstep(60.0, 260.0, d));
        gl_FragColor = vec4(c, 1.0);
      }`,
  });
  const wm = mesh(new THREE.PlaneGeometry(800, 800).rotateX(-Math.PI / 2), water, 0, 0, 0, g, false);
  wm.receiveShadow = false;
  // dock
  const plank = new THREE.MeshStandardMaterial({ map: woodTex('#6e5236', 7, [8, 2], 10), roughness: 0.9 });
  box(34, 0.4, 7, plank, -6, 1.2, 10, g);
  for (let x = -22; x <= 10; x += 3) for (const z of [6.7, 13.3]) cyl(0.18, 0.2, 2.4, M(0x3a2a1c), x, 0.2, z, g, 8);
  // chests on the dock
  const chestPos = [];
  for (let a = 0; a < 4; a++) for (let b = 0; b < 3; b++) for (let c = 0; c < 3 - (a > 2 ? 1 : 0); c++) chestPos.push([-9 + a * 0.95, 1.85 + c * 0.92, 10.6 + b * 0.95]);
  const chests = new THREE.InstancedMesh(chestGeo, chestMat, chestPos.length);
  chestPos.forEach((p, i) => chests.setMatrixAt(i, new THREE.Matrix4().makeRotationY((hash(i) - 0.5) * 0.12).setPosition(...p)));
  chests.castShadow = chests.receiveShadow = true; g.add(chests);
  const sign = labelTex([['TO LONDON', 92], ['➜', 90]], { w: 512, h: 320, bg: '#dccaa6', fg: '#2a180a' });
  cyl(0.06, 0.06, 2.4, M(0x3a2a1c), -10.6, 2.4, 12.8, g, 8);
  box(1.6, 1.0, 0.06, [M(0x5a4028), M(0x5a4028), M(0x5a4028), M(0x5a4028), new THREE.MeshStandardMaterial({ map: sign }), M(0x5a4028)], -10.6, 3.4, 12.85, g);
  // crane with a swinging chest
  cyl(0.25, 0.3, 7, M(0x3a3a3a, 0.5, 0.6), -1.5, 4.9, 8.2, g, 10);
  const arm = new THREE.Group(); arm.position.set(-1.5, 8.2, 8.2); g.add(arm);
  box(8, 0.35, 0.35, M(0x3a3a3a, 0.5, 0.6), 3.6, 0, 0, arm).rotation.z = 0.25;
  const rope = cyl(0.02, 0.02, 1, M(0x2a2218), 0, 0, 0, g, 4);
  const hang = mesh(chestGeo, chestMat, 0, 0, 0, g);
  // the steamship
  const ship = new THREE.Group(); g.add(ship);
  const hull = new THREE.BoxGeometry(30, 4.6, 7, 40, 6, 8);
  const hp = hull.attributes.position, colors = [];
  const cc = new THREE.Color();
  for (let i = 0; i < hp.count; i++) {
    let x = hp.getX(i), y = hp.getY(i), z = hp.getZ(i);
    const xn = x / 15, yn = (y + 2.3) / 4.6;
    if (xn > 0.5) z *= Math.max(0.02, 1 - Math.pow((xn - 0.5) / 0.5, 1.4));
    if (xn < -0.82) z *= 1 - Math.pow((-0.82 - xn) / 0.18, 2) * 0.45;
    z *= 0.72 + 0.28 * yn;
    if (xn > 0.6) y += Math.pow((xn - 0.6) / 0.4, 2) * 0.8 * yn;
    hp.setXYZ(i, x, y, z);
    cc.set(y < -0.9 ? 0x7a2a20 : y > 1.9 ? 0xe8e2d4 : 0x1c1c20); colors.push(cc.r, cc.g, cc.b);
  }
  hull.setAttribute('color', new THREE.Float32BufferAttribute(colors, 3));
  hull.computeVertexNormals();
  mesh(hull, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6, metalness: 0.2 }), 0, 0.9, 0, ship);
  box(23, 0.15, 5.6, plank, -1, 3.2, 0, ship);
  const cabinWin = canvasTex(512, 128, (c, w, h) => { c.fillStyle = '#efe8da'; c.fillRect(0, 0, w, h); for (let i = 0; i < 10; i++) { c.fillStyle = '#2a2a2a'; c.beginPath(); c.arc(28 + i * 50, 60, 13, 0, 7); c.fill(); } });
  const cw = new THREE.MeshStandardMaterial({ map: cabinWin, roughness: 0.7 });
  box(9, 2.0, 4.8, [M(0xefe8da), M(0xefe8da), M(0xefe8da), M(0xefe8da), cw, cw], -2, 4.25, 0, ship);
  box(4, 1.4, 4.2, [M(0xefe8da), M(0xefe8da), M(0xefe8da), M(0xefe8da), cw, cw], -1, 5.95, 0, ship);
  const funnels = [-3.6, 0.6].map((x) => { cyl(0.8, 0.85, 3.8, M(0xc7a46a, 0.6), x, 7.6, 0, ship, 20); cyl(0.82, 0.82, 0.8, M(0x151515, 0.6), x, 9.2, 0, ship, 20); const o = new THREE.Object3D(); o.position.set(x, 9.7, 0); ship.add(o); return o; });
  for (const x of [-11, 9]) cyl(0.12, 0.14, 10, M(0x4a3a2a), x, 8, 0, ship, 8);
  const rig = new THREE.BufferGeometry().setFromPoints([V(-11, 13, 0), V(-14.5, 3.4, 0), V(-11, 13, 0), V(9, 13, 0), V(9, 13, 0), V(15, 4.2, 0), V(9, 13, 0), V(0.6, 9.6, 0)]);
  ship.add(new THREE.LineSegments(rig, new THREE.LineBasicMaterial({ color: 0x2a2218 })));
  const shipPos = (lt) => V(lerp(2, 22, smooth(lt / 6.5) * 0.6 + lt / 6.5 * 0.4), 0, lerp(-4, -14, lt / 6.5));
  const smokes = funnels.map((f, k) => smoke((birth) => { const p = shipPos(birth); return V(p.x + f.position.x, 9.7, p.z); }, { n: 40, life: 4.5, rise: 5, wind: [-3.5, 0, 0.5], size: 1.0, grow: 3.5, alpha: 0.55, seed: k * 7 }));
  smokes.forEach((s) => g.add(s.points));
  // watcher on the dock
  const watcher = person({ skin: 0x74492c, shirt: 0xe8e0cc, dhoti: true, hat: 'turban', hatColor: 0xe0d6c0, mustache: true, seed: 61 });
  watcher.g.position.set(-2.2, 1.4, 7.4); watcher.g.rotation.y = Math.PI * 0.85; g.add(watcher.g);
  pose(watcher, { la: [0.05, 0, 0], ra: [0.05, 0, 0] });
  // gulls
  const gulls = [];
  for (let i = 0; i < 6; i++) {
    const b = new THREE.Group();
    const wingG = new THREE.BufferGeometry().setFromPoints([V(0, 0, 0), V(0.5, 0.08, 0.12), V(0, 0, 0.25)]);
    const wm2 = new THREE.MeshBasicMaterial({ color: 0x2a2a2a, side: THREE.DoubleSide });
    const l = new THREE.Mesh(wingG, wm2), r = new THREE.Mesh(wingG, wm2); r.scale.x = -1;
    b.add(l, r); b.userData = { l, r }; g.add(b); gulls.push(b);
  }
  g.add(new THREE.HemisphereLight(0xffeccc, 0x3a4a50, 0.8));
  sunLight(g, V(0.6, 0.5, -0.4), 0xffd9a8, 2.6, 30);
  const set = base({ group: g, background: sky(0xa8c0d0, 0xf5dfb8, 0x8a8a80, sunDir, 0xffd090, 0.0015), fog: new THREE.Fog(0xead8b5, 60, 260), bloom: 0.45, exposure: 0.95 });
  set.update = (lt, shot, T) => {
    water.uniforms.uTime.value = T;
    const p = shipPos(lt);
    ship.position.copy(p).setY(Math.sin(T * 0.9) * 0.12);
    ship.rotation.set(Math.sin(T * 0.7) * 0.015, 0, Math.sin(T * 0.55) * 0.02);
    // crane lowers a chest toward the deck early in the shot
    const sw = Math.sin(lt * 1.6) * 0.12;
    arm.rotation.y = lerp(-0.2, 0.25, smooth(seg(lt, 0, 2.5)));
    const tip = V(-1.5 + Math.cos(arm.rotation.y) * 7.4, 9.9, 8.2 - Math.sin(arm.rotation.y) * 7.4);
    const drop = lerp(5.5, 3.2, smooth(seg(lt, 0.3, 2.6)));
    const hp2 = V(tip.x + sw, drop, tip.z);
    hang.position.copy(hp2); hang.rotation.y = sw * 2;
    rope.position.copy(tip.clone().add(hp2).multiplyScalar(0.5).add(V(0, 0.25, 0))); rope.scale.y = tip.y - hp2.y - 0.45;
    smokes.forEach((s) => s.update(lt, set.upd.scale));
    watcher.update(T); watcher.head.rotation.y = -0.2;
    gulls.forEach((b, i) => {
      const a = T * 0.4 + i * 1.1;
      b.position.set(4 + Math.cos(a) * (6 + i), 11 + Math.sin(a * 1.3) * 1.5 + i * 0.4, -2 + Math.sin(a) * (5 + i));
      b.rotation.y = -a; const f = Math.sin(T * 9 + i) * 0.6; b.userData.l.rotation.z = f; b.userData.r.rotation.z = -f;
    });
  };
  set.cams = {
    7: (u, lt) => keys(lt, [
      [0, [-6.4, 2.6, 15.2], [-7.8, 2.6, 10.4], 44],
      [2.6, [-5, 4.5, 17], [0, 3.6, 2], 48],
      [5.0, [-3.2, 3.6, 12.6], [12, 3.8, -8], 46],
      [6.6, [-3.0, 3.5, 12.2], [14, 4.0, -10], 44],
    ]),
  };
  return set;
}

// ===================================================================== 8: godown during the Great Depression
export function makeGodown() {
  const g = new THREE.Group();
  const wallTex = woodTex('#5e4128', 13, [6, 2], 8);
  const wallM = new THREE.MeshStandardMaterial({ map: wallTex, roughness: 0.9, side: THREE.BackSide });
  mesh(new THREE.BoxGeometry(16, 8, 32), wallM, 0, 4, -10, g, false).receiveShadow = true;
  mesh(new THREE.PlaneGeometry(16, 32).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: woodTex('#4a3220', 14, [4, 8], 8), roughness: 0.85 }), 0, 0.01, -10, g);
  for (let z = -24; z <= 4; z += 4) { box(16, 0.3, 0.3, M(0x3a2818), 0, 7.6, z, g); }
  // high windows on the left wall with light shafts
  for (let z = -20; z <= 2; z += 5.5) {
    box(0.05, 1.4, 2.2, E(0xfff0d0, 4), -7.95, 6, z, g, false);
    g.add(godRay(V(-7.9, 6, z), V(1.5, 0, z + 1.5), 0.9, 1.6, 0xffe6c0, 0.22));
  }
  const light = new THREE.DirectionalLight(0xffe2b8, 2.2);
  light.position.set(-20, 16, 2); light.target.position.set(0, 0, -6); light.castShadow = true;
  light.shadow.mapSize.set(1024, 1024); Object.assign(light.shadow.camera, { left: -20, right: 20, top: 20, bottom: -20 }); g.add(light, light.target);
  g.add(new THREE.HemisphereLight(0xd8c8b0, 0x2a1e14, 0.45));
  const lantern = sph(0.18, E(0xffc070, 8), 0, 5.2, -6, g); lantern.castShadow = false;
  const ll = new THREE.PointLight(0xffb060, 8, 16, 2); ll.position.set(0, 5, -6); g.add(ll);
  // chest stacks that fill up
  const spots = [];
  for (const side of [-1, 1]) for (let c = 0; c < 3; c++) for (let z = -18; z <= 2; z += 1) for (let lv = 0; lv < 5; lv++) {
    spots.push({ x: side * (1.5 + c * 0.95), z, y: 0.46 + lv * 0.92, lv, k: spots.length });
  }
  const pre = spots.filter((s) => s.lv < 2), later = spots.filter((s) => s.lv >= 2);
  later.sort((a, b) => a.lv - b.lv || hash(a.k) - hash(b.k));
  later.forEach((s, i) => (s.t0 = 2.4 + (i / later.length) * 2.3));
  pre.forEach((s) => (s.t0 = -1));
  const all = pre.concat(later);
  const inst = new THREE.InstancedMesh(chestGeo, chestMat, all.length);
  inst.castShadow = inst.receiveShadow = true; g.add(inst);
  const mtx = new THREE.Matrix4(), q = new THREE.Quaternion(), sc = V(1, 1, 1), ps = V(0, 0, 0);
  // falling price chart on a slate board
  const board = canvasTex(1024, 640, () => {});
  const boardM = new THREE.MeshStandardMaterial({ map: board, roughness: 0.8, emissiveMap: board, emissive: 0xffffff, emissiveIntensity: 0.25 });
  box(6.4, 4, 0.1, [M(0x3a2818), M(0x3a2818), M(0x3a2818), M(0x3a2818), boardM, M(0x3a2818)], 0, 3.6, -25.8, g);
  let lastP = -1;
  function drawBoard(p) {
    if (Math.abs(p - lastP) < 0.004) return; lastP = p;
    const c = board.userData.ctx, w = 1024, h = 640;
    c.fillStyle = '#1f2420'; c.fillRect(0, 0, w, h);
    c.strokeStyle = '#d8d2c0'; c.lineWidth = 6; c.beginPath(); c.moveTo(120, 80); c.lineTo(120, 540); c.lineTo(960, 540); c.stroke();
    c.fillStyle = '#e8e2d0'; c.font = '900 64px "Noto Serif", serif'; c.textAlign = 'center'; c.fillText('CHAI KE DAAM', 540, 80);
    c.font = '700 40px "Noto Serif", serif';
    ['1928', '1929', '1930', '1931', '1932'].forEach((y, i) => c.fillText(y, 180 + i * 190, 600));
    const pts = [[180, 170], [370, 150], [560, 240], [750, 400], [940, 500]];
    c.strokeStyle = '#ff5040'; c.lineWidth = 14; c.lineJoin = 'round'; c.beginPath();
    const total = pts.length - 1, upto = p * total;
    pts.forEach(([x, y], i) => { if (i === 0) c.moveTo(x, y); else if (i <= upto) c.lineTo(x, y); });
    const i0 = Math.floor(upto);
    if (i0 < total) { const f = upto - i0, [x0, y0] = pts[i0], [x1, y1] = pts[i0 + 1]; c.lineTo(x0 + (x1 - x0) * f, y0 + (y1 - y0) * f); }
    c.stroke();
    if (p > 0.98) { c.fillStyle = '#ff5040'; c.beginPath(); c.moveTo(940, 545); c.lineTo(905, 470); c.lineTo(975, 470); c.fill(); }
    board.needsUpdate = true;
  }
  const dust = new Particles(160, (i, t, o) => {
    const z = -20 + (i % 5) * 5.5 + 0.5;
    const u = hash(i * 1.3);
    o[0] = lerp(-7, 1.5, u) + Math.sin(t * 0.3 + i) * 0.2; o[1] = lerp(6, 0.3, u) + Math.sin(t * 0.5 + i * 2) * 0.15; o[2] = z + u * 1.5 + (hash(i + 4) - 0.5) * 1.2;
    o[3] = 0.03; o[4] = 0.7;
  }, { map: DOT, color: 0xfff0d0, additive: true });
  g.add(dust.points);
  const set = base({ group: g, background: null, fog: new THREE.Fog(0x2a2018, 8, 40), bloom: 0.6 });
  set.update = (lt, shot, T) => {
    all.forEach((s, i) => {
      const u = s.t0 < 0 ? 1 : seg(lt, s.t0, s.t0 + 0.35);
      ps.set(s.x, s.y + (1 - u * u) * 4.5, s.z);
      sc.setScalar(u > 0 ? 1 : 0.0001);
      q.setFromEuler(new THREE.Euler(0, (hash(i) - 0.5) * 0.1, 0));
      inst.setMatrixAt(i, mtx.compose(ps, q, sc));
    });
    inst.instanceMatrix.needsUpdate = true;
    drawBoard(smooth(seg(lt, 1.3, 2.7)));
    dust.update(T, set.upd.scale);
  };
  set.cams = { 8: (u) => ({ p: V(0.2, lerp(1.6, 2.2, u), lerp(5, -10, ease(u))), l: V(0, lerp(2.4, 3.4, u), -26), fov: 54 }) };
  return set;
}

// ===================================================================== 9: company office, new customers
export function makeOffice() {
  const g = new THREE.Group();
  const panel = new THREE.MeshStandardMaterial({ map: woodTex('#3d2a1a', 15, [3, 1], 6), roughness: 0.75 });
  mesh(new THREE.PlaneGeometry(10, 8).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: woodTex('#5a3c24', 16, [4, 3], 10), roughness: 0.7 }), 0, 0.01, 0, g);
  box(0.2, 4.5, 8, panel, -5, 2.25, 0, g); box(0.2, 4.5, 8, panel, 5, 2.25, 0, g); box(10, 0.2, 8, panel, 0, 4.5, 0, g);
  // back wall with a big window (x -2.2..2.2, y 0.9..3.7)
  box(2.8, 4.5, 0.2, panel, -3.6, 2.25, -4, g); box(2.8, 4.5, 0.2, panel, 3.6, 2.25, -4, g);
  box(4.4, 0.9, 0.2, panel, 0, 0.45, -4, g); box(4.4, 0.8, 0.2, panel, 0, 4.1, -4, g);
  box(0.12, 2.8, 0.14, M(0x2a1c10), 0, 2.3, -4, g); box(4.4, 0.12, 0.14, M(0x2a1c10), 0, 2.3, -4, g);
  // outside: bright street with a crowd
  mesh(new THREE.PlaneGeometry(80, 60).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: stoneTex(5), roughness: 0.95 }), 0, -0.4, -34, g);
  for (let i = 0; i < 8; i++) box(5, 8 + hash(i) * 5, 4, M(0xe8dcc0, 0.9), -18 + i * 5.2, 4, -30, g);
  const crowd = [];
  const looks = [
    { shirt: 0xf2efe6, dhoti: true, hat: 'turban', hatColor: 0xe8e0cc }, { saree: 0xb07a4a, hairStyle: 'bun' },
    { shirt: 0xe8e4d8, kurta: true, hat: 'cap' }, { shirt: 0x8a7a60, pants: 0x4a4030, hairStyle: 'short' },
    { saree: 0x8a5a3a, hairStyle: 'bun' }, { shirt: 0xf0ece2, dhoti: true, mustache: true },
  ];
  for (let i = 0; i < 22; i++) {
    const P = person({ skin: [0x8c5e3c, 0x74492c, 0x9c6a45][i % 3], ...looks[i % looks.length], seed: 70 + i, scale: i % 7 === 3 ? 0.7 : 1 });
    P.g.position.set(-9 + (i % 11) * 1.7 + hash(i) * 0.8, -0.4, -9 - Math.floor(i / 11) * 2.5 - hash(i + 1) * 1.5);
    P.g.rotation.y = (hash(i + 3) - 0.5) * 2.5;
    g.add(P.g); crowd.push(P);
  }
  const outside = new THREE.DirectionalLight(0xfff0d8, 3.2);
  outside.position.set(4, 14, -20); outside.target.position.set(0, 0, 0); outside.castShadow = true;
  outside.shadow.mapSize.set(1024, 1024); Object.assign(outside.shadow.camera, { left: -18, right: 18, top: 18, bottom: -18 });
  g.add(outside, outside.target);
  g.add(godRay(V(0, 3.4, -4.2), V(0.3, 0, 1.5), 1.6, 2.4, 0xfff0d0, 0.16));
  g.add(new THREE.HemisphereLight(0xd8c8b0, 0x1a120c, 0.35));
  // desk, ledger, lamp
  const deskM = M(0x3a2414, 0.5);
  box(3.4, 0.1, 1.4, deskM, 0, 0.82, 0.9, g);
  for (const x of [-1.6, 1.6]) box(0.12, 0.8, 1.3, deskM, x, 0.4, 0.9, g);
  const ledger = canvasTex(1024, 640, (c, w, h) => {
    c.fillStyle = '#efe6cf'; c.fillRect(0, 0, w, h);
    c.strokeStyle = '#9a8a6a'; c.lineWidth = 2; for (let y = 60; y < h; y += 34) { c.beginPath(); c.moveTo(20, y); c.lineTo(w - 20, y); c.stroke(); }
    c.fillStyle = '#4a3a2a'; c.font = '500 26px "Noto Serif", serif';
    for (let i = 0; i < 14; i++) { c.fillText('Tea ...........', 40, 90 + i * 34); c.fillText('£ ' + (900 - i * 55), 360, 90 + i * 34); c.fillText('£ ' + (1200 - i * 41), 640, 90 + i * 34); }
    c.fillStyle = '#c0281c'; c.font = '900 120px "Noto Serif", serif'; c.save(); c.translate(w / 2, h / 2); c.rotate(-0.18); c.textAlign = 'center'; c.fillText('LOSS', 0, 40); c.restore();
    c.fillStyle = 'rgba(60,40,20,.25)'; c.fillRect(w / 2 - 4, 0, 8, h);
  });
  const lm = new THREE.MeshStandardMaterial({ map: ledger, roughness: 0.9 });
  const book = mesh(new THREE.BoxGeometry(1.0, 0.04, 0.62), [M(0x5a1a14), M(0x5a1a14), lm, M(0x5a1a14), M(0x5a1a14), M(0x5a1a14)], 0, 0.89, 1.0, g);
  for (let i = 0; i < 4; i++) for (let k = 0; k < 6 - i; k++) cyl(0.045, 0.045, 0.012, M(0xd4a850, 0.3, 1), 0.8 + i * 0.12, 0.88 + k * 0.013, 0.8 + (i % 2) * 0.1, g, 16);
  cyl(0.08, 0.1, 0.03, M(0x8a6a2a, 0.3, 1), -1.1, 0.885, 0.75, g, 16); cyl(0.012, 0.012, 0.35, M(0x8a6a2a, 0.3, 1), -1.1, 1.05, 0.75, g, 6);
  const shade = mesh(new THREE.CylinderGeometry(0.06, 0.2, 0.14, 16, 1, true), M(0x1f5a2a, 0.4, 0.1, { side: THREE.DoubleSide, emissive: 0x1f5a2a, emissiveIntensity: 0.4 }), -1.1, 1.25, 0.75, g);
  const lampL = new THREE.PointLight(0xffd8a0, 3, 4, 2); lampL.position.set(-1.1, 1.15, 0.8); g.add(lampL);
  sph(0.04, E(0xfff0c0, 10), -1.1, 1.2, 0.75, g).castShadow = false;
  // three company men in top hats
  const men = [-1.05, 0, 1.05].map((x, i) => {
    const P = person({ skin: 0xf0c8a8, shirt: [0x222226, 0x2e2a26, 0x1e2228][i], pants: 0x1a1a1e, hairStyle: 'short', hair: [0x6a4a2a, 0x3a2a1a, 0x9a8a7a][i], hat: 'tophat', mustache: true, mustacheColor: [0x6a4a2a, 0x3a2a1a, 0xcac0b0][i], seed: 80 + i });
    P.g.position.set(x, 0, 0.05); g.add(P.g);
    box(0.08, 0.3, 0.02, M(0xffffff, 0.6), 0, 1.3, 0.16, P.g); // shirt front
    return P;
  });
  const set = base({ group: g, background: sky(0xd8e4ee, 0xfff4e0, 0xe0d0b0), fog: null, bloom: 0.5, exposure: 1.0 });
  set.update = (lt, shot, T) => {
    const turn = smooth(seg(lt, 2.1, 2.9));
    men.forEach((P, i) => {
      P.mood = 0.9 - turn * 0.7;
      P.update(T, 0);
      P.head.rotation.y = turn * (i === 0 ? 2.2 : i === 2 ? -2.2 : 2.6);
      P.g.rotation.y = turn * (i === 0 ? 0.7 : i === 2 ? -0.7 : 0.4);
      P.head.rotation.x = (1 - turn) * 0.3;
      if (i === 1) pose(P, { la: [-0.4 * (1 - turn), 0, 0.5 * (1 - turn)], le: -1.9 * (1 - turn), ra: [-0.3 - 2.2 * smooth(seg(lt, 3.0, 3.5)), 0, 0], re: 0 });
      else pose(P, { la: [-0.3, 0, 0], le: -0.9, ra: [-0.3, 0, 0], re: -0.9 });
    });
    crowd.forEach((P, i) => { P.update(T, 0); pose(P, { la: [Math.sin(T * 2 + i) * 0.2, 0, 0], ra: [-Math.sin(T * 2 + i) * 0.2, 0, 0] }); });
  };
  set.cams = {
    9: (u, lt) => {
      const y = lerp(1.3, 2.75, smooth(seg(lt, 1.8, 3.4))) - 0.55 * smooth(seg(lt, 3.9, 5.6));
      const z = lerp(3.0, -2.9, ease(seg(lt, 2.2, 5.6)));
      const lz = lerp(0.9, -14, ease(seg(lt, 1.9, 4.4)));
      return { p: V(0.45, y, z), l: V(0, lerp(1.2, 1.3, u), lz), fov: lerp(46, 50, u) };
    },
  };
  return set;
}

// ===================================================================== 10: railway station, free chai
export function makeStation() {
  const g = new THREE.Group();
  mesh(new THREE.PlaneGeometry(200, 80).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: noiseTex('#7a7064', '#9a9084', 20, [40, 16], 3000, 3), roughness: 1 }), 0, 0, 0, g);
  for (let x = -60; x < 60; x += 0.8) box(0.25, 0.1, 2.6, M(0x4a3a2a), x, 0.05, 0, g, false);
  for (const z of [-0.75, 0.75]) box(140, 0.12, 0.1, M(0x6a6a6a, 0.3, 0.9), 0, 0.15, z, g);
  const platM = new THREE.MeshStandardMaterial({ map: stoneTex(21), roughness: 0.95 });
  box(70, 1.0, 6, platM, 0, 0.5, 4.6, g);
  for (let x = -30; x <= 30; x += 6) { cyl(0.12, 0.16, 4.2, M(0x2a3a2a, 0.4, 0.6), x, 3.1, 6.6, g, 10); cyl(0.12, 0.16, 4.2, M(0x2a3a2a, 0.4, 0.6), x, 3.1, 2.6, g, 10); }
  box(70, 0.2, 6.6, M(0x5a4a3a), 0, 5.25, 4.6, g);
  const hw = labelTex([['HOWRAH', 120]], { w: 768, h: 220, bg: '#efe6cf', fg: '#1e1810' });
  box(3.2, 0.9, 0.06, [M(0x2a2a2a), M(0x2a2a2a), M(0x2a2a2a), M(0x2a2a2a), new THREE.MeshStandardMaterial({ map: hw }), new THREE.MeshStandardMaterial({ map: hw })], 1, 4.5, 2.6, g);
  // the free-tea stall
  const stall = new THREE.Group(); stall.position.set(7.5, 1.0, 4.6); g.add(stall);
  box(3.2, 0.9, 1.0, new THREE.MeshStandardMaterial({ map: woodTex('#6a4a2e', 22), roughness: 0.8 }), 0, 0.45, 0, stall);
  box(3.3, 0.05, 1.1, M(0xc8c0b0, 0.4, 0.5), 0, 0.92, 0, stall);
  for (let i = 0; i < 7; i++) for (let k = 0; k < 3; k++) chaiGlass(stall, -1.35 + i * 0.3, 0.945, -0.3 + k * 0.22, 1.3, 1);
  const urn = mesh(new THREE.LatheGeometry([0.05, 0.28, 0.33, 0.32, 0.26, 0.15, 0.1, 0.12, 0].map((r, i) => new THREE.Vector2(r, i * 0.11)), 20), M(0xb08a50, 0.25, 0.95), 1.15, 0.95, 0.1, stall);
  const urnSteam = steam(8.65, 2.95, 4.7, { n: 26, rise: 1.2, spread: 0.1, size: 0.25, grow: 0.8, alpha: 0.35, seed: 8 }); g.add(urnSteam.points);
  const banner = labelTex([['MUFT CHAI', 150], ['FREE TEA', 70]], { w: 1024, h: 420, bg: '#f2e6c8', fg: '#2a1408' });
  for (const x of [-1.5, 1.5]) cyl(0.05, 0.05, 2.6, M(0x3a2a1c), x, 2.2, -0.4, stall, 8);
  box(3.3, 1.35, 0.05, [M(0x3a2a1c), M(0x3a2a1c), M(0x3a2a1c), M(0x3a2a1c), new THREE.MeshStandardMaterial({ map: banner }), M(0x3a2a1c)], 0, 2.85, -0.4, stall);
  const vendor = person({ skin: 0x7a4e30, shirt: 0xf0ece0, kurta: true, hat: 'cap', hatColor: 0xffffff, mustache: true, seed: 91 });
  vendor.g.position.set(0.3, 0, -0.75); stall.add(vendor.g);
  const crowd = [];
  const looks = [{ shirt: 0xf2efe6, dhoti: true, hat: 'turban', hatColor: 0xe8e0cc, mustache: true }, { saree: 0xb07a4a, hairStyle: 'bun' }, { shirt: 0xe8e4d8, kurta: true, hat: 'cap' }, { shirt: 0x8a7a60, pants: 0x4a4030 }, { shirt: 0xf0ece2, dhoti: true }];
  for (let i = 0; i < 7; i++) {
    const P = person({ skin: [0x8c5e3c, 0x74492c, 0x9c6a45][i % 3], ...looks[i % 5], seed: 95 + i });
    P.g.position.set(5.2 + i * 0.8 + hash(i) * 0.3, 1.0, 6.0 + hash(i + 2) * 0.9);
    P.g.rotation.y = Math.PI + (hash(i + 5) - 0.5) * 0.8;
    const cup = chaiGlass(P.arms[1].hand, 0, -0.03, 0.05, 1.2, 1); cup.rotation.x = 1.6; cup.visible = i % 2 === 0;
    g.add(P.g); crowd.push(P);
  }
  // locomotive
  const loco = new THREE.Group(); g.add(loco);
  const iron = M(0x1c1c1e, 0.45, 0.7), brass = M(0xb8904a, 0.3, 0.9);
  cyl(1.05, 1.05, 6.2, iron, 0.6, 2.5, 0, loco, 24).rotation.z = Math.PI / 2;
  cyl(1.12, 1.12, 0.9, iron, 3.9, 2.5, 0, loco, 24).rotation.z = Math.PI / 2;
  cyl(0.85, 0.85, 0.1, M(0x2a2a2a, 0.5, 0.6), 4.37, 2.5, 0, loco, 24).rotation.z = Math.PI / 2;
  sph(0.18, E(0xfff0c0, 6), 4.45, 3.3, 0, loco).castShadow = false;
  cyl(0.3, 0.38, 1.3, iron, 3.8, 4.0, 0, loco, 16); cyl(0.42, 0.42, 0.15, iron, 3.8, 4.7, 0, loco, 16);
  sph(0.45, brass, 1.4, 3.55, 0, loco, 16, 10);
  box(2.2, 2.8, 2.6, iron, -3.4, 3.0, 0, loco); box(2.5, 0.2, 2.9, iron, -3.4, 4.5, 0, loco);
  box(9.5, 0.5, 2.5, M(0x3a1a14, 0.5, 0.4), 0, 1.4, 0, loco);
  const ptm = mesh(new THREE.ConeGeometry(1.1, 1.0, 4), iron, 5.1, 0.9, 0, loco); ptm.rotation.z = Math.PI / 2; ptm.rotation.x = Math.PI / 4;
  const wheels = [];
  for (const x of [-2.4, -0.4, 1.6]) for (const z of [-1.15, 1.15]) {
    const w = cyl(0.85, 0.85, 0.15, M(0x2a1410, 0.5, 0.5), x, 0.9, z, loco, 24); w.rotation.x = Math.PI / 2;
    box(1.2, 0.12, 0.05, brass, 0, 0, 0.09 * Math.sign(z), w).rotation.z = 0; wheels.push(w);
  }
  const rods = [-1.2, 1.2].map((z) => box(4.2, 0.12, 0.06, M(0x9a9a9a, 0.3, 0.9), -0.4, 0.9, z * 1.06, loco));
  box(5, 2.2, 2.5, iron, -7, 2.0, 0, loco);
  const locoX = (lt) => lerp(-26, -1.5, ease(seg(lt, 0, 3.4)));
  const chimney = smoke((b) => V(locoX(b) + 3.8, 4.8, 0), { n: 50, life: 4, rise: 5, wind: [-2.2, 0, 1.2], size: 0.8, grow: 3.4, alpha: 0.6, seed: 4 });
  const hiss = smoke((b) => V(locoX(b) + 2.2, 0.6, 1.6), { n: 24, life: 1.8, rise: 1.2, wind: [0, 0, 2.5], size: 0.5, grow: 2.0, alpha: 0.4, seed: 9 });
  g.add(chimney.points, hiss.points);
  g.add(new THREE.HemisphereLight(0xfff0dc, 0x5a5048, 0.7));
  sunLight(g, V(-0.5, 0.7, 0.6), 0xfff0d0, 2.6, 35);
  const set = base({ group: g, background: sky(0xc8d8e4, 0xf4e8d0, 0xa09080), fog: new THREE.Fog(0xe8dcc8, 20, 90), bloom: 0.5 });
  set.update = (lt, shot, T) => {
    const x = locoX(lt);
    loco.position.set(x, 0, 0);
    const ang = -(x + 26) / 0.85;
    wheels.forEach((w) => (w.rotation.y = ang));
    rods.forEach((r) => { r.position.y = 0.9 + Math.sin(ang) * 0.35; r.position.x = -0.4 + Math.cos(ang) * 0.35; });
    chimney.update(lt, set.upd.scale); hiss.update(lt, set.upd.scale); urnSteam.update(T, set.upd.scale);
    vendor.update(T, 0); pose(vendor, { la: [-0.8, 0, 0], le: -0.8, ra: [-0.9 + Math.sin(T * 2) * 0.1, 0, 0], re: -0.6 });
    crowd.forEach((P, i) => { P.update(T, 0); pose(P, { la: [0, 0, 0], ra: i % 2 === 0 ? [-0.5, 0, 0] : [0, 0, 0], re: i % 2 === 0 ? -1.1 : 0 }); });
  };
  set.cams = {
    10: (u, lt) => keys(lt, [
      [0, [9, 1.3, -3.2], [-6, 2.8, 0], 48],
      [3.0, [7, 1.9, -3.8], [1, 3, 0], 50],
      [4.6, [5.4, 2.6, 10.4], [7.6, 2.6, 4.4], 46],
      [6.5, [5.6, 2.5, 9.8], [7.6, 2.7, 4.4], 44],
    ]),
  };
  return set;
}

// ===================================================================== 11: chai van in the villages
export function makeVillage() {
  const g = new THREE.Group();
  mesh(new THREE.PlaneGeometry(200, 200).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: noiseTex('#8a7450', '#a89068', 30, [40, 40], 3000, 3), roughness: 1 }), 0, 0, 0, g);
  box(200, 0.02, 3.2, new THREE.MeshStandardMaterial({ map: noiseTex('#b09a74', '#c8b48e', 31, [60, 2], 2500, 3), roughness: 1 }), 0, 0.01, 0, g, false);
  const thatch = canvasTex(256, 256, (c, w, h) => { const r = rng(4); c.fillStyle = '#8a6a3a'; c.fillRect(0, 0, w, h); for (let i = 0; i < 900; i++) { c.strokeStyle = r() < 0.5 ? '#6a4a22' : '#b08a50'; c.beginPath(); const x = r() * w, y = r() * h; c.moveTo(x, y); c.lineTo(x + (r() - 0.5) * 6, y + 18); c.stroke(); } }, [4, 2]);
  const mud = new THREE.MeshStandardMaterial({ map: noiseTex('#a8845a', '#c09a6a', 32, [3, 1], 1500, 4), roughness: 1 });
  const hutSpots = [[-14, -6], [-8, -8], [-2, -6.5], [5, -7.5], [11, -6], [17, -8], [-11, 6.5], [8, 7]];
  hutSpots.forEach(([x, z], i) => {
    const s = 0.9 + hash(i) * 0.3;
    cyl(1.4 * s, 1.5 * s, 1.8 * s, mud, x, 0.9 * s, z, g, 20);
    mesh(new THREE.ConeGeometry(2.0 * s, 1.7 * s, 20), new THREE.MeshStandardMaterial({ map: thatch, roughness: 1 }), x, 1.8 * s + 0.8 * s, z, g);
    box(0.7, 1.2, 0.1, M(0x2a1c10), x, 0.6, z + 1.45 * s * Math.sign(-z || 1) * -1, g);
  });
  // palms
  for (let i = 0; i < 8; i++) {
    const x = -20 + i * 6 + hash(i) * 3, z = (i % 2 ? -11 : 10) + hash(i + 3) * 2;
    const tg = new THREE.Group(); tg.position.set(x, 0, z); g.add(tg);
    let px = 0, py = 0;
    for (let k = 0; k < 8; k++) { const c = cyl(0.16, 0.19, 0.9, M(0x6a5a44), px, py + 0.45, 0, tg, 8); c.rotation.z = -0.06 * k; px += Math.sin(0.06 * k) * 0.9; py += Math.cos(0.06 * k) * 0.9; }
    for (let k = 0; k < 8; k++) { const l = mesh(new THREE.SphereGeometry(1, 8, 4), M(0x5a7a3a, 0.9), px, py, 0, tg); l.scale.set(1.8, 0.08, 0.35); l.rotation.set(0, (k / 8) * Math.PI * 2, -0.35); l.geometry.translate(0, 0, 0); l.position.x += Math.cos((k / 8) * Math.PI * 2) * 1.2; l.position.z -= Math.sin((k / 8) * Math.PI * 2) * 1.2; }
  }
  // wheat clumps
  const clumps = new THREE.InstancedMesh(new THREE.ConeGeometry(0.15, 0.9, 5), M(0xc8a860, 0.9), 500);
  for (let i = 0; i < 500; i++) { const x = -40 + hash(i) * 80, z = hash(i + 1) < 0.5 ? -3.5 - hash(i + 2) * 3 : 10 + hash(i + 2) * 4; clumps.setMatrixAt(i, new THREE.Matrix4().makeTranslation(x, 0.45, z)); }
  g.add(clumps);
  // the chai van
  const van = new THREE.Group(); g.add(van);
  const body = M(0x3a5a4a, 0.5, 0.3);
  const side = labelTex([['CHAI', 160], ['PIYO, TAAZA RAHO', 50]], { w: 1024, h: 420, bg: '#e9dcbc', fg: '#2a1408' });
  const sm = new THREE.MeshStandardMaterial({ map: side, roughness: 0.6 });
  box(3.2, 1.7, 1.8, [body, body, body, body, sm, sm], -0.4, 1.45, 0, van);
  box(1.4, 1.1, 1.7, body, 1.85, 1.15, 0, van);
  box(1.0, 0.6, 1.6, M(0x1a1a1a, 0.2, 0.5), 1.6, 1.85, 0, van);
  box(1.0, 0.08, 1.75, body, 1.6, 2.2, 0, van);
  for (const x of [-1.3, 1.8]) for (const z of [-0.95, 0.95]) { const w = cyl(0.42, 0.42, 0.22, M(0x161616, 0.8), x, 0.42, z, van, 20); w.rotation.x = Math.PI / 2; cyl(0.2, 0.2, 0.24, M(0xc8c0b0, 0.3, 0.9), 0, 0, 0, w, 12); }
  sph(0.12, E(0xfff0c0, 3), 2.56, 1.2, 0.6, van).castShadow = false; sph(0.12, E(0xfff0c0, 3), 2.56, 1.2, -0.6, van).castShadow = false;
  mesh(new THREE.LatheGeometry([0.05, 0.38, 0.42, 0.4, 0.3, 0.12, 0].map((r, i) => new THREE.Vector2(r, i * 0.14)), 18), M(0xb08a50, 0.25, 0.95), -0.6, 2.3, 0, van);
  const vanX = (lt) => lerp(-10, 6, lt / 3.75);
  const vSteam = steam(0, 0, 0, { n: 20, rise: 1.0, spread: 0.08, size: 0.2, grow: 0.7, alpha: 0.4, seed: 3 });
  g.add(vSteam.points);
  const dust = smoke((b) => V(vanX(b) - 2.2, 0.2, 0), { n: 40, life: 2.2, rise: 0.9, wind: [-1.5, 0, 0], size: 0.4, grow: 2.2, alpha: 0.35, seed: 6 });
  dust.mat.uniforms.color.value.set(0xc8b090); g.add(dust.points);
  const kids = [[-3, 3.4], [-1.8, 3.8], [1.5, 3.2]].map(([x, z], i) => {
    const P = person({ skin: 0x7a4e30, shirt: [0xe8e0cc, 0xc87a4a, 0x8aa0c0][i], pants: 0x5a4a3a, hairStyle: 'short', seed: 110 + i, scale: i < 2 ? 0.62 : 1, dhoti: i === 2, hat: i === 2 ? 'turban' : null });
    P.g.position.set(x, 0, z); P.g.rotation.y = Math.PI * 0.9; g.add(P.g); return P;
  });
  g.add(new THREE.HemisphereLight(0xfff0d8, 0x6a5a40, 0.8));
  sunLight(g, V(0.5, 0.6, 0.6), 0xffe0b0, 2.8, 30);
  const set = base({ group: g, background: sky(0xb8ccdc, 0xf6e6c8, 0xa89070), fog: new THREE.Fog(0xeedcc0, 25, 100), bloom: 0.45 });
  set.update = (lt, shot, T) => {
    const x = vanX(lt);
    van.position.set(x, Math.abs(Math.sin(lt * 11)) * 0.03, 0);
    van.children.forEach((c) => { if (c.geometry?.type === 'CylinderGeometry' && c.rotation.x === Math.PI / 2) c.rotation.y = -x / 0.42; });
    vSteam.points.position.set(x - 0.6, 3.1, 0); vSteam.update(T, set.upd.scale);
    dust.update(lt, set.upd.scale);
    kids.forEach((P, i) => { P.update(T, 0); pose(P, { ra: [-2.6 + Math.sin(T * 8 + i) * 0.4, 0, 0.3], la: [0, 0, 0] }); P.g.position.y = Math.abs(Math.sin(T * 5 + i)) * 0.06 * (i < 2); });
  };
  set.cams = { 11: (u, lt) => { const x = vanX(lt); return { p: V(x + lerp(4.5, 1.5, u), 1.25, lerp(7.5, 6.5, u)), l: V(x + 0.3, 1.5, 0), fov: 46 }; } };
  return set;
}

// ===================================================================== 12: one-paisa packets + poster
export function makeShop() {
  const g = new THREE.Group();
  const wallM = new THREE.MeshStandardMaterial({ map: noiseTex('#c8b48e', '#e0d0b0', 40, [3, 2], 2000, 4), roughness: 1 });
  box(8, 4, 0.2, wallM, 0, 2, -1.6, g); box(0.2, 4, 5, wallM, -3, 2, 0.5, g); box(0.2, 4, 5, wallM, 3, 2, 0.5, g);
  mesh(new THREE.PlaneGeometry(8, 6).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: woodTex('#5a3c24', 41, [3, 3], 8), roughness: 0.8 }), 0, 0, 0.5, g);
  const shelfM = M(0x4a3020, 0.8);
  for (let k = 0; k < 3; k++) {
    box(2.6, 0.06, 0.35, shelfM, -1.3, 1.5 + k * 0.65, -1.35, g);
    for (let i = 0; i < 7; i++) {
      const cols = [0xb84a3a, 0xd8b050, 0x4a6a8a, 0x7a9a5a, 0xc8a070];
      if (i % 2) cyl(0.11, 0.11, 0.3, M(cols[(i + k) % 5], 0.5, 0.3), -2.4 + i * 0.36, 1.68 + k * 0.65, -1.35, g, 14);
      else box(0.22, 0.32, 0.2, M(cols[(i + k + 2) % 5], 0.7), -2.4 + i * 0.36, 1.69 + k * 0.65, -1.35, g);
    }
  }
  box(3.6, 1.0, 0.9, new THREE.MeshStandardMaterial({ map: woodTex('#6a4a2e', 42), roughness: 0.8 }), 0, 0.5, 0.2, g);
  box(3.7, 0.05, 1.0, M(0x8a6a4a, 0.6), 0, 1.02, 0.2, g);
  // poster on the right of the back wall
  const poster = canvasTex(600, 860, (c, w, h) => {
    c.fillStyle = '#efe0bc'; c.fillRect(0, 0, w, h);
    c.strokeStyle = '#3a2210'; c.lineWidth = 14; c.strokeRect(14, 14, w - 28, h - 28);
    c.fillStyle = '#3a2210'; c.textAlign = 'center'; c.font = '900 72px "Noto Serif", serif';
    c.fillText('CHAI SE', w / 2, 110); c.fillStyle = '#a0281c'; c.font = '900 92px "Noto Serif", serif'; c.fillText('TAAKAT', w / 2, 205);
    // flexed arm
    c.fillStyle = '#8a5a3a'; c.beginPath(); c.ellipse(250, 400, 120, 70, -0.3, 0, 7); c.fill();
    c.beginPath(); c.ellipse(370, 320, 60, 110, 0.2, 0, 7); c.fill();
    c.beginPath(); c.arc(395, 220, 48, 0, 7); c.fill();
    c.fillStyle = '#3a2210'; c.font = '900 40px "Noto Serif", serif';
    // cup
    c.fillStyle = '#f8f4ea'; c.fillRect(170, 520, 200, 140); c.beginPath(); c.arc(375, 590, 40, -1.5, 1.5); c.lineWidth = 16; c.strokeStyle = '#f8f4ea'; c.stroke();
    c.fillStyle = '#8a4a1a'; c.fillRect(180, 530, 180, 30);
    c.strokeStyle = '#7a6a5a'; c.lineWidth = 8; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(210 + i * 55, 500); c.bezierCurveTo(190 + i * 55, 470, 240 + i * 55, 450, 215 + i * 55, 420); c.stroke(); }
    c.fillStyle = '#3a2210'; c.font = '900 72px "Noto Serif", serif'; c.fillText('CHAI SE', w / 2, 740); c.fillStyle = '#a0281c'; c.font = '900 84px "Noto Serif", serif'; c.fillText('SEHAT', w / 2, 820);
  });
  box(1.25, 1.8, 0.03, [M(0xefe0bc), M(0xefe0bc), M(0xefe0bc), M(0xefe0bc), new THREE.MeshStandardMaterial({ map: poster, roughness: 0.85 }), M(0xefe0bc)], 1.65, 2.25, -1.48, g);
  // packets
  const label = labelTex([['CHAI', 120], ['1 PAISA', 64]], { w: 256, h: 360, bg: '#e8d29a', fg: '#4a1c0c' });
  const pm = [M(0xc8a860), M(0xc8a860), M(0xb89850), M(0xb89850), new THREE.MeshStandardMaterial({ map: label, roughness: 0.6 }), new THREE.MeshStandardMaterial({ map: label, roughness: 0.6 })];
  const pg = new THREE.BoxGeometry(0.2, 0.28, 0.07);
  const packets = [];
  for (let i = 0; i < 30; i++) {
    const m = mesh(pg, pm, 0, 0, 0, g);
    const lay = i < 18;
    packets.push({ m, t0: 0.05 + hash(i) * 1.9, x: (hash(i + 1) - 0.5) * 1.6, z: 0.05 + hash(i + 2) * 0.55, y: lay ? 1.08 + Math.floor(i / 6) * 0.07 : 1.06 + 0.14, lay, ry: hash(i + 3) * 3, stand: !lay });
  }
  g.add(new THREE.HemisphereLight(0xfff0dc, 0x3a2a1a, 0.6));
  const win = new THREE.DirectionalLight(0xffe8c0, 2.4); win.position.set(4, 6, 6); win.castShadow = true; win.shadow.mapSize.set(1024, 1024);
  Object.assign(win.shadow.camera, { left: -5, right: 5, top: 5, bottom: -5 }); g.add(win);
  const bulb = new THREE.PointLight(0xffc880, 4, 7, 2); bulb.position.set(0, 3.2, 0.5); g.add(bulb);
  sph(0.07, E(0xffd890, 10), 0, 3.3, 0.5, g).castShadow = false;
  const set = base({ group: g, background: null, fog: new THREE.Fog(0x3a2a1a, 6, 20), bloom: 0.5 });
  set.update = (lt) => {
    packets.forEach((p) => {
      const u = seg(lt, p.t0, p.t0 + 0.55);
      const bounce = u >= 1 ? Math.abs(Math.sin((lt - p.t0 - 0.55) * 14)) * 0.05 * Math.exp(-(lt - p.t0 - 0.55) * 6) : 0;
      p.m.visible = lt > p.t0;
      p.m.position.set(p.x, lerp(3.4, p.y, u * u) + bounce, p.z);
      const spin = (1 - u) * 6;
      p.m.rotation.set(p.lay ? lerp(spin, -Math.PI / 2, u) : spin * 0.3, p.ry + spin, 0);
    });
  };
  set.cams = {
    12: (u, lt) => keys(lt, [
      [0, [0.2, 1.75, 1.7], [0, 1.15, 0.2], 44],
      [1.9, [0.3, 1.6, 1.55], [0.1, 1.15, 0.25], 42],
      [3.0, [0.95, 2.15, 0.9], [1.65, 2.2, -1.45], 44],
      [5.9, [1.2, 2.2, 0.55], [1.65, 2.25, -1.45], 40],
    ]),
  };
  return set;
}

// ===================================================================== 13: freedom-era gathering around chai
export function makeCrowd() {
  const g = new THREE.Group();
  mesh(new THREE.PlaneGeometry(200, 200).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: noiseTex('#8a7656', '#a8946c', 50, [40, 40], 3000, 3), roughness: 1 }), 0, 0, 0, g);
  // banyan tree
  cyl(1.1, 1.6, 6, M(0x5a4a3a), -9, 3, -8, g, 14);
  for (let i = 0; i < 9; i++) { const a = (i / 9) * 6.28; cyl(0.08, 0.1, 6.5, M(0x6a5a44), -9 + Math.cos(a) * (2.5 + hash(i) * 2), 3.2, -8 + Math.sin(a) * (2.5 + hash(i) * 2), g, 6); }
  for (let i = 0; i < 12; i++) sph(2.8 + hash(i) * 1.5, M(0x56703e, 0.95), -9 + (hash(i + 1) - 0.5) * 10, 7 + hash(i + 2) * 2, -8 + (hash(i + 3) - 0.5) * 9, g, 10, 8);
  // big chai cauldron on a wood fire
  const pot = mesh(new THREE.LatheGeometry([0, 0.7, 0.95, 1.05, 1.0, 0.95].map((r, i) => new THREE.Vector2(r, i * 0.22)), 24), M(0x2a2624, 0.5, 0.6, { side: THREE.DoubleSide }), 0, 0.45, 0, g);
  mesh(new THREE.CircleGeometry(0.93, 24).rotateX(-Math.PI / 2), M(0xa8642a, 0.3, 0, { emissive: 0x3a1500, emissiveIntensity: 0.4 }), 0, 1.45, 0, g, false);
  for (let i = 0; i < 6; i++) { const l = cyl(0.08, 0.08, 1.4, M(0x3a2414), 0, 0.15, 0, g, 6); l.rotation.set(Math.PI / 2, (i / 6) * Math.PI, 0); }
  const flames = [0, 1, 2, 3].map((i) => mesh(new THREE.ConeGeometry(0.18, 0.6, 10, 1, true), E(0xff8a30, 6), Math.cos(i * 1.57) * 0.4, 0.4, Math.sin(i * 1.57) * 0.4, g, false));
  const fire = new THREE.PointLight(0xff9040, 10, 10, 2); fire.position.set(0, 0.8, 0); g.add(fire);
  const potSteam = steam(0, 1.5, 0, { n: 40, rise: 2.6, spread: 0.5, size: 0.4, grow: 1.4, alpha: 0.16, seed: 12 }); g.add(potSteam.points);
  // crowd (instanced for speed): bodies, heads, white caps, cups
  const ring = [];
  for (let i = 0; i < 110; i++) {
    const r = 2.6 + Math.sqrt(hash(i)) * 9, a = hash(i + 7) * Math.PI * 2;
    const x = Math.cos(a) * r, z = Math.sin(a) * r;
    if (Math.hypot(x - 3.0, z - 6.4) < 1.6 || Math.hypot(x - 2.0, z - 9) < 1.6) continue;
    ring.push({ x, z, s: 0.85 + hash(i + 2) * 0.25, arm: hash(i + 9) < 0.35 });
  }
  const N = ring.length;
  const bodyI = new THREE.InstancedMesh(new THREE.CapsuleGeometry(0.22, 0.95, 4, 10), M(0xffffff, 0.9), N);
  const headI = new THREE.InstancedMesh(new THREE.SphereGeometry(0.17, 14, 10), M(0x8c5e3c, 0.6), N);
  const capI = new THREE.InstancedMesh(new THREE.BoxGeometry(0.3, 0.1, 0.18), M(0xf6f2ea, 0.9), N);
  const armI = new THREE.InstancedMesh(new THREE.CapsuleGeometry(0.055, 0.55, 4, 8), M(0x8c5e3c, 0.6), N);
  const cupI = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.05, 0.04, 0.1, 10), M(0xe8e0d0, 0.4), N);
  const c = new THREE.Color();
  ring.forEach((p, i) => {
    bodyI.setColorAt(i, c.setHSL(0.1, 0.15 + hash(i) * 0.2, 0.55 + hash(i + 4) * 0.35));
    headI.setColorAt(i, c.set([0x8c5e3c, 0x74492c, 0x9c6a45][i % 3]));
    armI.setColorAt(i, c.set([0x8c5e3c, 0x74492c, 0x9c6a45][i % 3]));
  });
  [bodyI, headI, capI, armI, cupI].forEach((m) => { m.castShadow = m.receiveShadow = true; g.add(m); });
  // doves
  const doves = [];
  for (let i = 0; i < 12; i++) {
    const d = new THREE.Group();
    sph(0.12, M(0xf8f8f4, 0.6), 0, 0, 0, d, 10, 8).scale.set(1, 0.8, 1.8);
    const wg = new THREE.BufferGeometry().setFromPoints([V(0, 0, -0.1), V(0.45, 0.05, 0.05), V(0, 0, 0.15)]); wg.computeVertexNormals();
    const wmat = new THREE.MeshStandardMaterial({ color: 0xf8f8f4, side: THREE.DoubleSide });
    const L = new THREE.Mesh(wg, wmat), R = new THREE.Mesh(wg, wmat); R.scale.x = -1; d.add(L, R);
    d.userData = { L, R }; g.add(d); doves.push(d);
  }
  g.add(new THREE.HemisphereLight(0xfff0d8, 0x5a4a38, 0.75));
  sunLight(g, V(0.4, 0.55, 0.7), 0xffd8a0, 2.6, 25);
  const mtx = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), s = V(1, 1, 1), p = V(0, 0, 0);
  const set = base({ group: g, background: sky(0xb0c4d4, 0xfae6c4, 0xa08a6a, V(0.4, 0.3, -1), 0xffd890, 0.0012), fog: new THREE.Fog(0xf0dcc0, 18, 70), bloom: 0.6 });
  set.update = (lt, shot, T) => {
    ring.forEach((r, i) => {
      const face = Math.atan2(-r.x, -r.z);
      const bob = Math.abs(Math.sin(T * 3 + i)) * 0.03;
      s.setScalar(r.s);
      q.setFromEuler(e.set(0, face, 0));
      bodyI.setMatrixAt(i, mtx.compose(p.set(r.x, (0.7 + bob) * r.s, r.z), q, s));
      headI.setMatrixAt(i, mtx.compose(p.set(r.x, (1.45 + bob) * r.s, r.z), q, s));
      capI.setMatrixAt(i, mtx.compose(p.set(r.x, (1.6 + bob) * r.s, r.z), q, s));
      const up = r.arm ? -2.6 + Math.sin(T * 4 + i) * 0.25 : -0.9;
      const ax = r.x + Math.cos(face) * 0.25, az = r.z - Math.sin(face) * 0.25;
      q.setFromEuler(e.set(up, face, 0, 'YXZ'));
      const off = V(0, -0.3, 0).applyQuaternion(q);
      armI.setMatrixAt(i, mtx.compose(p.set(ax + off.x * r.s, (1.25 + bob) * r.s + off.y * r.s, az + off.z * r.s), q, s));
      const hand = V(0, -0.62, 0).applyQuaternion(q);
      q.identity();
      cupI.setMatrixAt(i, mtx.compose(p.set(ax + hand.x * r.s, (1.25 + bob) * r.s + hand.y * r.s + 0.05, az + hand.z * r.s), q, s));
    });
    [bodyI, headI, capI, armI, cupI].forEach((m) => (m.instanceMatrix.needsUpdate = true));
    flames.forEach((f, i) => f.scale.set(1, 0.8 + 0.4 * Math.abs(Math.sin(T * 9 + i * 2)), 1));
    fire.intensity = 10 * (0.85 + 0.15 * Math.sin(T * 13));
    potSteam.update(T, set.upd.scale);
    doves.forEach((d, i) => {
      const t0 = 1.8 + hash(i) * 1.2, u = Math.max(0, lt - t0);
      d.visible = lt > t0;
      const a = hash(i + 3) * 6.28;
      d.position.set(Math.cos(a) * (1 + u * 1.6), 1.8 + u * 2.4, Math.sin(a) * (1 + u * 1.6));
      d.rotation.set(-0.5, -a + Math.PI / 2, 0);
      const f = Math.sin(T * 14 + i) * 0.8; d.userData.L.rotation.z = f; d.userData.R.rotation.z = -f;
    });
  };
  set.cams = { 13: (u) => ({ p: V(lerp(3.2, 0.5, ease(u)), lerp(1.55, 10, ease(u)), lerp(6.5, 15.5, ease(u))), l: V(0, lerp(1.6, 1.0, u), 0), fov: lerp(48, 52, u) }) };
  return set;
}

// ===================================================================== 14: Gandhiji's book warning about tea
export function makeDesk() {
  const g = new THREE.Group();
  mesh(new THREE.PlaneGeometry(10, 10).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: noiseTex('#b8a07a', '#d0b890', 60, [6, 6], 2500, 3), roughness: 1 }), 0, 0, 0, g);
  const wall = new THREE.MeshStandardMaterial({ map: noiseTex('#d8c8a8', '#ece0c4', 61, [3, 2], 2000, 4), roughness: 1 });
  box(10, 5, 0.2, wall, 0, 2.5, -2, g);
  // reed mat
  const mat = canvasTex(256, 256, (c, w, h) => { c.fillStyle = '#c8a870'; c.fillRect(0, 0, w, h); c.strokeStyle = '#a08050'; c.lineWidth = 2; for (let y = 0; y < h; y += 8) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); } });
  mesh(new THREE.PlaneGeometry(3, 2).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: mat, roughness: 1 }), 0, 0.005, 0.2, g);
  // low desk
  const dm = new THREE.MeshStandardMaterial({ map: woodTex('#6a4a2e', 62), roughness: 0.7 });
  box(1.4, 0.05, 0.7, dm, 0, 0.4, 0, g);
  for (const x of [-0.62, 0.62]) for (const z of [-0.28, 0.28]) box(0.05, 0.38, 0.05, dm, x, 0.19, z, g);
  // open book: "Key to Health", chapter on tea, coffee and cocoa
  const page = (heading, lines, highlight) => canvasTex(512, 680, (c, w, h) => {
    c.fillStyle = '#f2e8d0'; c.fillRect(0, 0, w, h);
    c.fillStyle = '#2a1c10'; c.textAlign = 'center'; c.font = '900 40px "Noto Serif", serif'; c.fillText(heading, w / 2, 70);
    c.textAlign = 'left'; c.font = '400 26px "Noto Serif", serif';
    lines.forEach((l, i) => { if (i === highlight) { c.fillStyle = 'rgba(160,40,28,.25)'; c.fillRect(30, 120 + i * 40 - 26, w - 60, 34); } c.fillStyle = '#3a2a1a'; c.fillText(l, 40, 120 + i * 40); });
  });
  const L = page('KEY TO HEALTH', ['Chapter VI', '', 'Tea, Coffee and Cocoa', '~~~~ ~~~~~ ~~ ~~~~~~~', '~~ ~~~~~~ ~~~~ ~~~~~ ~~', '~~~~~ ~~ ~~~~~~~ ~~~~', '~~~ ~~~~~~ ~~ ~~~~ ~~~', '~~~~~~~ ~~~~ ~~ ~~~~~', '~~~~ ~~~ ~~~~~~ ~~~~', '~~~~~ ~~~~ ~~~ ~~~~~~'], -1);
  const R = page('', ['~~~~~ ~~~ ~~~~~~ ~~~~', '~~~ ~~~~ ~~~~ ~~~~~~~', 'tea... harmful to health', '~~~~~~ ~~~ ~~~~~ ~~~~', '~~~~ ~~~~~~ ~~ ~~~~~', '~~~ ~~~~ ~~~~ ~~~~~~', '~~~~~~ ~~ ~~~ ~~~~~', '~~~~ ~~~~~ ~~ ~~~~~~', '~~~~~ ~~ ~~~~ ~~~~', '~~~ ~~~~~~ ~~~~~ ~~'], 2);
  const pl = mesh(new THREE.BoxGeometry(0.34, 0.012, 0.46), [M(0xf2e8d0), M(0xf2e8d0), new THREE.MeshStandardMaterial({ map: L, roughness: 0.9 }), M(0xe8dcc0), M(0xe8dcc0), M(0xe8dcc0)], -0.18, 0.44, 0.02, g); pl.rotation.z = 0.06;
  const pr = mesh(new THREE.BoxGeometry(0.34, 0.012, 0.46), [M(0xf2e8d0), M(0xf2e8d0), new THREE.MeshStandardMaterial({ map: R, roughness: 0.9 }), M(0xe8dcc0), M(0xe8dcc0), M(0xe8dcc0)], 0.165, 0.44, 0.02, g); pr.rotation.z = -0.06;
  // round spectacles on the book
  const sp = new THREE.Group(); sp.position.set(-0.12, 0.47, 0.16); sp.rotation.set(-Math.PI / 2 + 0.05, 0, 0.2); g.add(sp);
  const wire = M(0x4a4030, 0.3, 0.9);
  for (const x of [-0.055, 0.055]) { mesh(new THREE.TorusGeometry(0.042, 0.004, 6, 24), wire, x, 0, 0, sp); mesh(new THREE.CircleGeometry(0.04, 20), new THREE.MeshStandardMaterial({ color: 0xffffff, transparent: true, opacity: 0.15, roughness: 0.05 }), x, 0, 0, sp, false); }
  mesh(new THREE.TorusGeometry(0.014, 0.003, 6, 10, Math.PI), wire, 0, 0.005, 0, sp);
  for (const x of [-0.1, 0.1]) { const a = box(0.005, 0.005, 0.13, wire, x, 0, -0.06, sp); a.rotation.y = x > 0 ? -0.15 : 0.15; }
  // the chai cup and the red cross
  const cup = new THREE.Group(); cup.position.set(0.5, 0.425, 0.1); g.add(cup);
  mesh(new THREE.LatheGeometry([0, 0.05, 0.065, 0.07, 0.068].map((r, i) => new THREE.Vector2(r, i * 0.025)), 18), M(0xf4eee2, 0.3, 0, { side: THREE.DoubleSide }), 0, 0, 0, cup);
  mesh(new THREE.CircleGeometry(0.064, 18).rotateX(-Math.PI / 2), M(0x9a5a28, 0.2), 0, 0.085, 0, cup, false);
  const cupSteam = steam(0.5, 0.53, 0.1, { n: 14, rise: 0.3, spread: 0.02, size: 0.04, grow: 0.12, alpha: 0.45, seed: 31 }); g.add(cupSteam.points);
  const cross = new THREE.Group(); cross.position.set(0.5, 0.52, 0.18); g.add(cross);
  for (const r of [0.785, -0.785]) { const b = box(0.2, 0.024, 0.015, E(0xff2010, 2.2), 0, 0, 0, cross, false); b.rotation.z = r; }
  // charkha (spinning wheel) on the floor
  const ch = new THREE.Group(); ch.position.set(-1.25, 0, 0.3); ch.rotation.y = 0.5; g.add(ch);
  const cw = M(0x6a4a2e, 0.7);
  box(1.1, 0.06, 0.12, cw, 0, 0.03, 0, ch); box(0.06, 0.6, 0.06, cw, -0.2, 0.3, 0, ch);
  const wheel = new THREE.Group(); wheel.position.set(-0.2, 0.55, 0.08); ch.add(wheel);
  mesh(new THREE.TorusGeometry(0.38, 0.018, 6, 36), cw, 0, 0, 0, wheel);
  for (let k = 0; k < 8; k++) { const s2 = cyl(0.01, 0.01, 0.76, cw, 0, 0, 0, wheel, 5); s2.rotation.z = (k / 8) * Math.PI; }
  cyl(0.04, 0.04, 0.1, cw, 0, 0, 0, wheel, 10).rotation.x = Math.PI / 2;
  box(0.08, 0.08, 0.3, cw, 0.4, 0.12, 0, ch);
  const thread = new THREE.BufferGeometry().setFromPoints([V(-0.2, 0.93, 0.08), V(0.4, 0.16, 0.15)]);
  ch.add(new THREE.Line(thread, new THREE.LineBasicMaterial({ color: 0xf0e8d8 })));
  // diya and wall clock
  mesh(new THREE.SphereGeometry(0.05, 12, 6, 0, 6.28, Math.PI / 2, Math.PI / 2), M(0x9a5a30, 0.8), -0.5, 0.47, -0.15, g);
  const flame = mesh(new THREE.SphereGeometry(0.018, 10, 8), E(0xffb050, 9), -0.5, 0.49, -0.15, g, false); flame.scale.set(1, 2.2, 1);
  const diya = new THREE.PointLight(0xffa850, 2.5, 3, 2); diya.position.set(-0.5, 0.55, -0.1); g.add(diya);
  const face = canvasTex(256, 256, (c, w) => { c.fillStyle = '#efe4c8'; c.beginPath(); c.arc(w / 2, w / 2, 120, 0, 7); c.fill(); c.lineWidth = 8; c.strokeStyle = '#3a2a1a'; c.stroke(); c.fillStyle = '#3a2a1a'; c.font = '700 28px "Noto Serif", serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; ['XII', 'III', 'VI', 'IX'].forEach((t, i) => { const a = (i * Math.PI) / 2 - Math.PI / 2; c.fillText(t, w / 2 + Math.cos(a) * 92, w / 2 + Math.sin(a) * 92); }); });
  const clock = new THREE.Group(); clock.position.set(0.15, 2.2, -1.86); g.add(clock);
  box(0.62, 1.2, 0.12, M(0x4a3020, 0.6), 0, -0.25, -0.04, clock);
  mesh(new THREE.CircleGeometry(0.25, 32), new THREE.MeshStandardMaterial({ map: face, roughness: 0.6 }), 0, 0, 0.03, clock, false);
  const hh = box(0.02, 0.13, 0.01, M(0x1a1a1a), 0, 0, 0.04, clock, false); hh.geometry.translate(0, 0.06, 0);
  const mh = box(0.014, 0.2, 0.01, M(0x1a1a1a), 0, 0, 0.045, clock, false); mh.geometry.translate(0, 0.09, 0);
  const pend = new THREE.Group(); pend.position.set(0, -0.32, 0.03); clock.add(pend);
  cyl(0.006, 0.006, 0.4, M(0xb8904a, 0.3, 0.9), 0, -0.2, 0, pend, 5); cyl(0.06, 0.06, 0.015, M(0xb8904a, 0.3, 0.9), 0, -0.42, 0, pend, 18).rotation.x = Math.PI / 2;
  g.add(new THREE.HemisphereLight(0xfff0d8, 0x3a2a1a, 0.4));
  const win = new THREE.DirectionalLight(0xffe0b0, 2.2); win.position.set(3, 5, 3); win.castShadow = true; win.shadow.mapSize.set(1024, 1024);
  Object.assign(win.shadow.camera, { left: -3, right: 3, top: 3, bottom: -3 }); g.add(win);
  g.add(godRay(V(3, 3.5, 2.5), V(0, 0.3, 0), 0.3, 0.9, 0xfff0d0, 0.18));
  const set = base({ group: g, background: null, fog: new THREE.Fog(0x2a2018, 4, 14), bloom: 0.55, sepia: 0.82 });
  set.update = (lt, shot, T) => {
    wheel.rotation.z = -lt * 2.2;
    const x = smooth(seg(lt, 2.3, 2.7));
    cross.visible = lt > 2.3; cross.scale.setScalar(0.4 + 0.6 * x);
    const fast = Math.max(0, lt - 3.3);
    mh.rotation.z = -(0.5 + fast * fast * 6); hh.rotation.z = -(2 + fast * fast * 0.5);
    pend.rotation.z = Math.sin(T * 3.2) * 0.25;
    flame.scale.set(1, 2 + Math.sin(T * 15) * 0.25, 1); diya.intensity = 2.5 * (0.9 + 0.1 * Math.sin(T * 17));
    cupSteam.update(T, set.upd.scale);
  };
  set.cams = {
    14: (u, lt) => keys(lt, [
      [0, [-0.02, 1.15, 0.62], [-0.02, 0.43, 0.02], 40],
      [1.4, [0.05, 1.05, 0.66], [0.05, 0.43, 0.04], 40],
      [2.4, [0.4, 0.95, 0.95], [0.48, 0.5, 0.1], 40],
      [3.4, [0.4, 0.97, 1.0], [0.48, 0.52, 0.1], 40],
      [5.2, [0.1, 1.55, 2.4], [0.1, 1.55, -1.8], 44],
    ]),
  };
  return set;
}

// ===================================================================== 15: today, 80% drunk at home (colour)
export function makeToday() {
  const g = new THREE.Group();
  mesh(new THREE.CircleGeometry(60, 48).rotateX(-Math.PI / 2), M(0xe8c89a, 0.9), 0, 0, 0, g);
  const table = mesh(new THREE.CylinderGeometry(3.2, 3.2, 0.2, 48), new THREE.MeshStandardMaterial({ map: woodTex('#7a4a26', 70, [2, 2], 8), roughness: 0.6 }), 0, 0.5, 0, g);
  for (let ring = 0; ring < 5; ring++) {
    const n = 10 + ring * 7, r = 0.9 + ring * 0.5;
    for (let i = 0; i < n; i++) { const a = (i / n) * Math.PI * 2 + ring * 0.3; chaiGlass(g, Math.cos(a) * r, 0.6, Math.sin(a) * r, 1.6, 1); }
  }
  const gold = new THREE.MeshStandardMaterial({ color: 0xff7a1a, roughness: 0.3, metalness: 0.5, emissive: 0x5a1a00, emissiveIntensity: 0.4 });
  const big = text3d('80%', 0.95, gold, 0.4); g.add(big);
  const sub = text3d('BHARAT KHUD PEETA HAI', 0.22, new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.4, emissive: 0x8a5a2a, emissiveIntensity: 0.4 }), 0.06); g.add(sub);
  const steamAll = new Particles(60, (i, t, o) => {
    const ring = i % 5, n = 10 + ring * 7, k = Math.floor(hash(i) * n), a = (k / n) * Math.PI * 2 + ring * 0.3, r = 0.9 + ring * 0.5;
    const life = 2, u = ((t + hash(i + 3) * life) % life) / life;
    o[0] = Math.cos(a) * r; o[1] = 0.78 + u * 0.6; o[2] = Math.sin(a) * r; o[3] = 0.08 + u * 0.3; o[4] = Math.sin(Math.PI * u) * 0.35;
  });
  g.add(steamAll.points);
  g.add(new THREE.HemisphereLight(0xfff0dc, 0x8a5a3a, 0.9));
  sunLight(g, V(-0.5, 0.6, 0.6), 0xffe4b8, 3.2, 10);
  const key = new THREE.PointLight(0xffa860, 10, 12, 2); key.position.set(0, 4, 3); g.add(key);
  const set = { upd: {}, group: g, sepia: 0, bloom: 0.55, exposure: 0.85, background: sky(0x4a80c0, 0xffc890, 0xd8a070, V(0.5, 0.15, -1), 0xffe0a0, 0.0015), fog: new THREE.Fog(0xffd8b0, 20, 80) };
  set.update = (lt, shot, T) => {
    const r = ease(seg(lt, 0.1, 1.3));
    big.position.set(0, lerp(-0.6, 2.25, r), -0.3); big.rotation.y = Math.sin(T * 0.8) * 0.12;
    const s2 = ease(seg(lt, 2.6, 3.2)); sub.position.set(0, 1.25, 0.9); sub.scale.setScalar(Math.max(0.001, s2));
    steamAll.update(T, set.upd.scale);
  };
  set.cams = { 15: (u) => { const a = lerp(-0.35, 0.3, ease(u)); return { p: V(Math.sin(a) * 7.4, lerp(2.7, 3.1, u), Math.cos(a) * 7.4), l: V(0, 1.75, 0), fov: 50 }; } };
  return set;
}
