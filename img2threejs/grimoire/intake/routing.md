# Routing And The Four-Group Decision Lifecycle

Read this before running `python3 forge/route.py` or reporting a route or pending child.
**Routing-only release:** route decisions and pending child creation are supported. The
historical lifecycle contracts are reference only (see Detail Files), not instructions to
run integrated build or review. `decision.py`, `terminal.py`, `cs2_evidence.py`, routed
placement, routed `next.py` edits, and `route.py --complete-child` return
`status: unsupported`, `reasonCode: routing-only`, exit 3 before work or disclosure,
including direct `img2 core-run`, explicit Jev, and caller-supplied policy. Use
`forge/next.py --state <child-state>` to read a pending checklist without running or
changing it. No production lifecycle policy ships. Routed completion is unavailable for
everyone. Standalone procedural and textured workflows are separate; textured likeness
defaults to an attested host model.

Routing decides which approved workflow owns each object; it never builds or accepts a
model. Report decisions and pending children as progress, never as a finished or
accepted deliverable.

## What is and is not proven

Real-image held-out quality is unqualified; fixture/caller attestations are not expert
provenance. D18 integrity is not native parity, and narrow character/Pixi/live-Jev
probes are not qualification (live Jev: 52% owner resolution, 76.7% box match, below
85%/80% floors, on reused images). Terminal mechanisms need host approvals, independent
producers, fresh replay, and authenticated semantic review. Exact limits:
[`routing-qualification.md`](routing-qualification.md).

## Authority: what the base owns, what an answer can do

The base owns, and a provider answer can never change: the candidate set and who is
eligible; consent, the token budget, the 60-minute object deadline, and the correction
ceilings; evidence binding (every context binding carries a SHA-256 re-read before and
after use, `decision_control._binding`); the journal and workspace lease
(`.img2threejs/route/journal.jsonl`, `.img2threejs/route/lease.json`); and owner-profile
approval, terminal gates, artifact validation, composition, and acceptance.

A primary decider (local host or explicitly consented Jev) only answers typed
questions about base-filtered candidates. Out-of-set, group/subject/context/model
mismatches, and executable/secret/path-like fields are rejected (`out-of-set`,
`*-mismatch`, `unsafe-context`; full list in the lifecycle reference).

A provider answer never grants acceptance: `forge/route.py` always prints
`executionAuthorized: false`, and with a child operation always
`terminalStatus: "incomplete"`, `terminalAcceptance: false`, `deliverable: false`.

The four decision groups are `routing`, `build-strategy`, `quality-review`, and
`repair` (`decision_control.GROUPS`); only routing runs here. Provider edges
(`stage0_route/discovery.EDGES`, resolved via `img2 capabilities`): `pixi2d`
image→`pixi2d-scene`/`2d-scene`, `interior` image→`interior-scene-candidate`/`3d-scene`,
`character` `character-mesh`→`rigged-character`/`rigged-3d`, `cs2`
image→`cs2-skin-spec`/`spec-augmentation`, intrinsic `base` (not a plugin) →`3d-object`.

## The entry point and its output

```bash
python3 forge/route.py --workspace WS --run-id RUN --image ref.png --objects objects.json
```

`--image` and `--objects` are workspace-relative. `--objects` is required for
`--expected-output 3d` (the default) and optional for `2d`. Other flags:
`--intent ID` (repeatable), `--explicit-route ID`. Pending child initialization
requires all four harness pins:

```bash
python3 forge/route.py --workspace WS --run-id RUN --image ref.png --objects objects.json \
  --model-answers answers.json --create-children \
  --harness-root R --harness-sha SHA --harness-executable R/bin/img2.mjs --harness-sha256 HEX
```

Pins are host-approved (canonical `harness` checkout, exact commit, `bin/img2.mjs`,
its SHA-256), never computed from workspace input; decision-only routing may supply the
complete bundle for pinned read-only discovery. A partial bundle, or a child operation
without all four, is a usage error. The pin proves an exact local package, not
third-party authenticity; Git, Node, and OS libraries stay trust dependencies.

`forge/stage0_route/route.py` is a separate standalone CLI. It performs real read-only
probes but has no consent, model, or paid adapter, so it requests input (exit 3) and
never consults Jev. Use `forge/route.py`.

Output is one JSON object (`kind: "img2.route-command"`, `version: 1`); exit `0` only
for `questions-ready`, `decided`, or `children-initialized` (historical
`child-completed` is unavailable), else `3`; argument errors exit `2`. Fields:
`status`, `decisionRef`/`sha256` (`.img2threejs/route/decision-<sha256>.json`),
`reasonCode` with `requestedCommand`/`requiredFlags`/`purposes` when the user must act,
`childrenCreated`/`childCount`/`parentStatePath`/`childStatePaths` after
`--create-children`, and `executionAuthorized: false` always.

