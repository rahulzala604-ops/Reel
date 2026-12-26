#!/bin/bash
# render each 3D shot in its own folder, 3 at a time (longest first)
cd "$(dirname "$0")/.."; R=~/.claude/skills/make-3d-video/studio/render.js
one(){ d=build/r3_$1; mkdir -p $d/out/shots; cp build/d3/shots.js $d/; for j in 0 1 2 3 4 5 6 7; do [ $j = $1 ] || [ -s $d/out/shots/shot00$j.mp4 ] || touch $d/out/shots/shot00$j.mp4; done; node "$R" $d --shots $1 --size 1920x1080 > $d/log.txt 2>&1; }
export -f one; export R
printf '%s\n' ${@:-5 4 1 0 2 3 6 7} | xargs -P3 -I{} bash -c 'one {}'
for i in 0 1 2 3 4 5 6 7; do ffprobe -v error -show_entries stream=width,nb_frames,r_frame_rate -of csv=p=0 build/r3_$i/out/shots/shot00$i.mp4; done
