# Bug Classes 5–7 — Full Patterns

Detail for `references/web3/02-bug-classes.md`: oracle manipulation, ERC4626 vaults, reentrancy. Full vulnerable-code patterns, grep sets, checklists, and recorded examples. Percentages and losses are undated — verify before citing as current.

## 5. ORACLE / PRICE MANIPULATION

> 12% of all reports, largest individual payouts. $117M Mango, $70M Curve.
> Real protocols: Swaylend, ZeroLend, Chainlink integrations, Pyth, Uniswap V2/V3

### What It Is

If a protocol reads a wrong price, it can be tricked into accepting undercollateralized loans, minting assets with fake backing, liquidating healthy positions, or issuing more debt than collateral supports. With a flash loan: attacker has $1B+ of free capital for 1 block.

### Chainlink Bugs

**Bug A — Missing Staleness Check (most common)**
```solidity
// VULNERABLE:
(, int256 price,,,) = priceFeed.latestRoundData();
return uint256(price);
// If Chainlink node goes down, last reported price returned indefinitely

// CORRECT:
(, int256 price,, uint256 updatedAt,) = priceFeed.latestRoundData();
require(block.timestamp - updatedAt <= MAX_PRICE_AGE, "Stale price");
require(price > 0, "Invalid price");
return uint256(price);
```

**Bug B — Missing Sequencer Uptime Check (L2 only)**
```solidity
// On Arbitrum, Optimism: if sequencer goes down, prices can be stale
(, int256 answer, uint256 startedAt,,) = sequencerUptimeFeed.latestRoundData();
require(answer == 0, "Sequencer down");
require(block.timestamp - startedAt >= GRACE_PERIOD, "Grace period active");
```

**Bug C — Using latestAnswer() (deprecated)**
```solidity
int256 price = priceFeed.latestAnswer();  // doesn't return timestamp → no staleness check possible
```

### Pyth Bugs

**Bug A — Confidence Not Subtracted**
```solidity
// VULNERABLE: uses price directly without confidence interval
PythStructs.Price memory p = pyth.getPriceNoOlderThan(priceId, MAX_AGE);
return amount * uint256(int256(p.price)) / 1e8;  // overstates collateral

// CORRECT (conservative):
return amount * uint256(int256(p.price - int64(p.conf))) / 1e8;
```
Also check the exponent: Pyth prices carry `p.expo` (often -8, not always) — hardcoding `1e8` misprices feeds with a different exponent.

**Bug B — Hardcoded Global Confidence Threshold**
```solidity
uint256 public constant ORACLE_MAX_CONF_WIDTH = 20;  // BPS — may fail for volatile assets
```

### AMM Spot Price (Most Dangerous)

**Uniswap V2 — getReserves() Attack**
```solidity
// VULNERABLE: reading price from getReserves() in same block as action
(uint112 reserve0, uint112 reserve1,) = pair.getReserves();
return reserve1 * 1e18 / reserve0;  // spot price — manipulable via flash loan

// Attack: Flash loan 10M USDC → swap → inflated price → deposit → borrow → drain → swap back
```

**Uniswap V3 — slot0() Attack**
```solidity
// VULNERABLE: slot0 is manipulable within one block
(uint160 sqrtPriceX96,,,,,,) = pool.slot0();

// SAFE (TWAP):
uint32[] memory secondsAgos = new uint32[](2);
secondsAgos[0] = 1800;  // 30 minutes ago
secondsAgos[1] = 0;
(int56[] memory tickCumulatives,) = pool.observe(secondsAgos);
// Cost to manipulate TWAP for 30 min > profit from exploit
```

**Protocol-Internal (balanceOf) Donation Attack**
```solidity
// VULNERABLE:
function totalAssets() public view returns (uint256) {
    return token.balanceOf(address(this));  // manipulable via direct token transfer
}
// Attack: donate tokens directly → inflate price → borrow more
```

### Grep Patterns
```bash
grep -rn "latestRoundData()" contracts/ -A5
# Is updatedAt captured? Is block.timestamp - updatedAt <= MAX checked?

grep -rn "sequencer\|SEQUENCER\|ArbitrumSequencer" contracts/
# Present on L2? If not → bug

grep -rn "slot0\b\|getReserves()" contracts/
# Any pricing logic using these = flash loan manipulable

grep -rn "latestAnswer()" contracts/
# Deprecated → should use latestRoundData()
```

