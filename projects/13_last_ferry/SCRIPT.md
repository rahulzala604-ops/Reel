# 13 The Last Ferry: 12 second C++ film

1080x1920, 24 fps, 288 frames, synthesised stereo sound. No assets, no credits.
Look adapted from C++ 3D Styles #503 "Wet streets at night" (MIT, https://github.com/petergpt/cpp-3d-styles).

| Time | Picture | Sound |
|---|---|---|
| 0.0-3.8 | Ferry TARINI leaves; its lights shrink in the puddle | diesel, wash, drizzle, all receding |
| 3.85-5.55 | Front wheel rolls in from the left, brakes, stops | tyre on wet concrete, freewheel ticks, brake |
| 5.55-8.6 | Hold. Fog has taken the ferry. Mudguard drips | three drips, harbour water |
| 8.7 | nothing yet | horn from inside the fog |
| 9.3-10.0 | Windows glow again through the spokes | engine returns |
| 10.05-12 | Searchlight: a broken gold column runs through the wheel | relay clunk, second horn |

## Edit
- `src/story.hpp`: every timing and position. Change this first (`sound.py` mirrors the numbers).
- `src/ferry.hpp`, `src/bicycle.hpp`, `src/pier.hpp`: models. `src/water.hpp`: ripples. `src/rain.hpp`: rain, spray, drips.
- `src/main.cpp`: puddle shape (`surface`), reflection (`ground`), fog (`air`), focus and print (`print`).
- `./build.sh look 0 126 286` renders stills; `./build.sh` renders the film. Run `python3 sound.py` after changing sound.

Needs clang++ (C++20), FFmpeg, ImageMagick, Python 3 with numpy and scipy.
