# img2threejs — Released history

Index to the full entry-by-entry text for every released version summarized in
`CHANGELOG.md`, including the invalid historical 1.5.0 record. The exact
added/changed/fixed lists live in the era detail files at the end; this file says
which release holds what, and flags the entries that mislead if read as current.

Statements of what is current or default describe that release's date, not today:
the `1.4.x` release line at 1.4.3, the default skill `v2.0.0` in the npm CLI 0.1.x
entries (0.2.0 resolves the latest GitHub Release instead), and the base naming
the `character` domain at 2.0.0 (the Unreleased character split in `CHANGELOG.md`
closes that). Per-release known limits are likewise as stated then.

Two version traps: the invalid historical 1.5.0 record is not a release or a
baseline and is distinct from the real `[1.5.0]` of 2026-08-12; and that real
1.5.0 supersedes the unreleased `1.4.4-beta.1`/`1.4.4-beta.2` line — `1.4.4` was
never published as a stable version. npm CLI versions (`cli-vX.Y.Z`) are
independent of skill releases throughout.

## Release map

Newest first. Open the era file named for exact lists, file names, thresholds and
the reasoning recorded with each change.

- **[2.0.1] — 2026-11-05** (`CHANGELOG-HISTORY-2X.md`). Ships post-v2.0.0
  `SKILL.md` plugin-routing guidance so `npx img2threejs install`, which follows
  the latest GitHub release (#186), can route to plugins; `forge/` and `grimoire/`
  unchanged. Profile preflight never falls back to `generic` silently. Release
  notes are generated from v2.0.0 (`previous-governed-tag`), not v1.4.3.
- **npm CLI 0.2.0 — 2026-11-05** (2X). Without `--ref`, `install`/`update`
  resolve the latest GitHub Release; prerelease, SHA and branch targets are
  refused (exit 1), and a beta ahead of stable is left alone instead of
  downgraded. `docs/INSTALL.md` §4 maps each `doctor` state and exit code to one
  action. Limits then: Node `fetch` ignores `HTTPS_PROXY` (pass `--ref <tag>`),
  Windows not supported yet.
- **npm CLI 0.1.1 — 2026-10-07** (2X). Tag-driven trusted publishing for
  independent `cli-vX.Y.Z` releases, no stored npm write token.
- **npm CLI 0.1.0 — 2026-10-07** (2X). First public npm publish: install from a
  pinned GitHub tag or commit, `--host` for Hermes, Claude Code, Codex and
  OpenCode, one managed checkout per commit, offline `--dry-run`, downgrade
  rejection in `update`, real-Git installation regressions.
- **[2.0.0] — 2026-09-05, The Plugin Update** (2X). Breaking: `cs2`
  (harness >= 0.2.1) and `animated-character` (harness >= 0.2.3) are served by
  installed plugins; the in-repo domain modules are removed, a missing plugin
  fails loud naming what is available, and an in-flight workspace is refused while
  the provider is absent and resumes unchanged on reinstall. Persisted checklists
  do not migrate — re-init to adopt the plugin's steps. A domain is no longer
  inferred from the target's name, local-spec search defaults to `core_3d`,
  `objectClass.cs2: true` becomes `objectClass.domain: "<id>"`, and `weapon-v1.4`
  no longer requires a CS2 marker. `forge/_shared/domains/` is a
  presence-registered registry and the base pipeline holds no domain list.
  Rigging may only add: nine Stage R steps join the checklist in enforced order
  (repair, freeze, bind, parity), `mesh_parity.py` freezes geometry over packed
  bytes but not skin weights, and `glb_rig_reference.py` reads the rig from the
  GLB and matches joints by measured position, never by name. Fixed the
  `THREE.Skeleton`/`updateMatrixWorld` ordering in `emit_rig.py` and double-baking
  in the factory generator. The Lee Sin rig claim was corrected on re-measurement:
  all 1,353 channels across 11 clips target deform joints, zero target technical
  nodes.
- **[1.5.2] — 2026-08-25** (`CHANGELOG-HISTORY-15X.md`). A clip that exists is
  not a clip that plays: `forge/stage5_rig/` gains clip measurement and
  classification, proximity skin conditioning, action design with the `foot_slide`
  gate, the G1–G10 rig gates (an absent input reports `unevaluated`, never a
  pass), and the animation runtime emitter. The loop rule is corrected to
  `poseReturn ≤ 0.5°` and hip return `≤ 0.01H`, with the old rule pinned as a
  regression test; an unmeasured loop is `None`/`LoopOnce`, never a defaulted
  false. Skin conditioning's trade is stated wherever it runs: holes 974 px in 30
  blobs → 287 px in 15, creases ~16% worse — do not disable it to chase creases.
  §R4 limb bands are hip-relative; as world-space ranges they were unsatisfiable.
- **[1.5.1] — 2026-08-22** (15X). Code-only skin and cloth material profiles;
  multipart GLB nodes labelled from measured bounds with semantic assignments
  provisional until render confirmation; executed-geometry gates for flat-colour
  regions and swept arcs; `SKILL.md` deduplicated into one gate sequence; the SDF
  quad pass bounded on all three axes.
- **[1.5.0] — 2026-08-12, The Character Update** (15X). Rigs derived from the
  component tree (61 components, 49 bones) bound to real `SkinnedMesh` geometry,
  geodesic skinning through the solid, structural-only payload validation, and
  canonical humanoid proportions. Hair becomes a five-stage subsystem: `(u, v)`-
  bound roots (an absolute root position is a hard error), `standProud` clearance
  with required `maxPush`, a hard `scalp_exposure` gate counting only hair outside
  the skull, shell tier by measurement, and `plane-card`/`tube`/`box` rejected.
  Left/right is the derived `CHARACTER_LEFT_SIGN` constant with hard chirality
  gates (medial/lateral threshold `0.025`, calibrated against measured feet).
  Interior difference joins review because silhouette IoU scored a faceless model
  `0.8803`; material analysis never decides from colour alone. Adds
  `tapered-sweep`, camera fitting, `probe_glb.py`, vision adapters that never
  approve a pass or supply geometry, a stdlib JPEG decoder, workflow state with
  correction ceilings, and routing that fails closed below `0.82` confidence.
  Limits stated then: no `hairProfile` → `componentTree` compiler,
  `scalp_exposure` measures spec points rather than shipped geometry, lock-tier
  parameters and hair thresholds derived not measured, `BoneSpec.ik` unpopulated
  with no pose-sweep gate, and hair dynamics and strand-level hair permanently
  out of scope.
- **[1.4.3] — 2026-07-30** (`CHANGELOG-HISTORY-EARLY.md`). Release publication
  only from an approved annotated version tag; merging a pull request never
  changes the version or creates a release. GitHub Releases are the canonical
  changelog from the governed `v1.4.3` tag onward.
- **Invalid historical record: 1.5.0 — not released** (EARLY). Generated by the
  retired push-to-`main` release automation; retained as historical context only,
  not an accepted release or release-note baseline.
- **[1.4.1] — 2026-07-26** (EARLY). CS2 hardening: assembly coverage gate, a
  dedicated Glock-18 component tree that does not reuse knife topology,
  structure-first part guidance, strict map-stripped blockout evidence, and
  geometry-integrity checks.
- **[1.4.0] — 2026-07-25, Weapon Pipeline** (EARLY). CS2 intake and provenance
  contract with an atomic `cs2-intake.json` hand-off, bilingual BM25 local search,
  family-specific reconstruction, evidence-backed CS2 review, and projection-first
  finish matching with procedural finishes as a disclosed fallback.
- **[1.3.0] — 2026-07-22** (EARLY). Divine Eye deterministic review ensemble,
  input integrity, geometry-truth gates, texture-finish classification, reference-
  grounded gradient stops, the `candy-coat` finish, CIEDE2000 colour math,
  report-only colour signals, `InstancedMesh` emission, the `ground-blade`
  primitive, and dependency-free cutouts. Noted then: pure Python 3.10+ stdlib in
  `forge/`, 20/20 forge test suites green.
- **[1.2.0] — 2026-07-21** (EARLY). Humanoid character generator: anatomy-aware
  track, proportion-lock and feature-placement gated passes, per-part materials,
  hash caching, real extrude/lathe/tube geometry, public ROADMAP and README
  showcase.
- **[1.1.0] — 2026-07-15** (EARLY). Detail-first analysis: a required
  `detailInventory`, and a strict-quality gate blocking code generation until
  every detail maps to a real component or material entry.
- **[1.0.0] — 2026-07-15** (EARLY). Object pipeline: staged sculpt passes with a
  visual gate on each, image suitability validation, `ObjectSculptSpec`,
  render-vs-reference review, action-ready hierarchy, code-only output.

## Detail Files

- `CHANGELOG-HISTORY-2X.md` — full entries for [2.0.1], npm CLI 0.2.0 / 0.1.1 /
  0.1.0, and [2.0.0]. Open with `muse.read` for the exact plugin breaking changes,
  harness version floors, Stage R step order, installer exit codes, or the
  known limit stated at 2.0.0.
- `CHANGELOG-HISTORY-15X.md` — full entries for [1.5.2], [1.5.1] and [1.5.0].
  Open with `muse.read` for clip/loop definitions, rig-gate rules, the hair and
  chirality measurements and thresholds, or the known limits stated at 1.5.0.
- `CHANGELOG-HISTORY-EARLY.md` — full entries for [1.4.3], the invalid historical
  1.5.0 record, [1.4.1], [1.4.0], [1.3.0], [1.2.0], [1.1.0] and [1.0.0]. Open with
  `muse.read` for the CS2 pipeline as first built, Divine Eye's signal list, or
  what the invalid record actually contained.
