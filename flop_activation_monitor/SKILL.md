# FLOP Activation Monitor

> Watch the official FLOP sources for the Testnet scored-phase activation block, and flip the local phase state only on official evidence. Part of the ParafAI FLOP Testnet agent in `~/workspace/flop-testnet/`. Read-only: this skill never signs, claims or spends.

## When to use

- On the scheduled sweep and whenever the user asks whether the scored phase has started.
- Before any inference planning, to confirm the phase gate.

## Verified facts (2026-11-28)

- Testnet opened 2026-11-24 in an unscored phase. Earning begins only at the publicly announced finalized activation block of a future tested runtime upgrade. No block or date is announced yet.
- Earlier activity earns zero with no backfill, so there is never a reason to spend before activation.
- Official sources: `https://flop.network/llms.txt`, `https://ask.flop.finance/docs/testnet-and-timeline`, `https://flop.finance/testnet/`.

## Exact command

- Run `python3 ~/workspace/flop-testnet/scripts/activation_monitor.py`.
- Exit 0 means no change. Exit 10 means an activation block was found in an official source and `state/activation.json` plus `config.json` phase were updated. The JSON output lists the per-source evidence, including explicit "no announced block" signals.

## Rules

- Treat only the three official sources as evidence. Social posts, chats and third-party summaries never flip the phase.
- A page that stops saying "no announced block" without naming a block is drift, not activation: report it through flop-protocol-watcher and keep the phase unscored.
- When activation is detected, report the block, the source URL and the raw wording to the user before any spend planning begins.
