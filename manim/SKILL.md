---
name: manim
description: Create mathematical and explanatory animations with Manim Community 0.22.1 (Python) — Scene/Mobject model, Create/Transform/Fade animations, Axes and graphs, MathTex/Text, ValueTracker updaters, 3D scenes, and CLI rendering to MP4/GIF/PNG at quality presets. Use for math explainer videos, algorithm visualizations, animated diagrams, and 3Blue1Brown-style content.
---

# Manim Community (math animation engine)

Manim is a Python framework for precise, programmatic explanatory
animations — the 3Blue1Brown style: shapes draw themselves, equations
transform into each other, graphs morph. You write a `Scene` subclass
whose `construct()` method choreographs Mobjects (mathematical
objects) with animations, then render to video.

Pinned version: **manim 0.22.1** (ManimCommunity/manim commit
`637c86fd63af247eee6adde55fb9280a8e2ac422`, MIT; PyPI latest verified
2026-12-12). This is Manim **Community** edition — not Grant
Sanderson's personal `manimlib` (3b1b/manim), whose API differs
(`ShowCreation` there is `Create` here). Library code is not vendored
in this skill.

When to use what: Manim for rendered explainer video (offline MP4);
`bang_motion` for browser motion graphics that play live; `animejs`
for DOM animation; `cartoon_3d_short` for cartoon story shorts;
`konva` for interactive canvas editing.

## Install and system dependencies

```bash
pip install manim==0.22.1        # Python >= 3.11
```

System requirements beyond pip:

- **ffmpeg** — required for video output.
- **LaTeX** (TeX Live / MiKTeX) — required only for `MathTex`/`Tex`.
  Plain `Text` renders via Pango and needs no LaTeX. A `typst`
  extra exists (`pip install "manim[typst]"`) for Typst math.
- **Cairo + Pango** system libraries for pycairo/manimpango wheels;
  on Debian/Ubuntu: `libcairo2-dev libpango1.0-dev` if wheels fail.
- Optional extras: `manim[gui]`, `manim[jupyterlab]`.

On this VM (checked 2026-12-12): Python 3.12, ffmpeg present, Pango
present, **LaTeX absent** — so `Text` works, `MathTex` will fail
until TeX Live is installed. Say so plainly instead of letting a
render crash mid-way; offer the `Text`/Typst path or installing
TeX Live per task.

## Minimal scene

```python
from manim import *

class Hello(Scene):
    def construct(self):
        title = Text("Halo Sobat HAHA!", font_size=64, color=YELLOW)
        circle = Circle(radius=1.5, color=ORANGE, fill_opacity=0.5)
        self.play(Write(title))
        self.play(Create(circle))
        self.play(circle.animate.shift(RIGHT * 2).scale(1.5))
        self.wait(1)
```

Render:

```bash
manim render -qm scene.py Hello        # -ql low 480p, -qm 720p, -qh 1080p, -qk 4k
manim render -qm --format=gif scene.py Hello
manim render -qm -s scene.py Hello     # save last frame as PNG
manim render -qm -a scene.py           # all scenes in file
```

Output lands in `media/videos/<file>/<quality>/`. Useful flags:
`--fps`, `-r W,H` resolution, `--transparent` (alpha, .mov/webm),
`-n start,end` render an animation range, `--media_dir`,
`--disable_caching`. Config file `manim.cfg` or `config` object in
code (`config.pixel_width`, `config.frame_rate`,
`config.background_color`) for project defaults — including vertical
1080x1920 for Shorts/Reels: `config.pixel_width = 1080;
config.pixel_height = 1920` (frame coordinate height stays 8 units,
width scales accordingly).

## Core model

- **Scene** — `self.add(mob)`, `self.remove(mob)`,
  `self.play(anim1, anim2, run_time=..., rate_func=...)`,
  `self.wait(seconds)`, `self.next_section(name)` for sectioned
  output. `MovingCameraScene` for camera pan/zoom
  (`self.camera.frame.animate...`), `ThreeDScene` for 3D,
  `ZoomedScene` for picture-in-picture zoom.
- **Mobjects** — geometry (`Circle`, `Square`, `Rectangle`,
  `Triangle`, `Polygon`, `Line`, `Arrow`, `Dot`, `Arc`, `Annulus`,
  `Star`, `RoundedRectangle`), text (`Text`, `MathTex`, `Tex`,
  `MarkupText`, `Paragraph`, `Code`), graphing (`Axes`, `NumberLine`,
  `FunctionGraph`, `ParametricFunction`, `BarChart`, `NumberPlane`,
  `ComplexPlane`, `PolarPlane`), `Table`, `Matrix`, `Graph`,
  `VectorField`/`StreamLines`, SVG (`SVGMobject`, `ImageMobject`),
  3D (`Sphere`, `Cube`, `Cone`, `Cylinder`, `Torus`, `Surface`,
  `ThreeDAxes`). Group with `VGroup` (vector) / `Group` (any);
  position with `shift`, `move_to`, `next_to`, `to_edge`, `to_corner`,
  `align_to`, `arrange`, `scale`, `rotate`, `set_color`, `set_fill`,
  `set_stroke`, `set_opacity`, `set_z_index`.
