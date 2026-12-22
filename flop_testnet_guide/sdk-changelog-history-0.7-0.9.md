# @flop-labs/sdk changelog history, 0.7.0–0.9.0

Verbatim release entries for 0.7.0–0.9.0. Open this for exact long-session, spend-journal, metering-family, and voucher-trading details; defaults stated here (e.g. the 120 s direct-session lifetime) are superseded by later releases in sdk-changelog-history-0.10-0.14.1.md.

## [0.9.0] - 2026-11-23

### Added

- `LongSessionRuntime.requestOffer`: when no listed offer fits, a long session asks the miner's
  `POST /session/offer` for a freshly signed offer and checks it exactly as a listed one, before
  falling back to a bare open. The live runtime returns no offer on any non-200 reply, a malformed
  or oversized body, a redirect or a 10 s timeout, so miners without the route get a bare open.
- `computeChannel.predictResponseLength`: one shared completion-length predictor returning p50/p90
  completion tokens with their source (`heuristic`, `history:<window>` or `model:<id>`), for
  pre-request previews only. `responseLengthHistory` builds a per-model baseline from aggregate
  `(prompt, completion)` token counts by prompt bucket; `estimatePromptTokens` is the shared
  `⌈chars / 4⌉` prompt heuristic. `previewTurn` prices a turn at `max_tokens` (`bound`, what holds
  and caps are sized by) and at the predicted p50/p90 through `estimateSession`, and suggests a
  `max_tokens` no larger than the caller's. Billing and settlement never read a prediction.
- `computeChannel.fetchSessionInfoEvidence` keeps a miner's v2-asking signed session info as
  evidence (`{ challenge, proof }`), and `computeChannel.verifySessionInfoEvidence` re-verifies it
  later for an exact chain, account, session key and model identity.
- Session info proof v2: `fetchSessionInfoProof` / `fetchProvenSessionInfo` take an optional
  `version` 2, and `verifySessionInfoProof` accepts a `flop-session-info-v2` proof, which also signs
  the inference backend's build and chat profile (`backend`). v1 proofs verify as before and never
  carry a backend; a v2 proof with its backend stripped or altered does not verify.
  `test-vectors/compute-channel/session-info-proof-v2.json` pins the encoding.
- `parseMeteringConfig` meters `moonshotai/Kimi-K3.1-Pro` @ `d9e99b07` as the unverified
  `kimi-k31-reference-v1` family (devnet only, text-only), and only for its exact config bytes; any
  other `kimi_k31` config keeps the MLA/KDA refusals. It reports BF16 activations and expert-only
  MXFP4 weights, bills `ceil(F / 10^9)` once per turn with the router, gate products and attention
  residuals counted (arch hash `cee27be3…e7af`). It is priced only when both the model hash and the
  miner's measured root are content root `0xbfe37d42…ca90`.
  The module is exported from `computeChannel`, including `refuseKimiK31Media`.

### Changed

