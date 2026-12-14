# Motion Canvas 3.17.2 inventory

Verified 2026-12-13 against motion-canvas/motion-canvas commit
`7b91435c301d530351dcf5ebb91dd139c002e405` (blobless sparse clone;
tree + README + template package.json read) and npm registry
(@motion-canvas/core, /2d, /ui, /vite-plugin all 3.17.2).

## Monorepo packages

- `packages/2d` — default 2D renderer/components
- `packages/core` — animation runtime (app, decorators, events,
  flow, media, meta, plugin, scenes, signals, threading,
  transitions, tweening, types, utils)
- `packages/create` — project scaffolding (`npm init @motion-canvas`)
- `packages/ui` — editor UI; `packages/vite-plugin` — Vite integration
- `packages/player` — browser custom element; `packages/ffmpeg` —
  video export; `packages/template`, `examples`, `docs`, `e2e`

## 2D components (packages/2d/src/lib/components)

Bezier, Camera, Circle, Code, CodeBlock, CubicBezier, Curve, Grid,
Icon, Img, Knot, Latex, Layout, Line, Node, Path, Polygon,
QuadBezier, Ray, Rect, SVG, Shape, Spline, Txt, TxtLeaf, Video,
View2D.

## Docs

- https://motion-canvas.github.io — getting started + API reference
- Pin core/2d/ui/vite-plugin to the same version.
