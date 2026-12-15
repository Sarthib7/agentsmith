# Skill index

206 skills across 5 catalog sections.
Generated from `skills/*/SKILL.md` and `my-skills/*/SKILL.md`. Do not edit by hand.

Install one by its declared name:

```bash
npx skills add Sarthib7/agentsmith --full-depth --skill <name>
```

Read one without installing it:

```bash
npx skills use Sarthib7/agentsmith@<name> --full-depth
```

<a id="rules"></a>

## Agent setup <sub>(58)</sub>

Response preferences, session control, and skill setup. Check each skill for its trigger.

### Output rules <sub>(10)</sub>

How the agent talks. Compression and ordering, applied to every response.

| Skill | What it does |
|---|---|
| [`adhd`](my-skills/adhd/SKILL.md) | Parallel divergent ideation for coding agents. |
| [`cavecrew`](skills/cavecrew/SKILL.md) | Decision guide for delegating to caveman-style subagents. |
| [`caveman`](skills/caveman/SKILL.md) | Ultra-compressed communication mode. |
| [`caveman-commit`](skills/caveman-commit/SKILL.md) | Ultra-compressed commit message generator. |
| [`caveman-compress`](skills/caveman-compress/SKILL.md) | Compress natural language memory files (CLAUDE.md, todos, preferences) into caveman format to save input tokens. |
| [`caveman-help`](skills/caveman-help/SKILL.md) | Quick-reference card for all caveman modes, skills, and commands. |
| [`caveman-review`](skills/caveman-review/SKILL.md) | Ultra-compressed code review comments. |
| [`caveman-stats`](skills/caveman-stats/SKILL.md) | Show real token usage and estimated savings for the current session. |
| [`i-have-adhd`](skills/i-have-adhd/SKILL.md) | Shape output for a reader with ADHD: lead with the next action, number multi-step work, restate state across turns, suppress tangents, give specific time estimates, make wins… |
| [`wait-what`](skills/wait-what/SKILL.md) | Stop. |

### Code minimalism <sub>(6)</sub>

YAGNI enforced on every coding task. What gets built, not how the agent talks.

| Skill | What it does |
|---|---|
| [`ponytail`](skills/ponytail/SKILL.md) | Forces the laziest solution that actually works, simplest, shortest, most minimal. |
| [`ponytail-audit`](skills/ponytail-audit/SKILL.md) | Whole-repo audit for over-engineering. |
| [`ponytail-debt`](skills/ponytail-debt/SKILL.md) | Harvest every `ponytail:` comment in the codebase into a debt ledger, so the deliberate shortcuts and deferrals ponytail leaves behind get tracked instead of rotting into "later… |
| [`ponytail-gain`](skills/ponytail-gain/SKILL.md) | Show ponytail's measured impact as a compact scoreboard: less code, less cost, more speed, from the benchmark medians. |
| [`ponytail-help`](skills/ponytail-help/SKILL.md) | Quick-reference card for all ponytail modes, skills, and commands. |
| [`ponytail-review`](skills/ponytail-review/SKILL.md) | Code review focused exclusively on over-engineering. |

### Session control <sub>(11)</sub>

Finding the right skill, widening the frame, carrying state between sessions.

| Skill | What it does |
|---|---|
| [`ask-matt`](skills/ask-matt/SKILL.md) | Ask which skill or flow fits your situation. |
| [`claude-handoff`](skills/claude-handoff/SKILL.md) | Hand the current conversation off to a fresh background agent that picks up the work immediately. |
| [`handoff`](skills/handoff/SKILL.md) | Compact the current conversation into a handoff document for another agent to pick up. |
| [`learn`](skills/learn/SKILL.md) | Manage project learnings across sessions. |
| [`navigate-skills`](skills/navigate-skills/SKILL.md) | Meta skill — browse all installed solana-new skills, repos, and MCPs to find the right tool for any task |
| [`research-url`](my-skills/research-url/SKILL.md) | Research a URL (repo, gist, article, doc) with one dedicated subagent per URL, producing a fixed-format distilled report plus entries in the project learnings file. |
| [`retro`](skills/retro/SKILL.md) | Conduct a retrospective on a coding session. |
| [`skill-menu`](skills/skill-menu/SKILL.md) | Use when the user asks to list, choose, or explicitly invoke skills with skill:<name>; loads local skill files on demand. |
| [`teach`](skills/teach/SKILL.md) | Teach the user a new skill or concept, within this workspace. |
| [`using-superpowers`](skills/using-superpowers/SKILL.md) | Use when starting any conversation - establishes how to find and use skills, requiring Skill tool invocation before ANY response including clarifying questions |
| [`zoom-out`](skills/zoom-out/SKILL.md) | Tell the agent to zoom out and give broader context or a higher-level perspective. |

