# Combat

Status: draft as of 2026-12-16. Sections 1 to 4 describe what is built (read from code). Sections 5 to 7 are the author's goals and the decisions still open. Nothing in section 6 is built.

## 1. Goals (author, 2026-12-16)

1. Clean, clear movement.
2. Solid, precise, readable hitboxes.
3. Mechanics that work and are hard but clear and fair.
4. Positioning, timing and strikes feel important when they land.
5. Player camera angles and weapon and model position and rotation look and feel correct.
6. A wound feels bad: a boar hit would hurt in real life and the player would not move as well. Adrenaline and "fight like a maniac" effects belong in the passive tree, not in the base game.

Vision limits (weapon-types.md): depth over breadth, hard fair stamina-and-timing combat, short readable fights, no loot treadmill.

## 2. Player (built)

Source: `Assets/Game/Combat`, `Assets/Game/Player`.

- **No health pool.** The player carries wounds (section 6): 3 before being downed (`CombatTuning.BaseWoundLimit`), raised by the passive tree. No regeneration; a cairn rest closes every wound. No health bar: a row of wound marks sits above the stamina bar (`WoundHud`).
- **Hit reaction.** Every hit that lands staggers the player (section 6) and pushes them back. Any wound darkens the screen edges with a breathing pulse that deepens with each wound; the heartbeat plays on the last wound, fades out in 0.3 s while pause, character menu, loot window, dialogue card, journal or death overlay is open, and settles to 35% of its volume after 4 s out of combat (full again on the next hit). Hit feedback is hit-stop (halved for the player), camera shake and a spark.
- **Light attack.** Windup 0.12 s, active 0.10 s, recovery 0.25 s, damage 12, stamina 8. The sword chains three steps and can cancel into the next once recovery is 65% done. Fists jab then cross. Torch swings two steps. There is no heavy attack.
- **Dodge.** 0.55 s, invulnerable for the first 0.33 s, 0.25 s cooldown, stamina 12.
- **Stamina.** Maximum 100, regeneration 35 per second after 1.0 s without spending. Sprint drains 15 per second.
- **Guard.** A shield stops all damage and costs 1 stamina per damage; a weapon guard passes 50% and costs 1.5 per damage. Running out of stamina breaks the guard and stuns for 0.8 s. Guard arc is 100 degrees either side. Guarding halves move speed.
- **Parry.** The window opens on a fresh guard press: 0.20 s (0.12 s against bosses). Only parryable attacks. It staggers the attacker for 2.5 s (plus 0.5 s for bosses) and opens a riposte (starts 0.3 s after, lasts 1.8 s) that does 2 times damage, range 2 m, 60 degree arc.
- **Boss telegraphs (T-899).** Each Guide boss attack has its own clip, ground tell and windup cue (`BossTells`, per-attack table in `ch1-plan.md`). The clip is time-mapped with `EnemyAttackTiming.ClipTime` so the strike frame lands at windup end; Sweep, Overhead and Lunge draw a ground shape covering the hit shape for the whole windup along the aim latched at windup start; unparryable attacks use a different tint (`BossTuningData`). A phase change mid-windup cancels the strike. `GuideBoss.Attacks.cs` holds the attack code.
- **Hitbox.** A `HitShape` (capsule segments in a bone's rotation and position, sizes in metres) that `Hitbox` sweeps between frames in sub-steps (at most one radius of travel per step, capped at 16). The player's shape is one capsule from the grip to the tip of the held weapon model (both ends for a spade held mid-shaft; forearm to knuckles for fists), radius 0.15 m (`PlayerWeaponShape`, `CombatTuning.WeaponHitRadius`), stretched along the blade to at least 0.6 x the weapon's reach (`CombatTuning.WeaponHitReachShare`) so a short knife still reaches. Each target is hit once per swing, on the hurtbox closest to the weapon axis. The contact point comes from `Collider.ClosestPoint`; a wall between the attacker's chest and the contact blocks the hit. A swing with no weapon model or rig falls back to a forward thrust capsule the length of the weapon reach.
- **Hurtboxes.** Trigger capsules per body part (torso, head, arms, legs) on layer 29 (`Hurtbox`), built from the humanoid rig for the player and the ghoul (`HurtboxRig`), and as head plus body for the boar, spider and stag (`CreatureHurtboxes`). A body with hurtboxes is only hit on them; anything else is still hit on its collider. The part hit is passed to `HealthComponent.TakeHit`.
- **Weapons.** `WeaponCatalog` has sword (reach 1.2) and bow (2.5). The staff is not a player weapon; only the guide boss uses the staff clip (`AttackPlan.Staff`). The bow repeats one swing with no dedicated animation. Torch and fists are loadout overrides. More types are planned in `weapon-types.md`.
- **Hit feel.** `HitFeel` scales hit-stop, camera shake and spark by damage and by outcome (hit, block, parry, guard break, failed parry, kill). Constants are in `CombatTuning`.
- **Camera.** Third person with a combat blend, target lock, boss framing and co-op split screen (`ThirdPersonCamera.*`, `CombatCameraBlend`). Exploration sits close to the shoulder (2.2 m) so it feels immersive; combat blends out to 6 m so the player sees more and large enemies or surfaces do not fill the screen.

## 3. Enemy rules (built)

Source: `Assets/Game/Enemies`, `Assets/Game/Creatures`. Design: `creatures.md`.

- **State machine.** Idle, Suspicious, Investigate, Approach, Windup, Attack, Recover, Retreat, Stagger, Enrage, Flee, Asleep, Kneel, Downed, Dead.
- **Fairness.** Every attack has a readable windup. The minimum is 0.4 s (`MinEnemyWindup`) and 1.0 s when the attacker is off screen. A parryable windup shows an eye glow and a sound cue; an unparryable one shows a faster, larger cue.
- **Damage.** 25 to 40 per hit, so two to three hits kill the player. Armor reduces damage by 150 / (150 + armor).
- **Attack tokens.** At most 2 enemies commit at once. Swings start at least 1.2 s apart. The token holder is exposed during its 1.0 s recovery. Enemies in range hold and orbit until granted a token. Never more than 3 to 4 attacking at once (D-058).
- **Stagger.** A stagger meter (capacity 30) fills from hits and empties after 2 s idle at 10 per second.
- **Enrage.** At 30% health an enemy telegraphs for 0.8 s, then moves 1.4 times faster (spider 1.2) with at least 1.2 s recovery.
- **Perception.** Sense circle (crouching 5 m, walking 10 m, running 15 m), vision cone 110 degrees (2.5, 5, 8 m). Territorial mobs ignore the player until provoked. Group alert radius 12 m.
- **Co-op.** A second player adds health and at most one extra enemy in groups of 3 to 5.

## 4. Enemy types (Chapter 1, built)

| Type | Health | Behaviour |
|---|---|---|
| Shade ghoul | 110 | Orbits at 3.5 m and 0.4 m per second. Windup 0.8 s, active 0.15 s, recovery 1.2 s. Attacks: slash, punch, headbutt. Drawn out by light and heat. A kill puts it Downed; it rises after 12 s at half health (3 s eye flicker first) unless a player holding the gravedigger's spade hits it. The Z01 cairn ghoul ends in a Draw at the kneel. |
| Wild boar | 95 | Family by spawn index: male, female, young. Adults take tokens and orbit fast (4.2 m per second at 7 m). Tell: snort, hoof scrape, head-low freeze of at least 1.5 s. One straight charge at speed 10; it turns at 60 degrees per second and stops turning 0.5 s before launch. Chases faster than the player's sprint. Young keep behind the adults and attack rarely (15%). Roots or sleeps at a fixed spot. |
| Spider | 90 | Lone stalker. Orbits at 5 m with a bias toward the player's back and claims a token only when 60 degrees or more behind, or after 8 s. Backs off if the player faces it within 10 m. Pounce windup 0.8 s in Chapter 1 (0.45 s in the Aquifer), lunge speed 9. |

Later chapters' roster is in `creatures.md` section 4.

## 5. Open problems found in the code

1. Fixed 2026-12-16 (section 6): a hit on the player staggers, recoils and wounds.
2. The bow has no dedicated melee animation. There is no heavy attack by decision: weapon animation rules are no heavy attacks and no flashy spins (author).
3. Fixed 2026-12-16: the combat arena (section 7) fights one enemy type in isolation.
4. Fixed 2026-12-16 (Q6): hit volumes are shaped capsules on the weapon or limb and `Hitbox.Measured` reports each hit. The sizes are first guesses and are tuned in the arena.

## 6. Wound system (built 2026-12-16, not yet run)

Replaces the health pool (Q1 to Q4, D-172). Source: `WoundLedger`, `WoundPenalty`, `HitStagger`, `MendRules` in `Assets/Game/Combat`; `PlayerController.Wounds.cs`; `MendAbility` in `Assets/Game/Draw`; `WoundHud` in `Assets/Game/Hud`. Every number below is a first guess, tuned in the arena panel.

- **A wound.** A hit that gets through guard and armour at size 4 or more (`WoundMinimumHit`) is one wound at the body part struck, whatever its size: legs, arms, or torso (a head hit counts as torso). Every Chapter 1 enemy hit is 25 to 40, so every unguarded hit wounds; a blocked hit that passes less than 4 does not. A burn does not wound.
- **Downed.** At the wound limit the player is downed (the existing death and respawn flow). Base limit 3 (`BaseWoundLimit`). The stat is `WoundLimit` (it replaced `MaxHealth`): +1 wound per 2 Vitality, +1 from the Scar Tissue node. Armour pieces that gave health give stamina instead; Knoll Plate lost its health bonus.
- **Penalties per wound, by site** (they stack, floor 40%):
  - Leg: movement 15% slower, stagger 25% longer.
  - Arm: swing damage 15% lower, wind-up and recovery 12% longer.
  - Torso: stamina recovery 25% slower.
- **Stagger (Q4).** Every landed hit staggers for 0.15 s (smallest) to 0.6 s (hit size 25 or more): the swing is cancelled, no new attack starts, movement drops to the stumble speed and the hit animation plays. A hit under size 18 recoils the player at 2 m per second; a bigger one knocks back at 7 m per second. Only a dodge ends a stagger early. A blocked hit that does not wound does not stagger.
- **Falls.** A fall beyond the safe height lands as leg wounds, one per 20 points of the old fall damage.
- **Closing wounds.** A cairn rest closes all of them. A Restore closes one (it replaced "heals 35%"). Mend moves one (below). Nothing regenerates.
- **Mend (Q3, D-140).** Mend (F, or north button, outside a Draw) takes the newest wound: 25 stamina, 20 s cooldown. Alone, the wound becomes a scar on the Mender (cap 2, cleared at a rest or by a Restore). With a partner within 3 m who can carry one more wound without being downed, the wound is held out for 4 s: the partner presses Mend to take it as their own wound at the same site; if they let it pass it settles as a scar on the Mender, or stays a wound if the Mender is at the scar cap. A scar cuts maximum stamina by 10% (it was maximum health).
- **Wake.** The Chapter 1 wake starts the player with one torso wound (`Ch1Wake.Wounds`).
- **On screen, Mend tile.** Each player's Mend tile (built in `WeaponPanelBinder.MendTileState` from that player's `MendAbility`, with their own glyph) shows: on cooldown a radial sweep and whole seconds left; scars left as `DrawTuning.ScarCap` minus Scars pips; dimmed with a one or two word reason from `MendRules.Begin` (No wound, Winded, Scars full); while a wound is held out the Mender's tile counts the offer seconds left and the partner's tile pulses with "Take wound".
- **On screen.** `WoundHud`: one mark per wound the player can carry, filled and coloured by site, with the sites named beside it. The arena overlay lists each site and what it impairs.
- **Not built.** No wound decals on the body, no limp or guard-arm animation, the Clear's "scars cost half", Mend as a deed, and adrenaline effects (passive tree, later).
- **Realism target.** Realistic consequences, still fun, and replay value matters more than fun: a hit must matter and be learnable, so a run is won by reading and positioning, not by luck.

