#!/bin/bash
# src/sheet3d.sh OUT.jpg COLS name@k ...   quick contact sheet of 3D frames (3 browsers in parallel)
cd "$(dirname "$0")/.."; o=$1; n=$2; shift 2; rm -rf build/st/*.jpg; export NODE_PATH=$(npm root -g) W=${W:-960} H=${H:-432}; a=("$@"); for j in 0 1 2; do l=""; for ((i=j;i<${#a[@]};i+=3)); do l+="${a[i]},"; done; [ -n "$l" ] && node cine/render.js still build/st "${l%,}" & done; wait
f=(); for x in "$@"; do f+=(-i build/st/${x/@/_}.jpg); done; k=$#; r=$(((k+n-1)/n)); lay=""; fc=""; for ((i=0;i<k;i++)); do fc+="[$i:v]scale=640:288[v$i];"; lay+="$((i%n*640))_$((i/n*288))|"; done; for ((i=0;i<k;i++)); do fc+="[v$i]"; done; ffmpeg -v error -y "${f[@]}" -filter_complex "${fc}xstack=inputs=$k:layout=${lay%|}:fill=black" -q:v 3 $o
