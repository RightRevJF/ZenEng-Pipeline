# Turning the passing packages into the engine's defaults: the rule, prepared and NOT taken

28 November 2026, 22:02 ET. Written in the writer's absence so the step is ready when he has read the 04:00 briefing. **Nothing in this file is done until he says so.** The songwriting session ruled (16:22 ET) that the maintainer turns the switches into defaults under a rule file with the byte checks, and that it then checks, ports the spec and writes the edition's notes.

## What would become the default, by metre (4/4 is untouched)
**Pop 3/4** (passed unseen on songs 70 and 72): LUTHIER_TABLE_3_4 (the pop table), PLAN_3_4, RANGE_3_4=centres, COPY_JOIN, STRESS_3_4, SHARED_BARS, TITLE_ROOM=0.001, TITLE_840=2, TITLE_ENTRY=pickup, TITLE_EDGE, TITLE_FRESH, TITLE_NOWAIT, SECTION_DENSITY=3, REST_TABLE, PICKUP_WINDOWS=0, AGAIN_INSIDE, AGAIN_REFIT=2, AGAIN_RUNS=2, AGAIN_WORDS, EARLY_TABLE, SOURCE_WORDS, SOURCE_STRESSED, CEILING_TABLE, BAR_MEMORY=64, MELISMA_FOLLOW, OCTAVE_OUTSIDE, MELISMA_RATE=2, MELISMA_3_4.
**6/8 folk** (passed unseen on songs 77 and 76; song 69 on the earlier form): LUTHIER_TABLE_6_8 (the folk table), PLAN_6_8=folk, TITLE_ROOM=0.001, COPY_JOIN, TITLE_ENTRY=pickup, TITLE_NOWAIT, TITLE_FRESH, AGAIN_INSIDE, AGAIN_REFIT=2, SHARED_BARS, SECTION_DENSITY=3, REST_TABLE, PICKUP_WINDOWS=0, TITLE_840=2, AGAIN_RUNS=2, TITLE_EDGE, JUDGE_DERIVED=1, SPAN_OCTAVE, ECHO_ROOM, TITLE_OWN.
**Not made a default, and why:** LUTHIER_FORMULA_SHARE (the hybrid: passed every seen lyric in both metres, not yet an unseen one); LUTHIER_JUDGE_DERIVED and TITLE_OWN in 3/4 (passed the seen 3/4 lyrics tonight, not an unseen one); LUTHIER_PICKUP_BEAT (failed); the judge's floors (=2).

## How (each default is the switch's passing value where the switch is unset; setting a switch to 0 or "off" restores today's behaviour, so every default can be turned back)
## Marks, all to be met before the edition is called done
1. **Every 4/4 song byte for byte:** every `songs/p*/lyric*.song.json` in 4/4 that the engine checks reproduce today.
2. **Each passing record reproduced with no switch set:** songs 70 and 72 (3/4), 77 and 76 (6/8), from their run copies and seeds: the same pick and notes as their run records.
3. The seen 3/4 and 6/8 lyrics with no switch set equal tonight's package records.
4. Room files; the README's table of fixes and switches brought up to date; the known faults said in the edition's notes: verse chords stand still in 3/4 (749.263); the old charge still reads the whole song against single tunes in 6/8 (749.272); a derived ceiling on notes a second and a derived size for the beats are owed (749.273); the tables' licences (Hooktheory non-commercial; Wikifonia in copyright) before any public app.
