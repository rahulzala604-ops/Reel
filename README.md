# reel

AI se story reels banane ka project: original characters, Hindi awaaz, Hinglish captions, music, aur Instagram Reels ke liye tayyar video.

## Naye computer pe shuru karo

Zaroori: Git, Python 3.10+, Node.js 22.23.4+, FFmpeg, aur Claude Code (Pro ya usse upar ka plan).

```bash
git clone <is repo ka link> reel
cd reel
bash setup.sh        # saari skills + OpenMontage + Open Generative AI + VoiceStudio install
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
| rea-video (reference video ka breakdown) | https://github.com/JuneYaooo/rea-video |
| Cinematic Skill (documentary film) | https://github.com/Moh4696/cinematic-skill |
| OpenMontage | https://github.com/calesthio/OpenMontage |
| Open Generative AI (photo/video studio, MuAPI key chahiye) | https://github.com/Anil-matcha/Open-Generative-AI |
| VoiceStudio (free offline Hindi awaaz, `uv` chahiye) | https://github.com/debpalash/VoiceStudio |
