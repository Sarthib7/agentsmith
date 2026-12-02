# Documentation lookup: order of preference

Never answer library or API details from training data. `find-docs` covers when to look something up. This is the source order.

1. Relevant skill: `find-docs`, `claude-api` (anything Claude or Anthropic), `openai-docs`, `solana-dev`, `masumi`, `agent-browser`.
2. MCP tools exposing official docs (`citadel`, `railway`, `circle`, and so on).
3. Official documentation sites, fetched live.
4. Local repo docs, examples, tests.
5. `ctx7` last. It is rate-limited, so never reach for it by default: `npx ctx7@latest library <name> "<q>"` unless I gave a `/org/project` ID, then `npx ctx7@latest docs <libraryId> "<q>"`. On quota or auth failure, say so and use the sources above.

