# Passive tree

Replaces the attributes and the restoration tree (D-158, D-159). Scope: Chapter 1 demo, built as a foundation that grows to 7 chapters. Built from four expert reviews (systems designer, ARPG player, Unity developer, controller-UX designer). The tree is data in `Assets/Game/PassiveTree/Resources/PassiveTree/PassiveTree.json`; this doc is the design it follows.

## 1. Decided

1. Point source: essence only, one pool. No XP, no levels, no level display, no XP bar. Power comes from essence-bought nodes and from the gear the player chooses (gear design tbd).
2. Four attributes stay as stats (Vitality, Endurance, Agility, Luck); small nodes add to them. There is no Focus attribute and no focus pool or mana: the staff is not a player weapon and nothing used them.
3. Keystones are all sealed in the demo; one buyable is a stretch goal, built only if the foundation is solid.
4. Respec in the demo: free, per node, at any shrine; a refund may not orphan owned nodes. Full game: obelisk only, flat fee after the first boss.
5. Essence payouts: Draw Restore 20, Draw Absorb 12, mandatory kill 3 (first kill of each enemy only), 10 starter grant at the first shrine; the per-rest cap stays.
6. Saves: old saves are not supported (D-160): no migration; a pre-v9 save starts a fresh game.
7. Co-op: per-player tree and essence; hold time and threshold use each player's own tree; the shared boss restore window uses the higher Patient Mender value of the two players.
8. No node may read as an attunement toggle (VISION non-goal): reward a habit, never label it.

## 2. Shape

- One tree. Centre start node ("The Road"), owned free.
- Five arms around the centre: Vitality, Endurance, Agility, Luck and Mending (old restoration tree). Each attribute arm is 3 smalls, then a fork into 2 notables, then a sealed keystone stub, so every arm has one real choice.
- Bridge nodes join neighbouring arms (a small giving two stats), so a player can path across to a hybrid build. Every node is reachable from the start.
- Rings: Chapter 1 is the inner ring, later chapters add outward. Node ids never change, so a layout change never touches a save.
- Angles (0 is screen right, 90 is up): the arms sit 72 degrees apart, mirrored left and right about the vertical: Mending 270 (straight down, the long arm), Vitality 342, Endurance 54, Agility 126, Luck 198. Notables fork 14 degrees either side of their arm. Bridges sit halfway between their two arms: Mending+Vitality 306, Vitality+Endurance 18, Agility+Luck 162, Luck+Mending 234. The missing Endurance+Agility bridge would fall on the mirror axis at 90, so the picture stays symmetric.
- Sealed stubs show a name and "Further up the road" only, so the player sees the tree is bigger. Ideas on file: Borrowed Wound (Mend has no cooldown, but its scars last until the next obelisk), What Is Owed (+8% damage per scar, Restore cannot clear scars). A cost is a scar, exposure or a lost option, never "-10% damage".
- Costs: small 10, notable 20, keystone 30 (sealed).

## 3. Nodes (Chapter 1; numbers are tuned in play)

Per-point attribute effects (`Stats/DefaultStatTable.json`): Vitality +0.5 wound limit (base 3), Endurance +8 max stamina (base 100), Agility +1% dodge chance, Luck +1% crit chance (base 5%). The player has wounds, not health; nothing in the tree is worded as health.

| Arm | Smalls | Notable A | Notable B | Sealed keystone |
|---|---|---|---|---|
| Vitality | Hardy: +2 Vitality x3 | Road-Hardened: +4 armor | Scar Tissue: carry 1 more wound before you fall | Borrowed Wound |
| Endurance | Winded No More: +2 Endurance x3 | Long Breath: +8% max stamina | Light Feet: dodge recovers 10% sooner | Iron Lungs |
| Agility | Light Step: +2 Agility x3 | Follow Through: +10% melee damage | Road-Worn: +4% move speed | Quick and Quiet |
| Luck | Fortunate: +2 Luck x3 | Fortune's Road: +3% crit chance | Found Things: +3 Luck | What Is Owed |
| Mending | Steady Hands I to III: restoring takes 0.05 s less each | Gentle Eye I to III: restore prompt 5% sooner each (chained) | Patient Mender I to III: boss restore window +0.5 s each (chained) | The Draw Deepened |

