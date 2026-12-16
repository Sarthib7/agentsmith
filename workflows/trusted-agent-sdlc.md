# Trusted agent SDLC

Procedure for redesigning how a team ships with coding agents: put judgment in the codebase and in checks agents can run, so humans review evidence and outcomes rather than every line of every attempt.

Source guide: [Reinventing the SDLC around superintelligence](https://grok.com/news/reinvent-the-sdlc-around-superintelligence) (Grok Build, Lauren Tan, 14 Dec 2026).

This workflow is process guidance. It does not add runtime enforcement. Prefer existing Agentsmith skills and rules for each step.

## Goal

Agents extend whatever they find. The codebase is memory. Without hands and eyes on the running software, the engineer becomes the agent's only feedback path. Trust grows when:

1. Bad examples are hard to copy.
2. Agents can verify their own work.
3. Recurring corrections move into APIs, lints, tests, and CI instead of chat.

## Constraint pyramid (prefer the broad base)

When the same mistake returns, push the fix upward. The guide's inverted pyramid (strongest shaping first):

| Prefer first | What it is | Agentsmith home |
|---|---|---|
| Codebase | Architecture and APIs that make the good path natural | [`improve-codebase-architecture`](../skills/improve-codebase-architecture/SKILL.md), [`ponytail`](../skills/ponytail/SKILL.md) |
| Static analysis | Lints, types, compilers, tests, CI | Feature test gate and CI-first rules in composed policy; [`tdd`](../skills/tdd/SKILL.md), [`prove-it`](../my-skills/prove-it/SKILL.md) |
| Verification | Runtime and formal checks agents can run | [`diagnosing-bugs`](../skills/diagnosing-bugs/SKILL.md), stage verification in composed policy |
| Prose | Rules, skills, `AGENTS.md` | [AGENTS.md hygiene](../AGENTS.md#agentsmd-hygiene), [`writing-for-agents`](../skills/writing-for-agents/SKILL.md), [coding prompts](coding-prompts.md) |
| Human review | Comments that live only in a person's head | [`code-review`](../skills/code-review/SKILL.md), [`fresh-eyes`](../my-skills/fresh-eyes/SKILL.md) |

Advice in prose can be ignored. A failing CI check cannot. Keep `AGENTS.md` short; ablate rules that do nothing (see step 6).

## Procedure

### 1. Shape the codebase agents inherit

**Do:**

1. Ask the people who know the codebase what they would remove if they had a week with no feature work.
2. Pick a recent agent change you corrected. Find what the agent copied (files it read, the example that led it astray). Fix that example before writing another instruction.
3. Watch agents at work: when a bad change lands, trace it to the pattern or API that made the wrong approach easy.
4. Prefer a mechanical constraint (lint, type, API shape) or a refactor that removes the bad path. After cleanup, enforce the rule in CI. Do not leave suppressions that agents will copy.

**Map:** [`improve-codebase-architecture`](../skills/improve-codebase-architecture/SKILL.md), [`ponytail`](../skills/ponytail/SKILL.md), coding prompts items 6 and 7, AGENTS.md hygiene.

### 2. Build one verification path agents can run

**Do:**

1. Choose a product area agents touch often.
2. Give a reliable way to launch the app, reach that area, and capture evidence of what happened.
3. Prefer a small CLI (or script) that drives the app and records evidence over long click instructions. Add a map of how to reach product surfaces so the agent does not test the wrong path.
4. Ask an agent unfamiliar with the setup to use the path. Fix gaps until it works without a human as the interface.

**Map:** [`diagnosing-bugs`](../skills/diagnosing-bugs/SKILL.md) Phase 1 (tight feedback loop), [`agent-browser`](../skills/agent-browser/SKILL.md) when the path is a UI, composed "Feature test gate" and "Stage verification by exposure".

### 3. Specify evidence before the fix

**Do:**

1. Before implementation, decide what would convince an engineer the change worked (fixture output, failing then passing test, trace, recording of a user flow, or post-deploy signal).
2. Have the agent produce that artifact as part of the work.
3. If the evidence is weak, improve the tools or narrow the entrusted work. Do not treat "tests passed" alone as enough when a human would have needed more.

**Map:** coding prompts items 1 and 2, [`tdd`](../skills/tdd/SKILL.md), [`prove-it`](../my-skills/prove-it/SKILL.md), composed written-records rules (quote evidence, green suite proves tests pass only).

### 4. Layer formal checks only where they pay

**Do:**

1. For state-heavy user flows and complex algorithms where ordinary tests miss subtle bugs, consider formal methods or property-based checks agents can author and run.
2. Layer them onto existing static analysis and runtime checks. Do not replace those layers.
3. Skip formal models for simple product code when lints, unit tests, and runtime verification already catch mistakes at lower cost.
4. Prefer artifacts a human can judge (for example a model or statechart of intended behavior) alongside runtime evidence.

**Map:** composed stage verification; [`spec`](../skills/spec/SKILL.md) / cavekit when invariants belong in SPEC.md. This repo does not ship a formal-methods skill; pick tools that fit the stack when the team chooses this layer.

### 5. Decide when a human still reviews

**Human reviews:**

- The evidence artifact and whether it matches the agreed bar.
- Design and API changes that reshape what future agents will copy.
- Work with incomplete information (for example distributed changes that need traffic or observability after deploy).
- Recurring failures: whether the environment (example, lint, API) should change instead of another chat correction.

**Humans need not line-review every attempt when:**

- The verification path ran and produced the agreed evidence.
- Mechanical checks (lint, types, tests, CI) cover the recurring class of mistake.
- Scope stayed inside an entrusted slice the team already watches.

**Map:** [`code-review`](../skills/code-review/SKILL.md), [`deterministic-code-review`](../my-skills/deterministic-code-review/SKILL.md), [`fresh-eyes`](../my-skills/fresh-eyes/SKILL.md), coding prompts item 5, orchestration parent validation in [`orchestration`](orchestration.md).

### 6. Move recurring corrections up the pyramid

**Do:**

1. When the same review comment repeats, ask whether it belongs in prose at all.
2. Prefer: change the API or structure, add a lint or test, enforce in CI, then delete obsolete advice.
3. Ablate rules and skills: turn one off, run representative tasks with and without it, compare. Keep what changes behavior; remove or relocate what does not. Use [`harness-experiment`](harness-experiment.md) only after an explicit request to compare instruction variants.
4. If rules contradict each other or describe code that no longer exists, prune hard (rule bankruptcy), then rebuild from what ablation still supports.

**Map:** AGENTS.md hygiene, [`writing-for-agents`](../skills/writing-for-agents/SKILL.md) pruning, [`learn`](../skills/learn/SKILL.md) prune/export, [`harness-experiment`](harness-experiment.md).

### 7. Grow a small loop you can trust

**Do:**

1. Start small enough to understand: agents triage reports and bring findings, or agents own one internal tool end to end.
2. Add proposed fixes only after investigations prove reliable.
3. After release, check whether the fix holds when the product feedback path allows it.
4. On every recurring failure, change the environment (remove the bad example, add a rejecting check) so tomorrow's agents inherit a different codebase.

**Map:** [`agentic-engineering`](agentic-engineering.md) for multi-agent ownership, [`orchestration`](orchestration.md) for typed delegation and parent verification, [`diagnosing-bugs`](../skills/diagnosing-bugs/SKILL.md) for reproduce-then-fix, [`backprop`](../skills/backprop/SKILL.md) when a new invariant should stick in SPEC.md.

## Working with coding prompts

Use [coding prompts](coding-prompts.md) inside this workflow:

| Prompt | Where it fits |
|---|---|
| Root cause first | Before shaping a fix or environment change |
| Failing test then pass | Evidence bar for many code changes |
| Plan / file list before edits | Blast radius when reshaping APIs or removing patterns |
| Self-review | After an agent attempt, before trusting the evidence |
| Safe refactor | Removing bad examples without behavior change |
| AGENTS.md lesson | Only for durable facts; prefer a lint or API when the correction must bind |

## What this workflow is not

- Not a claim that agents replace human judgment.
- Not a requirement to adopt formal methods on every change.
- Not a product-specific bot or cloud agent setup. The guide's Slack-to-agent example is one shape of a feedback loop; use whatever intake your team already has.
