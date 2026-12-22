# Stage Zero In Detail: Inputs, Enumeration, Eligibility, Evidence

Detail for [`routing.md`](routing.md). Open when a reference/proposal is rejected, a
candidate is missing or rejected, or persisted decision evidence/revisions must be
interpreted. Decomposition, thresholds, and outcomes stay in `routing.md`.

## Inputs

- Reference: an upright PNG or baseline JPEG. EXIF orientation is applied; the original
  SHA-256, the lossless upright reference, and the pixel-centre transform are retained.
  Progressive or unsupported JPEG, palette or interlaced PNG, EXIF-bearing PNG, and
  ambiguous orientation fail explicitly (`reference-conversion-required`,
  `jpeg-conversion-required`, `invalid-reference-png`, `invalid-reference-jpeg`,
  `invalid-reference-exif`, `unsupported-reference-orientation`,
  `ambiguous-reference-orientation`).
- Object proposals (3D only): `img2.object-proposals` v1,
  `objects: [{objectId, label, role, approxBox, observations?, instanceOf?}]`. IDs and
  labels are lowercase hyphenated opaque identifiers. `role` is one of
  `scene-container`, `subject`, `prop`, `set-dressing`. Boxes are normalised
  `[left, top, right, bottom]` in upright space. At most 12 distinct route groups
  (`object-prioritisation-required`).
- A sealed proposal proves which objects were proposed. It does not prove the image has
  no omitted objects (`stage0_route/__init__` docstring).

## Provider capability edges

| Provider | Edge `from` to `to` | Route card `outputKind` |
|---|---|---|
| `pixi2d` | `image` to `pixi2d-scene` | `2d-scene` |
| `interior` | `image` to `interior-scene-candidate` | `3d-scene` |
| `character` | `character-mesh` to `rigged-character` | `rigged-3d` |
| `cs2` | `image` to `cs2-skin-spec` | `spec-augmentation` |
| `base` (intrinsic) | none; not a plugin | `3d-object` |

## Candidate enumeration

`Discovery.enumerate()` runs only read-only probes, never a card's commands, and never
installs anything:

1. `img2 --version --json` must report a `capabilities` command. Otherwise enumeration
   is degraded: no candidates, and Jev availability is `availability-unproven`.
2. For each provider edge, `capabilities` answers `answered`, `ambiguous`, or
   `data-fault`. An `ambiguous` edge rejects with `provider-ambiguous`; no provider
   rejects with `provider-unavailable`; any `data-fault` degrades the whole enumeration
   and every candidate is then rejected with `enumeration-degraded`.
3. Each claimant must match by pinned bytes: `plugin.json` name, version, and declared
   edge, the harness floor, and a pinned `route.json` card
   (`provider-identity-mismatch`, `harness-version-incompatible`, `route-card-missing`,
   `provider-pin-mismatch`, `provider-unpinned`, `unsafe-provider-path`,
   `provider-file-missing`, `invalid-provider-data`, `unapproved-provider`).
4. Declared dependency probes run as version checks (`blender>=`, `node>=`,
   `python3>=`). Character additionally requires actual Node, Chromium, bpy, and
   approved Three facts; host selections include `IMG2_CHARACTER_NODE`,
   `IMG2_CHARACTER_BROWSER`, `IMG2_CHARACTER_BPY_PYTHON`, `IMG2_CHARACTER_THREE_ROOT`,
   and `IMG2_CHARACTER_THREE_SHA256`. Availability alone never means the fixed terminal
   gate ran or passed.
5. `blockingGateProduced` is true only when a blocking `program` gate has a real pinned
   producer file. For `character` it is the fixed `tools/gate_routed_terminal.py` named
   by the card's `routedTerminalGate`. This is not evidence that any gate passed.
6. The base appends its own intrinsic `base:generic` candidate. It is eligible only
   when `generate_threejs_factory.py`, `run_gates.py`, and `geometry_integrity.py`
   actually exist as regular files.

A candidate id is `<provider>:<sha256(resolvedSha:cardSha)>`, or `base:generic`. The
model never sees display-derived identity: it sees an opaque `candidate-<sha256(id)>`
handle plus a trusted `routeId` (`base-generic`, `interior`, `character`, `cs2`,
`pixi2d`).

## Eligibility

`route_eligibility.evaluate_candidate` runs before any consultation, with program-owned
facts, never facts from a card or a provider reply. Rejection reasons:
`invalid-route-card`, `invalid-output-request`, `output-kind-mismatch`,
`provider-ambiguous`, `provider-unavailable`, `no-blocking-gate`,
`invalid-observations`, `dependency-missing:<probe>`, `missing-required-roles`,
`excluded-roles`, `missing-required-intent`, `excluded-intent`,
`unknown-observation:<key>`, `excluded-observation:<key>`,
`missing-required-observation:<key>`. Observation keys are `enclosure`, `roomCount`,
`articulation`, `flatness`, `multiplicity`, `stylization`; an unknown value never
satisfies a requirement. `--explicit-route` removes every candidate whose id or
provider differs (`explicit-route-mismatch`).

The route cards shipped with the sibling plugins:

| Card | Requires | Not for | Cost | Dependencies |
|---|---|---|---|---|
| `interior` | role `scene-container`, `enclosure` `enclosed-room`, `roomCount` 1 | `roomCount` greater than 1 | heavy | `interior-bpy>=4.3` through trusted `IMG2_BLENDER_PYTHON` |
| `character` | intent `rig` | none declared | heavy | Python, Node, Chromium, bpy and approved Three (above) |
| `cs2` | none | none | local | `python3>=3.10` |
| `pixi2d` | none (explicit 2D enforced by the base) | none | local | `python3>=3.10` |
| `base:generic` | none | explicit 2D | local | none |

The character card's `display.notFor` still states the conservative readiness
prerequisite. The implementation now has an actual GLB/native rig oracle,
frozen-world-vertex comparison, and browser sweep; the narrow observed probe in the
qualification detail does not waive missing per-child measurements.

## Second proposals (`--second-objects`)

`forge/route.py` can supply that callback through the optional pair
`--second-objects FILE --second-objects-sha256 HEX`, for 3D routing only. The
workspace-relative regular JSON file is exact-byte hash-approved host data, not a model
attestation or executable. Its closed envelope has
`kind: "img2.recorded-second-proposals"`, integer `version: 1`, `imageSha256`,
`firstRoundProposalSha256`, and an `objects` additions array. The first-round hash is
SHA256 of the original proposal document's strict compact canonical JSON, without a
newline. Existing ids cannot be replaced. Image and initial-proposal scope are checked
before a decision session; the file is rehashed on consumption and bound into route
identity and proof revalidation. The CLI does not launch a model, enroll consent, guess
missing objects, or retry an empty result. Without this explicit data adapter, a
missing-objects trigger still requests input with `second-proposal-adapter-required`.

## Persisted evidence and revisions

- `.img2threejs/route/decision-<sha256>.json`: immutable decision; `latest-<run>.json`
  is a pointer only, never authority.
- `.img2threejs/route-inputs/<category>/<sha256>.json`: content-addressed snapshots
  (reference, object-proposals, route-card, routing-inputs, object-inventory, others).
- `.img2threejs/decisions/<group>/<recordId>.json`: immutable decision records.
- The decision `revision` increments when the semantic inputs digest changes, including
  a changed consent digest. Each object has its own `revision` and `routingRevision`,
  incremented only when that object's own inputs change. An unchanged context with
  unchanged consent reuses the cached record and makes no new Jev call.
- `phase` is `routing`, `decided`, or `suspended`; `suspendedAt: {step, reasonCode}`
  names why.
