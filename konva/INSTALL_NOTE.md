# Install note

- Installed 2026-12-12 at Noy's order: "Pasang skill
  https://github.com/konvajs/konva"
- Upstream is the Konva library itself (commit
  `b836e3c6a0cdda3995e67a6f8a3acf62213e820b`, package `konva` 10.14.0,
  MIT, Anton Lavrenov) and contains no `SKILL.md`, so this skill was
  written locally from the verified 10.14.0 API surface (`package.json`
  exports, `src/` class/shape/filter inventory, README loading and
  Node/worker sections).
- Installed at `~/workspace/custom-skills/konva/` with a byte-identical
  mirror at `~/.agents/skills/konva/`: `SKILL.md`, `skill.yaml`,
  `references/api.md`, this note, and the upstream `LICENSE`.
- No upstream install script was run and the library code is not
  vendored. Projects install `konva` via npm or use the
  version-pinned CDN bundle
  `https://cdn.jsdelivr.net/npm/konva@10.14.0/konva.min.js`
  (verified HTTP 200 on 2026-12-12).
- Installing this skill grants no standing authorisation to add the
  dependency to a project, publish anything, or change a live site.
  Each of those still follows Noy's instruction for that task.
