# Install note

- Installed 2026-12-13 at Noy's order (batch skill install): https://github.com/motion-canvas/motion-canvas
- Upstream is a library (commit `7b91435c301d530351dcf5ebb91dd139c002e405`, @motion-canvas/core+2d 3.17.2, MIT) with no
  `SKILL.md`, so this skill was written locally from the verified API
  surface. Inspected via blobless sparse clone (tree, README, template package.json) + npm registry; monorepo not fully cloned.
- Installed at `~/workspace/custom-skills/motion_canvas/` with a
  byte-identical mirror at `~/.agents/skills/motion-canvas/`: `SKILL.md`,
  `skill.yaml`, `references/api.md`, this note, upstream license.
- Library code is NOT vendored; projects install the pinned version
  via npm. No upstream installer/hook was run, no dependencies
  installed. Installing grants no standing authorisation to publish
  or change a live site.
