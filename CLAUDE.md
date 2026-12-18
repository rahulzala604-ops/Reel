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
.claude/skills/song-reel the full song -> lyric reel workflow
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
| "Tum kya karoge?" second-person drama reel (hook, flashback, A/B choice, Part 2) | ElevenLabs stills, voice from ElevenLabs (07) or free Piper via tools/piper_voice.py (08), tools/story_overlay.py, then tools/assemble_reel.py |
| Stills + voice -> reel, cut/trim/captions/export | **ffmpeg-skill** (via tools/assemble_reel.py) |
| User's own talking-head video -> edited reel | **ghost-editor** (Mac Apple-silicon only) |
| Long video/podcast -> many shorts | **shorts** (`/shorts file.mp4`) |
| Topic -> narrated motion-graphics explainer | **anything2explainer** (personal use only) |
| Script -> full produced video, charts, Piper offline voice | **OpenMontage** (`cd openmontage && claude`) |
| HTML/CSS motion graphics, kinetic type, title cards, 450 ready blocks | **hyperframes** (+ hyperframes-cli, hyperframes-registry, media-use) |
| React code video, animated captions, map routes | **remotion-best-practices** (routes to remotion-create/render/captions/maps) |
| Silence cut, speed ramps, zoom, transitions on footage | **auto-editor** skills |
| Vox-style explainer, 3D captions, painted/handwritten animation | vox-explainer, camera-3d-captions, p5-paint-animation |
| Transcribe / word timings for captions | whisper / whisperx (CPU works, slow), auto-editor-transcribe |
| Scene cuts in a reference video, background removal, download own video | scenedetect, rembg, yt-dlp |

## Rules

- Make original stories and characters. A reference video sets the style and
  mood only; never recreate someone else's characters, story or branding.
- ElevenLabs: ask the user before EVERY use (image, voice, music, sound, video,
  even one line or one image), with the plan and the credit estimate, and wait
  for a yes. Without a yes, use free tools only (Piper/Kokoro voice, local tools).
- Credits cost real money. Approximate ElevenLabs costs: image ~315
  (gemini-3.1-flash-image, 9:16; ~630 with one reference image, ~839 with two) to ~1,890 (gemini-3-pro-image),
  voice line ~10-50, music ~330, video clip (Kling 3 Pro) ~5,260. Check
  `account_get_usage` and ask the user before any video generation or a
  batch over ~10,000 credits.
- Never put API keys in files that get committed; `.env` stays git-ignored.
- The GitHub repo is public: never commit the user's photos, songs, or
  generated stills of their characters. Commit text files only for those.

## Free voice (Piper, offline)

`pip install piper-tts`, then `python3 -m piper.download_voices --download-dir ~/.piper/models hi_IN-pratham-medium`.
hi_IN-pratham-medium (male) was the clearest in a whisper test; rohan (male) and priyamvada (female) also work.
edge-tts (anything2explainer) is blocked by this environment's network.

Kokoro (free, offline, Hindi): `~/.venvs/kokoro/bin/python`, `KPipeline(lang_code='h')`,
voices `hf_alpha`, `hf_beta` (female), `hm_omega`, `hm_psi` (male); 24 kHz output.
WhisperX for Hindi word timings: `whisperx a.wav --model small --language hi --compute_type int8 --device cpu`
(set `PYANNOTE_METRICS_ENABLED=0`; needs NLTK `punkt_tab`).

## Proven voices (ElevenLabs, Hindi)

| Role | Voice | voice_id |
|---|---|---|
| Comedy narrator | Anand Bhidu | 9nC1whdLrvjfHf0WgaUY |
| Old man | Sanjay - Mature Hindi Storyteller | PboFIQ6kckfADmG3UQYF |
| Angry / jealous man | Devrath - Irritated & Annoyed Guy | m5FhT9sHR5LhnjO9zFtk |
| Playful woman | Samayra - Flirty, Playful Radio Host | Ua4R1CJiAyEuel77KL9B |
| Drama / suspense narrator | Ayush M - Immersive, Dramatic Narrator | RksrIE201pKUKd36QYDn |
