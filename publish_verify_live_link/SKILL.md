# Publish Verify Live Link

## Check the plan covers the destination before you recommend it

- Verify that a scheduler or connector free plan includes the exact destination network the user wants, such as YouTube, before you recommend it or send a connect link. A free plan that allows two connected accounts can still gate the network itself behind a paid tier.

- Read the plan limits from the provider pricing or connector doc and name the source. Treat a network listed in marketing copy as unproven for the free tier until the plan table says so.

- Check upload quota and rate limits before a batch of uploads, and stop retrying when the provider reports quota exhausted. Name the reset time when the provider gives one instead of spending attempts against a closed quota.

## Set the native disclosure label, not a lookalike

- Check before upload whether the destination requires a native platform disclosure for this content, such as an AI label on a realistic AI video, and whether the upload route you will use can set that native label. Read the connector doc or its publish options for the label field instead of assuming it exists.

- Treat burned in text, a caption line and an account level AI profile label as lookalikes that do not satisfy a per post native label. Never report the label as set from any of those, and never let a live link check stand in for the label check, because a post can be live and still blocked from recommendation for the missing label.

- Surface a route that cannot set the native label before you upload, in the approval preview, with the consequence and the two real routes. Either you upload and the user activates the native label in the app immediately after, or the user uploads in the app and sets the label before sharing. Let the user pick once and reuse that pick for later posts on that network instead of re-asking or sending them back and forth each time.

- Report the native label state separately from the live link in the delivery message. Say verified set only when the platform state shows it, say pending with the exact in app step when the user still has to activate it, and check the post recommendation or eligibility state when the platform exposes it before you call the post fully published.

## Prove the post is live, not only accepted

- Treat a connector or scheduler success response and the link it returns as a claim to verify, never as proof of publication. Third party upload paths can report success for a video that never went live.

- Open the returned public link unauthenticated with `browser.open` and confirm it resolves to the actual post or playable video before you report success. A link that returns not found means the upload failed, whatever the connector said.

- Verify the media source the connector will fetch before the upload. A chat file link or expiring hosted link the connector cannot read produces a false success or a broken post, so move the file to storage the connector can reach first and confirm that reach.

- Report a failed verification in the same message with what the link actually returned, and do not re-upload blindly. Check whether a partial or duplicate post exists first, then retry once the cause is fixed.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Publish one test post to a new destination and verify its live link before sending a batch through the same route.
