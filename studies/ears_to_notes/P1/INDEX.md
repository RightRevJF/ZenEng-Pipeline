# P1: the writer's own ear, the pairs (songwriting session; PLAN_ears_to_notes.md; first batch 10 Dec 2026)

Each row is a choice between two near things: what was set aside, what was kept, who chose, and the reason in the chooser's words. The status says whether both sides exist as notes. Records are print-chain records (12 ticks to a quarter, chords included) that `oh_measures.Rec` and `build_checks.py` read.

## Window 90's fourteen (songs 22 to 32)

| # | Song | Rejected | Kept | Chose | Reason, in the chooser's words (source) | Kind (Window 90) | Status |
|---|---|---|---|---|---|---|---|
| 1 | 29 | d0468c4ead05 (composite 0.923, #1) | **f10477ea1784** (0.906, #3) | the writer | "the first two picks kept the lifted verse below the refrains and the third was taken" (Window 90; test report) | sections out of order by height | **records written** (replay reproduces the report to the fingerprint: 500 built, 755 attempts, 406 living) |
| 2 | 29 | f9f381fbf3e0 (0.907, #2) | **f10477ea1784** | the writer | as above | sections out of order by height | **records written** |
| 3 | 25 | 290f374a7d5d (0.931) | **255b01910113** (0.924) | the session | "put nine lines' last stressed syllable off the beat ... The engine had no test for this" (test report) | key word as a passing note | **records written** (both runs reproduce the report: first run 480 built, 966 attempts, 88 living, 290f374a7d5d first; the re-search 480, 1,053, 63, 255b01910113 first) |
| 4 | 26 | 9c75cc683 | 66e28508f331 | the session | "left 'mine' unstressed at the end of chorus line 3" (test report) | key word as a passing note | **not reproduced.** The kept run reproduces (500, 578, 474, 66e28508f331). With `phrasestress48`'s line-final adverbs and pronouns emptied, the run is the same, 66e28508f331 first, so the fix that moved the pick is elsewhere (`replays/replay26_*`). The rejected side is not identified. |
| 5 | 27 | the uncapped pick | b4e50177eaf9 (the pick with first_maxpk 2) | the session | "refrain 3 then read above refrain 4 at the join until the first refrain line's peak was capped" | sections out of order by height | **not reproduced.** The kept run reproduces (500, 596, 389, b4e50177eaf9). The run with the cap off gives 275a4da2faa8 first, and none of its 389 living builds puts refrain 3's top above refrain 4's. The fault was "at the join", and the report names no fingerprint for it. The rejected side is not identified (`replays/replay27_uncapped.py`). |
| 6 | 28 | the first pick (FOG an offbeat eighth) | the designed line (FOG on the downbeat) | the session | "put FOG on an offbeat eighth before the bar line, a passing note; the run designed the line" | key word as a passing note | **cannot be tried.** The script keeps only the final code, with FOG designed; the first search's code is gone |
| 7 | 28 | the second pick (GLASS cut to an eighth) | the refit that keeps the held note | the session | "the later choruses let a long pickup cut GLASS to an eighth" | key word as a passing note | **not reproduced** (`replays/replay28_noglass.py`). The kept run reproduces (500, 801, 256, dede2d3b460a). With the GLASS guard removed: 500, 910, 251, pick 7606ec4a72c2, whose GLASS is not cut. The fault appears in 5 of that run's top 60 and in none of the kept run's |
| 8 | 29 | the delivered verses (no seed) | the revision (the refrain's seed in verses 1 to 3) | a reviewer, then the writer | "Line 1 of verses 1-3 now carries the title line's shape a fourth lower" (test report, revisions table) | a line that goes nowhere | **records written** (`export29_seed.py`). The delivered side is the raw pick (its hand trims are not replayed). The revised side is revise_p29.py's seed on line 1 of verses 1 to 3, every other note as delivered. Joins are not re-trimmed. |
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

## Later songs, found so far (the writer's own choices between two sets of notes)

| # | Song | Rejected | Kept | Chose | Reason | Kind | Status |
|---|---|---|---|---|---|---|---|
| 16 | 60 (`songs/p70`) | the re-pick without the chant (`lyric60.nochant.song.json`: "verses that move, a flatter chorus") | **the engine's pick 02d0629cc008** (`lyric60.song.json`), kept as drawn | the writer ("A") | the writer chose the pick that chants over the re-pick that moves (intake LOG) | (against the session's own chant rule) | **both records exist** |
| 17 | 51 (`songs/p61`) | b121d283f86f, the judge's pick (the chorus's first lines chant: A3 six times each) | **89e71513033a**, "the one that moves" | the writer ("A") | intake LOG | a line that goes nowhere | **records written** (`export_engine.py`). The run was redone in a scratch copy and reproduces the report: 1,000 built, 376 living, order a37686ce104b, pick b121d283f86f. |
| 18 | 49 (`songs/p59`, "The World Is Asking") | 625a95a05b1f, 715's pick under v6 (the verse windows chant: repeats 0.594 and 0.576, ceiling 0.362) | **e2b80cdc3a1c**, the re-pick (option C) | the session (the writer: "What's your preference. It's really your song") | intake LOG | a line that goes nowhere (the chanted verse opening) | **records written** (`export_engine.py`). Both v6 runs redone in a scratch copy and reproduced (715's line identical; repick_v6 gives e2b80cdc3a1c). Pair 18b: v4 as delivered, eaf2dcc068b6 (option B), against the same kept record. The v4 run also reproduces, but it comes from a different engine, so the whole song differs |
| 19 | 45 (`songs/p49`, "Before It's Done") | the pick of record 10c3fce99da2 as drawn (verse 2 opens on nine E3s; "You're only in the next room" rushed in sixteenths, then a bar and a half of rest) | **the writer's two hand edits** (edit_p45.py) | the writer ("A", question 16, after delivery) | intake LOG question 16 | a line that goes nowhere; a key line rushed | **records written** (`export_engine.py`). The run and its reproduction run were redone in a scratch copy: order d2ec0ab81d82 both times, pick 10c3fce99da2; edit_p45.py was applied there. |
| 20 | 43 (`songs/p45`, "Blue Movie") | 840d7b4af214, the pick of record by fix 255 (repeats 51% and 48% of moves, over the kept 75th's 40%) | **dc24946f27cb**, the judge's first (the chorus figure from G4) | the writer ("A", question 18) | intake LOG | a line that goes nowhere (too much repetition) | **records written**; the run, redone in a scratch copy, reproduces (1,000 built, 811 living, order df5dff409ad9) |
| 21 | 43 | 8c54529c4c9d, the composite's first inside the kept repeats (judge 1.76) | **dc24946f27cb** | the writer ("A", question 18) | intake LOG | (offered, not taken) | **records written** |
| 22 | 50 (`songs/p60`) | the build without runs, offered to hear first | **f583fd857dda**, the judge's pick, kept ("this melody works for the song") | the writer ("A") | intake LOG | (kept without hearing the other) | the kept record exists; the other build was offered, not heard; to regenerate if wanted |

Not pairs of near notes: song 36's version 2 and version 3 (`songs/p36`) changed words and form as well as notes. The session's own reruns (runs A to C in `songs/p38`) were not the writer's choice.

The 10.20 blind picks are choices among words, not notes: 21 of them in songs 33 to 80's LOGs, each "which line will people quote". They are left out of P1's note pairs; a word-choice list can be made for a lyric study if wanted.

## What remains (to count and sort, next batches)

- **Songs 33 to 80:**
  - choices logged in `intake.py` LOGs: about 60 lines name a pick, a re-pick, a blind pick or a chant re-pick, in 37 songs;
  - mentions in nine test reports (p33 to p42), each naming a set-aside search or hand edit.
  
  Some are word choices (the 10.20 blind picks of a quotable line), not note pairs. Those will be listed apart, since P1 asks for notes.
- **Song 32's V1 to V4.**
- **Song 67's own build 1 against the build that is kept.**

Places for every pair with records are in `PLACES.json`. The chant cases are in `CHANTS.md`.

**Count now (fifth batch, songs 22 to 80 read):** 23 pairs indexed (song 49's v4 against v6 counted as 18b).
- **Both sides as records: 12 pairs.** Song 29 twice, song 25, song 29's seed, song 32's original against V3, song 60, song 51, song 45, song 43 twice, and song 49 twice (18 and 18b).
- **Not reproduced: 3** (songs 26 and 27, and song 28's GLASS).
- **Cannot be tried: 1** (song 28's FOG; the code is gone).
- **Not tried: 1** (song 50's unheard alternative, kept without hearing the other).
- **Described only: 6.**

P1, the writer's ear in his own songs, is about as large as it will get: some twenty choices. That is enough to find candidate kinds; it is too few to prove a rule on its own. The plan's test against P2 and P3 is where a rule would have to hold.

## Pair 24 (12 Dec 2026): song 65, the lead holds under the answers

- **The writer's words:** A, at 11:31 ET, to "the chorus lines end short so the singers can answer. A she holds her last word and the singers answer over it; B keep it as it is; C move on". The choice was made from the printed score and the plan, not by ear from a rendering.
- **Set aside:** build 4 (`songs/p75/lyric65.design4.song.json`). Every answered line's last syllable begins by eighth 12 and is mostly an eighth long (LINE_END_HOLD 0.242, PROSODY_FIT 0.247).
- **Kept:** build 5 (`songs/p75/lyric65.design5.song.json`, stage1 2da8426c, 749.312): the same onsets and pitches, with 13 last notes lengthened under the answers (LINE_END_HOLD 0.364; PROSODY_FIT 0.199, which charges the kept side). Both sides are now records.
- **Place:** the 17 answered lines (Choruses 1 to 3, the Bridge, the Tag); the last stressed syllable of each.
- **Kind:** a held line end against a clipped one. It is the same kind as LINE_END_HOLD and KEY_HELD, chosen by the writer before the measure is read.
- **Who spoke:** the writer's own choice, at the session's recommendation (A was marked Recommended). Flag as the session's recommendation taken: writer_spoke = "chose the recommended".

## The design route's places (15 Dec 2026, songs 65 to 78): `PLACES_design_route.json`

Asked by the maintainer at 08:55. Ten design-route songs; every build set aside and the one kept, with both records (`make_places_dr.py` writes the file and checks each record exists).
- **The writer's: 2.** Song 65's held ends under the answers (pair 24, as above) and song 67's soft piano chords in Verses 2 and 3 (build 7 over build 6, with build 4 offered as option C). Both took the session's recommendation, from a description or a score, not by ear.
- **The session's: 13, listed apart.** Line ends held against clipped (songs 67 and 75); a key word alone at the top (65); a peak missed against met (67); a line end that rests (73); a bridge that climbs (74); and six of texture (answers, doublings, strums; songs 65, 69, 70, 77, 78). In four of them the writer's own design words named the kept side (songs 69, 73, 74 and the strum of 77 and 78), but the choice between builds was the session's.
- Song 72 had one build. The design answers themselves are choices among descriptions and are not listed.
- **Bars added (15 Dec 10:50, judging research's P1_ADMISSION.md):** each place is now the lines where the two records actually differ, inside the place the reason names, each side at its own bars read from the records. A place that is one part (piano, strum, backing or crowd singers, harmonica) is read on that part's events within each sung line, plus any bars where nobody sings. Each entry says where else the two sides differ (`differs_outside_place`), and carries tempo (quarters a minute) and voice type.
