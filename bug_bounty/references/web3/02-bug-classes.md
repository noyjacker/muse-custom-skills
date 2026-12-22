---
name: web3-bug-classes
description: Triage reference for 10 DeFi smart contract bug classes — accounting desync, access control, incomplete path, off-by-one, oracle manipulation, ERC4626 vaults, reentrancy, flash loans, signature replay, proxy/upgrade. Use to pick a class, run its first grep, and apply its kill signals; full code patterns, grep sets, and checklists are in the detail files below.
---

# BUG CLASSES — DeFi Smart Contract Vulnerabilities

10 classes, ranked. This file is the triage layer: what each class is, its variants, first grep, and kill signals (evidence the lead is dead). Full vulnerable-code patterns, complete grep sets, checklists, and recorded examples live in the detail files under `## Detail Files` — open the matching one before writing a PoC or report.

Percentages, losses, and payouts below are undated. Treat them as ranking signal, not current statistics; verify before citing.

| Rank | Class | Share | Flash loan? | First grep |
|------|-------|-------|-------------|------------|
| 1 | Accounting desync | 28% of Criticals | No | `totalSupply\|totalShares\|totalAssets` |
| 2 | Access control | 19% of Criticals | No | `function.*external` without modifier |
| 3 | Incomplete path | 17% of Criticals | Sometimes | `function update_\|function cancel` |
| 4 | Off-by-one | 22% of Highs | No | `period\|epoch\|round.*[<>][^=]` |
| 5 | Oracle manipulation | 12% of reports | Yes | `latestRoundData\|getReserves\|slot0` |
| 6 | ERC4626 vaults | Varies | Yes | `convertToShares\|totalAssets()` |
| 7 | Reentrancy | 8% | Sometimes | `\.call{value\|safeTransfer` before state update |
| 8 | Flash loan | Used in 83% of eligible exploits | — | Any spot price or governance vote |
| 9 | Signature replay | 3% | No | `ecrecover\|ECDSA.recover` |
| 10 | Proxy/upgrade | 2% | No | `function initialize\|_authorizeUpgrade` |

---

## 1. Accounting state desynchronization

Two variables must stay in sync (`Real = A - B`); one path updates A but not B, so later code reads stale B and sees phantom value.

- **Phantom yield** (Yeet, 35 duplicate reports): `startUnstake` decrements `totalSupply` before the transfer, so `balanceOf(this) - totalSupply` shows yield that was never earned; `harvest()` distributes principal as yield.
- **Fast path skips updates** (Alchemix V3): `claimRedemption` early-returns after transfer+burn, skipping `cumulativeEarmarked`, `_redemptionWeight`, `totalDebt` that the slow path updates.
- **Rewards to wrong accumulator** (Folks Finance): `addRewards` credits `algoBalance` but not `TOTAL_ACTIVE_STAKE`; withdrawals divide by the stale total and underflow/freeze.
- **Wrong order**: shares computed from `totalAssets` before the deposit is added, so the rate uses stale state.
- Also recorded: ResupplyFi (near-empty ERC4626 rate, §6), MetaPool (`mint()` skips receipt check, §3).

First grep: all writes to each paired variable (`totalSupply`, `totalShares`, `totalAssets`, `totalDebt`, `cumulativeRewardPerShare`), then every early `return` in claim/redeem — which normal-path updates does it skip?

Kill signals: only one variable involved; both paths update all variables identically; both paired variables update in the same transaction before any read of their difference; single-transaction atomicity leaves no visible intermediate state.

## 2. Access control

A restricted function is callable by anyone, checks the wrong condition, or silently no-ops. Recorded: $953M lost in 2024; Wormhole $10M, Parity $150M frozen.

- **Missing modifier on a sibling** (Alchemix): `vote`/`reset` carry `onlyNewEpoch`, `poke` does not — anyone calls `poke()` repeatedly and inflates FLUX rewards.
- **Existence vs ownership** (ZeroLend): `split()` calls `_requireOwned(tokenId)`, which checks the token exists, not that the caller owns it — burn a victim's token, mint to yourself.
- **Tautology** (Flare FAssets): `require(sourceAddressesRoot == sourceAddressesRoot)` always passes.
- **Silent modifier**: `modifier onlyAdmin { if (msg.sender == admin) { _; } }` — for a non-admin the body never runs but the transaction succeeds, so callers believe it executed. Fix: `require(msg.sender == admin); _;`
- **Uninitialized proxy**: `initialize()` without the `initializer` modifier — see §10.

