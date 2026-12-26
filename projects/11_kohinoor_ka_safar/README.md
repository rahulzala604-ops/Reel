# Kohinoor ka Safar (16:9, 7:33)

Voice = user's own recording (not in the repo). Everything else is made by code.

1. `align.py`          voice words -> `timing.json`
2. `src/plan.py`       scene list and lengths, from the voice timing
3. `src/make3d.py`     3D shots for the make-3d-video skill (`src/shots3d.js`)
4. `src/stills.py`     check frames (`src/sheet.sh` makes contact sheets)
5. `src/render_all.py` all scenes, in parallel chunks
6. `src/events.py`, `src/sound.py`  sound effects, music and voice mix
7. `src/finish.sh`     final mp4

Needs `build/land-50m.json` (npm `world-atlas`), the paintings in `images/CREDITS.md`
and `audio/vo_raw.mp3`.
