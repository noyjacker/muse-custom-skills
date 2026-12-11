# INSTALL NOTE — roblox-dev-skill (MSayib)

- Installed at Noy's request on 2026-11-16 from https://github.com/MSayib/roblox-dev-skill
- Upstream commit: 99bbcbc4f3101a0e50c9aa054f6aca319ad147db (2026-11-07, "feat(v2.22.0): MCP Open Cloud and permissions, 17 Roblox skills cross-checked, stale refusals fixed (#19)")
- Skill version: 2.22.0 (metadata.json), verified against Roblox Studio 0.746.0.7461269 and Luau 0.745 per upstream. License: MIT. Author: MSayib, not affiliated with Roblox Corp.
- Payload installed manually, byte-identical (diff -r clean, SKILL.md sha256 4b67ab9b949f76ef2eca47c7ed77f328bf3595e5462b7b94a79d24f830074dad):
  - ~/workspace/custom-skills/roblox-dev-skill/ (SKILL.md + references/ 14 files + LICENSE)
  - ~/.agents/skills/roblox-dev-skill/ (same content)
- Safety review: the skill payload is Markdown only (SKILL.md + 14 reference guides). No executables, keys or secrets in the payload. The only commands shown are example curl calls to public Roblox version endpoints and Luau code examples.
- NOT installed and NOT run: upstream install.sh / install.ps1 / install.cmd, the tools/ and tests/ development harnesses, docs/, evals/ and the optional ~/RobloxDocs setup. Upstream installer was never executed.
- This is a single broad Roblox development skill. It overlaps the 23 narrower roblox_* skills from the el4cteo/roblox-skills bundle installed 2026-11-15, which remain installed alongside it.
- Installation grants NO standing authorisation to build or publish a Roblox game, connect Studio MCP or Open Cloud, or use a Roblox API key. Each still needs Noy's explicit go-ahead.
