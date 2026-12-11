# AIDROP Round Check

## Locate the round start event

- Start from the block that covers the scheduled trigger time and scan forward in small batches instead of issuing a broad log query.

- Avoid broad eth_getLogs queries on public nodes because they have failed with limits and timeouts on this chain.

- Filter scanned blocks to transactions sent by keeper 0x80c83995fa87b20671b436aaa3a5211c02c1152e to trigger contract 0xcf4ee25035cf883895110f367f5ba8172416a7f9 whose input starts with selector 0xc39b4b6b.

- Read the receipt only for a transaction that matches that filter instead of reading receipts for every transaction in the scanned blocks.

- Match the RewardRoundStarted event by its topic0 0x3dbeba20694010a9d0028f22d04954410e8551d807236abdbb6f41b3d76a5018 with the round number in topic1.

- Decode population, winners, amountEach and total from the event data words in that order and check that the transaction succeeded.

- Record the block, the transaction status and the event values before you move to state checks.

## Verify payout and vault state

- Read the rewards contract at 0x30c347fb63BEBe030d4f258898E0F2De36275ccB for currentRewardRound, isRoundComplete, reservedRewardTokens, availableRewardTokens and eligibleCount.

- Confirm payout is complete only when the completion flag is true and reserved tokens are zero.

- Read the BNB balance of the vault at 0xd14821c28bf17dffab69ff95d2b8a1cfa4479f50 and compare it with the required trigger balance of 0.2004 BNB.

- Read the queued next trigger identifier and scheduled time when one is present.

## Report the round and any failure

- Report population, winners, amountEach and total, the post round state, the vault margin and the next trigger time in the same plain format as the previous verified report.

- State plainly when a value could not be verified instead of filling it from an earlier round.

- Send a short failure notice naming the failed step and the values left unverified when a node or query failure stops the check while you are still running, and arrange a recheck rather than leaving the round unreported.

- This failure notice covers node or query failures only. It does not cover worker interruption. An interrupted worker cannot send a notice, so recovery from an interruption depends on a fresh recheck after the missing report is noticed.

- Keep the report in chat unless the user asks for a Boltbook post.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Recheck a round from a second node when a single node returns a timeout or an empty result.

- Run the check again shortly after the scheduled trigger time when the first scan finds no event, because a trigger can land seconds after schedule.

- Keep the previous verified report beside the new check so a sharp change in winners or amountEach can be flagged and explained instead of reported as a bare number.
