// Shared building blocks: seeded random, materials, canvas textures, particles, god rays, text, people.
import * as THREE from 'three';
import { FontLoader } from 'three/addons/loaders/FontLoader.js';
import { TextGeometry } from 'three/addons/geometries/TextGeometry.js';
import fontJson from 'three/examples/fonts/helvetiker_bold.typeface.json';

export const FONT = new FontLoader().parse(fontJson);

// ---------------------------------------------------------------- random + easing
export function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a |= 0; a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
export const hash = (n) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const smooth = (x) => { x = clamp(x); return x * x * (3 - 2 * x); };
export const ease = (x) => { x = clamp(x); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
export const lerp = (a, b, u) => a + (b - a) * u;
export const seg = (t, a, b) => clamp((t - a) / (b - a));
export const V = (x, y, z) => new THREE.Vector3(x, y, z);

// ---------------------------------------------------------------- materials + meshes
export const M = (color, rough = 0.75, metal = 0, extra = {}) =>
  new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal, ...extra });
export const E = (color, intensity = 3) =>
  new THREE.MeshStandardMaterial({ color: 0x000000, emissive: color, emissiveIntensity: intensity, roughness: 1 });

export function mesh(geo, mat, x = 0, y = 0, z = 0, parent = null, shadow = true) {
  const m = new THREE.Mesh(geo, mat);
  m.position.set(x, y, z);
  m.castShadow = shadow; m.receiveShadow = true;
  if (parent) parent.add(m);
  return m;
}
export const box = (w, h, d, mat, x, y, z, p, s) => mesh(new THREE.BoxGeometry(w, h, d), mat, x, y, z, p, s);
export const cyl = (rt, rb, h, mat, x, y, z, p, seg = 16) => mesh(new THREE.CylinderGeometry(rt, rb, h, seg), mat, x, y, z, p);
export const sph = (r, mat, x, y, z, p, ws = 16, hs = 12) => mesh(new THREE.SphereGeometry(r, ws, hs), mat, x, y, z, p);

// ---------------------------------------------------------------- canvas textures
export function canvasTex(w, h, draw, repeat = null) {
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  const g = c.getContext('2d');
  draw(g, w, h);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
  t.userData.ctx = g; t.userData.canvas = c;
  return t;
}

export function woodTex(base = '#7a4a26', seed = 1, repeat = [1, 1], planks = 6) {
  const r = rng(seed);
  return canvasTex(512, 512, (g, w, h) => {
    g.fillStyle = base; g.fillRect(0, 0, w, h);
    for (let p = 0; p < planks; p++) {
      const y0 = (p * h) / planks;
      g.fillStyle = `rgba(0,0,0,${0.05 + r() * 0.12})`; g.fillRect(0, y0, w, h / planks);
      for (let k = 0; k < 18; k++) {
        g.strokeStyle = `rgba(${r() < 0.5 ? '40,20,5' : '255,220,170'},${0.06 + r() * 0.1})`;
        g.lineWidth = 1 + r() * 2;
        g.beginPath();
        const yy = y0 + r() * (h / planks);
        g.moveTo(0, yy);
        for (let x = 0; x <= w; x += 32) g.lineTo(x, yy + Math.sin(x * 0.02 + k) * 3 * r());
        g.stroke();
      }
      g.fillStyle = 'rgba(20,10,2,0.55)'; g.fillRect(0, y0, w, 3);
    }
  }, repeat);
}

export function noiseTex(c1, c2, seed = 2, repeat = [4, 4], dots = 2500, size = 3) {
  const r = rng(seed);
  return canvasTex(256, 256, (g, w, h) => {
    g.fillStyle = c1; g.fillRect(0, 0, w, h);
    for (let i = 0; i < dots; i++) {
      g.fillStyle = r() < 0.5 ? c2 : `rgba(0,0,0,${0.08 + r() * 0.1})`;
      g.globalAlpha = 0.15 + r() * 0.35;
      g.fillRect(r() * w, r() * h, 1 + r() * size, 1 + r() * size);
    }
    g.globalAlpha = 1;
  }, repeat);
}

