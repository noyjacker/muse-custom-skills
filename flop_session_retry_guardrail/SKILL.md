---
name: flop_session_retry_guardrail
description: FLOP session retry guardrail: cumulative failed-fee cap, verify before each attempt, stop on fee-burning/unknown outcomes, refund reserve and accounting.
---

# FLOP Session Retry Guardrail

## Set the guardrail before any automated retry

- Require a cumulative failed fee cap in FLOP before enabling any monitor, hook or scheduled retry loop. A multiplier range alone is not protection. Record the exact approved terms, escrow and multiplier ranges, cumulative cap, maximum attempts and stop conditions, where the worker reads them on every wake.

- Stop after the first fee burning failure and ask the user to set a cap when no cumulative cap was approved. Never invent a cap, widen a range or restart a stopped monitor without a fresh explicit go ahead naming the new terms.

- Re-verify official faucet and voucher rules from the official endpoint before designing or retuning a cycle and date stamp it, since those rules have changed under a running automation.

- Read existing FLOP session skills first with `muse.skill_search` and follow their offer route, escrow floor and outcome unknown rules. This guardrail adds retry accounting and never overrides a stricter stop rule in them.

## Verify before each attempt

- Check the fee multiplier fresh before every attempt against the approved range. A spike above the maximum means wait or stop, never submit and hope.

- Verify escrow from live signed offers, never directory listing prices, which have been observed far below signed prices. Gate every submit on the on chain miner capacity check that mirrors the runtime reservation logic, never on directory free slots, which lag reservations in both directions.

- Do not shrink escrow to fit a full miner. The reservation rate is fixed by the miner, so a smaller escrow does not fit better and capacity that does not fit means do not submit.

- Recheck capacity, offer nonce, offer expiry, free balance and exact fee in one combined check immediately before broadcast, even when the wake check just passed. Capacity can fill within a few blocks, so a gate block there costs no fee, consumes no cap and is not a failed attempt.

- Keep wake to gate latency inside the capacity fill window with tight polling, parallel checks in one process and pre warmed connections, measured against how fast capacity filled on recent wakes, without skipping the gate.

- Size escrow from the reserve, never the other way round. Reserve open plus timeout refund fees at the highest approved multiplier, cap escrow at the approved maximum, and refuse to open below the escrow minimum plus that reserve, stating the exact floor and waiting instead of opening a tight channel. A reserve covering only the open fee deadlocks the refund if the miner hangs. Price the refund at the fresh multiplier against every refund gate before opening, because enough reserve can still fail a ceiling or escrow fraction gate and lock escrow until the multiplier falls. State that fee, its passing multiplier and the hang lock, and open under a raised gate only with that cost accepted.

- Audit every gate for satisfiability whenever gates are set or a cycle blocks. A fixed floor the balance cannot reach without a settled session can never pass. Report the deadlock with the arithmetic, use a dynamic escrow plus reserve floor inside the approved terms, and present changes beyond them as bounded options.

- Verify the unit of maxDuration and chain block time before sizing it, since a wrong assumption can halve the window and kill a healthy session mid run. Cover planned turns at their per turn timeout plus margin, align SDK defaults, and prefer the shortest sufficient duration because the option filters offers and cannot shorten a channel, so a longer offer means a longer hang lock. State that trade off when a longer window is chosen for more turns. Prefilter usable offers at that duration with minimum escrow at or below target and probe endpoints before escrow, excluding timeouts and server errors while treating an auth response as reachable. Candidates without one are gate blocked at zero fee, never submitted to find out.

- Estimate the worst case fee at the fresh multiplier before submitting and submit only when it fits the remaining cumulative cap. Checking the cap only between attempts lets one attempt overshoot it. Snapshot balance and nonce immediately before submitting, the only reliable way to prove afterwards whether a failed attempt burned a fee.

- Prefer the RPC route that most recently submitted successfully, retest a failing route read only, and keep a route that rejected submissions as suspect until a harmless check proves it healthy. Fall back to the official route when the preferred one fails to connect.

- Price inclusion, not only the base fee, before broadcasting an open. Sample the pending pool size and tip distribution, because a zero tip open with a short era expired unlanded twice in a pool of thousands of tipped transactions and each expiry froze the spend journal. Add an adaptive tip inside the approved total fee gate, counting fee plus tip against that gate and the failed fee cap, with an era long enough for pool congestion. Rebroadcast only the identical signed transaction, same hash and nonce, through a second route on a stated interval, since that cannot double spend. Treat already imported as in pool, never landed, and monitor until finalized inclusion or era expiry.

## Design the work for verified compute and refill headroom

- Treat escrow as a ceiling on voucher, never the voucher itself. Verify the formula first, because voucher has been the smaller of escrow and verified compute times a fixed price, so large escrow with short work earned near zero. Snapshot voucher before and after every settled session and report the exact delta. Never promise a voucher amount for a new design until a settled session has measured it. When failures cluster at a late turn, check the reward formula before retuning turns, since eligibility may depend on verified compute rather than turn count.

