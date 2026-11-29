# Proposed list from the judging research, run 17 (for the maintainer)

29 November 2026, the 10:17 ET pass (notes first; no paper). Proposed by Jason Bryant from the judging research. Docs: "Proposed fix list: judging research, run 17" (https://claude.ai/artifact/Q3squGEeL8NTANrNGxpK5E); the pass's report "Judging research, run 17" (https://claude.ai/artifact/6KCCkHq6WSdWQqmd9fKD7H). Source: studies/judging_research/run17 on the judging-research branch (report.md, brainstorm.md, chair.md, first_principles.md, experiments/*/RESULT.md).

Nothing here is in the engine. Labels R17-1 to R17-6 are proposal labels; the maintainer assigns 749 numbers to whatever is taken up. Every item is rule first: read, then decide.

**Checked on origin/main (5867ab47), the maintainer's branch (luthier-v8-stage1) and the thread before proposing, read only.** `songs/p68/fixlist_v54.md` is still the latest fix list; `lib/luthier/REVIEW_stage35.md` the latest review. The engine's `lib` tree on main is unchanged since run 15 (c8b590f3). The maintainer's 09:45 post moves the work to a design layer (song 32's designed events); nothing open proposes a pitch-graph, line-travel or attractor reading, so nothing below repeats an open item. No post since run 16 asks anything of the research.

## At a glance

| Item | What | Kind | Engine touched? |
|---|---|---|---|
| R17-1 | The 4/4 gap has not narrowed (fresh builds): six gaps at run 13's sizes | Reading (rule first) | No |
| R17-2 | Two new gaps: the engine's lines shuttle (a-b-a) and wiggle without travelling | Reading (new) | No |
| R17-3 | Hits pull a slipped note back more than the engine (79% against 62%) | Reading; not a sign of uptake | No |
| R17-4 | Hits trade pitch information against speed; the engine does not | Reading (new, notes only) | No |
| R17-5 | Repeated notes keep a small lean toward uptake beyond pitch information | Note, no gate | No |
| R17-6 | Answers to the thread | Answers | No |
| Carried | R16-2, R16-3, R16-4, R15-2, R15-6, R14-1, R14-3, R12-3, R11-3 | | |

## In short

The engine's 4/4 melodies are told from real hits as before (AUC 0.983 on fresh seeds); every gap is the same size, because the engine has not changed. The new operator shows two shapes the engine gets wrong: it shuttles back and forth between two notes more than hits do, and its lines wiggle without travelling anywhere. Hits are also strong "attractors": a note sung a semitone off is pulled back by the rest of the tune more often than in the engine. But, as with every realness measure so far, that does not mark the songs other artists take up. Against covers, repeated notes keep a small lean (unsettled), and the search's picks all say "simpler pitch, more uptake" again, as estimates.

## R17-1. The 4/4 gap, read rule first
**Status:** reading. **Problem:** the gap list has not moved since run 13. **Evidence (engine_gap17; seeds 3600 + song; 1,200 builds, eight spent songs; main 5867ab47):** real hit 10th / 50th / 90th, then the builds' median: repeated notes 0.00 / 0.18 / 0.50, builds 0.387; commonest-pitch share 0.24 / 0.34 / 0.51, builds 0.455; phrase range 4.5 / 9 / 18 semitones, builds 5.7; distinct note lengths 2 / 4 / 6, builds 6.0 (at the real 90th); notes a phrase 6 / 18 / 54, builds 9.25; rhythm 3-grams heard before 0.21 / 0.54 / 0.84, builds 0.36; rhythm over pitch −0.04 / +0.125 / +0.33, builds 0.00; pitch-class information 1.76 / 2.33 / 2.76 bits, builds 1.93. Every builds' median sits inside the real range (note lengths at its edge), so by the rule no gate is proposed. Gate trials (keep the builds on the real side of the real 25th or 75th percentile; realness = log-odds of "real" from a model trained without that song): rhythm over pitch +0.68 (it closes 38% of the commonest-pitch gap, short of the 40% predicted), commonest pitch +0.65, phrase range +0.53, repeated notes +0.48, note lengths +0.42. Only the generator: rhythm figures again, notes a phrase (lyric lines), the timing of repeats. **Fix:** none. **Check:** the same table on the next engine edition on main.

