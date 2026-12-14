---
name: shifty
description: Tween numeric values with Shifty 3.0.9, a tiny high-performance TypeScript tweening engine — promise-based tween(), Tweenable playback control, Scene for grouped tweens, standard easing functions and custom cubic-bezier. Use as the animation core inside custom tools/renderers.
---

# Shifty (minimal tweening engine)

Shifty is the least functionality needed to build customizable
animations: it tweens plain numeric objects and calls your `render`
callback each frame. No DOM assumptions — you apply values to
elements, canvas, WebGL, or anything else.

Pinned version: **shifty 3.0.9** (jeremyckahn/shifty commit
`cfef1157a8f9278e7ca4d4e5723c53faad8ed31e`, MIT; npm latest verified
2026-12-13). Library code is not vendored here.

When to use what: Shifty as an embeddable tween core with promises;
`animejs` for full DOM/SVG timelines, stagger, text; `ola` for
continuously-retargeted smoothing; `motion` for React UI.

## Install

```bash
npm install shifty@3.0.9
```

```js
import {tween, Tweenable, Scene, interpolate} from "shifty";
```

UMD build also shipped (`dist/`); types at `dist/index.d.ts`.

## API

```js
const {tweenable} = await tween({
  from: {x: 0, scale: 1},
  to: {x: 200},
  duration: 500,                 // ms
  easing: "easeInOutQuad",       // name, per-property object, or function
  render: ({x, scale}) => {
    el.style.transform = `translateX(${x}px) scale(${scale})`;
  },
});
await tweenable.tween({to: {x: 0}});   // chain on same Tweenable
```

- `tween(config)` → Promise resolving `{tweenable, ...}`; config:
  `from`, `to`, `duration`, `delay`, `easing`, `render`, `start`,
  `step`, `finish` lifecycle hooks.
- `Tweenable` class: `.tween(config)`, `.pause()`, `.resume()`,
  `.stop()`, `.seek(ms)`, `.setConfig()`, `.get()` current state,
  `.isPlaying()`. `Tweenable.easing` registry (renamed from
  `formulas` in v3).
- `Scene`: group Tweenables, play/pause/seek together
  (`scene.tween()`, `scene.isPlaying` getter in v3).
- `interpolate(from, to, position, easing)` one-shot value math.
- `standardEasingFunctions` — Penner set (easeInQuad …
  easeInOutElastic etc.); `setBezierFunction(name, x1, y1, x2, y2)`
  registers custom cubic-bezier easings.
- `processTweens()` / `shouldScheduleUpdate()` for manual frame
  loops (custom renderers, tests, deterministic stepping).

v3 renames to remember: `Tweenable.formulas` → `Tweenable.easing`;
`Scene#play()` → `Scene#tween()`; `Scene#isPlaying()` method →
getter. IE support was dropped after v2.

## Pitfalls

- Values must be numbers; colors/transform strings are your job in
  `render` (compose strings from numeric parts).
- `from` keys define the state shape; adding new keys in later
  `to` without `from` starts them from the current state — be
  explicit to avoid surprises.
- Awaiting a stopped/paused tween: the promise resolves on finish;
  handle cancellation paths in async flows.
- Per-frame `render` allocations kill the performance advantage —
  reuse objects/strings where hot.
- Reduced motion: check `prefers-reduced-motion` and jump to end
  state instead of tweening.
