# FLOP Testnet Toolkit (community, qlueID)

Third-party community toolkit for FLOP Network **testnet**, installed at Noy's
explicit order on 2026-12-10 after a security-screening warning. Source copy:
`~/workspace/flop-testnet-toolkit-repo/` (upstream:
https://github.com/qlueID/flop-testnet-toolkit). Not an official FLOP Labs
project. Its scripts are third-party code that can sign with the local
keystore — read any script before running it, and never run one that has not
been reviewed in this workspace.

## What it contains

- Two tutorials (faucet claiming; running voucher-earning sessions).
- A one-file session runner (`flop-session.sh`, plus `scripts/run-session.sh`):
  balance check, miner picker, a hard stop when the channel-open fee is above
  1 FLOP, one direct session via the official CLI, then on-chain voucher
  verification.
- Read-only helpers: balance, voucher balance, single-channel status, and a
  full channel enumeration for one agent.
- Escrow recovery helpers for stuck channels: expire-force-open for
  `pendingAck` channels and timeout (one-shot and deadline-watching variants)
  for `Open` channels — the same two remedies as our own standing recovery
  rule.
- A faucet refill retry loop (see the nonce note below).

## Faucet claim: two different nonce modes — do not confuse them

- The **tutorial text** loops the official CLI with a **fresh nonce per
  attempt** (nonce +1 each try, ~60 s cadence) and reports a refill landing
  on attempt 88.
- The **shipped script** (`scripts/flop-faucet-retry-loop.sh`) instead replays
  the **same nonce** every 5 minutes (max 24 attempts) and decides success by
  balance (start + ~9.5 FLOP). This matches the SDK's idempotent-replay rule
  for unknown outcomes.
- Our own verified evidence cuts both ways: busy replies can silently consume
  a nonce (a later replay then returns `nonce_reused` with no grant), which
  is the failure that killed our v3–v6 payloads; the fresh-nonce mode is what
  our VM loop used. Pick the mode deliberately per run; never run two claim
  loops at once (Noy's Termux loop counts).

## Local adaptations (binding for this workspace)

- CLI pin stays **0.11.1** (the toolkit independently confirms 0.11.0 is
  broken on the current chain spec).
- The noy-agent keystore and its password stay on this VM. Password only via
  `--password-env FLOP_PW`, loaded in-process from the mode-600 password file;
  never printed, logged, or copied to another device.
- Their session examples use ~3.5 FLOP escrows against specific miners whose
  endpoints demand that minimum. Our miners (flopmesh fleet) post far lower
  minimums; never copy their 3.5 figure into a spend here. Every session spend
  still needs the usual preview (miner proof, model identity, same-run fee
  measurement) and Noy's explicit approval, and the escrow stop rule (wait
  for balance 10) still governs unless Noy orders otherwise.
- Their open-fee gate (stop above 1 FLOP) aligns with our fee-gate lessons;
  our measured-fee preview remains the stricter standard.
- VM egress to the faucet is rate-limit burned; any claim loop from this VM
  goes through the Prized tunnel or does not run.
- The toolkit's scripts target `@polkadot/api` ^14 from their own
  `node_modules` (not installed). Our own chain scripts live in
  `~/workspace/flop-openai-router/`; prefer those where they already cover the
  job (channel reads, timeout/expire signing, fee measurement).
