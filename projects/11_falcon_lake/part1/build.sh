#!/bin/bash
# full build after make_timing.py + make_music.py + sound mix
set -e; cd "$(dirname "$0")/.."; K=~/.claude/skills/cinematic-film/scripts
python3 $K/render.py --project part1 --size 1920x1080 --workers 4 --crf 20 --out out/clean.mp4 --audio audio/mix.m4a
python3 $K/burn_captions.py --project part1 --video out/clean.mp4 --audio audio/mix.m4a --style clean --crf 20 --out out/captioned.mp4 || \
python3 $K/burn_captions.py --project part1 --video part1/out/clean.mp4 --audio part1/audio/mix.m4a --style clean --crf 20 --out part1/out/captioned.mp4
C=$(find . -name captioned.mp4 | head -1)
ffmpeg -v error -y -i "$C" -vf hqdn3d=2:1.5:4:3 -c:v libx264 -preset fast -crf 23 -maxrate 5M -bufsize 10M -pix_fmt yuv420p -c:a copy -movflags +faststart final/falcon_lake_part1.mp4
echo BUILD_DONE
