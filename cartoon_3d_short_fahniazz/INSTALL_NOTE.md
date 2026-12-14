# Install note

- Installed 2026-12-12 at Noy's order from
  https://github.com/fahniazz/claude-shorts-skills (commit
  `a40095fcc78212956e11fb8a742fe028e1f6f7ac`, MIT), after the clone failed
  an execution-risk check and Noy explicitly accepted the risk
  ("Lanjut pasang, saya terima risikonya").
- Upstream files copied byte-identical (diff verified) into
  `~/workspace/custom-skills/` with mirrors in `~/.agents/skills/`.
  The extended cartoon skill is installed as `cartoon_3d_short_fahniazz`
  so the earlier mromidev `cartoon_3d_short` stays intact.
  The Minecraft render engine is at `~/workspace/custom-skills/minecraft_engine/`
  (mirror `~/.agents/skills/minecraft-engine/`); it ships without Minecraft
  textures, which must be extracted from Noy's own Minecraft Java copy.
- NOT run: `skills/minecraft-story/scripts/install.mjs` (it writes sub-agent
  files and hooks into `~/.claude/agents`), any npm/pip install, and no
  dependencies were installed. Remotion, Node, Python, ffmpeg, and the
  optional ElevenLabs API key are set up per project only when Noy asks
  for a video, and any API key stays in the project `.env`, never in chat
  or memory.
- Safety review: scripts run local ffmpeg/ffprobe, Remotion rendering,
  file copies with backups, and optional ElevenLabs voice calls with the
  user's own key; the legacy Minecraft path can connect over RCON to a
  local Minecraft server with a password the user supplies. No telemetry
  found. Treat every script as untrusted until read for the specific task.
- Installing these skills grants no standing authorisation to publish a
  video, spend credits, or connect to a Minecraft server.
