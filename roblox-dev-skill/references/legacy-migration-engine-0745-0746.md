# Legacy Migration — Engine Changelog Detail, 0.745–0.746

Per-version evidence for engines 0.745–0.746 and the 2026-10-22 to
2026-11-07 documentation changes: exact Studio probe results, error messages,
dump counts, and provenance. Sections are newest first. Rows marked *(Studio)*
were run in Studio as each section describes; *dump only* rows were not run.
Where a row carries an **Update**, the update is the current status;
`legacy-migration.md` → *Latest Verified Status* summarizes the result.

### November 2026 — re-run of 2026-11-07 on 0.746.0.7461269 (an empty dump diff, and changed behaviour)

**The dump diff from 0.746.0.7461264 to 0.746.0.7461269 has zero events, yet these results changed
from two days earlier.** An empty diff does not mean nothing changed: re-run what you rely on. Each
row ran in Studio 0.746.0.7461269 from a server `Script`, a `LocalScript`, a Script under an `Actor`,
or MCP `execute_luau`, and the probes were removed afterwards.

| Change | Result *(Studio)* |
|---|---|
| **`MarketplaceService:GetPassOwnershipAsync(player, passId)`** | **Answers:** `{ Owned = false, Active = false }` for a pass not owned, `{ Owned = true, Active = true }` for an owned one. Undocumented, so what `Active` means is unknown. Not run in a published game. See `monetization.md` |
| **`AssetService:GetLatestVersionUriAsync(content)`** | **Works** from a Script and a LocalScript for the place's own asset, returning a `Content` whose `Uri` is `rbxassetid://<id>&version=<n>`. Asset `1818`, owned by someone else, fails `request failed: HTTP 403` |
| **`RunService:BindToSimulationParallel` / `BindToAnimationParallel`** | **Work** from a Script under an `Actor`. From a plain Script: `The calling script must be rooted under an Actor.` See `performance-optimization.md` |
| **`SceneAnalysisService`** | Only `GetCollisionGeometryMemoryAsync` refuses. The other six methods work, also from a game Script. See `performance-optimization.md` |
| `TestService:RegisterTest`, `ModerationService:BindViolationProcessor(int, fn)` | Still refused, the first with a new message: `TestService test registration isn't enabled in this session yet.` |
| **Unchanged:** `BakeToMeshAsync`, `CanUsersTransferRobuxAsync`, `EditableMesh:AddFace`, `GetSurfaceSlotsAsync`, `SplitApartAsync`, `GetWaveformKeys`, `SerializationService`, `PlaceSettings`, `TweenInfo` with `Spring`, orthographic `Camera` writes, `AnimationPlayer` and `PhysicsActivitySensor` creation, `integer` (`nil`), `DeviceTrustLevel` (`Pending`), `Enum.GuiNavigationDirection`, `UseHitbox`, `Decal` map writes, and the plugin-only gates on `StreamingEnabled`, `CollisionFidelity`, `RunContext`, `IsEdit` and `RunState` | Same results as 2026-11-05 |

### November 2026 — documentation changes 2026-11-05 to 2026-11-06 (engine 0.746)

`Roblox/creator-docs` a47045f..031a0e3.

