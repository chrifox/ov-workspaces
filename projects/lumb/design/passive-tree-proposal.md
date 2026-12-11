# Passive tree: demo proposal (draft 2026-12-11)

Collated from four expert reviews (systems designer, ARPG player, Unity developer, controller-UX designer). Extends design/passive-tree.md and D-158. Scope: Chapter 1 demo, built as a foundation that grows to 7 chapters.

## 1. Shape

- One tree. Centre start node, owned free.
- The five attributes stay as stats (author, 2026-12-11). Small nodes add to them ("+2 Vitality"); per-point effects as today (Vitality +10 health, Endurance +8 stamina, Focus +6 focus pool, Agility +1% dodge, Luck +1% crit). Gear and tooltips keep working. Attribute names show on the character screen.
- Six arms around the centre: Vitality, Endurance, Focus, Agility, Luck, Mending (old restoration tree). Each arm is 3 smalls then a fork into 2 notables.
- Build freedom: neighbouring arms are joined by bridge nodes (a small giving two attributes, e.g. Vitality+Endurance), so a player can path across to a hybrid build instead of only walking outward in one arm. Bridges sit between the first and second small of each arm. Every node is reachable from the start and a refund may not orphan owned nodes.
- No XP bar. The bar at the bottom of the screen is removed with levels; there is no level at all.
- About 24 nodes drawn, about 14 buyable. The rest are sealed stubs ("further up the road") so the player sees the tree is bigger. No fog on the buyable part.
- Each arm: 3 smalls, then a fork into 2 notables, so every arm has one real choice.
- Rings: Chapter 1 is the inner ring, later chapters add outward, so no coordinates ever move.
- Node types by shape: small dot, notable ring, keystone square.

- Keystones: all sealed in the demo (author, 2026-12-11). One buyable keystone is a stretch goal, built only if the foundation is solid.

## 2. Nodes (concrete Chapter 1 list for T-756; numbers are proposals, tune in play)

Costs: small 10, notable 20, keystone 30 (sealed). Per-point attribute effects are from DefaultAttributeTable.json (Vitality +10 max health, Endurance +8 max stamina, Focus +6 focus pool, Agility +1% dodge chance, Luck +1% crit chance). Each attribute arm: three smalls then a fork of two notables, then a sealed keystone stub. Bridge nodes sit between the first and second small of neighbouring arms.

| Arm | Smalls | Notable A | Notable B | Sealed keystone stub |
|---|---|---|---|---|
| Vitality | +2 Vitality x3 | Road-Hardened: +15% health while below half | Scar Tissue: scars cost 20% less max health | Borrowed Wound |
| Endurance | +2 Endurance x3 | Long Breath: stamina regen starts 30% sooner | Light Feet: first dodge after a minute without resting costs no stamina | Iron Lungs |
| Focus | +2 Focus x3 | Steady Hands: -0.05 s restore hold | Open Hand: an Absorb pip lasts one more hit | The Held Breath |
| Agility | +2 Agility x3 | Follow Through: +20% damage on the hit after a dodge | Road-Worn: +4% move speed, resting restores less stamina | Quick and Quiet |
| Luck | +2 Luck x3 | Fortune's Road: +10% essence from first kills | Found Things: more pickups from containers | What Is Owed |
| Mending | Gentle Eye: +5% restore threshold (3 ranks as chained nodes) | Patient Mender: +0.5 s boss window (3 ranks as chained nodes) | Walk Away: choosing Leave grants a speed and stamina buff until the next rest | The Draw Deepened |

- Bridges (small, two attributes at +1 each): Vitality+Endurance, Endurance+Focus, Focus+Agility, Agility+Luck, Luck+Mending, Mending+Vitality.
- Armor, melee damage and move speed have no attribute terms today; they come from notables and gear.
- Sealed keystone stubs show name and "further up the road" only; their effects are not designed yet. Ideas on file: Borrowed Wound (Mend has no cooldown, but its scars last until the next obelisk), What Is Owed (+8% damage per scar, Restore cannot clear scars). A cost is a scar, exposure or a lost option, never "-10% damage".
- No node may read as an attunement toggle (VISION non-goal): reward a habit, never label it.

## 3. Essence economy

