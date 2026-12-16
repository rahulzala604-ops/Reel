# reel

AI se story reels banane ka project: original characters, Hindi awaaz, Hinglish captions, music, aur Instagram Reels ke liye tayyar video.

## Naye computer pe shuru karo

Zaroori: Git, Python 3.10+, Node.js 22.23.4+, FFmpeg, aur Claude Code (Pro ya usse upar ka plan).

```bash
git clone <is repo ka link> reel
cd reel
bash setup.sh        # saari skills + OpenMontage install
claude               # Claude Code kholo
```

## Ek reel banao

```bash
python3 tools/assemble_reel.py projects/01_pappu_ki_photo/shots.json
```

Nayi reel: Claude Code ko bolo "naya reel project shuru karo, kahani: ...". Poora tareeka `CLAUDE.md` mein hai.

## Projects

| # | Naam | Haal |
|---|---|---|
| 01 | Pappu Ki Photo (3D cartoon, Bombay 1975) | Tayyar: 40 sec reel |
| 02 | Rain Couple (hand-drawn 2D, baarish) | Characters + 1 scene tayyar, script baaki |

## Skills

| Skill | Link |
|---|---|
| FFmpeg Skill | https://github.com/kajisho5/ffmpeg-skill |
| Ghost Editor (sirf Mac M-chip) | https://github.com/kurbaitaev/ghost-editor |
| Anything2Explainer (sirf personal use) | https://github.com/Vincentwei1021/anything2explainer |
| Claude Shorts | https://github.com/AgriciDaniel/claude-shorts |
| OpenMontage | https://github.com/calesthio/OpenMontage |
