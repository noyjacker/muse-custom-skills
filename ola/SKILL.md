---
name: ola
description: Smoothly interpolate numbers in real time with Ola 1.2.2 — a tiny library where you set target values and read values that ease toward them asynchronously, ideal for cursor-follow, sensor smoothing, and game/UI values that should glide instead of jump.
---

# Ola (real-time number interpolation)

Ola tracks numeric values and interpolates them toward targets over
time. You `set()` where a value should go; reading it gives the
current in-between value. No tween objects, no callbacks — polling
the value in your render loop is the whole API.

Pinned version: **ola 1.2.2** (franciscop/ola commit
`b269059c570405421acfcc55c84b3347cbeb0674`, MIT; npm latest verified
2026-12-13). Library code is not vendored here.

When to use what: Ola for continuously-retargeted values (mouse
follow, smoothing noisy input, ambient motion); `shifty`/`animejs`
for scheduled tweens with easing curves and completion; `motion`
for React UI.

## Install

```bash
npm install ola@1.2.2
```

```js
import Ola from "ola";
```

CDN: `https://cdn.jsdelivr.net/npm/ola@1.2.2` (global `Ola`).

## API

```js
const pos = Ola({x: 0, y: 0});        // object of numbers
const heater = Ola(20);               // single number -> {value: 20}
const heights = Ola([0, 0, 0, 0]);    // array of numbers
const motor = Ola({angle: 180}, 1000); // second arg: transition ms (default 300)

pos.set({x: 100, y: 100});            // retarget; eases over the duration
pos.x = 50;                           // direct assignment also retargets
heater.value = 25;
heights[1] = 120;
pos.set({x: 200}, 3000);              // per-set duration; sticks for later sets

// Read in your loop — value is mid-flight until it settles:
function frame() {
  ball.style.transform = `translate(${pos.x}px, ${pos.y}px)`;
  requestAnimationFrame(frame);
}
```

- Retargeting mid-flight is the point: each `set` starts easing
  from the current value, so rapid updates (mousemove) produce
  smooth lagging motion with no queue buildup.
- Many instances are cheap; arrays of thousands of values are a
  documented use case.
- Keep magnitudes reasonable (README: under `Number.MAX_VALUE / 10`).

## Pitfalls

- No completion callback or promise — if you need "when done", use
  a tween library instead; Ola is for values that may never settle.
- Reading immediately after `set` returns the old value (async by
  design); don't assert equality right after setting.
- Mixing `Ola(20)` (`.value`) and object style in one codebase —
  pick one.
- The easing shape is fixed; for custom curves/springs use
  `shifty` or `motion`.
- Polling with `setInterval` in examples; prefer
  `requestAnimationFrame` and stop the loop when values settle and
  nothing else animates (battery/CPU).
- Respect `prefers-reduced-motion` for cursor-follow effects: snap
  values instantly instead of gliding.
