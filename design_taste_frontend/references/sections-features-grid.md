<!-- Part of `sections-library.md`. Read its "What every recipe assumes" first; read only the recipes you use. -->

# Features: cards and splits

## product-statement

**Job and use.** One plain paragraph on what the product is and what makes it different, then the
product in one wide picture with three facts. Products (never on a place). Never straight after a
hero frame of the same width.

**At 1440.** The statement on `span-8`: an h2 (48px, at most 4 lines), the first sentence in ink,
the rest in `<span class="muted">`. 48px below, `.frame.frame--hero` on `span-12` (page CSS
`aspect-ratio: 2 / 1`) holding the cut-out photograph, centred, at least 64px from every edge; 48px
below, three facts on `span-4`: a 1px hairline, the value at 28px with its unit, a grey line. A
technical product may show the client's render or its object of its own kind instead (`.frame--lit`
with `<div data-print="print-…">`, its `hero` preset large and right of centre, the facts in
`div.frame__text` at the lower left). A product or hardware with no photograph shows a stand-in
photograph of its kind in the frame (`sections.md`, Product; `photos.md`); its product render
(`data-product`, place `stage`, on the page's flat ground, the lit ground on hardware) only when
the brief asks for 3D (`effects-objects.md`, Product renders).

**At 390.** The h2 at 30px; the frame square, facts under it as a list.

**Copy.** Example, Pellum (a desk lamp): "Pellum lights a whole desk without glare. <grey>One dial
dims it and turns it from warm light to daylight.</grey>"; facts "1,100 lm" Brightness, "2,700 to
6,500 K" Colour, "9 W" Power.

**Motion.** A cut-out: none. A technical product's object: its slow turn and its answer to the
pointer (the page's effect), with its own pause button.

**Mistakes.** A slogan; the grey part in a second paragraph; a cut-out in a box or touching the
edge; an object that is not the client's kind of product; facts that are claims.

## features-2x2

**Job and use.** What it does, in one screen: four features of equal weight, each with its own
small working visual (the 2x2: a headline, two lines, an inset panel with a smaller card on it).
When one feature matters more, use the bento.

**At 1440.** `.section-head` with an h2 that runs on in grey. 48px below, `.grid` with four
`article.card.card--row.span-6`, two boxes deep: on a light page `.card--open` (the title and lines
on the page ground, the panel under them), on a dark page the card's box with `.panel.panel--flush`
(x.ai's cards). Each card: the title, two lines in ink (16 to 20 words), then the panel (page CSS
`#<section> .panel { --p-h: 336px }`) holding a `.stage.stage--fade-b` with one pasted fragment:
- `chat` `.at-rise.fit` (`--fit-max: 400px; --ax: max(24px, 50% - 200px)`, `--ay` and `--ay-sm`
  56px): out through the bottom by 24px or more; `search` or `stat` the same with `.to-edge`
  (`stat` with `data-ui-opts='{"fill":true}'`);
- a short stack (`notify` with titles of at most 26 characters, `checklist`, `integrations`)
  `.at-rise.fit` low, `--ay` and `--ay-sm` `calc(100% - 180px)`, its last row cut;
- `toggles` `.at-right.to-edge` (`--ax: 32px; --ay: 56px`), cut by the bottom;
- `window` (`{"compact":true}`) `.at-corner` 24/28 on a flush `.panel--device` whose bar names the
  app and its status;
- a diagram card (`diagrams.md`): `<div class="dg" data-diagram="<preset>">` filling the panel.
Not `calendar` (its month must show whole), `doc` or `code` (wider than the 324px slot at 1024).

**At 1024.** The panels are 372 wide: a `.fit` fragment narrows to 324, the others stay cut.
**At 768 and 390.** One card per row; each fragment at its corner in its own layout.

**Copy.** The h2 at most 12 words with its grey part. Titles: a verb and a concrete object. Lines:
one or two sentences with one concrete detail. No buttons in the cards. Example, Ferrow: "Run your
practice from one app. <grey>Bookings, notes and payments.</grey>"; "Takes online bookings", "Takes
card payments", "Builds treatment plans", "Sends text reminders".

**Visual.** Tech: the card ground, one seed per panel, `data-fx-params='{"drift":0}'`, lit by
system.js; four different fragments or diagrams, real app icons where it names an app. Product or
service: a photograph of each feature fills the panel.

**Motion.** Tech: the first card's fragment or diagram loops (`data-ui-loop`); the others hold still
and play while the pointer rests on their card. Linked cards lift 2px.

**Mistakes.** A card that moves on scroll; panels out of line; a fourth line of text; the kit's
sample text; noun titles ("Peace of mind"); three boxes deep; a widget floating dead centre; a
1-23px strip of ground under a fragment.

## bento

**Job and use.** One main feature large and four small. Software with one lead feature, or a
product with real photographs of its main part and four details.

**At 1440.** `.grid`: row one `article.card.card--row.span-8` and `.span-4`, row two three
`.span-4`. Every card: title, two lines in ink, then the panel, two boxes deep as in features-2x2,
one `--p-h` for the group (336px). Wide card: `window` `.at-corner` (40/48, cut by the right and
bottom, `.stage--fade-br`), or `files` `.at-corner.wide` (`--w: 680px`). Small cards (panel 347 at
1440, a `.fit` slot of 256): one fragment cut by the bottom: one that narrows to 256 centred
`.at-rise.fit` (`chat`, `search` with `.to-edge`, a short stack low); `toggles`
`.at-right.to-edge`; or a wider one (`stat`, `notify`, `cursor`) at its true width `.at-corner`
(`--ax: 24px; --ay: 40px`), cut by the right and bottom. A `voice` call goes where its `meta.json`
says and is then the group's loop.

**At 1024 to 1279.** The wide card across the row, the four small ones two by two.
**At 768 and 390.** One card per row.

**Copy.** Wide card: the main feature as a verb and an object; small ones 2 to 4 words. Example,
Ledgewick (bookkeeping for freelance designers): "Reads every receipt" / "Drop in PDFs or phone
photos. The date, amount and VAT are filled in."; small: "Matches bank payments", "Tracks VAT",
"Sends invoices", "Exports for your accountant".

**Visual.** As features-2x2. A product: photographs in every panel, one look.

**Motion.** Tech: the wide card loops; the four small ones hold still. Never two loops in one bento.

**Mistakes.** Text in different places on different cards; small-card copy over two lines;
`calendar`, `doc` or `code` in a small card; a bento next to another card grid.

## split-text-left

**Job and use.** One thing the product does, in a few sentences and three facts, beside a picture
that shows exactly that. The workhorse for software, products and studios.

**At 1440.** `.grid`, top-aligned: the text on `span-5` (h2; 24px; two or three sentences at 20px;
24px; up to three short facts as plain lines; 24px; one `.link`) and
`.frame.frame--split.span-6.start-7` (5:4, square on a phone) holding a `.stage.stage--fade-br`. The
main piece is cut by the bottom, never floating with ground on all four sides:
- `window` or the client's screenshot `.at-corner.to-edge` at `--ax`/`--ay` 56px, cut by the right
  and bottom; `files` the same with `.wide` (`--w: 680px`);
- a narrower piece (`doc`, `code`, `chat`, `search`, `checklist`) `.at-rise.to-edge`, centred by
  `--w` and 56px down; a short one (`slider`, `toggles`) `.at-rise.fit` 40px down, cut below its
  second row.
One small piece that shows the result (`cursor`, `notify`) only over a `window` or screenshot:
`.at-over` its lower-right edge (`--bx: 24px; --by: -40px`), never over its first rows (Figma's
panel with a small card over the product UI).
A product or service: the frame holds the photograph of the part or the work the text names
(`.frame--photo`, 628x471), never UI.

**At 1024 to 1279.** The frame is 436 to 564 wide: the main piece alone.
**At 768 and 390.** Text first, the frame 48px below, full width.

**Copy.** Heading: the job and its result. Sentences in the order the picture plays. Example,
Clausewise (contract review for small law firms): "Finds risky clauses in contracts"; "Upload a
contract and every clause is checked against your firm's playbook."; link "See how review works";
`doc` rising out of the bottom with "unlimited liability" marked.

**Visual.** Tech: the effect when this frame is the page's `[data-visual]`, else the lit ground
plain. The main piece shows the text step for step; the small one shows what comes out.

**Motion.** Tech: one loop, in the small piece or the main one.

**Mistakes.** Text and frame not top-aligned; a four-line h2; a picture that shows something the
text does not say; a button pair instead of one link; a second split on the other side.

