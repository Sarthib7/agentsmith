# 004: Neutral core plugin packages

Date: 2026-12-14
Owner: implementer
Status: Planned
Depends on: 001-strip-imported-telemetry and 002-invocation-contract

## Goal

Package a small Agentsmith core for several harnesses from one source, without copying the whole 148 skill catalog into every installation.

The result is a generated `agentsmith-core` plugin package with harness manifests for OMP, Claude Code, Codex, and the generic agent-plugin shape used by Cursor-compatible tooling.

## Evidence

VERIFIED: `plugin/agents/`, `plugin/commands/`, `plugin/hooks/`, and `plugin/manifests/` currently contain only `.gitkeep` files. The repository has no installable plugin package.

VERIFIED: OMP v18.12.5 documentation in `/Volumes/Sarthi MAC/oh-my-pi/docs/skills/authoring-marketplaces.md` says that a marketplace catalog lives at `.omp-plugin/marketplace.json` or `.claude-plugin/marketplace.json`. Plugin directories can contain conventional `skills/`, `commands/`, `agents/`, `hooks/`, `tools/`, and manifest files. OMP prefers `.omp-plugin/plugin.json` and then reads `.claude-plugin/plugin.json`.

VERIFIED: mattpocock/skills at `dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf` ships exactly its promoted skills through `.claude-plugin/plugin.json`. It does not ship misc, in-progress, or deprecated buckets in that manifest.

VERIFIED: superpowers at `522986dabe61efd8bee711a6ffe30df679cf6195` carries separate `.claude-plugin`, `.codex-plugin`, `.cursor-plugin`, `.devin-plugin`, and other harness manifests. This confirms that one skill source can have several harness projections.

VERIFIED: gstack at `49d578f30f09ee5577d86009296d3c14a06ccb87` installs a small Core-10 set by default and makes other packs opt-in.

INFERRED decision: ship one Core-10 plugin first. Domain packs remain future work. This follows the gstack packaging lesson without copying its implementation.

INFERRED decision: generate package copies into `plugin/packages/agentsmith-core/` and commit them. Symlinks are not portable enough across marketplace installers, and path references outside a plugin root are rejected or ignored by some harnesses. A checked generated copy is the smallest reliable package. `scripts/build-plugin.py --check` prevents drift.

INFERRED decision: root marketplace catalogs are packaging entrypoints, not implementation assets. Keep implementation under `plugin/` and generate only `.omp-plugin/marketplace.json` and `.claude-plugin/marketplace.json` at the root. Update `AGENTS.md` to record this narrow exception when the plan is implemented.

## Initial Core-10

Use these existing skill directories:

```text
ponytail
caveman
spec
spec-build
check
backprop
tdd
diagnose
prove-it
deterministic-code-review
```

Rationale, INFERRED: this set covers the smallest useful Agentsmith loop: restraint, communication shape, specification, implementation, drift detection, backpropagation, testing, debugging, proof, and review. It avoids crypto, deployment, product, writing, payment, and other domain packs.

`spec-build` is the directory name. Its declared skill name is `build`. Package validation must use the declared name and preserve the directory copy exactly.

## Scope

Files:

- Create: `plugin/packs/core.json`
- Create: `scripts/build-plugin.py`
- Create: `tests/test_build_plugin.py`
- Create or generate: `.omp-plugin/marketplace.json`
- Create or generate: `.claude-plugin/marketplace.json`
- Create or generate: `plugin/packages/agentsmith-core/`
- Modify: `AGENTS.md`
- Modify: `docs/interfaces.md`
- Modify: `.github/workflows/validate.yml` if the new freshness check is not already covered by the test suite

## Non-goals

- Do not package all 148 skills.
- Do not publish a marketplace or install the plugin globally.
- Do not claim harness compatibility from file shape alone. Live harness checks must be labeled separately.
- Do not copy upstream manifests or prose wholesale.
- Do not include telemetry-bearing skills. Plan 001 must already be complete or the build must fail if forbidden markers exist.

