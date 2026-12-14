# Install note

- Installed 2026-12-13 at Noy's order (batch skill install): https://github.com/jeremyckahn/shifty
- Upstream is a library (commit `cfef1157a8f9278e7ca4d4e5723c53faad8ed31e`, shifty 3.0.9, MIT) with no
  `SKILL.md`, so this skill was written locally from the verified API
  surface. Shallow clone; README, package.json, src/index.ts read.
- Installed at `~/workspace/custom-skills/shifty/` with a
  byte-identical mirror at `~/.agents/skills/shifty/`: `SKILL.md`,
  `skill.yaml`, `references/api.md`, this note, upstream license.
- Library code is NOT vendored; projects install the pinned version
  via npm. No upstream installer/hook was run, no dependencies
  installed. Installing grants no standing authorisation to publish
  or change a live site.
