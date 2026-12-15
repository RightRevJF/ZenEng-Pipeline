# FRAMEWORK predictions P-a and P-b on CoCoPops: result (judging research, 15 Dec 2026, 18:17 pass)

Rule of record `PREDICTION.md` and code pushed at 0cfe394c before any reading; one run (`pab.py --run2`, through the guard), output
`result_run2.json`. Rules: research vectors' `Pa_RULE.md` and `Pb_RULE.md` as mended at 15:35 (origin/research-vectors 6d74d99c).
Data: CoCoPops, the bench's 77 records (CC BY-NC 4.0, clone 0958afa6, outside the repository).

## P-a: final lengthening grows with the boundary's level
- **Predicted:** a line that closes a section (the next line is under a different label) ends longer, note plus rest, than a line inside a section.
- **Came out:** 75 songs. D > 0 in **38**, < 0 in **37**; median D **+0.02** (log units; about 2% longer). One-sided sign test p = 0.50.
- **Verdict by the rule: UNSETTLED** (median above 0, p far from 0.05). Not a pass, not a kill. Nor at this window's 0.0167.
- **How firm:** well powered: 0.79 against 65% of songs positive. A real effect of that size would very likely have shown. What is left is at most a small one.
- **Printed beside, not read for the verdict:**
  - **The note alone** (no rest): 45 of 75 positive, median +0.09, p = 0.053. So the lengthened note is closer to F1's cue than note plus rest is. This is a lead, no more, and it was not the rule.
  - **Cap on the sum:** 39 of 75 positive, p = 0.41. Same as the run of record.
  - **FORMULAS L5's step:** mean log r is 1.25 at lines (mean 2^2.8 notes) and 1.33 at section ends (2^5.0 notes): **+0.036 per doubling.** One step can be shown; whether the steps are equal cannot be read from two levels.
- **What it cannot say:** with the rest counted, CoCoPops' section ends are not longer than its line ends. These are transcriptions of recordings, so a held note under a band's fill may be notated short.

## P-b: a refrain widens its range rather than raising its level
- **Predicted:** the first chorus's 10th to 90th percentile pitch range (weighted by duration) is wider than the section just before it (W > 0), and its floor does not simply rise.
- **Came out:** 63 songs. W > 0 in **27**, < 0 in **31**, 0 in 5; **median W 0.0** semitones (mean +0.05, middle half −1.8 to +2.0). p = 0.74.
- **Verdict by the rule: KILL 1** (median W ≤ 0). F1's range form fails here. The first chorus is not wider than the section before it, and in more songs it is narrower.
- **Kill 2 by the rule: no kill.** Lo > 0 in 31, < 0 in 15, 0 in 17. **Median Lo 0.0**, so the rule's "median Lo > 0" is not met, although p = 0.013 among the songs whose floor moves (below this window's 0.0167).
- **Printed beside:**
  - median Hi +0.47; Hi > 0 in 35, < 0 in 12;
  - mean Lo +1.0 and mean Hi +1.1 semitones;
  - weighted median up in 30, down in 14.
  - The pickup readings agree: `bar` gives W p 0.74 and Lo p 0.005; `line` gives W p 0.40 and Lo p 0.018.
- **Read plainly:** the chorus's whole band moves up about a semitone and does not widen. That is a raise, LIFT_SAME's and PR06's "above", **not** F1's "wider at both ends". The raise is beside the verdict, not counted. Kill 2 missed only because the median floor is exactly unchanged.
- **What it cannot say:** E is one section, often a pre-chorus that may already be lifted. Ranges in whole semitones tie often. These are 63 hits, all seen before.

## For the framework
- F1's focus cue carried from the word to the section (P-b) **is killed as written** on these records.
- F1's lengthening at a higher boundary (P-a) **is not shown** with the rest counted. It is near the line with the note alone, which was not the rule.
- Neither ranks songs, and neither was for the judge. Research vectors should say what FRAMEWORK.md keeps of F1's section-scale form.
