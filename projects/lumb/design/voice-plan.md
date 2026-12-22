# Voice and vocal plan

Status: current as of 2026-12-22 (T-965, includes T-994)

Planning only. Line text lives where it is today (code and `script.md`) until the T-964 script data gives each line an ID.

## Middleware decision

**Unity built-in audio stays. No FMOD, no Wwise.**

Reasons:
- Few lines: each is six words or fewer (D-205), a handful per speaker.
- The pieces exist: the mixer already has a Voice group and a Voice volume setting (`MixerBuilder`, `VolumeSettings.Voice`), and T-993 adds ducking, reverb and a voice cap.
- Agents cannot open or hand-edit middleware projects, and builds are batchmode only.
- Middleware adds licence terms, a bank build step and integration work.

**Revisit when any one is true:** more than 300 voiced lines; runtime localisation of voice; adaptive music that needs sample-accurate layering AudioMixer cannot do.

## Speakers

Protagonists never speak (VISION). "Now" is the count of distinct lines in code or docs today. "Budget" is the target. Recording owner "author" means the author casts and records a human actor (monkey ticket). No text-to-speech in shipped builds.

| Speaker | Where | Sound | Now | Budget | Recording owner |
|---|---|---|---|---|---|
| Tana | Ch1 arena and boss | voiced, plus breath, rasp, groan | 9 | 9 to 12 | author |
| Dying pilgrim | Z02 | voiced | 5 | 5 to 8 | author |
| Orrin Pell | Z03 ruin | voiced | 8 | 4 to 8 | author |
| Passing pilgrim (planned) | Z01 end | voiced | 0 | 4 to 8 | author |
| Gravedigger (planned) | Z02 spade grave | voiced | 0 | 4 to 8 | author |
| Waystation keeper (planned) | Z03 S3 rest | voiced | 0 | 4 to 8 | author |
| Kneeling pilgrim, teaches the Draw (planned) | Z04 | voiced | 0 | 4 to 8 | author |
| Orderly, mine steward, marsh walker | Z03a, Z04b, Z07c | efforts only; no lines planned | 0 | 0 | author |
| Smith | Aquifer sandbox, Ch6 | voiced | 7 | 8 to 12 | author |
| Elder | Ch2 (`script.md` 3) | voiced | 4 | 4 to 8 | author |
| Voice from the stillness | Ch3 (`script.md` 4) | voiced, the only heavy processing | 1 | 1 | author |
| Unplaced pilgrim | `script.md` 5 | voiced | 3 | decide when placed | author |
| Pilgrims after the guide | Ch2 on (`script.md` 2) | voiced | 3 | 3 | author |
| Apprentice, Counter-Pilgrim, tithe keeper, ruler's agent, child, Keeper | Ch2 to Ch7 | voiced if given lines | 0 | set with the chapter script | author |
| Found-note narrator | find notes (D-183) | captions only today; whether a voice reads them is OPEN for the author | 0 | one per note if voiced | author |
| Still pilgrim | Ch2 lookout shrine (`STORY.md`) | voiced | 1 | 1 | author |
| Elias and Alma | everywhere | effort, hurt and death only, never words | male only (D-096) | 2 sets | author |
| Scruff, creatures, ghouls | everywhere | non-verbal | see gaps | owned by T-993 | author |

Ch1 total: 22 lines now, up to about 60 with the planned NPCs.

NPC placement is provisional (D-208), so the manifest is keyed by speaker and line ID, not zone.

**Delivery.** Low, close, dry, tired. Little processing.

**Lines to fix before recording.** Over six words: Orrin "You walked on from the dying one."; Smith "I hear it. The anvil. It's far away." and "Thankyou stranger. The shade has lifted." (seven with "Thank you" spelled out); the lines in `script.md` sections 2 to 5. Wording to check against D-204: Smith "It's dark. Where is the forge?".

## Subtitle rule

- Every voiced line has a subtitle with the same line ID and exact words.
- It stays up for at least the clip length and never under 2 s.
- It follows the Subtitles, text size and background settings (`SubtitleStyle`).
- A line with no clip shows its subtitle even with Subtitles off, so it never fails silently.
- Gap today: `DyingPilgrimPrompt` draws its own text and ignores the Subtitles settings (ticket V3).
- Non-verbal vocals that carry information get a caption through `CaptionTable`.

## Playback rules

- Voice lines use the Voice mixer group and duck Music and Ambience.
- One line at a time per speaker; later lines queue.
- 3D at the speaker, with a 2D fallback when out of range.
- In co-op a line plays once for both players. It never blocks a beat; walking away skips it.

## Vocal gaps

| Gap | Today | Ticket |
|---|---|---|
| `guide_voice_breath`, `guide_voice_rasp`, `guide_voice_groan` | loaded by `GuideVocalCue`, no files, so silent | V6 |
| `player_effort`, `player_breath` | hooks silent until imported (`audio/board.json`) | V6 |
| Female hurt and death variants | none (D-096) | V6, V7 |
| Creature vocals | missing ones are listed and filled under T-993 | T-993 |

## Sourcing and rights

Every imported clip gets a rights register entry: file, speaker, performer, licence, date. A clip without one does not ship.

## Follow-up tickets

Not created yet. Code tickets do not wait for recordings: hooks stay silent until clips arrive.

| ID | Ticket | Size | Label | Deps |
|---|---|---|---|---|
| V1 | Voice line manifest keyed by line ID, with a test that every line is six words or fewer | S | toaster | T-964 |
| V2 | Voice line player: queue, ducking, co-op, missing clip, EditMode tests | M | toaster | V1, T-993 |
| V3 | Route every spoken line, including the dying pilgrim, through the subtitle rule | S | toaster | V2 |
| V4 | Casting and recording brief | S | monkey | V1 |
| V5 | Record and import the Ch1 lines | M | monkey | V4 |
| V6 | Record efforts: both pilgrims, Tana's three guide vocals | S | monkey | none |
| V7 | Pick hurt and death clips by rig, falling back to the male set | S | toaster | none |
| V8 | Rights register entries for voice and vocal clips | S | monkey | V5, V6 |

The review items H-54 and M-90 named by T-994 were not found in the workspace and are not folded in.
