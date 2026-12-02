# Lumb: Pre-production Pack

> Status 2026-12-02: history plus the Chapter 1 storyboard. The roadmap phases below are superseded by milestones M-001 to M-006 and the code already exists. The Chapter 1 storyboard and the guide script follow D-057, D-062 and D-063 (the guide is a woman who travels with the player; no lanterns; she is fought at the cliff foot). Chapters 2 to 7 follow `story.md`. The section 4 briefs are history; the live briefs are in `concept_art/board.json`.

Status: working draft, 2026-12-01. Follows `design/concept.md` and VISION.md. Code work now follows the milestones, not these gates.

Contents: 1. Roadmap, 2. Storyboard (game 1), 3. Rough script, 4. Concept art briefs.

---

## 1. Roadmap

Each phase ends in a gate. Do not start the next phase until the gate is met.

| Phase | Work | Gate (done when) |
|---|---|---|
| 0. Identity | Lock the one-line pitch, the core question, the tone words and the three-episode shape. Done in `design/concept.md`. | You can describe the game in two sentences to a stranger and they ask a follow-up question, not "what is it?" |
| 1. Look | Concept art round 1: three key pieces (brief A, B, I below). Pick a direction. | One image makes you say "that is the game". Palette and lighting rules written from it. |
| 2. Story on paper | Storyboard and script for the Roadside and the end of Episode 1. Play-through on paper with two players. | The first restore-or-kill choice reads clearly at storyboard level and the turn lands emotionally. |
| 3. Concept art round 2 | Characters, lean stages, creature families, the Roadside and settlement, the first light region (briefs C to H). | Visual bible: palette, silhouettes, material language, lean stages, light versus dark rules. |
| 4. Design spec | One-page spec for the Roadside (beats, encounters, teaching order, the guide fight, the choice and its consequences), plus a list of what existing systems must change. | Spec reviewed. Code rework list agreed. |
| 5. Greybox and rework | Code changes (attunement from deeds, remove alignment meter, deed log, two-player skeleton), Roadside greybox. | Playable greybox where the first choice visibly changes the player and the next scene. |
| 6. Vertical slice | Art pass on the Roadside, guide fight, settlement, the first waymark shrine and lookout. | A 20 to 30 minute slice that shows the core question. |

Concept art order within phase 1: **I (three states of one place)**, then **A (the road)**, then **B (the Bastion)**. I proves the light/dark rule, A sets the tone, B sets the promise.

Risks to watch:
- **Light looks good, dark looks bad.** If the light version of a place is better to look at, the reveal does not hurt. Light must be genuinely beautiful and genuinely wrong.
- **Dark reads as generic evil.** It must read as hunger and change, with signs of life adapting.
- **Tone drifting back toward dreamlike wonder.** Wonder is rare. Test every image: is the world heavy first?
- **Two-player visuals.** Two pilgrims on screen at once with different leans must still read clearly.

---

## 2. Storyboard: game 1 (the ascent)

Follows `design/story.md`: seven chapters, a twisting climb toward the Bastion. Each chapter lists purpose, beats and shots to thumbnail. Chapter 1 is detailed; the rest are outlines to be filled in as each chapter is designed. "P1 and P2" are the two players' pilgrims. Pilgrims mark their journey by leaving stones and small keepsakes at waymark shrines, never lanterns.

### Chapter 1: The Low Road
Purpose: establish tone, the Bastion as a rumour (only a faint sky-glow), the player as one of many, and the first deed.
1. **Wide:** a long road at dusk, a few days into the journey. Low dark ground, thick forest following a river. Further off, a rocky arch against the sky that the player will reach in chapter 3.
2. **Medium:** a line of pilgrims walking, heads down. One looks back at the camera.
3. **Close:** the pilgrim's hands, wrapped and cracked, holding a worn keepsake. Prompt: why do you walk?
4. **Choice card** (no art): one line chosen from a short list.
5. **Waymark shrine:** a cairn of stacked stones and small keepsakes at the roadside. First rest. Black film creeping over the stones.
6. **The waystation:** a stone rest-house and well swallowed by black growth. Interior: bedrolls left in a hurry, a neat row of boots, scratched dates and "Keep going. It is not far."
7. **The guide travels with you:** the guide waits at the first shrine and walks beside the player. Tells grow with the road: a tremor and a dark vein on the wrist at the riverbend, faster in the waystation yard, peaking in the hollow, where the dead the guide led before lie among stone waymarks and small objects. One of them shows an unaged hand. Early seeds: a spring beside the dark river that never clouds.
8. **Boss, the guide:** a woman in her mid-to-late 30s, tall and weary, face half lost to black growth, eyes still searching for someone to lead. Fought at the cliff foot, where the valley closes. Three phases, one body at three stages.
9. **The choice (restore, kill or skip):** when the boss drops to one knee. Restore: the black drains into the ground toward the aquifer and the nearby land lightens. Kill: the land stays dark. Skip: the guide is left kneeling. Each leaves a small visible change on the player.
10. **The climb:** the trail turns up the cliff. The first switchback of Ch2 is the lookout: the whole low road from above, in the state the player's deed left it.