- Put real, useful work in the channel when voucher is the goal, with growing context. Prove multi turn work by counting actual model requests in a persistent journal written before broadcast, each turn recorded as it lands. One request with fabricated history is one turn and earned near zero voucher, so never report turns, verified compute or expected voucher from configuration alone. Reconcile a restart from that journal and the on chain channel, never memory.

- Track landed refill with timestamps across the official rolling window and block a new escrow when landed refill plus the refill this escrow would earn on settling would exceed the official cap. Claim refill only when the settled spend basis since the last grant reaches the official minimum and verify it landed by balance change, because a settled cycle once left its refill unclaimed. Small settled sessions accumulate toward that basis, and the cap check uses the formula result for this escrow, never a flat remembered amount.

## Choose a fallback miner by settlement evidence

- Prefer a miner with recent verified cooperative settlement over an unproven miner with more free slots, and wait for the proven miner rather than locking escrow elsewhere. Enforce a proven only scope exactly. The runner rejects any miner outside the named set by name, address and endpoint, even under a waiver or a quiet queue, and a cycle with no proven candidate inside the gates is postponed, never filled with a fallback.

- Broaden the candidate pool only inside the approved scope. Rank ready miners with a signed offer at or below target escrow by proven settlement first and lowest latency, with no directory slot filter. Exclude every miner that has hung or locked escrow, and stop unproven fallback after the first hang lock until the user reauthorizes it with the locked amount stated. An approved broadened pool counts as that reauthorization only for miners not on the hang denylist and only at the minimum escrow first test.

- Warn before using an unproven miner, naming prior hang count, escrow at risk and timeout wait. A general request for other miners is not acceptance of full escrow lock risk, so proceed at full escrow only on explicit acceptance and otherwise cap a first attempt at the approved minimum.

- Treat passing preflight as an exclusion check, never proof a miner will serve. Directory state, signed offers and endpoint probes looked identical for settlers and hangers, so only verified cooperative settlement proves a miner.

- Set a hang deadline before opening and keep the session process and key alive until settlement or that deadline. Killing it destroys the SDK refund loop, the original error and any chance of cooperative settlement. Run it in its own cgroup under a supervisor independent of the launching wake, such as a systemd transient service under PID 1, because setsid and nohup keep the launcher cgroup and repeated searches died by SIGTERM at about the worker cleanup window. Fail closed at zero fee if that supervisor cannot start and never fall back to foreground. Record unit, process identifier and start time, log any signal with time and turn count, and let duplicate wakes check that record and the chain without signalling the session. Give the session a signal handler that records the signal and broadcast state, then exits cleanly with a classified code, leaving any refund to the independent watchdog. Prove survival past the observed kill window with a no transaction test before enabling a cycle, and keep classifying later signals from evidence because supervision alone does not prove every death is prevented.

- Verify the supervised context itself before the first real session. A unit may not inherit egress proxy environment and a credential proxy may reject its cgroup, so test gateway fetch, server time header and chain websocket from inside a throwaway unit and route through a local relay that also runs under its own supervisor with restart on failure when needed. A relay launched by a worker died with that worker on the same cycle as the sessions it served.

- Classify a stale rescue pointer from the prior run before it blocks a new wake. Archive it and clear any false open channel state only after the log shows no channel opened and balance, nonce and reserved amount are unchanged, then treat that run as gate blocked at zero fee rather than a hang that kills the cycle. Without that proof, keep the pointer and stop.

- Capture the original session error before any reconciliation query runs, so a later query error never overwrites the miner failure that explains the hang.

- Record channel identifier, opened block and timeout block as soon as a channel opens. Run an open channel watchdog independent of the session process, since an RPC websocket drop can kill the SDK refund loop. Compare channel age with its maxDuration and timeout block on every wake, and report a channel open past expected completion plus a stated margin with fresh balance, nonce and multiplier before the user asks.

- Enter refund mode from that watchdog instead of waiting silently. Locate the channel on chain when local state lacks it, wait for the timeout block, trigger the timeout refund under the fee gates below and verify it landed.

- Treat a queue ceiling as a hard gate separate from on chain capacity. A quiet queue does not prove capacity fits, a fitting capacity does not waive a saturated queue, and the quietest candidate above the ceiling is still above it.

- Apply a user waiver of one gate to that run only, naming which gate was waived and which still held, restoring it next run and warning that the hang risk it guarded against remains, because a waived run chose a long queue miner and hung with no verified turns.

## Keep one escrow at a time

- Treat anti hang measures as loss limits, never a guarantee a session finishes, and say that when reporting whether anti hang protection is active. Reconcile anti stack state against open channels on chain before enabling or resuming, since local state can be empty while escrow stays locked.

- Start the next cycle only after the previous outcome is settled in balance and anti stack state, with refund or refill verified landed, or the accumulated basis and cap headroom recorded when no refill was due.

- Never treat a hang refund as refill eligibility. Refill is calculated from settled spend since the last grant, so a refunded escrow raises the balance but unlocks no refill until a later session actually settles.

## Keep the timeout refund payable

- Keep the refund reserve unescrowed for the whole channel life. The refund fee is paid up front from free balance, and a profitable refund still gets rejected by the pool when free balance is below the fee. Apply every approved fee gate to a timeout refund. Trigger only when the fee is below escrow, below free balance and inside any approved ceiling, rechecked at the fresh multiplier immediately before submitting.

