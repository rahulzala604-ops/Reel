// Chai Ki Asli Kahani: a 3D film in one HTML page, driven only by film time (deterministic).
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import DATA from '../data.json';
import { text3d, M, E, clamp, seg, smooth } from './core.js';
import { makeTapri } from './tapri.js';
import * as FB from './flashback.js';

const params = new URLSearchParams(location.search);
const RENDER = params.has('render');
let W = +(params.get('w') || 1080), H = +(params.get('h') || 1920);

const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: RENDER, powerPreference: 'high-performance' });
renderer.setPixelRatio(1);
renderer.setSize(W, H, false);
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(45, W / H, 0.03, 900);
scene.add(camera);

// ---- sets and which shot uses which
const SETS = {
  tapri: makeTapri(), calcutta: FB.makeCalcutta(), garden: FB.makeGarden(), port: FB.makePort(),
  godown: FB.makeGodown(), office: FB.makeOffice(), station: FB.makeStation(), village: FB.makeVillage(),
  shop: FB.makeShop(), crowd: FB.makeCrowd(), desk: FB.makeDesk(), today: FB.makeToday(),
};
for (const s of Object.values(SETS)) { s.group.visible = false; scene.add(s.group); if (s.background) { s.background.visible = false; scene.add(s.background); } }
const SHOT_SET = [null, 'tapri', 'tapri', 'tapri', 'tapri', 'calcutta', 'garden', 'port', 'godown', 'office', 'station', 'village', 'shop', 'crowd', 'desk', 'today', 'tapri', 'tapri', 'tapri'];
const SPEAKER = { 2: 'rohan', 3: 'kaka', 4: 'rohan', 16: 'rohan', 17: 'kaka' };

// ---- titles that ride with the camera (top of frame, clear of the Reels UI)
const titleMat = new THREE.MeshStandardMaterial({ color: 0x2a1600, emissive: 0xffb43a, emissiveIntensity: 0.9, roughness: 0.3, metalness: 0.6, depthTest: false });
const sepiaTitleMat = new THREE.MeshStandardMaterial({ color: 0x1a0f05, emissive: 0xf1e0b8, emissiveIntensity: 1.3, roughness: 0.6, depthTest: false });
const dimTitleMat = new THREE.MeshStandardMaterial({ color: 0x1a0f05, emissive: 0xf1e0b8, emissiveIntensity: 0.55, roughness: 0.6, depthTest: false });
const darkTitleMat = new THREE.MeshStandardMaterial({ color: 0x2a1808, emissive: 0x000000, roughness: 0.7, depthTest: false });
function title(lines, mat, size = 0.075) {
  const g = new THREE.Group();
  lines.forEach((s, i) => {
    const m = text3d(s, size * (i ? 0.62 : 1), mat, 0.02); m.position.y = -i * size * 1.45; m.renderOrder = 20;
    const w = m.geometry.boundingBox.max.x - m.geometry.boundingBox.min.x;
    if (w > 0.7) m.scale.setScalar(0.7 / w);   // keep inside the safe width at fov 50
    g.add(m);
  });
  g.visible = false; camera.add(g);
  return g;
}
const TITLES = {
  1: title(['CHAI KI ASLI KAHANI'], titleMat, 0.068),
  5: title(['CALCUTTA', '1930'], darkTitleMat, 0.09),
  8: title(['MAHAMANDI'], dimTitleMat, 0.085),
  18: title(['KITNI CHAI PEETE HO?'], titleMat, 0.062),
};

