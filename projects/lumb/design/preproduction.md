# Lumb: Pre-production Pack

Status: working draft, 2026-12-01. Follows `design/concept.md` and VISION.md. No code is touched until the gates in section 1 are passed.

Contents: 1. Roadmap, 2. Storyboard (Episode 1), 3. Rough script, 4. Concept art briefs.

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
| 6. Vertical slice | Art pass on the Roadside, guide fight, settlement, first glow of the Bastion. | A 20 to 30 minute slice that shows the core question. |

Concept art order within phase 1: **I (three states of one place)**, then **A (the road)**, then **B (the Bastion)**. I proves the light/dark rule, A sets the tone, B sets the promise.

Risks to watch:
- **Light looks good, dark looks bad.** If the light version of a place is better to look at, the reveal does not hurt. Light must be genuinely beautiful and genuinely wrong.
- **Dark reads as generic evil.** It must read as hunger and change, with signs of life adapting.
- **Tone drifting back toward dreamlike wonder.** Wonder is rare. Test every image: is the world heavy first?
- **Two-player visuals.** Two pilgrims on screen at once with different leans must still read clearly.

---

## 2. Storyboard: Episode 1 (the wilds)

Each sequence lists beats and shots to draw. Shots are suggestions for thumbnail passes. "P1 and P2" are the two players' pilgrims.

### Sequence 1: The road (opening)
Purpose: establish tone, the Bastion as a promise, and that the player is one of many.
1. **Wide:** a long, empty pilgrim road across ash-coloured land at dusk. Far off, a warm glow on the horizon: the Bastion. It is the only warm thing in frame.
2. **Medium:** a line of other pilgrims walking toward it, heads down, carrying little. One looks back at the camera.
3. **Close:** the pilgrim's hands: wrapped, cracked, holding a worn token. (Prompt line appears: why do you walk?)
4. **Choice card** (no art needed): one line chosen from a short list.
5. **Wide:** P1 and P2 step onto the road. Title.

### Sequence 2: Waymarks and the first dark
Purpose: teach movement and the first signs of dark imbalance, with the road as the spine.
1. **Low angle:** a cairn of stacked stones with a hanging lantern, unlit. Each cairn is closer than the last.
2. **Detail:** black film creeping across the stones, soft and slow. Pull focus to a fresh handprint in it.
3. **Wide:** the road narrows; the sky lowers; the Bastion's glow is dimmer here.
4. **First creature:** a hunched shape in the film, small, soft-edged, always changing. A readable silhouette against the dusk.

### Sequence 3: The waystation
Purpose: first real combat space and the first sense of loss.
1. **Wide:** a waystation (stone rest-house, lantern posts, a well) swallowed by black growth. Smoke-like tendrils drift from the roof.
2. **Interior:** bedrolls and belongings left in a hurry. A neat row of boots: people who stayed.
3. **Detail:** a waymark scratched into the wall: "Keep going. It is not far." Dated, then more dates, then scratches.
4. **Encounter:** creatures of the land, warped, defending the well.

### Sequence 4: The guide's traces
Purpose: make the player meet the first boss through what they left behind.
1. **Series of cairns** with lanterns, each carefully lit, getting messier.
2. **Dead pilgrims** laid out neatly in a ring, each with a lantern. Someone cared.
3. **Wide:** the last lantern line leads into a hollow. A tall, bent figure stands there, still carrying a lantern pole, still guiding no one.
4. **Close:** the guide turns. Face partly gone to soft black growth. Eyes still searching for someone to lead.

### Sequence 5: The choice (first restore or kill)
Purpose: the first moment the player's deeds visibly matter.
1. **Fight:** readable, telegraphed. The guide repeats the pilgrim phrase of leading.
2. **The moment:** guide kneels. Lantern flickers. Prompt appears.
3. **Restore path:** the black draws out of the guide into the ground. The guide speaks. The land near them lightens slightly. The player's body shows one small change.
4. **Kill path:** the guide falls. The player draws the power. The land stays dark. The player's body shows a different small change.
5. **Aftermath, wide:** pilgrims on the road react differently depending on the choice.

