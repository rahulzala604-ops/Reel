#!/usr/bin/env bash
# bash build.sh N [N...] : voice lines in audio/en + words.json -> final/UK_Theory2_N.mp4 for each episode
set -euo pipefail; cd "$(dirname "$0")"; mkdir -p build final; [ -e node_modules ] || ln -s ../19_uk_theory_quiz/node_modules node_modules
NODE_PATH=$PWD/node_modules node_modules/.bin/esbuild main.js --bundle --outfile=bundle.js --log-level=error
for n in "$@"; do O=final/UK_Theory2_$n.mp4; python3 soundtrack.py "$n"; export TIMING=timing_$n.json
  node render.js info | python3 -c 'import json,sys;assert json.load(sys.stdin)["col"]["n"]==0'
  N=$(python3 -c "import json;print(int(json.load(open('$TIMING'))['duration']*30))"); M=$((N/2))
  node render.js video 0 $M build/a$n.mp4 > build/a$n.log 2>&1 & A=$!; node render.js video $M $N build/b$n.mp4 > build/b$n.log 2>&1 & B=$!; wait $A; wait $B
  printf "file a$n.mp4\nfile b$n.mp4\n" > build/l$n.txt
  ffmpeg -y -v error -f concat -i build/l$n.txt -i audio/mix_$n.wav -vf "scale=in_color_matrix=bt601:in_range=tv:out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset veryfast -crf 17 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -af loudnorm=I=-14:TP=-2,aresample=48000,volume=.8dB,alimiter=limit=.8:level=disabled:attack=1 -c:a aac -aac_coder fast -b:a 320k -shortest -movflags +faststart $O
  echo "$O frames wanted $N, got $(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $O)"
done
