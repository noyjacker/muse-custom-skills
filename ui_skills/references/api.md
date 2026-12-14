# ibelick/ui-skills inventory

Verified 2026-12-13 against commit
`bbe29a27eeddca76ed1a5759e74b523aa7a4aedc` (shallow clone to /tmp).

- Repo is an Astro website (ui-skills.com) + CLI + MCP registry;
  no SKILL.md anywhere in the repo. Package `ui-skills` 0.2.4,
  MIT, Node >= 22.19, bin `ui-skills` -> `bin/ui-skills.js`
  (source `bin/ui-skills.ts`, 263 lines).
- CLI commands (bin/ui-skills.ts): `start`, `categories`,
  `list [--category <name>]`, `get <skill>`, `help`. Fetches
  registry/skill JSON over HTTPS from `https://www.ui-skills.com`
  (`UI_SKILLS_SITE_URL` env override).
- MCP: `https://www.ui-skills.com/mcp`, tools `list_skills`,
  `get_skill` (README).
- Registry data in repo: `src/data/skills.ts`, `registry.ts`,
  `featured-skills.ts`, `collections.ts`, `topics.ts`,
  `agent-skills-digests.json`, `github-metadata.json`.
- ibelick's own skills: https://github.com/ibelick/skills
  (separate repo, not installed here).
- Website stack (not installed): Astro, React, Cloudflare,
  better-auth, wrangler D1. Auth/db code exists for the site;
  irrelevant to skill fetching.
