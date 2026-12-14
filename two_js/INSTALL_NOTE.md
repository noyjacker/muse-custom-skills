# Install note

- Installed 2026-12-13 at Noy's order (batch skill install): https://github.com/jonobr1/two.js
- Upstream is a library (commit `47dc4f43974fc439a5f74bb800362a17bd5779e4`, two.js 0.8.26, MIT) with no
  `SKILL.md`, so this skill was written locally from the verified API
  surface. Shallow clone; README, package.json, src inventory read.
- Installed at `~/workspace/custom-skills/two_js/` with a
  byte-identical mirror at `~/.agents/skills/two-js/`: `SKILL.md`,
  `skill.yaml`, `references/api.md`, this note, upstream license.
- Library code is NOT vendored; projects install the pinned version
  via npm. No upstream installer/hook was run, no dependencies
  installed. Installing grants no standing authorisation to publish
  or change a live site.
