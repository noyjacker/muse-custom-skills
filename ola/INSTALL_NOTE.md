# Install note

- Installed 2026-12-13 at Noy's order (batch skill install): https://github.com/franciscop/ola
- Upstream is a library (commit `b269059c570405421acfcc55c84b3347cbeb0674`, ola 1.2.2, MIT) with no
  `SKILL.md`, so this skill was written locally from the verified API
  surface. Shallow clone; README + package.json read.
- Installed at `~/workspace/custom-skills/ola/` with a
  byte-identical mirror at `~/.agents/skills/ola/`: `SKILL.md`,
  `skill.yaml`, `references/api.md`, this note, upstream license.
- Library code is NOT vendored; projects install the pinned version
  via npm. No upstream installer/hook was run, no dependencies
  installed. Installing grants no standing authorisation to publish
  or change a live site.