## 7. Combat QA arena (built 2026-12-16, not yet run)

Goal: rapidly test and iterate combat for feel and fairness. Code: `Assets/Game/Sandbox/Arena` (editor only, `#if UNITY_EDITOR`, namespace `Lumb.Sandbox.Arena`).

1. **Arena scene.** `Lumb/Debug/Open Combat Arena` opens `Assets/Game/Sandbox/Arena/CombatArena.unity` and builds it on first use (one `ArenaBoot` object). The scene is never in the build settings, so it does not ship. `ArenaStage` builds a flat pad, the player and the enemies 5 km from the origin. Enemies are spawned through `Ch1EncounterMember`, the same code the Chapter 1 road uses.
   - Encounters are JSON files in `Assets/Game/Sandbox/Arena/Encounters`: `lone-ghoul`, `lone-boar`, `boar-family`, `spider-ambush`, `spider-regular`. Spider ambushes: `spider-ambush` (behind, 2.5 m), `spider-ambush-side`, `spider-ambush-ledge` (on a 1.6 m ledge), `spider-ambush-hide` (behind a low cover block, unseen because the cover blocks the line), `spider-hang-headdown` and `spider-hang-upsidedown`. Ground, side, ledge and hide ambushers leap (`SpiderLeap`) with the spider model's own Jump clip (`EnemyClip.Pounce`, unparryable): the crouch is the pounce windup, the clip's air portion plays across the arc to 1 m in front of the player, and the strike opens on landing. An ambusher is hidden unless the player's camera sees at least half of its model (`ModelVisibility`: sample points through the model bounds, on screen and not behind solid colliders); cover or being off screen keeps it hidden. Hangers drop (`CeilingDropper`): they fall toward the player playing the same Jump clip, turn right way up, and the strike opens on touchdown, so damage comes from the first contact. Encounter fields: `ambushFrom` (`ground`, `ledge`, `hide`, `hangHeadDown`, `hangUpsideDown`) and `ledgeHeight`. An ambusher the player's camera sees (see below) drops its ambush and fights as normal, and so does one that has finished its first strike. Fields: name, title, weapon (`sword`, `bow`, `staff`, `fists`), player start, and per enemy species, role, boar role, ambush, position and yaw.
   - Keys: F5 restart, F6 and F7 previous and next encounter, F8 next weapon, F4 enemy strike shapes, F9 tuning panel, F10 overlay, F11 movement trace, F12 bot.
