# FLOP Budget Manager

> Enforce hard spend limits, reservations and idempotency for the ParafAI FLOP Testnet agent in `~/workspace/flop-testnet/`. Local ledger only; this skill never moves funds itself.

## Caps (from config.json, defaults)

- Unscored phase cap: 0 FLOP. While the phase is unscored every check fails with `phase_gate`.
- Per-task cap: 0.5 testnet FLOP. Daily cap: 2 testnet FLOP. Reserve floor: keep at least 1 FLOP unspent for future rollover and fees.
- Devnet funds are never counted or used; the ledger is testnet-only.

## Exact commands

- Check: `python3 ~/workspace/flop-testnet/scripts/budget.py check <amount_flop> <task_id>` (exit 3 = denied, with the reason).
- Reserve: `python3 ~/workspace/flop-testnet/scripts/budget.py reserve <amount_flop> <task_id>` — the idempotency key is a hash of network, task and amount; a duplicate reserve returns the existing key without double-counting.
- Settle: `python3 ~/workspace/flop-testnet/scripts/budget.py settle <amount_flop> <task_id> <tx_hash>` after flop-session-verifier confirms settlement.
- Report: `python3 ~/workspace/flop-testnet/scripts/budget.py report`.

## Rules

- No router execution without a prior successful reserve; no settle without a verified tx hash.
- While `dry_run` is on, reservations record intent with status `dry_run` and spend totals do not move.
- Changing caps requires editing `config.json` and telling the user the new values; never raise a cap silently.
