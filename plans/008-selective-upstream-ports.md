# 008: Selective upstream skill ports

Date: 2026-12-14
Owner: implementer
Status: Planned
Depends on: 001-strip-imported-telemetry, 002-invocation-contract, 006-measured-skill-quality, and 007-evidence-ship-guardrails

## Goal

Port a small set of upstream behaviors that fill real Agentsmith gaps, while avoiding duplicate lifecycle skills and upstream runtime machinery.

The first batch has four content ports: `blast-radius`, `correct`, `receiving-code-review`, and `test-audit`. The second batch is `freeze-edits` plus `unfreeze-edits`, because those need harness enforcement rather than prose alone.

## Evidence

VERIFIED: all five researched upstream repositories are MIT-licensed. Attribution is still required when their structure or text is adapted.

VERIFIED: `blast-radius` exists in pstack at cursor/plugins commit `0a7e681e52d45436846fd182ca728e7d5b5f7435`. It looks beyond grep-visible callers, finds the one fact a risky change is safe because of, and ranks evidence from assertion to running-app reproduction.

VERIFIED: `correct` exists in the same pstack source. It groups repeated agent mistakes into classes and fixes each class at the highest working level: architecture, types, lint or CI, behavior tests, then documentation last.

VERIFIED: `receiving-code-review` exists in superpowers at `522986dabe61efd8bee711a6ffe30df679cf6195`. It requires verification before implementing review feedback, clarification before partial implementation, and technical pushback when feedback is wrong.

VERIFIED: `test-audit` exists in gstack at `49d578f30f09ee5577d86009296d3c14a06ccb87`. Its useful core is a whole-suite audit for low-value tests, a four-answer value bar, read-only discovery, and user-approved edit batches. The upstream file also carries gstack-specific preamble, telemetry, and shell machinery that must not be copied.

VERIFIED: gstack `freeze` and `unfreeze` implement directory-scoped edit restrictions through hook state. Agentsmith has no equivalent.

VERIFIED gap check: Agentsmith already has `prove-it`, `backprop`, `followup-review`, `review`, `deterministic-code-review`, `diagnose`, `tdd`, `git-worktree-runner`, `frontend-architect`, `backend-specialist`, `fresh-eyes`, `agent-browser`, `skill-creator`, and `write-a-skill`. It has no skill named or scoped like `blast-radius`, `correct`, `receiving-code-review`, `test-audit`, or edit freezing.

INFERRED decision: do not port the broad upstream catalogs. Much of agent-skills duplicates existing Agentsmith lifecycle coverage. Much of superpowers duplicates `prove-it`, `diagnose`, `tdd`, `implement`, `wayfinder`, and `git-worktree-runner`. pstack's `arena`, `interrogate`, and `swarm` are expensive orchestration modes that need eval evidence before adoption. gstack's product, browser, crew, and deployment skills are outside the core scope.

INFERRED decision: adapt behavior rather than copying text wholesale. Keep the useful decision procedure, strip telemetry and harness-specific preambles, write in Agentsmith's voice, and record attribution.

## Initial port batch

| Port | Source | Proposed class | Why it fills a gap |
|---|---|---|---|
| `blast-radius` | pstack | model-invoked | Finds cross-boundary breakage and forces executable proof of the central safety fact. Complements `prove-it`. |
| `correct` | pstack | user-invoked | Converts repeated agent mistakes into architecture, type, lint, CI, or test prevention. Complements `backprop`, which records a single bug invariant. |
| `receiving-code-review` | superpowers | model-invoked | Covers the author side of review. `followup-review` covers the reviewer side. |
| `test-audit` | gstack | user-invoked | Sweeps existing low-value tests. Current review skills inspect diffs, not the whole suite. |
| `freeze-edits` and `unfreeze-edits` | gstack | user-invoked | Gives the user a hard session scope for edits. This is a safety control, not normal routing. |

