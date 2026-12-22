# Art requirements

Status: current as of 2026-12-09

Concept art, storyboard, main menu scene and shared look requirements. The briefs that go to the artist live in `concept_art/board.json` (one scene per zone for Ch2 to Ch7, a Chapter card per chapter, `cast-late` under Characters with 26 character and creature sheets, `npc-gear` under Objects with 8 prop sheets); this file is the plan behind them. State studies for the low road, waystation, settlement, turn and Tana live in board.json scenes `states_*`; the road, waystation and Tana ones are still draft or needed. Existing art counts are from `concept_art/` (Ch1 is well covered; Ch2 to Ch7 are thin).

## 1. Rules for all art

Board rules (`concept_art/board.json`): scene shots are balanced state unless a brief says otherwise; every zone gets a dark and a light redraw from the approved balanced image; no lanterns, no crosses (D-057); one world, three states (silhouettes stay, colour and overlay props change); lonely and sparse. Sound is the lead fair-play read (D-066), so every state study also needs a sound note in its brief. Light is ice, never crystal (D-090).

Shared direction: heavy, weathered, serious. Lighting does the work. Wonder is rare and must cost something. Light and dark are both beautiful and both wrong. Never draw dark as simply evil or light as simply holy.

Shared technical requirements: 4K minimum with a 10 percent bleed margin for ultrawide, layered PSD (16-bit) plus a flattened PNG, separate groups for foreground, midground, background and atmosphere. Attach existing concept art for continuity. No real-world brand or game imagery as reference in a brief; use mood words and material descriptions.

Pilgrims are told apart by silhouette plus one accent colour, never a face (see section 4, Pilgrims).

## 2. Priority order

1. **P1 Unblocks chapter builds:** key zone art per chapter (balanced), Counter-Pilgrim, Herd-Mother, ferryman, Drowned Surge, Keeper, child's toy.
2. **P2 Fair-play and payoff:** the Ch1 look-back states (Ch2 first switchback), Ch3 turn, Ch7 complicity shot, fair-play seeds, crow and dog thread.
3. **P3 State studies:** dark and light redraws for every P1 zone.
4. **P4 Support:** creatures roster sheets, flora sheets, props, UI, maps.

## 3. Per-chapter requirements

Existing = images already in `concept_art/`. "Need" = new or redrawn. Each zone listed needs a balanced key image, then dark and light redraws (P3), unless noted.

### Ch1 The Low Road (existing: guide 18, shrine 5, waystation 2, hollow 2, arch knoll 2, road start, road, riverbend)
Need (from STORY.md section 9): the boss Tana (woman, mid-to-late 30s) travelling at three corruption stages, fight at the cliff foot, restored (Restore), ended (Absorb), left kneeling (Leave). Tana wears only the cloak that is part of her model (its hanging cape sways on spring bones); she gets no stand-in cloak piece. Waystation balanced reference. Fair-play seeds: clean spring (Z02, with watercress), unaged hand (Z04) with crows ignoring it. Scruff (Tana's dog, the Ch1 guide; pale cream, never recoloured, existing dog model per D-141) sheet. Alder baseline forest key image. The new Ch1 briefs (boar, cliff scar, torches, bloom gate, props, arena, keepsakes, Elias and Alma and the rest) are in section 5.

### Ch2 The Climb (existing: cliff 4, settlement 1)
Need:
- Z01 first-switchback lookout in every Ch1 look-back state (Restore, Absorb, mixed, Leave; plan beat 29; the earlier brief named dark, restored, kneeling figure) as the Ch1 deed payoff. Existing `climb_cliff_004` is one state only.
- Z02 lower switchbacks; Z03 ledge settlement (balanced and the thin-family restored state); Z04 Chimney Stair (drop ambush); Z05 resting shrine lookout with the very still pilgrim; Z06 the nest and Herd-Mother arena.
- The elder; the Counter-Pilgrim (first appearance); the child's lullaby or lintel carving without a name (the child stays unnamed, D-145).
- Creatures: cliff goat, ledge wolf, brood-chick, Herd-Mother (boss sheet, three phases).

### Ch3 The Arches (existing: area 1, overlooks 1, gorge 2, turn 2, apprentice 3, fall 3)
Need:
- Z01 rim road; Z02 barred bridge; Z03 safe-ground loop; Z04 still valley (balanced is the wonder moment, light is its own key state); Z05 apprentice redraw (leather apron, stilled, hanging dust, frozen birds; STORY.md item 5); Z06 failing arch and the staged three-drop fall (storyboard).
- Counter-Pilgrim, older. Frozen hare, hawk, frozen swallows. Frost plants and the 'stand still' puzzle read.
- Mercy ending image for the apprentice.

### Ch4 The Aquifer (existing: aquifer 1)
Need: all six zones are new: landing pool; braided galleries (high, wet, low); ferryman's crossing (the stilled ferryman, the child's toy on the far bank); drowned cathedral with shaft light; sump gate; upwelling. Dark seep where the Ch1 black surfaces. Cave eel and blind bat pair. The ferryman sheet.

