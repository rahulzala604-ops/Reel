#!/usr/bin/env bash
# music + sound effects -> audio/mix.m4a (45 s, -14 LUFS), used as "song" in shots.json
set -euo pipefail
cd "$(dirname "$0")/audio"
# name:start_seconds:volume
SFX="thunder:0.2:1.0 wings:8.0:0.9 screech:11.0:1.0 snap:16.0:1.0 fire:19.0:0.8 boom:24.6:1.0 crack:31.3:1.0 shimmer:36.0:0.7"
inputs=(-i music.mp3); chains="[0:a]volume=0.55,atrim=0:45[m];"; mixin="[m]"; n=1
for s in $SFX; do
  IFS=: read -r name t vol <<<"$s"
  inputs+=(-i "sfx_$name.mp3")
  ms=$(python3 -c "print(int($t*1000))")
  chains+="[$n:a]volume=$vol,adelay=${ms}|${ms}[s$n];"; mixin+="[s$n]"; n=$((n+1))
done
ffmpeg -v error -y "${inputs[@]}" -filter_complex \
  "${chains}${mixin}amix=inputs=$n:normalize=0:duration=first,afade=t=out:st=43.3:d=1.7,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" \
  -c:a aac -b:a 192k mix.m4a
ffprobe -v error -show_entries format=duration -of csv=p=0 mix.m4a
