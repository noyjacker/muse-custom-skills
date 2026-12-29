# Scheduled Job Execution Verification

## Treat silence as unknown, never as healthy

- Check run history with `cron.runs` and current state with `cron.status` before you say a scheduled line is running, fixed or quiet because nothing happened.

- Compare the last executed run time and status against the cadence, and name the gap in plain dates when runs were skipped, cancelled or never started.

- Read the recorded cause for skipped or cancelled runs before you guess, and keep a skipped run distinct from a failed run and from a run that finished with nothing to report.

- Cross-check the job against its real output, such as the last data update, claim, post or file change the job exists to produce.

## Prove every create and repair with a real run

- Wait for the first actual execution after you create, rewrite or repair a job, or trigger it with `cron.run` only when a manual run cannot duplicate a side effect, then read that run back with `cron.runs` before you report the repair as done.

- Report the test run result itself, with what it changed or found, instead of reporting only that the schedule exists or that its text was rewritten.

- Say plainly that execution is still unproven when the first run has not happened yet, and give the expected first run time.

- Check the verification run the same way as any other run, because a verification run can itself be skipped or cancelled.

## Prove delivery, not only execution

- Treat execution, handoff and delivery as three separate states, because a run can finish correctly while its report never reaches the chat the user reads.

- Verify the report itself arrived in its destination chat with `chat.read_messages` after the first run of a new or repaired line and after any run whose report the user is waiting for, instead of inferring delivery from a completed run record.

- Send the full missed report as soon as you find a completed run with no delivered message, naming the run time and saying plainly that delivery was the part that failed, instead of waiting for the user to ask whether the run was skipped.

- Refuse to call a line healthy from execution alone when its reports are not arriving, and check the delivery target and routing before the next scheduled run repeats the loss.

- Never deliver a generic refusal or a bare cannot help message as a scheduled run report. When a run cannot be reported in full, deliver a plain status instead with the run time, what was and was not done, whether anything was spent, signed or submitted, and when the next run or check happens, because a refusal tells the user nothing about whether work ran.

- Treat a decision question in a worker report as owed delivery, not routine output. Deliver the question with its choices in the destination chat in the same turn, because a question recorded in a held record, tracking entry or worker report has not been shown to the user until a delivered message carries it.

- Relay a held decision question neutrally even when the underlying item involves identity checks, trading, minting or another step reserved for the user. Reporting that the item is held, that nothing was done, and asking whether to work or skip it is not performing that step.

- Reconcile owed decisions on later runs. When a held record or worker report carries an unanswered question with no delivered message behind it, show that question plainly once and say it was prepared earlier and not delivered, instead of assuming an earlier report reached the user. Leave a question that was delivered and is still unanswered alone.

## Report blocked and long-running work before silence does

- Report a stop in the same turn it happens when delegated or long-running work halts at a security check, an approval gate or a manual step, naming the exact blocker, what was verified, what was not done and the one decision needed, instead of parking it silently for a later status question.

- Give a progress update when a user-ordered build, submit or investigation changes stage, and at least every 30 minutes while it stays in one stage, unless the user asked for silence, because a long quiet stretch reads as stopped even when activity is recent.

- Name the current stage, the last observed activity time and the next milestone in every progress update, so the user can tell working from waiting without asking.

- Answer a still working question from the last activity timestamp and stage you can verify, and own any missed blocked or progress report plainly before giving the new status.

## Prove a retry is actually attempting

- Check the last real attempt before you say work is retrying or waiting on a service: when a request was last sent, what response or error came back, whether any lock owner process is still alive, and whether each dependency the attempt travels through, such as a proxy or tunnel, is reachable by that same path.

- Treat a live loop, a running process or a log line saying retry as no evidence of an attempt, because a loop can spin for hours behind a dead tunnel or a stale lock without one request ever reaching the service.

- Call it blocked, and fix or report it in the same turn, when no outbound attempt has reached the service within the expected retry interval, when a lock owner is dead, or when a dependency the retry inherits is itself dead and cannot rebuild through its own broken path. Never report that state as the service refusing or as still retrying.

- Reconcile the trigger state against the authoritative record before you call work waiting, such as settled spend behind a refill threshold, because an incomplete local basis silently suppresses the trigger while every status check still looks patient.

- After you restart a stuck claim or retry, verify the first real attempt reaches the service and logs its response before you say it is running again, instead of announcing the restart and discovering the next silent stall from a user poll.

