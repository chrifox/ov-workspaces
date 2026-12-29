# Creatures, fauna and flora

Status: current as of 2026-12-09

Monsters are warped animals, plus Shade ghouls (warped, corrupted humanoids, dark state only). Named bosses are people (concept.md 4.5), except the creature guardians: the Herd-Mother (Ch2) and the Drowned Surge (Ch5) (D-050).

## 1. Rules

- **Sparse and lonely.** Mostly nature and empty land. Spawns are fixed and hand-placed; a shrine rest resets them to the same places so repeat runs are learnable. No roaming packs, no respawn farming.
- **Encounter sizes.** About 10-14 encounters per chapter, roughly 60% lone, 30% pairs, 10% groups of 3-5, with at most one 3-5 group per chapter at a set piece. Ch1 stays at 8-9 enemies (ch1-plan.md) and Ch4 and Ch5 cap at about 8-10. Dark and light elites are always lone. Never more than 3-4 attacking at once (D-058).
- **State is fixed by spawn.** A creature spawns dark, balanced or light for its zone state. A few dark elites mutate once mid-fight at a telegraphed threshold. Light creatures never change mid-fight.
- **State grammar.** Balanced creatures tire, heal and die and fight fair and even. Light creatures repeat: rigid, symmetrical, fixed patterns that test patience and rhythm. Dark creatures change: asymmetric, growing, swarming, adding a random beat that tests reaction.
- **Fairness.** Every creature has a readable windup with a full ground marker, a minimum gap between moves, no chaining without a recovery, and a sound cue. Dark telegraphs may change but never shorten below a fair minimum. Live adds are capped. The smith duel's numbers are in `ch6-tithe-terraces.md`.
- **Damage and wounds (T-806, M-035; wounds D-172).** The player has no health pool: every hostile hit does 25 to 40 (`EnemyHitMin`/`EnemyHitMax`) and lands as one wound at the part struck; three wounds down the player (`CombatTuning.BaseWoundLimit`, `combat.md` section 6). No regeneration: only cairn rest closes wounds. There is no player health bar; any wound darkens the screen edges with a breathing pulse, and each wound impairs its site.
- **Circling and tokens (T-813).** Enemies in range hold and orbit the player until `EnemyAttackSlot` grants a token (2 by default, group caps respected), then commit. Swings start at least `TokenSpacing` 1.2 s apart, and the token holder is exposed for the 1.0 s recovery after each swing; the token is then released. Tokens are also released on death, stagger, kneel and Downed. Ghouls barely orbit (0.4 m/s), boars orbit fast. Orbit headings are probed for walls, water, zone edges and missing ground, so enemies are not walked off the surface. Tuning: `EnemyOrbit.For`, `EnemyTuning`.
- **Co-op scaling.** A second player adds health and one extra enemy at most in groups of 3-5; lone and elite enemies do not gain adds.
- **Reuse.** One rig per archetype. Dark and light are material, blend-shape and attack-set variants, not new rigs. Mid-fight mutation is limited to the dark elites.
- **Wild game is ambient.** Deer, hares and ibex are clues and never hostile in balanced state. Warped versions (light frozen hare) are enemies; the Ch1 dark stag is cut. Hunting balanced game gives no reward and is a small recorded deed.
- **No companions, no mounts, no crafting from animals, no skinning loot.**
- **No hostile dogs.** Dogs are never hostile (D-107).
- **Eyes.** Every hostile creature has glowing eyes, readable in fog and dark (colour per archetype, at most about 12 glowing eyes in view, no real lights). Scruff's eyes glow warm amber in the dark, so friend or foe reads from behaviour and never from a growl.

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

