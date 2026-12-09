# J1, the known-answers table: rule file (judging research, 9 Dec 2026)

Written and pushed **before any measure is read on any row below**. The marks are already known to everyone, me included (the thread holds them), and so are two numbers: the composite gave V3 0.896 and the original 0.880 (the maintainer's 29 Nov post). Nothing else has been read on these records under this framework. The plan is `coord/PLAN_the_framework.md` on luthier-v8-stage1 (fdd2435d), J1: one row per song we can rank, one column per measure that exists today, read on the whole song, section by section. The question is which measures order the rows the way the marks do.

## What J1 can and cannot do (said first)
J1 has 4 to 6 rated songs. A measure that gets every pair right could still be luck: with 4 rows the chance is 1 in 12, and with 6 rows it is 1 in 60. With about 30 columns, two or three would pass by luck alone on 4 rows. So **J1's job is to rule measures out.** A measure that misorders songs whose marks we hold fails the plan's test 3 and ranks nothing. Passing J1 is needed, but it is not proof. The proof is test 2, on corpora (J2).

## The rows
Marks as the thread gives them. Every row stays provisional until the songwriting session's S1 confirms that the record here is the one that was rated.

| Row | Record | Mark | Status |
|---|---|---|---|
| S52 "The Room Next Door" | rebuilt by its own `songs/p62/build_p62.py` from the committed `melody_shaped.json` (the third edition, with parts) | "in the nines", taken as 9 | rated, exact if S1 agrees |
| S54 "The Man Mama Prayed I'd Be" | `songs/p64/build_p64.py` on the pick of record d12c2728e6f1, **only if** rerunning `melody_l7_p64.py 1000 main` (PYTHONHASHSEED=0) reproduces order 63a84b18e7dc | 9 | joins only if it reproduces; otherwise left out and said |
| S55 "Your Yard Man" | `songs/p65/build_p65.py` on 8fcba32b9784, **only if** the rerun reproduces order 000c3f344509 | 9 | the same |
| S70 "Strangers Till the Chorus" | `songs/p80/lyric70.run.song.json` (the record in the folder on 29 Nov 04:40, which the maintainer named for finishing) | 6.6 | rated |
| S76 "The Luthier Who Could Not Hear" | `songs/p86/lyric76.run.song.json` (the same) | 6.4 | rated |
| V3 | `studies/production/song32/fourteenth_reading.song.json` | 5.5 | rated |
| V4 | `songs/p32/v4/i_took_him_for_the_gardener_v4.song.json` | not rated | shown; in no pair |
| G32 lines | song 32's original: only its 15 exact lines are in the repository (`songs/p32/song32_notes.json`; the 9 Nov melody cannot be rebuilt) | by construction | the construction pair below, for measures read line by line |

**Counted pairs:** every pair of rated rows whose marks differ by at least 0.5. On 4 rows that is S52>S70, S52>S76, S52>V3, S70>V3 and S76>V3 (5 pairs). If S54 and S55 join, every nine is placed above S70, S76 and V3 (11 pairs in all). Nines are not paired with each other. S70 and S76 (0.2 apart) are not paired.

**The construction pair:** the original's 15 exact lines against the same 15 lines (same section, same line number) in V3, and separately in V4, for every measure that can be read line by line (self-consistency, Module 0.4's bands and the gap readings, read on those lines only). Expected order: original > V3. Original against V4 is shown, but it has no expected order.

## The common reader
One reader takes either record shape (the engine's `.song.json`, or a production `song_record` from a build script) to: the sung lead notes as (on, dur, midi, section, line) in ticks (12 to a quarter), section kinds from the form, the bar length, and the tonic. The tonic is the calibration tonic the composite expects: a minor key is read as its relative major, as song 32's script read D minor as F. Harmony voices and parts are read too, but no measure that exists today reads them; J3 will. Coverage is reported: the share of the song's sung notes that each measure's native form reads.

## The columns (each with its direction declared now)
1. **The composite** (`lib/luthier/old_composite.py`, Modules 1 to 8). *Native*: `score(V, H, ...)` on the first verse and the first refrain or chorus, exactly as the code runs; a row with no refrain or chorus (S76) is N/A. *Whole*: the same score on every consecutive pair of sung sections (previous as V, current as H); the mean over pairs, a gate death scoring 0; and the share of pairs that die. Higher is better.
2. **Its six terms**, read **ungated** (the code's own formulas without the early returns, so every term has a number): spectral S, CMP, memory horizon, surprise (ic), realness and fit. Native and whole (the mean over pairs). Higher is better for each, as the composite's weights use them.
3. **Module 0.4's four bands** (`design_judge.invariants`: steps, leaps, gap-fill, tessitura). Whole: read over every sung line. For each band, the distance outside it (0 when inside), lower is better; and the number of bands inside, higher is better. Section by section: the share of sung sections inside all four, higher is better.
4. **Self-consistency** (`run16/assist/r16_7_self_cloze/self_cloze.score_lines`) over every sung line in song order, higher is better; and the mean of each section's own score. **Distinctness** needs each song's own pool of builds, which the rated songs do not have: not computed, and said so.
5. **The engine-gap readings** (`features13.base`: unison_share, top_pc_share, rhythm_rep3, phrase_range, phrase_notes, n_dur). Read per sung section as a clip, then the median over sections. Each is scored as its distance from the real-hit median, in units of run 18's gap (|x − real| / |real − engine| from `run18/experiments/engine_gap18/result.json`). Lower is better, each on its own and as the mean of the six.

## Verdicts (the rule)
For each column: **orders as the marks do** = every counted pair right (a tie counts wrong); **mostly** = at least 80% of counted pairs right; **does not** = fewer. Each column also gets its construction-pair verdict (original over V3: right or wrong). A column that **does not** order the rated rows, or gets the construction pair wrong, is recorded as failing test 3 of the plan.

The same table answers the plan's dissection: for the composite, what share of each song's sung notes its native form reads, and whether its whole-song form orders differently from its native form.

## What would change this file
Nothing after it is pushed. If S1 shows that a record here is not the one that was rated, that row is rerun on the right record under this same rule, and both readings are reported. If the reader turns out not to do what this file says, it is fixed to the file, the first run is kept, and both are reported.
