# img2threejs — Released history detail: 1.5.x

Full entry-by-entry text for 1.5.2, 1.5.1, and 1.5.0, as released. Statements
of what is current or default describe that release's date, not today;
`CHANGELOG.md` states what superseded them, and `CHANGELOG-HISTORY.md` is the
index.

## [1.5.2] — 2026-08-25

**Theme: a clip that exists is not a clip that plays.** Rigging failures in 1.5.1 were not "the
animation looks slightly wrong" — they were total and silent: eleven clips held actions, the mixer
held state, buttons dispatched, nothing moved. Two separate bugs each produced a plausible scene
with zero motion, and neither was visible in code review. This release turns the pipeline distilled
from that build into executable modules and gates.

### Added

**The animation pipeline — `forge/stage5_rig/`**
- `clip_features.py`: the §1 measurement vocabulary (duration, travel, rise, speed, handRange,
  footRange, headRise, scaleDelta, poseReturn) sampled at N = 25, the §2 classifier, §3 naming with
  the `inferred` honesty flag, and the §4 loop rule. `scaleDelta` is a tripwire, not a descriptor:
  a non-zero value means the source rig scales joints, which changes what R2 may legally do to skin
  weights, and it is surfaced before anything else proceeds.
- **The loop rule is corrected, and the old one is pinned as a regression test.** 1.5.1 used "a clip
  that neither travels nor rises can repeat seamlessly", which contradicted its own data —
  `idle-gesture` travels 0.121H, six times the idle threshold, and is correctly loopable. Loop is
  now `poseReturn ≤ 0.5°` **and** `‖hip(T) − hip(0)‖ ≤ 0.01H`. A host that cannot measure
  `poseReturn` gets `loop = None`, never a defaulted `false` — "measured, does not loop" and
  "nobody looked" are different answers.
- `skin_conditioning.py`: proximity weight blending for characters built from overlapping parts.
  Dense accumulation before mixing, buffered writes so the result is order-independent, a uniform
  grid hash at one cell per radius (≤ 27 buckets per query), and interior vertices left
  bit-identical. Coincidence-welding is kept as an executed negative result: it closes one crack and
  leaves 28 frames cracked, because adjacent parts overlap rather than share a rim.
- The R2 trade is stated wherever it runs rather than buried: blending closes holes (974 px in 30
  blobs → 287 px in 15) and makes creases ~16% worse (31,316 px → 36,470 px). A hole shows the
  background, a crease shows skin. A later stage must not "fix" the crease count by disabling it.
- `action_design.py`: §R4 target bands, topology-driven chain resolution (arms, legs and spine
  resolved without reading a single joint name), the medial/lateral gate that catches a mirrored
  rig, gait as a phase machine with real stance/swing intervals, and `foot_slide` — the gate that
  catches a gait reading as "floaty" or "skating" while being hard to name by eye.
- `rig_gates.py`: the G1–G10 runner. **A gate whose input is absent reports `unevaluated`, never a
  pass**, and any unevaluated gate makes the whole report not-ok.
- `emit_animation_runtime.py`: emits the R1/R5 runtime as TypeScript — identity bind in attached
  mode, display offset from mesh bounds alone, `refreshTickers()` for lazily-built characters, the
  explode-offset order around the tick loop, and the controller contract. A clip whose loop was
  never measured emits `LoopOnce` with a comment saying so, never a silent `LoopRepeat`.
- `docs/pipelines/character-rigging-animation-1.5.2.md` (the derivation and the failure log),
  `forge/stage5_rig/CONTRACT_1.5.2.md` (module map and payload shape) and
  `grimoire/readiness/animation_contract.md` (the routing file read at Stage R).

### Fixed

- **§R4's limb bands were unsatisfiable as written, and the implementation proved it.** §1 defines
  `handRange`/`footRange` as world-space ranges; under that definition a forward-travelling gait
  gives `footRange ≈ travel` and `handRange ≈ travel + swing`, so no speed lands in the stated
  `0.15H–0.25H` / `≈ travel/2` bands. The limb bands are hip-relative and now say so; the global
  features stay world-space, the only frame the §2 classifier is meaningful in.
