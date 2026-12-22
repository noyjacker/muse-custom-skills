# Legacy Pattern Migration Guide

> Deprecated Roblox patterns → modern replacements: detection, checklists,
> when NOT to migrate, latest verified engine status (0.746, 2026-11-07).
> Full 0.737–0.746 changelog rows are in the detail files at the end.

## Migration Reference Table

| Legacy | Modern | Drop-in? | Notes |
|---|---|---|---|
| `spawn` / `delay(n,…)` / `wait(n)` | `task.spawn` / `task.delay` / `task.wait` | ✅ | `task.spawn` runs immediately, no throttling; `task.delay` timing is more accurate; `task.wait` returns actual elapsed |
| `DataStore2` (community), raw `DataStoreService` | `ProfileStore` (community, loleris) | ❌ | Session locking, auto-save; needs data migration (§4) |
| camelCase aliases | PascalCase | ✅ | `.findFirstChild()` → `.FindFirstChild()` |
| `Instance.new` + parent first | `Parent` **last** | ✅ | Avoids redundant replication/`ChildAdded` |
| `RunService.Stepped`/`Heartbeat`/`RenderStepped` | `PreSimulation`/`PostSimulation`/`PreRender` | Same | Clearer names; old ones **not** deprecated |
| `GuiObject:TweenPosition/TweenSize/TweenSizeAndPosition`, `.Transparency` (dep. 0.738) | `TweenService:Create()`; `Background`/`TextTransparency` | ⚠️ | Old methods error on `EasingStyle.Bezier`/`Spring` |
| `LocalizationService:GetTranslatorForPlayer()` (dep. 0.740) | `:GetTranslatorForPlayerAsync()` | ⚠️ | Async form **yields** |
| Legacy pass/product web endpoints | Open Cloud (management), `MarketplaceService` (in-game) | ⚠️ | See *2026 deprecations* |
| `ReserveServerAsync`, `ReservedServerAccessCode`/`ShouldReserveServer` (dep. docs 2026-10-27, dump 0.746) | `TeleportOptions.ReservedServerId`/`VipServerId` | ⚠️ | Old path still works; test new fields published (Studio teleports fail `HTTP 403` either way). `networking.md` |
| `ContextActionService:BindAction()` etc. | Input Action System | ❌ | Planned for deprecation, **not deprecated yet** (0.745 dump); existing CAS works. `project-structure.md` |
| `GeometryService:CreateSolidPrimitive()` (**removed** 0.737) | `:CreateBasicMeshPart()` | ❌ | `SolidPrimitiveType` → `BasicMeshPartShape` |
| `PlayerControlState` (renamed 0.737) | `ControlState` | ✅ | Pure rename, both `NotBrowsable` |
| `SnippetService`, `Enum.Language` (**removed** 0.740) | — | — | Remove usage |
| `Lighting.Technology` (dep. 0.744) | `LightingStyle` | — | Old unreadable (`RobloxScriptSecurity`); new plugin-only write, use Properties |
| `AvatarClothingRules` plural overrides (renamed 0.745, **no alias**) | `Classic{Shirt,Pants,TShirt}Override`, `{Left,Right}ShoeAccessoryOverride` | ✅ | Old names: `is not a valid member` |
| `Workspace.AvatarUnificationMode` | — no effect since 2026-10-20 | — | "R6 avatars always load as R6"; drop adapter proxy/`CollisionHead` handling; `NotScriptable` |
| Old Type Solver | New (GA 2025-11-20) | Auto nonstrict/nocheck; **opt-in strict** | `--!strict` places need `Workspace.UseNewLuauTypeSolver` in Properties (`NotScriptable`). `luau-fundamentals.md` |
| `CallingService:CreateCall()` | `:CreateCallAsync()` | — | Renamed 0.739, yields; **both `RobloxScriptSecurity`** (every member since 0.737) — nothing to migrate. Connect APIs sunset 2026-07-15 (different API; remove usage) |

## Detailed Migration Guides

### 1. Task Library (`spawn` / `delay` / `wait`)

Globals use a throttled legacy scheduler; `task` (since 2021) replaces them:
`task.spawn/defer/delay/wait/cancel/synchronize/desynchronize`.

```luau
--@skilltest: legacy
spawn(function() wait(2) print("Hello") end) -- ❌ deprecated globals
delay(5, function() print("Delayed") end)
```

```luau
--!strict
task.spawn(function()
    print("Hello", task.wait(2)) -- ✅ returns actual elapsed, e.g. 2.0003
end)
task.delay(5, function() print("Delayed") end)
```

