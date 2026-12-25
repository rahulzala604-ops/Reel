#!/usr/bin/env bash
# bash build.sh : the 21 theory quizzes as one 16:9 video. Parts already in build/ are kept, so it can be stopped and restarted.
# Needs the voice lines of projects 17, 18, 19 and, here, script_en.json recorded with tools/voicestudio_batch.py + python3 words.py.
set -euo pipefail; cd "$(dirname "$0")"; export B=$PWD/build; mkdir -p "$B" final; O=final/UK_Theory_Full_16x9.mp4; python3 parts.py
for p in 17_uk_road_signs 18_uk_safety_margins 19_uk_theory_quiz; do (cd ../$p; NODE_PATH=$PWD/node_modules node_modules/.bin/esbuild scene.js --bundle --outfile=build/wide.js --log-level=error); done
part() { local i=$1 p=$2 n=$3 V=$B/v$1.mp4 A G; cd ../$p; export TIMING=timing_w$n.json BUNDLE=build/wide.js; python3 soundtrack.py "$n" --wide > /dev/null; [ -s "$V" ] && return 0
  A=$(python3 -c "import json;print(int(json.load(open('$TIMING'))['duration']*30))"); node render.js video 0 "$A" "$B/t$i.mp4" > "$B/$i.log" 2>&1
  ffmpeg -y -v error -i "$B/t$i.mp4" -vf "scale=in_color_matrix=bt601:in_range=tv:out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset fast -crf 18 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv "$B/x$i.mp4"
  G=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$B/x$i.mp4"); [ "$G" = "$A" ] || { echo "part $i: wanted $A frames, got $G"; return 1; }; rm "$B/t$i.mp4"; mv "$B/x$i.mp4" "$V"; echo "PART $i $A frames"; }
export -f part; python3 -c "
from parts import P, S
for i, (p, n) in enumerate([(S, 0)] + [x[:2] for x in P]): print(i, p, n)" | xargs -P 3 -L 1 bash -c 'set -euo pipefail; part $0 $1 $2'
python3 - <<'P'
import json, numpy as np, soundfile as sf
from parts import P, S
A = []; t = 0; ch = []
for i, (p, n, name) in enumerate([(S, 0, "Introduction")] + [x[:3] for x in P]):
    d = int(json.load(open(f"../{p}/timing_w{n}.json"))["duration"] * 30); x, r = sf.read(f"../{p}/audio/mix_w{n}.wav"); m = d * r // 30; x = np.pad(x, ((0, max(0, m - len(x))), (0, 0)))[:m]; A.append(x); ch.append(f"{int(t // 60)}:{int(t % 60):02d} {name}"); t += d / 30
sf.write("build/mix.wav", np.concatenate(A), r); open("build/chapters.txt", "w").write("\n".join(ch) + "\n"); open("build/list.txt", "w").write("".join(f"file v{i}.mp4\n" for i in range(len(P) + 1)))
P
ffmpeg -y -v error -f concat -i build/list.txt -i build/mix.wav -c:v copy -af loudnorm=I=-14:TP=-2,aresample=48000,volume=.8dB,alimiter=limit=.8:level=disabled:attack=1 -c:a aac -aac_coder fast -aac_tns 0 -b:a 192k -shortest -movflags +faststart $O
cat build/chapters.txt; echo "BUILT $O $(ffprobe -v error -show_entries format=duration -of csv=p=0 $O) s"
