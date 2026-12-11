# Troubleshooting and fail-closed checklist

## Before funding

- Confirm the Testnet genesis, correct public address and encrypted wallet backup.
- Read current faucet limits. General availability is not individual eligibility.
- Distinguish a confirmed refusal from an ambiguous response. Preserve original claim history privately. Follow supported backoff; do not rotate wallets, IPs or nonces to evade limits.
- Verify finalized incoming funds. A batched transfer must match the exact receiver and successful extrinsic phase.

## Before a purchase

- Verify current operator consent, authentic offer signature, expiry and unused nonce. Prefer an explicit offer-only path.
- Bind the endpoint, miner account and enclave key independently. Verify a fresh signed challenge, exact registry model, measured root, precision, decode policy, admission and capacity.
- Check actual operator minimum and turn tariff. A chain floor is not commercial consent.
- Leave fee/recovery/account-balance reserves. Requote immediately before submission.
- Persist the attempt identity, private log and receipt; permit just one purchase.
- Do not use force-open as an automatic fallback. It requires independently validated operator terms and the duration-dependent chain floor.

## Common errors

| Symptom | What to do |
| --- | --- |
| Queue full; attempt did not reach faucet | Respect cooldown and backoff. Do not infer that a transfer occurred. |
| Bare 503 or ambiguous submission | Reconcile the original request first. |
| Faucet 429 | Read reason and retry-after; respect caps. |
| No affordable signed offer | Stop without spending; check later. |
| HTTP 401 on protected session-info | Use the documented signed proof route; 401 alone is not readiness. |
| HTTP 402 insufficient escrow | Ask for current terms. Operator minimum can exceed chain minimum. |
| HTTP 502 / readiness timeout | Do not pay; reassess. |
| Stale finalized head / changed runtime | Recheck the network and SDK compatibility; no stale spending. |
| Insufficient fee reserve | Wait, or select a genuinely affordable operator-approved offer. |
| Historical state pruned | Use a trusted archive-capable RPC for the exact finalized block and events. |
| Local client stalled or exited | Inspect the original transaction/channel/nonce at finality; do not rerun blindly. |

## Recovery

Inspect finalized state before any recovery action. The documented protocol offers `expireForceOpen` for expired pending-ack channels, `timeout` for eligible expired zero-turn open channels, and `finalize` after the challenge window for force-settled channels. Each may incur a fee. Follow the [official recovery instructions](https://docs.flop.network/docs/send-to-specific-miner); verify the exact channel, deadline and current state and do not compete with an existing recovery. Refunds can restore escrow but leave transaction fees spent.

## Acceptance

Only mark the purchase successful after a real verified inference, matching terminal settlement and finalized channel/account/issuance evidence. A reply, open channel, faucet grant, miner registration or rented GPU does not itself establish a voucher.

For support, provide UTC time, Testnet, versions, sanitized error, public channel and transaction identifiers, and relevant finalized block. Do not share private keys, passwords, raw intent journals, session seeds, bearer tokens, SSH details or backup archives.
