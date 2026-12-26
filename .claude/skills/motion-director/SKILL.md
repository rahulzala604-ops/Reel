---
name: motion-director
description: Direct any animation Claude builds (HTML/CSS/JS, canvas, SVG, Three.js, Remotion, Lottie, After Effects expressions, Python) so the motion looks real and premium instead of cheap. Use whenever the user asks for an animation, motion graphic, animated explainer, product or reel animation, intro, loader, or "make it move", and whenever an animation looks stiff, robotic, flat or cheap.
---

# Motion Director

*Created by Pawan Joshi (@b.w.pawan), Brand With Pawan.*

An animation from a one-line prompt looks cheap because every choice nobody specified falls back to the safest
default: linear timing, everything moving at once, flat lighting, a locked camera and no sound. This skill
makes those choices on purpose, the way a film director would. Work through the four tracks below:
**movement, light, camera, sound**.

## 0. Write a shot plan first

Before any code, write one line per beat:

`[time] what moves (from → to), duration, easing | light | camera | sound`

Example: `0.0–1.2s koi glides in from bottom-left on an S-curve, ease in-out, tail follows 0.1s late | key light
top-left, soft shadow bottom-right | slow push-in 1.00→1.08 | water ambience + soft whoosh at 0.2s`

Show the plan briefly, then build from it. If the user gave a script or voice-over, align beats to its words.

## 1. Movement

- **Never linear** for anything organic or UI. Linear is only for mechanical loops (spinners, conveyor belts,
  gears).
- Default curves (CSS `cubic-bezier`):
  - enter / land: `(0.16, 1, 0.3, 1)`, 400–700 ms
  - exit: `(0.7, 0, 0.84, 0)`, 250–400 ms (exits are faster than entrances)
  - move across the screen: `(0.65, 0, 0.35, 1)`
  - playful overshoot: `(0.34, 1.56, 0.64, 1)`
- Use **springs** for anything that settles (stiffness ~170, damping ~26 soft; ~300 / ~20 snappy).
- **Follow-through and overlapping action:** parts never stop together. The leader moves first and attached parts
  (tails, fins, hair, cloth, ropes, shadows, the second line of text) follow 40–120 ms later and settle after it.
  For chains (tails, fish bodies, ropes, snakes), make each segment follow the leader's *past path*
  (follow-the-leader) instead of animating segments separately.
- **Stagger** groups 30–80 ms apart. Never start 10 things on the same frame.
- **Anticipation:** before a big move, a small move the opposite way (3–8 % of the distance, 80–150 ms).
- **Arcs:** living things travel on curves (Bézier or Catmull-Rom paths), not straight lines.
- **Speed varies:** creatures burst and glide; objects ease in and out; nothing keeps a constant speed.
- **Secondary motion:** subtle idle life (1–2 % breathing scale, slow drift, sway) so nothing is ever frozen.
- Timing at 30 fps: small UI 6–10 frames, medium 12–18, hero moves 20–36. Hold key poses 8–15 frames so they read.

## 2. Light

- Pick **one key light** (for example top-left) and keep every highlight, rim and shadow consistent with it.
- Anything above a surface casts a **soft shadow** away from the light: offset 4–12 % of its size, blur 1.5–3×
  the offset, 20–45 % opacity, tinted with the background colour (never pure black).
- Shade forms: a darker band on the side away from the light, a thin highlight on the side facing it.
- Bloom or glow only on the brightest ~5 % of the frame. Add a vignette (edges 25–45 % darker) to lead the eye.
- Keep the background 2–3 steps darker than the subject. Use one accent colour, sparingly.
- Replace flat fills with gentle gradients and 2–4 % film grain.

## 3. Camera

- The camera is never locked off for long: slow **push-ins** (scale 1.00 → 1.08–1.30 over 2–4 s, ease in-out),
  gentle drift (±0.5–1 %), or slow pans.
- **Depth:** split the scene into background, midground, subject and foreground layers and move them at different
  speeds (parallax: background 0.85×, foreground 1.3–1.8×). Blur the nearest foreground layer.
- **Motivate** every move: push in when something matters, pull out to reveal, follow the subject with a lag
  (smooth its position over ~0.5 s).
- Compose on thirds and leave room for text. For 9:16 reels keep text out of the top ~8 %, the bottom ~20 % and
  the right-hand button column.

## 4. Sound

- Motion without sound has no weight. Give every visible event a cue: whoosh on fast moves and transitions,
  soft tick on UI snaps, low boom on reveals, an ambience bed under everything, music with a clear pulse.
- Cut and land moves **on the beat**. With a voice-over, use word timestamps and land text and key poses on the
  stressed words.
- Mix: voice loudest (about -14 to -16 LUFS for reels), music ducked 8–12 dB under speech, effects just audible.
- If you can't make audio in this environment, deliver a **cue sheet** (time, event, sound) with the animation.

## Before you deliver

- [ ] Nothing organic or UI moves linearly.
- [ ] Groups stagger; chains have follow-through.
- [ ] One light direction, and shadows agree with it.
- [ ] The camera moves at least once per shot, and there is a depth cue.
- [ ] Every beat has a sound cue or a cue-sheet line.
- [ ] Look at frames from the 3 busiest moments before calling it done.

For ready-to-paste code (easing tokens, spring, follow-the-leader chain, parallax camera, Web Audio cues), see
[reference/snippets.md](reference/snippets.md).
