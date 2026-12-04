# Repository instructions

Run `python3 -B scripts/build-index.py` after moving, adding, or updating a skill; it must exit successfully before committing. It enforces skill ownership (`skills/` collected, `my-skills/` verified `sarthib7` authorship), `SKILL.md` name and description frontmatter, unique declared names, and catalog grouping. `python3 -B scripts/lint-agent-text.py` enforces the remaining mechanical rules: directory-to-declared-name mapping, no banned dashes in repo docs, and workflow contract fields.

## YAGNI

Apply YAGNI to all work in this repository (rule text: `rules/AGENTS.md`, skill: `skills/ponytail/`).

## Generated files

Do not edit `SKILLS.md`, `skills.sh.json`, or README count markers by hand.

## Plugin work

Keep plugin-only agents, commands, hooks, and manifests under `plugin/`. Skills remain in their ownership roots so source and packaging do not become mixed.

## Workflows

- [Agentic engineering repository protocol](workflows/agentic-engineering.md): read when two or more agents work on one repository outcome.
- [Harness experiment](workflows/harness-experiment.md): use only after an explicit user request; repeated failures or competing approaches may prompt a suggestion, not a run.
