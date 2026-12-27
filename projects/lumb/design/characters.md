# Fixed pilgrims: Elias and Alma

Status: current as of 2026-12-10. Source: D-139, D-144 and `coop-story-plan-final.md` sections 2, 4, 5 and 10. This page is the detail page for the two protagonists; other docs cite it and do not repeat it.

## Shared rules

- Two fixed pilgrims, Elias (male rig) and Alma (female rig). There is no character creator, no appearance or gender choice, no name entry. The pick at the title is one button: Elias or Alma (solo, Elias default). In co-op the second player's picker greys the taken rig and pre-selects the other; the first confirm locks.
- Silent and unvoiced, always. No spoken lines, no thoughts on screen, no narrated reason for walking. Origin is one object, the tally stick (D-139).
- They are not kin and not strangers. Nothing on screen says how they know each other. The couch supplies the bond; no shared backstory, no lines, no staged hug.
- They play identically. Any mechanical difference between them would imply a class. Sex of the rig changes only the model and the walk and run clips.
- No faces in close-up on camera in the game, no MetaHuman, no new bodies. Head close-ups exist only as model references (see Concept art needed). They are told apart at 40 m by silhouette plus one accent colour, never by face.
- Tint, decal, prop, material state or particle on the existing rigs only.
- Marks sit on the drawing arm: scar (one pale raised line, cap 2, cleared at a rest or by a Restore), vein (dark thread from the palm, one segment per Absorb, never cleared, neutral black-blue, never an accent colour). Restore adds no scar or vein; its lean pales the skin slightly (`attunement-rules.md` section 2).
- Fingertip corruption is drawn in the skin, never as attached geometry (T-1041). `CorrosionOverlay` builds a mask at runtime from the distal finger bone weights and the position along the last phalanx, and `Corrosion.shader` blends a soft gradient to the tip: near black for shade; for light, pale until 35% of the bar, then a gold glow. It is driven by `CorruptionStage.FingertipStrength`, is absent on a new character, grows gradually with the bar, and is skin-only (gloves, other garments, creatures and the guide never draw it).
- Both Draws share one gesture (Spell_Simple Enter, Idle, Exit; standing, arm outstretched); only colour and VFX differ. A partner who does not Draw turns and lowers the head.

## Elias (male rig)

| | |
|---|---|
| Look | Nordic Viking-age man, 180 cm, about 30, slim, lean and toned from labour, not muscular; rugged, tired, poor, ragged and weathered, never polished. Blond hair short at the sides and back or fully tied back, one or two side braids, nothing long and loose; full blond beard, short to medium. Weathered road clothes and the worn gear below, round shoulders, wide planted stance. Plain, ragged, nothing heroic |
| Silhouette | Broad, round-shouldered and wide in stance, short braid, no mantle; the larger bedroll makes a bar across the lower back. Reads heavy, grounded at 40 m |
| Accent | Rust-orange on three surfaces: wraps, strap, flat pouch patch (no sash: the tunic hangs straight). Warm and muted, never the bright orange of a torch |
| Tally stick | Hangs on a neck cord; the left hip is free for the sword |
| Draw arm | Right (scar and vein sit on the right forearm) |
| Posture | Squared, weight back on the heels when waiting; low, hand open for Restore; rocks back one step when Absorbing |
| Never | Speaks, laughs, flinches on camera, plays differently from Alma |

## Alma (female rig)

| | |
|---|---|
| Look | Nordic Viking-age woman, 175 cm, about 30, slim, lean and toned from labour, not muscular; fierce, tired and weathered yet attractive, no scars, never polished. Blond hair fully braided, one thick back braid or two crown braids, no long loose hair. Weathered road clothes, the worn gear below, a short hooded mantle, narrower frame. Plain, ragged, nothing heroic |
| Silhouette | The hooded mantle gives a peaked head and a short cape line at 40 m, with the long braid when the hood is down. The bedroll is on both pilgrims, so it does not tell them apart. Reads narrower and upright |
| Accent | Deeper blue-teal about 2F6F8F on four surfaces: mantle trim, wraps, strap, flat pouch patch. It must never be confused with cairn teal 7FD6C8 (bright, luminous, pulsing). Alma's colour is dull cloth, never emissive |
| Tally stick | Hangs on a neck cord |
| Draw arm | Left (scar and vein sit on the left forearm) |
| Posture | Upright, hands low; low, hand open for Restore; rocks back one step when Absorbing |
| Never | Speaks, laughs, flinches on camera, plays differently from Elias |

