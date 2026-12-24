#!/bin/sh
# Rebuild the reel: timeline + mix, frames, final mp4. Voices must be in audio/NN.wav (from voice_lines.txt).
cd "$(dirname "$0")" && mkdir -p build final && python3 anim/audio.py && node anim/render.js video &&
ffmpeg -v error -y -f concat -i build/list.txt -i build/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 -shortest -movflags +faststart final/life_in_uk_sawaal_jawab.mp4
