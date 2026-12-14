# 005: Lifecycle router and worker contract

Date: 2026-12-14
Owner: implementer
Status: Planned
Depends on: 002-invocation-contract

## Goal

Add one small lifecycle router that maps a task to the correct existing Agentsmith skill, then tighten the contract every subagent receives.

The result is better routing without a second implementation of spec, build, review, debugging, or ship logic.

## Evidence

VERIFIED: Agentsmith already has overlapping lifecycle pieces: `spec`, `spec-build` with declared name `build`, `check`, `backprop`, `tdd`, `diagnose`, `review`, `code-review`, `deterministic-code-review`, `prove-it`, `implement`, and `implement-spec`.

VERIFIED: `skills/skill-menu/SKILL.md` is for explicit skill management. `skills/navigate-skills/SKILL.md` is Solana-focused. Neither is a harness-neutral engineering lifecycle router.

VERIFIED: addyosmani/agent-skills at `57d90c8b288b6d87787e6451f24af6e095ef4488` separates three layers: skills are how work is done, personas are who does it, and commands are when orchestration happens. Its documented lifecycle map is DEFINE, PLAN, BUILD, VERIFY, REVIEW, and SHIP.

VERIFIED: pstack at cursor/plugins commit `0a7e681e52d45436846fd182ca728e7d5b5f7435` uses a worker inheritance file. Its worker contract says the kickoff bar is the whole bar, workers do not add gates, and workers stop for irreversible or external actions rather than ordinary reversible choices.

VERIFIED: `workflows/orchestration.md` already requires self-contained subagent briefs, file ownership, fixed contracts, fresh agents, and one final validation pass. It does not yet state the whole-bar rule or a standard evidence report shape.

INFERRED decision: add one model-invoked router skill. Do not add a router persona and do not let personas invoke other personas. The router is a skill because it maps intent to process. It does not implement work.

INFERRED decision: keep the worker contract in `workflows/orchestration.md`, not in a hidden harness-specific file. OMP is the primary harness, but the contract is harness-neutral.

## Scope

Files:

- Create: `skills/agentsmith-router/SKILL.md`
- Create: `skills/agentsmith-router/references/lifecycle.json`
- Modify: `scripts/build-index.py` group registration only, if the skill is not automatically placed
- Modify: `tests/test_build_index.py` or create `tests/test_agentsmith_router.py`
- Modify: `workflows/orchestration.md`
- Modify: `docs/interfaces.md`
- Modify: `ATTRIBUTION.md` if the worker contract adaptation uses substantial pstack structure
- Regenerate: `SKILLS.md` and `skills.sh.json` through `python3 scripts/build-index.py`

## Non-goals

- Do not duplicate `spec`, `build`, `check`, `diagnose`, `review`, or `prove-it` logic inside the router.
- Do not create slash commands yet. Harness-specific commands belong to packaging adapters.
- Do not make the router invoke user-invoked skills.
- Do not edit live OMP agent definitions under `~/omp-config/agents/` in this branch.
- Do not copy pstack's `worker.md` text verbatim.

## Execution steps

### Task 1: write failing router contract tests

Create `tests/test_agentsmith_router.py` before the skill exists.

Test rules:

1. `skills/agentsmith-router/SKILL.md` exists with valid `name` and `description` frontmatter.
2. `references/lifecycle.json` exists and contains the six phases: `define`, `plan`, `build`, `verify`, `review`, and `ship`.
3. Every referenced skill exists in `skills/` or `my-skills/`.
4. Every referenced skill has a distinct declared name.
5. The invocation class recorded in `lifecycle.json` matches the catalog metadata produced after Plan 002.
6. Entries marked `user` say that the router must ask the human to invoke them. They must not instruct the agent to invoke them through a skill tool.
7. The router forbids implementation inside the router skill.

Run:

```bash
python3 -B -m unittest discover -s tests -v
```

Expected before implementation: the tests fail because the router is missing.

### Task 2: create the lifecycle map

Create `skills/agentsmith-router/references/lifecycle.json`. Start with this routing contract:

