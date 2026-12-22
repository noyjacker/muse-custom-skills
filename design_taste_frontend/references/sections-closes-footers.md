<!-- Part of `sections-library.md`. Read its "What every recipe assumes" first; read only the recipes you use. -->

# Closes

The close is row 1 of `footer.closing` (`layout-v4.md`), on the footer's own ground, never a band of
its own. It asks for the main action once more, word for word.

## close-type

**Job and use.** One big line and one big primary button. Any kind; no picture: the button is the
picture.

**At 1440.** `.closing__cta.close--type`: the h2 (at most eight words, on the left line), an optional
`.t-small.muted` line (the trial terms, the opening hours), then `a.btn.btn--primary.btn--xl`
across the `.wrap` (88px tall, its label in the display face at 32px) on software, 640 wide and 72
tall on product and service (a slab that wide reads blunt on a clinic).

**At 390.** The button full width, 48px tall with an 18px label.

**Copy.** Example, Rotaro: "Plan next week's rota in ten minutes" / "Start free trial" / "Free for
14 days. No card needed."

**Mistakes.** A second button; the big button anywhere else on the page; a ground behind it.

## close-photo

**Job and use.** The close for a place, a product or a service: the main action beside a photograph
of the place or the product in use. Always the close on a place.

**At 1440.** `.closing__cta.close--photo`: a head row (the h2 of at most eight words, one line such
as "Open today 7:30 to 16:00", the main action), then the client's photograph down to the links,
from line to line, never used above, never with words on it. A place: the 1:1 photograph on
`span-5` and the words beside it (`sections.md`, Close).

**At 390.** The words and the full-width button, then the photograph.

**Copy.** Example, Fenn: "Book a Saturday wheel class"; "Three hours, €65, clay and firing
included."; "Book a class".

**Mistakes.** The hero's photograph again; words over the photograph; a band out to the viewport.

## close-word

**Job and use.** The h2 and the button, then the client's name set across the `.wrap` in the display
face. Software, product and service (never on a place's `colour-band`).

**At 1440.** `.closing__cta.close--word`: the h2 and the button on one head row, then the name as
one line from line to line (hand-set size per breakpoint, never scaled by transform).

**At 390.** The head stacked; the name across 342.

**Mistakes.** The name larger than the page can hold at 1024; the name repeated in a footer
wordmark.

# Footers

Row 2 of `footer.closing`: the directory on one ground and the legal row (`system.md`).

## footer-columns

**Job and use.** The quiet footer on the base ground: the company in one plain line, the sitemap,
the legal row. Software, products, services.

**At 1440.** As `starter.html`: the company block on `span-4` (the logo, then `p.footer__lede`, one
line of at most eight words in the display face at 28px), four `.footer__col.span-2` named and
ordered as the nav, each link a section of the page and Contact `#contact`; the newsletter field
(once, "Subscribe") when the page has one; then `.footer__legal`: the brand and year, Privacy, Terms
(an Imprint only when the brief gives the company's own details), the empty `.socials`, the credits
line last.

**At 390.** Columns two-up, the legal row stacked.

**Mistakes.** Columns that differ from the nav; links to pages the build does not have; drawn or
coloured social icons; effects in the footer.

## footer-dark

**Job and use.** Figma's and x.ai's footer: a dark ground, the name set large, the link columns.
Software and product (the one dark band at the end).

**At 1440.** `footer.closing.footer--dark.ground-inverse`: `.grid` with the company block on
`span-4` (the mark and the name at 48px in the display face), four `.footer__col.span-2`, the legal
row. On a dark page system.css keeps it a step darker than the page with a hairline on top.

**At 390.** The name at 30px, columns two-up.

**Mistakes.** A second dark section right above it.

## footer-visit

**Job and use.** A place's or a local firm's footer: where it is, set large, with the way there
and the hours, so a visitor needs nothing else.

**At 1440.** `footer.closing.footer--visit` as `starter.html` (`links-visit`): on `span-7`
`address.footer__address` (street and district on two lines, the district alone when the brief names no street, 32/40 on a place, 48px elsewhere, in the
display face), one line on the way there (the stop, minutes on foot) and `a.link` "Get directions"
(the OpenStreetMap search, `copy.md`; "See the area" with a district only, none with a town only); on
`span-4 start-9` "Opening hours" over `dl.hours` with
`data-tz` (system.js marks today). Then the nav row (the logo, the nav's words, Contact), the legal
row with the credits line last; then on a place the name set wide across the `.wrap` in the display
face at 400, except on `colour-band`. No button.

**At 390.** The address at 24 to 30px, the hours under it, the nav row wrapping.

**Mistakes.** Hours that differ from the visit section; today from the visitor's clock; a map in
the footer; a printed email or phone the brief does not give.

## footer-statement

**Job and use.** The close and the footer as one designed slab on the page's lit ground (sand, sky,
sage or painting): one big line, one full-width button, then the columns (Figma's close and footer).
Tech only.

**At 1440.** `footer.closing.footer--statement`: system.css insets it 8px from the window's sides
and bottom with `--r-lg` corners. The close as close-type's, 96px to the columns, the legal row.

**At 390.** Full bleed, square corners.

**Mistakes.** A second big button; an effect on it.

