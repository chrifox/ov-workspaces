# Ch1 audio rights

Status values: `credited` (licence terms known and credit file present), `unknown` (origin and licence not recorded; replace before release, D-054). Unknown stays unknown until someone records the source.

Source of truth for credits: `Assets/Resources/Audio/Botkin_Credit.txt`.

| Clip | Used in Ch1 for | Licence status |
|---|---|---|
| main_menu.mp3 | Main menu music, "Defending the Village" by Benjamin Botkin (uppbeat.io/contributors/benjamin-botkin) | credited; Uppbeat licence terms not verified here |
| ambience_loop.wav | Dusk ambience loop (Ch1Audio) | unknown |
| submerged.wav | Boss music (Cue.Music, crossfaded by Ch1Audio) | unknown |
| boss_enter.wav | Boss enter sting | unknown |
| heartbeat.mp3 | Guide corruption cue fallback | unknown |
| restore.wav | Restore ending | unknown |
| parry.mp3 | Parry feedback | unknown |
| sword_swing.mp3 | Weapon swing | unknown |
| arrow_release.wav | Arrow fired | unknown |
| arrow_impact.wav | Arrow hit | unknown |
| bell_toll.wav | Death toll | unknown |
| take_item.wav | Item pickup | unknown |
| water_splash.wav | Water splash ("Splash.ogg" by egomassive, Freesound 536740) | credited; CC0 |
| footstep_dirt_1.wav to footstep_dirt_5.wav | Footsteps on road and ground | unknown |
| footstep_stone_1.wav to footstep_stone_6.wav | Footsteps on stone (Z03 yard) | unknown |
| jump_start.wav | Jump | unknown |
| jump_land.wav | Landing | unknown |
| spider_hurt.mp3 | Creature hurt | unknown |
| spider_death.mp3 | Creature death | unknown |
| spider_chitter.ogg | Creature chitter | unknown |
| spider_screech.wav | Spider alert ("Beetle Squark5.wav" by warrenXG, Freesound 502211) | credited; CC0 |
| death.wav | Guide boss Kill ending fall ("deep bass rumble 3.wav" by ERH, Freesound 34187) | credited; CC BY 4.0, credit in `Assets/Game/Menus/Resources/Audio/AUDIO_CREDITS.txt` |
| kill_hush.wav | Kill ending hush ("exhale spacy spooky.wav" by flint10, Freesound 197547) | credited; CC0 |
| restore_drain.wav | Restore ending drain ("Magic disappearing/appearing" by Tetoszka, Freesound 538013) | credited; CC0 |
| bloom_open.wav | Growth gate opens ("Ripping and Tearing Roots" by Sabacky, Freesound 774142) | credited; CC BY 4.0, credit in AUDIO_CREDITS.txt |
| stone_scrape.wav | Grave slab slide, not wired yet ("stone_tile_dragging_friction_scrape_m10.wav" by johanwestling, Freesound 460180) | credited; CC BY 4.0, credit in AUDIO_CREDITS.txt |
| menu_click.mp3 | Menu click | unknown |
| menu_back.mp3 | Menu back | unknown |
| menu_confirm.mp3 | Menu confirm | unknown |
| scruff_bark_1.wav to scruff_bark_3.wav | Scruff's barks in the opening (split from a 3-bark file, source not recorded) | unknown |
| scruff_growl.wav | Scruff's growl in the opening ("Dog Growling" by DaniloSFX, Freesound 672736) | credited; CC0, credit file `Assets/Game/Cast/Resources/Audio/Tana_Scream_Credit.txt` |

Not present in Resources/Audio though mapped in Sfx.cs (silent until added): dodge, impact, guide_corruption. Source of truth for credits is now `Assets/Game/Menus/Resources/Audio/AUDIO_CREDITS.txt` and `refs/audio/proof-log.csv`.
