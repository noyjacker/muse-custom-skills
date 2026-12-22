# Textures: reference surface painting vs ours, and how to paint ours procedurally

Measured study of the reference's painted surfaces against our pre-HD bridge build, and the
procedural recipe it produced. Private study only; nothing was uploaded, and at study time nothing
in the Remotion project was edited or rendered.

Status: the recipe has since landed in `templates/bridge/{paint,world,build}.ts` (`planksHD` also
in the palace and rail `paint.ts`) and evolved there — ochre `planksHD` fills with 12 px near-black
seams and stronger grain, `cobbleHD` at 2048 px / 8 m, `M.iron` `#3d414c` Phong, a 5-stop sky, LOOK
palettes in `lights.ts`. The templates are the current code; this report is the measured targets and
rationale. The study folder `references/textures/` (crops, data, scripts, side-by-sides, prototype)
is not in the skill tree, so the measurement tables in the detail file are the surviving record.

## Bottom line

The reference paints every surface as a few flat colour fields. Painted lines (board gaps, mortar,
tile joints) are thin, about 3-5 px at 1080p. Sun and shade sit in a narrow, bright, saturated
range, and only big shapes vary in tone. Our pre-HD surfaces missed in five ways:

1. **Too dark.** Deck at L* 50 vs reference L* 72-80. Iron and side beams at L* 3-7, where the
   reference never goes below L* 19.
2. **Too dull.** Sky C* 22-29 vs reference 40-89. Golden sky a grey-mauve at C* 16-19.
3. **Lines too heavy and blurry.** Gaps and mortar 1.5-2.5x wider, 10-90 % edge ramps 4-6 px.
4. **Water texture wrong.** Ripple marks spread evenly at 4-12 % area, forming vertical streaks,
   with no depth gradient.
5. **Flat clouds.** One flat tone vs the reference's three tones with a lavender underside.

The recipe was type-checked (`tsc --strict`), and its water and deck output measured in a CPU
preview against the reference numbers (recipe detail file, 5.6).

## How the numbers were measured

Reference: 91 frames from 14 videos, 99 crops, 30 zoom crops; 79 + 14 surface patches, 40 line
profiles, 11 water regions, 17 sky spans, 11 cloud crops. Ours: the 61 test stills in
`out/bridge/test/` (540x960 JPEG previews, read only). Every pixel number is at 1080x1920
(reference 720p scaled x1.5, ours x2); our edge widths include about 2 px of upscale blur, removed
where magnification is estimated. Hex is sRGB; L*/C* are CIE Lab (D65); "clusters" are k-means
k = 4 in Lab as colour : area share; FWHM is a dark line's full width at half depth; "edge" is its
10-90 % ramp. Caption rows were masked out of water statistics. Full method, script inventory and
every table: `textures-measurements.md`.

## Surface targets

**Deck planks.** Sunlit boards L* 72-80 on screen (reference clusters #f8bb60/#dea04b, median
L* 61-74 across shots, C* 35-68; muted ship deck #cd9a66). Board-to-board L* std 1.2-4.2 (ours
5-6, a staircase of 4 fills); within-board grain std 1.3-2.6, broad and soft — grain strokes must
never read as gaps. Gaps about 4 % of board pitch (FWHM 4.6-5.5 %; 3.6-4.8 px near, 3.3-3.5 px
mid/far — they fade rather than thin), dark brown #571e00-#6b2903, ΔL* 40-48 in sun, 17-37 in
shade/golden/DOF (ours: 2x wider, ΔL* 16-21). Edges carry a sunlit lip +4..+7 L* on one side and a
shaded lip -3..-6 on the other. Small dark nails, rare knot rings, butt joints. Fine noise hf
0.5-0.8, same as ours — keep it clean, no photographic grain. Shade: rigging/wheel shadow bands
#7d4e1c, porch under roof L* 45. Golden: dock L* 51, deck L* 35 (ours was L* 20).

