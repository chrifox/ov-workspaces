# Ch1 audio rights

Source of truth per clip: `refs/audio/proof-log.csv` (source, licence, date, proof) and `Assets/Game/Menus/Resources/Audio/AUDIO_CREDITS.txt` (credit lines shown on the credits screen). Machine-checked list of every shipped asset: `Assets/Game/Provenance/provenance.txt` (T-934).

Status values: `credited` (licence known, credit line present where required), `suno` (Suno Pro, proof in `refs/audio/proof/`), `unknown` (must be replaced before release, D-054).

| Clip | Used for | Licence status |
|---|---|---|
| music_menu.wav | Main menu music | suno, Suno Pro, Lumb workspace, imported 2026-12-06. Replaces main_menu.mp3 (Uppbeat), which is no longer in the build |
| music_ch1_ambient, music_ch1_tension, music_boss, amb_tone, guide_corruption, guide_corruption_2 | Ch1 music beds, boss, drone, Guide corruption | suno, Suno Pro, Lumb workspace, imported 2026-12-06 |
| music_ch1_combat.wav | Combat music | suno, Suno Pro, https://suno.com/s/dz8tydLlefRJ8MZ9, generated 2026-12-17 |
| sting_ch1_end.wav | Ch1 end sting | suno, Suno Pro, 2026-12-06 |
| scruff_bark, _2, _3 | Scruff's barks | credited; "dog tripple bark" by crazymonke9, Freesound 418108, CC BY 4.0, credit on the credits screen |
| scruff_whine_3 | Scruff whine | credited; "dog whining sound" by Piink_Aces, Freesound 257824, CC BY 3.0, credit on the credits screen |
| scruff_growl.wav | Scruff's growl in the opening | credited; "Dog Growling" by DaniloSFX, Freesound 672736, CC0, `Assets/Game/Cast/Resources/Audio/Tana_Scream_Credit.txt` |
| scruff_whine, _2 | Scruff whimper | credited; Freesound 495656, CC0 |
| menu_click, menu_back, menu_confirm, menu_tab | Menu clips | credited; Freesound 478197, 699323, 353974, 726518, CC0, 2026-12-08 |
| menu_focus.wav, ui_open.wav | Menu focus, UI open | credited; Freesound 528561 and 82383, CC0, 2026-12-19 |
| amb_wind, amb_wind_2, dodge_cloth | Wind beds, dodge cloth | credited; Freesound 210220, 638434, 163164, CC0, 2026-12-19 |
| boar_death, boar_charge_2, boar_charge_3, boar_scrape | Boar | credited; Freesound 492654 and 492655 by TheVeoMammoth11, CC BY 3.0, credit on the credits screen |
| amb_river, shrine_rest, bloom_open, stone_scrape, death | Z02 river, shrine, growth gate, slab, Kill ending | credited; CC BY 4.0, credit on the credits screen |
| arrow_release, arrow_impact | Arrow fire and hit | credited; Freesound 179996, CC0, 2026-12-16 (replaced the unproven clips) |
| spider_alert.wav | A spider noticing the player | credited; CC0, cut from spider_chitter ("Spider Chattering.wav" by spookymodem, Freesound 202108): 0.5 s from 1.75 s, mono, 40 Hz high-pass, 0.08 s fade-out, peak -3 dB, with unity-tools `audio/trim_sfx.py`, 2026-12-25 |
| water_splash_small.wav | Landing in shallow water (caption "[Small splash]", volume 0.45, World bus, in `Ch1Cues`) | credited; CC0, cut from water_splash.wav ("Splash.ogg" by egomassive, Freesound 536740) with unity-tools `audio/clean_cue.py`, 2026-12-25 |
| All other Freesound cues (footsteps, swings, parry, impacts, bell_toll, heartbeat, boar, ghoul, boss, spider, chest, take_item, water_splash, kill_hush, restore_drain, spider_screech and the rest) | Ch1 | credited; CC0 per proof-log.csv |

Deleted 2026-12-06 for no provable source and since replaced: ambience_loop, submerged, main_menu.mp3 and the old unproven menu, parry, sword_swing, heartbeat, spider and footstep clips. Nothing in the build is `unknown` for audio.

CC BY clips and models, including the plaggy tombstone, are listed on the credits screen with a note that clips were cut or converted. The Suno AI-generated content disclosure is on the credits screen (`CreditsText.AiDisclosure`) and must be repeated in storefront AI disclosures (Steam).
