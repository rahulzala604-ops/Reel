#!/usr/bin/env bash
# Photo -> 3D world / character / rig -> Blender, driven by Claude. Safe to run again.
#   bash tools/ai3d/setup.sh            Blender + MCP + all three AI models (~25 GB)
#   bash tools/ai3d/setup.sh blender    any of: blender world character rig
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
A="$HOME/ai3d"; V="$HOME/.venvs"; mkdir -p "$A" "$V" "$HOME/.local/bin"
want="${*:-blender world character rig}"
if command -v nvidia-smi >/dev/null; then TORCH=(); else TORCH=(--index-url https://download.pytorch.org/whl/cpu); fi
repo() { # url commit
  local d="$A/$(basename "$1")"
  [ -d "$d/.git" ] || GIT_LFS_SKIP_SMUDGE=1 git clone -q "https://github.com/$1" "$d"
  git -C "$d" checkout -q "$2" 2>/dev/null || { git -C "$d" fetch -q --depth 1 origin "$2" && git -C "$d" checkout -q "$2"; }
}
venv() { [ -x "$V/$1/bin/python" ] || uv venv -q -p "$2" "$V/$1"; export VIRTUAL_ENV="$V/$1"; }

for part in $want; do echo "==> $part"; case $part in
blender)  # Linux cloud. On Mac/Windows install Blender from blender.org instead
  command -v blender >/dev/null || { apt-get update -qq; DEBIAN_FRONTEND=noninteractive apt-get install -y -qq blender python3-requests python3-numpy xvfb >/dev/null; }
  uv tool install -q mcp-for-blender==2.7.0
  cp "$(uv tool dir)"/mcp-for-blender/lib/python3*/site-packages/blender_mcp/bundled/addon.py "$A/blender_mcp_addon.py"
  blender -b --python-exit-code 1 --python "$HERE/install_addon.py" >/dev/null
  install -m 755 "$HERE/blender-live" "$HOME/.local/bin/blender-live"
  claude mcp get blender >/dev/null 2>&1 || claude mcp add -s user blender -e DISABLE_TELEMETRY=true -e BLENDERMCP_NO_UPDATE_CHECK=1 -- "$HOME/.local/bin/mcp-for-blender" ;;
world)  # Meta MapAnything, Apache-2.0
  repo facebookresearch/map-anything b9e220cd778b8559e8a868a553bc6890e684ae94
  repo facebookresearch/dinov2 7764ea0f912e53c92e82eb78a2a1631e92725fc8
  venv mapanything 3.12
  uv pip install -q torch torchvision "${TORCH[@]}"; uv pip install -q -e "$A/map-anything" ;;
character)  # Tencent Hunyuan3D-2 mini, shape only
  repo Tencent-Hunyuan/Hunyuan3D-2 f8db63096c8282cb27354314d896feba5ba6ff8a
  venv hunyuan3d 3.11
  uv pip install -q torch torchvision "${TORCH[@]}"
  uv pip install -q "transformers==4.51.3" "diffusers<0.36" "numpy<2" einops opencv-python-headless omegaconf tqdm trimesh \
    pymeshlab pygltflib xatlas accelerate rembg onnxruntime scikit-image pyyaml setuptools
  uv pip install -q --no-deps -e "$A/Hunyuan3D-2" ;;
rig)  # UniRig, MIT
  repo VAST-AI-Research/UniRig 6793c6640ff01c8fb389f3993434124bb43d2933
  venv unirig 3.11
  uv pip install -q torch==2.7.1 torchvision "${TORCH[@]}"
  uv pip install -q setuptools wheel ninja psutil packaging "transformers==4.51.3" python-box einops omegaconf pytorch_lightning \
    lightning addict timm fast-simplification bpy==4.2.0 trimesh open3d pyrender huggingface_hub wandb spconv "numpy==1.26.4" scipy
  uv pip install -q --no-build-isolation torch_scatter torch_cluster   # compiles, several minutes
  if command -v nvidia-smi >/dev/null; then
    python3 "$HERE/patch_unirig_cpu.py" "$A/UniRig" --gpu; uv pip install -q --no-build-isolation flash_attn
  else python3 "$HERE/patch_unirig_cpu.py" "$A/UniRig"; fi ;;
*) echo "unknown part: $part"; exit 1 ;;
esac; done
echo "Done. Restart Claude Code so it picks up the blender MCP server."
