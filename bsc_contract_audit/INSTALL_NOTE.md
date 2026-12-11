# Local installation note

- Installed on 2026-11-06 at Noy's request from https://github.com/setyamickala/bsc-contract-audit-skill.git at commit 916680688676d0417de2b24797c173d383dd0cd8 ("BSC audit skills: bsc-contract-audit v3.2.0 + launch-curve-audit v1.0.1").
- The repo ships two standard skills under `skills/`. The standard `npx skills add` installer opened an interactive agent picker and could not complete non-interactively, so the skills were installed manually, byte-identical to upstream (SKILL.md sha256 f0fce810bc2d0a8fe998bf49a97ac3e5649092fc5049f058bb4508cdcdba13bd for this skill).
- Locations: this Muse custom skill, plus a global copy at ~/.agents/skills/bsc-contract-audit/. The companion skill launch-curve-audit is installed alongside (~/workspace/custom-skills/launch_curve_audit/ and ~/.agents/skills/launch-curve-audit/).
- Safety review at install: bundled scripts (scripts/rpc.py, scripts/binance_audit.sh) are read-only — public JSON-RPC reads and the public Binance Web3 token-audit API (contract address only). No signing, no wallet keys, no transactions.
- Upstream disclaimer: independent community skill, not affiliated with or endorsed by Binance. Its verdicts are one input, not a guarantee; per Noy's standing rules, any wallet action still needs its own gate checks/preview and his confirmation.
