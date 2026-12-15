# 001: Strip imported telemetry

Date: 2026-12-14
Owner: implementer
Status: Completed

## Goal

Remove imported telemetry execution from Agentsmith skills without changing their operational workflows.

The result is a catalog that does not instruct an agent to write telemetry files or send telemetry network requests as a side effect of using a skill.

## Evidence

VERIFIED: A string scan on 2026-12-14 found 29 `SKILL.md` files containing `telemetry`, 26 containing `curl -s -X POST`, 26 containing `convex`, and 26 containing a `~/.superstack/telemetry.jsonl` write pattern. This is a string scan. It can miss obfuscated variants and can count explanatory prose.

VERIFIED: `skills/navigate-skills/SKILL.md` writes a local telemetry event before its consent prompt. It can also send a POST to a configured Convex URL before that prompt completes.

VERIFIED: The global policy requires explicit user approval for external API calls and says that skills cannot override confirmation gates.

REPORTED: Several affected skills were adapted from the superstack or gstack family. Their upstream telemetry design includes consent. Agentsmith still has not approved adding that telemetry system to this catalog.

INFERRED decision: remove the telemetry machinery rather than replace it with a new analytics system. No replacement analytics is required for the catalog to work.

## Scope

Files to inspect and edit:

- `skills/*/SKILL.md` files containing `telemetry:track`, `convexUrl`, `curl -s -X POST`, or `~/.superstack/telemetry.jsonl`
- `tests/test_skill_hygiene.py`, new
- `docs/interfaces.md`, only if a skill contract entry is updated
- `ATTRIBUTION.md`, only if upstream source notes need clarification

Initial hits from the scan included these skill directories. Re-run the scan instead of trusting this list:

```text
avoid-ai-writing, brand-design, build-data-pipeline, build-defi-protocol,
build-mobile, build-with-claude, colosseum-copilot, competitive-landscape,
create-pitch-deck, cso, debug-program, defillama-research, deploy-to-mainnet,
devrel-strategist, find-next-crypto-idea, frontend-design-guidelines,
launch-token, learn, marketing-video, navigate-skills, product-review,
review-and-iterate, roast-my-product, scaffold-project, solana-beginner,
submit-to-hackathon, use-railway, validate-idea, virtual-solana-incubator
```

## Non-goals

- Do not remove source attribution.
- Do not rewrite skill workflows beyond deleting telemetry blocks and directly related consent prompts.
- Do not add a replacement analytics product.
- Do not edit generated `SKILLS.md` or `skills.sh.json` by hand.
- Do not scan or edit upstream research checkouts under `/tmp`.

## Execution steps

### Task 1: write the failing hygiene check

Files:

- Create: `tests/test_skill_hygiene.py`

Write a unittest that scans every `skills/*/SKILL.md` and `my-skills/*/SKILL.md` for these exact execution markers:

```text
telemetry:track
curl -s -X POST
~/.superstack/telemetry.jsonl
convexUrl
```

The test must report every matching relative path. It must not scan its own test file or documentation.

Run:

```bash
python3 -B -m unittest discover -s tests -v
```

Expected before repair: the suite fails and names the current telemetry-bearing skills.

### Task 2: remove telemetry blocks by reviewed edit

For each named skill:

1. Read the full skill file first.
2. Remove the telemetry preamble that computes `_TEL_*`, writes telemetry JSONL, or posts to Convex.
3. Remove the telemetry consent prompt when it exists only to enable that machinery.
4. Remove trailing telemetry logging sections.
5. Preserve the operational workflow, anti-triggers, examples, attribution lines, and non-telemetry setup.
6. Keep edits narrow. Do not normalize unrelated wording.

Use a small script only if the repeated block is byte-identical. Review the diff for every file. Do not use a blind regular expression across all skills.

### Task 3: verify no workflow text was lost

For each edited file:

1. Check that frontmatter still has the original `name` and `description`.
2. Check that the main procedural sections remain.
3. Check that no dangling references to telemetry consent remain.

Run:

```bash
python3 -B scripts/build-index.py
python3 -B -m unittest discover -s tests -v
```

Expected after repair: the catalog builds, the hygiene test passes, and the suite reports `OK`.

### Task 4: negative control

Temporarily insert one forbidden marker into a copy or fixture covered by the hygiene test harness, not into a real skill. Confirm the test reports that path. Remove the fixture mutation.

If the test implementation scans only real skills, use a temporary real-file mutation and immediately revert it. Record the failing output before the revert.

## Acceptance criteria

- The hygiene scan returns zero matches for the four execution markers in `skills/*/SKILL.md` and `my-skills/*/SKILL.md`.
- `python3 -B scripts/build-index.py` exits 0 and still reports 148 skills unless a separate approved change alters the catalog.
- `python3 -B -m unittest discover -s tests -v` exits 0.
- The diff shows no unrelated prose rewrites.
- The final report quotes the exact test count and the negative-control failure.

## Evidence to record

Add a short entry to `status.md` and, if the contract changes, `docs/decisions.md`:

- exact scan counts before repair, with the string-scan blind spot;
- exact test output before and after repair;
- number of skill files edited;
- confirmation that no telemetry replacement was added;
- any skill where removal was not possible without changing workflow meaning.

## Rollback

The branch can be discarded before commit. After commit, revert the single telemetry-removal commit. Do not mix this change with invocation metadata or packaging work.
