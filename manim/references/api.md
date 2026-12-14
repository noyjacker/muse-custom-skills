# Manim Community 0.22.1 inventory

Verified 2026-12-12 against ManimCommunity/manim commit
`637c86fd63af247eee6adde55fb9280a8e2ac422` via GitHub API/raw files:
`pyproject.toml` (name `manim`, version 0.22.1, MIT, Python >= 3.11,
console scripts `manim` and `manimce`), PyPI latest 0.22.1, and
`manim/` package listings.

## Dependencies (pyproject)

av, beautifulsoup4, click, cloup, decorator, isosurfaces,
manimpango, mapbox-earcut, moderngl + moderngl-window, networkx,
numpy, pillow, pycairo, pygments, rich, scipy, screeninfo,
skia-pathops, srt, svgelements, tqdm, typing-extensions, watchdog.
Extras: `gui` (dearpygui), `jupyterlab`, `typst`.

System: ffmpeg (video), LaTeX (MathTex/Tex only), Cairo/Pango libs.
This VM 2026-12-12: Python 3.12.3, ffmpeg at /usr/bin/ffmpeg, Pango
present, no latex/pdflatex found.

## Package layout (manim/)

- `animation/` — animation (base), changing, composition, creation,
  fading, growing, indication, movement, numbers, rotation,
  specialized, speedmodifier, transform, transform_matching_parts,
  updaters
- `mobject/` — mobject (base), frame, graph, matrix, table,
  value_tracker, vector_field, logo; subpackages geometry, graphing,
  opengl, svg, text, three_d, types
- `scene/` — Scene, MovingCameraScene, ThreeDScene, ZoomedScene,
  sections
- `renderer/` — Cairo and OpenGL renderers
- `camera/`, `cli/`, `_config/`, `opengl/`, `plugins/`, `templates/`,
  `utils/`, `constants.py`, `timeline.py`, `manager.py`

## CLI essentials

```bash
manim render [OPTIONS] FILE [SCENE...]
  -ql/-qm/-qh/-qp/-qk   quality: 480p/720p/1080p/1440p/2160p
  -s                    save last frame (PNG)
  -a                    render all scenes in file
  --format=mp4|gif|webm|mov|png
  --transparent         alpha background
  -r W,H                resolution    --fps N
  -n A,B                animation range
  --media_dir DIR       output root (default ./media)
  --disable_caching     ignore partial-movie cache
  --renderer=cairo|opengl
manim cfg / manim plugins / manim checkhealth
```

Config: `manim.cfg` file, CLI flags, or `config` object in code
(`config.pixel_width/height`, `config.frame_rate`,
`config.background_color`, `config.quality`). Vertical export:
1080x1920 via config or `-r 1080,1920`.

## Docs

- https://docs.manim.community — reference and tutorials
- https://www.manim.community — project home
- Community edition only; 3b1b manimlib API differs.
