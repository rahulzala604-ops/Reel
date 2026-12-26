# 14 Colares: woh roshni jo logon ko jalati thi (Operação Prato)

Cinematic Hindi documentary for the channel Band Darwaza. 16:9, 1920x1080 at 30 fps, about 6 min 51 s.
Voice: the user's own recording (`audio/vo_raw.mp3`, not in git). Script text with times: `src/captions.txt`.

Look: every scene is a night-lit 3D film set made in code (three.js) and filmed frame by frame at 2.22:1;
captions sit in the black cinema bar. People are faceless or simple figures, never a likeness of a real person.
Three real photos (see `images/CREDITS.md`). TATHYA plates correct or balance the voice where sources disagree.

## Build
1. `python3 src/plan.py`      cut list, silent breaths for title and chapter cards -> build/plan.json
2. `python3 src/render3d.py 3` films all shots in `cine/shots.js` -> build/r3 (about 45 min on 4 cores)
3. `python3 src/sound.py`     voice clean-up, original score, effects -> build/mix.wav
4. `python3 src/compose.py 3` draws captions, titles, notes (`src/overlay.py`) -> build/sc
5. `bash src/finish.sh`       joins everything -> final/colares.mp4

Preview: `src/sheet3d.sh OUT.jpg 3 shot@0.5 ...` for raw 3D, `python3 src/video.py still PREFIX seconds ...` for finished frames.
