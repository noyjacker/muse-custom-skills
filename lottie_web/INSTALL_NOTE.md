# Install note

- Installed 2026-12-12 at Noy's order: "Pasang skill
  https://github.com/airbnb/lottie-web"
- Upstream is the lottie-web library itself (commit
  `bede03d25d232826e0c9dca1733d542d8a7754fb`, package `lottie-web`
  5.13.0, MIT) and contains no `SKILL.md`, so this skill was written
  locally from the verified API surface (`package.json`, `index.d.ts`,
  README player section, `build/player/` build inventory). The repo
  was inspected via the GitHub API/raw files instead of a full clone
  because it is ~358 MB, mostly demo media.
- Installed at `~/workspace/custom-skills/lottie_web/` with a
  byte-identical mirror at `~/.agents/skills/lottie-web/`: `SKILL.md`,
  `skill.yaml`, `references/api.md`, this note, and upstream
  `LICENSE.md`.
- No upstream install script was run and the library code is not
  vendored. Projects install `lottie-web` via npm or use the
  version-pinned CDN bundle
  `https://cdn.jsdelivr.net/npm/lottie-web@5.13.0/build/player/lottie.min.js`
  (verified HTTP 200 on 2026-12-12).
- Upstream is in maintenance mode (last commit 2024-11-19); the
  Lottie JSON format remains cross-platform (Android/iOS/React
  Native players). Third-party Lottie JSON files carry their own
  licences — check before shipping one.
- Installing this skill grants no standing authorisation to add the
  dependency to a project, publish anything, or change a live site.
