# Blender inventory

Verified 2026-12-13 via git ls-remote + raw files on the GitHub
mirror (repo ~1.5 GB; not cloned).

- Repo: blender/blender (official mirror of
  projects.blender.org), main commit
  `19b49268ac05cb5f3acdecb16927c0342a6836f8`.
- Main branch version: 5.4.0-alpha
  (`source/blender/blenkernel/BKE_blender_version.h`:
  BLENDER_VERSION 504, cycle alpha).
- Latest stable tag: `v5.3.1` (preceded by v5.3.0, v5.2.x LTS
  line). Companion EL4CTEO blender_* skills target 5.2 LTS/5.3.
- Licence: GPL — `COPYING` + `doc/license/GPL-license.txt` copied
  into this skill. GitHub reports NOASSERTION for the repo.
- Python API docs: https://docs.blender.org/api/current/ —
  versioned per release; check the 5.3 API before scripting.
- Blender is NOT installed on this VM (`which blender` empty,
  checked 2026-12-13); install only at Noy's order.