The invocation classes are proposals. Plan 002's contract tests are the authority once implemented.

## Scope

Files for the content batch:

- Create: `skills/blast-radius/SKILL.md`
- Create: `skills/correct/SKILL.md`
- Create: `skills/receiving-code-review/SKILL.md`
- Create: `skills/test-audit/SKILL.md`
- Create or update: matching `agents/openai.yaml` files when required by Plan 002
- Create: `evals/cases/<skill>.json` for each ported skill after the eval format exists
- Modify: `scripts/build-index.py` group registration
- Modify: `skills/agentsmith-router/references/lifecycle.json` where a route is clear
- Modify: `skills/ship/SKILL.md` so risky diffs use `blast-radius`
- Modify: `ATTRIBUTION.md`
- Regenerate: `SKILLS.md` and `skills.sh.json`

Files for the freeze batch, only after the hook spike:

- Create: `skills/freeze-edits/SKILL.md`
- Create: `skills/unfreeze-edits/SKILL.md`
- Create: `skills/freeze-edits/scripts/edit_freeze.py`
- Create: `tests/test_edit_freeze.py`

## Non-goals

- Do not copy upstream telemetry, consent prompts, gstack preambles, shell loaders, analytics files, or hidden network calls.
- Do not port `arena`, `interrogate`, `swarm`, `office-hours`, `qa`, `autoplan`, `captain`, or the pstack principle series in this plan.
- Do not port agent-skills lifecycle duplicates such as spec-driven development, incremental implementation, test-driven development, debugging, or shipping while equivalent Agentsmith skills already exist.
- Do not port superpowers `verification-before-completion`, `systematic-debugging`, `test-driven-development`, or `using-git-worktrees` because Agentsmith already has narrower equivalents.
- Do not put these ports in the Core-10 package by default.
- Do not implement freeze enforcement from prose alone. If no harness hook can enforce it, leave it unshipped and record that limit.

## Execution steps

### Task 1: write port contract tests

Before creating the skills, add static tests that require for every port:

1. valid frontmatter and catalog grouping;
2. invocation metadata consistent with Plan 002;
3. no forbidden telemetry markers from Plan 001;
4. no upstream absolute install paths or gstack shell-loader references;
5. references only existing companion skills;
6. an explicit overlap boundary naming the existing Agentsmith skill it does not replace;
7. attribution in `ATTRIBUTION.md` when structure is adapted.

Expected before implementation: tests fail because the skills do not exist.

### Task 2: port `blast-radius`

Write a concise Agentsmith version with these required behaviors:

1. Read the diff and reach beyond symbol search to data formats, configuration, feature flags, persistence, wire contracts, and downstream consumers.
2. Name the one or two facts the change is safe because of.
3. Rank evidence honestly: assertion, source citation, impossible-path walkthrough, executable test, running-app reproduction.
4. Prove the central fact with real code where cheap. Otherwise mark it `unproven`.
5. Separate confirmed risks from checked-and-cleared risks.
6. Hand back the cheapest pre-merge test or reproduction.

Boundary: `prove-it` checks whether a claimed fix or gate works. `blast-radius` asks what else a change can break.

Connect it to `ship` for risky or wide diffs.

### Task 3: port `correct`

Write a concise Agentsmith version with these required behaviors:

1. Inspect recent commits, reverts, review comments, instructions, and workaround comments.
2. Group mistakes into classes. A class needs at least two observed instances or one user-confirmed repeated correction.
3. Fix the class at the highest working layer: architecture, types, lint or CI, behavior test, documentation last.
4. Prove each preventive check fails on a real past mistake before trusting it.
5. Keep `backprop` for bug-to-spec recurrence. Use `correct` for repeated implementation mistakes that need structural prevention.

Do not run it automatically after every mistake. It is user-invoked because it can change architecture or CI.

### Task 4: port `receiving-code-review`

Write a concise Agentsmith version with these required behaviors:

