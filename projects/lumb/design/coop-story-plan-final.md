# Lumb co-op story plan

Status: current as of 2026-12-09

> **DEMO 2026-12-18.** Co-op is switched off for the demo (author 2026-12-18): single player only, no join prompt, no Add player 2, no second pad join. The switch is `CoopTuning.EnabledByDefault` in `Assets/Game/Player/CoopTuning.cs`; set it to `true` to bring co-op back. The co-op code and its tests stay in the repo. Every co-op line below is parked until then.

> **AMENDMENT 2026-12-15 (D-165). Wins over every line below that conflicts.** The Snett, Z00, the Tana opening fight, the Z01 guaranteed Draw ghoul, the button chain and every Tana escort bark are dropped. Players wake injured and gearless by the river, Scruff leads to cairn 1 and is the Ch1 guide, Tana is found late and is the boss. Zone detail: `ch1-zones.md`; full text: `ch1-feedback-2026-12-14.md`. Sections 6 to 13 were written for the dropped opening and are not yet reconciled.

Fixed by the author (2026-12-09): the Draw, Elias and Alma, Bleklund and the tally stick, cairn light rules, the restored and absorbed ghoul, the power economy, solo pick and co-op must-differ. This plan never reopens them. Numbers are [guess]. Anything new is marked PROPOSAL. Freeze 12-14, submit 12-17.

## 0. Executive summary

**Premise.** A war ended in plague. The last city bargained: the wilds bear the decay for 100 years, then the city takes it back. The term is long over and the city kept extending it. Settlements that bear the decay send pilgrims. Two silent pilgrims, Elias and Alma, walk from Bleklund with a guide, Tana, who has walked seven pilgrim parties to the cliff foot. Question: what will you pay, and who pays for it? Co-op is core, solo is complete.

**The Draw in 6 lines.**
1. The pilgrim's one otherworldly power: handle the dark in a KNEELING corrupted person (a ghoul after a stance break, Tana at 1 HP). Nothing else.
2. RESTORE: hold Y 3 s, exposed. The dark leaves outward into the land. The person lives. No pip; clears one scar, heals 30-40%, refills stamina. The land pays later (Ch4).
3. ABSORB (the target ends): dedicated X input (author scheme: X = absorb, Y = restore, walk away = Leave), resolves ~1 s. The dark, and all it wove through the target, goes into you. Target ends. +1 pip (cap 2), scar -10% max HP (cap 2), a vein segment.
4. Restore asks, absorb takes (concept.md decision 9).
5. Co-op: no race, no lock. Both absorb: half a pip each, full scar each. One absorbs, one restores: absorber gets the whole pip and scar, the target ends, the restorer's gesture still plays and records and they still get their own recovery.
6. Cairns light only after the first Draw: ghouls flee teal light, torch fire draws them.

**Ch1 opening in 5 lines (D-165).**
1. Fade in from black on Elias and Alma lying injured by the river with no gear; rod, bait tin and creels lie on the bank. As they start to get up the tutorial line shows: "You are injured. Find a place to rest."
2. Scruff barks from the trees, unseen, then comes out with glowing amber eyes and leads to cairn 1, staying ahead but near; he barks only when the player strays from his path and stands on the side he wants them to go (author 2026-12-16).
3. Cairn 1 lights on approach like every other cairn and is the first rest; it has no Draw, no black film and no Restore, Absorb or Leave prompt (T-846, author 2026-12-16).
4. Scruff guides along the road; ghouls rise again unless the gravedigger's spade ends them.
5. Tana is found sick against a cairn, transforms, the boss fight, the kneel and "Now."

**Ships by 12-14 (Tier A).** River wake to cliff foot solo and co-op; the Draw at the Tana boss only; teal cairn light, repel; DrawState; vein/scar; restored/absorbed ghoul props; tally stick; Elias/Alma marks and pick; 28 spoken lines. **Cut first, in order:** Z02/Z03/Z04 Draws (already Tier B), Z06 knoll, ice-white light-area cairn and frost, ghoul flinch/freeze polish (repel cosmetic), shared claimed camera, vein shader to a tint, Elias bedroll and Alma mantle, boss Draw (boss stays as built).

### AUTHOR DECISIONS (ranked, max 10)

