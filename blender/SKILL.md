---
name: blender
description: Create, automate, and render 3D with Blender 5.3.1 — Python API (bpy) scripting, headless/background rendering, modeling, materials, geometry nodes, animation, and glTF/FBX export pipelines. Use for offline 3D assets, product renders, and procedural scene generation; see the blender_* bundle skills for deep workflows.
---

# Blender (3D creation suite + bpy Python API)

Blender is the free 3D suite: modeling, sculpting, UV/texturing,
rigging, animation, simulation, compositing, video editing, and
rendering (Eevee real-time, Cycles path-traced). Everything is
scriptable through its embedded Python API, **bpy**, which makes
it automatable headlessly — procedural assets, batch renders,
format conversion, QA checks.

Versions verified 2026-12-13: latest stable **Blender 5.3.1**
(tag `v5.3.1`); main branch is 5.4.0-alpha (commit
`19b49268ac05cb5f3acdecb16927c0342a6836f8` on the GitHub mirror
blender/blender). Licence: GPL (see `COPYING` + `GPL-license.txt`
in this skill). **Blender is not installed on this VM** — this
skill is guidance; installing the engine needs Noy's order and a
download of several hundred MB. The companion `blender_*` skills
(EL4CTEO bundle, Blender 5.2 LTS/5.3 workflows) carry the deep
per-discipline playbooks; use them alongside this overview.

When to use what: Blender for offline assets/renders and asset
pipelines feeding games; `babylonjs`/`threejs_*` for in-browser
3D; `godot` for games; `img2threejs` for image-to-3D models.

## Install (when ordered)

- Official builds: https://www.blender.org/download/ (Linux tar.xz,
  Windows installer, macOS dmg). Pin an exact version per project;
  .blend files are forward-compatible, not backward — a file saved
  in 5.3 may not open cleanly in 4.x.
- `bpy` as a pip module exists (`pip install bpy`) but tracks
  specific Blender/Python versions and is heavy; prefer driving a
  real Blender binary headlessly for fidelity.
- Headless on a server/VM: no GPU needed for Eevee/Cycles CPU, but
  Cycles CPU renders are slow — keep samples/resolution modest and
  report progress. Eevee headless needs a GL context (may need
  xvfb/EGL on Linux).

## Headless scripting

```bash
blender -b scene.blend -P script.py            # background + script
blender -b -noaudio --python-expr "..."       # inline
blender -b scene.blend -o //render_ -f 1      # render frame 1
blender -b scene.blend -o //frames/ -a        # render animation
blender -b scene.blend -E CYCLES -f 1         # choose engine
```

Arguments after `--` are passed to the script via `sys.argv`.

```python
import bpy

# clean scene
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete()

# add a beveled cube with a material
bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 1))
cube = bpy.context.active_object
cube.name = "Hero"
bev = cube.modifiers.new("Bevel", "BEVEL")
bev.width = 0.08
bev.segments = 3

mat = bpy.data.materials.new("Orange")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (1.0, 0.48, 0.0, 1.0)
bsdf.inputs["Roughness"].default_value = 0.35
cube.data.materials.append(mat)

# camera + light + render settings
bpy.ops.object.camera_add(location=(6, -6, 4))
cam = bpy.context.active_object
cam.rotation_euler = (1.1, 0, 0.785)
bpy.context.scene.camera = cam
bpy.ops.object.light_add(type="SUN", location=(4, -4, 8))

scene = bpy.context.scene
scene.render.engine = "CYCLES"        # or "BLENDER_EEVEE_NEXT"
scene.cycles.samples = 64
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.render.filepath = "//out.png"
bpy.ops.render.render(write_still=True)
```

## bpy essentials

- **Data vs operators**: `bpy.data` (objects, meshes, materials,
  collections) is the datablock store; `bpy.ops.*` are UI operators
  that depend on context (active object, mode, selection) and fail
  headlessly when context is wrong. Prefer direct data API
  (`bpy.data.objects.new`, mesh `from_pydata`, bmesh) in scripts;
  use ops sparingly and set context explicitly.
- **Objects**: `obj.location/rotation_euler/scale`, `obj.parent`,
  collections (`bpy.data.collections`, link/unlink), modifiers
  stack, constraints, shape keys, vertex groups.
- **Mesh editing**: bmesh module for topology work; `mesh.from_pydata`
  for procedural geometry; always `mesh.update()` / validate.
- **Materials**: node trees (`mat.node_tree.nodes/links`),
  Principled BSDF inputs by name (names changed across versions —
  check in the pinned version), image textures with packed or
  relative paths.
- **Geometry Nodes**: node groups as modifiers; in 4.x/5.x the
  interface API (`node_group.interface`) replaced inputs/outputs —
  version-check before writing GN code.
- **Animation**: keyframes (`obj.keyframe_insert(data_path=...)`),
  actions/NLA, drivers, constraints; frame range on the scene.
- **Export**: `bpy.ops.export_scene.gltf(filepath=..., export_format="GLB")`
  for web/game engines (Y-up conversion handled by exporter);
  FBX for Unity/Unreal pipelines. Apply modifiers/transforms
  deliberately — exporters have options; verify scale (Blender
  metres, glTF metres, FBX centimetres conventions bite).
- **Add-ons**: `bl_info` / extension manifest (4.2+ extensions
  platform); register/unregister classes cleanly.

## Pitfalls

- Context errors headlessly: ops needing a 3D viewport area fail
  in `-b` mode; use `bpy.context.temp_override` or the data API.
- Version drift: Principled BSDF input names, Eevee engine id
  (`BLENDER_EEVEE_NEXT`), GN interface API, and action slots
  (4.4+ layered actions) all changed recently — verify against
  5.3 docs/types before scripting from memory.
- File paths: `//` prefix = relative to the .blend; pack textures
  (`bpy.ops.file.pack_all`) before moving projects.
- Render time honesty: Cycles at high samples can take minutes to
  hours per frame on CPU — estimate, render a low-sample preview,
  verify frames visually before the full run.
- Colour management: AgX view transform is default; renders look
  desaturated vs sRGB expectations — set view transform explicitly
  when matching brand colours.
- Never run untrusted .blend files with auto-execute scripts
  enabled; treat third-party add-ons as untrusted code.

See `references/api.md` for the verified version inventory.