### 2. Instance Parenting Order

Setting `Parent` triggers replication and `ChildAdded`. Configure first, parent once, last.

```luau
--!strict
local part = Instance.new("Part")
part.Size = Vector3.new(4, 1, 4)
part.Anchored = true
part.Parent = workspace -- ✅ last; parenting first replicates every later set separately
```

### 3. camelCase → PascalCase API Methods

Both casings work; PascalCase is the documented standard: `findFirstChild`→
`FindFirstChild`, `getChildren`→`GetChildren`, `isA`→`IsA`, `clone`→`Clone`,
`destroy`→`Destroy`, `getDescendants`→`GetDescendants`, `waitForChild`→`WaitForChild`.

### 4. DataStore2 → ProfileStore

ProfileStore provides session locking and better data safety. **Migration
requires a data conversion strategy** — read the legacy store once, copy into
the profile, mark migrated:

```luau
--!strict
--@skilltest: requires ProfileStore
local ServerStorage = game:GetService("ServerStorage")
local Players = game:GetService("Players")
local ProfileStore = require(ServerStorage:WaitForChild("ProfileStore") :: ModuleScript)
local legacyStore = game:GetService("DataStoreService"):GetDataStore("PlayerData")

type PlayerData = { Coins: number, Inventory: { string }, Migrated: boolean }
local DEFAULT_DATA: PlayerData = { Coins = 0, Inventory = {}, Migrated = false }
local playerStore = ProfileStore.New("PlayerProfiles", DEFAULT_DATA)

local function loadPlayer(player: Player)
    local profile = playerStore:StartSessionAsync(`Player_{player.UserId}`, {
        -- Cancel is a FUNCTION ProfileStore polls (fn() -> boolean?), returning true
        -- once the session is no longer needed. Passing a signal (e.g. AncestryChanged) is wrong.
        Cancel = function() return player:IsDescendantOf(Players) == false end,
    })
    if not profile then
        player:Kick("Data failed to load. Please rejoin.")
        return
    end
    if not profile.Data.Migrated then
        local success, legacyData = pcall(function()
            return legacyStore:GetAsync(`Player_{player.UserId}`)
        end)
        if success and legacyData then
            profile.Data.Coins = legacyData.Coins or 0
            profile.Data.Inventory = legacyData.Inventory or {}
        end
        profile.Data.Migrated = true
    end
end
```

### 5. Legacy GamePass APIs

Use `MarketplaceService`. A pass/product ID from **another** game fails the
purchase prompts even if you own both; Studio's mock doesn't check — verify
IDs belong to the current game before publishing.

```luau
local MarketplaceService = game:GetService("MarketplaceService")
local GAME_PASS_ID = 12345678
local function playerOwnsPass(player: Player): boolean
    local success, owns = pcall(function()
        return MarketplaceService:UserOwnsGamePassAsync(player.UserId, GAME_PASS_ID)
    end)
    return success and owns
end
MarketplaceService.PromptGamePassPurchaseFinished:Connect(
    function(player: Player, passId: number, wasPurchased: boolean)
        if wasPurchased and passId == GAME_PASS_ID then --[[ grant benefit ]] end
    end)
```

### 6. New Type Solver (GA November 2025)

Default for nonstrict/nocheck since 2025-11-20; `--!strict` places need
`Workspace.UseNewLuauTypeSolver` in Properties (`luau-fundamentals.md`). It
checks `--!strict` harder — e.g. "Cannot iterate over a table without
indexer" (luau-lsp 1.69); add an indexer type:

```luau
--!strict
local prices: { [string]: number } = { Sword = 100, Shield = 50 }
for name, price in prices do print(name, price) end
```

## Detecting Legacy Patterns

Scan with `script_grep` (Roblox Studio MCP):

```text
script_grep("spawn(")            script_grep("delay(")
script_grep("wait(")  -- also matches task.wait(; confirm via script_read
script_grep("findFirstChild")  script_grep("DataStore2")
script_grep(":TweenPosition(")  script_grep(":TweenSize(")
script_grep("PlayerOwnsAsset")  script_grep("CrossGameSale")
script_grep("AdService")  script_grep("Accoutrement")  script_grep("UserHasBadge")
```

Local regex `\bwait\s*\((?!.*task\.)` avoids `task.wait` false positives.

## Incremental Migration Strategy

1. **Audit** — `script_grep` each pattern; categorize low (task swaps), medium
   (API renames), high (data store migration).
