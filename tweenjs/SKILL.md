---
name: tweenjs
description: Tween object and CSS properties with TweenJS 1.0.2 (CreateJS) — chainable createjs.Tween steps/actions (to, wait, set, call), Timeline synchronization, Penner Ease functions, looping and tick-based timing, integrating with EaselJS games and canvas apps.
---

# TweenJS (CreateJS tweening)

TweenJS is the CreateJS suite's tweening library: chainable,
deterministic tween steps on any object's numeric properties (and
CSS properties with the css option), designed to integrate with
EaselJS but not dependent on it.

Pinned version: **tweenjs 1.0.2** (CreateJS/TweenJS commit
`6df2b9ce7e68d3d824cc490b67cab2bc3204810a`, MIT; npm latest verified
2026-12-13; upstream quiet since 2023 — stable/legacy). Library
code is not vendored here.

When to use what: TweenJS inside CreateJS/EaselJS projects or when
maintaining them; for new work prefer `animejs` (DOM/SVG timelines),
`shifty` (embeddable core), or `motion` (React).

## Install

```bash
npm install tweenjs@1.0.2
```

Browser: `lib/tweenjs.min.js` from the package, global `createjs`.
Note the npm package name `tweenjs` is this CreateJS library; other
unrelated tween packages exist — verify before installing.

## API

```js
const tween = createjs.Tween.get(myTarget)
  .to({x: 300}, 400, createjs.Ease.quadOut)
  .set({label: "hello!"})
  .wait(500)
  .to({alpha: 0, visible: false}, 1000)
  .call(onComplete);
```

- **Steps** (deterministic, have duration): `.to(props, duration,
  ease)`, `.wait(duration)`. Setting a tween's position always
  yields the same property values — scrubbing is safe.
- **Actions** (no duration, order-guaranteed but not
  time-precise): `.call(fn, params, scope)`, `.set(props)`,
  `.play(tween)`, `.pause(tween)`.
- **Config** in `Tween.get(target, config, override)`:
  `loop`, `useTicks` (ticks instead of ms), `css` (CSS property
  mapping), `ignoreGlobalPause`; third arg `true` removes existing
  tweens on the target.
- **Playback**: `.paused`, `.setPosition(ms)`, `.duration`,
  `createjs.Tween.removeTweens(target)`,
  `createjs.Tween.removeAllTweens()`, global pause via
  `createjs.Ticker.paused` (unless ignoreGlobalPause).
- **Timeline**: `new createjs.Timeline(tweens, labels, config)`
  synchronizes multiple tweens, labels for gotoAndPlay-style
  control (`.gotoAndPlay(label)`, `.gotoAndStop(label)`).
- **Ease**: Penner equations with single-param ratio signature —
  `Ease.linear`, `quadIn/Out/InOut`, `cubic*`, `quart*`, `quint*`,
  `sine*`, `back*`, `circ*`, `bounce*`, `elastic*`, plus
  `Ease.getPowIn/Out/InOut(pow)`, `getBackIn/Out(amount)`,
  `getElasticIn/Out(amplitude, period)`.
- Plugins (src/tweenjs/plugins) extend property handling (e.g.
  CSS, rotation direction).

Ticker: TweenJS advances via `createjs.Ticker` by default; in
non-EaselJS use, ensure the Ticker is running or drive
`Tween.tick(delta)` manually.

## Pitfalls

- Legacy status: no TS types in package, global-namespace style;
  wrap or declare types yourself in TS projects.
- Actions (`call`/`set`) are not deterministic under scrubbing —
  don't put state-critical logic in actions if you seek.
- Multiple tweens on the same target/property fight; use the
  override flag or removeTweens first.
- `useTicks` vs ms confusion when integrating with a game loop —
  pick one time base per project.
- CSS tweening needs `css: true` and only mapped properties;
  transforms are better done on plain objects + manual style
  writes.
