#!/bin/bash
# look.sh OUT.jpg COLS sec sec ...  finished frames on one sheet
cd "$(dirname "$0")/.."; o=$1; c=$2; shift 2; d=$(mktemp -d); printf '%s\n' "$@" | xargs -P3 -n 6 python3 src/video.py still $d/f; n=$(ls $d | wc -l)
ffmpeg -v error -y -pattern_type glob -i "$d/*.png" -vf "scale=$((1920/c)):-1,tile=${c}x$(((n+c-1)/c))" -frames:v 1 $o; rm -r $d
