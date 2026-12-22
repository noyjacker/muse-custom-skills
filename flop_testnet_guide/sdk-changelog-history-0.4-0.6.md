# @flop-labs/sdk changelog history, 0.4.0–0.6.0

Verbatim release entries for 0.4.0–0.6.0. Open this for exact FCU, paid-memory, model-identity (content-v1), metering, and budget-breaking-change details; later releases supersede its defaults and spec admissions.

## [0.6.0] - 2026-11-12

### Changed

- `SUPPORTED_SPEC_VERSIONS` admits runtimes `1014015` through `1014020`, and
  `SUPPORTED_SPEC_VERSION_RANGE` ends at `1014020`. They add the per-miner capacity reservations,
  the model weights lock, the VRF committee seed and the D-0544 unsigned-open tariff. The wire
  bytes the SDK signs are unchanged.

### Fixed

- Faucet POSTs are no longer automatically retried after ambiguous outcomes. Grant
  confirmation no longer equates a sufficient balance with an attributable grant;
  QuickStart stops on an unknown result instead of silently continuing.

- Point public package documentation metadata to the public SDK reference.

- Preserve an unknown cooperative settlement outcome when finalized-event polling
  reaches its deadline, preventing a competing force settlement or timeout refund.

### Added

- `computeChannel.readMinerCapacity` reads a miner's D-0542 capacity reservations at the
  finalized head and returns its live accepted cap, reserved total, the rate the next open would
  reserve, and whether it fits; `undefined` on a runtime without the storage. `minerCapacity`,
  `reservationRateForSessions` and `reservationRateUpdate` are the pure rules behind it.

- `fundFromFaucetDetailed` distinguishes refused from unknown requests. The current
  faucet protocol lacks an authenticated request-to-transaction binding, so even a
  successful response remains unknown. `waitForAvailableBalance` explicitly checks
  balance; the older boolean helpers remain as deprecated compatibility aliases.

- `SubmitResult.blockHash` names the finalized block when the submitter waits for finality;
  `settlementArgs` and `mapChainEvents` are exported for callers that hold a signer lane.
- `verifyMirror` accepts `revision`, pinning a whole-repo Hugging Face check to that
  commit instead of resolving `main`.

## [0.5.2] - 2026-11-09

### Fixed

- Resolve `flopSessionKeys` and `FlopSessionKeys` in session-bound HTLC creation,
  retaining legacy aliases, spending prechecks, signer-specific nonce and wrapper errors.

### Added

- `packedImageChunks` / `packedImageStream` / `packedImageSize` emit a checkpoint
  directory's canonical packed image as a stream, holding every file to the
  `(path, size, sha256)` table as it is read, so a DA commitment can be taken over the
  image without materializing it. `normalizeRoot` is now exported from the package root.

## [0.5.1] - 2026-11-08

### Added

- `MinerTurnError`: `HttpSessionTransport` raises it when a miner's turn stream ends with a
  `{"type":"error"}` line, carrying the miner's reason (newlines removed, at most 300
  characters). The reason is unsigned and diagnostic only. A stream that stops without one
  still fails with "missing terminal receipt".

- An explicit Pi Durable A2A card profile for authenticated text tasks, with unsupported
  payment rails and optional capabilities omitted; generic card defaults remain unchanged.

- Authenticated prior-finalization and terminal compute/receipt/fence checkpoints
  for FCU claim ordering and miner capacity release, with rejecting conformance cases.

- FCU verified late/missing-timing delivery accounting and finalized-only SLA claim
  transitions with original-beneficiary snapshots, reserve encumbrance and atomic
  settlement ports. Native reserve funding and production adapters remain gated.

- Ratified FCU admission/cutoff/finality checks, immutable qualification policy,
  miner-wide CAS capacity ledger and conservative two-operator timing verification.
  These require authenticated adapters and leave activation off.

- Fresh enclave info-proof and channel-authentication helpers, with injected peer transports,
  redirect refusal, bounded responses and explicit miner readiness.
- Disabled-by-default Node maker preparation with signed full-fill quotes,
  operator prices, durable native/UTXO/fee reservations, restart reconciliation
  and a private JSON-lines process. Only explicit native regtest preparation is
  supported; no broadcaster, voucher runtime capability or live activation is supplied.
