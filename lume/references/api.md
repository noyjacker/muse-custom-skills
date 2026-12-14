# LUME 0.3.0-alpha.46 inventory

Verified 2026-12-12 against lume/lume commit
`6336e365f1c02af6316017bcd6d7f79bd2efe13b` via GitHub API/raw files
(repo ~134 MB; inspected without a full clone): root `package.json`
(name `lume`, version `0.3.0-alpha.46`, MIT, ESM, main
`dist/index.js`, types `dist/index.d.ts`), `src/index.ts` exports,
`src/defineElements.ts`, and `src/` directory listings. esm.sh module
URL `https://esm.sh/lume@0.3.0-alpha.46` returned HTTP 200; jsDelivr
package metadata lists default file `/dist/index.min.js`.

## Package exports (src/index.ts)

- Solid.js re-exports: `createSignal`, `createEffect`,
  `createComputed`, `createMemo`, `createResource`, `createRoot`,
  `createContext`, `createSelector`, `batch`, `on`, `onMount`,
  `onCleanup`, `onError`, `children`, `mergeProps`, `splitProps`,
  `For`, `Index`, `Show`, `Switch`, `Match`, `Suspense`,
  `SuspenseList`, `ErrorBoundary`, `untrack`, `getOwner`,
  `getListener`, `runWithOwner`, `startTransition`, `useTransition`,
  `useContext`, `mapArray`, `indexArray`, plus `render` from
  solid-js/web and default `html` from solid-js/html.
- `@lume/element` and `classy-solid` re-exported wholesale.
- LUME modules: behaviors, cameras, core, examples, interaction,
  layouts, lights, math, meshes, models, renderers, textures, utils,
  xyz-values.
- `defineElements()` registers all element classes (auto-defined on
  import by default via LumeConfig `autoDefineElements`);
  `useDefaultNames` is the deprecated alias.
- `version` export reads `'0.3.0-alpha.46'`.

## Source layout (src/)

- core: Scene, Node, Element3D, Transformable, Sizeable, Motor,
  PropertyAnimator, ClipPlane, Events, SharedAPI, TreeNode,
  ChildTracker, CompositionTracker, VisualLayers, Object3DWithPivot
- meshes: Box, Sphere, Plane, MixedPlane, Shape, Line, Points,
  Torus, RoundedRectangle, InstancedMesh, Mesh (base)
- lights: AmbientLight, DirectionalLight, PointLight, SpotLight,
  Light, LightWithShadow
- cameras: Camera, PerspectiveCamera, CameraRig
- models: GltfModel, ObjModel, FbxModel, ColladaModel, TdsModel
- plus behaviors, interaction, layouts, math, renderers, textures,
  utils, xyz-values, examples

Each element ships React JSX types (`*.react-jsx.d.ts`) beside its
implementation. Element tag names follow `lume-<kebab-name>`
(e.g. `lume-box`, `lume-scene`, `lume-gltf-model`); confirm against
the installed `dist/` types because this is alpha software.

## Related packages in the monorepo (packages/)

@lume/element (custom element system), element-behaviors, classy-solid,
autolayout, basicss, custom-attributes, eventful, lowclass,
three-projected-material, cli, live-code, code-mirror-el, and others.
The `lume` package re-exports the pieces it needs; install subpackages
directly only for standalone use.

## Docs

- https://docs.lume.io — documentation and examples
- https://lume.io — project home
- Alpha status: pin exact versions, expect API changes.