First grep: sibling families (`vote|poke|reset|update|claim|harvest`) and compare modifier sets; `_requireOwned|ownerOf|_checkAuthorized` with context; modifiers containing `if (` without `require`/`revert`; `initialize`, `mint`, `burn`, `emergencyWithdraw`, `upgradeTo` with their guards. Roles audit (grant/revoke/initial grant/self-grant/timelock/zero address/all referenced roles actually granted) is in the detail file.

Kill signals: correct modifier using `require`, not silent `if`; `_authorizeUpgrade` guarded; `_disableInitializers()` in the implementation constructor; every role in `onlyRole()` actually granted in constructor/initializer.

## 3. Incomplete code path

The happy path (deposit/create/place) handles tokens correctly; an alternate path (update, partial fill, fast path, zero amount) moves tokens without accounting, updates accounting without moving tokens, or deletes state regardless of success.

- **Update missing refund** (ThunderNFT): `place_order` takes tokens; `update_order` lowering the price never refunds sell orders — tokens stuck.
- **Partial fill, one asset only** (Plume): `swapForETH` refunds excess ETH only; an ERC20 remainder is never returned.
- **Delete before execution** (Puffer): `executeTransaction` deletes the queue entry before the call; one batch failure corrupts the rest.
- **safeApprove without cleanup** (Plume): residual allowance after a partial fill makes the next `safeApprove` revert. Fix: `safeApprove(router, 0)` first.
- **mint skips deposit's check** (MetaPool): `mint()` mints directly, bypassing `_deposit()`'s receipt validation.
- Also recorded: LI.FI $1.7M — library skips whitelist, arbitrary external call.

Function-family test: list state changes and token transfers in A (deposit/place/create) and B (withdraw/update/cancel); every change in A needs its reverse in B, every transfer its refund, every event its counterpart. A does X, B doesn't undo X → bug.

First grep: `place_|create_|add_|open_` vs `update_|modify_|edit_|change_`; `_refundExcess|refundAmount|remainder`; every `safeApprove`; `delete` with context; ERC4626 `deposit|mint|withdraw|redeem` side by side.

Kill signals: update/cancel handle transfers in all cases; partial fills refund both ETH and ERC20; approve-to-zero before every approve; `deposit()` and `mint()` share one internal `_deposit()`.

## 4. Off-by-one and boundary conditions

At a boundary (period end, epoch transition, exact deadline) the wrong operator routes the equal case to the wrong branch. For every `if (A > B)` or `if (A < B)`, ask: what happens when A == B, and is that branch correct?

- **Period/epoch** (VeChain Stargate, reported by 3 hunters at once): `if (endPeriod > nextClaimablePeriod) return 0;` — at equality an exited user still claims, infinite post-exit drain. Fix: `>=`.
- **Time locks**: is the exact expiry moment locked or unlocked (`block.timestamp < deposit + lockPeriod` unlocks at exact expiry)?
- **Loop breaks** (Alchemix): `if (t > roundedTimestamp) break;` should be `>=`, else an incomplete week is processed and claims divide by zero.
- **Array bounds**: `i <= array.length` reads one past the end.
- **Amount/balance**: `balance > amount` blocks withdrawing the last wei; `>=` allows exact full withdrawal.
- **Rounding**: can an input just below a threshold yield exactly 0 shares for a real deposit?

First grep: `period|epoch|round|deadline|cutoff|threshold` near `[<>][^=]`; every `break`/`continue` with 10 lines before it.

Kill signals: `>` and `>=` both present with distinct, commented intent; tests explicitly cover the equal case; no period/epoch system exists.

## 5. Oracle / price manipulation

A wrong price lets an attacker take undercollateralized loans, mint against fake backing, liquidate healthy positions, or issue excess debt — with a flash loan, $1B+ of one-block capital. Recorded: Mango $117M, Curve $70M.

- **Chainlink staleness**: `latestRoundData()` without checking `block.timestamp - updatedAt <= MAX_PRICE_AGE` returns the last price forever if the feed dies; also require `price > 0`.
- **L2 sequencer**: on Arbitrum/Optimism, missing sequencer-uptime check (answer == 0 plus grace period) means stale prices after downtime.
- **Deprecated `latestAnswer()`**: returns no timestamp, so no staleness check is possible.
- **Pyth confidence**: using `p.price` without subtracting `p.conf` overstates collateral; a single hardcoded global confidence width (e.g. 20 bps) may fail for volatile assets.
- **AMM spot price**: Uniswap V2 `getReserves()` and V3 `slot0()` are manipulable within one block; use TWAP via `observe()` with a window of at least 30 minutes.
- **Internal `balanceOf(this)` pricing**: direct token donations inflate the price (same root as §6 donation).

