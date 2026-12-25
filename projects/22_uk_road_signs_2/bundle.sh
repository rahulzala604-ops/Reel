#!/usr/bin/env bash
cd "$(dirname "$0")"; NODE_PATH=$PWD/node_modules node_modules/.bin/esbuild scene.js --bundle --outfile=bundle.new.js --log-level=error && mv bundle.new.js bundle.js
