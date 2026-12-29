Role (D-190): Ch1 beat sheet and Draw rules, below STORY.md in authority. Matches `ch1-zones.md`, `ch1-plan.md` and `decisions.md` up to D-216.

# Lumb co-op story plan

Status: current as of 2026-12-22

> **CO-OP (D-176).** Co-op is a core pillar of game 1. It is switched off by default for now: `CoopTuning.EnabledByDefault` in `Assets/Game/Player/CoopTuning.cs` is `false`; set it to `true` to bring co-op back. The co-op code and its tests stay in the repo.

Fixed by the author: the Draw, Elias and Alma, Bleklund and the tally stick, cairn light rules, the restored and absorbed end states, the power economy, solo pick and co-op must-differ. Numbers are [guess]. Anything new is marked PROPOSAL.

## 0. Executive summary

**Premise.** A war ended in plague. The last city bargained: the wilds bear the decay for 100 years, then the city takes it back. The term is long over and the city kept extending it. Settlements that bear the decay send pilgrims. Two silent pilgrims, Elias and Alma, set out from Bleklund. They came to the river to fish and wake there hurt. A dog, Scruff, guides them. Tana, who has walked pilgrims to the cliff foot, is found late, sick, and becomes the boss. Question: what will you pay, and who pays for it? Co-op is core, solo is complete.

**The Draw in 6 lines.**
1. The pilgrim's one otherworldly power: handle the corruption in a KNEELING corrupted person. Nothing else.
2. Chapter 1 has four targets: the Z05 boss (Tana) and three mini-bosses, the cellar orderly (Z03a), the mine steward (Z04b) and the marsh walker (Z07c) (D-213). Downed ordinary ghouls also kneel for a weightless Draw (T-1099, section 6); cairn 1 has no Draw (T-846). No first Draw is forced or named: it depends on where the player goes.
3. RESTORE: hold Y 3 s, exposed. The corruption leaves outward into the land. The person lives. No pip; clears one scar, closes one wound, refills stamina. The land pays later (Ch4).
4. ABSORB (the target ends): X, resolves in about 1 s. The corruption goes into you. +1 pip (cap 2), one scar of -10% max stamina (cap 2), a vein segment.
5. Restore asks, absorb takes (concept.md decision 9). Leave: walk away.
6. Every cairn lights on approach and offers Rest. Its light repels ghouls from the start.

**Ch1 opening in 5 lines (D-165).**
1. Fade in from black on Elias and Alma lying injured by the river with no gear; rod, bait tin and creels lie on the bank. As they start to get up the tutorial line shows: "You are injured. Find a place to rest."
2. Scruff barks from the trees, unseen, then comes out with glowing amber eyes and leads to cairn 1, staying ahead but near; he barks only when the player strays from his path and stands on the side he wants them to go.
3. Cairn 1 lights on approach like every other cairn and is the first rest. It has no Draw, no black film and no Restore, Absorb or Leave prompt (T-846). A sword and a shield lean against it (D-182).
4. Scruff guides along the road; a killed ghoul kneels, and rises again unless a player ends it with a Draw (T-1099).
5. Tana is found sick against a cairn, transforms, the boss fight, the kneel and "Now."

### AUTHOR DECISIONS

