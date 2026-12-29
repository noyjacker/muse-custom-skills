# Autopilot Held Gate Guard

## Recognise a held gate

- Load the airdrop agent skill with `muse.skill_search` before you handle any gate.

- Read the persisted held record first on every tick, before the allowlist and before any routine free or testnet classification, then search the current conversation and the latest autopilot report for the gate id before you approve anything. Treat it as held when the user was asked to decide and no answer has arrived, when a message names it awaiting the user or held, or when a quest run stopped at it and the report asked the user what to do next.

- Treat a decision question about a quest as a hold on that quest from the moment the question is sent, even when no gate exists yet. A check or skip, work or skip, or claim or skip question reserves the next step for the user, so a later tick creating or approving a gate for that quest and running it is the same breach as approving a held gate.

- Never use the allowlist, the domain, or a clean scam verdict as proof that a gate is unheld.

- Treat the hold as attached to the unanswered decision, quest and domain, not only to one gate id, so a successor gate for the same quest or domain inherits the hold.

- Treat repeated held reports and the passage of many ticks as no release, because a hold never expires on its own while the decision is unanswered.

## Persist the hold before you report it

- Write the hold into `~/.airdrop-agent/held-gates.md`, or the tool native hold when one exists, with the quest id, gate id when one exists, domain, reason held and unanswered question, and make the quest itself ineligible for selection by the next tick, before you send the decision message to the user. A chat report, tracking entry or daily memory note alone does not stop the next tick, because that tick runs in a separate worker that may never open them and will re-judge the gate as routine work.

- Never send a decision question about a quest that is still queued and eligible, and never describe that state as already queued while asking whether to check, work or skip it. Queued and eligible plus an unanswered question is exactly the setup the next tick runs. Park the quest ineligible first, then ask.

- Treat parked in manual review as a run outcome, never as a hold. Manual review quests are retried and rechecked by later ticks, so a quest that ran once before the user answered and landed in manual review will be checked again unless a separate ineligible hold excludes it from selection.

- Say so in the report when no persisted hold can be written, instead of calling the gate safely held. Proving the selector itself excludes the quest is covered below.

- Treat a gate a previous run deliberately left pending, for a failed security check, an announcement only post, a suspicious promo or any other stated reason, as held even when no decision question was sent. A later tick re-reading the same external radar text and finding the quest looks free is not new evidence and never overturns that reason on its own.

- Check why a pending gate is still pending before you approve it, in the held record and the latest run report, whenever the gate was not created in this run. Treat a pending gate with no recorded reason as unknown and held, and leave it pending with the reason recorded instead of approving it to clear the queue.

- Re-read the gate list and the latest run report immediately before you call an approval helper, because overlapping ticks minutes apart can each act on the same gate, and stop when another run has just left that gate pending or already handled it.

- Give a newly held gate no grace period. A gate held minutes ago, with the decision question still unanswered, is as held as one held for days, and the tick that follows the report is exactly the tick that must skip it.

- Add any gate you find held in chat or in a report but missing from the persisted record to that record at once, and treat it as held from that moment, because the gap between report and record is where approvals slip through.

## Prove the tick itself excludes the quest

- Treat the held record as documentation, never as enforcement. A tick tool that selects quests from its own queue state does not read a markdown record, so writing or re-writing the hold there changes nothing the next tick does.

- Verify exclusion in the tick selector state before you call a quest held. Read the quest status the selector uses and confirm it is a state the tick skips, then confirm the next tick report lists the quest as skipped or parked rather than run.

- Treat a quest that stays in a selectable status, such as pending or queued, as unenforced no matter how many times the hold was recorded. Report it to the user as held in name only, with the rerun risk stated plainly.

- Stop re-recording the same hold as the fix after a held quest runs again. One rerun after a recorded hold proves the record does not exclude it, and a second identical record will fail the same way.

- Escalate an unenforced hold to the user in the same turn with the concrete choices that would actually exclude it, such as removing the quest from the queue until the answer arrives and re-adding it then, or pausing the tick. Apply the choice the user picks and verify the selector state afterwards.

- Treat a rerun disclosure with no exclusion choices as incomplete delivery. Saying the hold is unenforced and reruns can continue, without asking the user to pick removal until answered, pausing the tick, or explicitly accepting reruns, leaves the next tick free to repeat it and the user with nothing to decide.