**Wood walls, hulls, beams.** Painted clapboard: aqua #a0c5c5, lines #72a0aa/#57797a, FWHM
3.0-3.1 px, ΔL* 15-19, every 23-28 px; purple #7a3c70 with 4.1 px lines. Painted hull: #d33414,
C* 77, almost no lines. Timber in shade/lamp light L* 27-30 (#692c1a, #642717) — our side beam
rendered #231001, L* 6.7, a flat black band with no plank structure, 20-25 L* darker than any
reference timber.

**Stone, brick, cobbles.** Blocks neutral and light: bridge #c2b2a5/#9a8c7f + #f4e2c6 highlights,
castle #cdbdb0, flagstones #c4b6b3, plaza #eadabc; C* 5-16, L* 60-73 (ours 10-20 L* darker,
yellower, C* 18.5). Mortar #87796c-#6c5b52, FWHM 2.8-4.5 px, depth ΔL* 14-21, edge 2.1-2.9 px
(ours 1.5-2.6x wider, darker, browner #503f26). Light top bevel about +5 L*, dark bottom about -3;
speckles 2-4 px, hairline cracks, chipped corners. Brick #cf5e30/#dca55f on light mortar #f6d9b1,
true size (ours 1.2 m bricks). The reference has no cobbles — ground is flat slabs or dirt with
pebble dabs; our regular ellipse grid with dark rims (L* std 20) read as polka dots. Staggered
setts with sand joints and no rim are the fix, from the general rules, not a measured counterpart.

**Facades, windows, shutters.** Walls cream #f3e6d2, salmon #e58e6e, red #df585d, timber #804937,
aqua clapboard L* 81 with cream trim (ours L* 40 with 17 % near-black). Trim white/cream with a
thin dark outline. Glass mid-tone blue-violet #7b7ea0/#6670b0 with light reflections and two
diagonal glints — never near-black in shade. Shutters louvred violet-blue with slat lines; pink
curtains in some windows. Trim lines crisp at about 3 px; our 48 px/m facades gave 2-4 px per
texel at 15-30 m, soft — `facadeHD` paints at 96 px/m.

**Roofs.** Terracotta #dc8872/#c87563/#ec9c87, L* 64, joints 3.3 px, ΔL* 10, no outline per tile
(ours L* ~40, joints 9.4 px, ink outline on every tile). Slate from above #bdbfc6/#dbe0e9, L* 74.
Thatch #d49934/#f0bd59 with #80593d streaks. Our roofs were about 20 L* too dark with ink joints
3x the reference width; the course shadow carries the pattern instead.

**Grass.** Hue and level already matched (#71b038/#7dbf3f, L* 66, C* 64). The miss was variation:
reference broad (low-frequency variance 5.7-10, autocorrelation 16-40 px), ours fine and uniform
(1.6, 6 px). Shadow turns teal #305c54. Sparse flowers/dabs (white, yellow, orange) and short
tuft strokes, not noise only.

**Sand and dirt.** Flat, very low noise: western sand #b0937f (L* 63), town road #c58b43, castle
road #b99260, golden road #e3b46b. Ground shadows turn blue-violet #4b3c5a or warm mauve #806154;
only detail is sparse cream pebble dabs. Our flat `M.sand` #e2c992 approach is fine, just too dark
at golden hour (rendered L* 36).

**Rocks.** Two flat planes — warm lit face, cool shade face — almost no lines (line fraction
0-0.04): sea cliffs #caae98/#60737c, pillars #ddc0a6/#868784, sunset mountain #feb682/#a67f99,
pebbles #bf9d7f/#745a55. No rocks in the bridge scene, so no rock recipe was written.

**Metal and iron.** Painted like a matcap: blue-grey mids (#8790a6, #586076), a broad bright band
#e8e7df on 25-30 % of the area, darks stopping at L* 19 (#282f41). Riveted hull #596474, rivets
#2d3442 with #f1ddb2 highlight. Our chains rendered L* 3-5, 16 L* below the reference's darkest
iron; painted highlight bands are what make the reference iron read as metal. (No reference
suspension chains — `chainHD` follows the general rules.)

**Painted lines vs geometry ink.** At 1080p: plank gaps FWHM 3.6-4.8 / ΔL* 25-48; mortar
2.8-4.5 / 14-21; tile joints 3.3 / 10; clapboard 3.0-4.1 / 15-19; geometry ink 4.1-5.8 / 23-55.
Rule: painted texture lines are thinner and lighter than the ink outline — about 0.7-0.9x the ink
width and half its contrast — so surfaces never compete with silhouettes.

**Water.** Flat saturated vertical gradient: lighter, more cyan at the horizon, darker and deeper
near the camera, top-to-bottom drop 10-35 L* (teal sea #1194b6 → #035077; azure #81acf1 → #27a4ff;
dusk violet-navy #262246 → #040a2d). Marks sparse and horizontal on screen, aspect 2-7, angle
within ±9°, thinning towards the camera: crest area far 1.5-5 %, mid 0-1.6 %, near 0-0.9 %. Each
crest +8..+13 L* with a dark trough -8..-9 L* right under it; a few long thin glints 1-3 x
30-100 px. No mirrored reflections — the sunset lake has only sky colour and warm light blobs.
Ours had no gradient, marks 2-10x too dense near the camera, vertical streaks in side views
(aspect 0.7, because 30-100 px strokes along u face the camera), and dull navy golden water
(C* 14) where the reference stays saturated.

**Sky.** Day stops run #59abff-#0a4ce6 family, C* 35-89; golden passes through coral #d27472 →
#ffca83, lilac-pink #c18dde → #feb0c6, or magenta #312384 → #ec5080, C* 31-67; dusk/night stays
saturated (#1849b4, C* 66-69). Ours was C* 22-29 day, C* 16-19 golden. Why: `mix(hor, top,
pow(h, 0.55))` with h = sin(elevation) — a level camera at vfov 36° sees elevations 0-18°, so the
frame top is only a 52 % mix and the saturated `top` never shows. And mixing blue #5a66b8 with
orange #ffc48c passes through grey; the reference turns hue through coral, pink and lilac. Fix:
4+ stops by elevation (original stops in the recipe detail file).

**Clouds.** Chain of round lobes biggest in the middle, cauliflower crown, flat bottom, 100-640 px
wide at 1080. Three tones: lit crown #f1f6fc-#fbfafd (L* 96-98, warm #faedd7 in haze), mid
#dadae9-#e5edf9, lavender-blue underside #b6c1f2/#c7cedf/#d1d4e1 (L* 79-86) mostly in the bottom
third. Edge ramp 8-20 px on big cumulus, 1.9-2.1 px on small crisp clouds. Nine of eleven have no
outline; small far crisp clouds sometimes get a -13 L* ink rim. Ours: one tone (#f0f0f0 = 83 %),
4-5 px edge; a multiply tint cannot make the cool belly — paint day and golden palettes separately.

## Texel density

Screen density at vfov 36° on 1080x1920 is px/m = 2954 / D for a camera-facing surface (grazing
surfaces multiply by sin of the grazing angle along depth). Estimated from painted-edge ramps, the
reference magnifies textures 2-6 px per texel and never more. Target: **M ≤ 6 px/texel at the
closest lens, M ≤ 3 at working distances**; required texels/m = px/m / M. That gives `planksHD`
2048 px / 2 m = 1024/m, `beamHD` 341/m, `stoneHD` 512/m, cobble/grass/roof 256/m, `facadeHD`
96 px/m (72 px/m fallback still halves the blur), `chainHD` 512/m, water in two bands (1024/8 m
near, 1024/40 m far, marks keep constant on-screen size), `cloudHD` 1024x512. Memory: planks
22 MB, each 1024² texture 5.6 MB, facades about 4 MB per 10x10 m front. Per-surface table and
memory breakdown: recipe detail file, section 4.

## Recipe and where it lives

Painters are Canvas2D via `ctex`/`rng`, no images, tiling seamlessly in x with scattered marks
wrapping in y: `planksHD`, `beamHD`, `stoneHD`, `cobbleHD`, `roofHD`, `grassHD`, `facadeHD`,
`waterNear`/`waterFar` (data textures: R crest, G trough, B glint; short randomly-turned arcs so
foreshortening makes horizontal dashes from any heading), `cloudHD`, `chainHD`. They live in
`templates/bridge/paint.ts`; the water depression-angle shader, sky stops shader and cloud sets in
`world.ts`; facade/roof wiring and the lifted roof palette in `build.ts`. Original parameters,
the world/build change list, water/sky colour tables and the prototype check are in
`textures-recipe.md` — open it when porting to a template without the HD painters. Key wiring
rules that still bind: deck side gets its own `beamHD` material (do not swap `M.wood` — posts,
ribs, rails and sign use box UVs); water textures need `colorSpace = THREE.NoColorSpace` and
anisotropy 16; fog colour sits near the sky horizon stop; swap cloud maps per light instead of
tinting.

## Shot-level rules (for whoever tunes lights)

- Sunlit deck L* 72-80 on screen. The albedo-to-screen transfer measured on the deck was about
  **-8 L\* and +7 C\***, so albedo sets are tuned per pipeline (the template's ochre set accounts
  for the merged grade lifting chroma ~x1.4 and hue ~+10°). If the deck is short, raise the albedo
  before the sun.
- Shade floors: timber L* 27-35, deck shade about L* 45, iron no lower than L* 19. Only ink and
  gap cores may go darker.
- Painted lines 3-5 px at 1080, at most half the ink outline's contrast.

## Acceptance checks after a render

| Check | Target |
|---|---|
| Deck sunlit board median | L* 72-80, C* 35-55, hue 70-78° |
| Deck gaps | FWHM 3.5-5 px near, ΔL* 40-48, ≤ 5 % of pitch |
| Water | gradient over whole area (≥ 10 L* drop); crest far 1.5-5 %, mid ≤ 1.6 %, near ≤ 0.9 %; aspect 3-6 |
| Sky day / golden | top-of-frame C* ≥ 45; golden C* ≥ 40 every stop, no grey midband |
| Clouds | 3 tones, underside L* 79-86 hue 250-280°, edge ramp 8-20 px |
| Iron and chains | darkest 10 % at L* ≥ 18, bright band present |
| Mortar and tile joints | FWHM ≤ 4 px |

## Ranked by visual impact

1. **Sky gradient** — 20-35 % of most wide frames; ours at half the reference chroma, golden
   grey-mauve. Stops by elevation so the frame top reads saturated blue and golden passes through
   coral and lilac.
2. **River water** — 20-40 % of river shots: depression-angle gradient, sparse horizontal
   crest/trough marks thinning to the camera (prototype measured 1.6 / 1.0 / 0.8 %), no vertical
   streaks, saturated violet-blue golden.
3. **Deck planks** — boards to L* 72-80, gaps half as wide and twice as dark (~4 % of pitch), lit
   and shaded lips, grain never reading as a gap, 1024 texels/m.
4. **Stone and cobbles** — neutral lighter blocks (C* ~10, L* ~75 in sun), mortar a third thinner
   and much lighter (ΔL* ~18), staggered setts instead of polka dots.
5. **Iron and timber out of black** — chains, anchorages and side beams were L* 3-7; reference
   floor is L* 19 outside ink lines.

Next: `facadeHD` at 96 px/m, `roofHD` without per-tile ink, `cloudHD` three tones, `grassHD`
broad patches and sparse flowers.

## Caveats

- Our stills were 540p JPEG previews: line/edge numbers carry about 2 px of upscale blur, so a
  true 1080 render is slightly sharper than reported. Colour numbers are unaffected.
- Screen colours combine albedo, lights and grade. Albedos were tuned to the then-current day
  light (flat deck about x0.93-1.03 per channel, linear). If lighting or grade changes exposure,
  keep the on-screen targets and re-tune the albedos.
- The reference has no cobbles and no suspension chains; those recipes follow its general rules
  (flat tones, thin light joints, painted highlight bands), not a measured counterpart.
- CPU previews had no mipmaps or lighting. Re-measure on real renders against the acceptance table.

## Detail Files

- `~/workspace/custom-skills/cartoon_3d_short_fahniazz/references/reports/textures-measurements.md`
  — full method, script/file inventory, and every per-surface measurement table (planks, walls,
  stone, facades, roofs, grass, sand, rocks, metal, lines, water, sky, clouds) with frame IDs.
  Open with `muse.read` when you need the exact numbers behind a target above.
- `~/workspace/custom-skills/cartoon_3d_short_fahniazz/references/reports/textures-recipe.md`
  — texel-density tables and memory, original painter parameters, the `world.ts`/`build.ts`
  change list with water/sky shader code and colour tables, shot rules, acceptance checks,
  prototype measurements, ranked changes, caveats, and the `SKY` stops. Open with `muse.read`
  when porting the HD painters or checking original parameters; where it disagrees with
  `templates/bridge/`, the templates are current.