2. **Low-risk** — `spawn/delay/wait` → `task.*`, camelCase → PascalCase.
   Batch-replace with `multi_edit`, then playtest.
3. **Medium-risk** — reorder `Instance.new` to parent last; update GamePass
   APIs. Requires reading surrounding code.
4. **High-risk** — DataStore2 → ProfileStore. **Test in a staging place
   first**, deploy behind a feature flag, keep the legacy read path ≥2 weeks.

Checklist: replace `spawn(`/`delay(`/bare `wait(`/camelCase; `Parent` last;
`--!strict` passes under the new solver; GamePass APIs match current docs;
DataStore2 migration planned/tested separately; playtest; check
`get_console_output` for deprecation warnings.

## When NOT to Migrate

- **Stable production code** running for months — regression risk may outweigh
  the benefit. Legacy `spawn`/`wait`/`delay` are deprecated, not removed.
- **Pre-release crunch** — don't refactor during a launch window.
- **Community modules you don't own** — don't fork to modernize; wait for upstream.
- **Data store migration without a rollback plan** — never migrate player data
  without (1) a tested rollback path, (2) a staging environment, (3) partial
  failure recovery. Data loss is irreversible.

Risk: migrate now when the change is a drop-in, tests exist, no persistent
data, internal tooling, git-revert rollback. Defer when it changes behavior,
testing is manual only, player save data is involved, a live game is affected,
or rollback means undoing a data migration.

## 2026 API Deprecations & Breaking Changes

