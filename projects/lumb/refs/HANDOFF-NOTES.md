# Handoff notes

Facts that lived only in assistant memory until 2026-12-21. Design decisions are in `decisions.md`; this file holds operational facts that have no other home.

## Unity Fellowship submission (2026-12-18)
- Submitted before the 23:00 Stockholm deadline. Build v0.14.0 on itch (scratchrune.itch.io/lumb, password-protected, single-player demo).
- Trailer: unlisted YouTube link https://youtu.be/9TCuO8O0UZA (rough cut, game music, no recorded audio).
- Deck: the claude.ai slides artifact "Lumb: Unity Fellowship pitch deck", exported to PDF by the author.
- Cover and key art are AI-generated with Google Search AI Mode (Nano Banana 3). The commercial-use terms check and a rights-audit line for them are still open.
- Keep the itch link and password unchanged, bump the version on each upload, test a build before replacing it.
- Terms: launch before 2028-03-01 (2.1(c)); clawback if the project is abandoned (5.8); the Grant Agreement overrides the terms.

## Audio sourcing
- The author picks Freesound clips and pastes URLs; clips are cut with `unity-tools audio/clean_cue.py`, logged in `refs/audio/proof-log.csv`, credited in `Assets/Game/Menus/Resources/Audio/AUDIO_CREDITS.txt`.
- Freesound candidates the author rejected for breath, get-up cloth, effort and card sting (do not offer again): SpaceJoe, abrmy, Keskaowl, Potapooo, nomiqbomi.
- Cues wired in code but with no clip as of 2026-12-15: restore_drain, kill_hush, bloom_open, silence_bed. Verify against `Resources/Audio` before listing gaps; `audio/board.json` was stale.
- The chest designer name is not recorded for the credits line.

## Tripo characters and heads
- Warped, black and see-through player models (2026-12-03) had three causes: nearest-face weight copy from segmented Tripo parts bled the torso into the arms; each Tripo part has a differently named UV map, so joining kept only the torso UVs and the bake sampled a black corner; a 3.5 mm voxel remesh turned thin hair and cloth into lattices with inside-out faces (5 mm fixed it).
- Tripo heads are a thin face mask fused with the hair, with no skull behind it (2026-12-05). A procedural hair shell could not mate with the mask. The fix is a rebuilt head (ticket T-014 in unity-tools, T-040 in lumb).
- Player bodies were reproportioned with shared joint targets (stature 0.875, hips .55, hip joint .52, knee .284, ankle .048, shoulder joint out .095, elbow .245, wrist .343). Warping cannot fix baked sculpt or texture; arms stretched past about 8 percent need girth compensation.
- Dogs, guide and other Tripo rigs must use Mixamo bone names. Lumb creatures face Blender +Y with the default FBX export.

## Clothing
- Latest fit config is `refs/characters/fit_v100.json` with bodies `refs/player_v2/build/{male,female}/Player*_fit.fbx`; do not use `player_starter.json`. Older outfit configs: `player_starter.concept14f.json` is the last concept-14 outfit.
- Unity orders FBX materials by first face use, not config order; ClothingVisual surfaces must follow that order. A new FBX `.meta` needs `globalScale` copied from a working clothing meta (1.9565).
- Unity batch shots fail while the editor is open; ask the author to close it.
- Expert reviews fail every shot by design; use them for ranked defect lists, not as a pass gate.
- Show the concept image to the author and get it approved before building. Time-box to about six build and shot loops per round.
- Cloth simulation on thin hems near other garments shreds. Static loft plus variants is more reliable; do not loosen the fit gate, back off cinch and ease_ends instead.
- Open from the last clothing round: Alma V-neck edge ragged, small blue trouser patch through the vest back hem, trousers and boots fail the stretched and sharp limits, hem spring chains in Unity were never compiled.
- Progress screenshots for clothing went to `Downloads\clothing_v2`.

## Textures
- `unity-tools texture review|fix|duplicates|install` is committed and pushed. Open items: regenerate Ground and Rock at higher resolution (installed at 369 and 246 px per metre against a 512 target, no ticket), 57 MB of identical PNGs across Ch1 and Village, Rock and Aquifer_Moss normals not unit length, thresholds calibrated only on these textures.

## Playtest bot
- Runs only in `B:\Users\confo\repos\_wt\lumb-playtest` (rule in lumb `CLAUDE.md`). The command block is in `reports/ch1-playtest-run-2026-12-13.md`; bot documentation is `archive/design/playtest.md`.
- Branch `ov-parked/T-718` in lumb holds the parked Gate runner; do not restart it.