- Direct bilateral BTC HTLC proposal/acceptance signatures, exact instrument and
  campaign bindings, finalized native-rehearsal observation, budgeted role plans
  and caller-owned atomic recovery. Voucher execution fails closed until runtime
  asset support exists; new-risk campaign gates retain a fixed 90 elapsed-day
  on-chain timestamp deadline while preserving outstanding recovery claims.
  Source-tagged `Agent`, `MinerBlockReward` and `MinerInferenceFee` identities bind
  finalized earning provenance separately from explicitly configured fixed/floating
  conversion. Both miner sources share Miner unlock terms; no economic mapping,
  issuance rates, backing or caps are supplied.
- Explicit regtest-only size32 P2SH quotes and accepted-contract mapping to the
  matching Core adapter, with shared public construction/recovery vectors. Existing
  P2WSH signing bytes and legacy position recovery identities remain unchanged.

- FCU calendar delivery series D+1 through D+14 at noon UTC, with D+7 default,
  capacity-based quantities and separate scheduled/delivering/window-ended display.
  Calendar dates replace the provisional elapsed-time booking cap; window expiry
  does not settle financial claims or roll old rights into a new series.

- Activation-gated FCU service-profile commitments and signed bounded admission,
  holder coordination with durable pending-work accounting, independent timing
  verification ports, pause/drain controls and an agent request client. New primary
  delivery uses the fourteen UTC-calendar noon series; duration remains separate.
- Node-only `FcuFileStore` for local qualification journals and CPU agent/session
  conformance tests. These additions do not qualify a GPU, supply a production
  registry/clock adapter or activate FCU.

### Fixed

- Reconcile uncertain FLOP locks from matching finalized release/refund receipts
  after restart while retaining missing, mismatched or stale evidence as unresolved.
- Mark only new local signing journals with an explicit generation and refuse unknown
  legacy pending owner signatures, retaining verified original receipts/exits.
- Journal Explorer acceptance/cancel authorizations before wallet signing, retain
  uncertain outcomes across restart, and reject conflicting recovery receipts or
  cancellation while an acceptance remains unresolved. Signed v1 bytes stay unchanged.
- Reconcile direct-session cooperative settlement using finalized matching claims;
  preserve payment HTTP failures, faucet refusals, and local delegation outcomes.
- Route package bug reports to the public network issue forms.

- Distinguish exact finalized dispatch failures from unconfirmed transaction
  outcomes, retaining transaction/block/call identity for safe miner recovery.
- Align README onboarding connection, HTLC, wallet creation/funding and settlement
  examples with the public API, and typecheck the actual onboarding snippets against it.

- Clarify and test `FaucetClient.healthCheck()` as HTTP readiness, including false
  for an unchecked caller classification on a live faucet; it is not a funding gate.

- Bound initial RPC connections and transaction watches; report terminal watch
  statuses as unconfirmed, release subscriptions and preserve finalized-state recovery.
- Decode registry text as strict UTF-8 while retaining hash identities and surface lookup errors.
- Preserve faucet 503 status, refusal reason and server retry timing.

- Serve qualified retired FCU profiles through the ratified registry contract,
  reject unqualified/emergency-paused execution, and require authenticated sold
  history bounds that fit the complete quota and serving store before initialization.
- Sample supplied direct-swap clocks after chain observations finish and reuse the
  completion time for freshness and remaining deadline budgets. Explorer planning
  and recovery pass clock callbacks while fixed snapshot timestamps stay supported.
- Verify FCU execution before pinning late or inconclusive output. Retain absolute
  timing bounds and verified work across restart, reject contradictory refinements,
  and preserve reservations and receipt checkpoints when verification fails.

### Changed

- Admit runtime spec 1014014 (built from b451ae9a2, PR #3744: `max_active_reservations_base` 4 to 400,
  D-0540; call, storage and receipt encodings unchanged). Devnet has run it since block 3,105,608,
  where every SDK client stopped with `RUNTIME_INCOMPATIBLE`; the exported range now ends at
  1014014 and still admits only the listed versions.

- `buyInferenceSession` now requires a persisted purchase intent or an awaited
  `onPrepared` callback. `prepareInferenceSession` exposes the channel nonce, identity
  and receipt key before submission. Retries retain that identity and stop on an
  existing finalized channel instead of replaying off-chain turns. This API tightening
  requires a breaking-change release; do not republish the existing version.

