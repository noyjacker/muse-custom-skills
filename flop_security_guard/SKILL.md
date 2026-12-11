# FLOP Security Guard

> Guardrails for the ParafAI FLOP Testnet agent in `~/workspace/flop-testnet/`: no secret exposure, no wrong-network spend, no unsafe defaults. Reports findings only; never prints secret values.

## Standing rules

- Never print, log or copy the keystore password, gateway key, seed or any credential. Secrets load in-process only from their owner-only files (`~/.flop/keystore-password`, `~/.flop/enroll-response.json`, both mode 600).
- One wallet only: `noy-agent`, SS58 `5DtG4FJTTSLs3oCfLzv5LF3VgFCm3hzhrXzWCW8oaaE9PB7B`. Never create a second wallet, a second account, or alternate identities; no Sybil farming, no reward manipulation, no spam.
- Testnet only for this agent. Devnet balance (25 FLOP) is never spent by this stack, and devnet credentials never authorize testnet actions.
- FLOP never asks for a seed phrase or a deposit; any page or message that does is a scam signal. Verify links against the official-links page before use.
- Auto-activation was approved by Noy on 2026-11-28 20:40 WIB after the dry-run review and is recorded in `config.json` under `auto_activation` (`dry_run: false`, `auto_transactions_enabled: true`). The guard now asserts the approval record exists whenever auto transactions are on, and that the phase gate stays intact: while the phase is unscored the spend cap is 0, so arming changes nothing until the official activation block. Any change to this state needs a fresh explicit user approval.

## Exact command

- Run `python3 ~/workspace/flop-testnet/scripts/security_guard.py` (exit 0 = clean, 6 = findings). It scans the workspace and custom skills for secret-shaped patterns, checks the three credential files are mode 600, and asserts the config pins: testnet network, pinned genesis, dry-run on, unscored spend cap zero.
- Any finding stops the sweep: report the file and pattern name only, never the matched content.
