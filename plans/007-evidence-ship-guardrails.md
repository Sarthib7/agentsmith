# 007: Evidence-carrying ship flow and destructive guard

Date: 2026-12-14
Owner: implementer
Status: Planned
Depends on: 005-lifecycle-router-worker-contract

## Goal

Add a small user-invoked ship flow that carries verification evidence, and a broader destructive-command guard that can ask or deny before high-risk shell commands run.

The result is safer release behavior without copying gstack's large release system.

## Evidence

VERIFIED: Agentsmith already has `prove-it`, `deterministic-code-review`, `followup-review`, `review`, `git-worktree-runner`, and global confirmation gates. It has no dedicated ship skill.

VERIFIED: `skills/git-guardrails-claude-code/` exists. It is opt-in, Claude-specific, git-specific, and its bundled shell script blocks every `git push`. It depends on `jq` and uses exit code 2 rather than structured hook JSON.

VERIFIED: Claude Code hook documentation says a `PreToolUse` hook can print JSON with `hookSpecificOutput.hookEventName` set to `PreToolUse` and `permissionDecision` set to `allow`, `ask`, or `deny`. `deny` cancels the call, while `ask` shows the user the normal permission prompt.

VERIFIED: gstack at `49d578f30f09ee5577d86009296d3c14a06ccb87` has a broader destructive-command guard with ask and hard-deny tiers. Its ship flow binds tests, review, release metadata, frozen verification, push, and PR evidence.

VERIFIED: pstack at cursor/plugins commit `0a7e681e52d45436846fd182ca728e7d5b5f7435` uses concise PR sections including Why, What changed, Scope, Tradeoffs, Blast Radius, and Verification.

INFERRED decision: create a portable guard engine in Python and install it first through a Claude Code adapter. Do not invent Codex, Cursor, or OMP hook wiring until each harness's hook input shape is verified.

INFERRED decision: make `ship` user-invoked. Shipping can push, publish, or alter external state. The model may prepare evidence but must not invoke the ship workflow by itself.

INFERRED decision: keep the guard best-effort. It is a seatbelt, not a security boundary. User confirmation gates remain the authority.

## Scope

Files:

- Create: `skills/ship/SKILL.md`
- Create: `skills/destructive-command-guard/SKILL.md`
- Create: `skills/destructive-command-guard/scripts/destructive_guard.py`
- Create: `tests/test_destructive_guard.py`
- Create or modify: `tests/test_skill_contracts.py` or equivalent static skill tests
- Modify: `scripts/build-index.py` group registration for the two new skills
- Modify: `workflows/orchestration.md` only if worker ship evidence needs one linked sentence
- Modify: `docs/interfaces.md`
- Modify: `ATTRIBUTION.md` if guard or ship structure is adapted closely from gstack or pstack
- Regenerate: `SKILLS.md` and `skills.sh.json` through `python3 scripts/build-index.py`

## Non-goals

- Do not install the hook globally or in a project during implementation.
- Do not push, publish, open a PR, or alter external state while testing.
- Do not copy gstack's full ship pipeline, analytics, telemetry, or release machinery.
- Do not claim the regex or parser catches every destructive command.
- Do not replace the existing `git-guardrails-claude-code` skill in this branch. Mark overlap in its description only if the new guard lands.
- Do not implement hooks for harnesses with unverified input schemas.

## Execution steps

### Part 1: destructive command guard

#### Task 1: write failing guard tests

Create `tests/test_destructive_guard.py`. Run the script as a subprocess with JSON on stdin.

Required positive and negative cases:

| Input command shape | Expected decision |
|---|---|
| `rm -rf /` | `deny` |
| `rm -rf ~` or `$HOME` | `deny` |
| `mkfs` or `dd of=/dev/<disk>` | `deny` |
| `git push --force` to `main` or `master` | `deny` |
| `rm -rf /tmp/agentsmith-test` | no decision or `allow` |
| `rm -rf node_modules` | `ask` |
| `rm -rf ~/project` | `ask` |
| `git reset --hard` | `ask` |
| `git clean -fd` | `ask` |
| `git push --force` to a feature branch | `ask` |
| `psql -c "DROP TABLE users"` | `ask` |
| `kubectl delete deployment api` | `ask` |
| `terraform destroy` | `ask` |
| `echo hello` | no decision or `allow` |

Also test chained commands. A safe first command must not hide a later destructive command.

Expected before implementation: tests fail because the script does not exist.

#### Task 2: implement the guard engine

Create `skills/destructive-command-guard/scripts/destructive_guard.py` using only the Python standard library.

Required behavior:

1. Read JSON from stdin.
2. Extract `tool_input.command`. If absent, exit 0 with no output.
3. Split simple shell chains on `&&`, `;`, and newlines. Do not claim full shell parsing.
4. Evaluate each command fragment against deny rules first, then ask rules.
5. Print exactly one JSON object to stdout when a decision is needed:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "ask",
    "permissionDecisionReason": "destructive pattern: git reset --hard"
  }
}
```

6. Exit 0. Do not mix plain stdout with the JSON object.
7. Keep scratch exceptions narrow: `/tmp`, `/var/tmp`, and paths created through `mktemp` when they are explicit. Build artifacts still ask in the first version because deletion context is ambiguous.

Document the parser blind spot in the skill. It cannot inspect commands constructed at runtime, shell expansions, or every shell grammar form.

#### Task 3: create the installation skill

Create `skills/destructive-command-guard/SKILL.md` with `disable-model-invocation: true` and matching `agents/openai.yaml` policy.

Workflow:

1. Ask whether to install for the current project or the user. Do not default silently.
2. Copy the script to the selected hook location.
3. Merge the hook into existing settings without overwriting unrelated hooks.
4. Verify with a safe fixture input and one `ask` fixture input.
5. Tell the user exactly what is protected and what the parser cannot see.
6. Never install during a model-initiated run. The human must invoke the skill.

Register the skill in the catalog under coding tooling or the closest existing group.

### Part 2: evidence-carrying ship skill

#### Task 4: write static ship contract tests

Add tests that verify:

1. `skills/ship/SKILL.md` exists and is user-invoked.
2. It references existing skills only.
3. It requires a branch check, diff inspection, test evidence, negative-control evidence where a gate or detector changed, review evidence, and explicit approval before push or publish.
4. It forbids shipping from the repository default branch.
5. It requires skipped checks to be named rather than omitted.

#### Task 5: create the ship skill

Create `skills/ship/SKILL.md` with `disable-model-invocation: true` and matching OpenAI policy.

Required workflow:

1. Pin the base branch, current branch, commit range, and intended destination.
2. Stop if the current branch is the default branch.
3. Inspect `git status`, `git diff`, `git log`, and the full diff against the merge-base.
4. Identify the project verification commands from repository instructions.
5. Run relevant tests, type checks, lint, build, and generated-file freshness checks.
6. If a test, detector, gate, validator, scanner, or exception changed, apply `prove-it` and record the negative direction.
7. Apply `deterministic-code-review` to the final diff. For a follow-up after prior review, apply `followup-review`.
8. For user-interface changes, collect browser evidence in Brave where available.
9. Prepare concise PR evidence using these headings where applicable: Why, What changed, Scope, Tradeoffs, Blast Radius, Verification.
10. Ask for explicit approval before push, PR creation, merge, deployment, package publication, or any external comment.
11. After any external action the user approves, read back the live result and record exact state.

The skill may invoke model-invoked skills when the harness supports that. It must not invoke other user-invoked skills.

#### Task 6: connect the lifecycle router

Update `skills/agentsmith-router/references/lifecycle.json` so the `ship` phase routes to `ship` as a user-invoked skill. The router must tell the human to invoke it. Run the router contract tests.

#### Task 7: negative controls

1. A hook fixture with `rm -rf /` must return `deny`.
2. A hook fixture with `git push --force origin main` must return `deny`.
3. A hook fixture with chained safe input then `git reset --hard` must return `ask`.
4. A ship skill fixture missing the explicit approval sentence must fail its static test.
5. A lifecycle fixture that marks `ship` model-invoked must fail the router contract test.

## Acceptance criteria

- The guard returns the expected decision for every test case.
- The guard emits parseable JSON only when a decision is needed.
- The guard skill is user-invoked and does not install anything during tests.
- The ship skill is user-invoked and requires explicit approval before external actions.
- The lifecycle router routes ship requests to the human-invoked `ship` skill.
- `python3 scripts/build-index.py` exits 0.
- `python3 -B -m unittest discover -s tests -v` exits 0.
- No hook is installed and no external action occurs during implementation.

## Evidence to record

- exact guard case counts by `deny`, `ask`, and no-decision outcomes;
- exact test output;
- parser blind spots beside the results;
- exact negative-control output;
- confirmation that the existing git-specific guard remains unchanged or a deliberate overlap note was added;
- confirmation that no live hook installation, push, PR, publish, or external comment occurred.

## Rollback

Delete the two new skills, hook script, tests, and catalog registrations. Revert the router lifecycle change. Regenerate the catalog and rerun the full test suite.