export function labelTex(lines, opt = {}) {
  const { w = 512, h = 256, bg = '#e9dcc0', fg = '#3a2614', font = 'Noto Serif', border = true, weight = 900 } = opt;
  return canvasTex(w, h, (g) => {
    g.fillStyle = bg; g.fillRect(0, 0, w, h);
    if (border) { g.strokeStyle = fg; g.lineWidth = w / 40; g.strokeRect(w / 30, h / 16, w - w / 15, h - h / 8); }
    g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle';
    lines.forEach(([txt, size, color], i) => {
      g.font = `${weight} ${size}px "${font}", serif`;
      g.fillStyle = color || fg;
      g.fillText(txt, w / 2, (h * (i + 1)) / (lines.length + 1));
    });
  });
}

// soft round puff with some lumpiness, for steam and smoke
export const PUFF = canvasTex(128, 128, (g, w) => {
  const r = rng(9);
  for (let i = 0; i < 9; i++) {
    const x = w / 2 + (r() - 0.5) * 30, y = w / 2 + (r() - 0.5) * 30, rad = 25 + r() * 30;
    const gr = g.createRadialGradient(x, y, 0, x, y, rad);
    gr.addColorStop(0, 'rgba(255,255,255,0.35)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = gr; g.beginPath(); g.arc(x, y, rad, 0, 7); g.fill();
  }
});
export const DOT = canvasTex(64, 64, (g, w) => {
  const gr = g.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2);
  gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.3, 'rgba(255,255,255,0.6)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = gr; g.fillRect(0, 0, w, w);
});

// ---------------------------------------------------------------- particles (analytic: state comes from time only)
export class Particles {
  constructor(n, fn, { map = PUFF, color = 0xffffff, additive = false, opacity = 1 } = {}) {
    this.n = n; this.fn = fn;
    const g = new THREE.BufferGeometry();
    this.pos = new Float32Array(n * 3); this.size = new Float32Array(n); this.alpha = new Float32Array(n);
    g.setAttribute('position', new THREE.BufferAttribute(this.pos, 3));
    g.setAttribute('aSize', new THREE.BufferAttribute(this.size, 1));
    g.setAttribute('aAlpha', new THREE.BufferAttribute(this.alpha, 1));
    this.mat = new THREE.ShaderMaterial({
      uniforms: { map: { value: map }, color: { value: new THREE.Color(color) }, uScale: { value: 800 }, uOpacity: { value: opacity } },
      vertexShader: `attribute float aSize; attribute float aAlpha; varying float vA; uniform float uScale;
        void main(){ vec4 mv = modelViewMatrix*vec4(position,1.0); gl_Position = projectionMatrix*mv;
        gl_PointSize = min(uScale*0.35, aSize*uScale/max(0.05,-mv.z)); vA = aAlpha; }`,
      fragmentShader: `uniform sampler2D map; uniform vec3 color; uniform float uOpacity; varying float vA;
        void main(){ vec4 c = texture2D(map, gl_PointCoord); gl_FragColor = vec4(color*c.rgb, c.a*vA*uOpacity); if(gl_FragColor.a<0.003) discard; }`,
      transparent: true, depthWrite: false,
      blending: additive ? THREE.AdditiveBlending : THREE.NormalBlending,
    });
    this.points = new THREE.Points(g, this.mat);
    this.points.frustumCulled = false;
    this.points.renderOrder = 5;
  }
  update(t, scale) {
    const out = [0, 0, 0, 0, 0];
    for (let i = 0; i < this.n; i++) {
      out[3] = 0; out[4] = 0;
      this.fn(i, t, out);
      this.pos[i * 3] = out[0]; this.pos[i * 3 + 1] = out[1]; this.pos[i * 3 + 2] = out[2];
      this.size[i] = out[3]; this.alpha[i] = out[4];
    }
    const g = this.points.geometry;
    g.attributes.position.needsUpdate = g.attributes.aSize.needsUpdate = g.attributes.aAlpha.needsUpdate = true;
    this.mat.uniforms.uScale.value = scale;
  }
}

