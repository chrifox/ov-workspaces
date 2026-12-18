# Ch1 world rework: plan and proposal

Status: PROPOSAL 2026-12-10. Nothing started, no tickets created. Sources: five expert reviews (art director, game designer, forester, geomorphologist, level designer and cinematographer) of the ch1-vistas run `adhoc.20261210-121128` (8 shots), plus code checks.

## Author decisions (2026-12-10, to log with `ov decide` on approval)

1. Fog: vary hard per zone with a clear upper layer, so landmarks and the scar read. Amends D-135 (which kept 0.042 for gameplay).
2. No "look here" glows. Pull comes from layout, landmarks and unique areas; players find things themselves. Glow stays for close-range loot, lore and POI with distinct colours per category (the loot glow exists in code). Resolves the Z01 hollow: no glow, no marker, as `ch1-zones.md` says, but the hollow must be pulled by layout (sightline, ledge, a broken fence, a trodden track, a pale tree at its mouth).
3. Scope: everything before submission 12-17, including new models and landmark marker C#. Risk accepted against the 12-14 story code freeze; stages below order the work so data-only stages land first.
4. Optional time may grow: main path stays about 18.5 min, optional rises from about 8 to about 12 to 14 min. Detours rejoin the road, add no enemies, reward views, lore and keepsakes only.
5. Z04 waymark stones are replaced (waymark model is for roadside signposting only): the seven slabs use the tombstone model (`Ch1Tombstone`, 2026-12-18); mounds and stakes are still primitives.

Defaults I applied (shout if wrong): Z02 ford is shallow and under 20 m so Tana walks it; nothing is added at the Z04 unaged hand and it is never framed; Z03 keeps one scar landmark only; Z06 stays optional.

## What is wrong (verified)

- Every vista is one teal-green value: fog 0.042 (`Ch1LightingProfile.FogDensity`), fog tint `(0.13,0.2,0.22)`, trees, dirt. Landmarks past about 25 m vanish; the scar, arches and Kvarstad glow cannot be seen.
- Per-zone look exists (`Look/Ch1ZoneLook.cs`: FogScale, tints, FogHeightDelta, sun, saturation) but the deltas are tiny (FogScale 0.75 to 1.5, tints within 5%), so zones do not differ visibly. Volumetric fog already supports height and falloff (`Ch1ZoneFog`, `VolumetricZoneFog`).
- Dressing is near-uniform: `ch1.dressing.json` has the same species mix per zone (alder, bracken, sedge, deadwood, rock, willow; Z01 to Z06 differ by one to five props). Trees come from terrain_mesh `trees` (1300, conifer_ratio 0.8, scale 1.9 to 2.8) and read as one cohort. No ground logs beyond a few, no moss, no spruce, pine or birch silhouettes.
- Terrain is flat: 11 m over about 1 km (about 1%). Zone elevation 0, 1.5, 5, 6, 11, 11. In `mkch1.mjs` 20 relief features, 9 real, 11 are 14 m wide, 1 to 2.4 m bumps. Floor noise amplitude 1.0 m at freq 0.05; fog and a 2 m grid hide anything under about 5 m of relief.
- The generator makes a cliff as a uniform +22 m ramp over 5 m (about 77 degrees) with a single material: Z03's "wall" and no cliff in the Z05 shot. It cannot make ridges, bowls, cut banks, terraces, scree, ledges or boulder fields (verified in `unity_tools/scene/ground.py`).
- Cameras: vistas sit 0.8 to 2.5 m above ground inside forest. Manifest eyes (`QaManifest.cs`) are current and differ from the qa-plan table (qa-plan.md is stale: Z02 eye is (334,126), Z03 (634,184), Z04 (792,256), Z06 (482,274)).
- Z04 stones: `Ch1CastBuilder` instantiates the waymark model (`WaymarkModelResource`, plus `Ch1WaymarkStone.Upright`) for the ring; T-693 added them. They read as roadside markers.
- Concept art is warm, open, has sky bands, river, cottage, ridge and arches; the build shows none in frame.
- Route has one tempo (walk, small beat, rest stone). Only Z06 is a real detour and it is the first cut candidate; the far landmarks (scar from Z03, O1 obelisk, Kvarstad glow) are invisible in fog.

