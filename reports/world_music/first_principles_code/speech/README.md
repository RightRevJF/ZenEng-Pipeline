Speech-coupling simulations for "speech_coupling.md" (research notes, 28 Nov 2026).
Outside the repository on purpose. Everything here is a model (OUR INFERENCE).

Files
- aligner.py      cost model + exact dynamic-programming aligner (min-cost or maximum-entropy sampling)
- derive.py       closed-form parts: symmetry theorem, level-premium ratio, early-entry logistic,
                  tempo thresholds, snap thresholds, motor-lead arithmetic (runs in under a second)
- run_all.py      Q1 grid and sweeps, Q2 tempo sweeps (about 15 minutes) -> results_q1.json, results_q2.json, run_all.log
- run_early_late.py  early against late syncopation with the corrected 'late' tally (about 3 minutes) -> results_early_late.json
- diag_beat23.py, diag_late68.py  diagnostics quoted in the notes
- run_all_v2_finalrule_B.log  an earlier run under a different line-end rule (kept for the record; superseded)

Rerun
  cd /home/claude/fp_sims/speech
  python3 derive.py
  python3 run_all.py > run_all.log
  python3 run_early_late.py
Seeded (numpy default_rng 20261128), so reruns reproduce the numbers.

Known limits
- results_q2.json and run_all.log carry 'delay_share' and 'early_over_early_plus_late' from before the
  'late' tally fix (a line-initial syllable was then counted late, which contaminated 6/8). Use
  results_early_late.json for those two fields. All other fields are unaffected.
- Grid is eighth notes only, so a true 4/4 Scotch snap (sixteenth + dotted eighth) is not representable;
  the 'snap' tally is the eighth + quarter short-long cell.
- Texts are synthetic stress strings; the foot-size mix for 'mixed' English is an assumption.
