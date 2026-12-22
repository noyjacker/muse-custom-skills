<!-- Part of `sections-library.md`. Read its "What every recipe assumes" first; read only the recipes you use. -->

# Features: frames and steps

## tabs-tour

**Job and use.** Software only: three to six jobs, one at a time, in a frame that stays still.
Click only, never timed.

**At 1440.** `.grid`, top-aligned: left `span-5`, the `.section-head` (h2, grey line), then
`div.tabs[role=tablist]` with 3 to 6 `button.tab[role=tab]`, each with `aria-controls` naming its
`[role=tabpanel]` (two sentences and a `.link`) and its screen (`aria-controls="tab-1 screen-1"`).
Right, `.frame.frame--split.span-6.start-7` with a `.stage.stage--fade-br`: one slot per tab (all
but the first `hidden`), each placed as split-text-left's main piece (`sections-features-grid.md`), cut by the bottom; every panel
one fixed height, so the frame never resizes. system.js shows a tab's panel and screen together.

**At 390.** The tabs wrap onto rows (never a swipe row); the frame 48px under the active panel.

**Copy.** Tab labels: a verb and an object, 2 or 3 words, one grammar. Example, Ferrow: "Book a
session", "Move an appointment", "Pay by card", "Follow exercises".

**Motion.** The indicator slides on a click (`motion.md`); only the shown screen loops.

**Mistakes.** Tabs built as divs; noun labels; a frame that changes size; the same fragment on two
tabs; tabs on a product, service or place page.

## chapter

**Job and use.** One feature area in depth: a paragraph, a link, a wide frame of the product doing
it, four feature names. Two to four in a row for a platform: a chapter series is the one place
where neighbours share a layout. Usually a two-screen section (`.g2`).

**At 1440.** `.grid`, top-aligned: the h2 on `span-5`, and on `span-6 start-7` a grey paragraph
(about 25 words) with a `.link`. 64px below, `.frame.frame--hero` with a `.stage` (16:7): the area's
main screen (`window`, `code`, `doc` or `files`) `.at-rise.to-edge` 64px down and the one action
(`cursor`, `notify`, `stat`, `search`) `.at-over` its right edge. 48px below, four `div.span-3`: a
feature name and one grey line.

**At 390.** Text first; the square frame keeps the main screen; the four names as a list.

**Copy.** Example, Kestrow (freight booking for haulage firms): "Book loads in one place"; "See
every load your customers send, quote it and book a truck from one screen."; names "Imports orders"
/ "From email or a CSV file".

**Motion.** One loop per chapter; in a series only every other chapter loops. Nothing revealed or
scrubbed by scroll.

**Mistakes.** Fragments half-transparent or tilted; the action covering the main screen's only
readable rows; repeats that change the template.

## app-frame

**Job and use.** The product itself, big, the way Linear, Cursor and Vercel show it: one real app
window across the `.wrap`, the list beside the open item, the app's own chrome. Every software page
has one, in the hero or within the first three sections (in testing: a code-review page whose review
was one small diff card centred on a sage panel scored about 3.5 points under Linear, whose review
band puts the pull-request list beside a full-width diff in one app frame). Never on gaming,
product, service or place.

**The two panes** (kit fragments, rewritten to the client's names; the list is always `window`):

| Product | List pane | Open pane |
|---|---|---|
| Code review | `window`: pull requests | `diff-review` (the comment and Apply in its top 250px) |
| Support, inbox, CRM, agents | `window`: conversations | `chat` (the open thread) |
| Docs, contracts, knowledge | `window`: documents | `doc` (the page with its marked phrase) |
| CI, deploys | `window`: runs | `pipeline-board` (wide: nodes and log) or `terminal-run` |
| Booking, scheduling | `window`: bookings | `calendar` |

The `window`'s rows: `.ui-win__who` the person (author, customer, owner), `.ui-win__sub` the item
and its detail ("Retry settle jobs · +4 −3"), the status chip the product's own states (`data-open`,
`data-work`, `data-done`), sidebar labels one word each. Write 9 or more rows and enough lines in
the open item (24 or more for a diff) that both panes run past the frame's bottom: the frame cuts
them under its fade, never an empty strip of pane under the last row.

