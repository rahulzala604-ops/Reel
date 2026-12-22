#!/usr/bin/env bash
# Installs the "10 Claude repos" (skills + REA + Scrapling). Safe to run again.
# Skills only: the repos' always-on hooks are deliberately not installed.
# Onyx is a Docker app, not a skill: see tools/onyx.sh.
set -uo pipefail
S="$HOME/.claude/skills"
add() { # skill-folder-to-check repo skill-selector
  if [ -d "$S/$1" ]; then echo "  [skip] $1"
  elif npx -y skills add "$2" -g -a claude-code --skill "$3" -y --copy >/dev/null 2>&1 && [ -d "$S/$1" ]; then echo "  [ok]   $1"
  else echo "  [FAIL] $2"; fi
}
add ponytail DietrichGebert/ponytail '*'
add hallmark Nutlope/hallmark hallmark
add humanizer blader/humanizer humanizer
add impeccable pbakaus/impeccable impeccable
add ui-ux-pro-max nextlevelbuilder/ui-ux-pro-max-skill '*'
add last30days mvanhorn/last30days-skill last30days
add diagram-design cathrynlavery/diagram-design diagram-design
add reverse-engineer-anything morluto/rea reverse-engineer-anything
add scrapling-official D4Vinci/Scrapling '*'

V="$HOME/.venvs/scrapling"
command -v rea >/dev/null || npm i -g rea-agents >/dev/null 2>&1 || echo "  [FAIL] rea-agents"
[ -x "$V/bin/scrapling-mcp" ] || { python3 -m venv "$V" && "$V/bin/pip" install -q "scrapling[all]"; } || echo "  [FAIL] scrapling"
B=/opt/pw-browsers/chromium   # cloud container's browser; elsewhere Scrapling downloads its own
if [ -e "$B" ]; then E=(-e "SCRAPLING_EXECUTABLE_PATH=$B"); else E=(); "$V/bin/scrapling" install || true; fi
if command -v claude >/dev/null; then
  claude mcp get rea >/dev/null 2>&1 || claude mcp add -s user rea -- rea mcp >/dev/null
  claude mcp get scrapling >/dev/null 2>&1 || claude mcp add -s user scrapling ${E[@]+"${E[@]}"} -- "$V/bin/scrapling-mcp" >/dev/null
fi
exit 0