| # | Decision | Status | Blocks |
|---|---|---|---|
| 1 | Dedicated inputs at the kneel: X = absorb, Y = restore (hold), walking away = Leave. There is no heavy-attack input in the game; attack and attack combo only. Lock attacks 0.5 s after the kneel starts so a swing cannot trigger it | DECIDED 2026-12-09 (author) | DrawState, prompts, boss, tests |
| 2 | Y label "Restore" (with a person as object, e.g. "Restore her"), X label "Absorb", the power is "the Draw" (never a button label), walking away is "Leave". Never use "Release" (reads as a mercy-kill euphemism or as letting go of a button), "Carry", "Take", "Kill" or "Finish her" as labels (D-139). Add a consequence hint on the X prompt ("(she ends)") and one first-use hint at the first kneel ("Restore lets them live. Absorb ends them."). Strings and docs only; EndingAction.Restore/Kill, Ch1Outcome and the 11 GuideBossTests untouched. "Mend" stays a separate ability; the Draw owns Y only while a kneeling DrawTarget is in range, reusing the `Interactor.MendBlocked` precedent, and Mend is unchanged elsewhere (D-140). From Ch3, light-afflicted people use the same two verbs (restore sets them moving and the stillness sinks into the land; absorb takes the stillness into the pilgrim: firm parry, cost rigidity and a pale vein); a third outcome "Keep" is a Ch3+ world deed at an object (no button, never labelled), design word keep, leaning to the Still. Reserved for Ch3+: Still, stilled, thaw, frost, rime, preserved | DECIDED 2026-12-09 (author) | Prompts, journal, Tana script |
| 4 | S1 heals but keeps the scar; it clears from S2 | DECIDED 2026-12-09 (author) | 6b balance, S1 script |
| 5 | Solo and co-op both choose their pilgrim; once one player locks a choice the other player cannot pick it. Fallback only if it slips past 12-12: solo picker only, then slot order | DECIDED 2026-12-09 (author) | Pilgrim pick, Tana name data |
| 8 | Half pip (both absorb) spends as x1.5 and half stagger fill (else split is pure loss in a two-Draw demo) | Settled default (a) (D-140) | DrawState |
| 10 | Tana's face: face paint and wraps on the existing head, no Tripo credit (D-140) | DECIDED 2026-12-09 (author) | Art only |

Defaulted, not asking: Road Lore entry 12 (add if a worker has an hour; whether Road Lore can take a twelfth entry is unverified), S1 camera claim optional.

## 1. Story spine and origin

**Origin is one object.** Bleklund, a dozen-house river village, sends one pilgrim "in a good year, two in a bad". Nobody says so. The tally stick (alder rod, SALLOW branded): inspect view (2 s) shows one DEEP crossed notch (year 100, "due") and about 50 shallower notches in another hand. Item text: "Half a tally. The city keeps the other." concept.md:100 becomes "no secret past: origin is shown by an object, never narrated". No reason-for-walking line, ever.

| | 1P | 2P |
|---|---|---|
| Stick | one stick, a blank mark beside the notch ("room for a second"; not a death) | two sticks from one rod, grain matches, own glyph |
| First Draw | yours alone | table in section 6 |

**Chapters.**

| Ch | Journal line (PROPOSAL) | What pays off |
|---|---|---|
| 1 | "Reach the cliff foot with Tana." | Draw taught; button or residue |
| 2 | "Climb. The arches are above." | Look-back figure at the cairn (restore only, cuttable); Ansel stone |
| 3 | "Cross the rim. Do not stay." | Light-area cairns: light is the other way to stop |
| 4 | "Find the way up through the water." | Restore seeps back up; absorb shows in the vein |
| 6 | "Reach the gate. Decide what you will pay." | Gate takes one keepsake; the restored ghoul's button is the likeliest |
| 7 | "Face the Keeper. Pass the arch." | Stick halves meet |

**Plants from Ch1.** "Guides stop at the cliff." (S1, once); Ansel stone "I did. I'm still on it."; restored black sinks (Ch4); keepsakes given free (Ch6). The Counter-Pilgrim is Ansel, older each time; in 1P he reads your last Ch1 Draw (post-demo, two coat props). Rule: no beat needs a second body; in co-op the same beat becomes a conversation, never a lock.

## 2. The two pilgrims

Silent, unvoiced, existing rigs. No creator, no MetaHuman, no faces in close-up. They are not kin and not strangers; the couch supplies the bond. They play identically: any mechanical difference implies a class.

| | Elias (male rig) | Alma (female rig) |
|---|---|---|
| Accent (3 surfaces) | rust-orange sash, wraps, strap | deeper blue-teal ~2F6F8F, NOT cairn teal 7FD6C8 |
| Silhouette | bedroll, round shoulders, wide stance | short hooded mantle, narrower |
| Stick | belt hook, left hip | neck cord |
| Draw arm | right | left |

**Names: Tana only, 3 times in Ch1; never UI, never by pilgrims.** Names of the dead go on stones; the living are named at the start and the foot.

| Beat | 1P | 2P |
|---|---|---|
| 1 Wake | "Elias. Up. Quiet." | "Elias. Alma. Up. Quiet." |
| 2 Boss kneel | "Elias. Now." | "Elias. Alma. Now." (nobody singled out) |
| 3 Boss resolved | Restore or Tana keeps guiding: name at the cliff foot. Absorb: her last word is the name (replaces "Quiet."), cliff foot silent. Leave: dropped | both names, one breath |

