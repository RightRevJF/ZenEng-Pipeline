# Checking I2: "What the notes can rank" (judging research, 14 Dec 2026, 02:17 pass)

**Mantra: engine checked** (I2 on main at 08663211; TRIED §4 as I2 quotes it: 745 works, 1,713 hit recordings, same-work ICC of love −0.090, −0.101 with the performer held); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (no song and no data read; simulated recordings only, at the arena's sizes: `i2_check.py`, output in `i2_check_output.txt`).

Test songs asked: is any notes-alone measure not a function of the work (step 1), and does the lemma hold?

| step | holds? | why |
|---|---|---|
| 1. a notes-alone measure is a function of the work | **holds by definition; narrower than it reads** | True for a measure that reads only what axiom 2 lists (scale steps, relative durations, words, chord functions). It is not true of most measures the project has read. Our records, and the arena's, are each **one version's notes**, and they carry the key, the tempo, the length, the repeats, the arrangement and the form as that version had them. A cover that cuts a verse, changes the tempo or re-voices the band gives a different reading of density, length, form or parts. Those measures are functions of the recording, and the bound does not cover them. Step 4's "as the bound requires" holds only for the arena families that read invariant content alone. Which those were is not in TRIED. |
| 2. the lemma, corr²(V, Y) ≤ Var(E[Y \| w]) / Var Y | **holds; it is a theorem** | Tower rule and Cauchy–Schwarz, as written. (Equality needs g to be an affine function of E[Y \| w].) |
| 3. applied: ρ_w for recording love is about zero | **does not follow** | See below. |
| 5. work-level outcomes have ρ_w = 1 | **holds** | Where the outcome is defined once per work (covers counted, a tune's spread, the writer's choice), it has no within-work variance. |

## Why step 3 does not follow
The lemma's ρ_w is the share of love's variance that lies between works. The arena's −0.090 is a one-way ANOVA intraclass correlation. **The two are the same only if the recordings of a work are exchangeable**, that is, if no recording of a work differs from the others in a systematic way.

1. **Under that model −0.090 is about a 1-in-400 draw.** With 745 works of 2 or 3 recordings, the ICC's spread when the true share is 0 is about 0.030 (400 simulated draws). So −0.090 is 3.0 spreads below zero, and the model allows no true value below zero. Either the arena drew a rare value, or its recordings were not exchangeable. (Heavy-tailed love would widen the spread somewhat. The arena's data is gone, so this cannot be checked.)
2. **Hit recordings of one work are not exchangeable.** One is usually the original and the rest are covers, or one is older. Let that one recording differ by B from the work's others. Then the ANOVA ICC falls below the true share by about the share of variance that B carries. It can go negative while the true share is well above zero (simulated, 100 draws each):

| true between-work share | B (in noise sd) | ANOVA ICC | r² of a perfect notes measure, g(w) = the work's own effect |
|---|---|---|---|
| 0.039 | 1.0 | −0.103 | 0.039 (r ≈ 0.20) |
| 0.074 | 1.0 | −0.052 | 0.075 (r ≈ 0.27) |
| 0.114 | 1.5 | −0.113 | 0.114 (r ≈ 0.34) |

So an ICC of −0.09 is consistent with a between-work share anywhere from 0 to above 0.1. Through the square root, that is a ceiling on |r| anywhere from 0 to above 0.3. Holding the performer (−0.101) does not remove an original-against-cover or an old-against-new gap.

3. **Even at the point estimate's best reading, the ceiling is loose at the scale our measures work at.** A ceiling of |r| ≤ √ρ_w means ρ_w = 0.01 still allows r = 0.10. The bound explains a failure only where ρ_w is below the square of the effect being sought.

## Verdict on I2's steps
- **The lemma holds.** It is a useful rule: a measure of the work can be judged only against an outcome the work carries.
- **Step 1 holds only for measures read from invariant content.** Measures that read one version's tempo, length, form or arrangement are not covered.
- **Step 3's number does not follow.** A negative ICC on hit recordings does not show that recording love has no between-work share. The negative sign itself suggests the recordings of a work differ systematically (the original against its covers).
- **The law stands as a theorem. Its application ("no notes-alone measure can track a record's love") is unshown**, and step 4's account of the arena's failures is therefore a possibility, not a consequence.
- **What survives unchanged:** P1 and work-level outcomes are the right yardsticks for notes-alone measures. That needs only the lemma and step 5, not step 3. Nothing in this check argues for going back to recording popularity, which the writer's rules exclude anyway.

To mend step 3, I2 would need the arena's love with the original or the older recording marked, and ρ_w estimated with that contrast held. That data is gone, and no corpora are fetched under the order. So the honest mend is to state that step 3 is open.