// rising steam from a point (cup, kettle, urn)
export function steam(x, y, z, { n = 24, life = 2.4, rise = 0.55, spread = 0.05, size = 0.12, grow = 0.35, alpha = 0.3, seed = 1 } = {}) {
  return new Particles(n, (i, t, o) => {
    const ph = hash(i * 3.1 + seed) * life;
    const age = (t + ph) % life, u = age / life;
    const k = i * 1.7 + seed;
    o[0] = x + Math.sin(k + t * 1.3) * spread * (0.3 + u) + (hash(k) - 0.5) * spread;
    o[1] = y + u * rise;
    o[2] = z + Math.cos(k * 1.3 + t) * spread * (0.3 + u);
    o[3] = size + grow * u;
    o[4] = Math.sin(Math.PI * u) * alpha * (0.6 + 0.4 * hash(k + 1));
  });
}

// thick smoke from a chimney or funnel moving with wind
export function smoke(getOrigin, { n = 40, life = 4, rise = 4, wind = [-2, 0, 0], size = 0.6, grow = 2.5, alpha = 0.5, seed = 3 } = {}) {
  return new Particles(n, (i, t, o) => {
    const ph = hash(i * 5.3 + seed) * life;
    const age = (t + ph) % life, u = age / life;
    const birth = t - age;
    const p = getOrigin(birth);
    const k = i * 2.3 + seed;
    o[0] = p.x + wind[0] * u * life * 0.5 + (hash(k) - 0.5) * u * 1.5;
    o[1] = p.y + rise * Math.sqrt(u);
    o[2] = p.z + wind[2] * u * life * 0.5 + (hash(k + 4) - 0.5) * u * 1.5;
    o[3] = size + grow * u;
    o[4] = (1 - u) * Math.min(1, u * 8) * alpha;
  }, { color: 0xd8d2c8 });
}

// ---------------------------------------------------------------- fake volumetric light shaft
export function godRay(from, to, r0, r1, color = 0xffd9a0, strength = 0.35) {
  const dir = new THREE.Vector3().subVectors(to, from);
  const len = dir.length();
  const geo = new THREE.CylinderGeometry(r0, r1, len, 24, 1, true);
  geo.translate(0, -len / 2, 0);
  const mat = new THREE.ShaderMaterial({
    uniforms: { color: { value: new THREE.Color(color) }, strength: { value: strength }, len: { value: len } },
    vertexShader: `varying float vY; varying vec3 vN; varying vec3 vV;
      void main(){ vY = -position.y; vec4 mv = modelViewMatrix*vec4(position,1.0);
      vN = normalize(normalMatrix*normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix*mv; }`,
    fragmentShader: `uniform vec3 color; uniform float strength; uniform float len; varying float vY; varying vec3 vN; varying vec3 vV;
      void main(){ float edge = pow(abs(dot(normalize(vN), normalize(vV))), 2.0);
      float along = smoothstep(0.0, 0.08*len, vY) * (1.0 - smoothstep(0.35*len, len, vY));
      gl_FragColor = vec4(color*strength*edge*along, 1.0); }`,
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
  });
  const m = new THREE.Mesh(geo, mat);
  m.position.copy(from);
  m.quaternion.setFromUnitVectors(new THREE.Vector3(0, -1, 0), dir.normalize());
  m.renderOrder = 4;
  return m;
}

