# Routing Reason Codes

Detail for [`routing.md`](routing.md). Open when a caller-visible `reasonCode` needs
decoding or a decision file must be interpreted. Several layers carry reason codes;
report the one the caller can see and open the decision file for the rest.

**1. `forge/route.py` top-level `reasonCode`.** A code is printed only if it is on the CLI allow-list
or is a parent-assembly or authority error (`ParentError`); anything else prints
`invalid-routing-input`. For a suspended decision the specific cause stays in the decision file
(`suspendedAt.reasonCode`, each object's `reasonCode`) and the top level prints `routing-suspended`
unless that cause is itself on the allow-list.

- Login and consent: `credential-missing`, `credential-rejected`, `credential-storage-error`,
  `consent-required`, `consent-declined`, `consent-changed`, `consent-storage-error`,
  `consent-probe-error`, `budget-exhausted`, `budget-storage-error`.
- Provider and release pin: `provider-unpinned`, `provider-pin-mismatch`, `provider-contract-unproven`,
  `unsafe-provider-path`, `capability-unavailable`, `availability-unproven`, `stale-evidence`,
  `timeout`, `provider-error`, `malformed`, `unsafe-path`.
- Request and workspace: `invalid-routing-input`, `invalid-routing-result`, `invalid-request`,
  `invalid-object-proposals`, `objects-required`, `invalid-json`, `evidence-missing`, `context-fault`,
  `context-too-large`, `workspace-busy`, `lease-lost`, `routing-suspended`.
- Harness and owner approval: `harness-pin-required`, `harness-pin-mismatch`,
  `harness-runtime-unavailable`, `harness-import-closure-unproven`, `authority-command-not-authorized`,
  `unapproved-owner-profile`, `owner-output-mismatch`, `owner-profile-unavailable`,
  `owner-profile-provider-mismatch`, `profile-registry-unavailable`,
  `paid-or-licensed-owner-not-authorized`.
- Route aggregate: `route-execution-unresolved`, `existing-parent-preserved`, `existing-state-conflict`,
  `stale-route-aggregate`, `invalid-route-authority-input`, `route-round-unsealed`,
  `live-provider-unavailable-or-ambiguous`, `live-provider-identity-mismatch`,
  `live-provider-contract-mismatch`, `live-dependency-mismatch`, `live-blocking-producer-mismatch`.
- Release refusals (exit 3): `routing-only`, `fallback-disabled`, `host-spend-cap-unavailable`.

`routing-failed` and `route-round-link-mismatch` are on the allow-list, but no code path in this
revision raises them. Everything else raised while routing or verifying prints
`invalid-routing-input`. That covers any `RouteError` not named above (the stage-zero
verification family, for example `stale-routing-inputs`, `route-selection-mismatch`,
`decision-integrity-failed`, `eligibility-mismatch`, `unlinked-routing-consultation`), any
`ArtifactError`, and any controller `DecisionError` not named above (for example `journal-broken`,
`fallback-unproven`, `route-round-required`, `route-round-order`, `stale-decision`). Open the
workspace journal and decision files to see the specific cause; the CLI does not print it.

**2. Inside the decision file** (`suspendedAt.reasonCode`, row `reasonCode`, `rejected[]`):

- Image and proposals: `invalid-reference-png`, `invalid-reference-jpeg`, `invalid-reference-exif`,
  `reference-conversion-required`, `jpeg-conversion-required`, `unsupported-reference-orientation`,
  `ambiguous-reference-orientation`, `object-proposals-required`, `objects-required`,
  `invalid-object-proposals`, `invalid-instance-group`, `invalid-object-box`,
  `object-prioritisation-required`.
- Decomposition: `object-not-visible`, `decomposition-crop-choice-required`,
  `decomposition-low-confidence`, `decomposition-incomplete`, `duplicate-object`,
  `instance-reconciliation-unresolved`, `missing-objects-after-round-limit`,
  `second-proposal-adapter-required`, `second-proposal-error`, `second-proposals-empty`,
  `invalid-second-proposals`, `second-proposal-context-mismatch`, `invalid-second-proposal-binding`,
  `stale-second-proposal-source`, `ambiguous-proposal-attempt`, `duplicate-round-object-id`,
  `proposal-request-mismatch`, `stale-proposal-round`, `proposal-seal-rejected`, `no-visible-objects`.
- Routing: `none-fits`, `choice-uncertain`, `no-common-instance-route`, `explicit-2d-unavailable`,
  `route-action-consent-required`, `provider-unbound`, `availability-unproven`, `deadline-exhausted`,
  `correction-budget-exhausted`, `budget-overrun`, `missing-evidence`, `fallback-invalid`,
  `ambiguous-paid-attempt`.
- Candidate rejection: the enumeration and eligibility codes in
  [`routing-stage-zero-detail.md`](routing-stage-zero-detail.md), plus `explicit-route-mismatch`.

**3. Parent, authority and composition codes.** A `ParentError` carries a code that
`forge/route.py` prints verbatim, even when it is not on the allow-list. These come from `--create-children` and the historical, now-unavailable
`--complete-child`.

- Parent assembly and completion: `aggregate-verifier-required`, `child-artifact-mismatch`,
  `child-state-mismatch`, `child-terminal-gates-incomplete`, `composition-already-started`,
  `consent-unproven`, `duplicate-json-key`, `duplicate-object`, `duplicate-or-unsafe-object`,
  `explicit-2d-mismatch`, `interior-exclusion-binding-mismatch`, `invalid-2d-artifact`,
  `invalid-aggregate-receipt`, `invalid-crop-digest`, `invalid-object-inventory`,
  `invalid-output-branch`, `invalid-parent-checklist`, `invalid-route-decision`,
  `inventory-completeness-unverified`, `inventory-mismatch`, `inventory-object-mismatch`,
  `multiple-containers`, `provider-file-missing`, `reference-mismatch`, `stale-parent`,
  `stale-reference-crop`, `unapproved-provider`, `unknown-child`, `unsafe-authority-path`,
  `unsafe-provider-import-path`.
- Authority and harness: `actual-router-required`, `aggregate-authority-mismatch`,
  `authority-command-timeout`, `authority-command-unavailable`, `base-provider-identity-mismatch`,
  `character-host-binding-changed`, `character-three-binding-changed`, `gate-interpreter-changed`,
  `gate-interpreter-unavailable`, `gate-runtime-changed`, `held-route-transaction-required`,
  `invalid-authority-command-output`, `invalid-discovery-snapshot`, `live-harness-incompatible`,
  `live-harness-unavailable`, `owner-profile-approval-changed`, `owner-profile-definition-changed`,
  `pinned-gate-runtime-required`, `provider-python-sources-missing`,
  `provider-sources-changed-during-gate`, `stale-discovery-snapshot`, `unsupported-gate-runtime-layout`,
  `unsupported-provider-import`.
- Terminal gate and artifact binding: `blocking-terminal-gate-failed`,
  `child-owner-binding-mismatch`, `child-workspace-mismatch`, `conflicting-terminal-evidence-binding`,
  `invalid-blocking-terminal-gate-contract`, `invalid-gate-contract`,
  `invalid-terminal-evidence-binding`, `invalid-terminal-receipt`,
  `native-terminal-contract-amendment-required`, `stale-terminal-capture`, `stale-terminal-evidence`,
  `terminal-artifact-bytes-mismatch`, `terminal-artifact-changed-during-gate`,
  `terminal-artifact-contract-mismatch`, `terminal-artifact-path-mismatch`,
  `terminal-capture-binding-missing`, `terminal-evidence-changed-during-gate`,
  `terminal-evidence-missing`, `terminal-gate-artifact-binding-mismatch`,
  `terminal-produced-evidence-mismatch`, `terminal-reference-not-bound`,
  `unreviewed-terminal-gate-command`, `unsupported-blocking-terminal-gate`,
  `unsupported-terminal-gate-prerequisite`.
- Missing/revoked terminal approval (see `routing-lifecycle-reference.md`): `native-policy-unavailable`,
  `native-policy-revoked-or-changed`, `host-native-policies-required`, `cs2-source-approval-required`,
  `cs2-independent-critical-checks-required`, `pixi-capture-policy-revoked`,
  `terminal-native-capture-authority-unavailable`, `terminal-authenticated-quality-review-unavailable`.
  These name absent or invalid prerequisites, not an unconditional ban on an entire owner.
- Pixi quality review binding: `invalid-pixi-quality-link`, `invalid-pixi-quality-policy`,
  `pixi-quality-ambiguous-image`, `pixi-quality-baseline-missing`,
  `pixi-quality-behavior-captures-missing`, `pixi-quality-critical-crops-missing`,
  `pixi-quality-edit-captures-missing`, `pixi-quality-evidence-mismatch`,
  `pixi-quality-required-checks-mismatch`, `pixi-quality-requirements-mismatch`,
  `pixi-quality-review-not-authorized`, `pixi-quality-subject-mismatch`,
  `pixi-semantic-quality-failed`, `pixi2d-quality-policy-changed`, `stale-pixi-quality-link`,
  `stale-pixi-user-requirements`.

**4. `forge/compose.py` output** (a separate command; it prints `reasonCode` and `field`, and every
result carries `deliverable: false`). Composition refusals (`CompositionError`, exit 3):
`ambiguous-entrypoint`, `child-light-rig`, `container-kind-mismatch`, `decoder-unavailable`,
`duplicate-artifact`, `duplicate-container`, `duplicate-object`, `duplicate-routed-artifact`,
`duplicate-routed-object`, `evidence-changed`, `external-glb-resource`, `hash-mismatch`,
`invalid-camera`, `invalid-decider`, `invalid-environment`, `invalid-fallback`, `invalid-glb`,
`invalid-inventory`, `invalid-json`, `invalid-metric-anchor`, `invalid-record`, `invalid-reference`,
`invalid-session`, `invalid-transform`, `inventory-mismatch`, `missing-evidence`,
`missing-gltf-scene`, `multiple-containers`, `output-exists`, `output-overlaps-input`,
`ownership-mismatch`, `scale-outside-prior`, `source-consumer-unavailable`, `stale-placement`,
`stale-placement-answer`, `stale-placement-evidence`, `unsafe-output-path`, `unsafe-path`,
`unsupported-camera`, `unsupported-environment`, `unsupported-output-kind`. Input and gate
refusals added by the command include `unreadable-input`, `input-too-large`, `invalid-record`,
`stale-scene-module`, `stale-scene-input`, `stale-scene-measurement`, and
`stale-reference-measurement`. Hash checks do not authenticate the supplied manifest or producer.
Invalid D18 artifacts are reported as JSON refusals using their `ArtifactError` reason code.
