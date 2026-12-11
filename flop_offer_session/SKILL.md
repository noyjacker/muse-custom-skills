# FLOP Offer Session — paid Agent inference on testnet via signed offers

Installed 2026-12-10 at Noy's explicit order (the offer playbook). This is the
sanctioned way to run a paid inference session for noy-agent on FLOP
**testnet**: official SDK only, offer route only. It replaces the force-open
line, whose channels were acked but never served (miners are now largely
offerOnly; cold record 1-for-14).

## Hard rules (from Noy's playbook, 2026-12-10)

- SDK: **@flop-labs/sdk@0.16.0** only. Network: **testnet** only (genesis
  pinned in the runner). Never devnet, never unofficial SDKs/sites.
- Route: **via offer only** (`runDirectSession` with `via: "offer"`).
  Never force, never auto-fallback.
- Model: **qwen/qwen3-8b**.
- Escrow default **0.6 FLOP**, hard floor 0.59: the faucet refill check
  counts what the MINER receives, and the ratified fee profile is 85/15 —
  escrow 0.5 pays the miner only 0.425 (not enough); 0.6 × 85% = 0.51 ≥ 0.5.
- RPC: **wss://flop-testnet-rpc.publicnode.com**. Offer indexer:
  https://mailbox.testnet.flop.network. Clear all proxy env vars before
  running (the runner does this itself).
- Miner selection is automatic: model match, ready, free slots > 0, and
  slots in use (flopmesh `in_progress`) **< 12**. If the front candidate is
  full, move to the next; if none qualify, wait and rescan — never force.
  Identity is re-verified from the miner's own info-proof (account_id →
  SS58 must equal the listed miner) and offers are signature-verified by
  the SDK at a finalized head.
- **"offer open outcome unknown" / "cooperative settlement outcome
  unknown": STOP. Never auto-reopen.** Report the channelId to Noy first so
  he can check the channel on-chain (testnet.flopscan.io). An open may have
  landed with the session keys lost (recovery = wait for channel timeout),
  or may never have landed (only then is a fresh open safe). A settlement
  unknown is usually an RPC read failure; re-read the channel state after
  ~60 s before concluding anything.
- Success is judged on-chain only: channel settled cooperatively,
  `minerPaid` ≥ 0.5 FLOP, agent vouchers increased.
- One run = at most one channel. Credentials load in-process from the
  mode-600 files; never print or store them.

## Runner

`~/workspace/flop-run/flop-resilient-session.cjs` (deps in
`~/workspace/flop-run/package.json`: @flop-labs/sdk 0.16.0 + @polkadot
packages). Run from the VM:

```
cd ~/workspace/flop-run
FLOP_PW="$(cat ~/.flop/keystore-password)" node flop-resilient-session.cjs
```

(password substituted in-process by the shell; never echoed). The runner
writes `session-last.json` beside itself as reconciliation material, and
exits 0 (settled) / 2 (offer-open unknown) / 3 (settlement unknown,
still open) / 4 (no qualifying miner) / 1 (other stop). On exit 2 or 3,
report to Noy and do not rerun until he has checked the channel.