## Zone identities (the design target)

| Zone | Landform | Ecology | Landmark and light | Route and tempo |
|---|---|---|---|---|
| Z00 The Snett | Old clearing, house on level ground | Nettle, raspberry, bramble ring (old habitation); open-grown birch and pine; woodpile, fence footings, fruit-tree root plate | Warm hearth and a torch on a post by the door (no lanterns, D-057), the only warm-dominant place; cold blue-teal outside | Door gap frames the dark road; first thing the player leaves toward |
| Z01 Road start | Moraine: 3 or 4 drumlin rolls 2 to 4 m, 40 to 70 m long, E to W; one 3 to 4 m erratic boulder before S1; hollow way (road cut 1.5 to 2 m deep) through one roll; the crest at x118 | Mature mixed spruce, pine, birch; moss and needle floor; bilberry; a 15 m windthrow gap (root plate, log, rowan regrowth); drystone wall through forest; fog pooling in hollows | Road ribbon to a pale notch; cairn at left third; Tana's torch the single orange point; cool grey-blue, fog about 0.03 | Run, then calm; the most open zone with a visible horizon. Hollow pulled by layout: trodden track, broken fence, a pale dead tree at its mouth, ledge over the road |
| Z02 Riverbend | Meander: 2 to 3 m cut bank (outer), gravel point bar (inner), 1.5 m terrace 25 to 40 m back; road descends 3 m over 40 m, shallow ford (10 to 14 m, 0.3 to 0.5 m deep) at a straight reach, climbs the terrace shoulder | Grey alder carr, willow, bird cherry; wet spruce behind; bands: cattail and iris in water, sedge and horsetail at the margin, meadowsweet and nettle above flood line; drift wrack, stranded logs, beaver-chewed stump | River as a moon-silver ribbon, water specular; the ice-rimmed spring across the river; lightest, most reflective zone; fog 0.04 near water, 0.02 above | Silent. Tempo drops; water is the verb. Far bank reached by the ford gives the view of the spring from the other side (no text, fair-play seed rules hold) |
| Z03 Waystation | 6 to 8 m rock hillock (roche moutonnee): 12 to 15 degree stoss side, 40 to 50 degree lee face 3 to 4 m high, broken by offsets; ruin on the terrace, yard floor 1.5 to 2 m below; hollow-way approach | Abandoned meadow: birch, rowan, aspen, juniper, old fruit trees, one big lone oak or lime; nettle, meadowsweet, dock. Black growth replaces the herb layer and climbs the wall | Ruined stone house and well with an iron cresset (fire basket on a post) swallowed by black ribbed vines; moon glow behind; dead olive-brown, oily black, sickly yellow-green rim; fog 0.035 | Tempo up (the one group fight). Short climb between trees ends at a bank top that opens onto the yard. Roof ledge detour: view of the scar after S3 |
| Z04 Hollow | True kettle bowl: floor 3.5 m below the rim, rim lip 1.5 m above surround, 20 to 25 degree walls, flat floor within r 30; approach climbs 4 m in 60 m to the rim, then descends (rim reveal) | Old shaded spruce in a frost pocket, deep moss hummocks, sphagnum and a small wet fen at the lowest point, very large deadwood in many decay stages, bracket fungi, Usnea | Ring of 7 low grave markers around a central depression, each with a keepsake; bone-pale on near-black; low neutral grey-green fog 0.045 and the existing god rays; the quietest zone | Rim walk, then descent so all three bodies read at once. Nothing at the unaged hand |
| Z05 Cliff foot | Tiered 18 to 22 m bedrock cliff: 6 m face, 3 m ledge at 25 to 30 degrees, 8 m face; 25 m wide gully for the scar; talus apron 8 to 12 m at 35 degrees; detached blocks; convex-concave in plan; short switchback climb to S5 | Pine on scree, rowan, lichen on blocks, crowberry and lingonberry on rock, stunted pine, seep stain | Sheer pale cliff rim-lit by a higher moon, black scar lit by the moon, one warm torch at the arena edge; cold blue-black, fog 0.025 | The exam. Cliff rises out of fog on the last switchback; first visible thing is the torch |
| Z06 Arch knoll | 5 to 8 m esker or knoll ridge, 14 m crest, 50 to 70 m long, asymmetric flanks (25 degrees, 35 on the lookout side), tor of 2 or 3 blocks, bald-rock lookout bench; road spirals up the east flank with a switchback | Wind-pruned open pine and juniper heath, heather and reindeer lichen, thin soil, bare rock, erratics; one veteran pine; the dry, open, least-corrupted zone | The only zone above the fog: fog drops below the player, stars, arch silhouette on the horizon, faint warm Kvarstad band; fog 0.012 | Optional. Climb through tight trees ends at an open lip, arches at the frame edge |

