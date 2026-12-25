#!/usr/bin/env bash
# bash build.sh N [N...] : voice lines in audio/en + words.json (words.py) -> final/UK_Video_Clip_NN.mp4 for each episode
# JOBS parts render at the same time. Finished parts stay in build/ (delete build/N_*.mp4 after a change), so it can be stopped and started again.
set -euo pipefail; cd "$(dirname "$0")"; mkdir -p build final; bash bundle.sh; J=${JOBS:-4}; K=4
for n in "$@"; do python3 soundtrack.py "$n" > "build/s$n.log" || { cat "build/s$n.log"; exit 1; }; done
part() { n=$1; i=$2; o=build/${n}_$i.mp4; read -r A B < <(python3 -c "import json;N=int(json.load(open('timing_$n.json'))['duration']*30);print(N*$i//$3,N*($i+1)//$3)")
  got() { ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$1" 2>/dev/null || echo 0; }
  [ -f "$o" ] && [ "$(got "$o")" = $((B - A)) ] || { TIMING=timing_$n.json node render.js video "$A" "$B" "build/tmp_${n}_$i.mp4" > "build/${n}_$i.log" 2>&1; [ "$(got "build/tmp_${n}_$i.mp4")" = $((B - A)) ] && mv "build/tmp_${n}_$i.mp4" "$o" || { echo "part $n/$i failed"; tail -3 "build/${n}_$i.log"; exit 1; }; }
  ( flock 9; f=final/UK_Video_Clip_$(printf %02d "$n").mp4; for ((k = 0; k < $3; k++)); do [ -f "build/${n}_$k.mp4" ] || exit 0; [ "$f" -nt "build/${n}_$k.mp4" ] || new=1; done; [ "${new:-}" ] || exit 0
    for ((k = 0; k < $3; k++)); do echo "file ${n}_$k.mp4"; done > "build/l$n.txt"; N=$(python3 -c "import json;print(int(json.load(open('timing_$n.json'))['duration']*30))")
    ffmpeg -y -v error -f concat -i "build/l$n.txt" -i "audio/mix_$n.wav" -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-2,aresample=48000,volume=.8dB,alimiter=limit=.8:level=disabled:attack=1,apad -c:a aac -aac_coder fast -b:a 320k -t "$(python3 -c "print($N/30)")" -movflags +faststart "build/f$n.mp4" && mv "build/f$n.mp4" "$f"
    echo "$(date -u +%H:%M) $f frames wanted $N, got $(got "$f")" ) 9> "build/lock$n"; }
export -f part; for n in "$@"; do for ((i = 0; i < K; i++)); do echo "$n $i $K"; done; done | xargs -P "$J" -L1 bash -c 'part "$@"' _