Checklist: staleness + `price > 0`; sequencer check on L2; no `latestAnswer()`; Pyth confidence subtracted, per-asset threshold; no spot-price or raw-balance pricing for collateral; TWAP ≥ 30 min; circuit breaker on single-block price moves.

Kill signals: no lending/borrowing (simple staking vaults can't be oracle-drained); DEX use is operational only, not collateral valuation; all AMM reads are TWAP ≥ 30 min; staleness and validity checks both present.

## 6. ERC4626 vault bugs

Tokenized vault: `1 share = totalAssets / totalShares`. Recorded repeatedly in 2024–2025: Belong, ResupplyFi, Napier, Astaria, Smilee Finance, FlatMoney.

- **First-depositor inflation**: attacker deposits 1 wei for 1 share, donates ~1M directly to the vault; a victim depositing ~1M gets `(999,999 * 1) / 1,000,000 = 0` shares; attacker redeems 1 share for ~2M. Fix: virtual offset — `totalSupply + 10**decimalsOffset` over `totalAssets + 1` — or dead shares / minimum deposit.
- **Transfer without record migration**: custom `_update` moves balances but not stake/lock records; the receiver holds shares they can never withdraw.
- **Rounding direction**: always round in the vault's favour — deposit shares down, mint assets up, withdraw shares up, redeem assets down. User-favouring rounding is drainable by repeated tiny swaps.
- **Donation via `balanceOf`**: `totalAssets()` returning raw `underlying.balanceOf(this)` is manipulable by direct transfer; track the balance internally.

First grep: `convertToShares|previewDeposit` (virtual `+1` present?); `_update|_transfer` (records migrated when both sides non-zero?); `totalAssets()` body; divisions by `totalAssets|totalSupply|reserves`. Full vault checklist in the detail file.

Kill signals: OpenZeppelin ERC4626 v4.9+ with `_decimalsOffset()`; not ERC4626 (simple 1:1 shares); transfers disabled entirely; `totalAssets()` uses internal tracking.

## 7. Reentrancy — all four variants

Recorded: $300M+ losses since Jan 2024; Penpie $27M, Curve $70M, Rari $80M.

- **Classic**: state updated after the external call (`withdraw` sends ETH, then decrements balance) — attacker's `receive()` reenters with the old balance. Fix: Checks-Effects-Interactions, effects first. Penpie: `batchHarvestMarketRewards()` missing `nonReentrant`.
- **Cross-function**: `withdraw()` and `transfer()`/`claimFees()` share state; an ERC777 `tokensReceived` hook reenters the sibling. OpenZeppelin's guard blocks reentry into any `nonReentrant` function; a custom mutex may be per-function only — check its scope. Recorded: Siren Protocol contest.
- **Read-only** (Curve): pool updates `totalSupply`, makes the external call, then updates `poolBalance`; during the callback the price `poolBalance / totalSupply` is artificially inflated and a third protocol lends against it. Curve's guard was broken by a Vyper compiler bug.
- **Cross-contract**: A calls B, B calls the attacker, attacker calls A while B is mid-execution; A's own state is consistent but its inputs from B are not. Recorded: Rari Capital.

First grep: every `.call{value`, `.call(`, `safeTransfer`, `safeTransferFrom`, `.transfer(`, `.send(` — is state updated before it, and is the function `nonReentrant`? Then ERC777 hooks and reads of external pool state (`ICurve|IBalancer|IUniswap|IPool`).

Kill signals: claim/yield functions follow CEI; reward token is not ERC777; `nonReentrant` on every function making external calls; `harvest()` restricted to a whitelisted caller.

## 8. Flash loan attacks

Unlimited one-block capital with no collateral breaks any check that assumes the attacker lacks tokens. Recorded: Beanstalk $182M, Mango $117M, Euler $197M.

- **Oracle manipulation**: borrow, dump or pump the token on an AMM, liquidate or borrow against the distorted price, unwind, repay (§5).
- **Governance**: borrow governance tokens, vote, execute "send all funds", repay — works when voting power is checked at vote time instead of snapshotted at proposal creation.
- **Liquidity**: borrow LP tokens, remove liquidity to shrink the pool, exploit a minimum-liquidity edge case, re-add, repay.

Ask of any target: does it read a spot price, allow voting without snapshot delay, price from `balanceOf(this)`, check how many tokens the caller holds, or compare current balance to a stored value? Any yes is flash-loan reachable. Provider addresses, fees, and callback signatures (Balancer, Morpho, Aave V3, Uniswap V2) are in the detail file — verify live before use.

Kill signals: no lending, oracle pricing, or governance to exploit; early-withdrawal fee exceeds the one-block steal; harvest whitelisted; all price reads TWAP.

## 9. Signature replay

Recorded payouts $5K–$500K; Polygon $2.2M, zkSync $200K.

- **Cross-chain replay**: signed hash omits `chainId` — claim on Ethereum, replay on Arbitrum. Fix: EIP-712 domain separator with `block.chainid` and `address(this)`, computed at runtime, not hardcoded.
- **Missing nonce**: same signature reusable indefinitely on one chain. Fix: include `nonces[user]++` in the hash.
- **EIP-2612 permit frontrun**: attacker frontruns `permitAndDeposit` by submitting the permit alone, consuming the nonce so the victim's transaction reverts. Fix: wrap `permit` in try/catch and proceed to `transferFrom`.
- **ECDSA malleability**: signature bytes used as a mapping key can be mutated (the `s` value) into different bytes from the same signer, bypassing a used-signature check. Fix: OpenZeppelin `ECDSA.recover`, which normalizes `s`.

Checklist: hash includes chainId, contract address, nonce, deadline; OpenZeppelin ECDSA rather than raw `ecrecover`; signatures never mapping keys; `permit` in try/catch inside compound functions; domain separator runtime-computed on multi-chain deployments.

Kill signals: no off-chain signature mechanism; separator includes chainId and contract; every signature use consumes a nonce; OpenZeppelin ECDSA throughout.

## 10. Proxy / upgrade bugs

Recorded: Wormhole $10M, Parity $150M frozen.

- **Uninitialized implementation**: implementation deployed with `initialize()` never called and no `_disableInitializers()` in its constructor — anyone calls `impl.initialize(attacker)`, then `upgradeTo(malicious)`, and drains through the proxy. (Parity variant: no access control on the library's `initWallet()`.)
- **Storage collision**: a new implementation inserts a variable before existing ones, shifting every slot. Append new variables at the end only; reserve `__gap` arrays.
- **UUPS without authorization**: empty `_authorizeUpgrade` means anyone can `upgradeTo`. Fix: `onlyOwner`/`onlyRole` on the override.
- **Unprotected reinitializer**: `initializeV2()` with `reinitializer(2)` but no access control lets anyone reset state.

Checklist: which proxy pattern (UUPS/Transparent/Beacon); `initializer` modifier present; `_disableInitializers()` in constructor; `_authorizeUpgrade` guarded; new variables appended only with `__gap`; domain separator not hardcoded across upgrades; no `selfdestruct` that can brick the proxy.

Kill signals: not upgradeable at all (no proxy, `upgradeTo`, or `initialize`); `_disableInitializers()` present; `_authorizeUpgrade` guarded; storage layout shows `__gap` reservations.

---

→ NEXT: [03-grep-arsenal.md](03-grep-arsenal.md)

## Detail Files

Open with `muse.read` when a class looks live and you need its full code patterns, complete grep set, checklist, or recorded examples before building a PoC or report.

- `~/workspace/custom-skills/bug_bounty/detail-bug-classes-1-4-accounting-access.md` — Classes 1–4 in full: accounting desync, access control (incl. roles audit checklist), incomplete path, off-by-one, with vulnerable/fixed code, greps, and example tables.
- `~/workspace/custom-skills/bug_bounty/detail-bug-classes-5-7-oracle-vault-reentrancy.md` — Classes 5–7 in full: Chainlink/Pyth/AMM oracle patterns and checklist, ERC4626 inflation/rounding/donation with vault checklist, four reentrancy variants with grep steps and examples.
- `~/workspace/custom-skills/bug_bounty/detail-bug-classes-8-10-flash-signature-proxy.md` — Classes 8–10 in full: flash-loan attack sequences, provider addresses/fees/callbacks and checklist, signature replay variants and checklist, proxy/upgrade variants and checklist.
