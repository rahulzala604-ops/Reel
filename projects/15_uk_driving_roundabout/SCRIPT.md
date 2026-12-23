# UK driving test in 3D, demo: roundabout par right jaana

47.7 s, 1080x1920, 30 fps. Original 3D scene (Three.js), Hindi voice (VoiceStudio, VoxCPM2), 0 credits.

## Facts (gov.uk, 23 Dec 2026 ko padhe)
- Lane, signal, left signal kab: Highway Code Rule 186. Right wale ko priority: Rule 185.
  https://www.gov.uk/guidance/the-highway-code/using-the-road-159-to-203
- Rule 186 "unless signs or markings indicate otherwise" kehta hai, isliye woh line screen par hai.
- Theory pass mark 43/50 aur hazard perception 44/75: https://www.gov.uk/theory-test/pass-mark-and-result
- Practical: 15 tak driving faults, koi serious ya dangerous nahi: https://www.gov.uk/driving-test/driving-test-faults-result
- Quiz ka sawaal hamara apna hai, DVSA ke question bank se nahi.

## Build
    npm i three esbuild
    ../../../VoiceStudio/.venv/bin/python ../../tools/voicestudio_take.py say script.json ref.wav audio/lines
    python3 soundtrack.py                      # timing.json
    npx esbuild scene.js --bundle --outfile=bundle.js
    node render.js info                        # signal times + car collision check
    python3 soundtrack.py '<signals JSON>'     # audio/mix.wav
    mkdir -p build final && node render.js video 0 1431 build/v.mp4
    ffmpeg -i build/v.mp4 -i audio/mix.wav -c:v copy -af loudnorm=I=-14:TP=-1.5 -c:a aac -shortest final/reel.mp4

`words.py` checks the voice with Whisper. Caption times are `CUES` in soundtrack.py, caption text is `CAP` in scene.js.

## English edition
script_en.json, timing_en.json. Voice: `VOICE_LANG=en`, output `audio/en`. Then run the same steps with
`EDITION=en` (soundtrack.py, writes audio/mix_en.wav) and `TIMING=timing_en.json` (render.js, 1377 frames).
On-screen English is `TR` and `CAP` in scene.js.
