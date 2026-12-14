# Ola 1.2.2 inventory

Verified 2026-12-13 against franciscop/ola commit
`b269059c570405421acfcc55c84b3347cbeb0674` (shallow clone; README +
package.json read) and npm registry (ola 1.2.2).

- Package: `ola`, main `ola.min.js`, single-file library + tests
  (`ola.js`, `ola.min.js`, `ola.test.js`, `docs/`).
- API: `Ola(initial, time = 300)` where initial is a number
  (`.value`), object of numbers, or array of numbers; `.set(values,
  time?)` retargets; direct property assignment retargets; reads
  return the current interpolated value.
- CDN: https://cdn.jsdelivr.net/npm/ola@1.2.2 (global `Ola`).