- Draw Restore 20, Draw Absorb 12 (keeps the roughly 1.5x in attunement-rules).
- Mandatory kill 3, first kill of each enemy only (spawns reset at rests, so repeats are farmable).
- Starter grant: 10 at the first shrine, so the first node is bought early and felt in the next fight.
- Totals: all-Restore about 94, all-Absorb about 70, all-Leave about 34. That is 5 to 7 nodes, one spend every 4 to 5 minutes.
- Per-rest cap stays. Check it never leaves a player one essence short of a node at the boss door.
- Co-op: both players get kill credit and their own wallet and tree.

## 4. Respec

Demo: free, per node, at any shrine, and a refund may not orphan owned nodes. Experimenting is the demo's replay value, and one obelisk in 25 minutes means nobody would test an obelisk-only rule. Full game: obelisk only, flat fee after the first boss (existing plan).

## 5. UI

- Tab "Tree" replaces Skills and Attributes. Shrine entries: Rest, Tree, Abilities, Character.
- Radial layout from authored polar coordinates; tree left 65%, fixed detail panel right 35% (name, one effect line, before/after value, cost; keystones show the trade-off at equal weight).
- Stick snaps along links to the nearest neighbour, 60-degree cone fallback so dead ends never trap. Triggers jump regions. LB/RB keep tab switching.
- A adds a pending point and removes it again; Apply (Y) locks in the pending nodes and spends the essence; leaving discards them (passive-tree.md decided 8, replaces hold A to buy). X refunds leaf-most nodes only.
- Essence top right plus one line "Next node: 20, 8 short". No XP bar or kill ticker. No level is shown.
- Co-op: no split screen; each player's tree opens in a 60%-width panel on their side. Must read at 50% width.
- Accessibility: states by shape not colour, scalable text, press-with-confirm toggle, list-view fallback, rumble tick.

## 6. Technical plan (about 9 to 12 worker-days)

- Data: JSON catalog with stable string ids, authored positions, links, tier, unlock chapter, modifiers (stat, add/mul, value). Strict validator (cycles allowed, connected to start).
- New `Lumb.Stats` with `StatSheet` (base + tree + gear), new stats RestoreHoldSeconds, RestoreThreshold, BossWindowBonus. Gear already gives derived stats directly.
- Per-player `PassiveTreeState` and essence wallet. Delete the static `RestorationTree.Current`. Unify the two restoration implementations.
- One table-driven `EssenceAwards` service on Draw resolved, Ch1 death hooks and the guide boss ending; the cap resets on rest.
- Save v9: `growth {essence, nodes[{id}]}`; old saves are not supported (D-160): no migration, a pre-v9 save starts a fresh game; unknown ids are dropped. Essence moves from world to per-player.
- Delete: Attributes, Progression (XP/levels, level display everywhere), the XP bar HUD, AttributesView, SkillProgress light/shade, CreatureReward, the cave essence label. About 49 files reference removed types, so deletion goes last behind an adapter.

Tickets (one worker for wide ones, per no-ticket-splitting):
1. Docs final. 2. Stats + StatSheet. 3. Tree data, state, validator, tests. 4. Per-player wiring, remove static. 5. Save v9, no migration. 6. Ch1 essence awards. 7. Tree UI with shrine spend and refund. 8. Delete attributes/XP. 9. Author Ch1 tree and balance test.

## 7. Docs to update when approved

VISION.md line 38, decisions.md supersede, design/attunement-rules.md lines 38 and 85-87, ch1-plan.md ("no essence in Ch1"), herbs.md, concept_art/board.json shots (restoration tree, shrine attributes, shrine rest, character screen, icon sheet, tooltips, new co-op half-width shot), milestones.toml line 23, specs/SPEC-012.md, feedback.md line 180, memory lumb-ui-concept-decisions.

## 8. Open decisions

1. Keystones: decided, sealed with one buyable as a stretch goal.
2. Respec: decided, free per node at any shrine in the demo.
3. Kills: decided, 3 essence per mandatory kill, first kill of each enemy only (consensus of experts and docs).
4. Saves: decided. There is no XP or level anywhere; power comes from essence-bought nodes and gear (gear design tbd). Old saves are not supported (D-160): no migration, no refund.
5. Co-op: decided. Hold time and prompt threshold use each player's own tree; the shared boss restore window uses the higher Patient Mender value of the two players.
