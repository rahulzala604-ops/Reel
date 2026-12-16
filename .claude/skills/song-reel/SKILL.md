---
name: song-reel
description: Turn a song (an mp3/m4a, or a reel/video that has the song in it) into a 9:16 lyric music-video reel with the user's recurring 3D-cartoon couple, timed lyric captions and Ken Burns motion. Use when the user sends a song or a viral song reel and says "is gaane pe video banao", "aisi video bana do", "song reel", "lyric video", or "same as Baagan Vichon".
---

# Song reel

Song in, finished 9:16 lyric reel out. Reference build: `projects/03_baagan_vichon`
(39.5 s, 13 stills, ~4.4k credits, about 15 minutes end to end).
Talk to the user in simple Hinglish (Roman script).

## 0. Inputs

- The song: a file the user uploaded (video or audio). Never download a song
  from the internet yourself; if there is no file, ask the user to upload one.
- Which part: default the first 30-45 s, or the hook if the user names a time.
- Characters: default is the couple below. If the user sends new character
  images, keep them local in `projects/NN_name/characters/` (git-ignored).

## 1. New project + song prep

```bash
cd ~/reel   # or wherever this repo is
N=$(printf "%02d" $(( $(ls -d projects/[0-9]* | wc -l) + 1 )))
mkdir -p projects/${N}_songname && cd projects/${N}_songname
printf 'characters/\nimages/\naudio/\nsong_frames/\n' > .gitignore
python3 ../../tools/song_prep.py /path/to/upload.mp4 . --start 0 --length 40
```

This writes `audio/song.m4a` (cut + fades), `beats.txt`, and for video input
`song_frames/sheet_NN.png` + `song_frames/band_NN.png` (frames every 0.5 s
with timecodes; `band_` shows the bottom strip large, where lyrics usually are).

### Song shorter than the reel the user wants
Loop it on beats instead of saying no. Find where the sound really ends (RMS per
0.5 s) and the beat grid (`beats.txt`), then play phrase-long segments that start
and end on beats, joined with 50 ms `acrossfade`, last segment ending on the
song's own ending, plus a ~1.2 s fade-out. Shift the lyric cues per segment.
Reference: `projects/05_song_reel/SCRIPT.md` (19.5 s clip -> 41.3 s reel).

## 2. Lyrics -> cues.txt

In this order of preference:
1. The user typed the lyrics: time them with the band sheets or by listening
   points from `--whisper`.
2. The video has on-screen lyrics: Read every `band_NN.png` (and `sheet_NN.png`
   if lyrics sit elsewhere) and write each line with its start/end time.
3. Nothing on screen: run `song_prep.py ... --whisper --language hi` and use
   `cues_draft.txt` for timing only. Whisper's words on sung music are mostly
   wrong; ask the user for the lyrics rather than guessing.

Format (ffmpeg-skill cues), Roman script, 1-4 words per line:
```
00:00:00.000 --> 00:00:02.000 Baagan Vichon
00:00:02.000 --> 00:00:03.000 Mai Te Tode
```

## 3. Story + shot list

Write `SCRIPT.md`: one shot per lyric phrase, 2-4.5 s each, durations that add
up exactly to the song length. Cut on lyric changes (or on `beats.txt` times).
Make the pictures follow the words (rose -> "gulab", stars -> "tareyan").
Mix wide, two-shot and close-up; end on a wide, calm shot.

## 4. Stills (ElevenLabs connector)

- One flow per project: `creative_create_flow`.
- Put the character sheet on it: `creative_add_flow_asset_node` with
  `modality: "image"` and `generation_id: "mUwDwmg0g8QE7f5gfXtQ"` (couple sheet,
  `projects/03_baagan_vichon/images/00_character_sheet_text_only.png`).
- Each shot: `creative_generate_image`, `model_id: "gemini-3.1-flash-image"`,
  `model_parameters: {"aspect_ratio": "9:16"}`, `generations_count: 1`,
  `connect_from: [<sheet node>]`. ~315 credits each (gemini-3-pro-image is ~1,890).
- Prompt pattern:
  `Full-bleed vertical 9:16 movie frame, the scene fills the entire image edge to edge with no borders, no inset panel, no blank areas. Scene: <action, place, light, shot size>. Use the attached character sheet: keep both faces, hairstyles and outfits exactly the same. <character lines>. Style: high-quality 3D Pixar-like animated movie still, soft cinematic lighting, <mood>, no text, no logos, no watermark.`
- Never write "keep the bottom third simple / space for captions": the model
  answers with an empty band.
- Start all shots at once, then poll `creative_get_flow_run_status` with all
  session_ids. Download each `download_url` exactly as given (the signature
  covers the whole query string) into `images/NN_name.png`.
- Check credits with `account_get_usage` first; ask the user before any batch
  over ~10,000 credits or any video (Kling) generation.

### The couple (default characters)
- Man: young Indian man, round friendly face, big brown eyes, neat short black
  hair, short trimmed beard, rust-brown shirt with rolled sleeves, cream
  trousers, silver watch, brown loafers (no brand logos).
- Woman: young Indian woman, soft round face, big brown eyes, long wavy black
  hair, NO bindi, small silver jhumka earrings, maroon kurta with cream floral
  print, matching maroon dupatta, delicate necklace.
Outfits may change per song if the user asks; keep the face lines the same.

## 5. Check the stills

```bash
python3 ../../tools/check_stills.py images
```
Writes `NAME_crop.png` for stills with blank bands. Look at the crops: if a
person is cut off, regenerate that one shot (one more ~315 credits) instead.
A flat dark hill or sky at an edge can be flagged too: if the "band" is real
picture, delete the crop and keep the original.
Also look at a contact sheet of all stills for wrong faces, extra people, text.

## 6. Build

`shots.json` (use `song`, not `music`, so the song is the only audio):
```json
{
  "output": "final/Song_Name_reel.mp4",
  "size": [1080, 1920],
  "cues": "cues.txt",
  "song": "audio/song.m4a",
  "caption_size": 22,
  "shots": [
    {"image": "images/01_x.png", "duration": 3.0, "zoom": "in", "zoom_amount": 1.12},
    {"image": "images/02_x.png", "duration": 3.0, "zoom": "out", "zoom_amount": 1.15, "pan": "up"}
  ]
}
```
Vary zoom in/out and pan (up/left/right); 1.10-1.20 zoom.
```bash
python3 ../../tools/assemble_reel.py shots.json      # ~3 min for 40 s
S=~/.claude/skills/ffmpeg-skill/scripts
python3 $S/check.py final/*.mp4 --platform reels      # expect all PASS (subtitle WARN is fine)
python3 $S/look.py final/*.mp4 --tiles 7x2 --width 1800 --safe reels
```
Read the look sheet: captions readable, not over a face, inside the safe zone.

## 7. Deliver

- Send `final/*.mp4` with SendUserFile (display render).
- Tell the user: scenes, credits spent, what was approximate (face likeness).
- Commit only text files (SCRIPT.md, shots.json, cues.txt, .gitignore). The
  repo is public: never push the song, the user's photos or the stills.
- Offer: a 16:9 version (`"size": [1920, 1080]` + 16:9 stills), or animating
  one shot with Kling (~5,260 credits, ask first).
