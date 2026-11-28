# 749.271, a judge from the notes alone, by derivation: the rule, before any code for the judge or any run on a song

28 November 2026, 16:35 ET. The writer, 16:19 ET: "Why are we still judging songs by anything other than the notes! ... stop trying so hard to be emulating and forge into new territory". Ruled by the songwriting session (16:22 ET) as the next form, ahead of the by-section gate, on four terms: every range from a derivation written out here (a pass-6 figure read through a summary is checked at its source or derived again here); the check on real songs written before any build is run; seen 6/8 lyrics with pools of 10 or more and no 6/8 mark worse; then fresh unseen 6/8 lyrics on the writer's word. 6/8 first, then 3/4. 4/4 keeps its judge.

**What I did before this file, said plainly:** I reran the world-music branch's seeded simulations (they read no song) to see which pass-6 figures reproduce, and wrote and ran one derivation of my own for J1 (`derive_271_bar_rhythms.py`, which reads no song). No song, real or built, has been put through any of the quantities below.

**What changed from the proposal (PROPOSAL_derived_judge.md), and why:** the reruns show that several pass-6 sizes hang on free settings (the 6/8 first-beat share runs from 0.24 to 0.96 across the psychoacoustic model's two settings and tempo). So where a size is not fixed by the derivation I use only what is: an order, or arithmetic. Early arrivals and the count of pitches are taken out of the gate (the first has no settled ceiling, the second follows from range by arithmetic) and printed as watched figures.

## The five quantities, each with its derivation
All are read on the build's own notes. Nothing below is a count of songs.

**J1. Different bar rhythms in a section.** *Derivation (mine to answer for; the model is the world-music branch's, copied into `derive_271_bar_rhythms.py` so it stands alone).* A listener predicts each bar's rhythm from the bars heard. What a section gives such a listener is its binding information: how much each bar tells about the others (Abdallah and Plumbley's measure; that this is the thing to make large is their conjecture and my assumption, named). If every bar is new, no bar tells anything about another and the sum is nought; if every bar is the same, there is nothing to tell and it is nought again; between them it peaks. Bars are drawn with more or less reuse over the bar rhythms possible on a grid of six eighths (63 onset patterns, counted by enumeration; I take 64). The count of different rhythms at which the sum is within 85 in 100 of its peak:

| Section's first | At the peak | Within 85 in 100 of the peak | If every bar were new | **The range used (whole numbers inside the band)** |
|---|---|---|---|---|
| 8 bars | 2.59 | 1.58 to 3.6 | 7.58 | **2 to 3** |
| 12 bars | 3.68 | 2.15 to 5.08 | 11.02 | **3 to 5** |
| 16 bars | 4.05 | 2.35 to 6.52 | 14.26 | **3 to 6** |

(`DERIVED_271_bar_rhythms.json`. With 300 possible rhythms the 16-bar band runs to 8.0; with 16, to 4.21. I use 64 because that is what the grid holds. The 85 is my setting: named, and not to be moved after the check.) Read on a section's first 16 bars where it has 16 or more, else its first 12, else its first 8; a section under 8 bars is not read. A bar's rhythm is its onsets within the bar; bars with no note are left out.

**J2. Range.** *Derivation (arithmetic).* A seven-note scale's largest step is two semitones, so the smallest span that holds every degree of the scale once is 12 minus 2: **10 semitones** (9 for a five-note scale, whose largest step is 3). A tune narrower than that cannot sound its whole scale. The top is the singer's own range, which the lyric gives. **Range of the whole tune: 10 or more (9 where the tune uses five pitch classes or fewer), and inside the voice.**

**J3. The order of the beats, on onsets.** *Derivation (structure, no setting).* A place in the bar belongs to as many pulses as pass through it: in 6/8 the first eighth lies on the bar's pulse, the beat's and the eighth's (three), the fourth eighth on the beat's and the eighth's (two), the other four on the eighth's alone (one). In 3/4 the first quarter lies on the bar's and the beat's, the second and third on the beat's, the off-beat eighths on neither. Any hearing that weighs a place by the pulses through it puts the order the same way whatever its settings (in every rerun, at every setting, slot 1 outweighs slot 4 outweighs the rest). **6/8: notes begin on the first eighth at least as often as on the fourth, and on the fourth at least as often as on the average of the other four. 3/4: on the first beat at least as often as on the second and as on the third, and on the average beat at least as often as on the average off-beat eighth.** Sizes are not used.

**J4. The share of notes on the commonest pitch, whole tune.** *Derivation (rerun of the branch's `q4_pitch_anchor.py`, seeded, no song).* A tune that moves mostly by step over M pitches, scored by the same binding information, does best with no pitch favoured at all; its commonest pitch then holds what a stepwise walk leaves on its busiest pitch plus what a finite tune adds by chance. In my rerun, among all settings within 10 in 100 of the best, the highest share at 32 notes is 0.426 with five pitches and 0.373 with seven; it falls as the tune lengthens. **Share on the commonest pitch (counted by note, the octave kept apart): 0.43 or under, for a tune of 32 notes or more.**

**J5. Motion by step.** *Derivation (the same model).* At its best the walk's moves fall off with distance so that a move of one scale step is far the commonest (0.86 of moves or more at the settings the rerun picks). The objective is flat near its best, so I do not gate at 0.86: **of the moves between different notes, more than half are one or two semitones.** That "half" is weaker than the derivation's own figure and is my setting, named.

**Watched, printed, deciding nothing:** early arrivals over strong beats; the count of pitches; the size of the first-beat share; and every mark the packages use now (the joint gate's distance among them), so it can be seen where derivation and songs part.

**A build passes** when J2 to J5 hold on its whole tune and J1 holds in every section read.

## The check on real songs, fixed before any build is put through
Real songs are the test of the derivations, not their source. For 6/8: the Essen 6/8 tunes (the 907 the folk table was counted on, read from their notes) and PDMX's worded English 6/8 scores (public domain or CC0), each tune as one section.
- **A quantity's derivation holds if 75 in 100 or more of the real tunes sit inside its range, in each of the two sources.** If not, it is recorded as wrong, taken out of the judge, and the world-music branch is told. It is not widened.
- **The judge holds if half or more of the real tunes pass every quantity left in it, in each source.** If not, the judge is recorded as failed and the by-section gate is the fallback.
- For 3/4, later and by its own page: the Hooktheory 3/4 clips and PDMX's 3/4 scores.

## Then the builds (only if the judge holds)
- LUTHIER_JUDGE_DERIVED=1, unset by default, outside 4/4: the joint gate's place in the pool is taken by the derived judge; everything before and after it stands. Unset: byte for byte.
- **Seen 6/8 lyrics** (songs 52, 61, 50, 49, 58 under song 69's package with the switch added): each pool 10 or more; no 6/8 mark of the package worse than without the switch (read as the engine checks read them). Songs 69 and 71 are spent and the songwriting session named them as seen; I have never run either and ask it to run those two with the switch, by the same marks.
- **Then fresh unseen 6/8 lyrics, on the writer's word** (song 73 first), run by the songwriting session.

## What I expect
The check: J2, J3 and J4 hold. J5 I think holds (real tunes move mostly by step). **J1 is the one I doubt:** Essen's tunes are about 12 bars and may use more rhythms than 3 to 5; if under 75 in 100 sit inside, the derivation is wrong as written and I will say so. On the builds: the engine's sections run 8 to 10 rhythms in 16 bars today, so if J1 survives the check the pools may be small or empty, and that would be the engine's fault to mend, not the judge's.
