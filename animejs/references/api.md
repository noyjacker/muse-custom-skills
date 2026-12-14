# Anime.js v5 API map

Verified 2026-12-12 against https://github.com/juliangarnier/anime at commit
`bfe397900d3a6309f39c82213e82b86d54a9b0bb`, package `animejs` 5.0.1, MIT.
This is a map of the public surface, not a copy of the documentation. The
full documentation lives at https://animejs.com/documentation

## Main entry exports

- Animation: `animate`, `JSAnimation`
- Timeline: `createTimeline`, `Timeline`
- Timer: `createTimer`, `Timer`
- Animatable: `createAnimatable`, `Animatable`
- Draggable: `createDraggable`, `Draggable`
- Scope: `createScope`, `Scope`
- Scroll: `onScroll`, `ScrollObserver`
- Layout: `createLayout`, `AutoLayout`
- Engine: `engine`, `globals`, `version`
- Easings: `eases`, `easings`, `cubicBezier`, `steps`, `linear`, `irregular`,
  `spring`, `createSpring`, `Spring`
- Utils namespace and named helpers: `utils`, `$`, `stagger`, `random`,
  `shuffle`, `clamp`, `lerp`, `mapRange`, `round`, `roundPad`, `padStart`,
  `padEnd`, `wrap`, `snap`, `damp`, `set`, `get`, `remove`, `sync`,
  `parseColor`, `createSeededRandom`, `randomPick`, `keepTime`,
  `cleanInlineStyles`, `degToRad`, `radToDeg`
- SVG namespace: `svg.createDrawable`, `svg.createMotionPath`, `svg.morphTo`,
  also exported at the top level as `createDrawable`, `createMotionPath`,
  and `morphTo`
- Text namespace: `text.splitText`, `text.scrambleText`, `text.split`, and
  `text.TextSplitter`, with `splitText`, `scrambleText`, `split`, and
  `TextSplitter` also exported at the top level
- WAAPI namespace: `waapi.animate`, `WAAPIAnimation`

## Subpath imports

- `animejs/timer`, `animejs/animation`, `animejs/timeline`,
  `animejs/animatable`, `animejs/draggable`, `animejs/scope`,
  `animejs/engine`, `animejs/events`, `animejs/layout`, `animejs/utils`,
  `animejs/svg`, `animejs/text`, `animejs/waapi`, `animejs/adapters`,
  `animejs/adapters/three`
- `animejs/easings`, `animejs/easings/eases`, `animejs/easings/linear`,
  `animejs/easings/steps`, `animejs/easings/irregular`,
  `animejs/easings/cubic-bezier`, `animejs/easings/spring`

## Ease names

- Families: `in`, `out`, `inOut`, each combined with `Quad`, `Cubic`,
  `Quart`, `Quint`, `Sine`, `Circ`, `Expo`, `Bounce`, `Back`, or `Elastic`,
  for example `outQuad`, `inOutQuint`, `outExpo`
- Parameterised forms: `out(3)`, `inOut(3)`, `outBack(1.7)`,
  `outElastic(1, .3)`
- Factories: `cubicBezier(x1, y1, x2, y2)`, `steps(n)`, `linear(...)`,
  `irregular(...)`, `spring({ mass, stiffness, damping, velocity, bounce,
  duration })`

## Shared parameter names

- Timing: `duration`, `delay`, `loopDelay`, `loop`, `alternate`, `reversed`,
  `autoplay`, `playbackRate`, `frameRate`, `playbackEase`
- Tween: `ease`, `modifier`, `composition` (`none`, `replace`, `blend`),
  `keyframes`
- Callbacks: `onBegin`, `onBeforeUpdate`, `onUpdate`, `onLoop`, `onPause`,
  `onComplete`, `onRender`
- Value forms: end value, `{ from }`, `{ to }`, `{ from, to }`, `[from, to]`,
  function `(target, index, targets) => value`, `stagger(...)`

## Upstream examples worth copying patterns from

- `examples/stagger` and `examples/advanced-grid-staggering` for stagger
  grids and waves
- `examples/timeline-seamless-loop`, `examples/timeline-50K-stars`, and
  `examples/clock-playback-controls` for timelines and playback control
- `examples/animatable-follow-cursor` for `createAnimatable`
- `examples/draggable-playground` and the two draggable carousel examples
  for `createDraggable`
- `examples/onscroll-sticky` and `examples/onscroll-responsive-scope` for
  `onScroll` with scope media queries
- `examples/text` for split, scramble, and hover text effects
- `examples/svg-line-drawing` and `examples/svg-graph` for drawable paths
- `examples/canvas-2d` and `examples/threejs` for animating plain objects
  and WebGL scenes, with `animejs/adapters/three` for Three.js
- `examples/auto-layout` for `createLayout`
- `examples/layered-css-transforms` and `examples/additive-fireflies` for
  composition and additive blending

## Version notes

- Coming from v4, read the v5 release notes at
  https://github.com/juliangarnier/anime/releases before porting code.
- Coming from v3, follow the v3 to v4 migration guide at
  https://github.com/juliangarnier/anime/wiki/Migrating-from-v3-to-v4 first.
  The v3 global `anime({...})` call and `targets` or `easing` parameter
  names do not exist in v5.
