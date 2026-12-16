# Workflows

- [Agentic engineering repository protocol](~/.agents/workflows/agentic-engineering.md): read this workflow when two or more agents work on one repository outcome.
- [Agent orchestration](~/.agents/workflows/orchestration.md): how delegation and parallel agents run in this setup, with equivalents for other harnesses.
- [Coding prompts](~/.agents/workflows/coding-prompts.md): seven pasteable prompts that steer existing skills and rules. Prefer them with concrete context (failing test, last diff, invariants that must not change).
- [Trusted agent SDLC](~/.agents/workflows/trusted-agent-sdlc.md): shape the codebase agents inherit, give them verification paths, prefer mechanical checks over line-by-line review, and decide when a human still judges evidence.

# Model rule (set 2026-08-26)

- **Never use Opus 5 (`claude-opus-5`) for anything: subagents, workflows, reviews, or the main session.** When a task needs Opus, use **Opus 4.8** only. Otherwise use Sonnet or Haiku per the task.
- If a tool's model option only offers a bare `opus` alias that resolves to Opus 5, do not use it; pick Sonnet instead and say so.
- `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-4-8` is set in `~/.claude/settings.json` (2026-08-26), so in sessions started after that the `opus` alias resolves to Opus 4.8. In a session that started before it, use Sonnet instead of the alias. Full model ID `claude-opus-4-8` also works in `.claude/agents/*.md` frontmatter.

## Subagent rule (user-directed 2026-10-14)

- Use `openai-codex/gpt-6-luna` with maximum reasoning effort for every subagent, including research, implementation, and review. In OMP, select `openai-codex/gpt-6-luna:max` explicitly.
- This rule overrides model defaults and earlier Sonnet, Haiku, or Opus guidance for subagents. It does not change the main-session model.
- If the harness cannot run Luna at maximum effort, report the blocker and ask before substituting a model or lowering effort. Only an explicit user override permits a different choice.
