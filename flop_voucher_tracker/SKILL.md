# FLOP Voucher Tracker

> Track the agent's FLOP airdrop and voucher position using only official rules and the verified local session ledger. Part of the ParafAI FLOP Testnet agent in `~/workspace/flop-testnet/`. Read-only reporting.

## Official rules (verified 2026-11-28)

- Earning begins only at the publicly announced finalized activation block of the scored phase. Earlier activity earns zero, with no backfill.
- Allocations are pro rata to compute purchased in settled testnet sessions during the scored phase only.
- Faucet grants alone create no allocation and holding earns nothing. Self or BrightID identity adds no multiplier.
- Unlock rule: every 3 FLOP of locked airdrop spent on inference unlocks 1 FLOP.
- Voucher trading and orders remain disabled. Manufactured or flagged activity receives nothing.

## Exact command

- Run `python3 ~/workspace/flop-testnet/scripts/voucher_tracker.py`. It reads `state/sessions.json`, counts only `settled_verified` sessions, and writes `status/vouchers.json`.
- Before the scored phase the estimated unlocked amount is always reported as 0, whatever the ledger holds.

## Rules

- Never promise an allocation amount; report settled spend and the mechanical 3-to-1 unlock estimate only.
- Never manufacture activity, split tasks, or time spend to game the metric; usefulness to the user is the only reason to run inference.