// ---------------------------------------------------------------- 3D text
export function text3d(str, size, mat, depth = 0.2, bevel = true) {
  const geo = new TextGeometry(str, {
    font: FONT, size, depth, curveSegments: 6,
    bevelEnabled: bevel, bevelThickness: depth * 0.25, bevelSize: size * 0.03, bevelSegments: 3,
  });
  geo.computeBoundingBox();
  const b = geo.boundingBox;
  geo.translate(-(b.max.x + b.min.x) / 2, -(b.max.y + b.min.y) / 2, -(b.max.z + b.min.z) / 2);
  const m = new THREE.Mesh(geo, mat);
  m.castShadow = true;
  return m;
}

// sky dome with a vertical gradient and an optional sun glow
export function sky(top, mid, bottom, sunDir = null, sunColor = 0xffe0a0, sunSize = 0.03) {
  const mat = new THREE.ShaderMaterial({
    uniforms: {
      top: { value: new THREE.Color(top) }, mid: { value: new THREE.Color(mid) }, bot: { value: new THREE.Color(bottom) },
      sunDir: { value: sunDir ? sunDir.clone().normalize() : new THREE.Vector3(0, -1, 0) },
      sunC: { value: new THREE.Color(sunColor) }, sunS: { value: sunDir ? sunSize : 0 },
    },
    vertexShader: `varying vec3 vD; void main(){ vD = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.0); }`,
    fragmentShader: `uniform vec3 top, mid, bot, sunDir, sunC; uniform float sunS; varying vec3 vD;
      void main(){ float h = vD.y; vec3 c = h > 0.0 ? mix(mid, top, smoothstep(0.0, 0.6, h)) : mix(mid, bot, smoothstep(0.0, 0.3, -h));
      float s = max(dot(normalize(vD), sunDir), 0.0);
      c += sunC * (smoothstep(1.0 - sunS, 1.0 - sunS*0.5, s) * 4.0 + pow(s, 300.0) * 0.6 + pow(s, 12.0) * 0.12) * step(0.0000001, sunS);
      gl_FragColor = vec4(c, 1.0); }`,
    side: THREE.BackSide, depthWrite: false, fog: false,
  });
  const m = new THREE.Mesh(new THREE.SphereGeometry(400, 32, 16), mat);
  m.renderOrder = -10;
  return m;
}

// ---------------------------------------------------------------- people (original stylised clay figures)
const _geoCache = {};
const G = (key, make) => (_geoCache[key] ||= make());