### Sequence 6: The adapted settlement
Purpose: first grey. People living well inside the dark.
1. **Wide:** a settlement in dark growth. Warm lamplight under black canopies. Children play. Food grows in the film.
2. **Close:** an elder's hands feeding something that changes in front of them.
3. **Conversation:** the elder explains: "This is how we live. Don't take it from us."
4. **Option beat:** the player can later restore this region, ending that life.

### Sequence 7: The cave branch (existing Area 1)
Purpose: reuse what exists. The cave is a place the road runs below, a place people hid.
1. Entry beats from the existing cave concept art, reframed as a detour off the road.

### Sequence 8: Deeper dark and the boss
Purpose: raise stakes, show the cost of Act 1's leaning.
1. Darker region, larger creatures, heavier lighting.
2. A boss that is a person: a warped pilgrim who made it halfway. Defeat or restore.

### Sequence 9: The turn (end of Episode 1)
Purpose: the first true light. This is the wonder moment, and the reveal.
1. **Wide:** the road tops a ridge. Below, a valley in perfect light: still water, hanging dust, frozen birds, a field of white flowers that never bend.
2. **Awe beat:** quiet. Everything is beautiful. P1 and P2 walk in.
3. **Detail:** a hand that has not decayed. A person standing very still among the flowers, eyes open.
4. **Wrongness:** nothing makes a sound. Nothing ends. Nothing decays. A voice: "Stay. It is safe here."
5. **Last shot:** the player's own body, light-leaning now, still. Cut to black.

---

## 3. Rough script (Episode 1 key scenes)

Tone: terse, plain, heavy. People speak like they are tired. Nobody explains the world. Dialogue options are not labelled; the player picks lines and sees consequences.

### 3.1 Opening prompt
> Why do you walk?
> - Someone is waiting for me.
> - I owe a debt.
> - I made a promise.
> - There is nothing behind me.

### 3.2 A pilgrim on the road
> **Pilgrim:** You are going to the Bastion.
> **Pilgrim:** So am I. Everyone is. Keep to the lantern line and you will be fine.
> **Pilgrim:** The dark is thinner there. They say you can breathe.

Player options:
- "I hope you are right." (keeping)
- "What is the line made of?" (returning: curiosity)
- Say nothing.

### 3.3 Waystation scratch-marks (items)
> Day 6. We stay. It is not far.
> Day 9. The well is wrong. We stay.
> Day 11. Someone should go on. I will not be the one.

### 3.4 The guide (in-fight lines)
> **Intro:** "You are late. The others are waiting. Keep to the light."
> **Phase 1:** "Not that way. I know the way."
> **Phase 2:** "Stay behind me. I have never lost anyone." (A lie. He has lost everyone.)
> **Window open:** "I lit every lantern. Did you see them?"
> **Lapse:** "No. I must keep going."

### 3.5 The guide, restored
> **Guide:** I stopped at the cairns. I was supposed to turn back at the third. I couldn't.
> **Guide:** The road does not end where they say it does. The lanterns thin. The ones who go on are not the same when they arrive.
> **Guide:** I do not know what is at the end of it. I only know what it does to people.

Consequence: the player gains a hint (a trail the restored guide marks). Pilgrims met later say: "A guide stopped for you? They don't usually."

### 3.6 The guide, killed
Silence. The player takes something (a lantern, a power). No explanation.

Consequence: pilgrims later say: "Someone put out the guide's lantern." The player's body shows a small mark.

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
Seed lines to be paid off: "Keep going. It is not far." scratched in every waystation; the preserved hand; the lantern line; the child's name carved somewhere unexplained.

---

## 4. Concept art briefs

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
