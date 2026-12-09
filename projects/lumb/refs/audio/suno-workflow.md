# lumb audio workflow: Suno

Rule (fellowship terms 6.2): own or hold rights to everything shipped, AI included. A track with no proof row is not imported.

## Account (do once, before generating)
1. Subscribe to a paid Suno plan. Free-tier tracks are non-commercial; verify current terms on suno.com/terms and save a screenshot to `refs/audio/proof/terms-YYYY-MM-DD.png`.
2. Generate only while the paid plan is active. Rights are tied to the plan at generation time.
3. Download WAV where offered, else MP3.

## Style bible (paste at the start of every Style prompt)
`grimdark dark-fantasy score, sparse, slow, no vocals, no drums unless stated, low strings, bowed metal, solo cello, distant choir pad, wide reverb, D minor, 50-70 BPM`
- Instrumental toggle ON. Exclude styles: `vocals, pop, EDM, upbeat, guitar solo, lyrics`.
- Per-cue line goes after the bible. Generate 4 per cue, keep at most 1.

## Guide motif (the emotional spine)
One 4-note falling phrase on solo cello (D-A-F-E), reused in every music cue and changed as the guide worsens. Restore ends it resolved, kill leaves it unresolved.
- Clean: `solo cello, four-note falling motif, plain, sad, human, no vibrato exaggeration` (road, menu)
- Detuned: same, `detuned, bowed metal shimmer` (mid chapter, tension)
- Fragmented: same, `broken, fragments over a low ostinato` (boss)
- Ending glimpse (Kvarstad sky-glow only): a single held major third, no choir elsewhere.
Silence is part of the score: no music in the cold open, at the dying pilgrim, at the remains ring, at the restore-or-kill choice, or in the dead ring (T-616).

## Cue sheet
| Cue file | State | Per-cue prompt | Length | Loop | Tool | Status |
|---|---|---|---|---|---|---|
| music_ch1_ambient | Road theme, calm | lone cello, slow open fifths, lonely road, hopeful trace | 2-3 min | yes | Suno | todo |
| music_ch1_tension | Danger near | low pulse, rising strings, no resolution | 1-2 min | yes | Suno | todo |
| sting_ch1_end | Ch1 end card | single dark chord, long decay, unresolved | 8-15 s | no | Suno | todo |
| boss loop (replaces submerged.wav) | Boss fight | heavy low strings, taiko-free ostinato, 70-85 BPM, menacing | 2-3 min | yes | Suno | todo |
| menu loop (replaces main_menu.mp3) | Main menu | sparse piano and drone, haunting, slow | 2-3 min | yes | Suno | todo |
| guide_corruption | Guide worsens (replaces heartbeat fallback) | layer 1: slow sub drone 40-55 Hz with slow tremolo; layer 2: dark bowed-glass harmonics, no melody; generate as two separate files | 1-2 min each | yes | Suno | todo |
| amb_tone | Dead-ring / dark bed | sustained drone, no melody, no rhythm | 1-2 min | yes | Suno | todo |
| amb_wind, amb_birds, amb_murmur, amb_crows | Beds | Suno is poor at these | n/a | yes | SFX tool or Freesound with proof | todo |
| Death, success, failure stingers | States | short dark chords | 3-8 s | no | Suno | todo |

Priority order if time runs out: road theme, boss loop, end sting, tension, amb_tone, guide_corruption, menu loop.

## Not Suno: sound effects (tool or Freesound with proof row)
Silent today: Impact (heavy cloth-and-flesh thump, 60-80 Hz body, short wet crack, 0.3 s), Dodge (cloth whoosh, leather creak), Death, water footsteps (boot in shallow river, gritty, 0.4 s), block, player_hit. Make 3 variants each (`name`, `name_2`, `name_3`). Zone beds: road river and thin wind; waystation creak, drip, murmur; dead ring has no birds, only a far sub tone.

## Avoid
Taiko or big orchestral hits, jump-scare stings, a melodic loop under dialogue, constant drones, choir except the one ending glimpse.

## Steps per cue
1. Generate 4 in Suno with bible + cue line.
2. Pick one. Log a row in `proof-log.csv` (job link, plan, date, prompt, file name).
3. Download WAV, then master it with unity-tools (once: `pip install -e .[audio]` in `repos/unity-tools`):
   - Loops: `python audio/master_cue.py in.wav <drop>/<cue>.wav loop -20 3` (trims silence, 3 s equal-power crossfade so the end meets the start, RMS -20 dB, peak max -1 dB).
   - Stings and one-shots: `python audio/master_cue.py in.wav <drop>/<cue>.wav once -18` (1.5 s fade-out).
   - Beds: loop mode at `-26`. Stereo is kept. WAV in, WAV out (MP3 cannot be read, so use the paid WAV download).
4. Run T-612. It imports from `drop/` and writes the AUDIO_CREDITS line from the proof row.

## Freeze
New audio after 2026-12-13 needs a logged exception in `Docs/RELEASE_FREEZE.md`. Finish generation by 12-12.
