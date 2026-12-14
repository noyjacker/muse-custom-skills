# Install note

- Installed 2026-12-12 at Noy's order: "Pasang skill
  https://github.com/ManimCommunity/manim"
- Upstream is the Manim Community library (commit
  `637c86fd63af247eee6adde55fb9280a8e2ac422`, package `manim` 0.22.1,
  MIT, Python >= 3.11) and contains no `SKILL.md`, so this skill was
  written locally from the verified API surface (`pyproject.toml`,
  PyPI metadata, `manim/` package inventory). Inspected via GitHub
  API/raw files instead of a full clone.
- Installed at `~/workspace/custom-skills/manim/` with a
  byte-identical mirror at `~/.agents/skills/manim/`: `SKILL.md`,
  `skill.yaml`, `references/api.md`, this note, and upstream
  `LICENSE`.
- The Python package itself was NOT pip-installed by this step;
  install per project/venv with `pip install manim==0.22.1` when Noy
  asks for a Manim render. System state on this VM at install time:
  Python 3.12.3, ffmpeg present, Pango present, LaTeX absent
  (`MathTex`/`Tex` need TeX Live; `Text` works without it).
- This is Manim Community, not 3b1b manimlib; APIs differ.
- Installing this skill grants no standing authorisation to render,
  publish, or upload a video.

## Update 2026-12-12: LaTeX ready (TinyTeX)

At Noy's order ("Iya siapkan sekalian"), TinyTeX (TeX Live 2026,
pdfTeX 1.40.29) was installed into `~/.TinyTeX` (home, so it
survives VM replacement; an apt install into /usr would not), plus
`tlmgr install dvisvgm standalone babel-english preview xcolor
graphics-def pgf` — the packages Manim's default MathTex template
needs (standalone class, babel english, amsmath, amssymb) and the
dvisvgm converter. Verified by rendering
`~/workspace/manim-playground/mathtex_demo.py` (Euler identity,
Gaussian integral, quadratic formula) to a 720p30 MP4 with frames
visually checked.

Render commands using MathTex must put TinyTeX on PATH:
`PATH="$HOME/.TinyTeX/bin/x86_64-linux:$PATH" .venv/bin/manim render ...`
Add more LaTeX packages with `tlmgr install <pkg>` using the same
PATH. Note: the TinyTeX installer's tar step printed ownership
warnings in this sandbox but extracted fully; latex/pdflatex/tlmgr
all work.
