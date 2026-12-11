---
name: flop-testnet-guide
description: "Coinisan's independent FLOP Testnet field guide (installed 2026-12-02 at the user's order from github.com/coinisan/flop-testnet-guide): the first publicly documented end-to-end run from the 1 FLOP starter grant to a verified Agent voucher, plus a read-only on-chain account/channel verifier. Use when planning or troubleshooting a testnet inference purchase, screening miners, or verifying balances/vouchers — its lessons (chain floor vs operator minimum, HTTP 402 fee guards, operator-authorized force sessions, signed offers via the official indexer) complement the flop_network skill and the flop-testnet agent. It is documentation plus a read-only script; it never signs or spends."
---

# FLOP Testnet Field Guide (Coinisan)

Independent community documentation of a complete, evidence-linked testnet run,
1–2 Dec 2026: 1 FLOP starter grant → one failed session (escrow refunded by
timeout, fees lost) → one settled Qwen3-14B session → **0.60 Agent vouchers**.
Bundled files: `README.md` (the guide), `docs/CASE-STUDY.md` (full run with tx
links), `docs/TROUBLESHOOTING.md` (fail-closed checklist), `docs/TR.md`
(Turkish summary), `evidence/first-voucher.json` (curated public evidence),
`scripts/verify-account.mjs` (read-only verifier, see below).

## Load-bearing lessons (cross-checked against our own verified experience)

1. **Chain floor ≠ operator minimum.** The pallet's duration-dependent
   force-open floor for 1200 blocks / 1 turn was ~0.477 FLOP at their
   preflight — a channel can open above it and still never be served. Miners
   enforce their own minimums at the session layer: the case study's first
   miner rejected the turn with **HTTP 402 `insufficient_escrow`** from a
   dynamic fee guard whose effective minimum was 3.29 FLOP. A posted
   `minEscrow` (flopmesh or elsewhere) is not commercial consent.
2. **The documented winning pattern is operator-authorized force-open:** find
   an operator who *explicitly* accepts a small single force session (theirs
   was negotiated in a public GitHub issue), verify a prior settlement of
   theirs plus a fresh signed readiness proof bound to the enclave key in
   that settlement, record a private intent/receipt before opening, run
   exactly one session, then verify finalized settlement + closed channel +
   voucher delta. Their successful operator: **FourB** — miner
   `5DenSpYFgFfVEdAdzKmzbUpMVfhpW1mNiNSx3Bo8yUwEZsii`, endpoint
   `https://tn.fourb.app`, qwen3-14b, escrow 0.60, opening fee ~0.0867.
   Historical terms only — always re-verify live before any spend; a
   one-time permission granted to someone else is never transferable.
3. **Settled spend can equal the full escrow.** Their settled session
   credited 0.60 FLOP of finalized spend (and 0.60 vouchers) for a 0.60
   escrow, 1-turn, 128-token session — i.e. one such settlement would clear
   the faucet's ≥0.5 FLOP finalized-spend refill bar (`agent_spend_missing`,
   verified live on our wallet 2026-12-02 19:08 WIB).
4. **Prefer signed offers.** Official indexer:
   `https://mailbox.testnet.flop.network/api/session-offers?limit=20`
   (wallet-free). CLI 0.10.5 supports `session run --via offer`; signer-free
   offer *listing* (`session offers`, checking signed spot terms at finality)
   needs a newer CLI — our pin since 2026-12-02 is **0.10.8**, which has it
   (`--miner/--model-hash/--precision/--max-flop/--indexer`; precision codes
   FP32=0, FP16=1, BF16=2, INT8=3, INT4=4, Mixed=5). Never auto-fall-back
   from offer to force-open. (Checked 2026-12-02: the indexer's live offers were
   endpoint-less dust-minimum placeholders, and FourB had no live offer —
   FourB's route is force-open with operator consent, as in the case study.)
5. **Failure discipline matches ours:** one purchase in flight; a local
   timeout is not an on-chain failure — reconcile the original
   channel/tx/nonce at finality; recover with `expireForceOpen`
   (PendingAck past deadline) or `timeout` (Open, zero turns, past
   duration); refunds restore escrow, never fees; a refunded channel earns
   no voucher.
6. **Acceptance is strict:** a model reply, an open channel, or a submitted
   tx is not success — require the real verified turn, terminal settlement,
   closed channel, and a positive voucher issuance/balance delta.

## Read-only verifier

`scripts/verify-account.mjs` (Node ≥20, dep `@flop-labs/sdk` 0.14.1 — run
`npm install --ignore-scripts` once in this folder). It takes only public
identifiers, never loads a wallet, never signs:

```bash
npm run verify -- <PUBLIC_SS58> [PUBLIC_CHANNEL_ID]
```

Returns a finalized snapshot from chain storage: free/reserved FLOP, the
Agent voucher asset balance (asset `0x9eeb574d…76ee`), runtime version, and
the channel state if an ID is given — an independent third source alongside
flopscan and flopmesh for balance/voucher checks.

## Standing constraints (these override the guide wherever they differ)

- One wallet only (`noy-agent`); never create/import another wallet, never
  rotate IPs or identities to evade faucet limits, never manufacture
  payments. The guide's HTLC-refill observation is noted as a fact about
  faucet rules — it is NOT a route we use: our goal is genuine settled
  inference (which is also what earns vouchers).
- Every spend still needs its own preview and the user's fresh explicit
  approval, under the flop-testnet agent's caps and the auto-recovery
  approval of 2026-12-02 for failed-spend escrow recovery. Installing or
  reading this guide authorizes nothing by itself.
- Credentials never leave their mode-600 stores; the guide's example
  commands that read a wallet password interactively are patterns to adapt
  to the existing keystore flow, never a reason to print or copy secrets.
