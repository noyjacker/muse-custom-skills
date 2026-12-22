<!-- Detail for `references/sections.md`. Read that document first (sections 1-2 and the kind summary); references below to sections 1-5 mean it. -->

# Gaming plan in full

**Gaming** (a game, a studio launching its game; page type software, site-kind gaming). nav, hero
(the game, named), [the trailer frame], the world (one or two sections, full bleed), what you do
(the screenshot strip as three to five open cards, one verb each, sail, salvage, rebuild, each
with its capture), [a system of
the game as a diagram card: matchmaking, saves, stores], platforms and editions (the real store and
platform icons, prices from), [press lines or a quote the brief gives], [faq], footer.closing with
the main action (Add to Steam wishlist, Pre-order). In testing, a game page that never named the game
and showed an abstract effect for key art lost 3.5 to 5.5 to one with a launch date, a scene of the
game's world, feature cards and real platform icons. So:
- **The hero names the game:** the h1 is its name and genre ("Northline, a co-op survival game",
  40 characters at most on the `product` stage, 32 on the `photo` hero), or its wordmark (the client's logo file) over an
  h1 naming the genre. The lead or a line under it carries the launch date or status the brief
  gives ("Out 12 March on Steam", "Early access now"); with no date, the status ("Coming to PC"),
  never an invented date.
- **Key art in the hero and the world sections, full bleed:** the client's trailer (a film hero),
  key art and in-engine shots, one grade, as layers or on the column lines. Deal the hero with
  `deal.mjs --type software --kind gaming --has film,photo` when the art is supplied.
- **The world and the crew carry the page, not the hero object** (section 1, One object): the
  hero object whole in the hero and two more sections at most; the world, the crew at their jobs,
  the trailer frame and the screenshot strip carry the rest. Art the brief names gets its slot
  either way (section 1, client slots): a trailer frame, the screenshot strip, key art on the
  stage.
- **No art files** (the brief names art it does not supply, or none): the hero is **type-led over
  a photograph of the game's setting**, never an effect or a random object in its place. Search the
  place its world is set in, in plain words (`photos.mjs search "flooded coastal town at dusk"`, a
  harbour at night, a desert mining town, a city in rain), keep three to five frames of one light
  and grade with nothing readable on them, and deal `deal.mjs --type software --kind gaming --has
  setting`: it prints the `photo` hero, the game's name as the h1 set large in the box (or straight
  on a dark, empty part of the frame, `data-box="none"`), the status line under it. The world
  section takes the widest of the frames full bleed in a `media-band` or `dark-band`, the h2 above
  it; the trailer frame's poster and the screenshot strip are client slots holding the other
  frames (section 1, client slots), each named in a comment for the client's file. One shader
  effect may sit behind the words in a section of its own, never on the photographs. Every frame
  is a stand-in: the report lists each one and the art to replace it. A rendered hero object or
  world (`effects-objects.md`, Product renders) only when the brief asks for 3D or a render.
- **Platforms:** the real Steam, PlayStation and Epic Games marks (`icons.mjs apps --tag gaming`);
  Xbox and Nintendo named in type, never a drawn mark.
