"""Early (anticipation) against late (delay) for stressed syllables, line-initial
syllables excluded from 'late'.  Run: python3 run_early_late.py -> results_early_late.json"""
import json
from aligner import run
BASE = dict(gamma=0.5, alpha=0.5, lam_D=0.5, T=0.3)
rows = []
for metre, rho, bpms in [('3/4', 2.33, [90, 180]), ('6/8', 3.3, [60, 110]), ('4/4', 3.2, [90, 150])]:
    for w in [111.0, 160.0]:
        for bpm in bpms:
            for kind in ['trochaic', 'mixed']:
                r = run(metre, kind, rho, bpm, nlines=250, w=w, **BASE)
                rows.append(r)
                print(metre, kind, w, bpm, 'ant', r['anticipation_share'], 'late', r['delay_share'],
                      'E/(E+L)', r['early_over_early_plus_late'])
json.dump(rows, open('results_early_late.json', 'w'), indent=1)
