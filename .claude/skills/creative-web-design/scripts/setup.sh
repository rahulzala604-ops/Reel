#!/usr/bin/env bash
# Setup for creative-web-design. macOS, Linux or WSL.
#   setup.sh --check         show what is installed (changes nothing)
#   setup.sh --install       install the design skills and the Figma plugin
#   setup.sh --add-threeui   connect ThreeUI (needs ThreeUI Pro)
#   setup.sh --add-mobbin    connect Mobbin (needs a paid Mobbin plan)
set -uo pipefail
MODE="${1:---check}"
MISSING=0
have() { command -v "$1" >/dev/null 2>&1; }
skill() { [[ -f "$HOME/.claude/skills/$1/SKILL.md" || -f ".claude/skills/$1/SKILL.md" ]]; }
figma() { have claude && { claude plugin list 2>/dev/null | grep -qi 'figma@' || claude mcp list 2>/dev/null | grep -q 'mcp.figma.com'; }; }
mcp()  { have claude && claude mcp get "$1" >/dev/null 2>&1; }
ok()   { printf '  ok       %s\n' "$1"; }
miss() { printf '  missing  %s\n' "$1"; MISSING=1; }
add_mcp() {
  have claude || { echo "Claude Code's 'claude' command was not found."; exit 1; }
  if mcp "$1"; then echo "$1 is already added."; else claude mcp add --scope user --transport http "$1" "$2" || exit 1; fi
  echo "Now type /mcp in Claude Code, choose $1 and sign in."; }

case "$MODE" in
  --add-threeui) add_mcp threeui https://threeui.com/api/mcp; exit 0 ;;
  --add-mobbin)  add_mcp mobbin https://api.mobbin.com/mcp; exit 0 ;;
  --check|--install) ;;
  *) echo "Use --check, --install, --add-threeui or --add-mobbin"; exit 2 ;;
esac

if [[ "$MODE" == "--install" ]]; then
  if ! have node; then
    if have brew; then brew install node; else echo "  Install Node.js 22 or newer from https://nodejs.org, then run this again."; fi
  fi
  if have npx; then
    skill design-taste-frontend || npx -y skills@latest add Leonxlnx/taste-skill --skill design-taste-frontend -a claude-code -g -y
    if ! skill emil-design-eng || ! skill animate || ! skill choreograph || ! skill break-ui; then
      npx -y skills@latest add emilkowalski/skills --skill emil-design-eng --skill animate --skill choreograph --skill break-ui -a claude-code -g -y
    fi
  fi
  if have claude && ! figma; then
    claude plugin install figma@claude-plugins-official \
      || claude mcp add --scope user --transport http figma https://mcp.figma.com/mcp
  fi
fi

echo "creative-web-design setup:"
if have node; then
  v=$(node -p 'process.versions.node.split(".")[0]'); if [[ "$v" -ge 22 ]]; then ok "Node.js $v"; else miss "Node.js 22+ (found $v)"; fi
else miss "Node.js 22+"; fi
for s in design-taste-frontend emil-design-eng animate choreograph break-ui; do if skill "$s"; then ok "skill: $s"; else miss "skill: $s"; fi; done
if figma; then ok "Figma added (sign in with /mcp if you have not yet)"; else miss "Figma"; fi
if mcp threeui; then ok "ThreeUI added"; else echo "  optional ThreeUI: run with --add-threeui"; fi
if mcp mobbin; then ok "Mobbin added"; else echo "  optional Mobbin: run with --add-mobbin"; fi
if [[ $MISSING -eq 0 ]]; then echo "Ready. Restart Claude Code if anything was just installed."; else echo "Some items are missing."; exit 1; fi