- Trigger one channel first, verify refund event, balance rise and nonce change, then consider the next. Stop on any error or unknown outcome, and skip a small channel whose fee meets or exceeds its escrow until the multiplier falls.

- Report a refund blocked by free balance as a deadlock with both exits quantified, the multiplier at which the fee fits and the top up needed now, without resubmitting into the same rejection.

- When the user approves a multiplier monitor for a deadlocked refund, poll on a stated interval and trigger only when the exact fee gates pass. The multiplier is only a proxy, and the refund must be verified landed before reporting it or starting any next cycle.

## Retry only proven zero fee transient failures

- Classify every failure by broadcast and fee evidence before retrying. Pre broadcast fetch failures and capacity gate blocks are transient only when balance and nonce prove no fee burned and nothing was submitted. Retry proven zero fee transient failures with bounded backoff inside the same wake, plus a cooldown before the next poll.

- Stop a faucet claim loop early on a low balance response and follow the official wait on a busy response. A few confirmed low balance replies mean wait for the next scheduled check.

- Expire a stale automation lock on a stated time to live shorter than the cycle it guards, releasing it only after proving no channel is open and no submit is in flight.

- Never retry an unknown outcome, an offer nonce used error or any fee burning failure inside the same candidate sequence. Gate blocked candidates at zero fee may move to the next candidate, but the first fee burning failure ends the sequence, counts against the cap and is reported, because continuing after such a failure opened a channel that then hung.

- Treat an SDK spend journal that freezes spending after an unconfirmed open as a hard stop, even when later sessions keep failing locally at zero fee. Do not rerun, refund or clear the journal on inference. Verify every journal channel is absent on finalized chain state, check balance, nonce and reserved amount, archive the journal with a matching hash, and recover only on the user order through the official SDK reconciliation with finalized expiry proof until unresolved entries and reserved amount reach zero. Prove recovery with a broadcast free dry run before resuming the cycle.

## Account for every attempt and stop at the cap

- Reconcile balance and nonce immediately after every attempt and classify it settled, failed with fee burned or failed with no fee from that evidence, never the error name alone. Add every burned fee to a running cumulative total for the retry cycle and compare it with the approved cap before any further attempt. When the next attempt could cross the cap, stop the monitor and report instead of submitting.

- Report each fee burning failure to the user with the exact fee, the new balance, the nonce and the cumulative total against the cap. Report a no fee failure briefly with the error and the unchanged balance and nonce.

- Stop the cycle and wait for the user when fee burning failures repeat or an outcome is unknown. Zero fee gate blocks are waiting, not failures, and switching miners never resets the cap.

- Run any automatic faucet refill only after settlement is verified on chain and only within the official faucet limits. Stop the refill loop at once on a cooldown, a daily cap or a transfer failure response, and never refill to fund further retries after a failed cycle.

## Verify a monitor by its own mechanism

- Check liveness through the mechanism that actually runs the monitor, such as hook or schedule state and its freshest log, since a hook monitor is invisible to a plain process check. Report the freshest observed value and its time. An enabled flag proves configuration, not polling.

## Report waiting and repair repeated failures

- Report intentional waiting on entry and at least twice a day during a long wait, covering gate, refund, refill cap and scheduled waits, with fresh balance, nonce, current and lowest multiplier since the last report, exact trigger and next check. Silence reads as not working.

- Audit recurring failures by count when asked to fix frequent errors. Separate our side from miner, faucet or network causes, fix ours without changing user rules, test without broadcast, and present rule changes as bounded options with exact costs, counts, tests and residual risk.

- Run a self repair loop only inside pre approved terms. Count consecutive real failures, hangs and fee burning submits, while zero fee gate blocks never count and settlement resets the count. At the threshold, audit, repair our side, prove it by dry run or unit test, reset, resume and report, up to the approved cycles per window.

- Keep hard stops outside that loop. An unknown transaction outcome, the cumulative failed fee cap, exhausted repair cycles and repeated miner hangs with no proven fix stop the automation until the user orders a restart, with any open channel refund still pulled under its fee gates. A repair never widens escrow, gates, miner scope or spend beyond the approved terms.

- Adopt a conditional gate loosening as automatic repair only when its proof session settles. A hang or process restart before settling proves nothing, so keep the prior gates. A gate change ordered while a session runs applies from the next session, with the in flight session reported under its original terms.

- Treat a pause or stop order as freezing new escrow while refund watching continues under its fee gates. A refund landing does not resume the automation, and a single trial session the user names authorizes that one session only, with its gate waivers stated, after which the pause resumes until a fresh order.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Run one watched attempt instead of a loop when capacity looks saturated. One observed failure with exact fee accounting beats several unattended ones.

- Wait for the multiplier to fall and capacity to free up, then ask for a fresh cycle with its own cap.

## References

- `references/operations.md` holds pasted spec adoption, official claim and alternative route checks, CLI and SDK upgrade, coexisting automation and switch off verification, dashboard freshness, and threshold retuning. Open it with `muse.read` before any of those tasks.