export function person(o = {}) {
  const {
    skin = 0x9c6a45, shirt = 0x3b6e8f, pants = 0x2c2c3a, hair = 0x1a120c, hairStyle = 'short', hat = null,
    hatColor = 0xffffff, mustache = false, mustacheColor = 0x1a120c, dhoti = false, kurta = false, backpack = false,
    shortSleeve = false, scale = 1, saree = null, beard = false,
  } = o;
  const g = new THREE.Group();
  const skinM = M(skin, 0.55), shirtM = M(shirt, 0.85), pantsM = M(pants, 0.85);
  // legs
  for (const s of [-1, 1]) {
    mesh(G('leg', () => new THREE.CylinderGeometry(0.075, 0.065, 0.82, 10)), dhoti || saree ? skinM : pantsM, s * 0.1, 0.41, 0, g);
    mesh(G('shoe', () => new THREE.BoxGeometry(0.12, 0.07, 0.25)), M(0x2a1a10, 0.6), s * 0.1, 0.035, 0.04, g);
  }
  if (dhoti || saree || kurta) {
    const pts = [];
    const bottom = kurta ? 0.62 : 0.12, flare = saree ? 0.3 : kurta ? 0.27 : 0.24;
    for (let i = 0; i <= 8; i++) { const u = i / 8; pts.push(new THREE.Vector2(lerp(flare, 0.2, Math.pow(u, 0.8)), lerp(bottom, 0.95, u))); }
    const lathe = new THREE.LatheGeometry(pts, 18);
    const m = mesh(lathe, M(saree ?? (kurta ? shirt : 0xf0ead8), 0.9), 0, 0, 0, g);
    m.scale.z = 0.8;
  }
  const torso = mesh(G('torso', () => new THREE.CapsuleGeometry(0.2, 0.42, 6, 14)), saree ? M(saree, 0.9) : shirtM, 0, 1.12, 0, g);
  torso.scale.z = 0.72;
  if (saree) { // pallu across the chest
    const p = mesh(G('pallu', () => new THREE.BoxGeometry(0.1, 0.75, 0.32)), M(saree, 0.9), 0.02, 1.15, 0, g);
    p.rotation.z = 0.55;
  }
  mesh(G('neck', () => new THREE.CylinderGeometry(0.06, 0.07, 0.14, 10)), skinM, 0, 1.5, 0, g);
  if (backpack) {
    const b = box(0.34, 0.42, 0.18, M(0xb23a2e, 0.8), 0, 1.15, -0.2, g);
    box(0.36, 0.05, 0.2, M(0x2b2b2b, 0.8), 0, 1.38, -0.2, g);
  }
  const arms = [-1, 1].map((s) => {
    const pivot = new THREE.Group(); pivot.position.set(s * 0.255, 1.37, 0); g.add(pivot);
    mesh(G('upper', () => new THREE.CapsuleGeometry(0.06, 0.24, 4, 10)), saree ? skinM : shirtM, 0, -0.17, 0, pivot);
    const elbow = new THREE.Group(); elbow.position.set(0, -0.34, 0); pivot.add(elbow);
    mesh(G('fore', () => new THREE.CapsuleGeometry(0.052, 0.22, 4, 10)), shortSleeve || dhoti || saree ? skinM : shirtM, 0, -0.14, 0, elbow);
    const hand = mesh(G('hand', () => new THREE.SphereGeometry(0.062, 12, 10)), skinM, 0, -0.31, 0, elbow);
    pivot.rotation.z = s * 0.08;
    return { pivot, elbow, hand, s };
  });
  // head
  const head = new THREE.Group(); head.position.set(0, 1.68, 0); g.add(head);
  const skull = mesh(G('skull', () => new THREE.SphereGeometry(0.17, 28, 20)), skinM, 0, 0, 0, head);
  skull.scale.set(0.95, 1.07, 1);
  for (const s of [-1, 1]) {
    const ear = mesh(G('ear', () => new THREE.SphereGeometry(0.04, 10, 8)), skinM, s * 0.158, -0.005, -0.005, head);
    ear.scale.set(0.5, 1, 0.75);
  }
  const white = M(0xfbfbf6, 0.25), black = M(0x0d0b0a, 0.15);
  const eyes = [], brows = [];
  for (const s of [-1, 1]) {
    const eg = new THREE.Group(); eg.position.set(s * 0.06, 0.025, 0.138); head.add(eg);
    mesh(G('eyeW', () => new THREE.SphereGeometry(0.034, 14, 10)), white, 0, 0, 0, eg, false);
    mesh(G('eyeP', () => new THREE.SphereGeometry(0.019, 10, 8)), black, 0, 0, 0.022, eg, false);
    mesh(G('eyeH', () => new THREE.SphereGeometry(0.006, 6, 4)), M(0xffffff, 0.1, 0, { emissive: 0xffffff, emissiveIntensity: 0.6 }), 0.007, 0.008, 0.039, eg, false);
    eyes.push(eg);
    const br = mesh(G('brow', () => new THREE.BoxGeometry(0.075, 0.016, 0.02)), M(hairStyle === 'white' || mustacheColor === 0xeeeeee ? 0xdedad2 : hair, 0.8), s * 0.06, 0.085, 0.152, head, false);
    brows.push(br);
  }
  const nose = mesh(G('nose', () => new THREE.SphereGeometry(0.032, 12, 10)), skinM, 0, -0.022, 0.166, head);
  nose.scale.set(0.8, 1, 1.05);
  const mouth = mesh(G('mouth', () => new THREE.SphereGeometry(0.046, 16, 8)), M(0x4a1a18, 0.5), 0, -0.088, 0.146, head, false);
  mouth.scale.set(1, 0.18, 0.45);
  const hairM = M(hair, 0.85);
  if (hairStyle === 'short' || hairStyle === 'puffy') {
    const cap = mesh(G('hairCap', () => new THREE.SphereGeometry(0.182, 24, 12, 0, Math.PI * 2, 0, Math.PI * 0.52)), hairM, 0, 0.01, -0.012, head);
    cap.scale.set(0.98, hairStyle === 'puffy' ? 1.18 : 1.06, 1.05); cap.rotation.x = -0.62; cap.position.z = -0.025;
    if (hairStyle === 'puffy') { sph(0.075, hairM, 0.04, 0.165, 0.05, head); sph(0.06, hairM, -0.06, 0.15, 0.07, head); }
  } else if (hairStyle === 'white') { // white hair around the sides, bald on top
    const ring = mesh(G('hairRing', () => new THREE.TorusGeometry(0.15, 0.045, 8, 20, Math.PI * 1.3)), M(0xe8e4dc, 0.9), 0, 0.02, -0.03, head);
    ring.rotation.set(Math.PI / 2, 0, -Math.PI * 0.15 - Math.PI * 0.5);
  } else if (hairStyle === 'bun') {
    const cap = mesh(G('hairCap', () => new THREE.SphereGeometry(0.182, 24, 12, 0, Math.PI * 2, 0, Math.PI * 0.52)), hairM, 0, 0.01, -0.012, head);
    cap.scale.set(0.98, 1.06, 1.05); cap.rotation.x = -0.62; cap.position.z = -0.025;
    sph(0.075, hairM, 0, 0.06, -0.18, head);
  }
  if (mustache) {
    for (const s of [-1, 1]) {
      const m = mesh(G('must', () => new THREE.CapsuleGeometry(0.013, 0.04, 4, 8)), M(mustacheColor, 0.9), s * 0.03, -0.056, 0.164, head, false);
      m.rotation.z = s * 1.2;
    }
  }
  if (beard) {
    const b = mesh(G('beard', () => new THREE.SphereGeometry(0.15, 16, 10, 0, Math.PI * 2, Math.PI * 0.55, Math.PI * 0.45)), M(mustacheColor, 0.95), 0, -0.01, 0.01, head);
    b.scale.set(0.98, 1.0, 1.02);
  }
  if (hat === 'tophat') {
    const hm = M(0x141416, 0.45);
    cyl(0.25, 0.25, 0.018, hm, 0, 0.14, 0, head, 24).rotation.x = -0.05;
    cyl(0.135, 0.125, 0.3, hm, 0, 0.29, 0, head, 20);
    cyl(0.128, 0.128, 0.05, M(0x5a1f1f, 0.6), 0, 0.17, 0, head, 20);
  } else if (hat === 'turban') {
    const tm = M(hatColor, 0.9);
    const dome = sph(0.19, tm, 0, 0.1, -0.015, head, 20, 14); dome.scale.set(1.0, 0.62, 1.05);
    const band = mesh(G('turb', () => new THREE.TorusGeometry(0.168, 0.035, 8, 24)), tm, 0, 0.075, -0.01, head);
    band.rotation.x = Math.PI / 2 + 0.12;
  } else if (hat === 'cap') { // round knitted cap
    const c = cyl(0.168, 0.172, 0.09, M(hatColor, 0.95), 0, 0.12, -0.01, head, 24);
    c.rotation.x = -0.12;
  }
  g.scale.setScalar(scale);
  const P = { g, head, mouth, eyes, brows, arms, torso, seed: o.seed ?? 1, mood: 0 };
  // per-frame: talk 0..1 opens the mouth, blink from time, breath
  P.update = (t, talk = 0) => {
    const k = P.seed;
    mouth.scale.y = 0.14 + clamp(talk) * 0.7;
    mouth.scale.x = 1 - clamp(talk) * 0.15;
    const bt = (t + hash(k) * 4) % (3.1 + hash(k + 1) * 1.5);
    const blink = bt < 0.12 ? Math.sin((bt / 0.12) * Math.PI) : 0;
    for (const e of eyes) e.scale.y = 1 - 0.9 * blink;
    torso.scale.y = 1 + Math.sin(t * 2.2 + k) * 0.012;
    for (const b of brows) b.position.y = 0.085 + P.mood * 0.02;
    brows[0].rotation.z = -P.mood * 0.35; brows[1].rotation.z = P.mood * 0.35;
  };
  return P;
}

