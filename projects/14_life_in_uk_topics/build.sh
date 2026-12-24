#!/bin/sh
# sh build.sh TOPIC   (TOPIC = a file name in topics/ without .json)
cd "$(dirname "$0")" && { [ -n "$KEEP_AUDIO" ] || python3 anim/audio.py "$1"; } && node anim/render.js "$1" video && mkdir -p final &&
ffmpeg -v error -y -f concat -i "build/$1/list.txt" -i "build/$1/mix.wav" -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 -shortest -movflags +faststart "final/life_in_uk_$1.mp4" && echo "final/life_in_uk_$1.mp4"
