# Changelog

All notable changes to **img2threejs** are documented here, following
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html). This file is the current
summarized record; entry-by-entry text is in the detail files at the end, and where an
older entry was later narrowed, the boundary stated here wins.

## [Unreleased]

### Current boundary: routing-only integration

- The integration release only decides routes and creates pending children
  (`--create-children`). Integrated build, consultation and completion are refused
  (`routing-only`, exit 3) before work, disclosure or policy loading — including with
  explicit Jev and through direct core entrypoints. No production lifecycle policy
  ships; pending-child status stays read-only through `next.py --state`. The
  decision, terminal, composition and native machinery below does not widen this.
- Ordinary routing uses local host-model questions by default (`--decider model`),
  with typed answers and honest non-Jev provenance; a journal-backed
  `authorizationId` scopes workspace/run/source/request/model/budget to routing only,
  without Jev auth or a TTY. Explicit `--decider jev` keeps its paid-call consent and
  release pins, and default preflight excludes Jev; explicit
  `preflight.py --decider jev` adds its unchanged registration, pin, decision-edge and
  auth gates. Eligibility and confidence thresholds are unchanged.
- Executable outage fallback is refused at CLI ingress, shared dispatch and the OMP
  adapter (`fallback-disabled`); neither an outage nor Jev consent authorizes another
  image recipient. This supersedes the earlier `--fallback-command` entry in the
  detail file. Routing is advisory and base-owned — a provider answer only chooses
  among base-admitted candidates and never grants acceptance — and Pixi2D is reached
  only by an explicit 2D request (`--expected-output 2d`).
- Default-host usage is labelled honestly: `0/0` is unavailable/unverified, positive
  counts are self-reported, and ledger totals are neither measured charges nor an
  enforceable spend cap (`--require-enforceable-spend-cap` refuses before routing).
  V1 accounting is unchanged: the 64,000 per-decision limit still rejects the
  reported 227,239-token dragon case.

### Textured profile and likeness

- The `textured` profile (`forge/textured/`: inspect, normalize, render, sheet,
  generate, likeness, decide, deliver) turns a reference image into a generated,
  textured GLB, cleaned and rendered with bpy and measured in a budgeted,
  consent-gated likeness loop (up to four generations) that never prints keys;
  no-account mode journals `model:<id>`. It is the default for `forge/state.py init`
  when a generator MCP tool is configured, and `state.py init --domain D` uses the
  generator-based default and prints the chosen path; procedural profiles are
  explicit opt-in. `docs/TEXTURED.md`
  is the contract. This repository makes no generator call (the host's MCP tool is an
  agent step); there is no rig/LOD and no live Jev run.
- Named host-model likeness review and candidate comparison work without installing
  or logging in to Jev, with user attestation required even when a Jev key exists. At
  the generation cap, choose only among passing candidates or stop without delivery.
- The generation cap comes only from workflow state (`--max-generations` can only
  lower it; `textured.maxGenerations` must be an int in 1..8). Superseded attempts
  count against the original cap, cap increases and duplicate historical inputs are
  refused, `--overwrite` is refused once a likeness or decision exists, and replaced
  receipts are archived as `superseded-K.json` so credit totals stay append-only.
  Asset paths must resolve inside `gen-N/`, including external buffers, textures and
  material libraries (absolute, `..`, `file:`/`http(s):` and symlink escapes are
  refused; binary FBX is not parsed). Legacy receipts without cap/hash authority fail
  closed for owner reconciliation.
- Likeness is bound to the complete
  generated/inspected/normalized/rendered/reference/sheet hash chain and judged
  receipts are immutable. Model answers require a live v2 grant and cannot replace
  Jev verdicts or declare an outage; `decide` and delivery revalidate every binding,
  `--gen` cannot bypass acceptance, and delivery stages first and restores the prior
  final on activation failure. Captures render embedded GLB textures via only the
  required blob connections, and an image-loader failure refuses capture rather than
  silently succeeding untextured.

### Jev accounting, credentials and pins

