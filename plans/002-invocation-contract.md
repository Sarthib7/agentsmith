# 002: Skill invocation contract

Date: 2026-12-14
Owner: implementer
Status: Completed

## Goal

Make the user-invoked versus model-invoked boundary explicit, validated, and visible in the generated catalog.

The result is one semantic rule across harnesses:

- user-invoked: only the human can invoke the skill;
- model-invoked: the model may reach the skill when its trigger matches, and the human can also invoke it.

## Evidence

VERIFIED: On 2026-12-14 the catalog had 148 skills. 24 `SKILL.md` files contained `disable-model-invocation: true`. 66 skills had an `openai.yaml` metadata file. 22 had `policy.allow_implicit_invocation: false`.

VERIFIED: Two user-invoked skills lacked the matching OpenAI policy: `i-have-adhd` and `zoom-out`. No OpenAI policy marked a skill user-invoked while its `SKILL.md` lacked `disable-model-invocation: true`.

VERIFIED: `skills/apply-grant/openai.yaml` was at the wrong path. Other skills use `skills/<name>/agents/openai.yaml`.

VERIFIED: mattpocock/skills at `dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf` documents this boundary in `.agents/invocation.md`. It pairs `disable-model-invocation: true` with `policy.allow_implicit_invocation: false` and keeps promoted buckets separate from misc, in-progress, and deprecated skills.

INFERRED decision: keep `disable-model-invocation: true` as the canonical Agentsmith source bit. Do not add a second neutral frontmatter field yet. Treat the key as a harness-neutral contract inside this repository, then project it into harness-specific metadata. This is the smallest contract that uses the existing catalog state.

INFERRED decision: do not copy mattpocock's bucket system yet. Agentsmith already has ownership roots and catalog groups. Add invocation metadata before considering bucket reorganization.

## Scope

Files:

- Modify: `scripts/build-index.py`
- Modify: `tests/test_build_index.py`
- Modify: `SKILLS.md` only through `scripts/build-index.py`
- Modify: `skills/i-have-adhd/agents/openai.yaml`
- Modify: `skills/zoom-out/agents/openai.yaml`
- Move: `skills/apply-grant/openai.yaml` to `skills/apply-grant/agents/openai.yaml`
- Create or modify: `docs/skill-invocation.md`
- Modify: `docs/interfaces.md`
- Modify: selected skill frontmatter and `agents/openai.yaml` files after the audit in Task 4

## Non-goals

- Do not create a second canonical invocation key in this branch.
- Do not reorganize the catalog into promoted, misc, in-progress, or deprecated buckets.
- Do not claim that metadata alone blocks invocation in every harness. It is a contract plus generated configuration, not proof of runtime enforcement.
- Do not change skill behavior except invocation reachability.

## Execution steps

### Task 1: write failing contract tests

Extend `tests/test_build_index.py` with tests for these rules:

1. `disable-model-invocation: true` means catalog entry `invocation` is `user`.
2. Absence of that key means catalog entry `invocation` is `model`.
3. If `agents/openai.yaml` exists, `policy.allow_implicit_invocation: false` must appear exactly when invocation is `user`.
4. Every user-invoked skill must have `agents/openai.yaml` with that policy.
5. `openai.yaml` outside the `agents/` subdirectory is an error.
6. `SKILLS.md` exposes the invocation class in each skill row.

Use focused fixture copies. Do not mutate the real catalog for tests.

Run:

```bash
python3 -B -m unittest discover -s tests -v
```

Expected before repair: the new tests fail on the two missing policies and the misplaced `openai.yaml`.

### Task 2: repair the three known metadata defects

1. Add `policy.allow_implicit_invocation: false` to `skills/i-have-adhd/agents/openai.yaml`.
2. Add the same policy to `skills/zoom-out/agents/openai.yaml`.
3. Move `skills/apply-grant/openai.yaml` to `skills/apply-grant/agents/openai.yaml`.
4. Remove the empty old directory only if it is empty after the move.

Run the focused tests. Expected: the metadata defects are fixed, while catalog rendering changes may still be missing.

### Task 3: expose invocation in the catalog

Modify `scripts/build-index.py`:

1. Parse whether `disable-model-invocation: true` is present in frontmatter.
2. Add `invocation` to the internal catalog entry with values `user` or `model`.
3. Validate the OpenAI policy rules from Task 1.
4. Add an `Invocation` column to the generated `SKILLS.md` skill tables.
5. Keep `skills.sh.json` unchanged unless the upstream schema is verified to accept the field. Do not invent schema support.

Run:

```bash
python3 -B scripts/build-index.py
python3 -B -m unittest discover -s tests -v
```

Expected: generated files update, tests pass, and the index shows user or model for every skill.

### Task 4: audit high-risk invocation choices

Use these classification rules:

- Mark user-invoked when the skill's primary purpose is to create durable artifacts outside the immediate code task, install or configure tooling, deploy or publish, spend money, alter issue trackers, overwrite user content, or coordinate a release.
- Keep model-invoked when the skill supplies judgment, review, debugging, research, or implementation guidance inside a task the user already requested.
- A model-invoked skill can still instruct the agent to ask before durable or external actions.
- Do not use invocation metadata as a substitute for confirmation gates.

Audit at least these skills because their current classes differ or their side effects are high risk:

```text
spec, spec-build, wayfinder, to-prd, to-issues, triage, brand-design,
caveman-compress, implement, implement-spec, setup-matt-pocock-skills,
deploy-to-mainnet, render-deploy, apply-grant, pay, harness-experiment
```

For every changed classification:

1. Add or remove `disable-model-invocation: true` in `SKILL.md`.
2. Add or update `agents/openai.yaml` with the matching policy.
3. Record the reason in `docs/skill-invocation.md`.

Do not bulk-change all 148 skills. Change only cases where the rule gives a clear answer. Label unclear cases UNKNOWN in `docs/skill-invocation.md` instead of guessing.

### Task 5: negative control

Create a fixture where a user-invoked skill lacks the OpenAI policy. Confirm `scripts/build-index.py` exits nonzero and does not write generated outputs. Also test the reverse mismatch.

## Acceptance criteria

- Catalog validation fails on an invocation mismatch in a fixture.
- Every user-invoked skill has matching OpenAI metadata at `agents/openai.yaml`.
- No misplaced `openai.yaml` files remain.
- Generated `SKILLS.md` exposes invocation for every skill.
- `docs/skill-invocation.md` defines the semantic rule and records each changed high-risk classification with evidence.
- `python3 -B scripts/build-index.py` exits 0.
- `python3 -B -m unittest discover -s tests -v` exits 0.

## Evidence to record

- counts before repair: 148 skills, 24 user markers, 66 metadata files, 22 matching policies;
- exact test output before and after repair;
- number of skills reclassified, with one-line reasons;
- the negative-control command and failure output;
- explicit limit: runtime enforcement was not proven in Claude, Codex, Cursor, or OMP unless a live harness check was actually run.

## Rollback

Revert the contract branch. Because `SKILLS.md` and `skills.sh.json` are generated, regenerate them after the revert before comparing the tree.
