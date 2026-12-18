# T-895 player-facing strings

Every player-facing string this ticket added or changed, with keep or changed and why. Strings not listed in GuideLines, RoadLore, FindLore and TermLore are kept unchanged: they already name places correctly and do not say why the player walks.

## PilgrimLines (`Assets/Game/Regions/LowRoad/Guide/PilgrimLines.cs`)

| String | Status | Why |
|---|---|---|
| Water. Please. | new | Line 1 in both sets; 8 words or fewer, one at a time |
| Don't leave me cold. | new | Line 2, token present only |
| It was hers. Keep it warm. | new | Line 3, token present only |
| Take it. Someone should. | new | Line 4, token present only |
| Stay. Only a while. | new | Line 2 of the shorter set (Water, Stay) once the token is gone |
| Sit with him | kept | Option 1 label, was on the old card |
| Take the token | kept | Option 2 label, hidden once the token is gone |
| Walk on | kept | Option 3 label |
| He is still breathing... [1] Sit with him ... | removed | DyingPilgrimCard narration deleted: no text walls |

## GuideLines

| String | Status | Why |
|---|---|---|
| You came a long way. -> Another one on the road. | changed | Old line implied a reason for the walk |
| Alone, it seems. | kept | |

## RoadLore

| String | Status | Why |
|---|---|---|
| ...walk to the last bastion to collect what was promised. -> ...walk to the last bastion. | changed | No line states why the player walks |
| You are one of them. A bargain is paid in the walking. -> You are one of them. | changed | Same rule |
| Unlock order Z01 1-3, Z02 4, Z03 5-6, Z04 7-8 | changed | Card 6 unlocks in Z03 after card 5; Z01 in order |

## FindLore

| String | Status | Why |
|---|---|---|
| ...above the Hollow... -> ...above the lean-to hollow... | changed | Z01 is the lean-to hollow, only Z04 is the Hollow |
| ...torch left in the Hollow -> ...torch left at the lean-to hollow | changed | Same rule |
| A cut prayer cord / cut clean, not frayed -> A frayed prayer cord / frayed at every knot | changed | Agrees with the Frayed Prayer Cord item |

## TermLore

| String | Status | Why |
|---|---|---|
| Cairn: answers to a Draw -> lights as you come near | changed | T-846: no cairn Draw |
| Ghoul: left standing after the rest has gone -> rises where the body fell | changed | Ghouls rise (T-846) |

## KeepsakeCatalog

| String | Status | Why |
|---|---|---|
| First Keepsake -> Bootlace: Wound tight around two fingers, as if to keep count. | changed | Real keepsake names |
| Second Keepsake -> Whistle: Bone, split at the lip. It still holds one thin note. | changed | Same |
| Third Keepsake -> Wooden horse: A child's horse, the paint worn off where it was held. | changed | Same |

## Gear names and descriptions (GearCatalog)

| String | Status | Why |
|---|---|---|
| Sword -> Road Sword; Bow -> Hunting Bow; Shield -> Plank Shield | changed | No Starter names or bare slot words |
| Helm -> Dented Kettle Helm; Cuirass -> Scaled Cuirass; Greaves -> Riveted Greaves | changed | Same |
| Gloves -> Split Leather Gloves; Boots -> Hobnail Boots; Amulet -> Bone Amulet; Ring -> Iron Band | changed | Same |
| Falchion, Shortsword, Dagger, Axe, Mace, Small Shield, Heater Shield | new | Chest weapons and shields |
| Filleting knife | kept | Moved into GearCatalog, name unchanged |
| Frayed Prayer Cord: Knotted for a prayer nobody finished. Steadies the breath. | new | Neck, MaxStamina +5 |
| Climber's Knot: A hitch that holds. A little more wind for the climb. | new | Neck, MaxStamina +3 (no stamina regen DerivedStat) |

## Interact prompts

| String | Status | Why |
|---|---|---|
| Take the spade | changed | Spade prompt criterion |
| Take the keepsake / Return the keepsake / Leave it -> row: Take it, Lay it back, Leave | changed | One prompt row per body with device glyphs |
| Open chest | kept | GearChest prompt reused by the eight chests |
| Look at the boot, Rest at the cairn, Read the waymark, Take/Leave/Kill the dog, boost prompts | kept | Already verbs, no place or reason wording |
