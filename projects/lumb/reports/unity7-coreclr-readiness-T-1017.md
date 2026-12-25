# Unity 7 and CoreCLR readiness (T-1017, 2026-12-24)

Source: Project Auditor in Unity 6000.7.1f1, batchmode, StandaloneWindows64, rules package `com.unity.project-auditor-rules` 3.2.0.
Raw rows for the Upgrade and Migrate to CoreCLR areas: `unity7-coreclr-findings-T-1017.tsv` (902 rows).
Columns: area, category, rule, title, severity, path, line, description, recommendation, custom properties, upgrade properties.

## Result

| Rule | Area | Count | Finding |
| --- | --- | --- | --- |
| UAL0013 | CoreCLR | 585 | Static member needs `[AutoStaticsCleanup]` or `[NoAutoStaticsCleanup]` |
| UAL0010 | CoreCLR | 254 | Lifecycle issue asking for the same attributes and `partial` types |
| PAC2018 | CoreCLR | 1 | `nunit.framework` (package cache, test dependency) targets .NET Framework 4.7.2 |
| PAA6012 | Upgrade | 58 | MeshCollider triangle collision not pre-baked |
| PAC2012 | Upgrade | 2 | `EntityId.ToString` |
| PAP0001 | Upgrade | 1 | `com.unity.ide.rider` 3.1.2 can go to 3.1.3 |
| PAP0003 | Upgrade | 1 | Addressables 5.0.0 "could be downgraded" to 4.2.0 |

## What matters

- The CoreCLR work is almost all static state: 839 of 840 findings, all under `Assets/Game`.
- Most per folder (UAL0010 + UAL0013): Regions 242, Player 84, Menus 82, Audio 56, Combat 56, Gear 39.
- Most per file: `Gear/GearCatalog.cs` 31, `Player/WeaponModels.cs` 25, `Player/InputBindings.cs` 16, `Creatures/DemoCreatures.cs` 13.
- `Assets/Game/CONVENTIONS.md` requires a `SubsystemRegistration` reset for mutable statics. The auditor asks for the attributes instead, so the convention needs a decision before the code changes.
- Domain and scene reload are both still on (`m_EnterPlayModeOptions: 0`).
- `nunit.framework` comes from Unity's `com.unity.ext.nunit`; nothing to change in lumb.
- Addressables: keep 5.0.0, which T-1015 built and ran. No follow-up.

## MeshCollider findings by scene

| Scene or prefab | Count |
| --- | --- |
| `Ch1_Dressing_Z01.unity` | 35 |
| `Ch1_Dressing_Z04.unity` | 10 |
| `Ch1.unity` | 5 |
| `Ch1_Dressing_Shared.unity` | 4 |
| `Ch1_Dressing_Z02.unity` | 3 |
| `Ch1_Cairn.prefab` | 1 |

## Follow-ups

Filed: 1 is T-1037 (waits for the author), 2 is T-1038 (`monkey`), 3 is T-1036, 4 is T-1039.

1. **Make Lumb statics ready for CoreCLR code reload.** Pick the attribute convention, update `CONVENTIONS.md`, then fix by module. 839 findings; needs a plan and several tickets.
2. **Pre-bake triangle collision for Ch1 MeshColliders.** 58 findings. Modelling and terrain work, so label `monkey` (D-225).
3. **Check the runtime `EntityId` strings used as ids.** `Creatures/CureInteraction.cs:24` and `Regions/Aquifer/AquiferMobSpawner.Outcomes.cs:105`. `EntityId` is a runtime id: confirm neither value is saved and reloaded. Line 112 also hashes it for essence awards.
4. **Update `com.unity.ide.rider` to 3.1.3.** One manifest line.

## Limits

- No Editor or Tests file appears in the findings; treat that code as not analysed.
- The auditor reports readiness for what its rules know. Nothing was run on CoreCLR or Unity 7.

## Rerun

1. Add `com.unity.project-auditor-rules`; without it `Audit` throws.
2. From an editor script, call `new ProjectAuditor().Audit(new AnalysisParams(true) { Platform = BuildTarget.StandaloneWindows64 }, null)` with `-batchmode -quit -executeMethod`.
3. Filter by `Descriptor.HasAnyAreas(Areas.Upgrade)` and `Areas.MigrationToCoreCLR`.
4. Revert the manifest, lock file and the assets Unity rewrites.
