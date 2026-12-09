# Labs

Status: 2026-12-08, planned. Dev builds and Unity play mode only.

A main menu button "Labs" opens a screen of tiles. Each tile drops the player into the game at a chosen point with a prepared story state, for fast iteration without playing from the start.

## Screen

- Tiles ordered top to bottom, left to right, grouped by chapter/area, then zone (Ch1: Z00..Z06).
- Tile = vista image + name label (e.g. "Ch1 Z03"). Images are the `ch1-vistas` shots (qa-plan.md revision 2026-12-08, T-691). A tile without an image shows the label only.
- Keyboard and controller navigable like the other menus (MenuKit).
- Only in dev builds (`Debug.isDebugBuild`) and the editor; the button does not exist in release builds.
- Later: beat tiles (`ch1-beats`) in a second group. Not in the first version.

## State (decided 2026-12-08)

Each tile has a preset state a player would plausibly have on arrival (weapon gift taken, guide stage, deeds, keepsakes). Only where the decision tree has already branched before that zone does the tile show a small variant picker:
- Z00 torch choice (before Z01).
- Z05 outcome Restored / Killed / Skipped (for the exit look-back and anything after Z05).
Reuse the forcing code in `Debug/Ch1DevState.cs` and `Ch1ValleyForce` instead of writing new state setters. Presets are data rows, one per tile, listed beside the QA vista rows so the zone list stays in one place.

## Open

- Tile images are PNGs the author copies from `ch1-vistas` output into a Resources folder (workers do not run QA). Alternative later: render the tile live from the vista camera.
- Co-op: first version is single player.
- Which spawn point per zone: use the zone's route marker (same XZ as the vista camera's zone).
