---
name: proton
description: Create particle effects with Proton (proton-engine 7.1.5) — emitters, Rate/Span, initializers (Radius, Life, Velocity, Body), behaviours (Color, Alpha, Gravity, Cyclone, Attraction), zones, and Canvas/DOM/WebGL/Pixi renderers for flames, fireworks, snow, explosions in browser games and pages.
---

# Proton (particle engine)

Proton is a lightweight particle animation engine: emitters spawn
particles with randomized initial properties, behaviours modify
them over their lifetime, and a renderer draws them to canvas, DOM,
WebGL, EaselJS, or PixiJS.

Pinned version: **proton-engine 7.1.5** (drawcall/Proton commit
`b4fdef5e5416d70a788978bec0fb4a1be26514b4`, MIT; npm latest verified
2026-12-13; package renamed from `proton-js` to `proton-engine`).
Library code is not vendored here. A 3D variant exists as
three.proton (separate repo, not this skill).

When to use what: Proton for particle systems; `konva` for
interactive canvas objects; `two_js` for vector drawing;
`animejs`/`motion` for DOM UI animation.

## Install

```bash
npm install proton-engine@7.1.5
```

```js
import Proton, {Emitter, Rate, Span, Radius, Life, Velocity,
                Color, Alpha, CanvasRenderer} from "proton-engine";
```

Browser global build: `proton.web.min.js` from the package build.

## Core model

```js
const proton = new Proton();
const emitter = new Emitter();
emitter.rate = new Rate(new Span(10, 20), 0.1); // 10-20 particles / 0.1s
emitter.addInitialize(new Radius(1, 12));
emitter.addInitialize(new Life(2, 4));           // seconds
emitter.addInitialize(new Velocity(3, new Span(0, 360), "polar"));
emitter.addBehaviour(new Color("#FFC400", "#FF7A00"));
emitter.addBehaviour(new Alpha(1, 0));
emitter.p.x = canvas.width / 2;
emitter.p.y = canvas.height / 2;
emitter.emit(5);                                  // emit for 5 seconds
proton.addEmitter(emitter);
proton.addRenderer(new CanvasRenderer(canvas));
```

- **Span** is the central concept: `new Span(min, max)` random range,
  `Span.getSpan(...)`; used for rate, life, velocity, radius, color
  ("random"), etc. Master Span and most effects follow.
- **Initializers** (src/initialize): `Radius`, `Life`, `Velocity`
  (polar/linear), `Mass`, `Body` (image/sprite), `Position` (within
  a zone).
- **Behaviours** (src/behaviour): `Alpha`, `Color`, `Scale`,
  `Rotate`, `Gravity`, `Force`, `Attraction`, `Repulsion`,
  `RandomDrift` (Brownian), `Cyclone` (vortex), `GravityWell`,
  `Collision`, `CrossZone` (die/bounce at zone bounds).
- **Zones** (src/zone): `PointZone`, `LineZone`, `RectZone`,
  `CircleZone`, `ImageZone` — spawn areas and boundaries.
- **Renderers** (src/render): `CanvasRenderer`, `DomRenderer`
  (hardware-accelerated), `WebGLRenderer` (best for tens of
  thousands of particles and for `Body`+`Color` together),
  `PixelRenderer`, `EaselRenderer`, `PixiRenderer`, custom renderer
  for any scene graph.
- **Emitter control**: `emitter.emit(seconds?)` / `stopEmit()`,
  `emitter.preEmit(seconds)` to pre-warm (snow/rain already falling
  on load), `emitter.removeAllParticles()`.
- **Engine**: `proton.update()` in your loop (or internal clock),
  `proton.fps = 60` to cap on high-refresh displays,
  `Proton.USE_CLOCK` toggles Euler integration accuracy,
  `proton.destroy()` on teardown.

## Pitfalls

- Particle count explosions: rate × life = steady-state count;
  compute it before shipping (10-20 per 0.1s × 4s life ≈ 600 alive).
  Cap for mobile GPUs.
- `Body` images + `Color` tinting on CanvasRenderer is slow/wrong —
  README directs to WebGLRenderer for that combination.
- Forgetting to stop/destroy on route change leaks rAF loops and
  canvases; always `proton.destroy()` in cleanup.
- Canvas size/DPR: size the canvas backing store for
  devicePixelRatio or particles look blurry; handle resize by
  updating emitter position and renderer.
- Reduced motion / performance: gate heavy particle backgrounds
  behind `prefers-reduced-motion` and visibility (pause when tab
  hidden or off-screen).
