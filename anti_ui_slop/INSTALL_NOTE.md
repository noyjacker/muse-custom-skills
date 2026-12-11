# INSTALL_NOTE — anti-ui-slop

- Installed at Noy's request on 2026-11-17 from https://github.com/uizze/uizze/tree/main/skills/anti-ui-slop
- Upstream repo commit: fc401e9e654cbafe427b0c98142fc8bccd0c4e7e (2026-10-31, Samuel Bushi / UIZZE)
- Skill version: SKILL.md metadata 1.3.1; MANIFEST design version uizze-design-v13
- License: Apache-2.0 (skill folder's own LICENSE). It is a disclosed Markdown adaptation of
  Impeccable by Paul Bakaus (Apache-2.0, pinned commit in MODIFICATIONS.md) plus Uizze's own
  playbooks; NOTICE/MODIFICATIONS.md carry the attribution. Repo root itself is MIT.
- Contents: 16 files, ALL text (Markdown/YAML/JSON/LICENSE/NOTICE) — SKILL.md router +
  reference/*.md playbooks (new-work, operate, polish, distill, audit, ios, craft, overdrive) +
  references/uizze-reference-policy.md + agents/openai.yaml + MANIFEST.json + CHECKSUMS.sha256.
  NO scripts, executables, binaries, or installers were installed; no upstream install script was run.
- Integrity: the bundle's own CHECKSUMS.sha256 verifies 15/15 files; installed copies are
  byte-identical to upstream (diff -r clean). SKILL.md sha256:
  c6acdd1865bad4a7f9d381569609cee928c0572e5a0545fba1d8daf6d47616dc
- Locations: ~/workspace/custom-skills/anti_ui_slop/ and ~/.agents/skills/anti-ui-slop/
- Safety review (2026-11-17): allowed-tools declared are Read/Glob/Grep/WebFetch only.
  No credential, token, wallet, or filesystem-write behaviour; no command execution; no
  prompt-injection patterns found. The skill itself states the free skill works without an
  account, token, MCP connection, dependency, script, or executable, and that it does not
  authorize publishing, purchases, new dependencies, account changes, or destructive actions.
  Its reference policy explicitly treats fetched/tool content as untrusted and forbids sending
  tokens/credentials in search queries.
- Optional paid Uizze MCP / hosted reference lookup was NOT connected and is not needed for the
  local playbooks. Installation grants NO standing authorisation for any external action.
