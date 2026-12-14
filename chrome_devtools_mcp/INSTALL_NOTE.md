# Install note

- Installed 2026-12-13 at Noy's order (batch skill install) as a
  DOCUMENTATION skill only.
- Source: https://github.com/ChromeDevTools/chrome-devtools-mcp
  commit `09ccf1c00bcbe3fa8d4d89fd1313c6cca69bc0e9`, version 1.16.0,
  Apache-2.0.
- Upstream is an MCP server + CLI (with its own `skills/` folder);
  per instruction the MCP server was NOT registered, npx/installer
  was NOT run, and no client config was changed. This skill was
  written locally from README/package.json/docs inventory:
  `SKILL.md`, `skill.yaml`, `references/api.md`, this note, upstream
  `LICENSE`.
- Installed at `~/workspace/custom-skills/chrome_devtools_mcp/` with
  byte-identical mirror `~/.agents/skills/chrome-devtools-mcp/`.
- Registering/running the server needs Noy's explicit order; if so,
  pin the version and pass `--no-usage-statistics` (and consider
  `--no-performance-crux`).