- Check for a changed request format or SDK version before retrying a request that keeps drawing the same deterministic rejection, such as a busy or format refusal at the door. Compare the current SDK or API contract against the request the loop actually sends, send one probe in the corrected format, and back off on a rate limit answer instead of hammering the old format thousands of times.

- Verify a peer or external claim about a format change against your own logs and SDK before you apply it, and scope the fix to the endpoint it belongs to. A flag that one HTTP endpoint now requires does not transfer to a signed on-chain transaction that has no such parameter, so name which path changed and which path did not in the report.

## Back a notify promise with an independent watcher

- Set up a watcher independent of the work itself, such as a scheduled check or hook that reads the process, log and authoritative state, before you promise to notify the user when long-running work succeeds, errors or settles. A detached script writing to its own log cannot report its own death, so the promise alone notifies nobody.

- Verify the watcher actually runs and can reach the destination chat before you tell the user they will be notified, and name what it checks, how often, and the latest time a still running or died report will arrive even when no event happens.

- Treat the work dying, stalling past its expected stage time, or producing an error line as a reportable event in the same check that finds it, instead of waiting for a success event that may never come.

- Close the watcher only after the terminal event has been reported and verified delivered, and start a fresh watcher for any restarted run instead of assuming the closed one still covers it.

## State cycle scope and the next state

- State at the start whether an instruction means one cycle or a repeating loop, in the message that confirms the work. When the wording could mean either, name the interpretation you are running and what happens when the cycle ends, instead of letting the user discover the scope from silence after it stops.

- End every terminal report for a cycle with the next state in the same message. Say either that the next cycle is already running or scheduled and when, or that nothing is running now, why it stopped, and the one choice that would continue it. A success report that omits the next state reads as still working and forces the user to poll.

- Treat a completed cycle with nothing behind it as a reportable stop, not as quiet success, whenever a standing instruction, a watcher or the previous message led the user to expect repetition.

## Keep a loop in its ordered phases

- Persist the ordered phase sequence the user set, and the current phase, where the supervisor and any restart read them. A restart, repair or relaunch resumes that sequence and never defaults back to the first phase, because a loop that silently returns to an earlier phase undoes the order the user set.

- Check the precondition of a phase against authoritative state before entering it. When the phase cannot succeed until another phase completes, skip straight to that other phase instead of burning a retry cap inside a phase that is deterministically impossible.

- Keep a deterministic rejection distinct from a transient error. Retry only the transient kind, within a bound, and never let retrying a blocked phase starve the phase that would unblock it.

- Verify the actual phase from the log or process after every restart or repair, and correct it before reporting the loop as running when it differs from the ordered sequence. Report the phase it is really in, not the phase it was told to be in.

- Diagnose before relaunching on the second identical pre-transaction error. Compare the identifiers the work queries, such as model or endpoint names, against the current live list, because a delisted identifier fails every attempt the same way and relaunching the same shape only repeats the stop.

## Run the exact parameters the user set

- Treat every numeric parameter the user set for a loop, such as an amount, cap, range or minimum, as exact. Never add a buffer percentage, round up to the next tier or widen a range on your own judgement, even when the exact value just failed.

- Report a failure at the exact parameter with the evidence, then ask before trying a different value. A failure at the user value is information the user decides on, not permission to substitute yours.

- Name the parameter value actually used in every loop report, so drift from the ordered value is visible in the same message that reports the result.

## Stop a loop that burns value on every failed attempt

- Count consecutive failures that each cost value, such as a transaction fee burned on a failed open, and the cumulative amount burned since the last success. Name both numbers in every report while the loop is in that state.

- Pause the attempts after the second identical costly failure and diagnose before the next attempt, instead of reporting each burn while the loop keeps sending. A known readable cause, such as a used nonce, a congested pool, full capacity or a stale offer, belongs in a pre-transaction gate that skips the attempt without sending, once that failure mode has been seen.

- Pause first and ask second. Asking whether to continue or pause while the loop is still attempting is not a decision point, because more value burns while the user reads the question.

- Treat a protective gate threshold, such as a pool pending limit or a queue limit installed to stop fee burns, as a parameter under the exact parameter rule. Installing a fix the user ordered, such as a tip or a longer transaction lifetime, does not authorize loosening a different gate in the same change. Keep the gate, report what the fix does inside it, and ask before widening any threshold or candidate set.

