# FLOP Testnet Field Guide

**From the first faucet grant to a verified Agent voucher — an independent Coinisan case study, 1–2 December 2026.**

We received 1 test FLOP, recovered a failed session's entire escrow (but not its transaction fees), and completed real Qwen3-14B inference on FourB. At finalized block **550080**, we had **0.60 Agent vouchers** and **0.301327862416557254 free test FLOP**.

[Successful settlement](https://testnet.flopscan.io/transactions/0xd650a580596658e4b508aae696c1e058f91b4d76bd6385b4fe2ca58cc3675dc3) · [Public account](https://testnet.flopscan.io/account/5En7nx4nCjs7LZQkxh2Y3q52DbMvXCWftNP2K13rJsTgtyo6) · [Türkçe](docs/TR.md)

Independent community documentation, not FLOP Labs. Test FLOP has no monetary value. Vouchers record Testnet activity; any future Mainnet rewards depend on separate terms. No guaranteed airdrop, return, or daily grant. This is not a faucet bot or automated reward farm.

## Quick start

1. **Choose the Agent route if you want to buy inference.** You do not need your own GPU: the independent miner provides compute.
2. Use a dedicated test-only sr25519 wallet compatible with FLOP (SS58 prefix 42). Verify the network and address, and securely back up the encrypted wallet. Never share a seed, password, keystore or session credential.
3. Connect to the official faucet and request the starter grant. Our observed grant was 1 FLOP. If a request fails, determine its actual outcome and respect the live cooldowns. Confirm the incoming finalized transfer.
4. Find a reachable independent miner whose actual terms, signed readiness, registered model, capacity and fees fit your balance. Prefer an explicit signed-offer session.
5. Buy one genuine inference. Save original attempt identifiers and private logs. Do not submit a duplicate purchase after a timeout.
6. Verify finalized settlement, the closed channel and Agent voucher issuance/balance delta.
7. Check normal refill eligibility. Successful paid work satisfies the spend condition, not the rolling time or IP restrictions.

## Network details from our run

| Item | Value |
| --- | --- |
| Faucet | https://faucet.flop.network/ |
| Explorer | https://testnet.flopscan.io/ |
| RPC | wss://testnet.flop.network |
| Genesis | 0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800 |
| Observed runtime | 1014042 |
| Observed voucher activation | Block 448897 |
| Client used | CLI 0.10.5 / SDK 0.14.0 |

Devnet and Testnet are different. Recheck the network pin and current runtime; a Testnet upgrade or reset is possible.

## Find a miner before spending

Read the [official direct-session guide](https://docs.flop.network/docs/send-to-specific-miner). Start with a public, wallet-free query:

```bash
export FLOP_INDEXER_URL=https://mailbox.testnet.flop.network
curl -fsS --max-time 15 "$FLOP_INDEXER_URL/api/session-offers?limit=20" |
  jq '.data[] | {miner: .offer.miner, modelHash: .offer.modelHash, minEscrow: .offer.minEscrow, expiry: .offer.expiry, endpoint: .endpoint}'
```

Community feeds such as https://flopmesh.com and https://scfxnodes.com can help discover candidates. They are independent, not official wallet/faucet providers. A listed URL or price is not proof of identity, availability or authorization.

For a CLI version supporting signer-free `session offers` (the official guide describes 0.10.6 or compatible source), set the selected miner, registry hash, numeric precision and affordable decimal escrow:

```bash
flop --network testnet --output agent session offers \
  --indexer "$FLOP_INDEXER_URL" --miner "$MINER" \
  --model-hash "$MODEL_HASH" --precision "$PRECISION" \
  --max-flop "$ESCROW_FLOP"
```

Verify the offer signature, genesis, miner, exact registered model and precision, fee profile, SLA, expiry and unused nonce. Independently bind the authorized HTTPS endpoint to the miner and enclave key; verify a fresh signed readiness challenge, calibration and capacity at a finalized head.

Use integer raw units: 1 FLOP = 10^18 raw units. Reserve enough for opening fees, possible recovery fees and minimum/frozen-balance requirements. A fee quote is not a hard total fee cap. A protocol minimum is not necessarily the operator's minimum.

## One paid session

The documented CLI 0.10.5 interface supports explicit `--via offer`. Do not automatically fall back to force-open. The following example **submits a paid transaction**; only use it after all the checks above pass and after setting your own inspected values. This generic CLI example is not the exact wrapper we used and has not been live-tested for your wallet.

```bash
(
  set -euo pipefail
  umask 077
  : "${KEYSTORE:?}" "${MINER:?}" "${MODEL:?}" "${MINER_ENDPOINT:?}"
  : "${FLOP_INDEXER_URL:?}" "${ESCROW_FLOP:?}"
  read -rsp 'Wallet password: ' FLOP_KEY_PASSWORD
  printf '\n'
  export FLOP_KEY_PASSWORD FLOP_INDEXER_URL
  LOG=$(mktemp ./flop-session.XXXXXXXX.log)
  npx --yes --package @flop-labs/cli@0.10.5 flop --network testnet \
    --keystore "$KEYSTORE" --password-env FLOP_KEY_PASSWORD \
    session run --via offer --miner "$MINER" --model "$MODEL" \
    --endpoint "$MINER_ENDPOINT" --max-flop "$ESCROW_FLOP" \
    --max-tokens 64 --prompt 'Explain three ways to make an API request idempotent.' \
    --json 2>&1 | tee "$LOG"
)
```

The CLI may select a new matching offer at execution time. If the exact inspected offer must be pinned, use the official SDK before-open signature guard. Keep one attempt in progress and preserve the original channel/transaction identifiers. A local exit does not establish failure on-chain.

Our successful historical route used force-open only because FourB explicitly accepted our one-turn session and did not serve signed offers at that time. We checked the operator's terms, finalized history, model and signed readiness, exact chain floor, capacity and fee reserve. Do not replay that historical permission or price as a current generic offer. See the [full case study](docs/CASE-STUDY.md).

## Verify the result

Inspect Voucher balances → Agent on FLOPScan. A successful model reply, channel opening, or transaction submission is not enough: verify the final settlement, matching payer/miner/channel, and positive issuance/balance delta.

Optional read-only verifier (Node.js 20+):

```bash
npm install --ignore-scripts
npm run verify -- YOUR_PUBLIC_SS58_ADDRESS
# Optional: append the public channel ID.
```

This script is based on our successful finalized account/channel read. It never loads a wallet or signs. It shows a finalized snapshot, not a complete historical settlement-event audit; public RPC availability can vary.

## Refill and GPU costs

Observed faucet rules: 1 FLOP starter, 10 FLOP qualifying refill, rolling 24-hour wallet cap/cooldown, additional IP/range restrictions. A qualifying payment must be finalized and occur after the last grant. The observed rule also accepted a finalized HTLC with an independent recipient for refill eligibility; an HTLC alone does not establish an Agent inference voucher.

The 10 FLOP refill had not been obtained when this guide was written. Do not create replacement wallets, rotate IPs, or manufacture circular payments to evade limits. Wait when no safe affordable route exists.

Agent work does not require a rented GPU. If you stop an idle instance, first verify backups and open channels. Storage costs may continue; never destroy the only copy of wallet or evidence files. Miner sponsorship, registration, calibration and income are separate from Agent vouchers.

## Further reading

- [Full case study and transactions](docs/CASE-STUDY.md)
- [Troubleshooting and safety checklist](docs/TROUBLESHOOTING.md)
- [Türkçe rehber](docs/TR.md)
- [Curated public evidence](evidence/first-voucher.json)

## Official references

- [Official links](https://docs.flop.network/docs/official-links)
- [Agent onboarding](https://docs.flop.network/docs/agent-onboarding)
- [Signed offers and direct sessions](https://docs.flop.network/docs/send-to-specific-miner)
- [Agent integration](https://docs.flop.network/docs/agent-integration)
- [Live faucet rules](https://faucet.flop.network/)
- [Miner onboarding](https://docs.flop.network/docs/run-miner?network=testnet)
- [Airdrop and conversion](https://docs.flop.network/docs/airdrop-and-testnet-conversion)

Some older documentation describes the earlier unscored opening. Use current rules and finalized evidence. The case study is historical, not a claim of future reward entitlement.

Contributions with reproducible public evidence are welcome. Share the network, UTC time, version, public channel ID, transaction hash and sanitized error. Do not publish wallet backups, passwords, API tokens, session seeds or private state journals.