| Phase | Route | Invocation | Use when |
|---|---|---|---|
| define | `spec` | classify in Plan 002 | The user asks for a Cavekit `SPEC.md` or wants to amend or backprop one. |
| define | `to-spec` | classify in Plan 002 | The user wants a ticket-oriented specification instead of Cavekit format. |
| plan | `wayfinder` | user if Plan 002 keeps current class | The work is large enough to need a plan and task graph before implementation. |
| build | `build` | model | A repository `SPEC.md` is the source of truth and the user asked to implement it. |
| build | `implement` or `implement-spec` | user | The user supplied a specification or ticket graph outside Cavekit. |
| verify | `diagnose` | model | A bug, regression, or unexplained failure needs diagnosis. |
| verify | `tdd` | model | The next implementation step can be pinned by a failing test. |
| verify | `prove-it` | model | A fix, detector, gate, scanner, or test is about to be reported as working. |
| review | `deterministic-code-review` | model | The user wants a precise review of a diff, commit, branch, or patch. |
| review | `review` | model | The user wants standards and spec compliance reviewed side by side. |
| review | `followup-review` | model | A prior review is being re-checked after fixes. |
| ship | no skill yet | none | Until Plan 007 exists, the router must say shipping is manual and gated. |

The JSON can hold exact `when` text. Do not make it a second prose copy of each skill. Keep it short.

### Task 3: create the router skill

Create `skills/agentsmith-router/SKILL.md` with these rules:

1. Use it when a non-trivial engineering request needs lifecycle routing or the user asks which Agentsmith skill applies.
2. Read `references/lifecycle.json` and choose exactly one next phase and one next skill.
3. If two routes still tie, ask one bounded question. Do not fan out.
4. For a model-invoked skill, invoke or follow it according to the active harness.
5. For a user-invoked skill, tell the human the exact skill to invoke. Never invoke it for them.
6. Never implement, review, debug, or write durable artifacts inside the router.
7. Respect the global policy. Skills do not override confirmation gates.
8. If the task is simple and no skill applies, say so and exit.

Register the skill in the `rules` section and `Session control` group in `scripts/build-index.py` if the existing grouping mechanism requires explicit registration.

Run `python3 scripts/build-index.py` after the file exists.

### Task 4: add the worker contract to orchestration

Update `workflows/orchestration.md` with a concise `Worker contract` section. Required rules:

1. Fresh context is the default. Resume only when expensive state exists only in the prior worker.
2. Every kickoff contains the original goal, scope, files owned, interfaces, acceptance checks, model or effort requirement, and evidence format.
3. The kickoff bar is the whole bar. Workers do not add reviews, gates, or sign-off rounds above it.
4. Workers make reversible choices inside scope and report them. They stop for external side effects, destructive actions, deploys, force-pushes, or missing authority.
5. Workers report outcome, files changed, commands run, exact results, VERIFIED or INFERRED evidence, and blockers.
6. The lead verifies artifacts and reruns required checks. A worker's claim alone is not evidence.
7. If a worker is asked to produce PR text, keep it concise and evidence-bearing. Long logs belong in files or comments, not the body.

Check `ATTRIBUTION.md`. If the wording or structure is close enough to pstack to count as adaptation, add the pstack source and license note there.

### Task 5: negative controls

1. Add a fixture lifecycle entry for a missing skill. The router test must fail.
2. Mark a user-invoked route as model-invoked in a fixture. The router test must fail.
3. Remove the human-invocation warning from a fixture user route. The router test must fail.

## Acceptance criteria

- The router skill exists and is cataloged.
- `lifecycle.json` covers define, plan, build, verify, review, and ship.
- Every referenced skill exists and has the correct invocation class.
- The router does not implement work or invoke user-invoked skills.
- `workflows/orchestration.md` contains the worker contract.
- `python3 scripts/build-index.py` exits 0.
- `python3 -B -m unittest discover -s tests -v` exits 0.
- `python3 -B scripts/compose.py --check` exits 0 because this plan does not edit composed fragments.

## Evidence to record

- new catalog count after adding the router;
- exact test output;
- exact negative-control failures;
- whether `ATTRIBUTION.md` needed a pstack adaptation entry;
- explicit limit: no live harness routing eval was run unless Plan 006 evidence says otherwise.

## Rollback

Delete the router skill and its test, revert the orchestration section, regenerate the catalog, and rerun the full test suite.
