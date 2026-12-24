#!/bin/bash
# renders every job in build/jobs.txt, 3 at a time; safe to re-run (finished frames are skipped)
cd "$(dirname "$0")/.."
export NT=2
xargs -P 3 -L1 ${BPY:-python3} film/shots.py < build/jobs.txt > build/render.log 2>&1
