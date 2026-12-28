# Ch1 zone briefs: The Low Road

Status: current as of 2026-12-20 (D-211 to D-215, T-967). Scope and rules are in the 2026-12-20 amendment of `ch1-zones.md`; this file is the per-map brief.

Naming: a chapter is an Area (the maps in the World section); everything inside a chapter is a Zone. Zones Z01 to Z07 are the main zones and a subsection of a zone takes a letter (Z03a, Z07c). Zone codes are the ids the generator builds terrain from. D-211 to D-215 call the subsections A1 to A5 and the small areas by name: A1 = Z03a, A2 = Z04b, A3 = Z07 (a to c), A4 = Z04a, A5 = Z01a. The zone beats of Z01 to Z06 stay in `ch1-zones.md`.

## Map set

Ch1 is no longer one map. The surface map is drawn and read as seven zone maps plus two underground scenes. Every map is rendered by `unity-tools scene map --plan`: surface zones with `--zone ID`, underground scenes whole. Views are padded by 10 percent of their longer side; maps under about 700 m across zoom in on their own.

| Map | Scene | Brief |
|---|---|---|
| Ch1 whole | `ch1-low-road.scene.json` (map height 440, z origin 360, extended south for Z07) | overview |
| Z01 to Z06 | zone views of the same scene | `ch1-zones.md` plus the briefs below |
| Z07 Far Bank | zone view of the same scene | Z07 |
| Z03a Plague Cellar | `ch1-cellar.scene.json` (rooms C01 to C05) | Z03a |
| Z04b Drift Mine | `ch1-mine.scene.json` (rooms M01 to M06) | Z04b |

Rules for every optional zone: optional, so the critical path never needs it; a cue from the road, a cue at the entrance, then the payoff; no markers or glows (the guide dog reacts); under about 60 s each way; one twist; tells visible on approach; per-player rewards and light; enemy count scales by players present. Enemies sit where they make sense: boars in woods and on plateaus, spiders in caves and dark holes, ghouls where bodies would be. Every boss and mini-boss is a corrupted person and a kneeling Draw target (Restore or Absorb). Chapter 1 has three mini-bosses, one in each large optional area: the orderly (Z03a), the mine steward (Z04b) and the marsh walker (Z07c), plus the guide boss at Z05.

## Z03a Plague Cellar (reference level)

- Story: city policy. The quarantine, then the abandonment of the sick.
- Place: under the Z03 waystation. Entry by the collapsed yard floor or well-shaft ladder (`ladder-top`). Exit through a cracked cellar wall into the hollow-way, about 100 m downstream. Rest stone at the exit.
- Rooms: C01 shaft landing, C02 sick ward, C03 orderly's room, C04 cold store (rest, exit), C05 cell row (optional side room behind an illusory wall). The loop runs C01, C02, C03, C04 and out.
- Beats: nailed doors with dated nails (two); a rota board with names scratched out; a ward find; the orderly's ledger that stops mid-routine and one cut page; the cell row lore and the keepsake behind the illusory wall.
- Enemy: the orderly, a Shade ghoul, mini-boss in C03, kneel. The room is dark and a torch can be snuffed (`torch-orderly`). No other enemy.
- Twist: the orderly is still doing the rounds.
- Reward: ledger lore, cell keepsake (per player), rest.
- Sound and light: dripping, a far bell; one lamp at the shaft, one at the orderly; the rest is dark.
- Bar: this level must pass the polish bar before the mine and the others copy it.

## Z04b Drift Mine

- Story: who profited. Ore shipped while the town died.
- Place: on the Z04 to Z05 approach, before the arena (the arena stays clear). Entry at the adit mouth (`mine-entry`). The loop ends in the lift chamber, where a bar lifts a gate onto the Z04 rim path.
- Footprint: about 110 by 50 m, folded so it stays under the Z04 to Z05 approach only: entry at (876,143), lift gate at (840,118), 44 m apart. It never runs under the arena, the road or any other zone.
- Rooms: M01 adit mouth, M02 ore gallery (carts, quiet), M03 burial adit (optional, burial pits), M04 web gallery, M05 deep end (ledge climb, the steward), M06 lift chamber (rest, gate, exit).
- Beats: ore carts and a shipment tally that keeps counting after the burials start; the burial pits; a webbed doorway; a ledge climb with a ladder; the lift bar.
- Enemies: ghouls in the burial adit among the bodies (`E-M03-ghouls`); web spiders in the web gallery (`E-M04-spiders`). The ore gallery is quiet. Mini-boss at the deep end: the mine steward (`E-M05-steward`), a corrupted person who kept the shipment tally, kneel Draw target; the lift chamber is behind him.
- Twist: the tally lists the dead as shipped goods, and the steward still carries the book.
- Reward: a unique weapon variant in a chest (`mine-weapon`), a larger essence cache, rest.

