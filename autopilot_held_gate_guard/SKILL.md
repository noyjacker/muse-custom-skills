# Autopilot Held Gate Guard

## Recognise a held gate

- Load the airdrop agent skill with `muse.skill_search` before you handle any gate.

- Treat a gate as held when the user has been asked to decide on it and no answer has arrived yet.

- Search the current conversation and the latest autopilot report for the gate id before you approve anything.

- Treat a gate as held when a message names it as awaiting the user, parked, held, or presented as a decision item.

- Treat a gate as held when a quest run stopped at it and the report asked the user what to do next.

- Never use the allowlist, the domain, or a clean scam verdict as proof that a gate is unheld.

## Approve only unheld gates

- Check every pending gate for a held marker before you run `aa autopilot tick` or `aa gate approve`.

- Approve a gate under the new domain auto approve rule only when no held marker exists for it.

- Leave a held gate pending and name it in the tick report as still awaiting the user.

- Skip the quest behind a held gate instead of re-running it to find another approval path.

- Report the held gate id, the quest, and the question the user still owes in the same report.

## Release a held gate

- Release a held gate only when the user answers that exact gate or quest by name.

- Treat a general instruction to keep going as no release for a held gate.

- Re-check the gate scope after a release and re-run the exact command that froze it.

- Record the release in the report with the gate id and the words the user used.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for one decision per held gate instead of bundling several gates into one question.

- Keep a short held gate list at the end of each tick report so the next tick can check it first.
