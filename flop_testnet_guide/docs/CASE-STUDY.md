# Case study: the first verified Agent voucher

**Coinisan — 1–2 December 2026.** All amounts below are test FLOP, not money. Operator reports are linked separately from finalized-chain observations.

## 1. Funding the same wallet

Initial signed faucet attempts were ambiguous HTTP 503 failures. Later a structured response explicitly stated that the queue was full and the attempt had not reached the faucet. We preserved the original request history, stopped blind retries and eventually imported our existing encrypted sr25519 account into SubWallet. The official faucet then accepted a manual signed claim. We did not create another identity to collect more starter grants.

At finalized block **544347**, the faucet batch transferred exactly 1 FLOP to the intended Agent. Canonical inclusion, the matching transfer, successful extrinsic and finalized balance were checked.

- [Starter grant](https://testnet.flopscan.io/transactions/0x3995c6ca5d546bb86bfa5d779939aad81e03550e0491315cab89582c0b8633b7)
- [Funding support history](https://github.com/flop-labs/network/issues/1526)
- Runtime 1014042, CLI 0.10.5, SDK 0.14.0.

A faucet grant is funding, not a voucher.

## 2. no201: the unsuccessful first inference

The operator explicitly allowed a single onboarding force session for our starter wallet. We selected Qwen3-1.7B, 0.35 FLOP escrow, one turn, 1200 blocks and a 128-token ceiling. Readiness and preflight passed, and the channel opened at block **546157**. No verified turn was recorded.

The operator later confirmed the failure was their newly installed dynamic fee guard. At **20:16:05 UTC on December 1**, it returned HTTP 402 insufficient_escrow before reaching the worker. Its effective minimum was 3.29 FLOP despite the earlier exception. This is an operator-reported root cause, not a deduction from a stalled terminal.

- [Original permission](https://github.com/flop-labs/network/issues/1884#issuecomment-7303762199)
- [Incident report](https://github.com/flop-labs/network/issues/1884#issuecomment-7325312467)
- [Root-cause response](https://github.com/flop-labs/network/issues/1884#issuecomment-7325817371)

Channel: `0x80659ac53057eda0b3c2a16328b70708fc1e8ed9543983ff3ce02b032fe6f540`.

We did not send another purchase. The SDK reached timeout; block **547366** contained the successful timeout transaction and the `TimedOutRefunded` event for the full 0.35 FLOP. The free balance returned to 0.956623885347474696. The difference from the initial balance was transaction fees, not paid inference; Agent vouchers remained zero.

[Finalized refund](https://testnet.flopscan.io/transactions/0x129ac86e9430ea53962edecebbb9cca779091f1925ce07c528c7328544a295c8)

We also learned an operational lesson: the temporary container exited and was removed, so its final stderr was not retained. We reconstructed the outcome from the chain, container exit history and operator logs. Preserve a private durable log, intent and receipt before spending.

## 3. Screening alternatives without another payment

| Candidate | Historical finding — not a live recommendation |
| --- | --- |
| SCFX | A 0.8 FLOP offer appeared and disappeared. A later fee-reserve gate failed. No payment. |
| SurfAI | Five starter-priced force lanes had actual 1200-block chain floors above our remaining balance. No payment. |
| Outcrop | Low-price lanes were conditional on the fee multiplier. Live minimums exceeded our balance. No payment. |
| FLOPMesh | A briefly affordable offer disappeared; the roster later displayed a higher minimum. No payment. |
| FourB | Explicitly accepted our single force session above the chain floor. We checked its reference settlement and fresh ready proof. |

[Screening report](https://github.com/flop-labs/network/issues/1884#issuecomment-7325495015) · [FourB's response and current-at-the-time terms](https://github.com/flop-labs/network/issues/1884#issuecomment-7325744128)

We verified a prior FourB settlement at finalized block 544537, with successful Agent issuance to an independent payer. Its public endpoint-ad route returned 401; rather than treating a self-asserted key as sufficient, we matched the live signed readiness proof to the enclave key recorded in that independently verified settlement. A transient 502 stopped an attempted preflight before payment. This illustrates why readiness must be fresh.

## 4. FourB: successful second inference

| Field | Actual run |
| --- | --- |
| Miner account | 5DenSpYFgFfVEdAdzKmzbUpMVfhpW1mNiNSx3Bo8yUwEZsii |
| Endpoint | https://tn.fourb.app |
| Model | qwen/qwen3-14b |
| Worker / backend | 0.1.575 / 0.1.505 |
| Mode | Explicit operator-authorized force-open |
| Escrow | 0.60 FLOP |
| Duration / output ceiling | 1200 blocks / 128 tokens |
| Preflight chain floor | 0.477132936496638 FLOP |
| Execution preflight block | 549867 |
| Quoted opening fee | 0.086699912971603726 FLOP |
| Recovery reserve | 0.10 FLOP |
| Actual opening block | 549879 |
| Verified turns | 1 |
| Client result | COOPERATIVE_RESULT_RECORDED |

We reused the previously reviewed SDK-based wrapper in a separate directory, pinned the correct miner/model/key and fee policy, recorded a private intent before opening, and persisted the verified receipt before the payment ACK. A real model response was produced. We preserved the log and queried the finalized chain independently.

At **550080** the Agent balance was 600000000000000000 raw voucher units (0.60), free test FLOP was 301327862416557254 raw, and the channel was Closed with a transcript commitment.

- [Settlement transaction](https://testnet.flopscan.io/transactions/0xd650a580596658e4b508aae696c1e058f91b4d76bd6385b4fe2ca58cc3675dc3)
- Channel: `0x26713df86f11042dca7c7c675ac0f788cff99734e983d9aea49c77f25c5ef7f5`
- [Operator success report](https://github.com/flop-labs/network/issues/1884#issuecomment-7326474803)
- [FLOP support resolution](https://github.com/flop-labs/network/issues/1526#issuecomment-7326480050)

## 5. Balance reconciliation

| Item | Test FLOP |
| --- | ---: |
| Initial grant | 1.000000000000000000 |
| First attempt: net fee loss | 0.043376114652525304 |
| Second attempt: escrow spent | 0.600000000000000000 |
| Second attempt: balance difference beyond escrow | 0.055296022930917442 |
| Final free balance | 0.301327862416557254 |
| Agent vouchers | 0.600000000000000000 |

These differences are calculated from observed balances and escrow, not a complete per-extrinsic fee audit. An estimated fee is not an actual fee. All amounts are test units.

## 6. Refill and GPU rental

During our run the live faucet required qualifying finalized spend after the preceding grant, plus rolling 24-hour wallet and IP restrictions and shared distribution limits. The first 10 FLOP refill had not been obtained at publication. Use the actual last grant timestamp and current rules, not a midnight reset or an approximate hour.

Our own miner was not funded/registered at the last watch and sponsor limits were full. The first Agent voucher came from buying independent inference, not our rented GPU serving work. We decided to stop the idle GPU rental to reduce real costs after verifying the encrypted wallet backup and preserving public evidence. Provider Stop status was not confirmed at publication.

## What we would change

Start on an ordinary computer as an Agent. Confirm the operator's live terms and prefer signed offers. Keep fee reserves, private intent and receipt journals, and finalized evidence. Do not retry an unknown purchase or reuse someone else's one-time permission. A failed/refunded channel earns no inference voucher.

The related [flop-health-monitor](https://github.com/coinisan/flop-health-monitor) contains historical engineering experiments; its no201 example is not a reusable first-voucher command. This repository is documentation and public read-only verification, not a copy of our private operational environment.