- `SUPPORTED_SPEC_VERSIONS` admits devnet runtime `1014034` (candidate 1.14.34, D-0553 / #4575), and `SUPPORTED_SPEC_VERSION_RANGE` now ends at `1014034`. `1014031` stays admitted so clients work before and after `setCode`; `1014032` and `1014033` stay rejected.

### Fixed

- `computeChannel.LongSession` keeps waiting when the miner's `/session/close` hand-off times out
  or loses its connection, since the miner answers only after DA publish, TOPLOC and `settle`. It
  polls the finalized channel for up to 600 s on `close()` (capped by the channel window's length),
  or one turn timeout on a rollover while a request waits, and journals the channel `closed` once
  it finalizes `Closed`; `close()` reconciles a rolled-over channel that finalized later. A close
  that never finalizes is still `orphaned` for the timeout refund, and a refusal from the miner
  still orphans at once.

## [0.8.0] - 2026-11-21

### Added

- Retained voucher sources accept the deployed devnet `tzkv-runtime` 1014031 release (exact source,
  genesis, code and metadata hashes); any other retained release is still refused.
- `compute-channel` `assertNoForwardHoldings(api, account)` / `forwardHoldings`: at the finalized
  head, refuses an account that holds forward units (total or active), resale listings, open
  draws, forward channels as agent or miner, funded forward offers, posted bids or bid claims, and
  fails closed when any of that storage cannot be read or a scan is unbounded.
- `LongSessionConfig.beforeSpend(kind)`: runs before every open and top-up, before anything is
  journaled or signed; a throw refuses that spend.
- `LongTurnOptions.acceptReceipt(receipt)`: runs on the miner's receipt after the tariff check and
  before the turn is acknowledged; a throw refuses the turn without acking or co-signing it.
- `compute-channel` long sessions for agent launch lanes: `LongSession.open|turn|recover|close`
  buys a channel from a named miner only when a request needs it (a fitting miner-signed offer,
  else a bare `open_channel` priced from the chain's unconsented floor; never `force_open`),
  verifies the miner's info proof and finalized registration, calibration and model identity
  before funding, tops up and rolls over on demand, checks each turn's tariff against the
  finalized escrow before acknowledging it, and replays a journaled result for a repeated
  request id. `SpendJournal` and the owner-only `FileSpendJournal` record each spend's signed
  transaction hash and debit a lifetime budget before broadcast, freeze purchases while an
  outcome is unknown, and allow one spender per (genesis, payer).
- `SpendingSubmitter.prepare` on `FlopChainSubmitter` and `SessionChainSubmitter` signs with an
  explicit nonce and a 64-block mortal era before broadcasting; `SessionChainSubmitter` takes a
  `waitForFinality` flag. `computeChannelSpend` exposes the declared-spend table.
- `parseMeteringConfig` meters `deepseek-ai/DeepSeek-V4.1-Flash-1017` at its pinned config as the
  `deepseek-v41-reference-v1` family, for devnet only. No certificate proves its g_n:
  `meteringIsUnverified` marks it, `UNVERIFIED_METERING` names it, and the miner host reports
  provenance `GnSource.UnverifiedMinerComputed`. The DeepSeek-V4.1 module, including
  `DEEPSEEK_V41_REVISION` and `DEEPSEEK_V41_CONTENT_ROOT`, is now exported from `computeChannel`.

### Changed

- `fetchSessionInfoProof` allows the whole exchange 25 s (was 10 s).
- `SessionChainSubmitter` accepts `openChannelWithOffer` and `openChannelWithProfiledOffer`,
  declaring their escrow as the session spend.
- `WeightQuantization.bits` can be `null`, for the mixed `fp8+mxfp4` method only.
- The DeepSeek-V4.1 execution profile pins publisher revision `08c8657f`, so its arch hash is now
  `a242fa26…97e2`.
- `meteringArchHash`, `meteredReferenceGn` and session estimates throw on an unknown family tag
  instead of metering it as a legacy architecture.

### Fixed

- `notifyMinerOpen` retries the miner's `400 channel not found on-chain` for up to 60 s (every 2 s,
  within the caller's abort signal). The opener waits for its own node's finality, but the miner reads
  its own node, which the RPC pool serves while up to ~30 blocks behind, so a just-opened channel was
  refused and its escrow left for the timeout refund (seen on devnet tools probes). Any other refusal
  still fails at once.
- `LongSession` no longer buys or serves work its channel cannot settle. The pallet settles at most
  `min(pinned reservation rate, current cap) x max_duration` G_n per channel. A turn's worst-case
  G_n is `worstCaseTurnPlanck - BasePerTurn`. Before buying, the session refuses an offer or bare
  window whose allowance at the miner's reservation rate is below one worst-case turn. After
  inclusion it re-checks the pinned snapshot. Before each turn it refuses when the verified G_n plus
  the worst-case turn would pass the live channel's allowance. It rolls over only when a new channel
  could settle that turn; otherwise it throws `CalibratedAllowanceError`
  (`CALIBRATED_ALLOWANCE_TOO_SMALL`), which names the miner's rate, and keeps the channel. Exported
  `settleableAllowance(channel)`.
- `reservationRateUpdate(cap, sessions, current, owned?)`: a stored rate equal to `owned`, the rate
  the caller's keeper set itself, now follows the cap both ways. Any other stored rate is still only
  lowered.

- `LongSession` keeps a channel after a miner refuses a turn before serving it. That is an HTTP
  400/413 from `/session/turn` with no stream, frame or receipt, now `MinerTurnRejectedError`
  from `HttpSessionTransport`. The miner's turn index and fence are unchanged, so a retry no
  longer buys a new channel. Every other turn failure still retires the channel.
- `LongSession.turn` refuses a turn whose `/session/turn` body would pass the worker's limit with
  `TurnTooLargeError`, before buying or sending. New exports: `MAX_SESSION_TURN_BODY_BYTES` (1 MiB),
  `sessionTurnBody` and `sessionTurnBodyBytes`.
- `SpendingSubmitter.prepare` refuses to sign when the finalized head's `timestamp.now` is older
  than a quarter of the spend era in wall time (or that far ahead of the local clock), or when it or `babe.expectedBlockTime` cannot be
  read. A uniformly lagging RPC node had produced a spend whose era expired. New:
  `assertFinalizedHeadFresh`.
- When finalized evidence resolves an ambiguous spend, `FileSpendJournal.resolve` keeps the
  original send error in `reason`.
- `FileSpendJournal`'s one-spender lock is per (genesis, payer) again across journal directories:
  it lives in `~/.flop/payers/<sha256(genesis|account)>/` (`payersRoot` option,
  `defaultPayersRoot`), keyed by the decoded account so any SS58 format of it is the same payer.
  That directory registers every journal used for the payer, and an unresolved spend in any of
  them freezes purchases from all of them (`SpendingFrozenError.journalDir` names the journal).
- Journal recovery no longer depends on the miner or the model: `reconcileSpendJournal(journal,
  reader)` with the journal-only `createJournalChainReader(api)` resolves spends and channel
  states from finalized chain state without miner admission, calibration or model identity, so
  recovery works after the miner went inactive, its lease expired or the model was withdrawn.
  `LongSession` uses the same reconciliation, and purchases keep those checks.

### Security

- `meteredPricing` prices DeepSeek-V4.1 only when the model hash and the miner's reported measured
  root are both the pinned checkpoint root. The same config under another hash, or a miner that
  measured other bytes, gets no quote.

## [0.7.2] - 2026-11-20

### Changed

- `SUPPORTED_SPEC_VERSIONS` and `SUPPORTED_SPEC_VERSION_RANGE` (now ending at `1014031`)
  admit runtime spec 1,014,031 (candidate 1.14.31: voucher activation providers, the
  default-off RetainedIssuer pallet, the risc0 3.1.0 verifier and bounded Aleph gossip queues;
  1,014,030 was never deployed). `1014029` stays admitted so clients work before and after the
  upgrade; `1014006`, `1014028` and `1014030` stay rejected.
  Transaction version stays 2. `0.7.1` and earlier stop at `1014029`, so they reject the chain
  after the upgrade.
- The retained voucher trading allowlist stays empty in this release; its exact Wasm and
  metadata pins come from the separate 1014031 qualification.

## [0.7.1] - 2026-11-20

### Added

- Faucet funding requests (`requestFaucetFunding`, `FaucetClient`, quickstart funding and
  `fundBurnerWallet`) send `client: "flop-sdk-ts/<version>"` so the faucet can count SDK grants.
  `FaucetConfig.client` overrides the label. It is telemetry only.

- Prepare an exact normal retained-devnet Source for valueless issuer attestations, with bounded public inclusion hints and unchanged original escrow exits. Release qualification remains unavailable until independently pinned (#4309).

- Preserve the original finalized registered release locator for independently verified own-trade history (#4281).

- Shared direct `TradeSession` for registered voucher proposals, manual acceptance,
  original recovery and local Core composition, with separate voucher principal/native
  fees and checked transaction fee estimates. Browser custody and current runtime
  qualification remain incomplete (#4240).

### Fixed

- Accept the reviewed fixture `1014026` source/transaction identity alongside
  `1014012`, keeping exact local runtime/binary pins, immutable state and original
  recovery guards; the native drill can consume the shared session explicitly.
- Reconcile an exact originally persisted acceptance proof after STOP, expiry or a lost
  response without new signing, funding or chain access; preserve pending submissions
  and all existing admission checks for ordinary acceptance and new risk.

## [0.7.0] - 2026-11-19

### Changed

- `SUPPORTED_SPEC_VERSIONS` admits runtimes `1014021` through `1014027`, and
  `SUPPORTED_SPEC_VERSION_RANGE` ends at `1014029`. Existing call indices and encodings are
  unchanged; the v4 fee-profile offer signatures they enable already shipped as opt-in.
  Published `0.6.0` stops at `1014020`, so it rejects the live `1014027`.
- Admits runtime spec 1,014,029 (candidate 1.14.29: ModelRegistry v4 stamp; 1,014,028 was
  never activated). `1014028` stays rejected.

### Fixed

- Bound direct cooperative settlement reconciliation by the finalized channel's
  remaining lifetime and finality grace, allowing slow evidence publication to finish.
- Miner settlement helpers validate acknowledged checkpoint prefixes and build
  cooperative proofs and TOPLOC markers without including a rejected tail.

- Quickstart `FlopAgent.inference()` and `quickInference()` reject with the underlying
  purchase error instead of resolving an empty unverified result; `quickInference()` shuts
  the agent down on failure, and reports a shutdown failure alongside the original as an
  `AggregateError` whose `cause` is the original. `stream()`, `stream: true` and
  `enableStreaming` reject with `STREAMING_UNSUPPORTED` before any purchase. The result drops
  the never-populated `output` and the fabricated `cost` in favour of `maxCost`, the escrowed
  reward cap; the settlement receipt carries no charged amount or output. Reported in
  flop-labs/network#246 by smvlx, with independent reproduction by almondous.

- Preserve the constructor-selected network in `FaucetClient.fund()` results for
  accepted, refused and unknown requests. Reported by
  [sunriseblack](https://github.com/flop-labs/network/issues/244), with an
  [independent artifact reproduction by almondous](https://github.com/flop-labs/network/issues/244#issuecomment-6827837966).

- Retain typed direct-session failure stages and conservative recovery outcomes for safe
  CLI composition, without serializing nested errors or adding recovery retries (#4193).
- Resolve a pending swap spend from either verified terminal outcome on its pinned chain, preserving the actual winning receipt and original cross-chain recovery.

- Release a fresh registered maker-BUY reservation after an exact original voucher
  and hold refund only when creation-owned provenance proves funding never started;
  retain conservative holds for SELL, native and unproven old journals.

- Expose role-bound partial acceptance verification so callers reject invalid peer proofs
  before recording or signing local authorization.

- Reject escrow bindings shared by multiple maker quotes, including saved journals
  and bindings retained after terminal settlement releases inventory.

- Reject MLA fields nested under a checkpoint's `text_config` with a named MLA error.
- Positive TOPLOC replay no longer signs or verifies a Pass for a version-1 activation with a
  lane at the i16 clamp (the #3994 rule); the verifier rereads each committed activation.

### Added

- Direct sessions accept structured chat turns and expose callbacks to persist
  force-open recovery intent and verified settlement material before payment acknowledgement.
- Direct sessions accept an optional force-open channel lifetime in seconds, defaulting to 120 seconds.
- `parseMeteringConfig` meters the native MXFP4 gpt-oss-20b @6cee5e81 and gpt-oss-120b
  @b5c939de checkpoints as BF16-activation `layered-v1` models. Their configs state no dtype, so
  BF16 comes from a reviewed binding on the exact `config.json` bytes; any other quantized
  gpt-oss config is still refused (#4233).

- RegisteredAssetV1 authenticated manifest, ABI, lifecycle, inventory, recovery and
  single-owner maker execution, with direct wallet submission and qualified regtest
  Core adapters. Actual runtime and binary qualification remain required.

- Strict native and compressed-tensors MXFP4 weight metadata, with group-32 E8M0 scales,
  bound tensor scope, BF16 activations and unchanged metering; unsupported architectures remain rejected.
- Explicit fee-profile-1 spot offers use chain-bound v4 miner/acceptance signatures and the
  profiled-open call. Legacy offer bytes remain unchanged; discovery requires finalized fee
  credit readiness and refuses legacy offers after activation.
- Operator TOPLOC watchtower runner with finalized chain and verified DA inputs,
  independent prefill execution, durable inclusion reconciliation, and private
  deployment configuration. Production checking defaults to every turn.
- `FinalizedCompletionRpc.currentReadiness` re-checks a verified positive replay completion
  against the finalized head's profile, policy, members and active-set quorum.
- Replay policy version 2: a Root-committed, devnet-ts-only `devnetQuorum` that replaces the
  active-set quorum term; refused on every other chain. Version-1 hashing is unchanged.
