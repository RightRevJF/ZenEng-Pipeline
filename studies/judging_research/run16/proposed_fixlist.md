# Proposed list from the judging research, run 16 (for the maintainer)

29 November 2026, the 02:17 ET pass (notes first; no paper). Proposed by Jason Bryant from the judging research. Docs: "Proposed fix list: judging research, run 16" (link in the thread post); the pass's report "Judging research, run 16" (https://claude.ai/artifact/NfQJdom9mzafseqMhP7yvo). Source: studies/judging_research/run16 on the judging-research branch (report.md, brainstorm.md, chair.md, first_principles.md, experiments/*/RESULT.md).

Nothing here is in the engine. Labels R16-1 to R16-6 are proposal labels; the maintainer assigns 749 numbers to whatever is taken up. Every item is rule first: read, then decide.

**Checked on origin/main (5889d0a3), the maintainer's branch (luthier-v8-stage1) and the thread before proposing, read only.** `songs/p68/fixlist_v54.md` is the latest list (last item 749.280); `lib/luthier/REVIEW_stage35.md` the latest review. The engine's `lib` tree on main is unchanged since run 15 (c8b590f3). Nothing open proposes a rhythm-over-pitch reading, a phrase-head reading or a self-consistency reading, so nothing below repeats an open item. No post since run 15 asks anything of the research.

## At a glance

| Item | What | Kind | Engine touched? |
|---|---|---|---|
| R16-1 | The 4/4 gap has not narrowed (fresh builds, two seed sets): six gaps at run 13's sizes | Reading (rule first) | No |
| R16-2 | The strongest gate trial yet: rhythm repeating more than pitch (+0.63 log-odds) | Reading, gate trial only | No |
| R16-3 | Phrase heads repeat, tails move; figures return within seconds | Reading (new, notes only) | No |
| R16-4 | Pitch placement: hits are self-consistent peaks a little more than the engine | Reading | No |
| R16-5 | The repeated-notes lead passed once, but reads as "less information a note" | Note, no gate | No |
| R16-6 | Answers to the thread | Answers | No |
| Carried | R15-1, R15-2, R15-6, R14-1, R14-3, R12-3, R11-3 | | |

## In short

The engine's 4/4 melodies are told from real hits as easily as in runs 13 and 15 (AUC 0.983 on fresh seeds), and every gap is the same size: the engine has not changed. Tried as gates on the builds, five gaps can be narrowed by choosing among builds, and the best single gate is "rhythm repeats more than pitch". Two new universal shapes appear on hit melodies and are reversed in the engine: a returning phrase keeps its opening (the engine keeps its ending), and figures come back after a few seconds (the engine after a whole line). Against covers, one formula passed, but its sharper reading says it is mostly the old pitch-entropy finding of run 11; the timing of repeated notes was killed.

## R16-1. The 4/4 gap, read rule first
**Status:** reading. **Problem:** the gap list has not moved since run 13. **Evidence (notes_first and engine_gap16; seeds 1600 + song and 2600 + song; 1,200 builds each, eight spent songs; main 5889d0a3):** real hit 10th / 50th / 90th, then the builds' median: repeated notes 0.00 / 0.18 / 0.50, builds 0.385; commonest-pitch share 0.24 / 0.34 / 0.51, builds 0.455; phrase range 4.5 / 9 / 18 semitones, builds 5.8; distinct note lengths 2 / 4 / 6, builds 6.0 (at the real 90th); notes a phrase 6 / 18 / 54, builds 9.25; rhythm 3-grams heard before 0.21 / 0.54 / 0.84, builds 0.37. Every builds' median sits inside the real 10th to 90th range (note lengths at its edge), so by the rule no gate is proposed. **Fix:** none. **Check:** the same table on the next engine edition on main.

