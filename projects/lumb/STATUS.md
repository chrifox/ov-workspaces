# lumb status

Purpose: 3rd person grimdark action RPG with hard, fair, stamina-and-timing combat, where the world remembers what you did and you can see it on your body. Core question: what will you pay, and who pays for it?
Audience: Players who want authorship and mastery: a visibly changing protagonist, dense reactive characters, freedom of method, lasting consequences, and choices worth debating with a friend (2-player co-op).
Feel: Heavy and serious, with rare glimpses of wonder at key moments; lighting does the heavy lifting; short readable fights; the world visibly reacts to you.
Principles: Light and shadow are both forms of surrender, neither good nor evil; corruption is bad for the world, not evil in intent; depth over breadth; replay value; gameplay over cutscenes; AA quality standard.
Non-goals: No open world, no point-buy attunement, no alignment meter, no respec of the lean, no loot treadmill, no hidden protagonist past, no voiced protagonist, no photoreal art, no controllable or party companions in v1 (Ch1 has one scripted escort, the guide).

## Now: M-006 Chapter 1 playable area: The Low Road
0 of 7 tickets done.

Goal: Ch1 plays from the road start to the guide boss and the exit to Ch2 in a standalone build, with the guide travelling with the player and corrupting in real time.

Exit criteria:
- The terrain is built from ch1-low-road.scene.json (river, cliff, knoll, hollow, forest, rocks) and imported into Unity
- Shrines S1 to S5, the lookout, the boss arena and the exit work and the player cannot leave the valley
- A dusk look with fog, sky and the Bastion glow matches the concept art
- About 8 to 9 enemies in small spread groups, at most 3 to 4 attacking at once, defined as data (D-058)
- The guide waits at S1, travels with the player, corrupts in real time and reacts to the dying pilgrim deed (D-057)
- The guide boss has three phases and ends with restore, kill or skip, a body mark change and an end card
- A standalone build runs Ch1 and a Ch1 world QA scenario exists

Open:
- T-395 [ready] Ch1 terrain: build with unity-tools and import into Unity
- T-396 [ready] Ch1 look: terrain shader, procedural textures, water and dusk atmosphere
- T-397 [ready] Ch1 shrines, teaching prompts and data-driven small encounters
- T-398 [ready] Ch1 guide boss: three phases and restore, kill or skip ending
- T-399 [ready] Ch1 guide escort, real-time corruption and the dying pilgrim deed
- T-400 [ready] Ch1 QA scenario, standalone build check and asset rights list
- T-401 [ready] Human checks M-006: Ch1 playtest and rights confirmation

## Milestones
- M-001 Early prototype: shipped v0.1.0 on 2026-11-20 (7/7)
- M-002 Testable demo: movement and combat: shipped v0.2.0 on 2026-11-22 (75/75)
- M-003 Internal demo and showcase: shipped v0.3.0 on 2026-11-28 (124/124)
- M-004 Unity fellowship demo and showcase: shipped v0.4.0 on 2026-11-29 (49/49)
- M-005 M-004 carry-over: shipped v0.4.1 on 2026-12-02 (6/7)
- M-006 Chapter 1 playable area: The Low Road: active (0/7)

## Waiting for you
0 tickets, 0 draft specs. Unassigned open tickets: 0.

## Recent decisions
- D-057 2026-12-02 [T-390] The Ch1 guide travels with the player and corrupts in real time. Supersedes D-055's 'guide boss met only at the end' and the 'meet their traces first, then them' line of VISION and concept 14.3, and narrows the 'no companions in v1' non-goal to 'no controllable or party companions; Ch1 has one scripted escort'. The guide waits at shrine S1, reacts to the dying pilgrim deed, keeps their distance in every fight and never deals damage. Corruption is one 0 to 1 value driven by progress and the zone's dark state: first tell at Z02 (tremor, dark vein on the wrist), faster in the dark-overtaken yard Z03, peak in the Z04 dead ring where the pilgrims the guide led before lie among stone waymarks and small objects, then the guide becomes the Z05 boss in three phases that show visible stages of the same body (one rig, parametric, not a model swap). Restore-or-kill is offered only at the end, when the boss drops to one knee. Co-op: the guide is shared, each player votes independently, and the guide's fate follows the decisive act (concept 10). Rejected: the guide as a fighting companion, because it breaks encounter weight and co-op scaling.
- D-058 2026-12-02 [T-390] Ch1 encounter rules. Fights are small, focused and weighted, not hack and slash. Groups are 2 to 3 enemies spread across each zone with their own aggro radius; Ch1 has about 8 to 9 enemies in total and no waves. At most 3 to 4 attack at once through the existing EnemyAttackSlot tokens; a player who runs through and aggros several groups can still be mobbed, which is their choice. Plan: Z01 none (teach-move), Z02 one group of 2, Z06 one lone tougher enemy, Z03 three spread pockets (2 at the well, 2 in the ruin, 1 patrolling the south road), Z04 none, Z05 the guide alone. Encounters are data (groups, roles, aggro radius, max engaged, co-op scale) so co-op can scale them later without code changes; scaling values are not decided (default to try: +1 enemy per group and cap +1). Ch1 has no forest roster yet: the existing spider variants are placeholders. Rejected: waves of 4 to 6 in the yard, because they mob the player and do not scale to co-op.
- D-059 2026-12-02 [T-390] Amends D-051: the skill system is deleted except the restoration tree. Removed: skill points and the points currency, the melee, ranged, magic, defense and utility branches, the core Origin node, Mend and mana costs for skills, SkillCaster, SkillBindings, SkillSlotView and the hotbar. Kept: the tree menu and catalog with only the restoration branch (Steady Hands, Gentle Eye, Patient Mender and later restoration nodes), bought with restoration essence. Weapons still carry the combat abilities (D-051, D-053, D-054). Rejected: keeping the full tree, because D-051 moves abilities onto weapons; and deleting restoration too, because restoring is a core deed and the essence loop already works.
- D-060 2026-12-02 [T-392] T-392 moves CharacterMenu, Interactor, Area1MobSpawner, PlayerGrowth and LootWindow into Menus, Interaction and Spawning folders with Lumb.Sandbox.* namespaces, but they stay in the Lumb.Sandbox assembly. Why: separate assemblies would be circular (CharacterMenu and LootWindow use PauseMenu and PauseMenu uses them; Area1MobSpawner and PlayerGrowth are tied to ContinueSave and ProgressSaver) and cannot be compile-checked without Unity. Folder and namespace moves keep every .meta and GUID. The assembly split is a follow-up ticket that first extracts MenuKit, TimePause and PauseMenu into a leaf assembly.
- D-061 2026-12-02 Amends D-048 and D-056: the unity-tools build village_mesh is renamed terrain_mesh (style preset village is now valley). It builds any open-air terrain from a scene map, not villages, and the old name made Ch1 tickets read as if a village was being built. No alias is kept: configs use terrain_mesh. refs/village is the old Area 1 village output, not Ch1, and must not be imported for Ch1.
