---
name: lottie-web
description: Play After Effects / Bodymovin JSON animations on the web with lottie-web 5.13.0 — loadAnimation with svg/canvas/html renderers, play/pause/segments/speed/direction control, frame scrubbing for scroll or hover interactions, events, and text replacement. Use for animated icons, loaders, empty states, onboarding illustrations, and micro-interactions exported from After Effects or LottieFiles.
---

# Lottie for Web (Bodymovin player)

Lottie renders After Effects animations exported as JSON (via the
Bodymovin plugin) natively in the browser as SVG, canvas, or HTML.
Use it when the animation already exists as a Lottie JSON — animated
icons, loaders, success checkmarks, onboarding art, empty states.
Do not hand-author complex Lottie JSON from scratch for a new design;
for code-driven motion use the `animejs` skill (DOM/SVG), `konva`
(interactive canvas objects), or `bang_motion` (cinematic openers).
Simple hand-written Lottie JSON (a few shape layers, keyframed
transforms) is feasible for demos and tests — see the format notes in
`references/api.md`.

Pinned version: **lottie-web 5.13.0** (airbnb/lottie-web commit
`bede03d25d232826e0c9dca1733d542d8a7754fb`, MIT). Library code is not
vendored here; install per project. Note the upstream repo is in
maintenance mode (last commit 2024-11); the format itself is stable
and the same JSON plays on Android/iOS/React Native Lottie players.

## Loading

npm:

```bash
npm install lottie-web
```

```js
import lottie from 'lottie-web';
// lighter builds (smaller, fewer features):
import lottie from 'lottie-web/build/player/lottie_light';        // svg only, no expressions/masks-heavy features
import lottie from 'lottie-web/build/player/lottie_svg';
import lottie from 'lottie-web/build/player/lottie_canvas';
```

CDN (single HTML file, UMD global `lottie`), always version-pinned:

```html
<script src="https://cdn.jsdelivr.net/npm/lottie-web@5.13.0/build/player/lottie.min.js"></script>
<!-- light svg-only build, ~55% smaller: -->
<script src="https://cdn.jsdelivr.net/npm/lottie-web@5.13.0/build/player/lottie_light.min.js"></script>
```

Build choice: full `lottie` supports svg+canvas+html renderers,
expressions, masks, effects. `lottie_light` is svg-only without
expressions and some effects — use it for typical icon/loader JSON
after verifying the specific animation renders identically; fall back
to full when layers go missing. `lottie_canvas` / `lottie_html` pin
one renderer. Worker builds (`lottie_worker`) render off-main-thread
via a worker script; only worth it for many/heavy animations.

## Basic playback

```js
const anim = lottie.loadAnimation({
  container: document.getElementById('anim'), // element to render into
  renderer: 'svg',          // 'svg' (default) | 'canvas' | 'html'
  loop: true,               // true | false | number of loops
  autoplay: true,
  path: 'animation.json',   // OR animationData: {...} (mutually exclusive)
  name: 'hero',             // optional, for global control by name
});
```

- `animationData` is mutated by the player; deep-clone it
  (`JSON.parse(JSON.stringify(data))`) before reusing the same object
  for multiple `loadAnimation` calls, especially with repeaters.
- `assetsPath` when the JSON references external images; embedded
  base64 images need nothing but bloat the JSON.
- `initialSegment: [startFrame, endFrame]` to play a slice.
- `rendererSettings`: `preserveAspectRatio` (svg/canvas, e.g.
  `'xMidYMid slice'` to cover-crop), `progressiveLoad`,
  `hideOnTransparent`, `viewBoxOnly`, `className`; canvas adds
  `clearCanvas`, `dpr`, `context`.
- The container needs explicit size (CSS width/height or aspect-ratio);
  the SVG scales to it. Set `aria-hidden` on decorative animations and
  provide a text alternative for meaningful ones.

## Controlling an animation

Instance methods (from `index.d.ts` AnimationItem):

