<!-- Part of `sections-library.md`. Read its "What every recipe assumes" first; read only the recipes you use. -->

# Price and questions

## pricing-three

**Job and use.** Software: three plans side by side, the middle one recommended, an optional
monthly or yearly switch.

**At 1440.** `.section-head` on the left line: "Pricing", one grey line, and the switch (two
`role=tab` buttons). 48px below, three `.card.card--plan.span-4`, the middle `.is-featured` with a
"Most popular" `.badge`. Each: the name, who it is for, the `.price` with "/month", a billing line
in both modes, a full-width button (`.btn--primary` only in the middle), 5 to 7 lines of what it
includes. From 1024 each card is a subgrid of its rows so buttons and lines align. Every price
carries `data-monthly` and `data-yearly`.

**At 390.** One column in plan order.

**Copy.** Example, Rotaro: "Priced per restaurant. Try any plan free for 14 days."; Team: "For
restaurants with 15 to 50 staff", €59/month.

**Visual and motion.** No ground; still. On tech the featured plan's border may be lit
(`fx-pricing`, or `data-glow="edge-glow"`: one light round its edge on hover or focus) when that is
the page's one effect.

**Mistakes.** Cards that change height on the switch; a saving that does not match the prices; plans
for something that is no subscription (a product, a place).

## pricing-two

**Job and use.** A free and a paid plan, or two fixed prices for a service; what both include said
once.

**At 1440.** `.grid`: on `span-4` the h2 "Pricing", a grey line, what every plan includes and a
`.link`; on `span-4 start-5` and `span-4 start-9` two `.card.card--plan` (name, who for, price,
button, 5 to 7 lines), the recommended one `.is-featured`.

**At 390.** One column.

**Mistakes.** Buttons at different heights; the every-plan list repeated in the cards.

## comparison-table

**Job and use.** Plans or models, or the product against how the job is done today, row by row.

**At 1440.** `.section-head`, then rows of `.grid` with `role=table` and its roles: the feature on
`span-4`; two options on `span-4 start-5` and `span-4 start-9`, three on `span-2`. A header row on
`--g-main` with each option's name, price and a button (`.btn--primary` only for the recommended).
Group headings in `.t-label`; 48px rows, each closed by a 1px rule; a check with an `.sr-only`
"Included", a grey dash ("Not included") or a short value. Nothing sticky.

**At 390.** Each option as its own block of rows; never sideways scroll.

**Mistakes.** Sideways scroll on the phone; columns off the grid; a sticky header.

## faq

**Job and use.** The buyer's last questions (price, data, cancelling, formats), every answer open.
Merged into the section above under 495px.

**At 1440.** The page's split: on the left the h2 "Questions", a grey line and a `.link` to
`#contact` (a `mailto:` or `tel:` only with an address or number the brief gives); on the right
`.faq` with 5 to 8 `.faq__item`s (the question in `h3`, the answer under it, each closed by a 1px
rule). No accordion: answers are open on load.

**At 390.** One column.

**Copy.** Questions in the buyer's words, at most 60 characters; answers under 50 words, starting
with the answer. Example, Ferrow: "Can I cancel at any time?" "Yes. Cancel in Settings and you are
not billed again."

**Mistakes.** Questions the company wants asked; answers that dodge; closed answers.

