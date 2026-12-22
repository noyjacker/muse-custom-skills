<div align="center">

<img src="assets/logo.svg" width="112" height="104" alt="img2threejs logo" />

# img2threejs

**Turn a reference image into a textured, realistic 3D model (GLB).**

An image-to-3D generator makes the mesh and PBR textures, Blender cleans and renders it, and the host model reviews likeness to your reference. Jev is optional. Without a configured generator, the default is procedural, code-only Three.js; select it explicitly with `--profile procedural-*`.

Version 2.0.1 ([CHANGELOG.md](CHANGELOG.md)) · Apache 2.0 ([LICENSE](LICENSE)) · Three.js runtime · Python 3.10+ stdlib tooling in `forge/` and `scripts/` · PRs welcome ([CONTRIBUTING.md](CONTRIBUTING.md))

</div>

> **Textured path.** Requires a Tripo MCP account (paid per generation), a bpy runtime from
> `img2 provision` (`IMG2_CHARACTER_BPY_PYTHON` / `IMG2_BLENDER_PYTHON`), and user attestation for
> review by the named host model (`model:<id>`, not Jev). See [docs/TEXTURED.md](docs/TEXTURED.md). The gallery shows
> **procedural** opt-in: reference images reconstructed in code as animation-ready Three.js models, running live in the browser.

### [→ Open the Live Demo Gallery](https://img2threejs.io/)

