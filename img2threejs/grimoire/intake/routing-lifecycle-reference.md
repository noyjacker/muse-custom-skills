# Four-Group Lifecycle Reference (Not Runnable In This Release)

Detail for [`routing.md`](routing.md). Open only to understand the historical
build-strategy / quality-review / repair / terminal / composition contracts, or to
check a claim about them. **None of it is an instruction to run integrated build or
review:** `decision.py`, `terminal.py`, `cs2_evidence.py`, routed placement, routed
`next.py` edits, and `route.py --complete-child` return `status: unsupported`,
`reasonCode: routing-only`, exit 3 before work or disclosure, including direct
`img2 core-run`, explicit Jev, and caller-supplied policy. No production lifecycle
policy ships. Routed completion is unavailable for everyone.

## The four groups and their typed edges

`decision_control.GROUPS` is the single table. Each group has one context kind, one
question-set version, one typed Jev edge, and one Jev command (`jev_cli_bridge.EDGES`):

| Group | Context kind | Advisory kind | Question set | Jev step / command |
|---|---|---|---|---|
| `routing` | `img2.route-context` | `img2.route-advisory` | `route-questions-v3` | `jev-decision-routing` / `decision-routing` |
| `build-strategy` | `img2.build-strategy-context` | `img2.build-strategy-advisory` | `strategy-questions-v1` | `jev-decision-build-strategy` |
| `quality-review` | `img2.quality-review-context` | `img2.quality-review-advisory` | `quality-review-questions-v1` | `jev-decision-quality-review` |
| `repair` | `img2.repair-context` | `img2.repair-advisory` | `repair-decision-questions-v1` | `jev-decision-repair` |

| Group | Base-side entry | Command-line entry |
|---|---|---|
| `routing` | `Router` in `forge/stage0_route/route.py` | `python3 forge/route.py` |
| `build-strategy` | `StrategyDecision`, `NativeStrategyDecision`, optional `BestOfN` | `forge/decision.py strategy-spec` or `strategy-build` (disabled) |
| `quality-review` | `review_quality`; provider-specific terminal context/consumers | `forge/decision.py quality` (disabled) |
| `repair` | `prepare_repair`, `begin_repair`, `finish_repair` | `forge/decision.py repair` (disabled) |

`workflow_decisions.WorkflowDecisions` calls these actual adapters, not a generic
consult that skips their preflight. New routed children receive the lifecycle steps
through `workflow_state.attach_lifecycle_steps`; ordinary legacy states are not
implicitly migrated. Routing alone still does not mean strategy, review, or repair
ran. `BestOfN` remains a separate trusted-host API, not an automatically executed
route outcome.

Provider answers never grant acceptance in any group:

- Repair rejects the operations `disable-gate`, `lower-threshold`, `hide-component`,
  `remove-required-component`, `unlock-pass`, `change-policy` and the fields `gates`,
  `thresholds`, `policy`, `qualityPolicy`, `criticalFeatures`, `requiredComponents`,
  `permissions`, `passLocks`, `provenance` (`stage4_review/repair_decision.py`).
- Build strategy freezes component membership, global fields, and every quality, gate,
  threshold, policy, criticalFeatures, acceptance, and decisionRefs field
  (`stage2_spec/strategy_decision.py`).
- Quality review returns `continue` only when the independently measured report passes
  AND the semantic answers pass; either failing returns `refine`; missing evidence
  returns `request-input` (`stage4_review/quality_decision.py`). A `continue` is a
  pass-level action, not terminal scene acceptance.
- Application/retention adapters validate actual outputs and measured or authenticated
  semantic comparison evidence before journalling `completed` or `rejected`. The
  shared `DecisionController.finish_application` records that outcome; it does not
  itself measure quality.

### Answer rejection

The controller rejects answers naming a candidate outside the offered set (`out-of-
set`); targeting another group, subject, context digest, or model (`group-mismatch`,
`subject-mismatch`, `context-digest-mismatch`, `model-mismatch`); or carrying
executable, secret, or path-like fields — keys such as `prompt`, `code`, `command`,
`instructions`, `disableGate`, `lowerThreshold`, `decisionRefs`, or any key ending in
`path`, and strings starting with `/`, `~/`, `file:`, or a drive letter (`unsafe-
context`).

## Child checklists and the historical lifecycle CLI

### Owner profiles

Owner profiles are approved by the base, never by a card or an answer:

| Selected route | Owner profile | Terminal output kind |
|---|---|---|
| `base:generic` (3D request) | `generic` | `3d-object` |
| `character` | `character` | `rigged-3d` |
| `cs2` | `cs2` | `3d-object` (the card's `spec-augmentation` is consumed inside the child) |
| `interior` | `interior` | `3d-scene` |
| `pixi2d` (2D request) | `pixi2d` | `2d-scene` |

Child checklists: `generic`, `character`, and `cs2` retain their sculpt/profile work.
Interior retains its six native intake/exclusion/workflow/authoring/export/delivery
steps; Pixi retains its six snapshot/capture/produce/visual-review/publish/
editable-review steps. New routed children also receive `strategy-spec`,
`strategy-build`, `quality-review`, and `repair-decision` at the relevant
spec/build/review/publication boundaries. All start pending. Creating them builds
nothing. An `interior` child receives `routeChild.excludedObjectIds`: every other
resolved object, sorted. Two interior containers are refused (`multiple-containers`).

Historical form (returns `routing-only`):

```bash
python3 forge/decision.py strategy-spec --workspace WS --run-id RUN \
  --child-state .img2threejs/objects/ID/rev-N/state.json --request REQUEST \
  --policy-module /absolute/host/policy.py --policy-sha256 POLICY_SHA256 \
  --harness-root R --harness-sha SHA --harness-executable R/bin/img2.mjs --harness-sha256 HEX
```

`strategy-build`, `quality`, or `repair` named the corresponding next boundary. The
host policy module exports
`build_policy(workspace: Path, state_path: str) -> WorkflowPolicy`; candidate JSON
cannot supply scope, permission, or provenance authority. Its canonical regular `.py`
file must be outside the workspace/provider/harness trees, with an independently
approved exact digest. The shared `host_policy.pinned_policy_module` pins that file
only: Python, imports, and callback dependencies remain trusted host code, not an
importer sandbox or authenticated provenance. Missing policy never auto-approves.
Native strategy requires its actual host-approved validator, pass resolver, and live
native permission authority; base strategy runs the real strict spec validator.

Strategy/repair requests use `operation: select`, `begin`, or `finish`. Selection
leaves the step pending. Strategy completion requires an actual separate
`candidates/rev-N/` spec matching the selected validated full proposal; original
inputs and the incumbent remain intact. The lifecycle's `candidateRevision` is not a
promotion of `routeChild.revision` or the parent artifact. Pass quality requires
current matched diagnostics before consulting; a passing review skips only
unnecessary repair. A fresh deterministic failure or an authenticated failed semantic
review and scoped permissions are required for repair; retained repairs require fresh
build/capture/review, and rejected trials never replace the incumbent.

Semantic-only repair binds before `quality_review` and after `after_quality_review`
as `{context, record}` pairs consumed from the actual controller journal. After
`repair` operation `begin`, submit the successor's matched evidence through `quality`
operation `trial`, using the begun application's `trialRevision`. This records
`decisionPending.afterQualityReview` without completing quality, retaining the repair,
or promoting the incumbent. Repair `finish` consumes that stored review; an optional
request `afterQualityReview` must exactly match it, never supply authority. Frozen
`criteria.semantic` specifies `targetQuestion`, `minImprovement`, tolerances for every
protected question, and, for critical choices, explicit
`choiceScores: {pass: 4, fail: 0}`. Matching caller-written scores are not authority.
The camera binding must be `img2.repair-camera` v1 with actual per-view
`matrixWorld`, `projectionMatrix`, `framing`, complete pose transforms, `timeMs`,
dimensions, and renderer configuration. Before/after physical capture meaning and
rubric must match; the host independently admits those bytes against the real
producer. Arbitrary matching JSON cannot authenticate a capture.

A nonvisual deterministic hard-gate failure can reach repair through a journalled
`workflow-quality-blocked` receipt and child `decisionBlocks`, without pretending
visual review ran or passed. Completion verifies that block and its successful
repair; final acceptance still requires current answered passing quality, never an
unrepaired/skipped block.

Only current `controller.consume` plus held-lease verification may persist
`decisionRefs` and mark the matching boundary. Terminal verification revalidates the
journal-backed applications, revision chain, and mandatory prior-pass receipts
against immutable candidate snapshots. Deleting lifecycle metadata or receipts from a
routed child is a refusal, not a legacy-state exemption. Login suspension returns the
existing command and a two-prompt limit; no command loops over login prompts.

Historical `--complete-child` revalidated the saved decision and child without
rerouting or a model call, marking the parent's `object:<id>` row done only after:
the parent still matches the re-derived plan (`stale-parent`,
`invalid-parent-checklist`), no final row has started
(`composition-already-started`), the child state is complete with every final and rig
step done (`child-terminal-gates-incomplete`), the child's artifact loads and names
this object and kind (`child-artifact-mismatch`), and the provider's terminal
authority passes. The sole no-repair exception is a skipped `repair-decision`
authenticated by the held journal-backed lifecycle verifier against passing quality;
other skipped native/final/rig gates still block completion. A completed child is not an accepted composed scene. Its output carried
`childObjectId` and `parentStatus`.

## Terminal artifact ownership

**Terminal authority is conditional.** `RouteAuthority.verify_terminal` dispatches CS2
to `CS2TerminalAuthority` and base/interior/character to `NativeTerminalAuthority`;
Pixi uses its reviewed gate, semantic consumer, and `PixiCaptureAuthority`. Missing
or revoked host policy, unsupported input, stale evidence, a failed measurement, or
an unauthenticated review blocks that child. A file digest, provider-authored pass
flag, or editable `review.json` is never authority.

| Owner | Required independent boundary |
|---|---|
| `generic`, `interior` | Host-reviewed exact source/dependency closure; actual native/static geometry and approved-camera material/part captures; matched journal semantic review; fresh native replay at completion |
| `character` | The same source/runtime approval plus actual GLB skin/animation data, frozen world-space vertex parity across pose fractions, at least twelve blocking gates and meaningful browser views |
| `cs2` | Explicit source/classification/calibration and complete browser-bundle approval; actual delivered-GLB two-phase capture and measured mechanical gates; shared semantic identity/finish/critical-feature review; independent rerender and blocking gate |
| `pixi2d` | Independently approved requirements and exact editable ESM source/asset/dependency closure; answered journal-authenticated semantic review; fresh independently owned CDP replay plus reviewed blocking gate |

Native structural/material captures do not establish semantic identity: each required
part and critical feature still needs the bound semantic judgment. Interior's actual
bpy audit and four views are structural evidence, not a substituted identity/visual
pass. Pixi executes trusted, reviewed code in the same realm; it is not
arbitrary-JavaScript confinement or proof of source/build equivalence. CS2
pixel/mechanical surrogates do not authenticate source truth, recover a physical
BRDF, or prove asset identity. These are per-child gates, not scene acceptance.

CS2 host policy requires `browser_root` and the complete immutable `browser_files`
inventory from `browser_runtime.snapshot_browser_bundle`; a hash of only the launcher
is insufficient. Hashing is not host review. Provider cache exemptions are relative to
the approved provider root; ancestor directory names cannot exempt unapproved imports.

**Terminal prepare/consult/completion handoff.**
`RouteAuthority.prepare_terminal_review(verify, object_id)` runs fixed approved local
producers and returns the exact shared quality-review context without a paid
consultation or acceptance. Consultation must occur outside the held parent
transaction; final verification consumes the actual journal record and independently
reruns the capture/gates. Pixi, native, and CS2 semantic consumers accept only actual
controller-authenticated `jev:` or proven-outage `model:` records with matching
subject/evidence. A decider string or saved provider-authored review alone cannot
authorize one.

Historical CLI forms — all three return `routing-only` before opening workspace files
or loading policy, and neither explicit Jev nor a caller-supplied policy changes that:

```bash
python3 forge/terminal.py prepare --workspace WS --run-id RUN --object-id ID --decision-ref REF \
  --policy-module /absolute/host/route-policy.py --policy-sha256 POLICY_SHA256 \
  --harness-root R --harness-sha SHA --harness-executable R/bin/img2.mjs --harness-sha256 HEX
python3 forge/terminal.py consult --workspace WS --run-id RUN --object-id ID --decision-ref REF \
  --policy-module /absolute/host/route-policy.py --policy-sha256 POLICY_SHA256 \
  --harness-root R --harness-sha SHA --harness-executable R/bin/img2.mjs --harness-sha256 HEX
python3 forge/route.py --workspace WS --run-id RUN --complete-child ID --decision-ref REF \
  --policy-module /absolute/host/route-policy.py --policy-sha256 POLICY_SHA256 \
  --harness-root R --harness-sha SHA --harness-executable R/bin/img2.mjs --harness-sha256 HEX
```

The route policy factory interface is
`build_route_policies(workspace: Path, run_id: str) -> route_authority.RoutePolicies`.
Its four live maps are `pixi_quality`, `pixi_capture`, `cs2_terminal`, and
`native_terminal`; they contain the separately reviewed per-object policy objects
described above. The shared pinned-module loader checks the host-approved file outside
workspace/provider/harness roots and the base checkout, not the authenticity of that
module's imports or the truth of its source-review claims. Both terminal commands
regenerate context from actual approved producers; `consult` never trusts a caller's
saved context, even after `prepare`. Preparation makes no paid call and writes no
review link. Consultation runs outside the parent transaction and links only an
answered, reverified `quality-review` journal record to the immutable hash-named
context. Neither command accepts a child. Only subsequent verified completion can
mark the parent child row ready, never the whole scene delivered. No terminal
invocation can select a fallback program in this release.

**Artifact ownership (3D).** Each child terminal artifact is a D18 manifest
(`route_artifact.validate_artifact`: `objectId`, `outputKind`, `files` with SHA-256,
metre/+Y/+Z frame, `bottom-centre` pivot, `scaleEstimate`, `roomDimensions` for a
scene, `rig` for rigged output). Composition adds three ownership fields
(`stage6_compose/compose.py`):

- `ownerRoute`: must equal the inventory row's `ownerRoute` (the candidate id);
- `ownedObjectIds`: exactly the inventory object ids this artifact owns. Repeated
  separately placed instances share `instanceOf`, `ownerRoute`, and
  `artifactObjectId`;
- `excludeComponents`: on the single `scene-container` artifact, exactly the ids of
  every independently routed object it must NOT contain. An interior child's own
  completion check also requires `ownedObjectIds == [objectId]` and
  `excludeComponents == routeChild.excludedObjectIds`
  (`interior-exclusion-binding-mismatch`).

File paths in the manifest are relative to its child workspace, not the parent
workspace. The composer resolves them against the artifact manifest directory and
checks the resulting files without modifying the manifest.

## Composition

`python3 forge/compose.py scene --workspace WS --request REQ --output-dir DIR` writes
a NEW candidate directory with `scene.mjs` and `scene.json`; it never advances state,
consults a provider, or accepts delivery. `gates --workspace WS --composed scene.json
--measurements M --inventory INVENTORY` runs the scene gates over externally produced
measurements, taking the expected object ids from the inventory, never from the
scene. A measurement is `{value, producer, sceneSha256, referenceSha256}`; a missing
or stale one is `unevaluated`, never a pass. Exit `0` success or pass, `2` usage or
unreadable input, `3` refusal or gate failure. Scene and gate results carry
`deliverable: false`. 2D returns a bypass without reading files.

Source-only artifacts refuse composition (`source-consumer-unavailable`): the
current consumer needs actual supported GLBs; unsupported light/compression
extensions remain blocked. The actual placement/measurement producer commands in
`forge/compose.py` are:

```bash
python3 forge/compose.py prepare-placement --workspace WS --request INPUTS --output-dir PREP \
  --host-pins HOST_PINS --host-pins-sha256 HEX
python3 forge/compose.py consult-placement --workspace WS --request PREPARATION_REQUEST --run-id RUN \
  --harness-root R --harness-sha SHA --harness-executable R/bin/img2.mjs --harness-sha256 HEX
python3 forge/compose.py place --workspace WS --request DECIDED_PLACEMENT_REQUEST --run-id RUN \
  --harness-root R --harness-sha SHA --harness-executable R/bin/img2.mjs --harness-sha256 HEX \
  --output-dir PLACEMENT
python3 forge/compose.py measure --workspace WS --request MEASUREMENT_INPUTS --output-dir MEASURED \
  --host-pins HOST_PINS --host-pins-sha256 HEX
```

`HOST_PINS` has exactly `chrome` and `modules`; its independently supplied SHA-256 is
host approval, not a value proposed by the request. Preparation uses actual GLB
dimensions, a rerun camera solve, explicit depth/support observations, and an
admitted metric landmark span. Non-container objects need a known `classId` in
`_shared/size_priors.json`; unknown classes block. Those frozen bands are provisional
engineering bounds, not independent corpus calibration. Size/yaw choices are
journal-backed shared `build-strategy` decisions, consumed under the parent lease
before placement. The producer name and digest alone never authenticate depth,
support, camera landmarks, or masks.

`measure` renders the exact current scene with host-pinned Chrome/modules and derives
scene geometry, object-ID foreground, and image metrics. An optional
`reference_mask` must bind the exact reference digest, dimensions, and Boolean pixels;
the parent independently admits its producer. No caller scores substitute for these
measurements. The `request` command joins `--state`, `--inventory`,
`--reference`, and `--placement` into a compose request; it is a structural join, not
producer authentication or permission to deliver.
