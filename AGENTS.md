# Repository instructions

## Skill ownership

- Put collected skills in `skills/<name>/`.
- Put skills with verified `sarthib7` authorship in `my-skills/<name>/`.
- Every skill directory must contain `SKILL.md` with `name` and `description` frontmatter.
- Keep each declared skill name unique across both roots.

## YAGNI

Apply YAGNI to all work in this repository (rule text: `rules/AGENTS.md`, skill: `skills/ponytail/`): laziest solution that works. Question whether the change needs to exist, reuse before writing, stdlib and native before dependencies, shortest working diff. No unrequested abstractions or scaffolding "for later". Never simplify away validation at trust boundaries, error handling that prevents data loss, security, or anything explicitly requested.

## Generated files

Do not edit `SKILLS.md`, `skills.sh.json`, or README count markers by hand. Run:

```bash
python3 scripts/build-index.py
```

Composed rules are generated too. See Module composition below.

## Module composition

Rules are composed from modules, not edited in one file.

- Policy text lives in `plugin/modules/<id>/fragment.md`, next to its `module.json` manifest.
- `build/AGENTS.md` and `build/CLAUDE.md` are generated. Do not edit them by hand.
- After changing a fragment or a manifest, run:

```bash
python3 scripts/compose.py
```

`python3 scripts/compose.py --check` must exit 0 before committing. CI runs it and fails on a stale `build/`.

The live policy file is generated from the same modules. `python3 scripts/compose.py --install` writes `~/AGENTS.md` and `~/.claude/CLAUDE.md` after a timestamped backup. Run it only when the user asks.

## Plugin work

Keep plugin-only agents, commands, hooks, and manifests under `plugin/`. Skills remain in their ownership roots so source and packaging do not become mixed.

## Workflows

- [Agentic engineering repository protocol](workflows/agentic-engineering.md): read this workflow when two or more agents work on one repository outcome.
- [Harness experiment](workflows/harness-experiment.md): use only after an explicit user request; repeated failures or competing approaches may prompt a suggestion, not a run.
- [Coding prompts](workflows/coding-prompts.md): seven pasteable prompts that steer existing skills and rules (root cause, failing test, plan gate, file list, self-review, safe refactor, AGENTS.md learning).
- [Trusted agent SDLC](workflows/trusted-agent-sdlc.md): codebase as agent memory, verification paths agents can run, mechanical checks that replace line-by-line review, and when humans still judge evidence.

## AGENTS.md hygiene

When asked to record a learning in this file (or any repository `AGENTS.md`):

- Append only durable facts: conventions, gotchas, invariants, and pointers that stay true across sessions.
- Keep the file short. Prefer one line per fact. Link out instead of restating a skill or workflow.
- Prune stale lines when you add related ones. Session notes, one-off paths, and fixed bugs do not belong here.
- Prefer updating an existing line over adding a near-duplicate.
- Prefer a lint, test, CI check, or API change when the correction must bind future agents. Prose here is advice they can ignore.

## Verification

Run the index builder after moving, adding, or updating a skill. The command must exit successfully before committing.