| # | Decision | Status |
|---|---|---|
| 1 | Dedicated inputs at the kneel: X = absorb, Y = restore (hold), walking away = Leave. There is no heavy-attack input; attack and attack combo only. Attacks lock 0.5 s after the kneel starts so a swing cannot trigger it | DECIDED 2026-12-09 |
| 2 | Verb labels only: "Restore" (with a person as object, "Restore her"), "Absorb", "Leave". The power is "the Draw", never a button label. Never "Release", "Carry", "Take", "Kill" or "Finish her". No consequence hint and no moral or attunement tag; the first kneel shows a neutral control prompt (D-166, D-185). "Mend" stays a separate ability and the Draw owns Y only while a kneeling target is in range (D-140). From Ch3, Still-afflicted people use the same two verbs; a third outcome "Keep" is a Ch3+ world deed at an object, never a button or label. Reserved for Ch3+: Still, stilled, thaw, frost, rime, preserved | DECIDED (D-139, D-185) |
| 4 | A rest at S1 keeps the Draw scar; it clears from S2 | DECIDED 2026-12-09 |
| 5 | Solo and co-op both choose their pilgrim; once one player locks a choice the other cannot take it | DECIDED 2026-12-09 |
| 8 | Half pip (both absorb) spends as x1.5 and half stagger fill | Settled (D-140) |
| 10 | Tana's face: face paint and wraps on the existing head (D-140) | DECIDED 2026-12-09 |
| 11 | Ch1 wake in co-op (T-1034): each player sees their own close-up, wide shot and look-around in their own viewport on one shared clock, and both get control together. One skip hold ends it for both. Subtitles for cues with no clip are drawn once, full screen, above the black | [assumed] T-1034, 2026-12-24 |

## 1. Story spine and origin

**Origin is one object.** Bleklund, a dozen-house river village, sends one pilgrim "in a good year, two in a bad". Nobody says so. The tally stick (alder rod, BLEKLUND branded): inspect view (2 s) shows one DEEP crossed notch (year 100, "due") and about 50 shallower notches in another hand. Item text: "Half a tally. The city keeps the other." There is no secret past: origin is shown by an object, never narrated. No reason-for-walking line, ever.

| | 1P | 2P |
|---|---|---|
| Stick | one stick, a blank mark beside the notch ("room for a second"; not a death) | two sticks from one rod, grain matches, own glyph |
| First Draw | wherever you kneel first | section 6 |

**Chapters.**

| Ch | Journal line (PROPOSAL) | What pays off |
|---|---|---|
| 1 | "Reach the cliff foot." | The Draw; the figure or residue it leaves |
| 2 | "Climb. The arches are above." | Sense truth after a Restore of Tana, sense life after an Absorb; nothing at the switchback after Leave, because Tana dies when left (author 2026-12-26) |
| 3 | "Cross the rim. Do not stay." | Light-area cairns: light is the other way to stop |
| 4 | "Find the way up through the water." | Restore seeps back up; absorb shows in the vein |
| 6 | "Reach the gate. Decide what you will pay." | Gate takes one keepsake. Which keepsake is likeliest is OPEN for the author |
| 7 | "Face the Keeper. Pass the arch." | Stick halves meet |

**Carried from Ch1.** Scruff (taken after a Restore of Tana), the tally stick, the vein and the scar. Keepsakes given free pay off at the Ch6 gate. Rule: no beat needs a second body; in co-op the same beat becomes a conversation, never a lock.

## 2. The two pilgrims

Silent, unvoiced (wordless breaths and groans only). No creator. The one face close-up is the wake (decision T-983, 2026-12-24). They play identically: any mechanical difference implies a class.

| | Elias (male rig) | Alma (female rig) |
|---|---|---|
| Accent | rust-orange wraps, strap (no sash) | deeper blue-teal ~2F6F8F, NOT cairn teal 7FD6C8 |
| Silhouette | bedroll, round shoulders, wide stance | short hooded mantle, narrower |
| Stick | belt hook, left hip | neck cord |
| Draw arm | right | left |

**Names.** No name is spoken at the wake and the pilgrims have never met Tana (D-165). No spoken line in the build names Elias or Alma, and the UI shows their names only at the pick. NPC names are learned only when introduced (D-206). Whether Tana ever learns or says a pilgrim's name is OPEN for the author.

**Pick rule.** Solo: one-button Elias or Alma at the title, Elias default. Co-op: P2's picker shows the taken rig greyed and pre-selects the other; first confirm locks. Slot does not imply gender. Late join: P2 enters as the other pilgrim.

**Marks, on the drawing arm.** Scar: one pale raised line (cap 2), cleared at a rest or by a restore. Vein: dark thread from the palm, one segment per absorb, never cleared, neutral black-blue (not accent). Restore adds no scar or vein; its lean pales the skin slightly. Two players who chose differently look different at 40 m. Posture only: both Draws share one gesture (section 8); a partner who does not Draw turns and lowers the head.

