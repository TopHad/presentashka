#!/usr/bin/env bash
set -eu
# Inventory and print commands only; do not execute third-party code.
base="${PRESENTASHKA_SKILLS_DIR:-$HOME/.agents/skills}"
show_one() {
  local name="$1" repo="$2" selector="$3"
  if [ -r "$base/$name/SKILL.md" ]; then printf 'Already present: %s\n' "$name"; return; fi
  printf '\nOptional: %s\nUpstream: https://github.com/%s\n' "$name" "$repo"
  printf 'Review upstream code and license before running manually:\n  npx skills add %s --skill %s -a codex -g\n' "$repo" "$selector"
}
show_one frontend-slides zarazhangrui/frontend-slides frontend-slides
show_one mck-ppt-design MarvinSheng/mck-ppt-design-skill mck-ppt-design
show_one huashu-design alchaincyf/huashu-design huashu-design
show_one infographic-creator antvis/Infographic infographic-creator
show_one pptx anthropics/skills pptx
show_one find-skills vercel-labs/skills find-skills
printf '\nNo software was installed. LibreOffice and Poppler are optional.\n'
