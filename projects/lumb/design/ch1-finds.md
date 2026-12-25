# Ch1 finds: lore and armour off the road (T-792)

Code: `Ch1Finds` (positions, `Assets/Game/Regions/LowRoad`), `FindLore` (text, `Assets/Game/Menus`), `GearCatalog` armour tiers. Each find is a `Ch1PickupProp` placed 2 to 3 m off an existing marker, claimed once per player by deed `pickup-<id>`. Lore goes to the journal (`CollectionStore`, id `find_<id>`). The Journal tab is the collection (`JournalView`, `CollectionPage`): the left pane lists the sections (Lore, Keepsakes, Weapons, Shields, Armour, Jewellery) with found out of total, the middle pane is the grid of the chosen section, and the right pane shows the focused or clicked item (lore: title and full text; other items: large icon, name and description; unfound: "???" only). Unfound weapons show as a flat grey silhouette (`CollectionIcons.Silhouette`); other unfound items keep the greyed render. Placeholder cube props until art exists. No new weapons: weapon types belong to the design ticket.

## Lore finds (text is in `FindLore.cs`)

| Id | Zone | Anchor marker | Place or character |
|---|---|---|---|
| find-erratic | Z01 | lm-z01-erratic | Tana |
| find-ansel | Z01 | cue-z01-ledge | Ansel, the Hollow |
| find-ford | Z02 | cue-z02-ford | Riverbend ford |
| find-far-bank | Z02 | cue-z02-far-bank | Riverbend far bank |
| find-ruin | Z03 | lm-z03-ruin | Waystation ruin |
| find-well | Z03 | lm-z03-well | Waystation well |
| find-waymark-4 | Z04 | W4 | the Hollow torch's maker |
| find-cliff-foot | Z05 | W5 | Cliff Foot |
| find-knoll-deer (id kept for saves, the deer is cut) | Z06 | lm-z06-tor-2 | Arch Knoll |
| find-fall-cave | off road, south of Z04 | none: placed by `Ch1FallCave` on the room floor of the cave behind `fall-river-head` | whoever fished the pool |

## Spade grave slab (built, T-915; teaching ghoul added by D-183)

D-183: when a player takes both the note and the spade from the grave, a ghoul rises from that grave so the player has an immediate chance to use the spade. The note (`find-spade-grave`) teaches the rule, and notes found later are narrated aloud on pickup so the lesson is heard, not only read.


The grave where the spade is found has a stone slab the player slides open. The player plays a push animation, the slab drags aside with the `stone_scrape` cue (`Cue.StoneScrape`, caption "[Stone scrapes]", 1.7 s), and the lore note about the spade and the ghouls is inside the grave, not a prop beside the stone. The spade itself stays upright in its own mound beside the grave (T-915).

Built (`Ch1SpadeGrave`, `Ch1GraveSlab`): the slab block and its push interact (deed `grave-slab-opened`), the lore card (`find-spade-grave`) inside the grave and the spade in its own mound. The push uses the "Push" state from `PlayerAssetBuilder` and the `stone_scrape` cue.

- Before the slab is open the note shows the loot glow but cannot be taken, and the spade has no glow and cannot be taken. Once the slab is open both can be taken, once per player, and the spade glows.
- The gravestone (`CutMarkStone`) is the tombstone model (`Ch1Tombstone`, 0.8 m showing, 0.1 m sunk) with the pale cut mark on its upper half.
- The gravestone, the grave mound, the slab and the spade mound are solid (box colliders) and the standing spade is solid (capsule on the pickup, gone once every player has taken it). The pit and the note are not solid.
- The slab is not solid while it slides, and becomes solid again at rest only once no player stands within 0.6 m of it, so it never shoves or traps a player.

## Armour (chest slot, existing StarterVest model, tinted)

| Tier | Item | Id | Stats | Tint | Pickup |
|---|---|---|---|---|---|
| Light | Ragpicker's Vest | armour_light | Armor 4, MoveSpeedScale +0.04 | pale linen (0.78, 0.74, 0.64) | Z02, near cue-z02-far-bank |
| Medium | Waymarker's Jerkin | armour_medium | Armor 9, MaxStamina +5 | brown leather (0.42, 0.30, 0.20) | Z04, near W4 |
| Heavy | Knoll Plate | armour_heavy | Armor 16, MoveSpeedScale -0.05 | dark iron leather (0.22, 0.23, 0.26) | Z06, `knoll-chest` |

Worn armour replaces the chest clothing visual; inventory shows the item name.

## Hidden chests (T-895)

Nine chests, built from one table (`Ch1Chests`), each at least 12 m from the road centreline, taken per player (deed `pickup-<chest id>`). Each adds 1 to 3 arrows when a stable hash of its id gives under 25 percent, except the bow chest, which brings the quiver up to 12 arrows in total and sets `ch1_starter_gift_bow` (D-175).

| Chest id | Zone | Marker | Item |
|---|---|---|---|
| chest-z01-dagger | Z01 | lm-z01-erratic | Dagger |
| w1-bow | Z01 | cue-z01-ledge (Scruff's hollow) | Bow and arrows |
| chest-z02-shortsword | Z02 | W2 (offset 0, 14) | Shortsword |
| chest-z02-small-shield | Z02 | cue-z02-far-bank | Small Shield |
| chest-z03-falchion | Z03 | lm-z03-ruin | Falchion |
| chest-z03-axe | Z03 | lm-z03-well | Axe |
| chest-z04-mace | Z04 | W4 | Mace |
| chest-z05-heater-shield | Z05 | W5 | Heater Shield |
| knoll-chest | Z06 | knoll-chest | Knoll Plate |

## Keepsake slot (T-1054)

A character has two ring slots and one keepsake slot, shown in one row of the Equipped panel (Finger 1, Finger 2, Keepsake). Choosing the slot lists that player's own keepsakes in the inventory grid; choosing one carries it, and it is put away with the details button or E / pad West. Back or any tab leaves the list unchanged. The carried flag is saved on the keepsake record (`KeepsakeLog.Carried(player)`). A carried keepsake gives no stats and shows no effect text, stays listed in the Journal and appears in no inventory tab. Gaining a keepsake does not carry it.

## Jewellery

| Item | Id | Slot | Stats (first guess) | Description |
|---|---|---|---|---|
| Frayed Prayer Cord | frayed_prayer_cord | Neck | MaxStamina +5 | Knotted for a prayer nobody finished. Steadies the breath. |
| Climber's Knot | climbers_knot | Neck | MaxStamina +3 (no stamina-regen stat exists) | A hitch that holds. A little more wind for the climb. |