### Ch5 The Escape (existing: escape 1)
Need: collapse hall; fault stairs (two parallel stairs and a rift bridge); the crack with the queue and the surface road overhead (lookout); cistern climb; the Drowned Surge (boss sheet, chase phases); daylight mouth at the queue foot. The animals-leave-first beat.

### Ch6 The Tithe and the Terraces (existing: tithe 3)
Need: queue foot; the stilled line (sparse living among stilled, including the Ch2 pilgrim); tithe stalls and the clerk (four routes: pay, fight, speak, sneak); lower terrace hub; the forge and the smith (duel); high terrace vista (wall and glow only). Terrace water source. The Counter-Pilgrim near the front. Tithe mastiff, doves, mules. The apprentice's hammer.

### Ch7 Kvarstad Gate (existing: bastion 4, gate 2)
Need: gate court; keepsake hall (the kept memory); the Keeper's stair and the Keeper (person-boss with talk-down); the arch and the 'oh' complicity shot (citizens mirror the player's deeds and attunement); warden hound pair; the single living dog; kept garden with no leaf litter. Gate banners redrawn without crosses. Ring diagram relabelled (no 'City of Ascent'). Kvarstad is far north and off-map: key art must show distance, not proximity.

## 4. Cross-cutting requirements

| Area | Need |
|---|---|
| Characters | Counter-Pilgrim (older at each appearance; Ansel, Tana's first pilgrim, per D-139), elder, smith, apprentice, ferryman, tithe clerk, the Keeper, the ruler and child (hold) |
| Creatures | Roster sheets for the 16 archetypes in creatures.md, each in balanced, dark and light; boss sheets for the Herd-Mother and the Drowned Surge |
| Animals | The crow in the three states plus absent; the dog thread (Scruff in Ch1, the Counter-Pilgrim's dog, mastiff, living dog) |
| Flora | Alder baseline plus the per-chapter list in creatures.md (state variants) |
| Props | Shrine family per chapter (S1 to S6 in all states), keepsakes (bone tally, guide's staff, apprentice's hammer, the child's toy), lookouts, shortcut gates, tithe table |
| Pilgrim | Elias and Alma: attunement stage updates (stages in the brief below) and Mend scars (the wound moved onto the body); the Draw marks on the drawing arm (scar, cap 2; vein segment per Absorb) |
| UI | Mend (no charges, partner prompt, scar), the Draw prompts (Restore Y hold, Absorb X, pip, scar), attunement stages, shrine rest, deed-less HUD |
| Maps | Per-chapter map SVG and scene.json for Ch2 to Ch7 (same pipeline as Ch1); overview map v2 with Kvarstad off-map, the surface road and the elevation profile |
| Key art | Kvarstad from afar (far north, glow only; existing: tithe-z07 'City from afar' approved, bastion 4, the ring diagram approved) and the full ring city (Ch7 'oh'; the Ch6 vista shows only wall and glow, D-064 #5); the hero road image (brief A below); main menu background (section 6) |
| Menu vignette (Ch1) | 3D set and backdrop plate, section 6 |

Pilgrims (D-139, plan `coop-story-plan-final.md` sections 2 and 10): fixed Elias (male rig) and Alma (female rig), silent, existing rigs, no creator, no MetaHuman, no close-up faces.

| | Elias | Alma |
|---|---|---|
| Accent (3 surfaces) | rust-orange sash, wraps, strap | deeper blue-teal ~2F6F8F (NOT cairn teal 7FD6C8) |
| Silhouette | bedroll, round shoulders, wide stance | short hooded mantle, narrower |
| Stick | belt hook, left hip | neck cord |
| Draw arm | right | left |

Marks are tint, decal, prop, material state or particle on existing models; no new bodies. Vein: dark thread from the palm, one segment per Absorb, never cleared, neutral black-blue (not accent). Scar: one pale raised line (cap 2), cleared at a rest or by a Restore. Restore leaves no mark. Two players who chose differently look different at 40 m. Fixed Elias and Alma models, concept art and unity-tools updates are tracked in the asset ticket and the character-docs ticket (D-141).

## 5. Ch1 concept briefs (T-660)

Ticket T-660 (human). Rules: balanced state unless stated; grimdark but readable; no lanterns; no new Tripo/CGTrader/nano banana assets until terms are saved (T-631). Silhouette first: each must read at a glance from the third-person camera at 10 m.

| # | Brief | What it must show | Notes |
|---|---|---|---|
| 1 | Wild boar (hostile animal) | Heavy, hunched, scarred, sparse bristle; tusks worn; a dull Shade tint in the eyes only; reads as a feral beast, NOT a monster. Poses: rooting, head-low freeze (the tell), mid-charge, asleep on its side | Replaces the cur. No dog shapes anywhere hostile (Scruff is friendly). Needs mesh, rig, clips: idle, walk, charge, sleep, hit, death (T-658) |
| 2 | Cliff scar | A black vein running down the rock face to the boss arena; thin and distant from Z03, thick and branching at Z05; matte, wet-looking, no glow | Seen from the road, so it must work as a far landmark. Same material language as the boss growth patches |
| 3 | Torches | Three different makes of snuffed torch: Z01 hollow (cheap pitch rag, thumb-snuffed), Z03 keeper (iron cresset), Z05 arena edge (still lit, plain). Cold wick, snuffed with a thumb, not the wind. Tana's torch is plain warm fire (D-139) | Nobody says who lit them. No lantern shapes |
| 4 | Bloom gate | A knot of black growth across the main road in Z02 at marker `bloom-gate-z02` (about (310,230)), as wide as the road plus 1.5 m of shoulder each side so it cannot be walked round; one small glowing bloom in it that pulses while closed and reads as the weak point; open state with the knot withered (spikes shrink over 2.5 s, then the wall is removed) | Readable from 15 m for the bow. Bloom colour distinct from Light/Shade attunement colours |
| 5 | Road glimpses | Overturned cart, one boot with the lace still tied, a torn banner at the road side; each readable in a 1 s glance during the sprint | No bodies. Props sit at the road edge, never on the sprint line |
| 6 | Scruff's hollow | A lean-to 20 m off the road; roof holding, a different-make snuffed torch lying flat by a cold campfire, a pack with a letter ("Left at first light."); the torch (a bag item that equips as the normal torch) and the letter (under the lean-to, "Rolled tight and kept dry.") and the starter bow (lying flat beside the lean-to) are lootable with the loot glow; on the mat the letter lies flat on top, the torch lies parallel to the mat edge nearest the mat, then the bow parallel beyond it with its string side facing the torch, and a bundle of 6 arrows beyond the bow is part of the bow pickup (taking the bow adds no arrows: the quiver already holds the 12 starting arrows); everything rests on the ground (lowest point touching, no floating). A filleting knife (Mainhand dagger, bag item, "Filleting knife") lies on the ground beside the fishing basket at the start; every lootable shows the loot glow and the prompt names the item granted, the lean-to and its pack are scenery with no prompt; a ledge above for the co-op boost | Calm, no blood. The letter is paper with a folded edge. No Bone Button here (single source: the restored ghoul, see 14) |
| 7 | Keepsakes | The Z04 trio (bootlace, whistle, wooden horse), the Z02 bone tally ("Bone tally. Not yours."), the Bone Button (see 14). Each a small close-up inspect prop | Stat-less. Per-player copies, same look |
| 8 | Waymark stones | The carved face (name, arrows, metres, "Keep to the road.") and a rougher scratched line below | Scratch is a different tool and depth from the carving |
| 9 | Boss arena at the cliff foot | About 26 m ring, two low rock pillars for cover, the scar reaching down into it, S5 shrine 30 m back; growth patches per phase (balanced, dark states) | Camera must not clip the cliff. Ground marks for Tendrils and Pulse must read at a glance |
| 10 | Tana corruption stages | Stage 1 a hand, 2 a shoulder, 3 her eyes; boss transform state with black arm and eyes; the kneel pose (Kneeling_Tired, D-141) | Material swaps only. Her wrapped arm hides old marks: seven dark rings under the left wraps, one per earlier trip (the wrap tears at S1). Zone progression: Z01 raked left arm, Z02 hand shakes, Z03 left hand curls, Z04 neck veins, Z05 shadow lags, then boss transform (plan section 4) |
| 11 | Z02 kneeling pilgrim and Z04 bodies | Z02: a pilgrim kneeling on the road with dark in his veins (not a Draw target; sit, take the bone tally, or leave). Z04: three bodies with keepsakes at the ring; the unaged hand reads peaceful, never lit or highlighted | Fair-play seed: the hand must not draw the eye or look wrong |
| 12 | Bow item | Stave and string new, the rest old; a quiver slung but never shown as a counter | Held model and back-slot model; Tana's line "String's new. The rest isn't." fits it |
| 13 | Elias and Alma | Silhouette readable from behind at 40 m by accent colour plus moon-blue rim: Elias a bedroll bar across the back, round shoulders, wide stance, rust-orange sash, wraps and strap; Alma a short hooded mantle, narrower, blue-teal ~2F6F8F as dull cloth (never emissive, never cairn teal 7FD6C8). Stick, Draw arm and the full art list in `characters.md`; front, side and back (no 3/4) and a 40 m strip per pilgrim | Clothed concepts: posture only, no face close-ups. Both are blond Nordic with braids, Elias bearded, 180 cm and 175 cm; the naked-base head and body references are in the board group Base models. Restore pose: low, hand open. Absorb pose: hand closes, rock back one step. The pilgrim who does not Draw turns and lowers the head |
| 14 | Bone Button and the ghoul coat | One coat with its lowest button missing and a loose thread, in two places: the Z01 ghoul (the gap, a closed fist), then the end state. Restore: the ghoul wakes as himself for one breath, looks at Tana, sits against the cairn (Sit_Ground_Idle) with the button in his open palm; item "Bone Button", "Off a coat. Not yours." Absorb: black residue and a crumbling empty coat over about 6 s, fist stays closed, no button | One item id, one source (the restored ghoul); Bone Button sewn on twice. Not on the lintel, not in the hollow |
| 15 | Tally stick | Alder rod, BLEKLUND branded (D-145); inspect view (2 s) shows one deep crossed notch (year 100, "due") and about 50 shallower notches in another hand; item text "Half a tally. The city keeps the other." Elias: belt hook, left hip; Alma: neck cord | Origin is shown by this object, never narrated. Each pilgrim wears their stick; grain matches in co-op |
| 16 | Ghoul coat variants | The same coat in three states: (a) kneeling, lowest button missing, loose thread, closed fist; (b) restored, the hand open with the Bone Button in the palm, seated against the cairn; (c) absorbed, black residue and an empty coat crumbling over about 6 s, fist closed, no button. | One coat, one button source. Restored and absorbed are pre-posed static props, no AI. Stays inside the spoiler guard: no light-as-holy cues |

Not briefed on purpose: crows (cut), cur (removed), risen shades (cut).

## 6. Main menu

### 6.1 Intent and rules

Quiet dread with one wrong, beautiful thing, not generic grimdark. The first screen shows a lone pilgrim stopped at a waymark that is still alive. Lonely wonder, mythic and dreamlike but grounded. Light and shade are neither good nor evil; the cairn glow is pale teal-white, never warm gold. Do not paint the dark as menacing or the light as holy. Semi-realistic stylised materials, not photoreal. No lanterns, no dying-light imagery. No light imbalance is shown (it is the later surprise). Warm is used once: Kvarstad dot. The dark imbalance, if shown, is black film on surfaces, drifting tendrils and slow black smoke, strange and quiet. Avoid heroic golden-hour light and clean saturated fantasy colour.

### 6.2 Stage set (D-074)

AA 3D vignette, not a flat painting: one artist-built prefab `Resources/MenuStage/Ch1_Vignette.prefab` (alder trees per D-066, rocks, bracken and sedge tufts, dead trees, muddy road patch, shrine cairn with the crow perched on top as shrine witness, ground patch, far plate) in front of a painted far plate (sky, hills, haze only; no figure, cairn or foreground tree). One shadow light; budget 60k triangles, 8 materials, 80 renderers; no scene load, no spawners, no hostiles. Anchors `CharacterSpot`, `CrowPerch`, `CairnTop`. Briefs are in the concept_art board scene `main-menu-vignette`. The same vignette and Ch1 far plate serve the new-game start screen. Per-wayshrine views are a later option. The default pilgrim (Elias) is always on stage at the lens-shift focal point (`MenuStageFrame.CharacterViewX` 0.74), including on a fresh install with no save (T-928, `MainMenuStage.PlayerVisible`); a second pilgrim is shown only when a save exists or a selection or creation screen is open. The Characters button is only for choosing between saves and stays disabled without one. The stage object is handed from the main menu to the pilgrim picker and back (`MenuStageHandoff`) so the scene never rebuilds between them, and menu, picker, loading and intro cards are joined by one fade through black (`ScreenFade`, 0.4 s each way). Grave markers: three tombstones (`Ch1Tombstone`, model `Ch1/Props/Ch1_Tombstone`, 1 m tall, 1,748 triangles, 1024 px albedo and normal, one shared material; "CC0 - Tombstone" by plaggy, CC BY 4.0, credited) built by `MainMenuStage.BuildGraves` on the stage, not in the prefab, at stage positions (-3.4, 8), (-2.2, 9.5) and (3.2, 9): 0.85, 0.7 and 0.95 m showing above ground with 0.12, 0.2 and 0.1 m sunk, yaw 42, -27 and 54 degrees, lean 14, -9 and 18 degrees, dusk tint (0.6, 0.62, 0.58). The same model marks the Z01 spade grave headstone; the menu graves keep it too. The Z04 ring slabs are rough stones instead (`Ch1GraveStones`, three variants built in code from the `Ch1_Boulder` and `Ch1_RockScan` models, one carved dark face cube each, shared textured material and one shared face material): tint 0.45 to 0.8 (variants 0.55, 0.65, 0.5), albedo (linear grey of the tint) 0.2 to 0.55, lean 5 to 15 degrees, 0.5 to 0.7 m showing, 0.3 m sunk. Blood decals use one atlas per species (human, beast, ghoul) with the species colour in `Base_Map`.

### 6.3 Shared look constants (single source, used by the menu and by Ch1)

| Constant | Value |
|---|---|
| Moon key | directional `#9DB4CC`, intensity about 2.4 (tune 1.6 to 2.4 by eye until the face and tree edge read), pitch 32, yaw 40, soft shadows strength 0.9 |
| Back-rim | directional `#6F8FAF`, about 1.2, pitch 25, yaw 200, no shadows, culled from ground and backdrop. No directional face fill |
| Face spot | per pilgrim `#8FA3B8`, about 3.5, range 4.5, 1.8 m camera-left, aimed at the face, no shadows, plus a tiny eye catch light |
| Cairn light | point `#7FD6C8`, about 2.2 to 4, range 5 to 6, 0.35 m above the base core, soft shadows on; cairn rim point light behind and beside the pilgrim, range 3.5, no shadows; ground glow quad 1.6 m, additive, `#3FD6C4` alpha 0.18, same pulse |
| Cairn pulse | 7 to 9 s sine, intensity 1.0 to 0.75, 5% noise; ReduceMotion holds the mean |
| Ambient | trilight sky `#26364A`, equator `#141C26`, ground `#0A0E12`; shadow floor never pure black |
| Fog | exponential density 0.035, colour `#16222B`; ground mist opacity 0.50 (cap 0.45), density 0.02, colour (0.11, 0.16, 0.25), top 0.3 m above eye (raised 2026-12-16: the 0.30 and 0.012 pass was invisible once black stopped being lifted to grey); none in the inventory character preview |
| Post | Tonemapping (Neutral), exposure about -0.2 EV, contrast +8 to +15, saturation -15, lift cold blue `#0B1014`, bloom threshold 1.2 and intensity 0.35 tinted `#7FD6C8` (only the cairn and moon-lit edges bloom), vignette 0.22 to 0.3 (centred on the cairn, left third 6 to 8%, never pure black), grain 0.15 to 0.2 (dithered, against fog banding). The menu has no Volume today, so add post in code or on the stage camera |
| Palette (dark to light) | `#0B1015` blackened slate, `#1A2630` dark slate, `#2E5058` smoke teal, `#3FD6C4` cairn teal (cracks only), `#B4C6D6` moon-bone |

Ch1 follows the moon key and cairn colour only (moon key, `Ch1LightingProfile`, `Ch1Look`; cairn glow `Ch1CairnGlow`, `Rendering/CairnGlow`; waymark glow read the shared constants, `SharedLook.CairnGlow`). Ch1 keeps its own chapter fog, sky and zone variants. Other chapters are untouched.

Value ladder (sRGB luminance after grade): sky upper 10 to 12%; horizon and moon halo 20 to 26%; tree body 6 to 9% as a black silhouette against the lighter sky; tree rim edges 35 to 45%; far ground 9 to 11%; cairn-lit ground 14 to 20%; deep shadow 3 to 4%, never below 3%; pilgrim shadow side 5 to 7%, lit planes 30 to 40%, rim edges 55 to 65%; cairn stone 8 to 12%; cairn cracks 75 to 90% (the only highlight above 70%). If the tree still vanishes, raise the sky first.

Cairn light colours by area (D-139): dark areas use the menu colour `7FD6C8` (SharedLook.CairnGlow), breathing, ghouls flee. Light areas (Ch3+, cosmetic in the demo) use near-white ice-glass `~E6F2FA`, perfectly still, ghouls freeze and rime over. Tana's torch is plain warm fire `~FF9A3C` with a ragged flicker. Moon `9DB4CC`, still.

### 6.4 Composition

- Character in the right third, three-quarter back, turning toward the cairn so the moon catches the face, never facing the camera, looking down the road toward a tiny warm Kvarstad dot on the horizon (`#C98A4A`, used once). Camera eye level or slightly low (about 1.4 m), 50 mm equivalent.
- Solo: character x about 0.70, head at 34% down, cairn x about 0.82 at the character's left shoulder a few steps back, overlap at most 15% and never the glow core. Co-op: P1 x about 0.50 and P2 about 0.78 with one cairn centred between them, a few metres back, nobody within 1 m of it, the same depth so the scale matches, yaw about 205 and 155 facing the cairn. Drop the full-screen co-op scrim and use side gradients only; keep x 0.34 to 0.74 clear of UI.
- The pilgrims are the fixed Elias and Alma (D-139). With no save, the menu shows a default pilgrim (Elias is the solo default). Costume: cloth `#4A4638`, skin `#8A6A55`, belts darker; one distinct silhouette per pilgrim (Elias bedroll, wide stance; Alma short hooded mantle) with its accent colour.
- Moon key from front-three-quarter (about 35 to 45 degrees off the camera axis, raised 30 to 40 degrees). The cairn is a weak, pulsing source that barely reaches the character: the cost made visible.
- Left third is a dark teal to near-black gradient with no detail (darker than `#15171B` in value, free of fine detail, not flat black), carrying the logo and the Continue / New Game / Settings list without backing boxes.
- Depth: foreground out-of-focus black reeds and a half-buried rock at the lower edge (depth of field); mid: character, cairn, a dead tree rim-lit from behind with a bright haze patch behind the crown (never behind a UI panel), 3 leaning tombstones (6.2) and one tattered cloth on a branch; far: the backdrop plate (6.6). Fog in three layers: far 30% band hiding the horizon, mid mist around the tree and cairn, near black reeds and a rock.
- The cost shows: offerings on the cairn (a spoon, a scarf, a bone), dead grass at its base, a freshly set stone beside it, the pilgrim's shadow falling toward the dark.
- Cairn stones stay dark with moss, offerings and a fresh stone; zero stone emission. Use `Lumb/CairnGlow` for crack veins (`_GlowColor #3FD6C4`, intensity about 2.5 at peak, crack scale 4.5, width 0.05, rim 0.1). Real additive HDR motes (12, colour `#3FD6C4`, 0.03 to 0.06 m, rising about 0.05 m/s), mist cards darker than the glow, crow rimmed with moon-bone. A pale road leads to Kvarstad dot.
- No warm key, no warm front fill, no embers (they imply fire).
- Cut: gore, skulls, spikes; orange-and-teal blockbuster grade; a bright rim light on everything; ember particles; lens flares; heavy volumetric shafts (fake with one fog card).

### 6.5 UI and states

- UI text is bone-white `#E6E1D3`. Selected state uses cairn teal `#7FD6C8`, not amber (amber is reserved for Kvarstad dot); player 2 uses desaturated `#8FA3B8` plus an icon, not saturated blue; panel scrim alpha about 0.55 in `#0B1015`.
- The menu look follows player 0 attunement (D-074). New game, no save: the cairn is cold and dim, the pilgrim ragged and clean. Continue, by Ch1 outcome: Restore, a brighter cairn with a second stone and greener grass; Absorb, a stuttering glow, a missing stone and dead grass. Light-leaning: the glow goes colder and whiter and a little rigid; shade-leaning: it dims with a black smoke wisp at the base; balance is the baseline. Co-op: two pilgrims and two shadows around one cairn.

### 6.6 Backdrop plate (far plane behind the 3D menu)

- Purpose: no figures, no cairn, no tree in the foreground (those are 3D). Painted night, not a darkened sunset.
- Format: 21:9, 6144 x 2560 px, PNG, sRGB, painterly but low-frequency (it sits behind fog and soft focus). Keep the lower 25% quiet and dark so the 3D ground blends into it; horizon at about 62% down. Keep content inside the 16:9 safe area. Also a 1536 x 640 draft first for approval. Leave the left 36% less detailed (UI sits there).
- Sky: gradient `#1F2E38` at the horizon to `#16222B` overhead, never above 26% luminance. A cold moon halo (bone `#B4C6D6`, soft, about 8 to 12 degrees wide) at about 58% across and 70% up (halo 55 to 60% across), torn cloud lit from behind, a faint cold band along the horizon. No orange. Remove the diagonal ridge; add 2 to 3 dark silhouette layers (ridge, dead trees) each a step darker.
- Land: one far ridge with a distant dark tree line and a ruined spire or bastion silhouette on the right, 12 to 16% luminance, at least one step darker than the sky at the horizon so the dead tree reads against the sky. A thin pale road winding to the horizon with a single 4 to 6 px warm dot `#C98A4A` (Kvarstad fire) as the only warm pixel.
- Mood: quiet dread, lonely and sacred, not gore. Reference feel: Bloodborne and Elden Ring night vistas, Blasphemous skies; avoid orange-and-teal, lens flares, a bright moon disc, strong rays.
- Code regrades the plate (desaturation, multiply), so paint it in final values and say if it should skip the regrade. Reference: attach existing vertical slice environment concepts and the exact camera angle and FOV of the character preview.

### 6.7 Cover image (store thumbnail and key art)

Delivered: `Lumb_thumbnail.jpg`, 16:9. This brief records what it must keep so later crops, a higher-resolution redraw and the menu stay one look. It is a 2D key image, not the 3D menu stage; the menu keeps 6.2 to 6.6 and takes its mood, palette and cairn from this image, not its layout.

- **Subject:** Elias (blond, bearded, 180 cm) standing alone in a night graveyard at the Ch1 waymark, hands at his sides, wide stance, looking at the viewer: tired, wary, not heroic. Mud-stained sleeveless cloth tunic `#4A4638`, baggy knee shorts, leg wraps, sandals, forearm wraps. No weapon, no armour, no glow on the body.
- **Composition (thirds):** logo in the upper left over a dead gnarled tree; pilgrim at x about 0.56, head at about 38% down; shrine cairn on the right at x about 0.72 to 0.80, a step behind his shoulder, overlap none; full moon upper centre-right at x about 0.66, y about 0.14. The pilgrim and the cairn glow stay clear of the logo and of the moon.
- **Logo:** compass-rose emblem above the word LUMB in aged bronze-gold serif capitals, with a thin ornamental rule beneath. This is the only warm metal in the image and applies to the logo only; no warm light falls on the scene.
- **Cairn:** dark moss-covered stacked stones, pale-teal crack veins (`#3FD6C4`) only, rising teal motes and thin smoke wisps, a crow perched on top as shrine witness. A moss-skinned standing boulder beside it. Same rules as 6.4: no stone emission, no ember particles.
- **Setting:** low dry-stone wall, leaning tombstones and two Celtic-style cross markers, bare dead trees, dark pines at the edges, ground fog in three layers, dark reeds and half-buried rocks at the lower edge, muddy path under the pilgrim.
- **Light and palette:** moon-bone key `#B4C6D6` from above and in front, cold blue-slate ambient, teal only from the cairn, fog `#16222B`. Value ladder and shared constants from 6.3 apply. Semi-realistic stylised, not photoreal; no orange-and-teal grade, lens flares or heavy shafts.
- **Exceptions to the menu rules, for this image only:** the pilgrim faces the camera (6.4 says never), the moon disc is visible and bright (6.6 avoids it), and there is no Kvarstad dot.
- **Delivery:** keep the logo, pilgrim and cairn inside the central 16:9 safe area. Any redraw is 3840 x 2160 or larger, layered, with logo, pilgrim, cairn and background on separate layers so the logo-free version can serve as the menu reference.

### 6.8 Cover gaps and checks (T-928)

The cover `concept_art/main_menu_main_menu_cover_001.jpg` is a quality reference only. Gaps against it and how each is held:

| Gap | Status | Check |
|---|---|---|
| Procedural noise sky behind the vignette | Fixed: the stage uses `Ch1_Night` if present, else the painted `Ch1_Far` plate; `MenuSky.Build` is only the last fallback | `MenuBackdropImageTests.StageUsesThePaintedFarPlate` |
| Sky banding | Measured: longest run of identical pixels down the top 30% of `Ch1_Far`, 24 sampled columns, must stay under 8% of the plate height | `MenuBackdropImageTests.SkyHasNoFlatBands` |
| UI contrast over the brightest backdrop pixel | Measured: `HudSkin.Ink` against the brightest pixel in the left 40% of the plate, WCAG ratio at least 3:1 | `MenuBackdropImageTests.MenuInkReadsOverTheBrightestPixelBehindTheMenu` |
| Pilgrim crowded by the title and buttons | Fixed: the column right edge stays left of the pilgrim at 16:9, 16:10 and 21:9, pilgrim width derived from the stage camera (50 mm, 36 mm sensor, 8.4 m, 0.45 m half-width) | `PilgrimClearOfMenuTests` |
| No pilgrim on a fresh install | Fixed (6.2) | `MainMenuStageTests.FreshInstallShowsTheDefaultPilgrimButNotAnEmptyPartner` |
| Loading screen showed the old flat background | Fixed: `LoadingScreen` uses `MenuStage/Ch1_Far` and opening hints on a new game | `LoadingHintsTests` |
| Grade does not match the gameplay dusk grade | Not fixed: needs side-by-side shots of menu and Ch1 to tune; values stay as in 6.3 | Author |
| Foreground reeds, sedge and half-buried rock, mid-ground dressing | Built: `MenuVignetteDressing` (menu Lumb/Dress Menu Vignette) adds five foreground spots (two cattails, two sedge, Rock_070 sunk 0.18 m) within 5 m of the lens and seven mid-ground plants from the unused set behind the pilgrim to the existing prefab, tagged ` fg` and ` mg` so reruns replace only them; they sway with the vignette and stop under Reduce Motion. Final placement needs visual judging | `MenuHeroFrameTests` (foreground clear of the pilgrim, prefab holds every spot) |
| Depth of field and SMAA, lower camera with upward pitch | Built: camera 0.85 m high, pitched 3.5 degrees up, SMAA High, Bokeh DoF focused on the pilgrim (8.4 m, f/2.8, 50 mm) that follows the co-op pull-back; the backdrop tilts with the pitch | `MenuHeroFrameTests` |
| Scruff lying near the pilgrim with breathing and ear idle | Built: `MenuScruff` places the guide dog 2.6 m behind and right of the pilgrim (screen x about 0.92) on the `sleep` clip, ping-ponged over its last 40% for breathing, with a brief ear twitch every 4 to 7 s; Reduce Motion freezes it at 80% of the clip. Whether `sleep` is a true lying pose needs the author's eye | `MenuHeroFrameTests` |
| Layered clouds, star scatter, moon | Not fixed: needs a repainted `Ch1_Night` plate per 6.6 | Author |
| Weathered props (moss, lean, wear, base mist), cairn crack glow and crow polish | Not fixed: material and model work | Author |

## 7. Preproduction briefs still open

- **Brief A: The road to Kvarstad (priority 2, hero image).** The key image that says what the game is. Pilgrims on a long road at dusk, small against a wrecked landscape, Kvarstad's warm glow on the horizon as the only warm thing. Low horizon, road leading the eye, strong depth; a clear, quiet foreground space for UI and a character silhouette. Oppressive, weathered, lonely, with a thread of hope that should make the viewer slightly uneasy. Palette: desaturated earth, cold slate, bruised violet, ash, with one warm accent (the glow). Must show more than one pilgrim, that the road is long, that the land is hurt.
- **Brief B: Kvarstad from afar (priority 3; existing: tithe-z07 'City from afar' approved).** The promise; it must look like salvation. A ringed city, lit warm and still, seen across a wasteland. Rings get brighter and stiller toward the centre. Faint details that look off only on a second look: no movement, no smoke, no birds. Beautiful, calm, tempting; nothing says "villain's castle". Must show the ring structure, scale, stillness. Avoid spikes, dark towers, any hint of obvious menace.
- **Brief E: The pilgrim and the attunement stages.** Define the starting character and how deeds show on the body: a pilgrim turnaround (front, side, back), then a progression sheet for balance, light and shade, each at three stages (early, marked, deep). Light stages: pale, rigid, icy skin and fabric that does not move, stillness, held eyes, wounds that do not close. Shade stages: soft, spreading dark marks, loosening posture, hunger in the face, fabric and hair that drift. Balance: scars and wear, no extra glow, a body that has been through things. Must show two different pilgrims side by side (for co-op, Elias and Alma) at different stages, to check readability. Avoid class stereotypes, a hero silhouette, glowing armour.
- **Brief J: The ruler and the child (hold until the look is settled).** The end-of-game relationship: a ruler at the heart of a still city, beside a child held in stasis. Tender, terrible; not a villain. Do not commission until the look is settled.

## 8. Storyboard requirements

Each chapter storyboard follows the Ch1 form in `ch1-zones.md` and `ch1-plan.md`: purpose, numbered shots, choice cards. Missing for all of Ch2 to Ch7. Shots are thumbnails first, then promoted to concept art; they only need to read clearly, not look good.

| Chapter | Storyboard needed | Key shots to thumbnail |
|---|---|---|
| Ch2 | full | first-switchback payoff (4 look-back states); settlement elder scene; Counter-Pilgrim at the fire; Chimney Stair drop; still pilgrim "rest here"; Herd-Mother fight |
| Ch3 | full | first daylight and the arches; barred bridge; the still valley (wonder, then the wrong detail); apprentice scene (Restore, Absorb, Leave, mercy); the staged fall in 3 drops |
| Ch4 | full | landing pool; three braided routes; ferryman and the toy; drowned cathedral shaft light; the black seep from Ch1 |
| Ch5 | full | collapse; fault stairs; the crack and the surface road; the water catching a player (swept to landing); Surge phases; daylight mouth |
| Ch6 | full | queue foot (sparse); the clerk and four tithe routes; the smith and the apprentice's hammer; the duel; high terrace wall and glow |
| Ch7 | full | gate court; keepsake hall; Keeper fight and talk-down (including the ruler grieving); the arch and the complicity shot; the living dog |
| Cross-cutting | needed | deed callbacks as small panels (each NPC's 3 reads); the Counter-Pilgrim thread across Ch2, 3, 4 and 6; the child's name and toy thread; Mend using the partner |

## 9. Open

- The ruler's child stays unnamed until needed (D-145); the lintel art carries no name.
- Telegraph sentences per creature before boss and creature sheets are briefed.
- How many state redraws can be afforded: if budget is tight, do dark and light only for Ch2 Z01, Ch3 Z04, Ch4 Z03, Ch6 Z03 and Ch7 Z04.
