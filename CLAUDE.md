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
| Topic -> narrated documentary with real archive photos (history, true crime) | **cinematic-film** (see below) |
| UK driving test lessons in 3D (theory + practical, English) | Practical test lessons: `projects/20_uk_practical_test` (12 lessons, a car that really steers; `bash build_wide.sh` = one long 16:9 video); long 16:9 theory video: `projects/21_uk_theory_long` (`bash build.sh`, 168 questions, layout in tools/drive3d/wide.js); Theory quizzes: `projects/19_uk_theory_quiz` (12 topics from data files, every question acted out), `projects/24_uk_theory_quiz_2` (30 more episodes with 240 questions the others do not have; `bash qa.sh N` = test pictures without voice), `projects/18_uk_safety_margins`, `projects/17_uk_road_signs` (7 videos) and `projects/22_uk_road_signs_2` (26 videos, 208 signs from the *Know Your Traffic Signs* book: signs in `signs/`, texts in episodes.py, `bash build.sh 1 2 3` can be stopped and continued); all 26 as one 16:9 video: `projects/25_uk_road_signs_long` (`bash build.sh`); video clip questions (11 videos, one silent clip + 3 questions each): `projects/23_uk_video_clip_questions`; hazard clips: `projects/16_uk_hazard_perception` (tools/drive3d/kit.js, `bash build.sh`), VoiceStudio voice with `VOICE_LANG=en` (many lines: tools/voicestudio_batch.py); check every rule on www.gov.uk first |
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
- Sound of a finished video: `-c:a aac -aac_coder fast -b:a 320k`. ffmpeg's default AAC
  coder put short clicks into the voice (found in 22 finished videos).
- Never put API keys in files that get committed; `.env` stays git-ignored.
- The GitHub repo is public: never commit the user's photos, songs, or
  generated stills of their characters. Commit text files only for those.

## Free voice (Piper, offline)

`pip install piper-tts`, then `python3 -m piper.download_voices --download-dir ~/.piper/models hi_IN-pratham-medium`.
hi_IN-pratham-medium (male) was the clearest in a whisper test; rohan (male) and priyamvada (female) also work.
edge-tts (anything2explainer) is blocked by this environment's network.

## VoiceStudio voice (https://github.com/debpalash/VoiceStudio, free, offline)

- Better than Piper: 48 kHz, voice designed from a text description. Script: `tools/voicestudio_take.py` (usage in its docstring; setup.sh installs VoiceStudio).
- Use the VoxCPM2 engine (Apache-2.0, Hindi). The default OmniVoice weights are CC-BY-NC, so not for earning reels.
- Slow without a GPU: about 4-13 s per second of voice, depending on the machine, ~5 GB download, ~11 GB RAM. Run it in the background.
- Let it run alone: with a render or Whisper at the same time it was up to 40 times slower (`kill -STOP` / `-CONT` pauses it).
- One designed voice as reference keeps every line the same speaker. Check pitch: a deep male voice is 90-120 Hz.
- For cinematic-film, copy the lines to `audio/lines/segNN.wav` and run `build_narration.py`; skip `split_takes.py`.

## cinematic-film (https://github.com/Moh4696/cinematic-skill, MIT)

- `setup.sh` installs the skill with our fixes (Wikimedia 429 errors, and word timing for Devanagari text).
  Installed another way, for example in a new cloud session? Apply them first:
  `patch -N -p1 -d ~/.claude/skills/cinematic-film < tools/cinematic-film-fixes.patch`
- Free Hindi voice: `tts_say.py --cmd "python3 piper_take.py {txt} {out}"` (script in `projects/14_kushti_history`).
- Run `prep_assets.py` before `render.py`, even with no photos. Without it the render hangs silently.
- `make_map.py` sources: cdn.jsdelivr.net is blocked here. `npm pack us-atlas@3 world-atlas@2`,
  unpack them, and put the local JSON path in `map.json`.
- The shipped layouts are 16:9. For a reel render `--size 1080x1920` and lay the scene out for 9:16.
- Stop for the user's OK after the beat table, the look and the 30 second draft.

## Proven voices (ElevenLabs, Hindi)

| Role | Voice | voice_id |
|---|---|---|
| Comedy narrator | Anand Bhidu | 9nC1whdLrvjfHf0WgaUY |
| Old man | Sanjay - Mature Hindi Storyteller | PboFIQ6kckfADmG3UQYF |
| Angry / jealous man | Devrath - Irritated & Annoyed Guy | m5FhT9sHR5LhnjO9zFtk |
| Playful woman | Samayra - Flirty, Playful Radio Host | Ua4R1CJiAyEuel77KL9B |
| Drama / suspense narrator | Ayush M - Immersive, Dramatic Narrator | RksrIE201pKUKd36QYDn |
