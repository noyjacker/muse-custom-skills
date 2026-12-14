---
name: babylonjs
description: Build 3D games and interactive 3D web experiences with Babylon.js 9.39.0 — Engine/Scene, cameras, lights, PBR materials, meshes, glTF loading, physics, GUI, particles, animation, and WebXR. Use for a full 3D game engine in the browser; prefer three.js skills for lightweight custom rendering.
---

# Babylon.js (3D game engine for the web)

Babylon.js is a complete 3D game/rendering engine in TypeScript/
JavaScript: scene graph, cameras, lights and shadows, PBR
materials, physics engines, GUI, particles, sprites, animation,
audio, and WebXR — batteries included, unlike three.js where you
assemble your own stack.

Pinned version: **@babylonjs/core 9.39.0** (BabylonJS/Babylon.js
master commit `2c3be5fdd7b47864b5ac148acca262d921c07065`,
Apache-2.0; npm latest verified 2026-12-13). Engine code is not
vendored here and Babylon is **not installed on this VM** — install
per project when Noy asks for a build. Pin exact versions: Babylon
majors move fast and APIs shift between them.

When to use what: Babylon for a real 3D game/experience in the
browser with physics, GUI, XR; the `threejs_*` gamedev skills for
lightweight custom three.js scenes; `lume` for declarative 3D HTML;
`godot` for a native/exportable game engine; `blender` for offline
3D asset creation and rendering.

## Install

```bash
npm install @babylonjs/core@9.39.0
npm install @babylonjs/loaders@9.39.0     # glTF/OBJ/STL loading
npm install @babylonjs/materials@9.39.0   # extra materials
npm install @babylonjs/gui@9.39.0         # 2D GUI overlay
npm install @babylonjs/serializers@9.39.0 # scene export
```

Keep every @babylonjs/* package on the **same version**. Tree-
shaking works with named imports from `@babylonjs/core/...` deep
paths or the package root with a bundler; side-effect imports are
needed for some features (loaders registration, physics plugins,
XR) — when a feature silently does nothing, check for a missing
side-effect import first.

CDN single-file pages: ESM via a pinned CDN build, e.g.
`https://esm.sh/@babylonjs/core@9.39.0` (verified reachable
2026-12-13). Prefer npm + bundler for real projects.

## Minimal scene

```js
import { Engine, Scene, ArcRotateCamera, HemisphericLight,
         MeshBuilder, StandardMaterial, Color3, Vector3 }
  from "@babylonjs/core";

const canvas = document.getElementById("renderCanvas");
const engine = new Engine(canvas, true);          // antialias
const scene = new Scene(engine);

const camera = new ArcRotateCamera("cam", -Math.PI / 2, Math.PI / 2.5,
                                   10, Vector3.Zero(), scene);
camera.attachControl(canvas, true);

new HemisphericLight("light", new Vector3(0, 1, 0), scene);

const box = MeshBuilder.CreateBox("box", { size: 2 }, scene);
box.material = new StandardMaterial("mat", scene);
box.material.diffuseColor = new Color3(1, 0.65, 0);

engine.runRenderLoop(() => scene.render());
window.addEventListener("resize", () => engine.resize());
```

## Core concepts

- **Engine → Scene → nodes**: one Engine per canvas; Scene owns
  meshes, cameras, lights, materials. `scene.onBeforeRenderObservable`
  / `registerBeforeRender` for per-frame logic; use delta time
  (`engine.getDeltaTime()`) for frame-rate independence.
- **Cameras**: `ArcRotateCamera` (orbit), `FreeCamera`/`UniversalCamera`
  (FPS), `FollowCamera`. `camera.attachControl`, collision via
  `camera.checkCollisions` + mesh `checkCollisions`.
- **Meshes**: `MeshBuilder.CreateBox/Sphere/Cylinder/Ground/Plane/
  Torus/...`, `Mesh` merging, instancing (`createInstance`,
  thin instances), `TransformNode` for hierarchy without geometry.
  Position/rotation/scaling are `Vector3`; rotation is Euler
  radians — prefer quaternions (`rotationQuaternion`) for
  look-at/orientation math.
- **Materials**: `StandardMaterial` (simple) and `PBRMaterial` /
  `PBRMetallicRoughnessMaterial` (physical). Textures via
  `new Texture(url, scene)`; environment lighting via
  `scene.environmentTexture` (HDR/.env) — PBR looks flat without it.
- **Lights & shadows**: Hemispheric, Directional, Point, Spot;
  `ShadowGenerator` with `addShadowCaster`, ground
  `receiveShadows`. Shadow map size and PCF/PCSS quality trade
  against performance.
- **Loading models**: `SceneLoader.ImportMeshAsync` /
  `LoadAssetContainerAsync` from `@babylonjs/loaders` (glTF/GLB
  preferred). Asset containers let you instantiate repeatedly.
- **Animation**: `Animation` keyframes on node properties,
  `AnimationGroup` (from glTF), skeleton/bone animation, morph
  targets. `scene.beginAnimation`.
- **Physics**: built-in plugin architecture — Havok
  (`@babylonjs/havok`, WASM) is the current default; Cannon/Ammo/
  Oimo are legacy. `PhysicsAggregate` / `PhysicsBody` +
  `PhysicsShape` in current versions — verify API against the
  pinned version's types, it changed across majors.
- **GUI**: `@babylonjs/gui` `AdvancedDynamicTexture.CreateFullscreenUI`,
  buttons/text/sliders; 3D GUI with `GUI3DManager`.
- **Particles & sprites**: `ParticleSystem`, `GPUParticleSystem`,
  `SpriteManager`. **Post-processing**: `DefaultRenderingPipeline`
  (bloom, FXAA, DOF, chromatic aberration), glow layer.
- **Picking/input**: `scene.pick`, `ActionManager` triggers,
  pointer observables. **XR**: `scene.createDefaultXRExperienceAsync`.
- **Performance**: freeze static meshes/materials
  (`mesh.freezeWorldMatrix`, `material.freeze`), merge static
  geometry, instance repeated meshes, limit shadow casters, use
  `scene.performancePriority`. Inspector for debugging:
  `@babylonjs/inspector` (dev only, big bundle).

## Pitfalls

- Version skew between @babylonjs/* packages breaks in confusing
  ways — pin all to 9.39.0 (or upgrade all together).
- Missing side-effect imports: glTF loader, physics plugin, and
  some material/node types register themselves on import.
- Right-handed vs left-handed coordinates: Babylon is left-handed
  by default (`scene.useRightHandedSystem` flips it); glTF imports
  are converted — check rotations when mixing sources.
- Textures/models need CORS-clean hosting or same-origin files;
  canvas tainting also breaks screenshots (`Tools.CreateScreenshot`).
- Disposal: `mesh.dispose()`, `scene.dispose()`, `engine.dispose()`
  on teardown in SPAs, or WebGL contexts leak.
- Mobile: cap `engine.setHardwareScalingLevel`, reduce shadow map
  size, test on a real device; WebXR needs HTTPS.
- Do not mix Babylon and three.js scene code — different math
  types, loaders, and conventions.

See `references/api.md` for the verified package inventory.
