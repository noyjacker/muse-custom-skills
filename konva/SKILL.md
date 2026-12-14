---
name: konva
description: Build interactive HTML5 Canvas graphics with Konva 10.14.0 — scene graph (Stage, Layer, Group, shapes), events, drag and drop, Transformer resize/rotate, Tween/Animation, filters, serialization and PNG export. Use for design editors, whiteboards, diagram tools, canvas games, image annotation, or any draggable/transformable 2D canvas UI.
---

# Konva (HTML5 Canvas scene graph)

Konva is a 2D canvas framework with a retained scene graph: you build a
tree of nodes and Konva handles rendering, hit detection, events, drag
and drop, and transforms. It is the right tool when canvas objects need
to be individually interactive (select, drag, resize, rotate, hover),
which raw Canvas 2D makes you hand-roll. For pure motion graphics with
no per-object interaction, prefer DOM/SVG animation (see the `animejs`
and `bang_motion` skills); Konva shines in editors, whiteboards,
annotation tools, and canvas games.

Pinned version for this skill: **konva 10.14.0** (commit
`b836e3c6a0cdda3995e67a6f8a3acf62213e820b` of konvajs/konva, MIT).
Library code is not vendored here; install per project.

## Loading

npm (bundlers, TypeScript):

```bash
npm install konva
```

```js
import Konva from 'konva';
```

CDN (single HTML file, UMD global `Konva`), always version-pinned:

```html
<script src="https://cdn.jsdelivr.net/npm/konva@10.14.0/konva.min.js"></script>
```

Minimal bundle (tree-shaking): `import Konva from 'konva/lib/Core'`
gives Stage/Layer/FastLayer/Group/Shape plus drag & drop and animation,
but no shapes or filters; add them explicitly, e.g.
`import { Rect } from 'konva/lib/shapes/Rect'` (importing a shape also
registers it on the `Konva` object) and
`import { Blur } from 'konva/lib/filters/Blur'`.

Framework bindings are separate packages: `react-konva` for React,
`vue-konva` for Vue. In React, render declaratively and keep node
instances in refs only for imperative calls (Transformer attach,
export); do not fight React state with direct node mutation.

Node.js/server rendering needs a canvas backend installed manually
(`canvas`, `skia-canvas`, or `@napi-rs/canvas`) plus
`import 'konva/canvas-backend'` (or `skia-backend` / `napi-backend`);
omit the stage `container`. DOM events require a browser. In a Web
Worker Konva draws on OffscreenCanvas; export with `toBlob()`, not
`toDataURL()`.

## Core model

```js
const stage = new Konva.Stage({ container: 'app', width: 800, height: 600 });
const layer = new Konva.Layer();
stage.add(layer);

const rect = new Konva.Rect({
  x: 50, y: 50, width: 160, height: 100,
  fill: '#FFC400', stroke: '#222', strokeWidth: 2,
  cornerRadius: 12, draggable: true,
});
layer.add(rect);
```

- **Stage** wraps a container div; each **Layer** is its own `<canvas>`
  element (plus a hit canvas). Use few layers: one for static
  background, one for interactive content, optionally one for UI
  overlays. Many layers cost memory and compositing.
- **FastLayer** has no hit detection or events; use it for large
  numbers of non-interactive shapes.
- **Group** nests nodes with shared transform; transforms compose down
  the tree (position, scale, rotation, offset, skew).
- Every node accepts the common attribute set: `x`, `y`, `scaleX/Y`,
  `rotation`, `offsetX/Y`, `opacity`, `visible`, `listening`,
  `draggable`, `name`, `id`. Read/write with `node.x()`, `node.x(10)`,
  or `node.setAttrs({...})`; `node.getAttr('x')` for custom attrs.
- After mutating attributes outside an event/animation, call
  `layer.batchDraw()` (or `stage.batchDraw()`) to schedule a redraw;
  inside Konva event handlers and tweens this is automatic.

Shapes shipped: Rect, Circle, Ellipse, Ring, Arc, Wedge, Star,
RegularPolygon, Line (points, `closed`, `tension` for curves), Arrow,
Path (SVG path data), Text, TextPath, Image, Sprite, Label (with Tag),
and Transformer. Custom drawing: `new Konva.Shape({ sceneFunc(ctx) {...},
hitFunc(ctx) {...} })` — always provide `hitFunc` for non-rectangular
custom shapes or hit detection uses the bounding box.

## Events and interaction

- `node.on('click tap', handler)`, `mouseover`, `mouseout`,
  `mousedown`, `touchstart`, `dragstart`, `dragmove`, `dragend`,
  `transformstart`, `transform`, `transformend`, `wheel` on stage.
  Events bubble: `e.target` is the shape, `e.currentTarget` the node
  the handler is attached to; `e.cancelBubble = true` stops bubbling.
