# Low review triage (L-01 to L-14, T-996)

`game_review.md` is not in the workspace. Item descriptions come from the T-997 plan, so anything the review said beyond that plan is not covered. Art, audio and title follow-ups are monkey ticket T-1033.

| Id | Result | Detail |
| --- | --- | --- |
| L-01 | Closed | Title, palette, city name and trademark check are author and legal decisions. T-1033 (monkey). |
| L-02 | Closed | Tuning sheet is covered by Foundations (`tuning-sheet.md`). |
| L-03 | Landed (doc) | Stale Tana opening text: `weapon-types.md` loadout line corrected; `ch1-plan.md` was already cleaned. |
| L-04 | Landed (doc) | Beat numbering: beats are B06 to B16 in `qa-plan.md` and `ch1-demo-contract.md`. |
| L-05 | Landed (doc) | QA camera table: Z01 to Z06 rows in `qa-plan.md` now match `QaManifest.cs`. |
| L-06 | Landed (doc) | Glossary: `terminology-and-style.md` gains the Clear and states the Still is the light variant. |
| L-07 | Closed | The T-997 plan names four doc fixes for L-03 to L-07 and no fifth item; nothing further to edit. |
| L-08 | Landed | Enum `Affinity` renamed `AffinityKind` (`AffinityTests`). Female body found by the `FemaleBody` marker, not by object name (`FemaleBodyMarkerTests`). Remaining name checks read imported bone, clip and mesh names. |
| L-09 | Landed | Key prompt tokens no longer allocate per call (`KeyPromptTokenTests`). `HitFeel.Play` and `PlayerMotion.FallTracker` already exist, the latter with tests. |
| L-10 | Landed | Four literal menu labels moved to `Loc` keys (`EnMenuTableTests`). The empty SkillTreeUI folder is already gone. Resources fallbacks (female clothing, missing audio) are intentional and stay. |
| L-11 | Closed | Icons and models need art. T-1033 (monkey). |
| L-12 | Closed | Sky art needs art. T-1033 (monkey). |
| L-13 | Closed | Icon pass and death animation need art. T-1033 (monkey). |
| L-14 | Landed, part closed | `Sfx.Clip` picks a variant; pause holds world sound (music and ambience play on); `Cue.Music` is `Cue.MusicBoss`; interface cues no longer cut the previous tail; clip names are unique across the Audio Resources folders, which stay split by zone (`SfxLowItemsTests`). New sounds and the CC BY credit check need audio: T-1033 (monkey). |
