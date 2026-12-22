<!-- Part of `sections-library.md`. Read its "What every recipe assumes" first; read only the recipes you use. -->

# Proof

Proof only from the brief: real customers, quotes, reviews, press and figures (`copy.md`). Without
it, leave proof out; never invent it.

## logo-row

**Job and use.** Real organisations that use the product, docked under the hero's content (software
and product only): only the client's real customers whose logos may be shown.

**At 1440.** The hero's docked row (`layout-v4.md`, at most 96px): `p.t-small.muted` (14px, grey,
on the left line, 24px above the row), then `.logos`, one row from x 80 to 1360: up to six logos
28px tall, each the customer's own SVG in its full colours (rule 7, `icons.md`). Still: no
marquee, light band, fade or tiles; a logo never moves (MO-57).

**At 390.** Hidden, unless the hero still ends by H - 24 - bar; then a 3-column grid.

**Copy.** The line over the row: who uses it, plain ("Clinics using Ferrow").

**Mistakes.** Logos of non-customers or invented wordmarks; a marquee; mono or dimmed marks; a boasting line; a logo
row on a service or place page.

## quote-stat

**Job and use.** A named customer the brief gives says what changed, beside one number that backs
it up. Merged into the section above when it would hold under 495px (`sections.md`).

**At 1440.** As the last block of the section above, or its own `section.section.ground-surface`.
`.grid`: `figure.quote.span-8` and a `div.stat-aside.span-3.start-10`, both from one top line. The
`blockquote` (28px, at most 40 words), then 32px under it `div.person` (a `div`, never a
`figcaption`): a 40px photograph of the person (a quote needs a face) or the company's logo, the
name over role and company. The stat: `p.t-stat` (38 at 1440, 28 at 390) and a grey line of up to eight words.

**At 390.** Quote, person, then the stat, a 1px hairline and 24px above it.

**Copy.** A before and an after, no praise words. Example form: "We used to rebuild the rota every
Sunday night. Now it takes twenty minutes on Friday." / name, role, home / "20 min", "to plan a week
of shifts".

**Visual and motion.** Still. On tech the number may be filled with the effect (`fx-stat`) only when
that is the page's one effect.

**Mistakes.** A quote the brief does not give; a stock or missing portrait; a stat that is a slogan;
a count-up.

## customer-proof-row

**Job and use.** Three named customers from the brief, one measured result each. B2B software,
studios, products sold to businesses.

**At 1440.** `.section-head.section-head--row`: the h2 left, `a.link` "All customer stories" right
on its bottom line. 48px below, three `article.card.span-4`: the customer's logo as an `img` 28px
high, or its name as `p.t-card`; 24px; the story title (one line, at most 7 words); one line;
`a.link` "Read the story"; then `.panel.panel--flush` with `stat` `.at-corner.to-edge` (`--ax: 24px;
--ay: 40px`, `data-ui-opts='{"fill":true}'`) in a `.stage.stage--fade-br`, cut by the right and
bottom, its number and change in view. A service or studio: a photograph of each customer's work
fills the panel instead.

**At 1024 to 1279.** Two cards, then the third across the row. **At 768 and 390.** One column.

**Copy.** Title: who did what. Stat: what was counted (at most 28 characters), whole numbers, the
change chip, "Before x · After y".

**Motion.** Tech: the first card's stat loops; the other two hold still.

**Mistakes.** Customers the brief does not name; a percentage as the count; a carousel; cards turned
into quote cards.