- **2026-04-09** DataStore limits became experience-level; monitor in Creator Hub.
- **2026-04-10** `economy.roblox.com/v1/purchases/products/{productId}` **removed**;
  sell in-experience with `MarketplaceService` prompts (deprecated-endpoints list #118).
- **2026-04-23** Legacy pass/product **management** web endpoints deprecated
  (#119); use Open Cloud — read the path, not the prefix:
  `/game-passes/v1/universes/{universeId}/game-passes`,
  `/developer-products/v2/universes/{universeId}/developer-products` (BETA;
  `GET …/creator` answered `200` via `open_cloud_invoke`, 2026-11-07).
- **2026-05-19** Publishing to all ages: one-time **refundable** 1,000 Robux/game
  fee as alternative to Plus/Premium (rollout began May 19).
- **2026-05-29** **Cross-game sales disabled**; Transfers API for donations (`monetization.md`).
- **2026-06-11** IAS full release. `Workspace.PlayerScriptsUseInputActionSystem`
  is Properties-only — no script/MCP can read or set it (`NotScriptable` to
  0.742, `RobloxScriptSecurity` since 0.743, error `lacking capability
  RobloxScript`). `project-structure.md`.
- **2026-06 (0.725–0.726)** Removed: `Accoutrement.ServerEquipAccoutrement`
  (0.725), `ServerUnequipAccoutrement`/`BackendAccoutrementState` (0.726; the
  property is back in 0.729), and `AdService`/`AdGui` internal signals
  (`ServeAdSignal`, `ReportImpressionSignal`, `rewardedVideoAd*`,
  `AdGui.AdEvent`, …). All were `RobloxSecurity`+`Hidden`/`NotScriptable` —
  nothing to migrate.
- **2026-07-15** Roblox Connect calling APIs sunset.
- **May 2027 (upcoming)** Platform-integrated chat **required for all games**:
  `TextChatService.PlatformIntegratedChat` (Properties-only) blocks reading
  chat text — `Text`/`PrefixText` read `""`, `Player.Chatted` doesn't fire,
  `TextChannel:SendAsync()` returns `nil`, `TextChatCommand.Triggered` still
  gets the full line *(Studio 0.743)*. Move commands to `TextChatCommand`, UI
  to `TextChannelWindow`. Also: player conversation <60s must use
  `TextChatService`; player-editable text needs filtering **and** a 1-minute
  rate limit. `networking.md`.

### Ownership checks (`PlayerOwnsAsset`, early 2026)

Inventory is private by default, so `PlayerOwnsAssetAsync` may return `false`
for an owner (non-Async form deprecated):

<!-- skilltest: prelude ownership-ids -->
```lua
local ok, owns = pcall(function() return MarketplaceService:PlayerOwnsAssetAsync(player, assetId) end) -- ⚠️ privacy may force false
local ok2, ownsPass = pcall(function() return MarketplaceService:UserOwnsGamePassAsync(player.UserId, gamePassId) end) -- ✅ unaffected
```

| Type | Check |
|---|---|
| Game passes | `UserOwnsGamePassAsync(player.UserId, passId)` |
| Badges | `BadgeService:UserHasBadgeAsync(player.UserId, badgeId)` (returns modified Mar 2026 — check docs; same `CheckUserBadgesAsync`) |
| Avatar items | Open Cloud Inventory server-side. `AvatarEditorService:GetItemDetailsAsync().Owned` is **current user only** — never trust it to grant anything (non-Async form deprecated) |
| Generic | Open Cloud `GET /cloud/v2/users/{userId}/inventory-items` |

## Latest Verified Status (engines 0.743–0.746, through 2026-11-07)

Where an older changelog row said "not usable" and a later re-run says
otherwise, this section wins. *(Studio)* = run in Studio (server `Script`,
`LocalScript` playtest, `Actor` script, or MCP `execute_luau`), probes removed.

**Two rules explain most surprises:**

- **`Security: None` + `PluginOrOpenCloud` capability ≠ scriptable.** A game
  Script lacks that capability; writes fail `lacking capability
  PluginOrOpenCloud` — only Properties/plugin/command bar/`execute_luau` set
  them. Covers streaming/fidelity/lighting properties, `TextChatService`
  toggles, `Terrain.Decoration`/`GrassLength`, `BaseScript.RunContext`,
  `CreateDefaultPlayerModule`, `RunService:IsEdit()`/`RunState` (use
  `IsStudio()`), and more (full list in detail files; some are readable,
  `ReplicationFrequency`/`Throughput` are not). `Workspace.AuthorityMode`
  became readable in 0.746 (`Automatic`); writing still fails.
- **Docs run ahead of the engine.** Documented but absent/disabled at 0.746:
  `buffer.read/writevectorf32x2/x3` (`nil`), `SelectionGained/Lost`
  `inputDirection`, `UseHitbox`/`HitboxSize`, orthographic `Camera` writes
  (ignored; Studio-beta flag only), `Decal` PBR map writes and
  `VoiceChatService` properties (still `PluginSecurity`),
  `CreateVirtualInput(target)` (argument ignored). Conversely an **empty
  dump diff ≠ nothing changed** (0.746.0.7461264→1269) — re-run what you rely
  on. A days-old `NotBrowsable` API is not a contract (`PlayerControlState`,
  0.735–0.737).

**Now works** *(Studio)*: `RaycastParams.Margin`/`SizeGradient` (miss 1.9, hit
2.1 at 2 studs; negative/`SizeGradient < -1` throws; max radius 256;
`performance-optimization.md`); `BindToSimulationParallel`/
`BindToAnimationParallel` under an `Actor` only;
`GetPassOwnershipAsync(player, passId)` → `{ Owned, Active }` (undocumented,
keep `UserOwnsGamePassAsync`; `monetization.md`);
`AssetService:GetLatestVersionUriAsync` for own assets (other owners: `403`);
`SceneAnalysisService` except `GetCollisionGeometryMemoryAsync`; `Shapecast`
overrides, `coroutine.finally` (0.745); `EnableGamepadCursor()` no-arg (0.746);
`LayerCollector:GetGuiObjectsAtPosition` (own `ScreenGui`, after layout);
`Player:GetFriendsInServerAsync()` (shape undocumented — print first);
`LogService:GetLogger(name)`; `AnalyticsService:LogJourneyEvent` (bad names
log invalid, don't throw — `pcall` won't catch); `Color3` luminance/contrast;
`QueryDescendants` `:in-radius(...)`, `Collection` queries (`GetCollections`
≠ tags); `PromptCreatePlatformContentAsync` (server, published, **Allow
Mesh/Image APIs**).

**Still not usable** *(Studio, 0.746)*: `PartType.Capsule` (warns, behaves as
Block); `EasingStyle.Spring`/`Bezier` (`TweenInfo.new`/`GetValue` error,
`UIPageLayout` reads back `Back`); `EditableMesh:AddFace` (use `AddTriangle`);
`GeometryService:BakeToMeshAsync`/`:SplitApartAsync`,
`HapticEffect:GetWaveformKeys`, `MeshPart:GetSurfaceSlotsAsync`,
`CanUsersTransferRobuxAsync` (keep `PromptRobuxTransferAsync`),
`TestService:RegisterTest`, `ModerationService:BindViolationProcessor`,
`SerializationService`/`PlaceSettings` (`GetService` → `nil` from a Script);
creating `AnimationPlayer`/`PhysicsActivitySensor`; the `integer` library
(`nil`); `Player.DeviceTrustLevel` stays `Pending` in playtests, callback
never called there (`security-hardening.md`); `EditableImage:Draw*`
`alphaBlendType` other than `Default` (omit it); `Avatar*Rules` properties +
`ApplyAvatarRulesAsync`/`LoadCharacterWithAvatarRulesAsync` callable since
0.744 with **no observed effect** — use the Avatar Settings window. Removed:
`Workspace.UseInputSink`, `PrimalPhysicsSolver` + enum (plugin-only
`NextGenerationPhysicsSolver` replaces it), `AnimatedImage`/`AnimatedImageTrack`,
`BulkImportService`, stray `BasePart.siz`/`Part.shap`.

**Other current facts:** `BasePart:GetJoints()` returns only **active** joints
(same `Workspace`/`WorldModel`). `CenterOfMass` is **local**;
`AssemblyCenterOfMass` is world. `Player:Kick()` messages over **500 bytes**
are discarded. Expanded Terrain (≤62 materials) is a Properties setting that
restarts the place; `MaterialVariant` physical properties are ignored;
terrain <16 voxels can vanish at small streaming radius.
`Decal.EmissiveStrength`/`Tint` script-settable, mask Properties-only.
Memory-store flush (`POST /cloud/v2/universes/{id}/memory-store:flush`) clears
**every** queue/sorted map/hash map in scope (`LIVE`/`TEST`). Place
publishing: Assets API `Update Asset` (assets Read+Write key, Place ID as
asset ID), poll Operation ID. Open Cloud via MCP needs no API key
(`mcp-integration.md`).

## Scoped User Identifiers (opt-in testing; rollout delayed)

> **Status (checked 2026-10-11, re-checked 2026-10-29): opt-in testing; broad
> rollout delayed, no new date.** Announced 2026-06-10 (roadmap: all games
> Oct 2026); staff 2026-09-01: "is coming later than we said it would", update
> promised in October, none by 2026-10-29 (DevForum 4677155). Per-experience
> IDs would apply only to players whose first visit follows the rollout. The
> official page (rewritten 2026-10-23) promises one **effective user ID** per
> game/group/app and `Player.User.Id == Player.UserId` — Studio disagrees
> (below). Group checks (`IsInGroupAsync` etc.) unchanged; Open Cloud group
> APIs use the group's domain; store `user:ToString()` for cross-domain reads.

**Unchanged:** single-game DataStores (`Player_{UserId}` still works);
`player.UserId` numeric (global existing, scoped new); scoped/global IDs
don't collide; friends/chat/avatar keep working. **Breaks:** cross-game
progression, ban lists keyed on global IDs, cross-game gifting/offline
lookup, hub → sub-game architectures.

<!-- skilltest: prelude user-ids -->
```lua
--!strict
local player: Player = ... -- from PlayerAdded
local user = player.User
print(user.DomainType) -- Enum.DomainType.EXPERIENCE
print(user.DomainId)   -- current Universe ID
local UserService = game:GetService("UserService")
local converted = UserService:GetUserFromGlobalUserIdAsync(oldGlobalUserId)
local fromNumeric = User.fromId(numericId)
```

**Do now:** audit cross-game systems; single-game saves: nothing; use
`player.User` in new code but **do not re-key existing saves** — Studio
playtests (0.742 2026-10-11, 0.745 2026-10-29) gave the same player
`UserId` 8935399566 and `User.Id` 1237928291809 (`User.fromId(UserId).Id` =
8935399566); staff (post #361) called it a bug. Keep the key scheme your saves
use, or migrate explicitly — until Studio agrees, they are not interchangeable. Monitor the consent-based **User Account Linking API**
and **Ban API** improvements (promised before rollout; June roadmap said Aug
2026, under revision since 2026-09-01). Never bypass scoped IDs
(fingerprinting/device signals = violation per the FAQ). If the right
migration approach is unclear, ask the user before proceeding.

## Detail Files

- `references/legacy-migration-engine-0745-0746.md` — full 0.745/0.746 rows,
  2026-10-22…11-07 docs tables, dump counts, exact errors. Open with
  `muse.read` for evidence behind *Latest Verified Status*.
- `references/legacy-migration-engine-0737-0744.md` — full 0.737–0.744 rows,
  2026-10-16…21 docs table, 0.741 prose-audit corrections. Open with
  `muse.read` for older behavior; some rows were superseded in 0.745/0.746.