### Oracle Checklist
```
□ Chainlink: updatedAt staleness check present?
□ Chainlink: price > 0 check present?
□ Chainlink: on L2? Sequencer uptime check present?
□ Chainlink: using deprecated latestAnswer()?
□ Pyth: confidence subtracted from collateral valuation?
□ Pyth: per-asset confidence threshold or global?
□ Uniswap V2: using getReserves() for pricing? → needs TWAP
□ Uniswap V3: using slot0() for pricing? → needs TWAP
□ Protocol: using balanceOf(this) for pricing? → needs internal tracking
□ TWAP: window >= 30 minutes?
□ Circuit breaker if price moves >X% in single block?
```

### Kill Signals
- Protocol has no lending/borrowing (yield-only protocols like simple staking vaults can't be oracle-drained)
- DEX swap is operational only (not used for security-critical collateral valuation)
- All AMM price reads use TWAP with >= 30 minute window
- Price has both staleness AND validity (> 0) checks

---

## 6. ERC4626 VAULT BUGS

> Found repeatedly in 2024-2025: Belong, ResupplyFi, Napier, Astaria, Smilee Finance, FlatMoney

### What It Is

ERC4626 = tokenized vault standard. Users deposit assets, get shares. `1 share = totalAssets / totalShares`. The edge cases kill protocols.

### Bug 1: First Depositor Inflation Attack

```
1. Attacker deposits 1 wei → gets 1 share
2. Attacker DONATES 999,999 USDC directly to vault (not via deposit)
   → totalAssets = 1M, totalSupply = 1 share → 1 share = 1M USDC
3. Victim deposits 999,999 USDC
   → shares = (999,999 * 1) / 1,000,000 = 0 shares (rounds down)
   → Victim gets 0 shares, can't withdraw
4. Attacker redeems 1 share → receives ~2M USDC
```

```solidity
// VULNERABLE (no virtual offset):
function convertToShares(uint256 assets) public view returns (uint256) {
    uint256 supply = totalSupply();
    return supply == 0 ? assets : (assets * supply) / totalAssets();
}

// FIX (OpenZeppelin virtual offset):
return assets.mulDiv(
    totalSupply() + 10 ** _decimalsOffset(),  // virtual shares
    totalAssets() + 1,                          // +1 virtual asset
    rounding
);
```

### Bug 2: Share Transfer Missing Stake/Lock Record Migration

```solidity
// Custom ERC20 with lock period tracking:
mapping(address => Stake[]) public stakes;

function _update(address from, address to, uint256 value) internal override {
    super._update(from, to, value);  // just moves balances
    // MISSING: migrate stakes from 'from' to 'to'
    // Bob has shares but no stake records → can't withdraw → permanent freeze
}
```

### Bug 3: Rounding Direction Attacks

```solidity
// If protocol rounds consistently in user's favor:
// Swap 1 wei → get back 1 wei (should be 0.5 wei rounded down)
// Repeat 1M times → drain pool

// RULE (ERC4626): always round in the vault's favour —
// deposit: shares DOWN; mint: assets UP; withdraw: shares UP; redeem: assets DOWN
// If rounding consistently favors user → drainable via tiny swaps
```

### Bug 4: Donation Attack via balanceOf

```solidity
// VULNERABLE: price derived from raw balance
function totalAssets() public view override returns (uint256) {
    return underlying.balanceOf(address(this));  // manipulable via direct transfer
}

// SAFE: track internally
uint256 private _trackedBalance;
function totalAssets() public view override returns (uint256) {
    return _trackedBalance;
}
```

### Grep Patterns
```bash
# First depositor check
grep -rn "convertToShares\|_convertToShares\|previewDeposit" contracts/ -A5
# Is denominator: totalAssets() + 1?
# Is numerator: totalSupply() + 10**decimalsOffset()?

# Transfer without stake migration
grep -rn "_update\b\|function _transfer\b" contracts/ -A10
# Does _update migrate stakes/locks/rewards when from != 0 AND to != 0?

# Donation attack
grep -rn "totalAssets\(\)" contracts/ -A3
# Does it use balanceOf(address(this)) directly?

# Rounding direction
grep -rn "/ totalAssets\|/ totalSupply\|/ reserves" contracts/
```

### Vault Checklist
```
□ First depositor: does convertToShares use +1 virtual offset?
□ Is there a "dead shares" mechanism or minimum deposit?
□ Transfer: does _update migrate stake/lock/reward records?
   (OR: are transfers disabled entirely?)
□ totalAssets(): tracked internally or raw balanceOf?
□ Rounding: consistent direction (always favor protocol)?
□ Does mint() call the same internal logic as deposit()?
□ Does redeem() call the same internal logic as withdraw()?
```

### Kill Signals
- OpenZeppelin ERC4626 v4.9+ with `_decimalsOffset()` override present
- Protocol is NOT ERC4626 — uses simpler 1:1 share model (inflation attack doesn't apply)
- Transfers disabled entirely (TransferLocked pattern) prevents stake migration bug
- `totalAssets()` uses internal tracked balance, not `balanceOf(this)`

---

## 7. REENTRANCY (ALL VARIANTS)

> $300M+ losses since Jan 2024. Penpie $27M, Curve $70M.
> Classic + Cross-function + Read-only + Cross-contract. All 4 must be checked.

### Variant 1: Classic Reentrancy (CEI Violation)

```solidity
// VULNERABLE: state updated AFTER external call
function withdraw(uint256 amount) external {
    require(balances[msg.sender] >= amount);
    (bool success,) = msg.sender.call{value: amount}("");  // attacker's receive() fires
    require(success);
    balances[msg.sender] -= amount;  // runs AFTER attacker's callback → reenter with old balance
}

// CORRECT (Checks-Effects-Interactions):
function withdraw(uint256 amount) external {
    require(balances[msg.sender] >= amount);
    balances[msg.sender] -= amount;  // Effect FIRST
    (bool success,) = msg.sender.call{value: amount}("");  // Interaction last
    require(success);
}
```

### Variant 2: Cross-Function Reentrancy

```solidity
// withdraw() and transfer() share balance state:
function withdraw() external nonReentrant {
    uint256 amount = balances[msg.sender];
    balances[msg.sender] = 0;
    token.safeTransfer(msg.sender, amount);  // triggers ERC777 tokensReceived
    // In tokensReceived: calls transfer() (different function — different nonReentrant mutex?)
}
// KEY: Does nonReentrant block ALL functions or just the current one?
// OpenZeppelin ReentrancyGuard: blocks reentry into ANY nonReentrant function on the contract
// Custom mutex: check if it's per-function or per-contract
```

### Variant 3: Read-Only Reentrancy ($70M Curve)

```solidity
// Contract A (e.g., Curve pool) is mid-state-change when external call fires:
function removeLiquidity() external nonReentrant {
    totalSupply -= lpAmount;  // totalSupply updated
    (bool success,) = msg.sender.call{value: ...}("");  // fires attacker code
    poolBalance -= withdrawn;  // poolBalance updated AFTER the call
}

// In attacker's receive():
// Reads CurvePool.totalSupply (updated) and CurvePool.poolBalance (NOT yet updated)
// Price = poolBalance / totalSupply → artificially inflated
// Borrows against inflated collateral value in a third protocol
```

### Variant 4: Cross-Contract Reentrancy

```
Protocol A calls Protocol B
Protocol B makes external call (to attacker)
Attacker calls Protocol A while B is mid-execution
Protocol A sees consistent own state
But Protocol A's computation depends on Protocol B's state (which is inconsistent)
```

### Grep Patterns
```bash
# Step 1: Find all external calls
grep -rn "\.call(\|\.call{value\|safeTransfer\|safeTransferFrom\|\.transfer(\|\.send(" contracts/

# Step 2: For each — is state updated BEFORE this call?
# Does the function have nonReentrant?

# Step 3: ERC777 tokens with hooks
grep -rn "ERC777\|IERC777\|tokensReceived\|tokensToSend" contracts/

# Step 4: External state read during execution (read-only reentrancy)
grep -rn "ICurve\|IBalancer\|IUniswap\|IPool\b" contracts/ -A3

# External calls in MIDDLE of state updates (state before AND after the call)
grep -rn "\.call{value\|\.call(" contracts/ -B20 -A5
```

### Kill Signals
- All `_processYield` / `_claim` functions follow CEI: state updated before transfer
- Reward token is not ERC777 (no tokensReceived hook)
- `nonReentrant` present on all external-call-containing functions
- `harvest()` / sensitive functions require whitelisted caller (attacker can't trigger)

### Recorded Examples

| Protocol | Loss | Variant |
|----------|------|---------|
| Penpie | $27M | Classic: `batchHarvestMarketRewards()` missing nonReentrant |
| Curve Finance | $70M | Read-only: Vyper compiler bug broke reentrancy guard |
| Siren Protocol | Contest | Cross-function: withdraw() + claimFees() share state |
| Rari Capital | $80M | Cross-contract: Compound fork + ETH callback |
