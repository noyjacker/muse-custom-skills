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