| Docs change | What it means for your code |
|---|---|
| **New page `studio/mcp-open-cloud`:** Open Cloud from an MCP client, with no API key | See `mcp-integration.md`. Run in Studio: `open_cloud_invoke`, the permission errors, and the HTTP gate on `execute_luau` |
| **`Instance:QueryDescendants` gains `:in-radius(studs, selector)`**, and the `Collection` datatype page is rewritten | Both work *(Studio)*. See `performance-optimization.md`, which also covers `CollectionService:CreateCollection` |
| **`buffer.readvectorf32x2`, `readvectorf32x3`, `writevectorf32x2`, `writevectorf32x3`** documented | **Not in the engine:** all four are `nil` from a Script and a LocalScript *(Studio 0.746.0.7461269)* |
| `GeometryService:SplitApartAsync`, `HapticEffect:GetWaveformKeys` documented | **Still refused:** `This API is not yet released!` and `GetWaveformKeys() is not yet enabled!` *(Studio)* |
| `Player.DeviceTrustLevel` loses `Hidden` on its page; `UIGradient.Type` / `Scale` / `TileMode` and the `Workspace` streaming properties lose tags | These match the 0.746 dump. Nothing to migrate |
| Place publishing (`cloud/guides/usage-place-publishing`) now uses the **Assets API** `Update Asset`: an API key with **assets** Read and Write, the Place ID as the asset ID, and an **Operation ID** to poll instead of an immediate version number | *Docs only.* Update a CI script that calls the old place publishing endpoint |
| New guide `cloud/guides/experience-icons-and-thumbnails` | *Docs only.* Place icons and thumbnails through Open Cloud |
| `ui/styling/compatibility` corrects the `StyleQuery` condition names to `PreferredInput` and `ReducedMotionEnabled`, and adds `PreferredTextSize`; `ui/ui-drag-detectors` fixes its example to `DragRelativity` | `ui-systems.md` already used these names |

### November 2026 — engine 0.746.0.7461264 (ingested 2026-11-05)

Derived by diffing the **0.745 and 0.746 Full API Dumps locally** with
`tools/robloxdocs/diff-api-dumps.py`, 2026-11-05. **950 classes (+2, −1), 656 enums (+3, −1), 267
classes named `*Service` (347 tagged `Service`), 48 deprecated classes (577 members).** 111
changes, 85 developer-visible. Luau 0.745 (2026-10-30), see `luau-fundamentals.md`. Every row
marked *(Studio)* was run in Studio 0.746.0.7461264 from an ordinary server `Script`, a
`LocalScript` during a playtest, or MCP `execute_luau` for the plugin level; the probe scripts
were removed. On 2026-11-05 `WindowsPlayer` still served 0.745.0.7451137 while `WindowsStudio64`,
`MacStudio` and `MacPlayer` served 0.746.0.7461264.

**The headline is `RaycastParams.Margin`, which works** (see `performance-optimization.md`). Most of
the other new methods refuse, and most properties that lost `NotScriptable` are plugin-only.

