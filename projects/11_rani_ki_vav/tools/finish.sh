#!/bin/bash
# joins build/seg/*.mp4 with build/mix.wav -> output/final.mp4
set -e; cd "$(dirname "$0")/.."; mkdir -p output previews
for f in build/seg/*.mp4; do echo "file 'seg/$(basename $f)'"; done > build/list.txt
ffmpeg -v error -y -f concat -safe 0 -i build/list.txt -i build/mix.wav -map 0:v -map 1:a -c:v copy -af volume=-2dB -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t "$(python3 -c "import json;print(json.load(open('voice/timestamps.json'))['duration'])")" output/final.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration,nb_frames -of compact output/final.mp4; ls -la output/final.mp4
