#!/bin/bash
# joins the scene chunks and the mix -> final/kohinoor_ka_safar.mp4
cd "$(dirname "$0")/.."; mkdir -p final
ls build/sc/*.mp4 | sort | sed "s#^#file '$PWD/#;s#\$#'#" > build/list.txt
python3 - <<'P' || exit 1
import sys;sys.path.insert(0,'src')
from plan import SC;import re
e=0
for l in open('build/list.txt'):
    a,b=map(int,re.search(r'(\d{5})_(\d{5})_',l).groups()); assert a==e,(e,a,b); e=b
assert e==SC[-1][2],e; print('no gaps, frames',e)
P
ffmpeg -v error -y -f concat -safe 0 -i build/list.txt -i build/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart final/kohinoor_ka_safar.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -show_entries format=duration,size -of default=nw=1 final/kohinoor_ka_safar.mp4
