# Judging research, run 18

29 November 2026, the 18:17 ET pass (scheduled, unattended), a paper pass (18 is divisible by 3; the inbox is empty). Rules: 4ac89042 (chair, predictions and test code, before any outcome), 1914782b (the search's picks and K, before the held-out third and the all-song tests), 76673488 (results). K = 2, α .025. Doc: https://claude.ai/artifact/VAsojA3PjcgkwsNSoV1FZ1. Fix list Doc: https://claude.ai/artifact/9iL6c51HiUxmqR8TJaTNEQ.

## In three sentences
This pass's paper says melodies passed from singer to singer drift toward what is easy to sing, so our steady finding (within one artist, simpler-pitched songs are taken up more) might only mean "easy to cover", not "better"; the counted test of that was killed: ease of singing went with nothing (−0.006 against +0.03), and holding it did not shrink the simpler-pitch lead at all. Run 17's best formula, less pitch information with more back-and-forth over the same notes, landed again on fresh songs at twice its prediction (−0.043, p .0013, both sources, both halves), but it could not count, because its power was under the floor before the outcome was read. The engine has not changed, so no gap narrowed; one new gap: hits step down by a tone more often than up, as the paper's singers do, and the engine does not.

## The tests
| Test | Prediction (written first) | Result | Verdict | Power |
|---|---|---|---|---|
| ease18: ease of singing (small intervals, few big leaps, narrow phrases), Hooktheory, the lead held | +0.030 | −0.0060 (SE 0.0124) | **killed** | 0.63 |
| room18: ROOM, a tune that forgives a slipped note, all songs | +0.020 | +0.0097 (SE 0.0094, p .30) | unsettled | 0.49 |
| confirm18: run 17's pick 2 (less pitch information, more shuttling), run 18 third | −0.020 | −0.0429 (SE 0.0133, p .0013) | estimate (met every pass condition; not counted) | 0.17 |
| search18 pick 1: repeated notes minus phrases ending long | +0.022 | −0.009 (SE 0.014) | estimate (would be killed) | 0.13 |
| search18 pick 2: rhythm pairs repeating minus phrases ending long | +0.024 | −0.025 (SE 0.016) | estimate (would be killed) | 0.15 |
| search18 pick 3: repeated notes minus duration variety | +0.021 | +0.004 (SE 0.014) | estimate | 0.10 |
| near misses, all songs | −0.010 | −0.0055 (SE 0.0074) | estimate | 0.20 |
| LOCK, all songs | +0.010 | −0.0073 (SE 0.0070) | estimate (would be killed) | 0.20 |
| the amateur octave, span over 12.5 semitones | −0.030 | −0.0132 (SE 0.0078) | estimate (would be killed) | 0.73, not counted by choice |
| engine_gap18, universals18, shuttle18 (no outcome) | see below | see below | by tolerance | |

**ease18.** The paper (below) is the strongest counter-argument yet: simplicity spreads because it is easy to reproduce. The Skeptic built the sharpest test of it: the paper's own measures of ease, with repeated notes left out so it could not simply rename our lead, holding pitch information, repeated notes, shuttling and tempo. If ease were the route, it should come in at +0.03 or more. It came in at −0.006, negative in both halves, and holding it moved the pitch-information lead by 4% (−0.029 to −0.028). Ease of singing is not how simpler songs get taken up.

**room18.** The Inventor's peak idea: a coverer changes notes, and a tune survives if a slip lands on a move the tune already has. On the notes it behaved as predicted (hits forgive less than the engine). Against uptake it leaned the right way in every split, at half the size, and faded once the attractor score was held. Unsettled.

**confirm18.** The plain repeat, frozen by run 17: −0.043 against −0.020, p .0013, Hooktheory −0.043 and Lakh −0.043, both halves, the second model and the cover rate (−0.051) all the same way. It would have passed even run 16's strict bar. Said plainly: it was not counted, because before the join its power at K = 2 was 0.17, under the 0.2 floor, and the rule is not changed after the fact. Two different held-out thirds have now confirmed it. About two thirds of this third had been in its own discovery set, so it is a lead on seen songs.

**search18.** The strongest discovery yet (54 formulas at p < .001 against 1.2 by chance) and the weakest confirmation: all three picks missed on the held-out third, two in the wrong direction. The excess belonged to the split, not the music.

## What the search found
Its formulas, in words: "more repeated notes and repeated rhythm pairs, and fewer phrases that close on a long note". Worked example: two songs by one artist. In A, the singer holds the last note of most lines; in B, lines run on and notes repeat. On the discovery artists, B-like songs were taken up more (+0.045 per SD). On the held-out artists they were not (−0.009). So nothing new is claimed. The new operators (near misses, ROOM, LOCK, the paper's interval measures) did not reach the top 25.

## What the engine still lacks
Nothing narrowed (the metre engine is the same code as runs 15 to 17; AUC 0.986 on fresh seeds). Real against engine medians: repeated notes 0.18 against 0.39; commonest pitch 0.34 against 0.46; rhythm figures heard before 0.54 against 0.36; phrase range 9 against 5.75 semitones; notes a phrase 18 against 9.25; note lengths 4 against 6; rhythm over pitch +0.125 against 0; shuttling 0.62 against 0.75. New: near misses (a figure back with one note nudged) 0.17 against 0.26; LOCK (pitch order held tighter than rhythm) +0.12 against −0.02; the downward lean (2-semitone steps down per step up) 1.17 against 0.98. Rule trials: gates can fix commonest pitch (+0.70), repeated notes (+0.55), rhythm over pitch (+0.42) and shuttling (+0.30); this time phrase range and note lengths fell under the bar (+0.22 each), so their sorting moves with the seeds.

## The numbers
| Law | Predicted | Hits | Verdict | Engine |
|---|---|---|---|---|
| T1 (paper): mean interval, within phrases | at most 3.25 semitones | 2.64 | held | 1.84 |
| T1: intervals over 7 semitones | under 11.9% | 5.7% | held | 2.1% |
| T1: commonest non-zero interval | 2 | 2 | held | 2 |
| T1: down-steps of 2 over up-steps | above 1 | 1.17 | held | 0.98 |
| Law 3: a leap lands on a longer note (D) | 0.4 ± 0.2 | 0.06 | **killed** | 0.09 |
| Shuttling beside pitch information (R², within artist) | at most 0.5 | 0.13 | held | |
So hit melodies sit inside the regime the paper's singers reach after ten generations of re-singing, with the same downward lean, and the engine sits even deeper but without the lean. Leaps in hits are not held longer than steps.

## Peaks
| Check | Predicted | Came out | Verdict |
|---|---|---|---|
| ROOM, hits minus engine | −9 ± 4 points | −7.8 | held |
| BIG (fewest distinct moves among swaps), hits minus engine | +14 ± 5, every engine song below | +13.4, 8 of 8 | held |
| LOCK, hits minus engine | +15 ± 6 | +13.8 | held |
| ROOM against uptake | +0.020 | +0.0097 | unsettled |
| LOCK against uptake | +0.010 | −0.0073 | estimate (would be killed) |
The pattern of the last five passes holds: what makes a hit melody differ from the engine's (BIG, LOCK, O1, realness) does not mark the songs other artists take up.

## The mathematics added
Near misses: each run of four notes is a point given by its three intervals; the measure asks how often a figure comes back one or two semitones off its nearest earlier copy (a metric neighbourhood on figures). ROOM: a neighbourhood of one-note slips, counting those that add no new move to the tune's graph of moves. LOCK: a permutation neighbourhood (swap two nearby notes) applied to the pitch order and to the rhythm order separately. The search tried all of them against every other feature (2,278 formulas) and put none in its top 25.

## Brainstorm
brainstorm.md. Geometer: near misses (entered), state-cloud spread and mirrored figures (held back as renamings). Listener: by-ear reproduction (repetition plus length), the amateur octave (killed on the notes), leaps land long (killed), a breath ceiling (killed while checking). Inventor: ROOM (counted), least travel (withdrawn), LOCK. Skeptic: the ease test, and the warning that the paper's own ease block would have absorbed the repeated-note lead by construction.

## First principles
first_principles.md. The plainest form: among one artist's songs, those whose tunes carry less pitch information while going back and forth over the same pairs of notes are taken up more by other artists, and ease of singing does not explain it. Deleted: ease as the route; Law 3; "a big discovery excess means something". Next: count pick 2 on a fresh third with a prediction raised by its two confirmations.

## The paper
Anglada-Tort, Harrison, Lee & Jacoby (2023), Current Biology [1]. Thousands of online singers each heard a short melody and sang it back; their version went to the next singer, ten generations deep, in the US and India. Big leaps died (intervals over 7 semitones fell from 36% to 12%), the melodies grew easier to sing and remember, and intervals settled near 2 to 5 and 7 semitones, with each culture keeping its own flavour. Its lesson for us was a warning: "simple and catchy" can spread for being easy, not good. This pass tested the warning, and on hit songs within one artist it did not hold. Rhythm was fixed in the experiment, so it says nothing about rhythm.

## Coming passes
Run 19: pick 2 counted on a fresh third (predicted −0.030, power about 0.5); Run 21 (a paper pass): an account of shuttling (why going back over the same pair of notes might help a tune travel). The way out of the seen-songs trap is still new within-artist melodies with covers (R11-3). No paywalled papers this pass.

[1] https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf (CC BY 4.0 author copy; doi 10.1016/j.cub.2023.02.070)

Credit: Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0); Discogs-VI 20240701 (CC BY-SA 4.0); the Luthier engine, run read only.
