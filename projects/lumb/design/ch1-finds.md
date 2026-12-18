# Ch1 finds: lore and armour off the road (T-792)

Code: `Ch1Finds` (positions, `Assets/Game/Regions/LowRoad`), `FindLore` (text, `Assets/Game/Menus`), `GearCatalog` armour tiers. Each find is a `Ch1PickupProp` placed 2 to 3 m off an existing marker, claimed once per player by deed `pickup-<id>`. Lore goes to the journal (`CollectionStore`, id `find_<id>`). Placeholder cube props until art exists. No new weapons: weapon types belong to the design ticket.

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

## Armour (chest slot, existing StarterVest model, tinted)

| Tier | Item | Id | Stats | Tint | Pickup |
|---|---|---|---|---|---|
| Light | Ragpicker's Vest | armour_light | Armor 4, MoveSpeedScale +0.04 | pale linen (0.78, 0.74, 0.64) | Z02, near cue-z02-far-bank |
| Medium | Waymarker's Jerkin | armour_medium | Armor 9, MaxStamina +5 | brown leather (0.42, 0.30, 0.20) | Z04, near W4 |
| Heavy | Knoll Plate | armour_heavy | Armor 16, MoveSpeedScale -0.05 | dark iron leather (0.22, 0.23, 0.26) | Z06, `knoll-chest` |

Worn armour replaces the chest clothing visual; inventory shows the item name.

## Hidden chests (T-895)

Eight chests, built from one table (`Ch1Chests`), each at least 12 m from the road centreline, taken per player (deed `pickup-<chest id>`). Each adds 1 to 3 arrows when a stable hash of its id gives under 25 percent.

| Chest id | Zone | Marker | Item |
|---|---|---|---|
| chest-z01-dagger | Z01 | lm-z01-erratic | Dagger |
| chest-z01-shortsword | Z01 | cue-z01-ledge | Shortsword |
| chest-z02-small-shield | Z02 | cue-z02-far-bank | Small Shield |
| chest-z03-falchion | Z03 | lm-z03-ruin | Falchion |
| chest-z03-axe | Z03 | lm-z03-well | Axe |
| chest-z04-mace | Z04 | W4 | Mace |
| chest-z05-heater-shield | Z05 | W5 | Heater Shield |
| knoll-chest | Z06 | knoll-chest | Knoll Plate |

## Trinkets

| Item | Id | Slot | Stats (first guess) | Description |
|---|---|---|---|---|
| Frayed Prayer Cord | frayed_prayer_cord | Neck | MaxStamina +5 | Knotted for a prayer nobody finished. Steadies the breath. |
| Climber's Knot | climbers_knot | Neck | MaxStamina +3 (no stamina-regen stat exists) | A hitch that holds. A little more wind for the climb. |