**Pick rule.** Solo: one-button Elias or Alma at the title, Elias default. Co-op: P2's picker shows the taken rig greyed and pre-selects the other; first confirm locks. Slot no longer implies gender. Late join: P2 enters as the other pilgrim, one wordless gesture from Tana. Fallback if the join flow is not rig-aware by 12-12: solo picker only, co-op by slot.

**Marks, on the drawing arm.** Scar: one pale raised line (cap 2), cleared at a rest or by a restore. Vein: dark thread from the palm, one segment per absorb, never cleared, neutral black-blue (not accent). Restore leaves no mark. Two players who chose differently look different at 40 m. Posture only: both Draws share one gesture (section 8); a partner who does not Draw turns and lowers the head.

## 3. World, folklore, home

- **Bleklund** remembered, never visited. Fire was safe three generations; the dark learned to want hearths in the last two, the same fifty years as the extra notches.
- **Lintel** (the only place the saying is read before the fight): Tana's newest scratch, deepest; under it, an older hand: `THE ROAD LIGHTS FOR ONE WHO CAN DRAW.` A half-pay token on her belt, no more.
- **Folklore:** a pilgrim "with the draw"; cairns light for it. Tana knows the road folklore but no cairn ever lit in all her trips.
- **Saying rule:** read, never lectured. Tana never says "draw". Optional Road Lore entry 12 at the S1 light-up.
- **Why light repels:** a lit cairn is a place the dark was just moved. Nothing left to want. Warmth and breath are the nearest living thing, so ghouls hunt torches, hearths and bodies.
- **Act 1 misread (spoiler guard):** the player concludes light is safe and good. Allowed in Ch1: "lights for", "repels", "it listens", W2 "It keeps." Forbidden: safe, holy, blessed, any NPC praising the light or a restore, frost, held tone. Ch3 completes the saying: "WHAT IT LIGHTS, IT KEEPS."
- **Roster (demo):** Tana, Scruff, the lost pilgrim, Ansel stone (silent), Z02 dying pilgrim (up to 4 short lines per player as a world subtitle, `PilgrimLines`, no narration card), Orrin Pell (Z03).

## 4. Tana and Scruff

Tana, mid-late 30s: tired, exact, never noble. Her skill is walking pilgrims to the cliff foot; every walk costs her a mark. Seven earlier trips = seven dark rings under her left wraps = seven notches on her own stick; the wrap tears at S1 and the player counts the rings (the only exposition). The eighth notch is cut at W1. Ansel, her first, was on the W4b stone, removed on 2026-12-11 (T-746: the Hollow ring keeps one stone); his name is no longer seeded in Ch1.

**Voice (hard).** Max 6 words. Fragments. States cost, not feeling. Never thanks, explains, apologises, asks, says "why", "we", names Kvarstad, or gives a direction. Silence is a line (Z02). Lines play once for the pair, gaze to the nearer, subtitled, min 2.0 s. Line list: section 5.

**Corruption by zone (main path only, never time):** Z01 raked left arm; Z02 hand shakes, will not touch river; Z03 left hand curls, falls 6-8 m behind; Z04 neck veins; Z05 shadow lags; boss transform. **Scruff (D-165, T-807):** comes out of the dark with glowing amber eyes about 15 m off, barks and leads to cairn 1, then is the Ch1 guide with freedom to explore; Tana does not escort (she waits at the arena). He never lunges, is never targetable, and stays with her per the ending choice; both players down: one bark, retry at the settle point. **She withholds** the counts and that the first ghoul is a pilgrim she led.

**Boss (GuideBoss untouched).** Kneels at 1 HP. "Now." Restore: the black runs from her left arm into the ground, arm clears, one pale ring stays (the eighth), 4 s silence, "Scruff." Scruff then goes to the players: a prompt lets a player take him (D-077, amended 2026-12-09: Restore only, no kill option; a taken dog follows through the Ch1 demo with no combat). Absorb: she ends, coat and staff stay, Scruff lies on her and is scared of the player (he cannot be taken). Leave: walk 14 m, "Scruff. Here.", she stays kneeling.

## 5. Chapter 1 beat sheet and script (S1 to boss and look-back)

Protagonists never speak. Every line max 6 words. **Spoken-line cap: 30 for all of Ch1 including the boss and Orrin; the count is in `GuideLines.Spoken()`.** Bark rules: never in combat, never twice, never a direction.

