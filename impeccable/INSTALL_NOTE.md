# INSTALL_NOTE — impeccable (official, pbakaus/impeccable)

- Installed at Noy's request on 2026-11-17 from https://impeccable.style/ (project site of
  https://github.com/pbakaus/impeccable, Paul Bakaus).
- Upstream commit: d41d9860b0094dcb68030657da63461212835aaa (2026-11-16 build). Skill version 4.9.2,
  engine version 0.1.25. License: Apache-2.0.
- Installed unit: the repo's prebuilt generic-agent variant `.agent/skills/impeccable/`
  (63 files: SKILL.md + 53 reference/*.md playbooks incl. degraded/ subagent fallbacks +
  scripts/). Installed manually byte-identical (diff -r clean) at
  ~/workspace/custom-skills/impeccable/ and ~/.agents/skills/impeccable/.
  SKILL.md sha256: 8dae31cd4f2ebc0f78e2072b15e29ddd1f897618a03f96eb63359f8c9761a054
- The upstream installer (`npx impeccable install`) was NOT run.

## Safety review — CAUTION (unlike the Markdown-only anti-ui-slop adaptation)

- The Markdown playbooks themselves are design guidance only, and SKILL.md documents a
  launcher-free fallback (read PRODUCT.md/DESIGN.md directly), so the skill is usable
  without executing anything.
- BUT the bundle ships executable machinery under scripts/, none of which was run:
  - `scripts/impeccable` / `impeccable.cmd` — a launcher that executes a compiled Rust
    "engine" binary; if no sibling binary is present it DOWNLOADS one on first run from the
    project's own GitHub Releases (github.com/pbakaus/impeccable/releases/download),
    verified against the sha256 manifest scripts/engine-checksums.txt. A downloaded binary
    cannot be audited by reading; the checksum only proves it matches the publisher's build.
  - `scripts/live-browser*.js` + `modern-screenshot.umd.js` — Live Mode: a localhost-only
    session server + page-injected picker. Static scan: fetches go only to
    http://localhost (token-gated); no telemetry/analytics endpoints found anywhere in the
    scripts (only localhost, w3.org namespaces, github.com, githubstatus.com,
    impeccable.style).
  - SKILL.md declares allowed-tools Bash(npx impeccable *) and
    Bash(.agent/skills/impeccable/scripts/impeccable *) and its Setup step tells the agent to
    run `scripts/impeccable context` once per session. That is the skill's own instruction,
    NOT a standing authorisation here: the launcher/engine will not be run, no engine binary
    will be downloaded, and hooks (reference/hooks.md — PostToolUse/Stop detector hooks) will
    NOT be enabled, unless Noy explicitly orders that specific step.
- Installation grants NO standing authorisation to run the engine, enable hooks, or start
  Live Mode.
