# FLOP Inference Router

> Plan and, only when every gate is open, route one real inference task to the FLOP Testnet gateway. Part of the ParafAI FLOP Testnet agent in `~/workspace/flop-testnet/`. Testnet only; devnet balances are never used.

## Gates (all must pass before any spend)

- Phase is scored (see flop-activation-monitor) and the activation block is finalized.
- `config.json` has `dry_run: false` and `auto_transactions_enabled: true`, both set only after a human-approved dry-run review.
- Circuit breaker is closed (see flop-auto-recovery).
- Budget check passes (see flop-budget-manager): per-task cap 0.5 FLOP, daily cap 2 FLOP by default.
- Gateway health is ok, its genesis matches the pinned testnet genesis `0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800`, and at least one on-chain model exists (8 models verified 2026-11-28, first Qwen/Qwen3-30B-A3B-FP8).

## Exact commands

- Plan: `python3 ~/workspace/flop-testnet/scripts/router.py "<task text>"` prints the gate matrix, the on-chain model list and a READY or BLOCKED decision. Exit 5 means blocked.
- Use inference only for real, useful AI work for the user (summaries, digests, analysis). Never generate activity to farm rewards: manufactured activity earns nothing and is flagged by the protocol.
- After a live session, hand the session id and tx hash to flop-session-verifier and settle the reservation in flop-budget-manager.

## Error handling

- A 503 `provider_error` about no valid miner-signed standing offer means no eligible miner is serving; record a circuit failure, back off exponentially, and do not loop.
- A catalog or registry entry never proves a miner is serving; treat live gateway evidence as decisive.
