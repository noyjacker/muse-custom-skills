# Form Paste File Link

## Check the form before the link

- Read the destination form and its error message before you send a file or a link for it. Extract the accepted formats, size and dimension limits, and whether the field uploads a file or fetches a URL, because a file that is valid on its own still fails a form whose limits it does not meet.

- Resize, convert or compress the file to those limits before the first send, and keep the full resolution original beside the form sized copy. Say which copy is for the form and which is for later use.

## Verify the link the form will fetch

- Send a direct file URL when the field fetches a URL, never a landing page, preview page or share page. Open the exact URL unauthenticated before you hand it over and confirm it returns the file itself, with the expected type and dimensions for an image.

- Treat an expiring link as unfit when the destination stores the reference rather than copying the file. Use a durable direct link the user approves for that destination, and say plainly when the only link available expires and by when.

- Verify the replacement link the same way after a broken or rejected link, instead of sending a second unverified link. Name what failed in the first link when you can tell, so the user does not retry it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer the form sized file upload and the direct URL together when the form accepts both, so one rejected route does not cost another round trip.
