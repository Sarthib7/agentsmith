# 003: OMP model roles and reasoning budgets

Date: 2026-12-14
Owner: implementer
Status: Planned

## Goal

Turn the composed OMP role mapping into a checked model contract with explicit reasoning budgets, while keeping live configuration changes manual.

The result is a small local tool that can:

1. parse the composed role mapping;
2. render it at `large`, `medium`, or `small` reasoning budget;
3. report whether selectors are present in the local OMP model catalog;
4. label unknown or unavailable selectors without guessing.

## Evidence

VERIFIED: `plugin/modules/models/fragment.md` is the composed source for OMP `modelRoles` and `task.agentModelOverrides`. `scripts/compose.py` renders it to `build/omp-model-roles.yml` but does not apply it to `~/omp-config/config.yml`.

VERIFIED: On 2026-12-14 `omp --help` printed `omp v18.12.5` and documented `omp models --json`. A local run exited 0 and produced JSON with a top-level `models` list. Entries include `provider`, `kind`, `id`, `selector`, `reasoning`, and `thinking` fields.

VERIFIED: The same local catalog contained exact selectors for `openai-codex/gpt-6-luna` and `vercel-ai-gateway/minimax/minimax-m3.1-flash`. It did not contain exact selectors for several live role values such as `anthropic/claude-opus-4-8`, `anthropic/claude-fable-5`, `xai-oauth/grok-4.7`, and `xai-oauth/grok-4.6`. Therefore catalog absence is not proof that a configured selector cannot run in this OMP installation.

VERIFIED: pstack at cursor/plugins commit `0a7e681e52d45436846fd182ca728e7d5b5f7435` detects available model slugs before writing role configuration. Its budget labels are `large`, `medium`, and `small`, mapped down a reasoning ladder. It treats aliases such as parent inheritance separately from real model slugs.

INFERRED decision: implement the budget ladder as an Agentsmith OMP tool, not as a copy of pstack's Cursor rule writer. OMP already has `modelRoles` and explicit thinking suffixes. Live config application stays outside this branch.

INFERRED decision: use the OMP ladder `low < medium < high < xhigh < max`. `large` preserves the source effort, `medium` lowers explicit effort one step, and `small` lowers it two steps. Bare selectors stay bare because the source did not declare an effort for them.

## Scope

Files:

- Create: `scripts/omp-model-roles.py`
- Create: `tests/test_omp_model_roles.py`
- Modify: `docs/interfaces.md`
- Modify: `workflows/orchestration.md`
- Optionally modify: `rules/omp-config.example.yml` comments, without changing machine-specific keys

## Non-goals

- Do not write `~/omp-config/config.yml`.
- Do not treat `omp models --json` as proof of provider entitlement or successful authentication.
- Do not pick replacement models automatically when a selector is unknown.
- Do not add a daemon, watcher, or live synchronization loop.
- Do not override the user's model rule. In particular, do not select Opus 5.

## Execution steps

### Task 1: write failing parser and budget tests

Create `tests/test_omp_model_roles.py` with fixture text shaped like the composed YAML subset:

```yaml
modelRoles:
  plan: provider/model-a:xhigh
  task: provider/model-b:max
  smol: provider/model-c
task:
  agentModelOverrides:
    reviewer: provider/model-b:max
```

Test these behaviors:

1. The parser returns nested leaf paths such as `modelRoles.plan` and `task.agentModelOverrides.reviewer`.
2. `large` preserves `xhigh` and `max`.
3. `medium` lowers `xhigh` to `high` and `max` to `xhigh`.
4. `small` lowers `xhigh` to `medium` and `max` to `high`.
5. Bare selectors remain bare.
6. Non-role keys and comments do not corrupt the parser.
7. Unknown budget names are rejected.

Run:

```bash
python3 -B -m unittest discover -s tests -v
```

Expected before implementation: the new tests fail because the module does not exist.

### Task 2: implement the parser and renderer

Create `scripts/omp-model-roles.py` using only the Python standard library.

Required interface:

```bash
python3 scripts/omp-model-roles.py render [--budget large|medium|small]
python3 scripts/omp-model-roles.py check [--catalog-json PATH]
python3 scripts/omp-model-roles.py report [--catalog-json PATH]
```

Behavior:

- `render` reads `plugin/modules/models/fragment.md`, applies the budget to explicit effort suffixes, and writes YAML to stdout.
- `check` validates syntax and supported effort tokens. It exits nonzero on malformed input.
- `report` loads a catalog JSON file or runs `omp models --json` when no file is given. It prints exact, family-only, and unknown selector matches.
- Family matching means the model identifier part matches after provider-specific spelling differences are normalized conservatively. If normalization is uncertain, report unknown rather than forcing a match.
- `report` never exits nonzero solely because a selector is unknown. Unknown is a report state because catalog absence is not proof of runtime failure.

Keep the YAML parser limited to the nested mapping subset used by this repository. Do not add a YAML dependency.

### Task 3: validate against the real composed fragment

Run:

```bash
python3 scripts/omp-model-roles.py render --budget large
python3 scripts/omp-model-roles.py render --budget medium
python3 scripts/omp-model-roles.py render --budget small
python3 scripts/omp-model-roles.py check
python3 scripts/omp-model-roles.py report
```

Expected:

- `large` output preserves the current explicit efforts.
- `medium` and `small` alter only explicit effort suffixes.
- `check` exits 0.
- `report` labels provider-specific selectors accurately and states the entitlement blind spot.

Do not pipe the output into `~/omp-config/config.yml`.

### Task 4: document the operating rule

Update `workflows/orchestration.md`:

- The composed role file is the canonical public record.
- Budget rendering is an advisory overlay.
- Live OMP changes remain manual and require explicit user approval.
- `omp models --json` proves catalog presence only. It does not prove provider entitlement or a successful model call.

Update `docs/interfaces.md` with the script interface, inputs, outputs, and failure modes.

### Task 5: negative controls

1. Pass a malformed fixture with an unsupported effort token. `check` must exit nonzero.
2. Pass a catalog fixture with no exact selector but one family candidate. `report` must label it family-only or unknown according to the conservative rule, never exact.
3. Mutate one expected budget lowering in a fixture test. The test must fail.

## Acceptance criteria

- The new unit tests pass.
- The full Python suite passes.
- `render --budget large` reproduces every selector in the source fragment byte-for-byte apart from trailing formatting that the renderer documents.
- `medium` and `small` change only effort suffixes.
- `report` never claims provider entitlement.
- No live OMP file changes.
- `docs/interfaces.md` records the interface and blind spots.

## Evidence to record

- exact `omp models --json` byte count or fixture identifier used;
- exact counts of exact, family-only, and unknown selectors;
- exact test output;
- a statement that no live model call was made unless one was explicitly approved and run;
- any selector that remains UNKNOWN.

## Rollback

Delete the new script and tests and revert the documentation edits. The composer inputs and generated outputs are not changed by this plan.
