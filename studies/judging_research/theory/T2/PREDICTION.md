# T2a to T2c, the small fixed core, as judging research runs them (rule file, 12 Dec 2026, before any conservation is read)

**Mantra: engine checked** (research vectors' page `reports/research_vectors/T2_the_small_fixed_core.md` at 868edc4c, blob 82bf22ea, which sets the definitions, predictions and kill rules and which this file does not amend; test songs' `studies/t2_core/core.py` on main at 39cebed4, blob 2f9d9fb0, and its `ALIGN_RULES.md`, blob ab38766a; `coord/ORDER_theory_track.md`; the arena brainstorm's round-2 warnings as `studies/t2_core/DATA.md` lists them); **goal** (know from the notes alone that the music works: here, whether the room's sentence "a great song fixes a small, unmistakable core and leaves the rest open" holds as mathematics on tune families); **mathematics first** (this file and `t2_run.py` are committed and pushed before `core.py` is run on any MTC version; nothing has been aligned or read).

## What is run, on what
- **Data:** MTCFeatures 1.1 (Van Kranenburg; Zenodo 3551003), `MTC-FS-INST-2.0_sequences-1.1.jsonl.gz`, md5 2c5ef01870e9e202df392fed5b34b061 (checked on download), CC BY-NC-SA 3.0, held outside the repository at `/home/claude/corp/mtc`. 18,109 pieces against the page's 18,618: **the 509 missing are not accounted for**, and every result says so.
- **Conservation:** `core.py run`, unchanged, from the blob pinned above (the runner checks the hash and refuses otherwise). Per test songs' count: 239 families of 8 or more, 3,616 versions. Its output goes outside the repository.
- **Order, as the page says:** T2a, then T2b, then T2c, **stopping at the first kill**. T2d is not run in this pass; it gets its own rule file (its model's features, the held-out split and the retrieval check fixed in writing) before it is run, and only if T2a to T2c are not killed.

## T2a, structure (counted test 1)
- **Per family:** the real S is the mean over its 20 draws of S = κ + λ (core C ≥ 0.8, loose C ≤ 0.4, over the medoid's sites, C read against the draw's other 7 versions).
- **The null, as the page says:** each version keeps its number of changed sites, scattered at random. In each draw, each row of the 7 × n matrix c is permuted independently; C, κ, λ and S are recomputed; S is averaged over the 20 draws. **999 null replicates a family**, numpy generator seeded by the first 8 hex digits of md5("T2a:" + family).
- A family **is sharper than its null** when its real S is greater than the 95th percentile of its 999 null S (numpy's default percentile).
- **Verdict (the page's):** predicted if the share of families sharper than the null is **70% or more**; **killed if under 60%**; between, "short of prediction, not killed".
- Beside it (not counted): each family's empirical p, (1 + replicates with null S ≥ real S) / 1000; the medians of real κ, λ, μ, S and of the null's.

## T2b, what the core holds (counted test 2; run only if T2a is not killed)
- Each (family, draw) is a stratum; its sites are split core (C ≥ 0.8) or not. **Mantel–Haenszel odds ratio** over all strata that hold both kinds, for phrase-final sites (`phrase_final`) and for downbeats (`downbeat`) against the other sites. First after the pickup is reported, not counted (the page's kill names the first two).
- Beside each: a 95% interval from 1,000 bootstrap resamples of families (seed 20261212).
- **Verdict (the page's):** predicted if **both are 1.5 or more**; **killed if both are under 1.2**; otherwise "short of prediction, not killed".

## T2c, the link to spread (counted test 3; run only if T2a and T2b are not killed)
- Per family: S (as T2a), log family size (all versions after core.py's step 1; never in the measure), median medoid length in notes.
- **Partial Spearman:** ranks of S and of family size, each with the rank of length regressed out by least squares; the Pearson correlation of the residuals; p two-sided from t with N − 3 degrees of freedom.
- **Verdict (the page's):** predicted at **+0.15 or more with p < .01**; **killed under +0.10 or at p ≥ .01**; between, "short of prediction, not killed".

## K, alpha, power
- K = 3 counted tests here; alpha = .05/3 = .0167 is printed beside every p. **The page's thresholds decide each verdict**; where the page sets p < .01 (T2c) that is stricter than alpha and stands.
- **Power, by run 15's rule** (SE about 0.011 × √(9,588/N)): T2c at N = 239 has SE about 0.070; at a true +0.15 the chance of p < .01 is about 0.33, so it is counted (0.2 or more). T2a: with a true share of 70%, the share's SE is about 0.03 and a fall below 60% has odds under 1 in 1,000; counted. T2b reads thousands of sites a kind; counted. A realised N other than 239 is reported and the power recomputed from it.

## What a result can and cannot carry (written now)
- **T2a's null is broken by any difference between sites,** including the dull one the round-2 room named: a note on a downbeat or at a phrase end is kept for metrical reasons, and c itself asks for the same weight class. So T2a passing says conservation differs from site to site more than chance; it does not by itself show a two-kind (bimodal) core, and it says nothing about greatness. Failing it would be strong: the sites would be exchangeable.
- **T2b passing is the songwriter's prior and the dull reason at once;** it cannot tell them apart.
- **T2c's outcome is a field-collection count** in one Dutch archive (collectors' effort, region and decade), not uptake by listeners; a pass is a lead about folk song, not about pop.
- Every family is a seen family once read; nothing here touches our own songs, the bench or the engine.
- Run once. If code does not do what this file says, the first run is kept, a committed file names the run of record, the code is fixed to this file, and both runs are reported.
