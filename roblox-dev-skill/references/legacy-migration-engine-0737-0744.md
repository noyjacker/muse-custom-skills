# Legacy Migration — Engine Changelog Detail, 0.737–0.744

Per-version evidence for engines 0.737–0.744 and the 2026-10-16 to
2026-10-21 documentation changes: exact Studio probe results, error messages,
dump counts, and provenance. Sections are newest first. Rows marked *(Studio)*
were run in Studio as each section describes; *dump only* rows were not run.
Where a row carries an **Update**, the update is the current status. Several
rows were superseded in 0.745/0.746 — check `legacy-migration.md` → *Latest
Verified Status* before acting on a "not usable" row.

### October 2026 — engine 0.744.0.7441077 (ingested 2026-10-22)

Derived by diffing the **0.743 and 0.744 Full API Dumps locally** with
`tools/robloxdocs/diff-api-dumps.py`, 2026-10-22. **947 classes (+4), 652 enums (+1), 266
classes named `*Service` (346 tagged `Service`), 48 deprecated classes (574 members).** Luau has
no 0.744 release yet (latest 0.743). Every row marked *(Studio)* was run in Studio 0.744.0.7441077
from an ordinary server `Script`, a `LocalScript` during a playtest, or MCP `execute_luau` for the
plugin level; the probe scripts were removed. The engine reference on create.roblox.com still
reads 0.743 (`STUDIO_VERSION`), so **none of the new members below has a docs page yet**.

**The headline:** of the 147 developer-visible changes, the ones that look most usable are not.
The two new easing styles are rejected by everything that takes an easing style, and the
avatar-rules APIs a Script can now call ran without error and changed nothing visible.

