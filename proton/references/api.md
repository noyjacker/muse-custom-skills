# Proton (proton-engine) 7.1.5 inventory

Verified 2026-12-13 against drawcall/Proton commit
`b4fdef5e5416d70a788978bec0fb4a1be26514b4` (shallow clone; README,
package.json, src/ inventory read) and npm registry
(proton-engine 7.1.5).

- Package `proton-engine` (renamed from proton-js), main
  `./build/proton.min.js`, types `./build/proton.d.ts`.
- src: core, emitter, events, initialize (Body, Life, Mass,
  Position, Radius, Rate, Velocity), behaviour (Alpha, Attraction,
  Collision, Color, CrossZone, Cyclone, Force, Gravity, GravityWell,
  RandomDrift, Repulsion, Rotate, Scale), zone (Circle, Image, Line,
  Point, Rect), render (Base, Canvas, Custom, Dom, Easel, Pixel,
  Pixi, WebGL), math, utils, debug.
- Docs: https://projects.jpeer.at/proton/ ; examples
  http://drawcall.github.io/Proton/
