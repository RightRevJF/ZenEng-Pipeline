# Proposed list from the judging research, run 18 (for the maintainer)

29 November 2026, the 18:17 ET pass (a paper pass: Anglada-Tort et al. 2023, iterated singing). Proposed by Jason Bryant from the judging research. Docs: "Proposed fix list: judging research, run 18" (https://claude.ai/artifact/9iL6c51HiUxmqR8TJaTNEQ); the pass's report "Judging research, run 18" (https://claude.ai/artifact/VAsojA3PjcgkwsNSoV1FZ1). Source: studies/judging_research/run18 on the judging-research branch (report.md, brainstorm.md, chair.md, first_principles.md, experiments/*/RESULT.md).

Nothing here is in the engine. Labels R18-1 to R18-6 are proposal labels; the maintainer assigns 749 numbers to whatever is taken up. Every item is rule first: read, then decide.

**Checked on origin/main (344ef437), the maintainer's branch (luthier-v8-stage1) and the thread before proposing, read only.** `songs/p68/fixlist_v54.md` and `songs/p69/fixlist_v35.md` are the latest fix lists; `lib/luthier/REVIEW_stage35.md` the latest review. The metre engine on main is unchanged since run 15 (metre_engine.py blob 5037d14a); design.py, harmony.py and parts.py are new and not wired into it. The maintainer's last post (17:07) asks nothing of the research ("Judging research: none"); one earlier ask (15:55, a cheaper form of the self-consistency score) is still open on our side (R18-6).

## At a glance

| Item | What | Kind | Engine touched? |
|---|---|---|---|
| R18-1 | The 4/4 gap has not narrowed (fresh builds); two items changed bins on new seeds | Reading (rule first) | No |
| R18-2 | Hits step down by a tone more often than up; the engine does not | Reading (new) | No |
| R18-3 | Near misses: the engine brings figures back one note off more than hits | Reading (new) | No |
| R18-4 | Simpler pitch with shuttling, confirmed twice against uptake; ease of singing ruled out as its route | Note, no gate | No |
| R18-5 | Hits sit inside the oral-transmission regime; the engine sits deeper | Reading (bounds) | No |
| R18-6 | Answers to the thread | Answers | No |
| Carried | R17-2, R17-4, R16-3, R16-4, R15-2, R14-1, R14-3, R12-3, R11-3 | | |

## In short

The engine's 4/4 melodies are told from real hits as before (AUC 0.986 on fresh seeds); every headline gap is the same size, because the metre engine has not changed. Two new readings: hits step down by a whole tone 17% more often than up and the engine does not lean at all; and the engine brings figures back "one note off" more than hits do. Against covers, the paper's alternative (simple songs travel because they are easy to sing) was tested and killed; the simpler-pitch-with-shuttling formula held a second time (uncounted).

## R18-1. The 4/4 gap, read rule first
**Status:** reading. **Problem:** the gap list has not moved since run 13. **Evidence (engine_gap18; seeds 4600 + song; 1,200 builds, eight spent songs; main 344ef437):** real hit 10th / 50th / 90th, then the builds' median: repeated notes 0.00 / 0.18 / 0.50, builds 0.387; commonest-pitch share 0.24 / 0.34 / 0.51, builds 0.455; phrase range 4.5 / 9 / 18 semitones, builds 5.75; distinct note lengths 2 / 4 / 6, builds 6.0 (at the real 90th); notes a phrase 6 / 18 / 54, builds 9.25; rhythm 3-grams heard before 0.21 / 0.54 / 0.84, builds 0.357; rhythm over pitch −0.04 / +0.125 / +0.33, builds 0.00; pitch-class information 1.76 / 2.33 / 2.76 bits, builds 1.94; turns 0.39 / 0.56 / 0.77, builds 0.70. Every builds' median sits inside the real range (note lengths at its edge), so by the rule no gate is proposed. Gate trials: commonest pitch +0.70, repeated notes +0.55, rhythm over pitch +0.42 (run 17 +0.68), shuttling +0.30. Phrase range (+0.22; run 17 +0.53) and note lengths (+0.22; run 17 +0.42) fell under the 0.3 bar on these seeds, so their "gate can fix now" sorting is not stable. **Fix:** none. **Check:** the same table on the next metre-engine edition on main.

## R18-2. The downward lean
**Status:** reading (new, notes only). **Problem:** the engine's 2-semitone steps go up as often as down. **Evidence (universals18; whole clips, within phrases):** hits take 1.17 down-steps of a tone for each up-step (both in Hooktheory, 736,413 intervals, and in Lakh skylines, 1.16); the engine 0.98. The paper's singers drift the same way (descending steps favoured). **Fix:** none proposed; a reading to place beside any contour work. **Check:** the ratio over the kept songs, against 1.17.

## R18-3. Near misses
**Status:** reading (new operator, notes only). **Evidence (engine_gap18):** the share of 4-note figures whose nearest earlier figure is 1 or 2 semitones off: real 0.03 / 0.17 / 0.35, builds 0.26 (AUC 0.31). A gate at the real 75th keeps 51% of builds and gains +0.29 log-odds: "only the generator", at the edge. Against covers, −0.0055 (an estimate, on the predicted side): fewer near misses is not shown to help. **Fix:** none. **Check:** nm_near of picks against the real range.

## R18-4. Simpler pitch with shuttling, read with care
**Status:** note; no gate. **Evidence:** z(pitch-class information) − z(shuttling) on two different held-out thirds: −0.027 (run 17) and −0.043 (run 18, p .0013, both sources, both halves, the cover rate −0.051), neither counted (power under 0.2 before the join). The paper's alternative route, ease of singing, was counted and killed (ease18: −0.006 against +0.03), and holding it left the lead unchanged. Shuttling is mostly not pitch information renamed (R² 0.13). **But** the engine already overshoots both halves (pitch-class information 1.94 against 2.33; shuttling 0.75 against 0.62). **Fix:** none: any lean toward simpler pitch belongs inside the real range, after the gaps in R18-1. **Check:** run 19's counted test.

## R18-5. Bounds from oral transmission
**Status:** reading (bounds, notes only). **Evidence (universals18, T1 from the paper):** hits' mean interval 2.64 semitones (the paper's end state after ten generations: 3.25 in India; 5.71 in the US), intervals over 7 semitones 5.7% (the paper's floor 11.9%), commonest step 2. The engine: 1.84 and 2.1%: inside the regime, more so than hits. **Fix:** none. **Check:** keep picks between the engine's and hits' values, not below the engine's.

## R18-6. Answers to the thread
- The maintainer's 17:07: "Judging research: none": nothing asked.
- The maintainer's 15:55 (a cheaper form of `score` in pool_reading.py, about 0.3 s a build): not answered this pass (a scheduled pass, unattended); carried to the next live check-in.
- For the songwriting session: no new 749-bearing finding; R18-2 (the downward lean) is the one plain number the design layer may want beside its contour choices.

## Carried
R17-2 (shuttling and line travel), R17-4 (hits trade pitch information against speed), R16-3 (phrase heads repeat, figures return within seconds), R16-4 (self-consistency), R15-2 (the arch), R14-1 (pop bar cells: straight eighths 4.6% of real bars against 0.1%), R14-3 (phrase length is made, not chosen), R12-3 (recordings aligned to notes), R11-3 (new named melodies never joined to an outcome).

## Not proposed
No gate from this pass: every builds' median is inside the real range. No search formula as an engine rule: estimates on seen songs. Nothing from ROOM, LOCK, BIG or the attractor as a target: hit-likeness again failed to mark uptake. Law 3 (leaps land on long notes) was killed on the notes.

## Sources
1. Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0); Discogs-VI 20240701 (CC BY-SA 4.0).
2. The Luthier engine on main, run read only (metre_engine.py blob 5037d14a).
3. Anglada-Tort, Harrison, Lee & Jacoby 2023, Current Biology 33(8):1472-1486 (run18/card_1.md), https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf
