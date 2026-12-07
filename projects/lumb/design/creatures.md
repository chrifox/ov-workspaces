# Creatures, fauna and flora

Status: draft, 2026-12-02. Source: wildlife review round (botanist, zoologist, creature designer) and the designer's answers. Monsters are warped animals, plus Shade ghouls (warped, corrupted humanoids, dark state only); named bosses are people (concept.md 4.5). Builds on `story.md`.

## 1. Rules

- **Sparse and lonely.** Mostly nature and empty land. Spawns are fixed and hand-placed; a shrine rest resets them to the same places so repeat runs are learnable. No roaming packs, no respawn farming.
- **Encounter sizes.** About 10-14 encounters per chapter (Ch1 stays 8-9 enemies): roughly 60% lone, 30% pairs, 10% groups of 3-5, with at most one 3-5 group per chapter at a set piece. Dark and light elites are always lone. Never more than 3-4 attacking at once (D-058).
- **State is fixed by spawn.** A creature spawns dark, balanced or light for its zone state. A few dark elites mutate once mid-fight at a telegraphed threshold. Light creatures never change mid-fight.
- **State grammar.** Balanced creatures tire, heal and die and fight fair and even. Light creatures repeat: rigid, symmetrical, fixed patterns that test patience and rhythm. Dark creatures change: asymmetric, growing, swarming, adding a random beat that tests reaction.
- **Fairness (from boss-mechanics-rework.md).** Every creature has a readable windup with a full ground marker, a minimum gap between moves, no chaining without a recovery, and a sound cue. Dark telegraphs may change but never shorten below a fair minimum. Live adds are capped.
- **Co-op scaling.** A second player adds health and one extra enemy at most in groups of 3-5; lone and elite enemies do not gain adds.
- **Reuse.** One rig per archetype. Dark and light are material, blend-shape and attack-set variants, not new rigs. Mid-fight mutation is limited to the dark elites.
- **Wild game is ambient.** Deer, hares and ibex are clues and never hostile in balanced state. Warped versions (dark stag, light frozen hare) are enemies. Hunting balanced game gives no reward and is a small recorded deed.
- **No companions, no mounts, no crafting from animals, no skinning loot.**

## 2. Sound and absence (fair-play read)

Sound leads, visuals back it up.

| State | Sound | Crow | Birds |
|---|---|---|---|
| Balanced | natural birdsong and ambience | pecks, flies, caws | present |
| Dark | wet low murmur, many small sounds | more of them, wrong eyes | present but wrong |
| Light | one held tone, no decay | one perched, perfectly still, never leaves | frozen mid-flight |
| Kept place (Ch7) | silence | absent | one living animal is the "oh" |

Absence is a tell: no birds means stasis or die-off nearby.

## 3. The signature animal and the dog thread

- **The crow** is the witness and scavenger at every waymark shrine from Ch1 to Ch6. It is the at-a-glance state read. Scavengers ignore the unaged hand in Ch1 Z04 (fair-play seed).
- **The dog thread.** Ch1: the guide's dog follows her, is cast aside as she succumbs, and after a kill or restore the player can take, leave or kill it (D-077); the wild cur is a separate encounter. Later: the Counter-Pilgrim's dog (never fought, never a companion). Ch6: the tithe mastiff. Ch7: one living dog at the gate, the "oh" animal. Wolves stay separate lone ambushers in Ch2.

## 4. Roster (about 16 archetypes)

| # | Archetype | Chapter | Balanced | Dark | Light |
|---|---|---|---|---|---|
| 1 | Carrion crow | 1 | witness; a lone dive from range with a shriek tell | splits in two on a hit | fixed loop dive |
| 2 | Lone cur | 1 | lunge then retreat | adds a random fourth beat | strict 3-beat pattern |
| 3 | River lamprey | 1 | harmless eel in the river | swollen, many-eyed, lunges from the bank | still in clear water |
| 4 | Cliff goat | 2 | ibex, ambient | horns grow, charge arc widens | frozen mid-leap, repeating charge |
| 5 | Ledge wolf | 2 | lone ambusher dropping in the Chimney Stair | drop point shifts | repeats one fixed drop |
| 6 | Brood-chick | 2 | Herd-Mother adds, one hit each | merge into larger ones | rigid, tireless |
| 7 | Frozen hare | 3 | ambient | eroded dark twin that burrows | rigid hop pattern punishing impatience |
| 8 | Raptor (hawk) | 3 | ambient hunter | curves mid-dive | telegraphed fixed-line dive, loops |
| 9 | Cave eel | 4 | blind fish, ambient | lunges from the water edge (ties to wading) | still fish |
| 10 | Blind bat pair | 4 | roosting | swarming, erratic | frozen mid-flutter, staggered attack |
| 11 | Drift hound | 5 | flees the flood first | pursues during the chase, faster as water rises | n/a |
| 12 | Terrace rat and insect | 5-6 | ambient | rot-fed swarm | n/a |
| 13 | Tithe mastiff | 6 | guard dog on a looped patrol | feral and unpredictable | rigid patrol |
| 14 | Terrace dove | 6 | ambient | rot | held in a loop |
| 15 | Warden hound pair | 7 | n/a | n/a | paired, attacks in sequence, final rhythm test |
| 16 | Dark stag | 1-3 | deer, ambient | warped elite, lone, mutates once | frozen standing stag (light elite) |
| 17 | Shade ghoul | 1+ | n/a | a lone, tall, gaunt humanoid the dark has finished; lurks in shade and is drawn out by light and heat; telegraphed claw rake that leaves a wound darker than it should be | n/a (no balanced version; its light counterpart is a stilled figure) |