| Change | Action Required |
|--------|-----------------|
| `Enum.EasingStyle` +`Bezier` (11), +`Spring` (12) | **Not usable.** `TweenInfo.new(0.5, Enum.EasingStyle.Spring)` and `TweenService:GetValue(0.5, Enum.EasingStyle.Spring, …)` both error `… does not support Enum.EasingStyle.Spring or Enum.EasingStyle.Bezier`, from a Script and a LocalScript. Setting `UIPageLayout.EasingStyle = Enum.EasingStyle.Spring` raises no error but reads back `Back`, the default *(Studio)*. Keep the existing styles |
| ~60 `Avatar*Rules` properties (`AvatarBodyRules.AvatarType` / `HeadOverride` / `ScaleMode`, `AvatarAccessoryRules.LimitBounds`, `AvatarAnimationRules.*Override`, `AvatarClothingRules.*`, `AvatarCollisionRules.*`), `StarterPlayer.PlaceAvatarRules`, `Humanoid:ApplyAvatarRulesAsync(avatarRules)`, `Player:LoadCharacterWithAvatarRulesAsync(avatarRules)`: `RobloxScriptSecurity` → **`None`** with the new `AvatarAppearance` capability; the two methods now take a `Variant` | **Callable, but no effect observed.** A server Script creates `AvatarRules` and `AvatarBodyRules`, writes `AvatarType = R6`, `HeadOverride = 123` and `LimitBounds`, and sets `StarterPlayer.PlaceAvatarRules` (it reads `nil` by default). `ApplyAvatarRulesAsync` and `LoadCharacterWithAvatarRulesAsync` with an R6 rule both returned without error, and the character **stayed R15** (no `Torso`). Passing a table instead of an instance fails `Unable to cast value to Object` *(Studio)*. There is no docs page, so what a rule is meant to do is unknown. Keep avatar settings in the **Avatar Settings** window. `AvatarRules.AvatarType` is deprecated (→ `AvatarBodyRules.AvatarType`) and still `RobloxScriptSecurity`, and `AvatarAbilityRules` is too: `Instance.new` fails `lacking capability RobloxScript` *(Studio)* |
| `RunService:IsEdit()` (`PluginSecurity` → `None`) and `RunService.RunState` read (`PluginSecurity` → `None`), both + `PluginOrOpenCloud` | **Still plugin-only.** A Script and a LocalScript each fail `lacking capability PluginOrOpenCloud`; `execute_luau` gets `true` and `Enum.RunState.Stopped` *(Studio)*. In game code use `RunService:IsStudio()` |
| **`Lighting.Technology` deprecated** → `LightingStyle` | Nothing to migrate in game code: `Technology` is `RobloxScriptSecurity` (a Script and `execute_luau` both fail to read it, `lacking capability RobloxScript`), and `LightingStyle` reads `Realistic` *(Studio)*. Set lighting in the Properties window; `LightingStyle` is plugin-only to write (see the 0.740 row) |
| `+CollectionService:GetCollections(instance)` → `Array` | **Returns `{}`** for a part with two tags, for a character and for `workspace`, from a Script and a LocalScript, when no collection matches them *(Studio)*. It is not a tag lookup: keep `GetTags` / `GetTagged` |
| `AnimationPlayer`: `NotCreatable` removed, `Hidden` dropped from `AnimationContent` / `Enabled` | **Still not usable:** every member is `RobloxScriptSecurity`, and `Instance.new("AnimationPlayer")` now fails `lacking capability RobloxScript` from a Script and from `execute_luau` *(Studio)* |
| `+AudioSearchParams.SortType` (`+Enum.AudioSortType`: `Relevance`, `MostUsed`, `Trending`, `RecentlyCreated`, `ShortestToLongest`, `LongestToShortest`), `+AudioSearchParams.MaxPageSize` | A Script sets and reads both *(Studio)*. Whether `AssetService:SearchAudioAsync` (the deprecated `SearchAudio`'s replacement) honours them was not run |
| `Sound.AudioContent`, `AudioPlayer.AudioContent`: `Hidden` removed | Now shown in the Properties window; scripts could already use them (`file-formats-and-assets.md`) |
| `Studio.PluginDebuggingEnabled`: `PluginSecurity` → `RobloxScriptSecurity` | A plugin can no longer read it: `execute_luau` fails `lacking capability RobloxScript` *(Studio)* |
| `+ScriptDocument:IsReadOnly()` / `GetReadOnlyReasons()` / `AddReadOnlyReasonsAsync()` / `RemoveReadOnlyReasonsAsync()` (`PluginSecurity`); `+WrapLayer.RotateScaleDeformationMap` / `ScaleOnlyDeformationMap` / `TargetShaping` (read `None`, write `PluginSecurity`) | Plugin APIs (*dump only*): a `ScriptDocument` exists only for a script open in the editor, so they were not run |
| New `TestCoordinatorService`, `CloudClientService`, `AppHandle`, `ParticipantHandle`; `+RealtimeMedia.Disconnected` / `IsConnectionWeak`, `+VideoCaptureService:SetMockInputAsync` / `ClearMockInput` (`InternalTest`); `+ControlState:HasField` (`NotBrowsable`) | Not usable: `GetService("TestCoordinatorService")` and `GetService("CloudClientService")` return `nil` *(Studio)*; the rest need `InternalTest` (*dump only*) |
| Roblox-internal (*dump only*): `TextChatService.CoreMessageReceived` / `ChatIsLoaded`, `*HandleAdornment.DoubleSided` (`Hidden`), `InputAction` / `InputBinding` / `InputContext.Editor` (`NotScriptable`), `SoundService` detached-playback members, `ExperienceService:IsInExperience`, `LinkingService` / `NotificationService` / `ProjectService` / `CallingService` additions, `Enum.FriendsCallingEndReason` +`NoReason` | Ignore for game code: all `RobloxScriptSecurity` or higher |

### October 2026 — documentation changes 2026-10-16 to 2026-10-21 (engine still 0.743)

From the Roblox/creator-docs commits of 2026-10-16 to 2026-10-21, re-checked against the 0.743
dump and, where marked *(Studio)*, run in Studio 0.743.0.7431133 on 2026-10-21.

| Change | Action Required |
|--------|-----------------|
| **Platform-integrated chat** (new page, 2026-10-20): an opt-in `TextChatService.PlatformIntegratedChat` mode (`RobloxScriptSecurity`: a Properties-window setting no script can read), **required for all games from May 2027**, in which code cannot read chat text | With it enabled, `TextChatMessage.Text` / `PrefixText` read `""`, `Player.Chatted` did not fire, `TextChannel:SendAsync()` returned `nil`, and `TextChatCommand.Triggered` still got the full line *(Studio)*. Move chat commands to `TextChatCommand` and custom chat UI to `TextChannelWindow`; see `networking.md` |
| **`Workspace.AvatarUnificationMode` no longer has an effect**: every `Enum.AvatarUnificationMode` item is deprecated with "R6 avatars always load as R6 rigs" (2026-10-20), and the *R6 to R15 Adapter* page was deleted (2026-10-16) | Nothing to set, and no adapter parts to code around: drop handling for the adapter's invisible R6 proxy parts and its `CollisionHead`. In the 0.743 and 0.744 dumps the property is still there, `NotScriptable` and without a `Deprecated` tag; a Script reading it gets "is not a valid member of Workspace" *(Studio)* |
| `coroutine.finally` is documented on the `coroutine` page (2026-10-20) | **Still `nil`** in Studio 0.743 from a Script and a LocalScript *(Studio)*. See `luau-fundamentals.md`. **Update (0.745): now a function** from a Script, a LocalScript and `execute_luau` in Studio 0.745, and `FFlagLuauCoroutineFinally` is `True` in Studio's and every player client's published flags *(Studio)*; see `luau-fundamentals.md` |
| `Enum.PlayerDeviceTrustLevel` / `PlayerDeviceTrustDecision` documented (2026-10-21), for a `Player.DeviceTrustLevel` property | **Does not exist in the engine yet:** neither enum nor the property is in the 0.743 or 0.744 dump, and `Enum.PlayerDeviceTrustLevel` errors *(Studio)*. See `security-hardening.md`. **Update (0.745): shipped.** `Player.DeviceTrustLevel`, both enums and `IntegrityService` are in the 0.745 dump; see `legacy-migration-engine-0745-0746.md` |
| `AnalyticsService:LogJourneyEvent` **removed from the docs** (2026-10-21) | Still in the 0.743 and 0.744 dumps (`Security: None`), and a Script can still index it *(Studio)*. **Update (2026-11-03):** the page is back, with a guide; see `legacy-migration-engine-0745-0746.md` |
| `BasePart.CenterOfMass` summary corrected: it is the **local** position relative to the part's `CFrame`, not a world position | A part at `(100, 50, -30)` reads `CenterOfMass = 0, 0, 0` and `AssemblyCenterOfMass = 100, 50, -30` *(Studio)*. Use `AssemblyCenterOfMass` for a world position |
| `Player:Kick()` from the server: a custom message over **500 bytes** is discarded and the default notice shown | Keep kick reasons short (*docs*; see `security-hardening.md`) |
| `KeyCode.MouseWheel` / `TrackpadPinch` / `TouchPinch` (`Direction1D`) and `MouseDelta` / `TouchDelta` / `TrackpadPan` (`Direction2D`) report **velocities per second** under the Input Action System | One simulated wheel notch read about `15` for about 0.066 s *(Studio)*. See `project-structure.md` |
| `AssetService:CreateAssetAsync` accepts `Enum.AssetType.Audio` with an `AudioTextToSpeech` root, for reusable text-to-speech assets; `BadgeService:GetBadgeInfoAsync` documents `AwardCount`, `PastDayAwardCount` and `Rarity`; `AudioFader.Volume` range is 0–10 (was documented 0–3); `TextChannelWindow.FontFace` / `UseDefaultFont` documented | *Docs only*, not run here (the first uploads an asset). `FontFace` and `UseDefaultFont` were set from a LocalScript *(Studio)* |

### October 2026 — engine 0.743.0.7431133 (ingested 2026-10-17)

Derived by diffing the **0.742 and 0.743 Full API Dumps locally** with
`tools/robloxdocs/diff-api-dumps.py`, 2026-10-17. **943 classes (+4, −1), 651 enums (+4, −1),
264 classes named `*Service` (344 tagged `Service`), 48 deprecated classes (573 members).** Luau
0.743 (2026-10-16) — see `luau-fundamentals.md`. Every row marked *(Studio)* was run in Studio
0.743.0.7431133 from an ordinary server `Script` (`Sandboxed = false`) or a `LocalScript` during a
playtest, and from MCP `execute_luau` for the plugin level; the probe scripts were removed. Docs
were checked in Roblox/creator-docs up to 2026-10-16.

**The headline is the same security-model fact as 0.742.** Seven more members went from
`PluginSecurity` or `RobloxScriptSecurity` to `Security: None` with the `PluginOrOpenCloud`
capability, and a game Script still cannot use any of them.

| Change | Action Required |
|--------|-----------------|
| `BaseScript.RunContext` write (`PluginSecurity` → `None`), `Animator:StepAnimations()` (`PluginSecurity` → `None`), `HumanoidRigDescription:GetJoint` / `SetJoint` / `GetR15JointLabels` / `SetTposeAdjustment`, `DigitsRigDescription:SetJoint`, `AnimationRigData:LoadFromModel` (`RobloxScriptSecurity` → `None`); all gained `PluginOrOpenCloud` | **Still plugin-only.** From a server Script each fails with `lacking capability PluginOrOpenCloud` *(Studio)*. Reading `RunContext` works. From `execute_luau` (plugin level) setting `RunContext`, calling `StepAnimations(0.1)` and `GetR15JointLabels()` (15 labels) all work *(Studio)*. Set `RunContext` in the Properties window |
| `Workspace.PlayerScriptsUseInputActionSystem`, `StarterPlayer.CreateDefaultPlayerModule`: `NotScriptable` dropped, Security → **`RobloxScriptSecurity`** (read and write) | **Still not scriptable, but the error changed.** A Script, a LocalScript and `execute_luau` each get `The current thread cannot read 'PlayerScriptsUseInputActionSystem' (lacking capability RobloxScript)` *(Studio)*; it used to be "is not a valid member of Workspace". Set both in the Properties window. The official pages show the same change (2026-10-16) **Update (0.745):** `CreateDefaultPlayerModule` went on to `None` + `PluginOrOpenCloud`: a Script now fails `lacking capability PluginOrOpenCloud` and `execute_luau` can read it. `PlayerScriptsUseInputActionSystem` is unchanged |
| `+MarketplaceService:GetPassOwnershipAsync(user: Player, gamePassId: int64)` → `Dictionary`, Yields, `AssetRead` capability | **Answers since 2026-11-07,** with `{ Owned, Active }` *(Studio)*; see `legacy-migration-engine-0745-0746.md`. Passing a UserId instead of the `Player` fails with "Unable to cast value to Object". There is no docs page. Keep `UserOwnsGamePassAsync(player.UserId, passId)` for now (`monetization.md`) |
| `WorldRoot:Shapecast(part, direction, params, cframeOverride?, sizeOverride?)`: two new optional parameters, documented on the `WorldRoot` page | **Not enabled:** passing either one errors `Shapecast cframeOverride and sizeOverride are not enabled yet!` *(Studio)*. Cast from a part that is already where you want it, or use `Blockcast` / `Spherecast` with an explicit `CFrame` and size. **Update (0.745): both overrides now work.** With `cframeOverride` a cast from a part 1,000 studs away hit a target under the override (distance 8.5); a 20-wide `sizeOverride` hit a target 8 studs off-centre that the 2-wide part missed; the part itself did not move *(Studio)*. They are documented on the `WorldRoot` page |
| `LayerCollector:GetGuiObjectsAtPosition(x, y)`: `RobloxScriptSecurity` → `None` (`UI` capability) | **Usable from a LocalScript.** `screenGui:GetGuiObjectsAtPosition(x, y)` returned only that ScreenGui's frame, while the older `PlayerGui:GetGuiObjectsAtPosition` returned objects from every ScreenGui *(Studio)*. Called 0.5 s after parenting, before layout, both returned an empty list, so take the coordinates from `AbsolutePosition` once the GUI has rendered. Not on the `LayerCollector` page yet |
| `+InputBinding.Deadzone` (`NumberRange`, default `0.1`–`1`, `Input` capability) | A LocalScript reads the default and writes `NumberRange.new(0.25, 0.9)` *(Studio)*. Whether it changes analog input was **not** verified, and there is no docs page. Leave it at the default until it is documented |
| `+UIDragDetector.Selectable` (bool, default `true`), `+Player.EmotesLoaded` (event), `+StarterGear.Loaded` (bool, `ReadOnly`) | Usable: a LocalScript reads and writes `Selectable`. A server Script connects to `EmotesLoaded` (it did not fire within 8 s of a Studio join) and reads `StarterGear.Loaded` (`false` right after join) *(Studio)*. None is documented yet, so do not build on what `Loaded` means |
| `+ParticleEmitter2D` (`NotBrowsable`, 36 members: `Rate`, `Lifetime`, `Emit`, `Clear`, flipbooks, `EmissionMode` via `Enum.ParticleEmitter2DEmissionMode`) | Creatable; parenting it under a `Frame` in `PlayerGui` and calling `Emit(5)` raised no error *(Studio)*. **Whether it renders was not checked**, and there is no docs page |
| `+PhysicsActivitySensor` (`SensorBase`), `+FeatureMatchingTable`, `+InputReplayService` (no members) | Not usable: `Instance.new("PhysicsActivitySensor")` fails with `lacking capability InternalTest`; `GetService("InputReplayService")` returns `nil` *(Studio)*. `FeatureMatchingTable` is creatable but its `Data` is `NotScriptable` and it has no docs page |
| **`AnimatedImageTrack` class REMOVED**; `AnimatedImageService` reworked (its seven track methods, from `GetTrack` to `UnloadTracks`, replaced by `AddAnimatedImageClipAsync`, `GetAnimatedImageClipFramesAsync` and `GetAnimatedImageClipsChangedSignal`); `Enum.ProjectServiceOperationResult` removed | Nothing to migrate: every removed and every new member is `RobloxScriptSecurity` (*dump*). `Instance.new("AnimatedImageTrack")` now fails *(Studio)* |
| 95 `Avatar*Rules` properties (`AvatarBodyRules.CustomHeadId`, `AvatarAnimationRules.CustomRunAnimationId`, …) and `Humanoid:ApplyAvatarRules` **deprecated** (→ the new `*Override` properties and `ApplyAvatarRulesAsync`); `Enum.AvatarSettings*` items deprecated | Nothing to migrate: in 0.743 all of them, old and new, are `RobloxScriptSecurity` (*dump only*). **0.744 opened the new `*Override` properties and `ApplyAvatarRulesAsync` to scripts**, with no effect observed; see the 0.744 section. Avatar settings stay in the Studio **Avatar Settings** window |
| Docs only: `LogService:GetLogger(name)` and the `Logger` class are documented since 2026-10-15 (both were already in the 0.742 dump) | Usable from a server Script: `GetLogger("Combat")` returns the same `Logger` each time, `:Info("…{count}…", {count = 8})` logs, and a child's `FullPath` is `Combat.Hits`; a name containing `.` errors `Logger name cannot contain '.'` *(Studio)* |
| Docs only: `Enum.GradientType.Elliptical` and `Conical` are documented now (2026-10-15), behind the **Upgraded UIGradients** Studio beta (`FFlagUpgradedUIGradientsBetaFeature = True` in Studio's published flags) | A LocalScript can set `UIGradient.Type = Enum.GradientType.Elliptical` *(Studio)*. Rendering was not checked. Treat it like any Studio beta: not for a published game until it is released |
| Roblox-internal, not callable by you (*dump only*): `Humanoid.InternalAvatarRulesRootPartSize*` (`Hidden`, `NotScriptable`), `TestCase.Check` / `Require` (`CustomLuaState`), `AdPlacement` now `NotBrowsable`, `Enum.FeatureChannelEncoding` / `FeatureNormalization` / `MetadataFieldType`, `Enum.AssetType.AnimatedImage`, 85 `RobloxScriptSecurity`-only changes | Ignore for game code |

### October 2026 — engine 0.742.0.7421053 (ingested 2026-10-11)

Derived by diffing the **0.741 and 0.742 Full API Dumps locally** with
`tools/robloxdocs/diff-api-dumps.py`, 2026-10-11. **940 classes (+10, −1), 648 enums (+8, −1),
263 classes named `*Service` (343 tagged `Service`), 48 deprecated classes (477 members).** Luau 0.742 (2026-10-10) — see `luau-fundamentals.md`.
Every developer-visible row was **run in Studio 0.742.0.7421053** on an empty baseplate, from an
ordinary server `Script` (`Sandboxed = false`) or a `LocalScript` during a playtest, unless it says
*dump only*. None of the new members below has a page on create.roblox.com yet (checked 2026-10-11
in Roblox/creator-docs), and the 742 release notes were still marked Pending.

**The headline is a security model fact, not a new API.** Seven members went from `PluginSecurity`
or `RobloxScriptSecurity` to `Security: None` and gained the `PluginOrOpenCloud` capability. That
does **not** make them scriptable: an unsandboxed game Script does not hold `PluginOrOpenCloud`, and
every one of these writes failed with `lacking capability PluginOrOpenCloud`. The same is true of
the 0.740 fidelity and `Lighting` relaxations: despite `Security: None`, they
are not script-writable either (see the 0.740 rows below).

| Change | Action Required |
|--------|-----------------|
| `Workspace.StreamingEnabled`, `.FallenPartsDestroyHeight`, `.FallHeightEnabled`, `.LuauTypeCheckMode`, `Model.LevelOfDetail`, `MeshPart.RenderFidelity`, `HumanoidRigDescription.OriginOffset`: Security → `None` + `PluginOrOpenCloud` | **Still plugin-only.** A game Script writing any of them fails *(Studio)*; `Model.LevelOfDetail`, `Workspace.LuauTypeCheckMode`, `HumanoidRigDescription.OriginOffset` and `Workspace.ReplicationFrequency` cannot even be **read** from a Script (re-run 2026-10-11). Reading `StreamingEnabled` works. The command bar / a plugin (MCP `execute_luau` too) can write them *(Studio)*. Set them in the Properties window |
| `+Camera.ProjectionType` (`Enum.ProjectionType` `Perspective`/`Orthographic`), `+OrthographicSize`, `+OrthographicMode`, `+ViewStretch` | **Present but not enabled.** From a `LocalScript`, setting `ProjectionType = Orthographic` raises no error, yet reading it back still gives `Perspective`, and `OrthographicSize = 50` reads back `300` *(Studio)*. Do not build an orthographic camera on it yet. **Update (0.746):** documented now, still ignored; the default reads `35` *(Studio)* |
| `+UIBlur` (`UIComponent`: `Color`, `Enabled`, `Strength` (`Enum.UIBlurStrength` `Light`/`Medium`/`Heavy`), `Transparency`) | Creatable, and can be parented under a `Frame` in `PlayerGui` from a `LocalScript` without error *(Studio)*. **Whether it renders a blur was not verified**, and there is no docs page. Check visually before relying on it |
| `+MarketplaceService:CanUsersTransferRobuxAsync(sender: Player, receiverUser)` → `Enum.RobuxTransferEligibility`, Yields; `+MarketplaceService:PromptVIPServerPurchase(player)` | `CanUsersTransferRobuxAsync` errors **"CanUsersTransferRobuxAsync is not enabled"** from a Script *(Studio)*. `PromptVIPServerPurchase` was not called (it opens a purchase prompt), *dump only*. Keep using `PromptRobuxTransferAsync` from `monetization.md` |
| `+MeshPart:GetSurfaceSlotsAsync()`, `+TestService` test registry (`RegisterSuite`, `ListTests`, `RunTestsAsync`, `ResetTestRegistry`, `TestRegistryChanged`, next to the older `RegisterTest`, plus `TestSuite` / `TestResult` / `TestRunResult` / `TestFailure`), `+ModerationService:BindViolationProcessor()` | **Not enabled:** they error with "MeshPart:GetSurfaceSlotsAsync is not yet enabled", "TestService test registration isn't enabled in this session yet." and "Safety callback API is not enabled" *(Studio)*. `TestService.RegisterTestLegacy` is now **deprecated** in favour of `RegisterTest` (*dump only*); nothing to migrate while the new one is off. **Update (0.745):** `RegisterTest` now fails `TestService test registration isn't enabled in this session yet.`; `GetSurfaceSlotsAsync` and `BindViolationProcessor(1, fn)` ("Safety callback API is not enabled") are unchanged *(Studio)* |
| `+Workspace.ReplicationFrequency` / `+ReplicationThroughput` (`Enum.ReplicationMode`) | `PluginOrOpenCloud` for read **and** write: a Script cannot read them *(Studio)*. Properties-window settings |
| `+Decal.ResampleMode` (`Enum.ResamplerMode`), `+SurfaceAppearance.SurfaceSlot` (int) | Usable: a Script reads and writes `ResampleMode` and reads `SurfaceSlot` (`-1` on a new instance) *(Studio)* |
| `Stats:GetMemoryUsageMbFiltered()` / `GetMemoryUsageMbAllCategoriesFiltered()` | Need the `InternalTest` capability; a Script gets "lacking capability InternalTest" *(Studio)*. Not for game code |
| **`AnimatedImage` class and `Enum.AnimatedImagePlaybackState` REMOVED** | Nothing to migrate: every `AnimatedImage` member was `RobloxScriptSecurity` (see the 0.738 row) and `Instance.new("AnimatedImage")` now fails *(Studio)* |
| `+AnimationPlayer` | `NotCreatable` (`Instance.new` fails *(Studio)*); every member `RobloxScriptSecurity`. Not usable. 0.744 dropped `NotCreatable`, and `Instance.new` still fails (`lacking capability RobloxScript`) |
| Roblox-internal, not callable by you (*dump only*): `FriendsCallingService`, `InstanceRegistryService` (`RobloxScriptSecurity`), `HiddenPlayerService` (`RobloxSecurity`), new `AnimatedImageService` / `PackageService` / `PopLatencyService` / `Sound` / `Audio*` members, `TeleportService:TeleportSwitchServer` signature change, `Enum.PioneerSource` +`RobloxPioneerTest`, `TestCase` superclass `Instance` → `Object` | Ignore for game code |

### October 2026 — engine 0.741.19.7411056 (ingested 2026-10-01)

Derived by diffing the **0.740 and 0.741 Full API Dumps locally** with
`tools/robloxdocs/diff-api-dumps.py`, cross-checked by a second, independent all-fields diff, on
2026-10-01. **931 classes (+7, 0 removed), 641 enums (+6), 260 classes named `*Service`, 48
deprecated classes.** No class or enum removals (15 `RobloxScriptSecurity`
`StarterPlayer.GameSettings*` properties went), no new deprecations, no `Capabilities` changes. Luau 0.740 (2026-09-25) — see
`luau-fundamentals.md`. Runtime facts marked *(Studio)* were read in Studio 0.741.19.7411056.

| Change | Action Required |
|--------|-----------------|
| `+Player:GetFriendsInServerAsync()` — `Security: None`, **Yields**, no parameters, returns an `Array`; `Capabilities: Players, Social` | New and usable. **Not yet on the official `Player` page** (checked 2026-10-01), so the shape of each array element is undocumented — print one result in Studio before writing code that indexes its fields, and do not guess them. It yields, so keep it off a hot path |
| `Enum.GradientType` +`Elliptical` (Value 3) — exists at runtime *(Studio)* | New `UIGradient.Type` option. **Update (2026-10-15):** the enum page and the UI guide now document `Elliptical` (radii are half the element's width and height; `Offset` shifts it, `Rotation` rotates its axes), behind the **Upgraded UIGradients** Studio beta; see the 0.743 section |
| `+TestService.Enabled` (bool, `ReadOnly`) — reads `false` in an edit session *(Studio)* | Read-only; nothing to migrate |
| `+BackendReplicatedStorage`, `+BackendServerScriptService`, `+BackendServerStorage` — services with **zero members**, `NotCreatable`, no docs page | Nothing to call and nothing documented. Do not put scripts or assets in them on the strength of their names |
| `Decal.LocalizedTextureContent`, `ImageLabel.LocalizedImageContent`, `ImageButton.LocalizedImageContent`: `Write` → `NotAccessibleSecurity`, `ReadOnly` tag dropped | No action. `Read` is still `RobloxScriptSecurity`, so game code could not read these before 0.741 and still cannot |
| Roblox-internal additions — `RobloxScriptSecurity` / `RobloxSecurity`, not callable by you: `FriendsCallingInstance` / `FriendsCallingParticipant` (+5 `FriendsCalling*` enums), `ProjectService`, `AssetService` `CreateTextContentAsync` / `ReadTextContentAsync`, `NotificationService` topic subscription, `ScriptEditorService` `OpenStringValueDocumentAsync`; 15 `StarterPlayer.GameSettings*` properties **removed** (all were `RobloxScriptSecurity`) | Ignore for game code. `TextDocument` is new too: `NotBrowsable`, its one property `PluginSecurity` |

> **0.741 prose-audit lesson:** check a member's dump security before calling
> it usable. Several pre-0.741 rows listed members as usable that their own
> dump marked `RobloxScriptSecurity` or `NotScriptable` — `CallingService`
> (every member), `AnimatedImageService`/`AnimatedImage`, `MomentsService`,
> `PinShortcutService`, `Decal.LocalizedTextureContent`,
> `ExternalIdentityService`, `UGCValidationService` post-deformation sizing,
> `Terrain` transform-subregion slots, `TextChannel.IsDefaultTextChannel`,
> `StateMachineTransitionDefinition.TransitionId`, `WorldRoot.PhysicsStepTime`,
> `DataModel.IsPioneerBuild`/`PioneerSource`, `Workspace.UseInputSink`. The
> 0.737–0.740 rows below state the corrected security for each.

### September 2026 — engine 0.740.19.7400931 (ingested 2026-09-25)

Derived by diffing the **0.739 and 0.740 Full API Dumps locally** (`python3` over
`~/RobloxDocs/RobloxAPI/dumps/`), 2026-09-25. **924 classes (−1), 635 enums (−1), 258 classes named
`*Service`, 48 deprecated classes.** Luau 0.739 (2026-09-18). Note this is a *shrinking* release — the first in this
window where the dump got smaller.

| Change | Action Required |
|--------|-----------------|
| `LocalizationService:GetTranslatorForPlayer()` **newly Deprecated** | Migrate to **`GetTranslatorForPlayerAsync()`** (the dump names it as the preferred descriptor). The old call still exists but now emits a deprecation lint |
| **`SnippetService` REMOVED** (whole class) | If anything referenced it, it is gone. Nothing in this skill did |
| **`Enum.Language` REMOVED** | Remove any `Enum.Language` usage |
| `TriangleMeshPart.CollisionFidelity` / `.FluidFidelity` and `PartOperation.RenderFidelity` / `.SmoothingAngle`: `Security.Write` **`PluginSecurity` → `None`** | **Still not writable from a game Script** (measured in Studio 0.742): each gained `Capabilities.Write: ["PluginOrOpenCloud"]`, which an ordinary unsandboxed Script does not hold — writes fail "lacking capability PluginOrOpenCloud". Set them at author time. `MeshPart.RenderFidelity` followed in 0.742, the same way. See `performance-optimization.md` §3 |
| `Lighting.LightingStyle` (enum `Realistic`/`Soft`) and `Lighting.PrioritizeLightingQuality` (bool): `Security.Write` **`RobloxScriptSecurity` → `None`** | **Plugin-only, not settable from a game Script**: the `Capabilities.Write: ["PluginOrOpenCloud"]` they gained blocks an ordinary Script (measured in Studio 0.742 for both). Set them in the Properties window |
| `+TeleportOptions.ReservedServerId`, `+TeleportOptions.VipServerId`; `Enum.TeleportMethod` +`TeleportSwitchServer` | New public teleport targeting fields. **Update (0.745):** the docs now prefer them to `ReserveServerAsync`, but `TeleportAsync` with either one failed in Studio 0.745; see `legacy-migration-engine-0745-0746.md`. The matching `TeleportService:TeleportSwitchServer()` is **`RobloxScriptSecurity`** — you cannot call it, so do not build on it |
| `WorldRoot.PhysicsStepTime` gained the **`ReadOnly`** tag | No action. It is `RobloxScriptSecurity` for both read and write, so game code could never touch it in the first place |
| `+AudioTextToSpeech.AutoLocalize`, `+InputAction.DisplayName` | New public properties; `DisplayName` is useful for IAS rebinding UI (see `project-structure.md`) |
| `+WrapTextureTransfer:PrepareProjectionMeshDataAsync()` (Yields, no security) | New public LC/UGC mesh-projection helper |
| `+CaptureService:StartVideoCaptureForMCPAsync()` / `:StopVideoCaptureForMCP()` | **`RobloxScriptSecurity` — not callable by you.** Listed only because the name suggests Studio MCP is growing a video-capture path; it is not an API you can use, and no MCP tool exposes it today |
| Other additions are `RobloxScriptSecurity`: `MarketplaceService` bulk-purchase refresh signals, `MomentsService:FetchPostAsync`, `PerformanceControlService:SetUserActivity`, `AssetQualityService:…V2Async`, `Plugin:GetPreinitPayload` | Ignore for game code; none are callable from a Script |

### September 2026 — engine 0.739 (2026-09-17)

Derived by diffing the **0.738 and 0.739 Full API Dumps locally** (`python3` over
`~/RobloxDocs/RobloxAPI/dumps/`), 2026-09-17. 925 classes (+4, 0 removed), 636 enums (+3), 259 classes named `*Service`, 48 deprecated classes. Luau unchanged at 0.738.

| Change | Action Required |
|--------|-----------------|
| `CallingService.CreateCall` **RENAMED** to `CreateCallAsync` (now **Yields**) | No action for game code: both names are **`RobloxScriptSecurity`**, so no Script could ever call either. Recorded for completeness only |
| `+UGCValidationService:GetLayeredClothingPostDeformationSizeAsync()` (Yields) | **`RobloxScriptSecurity` — not callable by you.** Roblox-internal UGC validation |
| `+StateMachineTransitionDefinition` (`From`, `To`, `Priority`, `TransitionId`) | New class for state machine animation graphs. `From` / `To` / `Priority` are public; `TransitionId` is `RobloxScriptSecurity` (not readable by game code) |
| `+Terrain:SetMaterialInTransformSubregionSlot()`, `:ReplaceMaterialInTransformSubregionSlot()` | **`RobloxScriptSecurity` — not callable by you.** Roblox-internal terrain tooling |
| `+ChatWindowConfiguration.TextChannelDisplayMode`, `+TextChannel.IsDefaultTextChannel` (Hidden) | `TextChannelDisplayMode` is a public chat-window knob. `IsDefaultTextChannel` is `RobloxScriptSecurity` — not readable by game code |
| New classes: `+AdPlacement`, `+ExternalIdentityService`, `+QueueService`, `+StandardQueue` | `AdPlacement`, `QueueService:GetStandardQueue()` and `StandardQueue` (`PublishAsync`, `SubscribeAsync`, `BatchCommitAsync`) are public — check their documentation before building on them. Every `ExternalIdentityService` member is `RobloxScriptSecurity` — not callable by you |
| Enums: `+AnimationNodeBlendMode`, `+QueueDecision`, `+TextChannelDisplayMode`; `AnimationNodeType` +`OneShotNode`, +`StateMachineNode`; `PromptCreateOutfitResult` +`UGCValidationFailed` | New enum members and categories |

### September 2026 — engine 0.738 (2026-09-11)

Derived by diffing the **0.737 and 0.738 Full API Dumps locally** (`python3` over
`~/RobloxDocs/RobloxAPI/dumps/`), 2026-09-12. 921 classes (+6 −1), 633 enums (+4).

| Change | Action Required |
|--------|-----------------|
| `GuiObject:TweenPosition()`, `:TweenSize()`, `:TweenSizeAndPosition()` and `GuiObject.Transparency` newly **Deprecated** | Use `TweenService:Create()` on `Position`/`Size`, and `BackgroundTransparency`/`TextTransparency` etc. Grep for `:TweenPosition(` / `:TweenSize(` — Starship had 0 call sites on 2026-09-12 |
| `DataModelPatchService` **REMOVED** (`GetLuaVersion`, `GetPatch`, `RegisterPatch`, `UpdatePatch`) | Nothing to do: every member was `RobloxScriptSecurity`, so no game script could call it (it was in every dump from 0.733 to 0.737) |
| `+AnimatedImageService` (five track methods at the time, all removed again in 0.743), `+AnimatedImage` GuiBase (`Content`, `PlaybackSpeed`, `Pause`, `Resume`), `+AnimatedImageTrack`, enums `AnimatedImagePlaybackState` / `AnimatedImageScaleType` | **Not usable from game code.** Every listed `AnimatedImageService` and `AnimatedImage` member is `RobloxScriptSecurity` (and `AnimatedImage` is `NotCreatable`), so there is nothing a Script can call |
| `+RunService:BindToAnimation()` | New, no docs page yet — treat as unstable |
| `+Workspace.StreamingAdaptiveRadius` | New streaming knob; check the property page before touching streaming tuning |
| `+TextChannel.AddPlayersOnJoin` | New; relevant to any custom `TextChatService` channel setup |
| `+Folder.IconTint`, `+AnimationImportData.VersionedAssetId` / `.ForceNewVersion`, `+ScriptService:ResolveModulePath()` | New public surface, none required for existing code |
| `+MomentsService` (`CreatePostAsync`, `GenerateMomentTextAsync`, `CheckMomentTextStatusAsync`), `+PinShortcutService` (all six members), `+Decal.LocalizedTextureContent` | **`RobloxScriptSecurity` — not callable or readable by you** |

### September 2026 — engine 0.737

Derived by diffing the **0.736 and 0.737 Full API Dumps locally**, not from release-note prose, so
each row is checkable with `jq` against `~/RobloxDocs/RobloxAPI/dumps/`.

| Change | Action Required |
|--------|-----------------|
| `GeometryService:CreateSolidPrimitive()` **REMOVED**, replaced by `GeometryService:CreateBasicMeshPart()` | Rewrite call sites. The enum went with it: `SolidPrimitiveType` was removed and `BasicMeshPartShape` added |
| `PlayerControlState` **RENAMED** to `ControlState` | Rename references. Verified a pure rename — the member lists are identical, and both are `NotBrowsable` |
| `DataModel.IsPioneerBuild` / `DataModel.PioneerSource` newly **deprecated** | No action: both are `RobloxScriptSecurity`, so game code could never read them |
| `+CallingService` (`CreateCall`, `AnswerIncomingCall`, `EndCall`, `GetCallingState`, `OnCallingStateChange`, `OnCallingRemoved`) | **Every member is `RobloxScriptSecurity` — not callable by you.** The 2026-07-15 Roblox Connect sunset (`legacy-migration.md`) is a *different*, older API |
| `+WrapContentProvider` | Service exists but exposes **no members yet** — nothing to call |
| `+AssetService:PromptCreatePlatformContentAsync()`, `+WrapTarget:CreateTextureInCageSpaceAsync()` / `:CreateTextureInTargetSpaceAsync()`, `+TextChannelWindow.FontFace` / `.UseDefaultFont` | New public surface |
| `+Workspace.UseInputSink` (`Enum.RolloutState`) | A Studio Properties-window setting: it is `NotScriptable`, so no script — MCP `execute_luau` included — can read or set it. **Update (0.746):** removed; see `legacy-migration-engine-0745-0746.md` |

> **`PlayerControlState` is a cautionary tale about writing against brand-new APIs.** It first
> appeared in 0.735 and was gone by 0.737 — two weeks. An API that is `NotBrowsable` and days old is
> not a stable contract.


## Detail Files

- `references/legacy-migration.md` — migration guide and *Latest Verified
  Status* summary. Open with `muse.read` first for what to do now.
- `references/legacy-migration-engine-0745-0746.md` — 0.745–0.746 evidence.
  Open with `muse.read` when a row here carries a 0.745/0.746 **Update**.
