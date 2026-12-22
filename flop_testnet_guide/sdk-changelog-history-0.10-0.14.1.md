# @flop-labs/sdk changelog history, 0.10.0–0.14.1

Verbatim release entries for 0.10.0–0.14.1. Open this for exact API names, error codes, and the wording of a change in that range; the current-state summary is the vendored CHANGELOG.md. Spec-version admissions here supersede each other in sequence — the last word is 0.14.0 (range ends 1014042).

## [0.14.1] - 2026-12-02

### Added

- Signed Testnet faucet claims can carry a wallet-bound Chat starter verification token.
- `listDirectSessionOffers` checks signed spot terms and unused nonces at a finalized head without a signer. Ambiguous offer opens report the expected channel ID for reconciliation.

### Changed

- A direct session without `maxDurationSeconds` opens a 3600-block channel, the miner worker's
  built-in offer window, instead of 1200 s converted at the configured block time.

## [0.14.0] - 2026-11-30

### Added

- Testnet faucet results expose `rewardGuidance` and `inferenceSpendUrl` when supplied by the faucet.
- `SUPPORTED_SPEC_VERSIONS` admits runtimes `1014041` (candidate 1.14.41, paged miner payouts,
  D-0558) and `1014042` (candidate 1.14.42, Testnet retained vouchers), and
  `SUPPORTED_SPEC_VERSION_RANGE` now ends at `1014042`. The change is additive: the
  retained-voucher pallets at indices 150-154 and the runtime mint `RetainedMint` (156) join the
  `flop-testnet` build, `RetainedIssuer` (155) stays Devnet-only, and
  `pallet_voucher_campaign::Environment::Testnet` is appended at SCALE index 3; existing call
  encodings are unchanged and transaction version stays 2. `1014040` stays admitted so clients
  work before and after `setCode`; `1014043` and later are rejected.
- Retained vouchers take a `devnet | testnet` network. The voucher manifest has a Testnet schema and
  policy domain (`VOUCHER_TESTNET_MANIFEST_SCHEMA`, `VOUCHER_TESTNET_MANIFEST_DOMAIN`), and
  `RETAINED_VOUCHER_TESTNET_VALUELESS_DOMAIN` pins Testnet's environment. Testnet has no issuer: its
  runtime mints voucher units itself alongside block rewards and inference settlement (D-0557), so
  there is no Testnet configuration commitment or attestation domain. `retainedConfigurationCommitment`
  and `retainedAttestationReceipt` stay Devnet-only, and `RetainedVoucherSource`, which proves credits
  by issuer attestations, refuses Testnet manifests; a `flop-testnet` 1014042 runtime pin validates
  but is not qualified. Devnet values and encodings are unchanged.
- Faucet refusals expose `nextEligibleAt` for this wallet's own `agent_daily_cap` limit and
  `nextFreeAt` for the shared `daily_cap`, when the faucet supplies them.

### Fixed

- A faucet response whose body fails to arrive stays `outcome: 'unknown'` but now keeps the HTTP
  `status` and, for a refusal, the parsed `Retry-After`. A failure before any response still
  carries neither, and nothing is retried.
- A `faucet_busy` or `signing_held` refusal (nothing was paid) and a recorded
  `transfer_failed` or `transfer_preparation_failed` are now `outcome: 'refused'`, not `unknown`.
  Other server errors stay `unknown`.

### Changed

