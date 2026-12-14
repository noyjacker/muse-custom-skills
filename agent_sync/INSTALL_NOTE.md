# Install note

- Installed 2026-12-13 at Noy's order (batch skill install) as a
  DOCUMENTATION skill only.
- Requested URL https://github.com/Kasakir-AI/agent-sync-skill
  returns 404 (GitHub API and git ls-remote). The live repo is
  https://github.com/Kasakir-AI/agent-sync, commit
  `a23d643d2664ef3e8057ea33a410bf4491c151ec`, version 0.16.2, MIT —
  installed from there instead; flag to Noy if he meant a different
  repo.
- Upstream is a Python CLI with no `SKILL.md`; this skill was
  written locally from README/pyproject inventory: `SKILL.md`,
  `skill.yaml`, `references/api.md`, this note, upstream `LICENSE`.
- Installed at `~/workspace/custom-skills/agent_sync/` with
  byte-identical mirror `~/.agents/skills/agent-sync/`.
- The CLI was NOT installed (no pip/uv/brew/install.ps1 run), no
  upkeep scheduled, no agent config touched. agent-sync writes into
  other agents' skill/MCP folders — running it needs Noy's explicit
  order for that specific run, dry-run first.