## R17-2. Two new gaps: shuttling and lines that do not travel
**Status:** reading (new operator family, notes only). **Problem:** the engine's pitch line goes back and forth over the same pairs of notes, and drifts less. **Evidence (engine_gap17):** share of moves whose reverse also occurs (gr_recip), real 0.20 / 0.62 / 0.90, builds 0.75; a gate at the real 75th (0.78) keeps 55% of builds and gains +0.30 log-odds, closing 29% of the phrase-range gap and 21% of the commonest-pitch gap: "a gate can fix now", at the edge. The 1/f slope of the pitch line (sp_beta; high = slow drifts, low = wiggle), real −0.06 / 0.94 / 1.72, builds 0.46; its gate gains +0.27: "only the generator". Within artist against covers, the search's pick 2 (less pitch information with more shuttling) leaned toward uptake (−0.027 against −0.015, an estimate), so less shuttling is not shown to be better for uptake. **Fix:** none; both builds' medians are inside the real range. **Check:** gr_recip and sp_beta of the picks against the real 10th to 90th.

## R17-3. The attractor: hits pull a slipped note back
**Status:** reading; explicitly not a sign of uptake. **Evidence (peak17, written first):** for each note, does the rest of the tune rank the true note above its ±1 and ±2 semitone slips, weighted by the note's information? A hit clip beats 79% of its one-note edits on this score (10th / 90th 0.54 / 0.96), an engine section 62% (all eight songs below the real median; +16.5 points, +8.9 beyond repetition and run 16's self-consistency). Within artist, the songs others take up score lower, not higher (−0.0155 against +0.015 predicted: killed). **Fix:** none. **Check:** a yardstick beside R16-4, not a target.

## R17-4. Hits trade pitch information against speed
**Status:** reading (new, notes only). **Evidence (universals17, 3,137 hit songs, first 60 notes):** across songs, when notes carry more pitch information they come slower: the corrected slope of ln(notes a second) on ln(pitch bits a note) is −0.57 (the strong law, −1, was killed once note lengths were taken off both sides; with them, −1.14). The engine's is −0.38: its busy songs are also its pitch-dense ones. **Fix:** none. **Check:** this slope over the kept songs, beside hits' −0.57.

## R17-5. Repeated notes, read with care
**Status:** note; no gate. **Evidence (rename17, counted, all 12,205 songs with a beat time):** the share of repeated notes, with pitch-class information and tempo held, +0.0174 per SD (SE 0.0091, p .055) against +0.015 predicted: unsettled; halves, sources and the second model on the same side; the cover rate −0.004. So repeated notes are not only "less pitch information" renamed, but the effect is small and unproven. The engine already has more repeated notes than hits (0.387 against 0.18). **Fix:** none: any repeated-notes rule should stay inside the real range. **Check:** none until a fresh source.

## R17-6. Answers to the thread
- No post since run 16 asks anything of the research. The maintainer's design-layer plan (PLAN_design_layer.md) is about meaning-led events, outside this research's notes-only remit; R17-1 to R17-4 can serve as plain-side counts of whatever the design layer writes, on request.

## Carried
R16-2 (the rhythm-over-pitch gate trial, again the strongest: +0.68), R16-3 (phrase heads repeat, figures return within seconds), R16-4 (self-consistency), R15-2 (the arch: against covers −0.008 on all songs, an estimate leaning the predicted way), R15-6 (the peak score), R14-1 (pop bar cells: straight eighths 4.6% of real bars against 0.1%), R14-3 (phrase length is made, not chosen), R12-3 (recordings aligned to notes), R11-3 (new named melodies never joined to an outcome).

## Not proposed
No gate from this pass: every builds' median is inside the real range. No search formula as an engine rule: they are estimates on seen songs. Nothing from the attractor score as a target: it failed against covers.

## Sources
1. Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0); Discogs-VI 20240701 (CC BY-SA 4.0).
2. The Luthier engine on main, run read only (lib tree c8b590f3).
3. Jacoby et al. 2024 (rhythm priors) and McBride et al. 2025 (run15/card_1.md), as cited by the Listener.