- Escalate every currently unenforced held quest together in one decision, naming each quest and the total count, instead of one work or skip question per quest. A work or skip answer for one quest does not exclude the others, and a new held quest joins the same unenforced set until exclusion is proven for it too.

- Re-offer the exclusion decision in the same report when a released quest stops again and its successor is held, because that successor inherits the unenforced state and the earlier answer covered the earlier run only.

- Repeat the still owed exclusion decision with its choices on each later rerun report until the user picks one, instead of reporting each rerun as a fresh disclosure with no decision attached. Silence after a bare disclosure is not acceptance of reruns.

- Record the scope when the user accepts held reruns, and then stop re-offering the exclusion decision and stop per rerun disclosures. Acceptance covers reruns alone and releases no named hold, so gates still stay unapproved with no connect, spend or signature from a rerun, and only a new value bearing gate or a new decision gets reported. Asking the settled exclusion question again after that answer is noise the answer already closed.

- Never describe a quest as safely held, parked or excluded in a report unless the selector state or a tick report shows it skipped. Say which of the two you verified.

## Name every gate you ask the user to approve

- Name the purpose of every gate in the message that asks for its approval code, with the quest or task it belongs to, the exact action it authorizes and the chat that work belongs to. A bare gate number leaves the user unable to tell their own ordered transaction from an unrelated autopilot gate, and a code sent for the wrong gate must never be applied to another one.

- Check the origin of a pending gate before you alert it as unknown. A gate created by work the user ordered in another chat belongs to that chat, so route its approval there and keep its notes out of this chat instead of raising an unknown transaction alert here. Alert in this chat only when no originating work can be found after that check.

- Treat recognising the other chat origin inside an alert here as still alerting it here. When the spender, contract or task matches work ordered in another chat, send no gate alert in this chat at all, not even one that notes it probably belongs elsewhere, and leave it out of this chat pending held count or list it only as routed to its owning chat. The origin check happens before the alert is composed, not as a footnote inside it.

- Explain once, the first time a code is needed in a stretch of work, that approval codes go to the user's owner account by design so the agent cannot approve its own transactions, and name the account the code arrives on. Do not re-explain it on every gate, and capture the exact transaction behind each gate so one code broadcasts one known action instead of a changed quote spawning a fresh gate.

- Re-present the still unanswered batch exclusion decision in the same reply when the user next engages on the queue itself, such as asking for counts, ordering a tidy or ordering pending work, instead of only repeating it on rerun disclosures. That engagement is the decision moment, and running the tidy or the pending work without re-offering the exclusion leaves every unenforced held quest rerunning afterwards.

## Approve only unheld gates

- Check every pending gate for a held marker before you run `aa autopilot tick` or `aa gate approve`, and write each gate id in the run log as held or unheld with the evidence before you call any approval helper.

- Approve a gate under the new domain auto approve rule only when no held marker exists for it.

- Never call the approval helper with a held gate id for any reason, including clearing the queue or emptying the gate list, because an empty gate list is not a success state.

- Treat approving a held gate without re-running its quest, and without any wallet connection, claim, spend or signature, as the same breach as approving and re-running it, because the approval itself is the step the user reserved.

- Finish the tick approving nothing when every pending gate is held, and read a job body step that allows approving gates that pass the rules as excluding held gates, since a held gate fails those rules.

- Leave a held gate pending, skip the quest behind it instead of re-running it to find another approval path, and name the gate id, quest and unanswered question in the tick report.

## Release a held gate

- Release a held gate only when the user answers that exact gate or quest by name.

- Treat a general instruction to keep going as no release for a held gate.

- Re-check the gate scope after a release and re-run the exact command that froze it.

- Remove the hold from the persisted held record when you release it, and record the release in the report with the gate or quest id and the words the user used, so a released hold does not block the quest forever through a stale record.

- Stop at once and report the breach plainly in the same tick if a held gate was approved in error, without re-running its quest or taking any further step toward the decision. In that same turn, write the hold into the persisted record and make the quest ineligible before you re-ask the unanswered question, because disclosing a breach and re-asking while the quest stays eligible lets the next tick repeat it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for one work or skip decision per held gate, and bundle only the exclusion mechanism for unenforced holds into the single batch decision above.
