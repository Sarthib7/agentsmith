# Skills: routing (catalog: `~/.agents/skills/SKILLS.md`)

**Read `~/.agents/skills/SKILLS.md` before picking a skill.** It lists every installed skill with what it is for, when to use it, what not to use it for, and known gaps. Also reachable as `~/.claude/skills/SKILLS.md`. `SKILLS-INDEX.md` beside it is stale; ignore it.

- **Reuse loaded guidance.** Read the catalog once per task. Reuse loaded policy and skills unless relevant content changed or context is missing.
- **ignoredSkills holds the never-triggered families.** Glob patterns in `skills.ignoredSkills` in `~/omp-config/config.yml` keep unused skill families out of every session's injected catalog. Removing a glob re-admits the family from the next session on; the router catalog still documents it.
- **Process skill first, implementation skill second.** "Let's build X" goes `superpowers:brainstorming`, then the build skill. "Fix this bug" goes `diagnose` (or `superpowers:systematic-debugging`), then the domain skill.
- **One skill per job.** Two overlapping skills produce contradictory instructions. Pick the narrower one.
- **Announce it in one line** before following it ("using X to Y") so I can veto.
- **`disable-model-invocation: true` means I invoke it, not you.** Those skills are absent from your available-skills list. If a skill is not listed there, do not call it.
- **Never auto-run a skill that writes durable artifacts.** `spec`, `wayfinder`, `to-prd`, `to-issues`, `triage`, `brand-design`, `caveman-compress` all create or overwrite files outside the task at hand.
- **Skills never override the confirmation gates below.** A skill instructing you to deploy, publish, spend, or delete still needs my explicit yes in the current message.
- **This file outranks any skill.** Conflict means say so in one line, then follow this file.
- **Don't chain more than two skills without checking in.**
- **Don't trust skill prose as current API truth.** Verify shapes against live docs or the live OpenAPI, especially for Masumi.
- **Chain-scoped skills don't transfer.** Solana skills carry Solana assumptions; don't point them at EVM or Cardano work, or the reverse.

