# Install note

- Installed 2026-12-12 at Noy's order: "Pasang skill
  https://github.com/mromidev/claude-animated-shorts"
- Upstream commit `e3b817b6afc6cd413466d43f11ba31209e034bbf`, MIT license
  for code and docs, author Mr omi. Skill name upstream: `cartoon-3d-short`.
- All 98 upstream files installed byte-identical (diff verified, SKILL.md
  sha256 `411dea3094044355c5023a7c97e178a0bd815051793f0e2cb3c6674999aeb34b`)
  at `~/workspace/custom-skills/cartoon_3d_short/` with a byte-identical
  mirror at `~/.agents/skills/cartoon-3d-short/`. Only `.git` was excluded.
  `skill.yaml` and this note are local additions.
- IMPORTANT: `references/frames/` and `references/sheets/` are reference
  frames from another channel, included upstream for private style study
  only. Never upload, publish, or send them, never copy their scripts,
  characters, or shots, and exclude this skill from any public skills
  backup upload (such as noyjacker/muse-custom-skills).
- Safety review before install: templates are three.js and Remotion
  TypeScript source plus Python audio and QA helpers. Subprocess calls run
  only local `ffmpeg` and `ffprobe`; file helpers copy project files with a
  backup first. No credential, token, or API-key handling, no telemetry,
  no network calls in the templates.
- No dependencies were installed. Using the skill needs a Remotion project
  with `@remotion/three`, Node, Python 3 (numpy, scipy, Pillow for the
  audio and QA helpers), and ffmpeg, set up per project when Noy asks for
  a short.
- Upstream defaults that are the original author's, not Noy's: English
  only, no captions, one steady voice tone, 2K vertical export. Adapt
  language, captions, and export size to Noy's brief (for example
  Indonesian NOYHAHA content) instead of treating them as standing rules.
- Installing this skill grants no standing authorisation to publish a
  video or spend credits. Each of those still follows Noy's instruction
  for that task.