## 3. World, folklore, home

- **Bleklund** remembered, never visited. Fire was safe three generations; the Shade learned to want hearths in the last two, the same fifty years as the extra notches.
- **Folklore:** a pilgrim "with the draw"; the road lights for one. Nobody lectures it. No NPC says "draw" outside the planned teaching pilgrim's lines, which are open.
- **Why light repels:** a lit cairn pushes corruption away. Nothing left there to want. Warmth and breath are the nearest living thing, so ghouls hunt torches, hearths and bodies.
- **Act 1 misread (spoiler guard):** the player concludes light is safe and good. Allowed in Ch1: "lights for", "repels", "it listens", W2 "It keeps." Forbidden: safe, holy, blessed, any NPC praising the light or a restore, frost, held tone. Ch3 completes the saying: "WHAT IT LIGHTS, IT KEEPS."
- **Who the player meets:** Scruff; the dying pilgrim (Z02, up to 4 short lines as a world subtitle, `PilgrimLines`); Orrin Pell (Z03 ruin); Tana (Z05); the three mini-bosses.
- **Planned NPCs, lines and names open (D-201 to D-208, placement provisional):** a pilgrim passing the other way (Z01 end), a gravedigger (Z02 spade grave), a waystation keeper (Z03 S3 rest), a kneeling pilgrim who teaches the Draw (Z04, before the ring; how they teach is open and they are not one of the four targets). Each gets a small set of lines, six words or fewer (D-205).

## 4. Tana and Scruff

Tana, mid-late 30s: tired, exact, never noble. She has walked seven pilgrim parties to the cliff foot and every walk cost her a mark. The players do not walk with her: they meet her already sick, at the end.

**Voice (hard).** Max 6 words. Fragments. States cost, not feeling. Never thanks, explains, apologises, asks, says "why" or "we", or gives a direction. Lines play once for the pair, subtitled, min 2.0 s. Line list: section 5.

**Scruff (D-165, T-807).** Comes out of the trees with glowing amber eyes, barks and leads to cairn 1, then is the Ch1 guide with freedom to explore. He never lunges and is never targetable. Tana waits at the arena.

**Boss.** Kneels at 1 HP. "Now." Restore: the black runs from her left arm into the ground, arm clears, one pale ring stays, 4 s silence, "Scruff." Scruff then goes to the players: a prompt lets a player take him (D-077: Restore only, no kill option; a taken dog follows through the Ch1 demo with no combat). Absorb: she ends, coat and staff stay, Scruff lies on her and is scared of the player (he cannot be taken). Leave: every living player walks out of the arena, "Scruff. Here.", she succumbs and dies, with no reward, scar or essence. The mid-fight offer stays open until a player chooses or strikes her again (author 2026-12-26).

## 5. Chapter 1 beat sheet and script

Protagonists never speak. **Every spoken line is six words or fewer; there is no fixed line cap (D-205).** Bark rules: never in combat, never twice, never a direction. No times are given: optional areas are taken in any order.