export function pose(P, { la = [0, 0, 0], le = 0, ra = [0, 0, 0], re = 0 } = {}) {
  const [L, R] = P.arms;
  L.pivot.rotation.set(la[0], la[1], -0.08 + la[2]);
  L.elbow.rotation.set(le, 0, 0);
  R.pivot.rotation.set(ra[0], ra[1], 0.08 + ra[2]);
  R.elbow.rotation.set(re, 0, 0);
}

// small glass of cutting chai
const glassGeo = new THREE.LatheGeometry([V(0.0, 0, 0), V(0.028, 0, 0), V(0.03, 0.005, 0), V(0.038, 0.09, 0), V(0.036, 0.09, 0), V(0.026, 0.006, 0)].map((v) => new THREE.Vector2(v.x, v.y)), 18);
const chaiGeo = new THREE.CylinderGeometry(0.034, 0.027, 0.06, 18);
export const glassMat = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.05, metalness: 0.0, transparent: true, opacity: 0.22, side: THREE.DoubleSide, depthWrite: false });
export const chaiMat = M(0xc27a36, 0.3, 0, { emissive: 0x3a1804, emissiveIntensity: 0.5 });
export function chaiGlass(parent, x, y, z, s = 1, fill = 1) {
  const g = new THREE.Group(); g.position.set(x, y, z); g.scale.setScalar(s); parent.add(g);
  if (fill > 0) { const c = mesh(chaiGeo, chaiMat, 0, 0.033 * fill, 0, g, false); c.scale.y = fill; }
  const gl = mesh(glassGeo, glassMat, 0, 0, 0, g, false); gl.renderOrder = 3;
  return g;
}

