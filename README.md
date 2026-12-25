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

## Fact short (Zack D. Films wala format)

Claude Code ko bolo "is topic pe short banao: ...". `fact-short` skill 26-36 sec ka short banati hai:
sawaal wali pehli line, saaf 3D tasveer, beech mein "Lekin", aakhri line mein sabse mazedaar baat.

- Channel ka poora analysis (4,375 shorts, numbers aur links): [`research/zackdfilms/ANALYSIS.md`](research/zackdfilms/ANALYSIS.md)
- 13 taiyaar topics, source ke saath: [`.claude/skills/fact-short/TOPICS.md`](.claude/skills/fact-short/TOPICS.md)
- 0 credits mein bhi banta hai: awaaz Piper se, 3D tasveer Blender se (`tools/blender_kit.py`)

## Projects

| # | Naam | Haal |
|---|---|---|
| 01 | Pappu Ki Photo (3D cartoon, Bombay 1975) | Tayyar: 40 sec reel |
| 02 | Rain Couple (hand-drawn 2D, baarish) | Characters + 1 scene tayyar, script baaki |
| 03 | Baagan Vichon (couple, Punjabi gaana) | Tayyar: 39.5 sec lyric reel (images/gaana sirf local) |
| 11 | Matka Ka Raaz (fact short, 3D) | Tayyar: 27 sec animated demo, 0 credits |
| 12 | Manjhi Ka Pahaad (sachchi kahani) | Script tayyar, tasveerein baaki |
| 13 | Aaine Wala Chor (apni kahani) | Script tayyar, tasveerein baaki |
| 14 | Magnetic Hill Ka Asli Raaz | Tayyar: 27 sec animated demo, 0 credits |

## Skills

| Skill | Link |
|---|---|
| FFmpeg Skill | https://github.com/kajisho5/ffmpeg-skill |
| Ghost Editor (sirf Mac M-chip) | https://github.com/kurbaitaev/ghost-editor |
| Anything2Explainer (sirf personal use) | https://github.com/Vincentwei1021/anything2explainer |
| Claude Shorts | https://github.com/AgriciDaniel/claude-shorts |
| OpenMontage | https://github.com/calesthio/OpenMontage |