## Execution steps

### Task 1: write failing package tests

Create `tests/test_build_plugin.py` with a small fixture catalog. Test that the builder:

1. reads `plugin/packs/core.json`;
2. copies each selected skill directory from its ownership root;
3. preserves package-local files inside each skill;
4. rejects a missing skill, duplicate declared name, wrong ownership root, or forbidden telemetry marker;
5. writes `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.omp-plugin/plugin.json`, and generic `plugin.json` inside the package;
6. writes root marketplace catalogs for OMP and Claude;
7. reports stale generated files in `--check` mode without rewriting them.

Expected before implementation: tests fail because `scripts/build-plugin.py` does not exist.

### Task 2: define the neutral pack source

Create `plugin/packs/core.json` with this minimum shape:

```json
{
  "id": "agentsmith-core",
  "version": "0.1.0",
  "description": "Small Agentsmith core for specification, implementation, review, and proof.",
  "skills": [
    "ponytail",
    "caveman",
    "spec",
    "spec-build",
    "check",
    "backprop",
    "tdd",
    "diagnose",
    "prove-it",
    "deterministic-code-review"
  ]
}
```

Do not include version or author fields copied from upstream. Use Agentsmith metadata and `ATTRIBUTION.md` references where needed.

### Task 3: implement the package builder

Implement `scripts/build-plugin.py` with only the Python standard library.

Required commands:

```bash
python3 scripts/build-plugin.py
python3 scripts/build-plugin.py --check
```

Required behavior:

1. Load the pack definition.
2. Resolve every skill through the existing ownership rules in `scripts/build-index.py` rather than duplicating ownership logic.
3. Copy complete skill directories into `plugin/packages/agentsmith-core/skills/<dir>/`.
4. Remove stale files inside the generated package before writing, but never write outside `plugin/packages/agentsmith-core` or the two root catalog files.
5. Generate harness manifests from the same internal package model.
6. Generate `.omp-plugin/marketplace.json` and `.claude-plugin/marketplace.json` at the repository root.
7. In `--check` mode, exit 1 and name stale files instead of writing.

Keep harness fields minimal. Do not invent support for fields that no primary source or harness documentation verifies.

### Task 4: validate shape and freshness

Run:

```bash
python3 scripts/build-plugin.py --check
python3 -B scripts/build-index.py
python3 -B -m unittest discover -s tests -v
```

If OMP is available, also run a non-mutating discovery check:

```bash
omp plugin doctor --dry-run
```

If that command does not accept a marketplace path or does not inspect the generated package, record that limitation. Do not install the plugin for this check.

Expected: file-shape validation passes. Live discovery remains UNKNOWN unless OMP provides a read-only result.

### Task 5: negative controls

1. Remove one packaged skill file in a fixture copy. `--check` must report it stale.
2. Add a duplicate declared skill name in a fixture. The builder must fail before writing.
3. Insert a forbidden telemetry marker in a fixture skill. The builder must fail before writing.
4. Point a skill path outside the package root in a fixture manifest. The builder must reject it.

## Acceptance criteria

- The Core-10 package exists under `plugin/packages/agentsmith-core/` and is reproducible.
- Root marketplace catalogs exist and reference the package through a relative source.
- Harness manifests are generated from one internal package model.
- `--check` catches stale generated package content.
- The full Python test suite passes.
- No plugin is installed, published, or enabled.
- `AGENTS.md` records the narrow root-catalog exception to the plugin-directory rule.
- `docs/interfaces.md` records the package interface and the unverified live-install boundary.

## Evidence to record

- exact file counts copied into the package;
- exact `build-plugin.py --check` output;
- exact test output;
- exact OMP dry-run output, or UNKNOWN if no read-only probe exists;
- confirmation that no global or project plugin installation occurred.

## Rollback

Delete the generated package, root catalogs, pack definition, builder, and tests in the same branch. Do not delete or alter source skill directories.
