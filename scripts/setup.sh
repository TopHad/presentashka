#!/usr/bin/env bash
set -eu
# Explicitly opt in per companion. No package installation or updates by default.
command -v npx >/dev/null 2>&1 || { echo 'Install Node.js/npm from a trusted source first.'; exit 1; }
base="$HOME/.agents/skills"
if [ ! -t 0 ]; then echo 'Interactive terminal required for approval.'; exit 1; fi
install_one() {
  local name="$1" repo="$2" selector="$3" answer
  if [ -r "$base/$name/SKILL.md" ]; then printf 'Already present: %s\n' "$name"; return; fi
  printf '\nMissing: %s\nUpstream: https://github.com/%s\n' "$name" "$repo"
  printf 'Review the upstream SKILL.md, license and scripts first.\nCommand: npx skills add %s --skill %s -a codex -g\nInstall this global Codex skill? [y/N] ' "$repo" "$selector"
  read -r answer
  case "$answer" in y|Y|yes|YES) npx skills add "$repo" --skill "$selector" -a codex -g ;; *) echo 'Skipped.' ;; esac
}
install_one frontend-slides zarazhangrui/frontend-slides frontend-slides
install_one mck-ppt-design MarvinSheng/mck-ppt-design-skill mck-ppt-design
install_one huashu-design alchaincyf/huashu-design huashu-design
install_one infographic-creator antvis/Infographic infographic-creator
install_one pptx anthropics/skills pptx
install_one find-skills vercel-labs/skills find-skills

echo "Done. Run scripts/check-dependencies.sh to inspect presence; runtime dependencies are separate."
