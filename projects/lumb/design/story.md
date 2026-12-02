# Game 1: pilgrimage and chapters

Status: working draft. Builds on `concept.md` (premise, attunement, co-op) and `preproduction.md`. Where this file disagrees with the Episode 1 storyboard in `preproduction.md`, this file wins; the storyboard needs reworking to match.

## 1. Shape of game 1

- The player climbs a twisting pilgrim trail toward the Bastion. Ascending is the structure and the double meaning: the world is revealed in layers, and the pilgrim changes as they climb.
- Seven chapters, about 2-3 hours each on a first run, 15-20 hours for the story. Replay (builds from deeds, co-op, a drifting world, shortcuts) is where hundreds of hours come from, not length.
- Game 1 ends when the player reaches the Bastion and says "oh". It is the end of the game, not the end of the journey. The Bastion is not an obvious final destination.
- The player is a wanderer, never the ruler's replacement. The road must stay open for later games.

## 2. Space rules

- Each chapter is a twisting zone: a main path, loops, shortcuts, and one or two optional branches. Shortcuts inside a chapter connect its shrines. Later in the game a shortcut can also lead back to an earlier area, opening secrets and lore items that were out of reach the first time (D-050).
- Areas are visible from other areas. Something seen in one chapter is reached in a later one.
- Concept art follows one rule: scene shots are drawn in the balanced state, focusing on style and composition. Each chapter has at least one state study: the balanced concept plus a dark and a light version redrawn from it.
- Every zone exists in three states: dark, balanced, light. The balance drifts on its own to maintain order (the bargain) and reacts to deeds. This is why the concept art is triptychs.
- The world is lonely and sparse: mostly nature and empty land, a few people at a time, never crowds. The tithing queue is a thin line of living pilgrims; most of its length is stilled, preserved figures (D-050).
- No path splits the party. Co-op needs players together, so routes can run in parallel but must rejoin.
- The Bastion structure is not visible in chapters 1 to 5. Only a faint sky-glow on the horizon is, and a ridge hides the structure from the Ch3 trail. Pilgrims talk about it, but the player first sees it at the tithing queue in chapter 6 (D-050).
- Each chapter has a lookout where the player sees what they crossed and what their deeds did to it.

## 3. Chapters (working titles)

| # | Chapter | Space and mood | Person who carries it |
|---|---|---|---|
| 1 | The Low Road | Dusk, a few days into the journey. Low dark ground, thick forest along a river. The trail ends at sheer cliff edges. | The guide, who travels with the player and corrupts in real time (D-057). Boss. |
| 2 | The Climb | The trail snakes up the cliff face. Each switchback reveals more of the forest below. | |
| 3 | The Arches | Rocky overlooks, gorges and arches. The first light zone: awe first, dread second. Ends in a fall through into the aquifer. | The smith's apprentice. |
| 4 | The Aquifer | Flooded caves below. Parallel routes that rejoin, no split. | |
| 5 | The Escape | The cave climbs toward the tithing queue. Set pieces: a rising-water chase, a collapsing section, a view of the queue overhead. Must not be a corridor. | |
| 6 | The Tithe and the Terraces | The queue is a gauntlet: pay, sneak or fight through. Then the outer settlement, a hub where the smith lives. | The smith. |
| 7 | The Bastion | Small on purpose: the gate district only. One dense level, one last person to face, and a view beyond. | The ruler's agent. |

### Chapter notes (D-050)

- Route: the old pilgrim road crossed the Arches bridge. The arches are failing (soluble layer under the sandstone caprock), so the road was rerouted over safe ground, which is why the trail doubles back. The bridge is collapsed or barred.
- Ch3 fall (about 150 m), one-way and co-op safe, staged: collapsing arch, rubble slope, chute, short drop into water. Both players fall together.
- Ch5 rising water: the aquifer swells when the balance drifts toward dark change, tying the chase to the drift and to Ch4 deeds.
- Bosses: every chapter has a boss or mini-boss. Ch1, 3, 6 and 7 are people; Ch2, 4 and 5 are creature guardians. This replaces D-035.
- Pacing: the Ch3 turn lands at about 43%, so Ch4 and 5 keep small light-wrongness cues (stilled water pockets, repeating creatures).
- Geology: a soluble layer under the sandstone caprock. Dark is accelerated erosion and karst (arches failing); light is an arrested process, drawn as a stillness gradient (wind, cloud, sound, erosion, frozen sun) in the common.mjs key. Time of day: dusk, night, first light at Ch3, timeless caves, frozen noon Ch6-7. The soluble layer name and the Ch6 terrace water are still to be written.
- States: two authored variants per chapter plus a modelled overlay layer, not a lighting-only tint. Each state adds physical extrusions and props: mushrooms, crystal, rot, corruption, veins of light and dark, fog (D-050).
- Map fixes for map v2: re-measure Ch6 (~1.5 km) and Ch7 (~1.3 km) against the 2-3 h budget, add relief to Ch1, and raise Ch6 or lower Ch3 so p6 gets a usable look-down.

### The "oh"

Chosen direction, to be confirmed: the Bastion is a gate or lock, not the city. The road continues beyond it, so game 2 starts there. Rejected for now: the Bastion as a trap that holds pilgrims still, and the Bastion as the place where the bargain's cost is collected. Either can still be revealed beyond the gate.

### Scope note

The Bastion is the largest risk. Game 1 shows one district and a vista, not a full city. Everything beyond the vista is future work.

## 4. Power from light and dark

