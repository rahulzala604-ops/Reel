# 12 — Riya Ka Reply, 2D cartoon version (~58 sec)

Same story, voices, sound and timing as project 11 (see its SCRIPT.md for the lines, the
Part 2 story and the post caption), redrawn as a 2D cartoon: thick dark outlines, big round heads,
night palette, word-by-word captions. The user's reference reel set the style only; the
characters, sets and story are our own.

No image or video credits: every frame is SVG drawn by code.

| File | What it does |
|---|---|
| `export_timeline.py` | reads project 11's timing, writes `timeline.json` (shots, captions, mouth movement from the voices) |
| `scenes.js` | the characters (blink, look, brows, mouth, tears), sets and one function per shot |
| `render.js` | `node render.js` renders the reel; `node render.js 12.5` writes one still to `build/` |

Needs project 11's `audio/` (git-ignored) and `audio/mix.wav` (project 11's `build/mix.wav`).
Fonts: Montserrat and Anton (SIL Open Font License).

New story: write a new `timeline.json`, reuse `person()`, `bigPhone()`, `bedroom()`, `rooftop()`,
`road()` and add shot functions to `SH`.