Shared stand-transition rules (forester): zone borders are 30 to 60 m clines, never hard masks; shrub and sapling fringe at forest to open edges; two or three tell species cross each border by 20 m (Z01 to Z02 spruce, birch, alder as ground wets; Z03 to Z04 meadow, scrub, spruce; Z04 to Z05 spruce, pine, scree). Corruption spreads along gradients from low wet ground upslope and takes shade-tolerant and wet-site plants first (nettle, moss, berry shrubs, iris and horsetail, lichen).

## Cameras (vista plan; manifest is the source of truth)

Raise to a crest, bank, ledge or lip, 4 to 8 m where terrain allows; foreground silhouette, clean sky band, one warm or pale accent at a third intersection; cut 6 to 10 m sightline corridors. FOV 55 to 62.

| Zone | Eye and look-at (map metres, Y snapped) | Idea |
|---|---|---|
| Z00 | Eye (18,134) 1.5 m, look (33,130.5) | Doorway reveal; hearth the only warm light; raise or remove the ceiling beam from frame; ember point light about 2200K range 6 m |
| Z01 | Crest apex about x118, 1.8 m, look toward x175, pitch -2 | Road ribbon to a vanishing point, cairn left third, pale sky band; clear a 10 m corridor; make road about 15% lighter than the verge |
| Z02 | Bank (300,126) at 4 m, look along the river | Water as the leading S-curve, dead tree silhouette, moon glint; low ground fog with a clear layer above |
| Z03 | (600,150) to (640,200), 2.2 m, cresset or well post in foreground | House roofline against sky, cresset warm point; thin canopy on the sightline |
| Z04 | (788,252) 1.6 m, look (800,282), move the centre trunk off axis | Ring around a central depression, bodies in near-mid, moon shafts; do not frame the unaged hand |
| Z05 | Rise 6 to 8 m high at (930,268), look at the cliff base | Pale cliff backdrop, arena as stage, one torch; boulder foreground left |
| Z06 | Knoll lip (482,274) 1.8 m, look NNW to the arches | Cliff-edge view, cairn silhouette at left, arches pale and far, Kvarstad glow |
| Area | (330,60,40) at least 20 m above canopy to (620,10,230), FOV 55 | Aerial: road ribbon and river, moon behind left; needs the height fog |

In-game reveals (each doubles as a beat): Z01 existing blind crest (hold the dip dark, drop pitch 3 degrees at the apex); Z02 bend around a bank, river sound rises, gap in the trees at about 95 m opens the moonlit water; Z03 short climb ends at a bank top that opens onto the yard; Z04 one-tree-wide gap, then the ring, duck ambience 60% for 1.5 s; Z05 switchback with the cliff rising out of fog, torch first; Z06 climb through tight trees ending at the open lip.

## Atmosphere recipe (moon stays fixed per D-097)

