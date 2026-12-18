#!/usr/bin/env bash
# One-time setup for the "reel" project on a new computer (Mac / Linux / WSL).
# Installs the Claude Code skills into ~/.claude/skills and OpenMontage next to
# this folder. Safe to run again: anything already installed is skipped.
# These are third-party open-source projects; read their READMEs before use.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS="$HOME/.claude/skills"
mkdir -p "$SKILLS"

for tool in git python3 node npm ffmpeg; do
  command -v "$tool" >/dev/null || echo "WARNING: '$tool' not found - install it first (see README.md)."
done

clone() { # repo-url target-dir
  if [ -d "$2" ]; then echo "  [skip] $(basename "$2") already installed"
  else git clone --depth 1 -q "$1" "$2" && echo "  [ok]   $(basename "$2")"; fi
}

echo "==> Skills"
# 1. FFmpeg Skill (Mac / Windows / Linux) - cutting, captions, reel export
clone https://github.com/kajisho5/ffmpeg-skill "$SKILLS/ffmpeg-skill"

# 2. Ghost Editor - only Apple-silicon Macs are supported upstream
if [ "$(uname -s)" = "Darwin" ] && [ "$(uname -m)" = "arm64" ]; then
  clone https://github.com/kurbaitaev/ghost-editor "$SKILLS/ghost-editor"
  bash "$SKILLS/ghost-editor/scripts/doctor.sh" || true
else
  echo "  [skip] ghost-editor (needs a Mac with Apple silicon)"
fi

# 3. Anything2Explainer (PolyForm Noncommercial license - personal use only)
clone https://github.com/Vincentwei1021/anything2explainer.git "$SKILLS/anything2explainer"

# 4. Claude Shorts - installs itself as the /shorts skill
if [ -d "$SKILLS/shorts" ]; then echo "  [skip] shorts already installed"
else
  tmp="$(mktemp -d)"
  git clone --depth 1 -q https://github.com/AgriciDaniel/claude-shorts.git "$tmp/claude-shorts"
  (cd "$tmp/claude-shorts" && bash install.sh >/dev/null) && echo "  [ok]   shorts"
  echo "         run 'bash setup.sh' inside a claude-shorts clone for its Python deps"
fi

# 5. Excalidraw diagrams - workflow / flow-chart diagrams (.excalidraw + PNG preview)
if [ ! -d "$SKILLS/excalidraw-diagram" ]; then
  clone https://github.com/coleam00/excalidraw-diagram-skill.git "$SKILLS/excalidraw-diagram"
  # the unpinned esm.sh build 404s on a dependency; 0.18.0 renders fine
  sed -i.bak 's#@excalidraw/excalidraw?bundle#@excalidraw/excalidraw@0.18.0?bundle#' \
    "$SKILLS/excalidraw-diagram/references/render_template.html" && rm -f "$SKILLS/excalidraw-diagram/references/render_template.html.bak"
  if command -v uv >/dev/null; then
    (cd "$SKILLS/excalidraw-diagram/references" && uv sync -q && uv run playwright install chromium) || true
  else
    echo "         for PNG previews: pip install playwright && python3 -m playwright install chromium"
  fi
else echo "  [skip] excalidraw-diagram already installed"; fi

echo "==> OpenMontage"
OM="$(dirname "$HERE")/OpenMontage"
clone https://github.com/calesthio/OpenMontage.git "$OM"
[ -e "$HERE/openmontage" ] || ln -s "$OM" "$HERE/openmontage"
if [ ! -x "$OM/.venv/bin/python" ]; then (cd "$OM" && make setup); fi

echo
echo "Done. Restart Claude Code, then open this folder:  cd \"$HERE\" && claude"
