# @flop-labs/sdk changelog history, 0.2.0–0.3.0

Verbatim release entries for 0.2.0–0.3.0, including compare links that stop at 0.3.0. Open this for exact HTLC/TON/Solana, paid-memory, TOPLOC, staking, and network-profile details; later releases supersede its endpoints, defaults, and spec admissions.

## [0.3.0] - 2026-10-16

### Removed

- Vendored x402 batch-voucher API, which did not implement cryptographic signing or verification.

### Fixed

- Admit exactly the qualified runtime specs 1013000 and 1014000 (registrar PR #2726), including live upgrades; exported bounds describe the envelope and do not admit intermediate or unqualified versions.

- The Virtuals ACP bridge names a pooled `pending` gateway checkpoint instead of reporting a missing settlement receipt; per-request settlement for API keys is #2733.
- `require("@flop-labs/sdk")` and the `./browser` require condition load the UMD bundle as
  CommonJS (`dist/bundle/index.umd.cjs`). Under the package's `"type": "module"` the `.js`
  bundle loaded as an ES module and exported nothing.
- `flop-client-gen --help` prints its usage and exits 0.
- Reject unsupported runtime spec versions on connect and runtime upgrades; generated clients check compatibility by default.
- Preserve opaque paid-memory policy scope bytes when constructing native SCALE storage keys.
- Config-only hybrid candidates leave complete checkpoint parameter totals unknown while preserving active text metering; registration requires a stored-parameter census.
- Require the existing GET/PUT operation authentication before cached completion
  and transactionally reread completion or retirement, rejecting unsupported kinds.
- Complete retained paid GET content from authenticated historical admission/head,
  issuance and result records when fresh admission is unavailable. Failed requests
  retain their full exposure; legacy records retain their original replay contract.
- Reject fresh PUT CPU capacities below the native placement's eight-unit minimum
  held allowance without assuming provider coefficients or complete feasibility.
- Continue reconciling later original signed GET capsules after a classified HTTP
  failure or corrupt response, retaining failed capsules and propagating local
  integrity, storage and cancellation failures.

- Qualify fresh paid-memory PUTs against finalized payer work limits, including
  shard ingress, placement-record/attestation disk writes, and the exact owner-auth
  header plus all three signature attempts before payment-state persistence.
- Reconcile interrupted paid-memory GETs from authenticated original signed requests,
  retaining verified ranges atomically with acknowledgements before result persistence.
- Refresh unpaid memory request contexts atomically with voucher issuance after a
  context-only restart. Signed requests keep their exact original bytes; expired
  voucher-only requests retain exposure and reject new owner signatures.

- Sampled TOPLOC checks bind selected activations to authenticated leaf hashes and
  require the complete per-turn G_n sum to match the claimed aggregate. Quantum
  planning carries overshoot without reusing one crossing turn across windows.
- Already accepted paid-memory CAS certificates can finish finalized proof acknowledgment
  after policy revocation without new signatures, shard work or CAS propagation. Recovery
  requires producer-authenticated context and intact original payment accounting; legacy
  or uncertified writes still require fresh admission.

- Completed degraded memory reads replay only client-authenticated original requests
  after owner policy revocation, without fresh admission or replacement signing.
  Legacy records without replay authority/capsules retain their unresolved lane fences.

- `getMinimumStake` returns the larger of the live validator baseline and
  value-coupled floor, rejecting unavailable queries instead of reporting zero.
  Registration guidance reflects the exact minimum bond and spendable surplus.

- HTLC creation returns the matching on-chain creation event ID for ordinary, work-bound, delegated, and cross-chain calls, allowing purchase receipts to compare canonical identities.

- Verified HTLC inference receipts require authenticated quote digests and work units. The quote hash is the stored hardware evidence digest; legacy and relayer settlements remain status records.

- TON claims check RPC chain time as well as the host clock before disclosing a
  witness, preserving the expiry margin even when either clock lags.
- TON claim confirmation walks transaction history so later calls cannot hide a
  successful payout, including inactive escrows whose latest transaction requires
  archival history; retries retain exact witness and principal checks.
- Reference-work meters and session aggregation reject values outside their wire widths.
- The miner- and validator-staking clients now look pallets up under polkadot-js's
  camelCase names (`minerStaking`, `blockRewards`, `validators`). Every staking
  extrinsic threw, and every staking query read as empty: `getMinerInfo` returned
  `null` for a registered miner.
- The `devnet` profile's RPC (`FLOP_NETWORK_PROFILES.devnet.rpc`, `FLOP_ENDPOINTS.devnet`)
  now points at `wss://rpc.devnet.flop.network`, the public RPC of the devnet-ts chain
  (genesis `0x99c172c0…8be2d631`), its faucet at `https://faucet.flop.network`, and its
  gateway at the public `https://api.flop.network` instead of the tailnet-only
  `http://gateway.ts.flop.network`. The previous RPC default, `ws://node.ts.flop.network:9944`,
  was a single node that no longer exists.
- x402's type-only re-exports no longer become missing runtime exports when SDK
  examples run directly through `tsx`.
- Miner registration checks now use the metadata-backed `minerStaking.miners`
  storage accessor instead of the Rust-only `miner_info` getter name.
- secp256k1 adaptor signatures now use the Noble Curves v2 API and verify
  pre-hashed inference digests without hashing them a second time.
- Session-owner HTLC execution now supplies the monotonic session nonce to
  `executeViaSession`, matching the runtime's four-argument
  `execute_via_session` extrinsic (INV-S01) so metadata encoding and submission
  no longer fail before the HTLC is created. Adds `getSessionNonce`.
- `listSessions` now scans the full session map in bounded pages capped at
  `filter.limit` (default 1000) instead of loading every entry at once, so an
  unfiltered scan on a chain with many sessions cannot OOM or stall the caller.

### Added

- Optional `QuickStartConfig.referral` and `FaucetConfig.referral` codes forwarded to the faucet for first-funding attribution.

- Add successful every-turn TOPLOC replay claims and canonical historical verification of independently qualified quorum inclusion and positive standard-spot payment.

- Inactive Qwen3.8 hybrid descriptor and checked reference-work candidate with
  shared source/profile commitments and rejection KATs. Existing paid admission
  and ModelArch V1 remain unchanged.

- `inspectHuggingFace` resolves an immutable inventory and bounded config before weight transfer. `fetchHuggingFaceToDir` supports an external `resumeState` receipt with hashed file reuse and pending-rename crash recovery.

- Opt-in miner turn-evidence persistence before transcript/fence mutation, for
  private encrypted replay and retirement handoff without changing receipt bytes.
- Hash-verified whole-blob retrieval on `HttpValidatorDa` for watchtower DA reads
  and the miner host's existing publication reuse checks.
- Value-proportional compute-channel audit planner and explicit sampled TOPLOC
  watchtower mode using leaves bound to an independently authenticated settlement
  final root, including force-settled co-signed prefixes with an unacked tail;
  replay input bytes must match each authenticated leaf's input hash. Every-turn
  checking remains the default (#2170).
- Experimental owner-only paid memory with client-side encrypted manifests/content,
  single-parity coding, durable vouchers and authenticated head/checkpoint verification.
  The DevnetUnratified profile is limited to valueless development networks.

- `FlopChainSubmitter` can wait for finality so shared signer lanes retain nonce ownership.
- `ChannelSession.chatTurn` accepts an optional durability callback after cryptographic
  verification and before acknowledgements, allowing gateways to persist funding intent.

- HTLC creation accepts an explicit registered appraisal tuple (profile ID/version, model and measurement hashes) encoded as 100 SCALE bytes. Missing requirements and the old simulator value fail before submission.

- Optional HTLC work commitments and receipt claims through the authenticated redemption path; status reads expose the stored TEE quote digest. Claimant metadata alone is not verifier evidence.

- Solana Kit client for the native-SOL point-lock escrow, with finalized witness
  reads and relayer sinks for Solana ↔ FLOP swaps (testnet only; unaudited).
- Opt-in structured chat v2 with signed rendering context, native token-ID
  commitments, and receipt validation before accepting or acknowledging a turn.
- TON point-lock escrow client (`@flop-labs/sdk/ton`) and witness relayer sinks for
  FLOP ↔ TON swaps using the same secp256k1 scalar, with required negotiated
  funder, payee, principal and deadline terms in both relay directions and a
  canonical initial-state address check before trusting escrow storage.
- `computeChannel.SessionChainSubmitter`: an agent key (session-keys delegate)
  opens and recovers compute channels for an owner wallet by wrapping each call in
  `execute_via_session`. The owner is the channel's agent and funds the escrow; the
  delegate pays fees. Escrow and top-ups are declared as session spend, and calls
  without a declared spend are refused.
- Opt-in current x402 v2 A2A extension declaration for cards whose task-payment
  handler is live.
- Public `@flop-labs/sdk/a2a` export for server-side Agent Card serialization.
- Virtuals ACP v2 provider bridge for idempotent verified-inference delivery via
  the existing FLOP gateway/x402 path, gated on the gateway's `x_flop_receipt`
  compute-channel settlement evidence (model identity, channel/settlement
  references, and charge conservation).
- Versioned generated-client profiles, a fail-closed capability factory, deterministic
  TypeScript generator, and maintained chat/publisher/operator templates. The factory
  returns a client only once chain identity is verified by a genesis pin or a live
  service comparison, and delegated sessions expose only capabilities whose writes
  route through the session pallet.
- Provider-grade compute-channel chat envelopes, ordered output/tool-call frames,
  and terminal receipts binding native token usage and model identity.
- Compute-channel standing-offer signing/opening plus `forceOpen`, `forceAck`,
  and `expireForceOpen` chain-client parity.
- Bonded forward-CRU offer, bid/claim, divisible-unit transfer, shared-draw,
  and pull-distribution helpers with fail-closed delegated-spend checks.

### Changed

- The package ships its README, changelog and license, and the README links to public
  documentation instead of repository-only files.
- TON x402 payments require a gateway challenge id and payer in both the proof
  and the transfer comment; the Telegram example sends this binding.

- ACP gateway model discovery uses the shared public HTTP client and structural
  contracts, preserving anonymous requests, cancellation, and ACP failure codes.

- Compute-channel settlements now carry an explicit leaf version, use deployment-bound channel IDs
  and tagged receipts, and persist FCC4 transcript records; malformed/legacy handling follows the
  public Appendix F vector corpus.
- HTTP session transport now collects the verified chunk stream; Mode-A opens
  require the committed agent key and authoritative on-chain channel state.
- Standing-offer and acceptance signers now require the target genesis hash,
  preventing replay across chain generations and networks.
- Trust-root hardware calibration entries now expose aggregate host GPU
  inventory as `(SKU, count)` pairs.

## [0.2.0] - 2026-07-24

### Added

- Canonical four-network profiles and endpoint inference.
- Faucet chain identity, explicit routing, and rate-limit metadata.
- On-chain session enumeration.
- Session-owner HTLC execution with fail-closed budget checks.
- Connected-client construction from decoded encrypted keypairs.
- High-level external signer support for extensions, WalletConnect, Ledger, and MPC.
- Correct Ledger payload encoding plus gated emulator signing coverage.

[Unreleased]: https://github.com/flop-labs/flop-core/compare/sdk-v0.3.0...HEAD
[0.3.0]: https://github.com/flop-labs/flop-core/compare/sdk-v0.2.0...sdk-v0.3.0
[0.2.0]: https://github.com/flop-labs/flop-core/compare/services-v0.0.0-devnet.20260724.2...sdk-v0.2.0