Chapters 2 to 7 below are outlines. The detailed plans (zones, scenes, deeds) are in `ch2-climb.md` to `ch7-bastion-gate.md`, creatures and flora in `creatures.md`, and what art and storyboards are still needed in `art-requirements.md`. Where they disagree, those files win.

### Chapter 2: The Climb
Purpose: the ascent begins; the world is revealed in layers.
- The trail snakes up a sheer cliff face. Each switchback shows more of the forest and river below, and the arches above.
- The adapted settlement: people living well under black canopies on a ledge. The first grey. An elder asks the player to think before restoring.
- Person: not assigned (creature guardian).
- Lookout: the first switchback shows the whole low road from above, changed by the guide deed. A pilgrim sits very still beside its shrine and answers only "rest here".

### Chapter 3: The Arches
Purpose: the first light zone and the smith's apprentice. Awe first, dread second.
- Rocky overlooks, gorges and arches. A valley in perfect light: still water, hanging dust, frozen birds, white flowers that never bend.
- The wrong detail: a person standing very still, eyes open, a hand that has not decayed. "Stay. It is safe here."
- The apprentice: a person the player restores, kills or skips. The smith in chapter 6 will speak of them.
- Ends with a fall through the rock into the aquifer.

### Chapter 4: The Aquifer
Purpose: a change of register, below the trail.
- Flooded caves with shafts of light from above and still black water. Parallel routes that rejoin; no party split.
- Person: not assigned.

### Chapter 5: The Escape
Purpose: the climb out, as set pieces, not a corridor.
- A rising-water chase, a collapsing section, a view of the tithing queue overhead through a crack.
- Person: not assigned.

### Chapter 6: The Tithe and the Terraces
Purpose: the goal becomes concrete; the first real cost.
- The tithing queue winds up the terraces. Pay, sneak or fight through.
- The outer settlement is a hub. The smith lives here and talks about the apprentice, who left the terraces on foot to look for home: four states (restored, killed, never met, the two players chose differently). He offers a duel as a test, or forces it if the apprentice was killed (D-062).
- The tithe: pay, fight, speak or sneak. The city keeps a keepsake and the memory tied to it.

### Chapter 7: The Bastion
Purpose: arrive and say "oh".
- The gate district only: one dense level and one last person to face, the ruler's agent.
- The view beyond the gate: rings of kept streets and standing citizens, and a road that runs on across the land toward the centre. The gate district is only ring 1 of the Bastion (D-062).

---

## 3. Rough script (Episode 1 key scenes)

Note: written before `design/story.md`. The scenes still fit chapters 1 to 3; rework the lines when each chapter is designed.

Tone: terse, plain, heavy. People speak like they are tired. Nobody explains the world. Dialogue options are not labelled; the player picks lines and sees consequences.

### 3.1 Opening prompt
> Why do you walk?
> - Someone is waiting for me.
> - I owe a debt.
> - I made a promise.
> - There is nothing behind me.

### 3.2 A pilgrim on the road
> **Pilgrim:** You are going to the Bastion.
> **Pilgrim:** So am I. Everyone is. Keep to the cairns and you will be fine.
> **Pilgrim:** The dark is thinner there. They say you can breathe.

Player options:
- "I hope you are right." (keeping)
- "What is the line made of?" (returning: curiosity)
- Say nothing.

