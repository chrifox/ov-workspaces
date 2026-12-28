# Deeds and Attunement Rules

Status: current as of 2026-12-09

Diagram: design/attunement-diagram.html. Numbers marked [guess](tuning-sheet.md) are starting values to playtest, not decisions (D-086 to D-091, D-139). The Draw (the pilgrim's one otherworldly power) is specified in `coop-story-plan-final.md` sections 6 and 6b; this file holds how deeds move attunement and the rules for light-afflicted people from Ch3.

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
- Deeds are never tagged with their attunement. NPCs and the world answer in their own words (the Draw prompts name the action, not the attunement).
- Player text calls the enemy "a ghoul" or "a Shade ghoul", never "a Shade" alone. "The Shade" always means the attunement or the zone.
- Say "the only state where life can continue" for the Clear, never "the only healthy state", so it does not read as the good one.

## 1. Principle

The three attunements (the Still, the Clear, the Shade) are equal builds. They are equal in average strength and different in shape. Style and feel are the variant, not power. The Still and the Shade swing between high and low. The Clear stays level.

## 2. How attunement is earned

- Only deeds move it. No points, no toggle, no numbers, no respec of attunement; the Character tab shows a Still to Shade lean bar with no numbers (D-210) (attributes can be moved at an obelisk, section 6). Deeds are never tagged in the UI.
- Three kinds of deed leave a mark: keeping (the Still), changing (the Shade), returning (toward the Still on the lean bar). Leaving is always valid and moves nothing. At a kneeling corrupted person, Absorb leans the Shade (change) and a completed Restore leans the Still (return); Keep is a world deed (section 7). Opposite deeds undo each other, and the Clear is the middle of the bar (author decision "corruption pacing", 2026-12-26).
- Weight [guess](tuning-sheet.md): small deed 1, quest deed 3, boss or big deed 8. The Ch1 Draw ledger uses the same scale (`coop-story-plan-final.md` section 6). Full corruption is 65 points either way, so Ch1 gives at most 11 points (17%) and full is only possible at the end of Ch7. Weights live in `DeedWeights.cs`; a new deed counts as small until it is given a weight there.
- Related deeds count once: the dying pilgrim, and the three Z04 bodies together. A deed with no alternative (the Z03 ghoul kill) weighs 0.
- Every choice is recorded per player even when it weighs 0, so a later end-of-run screen can list them.
- Attunement [guess](tuning-sheet.md): the kind holding at least 60% of the total weight. Below that, it stays where it was.
- Body: a new character shows nothing. The body then changes gradually with the bar, never in fixed stages: skin and fingertips from the first point, mist from 35%, eyes from 60%. The light side is only slightly paler until 35%, then its gold glow begins. Stages [guess](tuning-sheet.md) at 10, 25 and 50 points apply only to benefits and penalties.
- Only a rare, costly atonement reverses a mark.

## 3. What each attunement gives

| Attunement | Benefit | Cost |
|---|---|---|
| The Still (light) | Stronger defence and parry windows. Wounds and memories hold. | Cannot heal naturally or change. |
| The Clear (balance) | Recovery and support: cleansing, sustain, help for a co-op partner. Mend scars cost half and afflictions last half as long. Level in every zone. | Carries the world's scars: wounds stay, healing is slow, mortality is real. Pays for it with the best recovery and support. |
| The Shade (dark) | Speed, regeneration and adaptive abilities. | Appetite and instability. The body softens. |

- Weapons are fixed. Attunement never changes a weapon's abilities.
- The Shade heals by regeneration only. Nothing heals by draining enemies (D-066), with one exception agreed on 2026-12-28 and not built yet: Absorb on a major corrupted target closes the wounds of a hurt player and then gives no power (`herbs.md`).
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

- The bonus and penalty scale with the stage: +-5% at stage 1, +-10% at stage 2, +-15% at stage 3 [guess](tuning-sheet.md). The table above shows the stage 3 maximum.
- The zone is readable without numbers. The zone's own look and sound already say which state it is. On top of that, the pilgrim's signature shows it: matching, it glows or trails brighter; opposite, it dulls. The cue gets stronger with the stage. Its exact look is a default to playtest, because it cannot be judged on paper.
- The penalty lands on the attunement's own signature, so the Still does not also lose healing it never had.
- Over a run the extremes average out to the Clear only if zones vary. Each chapter needs a mix of states.

## 5. The drift and shifts

- The drift is the slow pull of every region toward an extreme. It is the clock, and it is gradual.
- A shift is sudden. Any change causes a knock-on elsewhere: the cost is paid elsewhere. Deeds cause shifts.
- The debt is finite and conserved.
- It is never a meter. The world shows it: rising water, creeping black, failing arches, shrine piles that change with the zone state, and sound.
- When a deed flips a zone, the player should be able to trace where the cost landed.

## 6. Defaults until playtest

- Restore and Absorb cost the same effort in essence terms (hold lengths are in D-139). Absorb pays power now (a pip for the next hit on a corrupted enemy, x2 damage and fills the stagger meter; a vein; its cost is a scar). Restore pays more essence per act (20 vs 12, D-159, D-178), its own boss ability, and a visible payoff in the world, such as a safe route or an NPC who stays. Spawns reset at rests for both (D-066 #2 stands).
- Essence: one kind, earned from any deed. It buys nodes of the single passive tree (design/passive-tree.md, D-159), which raise the five attributes and hold the restoration nodes, all from the same pool. The tree has a node budget rather than a per-attribute cap, so the character carries into future games. Demo payouts: Restore 20, Absorb 12, a mandatory kill 3 (first kill of each enemy only), 10 at the first shrine. Essence per rest is capped so resting cannot farm it. There are no dark or light essences, because two pools would read as an alignment meter.
- Obelisk: each chapter's obelisk (D-082) is also where a player refunds passive nodes. Attunement never moves. In the demo respec is free per node at any shrine; in the full game it is obelisk-only, free before the first boss, then a flat essence fee per node [guess](tuning-sheet.md). It is per player, so a partner can never spend or drain your essence. Spare essence is kept for obelisk fees. Later idea, not decided: a story price on top, where the cost lands somewhere traceable.
- The Clear's payoff before Ch7 is the Mending arm of the passive tree plus its solo perk (section 3).
- Mend onto a partner is opt-in (amends D-066 "no consent"). The partner sees a hand held out and takes it (presses Mend within 4 s [guess](tuning-sheet.md)) or lets it pass. If they let it pass, the wound settles as a scar on the one who Mended. Limits: one whole wound per Mend, never a wound that would down the partner, a 20 s cooldown [guess](tuning-sheet.md), 25 stamina [guess](tuning-sheet.md) (`combat.md` section 6).
- Co-op Draw: no race and no first-commit lock; the split rules are in `coop-story-plan-final.md` section 6. A deed records what you did, not what the world did, so each player's own act records on their own character at full weight.
- Numbers (+-15%, 60%, deed weights, stages, Mend caps, windows, essence rates) are submitted as "tuned in playtest" and are not frozen. Ch1 should offer several small deeds, not just two big ones, so no single boss choice can flip attunement. First pass, small deeds worth 1 [guess](tuning-sheet.md) on beats that already exist: the optional mini-boss Draws, the Z02 dying pilgrim (sit, take, leave, or kill, which leans the Shade like taking the token), keepsakes at the Z04 dead ring, and the reacting pilgrim (Orrin Pell) at the Z03 ruin, who reads the Z02 deed. A fuller Ch1 deed pass is separate work.
- Lock-in is eased in the world's own voice, never a warning screen or label. Pilgrims and the world say that what you carry shifts only by what you keep doing, and that a mark can be answered for. They never give the 60% rule or any number. Shrine piles hint that atonement exists.
- Each chapter exit has a short "what the world remembers" beat: NPCs and the world say in their own words what your deeds did, per player in co-op, never as tags. Ch1 builds it first at the exit look-back; Ch2 to Ch7 follow.
- Characters read deeds back in their own words, never as tags. Orrin Pell reads the Z02 deed.

## 6a. Mend, in the world's words

Mend stays a separate ability (D-140). The Draw owns Y only while a kneeling corrupted person is in range (reusing the Interactor.MendBlocked precedent); Mend is unchanged elsewhere.

Pilgrims say nothing heals for free: a wound is owed, and all you can choose is who carries it. Mend is the old road practice of carrying it.

- What it is: a starting ability. No charges, no flask, no draining of enemies. It moves a wound, it never erases one.
- How it works: you close your hand on a wound and pass it to the nearest living thing. Alone, it settles on your own body as a visible scar (cap 2; each scar cuts maximum stamina by 10% until a rest or a Restore). With a partner, you hold out a hand and they choose to take it as their own wound (section 6 has the limits).
- What it costs: stamina and a cooldown. Every use is remembered as a deed, and the world and its people answer in their own words. Which kind of deed it is (keep, change or return) is open.
- What the Clear changes: scars cost half and afflictions last half as long, so the Clear carries more for less.
- What the player sees: the scar on your arm, the faint mark on a partner who took your wound, and NPC lines about who has been carrying for whom. Never a tooltip that says "you shifted a wound".

## 7. Light-afflicted people and the Still (Ch3+)

Written once here; chapter files link to this section.

- Light corruption is stasis and freeze. People caught in it (stilled) use the same two verbs as the dark: Restore sets them moving and the stillness sinks into the land; Absorb takes the stillness into the pilgrim (firm parry, cost rigidity, a pale vein) (D-139).
- Keep is a third outcome only as a Ch3+ world deed at an object (the valley's offered rest, the ferryman's loop). It is never a button and never labelled. It leans the Still.
- Words reserved for Ch3+: Still, stilled, thaw, frost, rime, preserved. Ch1 stays clear of them.
- Light-area cairns (Ch3+; cosmetic in the demo) are near-white ice-glass ~E6F2FA, perfectly still; ghouls stop dead and rime over, because light is stasis. Dark-area cairns are teal and breathing and ghouls flee. Ch3 completes the saying: "WHAT IT LIGHTS, IT KEEPS." (`coop-story-plan-final.md` section 3).
- Later ideas, not the demo: weapons holding cairn light for extra damage or a debuff, which should carry a cost; boss abilities per ledger (the absorber Life, the restorer Truth); the pip cap grows per chapter.
- Atonement is not in Game 1 before Ch3. It is designed with the Still, because it needs a way to reverse a mark.

## 8. By design

- Ch1 has no keeping deed (D-063), so the Still cannot be reached until Ch3. A Ch1 Restore leans toward it but shows only slight paling, no glow. The end card adds one hint line that does not name the Still, such as "Something else waits further up the road."
