#!/bin/bash
# render_all.sh projects/NN [fps] [size] [spp] : renders all shots, 3 at a time; safe to re-run, it resumes
cd "$(dirname "$0")/.."; P=$1
python3 -c "import json;t=json.load(open('$P/timing.json'));print('\n'.join(sorted(t,key=lambda k:-t[k])))" |
  xargs -P 3 -I{} python3 tools/render_story.py "$P" --only {} --fps ${2:-12} --size ${3:-480x854} --spp ${4:-3} --threads 2 2>&1 | grep -v CUEW
