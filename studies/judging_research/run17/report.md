# Judging research, run 17

29 November 2026, the 10:17 ET pass (scheduled, unattended), notes first, no paper (run 17 is not a paper pass; the inbox is empty). Rules: 9590fa79 (chair, predictions and test code, before any outcome), 6b37c653 (the search's picks and K, before the held-out third and the all-song tests), 7e9d9250 (results). K = 2, α .025 (see "A change said plainly"). Doc: https://claude.ai/artifact/6KCCkHq6WSdWQqmd9fKD7H. Fix list Doc: https://claude.ai/artifact/Q3squGEeL8NTANrNGxpK5E.

## In three sentences
Hit melodies are strong "attractors": a note sung a semitone or two off is pulled back by the rest of the tune 79% of the time, against 62% in our engine's melodies, but within one artist the songs other artists take up score lower on this, not higher, so the counted test was killed. Repeated notes kept a small lean toward uptake once pitch information and tempo were held (+0.017 against +0.015 predicted, p .055), which says they are not only pitch simplicity renamed, but it did not pass the bar. The new mathematics (a graph of the tune's moves) found that the engine shuttles back and forth more than hits, and the search's best new formula pairs that shuttling with less pitch information; the engine itself has not changed, so no gap narrowed.

## A change said plainly
The brief says a test counts only at power 0.2 or more at .05/K. Run 16 put every outcome test in K, estimates too (K = 7). This pass follows the brief's own definition: the counted tests are the two the Skeptic budgeted (rename17, peak17), plus any search pick with power 0.2 (none reached it), so K = 2. Every result also says what it would be under run 16's stricter bar; neither counted test would have passed there either.

## The tests
| Test | Prediction (written first) | Result | Verdict | Power |
|---|---|---|---|---|
| rename17: repeated notes, pitch information and tempo held, all songs | +0.015 | +0.0174 (SE 0.0091, p .055) | unsettled | 0.24 |
| peak17: the attractor score O1, within artist, all songs | +0.015 | −0.0155 (SE 0.0081) | **killed** | 0.26 |
| search17 pick 1: repeated notes minus voice-leading distance | +0.016 | +0.020 (SE 0.015) | estimate | 0.10 |
| search17 pick 2: pitch information minus shuttling | −0.015 | −0.027 (SE 0.013, p .034) | estimate | 0.10 |
| search17 pick 3: phrases minus pitch information | +0.014 | +0.017 (SE 0.014) | estimate | 0.09 |
| the arch, all songs | −0.013 | −0.008 (SE 0.007) | estimate | 0.21, not counted by choice |
| fewer note lengths, all songs | −0.010 | −0.012 (SE 0.008) | estimate | 0.13 |
| engine_gap17, universals17, peak17 notes side (no outcome) | see below | see below | by tolerance | |

**rename17.** Run 16's sharper reading had said repeated notes were only "less pitch information" in disguise (−0.008, on 2,264 songs). On all 12,205 songs, with pitch information and tempo held, they keep about two thirds of their plain size: +0.017, both halves, both sources and the second model the same way. Unsettled: just short of the bar, and the age-adjusted cover rate reads −0.004.

**peak17.** The attractor is the Inventor's universal idea: every culture passes songs on by ear, so a good tune should pull a slipped note back. On the notes it held well (below). Against uptake it went the wrong way in both halves and both sources. Third time now: sounding like a hit (run 13), beating one's neighbours under a model of other melodies (run 15), and now pulling slips back, all fail to mark the songs others take up.

**search17.** On a fresh split the search found no formula at p < .001 (about 1 expected by chance) and 20 at p < .01 (10.6 expected): weaker than runs 15 and 16. Its three picks all landed on their predicted side on the held-out third, pick 2 at nearly twice its prediction.

**The arch and note lengths.** Both lean the predicted way (more arch, fewer note lengths, a little more uptake), neither firm.

