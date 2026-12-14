---
name: motion-canvas
description: Create informative vector animation videos with Motion Canvas 3.17.2 — TypeScript generator-based scenes, signals, 2D components (Rect, Circle, Txt, Code, Latex, Img, Video), layout, voice-over sync, and a real-time preview editor, rendered to video via Vite. Use for explainer/educational animation synced to narration.
---

# Motion Canvas (programmatic vector animation video)

Motion Canvas is a TypeScript library plus editor for informative
vector animations synchronized with voice-overs: animations are
generator functions that `yield*` tweens in sequence, with reactive
signals for values. It is the closest JS analogue to Manim's
explainer-video workflow, with a live preview editor instead of
blind renders.

Pinned version: **@motion-canvas/core + @motion-canvas/2d 3.17.2**
(motion-canvas/motion-canvas commit
`7b91435c301d530351dcf5ebb91dd139c002e405`, MIT; npm latest verified
2026-12-13). Library code is not vendored here.

When to use what: Motion Canvas for narrated explainer vector video
in TypeScript; `manim` for math-heavy Python explainers;
`remotion-*` skills for React-component video; `bang_motion` for
cinematic browser openers; `cartoon_3d_short` for story shorts.

## Project setup

```bash
npm init @motion-canvas@latest   # scaffolds a project (create package)
# or manually:
npm install @motion-canvas/core@3.17.2 @motion-canvas/2d@3.17.2
npm install -D @motion-canvas/ui@3.17.2 @motion-canvas/vite-plugin@3.17.2 vite typescript
```

Project shape (from packages/template): `src/project.ts` exports
`makeProject({scenes: [...]})`, scenes in `src/scenes/*.tsx`,
`vite.config.ts` uses the motion-canvas vite plugin; `npm run dev`
opens the editor preview, rendering/export happens from the editor
(ffmpeg package handles video export).

## Scene authoring

```tsx
import {makeScene2D, Circle, Txt} from '@motion-canvas/2d';
import {createRef, all, waitFor} from '@motion-canvas/core';

export default makeScene2D(function* (view) {
  const circle = createRef<Circle>();
  view.add(<Circle ref={circle} size={240} fill={'#FFC400'} />);
  yield* circle().scale(1.5, 0.6);          // tween over 0.6s
  yield* all(circle().position.x(300, 1),   // parallel tweens
             circle().fill('#FF7A00', 1));
  yield* waitFor(0.5);
});
```

- **Generators are the timeline**: `yield*` runs a tween to
  completion; `all(...)` parallel, `sequence(delay, ...)` staggered,
  `chain(...)` sequential, `loop`, `delay`. Flow helpers live in
  `@motion-canvas/core` (flow/).
- **Signals**: component props are signals — `createSignal`,
  `createComputed`, `createEffect`; tween any signal with
  `signal(value, duration, ease)`. Refs via `createRef<T>()`, call
  `ref()` to access.
- **2D components** (packages/2d): `Node`, `Layout`, `Rect`,
  `Circle`, `Line`, `Path`, `Polygon`, `Bezier`/`CubicBezier`/
  `QuadBezier`/`Spline`, `Txt`, `Code`/`CodeBlock` (syntax-highlighted
  code animation), `Latex`, `Img`, `Video`, `SVG`, `Icon`, `Grid`,
  `Camera`. Layout props: `layout`, `direction`, `gap`, `padding`,
  `alignItems`, `justifyContent` (flexbox-like).
- **Tweening**: easing functions and `tween(duration, callback)`,
  `map`, `clamp`, interpolation of numbers/colors/vectors
  (core tweening/). Default easing is easeInOutCubic-ish; pass
  explicit timing functions for character.
- **Transitions** between scenes (core transitions/): slide, fade,
  zoom transitions via `yield* slideTransition(...)` at scene start.
- **Voice-over sync**: audio track in the editor; `waitUntil(event)`
  time events edited in the UI, so narration beats drive the
  animation. This is the headline workflow — design scenes around
  time events, not hardcoded durations, when narration exists.
- **Meta/editor**: scene variables editable in the editor UI
  (core meta/); rendering settings (resolution, fps, exporter) live
  in project meta, default export via ffmpeg to MP4.

## Pitfalls

- Forgetting `yield*` — a tween created but not yielded never runs;
  the scene just skips it. Every animation step must be yielded
  (directly or inside `all`/`sequence`).
- Mutating a ref before the node is added to the view; add first,
  then tween.
- Hardcoding durations against narration instead of `waitUntil`
  time events — re-recording voice-over then desyncs everything.
- Signal vs value confusion: `circle().position.x()` reads,
  `circle().position.x(300, 1)` tweens; plain assignment
  `circle().position.x(300)` jumps instantly.
- Editor-only state (time events, meta) lives in project files —
  keep them in version control with the scenes.
- Version skew between core/2d/ui/vite-plugin: pin all four to the
  same version (3.17.2).

See `references/api.md` for the verified package inventory.