2. **Live overlay** (`ArenaOverlay`, with `HitboxDebug`). The overlay and the player and collider wireframes start off (F10, or the `hitboxes` command). The enemy strike shapes, the part that attacks, start on and have their own toggle (F4, or the `attackshapes` command). The camera locks onto whichever enemy is winding up or striking (`ArenaAutoTarget`), as the game's target lock does. Hit shapes coloured by phase (yellow wind-up, red active, blue recovery, orange idle), the swept volume of the last strike, hurtboxes (cyan), the weapon tip trail, the contact point, the wall ray from the attacker's chest, the guard arc, and per enemy a reach ring (red) and an engage ring (yellow). The panel lists each enemy's state and telegraph timer and the last 8 hits.
   - Per hit (`ArenaHitLog`): part, outcome, damage applied, weapon axis to hurtbox distance, tip to target distance, victim angle, sub-steps and largest gap, and for a hit on the player the clip time of contact against the scrubbed strike time and the telegraph length. Per swing: whiffs and near misses.
   - Telegraph flags (Q5, `ArenaTelegraph`): `NoTelegraph` when no visible wind-up came before the hit, `TooShort` when wind-up start to contact is under the minimum reaction time (0.4 s, tunable). A spider ambush lunge is marked `Ambush` and not counted as unfair. Nothing is flagged for being off screen.
