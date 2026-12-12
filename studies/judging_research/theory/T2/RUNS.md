# T2, which run is of record (declared 12 Dec 2026, after run 1 was read and before run 2)

**Run 1** (t2_run.py at 57c9d580, core.py as pinned, blob 2f9d9fb0), kept and reported:
- T2a: 225 of 239 families (94%) sharper than their null; median S 0.47 (κ 0.16, λ 0.28, μ 0.53), null median S 0.27. Predicted by the rule.
- T2b: phrase-final OR 0.96 (95% 0.84 to 1.08), downbeat OR 0.99 (0.90 to 1.09): both under 1.2, **killed by the rule**. First after the pickup 7.38 (5.64 to 9.84), not counted. T2c not run.

**The fault, found reading run 1's sites (not its outcome):** in all 284,847 sites the "other beat" class never occurs (off-beat 75%, downbeat 25%). ALIGN_RULES step 3 says other beat = on a beat, `beatfraction` 0. In MTCFeatures 1.1 `beatfraction` is the note's **length** in beats ('1', '1/2', '3/4'); the onset's place within its beat is `beat_fraction_str` ('0' on a beat). So core.py read every non-downbeat note as off-beat, and the page's three weight classes were two. The alignment's costs and c's "same weight class" were read on two classes, not three. `downbeat` (beatstrength 1) and `phrase_final` were read right.

**Run 2 is of record:** `core_fixed.py` is core.py with that one field changed (diff: the docstring and one line), selftest 6 of 6; `run2.py` runs it and then t2_run.py's tests unchanged, on the same file, stopping at the first kill. Both runs are reported in RESULT.md. core.py on main is test songs' code and is not touched here; the fix is offered to them.
