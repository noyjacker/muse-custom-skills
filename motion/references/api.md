# Motion 15.0.2 inventory

Verified 2026-12-12 against motiondivision/motion commit
`e8b778f696cc243e930c4030bce1367a9849ed44` via GitHub API/raw files
(monorepo ~1.6 GB; inspected without a full clone) and npm registry
metadata for `motion@15.0.2`.

## Monorepo packages

- `packages/motion` — published `motion` package (15.0.2)
- `packages/framer-motion` — published `framer-motion` (15.0.2),
  the implementation `motion` re-exports
- `packages/motion-dom`, `packages/motion-utils` — internals
- `packages/config`

`packages/motion/src/index.ts` is `export * from "framer-motion/dom"`;
`src/react.ts` re-exports framer-motion plus async `motion`,
`preloadFeatures`, `Reorder` from `framer-motion/async`.

## motion package exports (15.0.2)

`.`, `./mini`, `./vgpu`, `./debug`, `./react`, `./remix`, `./three`,
`./react-m`, `./react-mini`, `./react-sync`, `./react-client`,
`./react-animate-view`, `./package.json`.

framer-motion exports: `.`, `./debug`, `./dom/mini`, `./dom`,
`./client`, `./async`, `./async-client`, `./m`, `./mini`,
`./projection`, `./remix`, `./animate-view`, `./package.json`.

## DOM entry (framer-motion/src/dom.ts)

Re-exports motion-dom + motion-utils, plus `animate`,
`createScopedAnimate`, `animateMini`, `scroll`, `scrollInfo`,
`inView`, `delay`, Timeline types, sequence types.

## React entry highlights (framer-motion/src/index.ts)

Components: `motion`, `m`, `AnimatePresence`, `PopChild`,
`PresenceChild`, `LayoutGroup`, `LazyMotion`, `MotionConfig`,
`Reorder`. Features: `domAnimation`, `domDrag`, `domLayout`,
`domMax`, `domMin`, `pinchFeatures`. Hooks: `useMotionValue`,
`useTransform`, `useSpring`, `useVelocity`, `useTime`, `useScroll`,
`useElementScroll`, `useViewportScroll`, `useMotionTemplate`,
`useMotionValueEvent`, `useFollowValue`, `useWillChange`,
`useAnimate`, `useAnimateMini`, `useAnimation`,
`useAnimationControls`, `useDragControls`, `usePresence`,
`useIsPresent`, `usePresenceData`, `useReducedMotion`,
`useReducedMotionConfig`, `useAnimationFrame`, `useCycle`,
`useDomEvent`, `useScopeMotion`. Utils: `animationControls`,
`MotionGlobalConfig`, `isMotionComponent`, `addScaleCorrector`.

## Docs

- https://motion.dev — documentation (React + JS guides)
- Fast-moving majors: pin exact version, verify exports in the
  installed package before coding against memory of older versions.
