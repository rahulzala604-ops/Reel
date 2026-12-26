# Motion Director: snippets

Copy what you need; adapt names and numbers to the shot plan.

## Easing tokens (CSS)

```css
:root {
  --ease-enter: cubic-bezier(0.16, 1, 0.3, 1);     /* land softly */
  --ease-exit: cubic-bezier(0.7, 0, 0.84, 0);      /* leave quickly */
  --ease-move: cubic-bezier(0.65, 0, 0.35, 1);     /* travel across */
  --ease-pop: cubic-bezier(0.34, 1.56, 0.64, 1);   /* overshoot */
}
.word { opacity: 0; transform: translateY(0.9em); animation: rise 600ms var(--ease-enter) forwards; }
.word:nth-child(n) { animation-delay: calc(var(--i) * 60ms); }   /* stagger: set --i per word */
@keyframes rise { to { opacity: 1; transform: none; } }
```

## Easing functions (JS / Python, t in 0..1)

```js
const easeOutExpo = t => (t >= 1 ? 1 : 1 - Math.pow(2, -10 * t));
const easeInOut = t => t * t * (3 - 2 * t);
const easeOutBack = (t, s = 1.7) => 1 + (s + 1) * Math.pow(t - 1, 3) + s * Math.pow(t - 1, 2);
```

## Spring (frame-rate independent)

```js
function spring(state, target, dt, k = 170, c = 26) {   // state = {x, v}
  const a = -k * (state.x - target) - c * state.v;
  state.v += a * dt;
  state.x += state.v * dt;
  return state.x;
}
```

## Follow-the-leader chain (tails, fish, ropes)

Record the head's path, then place each segment a fixed distance behind it **along that path**.
The body bends exactly where the head turned, and the tail arrives late: free follow-through.

```js
const trail = [];                      // [{x, y, s}] with s = cumulative distance
function pushHead(x, y) {
  const last = trail[trail.length - 1];
  const s = last ? last.s + Math.hypot(x - last.x, y - last.y) : 0;
  trail.push({ x, y, s });
}
function pointBehind(dist) {           // interpolate on the trail
  const target = trail[trail.length - 1].s - dist;
  for (let i = trail.length - 1; i > 0; i--) {
    const a = trail[i - 1], b = trail[i];
    if (a.s <= target) {
      const f = (target - a.s) / Math.max(1e-6, b.s - a.s);
      return { x: a.x + (b.x - a.x) * f, y: a.y + (b.y - a.y) * f };
    }
  }
  return trail[0];
}
// Swimming wave on top: offset each segment sideways by
// A * (s/len)^2 * sin(phase - 5.2 * s/len), with A rising while the creature accelerates.
```

## Burst-and-glide speed (creatures)

```js
// A few strong tail beats push speed up, then it coasts and slows on drag, then it bursts again.
if (gliding && speed < cruise * 0.8) { gliding = false; beatsLeft = 2; }
const effort = gliding ? 0.1 : 1.0;
phase += 2 * Math.PI * (0.6 + 2.1 * effort) * dt;
speed += (300 * effort * (0.55 + 0.45 * Math.abs(Math.sin(phase))) - 0.9 * speed - 0.002 * speed * speed) * dt;
```

## Camera: push-in, follow and parallax

```js
// world -> screen for a layer with depth factor f (bg 0.85, subject 1, fg 1.6)
function toScreen(p, cam, f) {
  const z = 1 + (cam.zoom - 1) * f;
  const cx = W / 2 + (cam.x - W / 2) * f, cy = H / 2 + (cam.y - H / 2) * f;
  return { x: (p.x - cx) * z + W / 2, y: (p.y - cy) * z + H / 2, scale: z };
}
cam.zoom = 1 + 0.25 * easeInOut(clamp((t - t0) / 3));      // slow push-in
cam.x += (subject.x - cam.x) * (1 - Math.exp(-dt / 0.5));  // lagged follow
```

## Light: consistent shadow

```js
const L = { x: 0.55, y: 0.83 };                 // light travels towards bottom-right
ctx.save();
ctx.filter = `blur(${size * 0.06}px)`;
ctx.globalAlpha = 0.35;
ctx.translate(L.x * size * 0.08, L.y * size * 0.08);
drawSilhouette(ctx, '#0b2a2a');                 // tinted, never pure black
ctx.restore();
```

## Sound: Web Audio cues on the beat

```js
const ac = new AudioContext();
function whoosh(at = ac.currentTime, dur = 0.5) {
  const n = ac.createBufferSource(), b = ac.createBuffer(1, ac.sampleRate * dur, ac.sampleRate);
  const d = b.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1);
  const f = ac.createBiquadFilter(); f.type = 'bandpass'; f.Q.value = 0.8;
  f.frequency.setValueAtTime(300, at); f.frequency.exponentialRampToValueAtTime(3000, at + dur);
  const g = ac.createGain(); g.gain.setValueAtTime(0, at);
  g.gain.linearRampToValueAtTime(0.4, at + dur * 0.4); g.gain.linearRampToValueAtTime(0, at + dur);
  n.buffer = b; n.connect(f).connect(g).connect(ac.destination); n.start(at);
}
```

## Cue sheet format (when audio can't be produced)

| time | event | sound |
|------|-------|-------|
| 0.00 | title lands | soft low boom + airy tail |
| 1.20 | fish turns sharply | short whoosh, water swirl |
| 2.40 | text snaps in | UI tick |
