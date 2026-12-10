# presentashka

**An AI art director for presentations.** Turn a brief, document, or spreadsheet into a thoughtfully designed deck with your coding agent. Supports Russian and English briefs.

- Image-led design: full-bleed photography, large product renders, bold typography and meaningful graphics.
- Format-first workflow: editable PowerPoint, HTML, PDF, or Google Slides when the agent has the appropriate tools.
- Fast, Pro and Studio modes; 40 layout recipes; curated reference links.
- Optional specialist skills and adaptive slide review. No mandatory office suite, API key or paid service.

## Quick start

Requires a coding agent that supports Agent Skills, such as Codex. With Node.js/npm available, run:

```bash
npx skills add TopHad/presentashka --skill presentashka -a codex -g
```

For a manual install, copy the folder containing `SKILL.md` into `~/.agents/skills/presentashka` (Codex). Open a new session or restart the app if the skill is not listed. In Codex, type:

```text
$presentashka
Create a 5-slide presentation for a new technology brand.
Studio mode. Use large product visuals, bold typography and a clear story.
Deliver editable PPTX and inspect the slides with available tools.
```

Русский пример:

```text
$presentashka
Сделай 5 слайдов для запуска цифрового продукта.
Режим Studio. Крупная графика, выразительная типографика.
Формат — редактируемый PPTX для Google Презентаций.
```

## Do I need to install anything else?

**No additional software is required to read and use the base skill.** Creating actual files depends on your agent's available authoring tools. Presentashka is an instruction package, not a standalone slide renderer.

| Optional component | When useful |
| --- | --- |
| Frontend Slides | Creative HTML decks; includes a bold template pack in supported versions |
| Huashu Design | Visual directions, large graphics and supported editable exports |
| McK PPT Design | Business and analytical PPTX |
| AntV Infographic | Diagrams, timelines and visual explanations |
| Anthropic PPTX | Native PowerPoint authoring, editing and validation |
| Find Skills | Discover missing capabilities |
| LibreOffice / Poppler | Local previews of finished PPTX / PDF |
| Python 3 | Optional read-only PPTX structural checker |

Start with what is already installed. On macOS/Linux, check availability or optionally install missing companion skills from the installed skill folder:

```bash
bash ~/.agents/skills/presentashka/scripts/check-dependencies.sh
bash ~/.agents/skills/presentashka/scripts/setup.sh
```

The second command only prints optional installation commands; it does not execute them. Review the upstream code, license and dependencies before choosing to run any printed command. Node/npm/npx are needed for that installation method, not for reading the base skill. Generator-specific packages may be needed for a chosen workflow. Nothing is installed automatically by Presentashka. See [Security](SECURITY.md).

## Slide quality and Google Slides

LibreOffice is **optional**, never a prerequisite for design. Use an available browser, PowerPoint, Keynote, PDF renderer or authorized Google Slides preview to inspect the actual output. Google Slides native creation or thumbnail access requires an available authorized integration; this project does not supply one or request credentials. You can also import a generated PPTX into Google Slides. Import may change fonts or layouts; check the imported deck for important work.

If there is no renderer, the agent still creates the requested artifact if a suitable authoring tool exists, performs available structural checks, and explicitly reports that visual QA was not performed. An HTML preview is not proof that the exported PPTX looks identical.

## Modes and references

| Mode | Workflow |
| --- | --- |
| Fast | One clear direction; lightweight review |
| Pro | Default; curated references and visual review when available |
| Studio | Multiple directions, image-led art direction and iterative review |

Start with [the reference catalog](library/index.json), [image-led layouts](references/image-led.md) and [layout recipes](references/slide-patterns.md). Add your own authorized assets locally; the documented private folders and local preference files are ignored by `.gitignore`. This does not protect already tracked or force-added files. Inspect staged changes before publishing; never commit secrets or confidential materials.

## Validation and status

The optional structural checker can be run with `python3 scripts/validate-slides.py deck.pptx` from the repository directory. It checks ZIP/XML integrity and simple shape bounds, not typography, full OOXML compliance, or actual visual appearance. See [benchmark briefs](benchmarks/README.md) for end-to-end evaluation. Run the standard-library smoke tests with `python3 -m unittest discover -s tests -p '*test.py'`. No universal generator compatibility or quality score is claimed.

## License

MIT for the original instructions and scripts. Third-party skills, images, brands, fonts and templates retain their respective licenses. The public reference library contains links, not copies of third-party artwork. Inspect upstream packages before installing.
