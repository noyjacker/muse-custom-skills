# Section library

The recipe of every section id in `sections.md`. The recipes live in the detail files
listed at the end, grouped by kind; this document holds what every recipe assumes, the
index for picking ids, and the hero notes. Read only the recipes you use. Each gives the
job, the numbers at 1440 and 390, the copy with an example, the visual, the motion and
the mistakes the checker or a reviewer catches. A place page follows `sections.md`
section 4 wherever it differs.

## What every recipe assumes

- **Frame.** `system.css` at 1440: `.wrap` 1280 at x 80 (a place 1200 at x 120), gutter 24, h1 72,
  h2 48; at 390: 342 at x 24. Every section is one or two screens, its h2 first, `--padt` under its
  top (`layout-v4.md`). Never add a number the system lacks; a missing value becomes a token.
- **Splits** are the page's one split pair, text left and the visual right, top-aligned
  (`.grid`, never `.grid--middle` on a split), never mirrored; on a phone text first.
- **Cards.** `cards.md` builds the card, its panel, the ground and the UI on it, and wins over
  anything here except the depth rule: two boxes at most. A card whose panel holds UI is
  `.card--open` (no box: its words on the page ground, the panel under them with four round
  corners) or runs its panel flush (`.panel--flush`); an inset panel holds only a picture. From 640
  to 1023 a card with a panel takes the full row; from 1024 to 1279 span-4 cards with a panel go
  two-up, so a span-4 panel is never under 304px.
- **Grounds in frames (tech).** The page has one effect and one card group's still grounds
  (`effects-usage.md`). Where a recipe says "the card ground", it means that group's dealt id
  with its own seed per panel; "the effect" means the page's one effect, only in the hero or the one
  `[data-visual]` frame. Every other frame takes the lit ground plain (`.frame--lit`), a flat
  `--g-alt` panel, a photograph or a diagram. Product, service and place frames hold photographs on
  flat colour: never a code ground.
