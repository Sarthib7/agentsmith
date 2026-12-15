# Skill invocation contract

PLAN-002 implementation record.

## Semantic rule

VERIFIED: `skills/writing-for-agents/SKILL-MECHANICS.md:9-12` defines the boundary. A model-invoked skill can be reached by the agent and by the human. A user-invoked skill can be invoked only by the human. No other skill can invoke it.

INFERRED repository rule: `disable-model-invocation: true` is the canonical source bit. Its absence means `model`. The value must be the unquoted YAML boolean `true` or `false` when present. The catalog projects that bit into harness metadata instead of adding a second source key.

A model-invoked skill can still require confirmation before durable or external actions. Invocation metadata does not replace confirmation gates.

## Metadata projection

VERIFIED: `scripts/build-index.py` now adds `invocation: "user"` or `invocation: "model"` to each catalog entry.

VERIFIED: every user-invoked skill must have `agents/openai.yaml` with `policy.allow_implicit_invocation: false`. A model-invoked skill must not carry that false policy. The validator accepts a strict subset rather than full YAML. Root keys must be simple unquoted `[A-Za-z0-9_-]+` at column zero, followed by a colon and one space or end of line. Inside `policy`, only the direct child `allow_implicit_invocation` is allowed. Values must be exact lowercase unquoted `true` or `false`. Duplicate keys, nested or misplaced keys, quoted keys, tagged keys, anchored keys, merge keys, explicit keys, continuation scalars, zero-space separators, tab separators, comments inside values, and wrong indentation are errors rather than ignored input.

VERIFIED: the canonical OpenAI metadata path is `skills/<name>/agents/openai.yaml` or `my-skills/<name>/agents/openai.yaml`. The validator scans each skill directory recursively. Any other `openai.yaml` location is an error.

VERIFIED: `SKILLS.md` exposes the invocation class in every generated skill table. `skills.sh.json` does not carry the field because support for that schema is not verified.

## Classification rule

INFERRED classification rule: mark a skill user-invoked when its primary purpose is to create durable artifacts outside the immediate code task, install or configure tooling, deploy or publish, spend money, alter issue trackers, overwrite user content, or coordinate a release.

INFERRED classification rule: keep a skill model-invoked when it supplies judgment, review, debugging, research, or implementation guidance inside a task the user already requested.

REPORTED: two read-only audit agents reviewed the high-risk skills in disjoint slices. They did not edit files. The final decisions below are INFERRED classifications. The cited file state is VERIFIED.

| Skill | Final class | Change | Evidence and reason |
|---|---|---|---|
| `spec` | user | model to user | `skills/spec/SKILL.md:4-12` makes SPEC.md mutation the primary purpose. |
| `build` in `skills/spec-build/` | model | unchanged | `skills/spec-build/SKILL.md:4-10` describes implementation inside a requested spec task. |
| `wayfinder` | user | unchanged | `skills/wayfinder/SKILL.md:3-4` and `:21-25` create and maintain tracker issues. |
| `to-prd` | user | model to user | `skills/to-prd/SKILL.md:3-4` publishes a PRD to the project issue tracker. |
| `to-issues` | user | model to user | `skills/to-issues/SKILL.md:3-4` publishes implementation issues to the tracker. |
| `triage` | user | unchanged | `skills/triage/SKILL.md:3-4` and `:9-13` alter issue and PR triage state. |
| `brand-design` | user | model to user | `skills/brand-design/SKILL.md:3-4` writes brand files and frontend configuration. |
| `caveman-compress` | user | model to user | `skills/caveman-compress/SKILL.md:4-8` overwrites the source memory file after backup. |
| `implement` | model | user to model | `skills/implement/SKILL.md:6-14` is implementation guidance inside a requested coding task. |
| `implement-spec` | user | unchanged | `skills/implement-spec/SKILL.md:9-35` produces a PR, coordinates branches, and marks review state. |
| `setup-matt-pocock-skills` | user | unchanged | `skills/setup-matt-pocock-skills/SKILL.md:9-15` installs repository configuration and docs. |
| `deploy-to-mainnet` | user | model to user | `skills/deploy-to-mainnet/SKILL.md:13-22` performs production deployment and writes launch state. |
| `render-deploy` | user | model to user | `skills/render-deploy/SKILL.md:29-34` creates cloud deployment resources. |
| `apply-grant` | user | model to user | `skills/apply-grant/SKILL.md:9-25` prepares a durable grant application and exported transcript. |
| `pay` | user | model to user | `skills/pay/SKILL.md:11-21` provides paid API access. REPORTED user decision on 2026-12-15: keep the strict spend boundary even though local payment approval exists. |
| `harness-experiment` | model | unchanged | `skills/harness-experiment/references/workflow.md:7-11` and `:23-31` bound the experiment, forbid external side effects, and forbid durable instruction changes. |