| # | Time | Beat | Action and exact lines | 1P | 2P |
|---|---|---|---|---|---|
| 21 | | Boar | 60-90 s silence, then boar (lock-on prompt, existing). Hollow optional: Scruff whines at the treeline; lean-to (scenery, no prompt), snuffed torch, letter "Left at first light." Not Tana's hand. No button | one cache | per-player caches |
| 22 | | W1 bow | Bow and quiver on the stone. "A bow, left by the road. The string holds." | swap prompt once | each holds Interact for their own bow |
| 23 | | Z02 (silent) | Spring (reads clean, D-121), river. A pilgrim kneeling on the road, dark in his veins. NOT a Draw target. Sit (hold ~8 s, no power, no cost), take the bone tally ("Bone tally. Not yours."), or leave. | alone | independent choices, each recorded |
| 24 | | Z03 | No entry line. Orrin reacts to the Z02 deed (below). S3: scripted silent rest at the ring rim; players scout. Ruin ghoul lured by a torch; kills only, no kneel. Pip, if held, forces a stagger | one line | "One stayed. One didn't." |
| 25 | | Z04 | Three bodies (Bootlace, Whistle, Wooden horse), each a prompt row: Take it, Lay it back, Leave. No cairn. Scruff halts and looks at the ring, then sits by the nearest undecided body until it is decided or the player is 25 m off, then leads on | halt shared | each takes own |
| 26 | | Z06 (cut first, +4 min) | Skyline arch, knoll, S4. One spider guard | | |
| 27 | | Z05, S5 | One-frame look-back. S5 clears scar, keeps pips | rest | both rest on own prompts |
| 28 | | Boss | Phase barks to Scruff: "Back." / "Not you. Not-- go." Kneel at 1 HP: "Now." Restore, absorb or Leave as section 4 | | |
| 29 | | Cliff foot, look-back (6 s, skippable after 1 s, one shared viewport) | Chain of teal cairns down the valley; restore rings wide, absorb narrow. Restore: cliff scar one band thicker, faint stain at the Z02 river, a warm point at S5 (optional). Absorb: rings narrow, new vein in the foreground, Scruff sits by the coat and staff. Mixed: absorb result, one vein hand and one clean hand. Leave: kneeling black figure and a dog, light gutters | | |

**Orrin Pell (Tier A, one line, reads the Z02 deed):** stay "You stayed with him. It costs."; take "Took his stick. Fair."; leave "Left him. The road does that."; 2P differing "One stayed. One didn't."

**Line count.** Tana: the six intro lines (`GuideIntroPlan`), "Hnh. Damn it.", "Back.", "Not you. Not-- go.", "Now.", and the outcome lines "Scruff." and "Scruff. Here." Bow gift: "A bow, left by the road. The string holds." Orrin 4. Cap 30.

**Silence list:** Z02, S3, Z04 keepsakes, hollow letter, the Draw itself (silence is spent twice: restore breath, absorb dead-cut).

## 6. The Draw: rules, shared choices, ledger

All numbers [guess]. A kneeling corrupted person only: ghoul after stance break, Tana at 1 HP. Never standing enemies, never healthy people, no ranged, no mana, no heal-partner, no scar transfer.

| | Restore (asks) | Absorb (takes) |
|---|---|---|
| Input | hold Y (author scheme) within ~2 m, 3.0 s | dedicated X input (author scheme), resolves ~1.0 s total; cancel before 0.3 s |
| Exposed | whole hold; a hit resets it | 1.0 s |
| Target | wakes one breath, sits, button | ends: residue, empty coat, no button |
| You | clears one scar, closes one wound, refills stamina, no pip | +1 pip (cap 2), scar -10% max stamina (cap 2), vein segment |
| Cairn ring | ~12 m | ~6 m |

**The kneel:** 2.0 s settle so both players get equal reaction time; no timer. At Z01 there is no skip (the ghoul is HP floor 1, so every run ends in a Draw; the kneeling ghoul does not re-rise). The boss keeps Leave as built (walk 14 m, GuideBoss untouched); both players must be 14 m out. After 20 s idle at Z01, Scruff whines and Tana's gaze shifts; no line.

**Resolution (no race, no lock).**
1. Absorb resolves the target. Once any absorb starts, a restore cannot complete the target.
2. Merge window 1.0 s: absorbs starting within 1.0 s of the first resolve together.
3. Restore-only: ring completes at 3.0 s. Two holders: PROPOSAL 2.0 s, cut first; default 3.0 s keeps zero new code.
4. Mixed: the restorer keeps holding over the empty coat, completes, gets recovery and records "restore". Let go early: no recovery, hesitation recorded.
5. A hit cancels only the one hit. Absorb in the last 0.5 s of a restore ring is locked out.
6. Late partner acts normally if no resolve yet; after a resolve they are witnesses and record nothing.

