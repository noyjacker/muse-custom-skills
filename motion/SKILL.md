---
name: motion
description: Animate React and vanilla JS interfaces with Motion 15.0.2 (formerly Framer Motion) — motion components with variants, layout animations, AnimatePresence exit animations, gestures (hover/tap/drag), scroll-linked motion values, springs, and the framework-agnostic animate()/scroll()/inView() DOM APIs. Use for UI animation in React apps and spring-physics micro-interactions.
---

# Motion (React + JavaScript animation)

Motion (motion.dev, formerly Framer Motion) is the animation library
for React interfaces: declarative `motion.div` components, layout
animations that FLIP between states, exit animations, gestures, and
spring physics — plus a framework-agnostic DOM API (`animate`,
`scroll`, `inView`) usable in vanilla JS. The `motion` package
re-exports `framer-motion` internals; both are versioned together.

Pinned version: **motion 15.0.2** (motiondivision/motion commit
`e8b778f696cc243e930c4030bce1367a9849ed44`, MIT; npm latest verified
2026-12-12). Library code is not vendored here. This is a fast-moving
major-version line — pin exact versions and verify import paths
against the installed package's `exports` before writing code.

When to use what: Motion for React UI animation and layout/gesture
work; `animejs` for framework-agnostic DOM/SVG timelines and
stagger/text effects; `bang_motion` for cinematic browser openers;
`lottie_web` for After Effects JSON; `konva` for interactive canvas.

## Install and import paths

```bash
npm install motion@15.0.2
```

```js
// Vanilla JS / DOM API (default entry):
import { animate, scroll, inView, stagger } from "motion"

// React:
import { motion, AnimatePresence, useScroll, useSpring } from "motion/react"

// Smaller bundles:
import { animateMini } from "motion/mini"        // WAAPI-based mini animate
import { m, LazyMotion, domAnimation } from "motion/react-m"  // lazy features
```

Other verified entry points in 15.0.2: `motion/react-client`,
`motion/react-sync`, `motion/react-mini`, `motion/react-animate-view`,
`motion/remix`, `motion/three` (React Three Fiber integration),
`motion/vgpu`, `motion/debug`. Old code importing from
`framer-motion` still works (same version), but new code should
import from `motion` / `motion/react`.

CDN single-file pages: use an ESM CDN with the exact version pinned,
e.g. `https://esm.sh/motion@15.0.2` (verified reachable 2026-12-12)
for the vanilla API; React via CDN needs matching react/react-dom
pins — prefer a bundler for React work.

## React essentials

```jsx
import { motion, AnimatePresence } from "motion/react"

<motion.div
  initial={{ opacity: 0, y: 24 }}
  animate={{ opacity: 1, y: 0 }}
  exit={{ opacity: 0, y: -24 }}
  transition={{ type: "spring", stiffness: 300, damping: 30 }}
/>
```

- Props: `initial`, `animate`, `exit`, `transition`, `variants`,
  `whileHover`, `whileTap`, `whileFocus`, `whileInView`,
  `viewport={{ once: true, amount: 0.5 }}`, `drag`, `dragConstraints`,
  `layout`, `layoutId`, `style` (motion values), `onAnimationComplete`.
- **Variants** orchestrate children: parent variant with
  `staggerChildren` / `delayChildren` in its transition; children
  inherit the active variant name automatically.
- **AnimatePresence** wraps conditionally-rendered motion children so
  `exit` animations run before unmount; children need stable `key`s.
  `mode="wait" | "popLayout" | "sync"`.
- **Layout animations**: `layout` prop animates size/position changes
  (FLIP); shared-element transitions via matching `layoutId` across
  components; `LayoutGroup` scopes ids. `Reorder.Group` /
  `Reorder.Item` for drag-to-reorder lists.
- **Gestures**: `whileHover/whileTap` for micro-interactions;
  `drag` with `dragConstraints` (ref or bounds), `dragElastic`,
  `dragMomentum`, `useDragControls` for handle-initiated drags.