| # | Beat | Action and exact lines | 1P | 2P |
|---|---|---|---|---|
| 1 | Card | Chapter card over black: wind, a coal ticking. No lore | | |
| 2 | Wake | Black 1.5 s, then a 5.5 s close-up of the face (eyelids flutter, a groan), then a 3 s wide dusk shot of the pilgrim alone. `player_breath` | | both lie, P2 a little way downriver; own viewport, one clock |
| 3 | Get-up and look around | 5 s get-up, 4 s look around as the camera settles behind, then control after 0.3 s. Skippable by holding Tab or East. Scruff growls unseen 3 s after control | | control returns to both together |
| 4 | Injured | "You are injured. Find a place to rest." (tutorial text, 8 s). Limp, no sprint until a rest | | |
| 5 | Bark | 4 s after getting up, two barks from behind a tree | | |
| 6 | Scruff | 2.5 s later he comes out, amber eyes | | |
| 7 | Lead | 5 m ahead on an 8 m leash | | follows the nearest player |
| 8 | Stray | Barks only when a player strays 9 m off his path; stands on the path side | | |
| 9 | Bank | Rod, bait tin, two creels, set rods. Rod line: "Split cane. The line is still wet." Filleting knife by the basket | | own rod and creel |
| 10 | Path | Worn path up to the road, then to cairn 1 | | |
| 11 | Arrival | Cairn 1 in view | | |
| 16 | Cairn 1 | Lights on approach. Ordinary cairn: Rest only, no Draw | | |
| 17 | Gear | Road Sword and Plank Shield lean against it; Interact takes them (D-182) | | each takes own |
| 18 | Rest | Wounds close, stamina fills, journal opens | | each rests |
| 19 | Lessons | Sprint and stamina lessons now; inventory and weapon prompts as gear arrives | | per player |
| 20 | Road | Scruff leads on. Road glimpses: cart, boot, banner. Stone W1. Lone boar by the blood trail after the leave | | |
| 21 | Scruff's hollow (optional) | He stops at the treeline and whines. Lean-to, snuffed torch, letter "Left at first light." | one cache | per-player caches |
| 22 | Bow | In the hollow's hidden chest (D-175). Interact takes it | swap prompt once | each takes own |
| 23 | Z02 | Clean spring, river, bloom gate, two sleeping boars. Dying pilgrim on the road, NOT a Draw target: sit, take the token, or walk on. His lines: "Water. Please.", "Don't leave me cold.", "It was hers. Keep it warm.", "Take it. Someone should."; token gone: "Water. Please.", "Stay. Only a while." | alone | independent choices, each recorded |
| 24 | Z03 | Boars, S3 rest, ruin ghoul lured by a torch (kill, then Draw). Orrin Pell reacts to the Z02 deed (below) | | |
| 25 | Z04 | Ring of the dead. Three bodies (Bootlace, Whistle, Wooden horse), each a prompt row: Take it, Lay it back, Leave. No cairn and no enemy inside the ring (30 m); cairn S3d sits east of it. Scruff halts among the dead and looks, sits by the nearest undecided body, leads on | halt shared | each takes own |
| 26 | Z06 (optional) | Arch knoll, S4, one spider guard, lookout | | |
| 27 | S5 | Rest before the arena. One lit torch at the arena edge | rest | each rests |
| 28 | Boss | Tana sick against a cairn. "Hurt, and still walking." "Stay back. It's spreading." "Don't let him watch." Transform: "Hnh. Damn it." Phases: "Back." / "Not you. Not-- go." Kneel at 1 HP: "Now." Restore, Absorb or Leave as section 4 | | |
| 29 | Cliff foot, look-back (6 s, skippable after 1 s, one shared viewport) | Chain of teal cairns down the valley; restore rings wide, absorb narrow. Restore: cliff scar one band thicker, faint stain at the Z02 river, a warm point at S5 (optional). Absorb: rings narrow, new vein in the foreground, Scruff sits by the coat and staff. Mixed: absorb result, one vein hand and one clean hand. Leave: a dog by her coat, no figure, light gutters | | |

**Optional areas (unordered branches, `ch1-zone-briefs.md`).** Z01a pilgrim camp, Z01b ledge, Z01c sheepfold, Z02a cut-bank cave, Z03a plague cellar (the orderly), Z03b roof ledge, Z04a rim fen and bone pit, Z04b drift mine (the steward), Z06a tor chambers, Z07a to Z07c far bank (the marsh walker). Each mini-boss kneels and is a Draw target. None is needed to finish the chapter.

**Orrin Pell** (`ReactingPilgrimLines`, reads the Z02 deed): sat "You sat with the dying one."; token "You carry their token." / "Tin. Warm yet." / "Someone will ask for it."; walked on "You walked on from the dying one." (seven words, over the limit; to shorten with the script data pass); killed "You ended the dying one."; no deed "Another one on the road." / "Alone, it seems." A player with a death scar then hears `ch1.orrin.death.1` once, saved per player (`design/script.md` section 7).