- Qualify candidate runtime 1,014,013 additive native FCU profile/status calls with
  actual metadata codec checks; keep unsupported future versions rejected.

## [0.4.0] - 2026-10-28

### Added

- List, fill and cancel whole FCU holder-rights sales using exact native-FLOP
  amounts, immutable listing identifiers and signed buyer budgets (spec1014009).

- `content-v1` model identity (D-0535): `preflightHuggingFace` builds a pinned revision's
  `(path, size, sha256)` table, `content_root`, packed image size and DA chunk count from hub
  metadata without downloading weights, refusing an LFS entry that has no SHA-256. Root configs
  and the safetensors index are fetched even when LFS-stored, and checked against their hash.
  `readSafetensorsHeaders` reads shard headers by Range, and `storedTensorElements` counts them.
- `fetchHuggingFaceToDir({ files })` checks each file against that table while it streams and
  stops at the first mismatch.
- DA file table (`encodeModelFileTable`, `decodeModelFileTable`, `splitImage`): a DA mirror that
  names a table loads the packed image back as files, each re-hashed. A table that does not hash
  to the registered root is refused before the image is fetched.
- `rootScheme`, `normalizeRoot`, `paddedSize`, `contentRootOfEntries` and `DA_CHUNK_SIZE` exports.
- Candidate qualification lifecycle client with finalized status, bounded funding,
  explicit miner acknowledgement, checker verdicts, cancellation and refunds.
- `parseMeteringConfig` labels three more FP8 declarations `fp8`, with the activation dtype
  unchanged: `quant_method: compressed-tensors` (8-bit float weights per tensor, channel or block,
  8-bit float or absent activations), `fbgemm_fp8`, and `quant_method: modelopt` with
  `quant_algo: FP8` in `config.json`, which must agree with `hf_quant_config.json` when both are
  present. Per-tensor `quant_method: fp8` without `weight_block_size` (AutoFP8, AMD Quark) is
  labeled too. INT8, NVFP4, MXFP8, sparsity, rotation transforms and any unknown field still throw
  a `ModelConfigError` naming the field.
- `computeChannel` meters the `layered-v1` architecture family: per-layer sliding-window or
  full attention with dense or MoE (shared-expert) FFNs, under its own domain-tagged
  `arch_hash`. `parseMeteringConfig` maps Mellum configs and fails closed on unknown
  config keys, duplicate layer kinds, inconsistent window settings and the named deferred
  families; `estimateSession` splits layered FLOPs.
- `MinerSessionInfo.image` carries the miner's reported image version and revision from
  `/session/info`, when present.
- `computeChannel.notifyMinerPrepareRetirement` seals and certifies the exact
  signed final claim without submitting settlement or paying the miner.

- Runtime-mirrored session DA allocation limits and fixed-width transcript signature validation. Production workers register evidence before signed RS publication and recheck full-dispute retention after proof generation.

- `runDirectSession` opens on a named miner using an offer or force-open, verifies receipts,
  settles cooperatively with a forced fallback, and refunds failed opens.

