# Judging research, run 15: music as a universal language

28 November 2026, the 18:17 ET pass, re-keyed live at 18:45 ET on Jason's word: "You're still focused on meter? Don't be, those problems are solved. Key on music is a universal language." The scheduled prompt was rewritten to match (tweak D retired; universals lead every pass). Rules: bcaf69b5 (chair and predictions, before any outcome), dbe33079 (test code), a133e2a5 (the search's picks, before the held-out third), b56b4b95 (results so far; the peak code's memory fix before its join). K = 6, α .0083. Doc: https://claude.ai/artifact/8RAVigYAAvthanVc6Y3YHs. Fix list Doc: https://claude.ai/artifact/RqpmNe9tHedpevM1H2A9qj.

## In three sentences
Hit melodies sit on three universal numbers drawn from folk songs of many cultures (the total information a melody holds, 105 bits against 100; few note lengths; mostly small steps) and miss two, both about time (their phrases are half a breath, 2.3 s, and they pour information faster). The pooled search found real signal for the first time (5 formulas at p < .001 against 0.8 expected): songs that sit on one pitch a little more, while each note carries less information, are taken up a little more by other artists, and all three picks leaned that way on held-out artists of both sources, too weakly to count. Every universal measure tested against covers was killed (the information sweet spot, long phrases, the song as a peak): these mark what all hits share, and the engine's melodies still lack two universal shapes, rhythm repeating more than pitch and the arch.

## The tests
| Test | Prediction (first) | Result | Verdict | Power |
|---|---|---|---|---|
| search15 pick 1: repeated notes − information a beat | +0.021 | +0.027 (SE 0.015, p .07) | estimate | 0.11 |
| search15 pick 2: steps − repeated notes | −0.018 | −0.025 (SE 0.013, p .05) | estimate | 0.08 |
| search15 pick 3: repeated notes − information a note | +0.018 | +0.034 (SE 0.014, p .014) | estimate | 0.08 |
| info_band: nearer 100 bits, more uptake | +0.10 | +0.003 (SE 0.009) | killed | 1.0 |
| peak_o3: higher on its own peak, more uptake | +0.03 | +0.007 (SE 0.007) | killed | 0.76 |
| gap_phrase: longer phrases, more uptake | +0.02 | −0.005 (SE 0.011) | killed | 0.34 |
| universals15: six laws on hits (no outcome) | see table below | 3 held, 3 killed; the arch held | | |
| engine_gap15 (no outcome) | AUC ≥ 0.90; ≥ 4 gaps open; gate works | 0.984; 6 of 6 open, unchanged; gate +0.5 | 3 of 3 true | |

**search15.** For the first time the search pooled Hooktheory and Lakh and used only features that hold in any key and metre. It found more than chance. Its three picks overlap: each sets repeated notes against something. On the held-out third (5,085 songs never used in discovery) all three came out at or past their predictions, on both sources separately; none clears .0083 and the power was too low to count.

**info_band.** Hits do hold the universal amount of information (105 bits), but songs nearer it are not taken up more. Killed.

**peak_o3.** Real melodies beat about 82% of their one-note neighbours, 17 points more than shuffled copies with the same repeats; the engine 7 points lower (the prediction of 8 missed narrowly). Being on a peak does not mark the covered songs. Killed.

**gap_phrase.** Real phrases are twice the engine's length, but long-phrased songs are not taken up more. Killed.

## What the search found
The plainest form: **within an artist's songs, the ones that sit on the same note a little more, while each note carries a little less information, are taken up a little more by other artists.** Worked example: two songs by one artist with the same pitch variety; in A a quarter of the steps stay on the same note (a hook that sits on one pitch for three notes before it moves), in B a tenth do. The formula scores A higher, and on held-out artists songs like A were about 3% of an SD more likely to be covered. No imaginer proposed it. It runs against the engine's direction (the engine repeats notes twice as often as real songs): the lesson is placed repeats inside the real range, not more repeats.

## The numbers (universals15)
| Law (universal value) | Predicted for hits | Hits (Hooktheory) | Verdict | Engine |
|---|---|---|---|---|
| Total information, 60 notes (100 bits) | 90 to 110 | 105 | held | 103 |
| 4 or fewer note lengths cover 90% | 80%+ | 85% | held | 76% |
| Small intervals 0 to 3 semitones (0.73) | 0.657 to 0.803 | 0.797 | held | 0.847 (outside) |
| Arch (rise then fall) | 55%+ negative | 55.1% | held | 47% |
| Pitch variety 1.7 to 2.8 bits | 85%+ inside | 80% | killed | 76% |
| A phrase lasts one breath (5 s) | 4.3 to 5.3 s | 2.3 s (tempo-free, as predicted) | killed | 2.6 s |
| Information rate (6 bits/s) | 5.4 to 6.6 | 8.9 | killed | 5.2 |

## Peaks
"Every note is where it has to be" is now measured, and holds for real hits more than for the engine: real 82% of neighbours beaten (engine 77%), 17 points above repeat-matched shuffles (engine 10), and 77% better forwards than backwards (engine 53%). It does not separate covered from uncovered songs by the same artist.

## What the engine still lacks
The six run-13 gaps, unchanged to the digit (repeated notes 0.39 against 0.18; commonest pitch 0.46 against 0.34; rhythm figures heard before 0.36 against 0.54; phrase range 5.7 against 9; notes a phrase 9 against 18; note lengths 6 against 4), AUC 0.984. New and universal: rhythm should repeat more than pitch (real +0.125, engine 0.00) and the arch (real 55% of windows, engine 47%). The gap has not narrowed.

## The mathematics added
An information family (pitch and duration entropies, what is left after striking out repeats, total information, pitch-rhythm shared information, information per beat); the Geometer's walk (the signed area of the melody's path: an arch or a dip), symmetry (sequences, upside-down and backwards copies) and phrase-to-phrase distance on the pitch circle. The search leaned on the information family; the walk area reached its top 25.

## Brainstorm, first principles, the paper
brainstorm.md (three imaginers and the Skeptic; the Skeptic cut the counted tests to six and merged two). first_principles.md (next: confirm "repeated notes minus information a note" on a new split, predicting +0.03). The paper: card_1.md, McBride et al. 2025 (arXiv 2408.12635), used for construction (the information family and two laws).

## Coming passes
Run 16 (notes first): confirm the repeated-notes lead on a fresh split; peaks on harmony or whole-song form; a law on hit phrase length derived from the 2.3 s found (now a lead, not a prediction). Run 18: a paper, chosen for counter-evidence.

Credit: Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0); Discogs-VI 20240701 (CC BY-SA 4.0); the Luthier engine, run read-only.
