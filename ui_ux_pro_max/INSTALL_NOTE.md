# INSTALL_NOTE — ui-ux-pro-max-skill bundle

Installed 2026-11-17 at Noy's request from https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Upstream commit: e59ff376a41f7ca47b7541ad5c116495cbade3ee (2026-11-16, "feat(design): add optional UberLLM logo provider (#567)")
- Version: 2.15.0 (skill.json / .claude-plugin), License: MIT, Author: NextLevelBuilder
- Upstream installer (`npx ui-ux-pro-max-cli init`) was NOT run. The repo's `cli/` npm installer was NOT installed.

## What was installed
All 7 skills under upstream `.claude/skills/`, manually byte-identical (`diff -r` clean both destinations):
- ui-ux-pro-max (81 files) — SKILL.md sha256 af9cf89efd1eac29495fb44f25b3fae8b96bf9ddbaaa2a47c6e835d9aa568a6f
- ui-styling (98 files) — 625e302c60ee8f2e22d56cbe638c4a739e2657f566dae42689503ad517c30f1e
- design (38 files) — ba43873f21e52763f9986458ae8bf28a855f728377a5cf71b263d9205e9d0080
- design-system (28 files) — 8aa5ff93320559a6e5289d37b6b06b3307737dbfb4a6f3fc44135c705613c511
- brand (18 files) — 1c24139633e2ebf11da4f97eaeb1c0564f8658a40b3ad779387a5b8c6cb76dbc
- slides (6 files) — 86c07f19ec09f79441d3837e909cfcd51034b83bdcc88094c15e652be1e765cb
- banner-design (2 files) — ccb89ddc848f60bfe630cb19dfe3e062df94a029467a9b15259f2761019ac5c4

Locations: ~/workspace/custom-skills/<name_underscores>/ + ~/.agents/skills/<name-hyphens>/
This INSTALL_NOTE.md is a local addition in the workspace copy only.
Verified discoverable via skill_search (ui_ux_pro_max, ui_styling, banner_design, design_system, design) and main search.py runs locally (style/color domains tested OK, stdlib only).

## Safety review (2026-11-17)
- Main skill ui-ux-pro-max: CLEAN. Python stdlib only (csv/re/json), local CSV databases, NO network, NO telemetry, NO env access except COLORTERM, NO hooks/MCP. Writes files only when explicitly invoked with --persist / --preview / --tokens, with skip-if-exists unless --force.
- No hooks, no settings, no auto-run anywhere in the 7 skills.
- Caution — companion scripts that act ONLY when manually invoked:
  - design/scripts/{logo,icon,cip}/generate.py: read GEMINI_API_KEY / GOOGLE_API_KEY / ATLASCLOUD_API_KEY / MUAPI_API_KEY / UBERLLM_API_KEY from env or ~/.claude/.env-style files and call those image-generation APIs. Logo script includes SSRF guard (public-https only, private IPs blocked).
  - ui-styling/scripts/shadcn_add.py: runs `npx shadcn@<version-from-package.json, fallback 2.3.0> add ...` via subprocess.
  - brand/scripts/sync-brand-to-tokens.cjs: execFileSync node on the local generate-tokens script.
  - design-system/scripts/fetch-background.py: does NOT fetch/scrape; returns curated Pexels URLs only.
- ui-styling bundles 54 TTF canvas fonts and a stray scripts/.coverage SQLite file — both upstream, harmless.
- Installation grants NO standing authorisation to run any of those scripts, spend API keys, or install packages.