- `footRange ≈ travel / 2` compared two different quantities: `travel / 2` is the step length
  between alternating footfalls, `footRange` is a positional range. The `≈` is read as ±30%.

## [1.5.1] — 2026-08-22

### Added

- Add code-only skin and cloth material profiles with validation for engine clamps, folded
  uniforms, and sheen configuration.
- Label multipart GLB nodes from measured bounds while keeping semantic assignments explicitly
  provisional until render confirmation.
- Add executed-geometry gates for flat-colour vertex regions and swept-arc bend, span, and taper,
  plus required semantic-region declarations in render-profile v2.

### Fixed

- Deduplicate `SKILL.md` into one continuous reconstruction loop so every host loads one canonical
  sequence of gates.
- Bound all three axes in the SDF quad pass, preventing out-of-range and aliased cell reads at the
  sampling-grid boundary.

## [1.5.0] — 2026-08-12

**Theme: The Character Update.** A character stops being a stylized approximation. A skeleton is
derived from the component tree and bound to real `SkinnedMesh` geometry, hair gets its own
subsystem spanning all five stages, and left/right becomes an importable constant instead of a
comment. Every gate added here traces to a regression that was measured, not imagined.

This release supersedes the unreleased `1.4.4-beta.1`/`1.4.4-beta.2` line and the `v1.5-beta` tags.
`1.4.4` was never published as a stable version.

### Added

**Animation-ready rigs — new `forge/stage5_rig/`**
- Derive a validated `RigSpec` from the component tree rather than authoring a skeleton beside it,
  so the bones cannot drift from the geometry they drive. A generated humanoid is 61 components and
  49 bones (pelvis, 3 spine, 2 clavicle, 8 arm, 6 leg, head, neck, 30 digit phalanges).
- Emit the bone hierarchy parents-first, one shared `THREE.Skeleton`, exactly one vertex-weight
  helper, and bind every skinned component as a `THREE.SkinnedMesh`. `root.userData.rig` reports
  `bound` honestly rather than asserting it. Enforced: `|Σw − 1| < 1e-5`, every `skinIndex` in
  range, no zero-weight-sum vertex, bone lookup through a `Map`.
- `root.updateMatrixWorld(true)` before constructing the `Skeleton`, because `calculateInverses()`
  reads each bone's current world matrix and those inverses are what cancel the rest pose. Built in
  the wrong order it captures identity matrices and every vertex is displaced by its bone's offset
  at rest — measured, not assumed.
- Add `forge/stage5_rig/geodesic_skinning.py`: weights from distance measured *through the solid*
  on a voxel grid with 26-connectivity and true step lengths, so falloff does not bias along grid
  axes. A vertex no bone can reach is reported, never quietly pinned to the nearest bone in space.
- Add `forge/stage5_rig/validate_rig_payload.py`, which proves structural payload integrity only.
  Pose stress, dynamic bounds and visual likeness remain separate gates, and this is stated rather
  than implied.
- Add canonical humanoid proportions (`forge/stage2_spec/humanoid_proportions.py`) and reachable
  character sub-routes.

**Hair — a subsystem spanning all five stages**
- Replace the single `ellipsoid` that was the entirety of hair generation. Full contract, every
  measurement behind it, and every stated non-goal: `docs/HAIR_PIPELINE.md`.
- Add `forge/_shared/scalp_field.py`: signed distance to a skull built as a stack of ellipse rings,
  derived from the head component rather than authored twice. The sign is exact; the magnitude is a
  first-order estimate that errs toward pushing further, which is the safe direction.
- Add `forge/stage1_intake/extract_hair_evidence.py`, which finally writes the
  `faceLandmarks.hairline` slot that has existed unfilled since v1.2, and measures banded coverage,
  highlight-band position and root-to-tip luminance delta. Views never seen are reported as
  `notObserved` instead of authored as if measured.
- Add `forge/stage2_spec/hair_profile.py`: the hairstyle schema and its validation. Roots bind to
  the scalp as `(u, v)`; an absolute root position is a hard error, which makes the recorded
  "mass slides off the skull" failure structurally impossible rather than a matter of care.
