# Routing Deciders In Detail: Jev, Host Usage, No-Account

Detail for [`routing.md`](routing.md). Open for explicit-Jev login/consent/budget
mechanics, host-usage labelling, host-routing verification helpers, or the legacy
no-account attestation. The routing-only limits in `routing.md` govern all of it:
none of these deciders authorizes integrated build, review, repair, completion, or
delivery in this release.

## Explicit Jev: login, consent, budget

- **Login (explicit Jev only).** When credentials are missing or rejected, the output
  carries `requestedCommand: "img2-jev login"`. Ask the user to run it. Never request,
  accept, or handle their key in chat. The CLI's own probes are local: `auth-status`
  (exit 0 present, 3 missing, 1 storage error) and `consent decision-status`; neither
  contacts TypeSafe. A present key can still be rejected at the first call.
- **Consent.** Image disclosure and paid calls need a separate explicit grant per run,
  for all four purposes together. When absent or declined, the output carries
  `requestedCommand: "img2-jev consent authorize-decisions"`,
  `requiredFlags: ["--workspace", "--run-id", "--token-budget",
  "--accept-image-disclosure", "--accept-paid-calls"]`, and
  `purposes: [routing, build-strategy, quality-review, repair]`. Show the user the
  exact run id and token budget. Never authorize for them.
- **Four purposes or an explicit refusal.** `LiveConsent` accepts an enabled grant only
  with exactly the four purposes, a SHA-256, and integer `tokenBudget` from 1 to
  2^53-1. An explicit user-run
  `img2-jev consent decline-decisions --workspace WS --run-id RUN --token-budget N`
  records a private disabled entry: `decision-status` returns `granted: false`,
  `purposes: []`, and that exact entry's digest/budget. It authorizes no Jev image
  disclosure or call. It is distinct from missing consent; neither condition
  authorizes another recipient. Never decline or authorize on the user's behalf.
- **One shared budget.** `tokenBudget` is one run-wide number across all four groups.
  Each send reserves its request limit (default 64000 tokens) before dispatch and
  publishes its real usage after; `used + reserved + limit` above the budget is
  `budget-exhausted`; usage above the limit is `budget-overrun`. The Jev provider
  factory refuses a budget below 64000 outright (`budget-exhausted`). Reservations
  survive crashes and group switches. After a crash, one retry is allowed, then
  `ambiguous-paid-attempt`. Raising a budget is the user's act; repeat the
  authorization with the same run id and a larger number (plugin-jev `DECISIONS.md`).
- **Image disclosure.** Jev receives only its admitted bound images after a live Jev
  grant check; its pinned helper prepares private workspace assets and its pinned CLI
  sends them. Context projections remove original local paths. They are not sent to
  another program on refusal or outage.
- **Changes mid-flight.** Consent is re-probed live at every consult, consume, and
  verification. A grant that changed since the decision was made is `consent-changed`.
- **Ceilings.** 60 minutes per object from first consultation (`deadline-exhausted`);
  only started repair applications count toward 3 per pass and 6 per object
  (`correction-budget-exhausted`). Rejected repair starts still count; strategy
  applications and reviews do not consume correction slots.

Explicit Jev retains its release pins, auth, and paid consent even when the install
download selection excludes Jev, and conflicts with `--no-jev-account`.

## Default host model: usage labelling and verification

Usage counters are v1 compatibility fields, not measurements. Newly generated
default-host question artifacts carry a top-level `usageNote` (outside `state` and
`answerFormat`, so the context digest, answer envelope, and advisory stay v1). If the
host has no usage telemetry, keep the template's `0/0`: it means unavailable or
unverified usage, not measured zero. Positive counts are host-reported and
unverified. The request limit and run budget apply to supplied counters, not verified
runtime or billable usage. Ledger totals are not measured charges and the run budget
is not an enforced host-spend cap. `--require-enforceable-spend-cap` refuses before
routing. Never replace known counts with zero to avoid a limit, or add a cached-input
subset twice.

The default-host `img2.route-command` output adds an invocation-scoped `hostUsage`
array, one row per valid routing receipt consumed in that run, in consultation order
and deduplicated by record: `decisionRef`, `usageBasis: host-claim-unverified`,
`usageStatus` (`unavailable-or-unverified` for a stored total of 0,
`reported-unverified` for a positive total), and `capBasis: supplied-counters-only`.
Rows carry no numbers (read the referenced record) and are shown for decided,
pending-next-question, and returned-overrun results; they are omitted on any other
error, for Jev, `--no-jev-account`, fallback, and `--complete-child` output. The label
follows the stored receipt on replay. Keep `hostUsageNote` and
`hostSpendCapEnforced: false` with CLI receipt exports. Immutable v1 decision records
and the journal are unchanged; an absent label does not mean measured usage. The
64,000 per-decision limit still applies: a 227,239-token dragon report overran it
(`budget-overrun` in the receipt, potentially `routing-suspended` in the CLI).

`HostModelRouting` binds source image and proposal bytes, request inputs, workspace,
run, model, and budget in `host-model-requested` journal evidence. Consumption
revalidates live bindings and the active journal request. Actual answers add
`host-model-selected`; decided output says `decisionMode: host-model`,
`decider: model:<id>`, `presentedAsJev: false`, and `authorizationId`. Pending output
never claims a model decided.