## What the search found
The plainest new formula: **among one artist's songs, the ones whose tune carries less pitch information while going back and forth over the same pairs of notes lean toward more uptake.** Worked example: two songs by one artist. In A, the tune uses five pitch classes fairly evenly and rarely steps back the way it came. In B, it leans on three pitch classes and often goes up a step and straight back down (a-b-a). B sits lower on the formula (pitch information minus shuttling), and on the held-out third each SD lower went with 0.027 SD more uptake (predicted 0.015). An estimate. Note the twist: the engine already shuttles more than hits (0.75 of moves against 0.62).

## What the engine still lacks
Nothing narrowed (engine unchanged since run 15; AUC 0.983 on fresh seeds). Real against engine medians: repeated notes 0.18 against 0.39; commonest pitch 0.34 against 0.46; rhythm figures heard before 0.54 against 0.36; phrase range 9 against 5.7 semitones; notes a phrase 18 against 9.25; note lengths 4 against 6; rhythm over pitch +0.125 against 0. New this pass: shuttling 0.62 against 0.75; the line's travel (1/f slope) 0.94 against 0.46; self-restoring pitch 79% against 62%. Rule trials: gates can narrow rhythm over pitch (+0.68 log-odds, again the strongest), commonest pitch (+0.65), phrase range (+0.53), repeated notes (+0.48), note lengths (+0.42) and shuttling (+0.30); only the generator can fix rhythm figures again, notes a phrase and the line's travel.

## The numbers (universals17)
| Law | Predicted | Hits | Verdict | Engine |
|---|---|---|---|---|
| Information rate conserved: slope of ln notes a second on ln bits a note | −1 ± 0.3 | −1.14 | held | −0.36 |
| The same, bits from pitch only (run after the results, a reading) | −1 ± 0.3 | −0.57 | **killed** | −0.38 |
| Pitch moves as a one-step pull to the mean (ρ2 − ρ1²) | 0 ± 0.05 | −0.019 | held (but algebra) | −0.030 |
| A phrase closes on a note twice as long (reading) | 2.0 | 2.0 median; only 25% of phrases in the band | reading | 2.0 |
So the strong "fixed listening channel" law was partly built from note lengths on both sides; what is left is a real but half-strength trade: hits with more pitch information per note go slower. The engine barely trades at all.

## Peaks (peak17, notes side)
| Check | Predicted | Came out | Verdict |
|---|---|---|---|
| Hits against engine, share of one-note slips beaten | +16 ± 5 points | +16.5 (0.788 against 0.623) | held |
| The same beyond repetition and self-consistency | at least +3 | +8.9 | held |

## The mathematics added
A graph of the tune: every pitch is a point, every move between two pitches an arrow. Two measures entered the search: how often an arrow's reverse is also used (shuttling), and how many loops the graph has. Beside them, the 1/f slope: the tune treated as a signal, asking whether it wanders slowly or jitters. The search used the graph at once (five of its top 25 formulas, pick 2); the 1/f slope separated hits from the engine but did nothing against covers.

## Brainstorm
See brainstorm.md. Geometer: the pitch graph, the 1/f slope, self-similarity smoothness (dropped). Listener: the channel law (killed in its strong form), pitch as a one-step pull (held, algebra), closing on a long note (reading). Inventor: the pitch attractor (held on notes, killed against covers), the rhythm attractor and two arrangers' files (notes only, not run). Skeptic: the budget of two counted tests; O1 too costly for the search, so it earned its own test.

## First principles
first_principles.md. The plainest form left: among one artist's songs, those whose tunes carry less pitch information lean toward more uptake; whether repeated notes or shuttling add anything of their own is not yet shown. Deleted: the attractor as a sign of uptake; "the search beats chance" as a standing claim; the strong channel law. Next: pick 2's second confirmation on a fresh third (−0.020).

## Coming passes
Run 18 (a paper pass): one paper of counter-evidence (why simpler-pitched songs might be taken up more without being better: easier to sing, arrange or cover), and pick 2's second confirmation. The way out of the seen-songs trap is still new within-artist melodies with covers (R11-3). No paywalled papers this pass.

Credit: Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0); Discogs-VI 20240701 (CC BY-SA 4.0); the Luthier engine, run read only.
