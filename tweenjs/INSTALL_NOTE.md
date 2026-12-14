# Install note

- Installed 2026-12-13 at Noy's order (batch skill install): https://github.com/CreateJS/TweenJS
- Upstream is a library (commit `6df2b9ce7e68d3d824cc490b67cab2bc3204810a`, tweenjs 1.0.2, MIT) with no
  `SKILL.md`, so this skill was written locally from the verified API
  surface. Shallow clone; README, package.json, src inventory read. Upstream quiet since 2023 (stable/legacy).
- Installed at `~/workspace/custom-skills/tweenjs/` with a
  byte-identical mirror at `~/.agents/skills/tweenjs/`: `SKILL.md`,
  `skill.yaml`, `references/api.md`, this note, upstream license.
- Library code is NOT vendored; projects install the pinned version
  via npm. No upstream installer/hook was run, no dependencies
  installed. Installing grants no standing authorisation to publish
  or change a live site.
