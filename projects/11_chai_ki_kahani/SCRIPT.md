# 11 — Chai Ki Asli Kahani (Hindi history explainer, free version)

Asked: the story from a reference reel (an English cartoon about how chai became an Indian
"tradition") retold in Hindi. Only the historical facts are reused; the script, characters,
visuals, music and ending are our own. The reference's book advert is not included.
Length 87.4 s. **0 ElevenLabs credits** (the account was out of credits until 15 Jan 2027).

## How it is made (all free, offline)
- Voices: Piper (`tools/piper_voice.py`). Narrator hi_IN-pratham-medium (pace 1.05);
  Rohan hi_IN-rohan-medium (pace 1.0); Kaka hi_IN-pratham-medium pace 1.15, `--pitch -3`.
  Lines: voice_narrator.txt, voice_rohan.txt, voice_kaka.txt.
- Pictures: `make_scenes.py` draws 18 stills with Noto emoji (`tools/emoji_art.py`) + PIL:
  present day = night chai tapri in colour with speech bubbles; 1930s flashback = sepia film.
- Music: `make_music.py` synthesises an original tanpura-style drone (audio/music.mp3).
- Captions: silencedetect, then re-timed with faster-whisper word timestamps.

Rebuild:
```
python3 tools/piper_voice.py projects/11_chai_ki_kahani/voice_narrator.txt projects/11_chai_ki_kahani/audio --pace 1.05
python3 tools/piper_voice.py projects/11_chai_ki_kahani/voice_rohan.txt projects/11_chai_ki_kahani/audio --voice hi_IN-rohan-medium --pace 1.0
python3 tools/piper_voice.py projects/11_chai_ki_kahani/voice_kaka.txt projects/11_chai_ki_kahani/audio --pace 1.15 --pitch -3
python3 projects/11_chai_ki_kahani/make_scenes.py
python3 projects/11_chai_ki_kahani/make_music.py 92
python3 tools/assemble_reel.py projects/11_chai_ki_kahani/shots.json
```

## Script (captions)
| # | Who | Line |
|---|---|---|
| 1 | Narrator | Jo chai tum roz peete ho... kabhi angrezon ka ek business plan thi. |
| 2 | Rohan | Kaka, ek cutting. |
| 3 | Kaka | Chai nahi beta, parampara hai! Mere dadaji bhi yahi pilaate the. |
| 4 | Rohan | Parampara? Kab se? |
| 5 | N | Saal 1930. Calcutta. |
| 6 | N | Lagbhag sau saal se, angrez Hindustaniyon se chai ugwa rahe the. Din bhar ki mehnat... aur kuch paise mazdoori. |
| 7 | N | Zyaadatar fasal jahazon mein bhar kar England jaati thi. Chai Hindustani ugaate the... par peete nahi the. |
| 8 | N | Phir aayi mahamandi. Daam gir gaye... aur godaam bina biki chai se bhar gaye. |
| 9 | N | Karodon ka nuksaan saamne tha. Tab unki nazar padi naye grahakon par... khud Hindustaniyon par. |
| 10 | N | Chai par lage tax ke paise se ek bada prachaar shuru hua. Railway stations par muft chai pilaayi gayi. |
| 11 | N | Chai banane wali gaadiyan, gaon-gaon ghoomne lagi. |
| 12 | N | Phir aaye ek paise ke chhote packet... aur poster. Chai se taakat, chai se sehat. |
| 13 | N | Jab desh azaadi ke liye lad raha tha... prachaar ne chai ko bana diya, sabko jodne wali cheez. |
| 14 | N | Gandhiji ne apni kitaab mein chai ko sehat ke liye nuksaandeh bataya... par der ho chuki thi. |
| 15 | N | Aaj Bharat apni ugaayi chai ka lagbhag 80%, khud pee jaata hai. |
| 16 | Rohan | Matlab ye parampara... ek advertisement thi? |
| 17 | Kaka | Shuruaat unki thi beta... par adrak, elaichi, aur ye tapri... sab hamara hai. |
| 18 | N | Tum din mein kitni chai peete ho? Comment mein batao... aur aisi kahaniyon ke liye follow karo. |

## Sources (facts checked)
- ThePrint excerpt on the Indian Tea Market Expansion Board campaign (railways, free cups):
  https://theprint.in/pageturner/excerpt/how-british-used-indian-railways-free-cups-women-to-make-indians-tea-drinkers/711106
- Stir, "How tea became chai": https://stir-tea-coffee.com/features/how-tea-became-chai/
- Tea Board of India consumption study (~80% of production drunk at home):
  https://www.teaboard.gov.in/pdf/Executive_Summary_Tea_Consumption_20062018_pdf5940.pdf
- Gandhi, Key to Health, ch. 6 (tea, coffee, cocoa): https://mkgandhi.org/health/keytohealth/06teacocoacoffee.php

## Licences
Emoji artwork: Google Noto Emoji (Apache-2.0) via the MIT-licensed npm sprite @svgmoji/noto.
Music: synthesised here, no samples.

## 3D version (cinematic-3d-film skill)

`final/Chai_Ki_Asli_Kahani_3D.mp4`: the same voices, music and captions, with every shot rebuilt as a
real-time 3D film in Three.js (one HTML file, no models or images from outside, seeded and driven by film
time so each render is identical). Still 0 ElevenLabs credits.

- 12 sets made in code (`film3d/src/`): Kaka's night tapri (colour), Calcutta 1930, tea-garden hills,
  port with steamship, godown with falling price chart, company office, Howrah station with the
  free-tea stall, chai van in the villages, kirana shop with 1-paisa packets and poster, a gathering
  around a chai cauldron, Gandhiji's desk (charkha, spectacles, *Key to Health*), and "80%" today.
- Look: PBR materials with canvas-made textures, shadows, HDR bulb/fire light with bloom, steam and
  smoke particles, light shafts, ACES tone mapping, split-tone grade; flashbacks get a sepia
  old-film pass (flicker, scratches, dust, grain).
- Characters' mouths move with the loudness of their Piper line (`film3d/prep_data.py`).
- Render: `cd film3d && npm i && node build.mjs && node render.js video film_silent.mp4 1080 1920 30`
  (headless Chromium, ~1.5 s a frame on 4 CPU cores with SwiftShader), then
  `python3 tools/assemble_reel.py projects/11_chai_ki_kahani/shots_3d.json`.
- `film3d/film.html` also plays in a browser with Play / Record (MediaRecorder) and Low / High quality.

Caption fix (Dec 2026): "Kaka, ek cutting." and "Chai nahi beta, parampara hai!" were re-timed; the
second line had shown 1.2 s early, during Rohan's shot.
