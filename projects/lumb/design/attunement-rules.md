# Deeds and Attunement Rules

Status: draft 2026-12-06 (D-086 to D-091). Diagram: design/attunement-diagram.html. Numbers marked [guess] are starting values to playtest, not decisions.

## 0. Common language

One set of words for design, docs and players. Player-facing text uses the right-hand column only.

| Idea | Player word | Notes |
|---|---|---|
| Light state or attunement | **the Still** | Design term: light. "Still-attuned", "a Still zone". |
| Balanced state or attunement | **the Clear** | Design term: balance. |
| Dark state or attunement | **the Shade** | Design term: dark or shade. The enemy is a Shade ghoul. |
| What the player becomes through deeds | **attunement** | Replaces "lean". Never shown as a number or meter. |
| Deeds | **keep / change / return**, and **leave** for skip | Matches the tithe and dying pilgrim choices. |
| Attunement matches the zone | **resonance** | |
| Attunement does not match the zone | **dissonance** | Aversion is kept for emotional reactions, such as NPC lines. |
| The slow pull of every region toward an extreme | **the drift** | The world's own word. |
| The sudden knock-on from a deed | **a shift** | The cost lands elsewhere. |
| The total being carried | **the debt, what is owed** | |

Rules for wording:
- Player-facing line for the equal-builds idea: "The Still and the Shade rise and fall. The Clear stays level." Never "equal on average" or "different in shape" in menus or the pitch.
- Menus, tutorials and the pitch never use: ledger, stasis, lean, mismatch, conserved debt.
- Light, balance and dark stay as design terms in docs.
- Choices are never labelled. NPCs and the world answer in their own words.
- Player text calls the enemy "a ghoul" or "a Shade ghoul", never "a Shade" alone. "The Shade" always means the attunement or the zone.
- Say "the only state where life can continue" for the Clear, never "the only healthy state", so it does not read as the good one.

## 1. Principle

The three attunements (the Still, the Clear, the Shade) are equal builds. They are equal in average strength and different in shape. Style and feel are the variant, not power. The Still and the Shade swing between high and low. The Clear stays level.

## 2. How attunement is earned

- Only deeds move it. No points, no toggle, no meter, no respec of attunement (attributes can be moved at an obelisk, section 6). Choices are never labelled in the UI.
- Three kinds of deed leave a mark: keeping (the Still), changing (the Shade), returning (the Clear). Leaving is always valid and moves nothing.
- Weight [guess]: small deed 1, quest deed 3, boss or big deed 8.
- Attunement [guess]: the kind holding at least 60% of the total weight. Below that, it stays where it was.
- Stages [guess]: the body changes at 10, 25 and 50 points. No stage 3 before Ch4.
- Only a rare, costly atonement reverses a mark.

## 3. What each attunement gives

| Attunement | Benefit | Cost |
|---|---|---|
| The Still (light) | Stronger defence and parry windows. Wounds and memories hold. | Cannot heal naturally or change. |
| The Clear (balance) | Recovery and support: cleansing, sustain, help for a co-op partner. Mend scars cost half and afflictions last half as long. Level in every zone. | Carries the world's scars: wounds stay, healing is slow, mortality is real. Pays for it with the best recovery and support. |
| The Shade (dark) | Speed, regeneration and adaptive abilities. | Appetite and instability. The body softens. |

- Weapons are fixed. Attunement never changes a weapon's abilities.
- The Shade heals by regeneration only. Nothing heals by draining enemies (D-066).
- Each attunement's cost also lands in the story, through NPC lines and the world, never a label (modular lines, D-064 #8):
  - The Still: people forget you or avoid you. They look past you, answer late, or leave the fire.
  - The Shade: you forget them. NPC names show garbled or missing on screen, and the player character cannot recall who someone was.
  - The Clear: you carry the people you saved. Someone you restored ages, tires and eventually dies.

## 4. Zones, resonance and dissonance

A zone is Still, Clear or Shade. An attunement resonates with the zone of the same name.

| Attunement | Resonance (same zone, at most) | Clear zone | Dissonance (opposite zone, at most) |
|---|---|---|---|
| The Still | +15% defence and parry window | 0 | -15%: perk lost, cost sharper |
| The Shade | +15% speed and regeneration | 0 | -15%: perk lost, cost sharper |
| The Clear | 0 | 0 | 0 |

- The bonus and penalty scale with the stage: ±5% at stage 1, ±10% at stage 2, ±15% at stage 3 [guess]. The table above shows the stage 3 maximum.
- The zone is readable without numbers. The zone's own look and sound already say which state it is. On top of that, your character's signature shows it: matching, it glows or trails brighter; opposite, it dulls. The cue gets stronger with the stage. Its exact look is a default to playtest, because it cannot be judged on paper.
- The penalty lands on the attunement's own signature, so the Still does not also lose healing it never had.
- Over a run the extremes average out to the Clear only if zones vary. Each chapter needs a mix of states.