Every gallery model is procedural: generated code running in your browser, no mesh files. Reconstructions are built from primitives, procedural shaders, and generated geometry; open any model to orbit it, inspect its reference, and read the generated source. The full demo table (newest finished demos, generated from [`demos.json`](https://img2threejs.io/demos.json) by `scripts/ci/showcase_table.py`; the gallery also has work in progress), support links, and sponsor descriptions are in `readme-demos-and-sponsors.md`. Gallery source: [img2threejs/img2threejs-showcase](https://github.com/img2threejs/img2threejs-showcase).

Sponsors: MiniMax, Atlas Cloud, Tripo, Hyper3D, and Infistar. Sponsorship pays for compute, not coverage — no gate, default, or benchmark is weighted toward a sponsor.

## What it does

You give it one reference image of an object. It produces a `THREE.Group` factory written in TypeScript that recreates that object from primitives, procedural shaders, and generated geometry — with a runtime hierarchy (pivots, sockets, colliders) so the result is ready to animate, not an inert lump.

It runs under Hermes, Claude Code, Codex, or OpenCode. It is agent-agnostic: wherever the docs say "agent vision" or "agent browser tool", it uses whatever the host provides — native image reading, a browser MCP, the project preview, or a user-supplied screenshot.

- **Objects and characters.** Each subject is classified `object`, `character`, or `hybrid`. Objects follow the hard-surface pipeline; characters route through an anatomy-aware track (head-unit proportions, facial landmarks, pose) in `grimoire/character/reconstruction.md`.
- **Detail-first analysis.** Before code generation the pipeline enumerates a `detailInventory` of identity-defining small details (gloss, bevel/rounding, screws/rivets, engraved or painted linework, contours, stains and wear). Every detail must map to a real component or material entry, and a strict-quality gate blocks generation until the inventory is complete. Taxonomy: `grimoire/intake/detail_inventory.md`.
- **Maximum likeness for a specific person or character.** An opt-in projection-first path fits a parametric template to image landmarks, de-lights the photo, camera-matches the render, and projects the reference onto the mesh. A single image cannot guarantee 100 percent likeness, so the pipeline reports per-region confidence and asks for more views when it matters. Details: `grimoire/character/likeness_maximization.md`.
- **Multi-view silhouette carving.** An opt-in `geometryDescriptor.visualHull` intersects at least two deterministic orthographic binary silhouettes into a bounded, welded voxel mesh. It records unseen areas as low-confidence rather than inventing hidden detail. Schema and runtime check: `grimoire/scripts.md`.
- **CS2 weapon review gates.** Knife and Glock-18 routes use family-specific component contracts. The review records exactness tier, family identity, painted-region and projection coverage, per-region confidence, approximation notes, and versioned review-scene metadata; component-coverage and map-stripped blockout gates prevent a convincing texture from standing in for real structure. Ships with the CS2 domain plugin; see its `docs/cs2/review-gates.md`.
- **Resumable local workflow.** `forge/state.py` records an ordered, evidence-backed intake/pass checklist for the generic profile and every registered domain (in-repo `character`, plus installed domain plugins such as CS2 and `animated-character` from plugin-character). `forge/next.py --state` resumes from that checklist while the existing spec, render, and review gates remain authoritative.
- **Material reference pipeline.** Every visible material region can be cropped, analyzed, resolved against the versioned Three.js material registry, fitted into `ObjectSculptSpec`, rendered from controlled camera views, and accepted only after a per-region comparison gate. See [`docs/materials/README.md`](docs/materials/README.md).
- **Python-assisted browser rendering.** Python may orchestrate camera batches, hashes, manifests, and deterministic diagnostics, but the target browser Three.js route remains the rendering authority. See [`grimoire/build/python_threejs_render_bridge.md`](grimoire/build/python_threejs_render_bridge.md).

## How it works

A staged sculpting pipeline turns the reference image into a spec, then generates and vision-reviews one build pass at a time — `blockout → structural → form → material → surface → lighting → interaction → optimization` — self-correcting until every identity-defining feature clears its threshold. Deterministic Python scripts handle validation and gating; model tokens are spent only on visual judgment and code. That is the token-efficiency design: scripts enforce, the model judges; pure Python 3.10+ stdlib (no pip, PIL, numpy, or Playwright); only the unlocked pass is generated; the strict gate fails before codegen; each pass is judged from one packaged comparison sheet; the output is diffable TypeScript plus a JSON spec. Full pipeline diagram, gates, self-correction logic, script reference, and token breakdown: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/TOKEN_COST.md](docs/TOKEN_COST.md).

## Quick start

Needs **Node.js ≥ 18, Git and Python ≥ 3.10**, and one of Claude Code, Codex, OpenCode or Hermes.

### 1. Install the base skill

```bash
npx --yes img2threejs@latest install   # links the skill into every agent it finds
npx --yes img2threejs@latest doctor    # one line per agent: "managed" means installed
```

**Hermes users**, also link the skill into your profile (the installer only writes `~/.hermes/skills/`):

```bash
ln -sfn ~/.hermes/skills/img2threejs ~/.hermes/profiles/${HERMES_ACTIVE_PROFILE:-img2threejs}/skills/img2threejs
```

Then **restart your agent**. For the base skill alone go to step 4; for plugin workflows continue with steps 2–3. Manual or single-agent install, letting your agent install it, troubleshooting, update and uninstall, and other agents such as Cursor: [`docs/INSTALL.md`](docs/INSTALL.md). Already installed? Update with the matching row in [`docs/INSTALL.md` §4](docs/INSTALL.md#4-update-an-existing-install).

### 2. Install the plugin harness

The default install selects character, cs2, interior and pixi2d; Jev is opt-in. An explicit subset is allowed; a missing domain must not silently become generic. Plugins use the separate `img2` harness (`~/.img2`); bootstrap it once:

```bash
npx --yes @img2threejs/img2@latest install --yes
npx --yes @img2threejs/img2@latest plugins       # the live catalog
```

It links an `img2` command if `~/.local/bin`, `/opt/homebrew/bin` or `/usr/local/bin` is on your `PATH`; otherwise use the `npx --yes @img2threejs/img2@latest` form, or `alias img2='npx --yes @img2threejs/img2@latest'`. What it changes on your machine: [`docs/INSTALL.md` §3](docs/INSTALL.md#3-required-plugins-and-runtime-preflight).

### 3. Plugin selection and readiness

Full catalog table, routed-plugin table, evidence limits, and routed entrypoint commands: `readme-plugins-and-routing.md`. The rules that block a run:

- The routed set is pinned in the harness's `plugins.lock.json`; provisioning records an explicit subset (default character, cs2, interior and pixi2d) in `$IMG2_HOME/runtime/selectors.json`. Run `python3 forge/preflight.py` from this checkout before routing. Default host-model preflight requires selected domain plugins at their pins and resolved route dependencies, without probing Jev even in older all-five selections. Jev is not required for host routing or likeness review; only `python3 forge/preflight.py --decider jev` requires pinned Jev and usable auth. Unselected capabilities say `not installed by choice`.
- An installed domain plugin contributes its checklist steps, evidence collection, spec augmentation (quality floors merge raise-only), and blocking review gates. With no plugins installed, the base has `generic` and `character` profiles. A profile whose plugin is missing (`cs2`, `animated-character`) fails loud naming what is installed; it never silently downgrades. The base skill is not a plugin: **do not use `img2 add` to install this repository.**
- The private `environment` plugin needs a GitHub account with access to its repository and working Git credentials; the public `img2-environment` installer can bootstrap the harness but does not grant that access. Hermes users link each plugin by hand ([`docs/INSTALL.md` §3](docs/INSTALL.md#3-required-plugins-and-runtime-preflight)). Why a run cannot see an installed plugin: [`docs/PLUGINS.md`](docs/PLUGINS.md). To write a plugin, follow [WRITING_A_PLUGIN.md](https://github.com/img2threejs/img2/blob/main/docs/WRITING_A_PLUGIN.md).
- Interior requires `interior-bpy>=4.3` through trusted `IMG2_BLENDER_PYTHON`, not a separate Blender CLI. The isolated [E2E runner](docs/E2E.md) accepts object roles and typed observations for room routing.
- **Routed integration is routing only.** Read [`grimoire/intake/routing.md`](grimoire/intake/routing.md) before routing or creating children. Decide an eligible owner, then optionally initialize pending child states with independently approved harness pins; neither result builds or accepts anything. Ordinary `forge/route.py` uses `--decider model` (default), with no Jev installation, login or TTY requirement. Missing answers return `questions-ready` and a `questionsRef`; read the bound images, answer with the current host model, then resume using accumulated `--model-answers`. The local `authorizationId` binds this routing request only, not build/review/repair or delivery authority. `--model-id` defaults to the logical selector `host-agent`; it is not a verified provider identity. Integrated build strategy, review, repair and completion are unavailable for everyone in this release, including with explicit Jev or caller-supplied policy. No production lifecycle policy ships; do not request login to unlock these commands. `decision.py`, `terminal.py`, `cs2_evidence.py` and `route.py --complete-child` return exit 3 with `status: unsupported` and `reasonCode: routing-only`, even through `img2 core-run` with policy flags. A pending child is not a build or a deliverable.
- **Jev is opt-in only.** Explicit `--decider jev` requires pinned Jev and the user's image-disclosure and paid-call consent for routing. Only if the user chooses Jev, the **user**, not the agent, runs `img2-jev login` and `img2-jev consent authorize-decisions --workspace WS --run-id RUN --token-budget N --accept-image-disclosure --accept-paid-calls`. Never paste a key into chat. Missing consent suspends explicit Jev routing; an authenticated decline is distinct from an outage. Neither permits disclosure to another recipient. `--fallback-command` and `--fallback-sha256` are refused before any executable fallback work; the standalone OMP fallback adapter also refuses. Standalone textured `likeness.py` is separate; its explicit Jev path still requires the same consent.

### 4. Run a reconstruction in your agent

Restart the agent (or start a new session) after installing skills. In Claude Code, attach an image or give its path and invoke:

```text
/img2threejs Rebuild the object in ./reference.png as a procedural Three.js model.
Keep its proportions, silhouette and colours. Follow the quality gates.
Report the output files, render-review evidence and any inferred regions.
```

In another host, ask the agent to use the installed `img2threejs` skill with that image. For a plugin workflow, name the profile explicitly, for example `Use img2threejs with the installed cs2 domain and ./reference.png. Follow the cs2 profile and its family-specific reconstruction and review gates.` or `Use img2threejs with the installed character plugin and ./reference.png. Follow the animated-character profile. Do not claim animation readiness until its rig gates pass.`

The agent validates the image, writes an assessment and spec, generates the factory pass by pass, and reviews rendered comparisons. Installation alone does none of that. For a multi-session reconstruction, run these from the skill root:

```bash
python3 forge/state.py init --reference <image> --profile procedural-character --spec object-sculpt-spec.json
python3 forge/next.py --state .img2threejs/state.json
```

When you already know what "correct" means, say so — fidelity, materials, runtime, and gate lines in the prompt map onto real gates. The driving-harder prompt template, subject-specific additions (person likeness, quadruped creature, candy-coat finish, cost ceiling), and the GLB-reference Build/Polish/Animation prompts are in `readme-scripts-prompts-and-roadmap.md`. For the GLB route: the GLB is a measurement instrument and never ships; rigging/animation are usually absent from the asset (`skinCount: 0`, `animationCount: 0`), texture images and normal maps are deliberately not copied, and nothing finer than the node's cell size can be carried. Run the one prompt that matches your situation, not all three in sequence.

### 5. Audit and maintain the installation

```bash
npx --yes img2threejs@latest doctor   # base-skill host/link report
img2 doctor                         # static audit of registered plugins
img2 update cs2 --check              # read-only check for a newer plugin version
img2 update cs2                     # install a newer available plugin version
img2 remove cs2                     # unlink owned links and back up the managed checkout
```

Neither doctor command proves visual likeness or animation quality; those require the reconstruction's render and domain gates. `img2 update --check` exits 1 when an update is pending, not only on errors. Local `--link` checkouts are live and are not fetched by update. Symptoms and fixes: [`docs/INSTALL.md` §6](docs/INSTALL.md#6-when-something-is-off); plugin audit exit codes and replacement behaviour: the [img2 README](https://github.com/img2threejs/img2#refs-replacement-and-common-refusals).

## Core scripts

The scripts run from the skill root and need only Python 3.10+ — nothing to install.

```bash
python3 forge/stage1_intake/probe_image.py <image>
python3 forge/stage2_spec/new_pre_spec_assessment.py "Name" --image <image> --out assessment.json
python3 forge/stage2_spec/new_sculpt_spec.py "Name" --image <image> --assessment assessment.json --out spec.json
python3 forge/stage2_spec/validate_sculpt_spec.py spec.json --strict-quality
python3 forge/stage3_build/generate_threejs_factory.py spec.json --out src/createObjectModel.ts
```

The factory generator repeats the strict-quality gate and is fail-closed: on failure it returns `BLOCKED` with the spec artifact, failure metrics, causes, and next action, and does not write a factory. `--allow-nonstrict` is only for explicit legacy test fixtures, never production output.

The full curated scripts table (`forge/` holds around ninety modules), optional reference-fidelity tooling (SAM2, Depth Anything V2, MediaPipe, Chrome DevTools, Three.js inspection, Playwright, Context7 — these never approve a pass or silently provide geometry), and the optional GLB-baseline character pipeline (only when a build has a GLB to measure; otherwise use the core image-driven pipeline) are in `readme-scripts-prompts-and-roadmap.md`. The executable reference with every flag is [`grimoire/scripts.md`](grimoire/scripts.md), and the gate-by-gate contract is [`grimoire/review/gates_reference.md`](grimoire/review/gates_reference.md).

## What you get

- An `ObjectSculptSpec` JSON: the full component tree, materials, repetition systems, sockets, and a recorded review history for every pass.
- A TypeScript `createObjectNameModel(spec, options)` factory returning a `THREE.Group`, with `root.userData.sculptRuntime` exposing nodes, sockets, colliders, and destruction groups.
- For character builds, `root.userData.rig`: bones, one shared `Skeleton`, bone order and index map, and a `bound` flag computed from whether every skinned mesh actually bound.
- A render plus comparison sheets documenting the fidelity at each pass.

Script-by-script reference and full output artifacts: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). Roadmap (shipped v1.0–v2.0, next v2.1 Character Split through v3.0 Procedural World): [ROADMAP.md](ROADMAP.md), with the summary in `readme-scripts-prompts-and-roadmap.md`; technical specification: [docs/UPGRADE_PLAN.md](docs/UPGRADE_PLAN.md).

## Honesty about limits

A single image cannot reveal hidden sides or guarantee exact geometry. The skill states plainly when output is approximate, stylized, or low-poly, and infers unseen faces by mirroring visible ones rather than faking confidence. It is strong for hard-surface objects; characters are stylized reconstructions, not photoreal likeness. "This cannot reach the requested fidelity from this image" is a valid, expected result.

## Contributing, support, license

Contributions are welcome — procedural material recipes, new gates, host coverage, and demos especially. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [roadmap](ROADMAP.md). img2threejs is free and open source; support via [Ko-fi](https://ko-fi.com/O8A625YLSR) or the [donate page](https://img2threejs.io/donate.html) (VietQR / MoMo / PayPal). License: Apache License 2.0, see [LICENSE](LICENSE).

## Detail Files

Open these with `muse.read` when the topic comes up.

- `~/workspace/custom-skills/img2threejs/readme-demos-and-sponsors.md` — full live-demo table with live/source links and built-with versions, star-history note, support links, and the five sponsor descriptions (MiniMax, Atlas Cloud, Tripo, Hyper3D, Infistar) with their links and terms. Open for demos, support, or sponsors.
- `~/workspace/custom-skills/img2threejs/readme-plugins-and-routing.md` — generated plugin catalog table, provisioning/preflight detail, routed-plugin table, host-usage and token-budget limits, Jev consent commands, CS2 0.3.0 terminal-gate ABI, observed-evidence limits, and routed entrypoint commands with harness pins. Open before plugin selection, preflight, routing, Jev, or CS2 evidence work.
- `~/workspace/custom-skills/img2threejs/readme-scripts-prompts-and-roadmap.md` — driving-harder prompt template and subject additions, GLB-reference Build/Polish/Animation prompt table, token-efficiency rationale, full curated scripts table, optional reference-fidelity tooling, optional GLB-baseline character pipeline, and shipped/next roadmap. Open for prompts, a specific script's role, optional tooling, or roadmap detail.