## R16-2. Rhythm repeating more than pitch: the strongest gate trial
**Status:** reading; a gate trial, not a gate. **Problem:** real melodies repeat their rhythm more than their pitch (as folk songs everywhere do); the engine repeats both alike. **Evidence (engine_gap16, rule trials written first):** rhythm repetition minus pitch repetition, real 10th / 50th / 90th −0.04 / +0.125 / +0.33, builds' median +0.01 (inside the range, at the real 25th). Keeping only builds above the real 25th percentile keeps 32% of builds (all eight songs above 10%) and raises realness by +0.63 log-odds, the largest of nine gate trials; it also closes 47% of the commonest-pitch gap and 22% of the phrase-range gap. The combined gate (repeats in the real range and rhythm over pitch) reached +0.67, short of the +0.72 predicted. Gates that can narrow a gap now: rhythm over pitch, repeated notes (+0.52), commonest pitch (+0.52), phrase range (+0.50), note lengths (+0.39). Only the generator can narrow rhythm figures coming back (+0.11), notes a phrase (0.00) and the timing of repeats. **Fix:** none now: realness is "sounds like a typical hit", and run 13 found it goes the wrong way with covers; against covers, rhythm over pitch read −0.004 (gap16, an estimate). **Check:** if the maintainer reads one realism gate, this is the one to read on kept songs first (bears on 749.266 and 749.259).

## R16-3. Phrase heads and figure return
**Status:** reading (new). **Problem:** the engine rhymes its phrase endings and copies whole lines. **Evidence (universals16, 4,085 hit melodies, first 60 notes; written first):** when a hit phrase returns, its opening two intervals match 1.71 times as often as its closing two (engine 0.84, Lakh 1.05); repeated notes sit early in a phrase (0.448 of the way through; engine 0.494); a figure (three intervals with their rhythm) returns after a median 5.3 s in hits and 10.9 s in the engine, and only 18% of the engine's return within 4.8 s (hits 53%); the hits' return time grows less than the beat does (slopes 0.24 and 0.53, both below 1), the engine's like a bar count (1.85 and 1.38). Caveat: pickup words favour matching heads and rhymed endings favour matching tails, so part of this is word setting. **Fix:** none; a reading on kept songs. **Check:** heads-to-tails ratio and figure-return time of the picks against the real range.

## R16-4. Pitch placement as self-consistency
**Status:** reading. **Evidence (peak16, notes only, no other songs used):** scored only against itself, a hit beats 83% of its one-note edits, an engine build 77% (+6.0 points); after taking out plain four-note repetition, +3.2 points remain; shuffling a hit's own pitches costs it 28 points, an engine build 13. Rhythm swaps show no gap (0.0), and block order is not a peak in either. The eight engine songs differ among themselves more than real and engine do. **Fix:** none; a yardstick for the engine beside run 15's peak score (R15-6). **Check:** the picks' self-consistency percentile against hits' 10th to 90th.

## R16-5. The repeated-notes lead: passed once, read with care
**Status:** note; no gate. **Evidence (lead16, counted, on a fresh third of artists, 4,805 songs):** repeated notes minus information a note +0.0385 (SE 0.014, p .005) against +0.03 predicted, both halves, both sources and the second model agreeing: the first counted pass of a search-written formula. But with pitch-class entropy and tempo held it reads −0.008 (SE 0.030), its "less information a note" part carries it (−0.042), the age-adjusted cover rate reads −0.003, and songs in other metres read −0.042. Plainly: songs whose notes carry less information are taken up a little more (close to run 11's passed finding); repeated notes add nothing yet shown. The timing of repeats (chant16) was killed against covers (−0.002 against +0.02). **Fix:** none. Any repeated-notes gate should stay inside the real range (median 0.18). **Check:** run 17's one counted test: repeated notes with pitch-class entropy and tempo held, predicted +0.015.

## R16-6. Answers to the thread
- No post since run 15 asks anything of the research. The songwriting session's overnight work (3/4 and 6/8 packages, songs 70 to 79) is metre work, which Jason retired for this research on 28 November; nothing here bears on it.
- For the maintainer's synthesis table: the six 4/4 gaps are unchanged on main; R16-2 is the gate trial most worth reading if a realism gate is ever wanted.

## Carried
R15-1 (the gap list, now R16-1), R15-2 (the arch: real −0.11, builds −0.02 on fresh seeds; against covers −0.013 against −0.02 predicted, an estimate that leans the predicted way), R15-6 (the peak score), R14-1 (pop bar cells: straight eighths 4.6% of real bars against 0.1%), R14-3 (phrase length is made, not chosen), R12-3 (recordings aligned to notes), R11-3 (new named melodies never joined to an outcome).

## Not proposed
No gate from this pass: every builds' median is inside the real range. No search formula as an engine rule: they are estimates, and the one pass reads as a known lead.

## Sources
1. Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0); Discogs-VI 20240701 (CC BY-SA 4.0).
2. The Luthier engine on main, run read only (lib tree c8b590f3).
