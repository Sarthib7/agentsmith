# Plugin workspace

This directory holds plugin packaging. Skill source stays in `skills/` and `my-skills/`.

```text
plugin/
├── agents/       specialist agent definitions
├── commands/     user-invoked commands
├── hooks/        lifecycle and activation hooks
├── manifests/    platform-specific plugin metadata
└── modules/      rule fragments plus their module.json manifests
```

The split follows the capability layout used by the [Vercel plugin](https://github.com/vercel/vercel-plugin).

`plugin/modules/` is the source for the composed rules. Run `python3 scripts/compose.py` after you edit a fragment, and `--check` before you commit. `build/` holds the output. No platform plugin manifest is published from this directory yet.
