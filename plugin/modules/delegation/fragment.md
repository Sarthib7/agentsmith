# Workflows

- [Agentic engineering repository protocol](~/.agents/workflows/agentic-engineering.md): read this workflow when two or more agents work on one repository outcome.
- [Agent orchestration](~/.agents/workflows/orchestration.md): how delegation and parallel agents run in this setup, with equivalents for other harnesses.
- [Coding prompts](~/.agents/workflows/coding-prompts.md): seven pasteable prompts that steer existing skills and rules. Prefer them with concrete context (failing test, last diff, invariants that must not change).
- [Trusted agent SDLC](~/.agents/workflows/trusted-agent-sdlc.md): shape the codebase agents inherit, give them verification paths, prefer mechanical checks over line-by-line review, and decide when a human still judges evidence.
- [Delegation brief](~/.agents/workflows/delegation-brief.md): the contract template for every delegated slice: requirement, A-to-B path with evidence, runnable pass criteria, and the question-back protocol.

# Model rule (set 2026-12-23)

- **All model routing uses the Qwen Cloud subscription provider `alibaba-token-plan`.** Do not route tasks to Codex, Anthropic, xAI, Vercel, OpenRouter, or other providers unless I explicitly approve an exception for that task.
- Role map, mirrored in `~/omp-config/config.yml`: orchestrator, main session, verification and review spawns use `alibaba-token-plan/qwen4-max:xhigh`. Execution workers (default task role) use `alibaba-token-plan/qwen3.8-max:medium`. Security review uses `alibaba-token-plan/deepseek-v4.1-flash-1214:max`. Fast mechanical work (sonic, tiny, smol, triage, summaries) uses `alibaba-token-plan/qwen3.8-flash:high`. Vision uses `alibaba-token-plan/qwen3.8-max`.
- **When to use which model:** the orchestrator picks an explicit selector per spawn from the map above. Escalate hard reasoning, or a worker result that failed review, to `qwen4-max:xhigh`. Use DeepSeek only for the security and flash slots. Prefer Qwen: it is the cheapest family on the plan.
- Agent definitions carry no model pins. Roles and this guide own routing. A spawn without an explicit selector inherits the task role.
- Advisors stay disabled. If I re-enable one, it attaches to the main session only, and its roster model in `~/omp-config/WATCHDOG.yml` must stay on the subscription.
- Retired on 2026-12-23: Codex GPT-6 Luna and Astra, Anthropic Claude, Fable and Opus sourcing, xAI Grok, and Vercel MiniMax. The 2026-08-26 Opus rule is superseded by this section.

## Subagent rule (updated 2026-12-23)

- Subagents run on Qwen Cloud subscription models. The default worker selector is `alibaba-token-plan/qwen3.8-max:medium` through the task role; the orchestrator passes an explicit selector per spawn from the model rule map.
- This rule overrides the earlier Luna, Sonnet, Haiku, Opus, Grok, and MiniMax subagent guidance. It does not change the main-session model.
- If the harness cannot run the selected subscription model, report the blocker and ask before substituting a model or lowering effort. Only an explicit user override permits a different choice.
- **Briefs carry the contract.** Every delegated task uses the template in `~/.agents/workflows/delegation-brief.md`: requirement, path from now to done, pass criteria as runnable commands, and the question-back protocol. A brief with no pass criteria is not delegated.
- **Reports are structured.** Every subagent report carries its format, its word cap, and provenance markers. The brief's Report section is the contract; a prose recap without results gets sent back.

## Parallel lanes (worktree isolation)

- Every delegated feature slice runs in its own lane: one owner, one branch, one git worktree. In OMP, spawn the slice with `isolated: true` so the isolation runner prepares the worktree; outside OMP, use the `git-worktree-runner` skill.
- Fix contracts and file ownership before spawning. Lanes never edit shared files and never validate across slices mid-flight.
- Lane count equals the count of truly independent slices. Dependent work stays sequential inside one lane; do not open a lane per substep.
- The parent integrates lanes one at a time, runs the combined gate once on the merged state, then removes each lane's worktree and branch after its merge or integration. Cleanup follows the worktree skill's confirmation rules.
- Isolation covers working files, HEAD, and index. It is not an OS sandbox and grants no permissions or approvals.
