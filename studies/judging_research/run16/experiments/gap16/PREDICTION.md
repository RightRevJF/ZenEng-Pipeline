# gap16: two engine gaps never tested against uptake (estimates)

Written before any outcome is read this pass. Rules: ../../chair.md (part 2, tweak B: both sources).

**Features** (run 15's grammar, song values from common15.tables()):
- G1 inf_nr_rmp: rhythm repeating more than pitch (share of rhythm symbols that repeat after striking out repeated runs, minus the same for pitch; features15). Real hits +0.125, the engine 0.000. **Prediction β = +0.02.**
- G2 walk_area: the signed area of the melody's path (negative = rise then fall, an arch; geo15). Real −0.11 (55% negative), the engine +0.04. **Prediction β = −0.02** (more arch, more uptake).

**Rows:** run 15's held-out third (md5(artist + "run15") mod 3 == 0, both sources; 5,149 rows): neither feature has been computed against an outcome on these rows (on run 15's discovery rows both were searched and stayed outside the top 12 single features, |β| under about 0.012).
**Model:** the pooled model of chair.md. SE ≈ 0.0151, power at α .00714 about 0.09: **estimates** by the rule, reported with each source alone and FIT.
**Killed (if it were counted):** the prediction outside β ± 1.96 SE; reported as "would be killed" for an estimate.