- Bridges (small): Vitality+Endurance (+1 each), Agility+Luck (+1 each), Luck+Mending (Luck +1, restoring 0.02 s less), Mending+Vitality (Vitality +1, prompt 2% sooner). Endurance and Agility have no bridge since Focus left.
- Every stat the tree and gear raise is wired to play. Melee damage scales every melee swing by its value over the base 10. Move speed scales walking and sprinting. Dodge cooldown scales the wait after a dodge. Crit chance is rolled once per melee swing and once per arrow; a crit does x1.5 damage (`PlayerStatScales`). Armor and dodge chance act on hits taken; wound limit sets how many wounds the player carries.

## 4. Essence economy

- Draw Restore 20, Draw Absorb 12 (Restore pays more essence, Absorb pays in power now, D-178).
- Mandatory kill 3, first kill of each enemy only (spawns reset at rests, so repeats are farmable).
- Starter grant: 10 at the first shrine, so the first node is bought early and felt in the next fight.
- Totals: all-Restore about 118, all-Absorb about 94, all-Leave about 58 (T-901 adds 8 first-kill bodies, 24 essence, and the stag gave none). That is 6 to 9 nodes, one spend every 4 to 5 minutes.
- Check the per-rest cap never leaves a player one essence short of a node at the boss door.
- Co-op: both players get kill credit and their own wallet and tree.

## 5. Tree tab

- One Tree tab replaces Skills and Attributes. Shrine entries: Rest, Tree, Abilities, Character. Spend at a shrine.
- Layout: radial from authored polar coordinates, scaled so the bounding box of all nodes fits the tree area and is centred in it (`TreeFit`); tree 65%, fixed detail panel 35%. The detail panel header shows the focused node's name on the left and its cost ("Cost 10", or "Paid 10" once owned) on the right; below it are kind and arm, effect, state and before and after stat values counted on top of the other pending nodes. A node the player can reach but not afford has no state line; the cost and the essence readout already say it.
- Nodes are circles: small, notable and keystone differ by size; a sealed keystone carries an x.
- States: owned is a solid amber disc; pending is a teal disc with a dark centre dot; affordable is a hollow amber ring; reachable but too dear is a hollow grey ring; out of reach is small and dim; sealed is small and red. The focused node has a white ring. Links between owned nodes are amber, links to a pending node teal.
- Move: stick, d-pad, arrows or WASD move focus along links; hovering a node with the mouse focuses it too. LB/RB keep tab switching.
- Add and remove: A, Enter, Space or a left click adds the focused node as a pending choice; the same input on a pending node removes it. A node can be added when it links to an owned or pending node and the essence left after pending spend covers its cost. A pending node cannot be removed while another pending node depends on it. Nothing is spent yet.
- Apply: the Apply button in the detail panel (click, Y or F) locks in all pending nodes; only then is essence spent and the game saved. It is disabled while nothing is pending. Essence top right reads what is left after pending spend plus the pending count and cost. Leaving the tab or closing the menu without Apply discards pending choices.
- Refund stays immediate on owned nodes at a shrine: X on keyboard and pad. It is refused while a pending node depends on that node.
- Co-op: no split screen; each player's tree reads only that player's pad or keyboard, and the mouse belongs to the keyboard player. The panel must read at 50% width.
- Accessibility: states by shape not colour, scalable text, press-with-confirm toggle, list-view fallback, rumble tick.

## 6. Code

- Data: JSON catalog with stable string ids, authored polar positions, links, tier, modifiers (stat, add or mul, value). The loader validates ids, regions, spacing and that every node is connected to the start.
- `Lumb.Stats`: `StatSheet` (base + tree + gear). Stats: WoundLimit, MaxStamina, MeleeDamage, MoveSpeedScale, DodgeCooldownScale, CritChance, DodgeChance, Armor, RestoreHoldSeconds, RestoreThreshold, BossWindowBonus.
- Per-player `PlayerPassives` (tree state, essence wallet, ledger, stat sheet). One table-driven `EssenceAwards` service pays on Draw resolved, Ch1 death hooks and the guide boss ending; the cap resets on rest.
- Save v9: `growth {essence, nodes[{id}]}`; unknown ids are dropped; essence is per player.
- Deleted: attributes screen and XP, levels and the XP bar, skill light and shade, creature reward, the cave essence label, the focus pool, `ManaModel` and the mana bar.
