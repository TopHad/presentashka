#!/usr/bin/env bash
set -u
base="${PRESENTASHKA_SKILLS_DIR:-$HOME/.agents/skills}"
printf 'Skills directory: %s\n' "$base"
for skill in frontend-slides mck-ppt-design huashu-design infographic-creator pptx find-skills; do
  if [ -r "$base/$skill/SKILL.md" ]; then printf 'FOUND   %s\n' "$skill"; else printf 'OPTIONAL MISSING %s\n' "$skill"; fi
done
for cmd in node npm npx python3 soffice pdftoppm; do
  if command -v "$cmd" >/dev/null 2>&1; then printf 'FOUND   %s\n' "$cmd"; else printf 'OPTIONAL MISSING %s\n' "$cmd"; fi
done
printf 'Presence only; selected generator dependencies, rendering and export still need a task-specific preflight.\n'