Ch1 enemies come from rows 1, 2, 3 and 16. Every row needs one telegraph sentence (tell animation, sound cue) before build.

### The Shade ghoul

- A Shade ghoul is a person the dark has finished. Tana, the Ch1 guide, becomes one if her corruption keeps running. The opening shows the end of that road: a Shade ghoul rakes her arm, the arm that hides her old marks.
- Light and heat draw Shade ghouls out of the shade. Dark is appetite, and it craves what can still change and end: warmth, fire and living bodies. Shrines are stone piles, not lanterns, so the pull comes from campfires, torches and bodies.
- Dark state only, no balanced version. Teal veins and orange bulbs over the existing black film; the orange glows faintly so it reads coming out of fog.
- Restoring a Shade ghoul returns a body and a keepsake, a return deed (mercy rule, story.md review decision 9).
- Open: whether a Tana left kneeling (skip) is later met as a Shade ghoul.

## 5. Per-chapter wildlife

| Ch | Balanced | Dark | Light |
|---|---|---|---|
| 1 Low Road | otter, heron, deer, crows on the dead, a lone wild boar (never a hostile dog) | swollen many-eyed river things | a deer standing mid-step, the clean spring |
| 2 Climb | ibex, choughs, swifts, lammergeier | goat packs with growing horns (the Herd-Mother brood) | a bird hanging on the thermals, looping hunters |
| 3 Arches | swallows, hawks, lizards, bats | burrowing eroding things | frozen swallows, a hare mid-leap, repeating raptors |
| 4 Aquifer | blind cave fish, bats, salamanders, rats | swarming eel masses | still fish, bats frozen mid-flutter |
| 5 Escape | bats and rats fleeing upward ahead of the flood | surge-fed things | n/a |
| 6 Terraces | bees, doves, mules or dogs, scavenger crows | seeping rot | doves in a held loop, mules and dogs that never leave the queue |
| 7 Gate | a few pale songbirds, one dog | n/a | everything stilled, the court silent |

Fair-play: in Ch5 the animals leave first. Nothing eats the dead in Ch1 Z04.

## 6. Flora

- **State language.** Dark: black film, soft smothering growth, vines that grab. Balanced: muted but seasonal (seed, litter, deadwood, new shoots) so mortality is visible. Light: icy, rigid, frost; a plant that never bends in wind marks light, a plant that moves without wind marks dark, balanced plants shed.
- **Ch1 forest is one dominant species: alder, with willow along the river.** It is the baseline players learn; later chapters use different species so each reads as new. Clean spring watercress (Z02) stays green (blessed-looking seed).
- **Healing is not a plant or a flask.** See Mend in `story.md` decisions.
- **Light puzzles (Ch3).** Stand still and frost plants become climbable "stills".
- **Do not include:** cheerful meadows, gathering or crafting loops, lush jungle, glowing mushrooms everywhere, evergreen forest that reads as Christmas, real-world sacred plants, unmarked poison, dense undergrowth everywhere (a handful of species per zone).

| Ch | Flora |
|---|---|
| 1 | alder, willow, bracken, sedge, watercress at the spring |
| 2 | wind-bent juniper, lichen, stonecrop on ledges, goat-grazed tussocks; dark settlement has black-vine canopies and pale fungus farms |
| 3 | scrub oak, thrift, heather; the light valley has white flowers that never bend and grass like glass |
| 4 | pale roots hanging from swallow holes, cave algae, blind fern at shaft light; black seep from the Ch1 restore |
| 5 | moss on cistern walls, drowned roots, tree roots through the crack, first sunlit weeds at the exit |
| 6 | dry-stone terrace weeds (thyme, poppy), a few espaliered fruit trees, a thin living verge |
| 7 | topiary, rose beds, orchard rows, all perfectly kept with nothing fallen (the "oh" is a garden with no leaf litter) |

## 7. Open

- Ch4 (0.84 km) and Ch5 (0.86 km) are short, so cap them at about 8-10 encounters each, not 10-14.

- Telegraph sentence and sound cue per roster row.
- Numbers: exact enemy count and placement per zone (done when each chapter map is built).
- Whether the Ch7 living flower or dog is a hint of the balanced ending.


## Wild boar (Ch1, added 2026-12-06)

Replaces the cur; dogs are never hostile (Scruff is the dog thread). A feral boar, not a Shade monster. Behaviour: roots or sleeps at a fixed spot, never wanders. Tell: snort, hoof scrape, then head-low freeze of at least 1.5 s. Verb: one straight charge that turns slowly (dodge, shield, lock-on; the bow reveals the swap). Placements: Z01 lone boar after W1 (drawn by the blood trail), Z02 two optional sleepers, Z03 patrol boar and a sounder of three guarding the yard. Plan: `ch1-plan.md`.
