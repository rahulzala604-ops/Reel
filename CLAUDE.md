# reel — AI short-video studio

This project makes vertical (9:16) story reels for Instagram / YouTube Shorts with
original AI characters, Hindi/Hinglish voices and captions. Talk to the user in
Hinglish (Roman script), simple words.

## Layout

```
projects/NN_name/        one folder per reel
  SCRIPT.md              story, characters, shot list
  shots.json             what tools/assemble_reel.py builds from
  cues.txt               captions (ffmpeg-skill cue format)
  images/  audio/        generated stills, voice lines, music
  final/                 the finished reel (git-ignored)
  build/                 intermediate clips (git-ignored, safe to delete)
templates/               copy these to start a new reel
tools/assemble_reel.py   stills + voices + captions + music/song -> Reels-ready mp4
tools/song_prep.py       song or song reel -> audio/song.m4a, lyric frame sheets, beats
tools/check_stills.py    finds blank bands in generated stills, writes *_crop.png
tools/story_overlay.py   time tags, phone chat screens, letters, "Tum kya karoge? A/B" cards
tools/piper_voice.py     free offline Hindi voiceover with Piper (no ElevenLabs credits)
tools/short_captions.py  voice_lines.txt + shots.json -> cues.txt with 1-3-word captions
tools/blender_kit.py     free 3D pictures from code (pots, drops, cutaways, arrows), no credits
tools/pluck_music.py     small original music bed from code, no credits
.claude/skills/song-reel the full song -> lyric reel workflow
.claude/skills/fact-short topic -> 26-36 s fact/story short; TOPICS.md has 13 ready topics
research/zackdfilms/     measured breakdown of the Zack D. Films channel (Dec 2026)
openmontage -> ../OpenMontage   (symlink; run `claude` inside it for OpenMontage work)
setup.sh                 installs every skill + OpenMontage on a new computer
```

## New reel workflow

1. `cp -r templates projects/NN_name` (next free number), fill `SCRIPT.md`.
2. Characters first: one model sheet per character (turnaround + 4 expressions),
   then every shot uses the sheets as references so faces stay consistent.
   Generate with the ElevenLabs connector, `gemini-3-pro-image`, 1 generation
   each, one ElevenLabs flow per project.
3. Voices: `eleven_v4`, text in Devanagari with tags like `[amused]`;
   captions in Roman Hinglish.
4. Music: ElevenLabs `music` node, `eleven_music_v2_5`, `instrumental: true`,
   `duration_seconds` = reel length + 2.
5. Write `shots.json` + `cues.txt`, then `python3 tools/assemble_reel.py projects/NN_name/shots.json`.
6. Check the result with ffmpeg-skill `look.py` before showing it.

## Which skill for what

| Job | Use |
|---|---|
| Song / viral song reel -> lyric music video with the couple | **song-reel** (`.claude/skills/song-reel`, tools/song_prep.py, tools/check_stills.py) |
| Fact, true story, what-if or how-it-works short ("Zack D Films jaisa", "is topic pe short banao") | **fact-short** (`.claude/skills/fact-short`) |
| "Tum kya karoge?" second-person drama reel (hook, flashback, A/B choice, Part 2) | ElevenLabs stills, voice from ElevenLabs (07) or free Piper via tools/piper_voice.py (08), tools/story_overlay.py, then tools/assemble_reel.py |
| Stills + voice -> reel, cut/trim/captions/export | **ffmpeg-skill** (via tools/assemble_reel.py) |
| User's own talking-head video -> edited reel | **ghost-editor** (Mac Apple-silicon only) |
| Long video/podcast -> many shorts | **shorts** (`/shorts file.mp4`) |
| Topic -> narrated motion-graphics explainer | **anything2explainer** (personal use only) |
| Script -> full produced video, charts, Piper offline voice | **OpenMontage** (`cd openmontage && claude`) |

## Rules

- Make original stories and characters. A reference video sets the style and
  mood only; never recreate someone else's characters, story or branding.
- Credits cost real money. Approximate ElevenLabs costs: image ~315
  (gemini-3.1-flash-image, 9:16) to ~1,890 (gemini-3-pro-image),
  voice line ~10-50, music ~330, video clip (Kling 3 Pro) ~5,260. Check
  `account_get_usage` and ask the user before any video generation or a
  batch over ~10,000 credits.
- Never put API keys in files that get committed; `.env` stays git-ignored.
- The GitHub repo is public: never commit the user's photos, songs, or
  generated stills of their characters. Commit text files only for those.

## Free voice (Piper, offline)

`pip install piper-tts`, then `python3 -m piper.download_voices --download-dir ~/.piper/models hi_IN-pratham-medium`.
hi_IN-pratham-medium (male) was the clearest in a whisper test; rohan (male) and priyamvada (female) also work.
**Demos only:** the pratham model card says its dataset is CC BY-NC-SA 4.0 (non-commercial). For a monetised channel use ElevenLabs on a paid plan or the user's own voice.
edge-tts (anything2explainer) is blocked by this environment's network.

## Free 3D pictures (Blender, offline)

`python3 -m venv ~/.blender-venv && ~/.blender-venv/bin/pip install bpy` (about 1 GB; bpy 5.3 needs Python 3.13).
A project keeps its pictures in `scene.py`, built from `tools/blender_kit.py`; see `projects/11_matka_ka_raaz/scene.py`.
Moving 3D: `anim.py` with `kit.animate`, see `projects/14_magnetic_hill/anim.py` and `projects/11_matka_ka_raaz/anim.py`.
Always `--preview` first (six pictures in ~30 s), then the full size (~10 min on 4 CPU cores).

## Proven voices (ElevenLabs, Hindi)

| Role | Voice | voice_id |
|---|---|---|
| Comedy narrator | Anand Bhidu | 9nC1whdLrvjfHf0WgaUY |
| Old man | Sanjay - Mature Hindi Storyteller | PboFIQ6kckfADmG3UQYF |
| Angry / jealous man | Devrath - Irritated & Annoyed Guy | m5FhT9sHR5LhnjO9zFtk |
| Playful woman | Samayra - Flirty, Playful Radio Host | Ua4R1CJiAyEuel77KL9B |
| Drama / suspense narrator | Ayush M - Immersive, Dramatic Narrator | RksrIE201pKUKd36QYDn |