| Change | Action Required |
|--------|-----------------|
| **`RaycastParams.Margin` / `SizeGradient`** (the `WorldRoot` cast signatures show both in 0.746; `FFlagRaycastParamsMarginAndSizeGradient` is `True` in Studio's and every player client's flags) | **Usable.** A ray passing 2 studs from a part missed with `Margin = 1.9` and hit with `2.1`. A negative `Margin` or a `SizeGradient` below `-1` throws; a ray with `Margin = 1000` fails at the cast (`The maximum radius is 256.000000`). `SizeGradient` changes nothing on a plain ray but widens `Spherecast` and `Blockcast` *(Studio)*. See `performance-optimization.md` |
| `GamepadService:EnableGamepadCursor(guiObject)` is now `(guiObject: GuiObject = nil)` | **Now optional.** A call with no argument succeeds from a LocalScript *(Studio)*; it failed in 0.745 |
| `Workspace.AuthorityMode`: `RobloxScriptSecurity` → **`None`**, read `Basic`, write `PluginOrOpenCloud` | A Script and a LocalScript now **read** it (`Automatic`); writing still fails `lacking capability PluginOrOpenCloud` *(Studio)*. Set it in the Properties window |
| `Workspace.PredictiveStreamingMode`, `StreamOutBehavior`, `StreamingIntegrityMode`, `StreamingMinRadius`, `StreamingTargetRadius`: `NotScriptable` dropped, + `PluginOrOpenCloud` | **Plugin-only.** A Script fails to read and write all five (`lacking capability PluginOrOpenCloud`); `execute_luau` reads `Default`, `Opportunistic`, `PauseOutsideLoadedArea`, `64`, `1024` *(Studio)* |
| `TextChatService.ChatTranslationEnabled`, `CreateDefaultCommands`, `CreateDefaultTextChannels` (write → `None` + `PluginOrOpenCloud`); `Terrain.Decoration`, `GrassLength` (`NotScriptable` dropped; write `PluginOrOpenCloud`); `SoundService.DefaultListenerLocation` (`PluginSecurity` → `None` + `PluginOrOpenCloud`) | A Script reads the `TextChatService` and `Terrain` properties (`false`, `true`, `true`, `true`, `0.1`) and fails to write them, `lacking capability PluginOrOpenCloud`. `DefaultListenerLocation` fails both ways *(Studio)*. Plugin-only writes |
| **`Workspace.UseInputSink` removed.** `+Workspace.InputSinkEnabled` (`RobloxScriptSecurity`), `+LayerCollector.InputSinkEnabled` (`Enum.RolloutState`, `PluginOrOpenCloud`) | A Script gets `UseInputSink is not a valid member of Workspace`. On a `ScreenGui`, `InputSinkEnabled` fails from a Script and a LocalScript (`lacking capability PluginOrOpenCloud`); `execute_luau` reads `Default` *(Studio)*. No docs page yet |
| **`Workspace.PrimalPhysicsSolver` and `Enum.PrimalPhysicsSolver` removed**; `+Workspace.NextGenerationPhysicsSolver` (`Enum.RolloutState`, `PluginOrOpenCloud`); `+Workspace.ParticlesUseDynamicWind` (`NotScriptable`) | Both removed names error. `NextGenerationPhysicsSolver` fails from a Script and reads `Default` from `execute_luau`; a Script gets `ParticlesUseDynamicWind is not a valid member of Workspace` *(Studio)*. The `Workspace` page (2026-11-05) describes `NextGenerationPhysicsSolver` as an "experimental next generation physics solver"; `ParticlesUseDynamicWind` is not on it |
| `TeleportService:ReserveServerAsync`, `TeleportOptions.ReservedServerAccessCode`, `ShouldReserveServer` now tagged **`Deprecated`** in the dump | Matches the 2026-10-27 docs. Move new code to `ReservedServerId`, and test it in a published game: see `networking.md` |
| `+GeometryService:SplitApartAsync(parts, options?)`, `+HapticEffect:GetWaveformKeys()`, `+SerializationService:SerializeValue` / `DeserializeValue` (`Enum.SerializationFormat` `Binary` / `Json` / `Luau`), `+PlaceSettings` (`GetActiveRollouts`, `GetRolloutState`, `SetRolloutState`) | **Not usable:** `This API is not yet released!`, `GetWaveformKeys() is not yet enabled!`, and at plugin level `SerializeValue is not yet enabled` and `PlaceSettings is not enabled`. From a Script `GetService` returns `nil` for `SerializationService` and `PlaceSettings` *(Studio)* |
| `EditableImage:DrawCircle` / `DrawImage` / `DrawLine` / `DrawRectangle` gain `alphaBlendType` (default `Default`) | Only `Default` works: any other value fails `Enum.ImageAlphaType other than Default is not yet supported` *(Studio, `DrawCircle`)*. The page (2026-11-03) says the same. Omit the argument |
| `UIGradient.Type`, `Scale`, `TileMode`: `NotBrowsable` dropped | A Script reads `Linear`, `1`, `Clamp` on a new gradient *(Studio)*. Rendering not checked; see `ui-systems.md` |
| `AnimationNodeDefinition.NodeId`, `AnimationValueNodeDefinition.NodeId`, `StateMachineTransitionDefinition.TransitionId`: `RobloxScriptSecurity` → `None` + `Animation` | A Script reads `NodeId` (empty on a new instance) *(Studio)*; `TransitionId` is *dump only*. No docs page describes them |
| Roblox-internal: `SoundService:GetInputDevice` now needs `InternalTest` (`execute_luau` also fails *(Studio)*); `+FeatureSearchParams`, `+FeatureMatchingSession:Search` / `SearchBatch`, `+FeatureMatchingService:CreateSearchParams` (`InternalTest`; a Script fails *(Studio)*); `FriendsCalling*` members `RobloxSecurity` → `RobloxScriptSecurity`; new `RobloxScriptSecurity` members on `ScriptEditorService`, `AssetImportService`, `AnimationPlayer`, `GuiService`, `AchievementService` (*dump only*) | Nothing to do |
| **Removed:** `WrapDeformMeshProvider`, `BasePart.siz` (a stray, typo'd property; a Script gets `siz is not a valid member`), `TestFailure.GetContext`, `AnimationRigData.LoadFromHumanoid`, `ScriptEditorService.OpenTextDocumentDocumentAsync` (`OpenTextDocumentAsync` was added), `AnimatedImageService.UserCreatedTracks` | Nothing to migrate (*dump only* except `siz`) |

**Re-run in 0.746, unchanged (*Studio*):** `PartType.Capsule` (still warns, behaves as Block),
`BakeToMeshAsync`, `SceneAnalysisService:GetCollisionGeometryMemoryAsync`, `EditableMesh:AddFace`
(`AddTriangle` works), `TestService:RegisterTest`, `MeshPart:GetSurfaceSlotsAsync`,
`CanUsersTransferRobuxAsync`, `AnimationPlayer` and `PhysicsActivitySensor`
creation, `EasingStyle.Spring` / `Bezier`, the `integer` library (`nil`), `Player.DeviceTrustLevel`
(`Pending`), `User.Id ~= UserId`, and the plugin-only gates on `Lighting`, `StreamingEnabled`,
`CollisionFidelity`, `RunContext`, `IsEdit`, `RunState` and `CreateDefaultPlayerModule`. Still working:
`coroutine.finally`, `Shapecast` overrides, and 210 sequential single-use locals.

### November 2026 — documentation changes 2026-10-30 to 2026-11-04 (engine 0.746)

`Roblox/creator-docs` c8f5276..a47045f. **Several pages describe more than the engine does:** each
row below says which were run.

| Docs change | What it means for your code |
|---|---|
| **`--!native` now covers Android clients:** "server-side scripts and client-side scripts on Android devices" | See `luau-fundamentals.md`. Published flags agree: `FFlagLuauCodegen` is `True` for Android and Studio, `False` for the Windows, Mac and iOS clients. Not measured on a device |
| **`AnalyticsService:LogJourneyEvent` is back**, with a new *Journey events* guide (`production/analytics/journey-events.md`) for branching paths: `LogJourneyEvent(player, journeyName, nodeName, journeySessionId?, customFields?)` | Log from the server. Names must match the journey published in Creator Hub (2–10 stages, 1–10 nodes per stage, per the page). A valid call logs `LogJourneyEvent event fired`; a name with a comma does **not** throw, it logs `Event field journeyName is invalid` *(Studio)*, so `pcall` will not catch a bad name |
| **`Camera.ProjectionType`, `OrthographicMode`, `OrthographicSize`, `ViewStretch`** and `Enum.ProjectionType` / `OrthographicMode` documented | **Still not enabled.** From a LocalScript each write is silently ignored: `Perspective`, `Vertical`, `35`, `1` read back *(Studio 0.746)*. `FFlagOrthographicCameraBetaFeature` is `True` for Studio and absent from player clients, so expect a Studio beta first. Do not build on it |
| **`Color3:GetLuminance()`, `GetContrastRatio(other)`, `GetContrastingColor(...)`** documented | **Work** from a Script and a LocalScript *(Studio)*; see `ui-systems.md` |
| `GuiObject.SelectionGained` / `SelectionLost` gain `inputDirection` (`Enum.GuiNavigationDirection`) | **Not in the engine:** the enum errors, and the handlers receive no arguments *(Studio 0.746)*. Do not read the parameter yet |
| `Enum.AvatarSettingsHitAndTouchDetectionMode.UseHitbox`, a `HitboxSize` property on `AvatarCollisionRules`, new `Enum.AvatarSettingsTouchAndQueryDetectionMode` | **Not in the engine:** all three error *(Studio 0.746)*, and none is in the 0.746 dump |
| `Decal.MetalnessMapContent`, `NormalMapContent`, `RoughnessMapContent` (write → `None`), `VoiceChatService` properties (`None` + `PluginOrOpenCloud`) | **The pages are ahead of the engine.** The 0.746 dump still has `PluginSecurity`; a Script fails with `lacking capability Plugin` on all of them, `ColorMapContent` is writable, and `execute_luau` reads `EnableDefaultVoice` *(Studio)* |
| `UserInputService:CreateVirtualInput(target?)`: "passing a non-`nil` `target` currently throws" | The 0.746 dump has no parameter, and a LocalScript passing a `ScreenGui` got a `VirtualInput` with no error *(Studio)*: the argument is ignored. Do not assume it targets the window |
| `DataModel.ServerLowMemoryWarning` page: can fire more than once, no guarantee of shutdown or survival | See `performance-optimization.md`. The signal exists *(Studio)*; it cannot be triggered on demand, so a handler is untested here |
| **VIP server access checks** (`projects/teleport-private-servers.md`) | See `networking.md`: each player is checked at connect time, and `TeleportInitFailed` must be handled (*docs*) |
| **Chat guidelines rewritten** (`chat/guidelines.md`): any player conversation in under 60 seconds must use `TextChatService`, and player-editable text needs filtering **and** a one-minute rate limit | See `networking.md` (*docs*) |
| Character Controller Library pages now carry a beta notice; `Workspace.ImprovedAnimationConstraint` and `PrimalPhysicsSolver` left the `Workspace` page (the first is still `NotScriptable` in the 0.746 dump); Experiments gain metric sets (Default, Rewarded Video Earnings, up to three custom metrics); Marketplace share links (up to 20 active per item); promotional text beta; stricter error-report rule validation | No code change (*docs*) |

### October 2026 — engine 0.745.0.7451137 (ingested 2026-10-29)

Derived by diffing the **0.744 and 0.745 Full API Dumps locally** with
`tools/robloxdocs/diff-api-dumps.py`, 2026-10-29. **949 classes (+3, −1), 654 enums (+2), 267
classes named `*Service` (347 tagged `Service`), 48 deprecated classes (574 members).** 83
changes, 47 developer-visible. Luau 0.744 (2026-10-23), see `luau-fundamentals.md`. Every row
marked *(Studio)* was run in Studio 0.745.0.7451137 from an ordinary server `Script`, a
`LocalScript` during a playtest, or MCP `execute_luau` for the plugin level; the probe scripts
were removed. The engine reference on create.roblox.com reads 0.745 (`STUDIO_VERSION`) since
2026-10-22.

**The headline is `coroutine.finally`, which now works** (see `luau-fundamentals.md`). Most of
what was new in the dump did not work in 0.745 Studio: `PartType.Capsule`,
`GeometryService:BakeToMeshAsync`, `EditableMesh:AddFace` and the reserved-server teleport fields
refused. (The parallel `BindTo*` methods refused in 0.745 but work under an
`Actor` since the 2026-11-07 re-run above.)

| Change | Action Required |
|--------|-----------------|
| **`Enum.PartType` +`Capsule` (5)** | **Not usable yet.** Setting `Part.Shape = Enum.PartType.Capsule` is accepted and reads back `Capsule`, but Studio warns `PartType.Capsule is not available yet. Parts with this Shape behave as Block.` and a 4×10×2 capsule had the mass of a block (56) and landed flat *(Studio)*. Keep `Ball` / `Cylinder` or a capsule `MeshPart` |
| **`Player.DeviceTrustLevel`** (`Enum.PlayerDeviceTrustLevel`), `+IntegrityService` (`EvaluatePlayerDeviceTrust` callback), `+Enum.PlayerDeviceTrustDecision` | **Now in the engine** (they were documented on 2026-10-21 before they shipped). In a playtest the level stays `Pending` on the server and on the player's own client and the callback is never called, as the docs say; assigning the callback from a LocalScript fails `EvaluatePlayerDeviceTrust can only be assigned on the server` *(Studio)*. See `security-hardening.md` → *Device trust* |
| `TeleportOptions.ReservedServerId` / `VipServerId` (in the dump since 0.740); the docs deprecate `TeleportService:ReserveServerAsync` and `TeleportOptions.ReservedServerAccessCode` / `ShouldReserveServer` (2026-10-27) | **The replacement refuses in Studio.** `TeleportAsync` with `ReservedServerId` fails in Studio 0.745 with an Access Code V2 error *(Studio)*. A live server was not tested. **Update (0.746):** that error is gone and the fields reach the teleport backend, then fail `HTTP 403` / `Request Context Failure`, as every Studio teleport does; the dump tags `ReserveServerAsync` as deprecated; the docs say it keeps working. See `networking.md` → *Teleporting to reserved and VIP servers* |
| `+RunService:BindToSimulationParallel()` / `BindToAnimationParallel()` (`Basic`) | **Work since 2026-11-07** from a script under an `Actor`; see the re-run of that date. The `RunService` page documents both |
| `StarterPlayer.CreateDefaultPlayerModule` (`RobloxScriptSecurity` → **`None` + `PluginOrOpenCloud`**), `Players.BanningEnabled` and `UseStrafingAnimations` (`NotScriptable` dropped, + `PluginOrOpenCloud`) | **Plugin-only.** A Script and a LocalScript fail to read and write all three (`lacking capability PluginOrOpenCloud`); `execute_luau` reads them (`true`) *(Studio)*. Set them in the Properties window |
| `Workspace.AuthorityMode` | The `Workspace` page (2026-10-22) lists it as `Security: None`, but the 0.745 dump still has `RobloxScriptSecurity`, and a Script, a LocalScript and `execute_luau` all fail `lacking capability RobloxScript` *(Studio)*. The page is ahead of the engine; set it in the Properties window. **Update (0.746):** the engine caught up on reading; see the 0.746 row |
| `AvatarClothingRules`: `ClassicShirtsAccessoryOverride` → `ClassicShirtOverride`, `ClassicPantsAccessoryOverride` → `ClassicPantsOverride`, `ClassicTShirtsAccessoryOverride` → `ClassicTShirtOverride`, `LeftShoesAccessoryOverride` → `LeftShoeAccessoryOverride`, `RightShoesAccessoryOverride` → `RightShoeAccessoryOverride`; `+AvatarCollisionRules.BodyPartsCollidableOnDeath` | **Renamed without an alias:** the old names fail `is not a valid member`, the new ones read `0` *(Studio)*. Rename them in any 0.744 code. `BodyPartsCollidableOnDeath` defaults to `true` and is writable *(Studio)*; like the other rules (0.744 row) no effect was checked |
| `EditableMesh:AddFace(vertexIds)` → `AddFace(...)` (a tuple, `CustomLuaState`); the page now shows `AddFace(v0, v1, v2)` | **Not available:** `AddFace` fails `EditableMesh API function not available` with a tuple, a table, or 2 IDs, in a playtest and in Edit. `AddTriangle(v0, v1, v2)` works *(Studio)*. Keep `AddTriangle` |
| `+GeometryService:BakeToMeshAsync(input, options?)` → `MeshPart`, `+AssetService:GetLatestVersionUriAsync(asset)` → `Content`, `+SceneAnalysisService:GetCollisionGeometryMemoryAsync()` | **Not available:** `BakeToMeshAsync: This API is not available yet` and, on that one method, `SceneAnalysisService is not enabled` *(Studio)*. The other `SceneAnalysisService` methods work, and so does `GetLatestVersionUriAsync` since 2026-11-07; see the re-run of that date. No docs page for any of the three |
| `+FluidForceSensor.BuoyancyForce` / `BuoyancyTorque` (`Vector3`, `ReadOnly`) | Readable from a Script (`0, 0, 0` on a new, unparented sensor) *(Studio)*. Whether they report buoyancy in water was not measured |
| `+TestExecutionContext:Skip(reason)`, `+TestResult.SkipReason`; `TestService` / `TestSuite:RegisterTest` gain an `options` dictionary | **Still not enabled.** `RegisterTest` now fails `TestService test registration isn't enabled in this session yet.` (the 0.742 message was "Feature flag is disabled.") *(Studio)* |
| `TextDocument.TextContent` (`PluginSecurity` → `None` + `PluginOrOpenCloud`); `ScriptEditorService:OpenTemporaryDocumentAsync` gains `options`; `+OpenTextDocumentDocumentAsync` (`RobloxScriptSecurity`) | Plugin APIs (*dump only*) |
| `PhysicsActivitySensor.Position` / `Size` now `NotReplicated`; `TextChannelWindow` no longer `NotBrowsable` (shown in the Explorer's insert menu) | No action. `PhysicsActivitySensor` still needs `InternalTest` to create *(Studio)* |
| `Enum.AvatarUnificationMode`: every item now tagged `Deprecated` | Matches the 2026-10-20 docs. The property is still `NotScriptable` (a Script gets "is not a valid member of Workspace") *(Studio)* |
| **Removed:** `BulkImportService` (every member was `RobloxScriptSecurity`), `Part.shap` (a stray, typo'd property), `Player.StepIdOffset` (`RobloxSecurity`) | Nothing to migrate |
| Roblox-internal (*dump only*): `FeatureMatchingService` / `FeatureMatchingSession` (both need the `InternalTest` capability), `CloudClientService` reservations, `CollectionService:GetAllCollections` (a Script fails `lacking capability RobloxScript` *(Studio)*), `MarketplaceService:PromptNativePurchaseWithContext`, `AnimatedImageService` / `AnimationClipProvider` / `AnimationPlayer.Ended` / `Stopped`, `Audio*.Streaming`, `LinkingService:RegisterLuaUrlWithPolicy`, `Humanoid.BodyPartsCollidableOnDeath` (`NotScriptable`) | Ignore for game code |

### October 2026 — documentation changes 2026-10-22 to 2026-10-29 (engine 0.745)

From the Roblox/creator-docs commits of 2026-10-22 to 2026-10-29 (`65621e8..c8f5276`), checked
against the 0.745 dump and, where marked *(Studio)*, run in Studio 0.745.0.7451137 on 2026-10-29.

| Change | Action Required |
|--------|-----------------|
| **Device trust guide** (`scripting/security/device-trust.md`, new) and `IntegrityService` / `Player.DeviceTrustLevel` pages | See `security-hardening.md` → *Device trust* and the 0.745 row above |
| **Teleport to private servers** (`projects/teleport-private-servers.md`, new); `TeleportService:ReserveServerAsync`, `TeleportToPrivateServer`, `TeleportOptions.ReservedServerAccessCode` / `ShouldReserveServer` described as deprecated; `DataModel.PrivateServerId` now says "VIP server or reserved server" | See `networking.md` → *Teleporting to reserved and VIP servers*. Studio cannot complete a teleport with the replacement fields (0.745 and 0.746 rows) |
| `ContextActionService:BindAction()` and the related binding methods are "not recommended for new work and planned for deprecation" in favour of the Input Action System | **Not deprecated yet**: `BindAction` has no `Deprecated` tag in the 0.745 dump. Write new input code with IAS (`project-structure.md`); existing CAS code keeps working |
| `CollectionService:GetCollections(instance)` documented: the `Collection` equivalent of `GetTags`, empty "if the instance matches no active query" | `{}` for a tagged part with no matching collection, and one entry for a member of an active one *(Studio)*. It is about `Collection` queries, not tags: keep `GetTags` / `GetTagged` |
| *Users and scoped user IDs* page rewritten (2026-10-23): one **effective user ID** per game, group or app; "`Player.User.Id` equals `Player.UserId`"; scoped IDs "have not rolled out broadly yet" | **Not what Studio shows.** For the same account in Studio 0.745, `player.UserId` is `8935399566` and `player.User.Id` is `1237928291809` *(Studio)*, as in 0.742. No staff post in DevForum topic 4677155 since 2026-09-01 (checked 2026-10-29). See `legacy-migration.md` → *Scoped User Identifiers* |
| `BasePart:GetJoints()` returns only joints and constraints that are **active**: both parts must be in the same simulated container (`Workspace` or one `WorldModel`) | A weld to a part in `ServerStorage` is not returned on either part (*docs*) |
| `GamepadService:EnableGamepadCursor(guiObject?)`: the page says the argument may be omitted | **Not in 0.745:** calling it with no argument fails `Argument 1 missing or nil` from a LocalScript *(Studio)*. Pass `nil` explicitly. **Update (0.746):** the call with no argument works *(Studio)* |
| `MarketplaceService:PromptGamePassPurchase` / `PromptProductPurchase`: a pass or developer product from **another** game fails, even if you own both; Studio's mocked purchase does not check this | Verify every ID belongs to the current game before you publish; a Studio test does not catch it (*docs*) |
| `AssetService:PromptCreatePlatformContentAsync(player, object, assetType)` replaces `PromptCreateAssetAsync` (which left the dump in 0.737): players can publish an `EditableImage` as an `Enum.AssetType.Image`; packages from an `Instance` are not supported now | Needs a server Script, a published place and **Allow Mesh/Image APIs** (*docs*; not run, it opens a publish dialog). `PromptCreateAssetAsync` is "not a valid member of AssetService" *(Studio)* |
| `Decal.EmissiveMaskContent` (`Content`; write `PluginSecurity`), `EmissiveStrength` (default `1`), `EmissiveTint` (default white) documented (in the dump since 0.740) | A Script sets `EmissiveStrength` and `EmissiveTint`; writing `EmissiveMaskContent` fails `lacking capability Plugin` *(Studio)*. Set the mask in the Properties window. **Update (0.746):** still fails, though the page now says `None` for the other map properties |
| **Expanded Terrain** / custom terrain materials (`parts/custom-terrain-materials.md`, new): up to 62 paintable materials, enabled per place by `Workspace` **Expanded Terrain** = Enabled, which restarts the place | A Properties-window setting: `workspace.ExpandedTerrain` is `NotScriptable` ("is not a valid member" from a Script) *(Studio)*. Known limits in the guide: a `MaterialVariant`'s custom physical properties are ignored, and thin terrain (<16 voxels) can vanish with a small streaming radius |
| Server authority guide: prediction covers whole assemblies; inside `BindToSimulation` callbacks `Instance.new` / `Clone` work but `Destroy()` and re-parenting error (destroy from `PostSimulation` instead); `Humanoid:EquipTool()` / `UnequipTools()` cannot be called there and Tools are "not fully supported" yet; `RunService:GetPredictionStatus()` | *Docs*; not run (it needs `AuthorityMode = Server`, a Properties-window setting). See `security-hardening.md` |
| `PhysicsSettings.DrawShapecast` (`PluginSecurity`): draws every `Shapecast` / `Blockcast` / `Spherecast` (green hit, red miss) | A Studio debugging toggle (*docs*) |
| Memory stores: on `TotalMemoryOverLimit`, delete or expire items, flush with Open Cloud (`POST /cloud/v2/universes/{id}/memory-store:flush`, scope `LIVE` or `TEST`, clears **every** queue, sorted map and hash map in that scope), or buy capacity through Extended Services | *Docs*. A flush also wipes data that live matchmaking or trading may still need |
| `GuiObject:TweenPosition` / `TweenSize` / `TweenSizeAndPosition` (all deprecated since 0.738) error on `EasingStyle.Bezier` or `Spring` | Same as `TweenInfo.new` (see `legacy-migration-engine-0737-0744.md`, 0.744); use `TweenService` anyway |
| Also: `Studio.Theme` is typed `StudioTheme`; MicroProfiler search (<kbd>Ctrl</kbd>+<kbd>F</kbd> in Detailed mode); `Path2D` spline formula; `AnimationValueNodeDefinition` / `AnimationValueOutputDefinition` / `Enum.AnimationValueNodeType` (Graph Editor expression nodes, `NodeId` is `RobloxScriptSecurity`); rewarded-video playbooks moved from PDFs to pages; the Studio CLI page moved to `studio/cli.md` | No action |


## Detail Files

- `references/legacy-migration.md` — migration guide and *Latest Verified
  Status* summary. Open with `muse.read` first for what to do now.
- `references/legacy-migration-engine-0737-0744.md` — 0.737–0.744 evidence.
  Open with `muse.read` when a row here references an older engine.
