---
name: godot
description: Build 2D and 3D games with Godot Engine 4.8 — scenes/nodes, GDScript (and C#), signals, physics, UI, animation, shaders, and headless export to desktop/web/mobile. Use for complete exportable games; see the godot_* gamedev skills for deep per-system playbooks.
---

# Godot Engine (2D/3D game engine)

Godot is the free, MIT-licensed game engine: node/scene
composition, GDScript (Python-like, statically typable) or C#,
built-in 2D and 3D renderers, physics, animation, UI, audio, and
one-click export to Windows/macOS/Linux/Android/iOS/Web.

Versions verified 2026-12-13: latest stable **Godot 4.8**
(tag `4.8-stable`); master is 4.9-dev (commit
`f2547cfeeaad81e43a4537c58ee5b27f2eaa19d7`). Licence MIT (see
`LICENSE.txt` in this skill). **Godot is not installed on this
VM** — this skill is guidance; installing the editor/export
templates needs Noy's order. Companion skills: the `godot_*`
gamedev bundle (gdscript, nodes-scenes, physics, export, shaders,
multiplayer, headless testing, ...) plus pre-existing
`godot_patterns` and `godot_testing`.

When to use what: Godot for a complete game you export and ship;
`babylonjs`/`threejs_*`/`phaser_core` for browser-first games;
`blender` for making the 3D assets Godot imports (glTF).

## Install (when ordered)

- Editor: https://godotengine.org/download (single binary, no
  installer; standard build for GDScript, .NET build for C#).
- Export templates matching the exact editor version, installed
  via Editor → Manage Export Templates or `--export-release` with
  templates present in the user data dir.
- Pin the version per project: project.godot records it; minor
  upgrades are usually safe, major (3.x→4.x) was a breaking
  migration — never mix 3.x tutorials with 4.x APIs.

## Headless / CLI

```bash
godot --headless --path ./project --import          # import assets
godot --headless --path ./project --export-release "Web" build/index.html
godot --headless --path ./project --export-debug "Linux" build/game.x86_64
godot --headless --check-only --script script.gd    # syntax check
godot --headless --path ./project --quit-after 60   # smoke-run frames
```

Export presets live in `export_presets.cfg`; Web export needs the
HTML5 templates and, for threaded builds, cross-origin isolation
headers (COOP/COEP) on the host.

## Project structure

```
project.godot        # settings, input map, autoloads, layers
scenes/  scripts/  assets/  ui/
*.tscn               # scenes (text format, diffable)
*.gd                 # GDScript
*.tres / *.res       # resources
```

Scenes are trees of nodes; a scene instances other scenes.
Composition over inheritance: build characters/levels from small
reusable scenes. Autoloads (singletons) for global state only.

## GDScript essentials

```gdscript
class_name Player
extends CharacterBody2D

signal health_changed(new_health: int)

const SPEED := 300.0
@export var max_health := 100
@onready var sprite: Sprite2D = $Sprite2D

var health: int = max_health:
    set(value):
        health = clampi(value, 0, max_health)
        health_changed.emit(health)

func _physics_process(delta: float) -> void:
    var direction := Input.get_vector("ui_left", "ui_right",
                                      "ui_up", "ui_down")
    velocity = direction * SPEED
    move_and_slide()

func take_damage(amount: int) -> void:
    health -= amount
    if health == 0:
        queue_free()
```

- Lifecycle: `_ready`, `_process(delta)`, `_physics_process(delta)`,
  `_input(event)`, `_unhandled_input`. Physics in
  `_physics_process`, visuals in `_process`.
- Signals connect in code (`button.pressed.connect(_on_pressed)`)
  or editor; groups for loose coupling (`get_tree().call_group`).
- Typed GDScript (`: int`, `-> void`, typed arrays) catches errors
  early — type everything in production code.
- `await` for coroutines/timers (`await get_tree().create_timer(1).timeout`),
  tweens via `create_tween()`.
- Resources (`.tres`) for data (items, stats, dialogue) instead of
  hardcoded dictionaries; `@export` exposes them in the inspector.

## Core systems

- **2D**: Node2D, Sprite2D/AnimatedSprite2D, TileMapLayer,
  CharacterBody2D/Area2D/RigidBody2D, CollisionShape2D, Camera2D,
  CanvasLayer UI, ParallaxBackground. Physics layers/masks define
  what collides with what — name them in project settings.
- **3D**: Node3D, MeshInstance3D (glTF import), CharacterBody3D,
  DirectionalLight3D + WorldEnvironment, Camera3D, CSG for
  blockouts, GridMap, NavigationAgent3D + NavigationRegion3D.
  Rendering methods: Forward+ (desktop), Mobile, Compatibility
  (web/low-end) — choose per target in project settings.
- **UI**: Control nodes, anchors/containers (never hardcode
  positions), themes, RichTextLabel. UI lives in CanvasLayer.
- **Animation**: AnimationPlayer (property/method tracks),
  AnimationTree state machines/blend spaces, Skeleton3D + IK.
- **Audio**: AudioStreamPlayer buses, AudioServer effects.
- **Shaders**: Godot shading language (GLSL-like) for canvas_item,
  spatial, particles; visual shader editor also available.
- **Multiplayer**: high-level API (MultiplayerSpawner/Synchronizer,
  RPCs) over ENet/WebSocket/WebRTC — authoritative design matters;
  see `godot_multiplayer` skill.
- **Saving**: ConfigFile or JSON to `user://`; version your save
  format.

## Pitfalls

- 3.x vs 4.x API: `KinematicBody`→`CharacterBody2D`,
  `yield`→`await`, `instance()`→`instantiate()`, TileMap→
  TileMapLayer (4.3+). Check the version of every tutorial.
- Node paths break when scenes restructure — use unique names
  (`%NodeName`), `@export` node references, or signals upward /
  calls downward.
- Physics: move bodies in `_physics_process`; teleporting physics
  bodies needs `PhysicsServer` sync or deferred calls.
- Web export: Compatibility renderer recommended; audio needs a
  user gesture; threads need COOP/COEP headers.
- Import settings per asset (`.import` files) — commit them;
  textures for 2D pixel art need filter off + snap settings.
- Headless export fails silently without templates — verify the
  output file exists and smoke-run it; report real errors.
- C# requires the .NET editor build and SDK; GDScript is the
  default choice unless the team is C#-based.

See `references/api.md` for the verified version inventory.
