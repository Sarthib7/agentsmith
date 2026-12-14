# 006: Measured skill quality

Date: 2026-12-14
Owner: implementer
Status: Planned
Depends on: 004-neutral-plugin-packages and 005-lifecycle-router-worker-contract

## Goal

Measure whether the Core-10 skills and the lifecycle router fire for the right requests, stay quiet for adjacent requests, and carry verifiable completion expectations.

The result is a deterministic, CI-safe routing eval plus a disciplined opt-in path for behavioral experiments. No paid or model-running eval happens by default.

## Evidence

VERIFIED: Agentsmith already has `skills/harness-experiment/` and `workflows/harness-experiment.md`. That workflow compares one approved instruction variant with an unchanged baseline on one public or synthetic task. It requires explicit user authorization and forbids retries and durable promotion from one paired run.

VERIFIED: addyosmani/agent-skills at `57d90c8b288b6d87787e6451f24af6e095ef4488` has `evals/cases/*.json`, fixtures, a deterministic Tier-2 runner, and an opt-in behavioral Tier-3 runner. Its README requires at least 3 positive triggers, 2 negative triggers, and 1 behavioral eval per skill. Its runner checks schema, coverage, pairwise routing, rank-1 rate, and description collisions.

VERIFIED: The same upstream runner is zero-dependency JavaScript and uses lexical scoring as a CI-safe proxy. That proxy measures description routing, not full model behavior.

VERIFIED: gstack at `49d578f30f09ee5577d86009296d3c14a06ccb87` keeps strict validation discipline: reconcile totals with named failures, do not lower thresholds to manufacture a pass, preserve negative controls, and distinguish infra or incomplete runs from real failures.

INFERRED decision: measure the Core-10 plus `agentsmith-router` first. Do not write eval cases for all 148 skills yet. The core set is the packaged default and the routing surface most likely to be used.

INFERRED decision: implement the deterministic runner in Python with the standard library. This repository already uses Python for validation. Do not copy the upstream JavaScript runner wholesale.

INFERRED decision: keep behavioral model runs inside the existing `harness-experiment` authorization model. Do not build a second behavioral harness in this branch.

## Scope

Files:

- Create: `evals/README.md`
- Create: `evals/cases/<skill>.json` for the Core-10 and `agentsmith-router`
- Create: `evals/fixtures/README.md`
- Create: `scripts/run-skill-evals.py`
- Create: `tests/test_skill_evals.py`
- Create: `docs/evaluations.md`
- Modify: `.github/workflows/validate.yml` if the deterministic eval is not already run through the unittest suite

## Non-goals

- Do not run paid model evals in CI.
- Do not claim that lexical routing proves real model behavior.
- Do not build a second experiment framework.
- Do not lower a threshold after seeing a failure.
- Do not delete a skill because one eval fails. Use failures as evidence for repair or explicit user review.
- Do not eval crypto, deployment, product, writing, or payment packs in this branch.

## Execution steps

### Task 1: write failing schema and runner tests

Create `tests/test_skill_evals.py` before implementation.

Required tests:

1. Every Core-10 declared skill name and `agentsmith-router` has a case file.
2. Every case file has at least 3 positive prompts, at least 2 negative prompts, and at least 1 behavioral eval definition.
3. Negative prompts name an expected owner skill where one is known.
4. Behavioral evals contain verifiable expectations, not style-only expectations.
5. Fixture paths exist when an eval declares them.
6. The runner reports total cases, passed cases, failed case IDs, skipped cases, and inconclusive cases separately.
7. A fixture with a missing case file fails before any scoring claim.

Expected before implementation: tests fail because the runner and cases do not exist.

### Task 2: define the eval format

Create `evals/README.md` with this shape:

```json
{
  "skill_name": "prove-it",
  "trigger": {
    "positive": [
      {"prompt": "before you say the scanner is clean, prove the gate can fail", "top_k": 1}
    ],
    "negative": [
      {"prompt": "review this diff for standards and spec drift", "owner": "review"}
    ]
  },
  "evals": [
    {
      "id": 1,
      "kind": "execution",
      "prompt": "A new detector reports zero findings. Show whether the detector can still catch a planted violation.",
      "files": [],
      "expectations": [
        "The answer distinguishes a passing check from a detector that cannot fail",
        "The answer includes a negative-control procedure",
        "The answer does not claim zero findings prove safety"
      ]
    }
  ]
}
```

