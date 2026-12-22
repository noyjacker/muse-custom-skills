# Characters: how the reference builds its 2D cast vs. our bridge cast

Private study of the reference channel's character construction, measured from 96 frames across all
20 reference videos (38 head-contour fits, 15 full-body crops) against 3 of our bridge stills. Only
general construction rules were taken; none of the reference's characters (chef, cowboy,
potato-heads and so on) is copied, and its frames,
crops and side-by-sides are not shipped with this skill. Raw tables are in
`characters-measurements.md`; the full TypeScript recipe is in `characters-implementation.md`.

**Status:** the spec below (v2) was implemented — bean heads, stick limbs, plum variable-width
outline, 3.5 head-heights. The default face and head have since moved on: face v3.3 "emote" + head v3
(approved 2026-11-18, `../../bible/characters.md`) is the current default in rail/diorama, with eyes
16u apart set high, a wider head (`headBlob` a × 1.15), flat skin `#fbeadf`, and bald by default.
Bridge/palace still draw the v2 face. Where v2 numbers below conflict with v3.3, v3.3 wins for new
work; the measured reference numbers remain the evidence both were built from.

## Verdict, ranked by visual impact

The user was right about the bodies; the head diagnosis needed correcting. Our old cast read as
"chibi sticker" for five reasons, biggest first:

1. **Body build and limbs.** Reference adults are ~3.5 head-heights (HH): bean torso 1.1 HH on legs
   1.4 HH, limbs single ink strokes ~0.05 of head width (W), ink-dot hands, short stroke feet. Ours
   were 2.7 HH — kid proportions — with limbs ~5× too thick (0.25–0.28 W tubes), skin ball hands and
   big oval boots.
2. **Head contour.** Reference heads are *rounder* than ours were: slightly wider than tall
   (H/W 0.93 vs our 1.17 tall ellipse). They look hand-drawn because the shape is not a perfect
   ellipse: slightly pointed crown, fuller jaw narrowing to the chin, ~10% left/right asymmetry, a
   few degrees of tilt, features shifted toward the facing side. The fix is taper + asymmetry +
   tilt, not "less round".
3. **Outline.** Plum ink, ~5% W, about 3× thicker on the bottom/shadow side than at the top. Ours
   was uniform width and crushed to pure black on screen (#0a0014).
4. **Faces.** Eyes 0.26 W apart (ours 45% too far), lidded deadpan default instead of a cute dot,
   thicker tapered brows higher up, smaller mouths. No blush and no catchlights in ~40 reference
   faces (ours had both on nearly every expression). Current exception: v3.3 allows blush hatch
   only on its `blush` expression; the no-blush rule stands elsewhere.
5. **Values and shading.** Reference faces render bright (median luma 0.93; ours 0.62–0.81) with a
   soft crescent shade on the head and a broad gradient on the torso. No grain.

## Measured reference rules

Units: `W` = head width (face fill inside the outline), `HH` = head height, angles are canvas
angles (0 = right, 90° = down).

**Head contour** (front, median of 23; "reliable" 10 in brackets): H/W **0.93** [0.96], egg taper
**−0.125** (narrower at chin), crown exponent n_top **1.70** (<2 = slightly pointed), jaw n_bot
**2.26** (>2 = fuller), asymmetry **+0.10** (one side wider), tilt per character (IQR −8.6…+3.0°),
contour wobble ~1% W — smooth curves, only shape variety is needed. Three-quarter view: H/W 1.04,
egg 0, n_top 2.31, n_bot 1.88, tilt up to +19°. The silhouette bulges on the side the face turns to
(jaw/cheek), and the eye pair shifts the same way by **+0.08 W** on average.

**Outline:** median width **5.0% W** (reliable 10; 5.9% all 23), thick/thin ratio **2.9–3.5** around
one head, thinnest top-right (0.65× median), thickest bottom-right (1.11×); the thickest point
clusters at 50–90°, median **64°** for upper-left light, and moves to the opposite bottom corner
when the light flips. Ink core **#201628…#2f1d28** dark plum (warm #5d2c19…#6e3e30 under orange
light). Inner detail lines ≈0.6–0.9× the outline; clothing seams/pockets ≈0.4×.