| Case | Pips | Scar | Recovery | Target | Cairn ring |
|---|---|---|---|---|---|
| Solo absorb | 1 | 1 | none | ends | 6 m |
| Solo restore | 0 | clears 1 | yes | lives | 12 m |
| Both absorb | 0.5 each | full each, vein each | none | ends | 6 m |
| Mixed | absorber 1 | absorber 1 | restorer own | ends | 6 m (resolver sets it) |
| Both restore | 0 | clears 1 each | each | lives | 12 m |

**Ledger (per player, memory only; Ch1Outcomes and GuideBoss untouched).** Fields: deed, gesture (restore, absorb, leave, hesitated), role (resolver, split, echo, witness), weight, pips, scar. A deed records what you did, not what the world did, so an echo records full weight on their own ledger. Attunement: absorb leans Shade, completed restore leans Clear, weight 1 small and 3 boss, skip and hesitation 0. Ch1 stops at stage 1.

**NPC reads (demo):** Tana by gaze and the cairn line; Orrin by the Z02 deed. Orrin lines reading the Z01 Draw ledger are post-demo.

**Solo:** same kneel and gestures, nothing waits for an absent partner; solo absorb takes the full pip and scar.

## 6b. Power economy and balance spec

Build: new per-player `DrawState` (pips, scars, vein segments), not saved. GuideBoss, Ch1Outcomes, GuideBossTests untouched. Strike: the next heavy hit on a corrupted enemy spends one pip for x2 damage and fills the stagger meter. Shrine rest clears scar, keeps pips, vein stays as a faint permanent record (rest clears per pilgrim; `Ch1Rest.Rest`, not `Ch1Shrine.Interact`). A half pip spends as x1.5 and half fill (decision 8).

**What the demo can and cannot differentiate (plainly).** Rests are S1 (right after the Z01 Draw), S2, S3 (before the ruin ghoul), S4 (optional), S5 (before the boss). There is no rest between the Z03 ghoul and S5. In the demo absorb and restore barely differ mechanically: S1 follows the Z01 absorb within seconds, so a scar clears at once if S1 rests clear scars; restore's heal is redundant (S1 full-heals; out-of-combat regen is 5 HP/s); and the boss is entered at full HP after S5. Only the pip crosses over.

**Recommended way to make it felt (PROPOSAL).**
1. S1 heals and refills but keeps the scar (decision 4); the scar clears at S2, so a short stretch of 90 HP is real.
2. The pip pays at the Z03 ruin ghoul (an x2 heavy forces a stagger break that shortens the fight) and at the boss (one heavy x2 pushes a phase, never skips one). Show the pip as a HUD ring.
3. Everything else is made visible, not mechanical: vein or clean arm, 6 m or 12 m ring, the seated figure and button or the residue, Tana's gaze and what Orrin says. Do not promise a mechanical lure.
4. Fix if flat: restore also heals or clears one scar on a low partner inside the ring (0.5 d).

| Encounter | All absorb 1P | All restore 1P | Mixed 2P |
|---|---|---|---|
| Z01 ghoul (110 HP; 176 in 2P) | +1 pip, scar 1; S1 heals, scar stays to S2 | heal ~35 (redundant), ring 12 m | absorber 1 pip, scar; restorer recovery |
| Boss Tana (840 HP; 1344 in 2P) | enter 1 pip, 100 HP after S5; absorb: scar into Ch2 | enter 0 pips; restore heals | absorber scar; restorer records |

**Knobs:** pip payoff (raise if absorb share under 40%, lower over 80%; tune the x2 strike against the heal first); restore value (raise if restore under 20% or players say it does nothing); scar (-10%, cap 2; lower if players skip rests).

**Failure modes:** absorb dominates (fix restore value first, never raise scar); half pips dead weight; grief take (kept: asks versus takes); `Ch1Shrine.Update` lights by proximity today and must be gated on the first Draw.

**After the demo:** boss abilities per ledger (absorber Life, restorer Truth); pip cap grows per chapter; cairn-lit weapons at light-area cairns with a cost. Never in the demo.

## 7. Exploration and pacing

- **Tana is a pace, not a pointer.** Walks beside or behind the front pilgrim, never states a direction. No timers. Her corruption follows main-path progress only, so exploring is free.
- **Four voices of direction:** the horizon glow and the black cliff scar (far side, never on a branch), waymark stones W1-W5, the worn pale road and obelisk O1, lit cairns. Test: from any 10 s standstill at least one is on screen, else add a stone.
- **Branches:** short loops that rejoin, with a sight line, a sound and a keepsake payoff.

| Situation | 1P | 2P |
|---|---|---|
| Off road over 25 m | "Go on. I'll catch up." once per branch; she waits | said to the farther; she follows the nearer |
| Refused branch | "That's not the road." once per zone | same |
| Apart over 40 m for 20 s | cannot trigger | "Stay close." once |
| Stands still 60 s | she sits | same |