- `invalid-credential`, `request-too-large`, `credential-in-context`,
  `missing-placement-evidence` and `consent-busy` are hard input refusals, never
  provider outages. Send receipts are consumed with an exact 64,000-token
  reservation: proven unsent/rejected calls release it, billed malformed responses
  keep their debit, unknown sends cannot authorize fallback, and cached reuse needs a
  persisted host-verified settlement and never double-debits. Known usage is
  accounted before semantic validation; identical requests are not resent.
  Prepared-image manifests are parsed separately from context JSON so base64 bodies
  do not hit the 16,384-character context-string limit; strict metadata, hash and
  receipt bindings remain. Placement requires typed camera/depth/support/size-prior
  facts from hash-bound records before Jev dispatch — never model-invented defaults.
- Purpose-scoped v2 legacy grants are retained; a v1 grant needs personal
  re-attestation, absent pinned auth is not proof of no account, and only routing is
  exposed even with a broader historical grant. Credential probes prefer the selected
  Jev installation (a stale default cannot shadow it, invalid selected bytes fail
  closed, per-user credential presence vetoes). Inventories verify from one bounded
  archive of a separately pinned host Git, with live no-follow hashes and no trust
  cache. The Jev 0.5.0 CLI import surface and every `REQUIRED_PROVIDER_FILES` entry
  are pinned; the core release lock is regenerated for Jev
  `4961464246734dbfbc0e4b8b60adbe9a9b8192e9` with pin-parity tests. Coordinated
  Harness pins remain PR candidates.

### Routing v3, native character, composition, CS2

- Routing questions v3 separate typed localization from route selection, expose the
  full inventory, and keep valid absence as reconciliation data. The isolated 44-case
  repair regression scored derived-owner accuracy 26/50 and human Box recall 46/60,
  below both promotion floors (334,113 ledger tokens, 129 attempts, 44 consents
  revoked); no calibration, held-out quality, native delivery or release
  qualification is inferred.
- An opt-in `native-character-v1` child is created only when host
  `AggregateAuthority.approve_native_character` (default rejects) approves the exact
  workflow/profile/provider/subject/revision/crop, re-checked on resume and before
  writes; pass resolution uses only host `NativePolicy` callbacks, completion needs
  journal-verified receipts and independent terminal verification, and no production
  authority ships. Native-ness is cross-checked against parent descriptor, plan and
  rows; a skipped `repair-decision` needs journal-verified passing `quality-review`;
  pass publication is `fcntl.flock`-guarded and aborts on drift. Erasing every native
  claim in both states remains undetected (review P1-1, expected-failure test).
- Composition re-hashes scene and inputs without authenticating producers,
  distinguishes `capability-unavailable` from run-wide outages, returns structured
  refusals, and offers an offline compose-request that approves nothing. Repeated
  instances share their leader's child; routed interior children carry sorted
  `routeChild.excludedObjectIds` rederived at completion, and multiple interior
  containers are refused. Semantic repair, decision/terminal boundaries and
  `--complete-child` are in the detail file, under the routing-only boundary.
  Unsafe state locks refuse as `state-lock-unsafe` (10-second retry, then
  `state-lock-timeout`), publishing nothing.
- The CS2 0.3.0 run-request gate ABI requires authenticated context/run/report
  bindings; incompatible gates and mismatched replay envelopes are rejected and
  global selection is discovery only. `cs2_evidence.py prepare|consult` refuses
  before policy loading, capture or consultation. The CI fixture is exact CS2
  `edec2d3afcf9b4d63376ef63938d5727ea1baa20`, not a final release-lock update;
  native/classification/calibration and semantic approval remain separate.

### Character split (targets v2.1), installation, limits

- The in-repo `character` domain is removed; `plugin-character` carries the full
  character workflow (anatomy, hair, materials, Stage R rig and animation), so the
  base names no domain and the v2.0 split closes. The seam forbids base imports of
  plugin code, and identical input must emit identical Three.js output across the
  move. `forge/route.py` writes `animated-character`; a state file with profile
  `character` fails closed. The character probe accepts the `" LTS"` bpy suffix
  (e.g. `4.5.15 LTS`); every other version shape still fails closed. This supersedes
  the v2.0.0 known limit.
- Ordinary installation selects the four domain plugins with Jev optional;
  `dependency-missing:<probe>` names missing executables while pin verification stays
  fail-closed. E2E gains `--role` and `--observation key=value`, uses trusted
  `IMG2_BLENDER_PYTHON` for `interior-bpy>=4.3`, and documents the root
  `provision.json` schema in `docs/E2E.md`. Python 3.10 browser hashing, the skill
  budget and the install anchor are restored; CS2 fixtures need an explicit pinned
  checkout and CI has no missing-fixture skip.
