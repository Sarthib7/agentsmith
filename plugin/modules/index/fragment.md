# Global agent policy

Canonical source: /Users/sarthiborkar/AGENTS.md. All harness entrypoints MUST symlink to this file.

## Configuration and document index

- Global policy: this file. It governs cross-harness behavior.
- Skill router: ~/.agents/skills/SKILLS.md. Read the selected skill at ~/.agents/skills/<name>/SKILL.md.
- Repository coordination: ~/.agents/workflows/agentic-engineering.md. Use when two or more agents share one repository outcome.
- OMP orchestration: ~/.agents/workflows/orchestration.md. Use for typed subagent batches and handoffs.
- OMP runtime and model roles: ~/omp-config/config.yml. Runtime settings remain separate from policy.
- OMP advisor rules: ~/omp-config/WATCHDOG.yml. Read before changing reviewer roles or instructions.
- OMP agent definitions: ~/omp-config/agents/*.md. Read the selected definition before dispatch.
- OMP commands: ~/omp-config/commands/*.md. Read the matching command file before invoking it.
- Claude runtime settings: ~/.claude/settings.json. Runtime settings remain separate from policy.
- Project memory: ~/.omp/agent/memories/sharpshooter/<project>/state.json. Read only the matching project's memory.
- Reference notes: ~/Desktop/learnings.md and ~/Desktop/learnings1.md. These are source notes, not active policy.

Read linked material only when its trigger matches the task. Keep each policy in one authoritative file.