VERIFIED count after repair: 148 skills, 32 user-invoked, 116 model-invoked. The catalog load command printed `total 148 user 32 model 116`.

VERIFIED reclassification count: 10 skills changed class. Nine became user-invoked: `spec`, `to-prd`, `to-issues`, `brand-design`, `caveman-compress`, `deploy-to-mainnet`, `render-deploy`, `apply-grant`, and `pay`. One became model-invoked: `implement`.

No audited case remains UNKNOWN.

## Nested invocation

VERIFIED: `skills/writing-for-agents/SKILL-MECHANICS.md:10` says no other skill can invoke a user-invoked skill.

REPORTED user decision on 2026-12-15: use the strict boundary. A user answer inside another workflow does not authorize that workflow to invoke a user-invoked skill.

INFERRED application: when a model-invoked workflow reaches a step owned by a user-invoked skill, it must stop or tell the human the exact skill to invoke. It must not invoke that skill itself.

VERIFIED: `skills/spec-build/SKILL.md:19`, `:55`, and `:62` now tell the user to invoke `spec`. The `build` skill remains model-invoked because `backprop` is model-invoked and implementation guidance is inside the requested coding task.

VERIFIED: the same rule was applied to known prose handoffs. `skills/frontend-design-guidelines/SKILL.md:55` tells the user to invoke `/brand-design`. `skills/diagnose/SKILL.md:117` recommends user invocation of `/improve-codebase-architecture`. `skills/review/SKILL.md:15`, `skills/to-prd/SKILL.md:9`, and `skills/to-issues/SKILL.md:11` tell the user to run `/setup-matt-pocock-skills` when setup is missing. `skills/render-blueprints/SKILL.md:37`, `skills/render-docker/SKILL.md:32`, `skills/render-env-vars/SKILL.md:38`, and `skills/render-postgres/SKILL.md:33` tell the user to invoke `/render-deploy`.

LIMIT: the validator does not parse skill prose for slash-command references. A heuristic scan can find candidates, but it cannot tell a human-facing label from an actual invocation instruction.

## Negative control and test evidence

VERIFIED red-first evidence before implementation: `python3 -B -m unittest discover -s tests -p 'test_build_index.py' -v` ran 21 tests and printed `FAILED (failures=5, errors=2)`. The failures covered missing catalog invocation data, missing generated output, missing user-policy validation, reverse policy mismatch validation, and misplaced OpenAI metadata validation.

VERIFIED negative-control coverage: `test_user_invoked_skill_requires_openai_policy` requires nonzero exit and no generated writes when the policy file is missing. `test_user_invoked_skill_rejects_implicit_openai_policy` covers the wrong user policy. `test_model_invoked_skill_rejects_user_only_openai_policy` covers the reverse mismatch. `test_openai_yaml_outside_agents_directory_is_rejected` covers metadata placement.

VERIFIED focused green evidence after implementation: the same command ran 21 tests in 0.074 seconds and printed `OK`. That count is historical. Parser hardening added regression tests in later passes.

