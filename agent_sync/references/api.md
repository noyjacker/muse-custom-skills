# agent-sync 0.16.2 inventory

Verified 2026-12-13 against Kasakir-AI/agent-sync commit
`a23d643d2664ef3e8057ea33a410bf4491c151ec` (shallow clone,
inspected read-only; nothing installed or run). The requested
`Kasakir-AI/agent-sync-skill` URL returns 404 — repo renamed /
published as `agent-sync`.

- pyproject.toml: PyPI name `kasakir-agent-sync`, MIT, Python
  >=3.11, no runtime dependencies, dynamic version
  (`agent_sync/__init__.py`: 0.16.2, changelog 2026-12-11).
- Root: README.md, CHANGELOG.md, LICENSE, SECURITY.md,
  THIRD_PARTY_LICENSES.md, config.example.toml, install.ps1
  (Windows installer — not run), agent_sync/, catalog/, docs/,
  scripts/, tests/.
- No SKILL.md upstream; this skill was written locally from the
  README/pyproject surface.
- Install routes (documented, not executed): Homebrew tap
  `kasakir-ai/tap/agent-sync`, `uv tool install kasakir-agent-sync`,
  pipx, Windows `install.ps1`.
- Config: `~/.config/agent-sync/config.toml` (`agents`, `source`).
- Commands: setup, run [--dry-run|--force], install --launcher,
  pending [--approve|--keep KEY], review, status, inventory,
  audit, restore [latest], config, agents add|remove,
  skill suggest|install|list.
- Catalog: 130+ skills, pinned to reviewed commits; gap-filler
  repo Kasakir-AI/agent-sync-skills.
