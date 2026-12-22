#!/bin/bash
# stills in images/ (see SCRIPT.md) + audio/song.m4a -> final/breathless_reel.mp4
set -e; cd "$(dirname "$0")"; mkdir -p cutouts build/fonts final
for f in images/*.png; do n=$(basename "$f"); [ -f "cutouts/$n" ] || hyperframes remove-background "$f" -o "cutouts/$n"; done
[ -f build/fonts/yatra.woff2 ] || (T=$(mktemp -d); cd "$T"; npm pack @fontsource/yatra-one >/dev/null; tar xzf ./*.tgz; cp package/files/yatra-one-latin-400-normal.woff2 "$OLDPWD/build/fonts/yatra.woff2")
python3 prep.py; node render.js
ffmpeg -v error -y -i build/video.mp4 -i audio/song.m4a -t 28.5 -map 0:v -map 1:a \
  -vf "scale=in_color_matrix=bt601:out_color_matrix=bt709:in_range=auto:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 18 -maxrate 12M -bufsize 24M \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -af "afade=t=in:d=0.03,afade=t=out:st=27.9:d=0.6,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k -movflags +faststart final/breathless_reel.mp4
