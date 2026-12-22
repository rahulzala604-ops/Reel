#!/bin/bash
# ./build.sh            full 1080x1920 film -> final/last_ferry.mp4
# ./build.sh look 0 60  small stills of those frames -> build/look.jpg
set -eu; cd "$(dirname "$0")"; mkdir -p build final
clang++ -std=c++20 -O3 -march=native -ffast-math src/main.cpp -o build/render
if [ "${1:-}" = look ]; then shift; rm -f build/look_*.png; W=${W:-540}; H=$((W*16/9))
 printf '%s\n' "$@" | xargs -P4 -I{} sh -c "build/render - $W $H {} 1 | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s ${W}x$H -i - build/look_\$(printf %03d {}).png"
 montage build/look_*.png -tile "${T:-4}x" -geometry +4+4 build/look.jpg; exit; fi
W=${W:-1080}; H=$((W*16/9)); N=288; J=${J:-4}; C=$((N/J))
for i in $(seq 0 $((J-1))); do build/render - $W $H $((i*C)) $C | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s ${W}x$H -r 24 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset fast -crf 12 -colorspace bt709 -color_primaries bt709 -color_trc bt709 build/p$i.mp4 & p="${p:-} $!"; done
for q in $p; do wait $q; done
for i in $(seq 0 $((J-1))); do echo "file p$i.mp4"; done > build/list.txt
ffmpeg -v error -y -f concat -i build/list.txt -c copy build/picture.mp4
[ -f audio/mix.wav ] || python3 sound.py
ffmpeg -v error -y -i build/picture.mp4 -i audio/mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
 -af "loudnorm=I=-17:TP=-1.5:LRA=14" -ar 48000 -c:a aac -b:a 256k -t 12 -movflags +faststart final/last_ferry.mp4