VERIFIED final focused evidence: `python3 -B -m unittest discover -s tests -p 'test_build_index.py'` printed `Ran 40 tests in 0.070s` and `OK`.

VERIFIED final full Python evidence: `python3 -B -m unittest discover -s tests -v` printed `Ran 73 tests` and `OK`, with 40 in `test_build_index.py`, 13 in `test_compose.py`, 7 in `test_build_site.py`, 6 in `test_export_session.py`, 4 in `test_skill_hygiene.py`, and 3 in `test_rules_sync.py`. The earlier `Ran 54 tests` figure in this document is stale and predates the parser hardening tests.

VERIFIED differential evidence: a mutation harness compared the strict parser against PyYAML 6.0.3 as an oracle. The harness mutated the controlled key lines across 32 frontmatter cases and 40 OpenAI metadata cases. Mutations covered quoted keys, tagged keys, anchored keys, escaped keys, explicit keys, merge keys, duplicate keys, flow values, continuation scalars, zero-space separators, tab separators, uppercase booleans, YAML 1.1 booleans, comments, wrong indentation, and CRLF line endings. Both scans reported zero fail-open mismatches. In every mismatch-shaped case the strict parser rejected the file with an error instead of silently misclassifying it. The harness was an in-session verification script, not a committed test, because PyYAML is not a repository dependency.

VERIFIED composition evidence: `python3 -B scripts/compose.py --check` printed `up to date: /Volumes/Sarthi MAC/OSS/agentsmith-invocation/build/AGENTS.md, /Volumes/Sarthi MAC/OSS/agentsmith-invocation/build/CLAUDE.md, /Volumes/Sarthi MAC/OSS/agentsmith-invocation/build/omp-model-roles.yml`. `python3 -B rules/sync.py --check` printed `up to date: AGENTS.md`.

VERIFIED site evidence: `python3 -B scripts/build-site.py` printed `OK website: six pages, 2 Anatomy views, and 148 skills in _site/`. `node --test site/anatomy/model.test.mjs site/architecture-viewer.test.mjs` printed `tests 9`, `pass 9`, and `fail 0`.

VERIFIED writing check: the `avoid-ai-writing` detector returned `score: 0`, `label: Clean`, and `issues: []` for this document in technical mode.

## Limits

This contract validates repository metadata and generated configuration. It does not prove runtime invocation enforcement in Claude, Codex, Cursor, or OMP. No live harness enforcement check was run in this branch.

The validator checks metadata shape and consistency. It does not judge whether every one of the 148 classifications is ideal. This branch audits only the high-risk set required by PLAN-002.

REPORTED review finding: the audit remains incomplete. `skills/use-railway/SKILL.md:4-9` includes deploy and infrastructure mutation triggers. `skills/wizard/SKILL.md:8-12` covers credential and secret setup. `skills/setup-pre-commit/SKILL.md:8-13` installs commit tooling. These are candidates for a later audit, not silent classifications in this branch.

REPORTED review finding: `spec` calls itself the sole spec mutator at `skills/spec/SKILL.md:4-6`, while model-invoked `backprop` still produces spec edits at `skills/backprop/SKILL.md:37-59`. That tension predates this branch. It is not resolved here.

REPORTED review finding: some user-invoked skills still have model-facing trigger descriptions. Examples are `skills/brand-design/SKILL.md:3` and `skills/pay/SKILL.md:4-7`. This does not change invocation reachability while the canonical disable bit is present. Description cleanup belongs to a separate writing pass.

VERIFIED strictness limits: the strict subset rejects some semantically valid YAML. A commented-out `disable-model-invocation` line in frontmatter is an error because the reserved-key scan sees the key text. The controlled key inside a block scalar description is an error for the same reason. YAML 1.1 alternate booleans such as `yes` and `TRUE` are errors. Unknown keys inside `policy` are errors, so a future OpenAI schema key requires a builder update. These are fail-closed directions: the build stops and a human fixes the file rather than a skill being silently misclassified.
