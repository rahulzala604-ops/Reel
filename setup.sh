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

echo "==> Website skills"
# The other website skills are already in .claude/skills. Taste is ~122 MB, so it is fetched here.
if [ -d "$HERE/.claude/skills/design-taste-frontend" ]; then echo "  [skip] taste already installed"
else
  (cd "$HERE" && npx -y skills add https://github.com/Leonxlnx/taste-skill --skill design-taste-frontend -a claude-code -p --copy -y --no-lockfile </dev/null >/dev/null) \
    && echo "  [ok]   taste" || echo "  [warn] taste failed - see https://github.com/Leonxlnx/taste-skill"
fi
# ThreeUI (React 3D components)
(cd "$HERE/website" && npm ci --no-audit --no-fund --silent) && echo "  [ok]   threeui" || echo "  [warn] threeui failed - run 'npm install' in website/"

echo "==> OpenMontage"
OM="$(dirname "$HERE")/OpenMontage"
clone https://github.com/calesthio/OpenMontage.git "$OM"
[ -e "$HERE/openmontage" ] || ln -s "$OM" "$HERE/openmontage"
if [ ! -x "$OM/.venv/bin/python" ]; then (cd "$OM" && make setup); fi

echo
echo "Done. Restart Claude Code, then open this folder:  cd \"$HERE\" && claude"
