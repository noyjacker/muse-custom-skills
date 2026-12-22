Interactive live variant mode: select elements in the browser, pick a design action, and get AI-generated HTML+CSS variants hot-swapped via the dev server's HMR.

## Prerequisites

A running dev server with HMR (Vite, Next.js, Bun, etc.), OR a static HTML file open in the browser. If the dev server's default port is busy, the app is very likely ALREADY running; probe the default URL before spawning a second server.

Live editing requires a local checkout; injection into deployed production sites (including HTTPS) is unsupported. For production inspection, use `.agent/skills/impeccable/scripts/impeccable detect <url>` or the browser extension, not the live helper. Do not disable browser security or weaken production CSP to enable live mode.

## The contract (read once)

Execute in order. No step skipped, no step reordered. Every tool output may carry an `_instructions` field: it is the authoritative next step for that exact situation, with real ids and paths substituted; when it conflicts with your recollection of this document, `_instructions` wins. One exception: a printed `live-wrap` with an empty `--element-id` and an empty `--classes` follows the bare-element rule in the wrap detail instead (drop both, pass `--query`).

1. Boot: `impeccable live --allow-missing-context --dev-url --auto-config` (always all three flags). If the request names or implies a file, route, or app inside a monorepo, infer the concrete path and add `--target <path>`; then run the rest of the session from the returned `projectRoot`. The boot resolves the app root from dev-server config files and persists it in `.impeccable/live/roots.json`; every helper re-anchors to that manifest at startup (a wrong cwd cannot fork session state), PRODUCT.md / DESIGN.md are discovered upward to the git root, and relative helper args like `--file` resolve against the app root.
2. Open the page: read the page-opening section of [../live-start-detail.md](../live-start-detail.md) — `devUrl` is a dev-server origin (append the named route or the path serving the target `pageFiles` entry; bare `devUrl` is root only), `pageUrls` are ready `file://` URLs, `devCommand` is started only after checking nothing is already running, and `serverPort` is the helper, never the app. Always tell the user the URL in one line (plus, on a project's first Live session, the first move: click anything, say what to change, press Go).
3. Poll with the default long timeout (600000 ms); run `impeccable live-poll` again immediately after every event or `--reply`. Never pass a short `--timeout=`. The global bar's **Impeccable mark** dims with a pulsing amber dot when nothing is polling `/poll`; restart `impeccable live-poll` to reconnect. Harness poll mechanics (Claude Code background, Cursor one-shot background terminal, Codex serviced yielded foreground, others one-shot foreground; atomic single-edit delivery; `--stream` rules) are in [../live-start-detail.md](../live-start-detail.md) — apply your harness's rule before the first poll.
4. On `generate`: reuse `event.scaffold` when present; read the screenshot if present; load the action's reference; deliver variants; `--reply done`; poll again. Generate in this thread: you already hold the project's tokens and layout. The overlay preview IS the verification channel; do not screenshot, re-render, or QA variants between generate and accept. Apply craft-floor's contrast, spacing, and type floors by construction as you write; full verification runs once at accept on the chosen variant.
5. On `steer`: read the message and `pageUrl`; do the work; `--reply steer_done`; poll again. No pickup ack.
6. On `accept` / `discard`: the poll script runs `impeccable live-accept`, acknowledges delivery, and prints `_completionAck`. Plain accepts/discards are terminal immediately; carbonize accepts stay recoverable until `impeccable live-complete --id EVENT_ID` runs. Finish that cleanup before polling again (see Accept below).
7. If interrupted, run `impeccable live-status` or `impeccable live-resume` before guessing (recovery detail in [../live-start-detail.md](../live-start-detail.md)). The journal under `.impeccable/live/sessions/` is canonical and replays unacknowledged work after a helper restart; the injected `live.js` re-attaches when the page reopens. Fall back to the direct-edit loop only when `live-resume` reports no active session, never because disconnects felt frequent.
8. On `exit`: run the cleanup at the bottom.

Chat is overhead: no recap, tutorial, or pasted PRODUCT/DESIGN bodies; failures get one or two short sentences.

## Poll loop

```
LOOP:  .agent/skills/impeccable/scripts/impeccable live-poll   # default long timeout; no --timeout=; read JSON, dispatch on "type"
  "generate" → Handle Generate; reply done; LOOP
  "steer" → Handle Steer; reply steer_done; LOOP
  "accept" → Handle Accept; complete carbonize cleanup if required; LOOP
  "discard" → Handle Discard; LOOP
  "prefetch" → Handle Prefetch; LOOP
  "manual_edit_apply" → reply done|partial|error with --data; LOOP
  "variant_mount_failed" → Fix the variant files; reply done --file <path>; LOOP
  "timeout" → LOOP        "exit" → break → Cleanup
```

`variant_mount_failed` means the browser could not render what you published (`variant`, module `url`, `error`); the user sees a persistent error card, not variants. Fix the variant files, then `--reply EVENT_ID done --file <manifest or source path>`; the browser retries on its own.

## Start

```bash
.agent/skills/impeccable/scripts/impeccable live --allow-missing-context --dev-url --auto-config
```

Precedence for generation: **DESIGN.md wins on visual decisions; PRODUCT.md wins on durable product and voice decisions; the surface brief wins on this surface's strategy.** The surface brief rides along in the boot output; do not shell out to `impeccable surface-brief` separately. `contextMissing` lists PRODUCT.md or DESIGN.md when absent: Live never waits on init or document — work from the page, and offer `init` or `document` after the session, not before it. When DESIGN.md is missing, identity is **not** absent; extract it from CSS variables, computed styles, and sibling components. Identity preservation is the default; departure requires the user's explicit redesign intent.

Boot fields, `configCreated`, `config_invalid`/`config_missing` repair, `configDrift`, `no_page`, and first-time setup are in [../live-start-detail.md](../live-start-detail.md) (never replace an existing config, never auto-edit on drift).

## Handle `generate`

**Replace mode** (default): `{id, action, freeformPrompt?, count, pageUrl, element, screenshotPath?, comments?, strokes?}`. **Insert mode** (`event.mode === "insert"`): no `action`; requires a non-empty `freeformPrompt` **or** annotations; `placeholder` is a soft size hint — read the Insert section of [../live-generate-detail.md](../live-generate-detail.md) and follow it.

Speed matters: reuse preflight metadata, minimize discovery calls.

### 1. Read the screenshot (if present)

`event.screenshotPath` is sent **only when the user annotated before Go**; it is a PNG of the element with annotations baked in. Read it before planning, with the annotation semantics in [../live-generate-detail.md](../live-generate-detail.md) (comment position binds to the child under it; loop = emphasis, arrow = direction, cross = delete). When absent, do not ask for one or screenshot the page yourself: without annotations a screenshot anchors you on the existing design and fights the three-distinct-directions brief; work from `element.outerHTML`, the computed styles, and the prompt.

### 2. Wrap the element

When `event.scaffold` is present, the helper already found the source and computed the wrapper; treat it as the successful output and skip the command. `event.scaffoldAttempted` with `scaffoldError` means preflight could not finish; run `impeccable live-wrap` with the flag mapping in [../live-generate-detail.md](../live-generate-detail.md) (flags kept separate, `--text` first ~80 chars on every call, bare elements omit id/classes, `element_ambiguous` and generated-file fallbacks handled there).

**On source-preview targets `event.scaffold` carries `sourceWritten: false`.** The helper did NOT write the wrapper; it hands you `scaffold.wrapperBlock` plus the picked element's source range (`replaceStartLine`, `replaceEndLine`, 1-indexed). Write the wrapper **and** all variants in ONE edit: splice your variants into `wrapperBlock` at the "Variants: insert below this line" marker, then replace lines `[replaceStartLine, replaceEndLine]` with the result. A separate scaffold write reloads the framework before your variant write lands and strands the browser at 0/N. (`replaceEndLine < replaceStartLine` means insert mode: insert, remove nothing.) The `svelte-component` path never sets `sourceWritten`; for Svelte/SvelteKit targets read the Svelte section of [../live-generate-detail.md](../live-generate-detail.md) before editing. Wrap refuses non-source files (generated, untracked) — accepting into one is silent data loss; its three `fallback: "agent-driven"` shapes follow the fallback flow in the same detail file.

Use the wrap output's `cssAuthoring` as the source of truth for preview CSS (styleTag, selector strategy, requirements, forbidden patterns); `styleMode` is a detected capability, not a framework guess (`scoped` = `@scope ([data-impeccable-variant="N"])` rules; `astro-global-prefixed` = explicit variant prefixes with the exact returned `styleTag`). Apply no framework-specific exception unless `cssAuthoring` says to.

### 3. Load the action's reference

`event.action` is `impeccable` (freeform): work from SKILL.md's design rules plus [craft-floor.md](craft-floor.md); decide the visitor mode from the surface; do not load a sub-command reference. Freeform is not a pass to skip parameters: follow the budget and freeform bias in section 7. Any other action (`bolder`, `quieter`, `distill`, `polish`, `typeset`, `colorize`, `layout`, `adapt`, `animate`, `delight`, `overdrive`): read `reference/<action>.md` before planning; its MUST params layer on top of the section 7 budget, and its per-action variant axes are in [../live-generate-detail.md](../live-generate-detail.md).

### 4. Plan three variants: identity first, then mode, then axes

Live runs on an existing surface; the brand is already chosen — variation **within identity**, not selection between identities; three off-brand variants the user cannot accept is the worst failure. Before writing, run the four phases in [../live-generate-detail.md](../live-generate-detail.md): **A** extract the one-sentence identity lock (real surface/accent values, font pairing, topology, surface treatment, voice; sources DESIGN.md → CSS variables → computed styles → siblings; never name an aesthetic family, never fabricate an axis); **B** default mode unless the user's current request explicitly asks for a redesign (unsure = default); **C** three variants on three DIFFERENT primary axes (hierarchy, layout topology, typographic system within available faces, color strategy from existing tokens, density, structural decomposition; departure instead derives three concrete real-world-referent directions from PRODUCT.md personality), naming each variant's 2-3 parameter knobs while planning; **D** squint test against the lock (default) or family-then-sentence passes (departure), reworking any drift, shared axis, or shared theme+hue.

### 5. Apply the freeform prompt (if present)

`event.freeformPrompt` is the user's ceiling on direction: all variants honor it while exploring different interpretations within the Phase B mode. Default mode: the prompt narrows the axes, not the identity ("more confident" → one variant amplifies hierarchy, one commits the accent color, one tightens density). Departure mode: the prompt narrows the lanes, not the families ("newspaper front page" → broadsheet vs tabloid vs trade journal, then run the family pass). When the prompt conflicts with a binding brand commitment or DESIGN.md invariant, preserve the invariant unless the user explicitly revokes it.

### 6. Deliver variants

Complete HTML replacement of the original element per variant, not a CSS-only patch. Colocate preview CSS as a `<style>` tag inside the wrapper. **Atomic default:** CSS + all variants + parameter manifests in one edit at `insertLine`.

```html
<!-- Variants: insert below this line -->
<style data-impeccable-css="SESSION_ID">
  /* rules matching cssAuthoring.rulePattern */
</style>
<div data-impeccable-variant="1">
  <!-- variant 1: full element replacement (single top-level element) -->
</div>
<div data-impeccable-variant="2" style="display: none">
  <!-- variant 2 -->
</div>
<div data-impeccable-variant="3" style="display: none">
  <!-- variant 3 -->
</div>
```

Replace the style opening tag with `cssAuthoring.styleTag` when the tool returns a different one, and close it with `cssAuthoring.styleClose` (`</component>` on `.vue`). **Each variant div contains exactly one top-level element**, same tag as the original; loose siblings break outline tracking and accept. First variant visible, all others `display: none`. The browser's MutationObserver accepts atomic or progressive arrival; accepting an arrived variant fences the worker, so later publications are rejected. Scoped-CSS descendant rules (`:scope > .card`, never bare `:scope`) and the JSX/TSX form are in [../live-generate-detail.md](../live-generate-detail.md).

### 7. Parameters (composition-sized, 0-4 per variant)

Each variant can expose **coarse** knobs; the browser docks one control per parameter with zero regeneration cost (knobs drive a CSS variable or data attribute your scoped CSS is authored against). Wire an axis as soon as the user could plausibly mutter "a bit tighter" or "a touch more accent" without wanting a regeneration; micro-margins and one-off nudges are not parameters. Freeform bias: you chose the axes, so expose them; a hero with 0 params is almost always a mistake, and 1 is underweight unless the design is a genuine fixed point.

Budget by the element's VISUAL weight (visual children, not DOM depth): **leaf/tiny** (button, icon, bare heading) **0**; **small** (simple card, labeled input, ≤ ~5 children) **0-1**; **medium** (section, nav cluster, 6-15) **target 2**, 1 if simple; **large** (hero, full region, 16+ or sub-sections) **target 2-3, up to 4** when independent axes are all authored in CSS. **Hard cap: four** per variant; a named action's MUST params are non-negotiable when expressible, within the cap, no duplicate knobs.

Three kinds: `range` (slider; drives `--p-<id>`), `steps` (segmented radio; drives `data-p-<id>`), `toggle` (drives both `--p-<id>: 0|1` and attribute presence). Declare as a `data-impeccable-params` wrapper attribute on the HTML/JSX path, or in `componentDir/params.json` on component-preview paths (never as an attribute there); exact schema, fields, and authoring selectors are in [../live-generate-detail.md](../live-generate-detail.md). Reset on variant switch is a known limitation: each variant starts at its declared defaults. On accept, current values arrive in a `<!-- impeccable-param-values SESSION_ID: {...} -->` comment and carbonize cleanup bakes them.

### 8. Signal done, or abort

```bash
.agent/skills/impeccable/scripts/impeccable live-poll --reply EVENT_ID done --file RELATIVE_PATH
```

`RELATIVE_PATH` is relative to project root; the browser fetches source directly if the dev server lacks HMR. Then poll again immediately.

If wrap or generation fails after the browser flipped to GENERATING, tell the **browser** so its bar resets: `impeccable live-poll --reply EVENT_ID error "Short reason"`. Never use `live-accept --discard` for this (pure file mutator, browser never sees it, bar sticks on dots); `--discard` is only source-side cleanup for a discard the browser itself initiated.

## Handle `accept` / `discard`

The poll script already ran `impeccable live-accept`, acknowledged delivery, and updated the browser DOM. `handled: true, carbonize: false` (or a plain discard with `_completionAck.ok === true`): nothing to do; poll again. Anything else — `carbonize: true`, `_completionAck.ok !== true`, `handled: false` in any mode — read [../live-accept-detail.md](../live-accept-detail.md) and finish its cleanup (carbonize rewrite into permanent form, then `impeccable live-complete --id EVENT_ID`, verifying `phase: "completed"`) before polling again. Do not hand-edit the file on `mode: "error"` except as that file allows.

## Handle `steer`

Event: `{id, message, pageUrl}`: page-level direction from the global bar's Steer control (typed or spoken), no element context, no variant cycling. Read `message`, inspect the page or files as needed, make edits or answer in prose. Reply `.agent/skills/impeccable/scripts/impeccable live-poll --reply EVENT_ID steer_done ["Optional short toast"]`, or on failure `--reply EVENT_ID error "Short reason"`, then poll immediately. No separate pickup reply; the Steer bar unlocks on `steer_done` or `error`.

## Handle `prefetch`

Event: `{pageUrl}`: fired once per route on first selection; the user is likely about to Go on a page you have not read. Resolve the route to its file (root `/` is usually the boot's `pageFile`; multi-page sites often map `/foo` to `public/foo/index.html`; SPAs map everything to one entry), read it, poll again. No `--reply`. If you cannot resolve it confidently, skip and poll.

## Handle `manual_edit_apply`

The user already clicked Apply. Do not ask what to do, discard, or redirect to Go. Read the manual-edit section of [../live-accept-detail.md](../live-accept-detail.md): delegate to the manual-edit applier subagent when available (it must not poll or reply; the parent keeps the poll loop and sends the final reply), apply the batch to source, then reply exactly once with `--reply EVENT_ID done --data '{...}'` (`partial`/`error` with `failed[]` when not every entry applied), then poll again. Never reply without the event id; `--reply done --file ...` is invalid for manual Apply.

## Exit and cleanup

The user stops live mode by saying so in chat, closing the tab (SSE drops; poll returns `exit` after 8s), or the browser's exit button. On `exit`, kill any still-running background poll, then clean up:

```bash
.agent/skills/impeccable/scripts/impeccable live-server stop
```

Stops the helper and runs `impeccable live-inject --remove` to strip the injected script (use `stop --keep-inject` to keep it for a quick restart; `.impeccable/live/config.json` persists as project config). Then search for and remove any leftover `impeccable-variants-start` wrappers and `impeccable-carbonize-start` blocks, stop a dev server this session started (by its own process id), and when the boot's context asked for the detector (`MANUAL_DETECTOR_REQUIRED`), run it once over the files an accept changed.

## Detail Files

- `~/workspace/custom-skills/impeccable/live-start-detail.md` — opening the page, harness poll policy/stream mode, boot fields, config repair/drift/`no_page`, recovery. Open with `muse.read` at session start, on an unclean boot, and on interruption.
- `~/workspace/custom-skills/impeccable/live-generate-detail.md` — insert, annotations, wrap flags, Svelte, fallback, planning phases, per-action axes, scoped/JSX, parameter schema. Open with `muse.read` on every `generate`.
- `~/workspace/custom-skills/impeccable/live-accept-detail.md` — accept modes/errors, carbonize cleanup and `live-complete` gate, discard ack, `manual_edit_apply`. Open with `muse.read` on any non-plain accept/discard and every `manual_edit_apply`.
- `~/workspace/custom-skills/impeccable/reference/live-setup.md` — config schema, framework `files`, injection adapters, drift healing, CSP consent. Open with `muse.read` only on `config_missing`/`config_invalid`, unexplained `configDrift`, or missing `cspChecked`.
