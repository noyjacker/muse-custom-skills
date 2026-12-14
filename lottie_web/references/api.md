# lottie-web 5.13.0 API reference

Verified 2026-12-12 against airbnb/lottie-web commit
`bede03d25d232826e0c9dca1733d542d8a7754fb` (`package.json` version
5.13.0, `index.d.ts`, README player section, `build/player/` listing).
Pinned CDN bundles returned HTTP 200:
`https://cdn.jsdelivr.net/npm/lottie-web@5.13.0/build/player/lottie.min.js`
(305,704 bytes) and `.../lottie_light.min.js` (168,394 bytes).

## Builds (build/player/)

- `lottie.js` / `lottie.min.js` — full: svg + canvas + html renderers,
  expressions, masks, effects
- `lottie_light.js` — svg only, no expressions, subset of effects
- `lottie_svg.js`, `lottie_canvas.js`, `lottie_html.js` — single renderer
- `lottie_light_canvas.js`, `lottie_light_html.js` — light single renderer
- `lottie_worker.js`, `lottie_canvas_worker.js` — web-worker rendering
- `cjs/`, `esm/` — module builds for bundlers

npm main entry: `./build/player/lottie.js`; types: `./index.d.ts`.

## loadAnimation config (AnimationConfig)

Required: `container` (Element). One of `path` (URL to JSON) or
`animationData` (object). Optional: `renderer` ('svg' | 'canvas' |
'html'), `loop` (boolean | number), `autoplay`, `name`,
`initialSegment` ([number, number]), `assetsPath`,
`rendererSettings`, `audioFactory`.

rendererSettings:
- svg: `preserveAspectRatio`, `progressiveLoad`, `hideOnTransparent`,
  `viewBoxOnly`, `viewBoxSize`, `title`, `description`, `className`,
  `imagePreserveAspectRatio`, `focusable`, `filterSize`
- canvas: `preserveAspectRatio`, `progressiveLoad`, `clearCanvas`,
  `context`, `dpr`, `className`, `imagePreserveAspectRatio`
- html: `hideOnTransparent`, `className`, `imagePreserveAspectRatio`

## AnimationItem

Properties: `name`, `isLoaded`, `currentFrame`, `currentRawFrame`,
`firstFrame`, `totalFrames`, `frameRate`, `frameMult`, `playSpeed`,
`playDirection`, `playCount`, `isPaused`, `autoplay`, `loop`,
`renderer`, `animationID`, `assetsPath`, `timeCompleted`,
`segmentPos`, `isSubframeEnabled`, `segments`.

Methods: `play`, `pause`, `stop`, `togglePause`, `destroy`,
`goToAndStop(value, isFrame?, name?)`, `goToAndPlay(...)`,
`setSegment(init, end)`, `resetSegments(forceFlag)`,
`playSegments(segments, forceFlag?)`, `setSpeed(speed)`,
`setDirection(1 | -1)`, `setLoop(bool)`, `setSubframe(bool)`,
`getDuration(inFrames?)`, `hide()`, `show()`, `resize(w?, h?)`,
`includeLayers(data)`, `addEventListener(name, cb)` (returns
unsubscribe), `removeEventListener(name, cb?)`, `triggerEvent`.

Events: `drawnFrame`, `enterFrame`, `loopComplete`, `complete`,
`segmentStart`, `destroy`, `config_ready`, `data_ready`, `DOMLoaded`,
`error`, `data_failed`, `loaded_images`.

## LottiePlayer (global)

`loadAnimation`, `play(name?)`, `pause(name?)`, `stop(name?)`,
`setSpeed(speed, name?)`, `setDirection(direction, name?)`,
`destroy(name?)`, `searchAnimations(animationData?, standalone?,
renderer?)`, `registerAnimation(element, animationData?)`,
`setQuality(quality)`, `setLocationHref(href)`, `setIDPrefix(prefix)`,
`updateDocumentData(path, documentData, index)`.

TextDocumentData fields: `t` text, `s` size, `f` font, `ca` caps,
`j` justification, `tr` tracking, `lh` line height, `ls` baseline
shift, `fc` fill color [r,g,b] 0..1.

## Minimal hand-written Lottie JSON

Enough for demos/tests without After Effects. Top level:
`v` (version string, e.g. "5.7.4"), `fr` frame rate, `ip`/`op`
in/out frames, `w`/`h` size, `nm` name, `ddd` 0, `assets` [],
`layers` [...].

Shape layer: `ty:4`, `nm`, `sr:1`, `ks` transform, `ao:0`,
`shapes` [...], `ip`, `op`, `st:0`, `bm:0`.
Transform `ks`: `o` opacity, `r` rotation, `p` position, `a` anchor,
`s` scale — each `{a:0, k:value}` static or `{a:1, k:[keyframes]}`
animated. Keyframe: `{t:frame, s:[values], e:[endValues],
i:{x:[...],y:[...]}, o:{x:[...],y:[...]}}` (bezier easing handles),
final keyframe `{t:frame, s:[values]}`.

Shape items: group `ty:'gr'` with `it` array; ellipse `ty:'el'`
(`p` position, `s` size); rect `ty:'rc'` (`p`, `s`, `r` radius);
path `ty:'sh'` (`ks` with `v` vertices, `i`/`o` tangents, `c`
closed); fill `ty:'fl'` (`c` color {a:0,k:[r,g,b,1]} 0..1, `o`
opacity); stroke `ty:'st'` (`c`, `o`, `w` width); group transform
`ty:'tr'`.

Colors are 0..1 RGBA arrays. Keep hand-written JSON to a handful of
layers; anything designed belongs in After Effects / LottieFiles
export, with licence checked before shipping third-party animations.
