# Routing and local dependencies

This is an instruction-based dispatcher, not an automatic plugin loader. Use the runtime's skill mechanism if supported; otherwise read the installed SKILL.md directly and follow its relevant instructions. The user's confirmed global paths are below. Expand `~` to the user's home directory; on other systems discover the actual paths. Never assume the tools are installed just because this file lists them.

| Installed skill | Local entry | Main role |
|---|---|---|
| frontend-slides | `~/.agents/skills/frontend-slides/SKILL.md` | HTML decks, animation, style previews and embedded bold template pack |
| mck-ppt-design | `~/.agents/skills/mck-ppt-design/SKILL.md` | Business, economics, strategy, data-heavy editable PPTX using its Python engine |
| huashu-design | `~/.agents/skills/huashu-design/SKILL.md` | Design direction, editorial styles, HTML and supported editable PPTX exports |
| infographic-creator | `~/.agents/skills/infographic-creator/SKILL.md` | Infographic DSL, process diagrams, comparison, hierarchy and timelines; requires a compatible renderer for actual visuals |
| pptx | `~/.agents/skills/pptx/SKILL.md` | Native PPTX creation/editing, template preservation, extraction and validation |
| find-skills | `~/.agents/skills/find-skills/SKILL.md` | Optional discovery for genuine missing capabilities; not part of ordinary slide generation |

## Selection rules
The requested output format is a hard constraint. Choose the primary skill before loading detailed instructions.

| Task | Primary | Optional companion |
|---|---|---|
| Creative HTML pitch, portfolio, campaign | frontend-slides | huashu-design (style research only) |
| Editable creative PPTX | pptx or huashu-design if its editable exporter is available | relevant design samples from huashu-design |
| Business case, ROI, strategy, analytical dashboard in PPTX | mck-ppt-design | pptx for validation or edits; infographic-creator instead when a complex process is central |
| Existing PPTX edit or supplied corporate template | pptx | mck-ppt-design for layout inspiration only when compatible |
| CJM, workflow, infographic | infographic-creator if renderer and format are suitable | pptx for editable deck assembly or frontend-slides for HTML; when editable shapes are required, choose pptx as primary and use the infographic as layout inspiration |
| PDF-only | frontend-slides or huashu-design for editorial content; mck-ppt-design or pptx for analytical content | available PDF export/renderer |
| Design critique, structure or moodboard only | presentashka itself | one style reference library if needed |

Select only one generation engine per deck unless a justified conversion workflow is required. Do not run all generators in sequence. Use a companion for a clearly scoped task, such as design inspiration, diagram specification or final validation. If more companions are genuinely needed, explain why and load incrementally. Follow the renderer's technical rules and do not mix incompatible code paths. Do not flatten a requested editable deck. For infographic DSL, ensure it is rendered to a real asset or reconstruct native editable shapes; do not promise that SVG/PNG remains natively editable. Check source data and preserve formulas/units. Preserve Russian and other requested languages even if a companion's examples are in English or Chinese.

## Preflight
Check relevant local paths, read the selected SKILL.md, inspect required scripts and dependencies. Prefer existing tools. Do not automatically install or upgrade packages; if dependency installation is necessary, explain the exact missing component and ask permission or use a viable installed alternative. Review third-party scripts before execution, avoid unnecessary network calls, and do not send confidential source materials to external services without permission. Use only trusted local references or explicitly authorized external sources. If rendering is unavailable, disclose that visual QA was not completed.

## Template pack
Frontend Slides already includes a `bold-template-pack/` sourced from Beautiful HTML Templates in documented versions. Check the local index and files first. Do not clone the standalone repository unless the user specifically needs it. Read the selection index, shortlist 2–3 candidates, inspect their previews, then load only the selected full design spec. Do not load all styles.
