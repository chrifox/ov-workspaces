# Ch1 feedback, 2026-12-14 (author, verbatim)

## Chapter 1
- Area needs to be darker and more corrupted.
- Drop the Snett completely from the demo.
- Player wakes near the river, injured: low health, no regen until reaching the cairn. Fishing? Fishing rod and bait on the ground.
- No gear, no torch, no weapons.
- Scruff comes out for the darkness (eyes glowing) so the player is unsure if friend or foe. He reaches and leads the player to the first cairn. Long term he leads to the injured guide, but gives the player more freedom to explore; he will follow the player.
- No guide in the intro. The dog becomes the Chapter 1 guide.
- Scruff then takes the player back to the guide, who is sick and corrupted. The player does not find her until she is almost corrupted, and that is when the [sentence unfinished in the source].

## Combat
- Combat feels too clunky and easy, not as realistic as wanted.
- Enemies should behave more naturally: circling and avoiding the player (evade and dodge versus aggression and attack).
- Approach and attack timing should be key: less "run or walk up and attack", more "manoeuvre around the enemy to find an opening".
- On and after an enemy attack is when the player has to find a window to strike.
- Most blows in real fights are fatal, so health bars make the stakes feel too low.
- Player should have no health regen.

## Enemies planned for the demo
- Ghouls: move slowly, deadly, easy to kill but will not die permanently without a special weapon (resurrect).
- Spiders: existing behaviour, stealth and ambush the player, always tries to sneak up on the [sentence unfinished in the source].
- Boars: faster than the player so cannot be outpaced; passive-ish but territorial pack animals (male, female, babies; adults protect children).
- Corrupted guide boss: needs further review for mechanics.

## Overseer notes: where this meets what is built (verify against code before relying)
- Z00 (the Snett) and the Tana opening fight were just reworked (D-161, D-163, D-164, T-786, T-794, T-800). Dropping Z00 replaces that opening.
- Tana is the escort for all of Ch1 today (`GuideFollower`, `GuideRoute`, stop beats, Z05 boss `GuideBoss`, Z04 halt). The dog `DogFollower` already follows and leads the hollow detour.
- Passive tree, essence and restoration tie into health and the cairn rest; "no regen" touches those.
- Bot checks Z00-GOLDEN, Z01-GOLDEN, Z04-HALT, Z05-GOLDEN, GIFT-OFFER and the Labs presets depend on the guide and Z00 (design/playtest.md).
- Open: unfinished sentences above; "ghouls easy to kill but resurrect" versus D-161 ghoul rules and T-741 follow-up (ghoul unkillable or non-lethal).

## Decisions (author, 2026-12-14)
- Scope: all three jobs (opening and stakes, dog guide, combat AI) before the 2026-12-18 video.
- Guide reveal: finding her triggers the boss fight. The intro needs strong roleplay and dialogue. The player witnesses her transform into the corrupted boss creature before the fight begins. Scruff is thrown out of the arena against a tree so he is not in the fight.
- Spiders: always try to get behind the player before attacking; they rarely attack head on and always try to jump the player or catch them unawares. Existing ambush behaviour stays as the base; no new placement work for the video.
- Ghouls: a normal kill works, then the ghoul rises again after a delay unless finished with the special weapon. Replaces the T-741 unkillable and non-lethal plan.

## Ghoul rule shortlist (round 1 merged 2026-12-14). SUPERSEDED by D-165 and D-183: the spade rule is final; the options below are rejected and kept for history only.
1. Interment rite: kill, then kneel and lay a stone or hold Restore to end it (Remembrance deed); variant one rite per group.
2. Unwitnessed dark: a downed ghoul rises only while a living body is near and in sight; walk away and it ends.
3. Marked ground: a ghoul killed within about 6 to 8 m of a cairn or hand-placed stone disc stays down; elsewhere it rises.
4. Last-ghoul rule: group ghouls keep rising one by one while any is standing; kill the last and all stay down.
5. Name-bearing: each ghoul clutches an object from who it was; prying it free ends it.
Dropped: blood price (reads as a tax), Scruff finishes (dog is fragile and absent in the boss arena), Hush (wait timer), timing finisher (just hit it again), Draw on corpse (every ghoul a Draw), rise-once (no lore).

## Ghoul rule ranking (4 experts, round 2, 2026-12-14)
Scores lore / gameplay / staging / implementation (5 best). Totals: unwitnessed dark 4/4/4/4 = 16; marked ground 2/3/4/4 = 13; last-ghoul 2/4/2/5 = 13; name-bearing 5/3/3/1 = 12; interment 4/2/3/2 = 11.
Stances: lore collaborating (name-bearing, unwitnessed dark fallback); game design compromising (dark + last-ghoul); director collaborating (marked ground + dark); implementation compromising (last-ghoul + marked ground). Unwitnessed dark is in three of four hybrids.
Ranked: 1 unwitnessed dark, 2 marked ground, 3 last-ghoul, 4 interment (optional deed, conceded by three experts), 5 name-bearing (4+ dev-days).
Recommended build: unwitnessed dark as the base rule, marked ground at cairns as the teaching beat, interment kept as an optional Remembrance deed later. About 2.5 dev-days including the shared Downed/revive base.

## D-165 full text

Author, Ch1 rework from player feedback (milestone M-035; supersedes D-155 and D-161 to D-164 wherever they conflict). (1) Scope: all of it before the 2026-12-18 video, risk accepted. (2) The Snett (Z00) and the Tana-led opening are dropped; the map is regenerated with the new start; the road cart and wheel markings were too obvious and cartoony and are redone to AAA standard. (3) Premise: the fixed pilgrims Elias and Alma came to the river to fish and have never met Tana. They wake injured by the river with low health and no gear, torch or weapons (rod, bait tin and creels are props only); in co-op Player 2 wakes a little way down the river. Scruff appears with glowing amber eyes, barks and looks back until they follow because he wants help for his master, leads them to cairn 1, then follows the player. Scruff is the Ch1 guide; Tana is found late. (4) Tana is found sitting against a cairn, sick, left arm black to the shoulder; finding her triggers a scene, she transforms into the boss, Scruff is thrown against a tree and is out of the fight, then the existing GuideBoss fight and a kneel with Restore, Absorb or Leave. Release is never a label. No pilgrim names are spoken; she says only Now at the kneel. (5) The Draw is the power to manipulate the balance of light and dark: move or remove shade and stillness by Restore, Absorb or leaving alone, with every change rebalanced elsewhere in a hidden ledger, never a meter. The first Draw is on cairn 1 as a place; a Restore there writes the same Ch4 seep flag as a Restore of Tana. The Ch1 look is driven by Ch1ValleyState, not AttunementLookDriver (Aquifer only). The rule that the Draw acts only on a kneeling person is relaxed to also act on a place; the guaranteed Z01 Draw ghoul and the Bone Button chain are removed. (6) No health regen; only cairn rest heals; blows are near-fatal; wounds show as feedback, not a bar. (7) Ghouls rise again after a delay unless ended by the gravedigger's spade, a unique find in a half-dug grave 15 to 25 m off the road beside cairn 1 (model: Sketchfab Shovel by Teslov, CC-BY-4.0). (8) Combat: enemies circle and avoid; spiders try to get behind the player and rarely attack head on; boars are faster than the player and territorial. Every hostile creature has glowing eyes. Ticket numbers are starting values the worker may tune. (9) The playtest bot update and run are milestone M-036, after M-035.
