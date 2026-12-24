#!/usr/bin/env bash
# bash build_wide.sh : the 12 lessons as one 16:9 video. Parts already in build/wide are kept, so it can be stopped and restarted.
set -euo pipefail; cd "$(dirname "$0")"; mkdir -p build/wide final; O=final/UK_Practical_Full_16x9.mp4
NODE_PATH=$PWD/node_modules node_modules/.bin/esbuild scene.js --bundle --outfile=build/wide/bundle.js --log-level=error; export BUNDLE=build/wide/bundle.js
part() { local n=$1 V=build/wide/v$1.mp4 A; [ -s "$V" ] && return 0; export TIMING=timing_w$n.json; A=$(python3 -c "import json;print(int(json.load(open('$TIMING'))['duration']*30))")
  node render.js video 0 "$A" build/wide/t$n.mp4 > build/wide/$n.log 2>&1
  ffmpeg -y -v error -i build/wide/t$n.mp4 -vf "scale=in_color_matrix=bt601:in_range=tv:out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset fast -crf 18 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv build/wide/x$n.mp4
  local G; G=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 build/wide/x$n.mp4); [ "$G" = "$A" ] || { echo "part $n: wanted $A frames, got $G"; return 1; }; rm build/wide/t$n.mp4; mv build/wide/x$n.mp4 "$V"; echo "PART $n $A frames"; }
for n in $(seq 0 12); do python3 soundtrack.py "$n" --wide > /dev/null; done
export -f part; seq 0 12 | xargs -P 2 -I{} bash -c 'set -euo pipefail; part {}'
python3 - <<'P'
import json, numpy as np, soundfile as sf
from lessons import PARTS
A = []; t = 0; ch = []
for n in range(13):
    d = int(json.load(open(f"timing_w{n}.json"))["duration"] * 30); x, r = sf.read(f"audio/mix_w{n}.wav"); m = d * r // 30; x = np.pad(x, ((0, max(0, m - len(x))), (0, 0)))[:m]; A.append(x); ch.append(f"{int(t // 60)}:{int(t % 60):02d} " + (PARTS[n - 1] if n else "Introduction")); t += d / 30
sf.write("build/wide/mix.wav", np.concatenate(A), r); open("build/wide/chapters.txt", "w").write("\n".join(ch) + "\n"); open("build/wide/list.txt", "w").write("".join(f"file v{n}.mp4\n" for n in range(13)))
P
ffmpeg -y -v error -f concat -i build/wide/list.txt -i build/wide/mix.wav -c:v copy -af loudnorm=I=-14:TP=-2,aresample=48000,volume=.8dB,alimiter=limit=.8:level=disabled:attack=1 -c:a aac -aac_coder fast -aac_tns 0 -b:a 192k -shortest -movflags +faststart $O
cat build/wide/chapters.txt; echo "BUILT $O $(ffprobe -v error -show_entries format=duration -of csv=p=0 $O) s"
