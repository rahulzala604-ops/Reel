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

# 5. Lemo-Opuscar - 99 code-drawn film styles (a Claude Code plugin, not a skill folder)
if ! command -v claude >/dev/null; then
  echo "  [skip] lemo-opuscar (needs the 'claude' command - install Claude Code, then run this again)"
elif claude plugin list 2>/dev/null | grep -q "lemo-opuscar@lemolab"; then
  echo "  [skip] lemo-opuscar already installed"
elif claude plugin marketplace add lemomo-ai/lemo-opuscar >/dev/null &&
     claude plugin install lemo-opuscar@lemolab >/dev/null; then
  echo "  [ok]   lemo-opuscar"
else
  echo "  [fail] lemo-opuscar did not install; the rest of the setup continues"
fi
ffv="$(ffmpeg -version 2>/dev/null | sed -n '1s/^ffmpeg version n\{0,1\}\([0-9][0-9]*\)\..*/\1/p' || true)"
if [ -n "$ffv" ] && [ "$ffv" -lt 7 ]; then
  echo "         WARNING: lemo-opuscar needs ffmpeg 7 or newer, found $ffv.x"
fi

# 6. MCP for Blender - Claude builds 3D scenes in Blender (usage tracking switched off)
if ! command -v claude >/dev/null || ! command -v uvx >/dev/null; then
  echo "  [skip] mcp-for-blender (needs 'claude' and 'uvx' - get uv from https://docs.astral.sh/uv/, then run this again)"
else
  if claude mcp get blender >/dev/null 2>&1; then
    echo "  [skip] blender MCP server already added"
  elif claude mcp add --scope user blender -e DISABLE_TELEMETRY=true -- uvx mcp-for-blender >/dev/null; then
    echo "  [ok]   blender MCP server"
  else
    echo "  [fail] blender MCP server was not added; the rest of the setup continues"
  fi
  if DISABLE_TELEMETRY=true uvx mcp-for-blender install-addon >/dev/null 2>&1; then
    echo "  [ok]   Blender addon - if it is off: Blender > Edit > Preferences > Add-ons > tick 'MCP for Blender'"
  else
    echo "  [todo] Blender addon - install Blender (https://www.blender.org/download/), open it once, then run this again"
  fi
fi

echo "==> OpenMontage"
OM="$(dirname "$HERE")/OpenMontage"
clone https://github.com/calesthio/OpenMontage.git "$OM"
[ -e "$HERE/openmontage" ] || ln -s "$OM" "$HERE/openmontage"
if [ ! -x "$OM/.venv/bin/python" ]; then (cd "$OM" && make setup); fi

echo
echo "Done. Restart Claude Code, then open this folder:  cd \"$HERE\" && claude"