- **Scruff as Ch1 guide (D-165, T-807).** Opening (author 2026-12-16): he waits unseen behind the alder or willow nearest the point 15 m up the path (14 to 30 m from the player), barks twice from there 2 s after the player is on their feet, and 2.5 s later comes out with amber eyes and moves to lead; tail low, head turned away; trots about 5 m ahead on a short leash and never loses sight of the player (he runs to catch up past 8 m and returns if the player falls behind). When the player stops he stops and faces the road ahead, waiting without barking, so the player is invited and never forced. He never barks on a timer: he barks once when the player is 9 m or more off his path, again only after 10 s, at most 3 times per stray, and the count resets only once the player is back within 5 m of the path. While the player strays he stays 3.5 m from them on the side of the path, so he always stands the way he wants them to go. He never lunges and is never targetable or hostile. He lies at the cairn 1 ring edge facing the road, then guides with freedom to explore. Tana does not escort; after Restore a player can take him, after Absorb he stays by her coat, after Leave he stays with her. Arrivals (2026-12-17): at each destination he stops and performs a mood gesture, play bow for sad, sit for neutral, jump for excited; sad whines and the others bark. The cairn is neutral (sit, bark) and the hollow camp with the torch and letter is sad (bow, whine). He never teleports while a player can see him, only walks or runs; he may snap back to the guide only out of sight. His first growl plays after the intro cards and the 1.5 s wake black. Resting at any cairn opens the journal tab.
- **The crow** is the witness and scavenger at every waymark shrine from Ch1 to Ch6. It is the at-a-glance state read. Scavengers ignore the unaged hand in Ch1 Z04 (fair-play seed).
- **The dog thread.** Ch1: Scruff, Tana's dog, guides the players (D-165), is never targetable and is only ever friendly (`coop-story-plan-final.md` section 4). After the Tana fight a player can take him only if she was Restored (D-077 as amended 2026-12-09: no kill option; after Absorb he is scared and cannot be taken; after Leave he stays with her); a taken dog follows through the Ch1 demo with the same wander and max-distance behaviour, no combat or damage. Ch4: the Counter-Pilgrim's dog, seen once (never fought, never a companion). Ch6: the tithe mastiff. Ch7: one living dog at the gate, the "oh" animal. Wolves stay separate lone ambushers in Ch2.

## 4. Roster (about 18 archetypes)

| # | Archetype | Chapter | Balanced | Dark | Light |
|---|---|---|---|---|---|
| 1 | Carrion crow | 1 | witness; a lone dive from range with a shriek tell (the crow dive is cut, T-645) | splits in two on a hit | fixed loop dive |
| 2 | Wild boar | 1 | feral boar, not a Shade monster; see below | n/a | n/a |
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
| 17 | Shade ghoul | 1+ | n/a | a lone, tall, gaunt humanoid the dark has finished; lurks in shade and is drawn out by light and heat; telegraphed claw rake that leaves a wound darker than it should be | n/a (no balanced version; its light counterpart is a stilled figure) |
| 18 | Spider | 1, 4 | n/a | ambusher that stalks to the player's back and pounces; rarely attacks head on | n/a |

Ch1's mandatory enemies are Shade ghouls, wild boars, and spiders (ch1-plan.md; the Z06 dark stag was cut in T-901). Every row needs one telegraph sentence (tell animation, sound cue) before build.

### The spider

- Already built for the Aquifer (`MobType.Spider`, `SpiderVariant`, the stealth-radius ambush and `Pounce`); Ch1 reuses that archetype and its rig.
- A lone stalker, never a pack. It tries to get behind the player before it attacks and rarely attacks head on: it jumps the player or catches them unawares. Once spotted it keeps circling and never retreats mid-fight; any chase is dropped only when the player is over 40 m away and still moving off.
- Tell: a faint drip and skitter about 3 m behind the player, then a windup of at least 0.8 s before the jump (the 0.45 s `AmbushWindup` rises to this fair minimum in Ch1).
- Eyes: a cluster of small glowing eyes, colour distinct from the ghoul's and Scruff's.
- Dark state only in Ch1; no balanced or light version. Placement reuses the Ch1 encounter groups (T-816).
- **Circling (T-813).** `OrbitKind.Spider`: it orbits at about 5 m with a bias toward the player's back and only claims an attack token once it is behind the player (angle from the player's facing of 60 degrees or more) or after 8 s of stalking (`SpiderPatience`), so head-on attacks are rare. It never backs off when the player faces it: it keeps circling toward the player's back, so its patience keeps counting. Ch1 pounce windup is `Ch1AmbushWindup` 0.8 s; the Aquifer keeps 0.45 s.
- **Fear of fire (T-926).** A spider within `SpiderFearRange` (6 m) of a wielded, lit torch enters the existing Flee state for `SpiderFearTime` (2.5 s). While the player swings the torch the range is `SpiderFearSwingRange` (9 m) and a swing start flees for the full `FleeTime`. It re-checks every frame, so a raised torch keeps it away and it starts no attack while afraid; a strike already in Windup, Attack or Recover finishes. Unlit or sheathed torches do nothing. Only spiders are afraid (ghouls are drawn to light). Logic: `SpiderFear`, `EnemyController.Fear.cs`.
- **Sounds.** The screech (`Cue.SpiderScreech`, `spider_screech`) means fear only: once per scare per group. A scare ends when no spider in the group has been afraid of a torch or fleeing for `SpiderScareEndTime` (3 s), and a new screech also needs `SpiderScreechCooldown` (12 s) since the last one. Noticing the player plays a separate, quieter click (`Cue.SpiderAlert`, `spider_alert`), once per group per `SpiderAlertCooldown` (10 s). A spider with no group counts as its own. Spider sounds are always positional, at full volume to 5 m and about a fifth at 25 m. No other creature uses the spider screech or alert.

