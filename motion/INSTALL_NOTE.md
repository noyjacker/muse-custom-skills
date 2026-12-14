# Install note

- Installed 2026-12-12 at Noy's order: "Pasang skill
  https://github.com/motiondivision/motion"
- Upstream is the Motion library monorepo (commit
  `e8b778f696cc243e930c4030bce1367a9849ed44`, packages `motion` and
  `framer-motion` 15.0.2, MIT) and contains no `SKILL.md`, so this
  skill was written locally from the verified API surface (npm
  registry metadata, `packages/motion/package.json` exports,
  `src/index.ts` / `src/react.ts`, `framer-motion/src/dom.ts` and
  `src/index.ts`). Inspected via GitHub API/raw files instead of a
  full clone because the monorepo is ~1.6 GB.
- Installed at `~/workspace/custom-skills/motion/` with a
  byte-identical mirror at `~/.agents/skills/motion/`: `SKILL.md`,
  `skill.yaml`, `references/api.md`, this note, and upstream
  `LICENSE.md`.
- No upstream install script was run and the library code is not
  vendored. Projects install `motion@15.0.2` via npm; single-file
  pages can import the pinned ESM CDN build
  `https://esm.sh/motion@15.0.2` (verified HTTP 200 on 2026-12-12).
- Fast-moving major versions: pin exact version and verify import
  paths (`motion`, `motion/react`, `motion/mini`, ...) against the
  installed package exports before writing code.
- Installing this skill grants no standing authorisation to add the
  dependency to a project, publish anything, or change a live site.
