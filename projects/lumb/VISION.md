# Vision

Purpose: 3rd person Unity action-adventure RPG.
Audience: Players who want a story-driven game. A visibly changing protagonist, dense reactive characters, freedom of approach and lasting consequences.
Feel: Lonely wonder, mythic and dreamlike but grounded; lighting does the heavy lifting; short readable fights; the world visibly reacts to you.
Principles: Light and shadow are neither good nor evil; depth over breadth; replay value; gameplay over cutscenes; AA quality standard.
Non-goals: No lantern or dying-light premise, no hidden protagonist past, no voiced protagonist, no photoreal art, no companions in v1.

## Design pillars

Success measure: engaging and challenging while played, with strong replay value; players want to come back and start a new character to try something different, not play non-stop.
- Build depth: a deep passive and skill tree where every node changes a decision, not just a number; a visible power curve; builds with a recognisable identity; no loot treadmill.
- Roleplay: written choices with consequences, a player-defined character, NPCs that react to origin, attunement and alignment.
- Combat: clean, readable, short fights; challenging bosses that are fair and learnable through telegraphs; timing and stamina rhythm.
- Exploration: curiosity is rewarded; dense hand-made regions; puzzles that use the player's powers; sightlines that invite going somewhere; hidden places.
- Home: a base the player builds up and returns to, which visibly changes after each core boss.
- Atmosphere: wordless emotion, scale, awe and loneliness carried by lighting and sound, with lore in items, places and NPC speech.
- Collectibles: only those that carry story or change gameplay.

## Detail

Working title Lumb (lumen + umbra), unchecked for clashes.

Premise: Someone broke the balance of the world on purpose. Where it tips either way, life is warped into monsters. Restoring a region (read the imbalance, collect fragments, return them to the shrine) unlocks more of the world and changes it: routes, safe zones, enemy behaviour. Restore light/shadow balance region by region, killing or restoring the life warped by imbalance and uncovering the mystery that caused the imbalance.

Powers and attunement: Light and shadow are the two point types spent on one big skill tree. Every node can be bought with a light point or a shadow point, and a buy-mode toggle in the UI avoids choosing each time. Attunement is the player's count of light versus shadow points spent. Balance is a state, not a third currency (balance may be unable to use extreme-attunement nodes, as a cost; unconfirmed): it applies when the two counts are close (a ratio with a minimum point threshold, tuned later), and it unlocks effects that only work in that state. Extreme attunement is stronger. Levelling grants skill points; shifting attunement is a respec. NPCs, creatures and story branches respond to attunement.

Skill tree: The core of the tree is a restoration node, active by default and always set to Balanced. It is not bought, is not part of attunement, and absorbs corruption whether it is light or dark. Nodes are either signature nodes, whose light and shadow modes have different effects and carry build identity, or minor nodes, whose effect is the same in both modes (ranks of a minor node may be bought in mixed modes; signature nodes commit to one mode). Three paths: melee, ranged and magic, each with tailored nodes, giving a sense of classes. Players have enough points to fully specialise in one path or spread across two or three at a cost in strength; builds should not converge. Shared utility and defensive nodes reward hybrids. Magic must not recreate commanded entities or the old Brand abilities (proposed, unconfirmed). Passive nodes live in the same tree; attributes (Strength, Dexterity, Endurance, Focus) stay separate and drive derived stats and weapon requirements. Any weapon can be equipped; attribute requirements make builds feel coherent. Max level and tree size are undecided; one path should be complete and fun before the next is started.

Respec: a cheap partial respec is available early so players never get stuck; the full respec NPC unlocks last.

Alignment: a separate axis from attunement, driven by restore-or-kill choices, dialogue, quests and how the player treats the world. It shows in character visuals (face, posture, clothing) and in NPC feelings and treatment, on different visual channels from attunement (which drives the Brand's look) (proposed, unconfirmed). Keep it to a few thresholds with distinct reactions (proposed, unconfirmed). Some choices lock doors permanently.

Creatures and restoration: Creatures are symptoms of their region's imbalance. Any enemy can be restored or killed. At low health (or at set stages in longer fights like bosses) an enemy shows an on-screen prompt to restore instead of kill; later versions use visual cues on the enemy instead of a prompt. Restoring is free, with no cutscene: the enemy's warp drains into the zone and the zone shifts toward balance. Some bosses cannot be killed. Killing gives more XP and different loot and is encouraged early. Restoring gives less early reward and pays off long term through alignment (NPC behaviour and treatment). Each outcome has a distinct sound and enemy reaction or change, and both shift alignment. Restoration is a base ability, not a bought node (see Skill tree). Loot must make sense: every creature's drops are designed with it and must be things it could or would have; materials differ by region and by kind of imbalance and feed crafting. Non-NPC bosses drop loot; NPC bosses give loot and lore after being restored.

Village: An early hub area the player can return to, unlocked early. Every core (campaign) boss unlocks an NPC who joins the village and opens more for the character (for example the first boss unlocks a smith who crafts from materials). In the vertical slice the restored smith leads the player out of the cavern to his old forge in a small village outside, which becomes the hub; the slice ends on that camp beat with one quest hook. The smith is restore-only and cannot be killed. A lore keeper is unlocked early. The respec NPC is unlocked last. The village reflects the player's attunement and alignment. Optional bosses may come later and need different rewards (proposed, unconfirmed). The wilds are lonely; the village is warm.

Lore: Campaign lore is told through core bosses, NPCs and place; further lore is found by exploring the world, through item text, environments and collectibles. Collectibles must carry story or a mechanical change.

Hidden truth: the player's first read of the world is deliberately wrong and is corrected in layers. Fair-play rule: every early assumption is supported by what is shown, and the truth fits every earlier scene. Each region reveal overturns one assumption. Write each region twice, as perceived and as it really is. The source of the first region's dark imbalance lies beyond it and is learned much later; the whole world is out of balance.

Protagonist: fully player-defined. 3 (to start with, more possibly added later) authored origins, emergent temperament, moderate appearance plus a customisable Brand, player-chosen name, written dialogue choices only. NPCs must remember origin, temperament and Brand. The number of origins is the main writing-cost lever.

Visuals: semi-realistic stylised materials, URP with post-processing and faked volumetric light (fog cards, light shafts). Light-tipped growth is crystalline and rigid; shadow-tipped growth is soft and smothering. Dark imbalance looks like black film, drifting tendrils and black smoke. Balanced is clear water, normal but muted in palette. Light imbalance is high contrast, saturated and surreal. Modular environment pieces with imbalance overlays. Assets and palette is undecided.

Scope: vertical slice (core powers, combat, one region (Shade Aquifer, a dark-imbalance zone, formerly the Overgrown Hollow), the smith as the one NPC, one restore-or-kill choice, an alignment value with one visible effect (the smith's line at the camp); the lore keeper, other NPCs and early creation choices follow it), then v1 (about 4 regions, ability/skill/upgrade trees, the author(s) of the imbalance as a recurring threat, player-shaped ending), then later (companions, deeper NPC arcs, more regions and origins).

Open: who broke the balance and why; the world's cultures; palette; final title; region one details.