### The river lamprey (Ch1, T-1166)

- Chapter 1 starts corrupted by darkness, so the river lampreys are hostile from the start of a new game and stay hostile until the restored valley has been shown (also after a reload) (D-251, T-1217). Every other outcome keeps them hostile.
- Hostile: it engages a living player within 3 m who is in the water or within 1.5 m of its edge (and no more than 1 m above it). Windup 0.55 s with the head at the surface, aim locking 0.15 s before the strike, then a lunge and a slide back under. A parry or stagger drops it under. At most 2 lampreys attack at once, within the global cap; they hit only players. Killing one awards essence like other enemies.
- Harmless (restored valley): it lies just under the surface, drifts within about 1.5 m of its spot at 0.35 m/s, and swims away from a player within 3 m at 2 m/s. It never attacks. Killing it awards nothing.
- The root stays on river water within 10 m of its spot (0.8 m from the bank while drifting, 0.1 m while attacking); it rises above the surface only during a lunge. It never blocks or pushes a player.
- Melee, arrows and lock-on work on it; the head is its own hit part. It returns after a rest.

### The wild boar (Ch1)

Replaces the cur. A feral boar, not a Shade monster. **Family (T-813):** a group is male, female and young by spawn index (0 male, 1 female, 2 and up young; every pack of 3 or more has at least one young, the seed picks how many) inside its guard territory (`GuardPoint` and `GuardRadius`). Adults (`OrbitKind.Boar`) take attack tokens and orbit fast at charge range (`BoarOrbitSpeed`); young (`OrbitKind.Young`) never take tokens and keep about 2.5 m behind the nearest adult, away from the player. Boars chase at `BoarChaseSpeed`, faster than the player's sprint (5.5), and charge at 10. Hit volume: the whole head, a capsule from the skull to past the snout (`BoarHitShape.HeadShape`), so any head contact lands; male tusks extend the reach (0.14 of body length against 0.05 for females). Behaviour: roots or sleeps at a fixed spot, never wanders. Tell: snort, hoof scrape, then head-low freeze of at least 1.5 s. Verb: one straight charge that turns slowly (dodge, shield, lock-on; the bow reveals the swap). Placements: Z01 lone boar after W1 (drawn by the blood trail), Z02 two optional sleepers, Z03 patrol boar and a sounder of three guarding the yard. Plan: `ch1-plan.md`.

### The Shade ghoul