- **Motion values**: `useMotionValue`, `useTransform` (map ranges or
  function), `useSpring`, `useVelocity`, `useTime`,
  `useMotionTemplate`, `useMotionValueEvent`. Pass motion values via
  `style={{ scaleX }}`; they update without re-rendering React.
- **Scroll**: `useScroll({ target: ref, offset: ["start end", "end start"] })`
  gives `scrollYProgress`; pipe through `useSpring` for smoothing and
  `useTransform` for parallax/progress bars.
- **Imperative**: `useAnimate` (scoped `animate` with selector
  support), `useAnimationControls`, `animationControls`.
- **Config**: `MotionConfig` for global transition defaults and
  `reducedMotion="user"`; `useReducedMotion` hook. Respect
  prefers-reduced-motion in every production UI.
- **Bundle size**: `LazyMotion` + `m` components with `domAnimation`
  (animations+gestures) or `domMax` (+layout+drag) feature bundles;
  in 15.x `motion` components lazy-load layout/drag code on first use
  (see `preloadFeatures`). Verify current guidance in the installed
  version's types.

Transitions: `type: "spring"` (`stiffness`, `damping`, `mass`,
`bounce`, `visualDuration`), `type: "tween"` (`duration`, `ease`
named/cubic-bezier), `type: "inertia"` (momentum/decay), keyframes
arrays with `times`, `repeat`, `repeatType: "loop" | "reverse" |
"mirror"`, `delay`, per-value transition overrides. Springs are the
default for transform/opacity UI motion; tweens for color and
precisely-timed sequences.

## Vanilla JS API

```js
import { animate, scroll, inView, stagger } from "motion"

animate(".card", { opacity: [0, 1], y: [24, 0] },
        { duration: 0.6, delay: stagger(0.08), ease: "easeOut" })

animate(element, { scale: 1.2 }, { type: "spring", stiffness: 300 })

scroll(animate(".progress", { scaleX: [0, 1] }, { ease: "linear" }))
inView(".section", (el) => { animate(el, { opacity: 1 }) })
```

- `animate(target, keyframes, options)` targets elements, selectors,
  or plain objects/values; returns controls (`.play()`, `.pause()`,
  `.stop()`, `.cancel()`, `.finish()`, `.then()`, `time`, `speed`).
  Sequences/timelines via array form of `animate` (sequence segments
  with `at` labels) — verify exact shape in installed types.
- `scroll(animation | callback, options)` links to page/element
  scroll; `scrollInfo` for raw tracking. `inView(selector, cb,
  { amount, margin })` for viewport entry, returns stop function.
- `animateMini` (motion/mini) is the tiny WAAPI build for simple
  style animations where bundle size dominates.
- `createScopedAnimate` for shadow-DOM/scoped selector animation.

## Pitfalls

- Import path drift across majors: `framer-motion` → `motion/react`;
  vanilla `animate` moved between entries historically. Pin and
  verify `exports`.
- Exit animations not running → missing `AnimatePresence` or unstable
  keys; `exit` only works on direct motion children of
  AnimatePresence.
- Layout animation jank: animating non-transform properties, huge
  lists without `layout="position"`, or missing `LayoutGroup`
  scoping causing cross-talk.
- Motion values in `style` vs animate props: don't animate the same
  value from both.
- Springs overshooting layout containers — tune `damping`/`bounce`,
  or `visualDuration` + `bounce` for predictable timing.
- SSR/Next.js: motion components are client components; use
  `motion/react-client` entry where applicable and mark boundaries
  correctly. Verify against the installed version.
- Reduced motion: honor it via MotionConfig `reducedMotion="user"`
  or `useReducedMotion`; never ship vestibular-hostile parallax
  without an off switch.
- React re-renders from animating state instead of motion values —
  keep per-frame values in motion values, not `useState`.

See `references/api.md` for the verified package/entry inventory.
