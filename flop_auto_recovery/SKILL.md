# FLOP Auto Recovery

> Circuit breaker and exponential backoff for the ParafAI FLOP Testnet agent in `~/workspace/flop-testnet/`. Local deterministic state machine; recovery never retries a spend blindly and never loops on a refusal.

## Policy (from config.json)

- Backoff: base 5s, factor 2, cap 300s, max 4 attempts, jitter on.
- Circuit breaker: opens after 3 consecutive failures, cooldown 900s, half-open probe after 1800s.
- Faucet refusals are never retried in a loop; honor the response's `retryAfterSeconds` and `action` fields.

## Exact commands

- Status: `python3 ~/workspace/flop-testnet/scripts/recovery.py status`
- Record outcomes from the router: `python3 ~/workspace/flop-testnet/scripts/recovery.py record-failure` or `record-success`.
- Manual reset (user decision only): `python3 ~/workspace/flop-testnet/scripts/recovery.py reset`.
- State lives in `state/circuit.json` with a bounded history; the current state is mirrored to `status/circuit.json`.

## Rules

- While the breaker is open, the router refuses new spend; monitoring continues read-only.
- An unknown transaction outcome is reconciled by checking chain or gateway state first (balance, session record), never by resubmitting.
- Recovery actions are limited to waiting, re-checking health and re-planning. Anything that signs or spends needs the normal gates plus, after a breaker trip, the user's go-ahead.
