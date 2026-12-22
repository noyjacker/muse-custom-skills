# Sections

A page is built from its kind's plan; a deal changes the parts a template would fix. Every id has a
recipe in `sections-library.md`; kind rules `SKILL.md` sections 1 to 3 and `effects-usage.md`;
heights and edges `layout-v4.md`. Long Gaming, Product and Place rules: detail files at the end —
open your kind's before building.

## 1. Plan in screens

Plan before building: line 1 kind, line 2 deal, then per section id, one idea, picture, screens
(1 or 2, content height: `layout-v4.md` section 2) and, on tech, the effect/scene/moment section.

- **Every section shows the real thing:** photograph, portrait, real icons, the client's UI, a
  diagram card or (tech only) the effect. Picture-less only for a price list, FAQ, specs table,
  booking form or a dealt statement moment's section, once each, never neighbours (the short
  no-photograph page is the one exception, section 4). A quote needs a face or merges into the
  section above. The picture takes a real share: half a tile or more, 50/50 in a split, a whole
  screen as a layer. The close is its own picture (photograph, big button or name set wide).
- **One object never carries the page** (testing: a robot arm and a game's salvage rig, six
  sections each, capped at 4 to 4.5). The object whole leads the hero and **at most two more
  sections**; other picture sections take another visual kind from its row, no kind more than
  twice. A new angle, recolour or crop is the object again; a use photograph counts only when its
  setting fills half the frame or more. Name each plan line's kind; three object lines at most.

  | Kind | object whole: hero + 2 | carries the other sections |
  |---|---|---|
  | Software | `app-frame` | UI fragments of its subject, diagram card, real tool icons, type moment, named quote with face, effect or scene |
  | Gaming | key art (none: setting photograph under the game's name) | world, crew at work, trailer frame, screenshot strip, type moment, real platform marks |
  | Tech hardware | product photograph or CAD render (render only if brief asks 3D) | use, parts close up, motion frame, diagram card held still, type moment, trade context photograph |
  | Product | product photograph (render only if brief asks 3D) | use, people with it, parts close-ups, diagram card held still, type moment, context photograph |

- **Client assets get designed slots.** A trailer, key art, in-engine screenshots, CAD renders,
  exploded model or motion video the brief says the client has each gets a finished-now frame at
  the file's final ratio, holding a stand-in photograph (kept live-search frame of the setting or
  the product's kind in use, `photos.md`; kit render still only if 3D asked), named in a comment
  for the client's file — never empty, grey, broken or a missing-file line. Slots
  (`sections-library.md`, client-slots): trailer/motion frame (real `<video>`, stand-in poster,
  play only when playable), screenshot strip (three to five setting photographs), CAD/render
  frame, exploded frame; key art fills the hero stage. Report lists slot, file, stand-in.
- **One idea per section,** one h2, one action at most besides the main one (a pair only in the
  hero, or "compare" beside "buy"). A two-screen section: one list, table or form, or one idea in
  two groups, never two ideas.
- **The main action** reads word for word the same in nav, hero, close (or booking) and phone
  bar, nowhere else as a filled button (a Get directions place keeps it out of the nav, section 4).
- **Merge short blocks:** a quote, logo row, stat row or FAQ under 495px (464 at 390) goes into
  the section above as its last element, 64 to 96px under its content, no heading or ground of its
  own. An FAQ reaching 495px open is its own section.
- **Repeats:** a card layout (2x2, bento, three cards, split card, open tiles) at most twice;
  neighbours never share a layout; software, product and service get a calmer section (quote,
  prices, FAQ) after at most two visual ones, back third calm before the close. Repeat the
  scaffold (head, padding, ground logic).
- **Proof as small exact objects,** from the brief only: named quote with face, footnoted figure,
  press lines, rating line, real customer logos with permission. No big stat rows, filler strips,
  check-icon lists or logo wall.
- **Two boxes deep at most:** card and picture panel, or panel and UI. A card whose panel holds
  UI drops its box (`.card--open`) or runs the panel flush (`.panel--flush`).
- **One page, real links:** nav words, buttons and footer links to an `#id` on the page, logo to
  `#top`. Main action to the booking/order id, `#visit` for Get directions, or a `mailto:` on
  `.example` when no form or booking system exists (`copy.md`). Never `#contact` outside the
  footer (`footer.closing` carries it; the checker WARNs). Privacy, Terms and Imprint are small
  pages you write (Imprint only with the company's own details) or left out. Never `/contact`,
  `/[page]` or a bare `#`.
- **At 390** keep the desktop's grounds, photographs and order, photograph after its text.
- **At 768 and 820** (tablet upright) replan: stacked content within its screens (832px/screen at
  768x1024), else two screens or less that stacks; first screen ends on a whole picture or clear
  bleed (`layout-v4.md` sections 2 and 3). Note differing counts ("2 at 768").

## 2. The deal

Deal the parts a template fixes from your kind's lists, never by taste:

```bash
node -e "for(const l of process.argv.slice(1)){const o=l.split('|');console.log(o[Math.floor(Math.random()*o.length)])}" "<nav>" "<footer>" "<close>" "<rhythm>" "<buttons>" "wordmark|initial|arc|ring|stack|dots"
```

Hero from `assets/layout/deal.mjs`, pairing from `start.mjs` (`layout-v4.md`), never this line; a
place takes the place hero. Results on plan line 2 and the `<body>`-top comment; build exactly
those. Re-deal one part only if its recipe's "use" does not fit. With no photograph, re-deal
these without them, never drawn: `nav-cards` (or any photograph-card nav panel) to `nav-split`
with no panel or `nav-centre`; `close-photo` to the head row of `close-word` without the name (h2
and one line left, main button right, on the `.wrap` lines); `media-band` to `space` (a game
without art keeps it: the setting photograph is the layer); a place hero to `statement` on
`.ground-brand`. Write the change and reason on plan line 2.

- **Nav** (one fixed, opaque bar on the `.wrap`; `system.md`): `nav-mega` (link columns, one
  picture card), `nav-cards` (three or four picture cards), `nav-centre`, `nav-split` (words
  left, name middle). `nav--tone`: inverse ground, tech only.
- **Footer** (`footer.closing` row 2): `footer-columns`, `footer-dark`, `footer-statement` (lit
  ground, tech only), `footer-visit` (place or service with a door).
- **Close** (row 1): `close-type` (h2, line, big button across the `.wrap`), `close-photo` (head
  row, then the client's photograph down to the links), `close-word` (h2 and button, then the
  name across the `.wrap`).
- **Rhythm:** `dark-band` (one `.ground-inverse` section, middle or later, strongest visual),
  `media-band` (one full-width photograph layer mid-page, never a place), `surface-pairs` (one
  `.ground-surface` band, one or two sections), `space` (one ground, space only), `brand-band`
  (product: brand colour `.ground-brand`, second half). No hairline rhythm.
- **Buttons** on `<html data-buttons>`: `solid`, `pill`, `tonal`, `arrow`, `block`.
- **Mark** beside the name in nav and footer (`system.md`); a client's own logo replaces it.

## 3. The plans

Optional parts in brackets; list order is page order: say what it does, show it, prove it, let
people explore. Tabs only on software, click only.

**Software** (and AI, developer tools, fintech). nav, hero, [logo-row docked in hero], **app-frame**
(list beside open item, one app window across the `.wrap`, section 2 or 3), two or three feature
sections in different layouts (features-2x2, bento, split-text-left, tabs-tour, chapter, steps),
[integrations as `fanin-warehouse`/`hub-tools` diagram; integrations-grid only for 9+ tools the
brief lists], [quote-stat or customer-proof-row; neither, the calm section is pricing or FAQ],
[pricing-three, pricing-two or comparison-table], faq, footer.closing. Pictures: client's screens
as live HTML, else `assets/ui` fragments rewritten to its names, each the product's own subject
(`cards.md`: a code-review tool shows a red and green diff with Accept); diagram cards; real tool
icons. Effect, moments and scene as `effects-usage.md` deals them.
Nav `nav-mega|nav-cards|nav-centre` · footer `footer-dark|footer-statement|footer-columns` ·
close `close-type|close-word` · rhythm `dark-band|surface-pairs|space` · buttons
`solid|pill|tonal|arrow`.
Never: stock people at screens; an object render for the product; product only as small fragments
centred on coloured panels (testing: about 3.5 under Linear).

**Gaming** (game or studio launching one; page type software, site-kind gaming). nav, hero (game
named), [trailer frame], world (one or two sections, full bleed), what you do (screenshot strip,
three to five open cards, one verb each with its capture), [a game system as diagram card:
matchmaking, saves, stores], platforms and editions (real store/platform icons, prices from),
[press or quote from brief], [faq], footer.closing with the main action (Add to Steam wishlist,
Pre-order). Hero names the game, carries the brief's launch date or status, never an invented
date; key art fills hero and world full bleed; world and crew carry the page, not the hero object
(section 1). No art files: type-led hero over a setting photograph, never an effect or random
object; trailer poster and screenshot strip are client slots holding setting frames. Real Steam,
PlayStation and Epic marks; Xbox and Nintendo in type, never drawn. Full rules and deal flags:
Gaming detail file.
Nav `nav-mega|nav-centre|nav-cards` · footer `footer-dark|footer-statement` · close
`close-word|close-type` · rhythm `dark-band|media-band|space` · buttons `solid|pill|block`.
Never: unnamed hero; abstract effect, pattern or `statement` for key art; `assets/ui` fragments,
dashboard, SaaS widgets; toy object, drawn SVG or empty panel for the world; stock players.

**Product.** nav, hero, range or line-up within three sections, two or three feature sections
(one benefit, own composition each), specs (`rows--spec` or comparison-table), proof (review or
press from brief), [visit-map showroom], [faq, five at most], footer.closing with newsletter.
Every main section shows the product's world, two or three photographs a screen; product whole in
three sections at most (section 1), use, parts and people in the rest, a different picture every
section. "From" prices on cards or table, never a plan table or monthly switch, only brief prices
(none: "Price on request" or none, `copy.md`). Photographs first: client's, else stand-ins of the
same kind — no photographs still means shown in photographs, full product page, never hidden.
Technical product (tech) may take the effect, other products none; render only when the brief asks
3D. Seven build rules (big; whole in three at most; every headline promise shown; dealt
compositions, one contrasting ground; swatches swap the picture; no fact twice; buttons step and
press), stand-in and render procedures: Product detail file.
Nav `nav-cards|nav-split|nav-mega` · footer `footer-columns|footer-dark` · close
`close-photo|close-type|close-word` · rhythm `dark-band|brand-band` · buttons
`arrow|solid|block|pill`.
Never: another thing's photograph; app screens it does not have; logo rows; tabs; apologising for
what is missing; product mid-size in a grey panel; whole in over three sections; one view twice;
promise not shown; colour offered, never shown; fact twice.

**Service** (clinics, firms, agencies, studios, trades). nav, hero, services-list (one line, price
from when brief gives one; peek-list when each has its own photograph), work (grid of 3 to 6
project photographs, or photo-pair per case), steps, people-row, proof (brief's quote),
[pricing-two or `rows` price list], [faq], booking-form with address, footer.closing. Pictures:
work, team at work, rooms, one or two a screen; real icons for tools really used.
Nav `nav-mega|nav-split|nav-centre` · footer `footer-visit|footer-dark|footer-columns` · close
`close-type|close-photo` · rhythm `surface-pairs|dark-band|space` · buttons
`solid|tonal|block|arrow`.
Never: product UI the firm does not run; stock handshakes; invented client logos; tabs.

## 4. Place

Cafes, bars, bakeries, restaurants, guesthouses, small hotels, shops, bookshops, florists, bike
shops, local studios (pottery, yoga; creative agency is service; visited maker who teaches/sells
online is a place — door decides, web shop is goods). `<html data-type="place">`,
`<meta name="page-kind" content="place">`, CSS under `html[data-type="place"]`. Real still
photographs, type, flat colour; one ground, one ink, hairlines, one button style. This section
beats recipes on a place. Feel references, never copy: Daunt Books, Prufrock, Bourke Street
Bakery, Gail's, Tartine, Bonanza (still for its film). Open both Place details first.

**Never on a place:** effect, WebGL, canvas, gradient, grain, glass, print, scene, a moment other
than the dealt one (two on a long page) `moments.mjs pick --page place` puts in its own section,
loop, count, UI fragment, diagram; feature/plan cards, tabs, accordions, switches, logo rows,
timelines, fact strips, calendar card, map of a street the brief does not give; rating, review,
figure or quote the brief does not give; words on a photograph, rounded/filtered photograph,
see-through/blurred nav; outline, pale, blurred or rotated display type; SaaS furniture (two-tone
headline, filled-plus-outline pair, dotted rail, carousel); dark section except the one brand band.

### Plan and length

Nav is not a screen; `footer.closing` is one; a 2-screen section counts two. These names mean only
these lengths skill-wide.

- **Full,** 12 to 20 photographs, 2 to 3 a screen, at most 6 screens: hero, visit, offer (a second
  may follow), place, orders or booking when taken (last before footer, in place of the close),
  footer.closing. Over 6 drop the place, never the booking.
- **Compact,** 8 to 12 photographs, 4 or 5 screens: hero, visit, offer, [place], footer.closing.
- **Short,** under 8 usable photographs: 3 screens, 2,700px at most at 1440,
  `<html data-page-mode="short">`.
- **No client photographs (draft path):** `photos.mjs pick --trade <trade> --sections <words>
  --draft-lead --pictures 12`, repeating words until 8+ frames, then live search; hero always a
  photograph when a frame fits — a land-led trade with a named region leads with that landscape
  (`--place "<region as written>"`); `statement` on `.ground-brand` only with no region frame and
  no lead. **Count decides, not trade:** under 8 frames in all is short, 8 to 12 compact, 12+
  full. Stand-ins listed in the report, silent on the page. Full procedure: Place lengths detail.
- **Photographs by section,** distinct: hero 1, visit 1 (0 with map), menu/prices 1, rooms 2 to 6,
  goods 4, place 3 (row) / 1 (story) / wall, orders 2 or 3 or booking 1, close 1. Nav panel
  photographs do not count.

### The deal

Never by taste; hero and splits never dealt; close `close-photo` while a photograph remains (else
section 2 re-deal). In order: nav `nav-split|nav-cards`, footer `footer-visit|footer-columns`,
rhythm `surface-pairs|space|colour-band`, buttons `block|solid|arrow`, mark
`dots|arc|ring|petal|leaf|stack`, offer composition `pair|strip|tall-small`, place composition
`bleed|trio|strip|pair|wall|story` (re-deal while equal to offer's), type moment `address|name`,
rooms `row|side`. Exact command and rhythm meanings: Place lengths detail file.

### Designed variety without effects

Creativity from photographs, arrangement, one type moment — never an effect. Never two sections
round one picture: visit keeps its 6/6 split, others take a composition
(`bleed`, `pair`, `trio`, `strip`, `tall-small`; place also `wall`, `story`), offer and place
different, neighbours never the same; text beside one photograph once besides the visit. One
display-type moment, visible hover on linked photographs, one main action a screen (Get directions
never repeated), list text 16px, one footer credits line. Sizes and CSS: Place detail file.

### The sections (1200 column, x 120 to 1320)

Hero (what, where, one fact; h1 40 characters at most, sub-line 80, one button); visit always
screen 2 (`data-place="visit"`, `id="visit"`, panel and photograph 6/6; address, hours, access
never footer-only); map only with the brief's street; offer (menu/prices as ruled text, rooms, or
goods); place (dealt composition, `wall` or `story`); orders; booking; close (`close-photo`);
footer (`footer-visit`/`footer-columns`); required phone bar; still notice line when needed;
splits 6/6 text left, never mirrored. Numbers at 1440 and 390: Place detail file.

### Order by trade

Hero, visit first, then — cafe: menu, place, goods if sold; bakery: goods, orders, process;
guesthouse: location, rooms, house, booking; shop/bookshop: new in, categories, story, footer
addresses/hours/newsletter; bike shop: visit/workshop, workshop prices, new in, brands, story;
florist: notice line, delivery/visit, bouquets, weddings/events, workshops. Detail: Place file.

### Look

Palette and pairing dealt by trade (`start.mjs deal --page place --trade <trade>`; client's own
colours replace the deal); palette ground and surface, one brand band at most, no other dark
section; one accent; display/text 400/500; hover motion only, and it must show. Commands and
contrast: Place detail file.

### The short page (under 8 photographs)

Three screens, 2,700px at most at 1440: hero, one visit-and-offer section, footer.closing. One or
two photographs: best is hero's, other the section's. None: statement hero on `.ground-brand`,
picture-less section on purpose (section 1's exception), plus a statement section for its moment —
four screens. Moment, nav, re-deals, dropped deal parts, tablet rules: Place lengths detail file.
At 8 photographs compact, at 12 full.

## 5. Visuals

- **UI** (`cards.md`): paste `assets/ui/<name>/fragment.html` into its recipe's slot; rewrite
  names, numbers, subject, logo, and a loop's arriving text in `data-ui-opts` (`meta.json`
  `edit`). A pasted `<img src="assets/ui/icons/x.svg">` is the kit's sample mark; write it as:
  `<img data-icon="<id>" src="assets/icons/<id>.svg" alt="">`, fetched by `icons.mjs scan
  --colour`. Product UI shows its own subject, never a stand-in; `data-ui-load` sample text is
  drafts only. None on gaming.
- **Diagram cards** (`diagrams.md`): how things connect; tech 0 to 2 with pulses, product and
  service one held still, place none.
- **Real icons** (`icons.md`): every named tool, app or file type, own colours; elsewhere only
  tools the client really uses.
- **Shader grounds** (tech only): the one effect and card groups' still grounds
  (`effects-usage.md`).
- **Photographs** (`photos.md`): client's, else `photos.mjs pick`; `<img>` carries `data-source`,
  `data-subject`.

## Detail Files

Open with `muse.read` before building that kind.

- `~/workspace/custom-skills/design_taste_frontend/sections-detail-gaming.md` — Gaming: naming,
  key art, no-art setting photographs, platform marks. Any game/studio page.
- `~/workspace/custom-skills/design_taste_frontend/sections-detail-product.md` — Product: seven
  build rules, stand-ins, render-only-when-asked. Any product/hardware page.
- `~/workspace/custom-skills/design_taste_frontend/sections-detail-place.md` — Place variety,
  compositions, section numbers, order by trade, look. Any place page.
- `~/workspace/custom-skills/design_taste_frontend/sections-detail-place-short.md` — Place
  lengths, draft path, deal/rhythms, short page, tablet rules. Any place page; always under 8
  frames.
