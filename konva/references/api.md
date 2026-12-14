# Konva 10.14.0 API inventory

Verified 2026-12-12 against konvajs/konva commit
`b836e3c6a0cdda3995e67a6f8a3acf62213e820b` (`package.json` version
10.14.0, `src/` tree, README loading section). Pinned CDN bundle
`https://cdn.jsdelivr.net/npm/konva@10.14.0/konva.min.js` returned
HTTP 200.

## Package entry points (package.json exports)

- `konva` — full build, default export `Konva`, types `lib/index.d.ts`
- `konva/lib/*` — per-module imports (minimal bundle via
  `konva/lib/Core`, shapes via `konva/lib/shapes/<Name>`, filters via
  `konva/lib/filters/<Name>`)
- `konva/canvas-backend`, `konva/skia-backend`, `konva/napi-backend` —
  Node.js rendering backends (need `canvas`, `skia-canvas`, or
  `@napi-rs/canvas` installed separately)
- UMD bundle `konva.min.js` exposes global `Konva`

## Core classes (src/)

Stage, Layer, FastLayer, Group, Shape, Node, Container, Canvas,
Context, Animation, Tween, DragAndDrop, PointerEvents, Factory,
Util, Validators, Global (`Konva.version`, `Konva.setCanvasBackend()`,
`Konva.getCanvasBackend()`).

## Shapes (src/shapes/)

Arc, Arrow, Circle, Ellipse, Image, Label, Line, Path, Rect,
RegularPolygon, Ring, Sprite, Star, Text, TextPath, Transformer,
Wedge.

## Filters (src/filters/)

Blur, Brighten, Brightness, Contrast, Emboss, Enhance, Grayscale,
HSL, HSV, HueSaturation, Invert, Kaleidoscope, Mask, Noise,
Pixelate, Posterize, RGB, RGBA, Sepia, Solarize, Threshold.
Filters require `node.cache()` before they render.

## Key methods

- Tree: `stage.add(layer)`, `layer.add(node)`, `node.destroy()`,
  `node.moveToTop()`, `node.zIndex()`, `stage.find('.name' | '#id')`
- Attrs: `node.x()` / `node.x(v)`, `node.setAttrs({...})`,
  `node.getAttr(name)`, `node.setAttr(name, value)`
- Draw: `layer.batchDraw()`, `stage.batchDraw()`, `node.cache()`,
  `node.clearCache()`
- Events: `node.on('click tap dragstart dragmove dragend
  transformstart transform transformend mouseover mouseout', fn)`,
  `stage.getPointerPosition()`, `node.getRelativePointerPosition()`
- Drag: `draggable: true`, `dragBoundFunc(pos)`
- Transform: `new Konva.Transformer()`, `tr.nodes([node])`,
  `tr.nodes([])`, `boundBoxFunc`, `enabledAnchors`, `rotateEnabled`
- Animation: `new Konva.Tween({ node, duration, ...attrs, easing })`,
  `node.to({...})`, `new Konva.Animation(fn, layer)`,
  `Konva.Easings.*`
- Export: `stage.toDataURL({ pixelRatio, mimeType, quality })`,
  `node.toDataURL(...)`, `stage.toJSON()`,
  `Konva.Node.create(json, containerId)`, `toBlob()` in workers
- Images: `Konva.Image.fromURL(url, cb)`, `image` attr with a loaded
  `HTMLImageElement` (CORS required for export)

## Related packages

- `react-konva` — React binding
- `vue-konva` — Vue binding
- Polotno — commercial design-editor SDK by the Konva maintainers
  (not part of this skill; separate purchase/licence)