- **Fragments** are pasted from `assets/ui/<name>/fragment.html` into their slot and rewritten:
  every name, number, subject, app and logo becomes the client's (`data-ui-load` shows the kit's
  sample text: drafts only). They sit in a `.stage` at their true size (`meta.json` `size`,
  `fluid`), never scaled, at the place the recipe names (else `meta.json`'s `place`). A `.fit` slot
  takes only a fragment whose minimum width fits it (`cards.md`): 324 in a 2x2 card at 1024, 256 in
  a span-4 card. The edge rule (every edge 24px clear, or cut by 24px or more with a fade) holds at
  1440, 1280, 1024 and 768; move `--ax`/`--ay` until it does. On the phone cards.css places each
  fragment 16px in, its top at `--ay-sm` (24px unless set).
- **Motion.** Fragments hold their finished picture; the one loop of a card group, split or wide
  frame carries `data-ui-loop` and its pause button; below the hero two loops are never on one
  screen; nothing moves because the page scrolled. Every timing: `motion.md`. Other kinds: no loops.
- **Classes.** Only the system's, cards.css's and the kit's. Where a recipe needs one more rule it
  says "page CSS"; that only ever sits inside a visual, plus a place's visit panel (`sections.md` section 4).
- **Photographs** lead every main section of a product, place or service page: the client's own,
  else picked with `photos.mjs` (`photos.md`), one look, shown plain, credited in the one footer
  line. No caption, name, price or link line under a bare picture: a sold item's name and price sit
  inside its card's padding.
- **Names** in the examples (Ferrow, Rotaro, Kestrow, Ledgewick, Clausewise, Fenn, Halden...) are
  invented to show the form. Copy how they are written, never the words. Proof, quotes, customers
  and figures come only from the brief (`copy.md`).
- **Logo, buttons, links.** `.nav__logo` holds the client's SVG, else the dealt mark and the name
  (the same in the footer). Buttons take the dealt look from `<html data-buttons>`; the nav's main
  action is `.btn.btn--primary` at the one button height (`system.md` Nav). Nav words, buttons and footer links go to `#ids`, the logo
  to `#top`, Contact to `#contact`; Privacy and Imprint to pages you write, or left out.

## Recipe index

Pick the ids the page plan deals, then open only their detail file (see Detail Files).

**Navigation** (`sections-navigation.md`) — all four share the fixed bar in `system.md`.

- `nav-mega` — product grouped by what the visitor wants, each link explained in one grey line, newest release in one picture card; software with 6 to 12 feature pages, or several product lines.
- `nav-cards` — two to four products, service lines or a place's offer as picture cards with a plain name and one line.
- `nav-centre` — the quietest bar, words in the middle; software and services with four or five plain words.
- `nav-split` — a place, shop, restaurant or studio: name in the middle, three short words left, main action right, one word opening photograph cards of the offer.

**Heroes** — in this document, below the index.

**Proof** (`sections-proof.md`) — only from the brief; without it, leave proof out.

- `logo-row` — real customers' logos docked under the hero; software and product only.
- `quote-stat` — a named customer says what changed, beside one number that backs it up.
- `customer-proof-row` — three named customers, one measured result each.

**Features, cards and splits** (`sections-features-grid.md`)

- `product-statement` — one paragraph on what the product is and what makes it different, then the product in one wide picture with three facts; products, never a place.
- `features-2x2` — four features of equal weight in one screen, each with its own small working visual; when one matters more, use the bento.
- `bento` — one main feature large and four small; software with one lead feature, or a product with photographs of its main part and four details.
- `split-text-left` — one thing the product does, in a few sentences and three facts, beside a picture that shows exactly that.

**Features, frames and steps** (`sections-features-frame.md`)

- `tabs-tour` — software only: three to six jobs, one at a time, in a frame that stays still; click only, never timed.
- `chapter` — one feature area in depth: a paragraph, a link, a wide frame of the product doing it, four feature names; two to four in a row for a platform.
- `app-frame` — the product itself, big: one real app window across the `.wrap`, the list beside the open item; every software page has one, never gaming, product, service or place.
- `steps` — how the product is used, in order, each step's result shown; only with three real steps.

**Photographs, rooms, services and people** (`sections-photos-people.md`)

- `photo-band` — one photograph across the screen as the section's layer, a headline on its calm, dark part; product and service, never a place, one per page.
- `photo-pair` — two photographs side by side, one ratio, one light.
- `line-up` — the models or sizes of a product, picture first, each with a price from.
- `rooms-list` — rooms, cabins or studios to rent (on a place, `sections.md` section 4).
- `services-list` — what a clinic, firm or trade does, each service with one line and a price from, beside one photograph; never a grid of icon cards.
- `peek-list` — a short list beside one photograph that changes to the row under the pointer, the focus or a tap; every row needs its own photograph.
- `people-row` — the people a client will meet, a portrait each; only the real team the brief gives.

**Sections for a kind of content** (`sections-content.md`, `sections-client-slots.md`)

- `integrations-grid` — which tools and file types the product works with, by their real full-colour icons; the big grid only for 9 or more tools the brief lists.
- `calendar-frame` — the dates the product deals with, on the client's real month; tech only, with real dates.
- `timeline-rail` — four dated moments in order on one line, each with a small panel; software and product only, never a place.
- `menu-in-type` — a menu or price list in readable type beside a photograph (on a place, `sections.md` section 4).
- `visit-map` — where the place is, when it opens and how to get there, with the practical facts as rows and the street map.
- `booking-form` — send a booking request, at most six fields; when the client books through a system, its link is the button instead.
- `client-slots` — the client's own trailer, key art, screenshots, CAD renders, exploded model or motion video, each in a frame that reads finished now and takes the client's file later (`sections-client-slots.md`).

**Price and questions** (`sections-pricing-faq.md`)

- `pricing-three` — software: three plans side by side, the middle one recommended, an optional monthly or yearly switch.
- `pricing-two` — a free and a paid plan, or two fixed prices for a service; what both include said once.
- `comparison-table` — plans or models, or the product against how the job is done today, row by row; never sideways scroll on a phone.
- `faq` — the buyer's last questions, 5 to 8, every answer open; no accordion.

**Closes and footers** (`sections-closes-footers.md`) — the close is row 1 of
`footer.closing` on the footer's own ground and asks for the main action once more,
word for word; the footer is row 2.

- `close-type` — one big line and one big primary button, no picture.
- `close-photo` — the main action beside a photograph of the place or the product in use; always the close on a place.
- `close-word` — the h2 and the button, then the client's name set across the `.wrap`; never on a place's `colour-band`.
- `footer-columns` — the quiet footer on the base ground: company line, sitemap as the nav, legal row.
- `footer-dark` — a dark ground, the name set large, the link columns; software and product.
- `footer-visit` — a place's or local firm's footer: the address set large, the way there, the hours.
- `footer-statement` — close and footer as one designed slab on the page's lit ground; tech only.

**Page plans** (`sections-page-plans.md`) — five worked deals, one per kind (software,
product, gaming, place, service), including the no-photographs and no-art variants.
Open when planning a page's order; neighbours never share a layout, splits keep one
side, a calm section follows at most two visual ones, a card layout shows at most twice.

## Heroes

The ten heroes and the place hero, with their numbers at 1440 and 390, are in `layout-v4.md`
section 3; paste the dealt one from `assets/layout/hero-<id>.html` and rewrite its words and
pictures. What the recipes add:

- **Copy** (`copy.md`): the h1 names the category and the buyer or place in 2 to 8 words; the
  sub-line 15 to 30 words on how it works and the main benefit, with one hard fact (a place: 80
  characters with today's hours); the primary as a verb and an object, word for word in the nav, the
  close and the phone bar, and one quieter action (a place: none). Example, Halden Dental (a clinic
  in Malmö): "Dental clinic in central Malmö"; "Check-ups, cleaning and fillings from €95. Book
  online, most visits within a week."; "Book a check-up", "See prices".
- **Pictures** are the work: a photograph of the product in use, the place or the people (product,
  place, service); a phone for an app (a `.device` 280x570 built in page CSS, an 8px bezel, radius
  32, one fragment in its phone layout, `role="img"`); one window for a web app (`.frame--split` with
  `window` `.at-corner.to-edge` 56/56 and `cursor` or `notify` `.at-over` its lower-right edge); a
  technical product's object (`<div data-print="print-…">` on the lit ground, tech only). App
  buttons in text ("Download for iPhone"), never store badges beside the system buttons.
- **Window heroes** (`centred`, `collage`, a split window): the fragments pasted and rewritten to the
  client's names; the main one may loop (tech, with the frame's pause button), the second holds
  still; never more than two pieces, never tilted or scaled, never the kit's sample text, never a
  lone fragment floating in the middle of the frame.
- **The drawing** (`figure.drawing`, `starter.html`): only as a dimension figure beside a
  product's specs, on a page whose photographs already show the product: its side view as one
  inline SVG in true proportions (one unit a millimetre; `viewBox` the product plus 6%; `--ar` its
  width over height), two or three dimension lines (`.dim`) with their figures as
  `span.drawing__dim`. Never the hero, never the product's only picture, never on hardware (a
  technical product shows its photographs or the client's render), never on a page without
  photographs: that page shows stand-in photographs of its kind (`sections.md`, Product; in testing: a drawn SVG
  arm as a robot maker's hero).

## Detail Files

The detail files sit beside this file in `references/`. Open with `muse.read` only the
file holding the recipes the page plan uses; every recipe assumes "What every recipe
assumes" above.

- `sections-navigation.md` — the shared nav bar and `nav-mega`, `nav-cards`, `nav-centre`, `nav-split`. Open when building the nav.
- `sections-proof.md` — `logo-row`, `quote-stat`, `customer-proof-row`. Open when the brief gives real customers, quotes or figures.
- `sections-features-grid.md` — `product-statement`, `features-2x2`, `bento`, `split-text-left`. Open for card-grid and split feature sections.
- `sections-features-frame.md` — `tabs-tour`, `chapter`, `app-frame` (pane pairings and its page CSS), `steps`. Open for framed product tours and step sections.
- `sections-photos-people.md` — `photo-band`, `photo-pair`, `line-up`, `rooms-list`, `services-list`, `peek-list`, `people-row`. Open for photograph, room, service and team sections.
- `sections-content.md` — `integrations-grid`, `calendar-frame`, `timeline-rail`, `menu-in-type`, `visit-map`, `booking-form`. Open for those content sections.
- `sections-client-slots.md` — `client-slots`: the searchable comment, trailer/motion frame, screenshot strip, CAD/render/exploded frame and key art, with their stand-ins. Open when the brief says the client has their own files.
- `sections-pricing-faq.md` — `pricing-three`, `pricing-two`, `comparison-table`, `faq`. Open for price and question sections.
- `sections-closes-footers.md` — `close-type`, `close-photo`, `close-word`, `footer-columns`, `footer-dark`, `footer-visit`, `footer-statement`. Open when building the close and footer.
- `sections-page-plans.md` — five worked page plans (software, product, gaming, place, service) with their dealt choices and section order. Open when planning a page.