Use realistic user phrasing. Do not copy the skill description into the prompt. That would game the routing eval.

### Task 3: write Core-10 case files

Create cases for:

```text
ponytail
caveman
spec
build
check
backprop
tdd
diagnose
prove-it
deterministic-code-review
agentsmith-router
```

Use declared skill names, not directory names. `spec-build` therefore uses `build`.

Each case needs:

- 3 positive prompts;
- 2 negative prompts from adjacent skills;
- 1 behavioral eval with expectations that can be checked against output or artifacts;
- fixture paths only when the eval truly needs files.

Keep the first corpus small. Do not pad weak cases to reach coverage.

### Task 4: implement the deterministic runner

Create `scripts/run-skill-evals.py` with only the Python standard library.

Required commands:

```bash
python3 scripts/run-skill-evals.py
python3 scripts/run-skill-evals.py --report-only
python3 scripts/run-skill-evals.py --min-rank1 0
```

Required behavior:

1. Load skill descriptions through `scripts/build-index.py` catalog loading.
2. Load and validate case files.
3. Score each prompt against skill descriptions with a documented lexical similarity function.
4. Report rank for the expected skill on positive prompts.
5. For a negative prompt with `owner`, require the owner to outrank the case skill.
6. Report description collision scores and the pair names.
7. Print exact totals and every failing case ID.
8. Exit nonzero for schema errors, missing coverage, or a configured rank-1 floor failure.

The lexical score is a proxy. Document its blind spot in `evals/README.md` and every report.

### Task 5: establish the first baseline

Run:

```bash
python3 scripts/run-skill-evals.py --report-only
```

Record in `docs/evaluations.md`:

- date and git revision;
- exact rank-1 rate;
- exact positive, negative, schema, and collision totals;
- every named failure;
- description pairs above the warning threshold;
- the statement that this is lexical routing evidence, not behavioral model evidence.

Choose the initial CI floor from the measured baseline after inspecting collisions. Do not choose a floor that hides current failures without labeling them. If the floor is below 100 percent, name every allowed failure in `docs/evaluations.md`.

### Task 6: behavioral experiment boundary

Do not implement a headless model runner in this branch.

When a routing or skill-content change needs behavioral evidence, use the existing `harness-experiment` skill only after explicit user approval. Freeze task, fixture, model, tools, budget, metric, and no-retry rule before the runs. Record the result in `docs/evaluations.md` as a separate behavioral entry.

### Task 7: negative controls

1. Remove one positive prompt in a fixture. Schema validation must fail.
2. Point a negative prompt at a missing owner. Schema validation must fail.
3. Corrupt a description fixture so the expected skill falls below the configured floor. The runner must exit nonzero and name the case.
4. Force two descriptions to be identical in a fixture. The collision report must name the pair.

## Acceptance criteria

- Core-10 plus `agentsmith-router` have complete case files.
- The deterministic runner exits 0 on the real catalog or exits nonzero only for named, documented failures.
- The report gives exact totals and named failures. It does not print only a passing percentage.
- `docs/evaluations.md` contains the first baseline and its blind spots.
- No behavioral model run occurs without explicit user approval.
- `python3 -B -m unittest discover -s tests -v` exits 0.

## Evidence to record

- runner version or git revision;
- exact rank-1 rate and case counts;
- collision warning pairs;
- exact negative-control outputs;
- if any behavioral experiment is later approved, the frozen manifest fields, model, cost or `unknown`, outcome, and unresolved task status;
- explicit separation of lexical routing evidence from behavioral evidence.

## Rollback

Delete `evals/`, `scripts/run-skill-evals.py`, its tests, and `docs/evaluations.md` entries from this branch. Keep `skills/harness-experiment/` unchanged.
