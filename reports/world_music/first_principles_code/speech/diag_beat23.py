"""Diagnose why stressed syllables land on beat 2 or beat 3 of 3/4 (mixed English).
Run: python3 diag_beat23.py"""
import numpy as np, collections
from aligner import make_line, align, RNG
ctx = collections.Counter(); tot = collections.Counter()
for _ in range(1500):
    pat = make_line('mixed', RNG); bars = max(2, int(round(len(pat) / 2.33)))
    on, _ = align(pat, '3/4', bars, 100, gamma=0.5, alpha=0.5, w=60.0, lam_D=0.5, T=0.3)
    for i, (s, p) in enumerate(zip(pat, on)):
        if not s: continue
        slot = p % 6
        lab = {0: 'b1', 2: 'b2', 4: 'b3'}.get(slot, 'off')
        tot[lab] += 1
        if lab in ('b2', 'b3'):
            prev = pat[i-1] if i > 0 else '#'; nxt = pat[i+1] if i+1 < len(pat) else '#'
            ctx[(lab, f"{prev}S{nxt}", 'final' if i == len(pat)-1 else ('initial' if i == 0 else 'mid'))] += 1
print(tot)
for k, v in ctx.most_common(20): print(k, v)