- **Cairns as waypoints (PROPOSAL, decision 7):** after the first Draw, each main-road cairn lights when a pilgrim comes within ~40 m and stays lit for the session; Z04 has none. Later rings take the ring of the last completed Draw (default 6 m, session flag, cosmetic). Tana sits inside the ring at S1 and S2, at the rim at S3, at the edge at S5 (a visible gauge; no new line).
- **Staying together by cost:** the road and the cairn (scar clearing is per pilgrim at the ring) are the leash; no tether code.

## 8. Staging and audio-visual language

**Grammar.** Control is never taken (only the look-back). Story beats claim one viewport (optional; cut under pressure). Anchor is the brightest thing in frame: Tana's torch in Z00, the cairn from S1. Pilgrims readable from behind by accent colour plus moon-blue rim. Posture only, no faces.

| Source | Colour and behaviour | Ghouls | Means |
|---|---|---|---|
| Moon | 9DB4CC, still | indifferent | nothing is helping |
| Tana's torch | warm ~FF9A3C, ragged flicker | lean toward it | someone is spending something |
| Cairn, DARK area (all of Ch1) | 7FD6C8 (CairnGlow), breathes on the 8 s pulse, motes, ring ripple | flinch and flee | dark dissolving pushes dark away |
| Cairn, LIGHT area (post-demo, Ch3) | ~E6F2FA ice-glass, perfectly still, hard ring, frost, held tone | stop dead and rime over | light holds things still; readable without colour (stillness, ring, tone) |
| The Draw | vein near-black, branching; restore mist grey-black thinning to ground | n/a | the one otherworldly act |

Rule: corruption always moves away from a cairn and toward a torch. Fire flickers, teal breathes, ice is still. Teal is never used for anything else.

Both Draws use the same Mesh2Motion gesture, Spell_Simple Enter, Idle, Exit (standing arm outstretched); only colour and VFX differ (D-141). Ghoul kneel is Kneeling_Tired, the restored ghoul sits with Sit_Ground_Idle, Tana kneels with Kneeling_Tired and stands with the author's Standing.fbx (mirrored if needed). In co-op both players can Draw together, each deciding independently; the witness pose is only for a player not Drawing.

| | Restore | Absorb |
|---|---|---|
| Dark | thins, runs down into the ground, flows outward the way it came | streams into the forearm in ~0.4 s; vein climbs; HP bar shows a notch |
| Camera (cuttable) | dolly down 0.3 m, FOV -4 | 80 ms hitstop, FOV +3 |
| Sound | murmur fades over the hold, near-silence, one exhale | swallowed thud, sub-tone, 4 heartbeats, murmur cut dead |

**Split staging.** The restorer's mist reverses into the absorber's arm (a thin trail still reaches the earth); the coat crumbles under their open palm. Both absorb: two threads.

**Cairn reveal:** ambient dips 1.5 s, a teal pin on the top stone runs down the stack (0 to 6 in 0.4 s), one struck tone sinking into a hum. Captions: "[Cairn hums]", "[Dark let go]", "[Dark drawn in]".

**Scope.** Must: first-Draw cairn trigger, restore mist and absorb stream on existing particles, aftermath props, Z00 blue grade, moon rim, look-back claim, five sounds. If time: S1 shared claim, split mist reversal, two-radius ring decal. Cut first: camera tweaks, ripple, flinch/freeze, light-area variant, boss claim. Never: faces, MetaHuman, Timeline.

## 9. Kit, teaching order, ghoul tuning

**Kit (see the 2026-12-10 amendment).** Solo and co-op P1 start with a torch and no weapon or shield, co-op P2 with sword and shield and no torch; Tana's sword and shield come to the player in the Z01 fight. The staff leaves the starter bag (Tana's prop, later a branch). The bow joins at W1. No mana, no ranged.

| # | Verb | Where | 2P |
|---|---|---|---|
| 1 | Move, look | The Snett | same |
| 2 | Hold Interact (take kit) | bedroll | own bedroll |
| 3 | Sprint | light-drop | same |
| 4 | Block | Slash windup | per player |
| 5 | Dodge | first slam | same |
| 6 | The Draw | the kneel: two icons, no words | both open |
| 7 | Swap | W1 | own bow |
| 8 | Lock-on, aimed shot | Z01 boar (cut first) | same |

**Ghoul tuning (PROPOSAL).** Jump-slam only as a 6-10 m gap closer, 1 in 5 and only after a long run (see the 2026-12-10 amendment), never from melee or as the first attack; 0.8 s crouch tell, rasp, ground marker where the target WAS; miss recovery 1.2 s. Close pool Slash, Punch, Headbutt. Cairn fight bag forced [run-in, slam, run-in]. Build note: choose the clip before Windup; one shared attack table (delete `Ch1Z03.GhoulAttacks`).