Default `--decider model` needs no Jev install, auth probe, release lock, TTY, or core
network request. Explicit `--decider jev` accepts only the base-owned release lock
(fixed path, `contractVersion` `jev-v4-four-decisions`, exact digests, no override) and
requires paid-call consent; routing never enrolls consent or picks a fallback itself.

## Stage zero: from image to a routing decision

### Inputs, enumeration, eligibility

Reference is an upright PNG or baseline JPEG (EXIF applied; original SHA-256, lossless
upright reference, and pixel-centre transform retained; other encodings fail
explicitly). 3D proposals are `img2.object-proposals` v1
(`{objectId, label, role, approxBox, observations?, instanceOf?}`, roles
`scene-container`/`subject`/`prop`/`set-dressing`, normalised upright boxes, at most 12
route groups). A sealed proposal does not prove no object was omitted.

`Discovery.enumerate()` runs only read-only probes, never a card's commands, and never
installs anything: pinned provider identity/cards, dependency version probes (character
also needs actual Node, Chromium, bpy, and approved Three), and a real pinned blocking-gate
producer are all required before a candidate exists; availability or
`blockingGateProduced` never means a gate ran or passed. `base:generic` is eligible only
when its three generator/gate files exist. Candidate ids are
`<provider>:<sha256(resolvedSha:cardSha)>` or `base:generic`; the model sees only an
opaque handle plus a trusted `routeId`. Eligibility
(`route_eligibility.evaluate_candidate`) runs before consultation on program-owned
facts; unknown observations never satisfy a requirement, and `--explicit-route` removes
every non-matching candidate. Full input rules, probe steps, rejection codes, and the
shipped route-card table (interior: one enclosed room; character: intent `rig`; cs2 and
pixi2d: local, no requirements; base: not for explicit 2D) are in
[`routing-stage-zero-detail.md`](routing-stage-zero-detail.md).

### Decomposition (3D)

Before selection the decider localises every proposed object
(`passId: decomposition`): routing-v3 asks only visibility, Box, and `missingObjects`
(empty candidates, no route Choice/fit judgment; a valid absence grants no authority).
Each call sees the full inventory, targets only that round's objects, and rounds are
sealed in the journal BEFORE consultation. Reconciliation: visible below 0.5 →
`dropped` (`object-not-visible`); proposal/decider box IoU ≥0.3 → adopt decider box;
below 0.3 → `crop-choice` between crops (`model-crop`/`jev-crop`), unresolved →
low-confidence, promotion suspended; same label, neither an explicit instance, IoU
above 0.6 → `merged` (`duplicate-object`), while explicit instances stay separate;
`missingObjects` ≥0.7 in round 1 → one trusted host callback
(`Router(second_proposals=...)`) for ADDITIONS with new ids, no third round
(`missing-objects-after-round-limit`), empty additions a recorded negative
(`second-proposals-empty`), never replay permission.

`forge/route.py` can supply that callback only through the hash-approved pair
`--second-objects FILE --second-objects-sha256 HEX` (3D only, additions only, no retry);
without it a missing-objects trigger requests input with
`second-proposal-adapter-required`. Envelope and binding rules are in the stage-zero
detail file.

### Consultation and selection

Objects that share `instanceOf` form one route group. The group is consulted once, over
the intersection of every member's eligible candidates; non-leader members are
`placementOnly`. Each member keeps its own id, validation, box, crop, and eligibility.

Controller thresholds (`DecisionController._advisory`):

- `anyFits.noul` below 0.5: `request-input`, `none-fits`.
- Primary decider (Jev, default host model, or explicitly attested no-account model):
  chosen probability below 0.80 or confidence below 0.50 is `uncertain` when more than
  one candidate exists (`choice-uncertain`), otherwise `request-input`.
- Fallback (disabled, below): chosen probability below 0.82 is `request-input`,
  `choice-uncertain`; never `uncertain`.

Router outcome per object: `resolved` (answered, one selection, not paid/licensed);
`best-of-n` (primary decider and `uncertain` or top-two margin below 0.25; top two
recorded); `request-input` (no common route, none fits, paid/licensed selection
`route-action-consent-required`, unresolved decomposition); `dropped`/`merged`
(decomposition rules).

A decision reaches `phase: "decided"` (CLI `status: "decided"`, exit 0) when every
active object is `resolved` or `best-of-n`. So `decided` can still hold `best-of-n`
rows, and those block execution: `--create-children` and verification refuse them with
`route-execution-unresolved`. `BestOfN` exists as a library, but `forge/route.py` does
not invoke it. A paid or licensed owner is refused with
`paid-or-licensed-owner-not-authorized`; heavy local cost is not paid consent.