- Coordinates: frame is 14.22 x 8 units by default (16:9), origin
  center, `UP/DOWN/LEFT/RIGHT/ORIGIN` constants, `UL/UR/DL/DR`
  corners. Colors: named constants (`YELLOW`, `ORANGE`, `BLUE`,
  `TEAL`, `RED`, gradients via `color_gradient`) or hex strings.

## Animations

- Creation: `Create`, `Write`, `DrawBorderThenFill`, `Uncreate`,
  `AddTextLetterByLetter`
- Fading: `FadeIn` (with `shift=`), `FadeOut`, `FadeTransform`
- Transform: `Transform(a, b)`, `ReplacementTransform(a, b)`,
  `TransformMatchingTex`, `TransformMatchingShapes`, `MoveToTarget`
  (after `mob.generate_target()`), `.animate` syntax for method
  animation: `mob.animate.shift(UP).set_color(RED)` with
  `rate_func`/`run_time` via `self.play(..., run_time=2)`
- Indication: `Indicate`, `Circumscribe`, `Flash`, `FocusOn`,
  `Wiggle`, `ApplyWave`
- Movement: `MoveAlongPath`, `Rotate`, `Homotopy`
- Composition: `AnimationGroup`, `LaggedStart`, `Succession`,
  `lag_ratio` for staggered groups
- Rate functions: `smooth` (default), `linear`, `rush_into`,
  `rush_from`, `there_and_back`, `wiggle`, `exponential_decay`,
  `ease_in_out_*` family in `manim.utils.rate_functions`
- Numbers: `DecimalNumber`, `Integer`, `Variable`, `ChangingDecimal`,
  `Count` style via `ValueTracker` + `always_redraw`

## Updaters and dynamic scenes

```python
tracker = ValueTracker(0)
label = always_redraw(lambda: DecimalNumber(tracker.get_value()).next_to(dot, UP))
self.add(label)
self.play(tracker.animate.set_value(10), run_time=3)
```

`mob.add_updater(lambda m, dt: ...)` for per-frame logic;
`always_redraw(func)` rebuilds a mobject each frame — powerful but
expensive, keep the rebuilt object small. Clear updaters
(`mob.clear_updaters()`) before transforming the same object.

Graphs: `axes = Axes(x_range=[0,10,1], y_range=[0,100,10])`,
`curve = axes.plot(lambda x: x**2, color=YELLOW)`,
`axes.get_area(curve)`, `axes.get_T_label`, dots via
`axes.c2p(x, y)` coordinate conversion; animate with
`Create(curve)` or tracker-driven `always_redraw`.

3D: `ThreeDScene`, `self.set_camera_orientation(phi=75*DEGREES,
theta=-45*DEGREES)`, `self.begin_ambient_camera_rotation(rate=0.1)`,
`Surface(lambda u, v: ...)`, `ThreeDAxes`. OpenGL renderer
(`--renderer=opengl`) for interactive preview windows; Cairo
renderer (default) for final file output.

## Workflow guidance

- Iterate at `-ql` (480p) or `-qm`; render final at `-qh`/`-qk`
  only when the choreography is locked. Use `-s` frame saves to
  check composition without full renders, and extract frames with
  ffmpeg to verify a render visually before delivering.
- One scene class per beat; keep `construct()` readable as a script:
  setup → reveal → transform → hold (`self.wait`) → exit. Holds
  matter: viewers need time to read equations.
- Text sizes: `font_size` ~36-48 body, 64+ titles; `MathTex` scales
  with `scale()`; use `tex_to_color_map` to color equation parts.
- Deterministic layout: prefer `next_to`/`arrange`/`to_edge` over
  absolute coordinates so aspect-ratio changes (vertical export)
  degrade gracefully; re-check framing after changing resolution.
- Caching: Manim caches partial movie files; `--disable_caching`
  when a stale segment is suspected. `media/` grows fast — clean
  `media/videos` partials between projects.
- Voice-over: render silent, mux narration with ffmpeg afterwards
  (or `manim-voiceover` plugin if installed per project); time
  `self.wait()`/`run_time` to the narration beats.

## Pitfalls

- `MathTex` without LaTeX installed → hard failure; check first.
- Community vs 3b1b manimlib API mixups (`ShowCreation`, old config
  flags) — this skill is Community 0.22.1 only.
- Forgetting `ReplacementTransform` vs `Transform`: after
  `Transform(a, b)`, `a` remains on screen morphed; after
  `ReplacementTransform`, `b` replaces `a`. Pick deliberately or
  objects duplicate.
- Updaters left attached fight later animations — clear them.
- `always_redraw` with heavy objects tanks render time.
- Text with custom fonts needs the font installed system-wide
  (Pango); check with `fc-list` before blaming Manim.
- Long renders: estimate from frame count (duration x fps) and
  quality; report progress on slow renders instead of going silent.

See `references/api.md` for the verified module inventory.