**Silence list:** Z04 keepsakes, hollow letter, S3, the Draw itself (silence is spent twice: restore breath, absorb dead-cut).

## 6. The Draw: rules, shared choices, ledger

A kneeling corrupted person only: the four targets in section 0. Never standing enemies, never healthy people, no cairn, no ranged, no mana, no scar transfer. The one addition is the downed ordinary ghoul (T-1099): it kneels, Restore or Absorb with any weapon ends it, and left alone it rises after 12 s. That Draw gives no scar, no pip and no stamina refill, has weight 0 on the Corruption bar, is not shared, and pays essence the first time only.

| | Restore (asks) | Absorb (takes) |
|---|---|---|
| Input | hold Y within 3.5 m, 3.0 s; releasing early cancels | hold X within 3.5 m, 1.0 s; releasing early cancels, with no effect on the target (author 2026-12-27) |
| Exposed | whole hold; a hit resets it | 1.0 s |
| Target | wakes one breath, sits | ends: residue, empty coat |
| You | clears one scar, closes one wound, refills stamina, no pip | +1 pip (cap 2), scar -10% max stamina (cap 2), vein segment |
| Cairn ring | ~12 m | ~6 m |

**The kneel:** 2.0 s settle so both players get equal reaction time; nothing is timed until a player commits. Leave is walking 14 m away; in co-op both players must be 14 m out (open for review, D-187). At Tana, Leave is leaving the arena instead: every living player outside it (author 2026-12-26).

**Aim.** No need to face the target. With two in range, the one nearest the centre of the view is chosen, and it stays chosen for as long as a Draw button is held (T-1140).

**Resolution (shared decision window, D-187).**
1. After the settle, the first commit opens a window of 4 s [guess] for every present player (D-187 has it open right after the settle; the build opens it at the first commit). Each commits Restore, Absorb or Leave and sees the others' commit state. It resolves when all have committed or the window ends, so no player wins by reflex. The world follows Absorb if any player absorbed; every ledger records its own verb.
2. All absorbs inside the window resolve together.
3. Restore-only: the ring completes at 3.0 s.
4. Mixed: the restorer keeps holding over the empty coat, completes, gets recovery and records "restore". Let go early: no recovery, hesitation recorded.
5. A hit cancels only the one hit. Absorb in the last 0.5 s of a restore ring is locked out.
6. A player who commits after the window has closed is a witness; their record is "leave", which moves nothing.

| Case | Pips | Scar | Recovery | Target | Cairn ring |
|---|---|---|---|---|---|
| Solo absorb | 1 | 1 | none | ends | 6 m |
| Solo restore | 0 | clears 1 | yes | lives | 12 m |
| Both absorb | 0.5 each | full each, vein each | none | ends | 6 m |
| Mixed | absorber 1 | absorber 1 | restorer own | ends | 6 m |
| Both restore | 0 | clears 1 each | each | lives | 12 m |

**End states.** Tana: section 4. Mini-bosses (PROPOSAL, no prop built): a restored one sits where they worked and stays a still figure with no AI and no line; an absorbed one leaves residue and an empty coat there. Orderly: on the floor of his room beside the ledger. Steward: against the wall, tally book in his lap (absorbed: the book lies on the empty coat). Marsh walker: on the edge of the plank walkway, facing the peat dead. The end state appears within 1.5 m of where the boss knelt; if the spot is farther, it stays at the kneel position, turned toward the ledger or the peat dead, and the book goes with the steward. A mixed co-op result shows the coat.

**Ledger (per player).** Fields: deed, gesture (restore, absorb, leave, hesitated), role (resolver, split, echo, witness), weight, pips, scar. A deed records what you did, not what the world did, so an echo records full weight on their own ledger. Attunement: absorb leans Shade, completed restore leans toward the Still, weight 1 small, 3 quest and 8 boss, skip and hesitation 0 (`attunement-rules.md` section 2). Ch1 gives at most 11 of 65 points.