## Worn gear

Build standard for hair and worn gear (shapes, bones, textures, budgets, fit over the tunic): `hair-and-gear.md`.

Both pilgrims wear the same set, each with their own strap colour. Approved pictures: concept board, Equipment (worn), Worn gear. Where a picture and this list differ, this list wins.

| Piece | Elias | Alma |
|---|---|---|
| Strap | About 6 cm wide, right shoulder to left hip, closed by an iron ring; a second plain strap lies loosely round the hips | About 4 cm wide, left shoulder to right hip, closed by a bone toggle |
| Flat pouch (lore, keepsakes) | Right hip, about 17 x 19 cm, stitched patch | Right hip, about 15 x 17 cm, stitched patch |
| Round pouch (herbs, materials, ingredients) | Drawstring, beside the flat pouch | Drawstring, beside the flat pouch |
| Bedroll | 50 cm long, 18 cm thick | 46 cm long, 17 cm thick |
| Forearm wraps | Rust-orange | Blue-teal |
| Tally stick | On a loose neck cord that drapes over the collarbones; the stick hangs on the breastbone, outside the tunic and in front of the strap | Same |

- The bedroll is sized to hold a real one-person blanket. It lies level across the lower back just above the tunic hem, tied and hung from the strap with thick rope, about 13 mm.
- Each end of a forearm wrap has a folded cloth cuff, tucked under at the rim, with a cord wound twice round it and knotted, so the wrap cannot unwind.
- Nothing pulls in the waist of the tunic. The left hip and upper back stay clear for the sword, shield, bow and quiver.
- The tally stick swings more freely than the pouches: it sways, lifts and bounces lightly with movement, then settles hanging straight down.
- The arms swing slightly wider while a bedroll is worn, so they do not pass through it or the pouches.

## Tally sticks

Alder rod, branded BLEKLUND (the river village, D-145). Inspect view (2 s): one deep crossed notch (year 100, "due") and about 50 shallower notches in another hand. Item text: "Half a tally. The city keeps the other." One pilgrim: a single stick with a blank mark beside the notch ("room for a second", not a death). Two pilgrims: two sticks cut from one rod, grain matching, each with its own glyph. It is the origin object (D-139) and the Ch7 halves-meet payoff.

## Concept art needed (for an artist or Tripo)

Rules for all: grimdark but readable, semi-realistic stylised and painterly, clothed concepts show no faces in close-up (hooded or turned), no lanterns, no heroic gold light, moon-blue rim. Briefs 13 to 15 in `art-requirements.md` section 5 hold the detail.

1. Elias base model: 180 cm, slim and weathered, plain worn briefs only, T-pose; full body front, side and back plus head close-ups front, side and back (blond braids, full beard). Board group Base models.
2. Alma base model: 175 cm, slim and weathered, plain worn briefs and strapless bandeau (nothing over the shoulders), T-pose; same six views (blond braids). Board group Base models.
3. Both: 40 m silhouette strip, from behind, against a pale dusk road, accent only readable as one colour band each.
4. Accent placement sheet: rust-orange (wraps, strap, pouch patch) and blue-teal 2F6F8F (mantle trim, wraps, strap, pouch patch) next to a swatch of cairn teal 7FD6C8 to prove they differ.
5. Props: bedroll (tied, untied), short hooded mantle, kit (sword, shield), neck cord with the stick.
6. Tally stick: inspect close-up, deep crossed notch plus about 50 shallow notches in another hand, BLEKLUND brand, grain match for the pair.
7. Draw poses: Restore (low, hand open), Absorb (hand closes, rock back), witness (turned, head lowered), each for both pilgrims.
8. Marks: scar and vein on the drawing arm at 0, 1, 2 segments.
9. Mini-boss coat: two end states (restored, seated and still; absorbed, crumbling empty coat).
