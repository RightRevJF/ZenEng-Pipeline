**Mantra: engine checked (M1 and M2 as checked and mended; M3a left; TRIED §8c; way 2's scaling, the arena's DFA nearness to 1, failed, and is not used); goal (the better of two sound songs, at the level of the work); mathematics first (no song opened; every number is the model's: `code/m3_nstar_by_unit_length.py`, `code/m3_nested_forms.py`, `code/m3_carry_scales.py`).**

# M3. The same count at every scale: every unit, at every level of the form, should be heard about n* times

**The ground, said plainly.** This is the scaling ground the order names (the relation of short spans to long ones), and it stands on M1's memory axioms, not new ones. Its new content is two steps M2 did not take: the best count of returns does not depend on how long the unit is, and nested repetition multiplies counts. M2 read one scale (2-bar units); M3 reads every scale at once.

## Written first: what the better of two sound songs has
**The better song brings every unit, at every level of its form, near the same count of hearings.** *(Reworded 15 Dec after test songs' check A: "repetition at one level" is the case where sections return near n\*, not the law.)* A chorus that returns, made of lines that do not repeat inside it, gives each line and the chorus alike about the number of hearings memory keeps best. A chorus that returns and also repeats its own lines inside it hears those lines many more times than that, and the extra hearings are spent where memory gains least.

## Axioms
- **A1 to A6** are M1's (the unit learned like any item, the verbal-to-melodic bridge stated as a risk; power-law traces that sum; decay set by activation at presentation, Pavlik and Anderson 2005, both fitted sets; between-session time discounted, h 0.031; logistic recall; a song of fixed length D).
- **B1 to B4** are M2's (spread only through what a singer recalls; a recalled unit is sung at every return; units learned independently, a stated risk; read after one hearing at 7 days).
- **C1.** A song's units nest: a line inside a section, a section inside the song, and a listener holds units at each of these spans (Lerdahl and Jackendoff 1983's grouping hierarchy; Cowan's chunks at each level). *A unit at every scale is learned as its own item, a stated extension of B3.*

## Steps
1. **The best count does not depend on the unit's length.** By A2 to A4, a unit's activation at the next meeting depends on the gaps between its hearings and their ages, all in seconds. Spread evenly over a song of length D, the gaps are (D − L)/(n − 1). So the unit's length L enters only through D − L, and **n\* depends on D and the constants, not on L, while L is small against D.** Computed: at 7 days, n* is 7 for every L from 1 to 16 s in a 180 s song (Pavlik and Anderson), and 5 (Glenberg refit). It falls only at L = 32 s, where the unit is a sixth of the song (n* 5 and 5). Across 120, 180 and 240 s songs the same holds (n* 6, 7, 8 and 4 to 5, 5, 6).
2. **Nesting multiplies counts.** By C1, if a section returns k times and one of its lines is sung r times inside it, the line is heard k · r times.
3. **So inner repetition helps or costs according to how often the section returns.** By step 1 the best count is the same at every scale. Where the section returns near n*, repeating lines inside it puts them at r · n*, past their optimum, and each extra hearing decays fast (M1 step 3). **Where the section returns rarely, inner repetition brings its lines up toward n\* and helps** (test songs' check A: a chorus sung twice among ten verses gains from ABAB lines, 0.0297 against 0.0276 at the first set). *(Step 3 reworded 15 Dec; it first claimed only the cost.)*
4. **The optimum brings every scale's counts near the same n\*.** CARRY (M2) read at each scale is a mean of recall over that scale's units (M2 step 4), so each scale is best when its units sit near n*. With nesting, k · r ≈ n* at the line scale and k ≈ n* at the section scale can both hold only when r ≈ 1, so for sections that return often, repetition sits at one level. For sections that return rarely, r > 1 is how the lines reach n*.

## The model's numbers (no song; 12 sections of 8 bars, lines of 2 bars, 192 s)
CARRY at the line scale and the section scale, 7 days, one hearing:

| form | Pavlik and Anderson: line, section | Glenberg refit: line, section |
|---|---|---|
| **2 section types alternating, 4 distinct lines in each** | **0.129, 0.129** | **0.373, 0.373** |
| 2 section types, lines ABAB | 0.118, 0.129 | 0.361, 0.373 |
| 2 section types, lines AABA | 0.106, 0.129 | 0.354, 0.373 |
| 1 section type, 4 distinct lines | 0.126, 0.126 | 0.365, 0.365 |
| 1 section type, lines AAAA (one line throughout) | 0.066, 0.126 | 0.328, 0.365 |
| 12 distinct sections | 0.020, 0.020 | 0.292, 0.292 |

- **Both fitted sets put the best form in the same place:** two section types, alternating, with no line repeated inside a section.
- **Inner repetition costs at the line scale only:** AABA lines cost 18% of the line scale's CARRY at the first set and 5% at the second.
- **Read on notes** (`m3_carry_scales.py`, the mean over 2-, 4- and 8-bar slots, every bar phase): 0.129 against 0.127 at the first set and 0.373 against 0.372 at the second. **The cost is small once the scales are averaged**, because only one scale of three pays it.

## The quantity, exactly enough to code
**CARRY_SCALES** = the mean of M2's CARRY at slots of 2, 4 and 8 bars, each read at every bar phase of its grid (the larger reading), with all of M2's mended rules: sung slots only, length held, both fitted sets agreeing. The scales are fixed now, before any reading. Coded in `m3_carry_scales.py` (selftest 2 of 2, made-up songs: two alternating section types with distinct lines beat AABA lines, one line throughout, and twelve distinct sections, at both sets). The per-scale readings are printed beside the mean.

## The law (an optimum)
**A song is carried best when every unit, at every scale, is heard about n\* times.** Since nesting multiplies counts, a section that returns often should not repeat its lines inside it, and a section that returns rarely should. Of two sound songs of like length, the one whose repetition is nearer that optimum at every scale has the higher CARRY_SCALES.

**Why this and no other.** Step 1 is a fact of the axioms: the best count is set by time, not by span. Step 2 is arithmetic. Together they leave one optimum, a count near n* at every scale, and the nesting decides where repetition can sit.

## What would show it false
- **The steps.** If memory for a long unit (a whole section) is not the sum of its traces as for a short one, step 1 fails at long scales. If units at different scales are not learned as separate items (C1), the nesting penalty does not arise.
- **On P1 first.** Where the two sides differ in whether a line repeats inside a section (inner repetition on one side, not the other), the kept side has the higher CARRY_SCALES at both fitted sets. **Kill:** wrong on most such pairs. Pairs that differ in length, or where the two sets disagree, are no reading (M2's rules). If no pair qualifies, P1 cannot read M3, and that is no pass.
- **The power read, before any run.** The averaged cost of inner repetition is small (about 2% at the first set, 0.3% at the second). If P1's differences in CARRY_SCALES are mostly under 0.002, the reading has no power, and that is said first.
- **The plain prediction, reworded after test songs' check A.** Inner repetition (AABA lines inside a verse, a chorus line sung twice) is common in sound songs. M3 says it costs where the section already returns often, and helps where the section returns rarely. CARRY_SCALES reads both cases. If the writer's kept sides add inner repetition to often-returning sections more often than they remove it, M3 is wrong at P1.

## Standing
M3 claims to rank, but by a small amount, and almost all of its effect is at the shortest scale. It rests wholly on M1 and M2's axioms plus C1; if M2 falls, M3 falls with it.

## Mended 15 Dec, after test songs' check (`M3_CHECK.md`, 10:07), before any reading
- **A, taken:** the law is "every scale near n*", not "repetition at one level". The title, the written-first line, steps 3 and 4, the law and the plain prediction are reworded above. CARRY_SCALES already read it rightly, so no code changes.
- **B, taken:** averaging the 2-, 4- and 8-bar scales gives a section's lines two votes (the 2- and 4-bar slots both read line-length material in a form of 2-bar lines). This is stated as a limit of the mean, chosen before reading, not reweighted now.