**Counts.** Solo: one ghoul, base HP. Co-op: still one ghoul, HP x1.6 (`PartyScaling`). Z03 and Z04 ghouls are kill-only. Kneel state is new (a Stagger variant): arms and head drop, hitbox off. HP floor 1 at the Z01 ghoul. Down: revive within 10 s; both down restarts the fight at the settle point.

**Cairn repel (AI).** Dark area: ghoul flinches ~0.4 s then flees AWAY FROM THE CAIRN for 1.5-2 s (new small `CairnRepel` volume; `Brain.Flee` flees the target, which is wrong). A cairn does nothing until lit. Repel beats a torch. If late, repel becomes a cosmetic ring plus "never attacks inside". The light-area freeze is spec only.

## 10. Art and asset list

Tint, decal, prop, material state or particle on existing models. No new bodies, no MetaHuman. Pilgrims are told apart by silhouette plus one accent colour, never a face.

- **Vein and scar:** one mask overlay, 2 patterns. Absorb draws a segment over 1.5 s; rest fades strong to faint; restore clears one strong to faint.
- **Tana:** charcoal coat, staff, torch on the hand bone; corruption stages use the vein shader. Scruff: pale cream, never recoloured.
- **Ghoul end states:** restore swaps to a pre-posed static seated prefab hidden under the tint fade, one button mesh. Absorb: residue decal plus a dissolve-shader coat over 6 s. The restored ghoul is a still figure (no AI, no line).
- **Cairns:** dark state teal with pulse and motes (mostly exists). The ice-white state, frost decal and rime are post-demo, not a Ch1 asset.

| # | Asset | Effort | Cut rank (1 first) |
|---|---|---|---|
| 1 | Accent colours and HUD constant | 0.5 d | never |
| 2 | Vein and scar shader | 1.5 d | never; 2 patterns is cut 8 |
| 3 | Dark-leaves VFX, one particle set for both | 1 d | never |
| 4 | Tana re-tint, staff, corruption params | 1 d | tint stays, staff cut 6 |
| 5 | Torch prop and hearth states | 0.5 d | never |
| 6 | Cairn dark state | 0.25 d | never |
| 7 | Ring decal at 6 m and 12 m | 0.25 d | cut 9 |
| 8 | Seated ghoul (Sit_Ground_Idle clip) plus button mesh | 0.5 d | cut 4 |
| 9 | Residue and crumbling coat | 0.5 d | cut 5 |
| 10 | Tally stick and inspect | 0.5 d | cut 7 (text only) |
| 11 | Scruff: existing dog, behaviours only, no new model | 0.25 d | never |
| 12 | Alma mantle | 0.5 d | cut 2 |
| 13 | Elias bedroll (ask first, one Blender run) | 0.5 d | cut 1 |
| 14 | AUTHOR: fixed Elias and Alma character models, concept art, unity-tools updates (asset ticket T-703; character docs T-702) | large | never |

The never-set is about 5.0 d against 5 working days: start 12-09. Deferred: MetaHuman, new bodies, garment tuning, facial animation, ice-white cairn, frost, Ch2 silhouette, stage-2/3 attunement art.

## 11. Plan to 2026-12-17

Bottleneck is author attention. Conflicts are with shipped T-684/685/686; perception stays and repel must slot into its states.

**Code superseded by D-139.** `Z00Torch.cs` (player torch choice) removed; the player hold-smother in `Z00Interactions.cs` (the director calls `Z00Machine.Smother()`); `Ch1Shrine` proximity lighting (gated); `StarterLoadout` (staff out, bow at W1); `Ch1Z03.GhoulAttacks` duplicate. `Z00Director.cs` is edited, not rewritten.

**Rank.** A doc-only (12-09/10); B small code; C medium code; D large (can slip).

| Day | Work | Gate |
|---|---|---|
| Wed 12-09 | Chunk 1 (docs). Start chunks 2, 3, 4, 6 | no contradiction text left in design/ |
| Thu 12-10 | Chunks 5, 8, 9 start | disjoint files |
| Fri 12-11 | Chunks 7, 12 land; first Draw playable solo | **checkpoint**: chunk 4 not green tonight means cut-1 warning |
| Sat 12-12 | Decision 3 deadline (evening): Draw works or plain-death fallback. Chunks 10, 11. Solo playtest, ad hoc | solo Z00 to cliff foot, no hard stop |
| Sun 12-13 | Fixes; split rules verified by unit tests | DrawState tests green |
| Mon 12-14 | Two-pad co-op playtest. STORY CODE FREEZE end of day | freeze |
| 12-15..17 | Human tickets, clean-PC build, submit | no story code |

