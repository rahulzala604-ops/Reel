#!/usr/bin/env bash
# bash qa.sh N [N...] : bundle + test stills; the voice recording pauses meanwhile, because it must run alone
cd "$(dirname "$0")"; V=$(cat /tmp/claude-0/s/216805254825/scratchpad/voice.pid 2>/dev/null); P=$(pgrep -P "$V" 2>/dev/null; echo "$V"); kill -STOP $P 2>/dev/null; trap 'kill -CONT $P 2>/dev/null' EXIT
NODE_PATH=$PWD/node_modules node_modules/.bin/esbuild main.js --bundle --outfile=bundle.js --log-level=warning && python3 qa.py "$@"
