# Install note

- Installed 2026-12-12 at Noy's order: "Pasang skill disini
  https://github.com/juliangarnier/anime"
- Upstream commit `bfe397900d3a6309f39c82213e82b86d54a9b0bb`, package
  `animejs` 5.0.1, MIT license, author Julian Garnier.
- Upstream is the Anime.js library itself and contains no `SKILL.md`, so no
  upstream skill files were copied and no upstream install script was run.
  This skill was written locally from the verified v5 API surface in
  `package.json`, `src/index.js`, the module index files, `src/types`, and
  the upstream `examples/` imports at that commit.
- Locations: `~/workspace/custom-skills/animejs/` and the mirror
  `~/.agents/skills/animejs/`, kept byte-identical.
- The library code itself is not vendored here. Projects install it with
  `npm install animejs` or a version-pinned CDN bundle, as `SKILL.md`
  describes. `LICENSE.md` is the upstream MIT license, copied unchanged.
- Installing this skill grants no standing authorisation to add the
  dependency to a project, publish anything, or change a live site. Each of
  those still follows Noy's instruction for that task.
