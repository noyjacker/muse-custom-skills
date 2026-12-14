# Install note

- Installed 2026-12-13 at Noy's order (batch skill install): https://github.com/drawcall/Proton
- Upstream is a library (commit `b4fdef5e5416d70a788978bec0fb4a1be26514b4`, proton-engine 7.1.5, MIT) with no
  `SKILL.md`, so this skill was written locally from the verified API
  surface. Shallow clone; README, package.json, src inventory read.
- Installed at `~/workspace/custom-skills/proton/` with a
  byte-identical mirror at `~/.agents/skills/proton/`: `SKILL.md`,
  `skill.yaml`, `references/api.md`, this note, upstream license.
- Library code is NOT vendored; projects install the pinned version
  via npm. No upstream installer/hook was run, no dependencies
  installed. Installing grants no standing authorisation to publish
  or change a live site.