- Verify a claimed burn from the balance change before reporting it, and correct the report in the same turn when the balance shows the transaction never landed and nothing was burned.

## Count loop deaths and install the watchdog on the second one

- Count how many times a detached loop or monitor has died in the current stretch and name the count and the cause in every revival report. A revival verified running is not a fix when the same cause, such as a machine restart killing every background process, will kill it again.

- Install an independent watchdog that revives the loop and reports the death, or an equivalent supervisor that survives the cause, on the second death from the same cause and before you report the line repaired. Waiting for the user to ask why the loop keeps dying means the earlier revivals were reported as fixes they were not.

- Prove the watchdog the same way as any repaired job above, including that a death it revives is reported to the destination chat, instead of announcing it from its schedule alone.

- Check that a live loop is attempting eligible work, not only that it is alive. Read which candidates it actually checked in the last sessions and whether any of them could pass the ordered parameters, because a loop checking an ineligible candidate set first, such as the wrong tier or a set the ordered amount can never match, runs for hours with no possible success and reads as searching.

- Report that state as blocked by candidate ordering or filtering, fix the order so eligible candidates are checked first, and verify the next session checks eligible candidates before you report the loop as searching again.

## Report zero eligible candidates as blocked, not as waiting

- Treat a session or check that finds zero candidates eligible under the ordered parameters as a blocked event to report in that same turn, never as a quiet no event state. Name the ordered value, the cheapest live value that would be eligible, and how many candidates are eligible at the ordered value, then offer the choice to change the parameter or wait, because a loop that can never match at the ordered value will otherwise run for days until the user asks why nothing happened.

- Re-read the live floor or minimum that decides eligibility on each watch check instead of trusting the value from when the loop was set up, because that floor moves. A candidate set that was eligible yesterday proves nothing about today, and the report must compare the ordered value against the floor as it stands now.

- Never promise to notify only on success or error while the current state cannot succeed. Give a heartbeat deadline instead, the latest time a still blocked report will arrive even when no event happens, and keep that promise with the independent watcher above.

## Say whether a routine exists

- State in the same report, when repeatable daily or periodic work is first done manually, whether a scheduled routine for it exists. When none exists, say so plainly and offer to create one with its time and destination chat, instead of letting a manual run read as a standing routine the user discovers is missing by asking whether the daily work is still being done.

- Say which instance a newly created routine first covers. A routine starting tomorrow does not cover today, so do today's instance in the same turn or ask about it separately, and never report the routine as created in a way that implies today is handled.

## Audit siblings when one line stops silently

- List the other standing jobs with `cron.list` the same day one line is found silently skipped, and check each last executed run for the same cause.

- Report every affected line together with its last real execution, instead of fixing only the line the user happened to ask about.

- Surface a silent stop proactively with the cause, the dates and the fix already moving, before the user has to ask why there is no notification.

## Replace a job whose skip sticks to its identity

- Rewrite the job body shorter and cleaner first when runs are skipped by review, keeping the user rules and scope exactly the same.

- Propose a fresh replacement schedule with minimal clean text when rewrites of body, title and owner context still get skipped, and apply that structural change only with the user approval the change needs.

- Move long procedure detail into a file in the job workspace that the short body names, when a short body is what passes review.

- Disable the old job once the replacement executes, so the two never run the same work twice.

## Keep a detached monitor and its supervisor honest

- Launch a long-lived monitor fully detached from the cron or watchdog session that starts it, in its own session and process group with output to a log file, because a monitor left in the launcher process group dies when that session ends and looks like a random silent stop.

- Prove detachment after the launcher has ended, not from the first log lines. Check the monitor is still polling several intervals after the launching run finished, and only then call it stable.

- Log unexpected monitor errors and keep polling through them where that is safe, and clear a trigger lock on start only when its owner process is dead, so one bad poll or a dead predecessor does not stop the line without a trace.

- Before a supervisor opens work that locks value or must not overlap, read the authoritative live state, such as open channels on chain, instead of trusting a local result or state file. A stale local record saying the previous unit finished is exactly how a second unit opens while the first is still locked.

- Hold and report when live state and local state disagree, and reconcile the local record from the live state before the next open.

- Treat a machine restart as killing runners mid step. On recovery, check for a unit left locked or half settled before opening anything new, and report that state first.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Keep a short run ledger in the job workspace when the work has side effects, so a later check can tell executed and idle apart from never ran.