**Solo:** same kneel and gestures; solo absorb takes the full pip and scar.

## 6b. Power economy and balance spec

Built in `Assets/Game/Draw` (`DrawState`): pips, scars, vein segments, ledger. Scars and veins are saved (`ScarsSection`); pips are not. A pip is spent on the next hit of 38 damage or more (`CombatTuning.PlayerBigHitDamage`): x2 and a full stagger meter, or x1.5 and half for a half pip. Lighter hits never spend it. A cairn rest clears Draw scars except at S1, keeps pips, and leaves the vein. Players have wounds, not a health pool (D-172): limit 3, no regeneration, a rest closes them.

**Per Draw target.** Pips and scar arrive at whichever target the player kneels at first, in any order. The spec is per target, not per zone.

| Target | Absorb | Restore | Next rest | Mixed 2P |
|---|---|---|---|---|
| Orderly (cellar) | +1 pip, scar 1 | wound closed, ring 12 m | cellar exit stone | absorber pip and scar; restorer recovery |
| Steward (mine) | +1 pip, scar 1 | wound closed, ring 12 m | lift chamber | same |
| Marsh walker | +1 pip, scar 1 | wound closed, ring 12 m | ferryman's hut | same |
| Tana (840 HP; 1344 in 2P) | +1 pip, scar into Ch2 | wound closed | chapter end | same |

**What the build cannot differentiate (plainly).** Restore's recovery is worth little when a rest is near, and a player who takes no optional area meets their only Draw at the end of the chapter, where neither verb changes a Ch1 fight. A pip only matters to a weapon that can hit for 38 or more. The felt difference is the scene, the cairn ring, the vein or clean arm, and the figure or residue.

**Knobs, per target:** pip payoff (raise if absorb share is under 40%, lower over 80%); restore value (raise if restore share is under 20% or players say it does nothing); scar (-10%, cap 2; lower if players skip rests).

**Failure modes:** absorb dominates (fix restore value first, never raise scar); half pips dead weight; a pip that never spends on a light weapon.

**After the demo:** boss abilities per ledger (absorber Life, restorer Truth); pip cap grows per chapter; cairn-lit weapons at light-area cairns with a cost.

## 7. Exploration and pacing

- **Scruff is the guide.** He leads along the road and follows the nearest player. He barks when a player strays, never states anything, and has no timers, so exploring is free.
- **Voices of direction:** the horizon glow and the black cliff scar (far side, never on a branch), waymark stones W1 to W5, the worn pale road, lit cairns, Scruff. Test: from any 10 s standstill at least one is on screen, else add a stone.
- **Branches:** optional areas with a cue from the road, a cue at the entrance and a payoff; exit downstream of the entrance; a rest at each anchor (`ch1-zones.md` 2026-12-20).
- **Cairns as waypoints:** every cairn lights when a pilgrim comes near and offers Rest. Its ring takes the radius of the last completed Draw (default 6 m, cosmetic). Z04 has none inside the dead ring.
- **Staying together by cost:** the road and the cairn (scar clearing is per pilgrim at the ring) are the leash; no tether code.

## 8. Staging and audio-visual language

**Grammar.** Control is never taken (only the opening wake and the look-back). Story beats claim one viewport (optional). The anchor is the brightest thing in frame: the cairn from S1. Pilgrims readable from behind by accent colour plus moon-blue rim. Posture only, no faces.

| Source | Colour and behaviour | Ghouls | Means |
|---|---|---|---|
| Moon | 9DB4CC, still | indifferent | nothing is helping |
| Torch | warm ~FF9A3C, ragged flicker | lean toward it | someone is spending something |
| Cairn, Shade area (all of Ch1) | 7FD6C8 (CairnGlow), breathes on the 8 s pulse, motes, ring ripple | flinch and flee | corruption dissolving pushes corruption away |
| Cairn, Still area (Ch3) | ~E6F2FA ice-glass, perfectly still, hard ring, frost, held tone | stop dead and rime over | light holds things still |
| The Draw | vein near-black, branching; restore mist grey-black thinning to ground | n/a | the one otherworldly act |