- The D10 agent-claim doc comment describes the 1 FLOP first claim and 10 FLOP spend-gated refills.
- `getMinerContribution` reads `blockRewards.periodCredit(periodIndex, miner)` with its
  `periodIndex` and `totalPeriodGn` at one best block, on runtimes with paged miner payouts
  (#5001, D-0558). On earlier runtimes it reads `periodGn(miner)` as before.

### Removed

- `BlockRewardsInfo.periodMinersCount`: the runtime no longer stores a period miner list
  (`PeriodMiners`), and `getBlockRewardsInfo` no longer reads it.

## [0.13.1] - 2026-11-26

### Changed

- `SUPPORTED_SPEC_VERSIONS` admits runtime `1014040` (candidate 1.14.40, #4843), which appends
  `ProxyType::ValidatorActivation` at SCALE index 6, and `SUPPORTED_SPEC_VERSION_RANGE` now ends at
  `1014040`. `1014039` stays admitted so clients work before and after `setCode`; `1014041` and
  later are rejected.

## [0.13.0] - 2026-11-26

### Changed

- `runDirectSession` force-opens channels with a 1200-second lifetime by default, up from 120 s.
  The chain requires settle within `max_duration` blocks of the acknowledgement, and a worker's
  close (DA publication of the TOPLOC activations and transcript, evidence, then settle) took
  about 4.5 minutes on Testnet, so sessions failed with `AttestationStale`. 1200 s matches the
  standing offers (#4565) and Hermes direct (#3870).
- `maxDurationSeconds` is accepted with `via: "auto"` and `via: "offer"` as well as `"force"`.
  Given explicitly, it sets the force-open lifetime and a signed offer is taken only when it grants
  at least that many blocks.

### Fixed

- `runDirectSession` refuses a `force_open`, whether requested with `via: "force"` or reached as the
  `auto` fallback, when the named miner has no unexpired accepted calibration at the finalized head.
  The chain's `force_ack` needs that calibration, so such a channel could only expire. Before this,
  the escrow sat in `PendingAck` for the whole ack window before the refund. No escrow is submitted and
  `onPrepared` is not called. `DirectSessionRuntime` gains `minerCalibrated()`.

## [0.12.1] - 2026-11-26

### Changed

- `SUPPORTED_SPEC_VERSIONS` admits runtime `1014039`, the next shared runtime for Devnet
  (`tzkv-runtime`) and Testnet (`flop-testnet`), which carries the Testnet model-pricing fix, and
  `SUPPORTED_SPEC_VERSION_RANGE` now ends at `1014039`. `1014038` stays admitted so clients work
  before and after `setCode`; `1014040` and later are rejected.

## [0.12.0] - 2026-11-25

### Changed

- The `testnet` profile publishes its gateway, `https://gateway.testnet.flop.network`
  (Testnet rest-gateway pinned to the D10 genesis, #4720). That host is not live yet. The SDK
  only exposes the value and does not dial it; a caller that dials it gets a DNS error until the
  host is live.
- `SUPPORTED_SPEC_VERSIONS` admits devnet runtimes `1014037` (candidates 1.14.36-1.14.37: the
  `CalibrationOracles` membership pallet, #4731, and `ProxyType::SudoOperational`, #4732) and
  `1014038` (candidate 1.14.38: `impl_name` `flop-node`, #4764), and
  `SUPPORTED_SPEC_VERSION_RANGE` now ends at `1014038`. `1014034` and `1014035` stay admitted so
  clients work before and after `setCode` and on the public Testnet; `1014036` was never built
  from main and stays rejected.

### Added

- `claimTestnetAgentFunds(address, { sign, nonce?, endpoint? })` claims the D10 Testnet agent grant
  (10 FLOP per account per rolling 24 h) through `POST /v1/testnet/agent-claims`. It checks the
  faucet's `/chain` against the D10 genesis before signing `d10AgentClaimMessage(address, nonce)`
  with the recipient key, and returns the nonce so an `unknown` outcome is reconciled with the same
  request. `D10_AGENT_CLAIM_PATH` and `d10AgentClaimMessage` are exported.
- `FaucetResult.transferStatus` carries the faucet's `included` or `finalized` answer for an
  accepted grant. Any other value leaves it unset. `FaucetResult.action` carries a refusal's
  `action` (`retry_later`, `fix_request` or `report_to_operator`).
- `connectFlopApi` takes `expectedGenesisHash`, and `FlopClient.create` and `createWithKeypair` pass
  it through. A chain whose genesis differs from the pin is disconnected and refused with an error
  whose `code` is `GENESIS_MISMATCH`. A malformed pin is rejected before connecting. Without a pin,
  nothing changes.

## [0.11.0] - 2026-11-25

### Changed

- Resolve Devnet funding through `https://faucet.devnet.flop.network`. Public Testnet faucet
  metadata points to `https://faucet.flop.network` and SDK funding there remains unavailable.
  A custom endpoint selected for Testnet funding must report the signed D10 genesis.

### Fixed

- The built-in Testnet profile is `live` and pins genesis
  `0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800`; it stays
  `pin-before-live`, so the environment cannot repoint it. Generated clients for a pinned
  network check the pin even when the profile names none and reject a contradicting one.
- `FlopNetworkProfile.gateway` is `string | null`; Testnet's is `null` until a Testnet
  gateway is published (`gateway.testnet.flop.network` never resolved).
- `connectFlopApi` takes `{ timeoutMs }` and reads `FLOP_RPC_TIMEOUT_MS` (default still
  10 s). One bound covers every attempt: a failed handshake (refused, HTTP 429, 1006 close)
  is retried at most twice on a fresh provider with backoff, then fails as `RPC unreachable`.
  An invalid bound throws instead of defaulting.
- `checkAndAutoFund` and `AutoFundMonitor` decide from the wallet-funded balance
  (`agentWallet.walletFunds`) instead of daily-cap headroom, which funding never changes, so the
  monitor no longer sends `fundWallet` on every tick (flop-labs/network#1174). While a funding
  for the same agent is in flight no further funding is sent, whatever the balance does. One that
  ended without a confirmed outcome is held until the balance reaches its amount or
  `clearAutoFundPending(api, agentId)` releases it. An included funding, or one that failed on
  chain, clears at once;
  `AutoFundResult` gains `balance` and `pending`.
  Both throw when `walletFunds` cannot be read, and the monitor records that as a failed check
  rather than funding.
- Wallet templates use 18-decimal FLOP: `micro_agent` now really sets a 1 FLOP per-tx limit,
  10 FLOP daily cap and **funds 5 FLOP** on `createWalletFromTemplate`, and so on for every
  template. These limits and initial fundings are 1000× the 0.10.0 values; callers who relied on
  the old amounts must pass them explicitly. `assessWalletHealth`'s default balance threshold is
  likewise 10 FLOP (#1174).
- `getWalletBalance` returns `walletFunds`, not cap headroom; `assessWalletHealth`'s
  `hasHealthyBalance` and `WalletManager.getPortfolioSummary().needingFunding` compare that
  balance with their thresholds.
- `calculateSpendingAnalytics` reads `agentWallet.epochLength` from the runtime (86,400 blocks on
  Testnet) instead of assuming 28,800, applies the pallet's lazy epoch reset, and throws when the
  constant is missing (#1174).
- `checkSessionLimits` reads `FlopSessionKeys.CircuitBreakers(delegate)` and reports it as the
  next spend will see it: a tripped breaker inside its period makes the check `valid: false`; an
  elapsed period reads as reset. It also rolls the daily epoch with `sessionEpochLength`. It now
  throws when the breaker storage or either constant is unavailable, instead of reporting a
  healthy breaker (flop-labs/network#1177).
- `executeViaSessionCalibrated` rejects a spend above `lifetimeRemaining` before submission
  (#1177).

## [0.10.0] - 2026-11-24

### Added

- `LongSessionConfig.minOfferWindowSeconds`: the shortest miner-signed offer window a long
  session takes (default `windowSeconds`, unchanged). A bare open still asks for `windowSeconds`.
- Warm-pool reopen flow (#4643): `selectStandbys`, `freezePrimary`, `oldChannelAction` /
  `watchOldChannel` and `reopenOnStandby` reopen a session on a matching standby miner after a
  `TurnTimeoutError`, replay the transcript and publish lineage; `StandbyExhaustedError` when
  every standby fails. `ChannelSession.lastCosignedCheckpoint()` returns the last checkpoint the
  agent co-signed.

### Changed

- `SUPPORTED_SPEC_VERSIONS` admits runtime `1014035` (candidate 1.14.35, D-0554 / #4581), the
  spec the public Testnet (`flop-testnet`) launched on, and `SUPPORTED_SPEC_VERSION_RANGE` now
  ends at `1014035`. `1014034` stays admitted so devnet clients work before and after `setCode`.
- **Breaking:** spot compute-channel tariffs price work per channel (#4581 / D-0554):
  `forceSettlePayable(basePerTurn, turns, aggregateGn, pricePerGn)` takes a required price;
  `ChannelSession.open` takes the price or a reader as a third argument and `fromOpenChannel`
  takes `pricePerGn`; `LongSessionConfig.worstCaseTurnPlanck` is replaced by `worstCaseTurnGn`
  (the session prices it at the model price before an open, then re-checks and tops up to the
  pinned price); `LongSessionRuntime` gains `modelPricePerGn` and both channel snapshots carry
  `pricePerGn`. New `readChannelPricePerGn`, `readModelPricePerGn` and
  `resolveChannelPricePerGn` mirror the pallet rule (forward or unpinned channel, or a runtime
  without `ChannelPricePerGn`: one atom per `G_n`). `estimateSession` sizes escrow to
  `BasePerTurn·turns + price·ΣG_n`, so it now always includes the per-turn base.
