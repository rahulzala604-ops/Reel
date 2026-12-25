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

## Gaane pe video (song-reel)

Viral gaane ki reel ya mp3 Claude Code mein upload karo aur bolo "is gaane pe video banao".
`song-reel` skill (`.claude/skills/song-reel/SKILL.md`) baaki sab karti hai:

1. `tools/song_prep.py`: gaana kaatna, lyrics ke frames (timing ke saath), beats
2. lyrics -> `cues.txt`, kahani -> 10-15 scenes
3. ElevenLabs se scenes (~315 credits har scene), `tools/check_stills.py` se khaali patti check
4. `tools/assemble_reel.py`: zoom/pan, karaoke lyrics, gaana, Reels export, check

Gaana, apni photos aur bani hui images GitHub pe mat daalo (repo public hai).

## 3D animation (Blender)

```bash
bash tools/ai3d/setup.sh            # Blender MCP + 3 AI models (~25 GB)
bash tools/ai3d/setup.sh blender    # sirf Blender + MCP
```

Phir Claude Code ko bolo "Blender mein 3D scene banao". `blender-3d` skill baaki karti hai:
photos -> 3D duniya, ek photo -> 3D character, auto skeleton, Poly Haven ki free lighting aur textures.

## Projects

| # | Naam | Haal |
|---|---|---|
| 01 | Pappu Ki Photo (3D cartoon, Bombay 1975) | Tayyar: 40 sec reel |
| 02 | Rain Couple (hand-drawn 2D, baarish) | Characters + 1 scene tayyar, script baaki |
| 03 | Baagan Vichon (couple, Punjabi gaana) | Tayyar: 39.5 sec lyric reel (images/gaana sirf local) |

## Skills

| Skill | Link |
|---|---|
| FFmpeg Skill | https://github.com/kajisho5/ffmpeg-skill |
| Ghost Editor (sirf Mac M-chip) | https://github.com/kurbaitaev/ghost-editor |
| Anything2Explainer (sirf personal use) | https://github.com/Vincentwei1021/anything2explainer |
| Claude Shorts | https://github.com/AgriciDaniel/claude-shorts |
| OpenMontage | https://github.com/calesthio/OpenMontage |
| MCP for Blender | https://github.com/ahujasid/mcp-for-blender |
| MapAnything | https://github.com/facebookresearch/map-anything |
| Hunyuan3D-2 | https://github.com/Tencent-Hunyuan/Hunyuan3D-2 |
| UniRig | https://github.com/VAST-AI-Research/UniRig |
| Poly Haven (free assets) | https://polyhaven.com |