3. **Tuning panel** (`ArenaTuningMenu`, a `TweakMenu`). Minimum reaction time, enemy speed, weapon and fist hit radius, and the wound and stagger values of section 6. "Copy values to keep" puts the values on the clipboard and in the log; they are then written into `CombatTuning` by hand.
4. **Camera and weapon shots.** The `combat-shots` QA scenario stands the player 2.5 m from a held-still ghoul and captures the melee, lock-on, block and swing (bow: draw) cameras for sword and shield and bow.
5. **Bot runs** (`ArenaBot`, `ArenaBotRun`). The bot plays through a virtual gamepad with one fixed policy: close in, attack, block late in a wind-up with a shield or dodge without one, keep 7 m with a bow. F12 toggles it in the arena. Headless: the `CombatArenaBotTests` play-mode fixture (not in the playtest command; name it in `-testFilter`) fights every encounter 5 times with sword and with bow and writes win rate, time to kill, wounds and hits taken and unfair hits to `Logs/CombatArena/<encounter>-<weapon>.json`.
6. **Movement trace** (`ArenaMovementTrace`). Speed and turn-rate plots of the last 600 frames, with peak speed, mean speed while the stick is held (the movement cost of a wound), turn snaps above 1080 degrees per second, and the delay from input to moving and from release to stopped.

