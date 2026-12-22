# Lighting: reference vs ours

Private study of the reference look against our pre-fix stills, and the lighting design that closes the gap. Numbers come from 67 reference study frames (20 videos, 720x1280, captions masked), 539 frames taken every 2 s for the grade stats, and 36 of our stills (540x960, scaled to 720-wide equivalents where pixel widths are quoted). Scripts, CSVs and crops are in `references/lighting/`.

The design below is implemented and render-tuned in `templates/bridge/lights.ts`, `shade.ts` and `cardshade.ts` — copy current values from there. The original model-derived recipe (starting-point values only) and the raw measurement tables are in the detail files at the end. "Ours" figures throughout are the pre-fix baseline that motivated the design.

## 1. The gap in one table

| What | Reference (measured) | Ours, pre-fix (measured) | Gap |
|---|---|---|---|
| Day shadow on the same surface, shade/lit | Y **0.49-0.52** on wood (0.37-0.65 overall). Per channel R .54-.56, G .46-.50, B .47-.50: slightly redder and **more** saturated (sat +.02-.13) | Y **0.25-0.38**. Deck B ratio .11-.18 (muddy orange). Paving goes grey (sat .17 → .07, hue 40° → 176°) | Our shadows were ~2x too dark, lost their colour and turned grey/blue |
| Sunset shadow, shade/lit | Y **0.15-0.27**. Per channel R .08-.15, G .16-.30, **B 1.35-3.04**: violet-blue shadow on orange ground (#db9044 → #5b5173). Not possible with additive light, so it is a stylised shadow colour | Golden ground was V .30-.47, sat .74-.95 dark olive/brown everywhere, with no light/shadow pattern. Model: ground shade/lit ≈ (.55, .64, .81) | We had no golden shadows at all |
| Key direction vs camera | Day: 6/20 frames side-back from screen right (az ~50-70°), 7 frontal-soft (facade shots), 2 top. Sunset: **10/15 backlit** (sun ahead, az 0-40°, el ~3-15°), long shadows toward the camera | 29 of 41 camera keys **front-lit** (sun 116-163° from the view axis), 9 side, 3 back. All 6 golden keys 114-156°: **no backlight** | Flat front light by day; golden lit from behind the camera |
| In-focus shadow edges (10-90 %, px @720) | 3-12 px (d03 sun patch 7-12, blobs 3-12). Foreground shadows look 16-124 px soft only because of **DOF** | 3-10 px | Same range. Edge softness is not a lighting gap; DOF is (depth.md) |
| Contact / AO | No SSAO-like darkening. Contact = ink line + cast/blob shadow. Small props get a short ramp (bowl: 25 % darker, gone in 8 px) | None | Nothing to add except blobs under characters |
| Character ground shadow | Day: soft **blob** offset away from the sun, Y ratio .52-.74, edge 3-12 px. Sunset: long soft figure shadows | Hard full-silhouette shadows of the cards (rifles, legs) in every light | Need blobs (day) and soft long shadows (golden) |
| Heads | V **.97** (.86-1.0) in every light; sat .03 day → .23 sunset → .21 night (tinted by the scene); side gradient \|lr\| **.14** (.05-.36) toward the key; top brighter (tb −.11); rim 1.03 (none) | V .82 (.65-.92). Shade heads grey #ae9786 (V .68). Golden heads #bd7c48 / #a46d41 (sat .61-.62, V .64-.74). Gradient .008 (flat) | Ours went grey in shade and orange-dark at golden, and were flat |
| Sky in frame (day top) | #238bf4 / #0a6beb / #377ff1 / #5ca3e0 (sat .59-.96) over a pale horizon (#b5d9fb-#f1e3d4) | #8bb5e6 top, #9abfe9 low (sat .34-.40, no gradient) | Washed out. Fix in depth.md 6.5 |
| Grade (day) | L* p2 15.5, p98 95.3, vivid .28, dark hue 39° C 12 (warm darks) | L* p2 1.2, p98 79.6, vivid .05, dark C 4 (grey darks) | Darks crushed and grey, highlights dull |
| Specular | Only on metal: copper pot (d01), cannon (d12), armour (d15), iron ball (d20) | none (all Lambert) | Iron and steel could get one highlight |

Method in brief: lit/shade pairs on one material, averaged in linear light; logistic edge fits (10-90 % width = 4.394·σ); heads as pale blobs in a dark ring (30 checked by eye), plane-fit gradients; radial glow profiles; Lab grade percentiles; base contact profiles. A model of our render path (`scripts/model.py`: three r175 Lambert + hemisphere + directional, PBR-Neutral, sRGB) reproduced our shadows (slab #687175 vs measured #616868) and solved the starting values. Full method and tables: detail file.

## 2. Key light direction

Az is measured from the view axis: 0° = sun straight ahead (backlight), 90° = side, 180° = behind the camera; estimates from cast-shadow direction/length and lit/dark sides, ±15°. Per-frame estimates (d/s/n/i frames) are in the detail file.

- **Day:** side-back from screen right (az ~50-70°, el ~40-55°) for deck/action frames; frontal-soft (az ~150-170°, el ~50-60°) for facade/plaza shots; a few near-top (el ~65°). Deep form shadow exists (d02 mast turned-away side Y .07) even though cast shade is ~0.5.
- **Sunset:** backlit, sun ahead at az 0-40°, el ~3-15°, long shadows toward the camera, bloom/haze around silhouettes but no rim lines. Interiors use window shafts and light patterns that cross faces (i08).
- **Ours, pre-fix:** `LIGHTS.day.sun` (−0.45, 0.8, −0.4) at el 53°, sun on screen right in 38 of 41 camera keys, but front-lit in 29 (shots 1-3, 5-8, 10, 14, 15), side in 9, back in 3 (shot 4 only); golden keys (shots 11-13) 114-156°, none backlit.

Design: the sun is placed **relative to each shot's camera** and frozen for the whole shot — day az 75 / el 48 (side key; deck and rail shadows run across frame, facades get a lit and a shade side), golden backlit (originally az 15 / el 9, render-tuned to az 6 / el 7 in the template; sun just outside the frame edge, halo entering frame, 2 m cards casting ~13 m shadows toward camera as in s01-s04). Allow per-shot `sunAz?` / `sunEl?` overrides in `SHOTS` when a facade must be front-lit (e.g. shot 2 town wide, az 120).

## 3. Shadow colour on the same surface

Ratios are shade/lit per channel, in linear light. Key pairs (full table in the detail file):

- Day deck (R03-R05): lit #c08e5d-#d19c65 → shade #936240-#9f6d48, Y .49-.52, hue shifts slightly redder, saturation rises. Deep shade under sails (R01) Y .28; grass blob (R06) Y .65, greener in shade; grey steel grating (M02) is the one bluish day shade (B ratio .81).
- Sunset sand (M01, R07-R09): lit #bc7d52-#df9545 → shade #38325f-#5b5173, Y .15-.27, blue ratio 1.35-3.04, hue 25-31° → 246-258°. Hazy sunset dirt (R10) is milder (B .66); sunset interior floor (M05) is warm-neutral, Y .51.
- Interiors: light patches are colour replacements too — yellow patch on a green wall (M04, B x4.85), pale sun shaft vs orange-warmer room shade (M03).
- Night sand under a warm lamp (R11): (.47, .51, .91), violet-leaning shade.
- Ours, pre-fix: deck Y .27-.38 with B ratio .11-.18 (Q01/Q02); paving Y .25 going grey-blue (P01); river bridge shadow Y .36 (P02).

**Why ours looked like that:** shade was hemisphere + fill only, physically (0.28, 0.36, 0.50) of the lit value, and the PBR-Neutral toe subtracts `x − 6.25x²` from every channel whose minimum is below 0.08, crushing the small blue channel of warm shadows and greying the stone. In golden, the 14.5° sun added little to horizontal ground, so the ground sat at shade level everywhere.

**Rule taken from the reference:**
- **Day:** shadow ≈ 0.5 × lit, keeping the surface's own hue with a little more saturation (warm on wood, green on grass, bluish only on grey metal).
- **Sunset:** shadow = a violet-blue replacement colour (blue up to 3x the lit blue).
- **Interiors:** light patches are colour replacements too.
- Ratios like these need a shader that mixes a lit colour and a shadow colour; light intensities alone cannot produce them.

## 4. Shadow edges, contact and AO

- In-focus reference shadow edges are crisp, 3-12 px @720 (0.4-1.7 % of frame width) — our 3-10 px range already matched. The very soft reference shadows (16-124 px) all sit in DOF-blurred foreground; the i02 sun-shaft edge (48 px) is volumetric. Keep a crisp shadow map; softness comes from depth.md's lens blur, not a big light. (Excluded fits E04, E07, E08, O03, O04 failed on plank lines/water.)
- **No SSAO.** The reference has no screen-space-AO look: contact is the ink line plus cast or blob shadows. Only small props get a short 8-11 px ramp (their cast shadow); chest/box/bucket bases show ink line only or nothing. Do not add `SSAOEffect` — in postprocessing 6.37 it needs a `NormalPass` (a second full render that ignores our alpha-tested cards) and would add grime the reference does not have. An optional interior-only SSAO snippet is kept in the recipe detail file.
- **Character ground shadows:** day = soft elliptical blob offset away from the sun, Y ratio .52-.74, edge 3-12 px; sunset = long soft figure silhouettes, DOF-softened; interiors often no shadow at all. Pre-fix ours cast hard full card silhouettes (rifles, legs) in every light.

## 5. Characters (flat cards) under scene light

Reference heads (n=30): V median .97 [.86-1.0] in every light, never below .86; saturation follows the scene (day .03, sunset .23, night .21, interior .14); side gradient |grad_lr| median .142 toward the key; top brighter (grad_tb −.109); rim 1.03, i.e. none. Measured head colours (white albedo, so they read as the light colour): day #f8f1ef/#f7f1f0, sunset #fddeb6/#fde7d0, warm lamp #fcdfbd/#fbdeb5, moonlight #b1ace7/#edd9f7, window #d9b5e7. Cards receive shadows and light patterns (i08, i09) but only dim a little. characters.md adds a soft crescent on the shadow side (0.88-0.89x, lavender ×(0.92, 0.90, 0.96)) and a stronger torso gradient (1.0 → 0.55-0.66).

Pre-fix ours: flat (gradient .011 lit / .018 shade; the pasted-on look came from emissive 0.36), grey in shade (V .69, #ae9786), over-orange and dark in golden (V .64-.74, sat .61-.62), lit V .90.

Design (`cardShade`, now in `templates/bridge/cardshade.ts`): no emissive; scene light colour as tint with a bright floor (cast shadow dims only to `charShade` .86 day / .88 golden); soft side gradient toward the sun (head ~14 % across, torso ~20-25 %); lavender far side; slightly brighter top. Modelled with our peach skin #f7d6b6: day lit head #ecc6a4 (V .93), in shadow #e2bb9c (V .89) vs the old #ae9786 (V .68). `charTint` values are measured on **white** heads; with peach skin the template applies the tint at partial strength (`TINT_K` .55, equivalent to golden ~[1.0, 0.88, 0.76], day ~[1.0, 0.97, 0.96]) so head saturation stays ≤ .37 instead of .46, and scales the gradient (`GRAD_K`/`GRAD_KB`) because the drawing already carries a painted crescent. The head/torso UV split assumes the 600x1000 card with the head in the top third — adjust if characters.md changes proportions. The template also adds a golden-only inner warm rim on head/torso silhouettes; the reference itself shows no rim lines, so keep it subtle.

## 6. Local lights, glow, specular, haze, grade

- **Glows** (px @720; r50/r10 = where glow excess falls to 50/10 %): street lamps core 4-8, r50 12; lit window r50 34, r10 114; paper lantern core 24, r50 42; moon r50 30-38, r10 64-144 (fog widest); sconce r50 68, r10 204; bare bulbs r50 18-34; candle r50 42, r10 174. Our film needs only the golden sun: core 90, **r50 188** (s09), low sun core 58, r50 94, r10 164 (s13) — glow r50 ≈ 13-26 % of frame width at the frame edge (bloom settings in depth.md 6.4). Full table in the detail file.
- **Specular:** only metal props, one soft broad highlight. Wood, ground and characters have none.
- **Rim/back light:** none on heads (1.02-1.04 both sides); sunset backlight reads as bloom and haze, not rim lines.
- **Haze:** day distance blue (hills #94cefe, cliffs lavender #a7a3af); sunset distance pink/peach (castle #db9594, palace #d1a57c); night fog violet #877aea. Exact sky/fog numbers are depth.md 2.2/6.5; in-frame sky samples agree (`sky.txt`).
- **Grade:** reference day L* p2 15.5 / p50 63.7 / p98 95.3, vivid .28, dark band hue 39° C 12.4 (warm darks), split_b −0.2; sunset darks magenta-red (8°/15.4), split_b **+26**; night darks violet (300°/33.3), split_b +17; interior split_b +22. Pre-fix ours day: p2 1.2, p98 79.6, vivid .05, dark C 4.1 (grey); golden darks orange (57°), split_b 4.2. The two-tone shadow colours fix dark-band hue/chroma (warm by day, violet at sunset); exposure and highlights belong to the grade report.

## 7. Recipe for our stack (three 0.175, postprocessing 6.37.2)

The idea, as implemented in `templates/bridge/`:

- Every world material (Lambert from `lam()` / `toLambert()`, plus the water material) gets stylised **two-tone** shading: `albedo × mix(shadeCol, litCol, sunTerm)`, where `sunTerm` = real shadow-map visibility × a soft N·L terminator, up-facing surfaces a bit brighter (`sideK`), some cosine modelling kept (`lambert`), and a `lift` added in shade. Shadow colour is chosen per preset from the measured ratios. Hemisphere/fill no longer contribute to patched materials (`indirectDiffuse = 0`, fill intensity 0); the three lights remain for unpatched materials and specular masking.
- Shadow-map visibility is captured inside three's own light loop (directional light 0 = the only shadow caster; three sorts shadow-casting lights first, and only the unrolled index 0 compiles the shadow block), so nothing is computed twice. The patch throws if three's `lights_fragment_begin` chunk changes.
- Character cards get their own tint/bright-floor/gradient shading (section 5), `receiveShadow` kept so they dim only to `charShade`, drawn after the contact blobs (`renderOrder` 1); `alphaToCoverage` on, `customDepthMaterial` (RGBADepthPacking, alphaTest 0.5) unchanged.
- Sun is camera-relative and frozen per shot (section 2); sky/fog fields merge with depth.md 6.5 into one preset table (`LIGHTS` in `lights.ts`, plus the template's `LOOK` sky/water/cloud targets, pre-inverted through the Neutral tone map via `untone` in `shade.ts`).
- **Metal highlights:** iron/steel as two-tone Phong (`#2c2f36` specular `#8a8a8a` shininess 60; `#9aa3b3` specular `#b0b0b0` shininess 45); Phong keeps `directSpecular`, masked by shadow because the sun colour was multiplied by `sunVis`.
- **Contact blobs:** one instanced multiply-decal per standing card (skip `crowd: "water"` shots and swing riders), ellipse 0.7 × 1.1 m offset 0.25 m away from the sun, long axis along the shadow, drawn after ground (`renderOrder` 0.5) and before cards; multiply = preset `blob` (day Y ≈ .59, inside the reference .52-.74); soft rim is the outer 28 % of radius ≈ 0.1 m ≈ 10-14 px @720 in a medium shot (reference 3-12). Day: cards do not cast (at az 75 the sun is ~15° off the card plane and would throw a thin sliver; reference day frames show blobs) — this refines characters.md's "keep the cast shadow + blob". Golden: cards cast long silhouettes plus a light contact blob, as in s01-s04.
- **Shadow map:** keep PCFSoftShadowMap, mapSize 4096, focus-fitted frustum `Rr = clamp(dist·1.15 + 7, 12, 95)` (texel 6 mm close-up, 4.6 cm wide; in-focus edges stay 3-10 px @720). No PCSS or big blur radii; DOF supplies foreground softness. Bias: day `bias −0.00025`, `normalBias 0.015·Rr/12`; golden `bias −0.0006`, `normalBias 0.03·Rr/12` against acne on grazing ground (with two-tone colours acne shows as violet speckles — check the swing shot first). Golden shadow reach: keep `Rr ≥ 14` (`Math.max(Rr, 16)` for golden) so ~13 m card shadows fit. Optional only if edges still look too crisp after DOF: VSM (`shadows="variance"`, radius 3, blurSamples 12); light bleed is fine at these ratios.
- **No SSAO** (section 4). Contact = blobs + ink line + two-tone cast shadows.

Original starting-point presets (model-predicted: day wood #db9349/#a76832 Y .50, sand #f2d291/#c7a57b .60, stone .57, grass .50; golden sand **#dc9244/#565072** Y .25 vs reference #db9044/#5b5173, stone .28, grass .26, wood .14; shaded brick wall day #973114, golden plum with lift) and the full original code are in the recipe detail file. Current render-tuned values differ — notably day `lit [1.58, 1.5, 1.33]`, `shade [0.3, 0.29, 0.36]`, `lift [0.05, 0.06, 0.11]`; golden az 6 / el 7, `lit [1.5, 0.68, 0.24]`, `shade [0.15, 0.15, 0.3]`, `lift [0.04, 0.06, 0.17]`; char/blob/bias values as first specified — so read `templates/bridge/lights.ts` before changing anything.

### Calibration loop (first render after implementing, and after preset changes)

1. Render the same test stills (b_100, b_1810, b_1900, c_1450, b_1500, b_1680, c_1745).
2. In `references/lighting`, run `python scripts/run_auto.py` (Q01/Q02), `python scripts/run_pairs.py` (P01/P02) — boxes are pixel coordinates, re-pick if framing moved — plus `python scripts/heads_ours.py` and `python scripts/grade.py`.
3. Check targets: day deck/paving shade/lit Y **.45-.55** with per-channel R ≥ G ≈ B and saturation not lower than lit; golden ground lit V ≥ .75, hue 25-35°; golden shade B ratio ≥ 1.3 (aim 2-3), hue 240-260°; heads V ≥ .86 everywhere, |grad_lr| .10-.17, grad_tb −.05 to −.13; day dark-band chroma C ≥ 10, hue 20-60°; sunset split_b ≥ +15.
4. If a shade ratio misses, scale that channel of `shade` by target/measured and repeat; the Neutral toe makes it slightly non-linear, so 2 rounds are usually enough.

## 8. Top 5 changes ranked by visual impact

1. **Two-tone shadow colours** (`shade.ts` + `twoTone()` in `lam`/`toLambert` + LIGHTS lit/shade): every frame — day shadows from grey-muddy Y .25-.38 to warm Y .50 with saturation kept; golden shadows violet-blue (B ≈ 3x lit).
2. **Golden as backlight** (camera-relative sun, low el, + depth.md sunset sky and sun disc): long shadows toward camera, lit ground V ≥ .75, violet shade, sun glow at frame edge; shots 11-13 change from "dim orange day" to the reference's signature sunset.
3. **Card shading** (`cardShade()`: no emissive, tint per scene, bright floor .86, side gradient head ~14 % / torso ~20-25 %, lavender far side): heads stop going grey (V .68 → .89) or orange-dark (sat .62 → ~.3); characters belong to the light.
4. **Day key from the side, frozen per shot** (az 75 / el 48): shadows run across frame, facades get lit/shade sides, instead of flat front light in 29/41 keys.
5. **Character ground shadows** (offset soft multiply blobs Y ~.6 under every standing card; card casting off by day, on at golden): replaces hard rifle-and-leg silhouettes; grounds the crowd like the reference.

Sky and fog (depth.md 6.5) rank next to #4 but are specified there. Metal highlights are small.

## Detail Files

- `lighting-measurements.md` (beside this file) — full method, per-frame key directions, shadow-pair/edge/contact/head/glow/grade tables, comparison crops, scripts/CSVs index. Open with `muse.read` when re-measuring or auditing a number above.
- `lighting-recipe.md` (beside this file) — the original starting-point implementation in full: `lights.ts` presets, `shade.ts` two-tone + card shader, `build.ts`/`world.ts`/`cast.ts` wiring, blob instancing, shadow-map settings, optional SSAO snippet. Open with `muse.read` when rebuilding this lighting in a new project; for current values use `templates/bridge/lights.ts`, `shade.ts`, `cardshade.ts` instead.