- A Shade ghoul is a person the dark has finished. Tana, the Ch1 boss, is found as one is becoming.
- Light and heat draw Shade ghouls out of the shade. Dark is appetite, and it craves what can still change and end: warmth, fire and living bodies. Shrines are stone piles, not lanterns, so the pull comes from campfires, torches and bodies. A lit cairn repels ghouls; a torch is plain warm fire that draws them (D-139).
- Dark state only, no balanced version. Teal veins and orange bulbs over the existing black film; the orange glows faintly so it reads coming out of fog.
- Ordinary ghouls kneel when downed and are ended by a Draw (Rise again, below). The Ch1 story Draw targets are the Z05 boss and the three mini-bosses (the cellar orderly, the mine steward, the marsh walker), each a corrupted person (D-213); rules in `coop-story-plan-final.md` section 6.
- **Rise again (D-165, T-810).** A killed ghoul is Downed, not Dead: it kneels as a Draw target, and Restore or Absorb with any weapon ends it for good (T-1099, replaces the spade rule of D-183 and D-165). Left alone it rises after 12 s at 50% health with a stir tell (eye flicker, 3 s); the timer waits while a player is drawing. The Draw gives no scar, no pip and weight 0 on the Corruption bar, and essence is paid the first time only. The spade is a plain weapon, a unique Mainhand weapon found in a half-dug grave 15 to 25 m off the road beside cairn 1, hinted by Scruff and a cut-mark stone at the grave's head (inspect line: "Gravedigger's spade. Edge worn bright."); the spade stands in its own dirt mound beside the grave and can only be taken once the grave slab is pushed open (T-915), and the journal note "The gravedigger's mark" (find-spade-grave) inside teaches the kneel and Draw; the grave ghoul is the lesson and any weapon completes it. It replaces the T-741 unkillable ghoul plan. Constants: `EnemyTuning.GhoulRise*`, `GhoulStirTell`.
- Settled (author 2026-12-26): a Tana left behind dies, so she is not met later.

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

Fair-play: in Ch5 the animals leave first. Nothing eats the dead in Ch1 Z04. Ch2 Z02 has lone and paired encounters, not packs.

## 6. Flora

- **State language.** Dark: black film, soft smothering growth, vines that grab. Balanced: muted but seasonal (seed, litter, deadwood, new shoots) so mortality is visible. Light: icy, rigid, frost; a plant that never bends in wind marks light, a plant that moves without wind marks dark, balanced plants shed.
- **Ch1 forest is one dominant species: alder, with willow along the river.** It is the baseline players learn; later chapters use different species so each reads as new. The Z02 spring's watercress stays green (a leak of the Still, D-121).
- **Healing is not a plant or a flask.** See Mend in `attunement-rules.md` section 6a. Herbs: `herbs.md`.
- **Light puzzles (Ch3).** Stand still and frost plants become climbable "stills".
- **Do not include:** cheerful meadows, gathering or crafting loops, lush jungle, glowing mushrooms everywhere, evergreen forest that reads as Christmas, real-world sacred plants, unmarked poison, dense undergrowth everywhere (a handful of species per zone, the rule D-137 cites as creatures.md section 6; ground cover in Z03-Z06 is 2-3 species at 30-40% of Z01/Z02 density, D-137).

| Ch | Flora |
|---|---|
| 1 | alder, willow, bracken, sedge, watercress at the spring; early-autumn scenery that cannot be picked: bilberry on spruce and pine floor, funnel chanterelle on mossy conifer floor (at most 12 per zone), fly agaric rarely (at most 6 in the chapter) and only under birch and pine |
| 2 | wind-bent juniper, lichen, stonecrop on ledges, goat-grazed tussocks; dark settlement has black-vine canopies and pale fungus farms |
| 3 | scrub oak, thrift, heather; the light valley has white flowers that never bend and grass like glass |
| 4 | pale roots hanging from swallow holes, cave algae, blind fern at shaft light; black seep from the Ch1 restore |
| 5 | moss on cistern walls, drowned roots, tree roots through the crack, first sunlit weeds at the exit |
| 6 | dry-stone terrace weeds (thyme, poppy), a few espaliered fruit trees, a thin living verge |
| 7 | topiary, rose beds, orchard rows, all perfectly kept with nothing fallen (the "oh" is a garden with no leaf litter) |

## 7. Open

- Telegraph sentence and sound cue per roster row.
- Numbers: exact enemy count and placement per zone (done when each chapter map is built).
- Whether the Ch7 living flower or dog is a hint of the balanced ending.
- Co-op: which player gets Scruff after Restore (the plan does not say; each player decides independently).
