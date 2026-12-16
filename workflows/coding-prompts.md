# Coding prompts

Seven short prompts for coding agents. Paste one into a session when the matching skill or rule needs a sharper trigger. Context beats wording: attach the failing test, the last diff, and what must not change.

Source thread: [@LDT0545 on X](https://x.com/i/status/2132833939022811521).

These prompts do not replace the skills below. Use the skill for the full procedure; use the prompt to start or steer a turn.

## Context to paste

Give the agent concrete anchors whenever you have them:

| Anchor | Why it helps |
|---|---|
| Failing test, log line, or repro command | Pins the bug to an observable signal |
| Last diff or PR range | Scopes review and refactor work |
| Invariants that must not change | Blocks accidental behavior drift |
| Exact files or symbols already known | Cuts search time |

## The seven prompts

### 1. Find the real cause first

**Paste:** `find the root cause before you touch any code. explain it in 3 lines, then fix it.`

**When:** A bug report with no agreed cause yet.

**Repo home:** [`diagnosing-bugs`](../skills/diagnosing-bugs/SKILL.md), [`diagnose`](../skills/diagnose/SKILL.md). Also the reason-before-coding default in the composed rules.

### 2. Prove the bug exists

**Paste:** `write a failing test that reproduces this bug. then make it pass.`

**When:** You want the fix locked to a red test before green.

**Repo home:** [`tdd`](../skills/tdd/SKILL.md). After green, [`prove-it`](../my-skills/prove-it/SKILL.md) for the negative direction.

### 3. Plan before building

**Paste:** `make a plan in steps. wait for my ok before you edit any file.`

**When:** Non-trivial work where approval must land before edits.

**Repo home:** Visual approval and plan gates in the composed rules. [`spec-build`](../skills/spec-build/SKILL.md) for SPEC-driven plan then execute.

### 4. See the damage first

**Paste:** `list every file you'll change and why. no changes yet.`

**When:** You want blast radius before any write.

**Repo home:** Confirmation gates in the composed rules (list what changes, then wait). [`spec-build`](../skills/spec-build/SKILL.md) PLAN step lists files before execute.

### 5. Self-review

**Paste:** `review your last diff like a senior engineer who wants to reject it.`

**When:** After a change lands and before you trust it.

**Repo home:** [`code-review`](../skills/code-review/SKILL.md), [`deterministic-code-review`](../my-skills/deterministic-code-review/SKILL.md). For a cold second pass, [`fresh-eyes`](../my-skills/fresh-eyes/SKILL.md) in refute mode.

### 6. Refactor safely

**Paste:** `refactor this without changing behavior. run the tests after.`

**When:** Cleanup or reshape with no intended behavior change.

**Repo home:** [`tdd`](../skills/tdd/SKILL.md) (behavior through public seams). Stay-in-scope and feature test gates in the composed rules.

### 7. Get smarter every session

**Paste:** `add what you learned about this repo to AGENTS.md.`

**When:** A durable fact would help the next session, and it is not already recorded.

**Repo home:** [AGENTS.md hygiene](../AGENTS.md#agentsmd-hygiene) in this repository. Pruning guidance in [`writing-for-agents`](../skills/writing-for-agents/SKILL.md). For structured lessons that are not AGENTS.md lines, [`learn`](../skills/learn/SKILL.md).

## What not to do

- Do not paste all seven at once. One prompt per turn keeps the agent on one job.
- Do not grow AGENTS.md with session chatter. Short, durable facts only; prune stale lines.
- Do not treat a green suite as proof without a failing case. See `prove-it`.

For redesigning how the team trusts agent-written code (codebase memory, verification paths, mechanical checks, when humans still review), see [trusted agent SDLC](trusted-agent-sdlc.md).