## Z07 Far Bank

- Story: the war, then who was dumped. Three sites on map ground south of the Z02 river.
- Place: two crossings. The Z02 ford, and a plank bridge that can only be dropped from the far side, landing near the Z03 hollow-way. Rest at the ferryman's hut.
- Ferryman's hut: a window light visible from the road; a coin jar holding only city-minted coins.
- War camp: flags removed, a name chiselled off a stone, tally marks by two hands, field-hospital footing. One ghoul (`E-Z07-camp-ghoul`) where the wounded lay.
- Corpse-road marsh: plank walkway, cart ruts that lead in and not out, peat-preserved dead, a small Still leak. Mini-boss: the marsh walker (`E-Z07-marsh-walker`), a corrupted person that moves only in fog, kneel.
- Far-bank woods: a boar group (`E-Z07-woods-boars`).
- Twist: the ruts only go one way.
- Reward: marsh-walker Draw, lore at all three sites, per-player keepsake.

## Z07a, Z07b, Z07c Far bank subsections

Each is drawn as its own map (crop of the Z07 and surface scene).

- **Z07a Ferryman's Hut** (about (340,306)): a ruined hut open to the north, a window light visible from the Z02 road (`cue-ferry-light`), a coin jar of only city-minted coins, the rest stone, the jetty for the ford.
- **Z07b War Camp** (about (196,340)): flags removed, a name chiselled off a stone, tally marks by two hands, the field-hospital footing (14 by 9 m) and the war camp ghoul (`E-Z07-camp-ghoul`) among where the wounded lay.
- **Z07c Corpse-Road Marsh** (about (600,352)): own map. Plank walkway over black water, cart ruts that lead in and not out (`ruts-marsh`), peat-preserved dead beside the planks, a small Still leak, fog that thickens toward the centre. The marsh walker (`E-Z07-marsh-walker`, mini-boss) moves only in fog and kneels to Draw; the way out is the plank bridge drop (`bridge-drop`, about (701,270)) back towards Z03. Light: none but the player's torch and the fog glow; sound: water, creaking planks, no wind.

## Z04a Rim Fen and Bone Pit

- Story: what happened. The bone pit is the evidence; the seven stones in the hollow are the later proper burials.
- Place: the rim of the Z04 hollow, off the rim path. A fen edge leads to the pit.
- Beats: stacked remains in the pit; one hand that is unaged and is never touched, framed or lit; the fen's still water.
- Enemies: ghouls at the pit among the bodies. None in the fen.
- Reward: lore, essence cache.

## Z01a Pilgrim Camp

- Story: later pilgrims who came to fish and never left.
- Place: the windthrow hollow in Z01, a short walk off the road. Cue from the road: a thin smoke thread gone cold.
- Beats: bedrolls, a set pot, the creels; one body at the fire.
- Enemy: one sleeping ghoul that wakes if the body is looted, with a visible tell (a slow rasp, the hand closing).
- Reward: a per-player keepsake and a small cache.

## Small zones

Each has one odd specific detail or cut, and a rest only where the anchor above says so.

| Zone | Place | Detail | Content |
|---|---|---|---|
| Z01b Hollow-Way Ledge | about (143,193) (map: crop around the ledge and the hollow) | A ledge over the cut road with a view back to the river | Lore find, no enemy |
| Z01c Sheepfold | south of the road | A sheep tally that stops | A boar (`E-Z01-sheepfold`), a small cache |
| Z02a Cut-Bank Cave | about (478,228) | A cave in the river cut-bank, entered by a one-way drop | A spider pair (`E-Z02-cutbank`), cache |
| Z03b Roof Ledge | on the waystation roof | The scar view across the Low Road; a co-op boost to reach it | View, lore |
| Z06a Tor Chambers | the arch knoll | War remnants in two chambers | The passive-tree shard |

## Scenes

The scenes are generated by `tools/maps/mkch1.mjs` in the lumb repo (surface, with `mkch1-detours.mjs` and `mkch1-subzones.mjs`) and `tools/maps/mkch1-underground.mjs` (`ch1-cellar.scene.json`, `ch1-mine.scene.json`). Each script takes the path of the scene file to write, which is the copy that `ov doc get` checks out; `ov doc put` then saves it to the board. The surface scene's map is 440 m tall, extended south for Z07.

- The shipped copy in the game (`Ch1/ch1.scene.json`) is not updated by this change; the world validate check cannot find it on this machine.
- The area names above are working names until the author signs them off.
