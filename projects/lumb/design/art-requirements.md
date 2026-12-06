# Concept art and storyboard requirements (Ch2 to Ch7 and cross-cutting)

Status: draft plan, 2026-12-02. Built from the chapter plans (`ch2-climb.md` to `ch7-bastion-gate.md`), `creatures.md` and D-064 to D-066. Existing art counts are from `concept_art/` (Ch1 is well covered; Ch2 to Ch7 are thin).

Rules that apply to everything (board.json rules): scene shots are balanced state unless a brief says otherwise; every zone gets a dark and a light redraw from the approved balanced image; no lanterns, no crosses; one world, three states (silhouettes stay, colour and overlay props change); lonely and sparse. Sound is the lead fair-play read, so every state study also needs a sound note in its brief.

## 1. Priority order

1. **P1 Unblocks chapter builds:** key zone art per chapter (balanced), Counter-Pilgrim, Herd-Mother, ferryman, Drowned Surge, Keeper, child's toy.
2. **P2 Fair-play and payoff:** the Ch1 look-back states (Ch2 first switchback), Ch3 turn, Ch7 complicity shot, fair-play seeds, crow and dog thread.
3. **P3 State studies:** dark and light redraws for every P1 zone.
4. **P4 Support:** creatures roster sheets, flora sheets, props, UI, maps.

## 2. Per-chapter requirements

Existing = images already in `concept_art/`. "Need" = new or redrawn. Each zone listed needs a balanced key image, then dark and light redraws (P3), unless noted.

### Ch1 The Low Road (existing: guide 18, shrine 5, waystation 2, hollow 2, arch knoll 2, road start, road, riverbend)
Need (from story.md section 9): guide replacements (woman, mid-to-late 30s): travelling at three corruption stages, fight at the cliff foot, restored, fallen, left kneeling. Waystation balanced reference. Fair-play seeds: clean spring (Z02, with watercress), unaged hand (Z04) with crows ignoring it. The guide's dog (lone cur) sheet. Alder baseline forest key image.

### Ch2 The Climb (existing: cliff 4, settlement 1)
Need:
- Z01 first-switchback lookout in all three states (dark, restored, kneeling figure) as the Ch1 deed payoff. Existing `climb_cliff_004` is one state only.
- Z02 lower switchbacks; Z03 ledge settlement (balanced and the thin-family restored state); Z04 Chimney Stair (night, drop ambush); Z05 resting shrine lookout with the very still pilgrim; Z06 the nest and Herd-Mother arena.
- The elder; the Counter-Pilgrim (first appearance); the child's lullaby or lintel carving with the placeholder name.
- Creatures: cliff goat, ledge wolf, brood-chick, Herd-Mother (boss sheet, three phases).

### Ch3 The Arches (existing: area 1, overlooks 1, gorge 2, turn 2, apprentice 3, fall 3)
Need:
- Z01 rim road at first light; Z02 barred bridge; Z03 safe-ground loop; Z04 still valley (balanced is the wonder moment, light is its own key state); Z05 apprentice redraw (leather apron, stilled, hanging dust, frozen birds; story.md item 5); Z06 failing arch and the staged three-drop fall (storyboard).
- Counter-Pilgrim, older. Frozen hare, hawk, frozen swallows. Frost plants and the 'stand still' puzzle read.
- Mercy ending image for the apprentice.

### Ch4 The Aquifer (existing: aquifer 1)
Need: all six zones are new: landing pool; braided galleries (high, wet, low); ferryman's crossing (the stilled ferryman, the child's toy on the far bank); drowned cathedral with shaft light; sump gate; upwelling. Dark seep where the Ch1 black surfaces. Cave eel and blind bat pair. The ferryman sheet.

### Ch5 The Escape (existing: escape 1)
Need: collapse hall; fault stairs (two parallel stairs and a rift bridge); the crack with the queue and the surface road overhead (lookout); cistern climb; the Drowned Surge (boss sheet, chase phases); daylight mouth at the queue foot. The animals-leave-first beat.

### Ch6 The Tithe and the Terraces (existing: tithe 3)
Need: queue foot; the stilled line (sparse living among stilled, including the Ch2 pilgrim); tithe stalls and the clerk (four routes: pay, fight, speak, sneak); lower terrace hub; the forge and the smith (duel); high terrace vista (wall and glow only). Terrace water source. The Counter-Pilgrim near the front. Tithe mastiff, doves, mules. The apprentice's hammer.