- `computeChannel.sessionPrior` gives P50/P90/P99 of a session's `G_n` on a target arch, each with the recorded session at that rank, ready for `estimateSession`: it resamples 2,000 bundled whole sessions with a seeded PRNG and ranks their per-session `G_n` sums, optionally swapping in the exact first-prompt token count. `computeChannel.reforecastSession` updates those quantiles mid-run from the turns observed so far. The bundled bank comes from the CC-BY-4.0 `nebius/SWE-rebench-openhands-trajectories` dataset (attribution in `SESSION_PRIOR_SOURCE`); it reflects Qwen3-Coder on OpenHands over Python issues only. `computeChannel.calibrateSessionPrior` turns about ten probe sessions of the target configuration into a log offset on Σ `G_n`, shrunk toward an effort-flag prior (`EFFORT_OFFSET_PRIOR`, overridable strength); both functions require that calibration or an explicit `uncalibrated: true`, and report `calibrated` on the result.
- `computeChannel.estimateSession` sizes a session before opening it: per-turn and total `G_n` from the chain meter, the matmul/attention split, the minimum channel lifetime under the miner's calibration cap, how many channels the turn and duration bounds require, and each channel's escrow at a catalog `flop_per_gn`, raised to the chain's per-turn settlement tariff and a standing offer's `minEscrow`. `computeChannel.turnProfile` builds the per-turn profile from per-turn totals.
- `FeeEstimator` takes an optional `metering` input (`MeteredPricing`: arch, miner cap, catalog `flop_per_gn`, block time). With it, `estimateFee` prices the request with `computeChannel.estimateSession`, the escrow compute-channel settlement charges (`G_n × flop_per_gn`, raised to `minEscrowRaw` when given), and returns that result as `metered`. Selection helpers take `inputTokens`, `outputTokens` and `meteringByModel` (`MeteredSelection`).
- `meteredPricing` builds that `MeteredPricing` from its sources: the arch from the checkpoint's verified `config.json`, the cap from the miner's `/session/info` calibration, `flop_per_gn` (kept as the decimal string) from that miner's live catalog price, with `MeteredPricing.expiresAtMs` set to the earlier of that price's `expires_at` and the miner's calibration lease end (the fee estimators refuse pricing past it), and the runtime constants `babe.expectedBlockTime`, `computeChannel.basePerTurn` and `computeChannel.maxSettlementTurns` (`readMeteringChainParams`). It throws `FeeEstimationError` code `METERING_UNAVAILABLE` for an expired, not-yet-effective, zero, ambiguous or other-miner price, a miner whose `/session/info` is not ready, a calibration that is not ready, has no positive cap or has no unexpired lease, an unparsable config, or a miner whose served identity (hash, slug, registry model and version, precision, decode policy, backend model) differs from the catalog record; nothing is defaulted.
- `ModelDiscoveryService.meteringByModel(models)` prices discovered models through a `setMeteringProvider` source (`IMeteringSourceProvider`) and returns the priced `models`, their `meteringByModel` map for the budget paths, and the `withdrawn` models with reasons. With a budget, `autoSelectWithFeeEstimate`, `ModelDiscoveryService.selectWithBudget` (which now takes `MeteredSelection`) and the standalone `selectWithBudget` choose among the discovered candidates that have a `meteringByModel` entry whose price has not expired. They no longer price the top-ranked model first.
  They also no longer pre-filter discovery by the size-based `maxCost` estimate, so the budget is compared only with the metered escrow.

### Changed

- Qualify spec1014011 for funding-time FCU economic snapshots; future/gap
  runtime versions continue to reject. Forward call encodings remain unchanged.

- Qualify combined preactivation spec1014010; keep exact-version admission.

- Admit fractional-holder candidate spec1014008 after actual-metadata and
  compatibility checks; unqualified gaps and future versions still reject.

- Forward draw calls and aggregate-allocation events use integer u128 units;
  forward signing domains advance to v3. Terms carry quota and durationSeconds.
  Six-decimal FCU parsing and formatting use integer atoms without rounding.
- Support the preactivation integer-accounting candidate 1.14.7 / spec 1014007
  (transaction version 2). Unqualified gap/future runtime versions stay rejected.

- Admit source candidate 1.14.5 / spec 1,014,005 for the preactivation FCU
  name replacement; retain exact-version admission and reject unqualified upgrades.

- `verifyModelWeights`, `verifyModelDir`, `verifyMirror` and `loadVerifiedModel` accept a
  registered root equal to either the content root (`content-v1`) or the dm-verity root
  (`verity-v1`). Results report the matched `scheme` and add `computedContentRoot`.
  `expectedVerityRoot` keeps its name and now holds the registered root under either scheme.
  `verifyMirror` checks a Hugging Face repo against its published sha256 table while it downloads.
- Source compatibility with candidate runtime 1.14.4 / spec 1,014,004 while
  retaining the previously qualified runtime versions.