- The internal Jev decision foundation (controller, supplied-report checks, offline
  benchmark, scene checks) implies no automatic profile selection, adapters, pass
  hooks, composition or live qualification, and scene checks neither produce
  measurements nor authorise delivery. No real-image held-out quality, general
  Blender parity, live Jev delivery or end-to-end release acceptance is claimed;
  native/visual acceptance and character material baselines remain unverified. The
  decision lifecycle is in `grimoire/intake/routing.md`; plugins (`interior`,
  `character`, `cs2`, `pixi2d`, `jev`) are described in `docs/PLUGINS.md`.

## [2.0.1] — 2026-11-05

Ships post-v2.0.0 `SKILL.md` plugin-routing guidance for `npx img2threejs install`
(latest GitHub release, #186); `forge/` and `grimoire/` unchanged. Profile preflight
never falls back to `generic` silently. Release notes are generated from v2.0.0,
not v1.4.3.

## npm CLI 0.2.0 — 2026-11-05

CLI versions are independent of skill releases. Without `--ref`, `install`/`update`
resolve the latest GitHub Release (prerelease/SHA/branch targets refused); a beta
ahead of stable is left alone. Limits: Node `fetch` ignores `HTTPS_PROXY` (pass
`--ref <tag>`), and Windows is not supported yet.

## npm CLI 0.1.1 — 2026-10-07

Tag-driven trusted publishing for `cli-vX.Y.Z` releases without a stored npm token;
skill releases stay independent.

## npm CLI 0.1.0 — 2026-10-07

First public npm publish: pinned-tag/commit skill install, `--host` support, one
managed checkout per commit, offline `--dry-run`, downgrade rejection in `update`.

## [2.0.0] — 2026-09-05

**The Plugin Update.** Breaking: `cs2` (harness >= 0.2.1) and `animated-character`
(harness >= 0.2.3) are served by installed plugins; in-repo domain modules are
removed, missing plugins fail loud, and in-flight workspaces refuse while the
provider is absent and resume on reinstall. Persisted checklists do not migrate.
Domains are no longer inferred from target names, local-spec search defaults to
`core_3d`, `objectClass.cs2` becomes `objectClass.domain`, and `weapon-v1.4` needs no
CS2 marker. `forge/_shared/domains/` is a presence-registered registry; the base
pipeline holds no domain list.

Rigging may only add: nine Stage R steps join the checklist in enforced order
(repair, freeze, bind, parity); `mesh_parity.py` freezes geometry attributes over
packed bytes (not skin weights); `glb_rig_reference.py` reads the rig from the GLB and
matches joints by position. Fixed the `THREE.Skeleton`/`updateMatrixWorld` ordering
in `emit_rig.py` and double-baking in the factory generator. The Lee Sin doc claim
was corrected: all 1,353 channels in 11 clips target deform joints. The then-known
limit (base still naming `character`) is superseded by the Unreleased split.

## [1.5.2] — 2026-08-25

**A clip that exists is not a clip that plays.** `forge/stage5_rig/` gains clip
measurement/classification, proximity skin conditioning (holes 974 px/30 blobs →
287 px/15, creases ~16% worse — do not disable it to chase creases), action design
with the `foot_slide` gate, G1–G10 rig gates (`unevaluated` is never a pass), and the
animation runtime emitter. Loop is corrected to `poseReturn ≤ 0.5°` plus hip return
`≤ 0.01H`; unmeasured loop emits `LoopOnce`. Limb bands are hip-relative.

## [1.5.1] — 2026-08-22

Code-only skin/cloth material profiles; multipart GLB labels from measured bounds
with semantics provisional until render confirmation; flat-colour and swept-arc
geometry gates; `SKILL.md` deduplicated to one gate sequence; SDF quad pass bounded
on all axes.

## [1.5.0] — 2026-08-12

**The Character Update** (supersedes the unreleased `1.4.4-beta` line). Rigs derived
from the component tree (61 components, 49 bones), geodesic skinning, structure-only
payload validation, canonical proportions. Hair becomes a five-stage subsystem with
`(u, v)`-bound roots, `standProud` clearance and a hard `scalp_exposure` gate; shell
tier by measurement, `plane-card`/`tube`/`box` rejected. Left/right is the derived
`CHARACTER_LEFT_SIGN` with hard chirality gates (threshold `0.025`). Interior
difference joins review (IoU alone scored a faceless model `0.8803`), with the Divine
Eye fitting loop and material analysis that never decides from colour alone. Adds
`tapered-sweep`, camera fitting, `probe_glb.py`, non-approving vision adapters, a
stdlib JPEG decoder,
workflow state with correction ceilings, and routing that fails closed below `0.82`
confidence. Limits then: no hair-profile compiler, `scalp_exposure` measures spec
points, derived hair thresholds, unpopulated `BoneSpec.ik`, no pose-sweep gate, hair
dynamics/strand hair permanently out of scope.

## [1.4.3] — 2026-07-30

Releases publish only from an approved annotated tag; merges never release. GitHub
Releases are canonical from the governed `v1.4.3` tag onward.

## Invalid historical record: 1.5.0 — not released

From the retired push-to-`main` automation; context only in the history detail file,
not a release or baseline, and distinct from `[1.5.0]` of 2026-08-12.

## [1.4.1] — 2026-07-26

CS2 hardening: assembly coverage gate, dedicated Glock-18 tree, structure-first part
guidance, strict map-stripped blockout evidence, geometry-integrity checks.

## [1.4.0] — 2026-07-25

**Weapon Pipeline.** CS2 intake/provenance contract, bilingual BM25 search,
family-specific reconstruction, evidence-backed review, projection-first finishes
with disclosed procedural fallback, and Divine Eye calibration beyond IoU.

## [1.3.0] — 2026-07-22

Divine Eye deterministic review, input integrity, geometry-truth gates, texture-finish
classification, gradient stops, `candy-coat`, CIEDE2000, report-only colour signals,
`InstancedMesh` emission, `ground-blade`, dependency-free cutouts. Pure Python 3.10+
stdlib in `forge/`.

## [1.2.0] - 2026-07-21

**Humanoid character generator:** anatomy-aware track, proportion-lock and
feature-placement passes, per-part materials, hash caching, real extrude/lathe/tube
geometry, public ROADMAP and README showcase.

## [1.1.0] - 2026-07-15

**Detail-first analysis:** required `detailInventory`; strict-quality gate blocks
codegen until every detail maps to a component or material entry.

## [1.0.0] - 2026-07-15

**Object pipeline:** staged sculpt passes with visual gates, suitability validation,
`ObjectSculptSpec`, render-vs-reference review, action-ready hierarchy, code-only
output.

[1.5.2]: https://github.com/img2threejs/img2threejs/compare/v1.5.0...v1.5.2
[1.5.1]: https://github.com/img2threejs/img2threejs/compare/v1.5.0...v1.5.1
[1.5.0]: https://github.com/img2threejs/img2threejs/compare/v1.4.3...v1.5.0
[1.4.3]: https://github.com/img2threejs/img2threejs/releases/tag/v1.4.3
[1.4.1]: https://github.com/hoainho/img2threejs/compare/v1.4.0...4e9fbecae0e63b370581737c89991d4dca84c287
[1.4.0]: https://github.com/hoainho/img2threejs/releases/tag/v1.4.0
[1.3.0]: https://github.com/hoainho/img2threejs/releases/tag/v1.3
[1.2.0]: https://github.com/hoainho/img2threejs/releases/tag/v1.2.0
[1.1.0]: https://github.com/hoainho/img2threejs/releases/tag/v1.1.0
[1.0.0]: https://github.com/hoainho/img2threejs/releases/tag/v1.0.0

## Detail Files

- `CHANGELOG-UNRELEASED-DETAIL.md` — full `[Unreleased]` entries. Open with
  `muse.read` when implementing, reviewing or releasing the unreleased work, or when
  an exact refusal name, pin, threshold or test change matters.
- `CHANGELOG-HISTORY.md` — full entries for every released version, including the
  invalid historical 1.5.0 record and per-release known limits as stated then. Open
  with `muse.read` for exact added/changed/fixed lists of a specific release.