### Skill authoring <sub>(4)</sub>

Writing and maintaining skills themselves.

| Skill | What it does |
|---|---|
| [`setup-matt-pocock-skills`](skills/setup-matt-pocock-skills/SKILL.md) | Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. |
| [`skill-creator`](skills/skill-creator/SKILL.md) | Create new skills, modify and improve existing skills, and measure skill performance. |
| [`write-a-skill`](skills/write-a-skill/SKILL.md) | Create new agent skills with proper structure, progressive disclosure, and bundled resources. |
| [`writing-for-agents`](skills/writing-for-agents/SKILL.md) | Writing documents for agents. |

### pstack mode and help <sub>(3)</sub>

Lauren Tan's poteto-mode entrypoint, setup, and help. Collected from cursor/plugins/pstack.

| Skill | What it does |
|---|---|
| [`poteto-help`](skills/poteto-help/SKILL.md) | Guides users through pstack setup, /poteto-mode, and picking the skill, playbook, or principle for a task. |
| [`poteto-mode`](skills/poteto-mode/SKILL.md) | poteto's agent style for concise, detailed responses, deliberate subagents, unslopped prose, simple code, and verified work. |
| [`setup-pstack`](skills/setup-pstack/SKILL.md) | Configure which models pstack uses per role and at what reasoning budget. |

### pstack principles <sub>(24)</sub>

Named principles that poteto-mode cites. Collected from cursor/plugins/pstack.

