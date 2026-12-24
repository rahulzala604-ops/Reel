# UK driving test in 3D: road signs and signals (English, 7 parts)

1080x1920, 8 signs per part, 3 seconds to guess each, 0 credits. Own questions, not the DVSA question bank.
All questions, options, answers and spoken lines are in `episodes.py`.

## Sources (gov.uk, read 24 Dec 2026)
- Sign artwork and the meaning of each sign number (image details spreadsheet): https://www.gov.uk/guidance/traffic-sign-images
  Free to reproduce if accurate and not misleading; must say the images are Crown copyright (on screen and in the post).
- Know Your Traffic Signs: https://www.gov.uk/government/publications/know-your-traffic-signs
- `signs/NNN.png` are the official images with only the white background removed.
- The extra tip after each meaning: Know Your Traffic Signs, and Highway Code rules 124, 126, 163, 165-167, 171, 172, 182,
  188, 195, 207, 214, 215, 293-299: https://www.gov.uk/guidance/the-highway-code
- Voice: "C" (woman, news presenter), designed with VoiceStudio: `design` prompt "A British woman in her forties, news presenter,
  professional, crisp articulate voice, neutral British accent, informative tone, medium pace, studio recording", seed 13, STEPS=16.
- Part 5 (lights and police): https://www.gov.uk/guidance/the-highway-code/light-signals-controlling-traffic and
  https://www.gov.uk/guidance/the-highway-code/signals-by-authorised-persons, rules 105, 175, 176, 196, 293.
  The lights and the officer are our own 3D models (`props.js`), posed like the pictures there.
- Part 6 (road markings, drawn in `marks.js`): https://www.gov.uk/guidance/the-highway-code/road-markings, rules 127-130, 172,
  174, 191, 238. Lines are a little wider than real so they read on a phone.
- Part 7 (motorway and direction signs): Know Your Traffic Signs, and Highway Code rules 253, 258, 274:
  https://www.gov.uk/guidance/the-highway-code/motorways-253-to-273

## Build
`npm i three esbuild`; `python3 episodes.py` writes `script_en.json`; voice lines with tools/voicestudio_take.py (`VOICE_LANG=en`);
`python3 words.py large-v3-turbo script_en.json audio/en en`; then `bash build.sh 1 2 3 4 5 6 7`.
