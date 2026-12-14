# Install note

- Installed 2026-12-13 at Noy's order (batch skill install).
- Source: https://github.com/anthropics/skills/tree/main/skills/skill-creator
- Commit: `c82f95bc9d46711013adb11f692bcd915f559ce0`; license: Apache-2.0 (LICENSE.txt in folder); version: -.
- Upstream `SKILL.md` present; files installed byte-identically
  (excluding `.git`) at `~/workspace/custom-skills/skill_creator/` with a
  byte-identical mirror at `~/.agents/skills/skill-creator/`.
  Local additions: `skill.yaml`, this note.
- Only the requested subfolder. scripts/ not run; run_eval.py / improve_description.py shell out to `claude -p` when invoked by a future task.
- No installer/hook/npx/npm/pip was run. Installing grants no
  standing authorisation to run bundled scripts, register MCP
  servers, publish, or change a live site.
