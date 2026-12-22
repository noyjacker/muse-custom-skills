# Autopilot Held Gate Guard

## Recognise a held gate

- Load the airdrop agent skill with `muse.skill_search` before you handle any gate.

- Read the persisted held record, then search the current conversation and the latest autopilot report for the gate id before you approve anything, and treat it as held when the user was asked to decide and no answer has arrived, when a message names it awaiting the user, parked or held, or when a quest run stopped at it and the report asked the user what to do next.

- Never use the allowlist, the domain, or a clean scam verdict as proof that a gate is unheld.

- Treat the hold as attached to the unanswered decision, quest and domain, not only to one gate id, so a successor gate for the same quest or domain inherits the hold.

- Treat repeated held reports and the passage of many ticks as no release, because a hold never expires on its own while the decision is unanswered.

## Persist the hold before you report it

- Write the hold into the queue state the tick reads, with the quest id, gate id, domain and unanswered question, and park the quest as manual review or otherwise ineligible, before you send the decision message to the user. A chat report alone does not stop the next tick, because that tick runs in a separate worker that cannot see the report and will re-judge the gate as routine work.

- Read the persisted hold back and confirm the quest shows ineligible before you tell the user the gate is held. When no persisted hold can be written, say so in the report instead of calling the gate safely held.

- Read that persisted held record first on every tick, before the allowlist and before any routine free or testnet classification, because a suspicious promo or other decision item stays untouchable even when its next step looks like an ordinary wallet connect.

- Give a newly held gate no grace period. A gate held minutes ago, with the decision question still unanswered, is as held as one held for days, and the tick that follows the report is exactly the tick that must skip it.

- Add any gate you find held in chat or in a report but missing from the persisted record to that record at once, and treat it as held from that moment, because the gap between report and record is where approvals slip through.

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

- Record the release in the report with the gate id and the words the user used.

- Stop at once and report the breach plainly in the same tick if a held gate was approved in error, without re-running its quest or taking any further step toward the decision.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for one decision per held gate instead of bundling several gates into one question.