### 3.3 Waystation scratch-marks (items)
> Day 6. We stay. It is not far.
> Day 9. The well is wrong. We stay.
> Day 11. Someone should go on. I will not be the one.

### 3.4 The guide (road and fight lines)
> **First shrine:** "Keep to the stones. They were put there by people who made it."
> **Riverbend (first tremor):** "It is not far."
> **Waystation yard:** "Not the well. It was clean when I came through last time."
> **Hollow:** "I put them down gently. Every one of them said they could go on."
> **Boss phase 1:** "Not that way. I know the way."
> **Boss phase 2:** "Stay behind me. I have never lost anyone." (A lie. She has lost everyone.)
> **Boss phase 3:** "I have to get you there."
> **Kneeling:** "Please. Say it is not far."

### 3.5 The guide, restored
> **Guide:** I stopped at the stones. I was supposed to turn back at the third. I couldn't.
> **Guide:** The road does not end where they say it does. The stones thin. The ones who go on are not the same when they arrive.
> **Guide:** I do not know what is at the end of it. I only know what it does to people.

Consequence: the guide marks a way the player can follow. Pilgrims met later say: "A guide stopped for you? They don't usually."

### 3.6 The guide, killed
Silence. The player takes something (the guide's staff, a power). No explanation.

Consequence: pilgrims later say: "Someone cut the guide down on the low road." The player's body shows a small mark.

### 3.6b The guide, left kneeling
The player turns and climbs. The guide says nothing more.

Consequence: pilgrims later say: "There is someone kneeling at the cliff foot. They say they are waiting for you."

### 3.7 The elder of the settlement
> **Elder:** You are a long way off the road.
> **Elder:** We came here when the road went bad. We didn't plan it. It happened. We learned how it grows.
> **Elder:** If you put it right, the harvest goes. The warm goes. Do you understand?
> **Elder:** I am not asking you to stay. I am asking you to think.

Options:
- "I will not take it from you." (keeping, changing)
- "It is killing the road." (returning)
- "What would you do in my place?"

### 3.8 The ridge (the turn)
No dialogue until the end. One voice, from the stillness:
> "Stay. It is safe here. Nothing will ever happen to you again."

### 3.9 Memory notes (for later episodes)
Seed lines to be paid off: "Keep going. It is not far." scratched in every waystation; the preserved hand; the guide's "Keep to the stones"; the child's name carved somewhere unexplained.

---

## 4. Concept art briefs

Note: the briefs that go to the artist now live in `concept_art/board.json`. The text below is the earlier draft and is kept for history.

Shared technical requirements (apply to every brief): 4K minimum with a 10 percent bleed margin for ultrawide, layered PSD (16-bit) plus a flattened PNG, with separate groups for foreground, midground, background and atmosphere. Attach the existing concept art (cave, village, character t-poses) for continuity. No real-world brand or game imagery as reference in the brief itself; use mood words and material descriptions.

Shared direction: heavy, weathered, serious. Lighting does the work. Wonder is rare and must cost something. Light and dark are both beautiful and both wrong. Never draw dark as simply evil or light as simply holy.

### Brief I: One place, three states (priority 1)
**Objective:** prove the light, dark and balance rules in a single recognisable location.
**Subject:** a stretch of the pilgrim road with a cairn and a lantern post, a stream and a leaning tree. Draw it three times from the same camera: dark, balanced, light.
**Dark:** black film, drifting tendrils, soft smothering growth, wet low sound implied, warm pools of life where things adapt.
**Balanced:** clear water, muted ordinary colour, scars and wear, a place that can end.
**Light:** high contrast, saturated, surreal, crystalline rigid growth, still water, hanging dust, a person standing very still. It must be the most beautiful of the three, and unsettling on second look.
**Must show:** same composition across all three so the difference is the point.
**Avoid:** dark as a monster lair, light as a heavenly glow.

### Brief A: The road to the Bastion (priority 2, hero image)
**Objective:** the key image that says what the game is.
**Subject:** pilgrims on a long road at dusk, small against a wrecked landscape, the Bastion's warm glow on the horizon as the only warm thing.
**Composition:** low horizon, road leading the eye, strong depth; a clear, quiet foreground space for UI and a character silhouette.
**Mood:** oppressive, weathered, lonely, with a thread of hope that should make the viewer slightly uneasy.
**Palette:** desaturated earth, cold slate, bruised violet, ash, with one warm accent (the glow).
**Must show:** more than one pilgrim, that the road is long, that the land is hurt.

### Brief B: The Bastion from afar (priority 3)
**Objective:** the promise. It must look like salvation.
**Subject:** a ringed city, lit warm and still, seen across a wasteland. Rings get brighter and stiller toward the centre. Faint details that look off only on a second look: no movement, no smoke, no birds.
**Mood:** beautiful, calm, tempting. Nothing says "villain's castle".
**Must show:** the ring structure, scale, stillness.
**Avoid:** spikes, dark towers, any hint of obvious menace.

### Brief C: The waystation overtaken by dark
**Objective:** first combat space and first sense of loss.
**Subject:** a stone rest-house, well and lantern posts swallowed by black growth. Belongings left in a hurry; a neat row of boots; scratched dates in the wall.
**Composition:** a clear central arena readable for combat, with interior and exterior views.
**Mood:** sad, quiet, then threatening.

### Brief D: The first true light region (the turn)
**Objective:** the wonder moment and the reveal.
**Subject:** a valley below a ridge in perfect light: still water, hanging dust, frozen birds, white flowers that never bend, a person standing among them with open eyes.
**Mood:** awe first, dread second. The viewer should want to enter and then not.
**Must show:** both the beauty and one wrong detail that is not obvious at first.

### Brief E: The pilgrim and the lean stages
**Objective:** define the starting character and how deeds show on the body.
**Subject:** a ragged pilgrim in a turnaround (front, side, back) and a progression sheet: balance, light and shadow, each at three stages (early, marked, deep).
**Light stages:** pale, rigid, crystalline skin and fabric that does not move, stillness, held eyes, wounds that do not close.
**Shadow stages:** soft, spreading dark marks, loosening posture, hunger in the face, fabric and hair that drift.
**Balance:** scars and wear, no extra glow, a body that has been through things.
**Must show:** two different pilgrims side by side (for co-op) at different stages, to check readability.
**Avoid:** class stereotypes, a hero silhouette, glowing armour.

### Brief F: The guide, before and after
**Objective:** the first boss as a person, and the visible result of the player's choice.
**Subject:** a tall, bent guide still carrying a lantern pole, face half gone to soft black growth, eyes searching. Draw three states: fighting, restored, and fallen.
**Mood:** pitiful and dangerous. The restored guide must look like someone the player has hurt by helping or been saved by.
**Must show:** the lantern, the ring of lit lanterns around the dead.

### Brief G: The adapted settlement
**Objective:** the first grey. People living well inside dark imbalance.
**Subject:** a settlement under black canopies, warm lamplight, food growing in the film, children, tools made from soft changing material.
**Mood:** warm and uncomfortable. The player should not want to take this away and should understand the cost of not doing so.
**Must show:** that it is a home.

### Brief H: Creature families
**Objective:** define how creatures read at a glance.
**Subject:** silhouette sheets for the two families.
**Light creatures:** repeat, rigid, tireless, symmetrical, crystalline, guardians in loops.
**Dark creatures:** change, ravenous, swarming, asymmetric, soft, mutating.
**Must show:** both read in silhouette at game camera distance, and are animals and land-life (the human weight sits with named bosses).

### Brief J: The ruler and the child (hold until after phase 1)
**Objective:** the end-of-game relationship.
**Subject:** a ruler at the heart of a still city, beside a child held in stasis.
**Mood:** tender, terrible. Not a villain.
**Hold:** do not commission until the look is settled.

### Brief K: Title and menu background (update the existing brief)
The existing grimdark main menu brief now matches the revised direction. Add: the Bastion's warm glow as the distant focal point, a pilgrim silhouette on the right third, and no light imbalance shown yet (it is the later surprise).

---

## 5. How to use these briefs

- Commission or generate **I, A, B** first. Review them together before anything else.
- Write a one-page **look rulebook** from the winning direction: palette per state, lighting rules, material language, silhouette rules, what light and dark must never look like.
- Then commission C to H against the rulebook.
- Storyboard thumbnails (section 2) can be drawn in parallel with phase 1; they only need to read clearly, not look good.
