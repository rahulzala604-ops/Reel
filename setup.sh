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

echo "==> OpenMontage"
OM="$(dirname "$HERE")/OpenMontage"
clone https://github.com/calesthio/OpenMontage.git "$OM"
[ -e "$HERE/openmontage" ] || ln -s "$OM" "$HERE/openmontage"
if [ ! -x "$OM/.venv/bin/python" ]; then (cd "$OM" && make setup); fi

# ---------------------------------------------------------------------------
# Video skill packs (skills.sh). Flags:
#   bash setup.sh            skills + CPU tools (works on any computer)
#   bash setup.sh --desktop  + MCPs for DaVinci / Blender / OBS (apps must be installed)
#   bash setup.sh --gpu      + clones of the GPU video/voice/music models (NVIDIA GPU)
# ---------------------------------------------------------------------------
WANT_DESKTOP=0; WANT_GPU=0
for a in "$@"; do
  case "$a" in --desktop) WANT_DESKTOP=1 ;; --gpu) WANT_GPU=1 ;; --all) WANT_DESKTOP=1; WANT_GPU=1 ;; esac
done
TOOLS="$HOME/reel-tools"   # third-party repos that need their own setup
mkdir -p "$TOOLS"
skills_add() { npx -y skills add "$@" -g -a claude-code -y --copy >/dev/null && echo "  [ok]   $1" || echo "  [fail] $1"; }
pip_add()    { python3 -m pip install -q -U "$@" && echo "  [ok]   $*" || { echo "  [fail] pip install $*"; return 1; }; }
mcp_add()    { # name -- command...
  if claude mcp get "$1" >/dev/null 2>&1; then echo "  [skip] MCP $1 already added"
  else claude mcp add -s user "$@" >/dev/null && echo "  [ok]   MCP $1" || echo "  [fail] MCP $1"; fi
}

echo "==> HyperFrames + Remotion + auto-editor skills"
# HyperFrames: hyperframes, hyperframes-cli, hyperframes-registry, media-use,
# remotion-to-hyperframes, slideshow, figma, reverse-any-video, style-sampling
skills_add heygen-com/hyperframes --skill '*'
# Remotion: remotion-best-practices + create/render/captions/markup/maps/studio/...
skills_add remotion-dev/skills --skill '*'
skills_add WyattBlue/auto-editor --skill '*'
# Community pack: vox-explainer, camera-3d-captions, p5-paint-animation, duo, ...
skills_add heygen-com/hyperframes-community-skills --skill '*' --exclude x-posting-license

echo "==> Command-line tools"
npm i -g hyperframes >/dev/null 2>&1 && echo "  [ok]   hyperframes CLI" || echo "  [fail] npm i -g hyperframes"
npm i -g editly >/dev/null 2>&1 && echo "  [ok]   editly" \
  || echo "  [fail] editly (needs build tools: see https://github.com/mifi/editly#requirements)"
pip_add moviepy "scenedetect[opencv]" yt-dlp "rembg[cpu,cli]" auto-editor || true
pip_add openai-whisper whisperx kokoro-onnx soundfile || true   # pulls PyTorch (~2 GB)
python3 -c "import nltk; nltk.download('punkt_tab', quiet=True)" 2>/dev/null || true  # whisperx needs it
# Kokoro needs Python <= 3.12 (spaCy deps), so it gets its own venv:
#   ~/.venvs/kokoro/bin/python  ->  KPipeline(lang_code='h'), voice 'hf_alpha' / 'hm_omega' (Hindi)
if [ ! -x "$HOME/.venvs/kokoro/bin/python" ] && command -v uv >/dev/null; then
  uv venv -q -p 3.12 "$HOME/.venvs/kokoro" && VIRTUAL_ENV="$HOME/.venvs/kokoro" uv pip install -q kokoro soundfile \
    && echo "  [ok]   kokoro (~/.venvs/kokoro)" || echo "  [fail] kokoro"
fi
pip_add manim || echo "  [fail] manim needs cairo + pango: https://docs.manim.community/en/stable/installation.html"
command -v claude >/dev/null && { claude plugin list 2>/dev/null | grep -q framejam \
  || npx -y framejam install claude; }   # FrameJam plugin (video review inside Claude Code)

echo "==> MCP servers (YouTube transcripts)"
if command -v claude >/dev/null; then
  mcp_add youtube-transcript -- npx -y @kimtaeyoon83/mcp-server-youtube-transcript
  mcp_add youtube-transcript-timed -- uvx --from git+https://github.com/jkawamoto/mcp-youtube-transcript mcp-youtube-transcript
  mcp_add nakkas -- npx -y nakkas
fi

if [ "$WANT_DESKTOP" = 1 ]; then
  echo "==> Desktop-app MCPs (open the app before using them)"
  npx -y davinci-resolve-mcp setup || echo "  [fail] DaVinci Resolve MCP (needs Resolve Studio)"
  mcp_add blender -- uvx mcp-for-blender && uvx mcp-for-blender install-addon || true
  mcp_add obs -- npx -y obs-mcp@latest   # OBS 31+, Tools > WebSocket Server Settings > enable
  # These need manual steps from their README after cloning:
  clone https://github.com/flamexnreal/davinci-resolve-ai-bridge-mcp "$TOOLS/davinci-resolve-ai-bridge-mcp"
  clone https://github.com/Dakkshin/after-effects-mcp "$TOOLS/after-effects-mcp"
  clone https://github.com/mikechambers/adb-mcp "$TOOLS/adb-mcp"
  clone https://github.com/sun-guannan/VectCutAPI "$TOOLS/VectCutAPI"
  clone https://github.com/abhiemj/manim-mcp-server "$TOOLS/manim-mcp-server"
  clone https://github.com/Pantani/tdmcp "$TOOLS/tdmcp"
  echo "         README steps for each: ls $TOOLS"
fi

if [ "$WANT_GPU" = 1 ]; then
  echo "==> GPU models (cloned only; each has its own Python env - follow its README)"
  for r in Comfy-Org/ComfyUI ConstantineB6/comfy-pilot Wan-Video/Wan2.2 lllyasviel/FramePack \
           KlingAIResearch/LivePortrait bytedance/LatentSync xinntao/Real-ESRGAN hzwer/ECCV2022-RIFE \
           fishaudio/fish-speech ACE-Music/ACE-Step suno-ai/bark ggml-org/whisper.cpp; do
    clone "https://github.com/$r" "$TOOLS/$(basename "$r")"
  done
  [ -d "$TOOLS/CosyVoice" ] || git clone --depth 1 --recursive -q https://github.com/QwenAudio/CosyVoice "$TOOLS/CosyVoice"
  echo "         pip extras when you need them: pip install TTS audiocraft comfy-cli"
fi

echo
echo "Done. Restart Claude Code, then open this folder:  cd \"$HERE\" && claude"
