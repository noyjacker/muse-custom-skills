# FLOP Network Health

> Verify FLOP Testnet chain identity, gateway health and faucet state with read-only checks. Part of the ParafAI FLOP Testnet agent in `~/workspace/flop-testnet/`.

## Pinned identity

- Chain: FLOP Testnet. Genesis `0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800`. Runtime spec `flop-testnet` 1014040.
- Gateway: `https://gateway.testnet.flop.network`. Faucet: `https://faucet.flop.network`. RPC: `wss://testnet.flop.network`.
- CLI: use `@flop-labs/cli@0.10.4` or later for testnet account reads. CLI 0.9.0 fails testnet with `RUNTIME_INCOMPATIBLE` (SDK admits spec up to 1014039); SDK 0.11.0+ is the first testnet-capable line.

## Exact commands

- Run `python3 ~/workspace/flop-testnet/scripts/health.py` (exit 0 = healthy and genesis matches on both faucet chain identity and gateway health; exit 2 otherwise). Output lands in `status/health.json`.
- Faucet state: `python3 ~/workspace/flop-testnet/scripts/faucet_status.py` reports limits and the testnet balance, and plans (never executes) a claim under the official rules: 10 FLOP per wallet per rolling 24h, rollover requires spending the prior grant, never loop on a refusal.

## Rules

- A genesis mismatch on any source stops everything: report the expected and observed hashes and do not proceed.
- Testnet and devnet are separate worlds; a healthy devnet says nothing about testnet. Never substitute one for the other.
