---
name: blender-3d
description: Make 3D scenes and animation in Blender through its MCP server - photos to a 3D world (MapAnything), one photo to a 3D character (Hunyuan3D), auto-rigging (UniRig), Poly Haven HDRIs/textures/models. Use when the user asks for Blender, 3D animation, "photo se 3D", a 3D character, rigging, or a 3D camera fly-through.
---

# Blender 3D

Talk to the user in simple Hinglish (Roman script).

## Setup
`bash tools/ai3d/setup.sh blender` (add `world`, `character`, `rig` only when the job needs them;
all four take ~25 GB). A new `blender` MCP server appears after Claude Code restarts.
Cloud containers are temporary, so a fresh session may need the setup again.

## Steps (each one is optional)
1. World from photos: `~/.venvs/mapanything/bin/python tools/ai3d/photos_to_world.py world.glb a.jpg b.jpg ...`
   Covers the photos' visible surfaces only; unseen sides stay empty. Colours are vertex colours: in Blender
   wire a Color Attribute node into Base Color.
2. Character from one photo: `~/.venvs/hunyuan3d/bin/python tools/ai3d/photo_to_character.py photo.png char.glb 192`
   Shape only, no colours: add materials in Blender. Colour textures need an NVIDIA GPU (16 GB VRAM).
3. Skeleton: `bash tools/ai3d/rig_character.sh char.glb rigged.fbx`
4. Blender: in the cloud start it with `blender-live` in the background (virtual screen), then use the
   `mcp__blender__*` tools: `get_addon_status`, `search_assets`/`import_asset` with `source: polyhaven`,
   `execute_blender_code`, `look`. On the user's own computer, they open Blender themselves.
5. Animate, render frames at 1080x1920, then finish with ffmpeg-skill / `tools/assemble_reel.py`.

## Rules
- No GPU in the cloud: everything runs on CPU (tested: world ~1 min for 2 photos, character ~4 min, rig several minutes). Test-render small first, keep Cycles samples low.
- Run one AI model at a time (15 GB RAM).
- `generate_3d`, `generate_image`, `generate_video`, `rig_model`, `render_cloud` in the MCP use paid
  outside services: ask the user first.
- Telemetry stays off (`DISABLE_TELEMETRY=true`).
- Hunyuan3D's licence excludes the EU, UK and South Korea.
  MapAnything here uses the Apache-2.0 weights; the bigger `facebook/map-anything` weights are non-commercial.
- Never commit the user's photos or 3D models made from them (public repo).
