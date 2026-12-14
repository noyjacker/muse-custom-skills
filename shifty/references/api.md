# Shifty 3.0.9 inventory

Verified 2026-12-13 against jeremyckahn/shifty commit
`cfef1157a8f9278e7ca4d4e5723c53faad8ed31e` (shallow clone; README,
package.json, src/index.ts read) and npm registry (shifty 3.0.9).

- Package `shifty`, main `./dist/shifty.node.js`, types
  `./dist/index.d.ts`, exports `.`, `./dist/*`, `./package.json`.
- src: tweenable.ts, scene.ts, interpolate.ts, bezier.ts,
  standard-easing-functions.ts, token.ts, types.ts (+ tests).
- Public exports: `tween`, `Tweenable`, `Scene`, `interpolate`,
  `setBezierFunction`, `standardEasingFunctions`, `processTweens`,
  `shouldScheduleUpdate`, `VERSION`, types.
- v3 renames: formulas→easing, Scene#play→Scene#tween,
  isPlaying method→getter.
