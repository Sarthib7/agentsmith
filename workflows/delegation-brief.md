# Delegation brief template

Every delegated slice starts as a brief in this shape. Fill every section before spawn. A brief with an empty Pass criteria section is not delegated. The brief is the contract between orchestrator and worker: the worker owes the result and the checks, the orchestrator owes unambiguous targets and fast answers.

## Template

```md
# Task: <one-line observable outcome>

## Requirement
- Must be true when done: <behavior in user-visible terms, not implementation wishes>
- Must not change: <files, behaviors, contracts out of scope>

## From A to B
- A (now): <current behavior with evidence: file:line, command plus its output, status code>
- B (done): <exact expected behavior, including each edge case the request names>
- Path: <ordered steps. Name the files and functions to touch. Name existing helpers and repo rules that bind, so the worker reuses instead of reinventing>

## Pass criteria
- Commands and expected results:
  - `<command>` -> <expected output or exit code>
- Test cases that must pass: <named cases, at least one failure path per behavior changed>
- Static checks: <the project's check, lint, or typecheck command>
- Regression proof: <how the named check fails without the change, when applicable>

## Questions
- Any ambiguity, missing evidence, or conflict with this brief: send the orchestrator one question message and stop. Do not guess scope.
- Same operation failing three times in a row: stop and ask instead of retrying.

## Report
- Files changed, one line each.
- Checks run, with verbatim results.
- Unknowns stated as unknown, not omitted.
```

## Orchestrator rules

- Fill A from observed evidence only. An assumed "now" produces a brief that cannot be verified.
- Write pass criteria as commands a verifier can run unattended. "Tests pass" is not a criterion; the command and its expected output are.
- One owner per brief. Two briefs touching the same file are one brief, or they sequence.
- Name the slice's lane: the worktree or isolation mode the worker runs in, per the parallel lanes rule.
- Answer worker questions with a steering message that updates the brief, not with a new brief.
- Validate once on the merged state against the Pass criteria section. The brief's commands are the gate.

## Worker rules

- Read the brief fully before the first edit. The Pass criteria section is the definition of done.
- Prove each named test case and command, then report verbatim results.
- Blocked or ambiguous: ask and stop. A guessed scope is a broken contract.
