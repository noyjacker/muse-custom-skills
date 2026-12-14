---
name: animejs
description: Build web animations with Anime.js (juliangarnier/anime, v5) — animate, createTimeline, stagger, createScope, onScroll, createDraggable, splitText, scrambleText, SVG drawable/motionPath/morphTo, WAAPI, springs and easings for CSS, SVG, HTML, Canvas2D, WebGL and plain JS objects. Use when the user asks for Anime.js, animejs, or a timeline/stagger/scroll/draggable/text/SVG animation and Anime.js fits better than plain CSS or WAAPI.
---

# Anime.js

Installed 2026-12-12 at Noy's order from https://github.com/juliangarnier/anime
at commit `bfe397900d3a6309f39c82213e82b86d54a9b0bb` (package `animejs`
5.0.1, MIT, Julian Garnier). Upstream ships a library, not a `SKILL.md`, so
this skill wraps the verified v5 API surface from that commit. Full docs:
https://animejs.com/documentation — check them when an option is not covered
here instead of guessing, and never mix in v3 syntax (`anime({...})`,
`targets:`, `easing:`) or v4-only assumptions without checking the v5
release notes.

## Decide whether Anime.js is the right tool

- Use plain CSS transitions or `@starting-style` for a simple hover, press,
  color, or mount fade. Do not add a dependency for that.
- Reach for Anime.js when the work needs a sequenced timeline, stagger
  across many targets, function-based values, scroll sync, draggable with
  physics, split or scrambled text, SVG line drawing or motion paths,
  animating plain JS objects (counters, canvas, WebGL uniforms), or precise
  playback control (seek, reverse, alternate, loop, callbacks).
- Pair this skill with the `animate` and `animation_performance` skills for
  the motion decisions themselves: whether it should animate at all,
  duration and easing choice, interruption, and reduced motion. Anime.js is
  the engine, not the taste.

## Install it in the project

- Prefer the npm package in a bundled project: `npm install animejs`, then
  import named ES modules. Pin or record the version actually installed and
  report it, because the API changed across v3, v4, and v5.
- Import only what the code uses so bundlers can tree-shake, or use a
  subpath export for a single module, for example `animejs/timeline`,
  `animejs/animation`, `animejs/text`, `animejs/svg`, `animejs/waapi`,
  `animejs/easings/spring`, or `animejs/adapters/three`.
- For a single static HTML file with no build step, load the UMD bundle from
  a CDN pinned to an exact version, for example
  `https://cdn.jsdelivr.net/npm/animejs@5.0.1/dist/bundles/anime.umd.min.js`,
  or use an ES module import from the same pinned version. Never use an
  unpinned `latest` URL in delivered work.
- Verify the install by importing it and checking the exported `version`
  value or by running the page, not by assuming the package resolved.

## Core animation

- Call `animate(targets, params)` with a CSS selector, an element, a
  NodeList, an array of targets, or a plain JS object as the target.
- Animate transform shorthands `x`, `y`, `z`, `rotate`, `scale`, `skew` and
  `opacity` before layout properties. Animating `width`, `height`, `top`,
  or `left` forces layout and paint on every frame.
- Give a tween a plain end value, a `{ from, to }` object, a `{ from }`
  object to animate from a value into the current one, a `[from, to]` pair,
  or a function `(target, index, targets) => value` for per-target values.
- Set timing with `duration` and `delay` in milliseconds, `ease` as a named
  ease such as `outQuad`, `inOutQuint`, `outBack(1.7)`, or a `cubicBezier()`,
  `steps()`, `spring()`, or custom function value.
- Control playback with `loop` (a count or `true`), `alternate`, `reversed`,
  `autoplay`, `playbackRate`, and `loopDelay`. Keep the returned animation
  instance when the UI needs `play()`, `pause()`, `reverse()`, `seek()`,
  `restart()`, or `revert()`.
- Use callbacks `onBegin`, `onUpdate`, `onLoop`, `onComplete`, and `onRender`
  for side effects, and keep heavy work out of `onUpdate` because it runs
  every frame.

```js
import { animate, stagger } from 'animejs';

animate('.square', {
  x: 320,
  rotate: { from: -180 },
  duration: 1250,
  delay: stagger(65, { from: 'center' }),
  ease: 'inOutQuint',
  loop: true,
  alternate: true,
});
```

## Stagger

- Use `stagger(step, options)` as a `delay` or value to offset targets in
  sequence. Options include `from` (`first`, `center`, `last`, `random`, an
  index, or coordinates), `grid: [cols, rows]` for two-dimensional waves,
  `axis`, `reversed`, `ease`, and `start`.
- Keep the total stagger span in check. A 65 ms step across 40 items adds
  about 2.5 seconds before the last item starts, which reads as broken in
  UI even when it looks good in a demo.

## Timelines

