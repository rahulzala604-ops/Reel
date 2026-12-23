#!/usr/bin/env bash
# One-time setup for the "reel" project on a new computer (Mac / Linux / WSL).
# Installs the Claude Code skills into ~/.claude/skills, and OpenMontage, Open
# Generative AI and VoiceStudio next to this folder. Safe to run again: anything
# already installed is skipped.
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

# 6. Cinematic Skill (MIT) - narrated documentary films drawn in code
CF="$SKILLS/cinematic-film"
if [ -d "$CF" ]; then echo "  [skip] cinematic-film already installed"
else
  tmp="$(mktemp -d)"
  if git clone --depth 1 -q https://github.com/Moh4696/cinematic-skill.git "$tmp/cinematic-skill"; then
    cp -R "$tmp/cinematic-skill/skills/cinematic-film" "$CF" && echo "  [ok]   cinematic-film"
  else echo "  WARNING: cinematic-film did not install"; fi
  rm -rf "$tmp"
fi
if [ -d "$CF" ]; then
  # Our fixes: Wikimedia photo downloads, and word timing for Hindi (Devanagari) text.
  FIX="$HERE/tools/cinematic-film-fixes.patch"
  if patch -R -p1 -f -s --dry-run -d "$CF" <"$FIX" >/dev/null 2>&1; then echo "  [skip] cinematic-film fixes already applied"
  elif patch -N -p1 -f -s --dry-run -d "$CF" <"$FIX" >/dev/null 2>&1; then
    patch -N -p1 -f -s -d "$CF" <"$FIX" && echo "  [ok]   cinematic-film fixes"
  else echo "  WARNING: cinematic-film fixes do not fit this version of the skill; Hindi word timing may be off"; fi
  # Its Python packages. On Linux skia also needs the system libraries libegl1 and libgl1.
  if ! python3 -c 'import skia, numpy, PIL' 2>/dev/null; then
    python3 -m pip install -q "skia-python>=87.6" "numpy>=1.24" "pillow>=10" "scipy>=1.10" >/dev/null 2>&1 || true
    if python3 -c 'import skia, numpy, PIL' 2>/dev/null; then echo "  [ok]   cinematic-film Python packages"
    else
      echo "  WARNING: cinematic-film cannot load its Python packages. Run these, then this script again:"
      echo "           python3 -m pip install skia-python numpy pillow scipy"
      [ "$(uname -s)" != "Linux" ] || echo "           sudo apt install libegl1 libgl1"
    fi
  fi
fi

echo "==> OpenMontage"
OM="$(dirname "$HERE")/OpenMontage"
clone https://github.com/calesthio/OpenMontage.git "$OM"
[ -e "$HERE/openmontage" ] || ln -s "$OM" "$HERE/openmontage"
if [ ! -x "$OM/.venv/bin/python" ]; then (cd "$OM" && make setup); fi

# Open Generative AI - image/video/lip-sync studio in the browser. The app is free;
# its cloud models need a MuAPI key and can cost money (https://muapi.ai).
echo "==> Open Generative AI"
OGA="$(dirname "$HERE")/Open-Generative-AI"
if [ -f "$OGA/.next/BUILD_ID" ]; then echo "  [skip] Open-Generative-AI already built"
elif ! command -v npm >/dev/null; then echo "  [skip] Open-Generative-AI (needs Node.js 20+ and npm)"
else
  # The Electron download is skipped: this builds the browser version only.
  if { [ -d "$OGA" ] || git clone --depth 1 -q https://github.com/Anil-matcha/Open-Generative-AI.git "$OGA"; } &&
     (cd "$OGA" && export ELECTRON_SKIP_BINARY_DOWNLOAD=1 &&
      git submodule update --init --recursive --depth 1 -q &&
      npm install --no-audit --no-fund && npm run build:packages && npm run build) >"$HERE/.oga-setup.log" 2>&1; then
    rm -f "$HERE/.oga-setup.log"
    echo "  [ok]   Open-Generative-AI - start it with:"
    echo "         cd \"$OGA\" && npm start -- -H 127.0.0.1    then open http://localhost:3000"
  else
    echo "  WARNING: Open-Generative-AI did not install (see .oga-setup.log), run this again to retry"
  fi
fi

# VoiceStudio - free offline Hindi voiceover, used by tools/voicestudio_take.py.
# Only the VoxCPM2 engine (Apache-2.0) is added: VoiceStudio's default voice model is
# non-commercial. The voice model (~5 GB) downloads the first time a voice is made.
echo "==> VoiceStudio"
VS="$(dirname "$HERE")/VoiceStudio"
has_voxcpm() { "$VS/.venv/bin/python" -c 'import importlib.util as u, sys; sys.exit(not u.find_spec("voxcpm"))' 2>/dev/null; }
if has_voxcpm; then echo "  [skip] VoiceStudio already installed"
elif ! command -v uv >/dev/null; then
  echo "  WARNING: VoiceStudio needs 'uv' (https://docs.astral.sh/uv) - install it, then run this again"
else
  # NVIDIA GPU: CUDA build of PyTorch. Anything else: the much smaller CPU / Mac build.
  if command -v nvidia-smi >/dev/null && nvidia-smi >/dev/null 2>&1; then VS_GROUP="--group cuda"
  else VS_GROUP="--no-group cuda --group cpu"; fi
  if { [ -d "$VS" ] || git clone --depth 1 -q https://github.com/debpalash/VoiceStudio.git "$VS"; } &&
     (cd "$VS" && uv sync --frozen --no-dev $VS_GROUP &&
      uv pip install --python .venv/bin/python "voxcpm>=2.0.3") >"$HERE/.voicestudio-setup.log" 2>&1 && has_voxcpm; then
    rm -f "$HERE/.voicestudio-setup.log"
    echo "  [ok]   VoiceStudio (how to use it: tools/voicestudio_take.py)"
  else
    echo "  WARNING: VoiceStudio did not install (see .voicestudio-setup.log), run this again to retry"
  fi
fi

echo
echo "Done. Restart Claude Code, then open this folder:  cd \"$HERE\" && claude"
