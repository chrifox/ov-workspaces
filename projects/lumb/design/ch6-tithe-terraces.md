# Ch6: The Tithe and the Terraces

Status: current as of 2026-12-09

Target 2-3 h in two scenes, 1.72 km over seven northward terraces (D-067). Same hub, different approaches (Q5). The sun does not move here (frozen sun, the light-side stillness cue; D-062, D-097). Map: `maps/ch6-tithe-terraces.scene.json` (authoritative for shrine and encounter positions), route `r6`; overview ellipse c(790,205) rx215 ry98 rot6. Sits at +320 m, above the Ch3 rim, so the look-down on the arches works (D-065). 7 shrines spaced about 250 m (D-065 #8), 1 lookout (L-high-terrace, Z07), obelisk O6 in Z07 (D-082). S4 is the rejoin shrine where the four tithe routes meet. Shortcut S6 (forge) to S4: 260 m against 510 m. The old road from the south and east reaches the queue foot. Kvarstad is far north and off-map; only the glow and wall are seen.

Purpose: the goal becomes concrete and the first real cost. Kvarstad wall and glow are seen for the first time. The city keeps a keepsake and the memory tied to it.

People: the tithe clerk (Z03), the smith (Z06). Boss: the smith (duel). The still pilgrim from Ch2 appears in the queue. Owned verbs: social choice (the tithe) and a duel (the smith). The Counter-Pilgrim is in the queue, close to the front, older and quiet; he tells the truth about the road if spoken to (see ch2-climb.md).

The queue is sparse: a few scattered living pilgrims among stilled figures, no crowd (D-050). The living arrive by the surface road.

## Scene A: The Queue (about 0.9 km)

| Zone | Name | Shrine | Scenes |
|---|---|---|---|
| Z01 | The Queue Foot | S1 | Exit from Ch5. The queue winds uphill: a thin line of living pilgrims, most of its length stilled. |
| Z02 | The Stilled Line | S2 | Walk along the queue. Stilled figures include the Ch2 pilgrim. Lore from stilled and living pilgrims. The Counter-Pilgrim near the front. |
| Z03 | The Tithe Stalls | S3 | The tithe clerk. Pay, fight, speak or sneak. Each changes the encounter and what the city keeps. |
| Z04 | The Gate of Terraces | S4 | The four tithe routes rejoin in one hub entrance. |

## Scene B: The Terraces (about 0.9 km)

| Zone | Name | Shrine | Scenes |
|---|---|---|---|
| Z05 | The Lower Terrace | S5 | The outer settlement hub. Lines of the smith's reaction. Vendors and gear. The Ch2 settlement family, thinner, if the settlement was restored. Terrace water source is still to be written. |
| Z06 | The Forge | S6 before boss (shortcut to S4) | The smith, who speaks of the apprentice and explains the child. Duel offered, or forced when the apprentice was absorbed. The apprentice's hammer. |
| Z07 | The High Terrace | S7 (lookout L-high-terrace) | Look-down over the route and back at the arches from above. First sight of the wall and glow. The vista shows only the wall and glow; the full ring city is held for Ch7. |

Fauna and flora (tithe mastiff on a looped patrol, doves in a held loop, mules and dogs that never leave the queue; thyme, poppy, a few espaliered fruit trees): see `creatures.md`.

## Tithe row

Co-op: each player pays or keeps their own keepsake and memory and each is read separately. The route state follows whoever lands the decisive act. Attunement words are deed kinds, never buttons or labels.

| Option | Attunement | Effect | Callback |
|---|---|---|---|
| Pay | keep | Keepsake and memory taken, safe passage. | Kept memory seen in Ch7. |
| Fight | change | Guard fight; the city keeps something later. | Ch7 agent references the fight. |
| Speak | return | Tell the clerk the truth about the road. | Ch7 talk-down phase gets a line. |
| Sneak | skip | Nothing paid, nothing kept. | Ch7 has no memory to meet. |

Co-op story (D-139, `coop-story-plan-final.md` section 1): the gate takes one keepsake. Which keepsake is the likeliest is OPEN for the author.

## Smith

Person-boss in four states: apprentice restored, absorbed, never met, or split by two players. The smith reads at most 3 deeds: the apprentice, the Ch2 settlement harvest (the named family, thinner here), and the Ch4 toy. Lines are modular. He explains the child. The smith can be killed (D-047). The Draw at a kneeling person uses the same two verbs, Restore and Absorb, with Leave by walking away; Keep is a world deed at an object, never a button, and the reserved words are defined once in `attunement-rules.md` section 7 (D-139, D-143).

### The duel

A 1v1 he offers as a test, or forces if the apprentice was absorbed (D-062). Three phases. Built in the Area 1 smith fight and reused here; all values live in `SmithFightData` and are starting values tuned in playtest.

- One fixed slow walk speed (walk clip only, never run or jog); attacks at speed 1.0 in every phase; no speed scaling or enrage.
- Phase 1: Hammer Swing and Jumping Smash, alternating. Phase 2: adds Ground Pound as a follow-up to Jumping Smash (he turns to face the player first); Swing still available. Phase 3: opens with Roar and sparks, then the full set; sparks keep attacking.
- Sparks are killable (1 hit), chest-height, max 3 alive, cannot leave the arena or block a prompt, and despawn when the fight resolves.
- Clips (Attack Jump, Ground Pound, Consume, Power Burst, Walk) are in `Mesh2MotionAnimations.fbx`. Black corruption smoke at hands, arms and shoulders (reduced per restoration, off when resolved) and ground protrusions at impacts are built.

| Move | Windup | Active | Recovery | Damage | Notes |
|---|---|---|---|---|---|
| Hammer Swing | 0.9 | 0.2 | 1.1 | 12 | parryable |
| Jumping Smash | 1.0 + 0.6 air | 0.2 | 1.4 | 20 hammer / 12 fissure | landing point locked at launch; fissure radius 3m; dodge only |
| Ground Pound | 1.1 | 0.3 | 1.6 | 16 AOE | radius 6m; dodge only |
| Stalactite | 1.2 marker | - | - | 10 | 4-6 per pound, 1m radius, marker visible before fall |
| Roar | 1.0 | - | 1.0 | 0 | pushback ~6m, no damage |
| Spark shot | 0.8 | - | 2.0 | 3 + burn | burn 2/s for 4s, refreshes (no stack) |

Fairness: every damaging area has a ground marker for its full windup; no chaining without a recovery; min 1.5 s gap between moves; dodge roll i-frames beat AOE and stalactites (general creature rules: creatures.md section 1).

## Open

- How the duel ends under D-139 (the smith is a person; the Draw works only at a kneeling corrupted person). The Area 1 build had a restore window between phases (nothing attacks during it, sparks and stalactites clear when it opens, a lapsed window heals him 15%); whether Ch6 keeps this is undecided.
- Terrace water source (still to be written).
