# Babylon.js inventory

Verified 2026-12-13 via GitHub API/git ls-remote and npm registry
(repo ~1.5 GB; not cloned).

- Repo: BabylonJS/Babylon.js, master commit
  `2c3be5fdd7b47864b5ac148acca262d921c07065`, Apache-2.0
  (`license.md` copied into this skill).
- npm latest: `@babylonjs/core` 9.39.0; `@babylonjs/loaders`,
  `@babylonjs/materials`, `@babylonjs/gui`, `@babylonjs/serializers`
  all 9.39.0 — keep all @babylonjs/* packages version-locked.
- ESM CDN check: `https://esm.sh/@babylonjs/core@9.39.0` HTTP 200
  on 2026-12-13. (A jsDelivr file probe timed out in this sandbox;
  not claimed as verified.)
- Other packages in the family: `@babylonjs/havok` (physics WASM),
  `@babylonjs/inspector` (debug UI, dev only),
  `@babylonjs/node-editor`, `@babylonjs/smart-filters`.
- Docs: https://doc.babylonjs.com — Playground examples are the
  fastest API check; verify against the pinned version's types.
- Babylon is NOT installed on this VM; install per project.