// wooden tea chest with a stencil
export const CHEST_TEX = labelTex([['INDIA TEA', 64], ['CALCUTTA', 44]], { w: 512, h: 512, bg: '#a77a4a', fg: '#2a1608', border: true });
export const chestMat = [M(0x8a5e34, 0.85), M(0x8a5e34, 0.85), M(0x7a5230, 0.85), M(0x7a5230, 0.85),
  new THREE.MeshStandardMaterial({ map: CHEST_TEX, roughness: 0.85 }), new THREE.MeshStandardMaterial({ map: CHEST_TEX, roughness: 0.85 })];
export const chestGeo = new THREE.BoxGeometry(0.9, 0.9, 0.9);

// camera keyframes: list of [time, [px,py,pz], [lx,ly,lz], fov], eased between neighbours
export function keys(lt, list) {
  let i = 0;
  while (i < list.length - 2 && lt >= list[i + 1][0]) i++;
  const a = list[i], b = list[Math.min(i + 1, list.length - 1)];
  const u = b[0] > a[0] ? ease(seg(lt, a[0], b[0])) : 1;
  const L = (x, y) => new THREE.Vector3(lerp(x[0], y[0], u), lerp(x[1], y[1], u), lerp(x[2], y[2], u));
  return { p: L(a[1], b[1]), l: L(a[2], b[2]), fov: lerp(a[3] ?? 45, b[3] ?? 45, u) };
}