- `play()`, `pause()`, `stop()`, `togglePause()`, `destroy()`
- `goToAndStop(value, isFrame)`, `goToAndPlay(value, isFrame)` —
  value in frames or milliseconds; also accepts a marker name string
- `setSpeed(speed)`, `setDirection(1 | -1)`, `setLoop(bool)`
- `playSegments([start, end] | [[s,e],...], forceFlag)`,
  `setSegment(init, end)`, `resetSegments(forceFlag)`
- `getDuration(inFrames)`, `setSubframe(bool)` (smooth interpolation
  between frames; default on), `resize()`, `hide()` / `show()`
- Properties: `totalFrames`, `frameRate`, `currentFrame`,
  `isPaused`, `isLoaded`, `playCount`

Global player methods: `lottie.play(name?)`, `pause`, `stop`,
`setSpeed`, `setDirection`, `destroy(name?)`, `setQuality('low' |
'medium' | 'high' | number)`, `setIDPrefix(prefix)` (avoid SVG id
collisions when embedding the same animation repeatedly),
`searchAnimations()` (auto-load elements with `data-animation-path`),
`registerAnimation(element, data)`, and
`updateDocumentData(path, documentData, index)` for replacing text
layer content at runtime.

Events via `anim.addEventListener(name, cb)` (returns an unsubscribe
function): `DOMLoaded`, `data_ready`, `config_ready`, `loaded_images`,
`enterFrame` (`{currentTime, totalTime, direction}`), `drawnFrame`,
`loopComplete` (`{currentLoop, totalLoops, direction}`), `complete`,
`segmentStart`, `data_failed`, `error`, `destroy`.

## Interaction patterns

- **Hover icon:** `autoplay:false, loop:false`; on mouseenter
  `setDirection(1); play()`, on mouseleave `setDirection(-1); play()`
  for a reversible micro-interaction. Guard against re-triggering
  mid-flight if the design needs it.
- **Scroll scrub:** `autoplay:false`; on scroll compute progress
  0..1 and `goToAndStop(progress * (totalFrames - 1), true)`.
  Throttle with requestAnimationFrame; use `setSubframe(true)` for
  smoothness. Respect `prefers-reduced-motion`: show a static frame
  (`goToAndStop` a representative frame) instead of scrubbing/looping.
- **Click burst / success:** play a segment once
  (`playSegments([0, 40], true)`), listen `complete` to swap state.
- **Loader:** loop a segment; on finish `playSegments` the outro
  segment then `complete` → hide. Never loop forever without a
  timeout/fallback UI.
- **Performance:** pause offscreen animations with
  IntersectionObserver (`anim.pause()` / `anim.play()`); `destroy()`
  on unmount (React/Vue cleanup) or listeners and RAF loops leak;
  prefer canvas renderer for many simultaneous instances, svg for
  crisp scaling and DOM-inspectable output; keep JSON small (shape
  layers over image layers, trim unused assets) and gzip in
  production.
- **Color theming:** recolor at runtime by walking
  `anim.renderer.elements` or by editing the JSON fill colors before
  load; simpler and safer is preprocessing the JSON object (find
  `ty:'fl'` fill items, replace `c.k`) then passing `animationData`.

## Pitfalls

- Missing layers/effects in `lottie_light` — expressions, some masks
  and effects need the full build. Verify per animation.
- Reusing one `animationData` object across instances without cloning.
- Container with zero height → invisible animation (SVG collapses).
- `path` JSON fetched cross-origin needs CORS; inline
  `animationData` avoids the fetch entirely.
- Text layers render with the viewer's fonts unless converted to
  shapes in AE; check font availability or use `updateDocumentData`.
- Duplicate SVG ids when the same animation is embedded many times —
  `lottie.setIDPrefix()` per instance group.
- Autoplay with sound: Lottie audio needs an `audioFactory` and a
  user gesture; default to silent.

See `references/api.md` for the verified type surface and the minimal
hand-written JSON format.
