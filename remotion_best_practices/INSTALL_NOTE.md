# Install note

- Installed 2026-12-13 at Noy's order (batch skill install): https://github.com/remotion-dev/skills
- Upstream commit `95b307d6c8b2de01548b5c8f8a1e396c18c83bbd`, license Remotion license (see skill remotion-license; Remotion is source-available, not MIT). Skill `remotion-best-practices` installed
  byte-identically (all upstream skill files) at
  `~/workspace/custom-skills/remotion_best_practices/` with a byte-identical mirror at
  `~/.agents/skills/remotion-best-practices/`. Local additions: `skill.yaml`, this note.
- Mostly Markdown; a few example .ts/.tsx assets and one local GeoJSON camera-path script (prep-cesium-path.mjs, reads/writes local files only, read before install, not run). Map techniques reference MapTiler/Cesium data sources that may need the user's own API keys in a project.
- No upstream installer/hook was run and no dependencies were installed.
  Installing this skill grants no standing authorisation to publish,
  spend credits, or change a live site.