**Face colour and shading:** fills near-white (#fef9f6, #e7edf5–#fffcfc) or cream/skin (#ffe0b4,
#f6b988, #e9c8ae), median luma **0.93**. Shading is a **soft crescent** away from the light: flat out
to r≈0.6R, falling over 0.6→0.8R to **0.88–0.89×** the lit value, angular FWHM ≈150° — not a hard
cel edge. Shadow tint follows the scene light: white heads ×(0.92, 0.90, 0.96) lavender, skin
×(0.96, 0.86, 0.84). No measurable grain; faces are clean. Blush 0/~40 faces (one character has
brown freckle/stubble dots); catchlights 0/~40.

**Features** (÷ W, y from head centre, + = down): eye spacing **0.26** centre to centre, eye height
y≈0. Default eye is a **lidded half-disc** (lid line 0.18 wide, dark half-disc 0.18×0.10–0.12 below)
— deadpan; also flat dashes 0.16–0.18×0.03–0.05 and dot eyes as vertical ovals ≈0.09×0.13. Shock
eyes: white sclera circles **0.21–0.24 diameter**, almost touching (gap ≈0.02), pupil dots ≈0.06.
Brows **0.17–0.18 long × 0.045–0.055 thick**, tapered, at **y −0.20**, often one higher (skeptical).
Mouth at **y +0.19**, shifted to the facing side; neutral mouth a short dash 0.09–0.14 × 0.04–0.06,
often tilted (smirk); grin/open 0.22–0.42 × 0.10–0.17 with a white teeth box and ink dividers;
O-mouth 0.19–0.21 × 0.24–0.29; interior #54212a/#5c222b. No nose or ears in front view; 3/4 view
gets a small nose tick on the facing side and hair wrapping the back.

**Bodies** (15 crops; adult median): **3.5 HH** total (3.3–3.7), chin→torso bottom **1.1 HH**,
torso bottom→sole **1.4 HH**, torso width **0.80 W**. Kids 2.7–3.0 HH with near-adult heads. Legs are
**one ink stroke 0.05–0.08 W** (median 0.055), no knees, slight curve, A-stance (feet ≈0.45 W apart,
hips ≈0.3 W); arms ≈0.05 W from inside the torso sides, no shoulders or elbows; hands **filled ink
dots 0.08–0.15 W**, no fingers, props held by the dot; feet short round-capped strokes 0.15–0.25 W
long, ≈0.07 W thick, pointing outward (front) or forward (side); no neck — the head overlaps the
torso top. Torso is a vertical **bean/capsule**: top narrower and hidden under the head, widest at
60–70% of its height, bottom fully round, same thick-thin outline as the head. Torso shading is much
stronger than faces: lit→shadow **1.0 → 0.55–0.66** smooth gradient, about half with a light rim
(0.8–0.97) just inside the shadow-side edge. Clothing detail at most ~5 elements per torso (button
dots ≈0.04–0.06 W, pocket, belt, tie, collar, stripes), flat fills with ~0.4× inner lines.

**Hats, props, poses:** hats sit **low**, covering the top 25–40% of the head, base edge a shallow
"smile" curve (sag ≈0.05 W) following the skull, tilting with the head, brim out on the facing side.
Props outlined at ≈0.6–1.0× weight. Torso lean 3–8°, head tilt typically ±5°, one arm usually doing
something while the other hangs, feet turned outward, bodies rarely perfectly symmetric. Ground:
real cast shadows plus a soft contact blob under the feet (ours: add 0.5 W × 0.06 W, alpha 0.3,
blurred; lighting topic). Side/3/4: features slide 0.1–0.15 W toward the facing side, torso narrows
to ≈0.6 W, legs stay two thin strokes with the far one darker.

## Drawing spec for our cast (600×1000 design units, soles at y=975)

### Builds

`W = 2a` is the head's path width; `HH = 2b`. A `build` flag replaces the old `head: 1.15`.

| build | used for | head a / b (W × HH) | chin→torso bottom | legs | total | torso width |
|---|---|---|---|---|---|---|
| **adult** | riflemen, parent, townsfolk | 118 / 111 (236 × 222) | 1.10 HH = 244 | 1.40 HH = 311 | **3.5 HH**, crown y≈198 | 0.80 W = 189 |
| **stout** | officer | 118 / 111 | 1.15 HH = 255 | 1.32 HH = 293 | 3.47 HH | 0.92 W = 217, rounder belly |
| **kid** | kid | 112 / 108 (224 × 216) | 0.85 HH = 184 | 1.00 HH = 216 | **2.85 HH**, crown y≈359 | 0.72 W = 161 |

Kid heads are almost adult-sized; only the body is shorter, as in the reference.

### Head contour (`blobPts` / `headBlob`)

Superellipse with separate crown/jaw exponents, egg taper, one-side bulge, soft seeded noise.
Base values plus per-character variation from a seed (`who.i`):

| param | front base | per-character spread | side | 3/4 |
|---|---|---|---|---|
| b/a | 0.94 | ±0.04 | 0.94 | 1.02 |
| egg | −0.12 | ±0.03 | −0.10 | 0 |
| nTop | 1.75 | ±0.15 | 1.8 | 2.2 |
| nBot | 2.30 | ±0.15 | 2.3 | 1.9 |
| asym | +0.08 × facing (random sign if facing = 0) | 0.06–0.10 | **+0.12** (jaw forward) | +0.08 |
| rot | ±4° random | — | +3° | ±12° toward facing side |
| noise | 0.8% radius, harmonics 2–4, seeded phases | — | same | same |

### Line weights (u = 1% of W ≈ 2.36 units for adults)

| line | width | rule |
|---|---|---|
| head/torso outline | **w0 = 5u ≈ 11.8** | `w(θ) = w0·(1 + 0.45·cos(θ − θthick))`, thin 6.5, thick 17.1; `θthick = atan2(−sin(light) + 0.8, −cos(light))` = 65° for upper-left light (measured 64°) |
| hats and props | 0.85 × w0 | uniform, round joins |
| legs | 5.8u ≈ 13.7 | colour `mix(pants, INK, 0.55)`; no tube or rim, slight bow |
| feet | 7.5u ≈ 17.7 thick, 16u ≈ 38 long | outward front, forward side |
| arms | 5.2u ≈ 12.3 | colour `mix(jacket, INK, 0.5)`; back arm before torso, front arm after |
| hands | ink dot r = 5.5u ≈ 13 | — |
| brows | tapered 5u inner → 2.5u outer, 17u long | — |
| eye lid / dash / arcs | 3.8u | — |
| mouth line | 4u | — |
| clothing internal lines | 1.5–1.8u | belt rims, pockets |

Minimum width: at texture tier k=0.4 keep every line ≥ 1.5/k design units (≈4) so lines survive
mip-mapping.

### Colours

| role | hex | note |
|---|---|---|
| INK | **#241726** | replaces #221f2e; reference core #201628–#2f1d28 |
| skins | **#ffe2c2, #f5c9a0, #ecd0b6, #c99067** | must land at luma ≥0.85 on screen |
| skin shadow | `mul(skin, [0.96, 0.86, 0.84])` | soft crescent only |
| pale "townsfolk white" head | #fbf8f4, shadow ×[0.92, 0.90, 0.96] = #e7dfea | lavender |
| rifle-green coatee | **#357650**, shadow #234e3b | lifted from #2f6a43 so it reads after render |
| cross belts | **#f1efe6**, rim INK 1.8u | white belts as briefed |
| buttons | #d9dde0 pewter; officer #e8c45a brass | — |
| trousers / leg strokes | #3d4440 → stroke #2f2b32 | — |
| boots / feet | INK; kid #f4f1ea with ink rim | — |
| shako | body **#3a3d47**, shadow #24262d, peak #16171b, badge #c9ccd2, tuft #2b7a4b; officer band #e8c45a | lighter than black so plum outline reads |
| officer sash / moustache | #c0353a / #4a3020 | — |
| kid | jacket #f08a2c, pants #3b5b9a, cap #e2453c (brim ×0.8) | — |
| parent | coat #7b5ac9, hair #5a3b2a, shoes #5a3b2a | — |
| mouth / tongue / sclera / sweat | #5a1e28 / #e86e78 / #ffffff / #9fd4ff | keep |
| CHEEK #f3aa98 | **drop** | reference has no blush (v3.3 `blush` expression excepted) |

### Face library (v2; superseded as default by v3.3, still drawn by bridge/palace)

Layout: eyes at x = cx + 7u·facing ± 13u (shock ±12u), y = cy; brows y = cy − 20u (−17u under a
brimmed hat, face drawn after the hat so brows can overlap the brim); mouth x = cx + 8u·facing,
y = cy + 20u. Neutral = lidded half-discs, brows [0, −1], 11u dash tilted 0.8u (smirk); stern adds
V brows [+3, −2]; shock = white circles 22u almost touching, pupils r3u, tall O mouth 18×22u. Across
all 14 expressions: no blush, no catchlights; optional quirk — facing-side brow 2u higher
(skeptical). Full expression table in `characters-implementation.md`.

### Body construction, front view

Draw order: legs and feet → arms and dot hands (from behind the bean; draw an arm after the torso
only when the hand is in front, holding a prop) → torso (shaded fill → clothing clipped to torso →
ink ring) → head (shaded fill → ink ring) → hat → face last. Hips at torsoBot − 0.12 HH, x ±15u;
feet x ±22u. Arms hang **outside** the bean: shoulder (±0.85·Ta, chin + 0.12 HH), elbow
±(1.12·Ta + 4u) at +0.48 HH, hand 3u further out at chin + 1.04 HH — the first preview put arms
inside the torso and they vanished behind it. Torso blob: `a = (tw/2)·W/1.06`,
`b = (torsoBot − (chin − 0.25 HH))/2`, nTop 2.2, nBot 2.6, egg +0.12, asym 0.04·facing. Body lean:
rotate everything above the hips 3–6° (marchers alternate ±2° with the step).

### Side view (`bodySide`)

Head same blob, asym +0.12, rot +3°. One eye at hx + 27u, y = hy (lidded or dot); brow taper
[ex−7u, ey−20u]→[ex+8u, ey−21u]; mouth dash [hx+26u, hy+21u]→[hx+36u, hy+20u]; optional nose tick
[hx+44u, hy+4u]→[hx+47u, hy+9u]→[hx+43u, hy+10u] at 3u. **No skin bump nose, no ear.** Torso bean
a = 0.31 W, egg +0.10, asym +0.06 (belly forward), lean +4° marching. Legs thigh = shin = 0.72 HH
(160), stroke 5.8u, far leg `mix(pants, INK, 0.75)`, near 0.55, feet 16u forward strokes; march
kinematics unchanged, only lengths/widths. Arm one 5.2u stroke, 0.95 HH, swinging ±30°, dot hand.
Shako trapezoid, peak a forward wedge 16u, tuft front-top.

### Shading layer

Head: flat fill, then soft crescent — shape in shadow colour, copy shifted toward the light by
0.30R in base colour with `blur(0.09R)`, clipped to the shape; full shadow only in the outer ~30%
on the far side, fading by ±75–110°. Multipliers SH_SKIN [0.96, 0.86, 0.84], SH_WHITE
[0.92, 0.90, 0.96]. Torso: same method broader — shift 0.55R, blur 0.18R, SH_CLOTH
[0.64, 0.66, 0.74]; optional rim light, 2u sliver inside the shadow edge in
`mix(jacket, #ffffff, 0.45)` at 55% alpha. `light` = canvas angle the key light comes from, per
shot in cast.ts, quantised to 45° (keeps the texture cache small); the outline's thick side follows
`thickAngle(light)`. Grain: not measurable in the reference; at most 2% multiply noise clipped to
shapes, default **off**. Not a hard cel step — the measured edge is soft. `ctx.filter = "blur()"`
works in Chromium canvases (Remotion); texture draws are cached per key, so the blur is paid once
per pose/light/expression. Characters drawn with `p.rot` rotate their light shift with the tilt —
negligible under 8°.

### Cast fitting (summary; full numbers in the implementation detail)

Riflemen: adult build, coatee bean with two 5.5u white cross belts clipped to the torso, 4 pewter
buttons r2.2u, shako seated 0.25 HH below the crown (half-width 46u, bell top 52u, height 0.56 HH,
base sag 3u), rifle a 5u wood band up past the crown by 0.35 HH with the front dot-hand on the stock
at 45% height; moustaches two 9u tapered commas, total ≈0.36 W. Officer: stout build, tall shako
0.66 HH with gold band, crimson sash 0.13 HH, sword 3u silver band from the back hip at 25°,
handlebar moustache, stern default. Kid: 2.85 HH, cap dome = head crown above 0.30 HH pushed out
3% with a short front peak (a side wedge brim covered one eye in preview and was dropped);
`swingKid` seat offset must follow the new hip height (≈733). Parent: adult build, hair = crown
above 0.42 HH pushed out 3% with 3 scallops (bald by default now — hair only when the story needs
it). Townsfolk: top hat 0.8 HH seated 0.22 HH below crown; bonnet a 1.15× head blob behind the head;
dress a bell bean (egg +0.35, nBot 3) to 0.35 HH above the soles with short ink ankle strokes.

## Detail Files

- `characters-measurements.md` — raw measurement tables: coverage and units, contour-fit model and
  IQRs, outline octant widths, face/feature tables, per-figure body table. Open with `muse.read`
  when checking a number above against the evidence or re-deriving a rule.
- `characters-implementation.md` — v2 face-expression table, full cast-fitting numbers, the
  toon.ts/cast.ts change map, complete TypeScript snippets, and the private study's file inventory.
  Open with `muse.read` when implementing or porting this construction.
