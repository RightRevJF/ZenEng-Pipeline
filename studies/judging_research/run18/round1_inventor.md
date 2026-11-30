# Round 1, the Inventor: room to sing it your own way

**The lesson read again.** O1 rose with each note's bits, i.e. with pitch information, which within artist runs the other way; and realness rewards a sharp peak. A cover needs the opposite: the coverer changes notes, syllables and phrasing, and the tune survives if those changes stay inside its own moves. So I score the moves a learner must store, and hold the notes fixed (or count flatness) so blandness cannot win.

**Pilot (seen, no outcome).** 300 seeded 4/4 Hooktheory clips against 300 engine sections (run 18 builds 0–59 only; test on 150+); about 70 CPU s. Code: /home/claude/scratch_inv/. Dead: singer's free energy, channel bits (troughs, ≈ 0.22); I(X;Y) − λ·loss (real 0.68, engine 0.71).

**R1. Room for slips (lead).** Objective M = distinct pitch transitions (what an ear-learner stores). Neighbourhood: one-note slips ±1, ±2. ROOM = share of slips adding no new transition. Drone 0; random ≈ 0. Pilot: hits 0.208, engine 0.300.
- *Notes:* hits − engine −9 ± 4 points (the engine is more forgiving).
- *Within artist:* +0.015 per SD; +0.020 with inf_Hpc and unison_share held. ROOM rises with pitch-class entropy (ρ +0.37), so holding it should grow the effect: not "less pitch information" renamed.

**R2. Least travel for its notes.** Objective total |interval|; neighbourhood: swaps of two notes 1 or 2 apart (notes fixed); score = share of swaps that lengthen travel. Sung chains shrink intervals; a tune at its own motor minimum survives the next singer. Pilot 0.667 against 0.630.
- *Notes:* +4 ± 3 points. *Within artist:* +0.010 per SD (ρ with unison_share +0.40).

**R3 (strange). Pitch locked, rhythm free.** Covers keep the pitch order and re-phrase the rhythm. LOCK = BIG − RBIG: BIG = percentile of M among those swaps; RBIG the same on rhythm symbols (durations swapped). Pilot: BIG 0.810 against 0.655 (shuffled 0.49); LOCK +0.14 against −0.03 (AUC 0.70), |ρ| ≤ 0.17 with plain features.
- *Notes:* LOCK +15 ± 6 points; BIG +14 ± 5, every engine song below the real median.
- *Within artist:* LOCK +0.010 per SD; BIG alone ≈ 0 (−0.005; a sharp, realness-type peak). BIG positive would refute my "room" story.

**Cost.** About 1.2 ms a melody for all four; 14,700 clips + 5,800 Lakh songs (≤ 8 windows; skyline ≈ 2.4 ms a file) ≈ 1.5 CPU minutes.

```python
import numpy as np, collections
def ioi_sym(ns):                                   # ns = [(on, dur, pitch)], sorted, top note per onset, first 60
    on = np.array([o for o,_,_ in ns], float); g = np.diff(on); g = np.append(g, np.median(g)); g = np.where(g <= 0, 1e-3, g)
    return np.round(np.log2(g/np.median(g)), 2)
def M(x): return len(set(zip(list(x[:-1]), list(x[1:]))))     # distinct transitions
def travel(x): return float(np.abs(np.diff(x)).sum())
def swaps(x):                                      # positions 1 or 2 apart, values differ
    for d in (1, 2):
        for k in range(len(x)-d):
            if x[k] != x[k+d]: y = x.copy(); y[k], y[k+d] = y[k+d], y[k]; yield y
def pct_low(f, x):                                 # share of neighbours strictly worse (higher), ties half
    v0 = f(x); v = np.array([f(y) for y in swaps(x)])
    return np.nan if len(v) == 0 else float((v > v0).mean() + 0.5*(v == v0).mean())
def ROOM(p):
    x = list(p); E0 = collections.Counter(zip(x[:-1], x[1:])); m0 = len(E0); ok = n = 0
    for k in range(len(x)):
        for d in (-2, -1, 1, 2):
            E = E0.copy()
            for e, f in ([((x[k-1], x[k]), (x[k-1], x[k]+d))] if k > 0 else []) + ([((x[k], x[k+1]), (x[k]+d, x[k+1]))] if k < len(x)-1 else []):
                E[e] -= 1; E[f] += 1
                if E[e] == 0: del E[e]
            n += 1; ok += len(E) <= m0
    return ok/n
p = np.array([q for _,_,q in ns]); r = ioi_sym(ns)
R1 = ROOM(p); R2 = pct_low(travel, p); BIG = pct_low(M, p); RBIG = pct_low(M, r); LOCK = BIG - RBIG
# song value = mean over clips (Hooktheory) or over <= 8 consecutive 32-beat windows (Lakh), as in peak17
```