## 5. The drift and shifts

- The drift is the slow pull of every region toward an extreme. It is the clock, and it is gradual.
- A shift is sudden. Any change causes a knock-on elsewhere: the cost is paid elsewhere. Deeds cause shifts.
- The debt is finite and conserved.
- It is never a meter. The world shows it: rising water, creeping black, failing arches, shrine piles that change with the zone state, and sound.
- When a deed flips a zone, the player should be able to trace where the cost landed.

## 6. Defaults until playtest

- Killing and restoring cost the same effort. Killing pays power now: a faster fight and the stronger boss ability. Restoring pays more essence per act (about 1.5x [guess]), its own boss ability, and a visible payoff in the world, such as a safe route or an NPC who stays. Spawns reset at rests for both (D-066 #2 stands).
- Essence: one kind, earned from any deed. It buys the five attributes (Vitality, Endurance, Focus, Agility, Luck) and the restoration tree from the same pool, each attribute capped at 10 so the character carries into future games. A kill-heavy run reaches the cap later, but it does reach it. Essence per rest is capped so resting cannot farm it. There are no dark or light essences, because two pools would read as an alignment meter.
- Obelisk: each chapter's obelisk (D-082) is also where a player moves attribute points. Attributes only; attunement never moves. It is free before the first boss, then costs a flat essence fee per point moved [guess]. It is per player, so a partner can never spend or drain your essence. Past the cap, spare essence is kept for obelisk fees. Later idea, not decided: a story price on top, where the cost lands somewhere traceable.
- The Clear's payoff before Ch7 is the restoration tree plus its solo perk (section 3).
- Mend onto a partner is opt-in (amends D-066 "no consent"). The partner sees a hand held out and takes it (hold 2 s [guess]) or lets it pass. If they let it pass, the wound settles as a scar on the one who Mended. Limits stay: at most 25% of the wound, never below 1 HP, a 20 s cooldown [guess].
- Co-op boss choice: both players choose within a joint window (3 s [guess]). If the choices differ, the first to commit is the decisive actor and the world follows them. The other player's own act still records on their own character at full weight, because a deed records what you did, not what the world did.
- Numbers (±15%, 60%, deed weights, stages, Mend caps, windows, essence rates) are submitted as "tuned in playtest" and are not frozen. Ch1 should offer several small deeds, not just two big ones, so no single boss choice can flip attunement. First pass, small deeds worth 1 [guess] on beats that already exist: the guide's dog (take, leave, kill), restoring or killing a Shade ghoul, keepsakes at the dead ring, and the reacting pilgrim at the ruin. A fuller Ch1 deed pass is separate work.
- Lock-in is eased in the world's own voice, never a warning screen or label. Tana and pilgrims say that what you carry shifts only by what you keep doing, and that a mark can be answered for. They never give the 60% rule or any number. Shrine piles hint that atonement exists.
- Each chapter exit has a short "what the world remembers" beat: NPCs and the world say in their own words what your deeds did, per player in co-op, never as tags. Ch1 builds it first at the exit look-back; Ch2 to Ch7 follow.
- Atonement is not in Game 1 before Ch3. It is designed with the Still, because it needs a way to reverse a mark.
- Characters read deeds back in their own words, never as tags. Tana comments after the dying pilgrim.

## 6a. Mend, in the world's words

Pilgrims say nothing heals for free: a wound is owed, and all you can choose is who carries it. Mend is the old road practice of carrying it. Tana: "Hurt doesn't go away. It goes somewhere. Pick where."

- What it is: a starting ability. No charges, no flask, no draining of enemies. It moves a hurt, it never erases one.
- How it works: you close your hand on a wound and pass it to the nearest living thing. Alone, it settles on your own body as a visible scar. With a partner, you hold out a hand and they choose to take it.
- What it costs: stamina and a cooldown. Every use is remembered as a deed, and the world and its people answer in their own words. Which kind of deed it is (keep, change or return) is open.
- What the Clear changes: scars cost half and afflictions last half as long, so the Clear carries more for less.
- What the player sees: the scar on your arm, the faint mark on a partner who took your wound, and NPC lines about who has been carrying for whom. Never a tooltip that says "you shifted a wound".

## 7. By design

- Ch1 has no keeping deed (D-063), so the Still cannot be reached until Ch3. The Ch1 demo shows the Shade and the Clear only. The end card adds one hint line that does not name the Still, such as "Something else waits further up the road."