**Cut order (top first).** 1 Draws at Z02/Z03/Z04 (Tier B); 2 Z06 knoll; 3 repel cosmetic, freeze to flat stagger; 4 ice-white and frost (already post-demo); 5 shared claim; 6 vein shader to a tint; 7 crumbling coat, seated animation (held pose, button pickup stays); 8 split VFX to data-only; 9 slam gap-closer; 10 boss Draw; 11 Z01 kneel Draw (plain death, trigger lights cairn). Never cut: anchor doc, fixed pilgrims, solo one ghoul, sprint unlock, tally stick text, concept.md:100 edit.

**Ticket-shaped chunks (12; one worker per wide chunk, no splitting).**

| # | Title | Acceptance | Depends |
|---|---|---|---|
| 1 | Doc amendments | concept.md:100, VISION, story, attunement-rules, ch1-plan (Bone Button), ch1-zones, creatures cite one anchor; no stale terms | none |
| 2 | Z00 follow-the-light | no player torch, Tana lights decoy and smothers, sprint at light-drop, spawn to crest <= 75 s, Z00Tests updated | 1 |
| 3 | Pilgrim pick | no creator; solo picks; co-op cannot pick the same; fallback by slot; old saves load | none |
| 4 | DrawState and kneel | per-player pips, scars, vein, not saved; kneel state; restore 3 s, absorb ~1 s; GuideBoss, Ch1Outcomes, GuideBossTests untouched; tests for solo and each co-op case | none |
| 5 | Cairn light and repel | dark until first Draw; teal 7FD6C8; rings 6 and 12 m; ghouls flee; works with T-686 states; later cairns light on approach | 4 |
| 6 | Ghoul tuning and counts | solo one ghoul, co-op +60%; slam 6-10 m; one attack table | none |
| 7 | First Draw beat | restored: wake, sit, button; absorbed: residue, coat; cairn; dry line | 4, 5 |
| 8 | Tana script as data | 28 lines, 3 name beats, cooldowns, variants | 3 |
| 9 | Tally stick | text, inspect, brand, solo and co-op variants, the Snett rename, Ansel stone | 1 |
| 10 | Staging and look | grade, moon rim, accents, look-back valley, optional S1 claim | 2, 3 |
| 11 | Boss Draw | restore and absorb at the kneel through DrawState, co-op split | 4, 7 |
| 12 | Power glue | pip strike x2 plus stagger, half-pip x1.5, scar debit, rest clears scar except S1, vein persists | 4 |

Chunks are created as tickets T-694 to T-701 (from their titles): T-694 chunk 1; T-695 chunks 4 and 12; T-696 chunk 3; T-697 chunks 2 and 6; T-698 chunks 5 and 7; T-699 chunks 8 and 9 plus exploration pacing; T-700 chunk 11; T-701 chunk 10.

**Unverified.** Code facts (`Ch1Shrine` proximity lighting, `Ch1Rest.Rest`, HP floor on the ghoul, T-686 perception states, join flow) are taken from the section writers, not rechecked. That the S1 to S5 rests exist as listed is unverified. All numbers are [guess] (ring sizes, ~1.0 s absorb, 35% heal, colours).

**Riskiest assumptions.**
1. The kneel state, DrawState and cairn gating land by the 12-12 checkpoint. Everything on the thesis beat hangs on chunk 4.
2. A rig-aware co-op picker is cheap. If not, co-op falls back to slot order.
3. A scar of -10% HP for a two-minute stretch is enough to feel absorb. It probably is not; the felt difference rests on the pip, the vein and the ring.
4. Repel and teal cairn visuals read without ice-white, and ghoul flee code does not fight the shipped perception states.
5. Art effort fits: the never-cut set is about 5.0 days against 5 working days, with no slack for the Blender run or the vein shader.

## 13. Co-op playtest checklist (two pads, 12-14, ad hoc, no QA run)

1. P2 spawns from frame one at Z00; both names heard; sticks match grain.
2. Each takes their own kit; one leaving does not hang the other.
3. Cairn fight: both get a run-in and a slam; the target switches.
4. Kneel: both prompts show; neither reads "I was locked out".
5. Both absorb: half a pip each, two veins, full scars.
6. One absorbs, one restores: target ends; restorer's hand plays out and they say "I still healed".
7. Both restore: ring 3 s, cairn 12 m.
8. Late partner (past 8 m): acts normally or sees the lit cairn.
9. Partner down at resolve: no pip, no recovery; revive still works.
10. Cairn lights once; ghouls flee; torch draws them.
11. S1 rest: scar stays until S2.
12. W1: each takes their own bow.
13. Z02: independent choices; Orrin line matches.
14. S5: Tana stops at the ring edge; both rest on own prompts.
15. Boss: both names; every outcome mix; look-back single viewport.
16. Solo pass: nothing waits for an absent partner.
