---
name: lume
description: Build GPU-powered 3D HTML with LUME 0.3.0-alpha.46 — declarative custom elements (lume-scene, lume-box, lume-sphere, lights, cameras, glTF models) rendered with WebGL (three.js) and CSS3D, reactive via Solid.js signals re-exported from the package. Use for 3D scenes written as HTML, product viewers, 3D UI, and mixing DOM elements into 3D space.
---

# LUME (3D HTML elements)

LUME turns HTML into a 3D scene graph: `<lume-scene>` contains
`<lume-box>`, `<lume-sphere>`, lights, cameras, and models, rendered
with WebGL (three.js under the hood) and optionally CSS3D so real DOM
elements can live inside the 3D space. Reactivity comes from Solid.js,
whose primitives (`createSignal`, `createEffect`, `For`, `Show`,
`render`, `html`) are re-exported from the `lume` package.

**Status warning:** pinned version is **0.3.0-alpha.46** (lume/lume
commit `6336e365f1c02af6316017bcd6d7f79bd2efe13b`, MIT). It is alpha
software: APIs can change between releases, so always pin the exact
version and re-verify element/attribute names against the installed
package's types (`dist/*.d.ts`) before writing a lot of code. For
production-critical 3D, plain three.js (as in the cartoon-3d-short
skills) is the stable base; LUME is for declarative 3D HTML and
DOM-in-3D experiences. Library code is not vendored here.

## Loading

npm (bundler recommended; the package is ESM, `main: dist/index.js`):

```bash
npm install lume@0.3.0-alpha.46
```

```js
import 'lume'                 // registers the lume-* custom elements
// or explicitly:
import {defineElements} from 'lume'
defineElements()
```

Importing the package auto-defines elements by default
(`autoDefineElements` in LumeConfig); `defineElements()` is the
explicit form (older name `useDefaultNames` is deprecated).

CDN single-file pages: the package has many module files and
dependencies (solid-js, three), so use an ESM CDN that resolves
dependencies, with the exact version pinned:

```html
<script type="module">
  import 'https://esm.sh/lume@0.3.0-alpha.46'
</script>
```

(Verified reachable 2026-12-12; still smoke-test in a real browser,
alpha + CDN resolution can break.) jsDelivr serves the package files
(`https://cdn.jsdelivr.net/npm/lume@0.3.0-alpha.46/dist/index.min.js`
is the declared default file) but bare imports inside need an
importmap.

## Scene structure

```html
<lume-scene webgl>
  <lume-ambient-light intensity="0.6"></lume-ambient-light>
  <lume-directional-light position="200 300 400"></lume-directional-light>
  <lume-box size="100 100 100" position="0 0 0" rotation="20 30 0"
            color="#FFC400" align-point="0.5 0.5"></lume-box>
  <lume-sphere size="80 80 80" position="180 0 0" color="#FF7A00"></lume-sphere>
</lume-scene>
```

Element inventory (from `src/` at the pinned commit):

- Core: `lume-scene`, `lume-node` / Element3D base, `lume-clip-plane`
- Meshes: `lume-box`, `lume-sphere`, `lume-plane`, `lume-mixed-plane`
  (DOM + WebGL), `lume-shape`, `lume-line`, `lume-points`,
  `lume-torus`, `lume-rounded-rectangle`, `lume-instanced-mesh`,
  generic `lume-mesh`
- Lights: `lume-ambient-light`, `lume-directional-light`,
  `lume-point-light`, `lume-spot-light` (shadow-capable variants)
- Cameras: `lume-perspective-camera`, `lume-camera-rig` (orbit-style
  rig; verify attributes in types)
- Models: `lume-gltf-model`, `lume-obj-model`, `lume-fbx-model`,
  `lume-collada-model`, `lume-3ds-model` (TdsModel)

Common transform attributes (xyz-value strings, space separated):
`position`, `rotation` (degrees), `scale`, `size`, `align-point`
(0..1 fraction of parent), `mount-point` (0..1 fraction of self),
`opacity`, `visible`. Materials via attributes such as `color` and
texture attributes — confirm exact names per element in
`dist/meshes/*.d.ts` of the installed version; alpha APIs drift.

The scene sizes to its CSS box; give `lume-scene` explicit
width/height (or 100% of a sized parent) and a background. The
default camera looks at the origin; position content around
`align-point="0.5 0.5"` for centering.

## Reactivity and animation

- Properties are reactive: setting attributes/properties from JS
  updates the render. With Solid signals re-exported from `lume`,
  bind values in JSX/`html` templates or update in `createEffect`.
- Built-in property animation exists (PropertyAnimator / Motor in
  core): elements can animate transform properties over time; check
  the installed types for the exact `animate`/transition API of this
  alpha before relying on it.
- For choreographed motion, driving element properties from the
  `animejs` skill (animate a plain object, apply in `onUpdate`) or a
  `requestAnimationFrame` loop with delta time both work; keep one
  RAF loop for the whole scene, not one per element.
- Interaction: elements receive pointer events; raycasting helpers
  live in `src/interaction`. Verify event names in types. For
  drag/transform editing UX, Konva (2D) is usually the better tool;
  LUME interaction is for picking/hovering 3D objects.

## Models and textures

- `lume-gltf-model src="model.glb"` loads glTF/GLB; OBJ/FBX/Collada/
  3DS have their own elements. Serve model files same-origin or with
  CORS; check licence of third-party models before shipping.
- Textures via texture attributes/elements in `src/textures`; images
  need CORS for WebGL use.
- Performance: reuse geometries/materials, prefer
  `lume-instanced-mesh` for repeated objects, cap pixel ratio on
  mobile, pause rendering when the scene is offscreen
  (IntersectionObserver), and dispose scenes on unmount in SPA
  frameworks.

## Framework use

- Solid: native fit (signals re-exported). React: JSX types ship as
  `*.react-jsx.d.ts`; treat lume elements as custom elements, set
  complex values via refs/properties, not string attributes.
- Plain HTML: import once, write elements, query with
  `document.querySelector('lume-box')` and set properties.

## Pitfalls

- Alpha API drift: attribute/property names differ across alpha
  releases — pin `0.3.0-alpha.46` exactly and read its `.d.ts`.
- Elements not registered → inert unknown tags. Ensure the import ran
  before relying on layout, and `defineElements()` if auto-define is
  disabled in config.
- Zero-size scene (no CSS size) renders nothing.
- Mixing CSS3D DOM and WebGL needs the right scene mode attributes;
  verify in the docs for the pinned version (docs.lume.io).
- Heavy models/textures without compression stall mobile GPUs;
  prefer GLB with Draco/meshopt when the loader path supports it,
  and test on a real device.

See `references/api.md` for the verified inventory and sources.
