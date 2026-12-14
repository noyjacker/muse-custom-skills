# chrome-devtools-mcp 1.16.0 inventory

Verified 2026-12-13 against ChromeDevTools/chrome-devtools-mcp
commit `09ccf1c00bcbe3fa8d4d89fd1313c6cca69bc0e9` (shallow clone,
inspected read-only; nothing built or run).

- package.json: name `chrome-devtools-mcp`, version 1.16.0,
  bins `chrome-devtools-mcp` and `chrome-devtools` (CLI).
- License: Apache-2.0 (`LICENSE` copied into this skill).
- Root files: README.md, CHANGELOG.md, CONTRIBUTING.md, SECURITY.md,
  AGENTS.md, mcp.json, plugin.json, gemini-extension.json,
  server.json, docs/, skills/, src/, tests/, scripts/.
- docs/: advanced-usage.md, cli.md, client-configurations.md,
  configuration.md, debugging-android.md, design-principles.md,
  slim-tool-reference.md, third-party-developer-tools.md,
  tool-reference.md, troubleshooting.md.
- skills/ (upstream agent skills, not vendored): a11y-debugging,
  chrome-devtools, chrome-devtools-cli, cookie-debugging,
  debug-optimize-lcp, inspect-in-devtools, memory-leak-debugging,
  troubleshooting.
- mcp.json registers stdio server `chrome-devtools` via
  `npx --prefix ${PLUGIN_DATA} chrome-devtools-mcp@1.16.0` — NOT
  registered here.
- Defaults to know: usage statistics ON (`--no-usage-statistics`
  to opt out), CrUX trace-URL sharing in performance tools
  (`--no-performance-crux`), npm update checks
  (`CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS`).
- Requirements: Node LTS, current stable Chrome / Chrome for
  Testing, npm.
