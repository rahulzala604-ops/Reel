# 11 — Juice Ka Jhol (0 credits)

63 s, original characters, 100% free: Piper voices, code-drawn animation, numpy music.
Topic (how orange juice was marketed) came from a reference reel; script, characters and art are our own.

Characters: **Gappu** (innocent elephant, red gamcha), **Kaalu** (sly crow, round glasses, tea stall owner).

## Build (from this folder)
1. Voices: `python3 -m piper.download_voices --download-dir ~/.piper/models hi_IN-pratham-medium hi_IN-rohan-medium`
2. Fonts: `npm pack @fontsource/bangers @fontsource/anton`, save the latin-400 woff2 files as `build/fonts/bangers.woff2` and `anton.woff2`
3. `mkdir -p build/raw audio final && python3 make_voices.py && python3 make_audio.py`
4. `node render.js` (about 75 s; `node render.js 2.5 30` makes stills only)
5. `ffmpeg -i build/video.mp4 -i build/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart final/juice_ka_jhol.mp4`

Text and captions: `voice_lines.txt`. Pictures: `scenes.js`, one entry per line.

## Facts
- "Drink an Orange", 1916, Lasker's agency: https://en.wikipedia.org/wiki/Sunkist_Growers,_Incorporated , https://en.wikipedia.org/wiki/Albert_Lasker
- War ended before the Army got its juice: https://time.com/4922457/wwii-orange-juice-history/
- Sugar per 8 oz, approx. (sources vary): https://biologyinsights.com/how-much-sugar-is-in-orange-juice-per-serving/
