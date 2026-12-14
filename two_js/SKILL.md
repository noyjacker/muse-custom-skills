---
name: two-js
description: Draw and animate 2D vector graphics with Two.js 0.8.26 — renderer-agnostic API (SVG, Canvas2D, WebGL) with shapes (rectangle, circle, star, path, curve, text), groups, anchors/vertices editing, SVG import, and update-loop animation for generative art and interactive illustration.
---

# Two.js (2D vector drawing)

Two.js is a renderer-agnostic 2D drawing API: the same scene graph
renders to SVG, Canvas2D, or WebGL. Built for generative art,
interactive illustration, and shape animation where SVG output or
vertex-level path control matters.

Pinned version: **two.js 0.8.26** (jonobr1/two.js commit
`47dc4f43974fc439a5f74bb800362a17bd5779e4`, MIT; npm latest verified
2026-12-13). Library code is not vendored here.

When to use what: Two.js for vector shapes/paths with SVG export;
`konva` for interactive canvas editors (drag/transform/export PNG);
`proton` for particles; `animejs` to animate DOM/SVG attributes.

## Install

```bash
npm install two.js@0.8.26
```

```js
import Two from "two.js";   // ESM, build/two.module.js; types src/two.d.ts
```

Browser global: `build/two.min.js` (global `Two`).

## API

```js
const two = new Two({fullscreen: true, autostart: true,
                     type: Two.Types.svg}).appendTo(document.body);
const rect = two.makeRectangle(two.width / 2, two.height / 2, 50, 50);
rect.fill = "#FFC400"; rect.stroke = "#222222"; rect.linewidth = 4;
two.bind("update", (frameCount) => { rect.rotation += 0.01; });
```

- **Constructors**: `new Two({width, height, fullscreen, autostart,
  type: Two.Types.svg|canvas|webgl, fitted, ratio})`,
  `.appendTo(el)`, `.play()/.pause()`, `.update()`, `.clear()`,
  events `update`, `render`, `resize`, `pause`, `play`.
- **Shape factories**: `makeLine`, `makeArrow`, `makeRectangle`,
  `makeRoundedRectangle`, `makeCircle`, `makeEllipse`, `makeStar`,
  `makePolygon`, `makeArcSegment`, `makeCurve` (through points),
  `makePath` (anchors), `makePoints`, `makeText`, `makeGroup`,
  `makeLinearGradient`, `makeRadialGradient`, `makeTexture`.
- **Shape props**: `position` (Vector), `rotation`, `scale`,
  `fill`, `stroke`, `linewidth`, `opacity`, `visible`, `cap`,
  `join`, `dashes`, `closed`, `curved`, `automatic` (curve
  smoothing), `vertices` (Anchor list — edit `.x/.y` and control
  handles for morphing), `translation` alias.
- **Groups**: `two.makeGroup(...)` / `group.add(...)`, nested
  transforms; `two.scene` root group; `shape.addTo(group)`,
  `shape.remove()`.
- **SVG import**: `two.load(url, callback)` imports sanitized SVG
  (stylesheets/active content stripped; external images need an
  explicit option); `two.interpret(domNode)` for trusted DOM
  without sanitizing — only on content you control.
- **Animation**: no built-in tweening — drive props in
  `bind("update")` or pair with `animejs`/`shifty` tweening plain
  values and applying them each frame.

## Pitfalls

- Renderer differences: SVG gives DOM nodes (inspectable, slower at
  thousands of shapes); WebGL is fastest but some features differ —
  choose per scene size and test the chosen renderer.
- `fullscreen: true` resizes with window; shapes positioned once
  won't recenter — handle `resize` event.
- Vertex editing needs `shape.vertices` anchors; after manual
  changes ensure the path flags (`closed`, `curved`) still match
  intent.
- `interpret()` on untrusted SVG is an XSS hole; use `load()`
  (sanitized) for anything external.
- Text rendering/font loading differs by renderer; preload fonts
  before measuring.
- Cleanup: `two.pause()`, unbind update handlers, remove the
  renderer DOM node on teardown.
