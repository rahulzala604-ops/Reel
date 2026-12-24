#!/usr/bin/env bash
# bash make.sh workprint | master      (needs: pip install moderngl opencv-python-headless scipy; EGL)
set -euo pipefail; cd "$(dirname "$0")"; mkdir -p build final
if [ "${1:-master}" = workprint ]; then W=540; export SS=1; OUT=build/workprint.mp4; else W=1080; export SS=1.6; OUT=final/diya_aur_toofan.mp4; fi
python3 sound.py build/score.wav; python3 film.py $W build/pic_$W.mp4
ffmpeg -y -v error -i build/pic_$W.mp4 -i build/score.wav -map 0:v -map 1:a -c:v libx264 -crf 21 -preset slow -maxrate 20M -bufsize 30M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -t 11.5 -movflags +faststart "$OUT"
