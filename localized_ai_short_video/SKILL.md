# Localized AI Short Video

## Price every stage before any credit is spent

- List the current credit balance and the price of every stage end-to-end before recommending a route, covering script generation, chat edits and rewrites, character and asset generation, storyboard, and the final render at the chosen model, resolution and duration.

- Treat an unpriced stage as unknown, never as zero. When a later stage price is unknown and could strand the project after earlier stages are paid for, say so and hold the first deducting tap until that price is known or a route with a known total is chosen.

- Warn that chat edits and script rewrites can deduct credits even though they produce no video, and never suggest replying in a generator chat or approving a rewrite without naming its price first.

- Compare routes by total cost to a finished clip, not by the first step. On a small balance, prefer direct generation on a cheap model over a short-drama pipeline that spends on script, assets and storyboard before the render model is even chosen.

- Show the arithmetic before telling the user to tap any button that deducts credits: balance minus every remaining stage equals the remainder, and the planned duration must fit that remainder. If the render model or its per-second price is not yet chosen, the route is not ready to start.

- Recheck the balance after each deduction and redo the remaining stage arithmetic before the next tap, because a single unexpected charge can make the original duration unaffordable. Stop and shorten or reroute before the next stage when the remainder no longer covers the render estimate.

## Price a reward task against its generate cost

- Compare the credit reward a task pays against the credit cost of the generate it requires before you put that task in a routine or run it, and show both numbers with the net. A task whose reward does not exceed its generate cost gains nothing however the panel labels it, so leave it out of the routine and run it only when the user orders that instance.

- Stop before generating when the cost is not displayed, and treat a similar template or model price as a risk range rather than proof of this cost, because lookalike templates can price far apart. Generate once only on the user's explicit acceptance of that one credit risk, with no subscription, trial or payment step covered by that acceptance.

- Record the actual cost, the reward and the net balance change after that one generate, and carry the measured net into the routine decision instead of retesting the same task each day to rediscover it.

## Write scene prompts that hold together

- Repeat the exact appearance wording in every scene prompt, covering face, hairstyle and each clothing item word for word.

- Add an explicit instruction to keep the same outfits, hairstyles and faces and to not change clothes.

- Chain scenes by using the last frame of the previous clip as the start frame of the next scene when the generator supports it.

- Write dialogue lines in the target language inside the prompt and state that speech is in that language only.

- Keep each scene dialogue to short lines that fit the clip length so the generator does not improvise extra speech.

- Describe natural motion with easing, anticipation and follow through instead of stiff or robotic movement.

## Replace speech in the target language

- Mute the original clip audio completely when you replace its speech with narration in another language.

- Never rely on lowpass filtering or ducking to hide original speech, because voices leak through under the new narration.

- Rebuild ambience such as waves, room tone or street sound from synthesis or a clean source when the muted clip carried it.

- Localize every piece of on-screen text at the same time, including hooks, captions, worded watermarks and outro calls to action.

- Re-render overlays from the source clips instead of painting over old text.

## Verify language and voice before delivery

- Transcribe each generated narration line before mixing and check the detected language and words against the script.

- Transcribe the final mixed audio and confirm no words from the original language remain.

- Treat a correct transcript as proof of words only, never as proof the voice sounds native.

- Search memory with `muse.memory_search` for a voice the user already chose for this language and use that voice when one is recorded.

- Offer short voice samples for the user to pick from when no chosen voice exists or the user says the voice sounds foreign.

- Report the transcript result and the voice used with the delivered video, and state plainly what was muted and rebuilt.

## Verify a repair on the frames before you call it fixed

- Extract frames from the repaired clip at the exact moments the user named, such as a belly, hat, eye or chest defect, and view them with `muse.read` before you report any fix.

- Compare each repaired frame against the same moment in the original clip. Report the defect as fixed only when the frames visibly differ in the way the user asked.

- Name the clip duration and version you inspected in the delivery message, so the user can tell the file you checked from an earlier one with the same title.

- Say plainly that the repair did not change the defect when the frames match the original, and offer the next route instead of delivering the same clip as improved. The user is not the quality check.

- Hold any upload or posting of a repaired clip until the frame check passes, unless the user orders the upload anyway after hearing the result.

- Take a continuity reference frame from the actual first clip of the series and verify it matches that clip opening before you hand it over. A frame from a later or different generation resets face, hair and outfit instead of holding them.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Generate one test scene first and check speech language and appearance before generating the rest of the episode.

- Generate the clip directly from one prompt on a cheap model and add target language dialogue, subtitles and labels afterwards when a staged pipeline would consume the balance before rendering.

- Add target language subtitles timed to the narration so viewers can follow even when a voice accent is imperfect.