// ---- post: bloom, ACES, then grade (sepia, split tone, grain, vignette, old-film flicker)
const composer = new EffectComposer(renderer);
composer.setPixelRatio(1);
composer.setSize(W, H);
composer.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), 0.7, 0.55, 0.82);
composer.addPass(bloom);
composer.addPass(new OutputPass());
const grade = new ShaderPass({
  uniforms: { tDiffuse: { value: null }, uTime: { value: 0 }, uSepia: { value: 0 }, uFade: { value: 1 }, uRes: { value: new THREE.Vector2(W, H) }, uGrain: { value: 0.035 } },
  vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.0); }`,
  fragmentShader: `uniform sampler2D tDiffuse; uniform float uTime, uSepia, uFade, uGrain; uniform vec2 uRes; varying vec2 vUv;
    float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233))) * 43758.5453); }
    float h1(float n){ return fract(sin(n*91.7)*43758.5453); }
    void main(){
      vec3 c = texture2D(tDiffuse, vUv).rgb;
      float l = dot(c, vec3(0.299,0.587,0.114));
      c = mix(c, c*vec3(0.9,0.97,1.1), (1.0 - smoothstep(0.0, 0.45, l)) * 0.3);   // cool shadows
      c = mix(c, c*vec3(1.07,1.0,0.9), smoothstep(0.55, 1.0, l) * 0.25);        // warm highlights
      c = (c - 0.5) * 1.06 + 0.5;
      vec3 sep = mix(vec3(0.13,0.08,0.04), vec3(1.0,0.91,0.74), smoothstep(0.02, 0.95, l));
      sep = mix(sep, sep * vec3(1.05, 0.98, 0.9), 0.5);
      c = mix(c, sep, uSepia);
      float fr = floor(uTime * 24.0);
      c *= 1.0 + uSepia * (h1(fr) - 0.5) * 0.09;                              // projector flicker
      float sx = h1(floor(uTime * 8.0) + 3.0);
      float line = smoothstep(0.0018, 0.0, abs(vUv.x - sx)) * step(0.55, h1(floor(uTime * 8.0) + 7.0));
      c = mix(c, c * 0.7, uSepia * line);                                      // film scratch
      float dust = step(0.9985, h(floor(vUv * uRes / 3.0) + fr));
      c = mix(c, vec3(0.15, 0.1, 0.05), uSepia * dust * 0.8);
      vec2 d = vUv - 0.5; d.x *= 0.62;
      c *= 1.0 - (0.55 + 0.45 * uSepia) * dot(d, d) * 2.0;                       // vignette
      c += (h(vUv * uRes + fract(uTime) * 91.0) - 0.5) * (uGrain + uSepia * 0.05);
      gl_FragColor = vec4(clamp(c, 0.0, 1.0) * uFade, 1.0);
    }`,
});
composer.addPass(grade);

// ---- shot lookup
function shotAt(t) {
  let i = 0;
  while (i < DATA.starts.length - 1 && t >= DATA.starts[i + 1]) i++;
  return i + 1;
}
let current = null;
const projScale = () => H / (2 * Math.tan((camera.fov * Math.PI) / 360));

export function renderAt(t) {
  t = clamp(t, 0, DATA.total - 1e-3);
  const shot = shotAt(t);
  const lt = t - DATA.starts[shot - 1];
  const u = lt / DATA.durs[shot - 1];
  const set = SETS[SHOT_SET[shot]];
  if (current !== set) {
    if (current) { current.group.visible = false; if (current.background) current.background.visible = false; }
    set.group.visible = true; if (set.background) set.background.visible = true;
    scene.fog = set.fog || null;
    current = set;
  }
  const c = set.cams[shot](u, lt);
  camera.position.copy(c.p); camera.fov = c.fov || 45;
  camera.up.set(0, 1, 0);
  camera.lookAt(c.l);
  if (c.roll) camera.rotateZ(c.roll);
  camera.aspect = W / H; camera.updateProjectionMatrix();
  if (set.background) set.background.position.copy(camera.position);
  // lip sync from the voice loudness of this shot
  const env = DATA.env[shot - 1];
  const fi = Math.floor(lt * 30);
  const v = env[fi] ?? 0;
  const talk = { who: SPEAKER[shot] || null, v: Math.pow(v, 0.7) };
  set.upd.scale = projScale();
  set.update(lt, shot, t, talk, u);
  // titles
  const half = Math.tan((camera.fov * Math.PI) / 360) * 2;
  for (const [k, g] of Object.entries(TITLES)) {
    g.visible = +k === shot;
    if (g.visible) {
      const a = smooth(seg(lt, 0.1, 0.6));
      g.position.set(-0.07 * half, half * 0.56 + (1 - a) * 0.05, -2);
      g.scale.setScalar((half / 0.93) * (0.9 + 0.1 * a));
      g.children.forEach((m) => { m.material.opacity = a; m.material.transparent = true; });
    }
  }
  renderer.toneMappingExposure = set.exposure ?? 1;
  bloom.strength = set.bloom ?? 0.6;
  grade.uniforms.uTime.value = t;
  grade.uniforms.uSepia.value = set.sepia ?? 0;
  // short dips to black between eras and at the very start/end
  const fadeIn = [1, 5, 15, 16].includes(shot) ? smooth(seg(lt, 0, 0.3)) : 1;
  grade.uniforms.uFade.value = fadeIn * (1 - smooth(seg(t, DATA.total - 0.8, DATA.total)));
  composer.render();
}

export function setSize(w, h) {
  W = w; H = h;
  renderer.setSize(W, H, false); composer.setSize(W, H);
  grade.uniforms.uRes.value.set(W, H);
}

// warm up shader programs for every set so cuts do not stall
export function warm() {
  for (let i = 1; i <= 18; i++) renderAt(DATA.starts[i - 1] + 0.05);
}

window.FILM = { renderAt, setSize, warm, DATA, canvas };