| Skill | What it does |
|---|---|
| [`principle-attack-the-premise`](skills/principle-attack-the-premise/SKILL.md) | Apply when two or more fixes that share one premise have failed the same gate. |
| [`principle-boundary-discipline`](skills/principle-boundary-discipline/SKILL.md) | Apply when wiring validation, error handling, or framework adapters. |
| [`principle-build-the-lever`](skills/principle-build-the-lever/SKILL.md) | Apply to any non-trivial work, not just bulk work: edits, migrations, analyses, checks. |
| [`principle-encode-lessons-in-structure`](skills/principle-encode-lessons-in-structure/SKILL.md) | Apply when you catch yourself writing the same instruction a second time, or notice a recurring correction. |
| [`principle-exhaust-the-design-space`](skills/principle-exhaust-the-design-space/SKILL.md) | Apply when facing a novel UI interaction or architectural decision with no precedent in the codebase. |
| [`principle-experience-first`](skills/principle-experience-first/SKILL.md) | Apply when product, UX, or feature-scope tradeoffs come up. |
| [`principle-explain-the-number`](skills/principle-explain-the-number/SKILL.md) | Apply before you measure, and before you trust, report, or act on a number you measured: a speedup, a regression, a throughput, a latency, or an eval result. |
| [`principle-fix-root-causes`](skills/principle-fix-root-causes/SKILL.md) | Apply when debugging. |
| [`principle-foundational-thinking`](skills/principle-foundational-thinking/SKILL.md) | Apply before writing logic: choosing core types and data structures, sequencing scaffold-vs-feature work, asking what concurrent actors share. |
| [`principle-guard-the-context-window`](skills/principle-guard-the-context-window/SKILL.md) | Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. |
| [`principle-laziness-protocol`](skills/principle-laziness-protocol/SKILL.md) | Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. |
| [`principle-make-operations-idempotent`](skills/principle-make-operations-idempotent/SKILL.md) | Apply when designing commands, lifecycle steps, or processing loops that run amid crashes, restarts, and retries. |
| [`principle-migrate-callers-then-delete-legacy-apis`](skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | Apply when introducing a new internal API while old callers still exist. |
| [`principle-minimize-reader-load`](skills/principle-minimize-reader-load/SKILL.md) | Apply when reviewing or shaping code that's hard to trace. |
| [`principle-model-the-domain`](skills/principle-model-the-domain/SKILL.md) | Apply when writing stateful logic, or when code branches a lot or repeats a shape assumption across files. |
| [`principle-never-block-on-the-human`](skills/principle-never-block-on-the-human/SKILL.md) | Apply when tempted to ask 'should I do X?' on reversible work. |
| [`principle-outcome-oriented-execution`](skills/principle-outcome-oriented-execution/SKILL.md) | Apply during planned rewrites and migrations with explicit phase boundaries. |
| [`principle-prove-it-works`](skills/principle-prove-it-works/SKILL.md) | Apply after completing a task, before declaring done. |
| [`principle-redesign-from-first-principles`](skills/principle-redesign-from-first-principles/SKILL.md) | Apply when integrating a new requirement into an existing design. |
| [`principle-separate-before-serializing-shared-state`](skills/principle-separate-before-serializing-shared-state/SKILL.md) | Apply when concurrent actors might write to the same file, branch, key, or state object. |
| [`principle-sequence-verifiable-units`](skills/principle-sequence-verifiable-units/SKILL.md) | Apply to multi-step work (sweeps, migrations, runs of similar edits) and to how you stack commits and PRs. |
| [`principle-subtract-before-you-add`](skills/principle-subtract-before-you-add/SKILL.md) | Apply when sequencing an addition, refactor, or rewrite. |
| [`principle-test-behavior-not-implementation`](skills/principle-test-behavior-not-implementation/SKILL.md) | Apply when you write, change, or keep a test. |
| [`principle-type-system-discipline`](skills/principle-type-system-discipline/SKILL.md) | Apply when designing types, reviewing a function signature, or writing code in any statically-typed language. |

<a id="coding"></a>

## Coding <sub>(106)</sub>

Writing, reviewing, and shipping code. Chain-agnostic.

### Spec-driven development <sub>(8)</sub>

SPEC.md as source of truth: distill it, build against it, check drift, feed every bug back in.

| Skill | What it does |
|---|---|
| [`backprop`](skills/backprop/SKILL.md) | Bug → spec protocol. |
| [`check`](skills/check/SKILL.md) | Read-only drift detector. |
| [`implement`](skills/implement/SKILL.md) | Implement a piece of work based on a spec or set of tickets. |
| [`implement-spec`](skills/implement-spec/SKILL.md) | Implement a specification in code. |
| [`spec`](skills/spec/SKILL.md) | Create, amend, or backprop bugs into SPEC.md at repo root. |
| [`build` <sub>(dir `spec-build`)</sub>](skills/spec-build/SKILL.md) | Plan-then-execute implementation against SPEC.md. |
| [`to-spec`](skills/to-spec/SKILL.md) | Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed. |
| [`wayfinder`](skills/wayfinder/SKILL.md) | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the… |

### Review and verification <sub>(15)</sub>

Catching what you got wrong before someone else does, and proving fixes actually hold.

| Skill | What it does |
|---|---|
| [`bench-it`](my-skills/bench-it/SKILL.md) | Benchmark a product claim against a named baseline or competitor. |
| [`code-review`](skills/code-review/SKILL.md) | Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec… |
| [`cso`](skills/cso/SKILL.md) | Chief Security Officer mode. |
| [`deterministic-code-review`](my-skills/deterministic-code-review/SKILL.md) | Reviews code changes with deterministic scope selection, isolated review units, evidence-backed findings, exact line anchoring, and a final falsification pass. |
| [`diagnose`](skills/diagnose/SKILL.md) | Disciplined diagnosis loop for hard bugs and performance regressions. |
| [`diagnosing-bugs`](skills/diagnosing-bugs/SKILL.md) | Diagnosis loop for hard bugs and performance regressions. |
| [`followup-review`](my-skills/followup-review/SKILL.md) | Re-review a pull request after the author has pushed fixes for your earlier findings. |
| [`fresh-eyes`](my-skills/fresh-eyes/SKILL.md) | Get a second opinion from a subagent that has none of your context, either to independently corroborate a diagnosis or to adversarially break your work. |
| [`harness-experiment`](skills/harness-experiment/SKILL.md) | Use when the user explicitly requests a bounded harness experiment comparing one instruction variant with its unchanged baseline. |
| [`improve`](skills/improve/SKILL.md) | Survey any codebase as a senior advisor and produce prioritized, self-contained implementation plans for OTHER models/agents to execute. |
| [`improve-codebase-architecture`](skills/improve-codebase-architecture/SKILL.md) | Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick. |
| [`prove-it`](my-skills/prove-it/SKILL.md) | Verify a change in both directions before claiming it works. |
| [`review`](skills/review/SKILL.md) | Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes — Standards (does the code follow this repo's documented coding standards?) and Spec… |
| [`review-and-iterate`](skills/review-and-iterate/SKILL.md) | Review Solana project code for quality, security, and production readiness. |
| [`tdd`](skills/tdd/SKILL.md) | Test-driven development. |

### Architecture and domain modeling <sub>(5)</sub>

Design module interfaces and define the language used in a codebase.

| Skill | What it does |
|---|---|
| [`architect`](skills/architect/SKILL.md) | Sketch types, signatures, and module structure before code, then stay in the loop while implementation fills in. |
| [`codebase-design`](skills/codebase-design/SKILL.md) | Shared vocabulary for designing deep modules. |
| [`domain-modeling`](skills/domain-modeling/SKILL.md) | Build and sharpen a project's domain model. |
| [`setup-ts-deep-modules`](skills/setup-ts-deep-modules/SKILL.md) | Wire dependency-cruiser into a TypeScript repo so each package is a deep module, with implementation hidden in subfolders and reachable only through its entry-point files. |
| [`typescript-best-practices`](skills/typescript-best-practices/SKILL.md) | TypeScript best practices. |

### pstack investigation and review <sub>(26)</sub>

How/why probes, blast-radius, interrogation, and parallel review. Collected from cursor/plugins/pstack.

| Skill | What it does |
|---|---|
| [`arena`](skills/arena/SKILL.md) | Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. |
| [`automate-me`](skills/automate-me/SKILL.md) | Use for \"automate me\", \"create/update/refresh my -mode skill\", \"turn/capture my preferences or working style into a skill\", or wanting agents to follow how the user works. |
| [`benchmark-checklist`](skills/benchmark-checklist/SKILL.md) | Vet a perf measurement (limiter, tuning, limits, errors, repeatability, relevance, and whether the work happened) before you report or act on it. |
| [`blast-radius`](skills/blast-radius/SKILL.md) | Find what a change could break somewhere else before it ships, beyond the diff, and prove the one fact it's safe because of by running real code instead of writing it up. |
| [`bro`](skills/bro/SKILL.md) | Restate the last message in plain human language, with no jargon. |
| [`correct`](skills/correct/SKILL.md) | Find the mistakes agents keep repeating in this repo and make each one impossible. |
| [`create-formal-verification-skill`](skills/create-formal-verification-skill/SKILL.md) | Generate a project-local skill that formally verifies the code where a bug costs the most and tests reach the least, in any language, with whichever verification tool fits. |
| [`create-verification-skill`](skills/create-verification-skill/SKILL.md) | Generate a project-local verification skill that drives your app the way a user does — any language, framework, or platform. |
| [`figure-it-out`](skills/figure-it-out/SKILL.md) | Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews after stepping away. |
| [`how`](skills/how/SKILL.md) | Use for \"how does X work\", code walkthroughs before changing something, and placement / ownership / layering questions (\"where should this live\", \"which package owns this\",… |
| [`in-your-own-words`](skills/in-your-own-words/SKILL.md) | Restate in your own words what you think the user's goals are and what problem they're trying to solve. |
| [`interrogate`](skills/interrogate/SKILL.md) | Use for \"interrogate\", \"adversarial review\", \"multi-model review\", \"challenge this\", \"stress test this code\", \"find blind spots\", or \"tear this apart\". |
| [`ketchup`](skills/ketchup/SKILL.md) | Catch the user up on what changed in this chat since their last message, in plain words and small visuals. |
| [`ketchup-video`](skills/ketchup-video/SKILL.md) | Catch the user up like /ketchup, with a short subtitled video of slides for what happened and the waiting calls as text under it. |
| [`maintain-formal-verification-skill`](skills/maintain-formal-verification-skill/SKILL.md) | Bring a project's formal verification back in line with the code after the code changes: find the commits that touched verified code, update the model, harness, or properties to… |
| [`maintain-verification-skill`](skills/maintain-verification-skill/SKILL.md) | Periodic pass that keeps a project's verification skill and feature map honest: parallel source readers per feature, one live session driving every feature, at most one PR of… |
| [`make-bot-ui`](skills/make-bot-ui/SKILL.md) | Use when building a custom UI (page, dashboard, buttons) that should wake a Grok Bot over a webhook, when the user must provide a webhook sender key, or when exposing that UI on… |
| [`no-comments`](skills/no-comments/SKILL.md) | Spawn Comment Sicko, fix accepted findings, and offer encodings for claimed constraints. |
| [`recall`](skills/recall/SKILL.md) | Reconstruct your recent working context from your own chat history, live state, and the shared record (user reports, prior fixes, incidents), then hand back a tight current-state… |
| [`reflect`](skills/reflect/SKILL.md) | Mine the active transcript for durable learnings and route each to a concrete edit on an existing skill. |
| [`reframe`](skills/reframe/SKILL.md) | Teach the expert words for what the operator is building, borrow words from neighboring fields that solved the same problem, then rewrite their description with them. |
| [`sharpen`](skills/sharpen/SKILL.md) | Make a task deeper, not bigger, then rewrite the prompt. |
| [`show-me-your-work`](skills/show-me-your-work/SKILL.md) | Keep a reviewable decision trail for long-running or unattended work: a TSV log with one row per decision (what, why, evidence, result). |
| [`statechart`](skills/statechart/SKILL.md) | Check a TLA+ model with TLC or a Lean 4 proof and draw it as Mermaid. |
| [`swarm`](skills/swarm/SKILL.md) | Fan out N parallel workers, drain them, and return one report. |
| [`why`](skills/why/SKILL.md) | Use for 'why does X work this way', 'why we picked Y', design rationale, regressions, postmortems, or data-backed thresholds. |

### Planning and issue tracking <sub>(11)</sub>

Stress-testing a plan before writing code, then turning it into trackable work.

| Skill | What it does |
|---|---|
| [`grill-me`](skills/grill-me/SKILL.md) | A relentless interview to sharpen a plan or design. |
| [`grill-with-docs`](skills/grill-with-docs/SKILL.md) | A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go. |
| [`grilling`](skills/grilling/SKILL.md) | Grill the user relentlessly about a plan, decision, or idea. |
| [`loop-me`](skills/loop-me/SKILL.md) | Grill me about specs for the workflows I want to build, within this workspace. |
| [`prototype`](skills/prototype/SKILL.md) | Build a throwaway prototype to answer a design question. |
| [`to-issues`](skills/to-issues/SKILL.md) | Break a plan, spec, or PRD into independently-grabbable issues on the project issue tracker using tracer-bullet vertical slices. |
| [`to-prd`](skills/to-prd/SKILL.md) | Turn the current conversation context into a PRD and publish it to the project issue tracker. |
| [`to-questionnaire`](skills/to-questionnaire/SKILL.md) | Turn a decision you can't fully answer into a questionnaire for someone else to fill in. |
| [`to-tickets`](skills/to-tickets/SKILL.md) | Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one… |
| [`triage`](skills/triage/SKILL.md) | Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs. |
| [`wizard`](skills/wizard/SKILL.md) | Generate an interactive bash wizard that walks a human through steps only they can perform. |

### Frontend <sub>(3)</sub>

React and Next.js architecture, plus interface craft.

| Skill | What it does |
|---|---|
| [`frontend-architect`](skills/frontend-architect/SKILL.md) | Expert frontend architecture and UI engineering for React, Next.js/App Router, TypeScript, Tailwind, shadcn/ui, accessibility, performance, design systems, Web3 transaction UX,… |
| [`frontend-design-guidelines`](skills/frontend-design-guidelines/SKILL.md) | Apply high-quality web interface design rules when building, reviewing, or styling frontend code. |
| [`impeccable`](skills/impeccable/SKILL.md) | Use when the user wants to design, redesign, shape, critique, audit, polish, clarify, distill, harden, optimize, adapt, animate, colorize, extract, or otherwise improve a… |

### Backend and databases <sub>(3)</sub>

APIs, Postgres, and Supabase.

| Skill | What it does |
|---|---|
| [`backend-specialist`](skills/backend-specialist/SKILL.md) | Expert backend engineering playbook for APIs, databases, auth, distributed systems, observability, performance, and production hardening. |
| [`supabase`](skills/supabase/SKILL.md) | Use when doing ANY task involving Supabase. |
| [`supabase-postgres-best-practices`](skills/supabase-postgres-best-practices/SKILL.md) | Postgres performance optimization and best practices from Supabase. |

### Deployment <sub>(22)</sub>

Render and Railway. Blueprints, services, domains, and what to do when a deploy fails.

| Skill | What it does |
|---|---|
| [`render-background-workers`](skills/render-background-workers/SKILL.md) | Sets up and configures background workers on Render for queue-based job processing. |
| [`render-blueprints`](skills/render-blueprints/SKILL.md) | Authors and validates render.yaml Blueprints for Render infrastructure. |
| [`render-cli`](skills/render-cli/SKILL.md) | Installs and uses the Render CLI for deploys, logs, SSH, psql, Blueprint validation, and automation. |
| [`render-cron-jobs`](skills/render-cron-jobs/SKILL.md) | Configures and troubleshoots scheduled tasks on Render using cron job services. |
| [`render-debug`](skills/render-debug/SKILL.md) | Debug failed Render deployments by analyzing logs, metrics, and database state. |
| [`render-deploy`](skills/render-deploy/SKILL.md) | Deploy applications to Render by analyzing codebases, generating render.yaml Blueprints, and providing Dashboard deeplinks. |
| [`render-disks`](skills/render-disks/SKILL.md) | Attaches and manages persistent disks on Render services—mount paths, sizing, snapshots, file transfers, and single-instance constraints. |
| [`render-docker`](skills/render-docker/SKILL.md) | Builds and deploys Docker containers on Render—Dockerfiles, multi-stage builds, Blueprint Docker fields, private registries, layer caching, and platform constraints. |
| [`render-domains`](skills/render-domains/SKILL.md) | Configures custom domains and TLS certificates on Render—DNS setup, CNAME records, apex domains, wildcard domains, and certificate troubleshooting. |
| [`render-env-vars`](skills/render-env-vars/SKILL.md) | Configures environment variables, secrets, and env groups on Render. |
| [`render-keyvalue`](skills/render-keyvalue/SKILL.md) | Provisions and configures Render Key Value (Redis-compatible Valkey 8) instances for caching, session storage, and job queues. |
| [`render-mcp`](skills/render-mcp/SKILL.md) | Connects and configures the Render MCP server for AI coding tools—setup per tool (Cursor, Claude Code, Codex), authentication, workspace selection, tool catalog, and… |
| [`render-migrate-from-heroku`](skills/render-migrate-from-heroku/SKILL.md) | Migrate from Heroku to Render by reading local project files and generating equivalent Render services. |
| [`render-monitor`](skills/render-monitor/SKILL.md) | Monitor Render services in real-time. |
| [`render-networking`](skills/render-networking/SKILL.md) | Connects Render services over the private network—internal DNS, service discovery, and cross-service communication. |
| [`render-postgres`](skills/render-postgres/SKILL.md) | Sets up and optimizes Managed PostgreSQL on Render—connection strings (internal vs external), creation constraints, storage autoscaling, connection limits, high availability,… |
| [`render-private-services`](skills/render-private-services/SKILL.md) | Configures Render private services—internal-only apps that accept traffic exclusively from other Render services over the private network. |
| [`render-scaling`](skills/render-scaling/SKILL.md) | Scales Render services—configures autoscaling targets, chooses instance types, sets manual instance counts, and optimizes cost. |
| [`render-static-sites`](skills/render-static-sites/SKILL.md) | Deploys and configures static sites on Render's global CDN—build commands, publish paths, SPA routing, redirects, custom headers, and PR previews. |
| [`render-web-services`](skills/render-web-services/SKILL.md) | Configures Render web services—port binding, TLS, health checks, custom domains, auto-deploy, PR previews, persistent disks, and deploy lifecycle. |
| [`render-workflows`](skills/render-workflows/SKILL.md) | Sets up, develops, tests, and deploys Render Workflows. |
| [`use-railway`](skills/use-railway/SKILL.md) | Operate Railway infrastructure: create projects, provision services and databases, manage object storage buckets, deploy code, configure environments and variables, manage… |

### Documentation lookup <sub>(3)</sub>

Fetching current API docs instead of guessing from training data.

| Skill | What it does |
|---|---|
| [`find-docs`](skills/find-docs/SKILL.md) | Retrieves up-to-date documentation, API references, and code examples for any developer technology. |
| [`openai-docs`](skills/openai-docs/SKILL.md) | Use when the user asks how to build with OpenAI products or APIs and needs up-to-date official documentation with citations (for example: Codex, Responses API, Chat Completions,… |
| [`research`](skills/research/SKILL.md) | Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. |

### Tooling <sub>(10)</sub>

Hooks, pre-commit, migrations, and the tools the agent drives outside a codebase.

| Skill | What it does |
|---|---|
| [`agent-browser`](skills/agent-browser/SKILL.md) | Browser automation CLI for AI agents. |
| [`collab-canvas`](skills/collab-canvas/SKILL.md) | Control Collaborator's spatial canvas from the terminal. |
| [`git-guardrails-claude-code`](skills/git-guardrails-claude-code/SKILL.md) | Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute. |
| [`git-worktree-runner`](my-skills/git-worktree-runner/SKILL.md) | Manages isolated development worktrees with git gtr, including creation, validation, command execution, tool launch, and safe cleanup. |
| [`janitor`](skills/janitor/SKILL.md) | Performs a read-only, platform-aware audit of cache and temporary storage, then reports cleanup candidates with measured sizes and risk notes. |
| [`migrate-to-shoehorn`](skills/migrate-to-shoehorn/SKILL.md) | Migrate test files from `as` type assertions to @total-typescript/shoehorn. |
| [`obsidian-vault`](skills/obsidian-vault/SKILL.md) | Search, create, and manage notes in the Obsidian vault with wikilinks and index notes. |
| [`resolving-merge-conflicts`](skills/resolving-merge-conflicts/SKILL.md) | Use when you need to resolve an in-progress git merge/rebase conflict. |
| [`scaffold-exercises`](skills/scaffold-exercises/SKILL.md) | Create exercise directory structures with sections, problems, solutions, and explainers that pass linting. |
| [`setup-pre-commit`](skills/setup-pre-commit/SKILL.md) | Set up Husky pre-commit hooks with lint-staged (Prettier), type checking, and tests in the current repo. |

<a id="crypto"></a>

## Crypto <sub>(25)</sub>

Blockchain work: Solana, EVM, and agent payment rails.

### Solana engineering <sub>(6)</sub>

Program development, debugging, and the road to mainnet.

| Skill | What it does |
|---|---|
| [`debug-program`](skills/debug-program/SKILL.md) | Help a developer debug a failing Solana program or transaction. |
| [`deploy-to-mainnet`](skills/deploy-to-mainnet/SKILL.md) | Guide a Solana project from devnet to mainnet production deployment. |
| [`solana-beginner`](skills/solana-beginner/SKILL.md) | Teach Solana fundamentals to developers new to the ecosystem. |
| [`solana-dev`](skills/solana-dev/SKILL.md) | Use when user asks to "build a Solana dapp", "write an Anchor program", "create a token", "debug Solana errors", "set up wallet connection", "test my Solana program", "deploy to… |
| [`solana-dev-expert`](skills/solana-dev-expert/SKILL.md) | Expert guidance on Solana blockchain development including Anchor framework, SPL token creation, NFT minting (Metaplex Core, cNFTs, Token-2022), DeFi protocol integration, wallet… |
| [`virtual-solana-incubator`](skills/virtual-solana-incubator/SKILL.md) | Deep technical Solana bootcamp — SVM architecture, Rust patterns, program development. |

### Solana build guides <sub>(6)</sub>

Walkthrough playbooks that decide what to build and in what order.

| Skill | What it does |
|---|---|
| [`build-data-pipeline`](skills/build-data-pipeline/SKILL.md) | Guide a developer through building a Solana data pipeline or indexer. |
| [`build-defi-protocol`](skills/build-defi-protocol/SKILL.md) | Guide a developer through building a DeFi protocol on Solana. |
| [`build-mobile`](skills/build-mobile/SKILL.md) | Guide a developer through building a Solana mobile app. |
| [`build-with-claude`](skills/build-with-claude/SKILL.md) | Guide a developer through building their Solana MVP step by step using Claude Code. |
| [`launch-token`](skills/launch-token/SKILL.md) | Guide a developer through launching a token on Solana. |
| [`scaffold-project`](skills/scaffold-project/SKILL.md) | Set up a complete Solana project workspace from a validated idea. |

### EVM <sub>(2)</sub>

Solidity, Foundry, and EVM protocol work.

| Skill | What it does |
|---|---|
| [`ethskills`](skills/ethskills/SKILL.md) | Use when a request involves Ethereum, the EVM, or blockchain systems. |
| [`evm-fullstack-dev`](skills/evm-fullstack-dev/SKILL.md) | Expert EVM full-stack development for Solidity contracts, Foundry tests, audits, gas optimization, L2 deployments, account abstraction, EIP-7702/4337 flows, viem/wagmi frontends,… |

### Agent payment rails <sub>(6)</sub>

Agents that pay: Masumi on Cardano, MPP and x402, paid APIs, confidential inference.

| Skill | What it does |
|---|---|
| [`masumi`](skills/masumi/SKILL.md) | Build AI agents with decentralized payments, identity, and marketplace integration on Masumi Network (Cardano blockchain). |
| [`masumi-ecosystem-developer`](skills/masumi-ecosystem-developer/SKILL.md) | Concise Masumi Network developer guide for decentralized AI-agent payments, identity, registry, marketplace, and Cardano-backed decision logging. |
| [`mppx`](skills/mppx/SKILL.md) | TypeScript SDK for the Payment HTTP Authentication Scheme. |
| [`pay`](skills/pay/SKILL.md) | User-authorized paid HTTP/API access for agents through the Pay MCP server and a locally approved payment wallet. |
| [`tempo` <sub>(dir `tempo-request`)</sub>](skills/tempo-request/SKILL.md) | Use this skill when the user wants to call an API, make an HTTP request, discover available services, or access external data with automatic payments. |
| [`temprouter`](skills/temprouter/SKILL.md) | Call tempRouter — a payable, end-to-end-encrypted LLM inference endpoint on MPP (Tempo). |

### Ecosystem research <sub>(5)</sub>

Reading the market before committing to a build.

| Skill | What it does |
|---|---|
| [`apply-grant`](skills/apply-grant/SKILL.md) | Prepare an Agentic Engineering Grant application by gathering project data, git history, and context files, then presenting all fields needed to fill the Solana Earn grant form. |
| [`colosseum-copilot`](skills/colosseum-copilot/SKILL.md) | Search and analyze 5,400+ Solana hackathon projects using Colosseum Copilot. |
| [`defillama-research`](skills/defillama-research/SKILL.md) | Research DeFi protocols and market opportunities using DefiLlama data. |
| [`find-next-crypto-idea`](skills/find-next-crypto-idea/SKILL.md) | Interview users sharply to discover, rank, or validate what they should build in crypto. |
| [`submit-to-hackathon`](skills/submit-to-hackathon/SKILL.md) | Prepare and optimize a hackathon submission for a Solana project. |

<a id="writing"></a>

## Writing <sub>(9)</sub>

Prose that ships, and stripping the AI tells out of it.

### Drafting <sub>(4)</sub>

Turning fragments and notes into something publishable.

| Skill | What it does |
|---|---|
| [`edit-article`](skills/edit-article/SKILL.md) | Edit and improve articles by restructuring sections, improving clarity, and tightening prose. |
| [`writing-beats`](skills/writing-beats/SKILL.md) | Writing, exploit; assemble raw material into a journey of beats, grounding each term before a beat leans on it. |
| [`writing-fragments`](skills/writing-fragments/SKILL.md) | Writing, explore: mine raw fragments, no structure yet. |
| [`writing-shape`](skills/writing-shape/SKILL.md) | Writing, exploit: shape raw material into an article, paragraph by paragraph. |

### De-slopping <sub>(5)</sub>

The detector and the rewriter. Run on anything that ships.

| Skill | What it does |
|---|---|
| [`avoid-ai-writing`](skills/avoid-ai-writing/SKILL.md) | Audit and rewrite content to remove AI writing patterns ("AI-isms"). |
| [`humanizer`](skills/humanizer/SKILL.md) | Remove signs of AI-generated writing from text. |
| [`no-prose`](skills/no-prose/SKILL.md) | Audit unstructured agent-facing prose, replace enforceable rules with code, types, lints, and tests, and prune remaining text by blinded ablation. |
| [`technical-writing`](skills/technical-writing/SKILL.md) | Layered technical-writing standard: Diátaxis structure, Google developer style sentences, STE instruction rules, Global English syntax. |
| [`unslop`](skills/unslop/SKILL.md) | Cut AI tells from any writing. |

<a id="product"></a>

## Product <sub>(8)</sub>

Deciding what to build, then getting people to use it.

### Validation <sub>(4)</sub>

Pressure-testing an idea before you commit to it.

| Skill | What it does |
|---|---|
| [`competitive-landscape`](skills/competitive-landscape/SKILL.md) | Map the competitive landscape for a crypto product idea. |
| [`product-review`](skills/product-review/SKILL.md) | Product quality review — UX flows, onboarding, feature completeness, and user value. |
| [`roast-my-product`](skills/roast-my-product/SKILL.md) | Harsh, honest product critique — find every weakness before users do. |
| [`validate-idea`](skills/validate-idea/SKILL.md) | Run a structured validation sprint on a crypto startup idea. |

### Go to market <sub>(4)</sub>

Pitching, funding, branding, and telling people it exists.

| Skill | What it does |
|---|---|
| [`brand-design`](skills/brand-design/SKILL.md) | Generate, preview, and apply a brand color palette (plus typography, gradients, and tone/voice) to a frontend project. |
| [`create-pitch-deck`](skills/create-pitch-deck/SKILL.md) | Create a structured pitch deck for a crypto project. |
| [`devrel-strategist`](skills/devrel-strategist/SKILL.md) | Modern Developer Relations strategy for 2025-2026. |
| [`marketing-video`](skills/marketing-video/SKILL.md) | Create marketing videos for Solana projects using Remotion (code-driven) and Renoise (AI-generated). |