Neither lean is good or evil. Each changes how the player fights rather than adding a bigger number. Gear stays flat power.

| Lean | Deed type | Feel | Cost |
|---|---|---|---|
| Light (keeping) | keep | Firm and reliable: wider parry windows, committed attacks that cannot be interrupted, gear that does not wear, wounds that do not open. | Rigid: fewer ways to adapt, no mid-move changes, poor healing. |
| Dark (changing) | change | Fluid and growing: cancels, dashes, damage that builds across a fight, drain, flexible gear. | Unreliable: variance, hunger, your own form drifting. |
| Balance (returning) | return | Recovery and support: cleansing, sustain, help for a co-op partner. | None, but lower peaks. |

Zone matching: a lean is strongest in a matching zone and costs more in a mismatched one. Because the zone drifts, a pure build gets caught out when it flips. This is the "character in the zone" case in the concept art.

## 5. Waymark shrines (waypoints)

- Pilgrims made them themselves. Each pilgrim leaves something as a mark of their journey to the Bastion: a pile of stones, or small objects added to the pile. They are not lanterns and not built by the city.
- Resting at a shrine saves, restores the player and resets nearby enemies.
- The pile changes with the zone state so it can be read at a glance. Candidates, to be decided with art: balanced is dry and worn, light is fused and crystalline, dark is overgrown with black film.
- Optional, prototype only: each rest nudges the balance, so frequent resting speeds up the drift.
- Count: 4-6 per chapter, about 30-40 in total. Rules: one at each chapter start, one close before every boss, one at each major branch or shortcut. Shortcuts unlock from the far side of a shrine and connect back to earlier shrines.
- Death: gear is never lost. There is no currency drop. In co-op a partner can revive; if both die, both return to the last shrine.
- Shared shrines: lighting or reaching a shrine unlocks it for both players.
- Fast travel: not inside a chapter, except through unlocked shortcuts. Between chapters, a single "return to the road" option lets the player revisit earlier zones. Revisit after early development.

## 6. Choice ledger

Every deed the player can make is recorded. Each row has three parts: the options, the immediate effect on the zone, and who remembers it later.

Rules:
- Options are keep, change, return or skip. Skip is always valid, because speedrunners will walk past people.
- Every chapter has at least one deed, ideally several, including small actions, so the player drives the story. Ch2, 4, 5 and the adapted settlement (772,522) need rows; they are drafted separately (D-050).
- Co-op: each player's vote is recorded separately. NPCs can refer to both.
- No alignment meter and no respec of the lean. See D-047.

| Chapter | Choice | Options | Immediate | Callback |
|---|---|---|---|---|
| 1 | The guide, corrupted in real time | restore, kill, skip | Zone state around the lookout | Pilgrims further up speak of it; the lookout shows it |
| 3 | The smith's apprentice | restore, kill, skip | Zone state in the Arches | The smith in chapter 6 |
| 6 | The smith's reaction | four states: apprentice restored, apprentice killed, never met, the two players chose differently | Gear and quests offered | Written lines for all four states |
| 6 | The tithe | pay, sneak, fight, skip | Which route and what is owed | Pay is paid in stasis: a memory or ability the city holds. Pay=keep, fight=change, sneak=skip, truth or restore=return. The held thing is seen again in the Bastion in chapter 7 |
| 2, 4, 5 | To be drafted | | | |
| 4 or 5 | The adapted settlement (772,522) | restore, leave, skip | Zone state around it | To be drafted |

More rows are added as chapters get detailed. The smith can be killed or lost; this replaces the old "smith cannot be killed" rule that D-047 superseded.

## 7. Landmarks

A landmark is only promised if the player reaches it later. Each one must serve a purpose: orientation, a promise of a place, or a payoff. Candidates to be chosen with the concept art:

| Candidate | Seen from | Reached in | Purpose |
|---|---|---|---|
| The rocky arches | Chapter 1 | Chapter 3 | A promise the player can plan toward |
| The Bastion | Not visible early. First seen at the tithing queue in chapter 6 | Chapter 7 | Held back so that arriving lands as "oh". Pilgrims know of it but the player does not see it |
| Light shafts from the aquifer | Chapter 3 | Chapter 4 | Foreshadow the fall and the route below |
| The tithing queue | Chapter 4 or 5 | Chapter 6 | Show the goal before the player can enter it |

## 8. Open questions

- Confirm the "oh". The gate is the leading option.
- Chapters 2, 4 and 5 have creature guardians, still to design. The chapter 1 boss is the guide (D-057).
- What is the final fight in chapter 7 and who is the ruler's agent?
- Draft the Ch2, Ch4, Ch5 and adapted-settlement deeds and callbacks.
- Drift in-chapter: resting nudges the balance. Confirm after play (D-050).
- Final name for the Bastion and the game title.
- Concept art needs updating: the cairn, lantern post and guide's lantern trail assumed lanterns on the waymarks, and the guide concept art shows a warped figure met only at the end. Pilgrims now leave stones and objects, and the guide travels with the player (D-057).

## Maps

Generated by `node genmap.mjs` and `node genchap.mjs` in `design/maps/` from `world.mjs` and `ch1-low-road.scene.json` (made by `mkch1.mjs`). Copies for the Concept page are in `concept_art/`.

- `design/maps/world_map_v1.svg`: overview of all seven chapters (D-049). Its Chapter 1 shape predates the terrain-first redraw.
- `design/maps/world_map_v1_ch1.svg`: Chapter 1, The Low Road, from the redrawn scene.