**At 1440.** One screen. `.grid`, top-aligned: the h2 on `span-5`, a grey paragraph (about 25
words) with one `.link` on `span-6 start-7`. 48px below, the frame takes the rest of the screen as
`.fill` (about 1280 x 550):

```html
<div class="ui app fill" role="img" aria-label="[what the window shows]" data-ui-pause-host>
  <div class="app__pane app__pane--list"> [window fragment] </div>
  <div class="app__pane app__pane--open" data-ui-loop> [the open item's fragment] </div>
</div>
```

`class="ui"` gives the frame the kit's tokens, and tells the checks it is one drawn window. Page
CSS (the whole recipe):

```css
.app.ui { display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); margin-top: var(--s-7); background: var(--u-bg); border: 1px solid var(--u-border); border-radius: var(--u-r); box-shadow: var(--u-shadow); }
.app > .app__pane { position: relative; min-width: 0; min-height: 0; overflow: hidden; }
.app > .app__pane + .app__pane { border-left: 1px solid var(--u-line); }
.app > .app__pane > .ui-panel { width: 100%; border: 0; border-radius: 0; box-shadow: none; }
.app > .app__pane::after { content: ""; position: absolute; inset: auto 0 0 0; height: 64px; background: linear-gradient(transparent, var(--u-bg)); pointer-events: none; }
@media (min-width: 1024px) and (max-width: 1279px) { .app.ui { grid-template-columns: minmax(0, 4fr) minmax(0, 8fr); } }
@media (max-width: 1023px) {
  .app.ui { grid-template-columns: minmax(0, 1fr); grid-template-rows: auto minmax(0, 1fr); }
  .app > .app__pane--list { max-height: 252px; }
  .app > .app__pane--list::after { display: none; }
  .app .ui-win__side { display: none; }
  .app .ui-win__body { grid-template-columns: minmax(0, 1fr); }
  .app > .app__pane + .app__pane { border-left: 0; border-top: 1px solid var(--u-line); }
}
@media (max-width: 639px) {
  .app.ui { grid-template-rows: minmax(0, 1fr); }
  .app > .app__pane--list { display: none; }
  .app > .app__pane + .app__pane { border-top: 0; }
}
```

The `window` lays itself out for its pane (rows stacked name over item at 1440, columns on a
tablet). The fragments keep their natural height: the pane cuts them, never their own box. One box:
the frame is the window, the panes are its columns, no panel, card or ground behind it (it sits on
the section's ground; on a `dark-band` the kit's dark surface). A second piece over it (`cursor`,
`notify`) only `.at-over` the open pane's lower-right, never over the list.

**At 1024 to 1279.** The list narrows to 4 columns (its sidebar goes); the open item takes 8.
**At 768 to 1023.** The list on top (its bar, column heads and four whole rows, 252px), the open
item under it to the section's foot. **At 390.** The open item alone, its own header as the chrome.

**Copy.** The h2 names what the window shows ("Every pull request, reviewed in one place"); the
paragraph says the steps in the order the window shows them.

**Motion.** One loop: the open item (`data-ui-loop` on its pane: the Apply pressed, the answer
written); the list holds still. Nothing scrolls inside the window.

**Mistakes.** The open item alone on a lit panel (that is a card, not the product); the list and
the item as two boxes side by side with ground between; a pane that ends in empty white; the kit's
sample rows; a fragment stretched to the pane's height (its own overflow then cuts its text).

## steps

**Job and use.** How the product is used, in order, each step's result shown. Only with three real
steps.

**At 1440.** `.section-head`, then `.grid` with three `article.card.card--row.span-4`:
`span.step-num`, the title (a verb and an object, one line), one or two lines in ink, then the
panel, two boxes deep (336px; a service: a photograph of the step fills it), with one fragment
placed as in the bento's small cards (`sections-features-grid.md`). Not `calendar`, `files`, `doc` or `cursor`. No arrows or lines
between the cards.

**At 1024 to 1279.** Two cards, then the third across the row. **At 768 and 390.** One column.

**Copy.** The heading holds the count. Example, Ledgewick: "Set up Ledgewick in 3 steps"; "Upload
your receipts" / "Drop in PDFs or phone photos."; "Check the matches" / "You confirm the few it is
unsure about."

**Motion.** Tech: the first card loops; the others hold still. Never chained or staggered.

**Mistakes.** Arrows or stair-stepped cards; huge display numerals; panels of different heights.