The held workspace transaction exposes read-only `verify.host_routing(record, context)`
and `verify.host_routing_metadata()`. These reconstruct only the active journal
request and recheck source bytes, original metadata/authorization, record/context
currency, and original host grant. They permit aggregate/round/consultation proof
verification under a separate lifecycle controller, not model consultation or
lifecycle authorization. Closed helpers, replaced requests, and stale source/proofs
refuse; ordinary `consume` still requires its matching live authority. No request is
restored or registered by verification.

## Legacy explicit no-account decider

Distinct from default host routing, which needs neither an account probe nor an
attestation. Never infer consent from missing credentials, login refusal, outages, or
uncertainty. The legacy mode requires proof of account absence and a grant the user
runs personally:

```bash
python3 forge/route.py attest-no-jev-account --workspace WS --run-id RUN --image ref.png \
  --model-id provider:model --token-budget 256000 --purpose routing --purpose build-strategy \
  --purpose quality-review --purpose repair --accept-image-disclosure
```

The command prints the disclosure, then requires the user to type the fixed phrase
`attest RUN MODEL` (run id and model id; a blind `ATTEST` is refused) on `/dev/tty`,
which it opens explicitly: a pipe or pty on stdin does not satisfy it, and with no
terminal it refuses (exit 3, `user-attestation-required`) rather than failing with a
traceback. Revocation types `revoke RUN`. It prints exactly which provider/model
receives the reference images, upright images, and derived crops via the host, their
original SHA256s, workspace, run, token budget, and expiry. Model IDs use controller
identifiers (for example `provider:model`, not a slash-separated path). Authority is
private mode-0600, user-owned JSON in mode-0700 `$IMG2_HOME/config`, outside both
workspace and skill checkout, using no-follow reads, a file lock, and atomic
fsync/rename like Jev consent. Only user-run commands write this store; workspace
question/answer artifacts cannot enroll authority. Like Jev consent
(`consent authorize-decisions`), this is a user-consent boundary, not isolation from
an agent or other process running as the same OS user, which can read the same files
or open the same terminal. Two values are claims, not proofs: token usage in answers
is reported by the host (core makes no model call and cannot measure it), and the
model id is what the user attested, not something core can verify about the answering
model.

V2 grants bind user/workspace/run/reference hashes/model/budget and explicitly
selected purposes. Repeat `--purpose` for routing, build-strategy, quality-review,
and repair as required; there is no implicit scope. V1 grants require personal
re-attestation, never automatic widening. Previous grant bytes and journal entries
are retained. Budget must be at least 64000; default expiry is 1800 seconds
(`--expires-in 1..3600`). A present credential refuses this mode with
`jev-account-present`. The check loads only auth bytes matching
`jev_release_lock.json`, preferring the canonical per-user Jev auth installation
independently of mutable selected `IMG2_HOME`. Missing trusted auth bytes or
inconclusive credential storage is unknown (`credential-storage-error`), not proof of
no account. Restore pinned auth tooling/unlock storage before attesting. No provider
send or key retrieval is needed for this enrollment check; no second platform
credential policy is invented.

```bash
python3 forge/route.py questions --workspace WS --run-id RUN --image ref.png \
  --objects objects.json --no-jev-account
python3 forge/route.py questions --workspace WS --run-id RUN --image ref.png \
  --objects objects.json --no-jev-account --model-answers answers.json
python3 forge/route.py --workspace WS --run-id RUN --image ref.png \
  --objects objects.json --no-jev-account --model-answers answers.json
python3 forge/route.py revoke-no-jev-account --workspace WS --run-id RUN
```

`questions` returns `questions-ready` (exit 0) with a content-addressed
`questionsRef`. The host reads that artifact and its bound images; it contains the
sanitized `state`, `contextDigest`, exact `route-questions-v3` Choice/Noul/Box
questions, and an `answerFormat` envelope. Copy the envelope, replace `answers` with
the model's typed answers, and supply actual input/output token counts. The
workspace-relative answer file is a closed envelope:

```json
{"kind":"img2.route-model-answers","version":1,"attestationId":"<grant id>","answers":[]}
```

Append each completed `img2.decision-advisory` to `answers`. Routing may reveal
further localization/crop-choice/selection questions. Its missing answers stop before
reservation; child callbacks may publish a fully released zero-debit reservation while
returning questions, but never send to a model. Answers cannot replace group, subject,
context digest, model identity, or admitted candidates. The controller applies each
group's typed schema and primary-decider thresholds. Every request still requires a
64000-token reservation; an insufficient remaining budget refuses dispatch.

Decisions, consultation receipts, and journal attempts record `decider: model:<id>`,
`presentedAsJev: false`, `decisionMode: no-account`, and `attestationId`; the command
output adds those fields (re-read from the live attestation) only once a model
actually decided, and otherwise reports `decisionMode: "no-jev-account-pending"` with
no decider fields; no synthetic Jev outage is recorded. The journal includes
`no-account-attested`, `no-account-selected`, and revocation. Authority is re-read at
consult, consume, and verification: expiry, revocation, re-attestation, changed
reference bytes, or newly present Jev enrollment invalidate it, including cached
receipts. Every deterministic eligibility/dependency/pin/output-kind veto and terminal
gate still applies. This is a user-attested primary decider, not an outage fallback.
In this release the attestation supports routing, not the integrated lifecycle:
`forge/decision.py`, `forge/terminal.py`, `forge/cs2_evidence.py`, and
`route.py --complete-child` refuse even when the caller supplies the live grant, the
attested image, answers, and external policy/harness pins. Standalone textured review
uses `attest-host-model` (see `../../docs/TEXTURED.md#host-model-review-default`) with
`--purpose quality-review` and never probes Jev credentials. It cannot replace
existing verdicts.
