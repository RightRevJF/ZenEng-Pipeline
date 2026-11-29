# universals16: three laws on where repeats go — two held, one killed narrowly

**Notes only, no outcome read.** Hooktheory is the judge: the transcribed sung line, 4,085 songs that have a beat between 0.3 and 1.2 s and at least 60 notes. Lakh is shown beside it with no vote (5,823 MIDI skylines, the top line of the band). The engine is also shown beside it (1,200 builds of 4/4 songs).

Every law reads a song's first 60 notes. The rules were frozen in PREDICTION.md before this run. The code is run.py and every number is in result.json.

| Law | Predicted (rule fixed first) | Hooktheory | Verdict | Lakh | Engine |
|---|---|---|---|---|---|
| U1 repeated notes chant on an even pulse | median chant score +0.04 to +0.20 (guess +0.12); killed below +0.04 | **+0.037** | **killed** (narrowly) | +0.25 | +0.02 |
| U2 a figure comes back within a span measured in seconds, not bars | the tempo slope's 95% interval excludes 1 in both tempo halves | fast half **0.24** (−0.08 to 0.55); slow half **0.53** (0.32 to 0.75) | **held** | 0.76 and 1.02 (contains 1) | 1.85 and 1.38 (slow contains 1) |
| U3a a returning phrase keeps its opening, changes its close | head matches ÷ tail matches at least 1.5; killed under 1.2 | **1.71** (25% heads, 15% tails; 14,083 pairs) | **held** | 1.05 | 0.84 |
| U3b repeated notes sit early in a phrase | mean position 0.45 or less; killed above 0.47 | **0.448** (45,730 steps) | **held** (narrowly) | 0.465 | 0.494 |

## What each line means

**U1 (killed).** In hit songs, a run of repeated notes is evenly timed about half the time. The score's first part, rp_ioi_same, came out at 0.50, the value the Geometer had already seen. But hit songs' other note-to-note steps are evenly timed almost as often (0.46). The chant score is the difference between the two, and it is only +0.037.

So the hits' evenness belongs to their whole rhythm, not to their repeats in particular. Against the engine, hits are more even on both counts (repeats 0.50 vs 0.36, other steps 0.46 vs 0.34), but the gap between the two is small in both.

Lakh's high score does not count as support. Its skylines almost never repeat a note (the median is zero repeats in 60 notes), so its first part stays at the neutral 0.5 and the score just reflects an uneven rest of the line.

**U2 (held).** The test asks whether a short figure comes back after a fixed number of seconds (the law) or a fixed number of beats or bars. If it were beats or bars, doubling the beat length would double the gap, giving a slope of 1. Hit songs sit well below 1 in both the fast and the slow half: their gap grows much less than in step with the beat.

Two readings, not predictions:
- The typical gap is **5.3 s** (middle half 2.9 to 8.0 s). That is twice the 2.4 s span I had derived, and that span was itself fitted to a phrase length already seen.
- Only **53%** of returns come within 4.8 s.

Lakh and the engine behave like bars: their slope is near or above 1. The engine's figures return after 10.9 s and only 18% come within 4.8 s, because it copies whole lines rather than short figures.

**U3a and U3b (held).** When a hit phrase comes back, its opening returns 1.7 times as often as its ending. Repeated notes lean slightly toward the front of the phrase. The engine does the opposite (0.84, with its repeats at the middle), which fits its rhymed line endings. Lakh shows neither. The U3b margin is small: 0.448 against a line at 0.45.

## What it cannot say
- **Nothing about uptake.** These are facts about hit songs, not about which songs were covered. The engine is the only contrast.
- **U3 may come from the words.** Pickup words ("and the …") favour matching openings, and rhymed line endings favour matching endings.
- **U2's slope is probably pulled toward 0.** Some songs carry a beat length that is half or double the true one, and that noise flattens the slope. The slow half's 0.53 also shows the law is only partly in seconds.
- **Phrase cuts are run 15's rule,** applied within the first 60 notes. The window's last phrase is cut short. In Hooktheory, a clip boundary also ends a phrase.
- **About 4 in 10 Hooktheory songs could not be used.** Of 9,588, 2,577 have no beat timing, 185 fall outside the 0.3 to 1.2 s beat, and 2,741 have fewer than 60 notes.
- **The first launch never ran.** It was wrapped in a timing tool that is not installed, so Python did not start. The run reported here is the first one that executed. I audited the code against the rule and changed nothing.
