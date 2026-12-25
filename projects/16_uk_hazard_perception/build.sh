#!/usr/bin/env bash
# Voice lines in audio/en + words.json -> final/UK_Hazard_Perception_English.mp4
set -euo pipefail; cd "$(dirname "$0")"; mkdir -p build final; O=final/UK_Hazard_Perception_English.mp4
NODE_PATH=$PWD/node_modules node_modules/.bin/esbuild scene.js --bundle --outfile=bundle.js --log-level=error
python3 soundtrack.py >/dev/null
python3 soundtrack.py "$(node render.js info | python3 -c 'import json,sys;d=json.load(sys.stdin);assert d["col"]["n"]==0;print(json.dumps(d["signals"]))')"
N=$(python3 -c 'import json;print(int(json.load(open("timing.json"))["duration"]*30))'); M=$((N/2))
node render.js video 0 $M build/a.mp4 > build/a.log 2>&1 & node render.js video $M $N build/b.mp4 > build/b.log 2>&1 & wait
printf "file a.mp4\nfile b.mp4\n" > build/l.txt
ffmpeg -y -v error -f concat -i build/l.txt -i audio/mix.wav -vf "scale=in_color_matrix=bt601:in_range=tv:out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset veryfast -crf 17 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -af loudnorm=I=-14:TP=-1.5,aresample=48000 -c:a aac -aac_coder fast -b:a 320k -shortest -movflags +faststart $O
echo "frames wanted $N, got $(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $O)"