### Ch7 The Bastion Gate (existing: bastion 4, gate 2)
Need: gate court; keepsake hall (the kept memory); the Keeper's stair and the Keeper (person-boss with talk-down); the arch and the 'oh' complicity shot (citizens mirror the player's deeds and attunement); warden hound pair; the single living dog; kept garden with no leaf litter. Gate banners redrawn without crosses. Ring diagram relabelled (no 'City of Ascent'). The Bastion is far north and off-map: key art must show distance, not proximity.

## 3. Cross-cutting requirements

| Area | Need |
|---|---|
| Characters | Counter-Pilgrim (older at each appearance), elder, smith, apprentice, ferryman, tithe clerk, the Keeper, the ruler and child (hold) |
| Creatures | Roster sheets for the 16 archetypes in creatures.md, each in balanced, dark and light; boss sheets for the Herd-Mother and the Drowned Surge |
| Animals | The crow in the three states plus absent; the dog thread (cur, Counter-Pilgrim's dog, mastiff, living dog) |
| Flora | Alder baseline plus the per-chapter list in creatures.md (state variants) |
| Props | Shrine family per chapter (S1 to S6 in all states), keepsakes (pilgrim's token, guide's staff, apprentice's hammer, the child's toy), lookouts, shortcut gates, tithe table |
| Pilgrim | Attunement stage updates for Mend scars (the wound moved onto the body) |
| UI | Mend (no charges, partner prompt, scar), attunement stages, shrine rest, deed-less HUD |
| Maps | Per-chapter map SVG and scene.json for Ch2 to Ch7 (same pipeline as Ch1); overview map v2 with the Bastion off-map, the surface road and the elevation profile |
| Key art | Bastion from afar (far north, glow only) and the full ring city (Ch6 vista and Ch7 'oh'); main menu background |
| Menu vignette (Ch1) | 3D set for the main menu, see concept_art board scene main-menu-vignette and D-074: cairn, rocks, alder, dead trees, bracken and sedge tufts, ground patch, far plate; prefab Resources/MenuStage/Ch1_Vignette.prefab with anchors CharacterSpot, CrowPerch, CairnTop |

## 4. Storyboard requirements

Each chapter storyboard follows the Ch1 form in `preproduction.md`: purpose, numbered shots, choice cards. Missing for all of Ch2 to Ch7. Shots are thumbnails first, then promoted to concept art.

| Chapter | Storyboard needed | Key shots to thumbnail |
|---|---|---|
| Ch2 | full | first-switchback payoff (3 states); settlement elder scene; Counter-Pilgrim at the fire; Chimney Stair drop; still pilgrim "rest here"; Herd-Mother fight |
| Ch3 | full | first daylight and the arches; barred bridge; the still valley (wonder, then the wrong detail); apprentice scene (restore, kill, skip, mercy); the staged fall in 3 drops |
| Ch4 | full | landing pool; three braided routes; ferryman and the toy; drowned cathedral shaft light; the black seep from Ch1 |
| Ch5 | full | collapse; fault stairs; the crack and the surface road; the water catching a player (swept to landing); Surge phases; daylight mouth |
| Ch6 | full | queue foot (sparse); the clerk and four tithe routes; the smith and the apprentice's hammer; the duel; high terrace wall and glow |
| Ch7 | full | gate court; keepsake hall; Keeper fight and talk-down (including the ruler grieving); the arch and the complicity shot; the living dog |
| Cross-cutting | needed | deed callbacks as small panels (each NPC's 3 reads); the Counter-Pilgrim thread across Ch2, 3, 4 and 6; the child's name and toy thread; Mend using the partner |

## 5. Board.json changes (made 2026-12-02)

`concept_art/board.json` now has one scene per zone for Ch2 to Ch7 (ids `climb-z01` ... `bastion-z04`, round 3), each with a balanced key shot and beat shots as `needed` briefs (foreground, midground, background, light, then sound, gameplay read and state notes). zone scenes with a `Zxx key` shot plus numbered `Zxx beat N` shots (every zone has at least one beat), a Chapter card per chapter, plus `cast-late` under Characters: 26 character and creature sheets (existing `sheet` profile, front and side on flat grey, 4:3, balanced state, no gear), plus `npc-gear` under Objects (8 prop sheets for NPC and boss gear). Ch3 Z06 (the fall) is not added: its three approved shots already exist. Ch1 is not re-briefed.

## 6. Open

- Name of the ruler's child (needed on the lintel art).
- Telegraph sentences per creature before boss and creature sheets are briefed.
- How many state redraws can be afforded: if budget is tight, do dark and light only for Ch2 Z01, Ch3 Z04, Ch4 Z03, Ch6 Z03 and Ch7 Z04.
