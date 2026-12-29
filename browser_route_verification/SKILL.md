# Browser Route Verification

## Verify the route per site before you recommend it

- Check each site separately in each candidate browser, such as the VM browser, the cloud browser and the user device browser, and record where the page loads, where it is blank or blocked, and where a captcha or security check appears. Never bundle several sites into one route claim when their blockers differ.

- Identify where the account session actually lives before you promise work can move browsers, including which wallet, email or social login the account is bound to and whether that login exists in the destination browser. A page loading in a browser proves nothing about the session, wallet extension or account points there.

- Check the bindings that can pin work to one browser, such as a wallet extension that only exists on the device, an httpOnly session cookie, a fresh captcha on every submit, or a one account per IP lock, before you call a route transferable. Treat an unverified transfer path as no transfer path.

- Recommend a device once then VM pattern only after you verify the exact handoff for that site, such as the same login signing in on the VM and the VM page loading past its earlier blocker. When that handoff is unverified, present the honest options per site, such as recurring work stays on the device, the user submits what you prepare, or the item parks on the VM.

## Keep the recommendation consistent with the evidence

- Restate the verified blocker for each site whenever you change a route recommendation, and name the new evidence that changed it. Never flip from device to VM, or the reverse, in a way that contradicts what you just told the user without naming that contradiction yourself first.

- Say plainly when a chosen route means the work will park and not advance, instead of agreeing to the route and implying retries will succeed. Offer the working route and the parked route as the real choice.

- Re-verify the route after any change that could move a blocker, such as a browser update, a new IP or a fresh login, and report the result per site instead of assuming the update fixed a captcha or blank page that was really an IP or session binding.

- Stop and re-plan when the browser you are working in disconnects or the task lands in a different browser than planned, because the session and wallet from the first browser do not follow. Verify whose account is signed in there before you connect, log in or submit anything, so work never lands on a separate account by accident.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prepare copy-ready inputs for the user to submit in their own session when the account is bound to their device, instead of forcing the work into a browser where the account does not exist.
