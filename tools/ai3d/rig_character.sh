#!/usr/bin/env bash
# Add a skeleton + skin weights to a 3D character with UniRig.
#   bash tools/ai3d/rig_character.sh character.glb rigged.fbx
set -euo pipefail
in="$(realpath "$1")"; out="$(realpath -m "$2")"; w="$(mktemp -d)"
export PATH="$HOME/.venvs/unirig/bin:$PATH"
cp "$in" "$w/mesh.${in##*.}"; cd "$HOME/ai3d/UniRig"
bash launch/inference/generate_skeleton.sh --input "$w/mesh.${in##*.}" --output "$w/skeleton.fbx"
[ -s "$w/skeleton.fbx" ] || { echo "ERROR: no skeleton was made, see the log above"; exit 1; }
bash launch/inference/generate_skin.sh --input "$w/skeleton.fbx" --output "$w/skin.fbx"
[ -s "$w/skin.fbx" ] || { echo "ERROR: no skin weights were made, see the log above"; exit 1; }
cp "$w/skin.fbx" "$out"; echo "saved $out"
