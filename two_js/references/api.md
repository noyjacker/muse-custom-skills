# Two.js 0.8.26 inventory

Verified 2026-12-13 against jonobr1/two.js commit
`47dc4f43974fc439a5f74bb800362a17bd5779e4` (shallow clone; README,
package.json, src/ inventory read) and npm registry (two.js 0.8.26).

- Package `two.js`, main `build/two.js`, module
  `build/two.module.js`, types `src/two.d.ts`.
- src/shapes: arc-segment, circle, ellipse, line, points, polygon,
  rectangle, rounded-rectangle, star. src/renderers: canvas, svg,
  webgl. Core: anchor, children, collection, constants, effects,
  element, events, group, matrix, path, registry, ...
- Factories on Two: makeLine, makeArrow, makeRectangle,
  makeRoundedRectangle, makeCircle, makeEllipse, makeStar,
  makeCurve, makePolygon, makeArcSegment, makePoints, makePath,
  makeText, makeGroup, gradients, texture.
- SVG: two.load() sanitized import; two.interpret() trusted DOM.
- Docs/examples: http://two.js.org/