- Pointer position: `stage.getPointerPosition()` (stage coordinates);
  convert with `node.getRelativePointerPosition()` for local coords.
- Dragging: `draggable: true`; constrain with
  `dragBoundFunc(pos) { return { x: clamp(pos.x), y: pos.y }; }`
  (absolute coordinates). Snap by rounding inside `dragBoundFunc`.
- Selection/transform: one shared `Konva.Transformer`, attach with
  `tr.nodes([shape])`, detach with `tr.nodes([])`. Configure
  `rotateEnabled`, `enabledAnchors`, `boundBoxFunc` for min/max size.
  On `transformend`, fold `scaleX/scaleY` back into width/height (or
  radius/fontSize) and reset scale to 1 when your data model stores
  real dimensions — this is the classic Konva editor gotcha.
- Click on empty stage area: `stage.on('click tap', e => { if
  (e.target === stage) deselect(); })`.
- Zoom/pan: scale and position the stage (or a root group) around the
  pointer; keep a `scaleBy` factor and clamp total scale. Touch pinch
  needs manual two-pointer handling on stage touch events.

## Text and images

- `Konva.Text` supports `fontFamily`, `fontSize`, `fontStyle`,
  `align`, `lineHeight`, `wrap`, `ellipsis`. Measure with
  `text.width()` / `text.height()` after setting attrs. Editing text
  is done with an absolutely-positioned HTML textarea overlay synced
  to the text node position/scale, hidden on commit — Konva has no
  built-in text editor.
- Images: `Konva.Image.fromURL(url, img => layer.add(img))` or preload
  with `new window.Image()` and `image` attr. For export via
  `toDataURL`, cross-origin images need CORS (`crossOrigin =
  'anonymous'` and a CORS-enabled server) or the canvas taints and
  export throws.
- Filters (`Konva.Filters.Blur`, `Grayscale`, `Brighten`, `Contrast`,
  `HSL`, `Pixelate`, `Noise`, `Sepia`, `Invert`, `Posterize`,
  `Threshold`, `Emboss`, `Kaleidoscope`, `Mask`, `RGB/RGBA`, `Enhance`,
  `Solarize`, `HueSaturation`, `HSV`, `Brightness`) require caching:
  `node.cache(); node.filters([Konva.Filters.Blur]); node.blurRadius(5);`
  Re-cache after size/content changes; cached nodes ignore live
  attribute changes until re-cached.

## Animation

- `new Konva.Tween({ node, duration, x, y, opacity, easing:
  Konva.Easings.EaseInOut, onFinish })` then `.play()`; also
  `node.to({ x, y, duration, easing })` shortcut.
- `new Konva.Animation(frame => { ... }, layer)` for per-frame logic;
  `frame.timeDiff` for delta-based motion. Start/stop with
  `.start()` / `.stop()`; an Animation redraws its layer each frame,
  so keep animated nodes on their own layer.
- For timeline-style choreography of node attributes, driving Konva
  attrs from the `animejs` skill (animate a plain object, apply in
  `onUpdate`, `batchDraw`) composes well.

## Export and persistence

- `stage.toDataURL({ pixelRatio: 2, mimeType: 'image/png' })` for
  raster export; `node.toDataURL(...)` crops to a node. Hide
  Transformer/selection UI before exporting, restore after.
- `stage.toJSON()` / `Konva.Node.create(json, 'container')` for
  serialization. Custom `sceneFunc` shapes and image bitmaps do not
  round-trip through JSON — store your own document model (plain data:
  id, type, attrs) and rebuild nodes from it; treat Konva as the view,
  not the database. This is the architecture every serious Konva
  editor uses.
- Performance: `listening: false` on decorative shapes, `perfectDrawEnabled:
  false` on filled+stroked shapes, cache complex static groups,
  `hitStrokeWidth` to widen thin-line hit areas instead of thick
  visible strokes, and destroy nodes (`node.destroy()`) rather than
  leaking removed shapes. `stage.find('.name')` / `stage.find('#id')`
  selectors exist but keep your own id map for hot paths.

## Pitfalls

- Forgetting `batchDraw()` after external state changes (shape moved
  in data but not on screen).
- Transformer scale not folded back into dimensions, so saved sizes
  drift after reload.
- Tainted canvas from non-CORS images breaking `toDataURL`.
- Text width measured before the webfont loads — wait for
  `document.fonts.ready` or re-measure after load.
- Stage size fixed at creation: handle window resize by setting
  `stage.width()/height()` and rescaling content, or design at a
  fixed logical size and scale the stage to fit (letterbox), which
  also makes export dimensions predictable.
- `draggable` shapes inside a scaled stage drag in stage coordinates;
  account for scale in snap/bound math.

See `references/api.md` for the node/shape/filter inventory verified
against the 10.14.0 source tree.