- Licensed under `MIT OR Apache-2.0`, at your option (previously Apache-2.0 only). `LICENSE` carries both texts.
- **Breaking:** every budget decision now needs metering. `estimateFee` with `maxBudget` throws `FeeEstimationError` code `METERING_REQUIRED` when `metering` is absent, and `TOKEN_SPLIT_REQUIRED` when `metering` lacks explicit `inputTokens`/`outputTokens`. The same applies to `selectWithinBudget`, `selectModelWithinBudget`, `estimateInferenceFee`, `autoSelectWithFeeEstimate` and `selectWithBudget` whenever they get a budget. The token-rate tables priced an 8B model about 480× below metered cost (at the runtime base price of 0.003 FLOP/`G_n`), so their `withinBudget: true` approved work the budget could not cover. Without metering, estimates remain display-only.
- Metered fees have no priority, congestion, network-fee or floor terms, and do not include channel transaction fees. `minFee`, `maxFee` and `recommendedFee` equal the escrow. Budgets are compared in raw units against the exact escrow (`escrowRaw`, which includes a standing offer's `minEscrowRaw`).

- The Virtuals ACP bridge passes the gateway executor a job-scoped `X-Correlation-ID`
  (`<request id>:job`) as a new optional fourth `FlopInferenceExecutor` argument, in place of
  the per-request id. It is stable across delivery retries and differs per job, so the
  gateway labels each ACP job as one task. An executor called without it sends no
  correlation id.

### Fixed

- `sealForwardBidClaims` accepts both the durable registration seal and the later entropy-ready seal event. Call it again after BABE entropy becomes available before revealing a claim.
- `parseMeteringConfig` labels a block `quant_method: fp8` (with `weight_block_size`) only in the
  reviewed Qwen layout: `activation_scheme: dynamic`, optional `fmt: e4m3`,
  `weight_block_size: [128, 128]`, and `modules_to_not_convert` limited to `lm_head`, the norms and
  the MoE router. Any other key or value, such as DeepSeek-V4.1's `expert_dtype: fp4`, now throws a
  `ModelConfigError` naming the field instead of labelling the checkpoint plain 8-bit FP8.
- `submitTx`, the agent-wallet `submitTx` and `FlopClient.submitAndWait` reject with
  `CircuitBreakerTrippedError` (code `CIRCUIT_BREAKER_TRIPPED`) when the extrinsic emits
  `flopSessionKeys.CircuitBreakerTripped`. The runtime now returns `Ok` for the tripping call
  so its latch persists; without this check the SDK would report it as a completed payment.
- Resumable Hugging Face downloads sync staged files through a writable handle, so they no
  longer fail with `EPERM` on Windows.
- Model registry readers accept query-only finalized views, allowing cold model loading to keep checkpoint and architecture approval on one snapshot.
- `parseMeteringConfig` reads NVIDIA ModelOpt `hf_quant_config.json` as a second argument: FP8 is labeled `fp8`, any other declared algorithm or a disagreement with `config.json` throws, so such checkpoints are no longer metered as unquantized BF16. Model-loader results (`VerificationResult`, `LoadVerifiedModelResult`, `MeasuredDir`, `inspectHuggingFace`) carry the file from the verified read, or `null` when the tree has none.
- **Breaking:** `MeteringModelSources` requires `hfQuantConfigJson` (bytes or `null`). `meteredPricing` withdraws pricing (`METERING_UNAVAILABLE`) when it is missing or names an algorithm the meter cannot label.

- Named-miner sessions send a 256-token completion budget by default instead of allowing
  backend context-length generation to exceed the turn deadline. `maxTokens` overrides it
  and rejects invalid values before chain access. Settlement waits for finalized calibration
  allowance, rechecks cap changes before forced fallback, and refunds expired channels even
  after verified output. Cooperative delivery and concurrent finalized-event discovery share
  one 60-second deadline instead of an unbounded sequential catch-up scan.
- Admit runtime spec 1014003 (built from 903545036, PR #3096: compute-channel `register_session_evidence` (call 41) with its event, errors, storage map and `MaxSessionActivationBytes` constant; existing pallet, call and storage indices and encodings unchanged) alongside 1013000, 1014000, 1014001 and 1014002. Devnet has run it since block 1,841,098, where every SDK client stopped with `RUNTIME_INCOMPATIBLE`; the exported range now ends at 1014003 and still admits only the listed versions.
- Admit runtime spec 1014002 (the #2637 devnet fast path: the devnet build verifies dense-GDN hybrid metering receipts under a bounded weight) alongside 1013000, 1014000 and 1014001, so clients keep working across the devnet upgrade; the exported range now ends at 1014002 and still admits only the listed versions.
- Admit runtime spec 1014001 (built from de4e2779d, PR #2803: staking freezes, sponsored registration bonds, matured-only unbonding release) alongside 1013000 and 1014000, so clients keep working across the devnet upgrade; the exported range now ends at 1014001 and still admits only the listed versions.

### Deprecated

- `BASE_COST_PER_1K_TOKENS` and the `gflops` option (fixed 0.01 FLOP/GFLOP). `gflops` is rejected together with `metering`.
