---
name: agent-sync
description: agent-sync (Kasakir-AI) — Python CLI that keeps AI coding agents (Claude Code, Codex, Cursor, Grok Build, Gemini CLI, Antigravity, GitHub Copilot CLI) in step by syncing skill packages, subagents, model roles, MCP servers, instructions and memory from one source agent, with a catalog of 130+ pinned skills. Use when configuring, running, or troubleshooting agent-sync. Documentation skill only; the CLI is not installed by installing this.
---

# agent-sync (documentation)

`agent-sync` by Kasakir-AI keeps multiple AI coding agents in step:
pick the agents and one source agent, and it copies what you set up
in the source (skills, MCP servers, subagents, instructions,
memory) to the others, installs/updates skill packages, plugins
and CLIs, and asks before removing anything. Runs on macOS, Linux,
and Windows 10/11; needs Python 3.11+.

Pinned reference: version **0.16.2**, commit
`a23d643d2664ef3e8057ea33a410bf4491c151ec`, MIT (verified
2026-12-13). Note: the originally requested repo name
`Kasakir-AI/agent-sync-skill` returns 404; the live repo is
`Kasakir-AI/agent-sync` (PyPI package `kasakir-agent-sync` — plain
`agent-sync` on PyPI is a different project). **This skill is
documentation only** — installing it does not install the CLI,
schedule upkeep, or modify any agent's config. Those are separate,
explicit decisions, because agent-sync writes into other agents'
skill/MCP/config folders.

## Install (only when explicitly ordered)

```sh
brew install kasakir-ai/tap/agent-sync          # macOS
uv tool install kasakir-agent-sync              # or pipx, macOS/Linux
agent-sync setup
agent-sync run --dry-run
agent-sync run --force
agent-sync install --launcher
```

Settings live in `~/.config/agent-sync/config.toml`; the `agents`
and `source` keys choose which agents are kept in step and which
one they follow.

## Everyday commands

- `agent-sync run --dry-run` — preview changes without applying.
- `agent-sync pending` — items waiting for approval + warnings;
  `pending --approve KEY` / `--keep KEY`.
- `agent-sync review` — compare settings across agents in a local
  page and choose what to keep.
- `agent-sync status` — last run, versions, log, backup size.
- `agent-sync inventory` — what each agent loads, duplicates,
  outdated pins.
- `agent-sync audit` — check skills/MCP settings for credentials
  and risky commands.
- `agent-sync restore [latest]` — list/restore backups.
- `agent-sync config` — interactive settings.
- `agent-sync agents add|remove <name>` — manage kept-in-step set.

## Skills catalog

Catalog of 130+ skills for 80+ technologies, each pinned to the
commit that was reviewed. `agent-sync skill suggest` reads project
files (package.json, pyproject.toml, Cargo.toml, Dockerfile, ...)
and proposes fitting skills; `skill install <name>` installs one
(into the current project's skill folders per agent, `--global`
for everywhere); `skill list <query>` searches the catalog and
shows provenance. Most catalog skills come from their makers' own
repos; `Kasakir-AI/agent-sync-skills` fills gaps.
`skill install owner/repo/name` installs an unlisted skill from
that repo's newest commit, unpinned — treat as untrusted until
reviewed.

## Safety posture

- Always `run --dry-run` first and read the plan; approvals gate
  removals/replacements, and backups exist (`restore`).
- It can update CLIs, plugins, MCP programs and itself within
  major versions — review `pending` before approving.
- In this workspace, skills are installed by the established local
  pattern (custom-skills + mirror, verified, no installers run);
  do not let agent-sync overwrite or "sync" those folders without
  Noy's explicit order for that specific run.

See `references/api.md` for the verified inventory.
