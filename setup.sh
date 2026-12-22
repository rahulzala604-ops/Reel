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

# 5. rea-video - breaks a reference video down shot by shot (Claude plugin + CLI)
if ! command -v claude >/dev/null; then
  echo "  [skip] rea-video plugin (needs the 'claude' command)"
elif claude plugin list 2>/dev/null | grep -q "rea-video@rea-video"; then
  echo "  [skip] rea-video plugin already installed"
elif claude plugin marketplace add JuneYaooo/rea-video >/dev/null &&
     claude plugin install rea-video@rea-video >/dev/null; then
  echo "  [ok]   rea-video plugin"
else
  echo "  WARNING: rea-video plugin did not install"
fi
# The CLI gets its own environment so its OpenCV does not clash with other tools.
# Its models (~470 MB) download on the first breakdown.
REA="rea-video[ocr,asr] @ git+https://github.com/JuneYaooo/rea-video"
if command -v rea-video >/dev/null; then echo "  [skip] rea-video CLI already installed"
elif command -v uv >/dev/null; then
  uv tool install -q "$REA" && echo "  [ok]   rea-video CLI" || echo "  WARNING: rea-video CLI did not install"
elif command -v pipx >/dev/null; then
  pipx install "$REA" >/dev/null && echo "  [ok]   rea-video CLI" || echo "  WARNING: rea-video CLI did not install"
else
  echo "  WARNING: rea-video CLI needs 'uv' or 'pipx' - install one, then run this again"
fi

echo "==> OpenMontage"
OM="$(dirname "$HERE")/OpenMontage"
clone https://github.com/calesthio/OpenMontage.git "$OM"
[ -e "$HERE/openmontage" ] || ln -s "$OM" "$HERE/openmontage"
if [ ! -x "$OM/.venv/bin/python" ]; then (cd "$OM" && make setup); fi

echo
echo "Done. Restart Claude Code, then open this folder:  cd \"$HERE\" && claude"