- Add `standProud` as a component property, enforced by an emitted per-vertex clearance march
  (`applyStandProud`). This generalises `hug` out of the hand-written showcase demo and into the
  skill. `maxPush` is required, not optional: an uncapped march walks inner vertices through the
  target and out the far side.
- Add `forge/stage4_review/scalp_exposure.py`, a HARD gate that finds bald patches geometrically
  before anything is rendered. Silhouette IoU is blind to them (only ~11% of figure cells lie on the
  outline) and interior difference cannot separate them from a colour shift. It counts only hair
  *outside* the skull — a nearest-neighbour test passes the failing build, because those vertices
  were still nearby, merely sunk below the surface.
- Add `forge/stage4_review/hair_gate.py`, separating hard failures (a bald patch, always wrong) from
  soft signals (a coverage shortfall, often the right compromise) so the two stop being answered the
  same way. A shortfall never authorises widening the masses on its own.
- Add a `hair.human.code-only` material profile requiring no maps, and a `rootTipGradient` vertex
  colour ramp that runs along the mass's own axis rather than world Y.

**Left and right**
- Add `forge/_shared/chirality.py`. `CHARACTER_LEFT_SIGN` is derived, not chosen: with `forward: +Z`,
  Y up and a right-handed frame, the character's own left is `+X`. It is a constant because a comment
  cannot be imported and two checkouts had already diverged on it.
- `validate_chirality` is a hard spec-time gate naming the actual relation between a pair
  (`rotation` / `translation` / `unrelated`) instead of reporting "mismatch". A pair built by negating
  x *and* z is a 180° rotation, and rotation preserves handedness, so both limbs come out the same
  hand. Fixing that moved the humanoid's hand region 46% closer to the reference in front.
- `chirality.medial_lateral_bias` catches what a pair test structurally cannot: a pair that is wrong
  the *same* way on both sides is still a perfect mirror of itself. Threshold `0.025` is calibrated
  against measured reference feet (`+0.0403`, `+0.0579`) — the first guess of `0.05` would have made
  the gate blind to the defect it was written for.

**Review gates**
- Add `forge/stage4_review/interior_difference.py`: appearance difference *inside* the silhouette,
  banded by height, and required per visual pass. Silhouette IoU reads ~11% of figure cells, so a
  finished face and the same model with its face deleted both scored `0.8803`, and adding an entire
  mouth moved it `-0.0002` — in the wrong direction. An outline metric must not be the signal a
  correction loop optimises for interior work.
- Add the Divine Eye fitting loop (`forge/stage4_review/fit_params.py`), connecting deterministic
  parameter-to-render callbacks to bounded, gate-aware optimisation with explicit provenance.
- Add per-feature correction, self-intersection, turntable, attachment-anchor, joint-loop,
  pairwise-penetration and geometry-integrity gates.
- Add the Python ↔ Three.js render bridge and render profile v2, with capture-readback validation.
- Add `forge/stage4_review/compare_region_passes.py`, which blocks per-region claims that paired
  browser diagnostic passes do not support.

**Material pipeline**
- Add region crop admission, PBR extraction and registry resolution
  (`material_region_analysis.py`, `forge/materials/reference.py`), the spec hand-off
  (`apply_material_analysis.py`), the deterministic camera/crop/microscope plan (`material_views.py`),
  the per-region comparator, bounded material feedback, cross-pass compatibility, and a blocking
  `material_gate.py`. The registry never decides from colour alone; an ambiguous or low-confidence
  region stays `probe`/`request-input`.

**Build**
- Add the `tapered-sweep` primitive: `rx`/`rz` vary per station and framing uses parallel transport,
  because `extrudePath`'s Frenet frames flip 180° at an inflection. Nothing that came to a point
  could be built before, so hair locks, horns and tails were assembled from constant-radius pieces
  that read as noodles. The validator warns when stations do not actually taper.
- Add SDF primitives and subdivision surfaces capped to tessellation tiers, UV unwrap, visual-hull
  carving, morph targets and quadric decimation.

**Intake**
- Add the camera-fitting solver, `probe_glb.py` (provenance, bounds, scene inventory and a
  conservative semantic-readiness assessment), and semantic decomposition.
