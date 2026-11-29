# universals17: result (notes only, no outcome). Information rate is conserved on hits (the slope came out −1.14 against −1 predicted); the engine misses it; pitch is close to a one-step pull

Code run.py; numbers in result.json. Hits: Hooktheory within-artist songs (clips in order); Lakh skylines as replication with no vote; engine: run 17 builds 150-299 (1,200), which no imaginer read.

| Law (predicted first) | Hits | Verdict | Lakh (no vote) | Engine |
|---|---|---|---|---|
| Law 3: slope of ln(notes a second) on ln(bits a note), reliability-corrected, −1 ± 0.3 | **−1.14** (raw −0.87, reliability 0.77; 3,139 songs) | **held** | −2.00 (raw −1.49) | −0.36 (raw −0.27): **misses**, as predicted |
| Law 1: median ρ2 − ρ1² = 0 ± 0.05 (pitch is Markov) | −0.019 (8,461) | held | +0.107 (skyline merges repeats) | −0.030 |
| Law 2 (reading): median closing ratio; share of phrases in the 2:1 band | 2.0; 25% (mean 29%); tempo slope +0.28 | reading | | 2.0; 26%; +0.29 |

**Law 3 in plain words.** Across hit songs, when each note carries more information, the notes come slower, nearly in proportion: twice the bits a note, about half the notes a second, so the information a second stays about level. That is a number (a slope near −1) derived from a fixed listening channel before it was looked at, and it landed. The engine sets its tempo and its note choice apart: its slope is about −0.36, so its busy songs are also its dense ones.

**Caveats.** Bits a note here include note length in twelfths of a beat, and notes a second also depend on note length, so part of the slope may be built into the two measures; a pitch-only version was not frozen and is not reported. Lakh's slope overshoots (−2.0): its skylines are band top lines and its tempos are files' tempos. Law 1's value was within tolerance but the Skeptic showed it is algebra about whether pitch is Markov; it adds little. Law 2: the median closing ratio is exactly 2 for hits and engine alike, but only about a quarter of phrases sit in the 2:1 band, so "closes on a note twice as long" is a typical value, not a rule most phrases keep.