### Persisted evidence and revisions

Decisions, input snapshots, and decision records are immutable and content-addressed
under `.img2threejs/route/`, `.img2threejs/route-inputs/`, and
`.img2threejs/decisions/`; `latest-<run>.json` is a pointer only, never authority.
Revisions increment only when that decision's or object's own semantic inputs change
(including consent), unchanged context reuses the cached record with no new Jev call,
and `phase` is `routing`, `decided`, or `suspended` with `suspendedAt` naming why.
Paths and revision rules: stage-zero detail file.

## Deciders

### Default host-model routing

```bash
python3 forge/route.py --workspace WS --run-id RUN --image ref.png --objects objects.json
python3 forge/route.py --workspace WS --run-id RUN --image ref.png --objects objects.json \
  --model-answers answers.json
```

The first returns `questions-ready` (exit 0) and `questionsRef`, no Jev/login/terminal
needed (`questions` is an alias spelling). Read the artifact's sanitized `state`, typed
`questions`, and `imageBindings`; fill `answerFormat.answers` and actual usage with the
host model, accumulating all prior advisory envelopes in
`{"kind":"img2.route-model-answers","version":1,"authorizationId":"<request id>","answers":[]}`.

Resume until decomposition, any crop-choice, and routing questions are actually
answered. No model is invoked by core and no default answers exist. Model identity and
usage are host claims, not measured inference provenance: `--model-id` defaults to the
logical selector `host-agent`, not a concrete provider. `--token-budget` defaults to
256000, with the same 64000-token request reservation, usage accounting, confidence,
and best-of-N thresholds. Keep model/budget/request flags identical on resume.

Usage counters are v1 compatibility fields, not measurements: `0/0` is
unavailable/unverified, positive counts are host-reported, ledger totals are not
charges, and the budget is not an enforced spend cap
(`--require-enforceable-spend-cap` refuses). Never zero known counts or double-count
cached input. `hostUsage` labelling, journal binding, and `verify.host_routing` are in
the deciders detail. This routing-only authorization is not a no-account assertion or
paid-call consent and cannot authorize lifecycle or delivery; do not request login,
consent, or policy files to resume pending children.

### Explicit Jev consent, login, and budget

Only on explicit `--decider jev`: the user runs `img2-jev login` themselves (never
handle their key in chat), and image disclosure/paid calls need their per-run grant for
all four purposes via `img2-jev consent authorize-decisions` — show exact run id and
budget, never authorize/decline for them. Decline ≠ missing consent; neither authorizes
another recipient. One run-wide budget, 64000-token reservations (below 64000 refused),
consent re-probed at consult/consume/verify (`consent-changed`), bound images only to
Jev. Mechanics: [`routing-deciders-detail.md`](routing-deciders-detail.md).

### 5.1 Explicit no-account routing decider

Legacy spelling, distinct from default host routing, which needs neither an account
probe nor an attestation. Never infer consent from missing credentials, login refusal,
outages, or uncertainty. It requires proof of account absence and a grant the user runs
personally (`attest-no-jev-account`, typing `attest RUN MODEL` on `/dev/tty`), binds
user/workspace/run/reference hashes/model/budget and explicitly selected purposes, and
is re-read at consult, consume, and verification. It is a user-attested primary
decider, not an outage fallback, and in this release supports routing only — lifecycle
commands refuse even with the live grant. Commands, store, expiry, and answer envelope:
[`routing-deciders-detail.md`](routing-deciders-detail.md).

### Executable outage fallback is disabled

`--fallback-command`/`--fallback-sha256`, separately or together, are refused with
`fallback-disabled` (exit 3) before any inspection, materialization, launch, or
transport; `forge/omp_model_fallback.py` likewise refuses without reading a request.
A pinned program is not consent, and Jev refusal/outage never authorizes disclosure to
another recipient: report the primary refusal, do not retry through another program.
The default local host path remains available for a fresh request; it neither calls
Jev nor consumes its consent.

## Explicit 2D

Pixi2D only on explicit `--expected-output 2d` (default `3d`; never infer 2D from a
failed 3D request, and never use 2D to get around one). Eligibility rejects `pixi2d`
for 3D and every non-`pixi2d` candidate for 2D (`output-kind-mismatch`). 2D ignores
`--objects`, makes one `whole-image` proposal, runs no decomposition, and has no 3D
fallback (`explicit-2d-unavailable`). Owner mapping demands `expectedOutput` `"2d"` for
`pixi2d`, `"3d"` otherwise (`unapproved-owner-profile`); a 2D inventory that is not
exactly the one `whole-image` object is refused (`explicit-2d-mismatch`). 2D sets
`skipComposition: true` (no `composition`/`scene-gates` steps); its child is a
`2d-scene` using native Pixi work plus base-owned lifecycle boundaries.