- Global: two-layer fog, low layer 0 to 3 m at about 0.05, upper layer above 6 m at about 0.015, lighter horizon band, so trunks, cliffs and arches rise clear of mist. Moon rim light on key silhouettes; one warm or pale accent per zone; player and Tana's torch are the brightest things.
- Per-zone fog density, tint and ambient: Z00 warm interior spill against cold exterior; Z01 cool grey-blue 0.030, low east moon rim on the road; Z02 teal 0.040 near water and 0.020 above, specular water; Z03 desaturated olive-brown 0.035, warm cresset pools; Z04 neutral grey-green 0.045 low, darkest ambient, keep the god rays; Z05 cold blue-black 0.025, cliff rim-lit; Z06 clearest 0.012, widest horizon, warm Kvarstad band. Ambient shadow floor +10% in Z01 to Z02 and -15% in Z04 to Z05. Make zone deltas large enough that the difference reads at a glance.
- Detail to design in stage 1: sun disc scaling already exists (`SunSkyScale`, D-137); keep it.
- Area corruption effects (2026-12-15, dark default only, branch `area-fx` in lumb): the dark state adds smoke rising from the ground in patchy cells around each player (allowed on the road, thinned to nothing within 6 m of a cairn and back to full by 14 m), rot on bark and ground, withered ground cover, low black tendrils around trees and rocks, and an oil film on the river. All read one dark-area factor (`_Ch1AreaKind`, `_Ch1AreaLevel`, cairn clear) pushed by `AreaEffects`, so a light set can be added later as another `AreaEffectKind` without editing the dark effects. The Draw outcome ramp, per-zone dark flags and the hard cut to the sun state are not built yet. Player body corruption follows the same language: every Ch1 player has a faint default mark (spread 0.06), dark marks are wet black skin with restrained teal veins and wisps rising from the hands and neck, light marks are frost speckle with a soft glow, and marked players and the corrupting guide get measured eyes (teal dark, pale gold light, violet guide) that stay off the hostile colours (ghoul mint, spider violet, boar red) and the dog's amber. Hostile and Scruff eyes are now placed from the measured head shape instead of the head bone pivot.

## Stages (one worker per stage; do not split further per the no-splitting rule)

Ordering reason: data-only first, C# and models last, each stage shippable on its own. All tickets are created as drafts, unassigned, outside the active milestone (an active milestone auto-readies drafts). No playtest tickets; the author reviews vistas ad hoc.

**Stage 1: look and cameras (data only, about 1 to 2 days).**
- `Ch1ZoneLook` table and `Ch1LightingProfile` values per the recipe; two-layer fog; moon rim light; warm accents as point lights (hearth, cresset, torch).
- Raise and reframe the manifest vista eyes (`QaManifest.cs`), update qa-plan.md table to match, add a Z04 shot that excludes the unaged hand.
- Z04 ring: replace waymark-model stones in `Ch1CastBuilder` with leaning, half-buried slabs (built 2026-12-18 with the tombstone model, `Ch1Tombstone`: 0.5 to 0.7 m showing, 0.3 m sunk so the plinth is buried, 5 to 15 degree lean, a light moss wash per stone, not solid) or plank stakes with a hung boot; keep keepsakes; the waymark model is then only used by roadside stones.
- Dressing: per-zone species weights and counts in `ch1.dressing.json`, clumping, size range 0.4 to 1.6 with a few veterans, clearings (windthrow, bog, stone field), fallen logs and root plates, per-zone ground litter and moss colour. Regenerate `ch1.woodland.json` via `refs/ch1/woodland.py`.