- Add optional isolated SAM2 / MediaPipe / Depth Anything V2 evidence adapters
  (`run_vision_adapter.py`). They never approve a pass and never supply geometry.
- Add a pure-stdlib baseline JPEG decoder with an explicit fallback for unsupported
  progressive/12-bit/CMYK modes, removing the macOS-only `sips` dependency for common inputs.

**Workflow**
- Add a repository-local mandatory workflow checklist, resume gate, and evidence-backed step
  tracking under `.img2threejs/state.json`, with `generic`, `character` and `cs2` profiles inserting
  their required intake gates in order.
- Add per-pass and total correction ceilings derived from `reviewHistory`; `forge/next.py` hard-stops
  when either limit is reached.
- Add fail-closed pipeline routing (`forge/_shared/pipeline_routing.py`): below a confidence of
  `0.82` the track resolves to `request-input` rather than guessing between weapon and character.
- Add an executable CS2 review CLI and profile-specific CS2/character checklist gates.
- Add explicit suitability, projection-route, and material-evidence decisions to every profile.

### Changed
- Resolve the hair strategy question open since v1.2. `plane-card` is rejected for hair: it needs an
  alpha texture this skill cannot emit. The default representation tier is `shell`, not locks —
  measured on the reference GLB, hair surface roughness is 0.00338 against a torso control of
  0.00312, so its hair is a smooth shell with all strand detail in textures. `tube` and `box` are
  rejected for hair as well.
- Exclude `hair`, `detail`, `decal` and `panel` roles from geodesic skinning. The field measures
  distance through the solid, so on the test fixture a crown vertex takes 8.1% neck weight through
  the skull and shears against it under rotation. Rigid components are excluded from the returned
  weights, not merely noted beside them.
- Give the primitive list one owner. `generate_threejs_factory.py` kept its own copy of
  `VALID_PRIMITIVES`; a primitive present in one list and absent from the other did not error, it
  was silently rewritten to `box`.
- Keep progressive-disclosure references while making CS2 intake, deterministic review gates,
  self-correction, multi-angle review, part coverage, and action-ready validation explicit router
  requirements.
- Order each pass as build, render, Tier 1, multi-angle, deterministic pass check, profile review,
  AI review, and sync.
- Make regeneration action-aware so `refine-code` cannot overwrite the artifact it must repair,
  and reject spec paths that disagree with local state.
- Make the material aliases, CS2 vocabularies and spec-search examples English-only; the dataset
  vocabulary stays bilingual by design.
- Resolve the companion showcase through `IMG2THREEJS_SHOWCASE_ROOT` instead of an absolute path, and
  remove machine-specific paths from the shipped skill. Research distillations stay local.

### Fixed
- Let a `tapered-sweep` station collapse to a real point. A ring of radius zero still carried
  coincident vertices and zero-area triangles, so a sweep ended in a blunt cap the width of
  floating-point noise — and the taper warning would have passed it.
- Resolve the instanced-cluster base primitive through the shared subdivision helper, so emitted
  helpers and geometry calls cannot drift at that seam.
- Read the version front-matter key the release tooling actually writes.
- Score an empty IoU/edge union as `0`, not `1`, and treat inverted or tiny foreground masks as
  unusable evidence rather than a perfect match.

### Known limits at this release
Stated because a schema reads exactly like a working feature:
- There is no `hairProfile` → `componentTree` compiler. The schema is validated; a spec still authors
  its hair components directly.
- `scalp_exposure` measures spec-derived points while the clearance march displaces vertices at
  runtime, so the gate does not measure the geometry that ships. Moving the march into Python at
  build time is the largest improvement still available in that subsystem.
- Lock-tier hair parameters and every hair gate threshold are derived, not measured, and report
  themselves as such. No multipart GLB with separated hair geometry exists to calibrate against.
- `BoneSpec.ik` exists in the schema and nothing populates it. Pose-sweep gating is not implemented.
- Hair dynamics and strand-level hair are permanently out of scope: a single image carries no motion,
  and this pipeline emits no textures or alpha.