## Children, revisions, and the parent checklist

`--create-children` runs only on a `decided` route with every row `resolved`,
`dropped`, or `merged`. It refuses to run when `.img2threejs/state.json` already exists
(`existing-parent-preserved`), and an existing differing child is never reset
(`existing-state-conflict`). Before it writes anything, an aggregate authority
independently re-verifies live provider pins, dependency facts, the journal's round
seals, owner-profile approval, and the saved decision (`RouteAuthority`).

Owner profiles are base-approved, never by a card or answer: `base:generic`→`generic`/
`3d-object`, `character`→`character`/`rigged-3d`, `cs2`→`cs2`/`3d-object` (its
`spec-augmentation` is consumed inside the child), `interior`→`interior`/`3d-scene`,
`pixi2d`→`pixi2d`/`2d-scene`.

Layout: one child per artifact-owning resolved object at
`.img2threejs/objects/<objectId>/rev-<revision>/state.json` plus its reference crop
(placement-only instances share the leader's child, whose artifact names the owner
route and all grouped ids in `ownedObjectIds`; `revision` is the leader's, so a changed
leader gets a new directory), and a parent `.img2threejs/state.json` with the decision,
child descriptors, and a checklist — one `object:<id>` step per child, then for 3D only
`composition`/`scene-gates` (`forge/compose.py scene`/`gates`). Inspect with
`python3 forge/state.py status --state .img2threejs/state.json`. No integrated build or
pass resolution follows; checklist contents are in the lifecycle reference.

## Reason codes a caller can observe

Report the visible code; open the decision file for the rest. Top-level `reasonCode`
prints only allow-listed codes or `ParentError` codes (verbatim); anything else prints
`invalid-routing-input`, and a suspended decision prints `routing-suspended` unless its
cause (`suspendedAt.reasonCode`, per-object codes) is allow-listed. `forge/compose.py`
separately prints `reasonCode`/`field`, always `deliverable: false`. Full lists:
[`routing-reason-codes.md`](routing-reason-codes.md).

## Known gaps and contract mismatches

Terminal completion needs explicit per-owner approvals and real evidence (missing approval blocks; producers are
not qualification), and the host must authenticate producer/provenance/permission facts
separately from candidate data. The router-to-composer join and instance ownership do
not establish scene delivery; depth/support/mask provenance and composed-scene
acceptance remain parent responsibilities. Proven outages authorize no alternate
disclosure or executable. `base:generic` may emit a TypeScript factory while
composition needs a GLB and refuses source-only artifacts. `best-of-n`/`compare-plans`
are recorded, never executed by `forge/route.py`. One image cannot prove hidden sides
or that no object was omitted. Interior covers one enclosed room; pinned adapter 0.3.1
excludes the unreleased 0.4 house pipeline.

## Where to check a claim

Fixture tests (`forge/tests/`): routing/decomposition (`test_stage0_route`,
`test_route_cli`, `test_route_eligibility`, `test_route_round_journal`); controller/
consent/budget/fallback (`test_decision_control`, `test_decision_recovery`); parent/
children/terminal (`test_route_parent`, `test_route_authority`,
`test_cross_route_contracts`); artifacts/composition (`test_route_artifact`,
`test_scene_composer`, `test_compose_cli`); groups 2–4 (`test_strategy_decision`,
`test_native_strategy_decision`, `test_quality_decision`, `test_repair_decision`,
`test_workflow_decisions`, `test_omp_model_fallback`, `test_best_of_n`). A passing run
proves the protocol and fail-closed paths, not real-image quality, live provider
behaviour, Blender export parity, or a deliverable.

## Detail Files

Open with `muse.read` as needed (skill-root paths).

- `grimoire/intake/routing-stage-zero-detail.md` —
  input rules, enumeration probes, eligibility codes, route-card table, second-proposals
  envelope, and persisted-evidence paths. Open on any rejection or missing candidate.
- `grimoire/intake/routing-qualification.md` —
  exact probe/replay numbers and what they do not qualify. Open before claiming
  quality, parity, or live-Jev readiness.
- `grimoire/intake/routing-deciders-detail.md` —
  explicit-Jev login/consent/budget mechanics, host-usage labelling and verification
  helpers, and the legacy no-account attestation in full. Open for any decider beyond
  the default host flow.
- `grimoire/intake/routing-lifecycle-reference.md`
  — four-group tables, child checklists, and the historical strategy/quality/repair,
  terminal-authority, artifact-ownership, and composition contracts. Open only to
  understand or check those contracts; none of it runs in this release.
- `grimoire/intake/routing-reason-codes.md` —
  every reason code by layer (CLI allow-list, decision file, parent/authority,
  compose). Open when decoding a `reasonCode`.
