# Local installation note

- Installed on 2026-11-06 at Noy's request from https://github.com/setyamickala/bsc-contract-audit-skill.git at commit 916680688676d0417de2b24797c173d383dd0cd8 ("BSC audit skills: bsc-contract-audit v3.2.0 + launch-curve-audit v1.0.1").
- The repo ships two standard skills under `skills/`. The standard `npx skills add` installer opened an interactive agent picker and could not complete non-interactively, so the skills were installed manually, byte-identical to upstream (SKILL.md sha256 c292b4b8d6d8089332782c8fdb6f461e9044dcf2025919518edbf10670a1ebee for this skill).
- Locations: this Muse custom skill, plus a global copy at ~/.agents/skills/launch-curve-audit/. The companion skill bsc-contract-audit is installed alongside (~/workspace/custom-skills/bsc_contract_audit/ and ~/.agents/skills/bsc-contract-audit/).
- Safety review at install: bundled scripts (scripts/rpc.py, scripts/curve_math.py, scripts/snapshot.sh) are read-only public-RPC tooling. No signing, no wallet keys, no transactions. roles.example.env is an example file only — no real credentials.
- Upstream disclaimer: independent community skill, not affiliated with or endorsed by Binance. Its verdicts are one input, not a guarantee.