- Build sequences with `createTimeline(params)` and chain
  `.add(targets, params, position)`, `.label(name, position)`, and
  `.call(callback, position)`.
- Place steps with an absolute millisecond position, `+=100` or `-=100`
  relative offsets, `<` for the previous step's end, `<<` for its start,
  `<<+=250` relative to its start, a label name, or `stagger(...)` for
  staggered positions.
- Put shared `duration` and `ease` in the timeline `defaults` instead of
  repeating them on every step.
- Treat a timeline as one controllable unit for scroll sync, scrubbing, and
  play or pause from UI controls.

```js
import { createTimeline, stagger } from 'animejs';

createTimeline({ defaults: { duration: 600, ease: 'outCubic' } })
  .add('.title', { y: [24, 0], opacity: [0, 1] })
  .add('.card', { y: [32, 0], opacity: [0, 1] }, stagger(80))
  .add('.cta', { scale: [0.95, 1], opacity: [0, 1] }, '-=200');
```

## Scope and cleanup

- Wrap component animations in `createScope({ root, defaults, mediaQueries })`
  and register them inside `.add(scope => { ... })` so selectors stay inside
  the component root and everything can be torn down together.
- Call `scope.revert()` on unmount or teardown. In React, create the scope
  in an effect with the component ref as `root` and return the revert as the
  effect cleanup. Skipping cleanup leaks animations and listeners, and
  double-mounting in development then plays everything twice.
- Register reusable interactions with `scope.add('methodName', fn)` and call
  them through `scope.methods` so hover and click handlers share the same
  scoped targets and defaults.
- Use the scope `mediaQueries` option to gate motion on
  `prefers-reduced-motion` and viewport size, and always ship a gentler
  reduced-motion variant: keep opacity, drop large translation and rotation.

## Scroll, draggable, text, and SVG

- Drive an animation or timeline from scroll with `onScroll({ target,
  container, enter, leave, sync, repeat, onEnter, onLeave, onUpdate })` and
  pass the observer as the `autoplay` value. Use `sync` for scrubbed
  progress and plain enter or leave callbacks for play-once reveals. Test
  with the real scroll container, not only the window.
- Make elements draggable with `createDraggable(target, { container, x, y,
  snap, containerPadding, releaseEase, onGrab, onDrag, onRelease })`. Keep
  the container bounds explicit so a drag cannot throw an element off
  screen, and check touch behavior on a real narrow viewport.
- Split text with `splitText(target, { lines, words, chars })`, animate the
  returned `lines`, `words`, or `chars`, and keep the original text
  accessible. Splitting rewrites the DOM, so revert it on teardown and never
  split text the user must select or copy while it is split.
- Reveal text with `scrambleText` for a terminal or decode effect, and keep
  it short. Long scrambles on body copy hurt readability.
- Draw SVG strokes with `svg.createDrawable`, move along a path with
  `svg.createMotionPath`, and morph shapes with `svg.morphTo`. Confirm the
  path geometry in the rendered page, because viewBox scaling changes what
  the numbers mean visually.
- Animate a value continuously, such as a cursor follower, with
  `createAnimatable(target, { x: 500, y: 500, ease: 'out(3)' })` and then
  call its property setters with new values instead of creating a new
  animation on every pointer move.
- Use `waapi.animate(targets, params)` when the animation must run on the
  compositor through the Web Animations API, and `createTimer(params)` for a
  pure timing loop with callbacks and no animated property.
- Reach for `utils` helpers such as `utils.$`, `utils.set`, `utils.random`,
  `utils.clamp`, `utils.lerp`, `utils.mapRange`, `utils.round`, and
  `utils.shuffle` instead of hand-rolling them, and `createSpring` or
  `spring()` when a gesture needs physical motion with velocity.

## Verify the result

- Run the page or component and watch the animation, or capture frames at
  several timestamps when working headless. A clean import and no console
  error do not prove the motion looks right.
- Check the start state, the end state, and one mid-animation frame. Confirm
  targets end exactly where the design needs them and nothing is left with a
  stray inline transform or opacity.
- Test interruption: trigger the animation twice quickly, reverse it, and
  unmount mid-flight. Confirm there is no jump, no doubled animation, and
  no leftover listener.
- Test with `prefers-reduced-motion` enabled and on a narrow viewport.
- Report the Anime.js version used, what was animated, and what was actually
  observed. Say plainly when only a code check was possible and the motion
  itself was not seen.

## Available connectors

- No connector is needed for this skill. It works on local project files and
  the public `animejs` package.

## References

- Read [references/api.md](references/api.md) for the verified v5 export
  map, subpath imports, ease names, and the upstream example index.
- Upstream source and license: https://github.com/juliangarnier/anime and
  `LICENSE.md` beside this file. Documentation:
  https://animejs.com/documentation