**Stage 2: generator and scene (Python plus `mkch1.mjs`, about 2 to 3 days, parallel with Stage 1).**
- unity-tools ground.py: cliff face breakup (multi-scale noise, tiers and ledges, noise-offset foot, slope-and-noise Cliff, Rock, Ground material split); `bowl` and `ridge` relief types; asymmetric cut bank and terrace for streams (outer-bend depth 1.5 to 3 m); long-wavelength noise and domain warp (floor octaves 0.02 to 0.04 at 1.5 to 3 m, warp 8 to 15 m, hills allowed inside zones); scree fan and boulder field deposit; a 1 m grid option for ravines if needed. Tests next to code. Keep `ground.py` files small (health guard).
- `mkch1.mjs`: new zone elevations and relief (5 to 15 m features) for the table above, hollow way, Z02 descent, ford and terrace, Z03 hillock, Z04 bowl and rim climb, Z05 tiers and gully, Z06 knoll; 6 to 10 m lateral wander on the road at 40 to 60 m spacing; remove stale `first-fight` tag on Z02. Validate, then rebuild per the 12-06 recipe (scratch config, never `refs/ch1/out`), install by cp, refresh the plan map, rebuild the Ch1 scene in the editor and commit before QA.

**Stage 3: landmarks, models, markers (C# and art, about 2 to 3 days).**
- `landmark` and `vista` marker kinds: unity-tools plan_svg and legend, `Ch1SceneLoader`, tests; sky-glow marker per vista for Kvarstad.
- Models (primitives first, replace later): ruined house with well and iron cresset for Z03, grave slab for Z04 (done 2026-12-18: one rounded headstone model, "CC0 - Tombstone" by plaggy, CC BY 4.0, sunk to 0.5 to 0.7 m, lower than a waymark; no variants), spruce, pine and birch silhouettes, moss and lichen trunk variants, bilberry ground shrub, big stump or root plate, bracket fungi, cliff-face rock material. Human ticket (asset sourcing, ask before heavy Blender runs) for any model that must come from outside; primitives cover the gap.
- Pines (2026-12-16): the woodland generator (`refs/ch1/woodland.py`) still emits `pine`, and the game renders that kind with the spruce model at pine height and a slimmer girth (`Ch1DressingModels.TreeModels`), since the cylinder and sphere pine read as a ball on a stick. A real pine model dropped at `Resources/Ch1/Dressing/pine` needs only its own entry in that table; regenerating the woodland changes nothing.
- Detours built in the scene: Z01 hollow with layout pull and ledge view, Z02 ford and far-bank view, Z03 roof ledge and scar view, Z04 rim walk, Z06 stronger lookout. Scar made visible from Z03 (fog and rim light per the recipe).
- New POI glow category colour distinct from loot and lore, used only at close range.

**Stage 4: review.** The author runs `ch1-vistas` again (commit first, QA runs from a committed checkout; workers do not run QA) and judges each zone for distinctness and focal strength.

## Rule conflicts and risks

- Freeze: Stage 3 C# lands against the 12-14 code freeze; author accepted. If a stage slips, cut Stage 3 models to primitives, not Stage 1.
- D-135 amended by decision 1 (log it).
- Docs to update after approval: `ch1-zones.md` (zone geography, hollow cue, optional minutes), `qa-plan.md` (camera table), `design/maps` plan SVG.
- Fair-play seeds unchanged: Z02 spring has no label or light, Z04 unaged hand never framed or touched, nothing eats the dead.
- No new enemies; Z02 stays enemy-free apart from the two sleeping boars.
- Verified limits: the designer did not view shots 2, 3 and 6 (I did, same verdict as the other reviewers); terrain numbers in the geomorphology review used the `valley.json` preset, corrected here from `refs/ch1/ch1.json` (floor_amp 1.0, floor_freq 0.05); fog 0.042 confirmed in `Ch1LightingProfile`.

## Expert coverage

Art director: identity, palette, light, shot critique. Designer: pacing, detours, reveals, rules. Forester: per-zone ecology, edges, corruption order, scatter needs. Geomorphologist: landforms, route shape, generator gaps. Level designer and cinematographer: cameras, reveals, fog recipe, Z04 markers. Gaps I judged covered by these five: lighting engineering and audio (reveal ducking and river fade already specified; ambience per zone is not in scope). Add a technical artist or audio designer review if you want them.
