# Agentsmith improvement roadmap

Date: 2026-12-14
Owner: coordinator
Status: Planned

REPORTED product choices from the user:

- Produce small composer fixes plus this roadmap in the current session.
- Optimize for measured quality, better routing, installable packaging, and safer shipping.
- Keep a harness-neutral core with harness-specific adapters.
- Port selected upstream skills and ideas instead of only studying them.

INFERRED planning rule: keep the phases sequential. Each plan is small enough for one focused branch. Do not start later packaging or routing work before the contract it depends on exists.

## Execution order

### Phase 1: trustworthy foundations

1. [001: Strip imported telemetry](001-strip-imported-telemetry.md)
2. [002: Skill invocation contract](002-invocation-contract.md)
3. [003: OMP model roles and reasoning budgets](003-omp-model-budgets.md)

### Phase 2: packaging and routing

4. [004: Neutral core plugin packages](004-neutral-plugin-packages.md)
5. [005: Lifecycle router and worker contract](005-lifecycle-router-worker-contract.md)

### Phase 3: proof and release safety

6. [006: Measured skill quality](006-measured-skill-quality.md)
7. [007: Evidence-carrying ship flow and destructive guard](007-evidence-ship-guardrails.md)

### Phase 4: measured expansion

8. [008: Selective upstream skill ports](008-selective-upstream-ports.md)

## Execution status

Status values: TODO, IN PROGRESS, DONE, BLOCKED, or REJECTED. Executors update one row after verification. The roadmap itself was drafted on 2026-12-14 on `feat/module-composer-v2`, starting from commit `b711dfe` plus the composer-hardening diff carried by this branch.

| Plan | Title | Priority | Effort | Depends on | Status |
|---|---|---|---|---|---|
| 001 | Strip imported telemetry | P1 | M | none | DONE |
| 002 | Skill invocation contract | P1 | M | 001 | DONE |
| 003 | OMP model roles and reasoning budgets | P1 | M | 001 | TODO |
| 004 | Neutral core plugin packages | P2 | M | 001, 002 | TODO |
| 005 | Lifecycle router and worker contract | P2 | M | 002 | TODO |
| 006 | Measured skill quality | P2 | L | 004, 005 | TODO |
| 007 | Evidence-carrying ship flow and destructive guard | P1 | L | 005 | TODO |
| 008 | Selective upstream skill ports | P3 | L | 001, 002, 006, 007 | TODO |

## Dependency notes

- 002 depends on 001 because invocation classification must not preserve hidden telemetry machinery.
- 003 is independent of 002 but should not land before telemetry removal because it edits the same composed configuration surface.
- 004 depends on 001 and 002 because packaged skills must already be safe and correctly classified.
- 006 depends on 004 and 005 because the first measurement corpus covers the packaged core and router.
- 008 is last because new ports need clean invocation metadata, eval coverage, and ship integration before they enter the catalog.

## Evidence base

VERIFIED: These upstream sources were inspected locally on 2026-12-14. Each license file begins with `MIT License`.

| Source | Inspected revision or version | Lessons used here |
|---|---|---|
| [cursor/plugins pstack](https://github.com/cursor/plugins/tree/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack) | `0a7e681e52d45436846fd182ca728e7d5b5f7435` | role-based model routing, reasoning budgets, detected model slugs, worker inheritance, concise evidence-bearing PRs, `blast-radius`, `correct` |
| [garrytan/gstack](https://github.com/garrytan/gstack/tree/49d578f30f09ee5577d86009296d3c14a06ccb87) | `49d578f30f09ee5577d86009296d3c14a06ccb87` | small default skill set, measured skills, completion discipline, destructive-command guard, directory-scoped edit freeze, `test-audit`, evidence-bearing release flow |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488) | `57d90c8b288b6d87787e6451f24af6e095ef4488` | lifecycle command map, separation of skills, personas, and commands, skill linting, trigger and behavioral evals |
| [mattpocock/skills](https://github.com/mattpocock/skills/tree/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf) | `dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf` | user-invoked versus model-invoked boundary, promoted buckets, per-harness invocation metadata |
| [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) | `522986dabe61efd8bee711a6ffe30df679cf6195` | implementable plans, subagent-driven execution, verification before completion, author-side review handling, multi-harness plugin manifests |

REPORTED: Some upstream projects publish benchmark results. Those results measure their own systems and fixtures. They are not evidence that Agentsmith will improve.

INFERRED adoption boundary: copy small ideas and port selected skills. Do not copy upstream telemetry, large hook systems, generated-document machinery, or long skill text wholesale. If substantial text or structure is adapted, update `ATTRIBUTION.md` in the same branch.

## Shared execution rules

- Follow `AGENTS.md`, `rules/AGENTS.md`, and the active repository instructions.
- Use YAGNI. Prefer standard library code and existing scripts.
- Write a failing check before each behavioral fix where the repository already has test infrastructure.
- Do not edit generated files by hand. Regenerate them with their owning script.
- Do not run `python3 scripts/compose.py --install` unless the user explicitly asks in that session.
- Do not push, publish, deploy, or open PRs without explicit user approval.
- Use evidence labels in durable records: VERIFIED, REPORTED, INFERRED, and UNKNOWN.
- Record negative-control results beside positive results.

## Required verification for every implementation branch

Run the relevant subset, then record exact output:

```bash
python3 -B scripts/compose.py --check
python3 -B rules/sync.py --check
python3 -B scripts/build-index.py
python3 -B scripts/build-site.py
python3 -B -m unittest discover -s tests -v
node --test site/anatomy/model.test.mjs site/architecture-viewer.test.mjs
```

A plan may add a more specific command. A green run proves only that the named command passed on that revision.
