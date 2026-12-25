#!/bin/bash
# The little pictures of the questions that have no sign picture of their own (road markings, lights, crossings): cut from the 3D scene.
# value = [second of the question, width, height, shift right, shift down]
cd "$(dirname "$0")"; mkdir -p build/thumb
O='{"x_overheight":[1.5,620,480],"x_stripes":[1.5,620,420],"x_tramsignal":[1.5,500,470],"x_swept":[1.5,600,440,70,200],"x_busgate":[1.5,620,480],"x_asl":[1.5,620,470],"x_rumble":[1.5,600,440],"x_stopline":[1.5,620,460],"x_hatch":[1.5,600,440],"x_keepclear":[1.5,560,470],"x_lanes":[1.5,1040,520,40,60],"x_yellowbars":[1.5,600,500],"x_studs":[1.5,900,470,30],"x_ribbed":[1.5,560,460],"x_schoolzz":[1.5,1000,640,60,20],"x_ring60":[1.5,470,470],"x_green":[1.5,400,560],"x_broken":[1.5,880,470],"x_rightarrow":[1.5,470,560],"x_cyclesignal":[1.5,400,560],"x_zebra":[1.5,660,440],"x_flashgreen":[1.5,420,560],"x_parallel":[1.5,660,440],"x_stagger":[1.5,600,480],"x_countdown":[-0.3,560,520],"x_dart":[1.5,500,500],"x_bollard":[1,620,480,-130],"x_slowdown":[1.5,420,520]}'
printf '%s\n' 7 9 10 11 12 16 17 22 23 26 | xargs -P 4 -I{} sh -c 'TIMING=timing_{}.json node render.js thumb "$0" build/thumb' "$O"
python3 - <<'P'
from PIL import Image
import glob
for f in sorted(glob.glob("build/thumb/x_*.png")): m = Image.open(f).convert("RGB"); m.thumbnail((640, 640), Image.LANCZOS); m.quantize(160, dither=Image.Dither.FLOYDSTEINBERG).save(f.replace("build/thumb", "signs"), optimize=True)
P
