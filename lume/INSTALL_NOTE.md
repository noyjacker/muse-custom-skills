# Install note

- Installed 2026-12-12 at Noy's order: "Pasang skill
  https://github.com/lume/lume"
- Upstream is the LUME library monorepo (commit
  `6336e365f1c02af6316017bcd6d7f79bd2efe13b`, package `lume`
  0.3.0-alpha.46, MIT) and contains no `SKILL.md`, so this skill was
  written locally from the verified API surface (root `package.json`,
  `src/index.ts` exports, `src/defineElements.ts`, `src/` element
  inventory). The repo was inspected via the GitHub API/raw files
  instead of a full clone because it is ~134 MB.
- Installed at `~/workspace/custom-skills/lume/` with a byte-identical
  mirror at `~/.agents/skills/lume/`: `SKILL.md`, `skill.yaml`,
  `references/api.md`, this note, and upstream `LICENSE`.
- No upstream install script was run and the library code is not
  vendored. Projects install `lume@0.3.0-alpha.46` via npm (bundler
  recommended) or import the pinned ESM CDN build
  `https://esm.sh/lume@0.3.0-alpha.46` (verified HTTP 200 on
  2026-12-12; smoke-test in a browser before relying on it).
- ALPHA WARNING: 0.3.0-alpha.46 is pre-release software. Pin the
  exact version and re-verify element/attribute names against the
  installed package types before substantial work.
- Installing this skill grants no standing authorisation to add the
  dependency to a project, publish anything, or change a live site.
