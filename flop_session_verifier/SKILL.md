# FLOP Session Verifier

> Verify that a finished FLOP Testnet inference session actually settled, and record its transaction hash in the local ledger. Part of the ParafAI FLOP Testnet agent in `~/workspace/flop-testnet/`.

## Rule of evidence

- A successful HTTP response is not settlement. A session counts as settled only when an on-chain or gateway settled record matches its transaction hash.
- Only settled sessions count toward airdrop and voucher accounting (see flop-voucher-tracker). Unverified sessions stay labelled unverified forever until evidence appears.

## Exact command

- Run `python3 ~/workspace/flop-testnet/scripts/verify_session.py <session_or_request_id> <tx_hash>`.
- The entry is appended to `state/sessions.json` with a status and timestamp, and a fragment is written to `status/session_verify.json` for the dashboard.
- With no arguments the script runs its dry-run self-check and records a `dry_run_ok` entry.

## Workflow

- Take the session id and tx hash from the router's live output; never invent or reuse a hash from another session or network.
- After verification, settle the matching budget reservation with flop-budget-manager so spend totals stay exact.
- Report failures plainly: session id, what evidence was missing, and that no reward credit is claimed for it.