QA (`Assets/Game/QaScenarios/Combat`, suite `combat`): `combat-<encounter>` runs one encounter per scenario (one for each file in `Sandbox/Arena/Encounters`), `combat-shots` runs the camera presets. Each encounter gives start, telegraph, strike and contact shots, each also from an enemy camera (`ArenaEnemyCamera`, a third-person camera behind the attacking, else nearest, enemy looking at the player; it never feeds enemy perception, which stays on the player's camera) and each clip recorded from both views; the camera presets add one enemy-view shot per weapon. Each encounter gives start, telegraph, strike and contact shots with the enemy strike shapes drawn and the rest of the overlay off (one clip in animated runs) and checks that the enemies loaded, that a hit reaches a standing player and that no hit carries an unfair telegraph flag. `proof-combat` and `proof-combat-shots` produce the same captures as proofs under the attack animation node of the enemy shot and `anim-player-male-combat`.

## 8. Open questions

Answers are recorded here as they are decided.

- Q1. Decided 2026-12-16: wound sites with specific penalties.
- Q2. Decided 2026-12-16: the player is downed at the wound limit; the passive tree raises the limit. No health pool.
- Q3. Decided 2026-12-16: Mend turns one active wound into a scar on the Mender: the wound's penalty goes, a small lasting one stays (cap 2), cleared at a rest or by a Restore. With a partner, the partner may take the wound instead. Built (section 6); the health-based numbers are gone from `attunement-rules.md` and the code.
- Q4. Decided 2026-12-16: realistic but fun, replay value over fun. Every hit staggers the player briefly, scaled by hit size (a boar charge staggers longer and knocks back). Only a dodge cancels a stagger early. Built (section 6); durations are tuned in the arena.
- Q5. Decided 2026-12-16: the arena flags (1) a hit with no visible telegraph and (2) a telegraph shorter than the minimum reaction time. A hit from off screen is not flagged separately, because the threat compass arrows already cover it (the spider ambush is the intended exception). Dodge gives invulnerability frames and a guard facing the hit always prevents or reduces damage, so those are rules, not fairness flags. Minimum reaction time: open, tuned in the arena (today 0.4 s, 1.0 s off screen).
- Q6. Decided 2026-12-16 and built: shaped hit volumes instead of spheres, in the five steps the expert review listed.
  - Built: (1) pure `HitShape` queried by `Hitbox` and drawn by `HitboxDebug`; (2) hurtboxes on their own layer with per-part capsules, the part hit reaching `HealthComponent`; (3) the player weapon capsule from grip to tip, swept in sub-steps, contact from `Collider.ClosestPoint`, wall ray from the attacker's chest; (4) enemy shapes per attack clip in `EnemyHitShapes` (ghoul right forearm and claw for slash and punch, both for the jump slam, skull for the headbutt; boar head and tusks; spider fangs and both forelegs; stag head and antlers); (5) the reach sphere, the 1 m downward capsule and the animation-event hit window are deleted.
  - Kept: attack timers as timing authority, clip scrubbing, `HitRegistry`, the `TakeHit`, parry and `HitFeel` pipeline, the boar body capsule.
  - Not converted: bosses and creatures outside Chapter 1 keep one explicit sphere or a forward thrust capsule through the same `HitShape` path.
  - Per hit `Hitbox.Measured` gives: weapon or limb axis to hurtbox distance at contact, tip to target distance, sub-step count and largest gap, victim angle with the block or parry outcome, part hit. Per swing `Hitbox.SwingMeasured` gives the hits and the closest miss (a near miss is a whiff within 0.15 m). The arena adds clip time of contact against the scrubbed strike time.
- Q7. Decided 2026-12-16: every Chapter 1 enemy type needs arena coverage: ghoul, boar (and family), and spider (the stag was cut in T-901). The spider must show both the sneak and ambush and regular combat.
- Q8. Decided 2026-12-16: the arena is a dev-only editor scene, not part of the shipped game. QA uses it to generate static and animated scenarios and proofs (shots and video through the existing `QaScenarios` and `ov proof` flow).

## 9. Weapon families and shield profiles (T-895)

- Weapons carry a family. Sword and falchion share the sword combo; dagger and shortsword share the Stab chain; axe and mace keep their own chains. Light attack profiles are first guesses in `CombatTuning` (falchion 11 damage, shortsword 9, dagger 7, axe 14, mace 15).
- Each shield id has a profile: the standard shields keep the 0.20 s parry window and 1.0 stamina per damage; the Small Shield opens 0.28 s and costs 1.5; the Heater Shield opens 0.12 s and costs 0.6. Parry and block read the equipped profile. No shield bash is exposed.
- The held model comes from one table, gear item id to `WeaponModels` spec.
