---
name: fact-short
description: Make an original 26-36 second Hindi/Hinglish fact or story short (curiosity hook, one clear 3D subject, a "Lekin" turn, payoff in the last line, small plain captions) in the format measured on the Zack D. Films channel. Use when the user says "Zack D Films jaisa", "fact short", "fact video", "is topic pe short banao", "matka wali / Manjhi wali / chor wali video banao", "kaise kaam karta hai wali video", or names a topic, true story or what-if for a short. Songs go to song-reel; "Tum kya karoge?" A/B dramas keep their own workflow in CLAUDE.md.
---

# Fact short

Topic in, finished 9:16 short out. Reference build: `projects/11_matka_ka_raaz`
(26.6 s, 6 shots, 0 credits: Blender stills + Piper voice).
The numbers behind each rule: `research/zackdfilms/ANALYSIS.md`.
Talk to the user in simple Hinglish (Roman script).

Take the format only. Never use Zack's scripts, characters, logo, frames, name or thumbnails.

## 0. Topic

- The user named one: use it.
- They did not: offer 3 from `TOPICS.md`, each with its "lagega..., lekin..." line.
- Search `site:youtube.com zackdfilms <topic>`. If he already made it, find another angle or another topic.

## 1. Facts before the script

- Two independent sources for every claim and number; links go in `SCRIPT.md` under "Facts".
- Sources disagree: drop the number or say "kareeb". A number you worked out: write the sum down.
- No unsourced "sabse bada", "lakhon", "duniya ka pehla".
- Real people: documented public facts, no invented dialogue, a stylised 3D figure and not a realistic face.
- Fiction needs no sources, but it must be our own story, not a retold fable or film scene.

## 2. Script

Pick one formula:

| | Shape | Example from our projects |
|---|---|---|
| A. Explainer | "Agar tum X karo, toh lagega Y" -> "Lekin" -> 2-3 cause-effect steps -> number -> surprise | 11 matka |
| B. True story | person doing something, mid-scene -> "Asal mein" backstory -> "lekin" -> result -> the fact nobody expects | 12 Manjhi |
| C. Kya hoga agar | one huge number, then bigger at every step | |
| D. Kaise karein | short commands, a joke at the end | |
| E. Fiction | one place, 1-2 characters, the twist in the last line | 13 chor |

Rules:

- 5-6 lines, **85-95 Hindi words = 26-28 s** (measured with Piper at `--pace 1.0`). A story may go to ~110 words.
- Line 1 starts inside the scene. No "namaste", no "doston", no title card.
- "Lekin" lands in the first half, best about a third of the way in. (His shorts with an early "but": ×1.30 views; with a late one: no gain.)
- One number or comparison.
- The best fact is the LAST line, written so line 1 can follow it (the short loops).
- No subscribe / like / follow / comment line. No closing question.
- Words a class 7 student uses: "paani ud jaata hai", not "vaashpikaran".
- Title: 4-8 words, one emoji at the end, no hashtag. "Raaz", "asli wajah", "trick" beat a flat "X Kaise Kaam Karta Hai".

Show the user the script in chat. Wait for a yes only if the next step spends credits.

## 3. Project + voice

```bash
cd ~/reel   # or wherever this repo is
N=$(printf "%02d" $(( $(ls -d projects/[0-9]* | wc -l) + 1 )))
mkdir -p projects/${N}_name && cd projects/${N}_name
printf 'characters/\nimages/\naudio/\nclips/\nbuild/\nfinal/\n' > .gitignore
```

`voice_lines.txt`, one row per line, same words in both columns, numbers written as words:

```
01|अगर तुम गर्मी में मटके का पानी पियो, तो लगेगा कि मिट्टी ही ठंडी होती है।|Agar tum garmi mein matke ka paani piyo, toh lagega ki mitti hi thandi hoti hai.
```

- Free, **demos only** (non-commercial dataset, not for a monetised channel): `python3 ../../tools/piper_voice.py voice_lines.txt audio --pace 1.0 --pause 0.2`
- ElevenLabs: `eleven_v4`, one file per line named `audio/01_narr.mp3`. Check `account_get_usage` first.
  Keep one narrator for all fact shorts so people know the channel by its voice.

## 4. Pictures: one per line

What the format needs:

- One subject, large, in the upper two thirds. Captions sit at ~75% height, the bottom 22% is app buttons.
- Plain strong background. Cut the thing open, or go very close. Blue arrows = water / air, red = heat / danger.
- No text in the picture except a short label ("1 L").
- An explainer stays in one place; a story uses 3-4 places. The last picture is close to the first.
- Our own colours: Jodhpur blue, terracotta, rani pink, haldi yellow.

Three ways, cheapest first:

1. **Blender by code, 0 credits.** Best for objects, machines, cross-sections. Not for faces.
   `tools/blender_kit.py` has the parts (lathe, drops, arrows, studio, camera);
   `projects/11_matka_ka_raaz/scene.py` shows how to use them.
   **Make it move**: YouTube does not pay for slideshow-like videos. Write `anim.py` with `kit.animate`
   (reference: `projects/14_magnetic_hill/anim.py`), `--preview` first, then the full render in the background.
   Every shot needs one visible action, and the "Lekin" gets the biggest one.
2. **ElevenLabs stills**, `gemini-3.1-flash-image`, ~315 credits each. For people and places. Prompt start:
   `Vertical 9:16 semi-realistic 3D animated film still, full-bleed. One clear subject in the upper two thirds: <subject and action>. <cutaway or macro>. Plain <colour> background, bright soft key light, no text, no logo, no watermark.`
   Characters: one model sheet first, as in CLAUDE.md.
3. **Moving clips** the user exports from Google Flow, or Kling (~5,260 credits each, ask first).
   Put them in `clips/` and use `"video"` shots. Closest to the real format, because the pictures move.

## 5. Build

`shots.json`: duration = voice length + 0.12 s, `"caption_style": "plain"`, `"caption_size": 17`.
Copy `projects/11_matka_ka_raaz/shots.json`. For a clip:
`{"video": "clips/01.mp4", "start": 0, "duration": 4.5, "voice": "audio/01_narr.mp3"}`

```bash
python3 ../../tools/short_captions.py voice_lines.txt shots.json   # writes cues.txt, 1-3 words each
python3 ../../tools/assemble_reel.py shots.json
S=~/.claude/skills/ffmpeg-skill/scripts
python3 $S/look.py final/*.mp4 --tiles 6x2 --width 1800 --safe reels
```

Read the look sheet: captions readable and not over the subject, no blank bands, first frame already has the subject.
Music: `python3 ../../tools/pluck_music.py SECONDS audio/music.wav --seed N`, `"music": "audio/music.wav"`, volume -24. The reel also works with voice alone.

## 6. Deliver

- Send `final/*.mp4` with SendUserFile, plus the title with its emoji. Say what it cost and which facts are "kareeb".
- Realistic AI pictures or video: tell the user to switch on YouTube's
  [AI disclosure](https://support.google.com/youtube/answer/14328491) when uploading. Clearly unreal 3D does not need it.
- Do not mass-produce. YouTube does not pay for repetitive, templated content
  ([policy](https://support.google.com/youtube/answer/1311392)): every short gets its own topic, script and pictures.
- Commit text files only. The repo is public.
