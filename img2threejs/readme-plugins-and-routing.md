# img2threejs — plugins and routing

Full catalog tables, evidence limits, and routed entrypoint commands. Open this before plugin selection, preflight, routed integration, Jev consent, or CS2 evidence work; `README.md` in this directory holds the blocking warnings.

## Plugin selection and readiness

<!-- plugins:start -->
| Plugin / source README | Adds | Access | Install after harness setup |
|---|---|---|---|
| [character](https://github.com/img2threejs/plugin-character) | Character rigging and animation: skeleton from a GLB, skin conditioning, clip measurement, action design, and a twelve-check rig gate. | Public | `img2 add character --yes` |
| [cs2](https://github.com/img2threejs/plugin-cs2) | Counter-Strike 2 weapon and glove skin reconstruction: intake contract, authoritative classification, finish/material recipes, and a blocking review gate. | Public | `img2 add cs2 --yes` |
| [environment](https://github.com/img2threejs/plugin-environment) | Install and manage the private img2 environment plugin through the img2 harness. Authorized GitHub access is required. | **Private — authorized Git access required** | `img2 add environment --yes` |
| [hello-cube](https://github.com/img2threejs/plugin-hello-cube) | Turn an image into a deterministic Three.js cube (contract exerciser) | Public | `img2 add hello-cube --yes` |
| [img2glb](https://github.com/img2threejs/plugin-img2glb) | Turn an image into a GLB 3D mesh via the hosted TRELLIS space | Public | `img2 add img2glb --yes` |
<!-- plugins:end -->

The table above is generated from the live catalog (`scripts/ci/plugin_table.py`); list all
plugins with `img2 plugins`. Open each plugin's linked README for its input requirements,
dependencies and tool setup.

The catalog includes optional extras; the routed set is pinned separately in the
harness's `plugins.lock.json`. Provisioning records an explicit subset (default character, cs2,
interior and pixi2d) in `$IMG2_HOME/runtime/selectors.json`. Run `python3 forge/preflight.py`
from this checkout before routing: default host-model preflight requires selected domain plugins
at their pins and resolved route dependencies, without probing Jev even in older all-five selections.
Jev is not required for host routing or likeness review. Only `python3 forge/preflight.py --decider jev`
requires pinned Jev and usable auth. Unselected capabilities say `not installed by choice`.
Older published installers may still install only the skill; bundled install/repair integration
is not supplied by this core check. See [§3](docs/INSTALL.md#3-required-plugins-and-runtime-preflight).
The isolated [E2E runner](docs/E2E.md) accepts object roles and typed observations for room
routing; interior requires `interior-bpy>=4.3` through trusted `IMG2_BLENDER_PYTHON`, not a separate Blender CLI.

Manual registry inspection example (not a complete default installation):

```bash
img2 add cs2 --yes
img2 list
img2 doctor
img2 sync --check
```

An installed domain plugin contributes its checklist steps, evidence collection, spec
augmentation (quality floors merge raise-only), and blocking review gates. With no plugins
installed, the base has `generic` and `character` profiles. A profile whose plugin is
missing (`cs2`, `animated-character`) fails loud naming what is installed; it never silently
downgrades. The base skill is not a plugin: **do not use `img2 add` to install this repository.**

**Private `environment` plugin:** needs a GitHub account with access to its repository and working
Git credentials. The public [`img2-environment`](https://www.npmjs.com/package/img2-environment)
installer can bootstrap the harness but does not grant that access. Hermes users link each plugin
by hand ([`docs/INSTALL.md` §3](docs/INSTALL.md#3-required-plugins-and-runtime-preflight)). Why a run
cannot see an installed plugin, and how plugins reach the pipeline: [`docs/PLUGINS.md`](docs/PLUGINS.md).
To write a plugin, follow [WRITING_A_PLUGIN.md](https://github.com/img2threejs/img2/blob/main/docs/WRITING_A_PLUGIN.md).

**Routed integration: routing only.** Read [`grimoire/intake/routing.md`](grimoire/intake/routing.md)
before routing or creating children. Decide an eligible owner, then optionally initialize pending
child states with independently approved harness pins. Neither result builds or accepts anything.
Ordinary `forge/route.py` uses `--decider model` (default), with no Jev installation, login or TTY
requirement. Missing answers return `questions-ready` and a `questionsRef`; read the bound images,
answer with the current host model, then resume using accumulated `--model-answers`. The local
`authorizationId` binds this routing request only, not build/review/repair or delivery authority.
`--model-id` defaults to the logical selector `host-agent`; it is not a verified provider identity.
Explicit `--decider jev` still requires pinned Jev and the user's image-disclosure and paid-call
consent for routing. Integrated build strategy, review, repair and completion are unavailable
for everyone in this release, including with explicit Jev or caller-supplied policy. No production
lifecycle policy ships; do not request login to unlock these commands.

Host usage: `0/0` means unavailable or unverified, not measured zero. Positive counts are
self-reported. CLI receipt displays and exports are not measured charges; `--token-budget` limits
supplied counters, not host spend. `--require-enforceable-spend-cap` refuses before routing.
The v1 per-decision limit remains 64,000 tokens: the 227,239-token dragon case still overruns it.
See [deciders](grimoire/intake/routing.md#51-explicit-no-account-routing-decider).

| Plugin | Adds | Output kind | Reached when |
|---|---|---|---|
| `interior` | One enclosed metric Blender room, PBR/export and composition handoff | `3d-scene` | one enclosed `scene-container`; native geometry, material/part captures and semantic review remain separate gates |
| `character` | Rigged characters with frozen-pose parity and blocking rig gates | `rigged-3d` | explicit rig intent and actual per-child approved runtime/rig evidence; a narrow live probe is not blanket qualification |
| `cs2` | CS2 skin spec augmentation inside a base child | `spec-augmentation`, ending as a `3d-object` | authoritative source/classification approval plus mechanical and semantic terminal gates |
| `pixi2d` | Editable artwork in an existing PixiJS host | `2d-scene` | explicitly `--expected-output 2d`; never a downgrade from 3D |
| `jev` | Optional image-aware routing advice | none; advice only | explicit login and per-run four-purpose disclosure/paid-call consent |

`interior`, `pixi2d` and `jev` are absent from the generated catalog table above: confirm local
availability with `img2 plugins` and `img2 doctor`; routing installs nothing. Only if the user
chooses Jev, the **user**, not the agent, runs:

```bash
img2-jev login
img2-jev consent authorize-decisions --workspace WS --run-id RUN --token-budget N \
  --accept-image-disclosure --accept-paid-calls
```

Never paste a key into chat. Missing consent suspends explicit Jev routing; an authenticated
decline is distinct from an outage. Neither permits disclosure to another recipient.
`--fallback-command` and `--fallback-sha256` are refused before any executable fallback work;
the standalone OMP fallback adapter also refuses.

CS2 0.3.0 uses a paired, incompatible `--terminal-request` gate ABI. Core binds an immutable
per-run descriptor into the authenticated review; the global locator is discovery only.
`forge/cs2_evidence.py prepare|consult` returns `routing-only` before policy loading or capture.
The retained [CS2 evidence protocol](docs/PLUGINS.md#cs2-run-request-protocol) is not a supported
CLI workflow or a terminal acceptance path in this release.

Observed evidence is narrow: actual Chrome scene placement/composition/measurement and CS2
capture/replay fixtures, a bpy interior geometry audit with four views, 925 character pose vertex
comparisons, and Pixi authority/replay probes. Synthetic self-reference does not prove identity or
artwork quality. No held-out real-image/expert qualification, renewed live Jev delivery or release
acceptance is claimed. Initialized children and completed child rows remain progress; composition
and independent scene acceptance are separate. Commands, exact trust boundaries and integration
status: [`grimoire/intake/routing.md`](grimoire/intake/routing.md); plugin-side contract:
[`docs/PLUGINS.md`](docs/PLUGINS.md#routed-plugins-and-the-advisory-boundary).

---

## Routed entrypoints (routing only)

Run from the base checkout. `WS` is the parent workspace. Interior/native 3D uses the object
proposals and intent; Pixi requires explicit 2D:

```bash
python3 forge/route.py --workspace WS --run-id RUN --image ref.png --objects objects.json --explicit-route interior
python3 forge/route.py --workspace WS --run-id RUN --image ref.png --objects objects.json --explicit-route base:generic
python3 forge/route.py --workspace WS --run-id RUN --image ref.png --expected-output 2d --explicit-route pixi2d
```

Child creation additionally needs the independently approved harness pins. Resume with real,
accumulated host answers before requesting pending child states:

```bash
# Independently approved canonical paths and digests, never workspace-supplied approvals.
PINS=(--harness-root R --harness-sha COMMIT --harness-executable R/bin/img2.mjs --harness-sha256 HEX)
python3 forge/route.py --workspace WS --run-id RUN --image ref.png --objects objects.json \
  --model-answers answers.json --create-children "${PINS[@]}"
```

`decision.py`, `terminal.py`, `cs2_evidence.py` and `route.py --complete-child` return exit 3
with `status: unsupported` and `reasonCode: routing-only`, even through `img2 core-run` with
policy flags. Run `forge/next.py --state <child-state>` to inspect a pending checklist without
changing it. A pending child is not a build or a deliverable. Standalone textured `likeness.py`
is separate; its explicit Jev path still requires the existing image-disclosure and paid-call consent.
