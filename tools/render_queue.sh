#!/bin/bash
cd "$(dirname "$0")/.."; for p in "$@"; do tools/render_all.sh "$p"; done