1. Read all feedback before reacting.
2. Restate unclear items and ask before implementing anything when understanding is partial.
3. Verify external feedback against this codebase before applying it.
4. Push back with technical reasoning when feedback is wrong, unsupported, or violates YAGNI.
5. Implement one verified item at a time and test each fix.
6. Do not use performative agreement or blind compliance.

Boundary: `followup-review` is for the reviewer returning to a PR. `receiving-code-review` is for the author receiving feedback.

### Task 5: port `test-audit`

Write a concise Agentsmith version with these required behaviors:

1. Discovery and reporting are read-only.
2. A test is valuable only when it protects observable behavior or an independent contract, fails for a credible regression, adds coverage an existing test does not already provide, and does not exist only to keep a test-only production seam alive.
3. Low-value candidates include assertion-free probes, self-comparisons, copied inventories, private implementation assertions duplicated at a real boundary, and tests that only preserve test-only exports.
4. Retention includes public API, protocol, migration, storage, security, platform, generated-output, package, release, and architecture contracts.
5. Every retirement candidate carries evidence: what it detects, non-test caller search, stronger proof, history, what it unlocks, and validation.
6. Edit only a batch the user explicitly approved.
7. No upstream telemetry or shell preamble survives the port.

### Task 6: freeze enforcement spike

Before writing `freeze-edits`, verify one harness hook path with a temporary local fixture. For Claude Code, the hook can inspect edit tool input. For other harnesses, verify their hook or extension input shape from primary documentation or source.

If enforcement is possible, implement `edit_freeze.py` with these commands:

```bash
python3 edit_freeze.py set <directory>
python3 edit_freeze.py clear
python3 edit_freeze.py check <file-path>
```

Required behavior:

1. Store state outside the repository so the control file is not committed.
2. Scope state by resolved repository root.
3. `set` accepts exactly one directory inside the repository.
4. `check` exits nonzero for a file outside the frozen directory.
5. `clear` removes only this repository's state.
6. The hook adapter never deletes state directly after corruption. It reports recovery instructions.

If no harness adapter can enforce the boundary, do not create the skills. Record the result in `docs/evaluations.md` or the implementation notes.

### Task 7: routing and eval integration

After the ports exist:

1. Add deterministic eval cases for each ported skill.
2. Add clear router entries:
   - review feedback received → `receiving-code-review`;
   - what can this change break → `blast-radius`;
   - repeated agent mistakes → `correct` as user-invoked;
   - audit the test suite → `test-audit` as user-invoked;
   - restrict edits → `freeze-edits` as user-invoked.
3. Update the Core-10 package only if measured routing and use prove a port belongs in core. Otherwise keep ports outside the default package.

## Acceptance criteria

- Four content ports exist, are cataloged, and contain no upstream telemetry or runtime machinery.
- Each port names its boundary against the closest existing Agentsmith skill.
- `ship` uses `blast-radius` for risky or wide diffs.
- `receiving-code-review` covers author-side feedback without duplicating `followup-review`.
- `correct` complements `backprop` rather than replacing it.
- `test-audit` is read-only until a user approves a batch.
- Freeze skills exist only if a real harness enforcement path passed the spike.
- Deterministic eval coverage includes every ported skill.
- `python3 scripts/build-index.py` exits 0.
- `python3 -B -m unittest discover -s tests -v` exits 0.

## Evidence to record

- exact upstream repository, commit, license file, and skill path for each port;
- whether the port is adapted structure, adapted prose, or only inspiration;
- exact overlap matrix used to reject non-ports;
- exact negative-control results for telemetry markers and invocation metadata;
- exact freeze spike result, including hook input shape or UNKNOWN;
- deterministic eval baseline for each ported skill.

## Rollback

Delete the ported skill directories, tests, eval cases, router entries, and catalog registrations. Revert the `ship` reference and regenerate the catalog. Keep upstream source checkouts outside the repository unchanged.
