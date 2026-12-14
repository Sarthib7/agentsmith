# Cavekit: spec-driven dev (skills: spec, build, check, backprop)

- **SPEC.md exists in repo → it's source of truth.** Read it before any build or feature work there. Section format lives in the `spec` skill's `FORMAT.md`.
- **Backprop reflex.** Bug or failing test → run `backprop`, then add a test that cites the new §V invariant.
- **Only `spec` mutates SPEC.md.** `build` may flip §T status cells. `check` is a read-only drift report.
- **Don't create SPEC.md unprompted.** Only when I ask ("write spec", "spec this", "distill spec from code").

