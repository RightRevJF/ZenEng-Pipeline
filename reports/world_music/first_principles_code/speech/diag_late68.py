"""Where do 'late' (beat empty, stress one eighth after) settings arise in 6/8 trochaic text?
Run: python3 diag_late68.py"""
import collections
from aligner import make_line, align, tally, RNG
import numpy as np
c = collections.Counter()
for _ in range(600):
    pat = make_line('trochaic', RNG); x = len(pat) / 3.3
    bars = max(2, int(round(x)))
    on, sh = align(pat, '6/8', bars, 70, gamma=0.5, alpha=0.5, w=111.0, lam_D=0.5, T=0.3)
    for r in tally('6/8', pat, on, sh):
        if r['stress'] and r['late']:
            c[('first' if r['first'] else 'last' if r['last'] else 'mid', r['slot'] + 1)] += 1
        if r['stress'] and r['ant']:
            c[('ANT', 'first' if r['first'] else 'last' if r['last'] else 'mid', r['slot'] + 1)] += 1
print(sorted(c.items(), key=lambda kv: -kv[1]))
