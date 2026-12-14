# Install note

- Installed 2026-12-12 at Noy's order: "Pasang skill
  https://github.com/bangtutorial/bang-motion"
- Upstream commit `c1aa65e921c970d858705fcb4a53a8294d1a4131`, version
  1.19.0, MIT license, author Bang Tutorial.
- All 45 upstream files installed byte-identical (diff verified, SKILL.md
  sha256 `c4782d6002ed2fda3d4dd0acf82a925f7aaf78a11bbb9c6e981763c587cd36de`)
  at `~/workspace/custom-skills/bang_motion/` with a byte-identical mirror
  at `~/.agents/skills/bang-motion/`. Only `.git` was excluded.
  `skill.yaml` and this note are local additions.
- Safety review before install: scripts are a localhost no-cache static
  server (`scripts/serve.py`, binds 127.0.0.1), Puppeteer snapshot and
  frame-export helpers that read `URL`/`FPS`/`OUT`/`SCALE` from the
  environment and write PNG frames, plus After Effects bridge helpers.
  No credential, token, or API-key handling, no telemetry, no destructive
  commands. Starter HTML loads GSAP, Three.js, and Google Fonts from
  public CDNs at view time.
- No upstream install script was run and no dependencies were installed.
  Puppeteer, ffmpeg, and the After Effects or Higgsfield bridge remain
  optional and are only used when a task needs them.
- Installing this skill grants no standing authorisation to publish a
  video, connect After Effects or Higgsfield, or spend credits. Each of
  those still follows Noy's instruction for that task.