Rule: corruption always moves away from a cairn and toward a torch. Fire flickers, teal breathes, ice is still. Teal is never used for anything else.

Both Draws use the same Mesh2Motion gesture, Spell_Simple Enter, Idle, Exit; only colour and VFX differ (D-141). Tana kneels with Kneeling_Tired and stands with the author's Standing.fbx. Ghoul-type mini-boss kneel is Kneeling_Tired, a restored one sits with Sit_Ground_Idle. In co-op both players can Draw together; the witness pose is only for a player not Drawing.

| | Restore | Absorb |
|---|---|---|
| Corruption | thins, runs down into the ground, flows outward the way it came | streams into the forearm in ~0.4 s; vein climbs; HUD shows a notch |
| Camera (cuttable) | dolly down 0.3 m, FOV -4 | 80 ms hitstop, FOV +3 |
| Sound | murmur fades over the hold, near-silence, one exhale | swallowed thud, sub-tone, 4 heartbeats, murmur cut dead |

**Split staging.** The restorer's mist reverses into the absorber's arm (a thin trail still reaches the earth); the coat crumbles under their open palm. Both absorb: two threads.

**Cairn reveal:** on approach, a teal pin on the top stone runs down the stack (0 to 6 in 0.4 s), one struck tone sinking into a hum. Captions: "[Cairn hums]", "[Corruption lets go]", "[Corruption drawn in]".

Never: faces, Timeline.

## 9. Kit, teaching order, ghoul tuning

**Kit (D-182).** Every player starts gearless. The Road Sword and Plank Shield lean against cairn 1; the filleting knife is the fallback. The bow is in the chest in Scruff's hollow (D-175). The staff is not a player weapon. No mana.

| # | Verb | Where | 2P |
|---|---|---|---|
| 1 | Crouch, sneak | Z02 sleeping boars | per player |
| 2 | Block, dodge | first enemies | per player |
| 3 | Swap, aimed shot | after the bow | own bow |
| 4 | The Draw | any kneel, in any order: verb prompts only. The planned teaching pilgrim's role is open | both open |

**Ghoul tuning (PROPOSAL).** Jump-slam only as a 6 to 10 m gap closer, 1 in 5 and only after a long run, never from melee or as the first attack; 0.8 s crouch tell, rasp, ground marker where the target WAS; miss recovery 1.2 s. Close pool Slash, Punch, Headbutt.

**Counts.** Co-op: still the same bodies, HP x1.6 (`PartyScaling`); optional encounters scale by players present. Downed ghouls kneel for a Draw (section 6). Down: revive within 10 s; both down restarts at the rest.

**Cairn repel (AI).** Shade area: ghoul flinches ~0.4 s then flees away from the cairn for 1.5 to 2 s. Repel beats a torch.

## 10. Art and asset list

Tint, decal, prop, material state or particle on existing models where possible. Pilgrims are told apart by silhouette plus one accent colour, never a face.

- **Vein and scar:** one mask overlay, 2 patterns. Absorb draws a segment over 1.5 s; rest fades strong to faint; restore clears one.
- **Tana:** charcoal coat, staff, torch on the hand bone; corruption stages use the vein shader. Scruff: pale cream, never recoloured.
- **Mini-boss end states:** a pre-posed seated figure hidden under the tint fade (restore); residue decal plus a dissolving coat (absorb).
- **Cairns:** teal with pulse and motes. The ice-white state, frost decal and rime are Ch3.

| Asset | Notes |
|---|---|
| Accent colours and HUD constant | |
| Vein and scar shader | 2 patterns |
| Corruption-leaves VFX | one particle set for both verbs |
| Tana re-tint, staff, corruption params | |
| Torch prop and hearth states | |
| Cairn ring decal at 6 m and 12 m | |
| Seated figure and residue, three mini-bosses | |
| Tally stick and inspect | |
| Scruff | existing dog, behaviours only |
| AUTHOR: fixed Elias and Alma character models | T-703; character docs T-702 |
