# P1: the writer's own ear, the pairs (songwriting session; PLAN_ears_to_notes.md; first batch 10 Dec 2026)

Each row is a choice between two near things: what was set aside, what was kept, who chose, and the reason in the chooser's words. The status says whether both sides exist as notes. Records are print-chain records (12 ticks to a quarter, chords included) that `oh_measures.Rec` and `build_checks.py` read.

## Window 90's fourteen (songs 22 to 32)

| # | Song | Rejected | Kept | Chose | Reason, in the chooser's words (source) | Kind (Window 90) | Status |
|---|---|---|---|---|---|---|---|
| 1 | 29 | d0468c4ead05 (composite 0.923, #1) | **f10477ea1784** (0.906, #3) | the writer | "the first two picks kept the lifted verse below the refrains and the third was taken" (Window 90; test report) | sections out of order by height | **records written** (replay reproduces the report to the fingerprint: 500 built, 755 attempts, 406 living) |
| 2 | 29 | f9f381fbf3e0 (0.907, #2) | **f10477ea1784** | the writer | as above | sections out of order by height | **records written** |
| 3 | 25 | 290f374a7d5d (0.931) | the re-search's pick (0.924) | the session | "put nine lines' last stressed syllable off the beat ... The engine had no test for this" (test report) | key word as a passing note | regenerable: `melody_p25_v1.py` is the first run's script; next batch |
| 4 | 26 | 9c75cc683 | the re-search's pick | the session | "left 'mine' unstressed at the end of chorus line 3" (test report) | key word as a passing note | regenerable with the line-final reading switched off in a copy; next batch |
| 5 | 27 | the uncapped pick | the pick with first_maxpk 2 | the session | "refrain 3 then read above refrain 4 at the join until the first refrain line's peak was capped" | sections out of order by height | regenerable with the cap off in a copy; next batch |
| 6 | 28 | the first pick (FOG an offbeat eighth) | the designed line (FOG on the downbeat) | the session | "put FOG on an offbeat eighth before the bar line, a passing note; the run designed the line" | key word as a passing note | regenerable without the design in a copy; next batch |
| 7 | 28 | the second pick (GLASS cut to an eighth) | the refit that keeps the held note | the session | "the later choruses let a long pickup cut GLASS to an eighth" | key word as a passing note | regenerable with the old refit; next batch |
| 8 | 29 | the delivered verses (no seed) | the revision (the refrain's seed in verses 1 to 3) | a reviewer, then the writer | "Line 1 of verses 1-3 now carries the title line's shape a fourth lower" (test report, revisions table) | a line that goes nowhere | `revise_p29.py` and `songbook_v1.md` hold both; next batch |
| 9 | 32 | the refrain line G G G A G A (0.878) | the hand-picked variant reaching D5 (0.880) | the writer | Window 90: "a refrain line sat on G G G A G A under a D5 title" | a line that goes nowhere | the rerun does not reproduce (335 living, not 348; Window 91). Kept side exists; the rejected line only as the pitches named |
| 10 | 32 | TREES on a weak eighth | TREES on the beat | the writer | Window 90 | key word as a passing note | described; the kept side exists |
| 11 | 24 | chorus lines ending clipped | held endings | the session | Window 90 | key word as a passing note | described only; the clipped build was not saved |
| 12 | 22 | instrumental lines circling one note | the revised lines | the session | Window 90 | a line that goes nowhere | described only |
| 13 | 22 | a harmony in fifths ("hollow") | the revised harmony | the writer | Window 90 | (texture) | described only |
| 14 | 25 and 26 | arrangement arcs: an interlude above a chorus; the last choruses level with the first | the arcs mended | the session | Window 90 | sections out of order by height | described only |

## Beyond the fourteen, in hand now

| # | Song | Rejected | Kept | Chose | Status |
|---|---|---|---|---|---|
| 15 | 32 | V3, the automatic fourteenth reading (outside rater 5.5: "square and repetitive", "block triads") | the original of 9 November (the writer: "This is the level you need to get to") | the writer and an outside rater | both records exist (`studies/framework/gardener_original.song.json`; `studies/production/song32/fourteenth_reading.song.json`, stage1) |

## What remains (to count and sort, next batches)

- **Songs 33 to 80:**
  - choices logged in `intake.py` LOGs: about 60 lines name a pick, a re-pick, a blind pick or a chant re-pick, in 37 songs;
  - mentions in nine test reports (p33 to p42), each naming a set-aside search or hand edit.
  
  Some are word choices (the 10.20 blind picks of a quotable line), not note pairs. Those will be listed apart, since P1 asks for notes.
- **Song 49's chant re-pick** (e2b80cdc3a1c set aside for chanting, the writer's choice).
- **Song 32's V1 to V4.**
- **Song 67's own build 1 against the build that is kept.**

**Count now:** 15 pairs indexed. 2 have both sides as records (song 29). 1 more has both sides as existing records (song 32, original against V3). 5 are regenerable next. 7 are described only, with no saved notes for the rejected side.
