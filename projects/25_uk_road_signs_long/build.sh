#!/usr/bin/env bash
# bash build.sh : the 26 road sign quizzes of project 22 as one 16:9 video. Parts already in build/ are kept, so it can be stopped and restarted.
# Needs the voice lines of project 22 and, here, script_en.json recorded with tools/voicestudio_batch.py + python3 words.py.
set -euo pipefail; cd "$(dirname "$0")"; export B=$PWD/build; mkdir -p "$B" final; O=final/UK_Road_Signs_Full_16x9.mp4; python3 parts.py; cd ../22_uk_road_signs_2
NODE_PATH=$PWD/node_modules node_modules/.bin/esbuild scene.js --bundle --outfile=build/wide.js --log-level=error
[ -f "$B/sound.ok" ] || { seq 0 26 | xargs -P 3 -n 9 python3 soundtrack.py --wide > "$B/sound.log"; touch "$B/sound.ok"; }
part() { local n=$1 V=$B/v$1.mp4 A G; export TIMING=timing_w$n.json BUNDLE=build/wide.js; [ -s "$V" ] && return 0
  A=$(python3 -c "import json;print(int(json.load(open('$TIMING'))['duration']*30))"); node render.js video 0 "$A" "$B/t$n.mp4" > "$B/$n.log" 2>&1
  G=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$B/t$n.mp4"); [ "$G" = "$A" ] || { echo "part $n: wanted $A frames, got $G"; return 1; }; mv "$B/t$n.mp4" "$V"; echo "$(date -u +%H:%M) PART $n $A frames"; }
export -f part; seq 0 26 | xargs -P "${JOBS:-3}" -I{} bash -c 'set -euo pipefail; part {}'; cd "$B/.."
python3 - <<'P'
import json, numpy as np, soundfile as sf
from parts import P
A = []; t = 0; ch = []; Q = "../22_uk_road_signs_2/"
for i in range(27):
    d = int(json.load(open(f"{Q}timing_w{i}.json"))["duration"] * 30); x, r = sf.read(f"{Q}audio/mix_w{i}.wav"); m = d * r // 30; x = np.pad(x, ((0, max(0, m - len(x))), (0, 0)))[:m]; A.append(x); ch.append(f"{int(t // 60)}:{int(t % 60):02d} " + (P[i - 1][0] if i else "Introduction")); t += d / 30
sf.write("build/mix.wav", np.concatenate(A), r); open("build/chapters.txt", "w").write("\n".join(ch) + "\n"); open("build/list.txt", "w").write("".join(f"file v{i}.mp4\n" for i in range(27)))
P
ffmpeg -y -v error -f concat -i build/list.txt -i build/mix.wav -c:v copy -af loudnorm=I=-14:TP=-2,aresample=48000,volume=.8dB,alimiter=limit=.8:level=disabled:attack=1 -c:a aac -aac_coder fast -b:a 320k -shortest -movflags +faststart $O
cat build/chapters.txt; echo "BUILT $O $(ffprobe -v error -show_entries format=duration -of csv=p=0 $O) s"
