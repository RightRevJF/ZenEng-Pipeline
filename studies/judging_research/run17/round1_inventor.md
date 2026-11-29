# Round 1, the Inventor: the song as an attractor of singing by ear

Every culture passes songs by ear, and a mishearing is mostly a small step, one or two semitones. My objectives ask whether a melody's own context pulls each slip back. No covers, no genre values. The floor against blandness: a note earns only the bits it carries, so a drone scores 0.

**Pilot, seen (no outcome).** 300 Hooktheory 4/4 clips, 300 engine sections (24+ notes, first 60; run 17 builds, songs 50 to 61); 2.5 CPU minutes. Two candidates died:
- A leaky ear (causal self-cloze, 3 s half-life) gave +10.3 points, the same as with unlimited memory (+10.0). Memory adds nothing.
- Predictive information rate (P11-2 as a peak) is no peak: real songs score 0.435, below a coin flip.

```
shared: p = pitches (first 60 notes); edits = every note +-1, +-2 that changes an interval (clip +-12)
r = clip(round(2*log2(IOI/median IOI)), +-6); last IOI = median; percentile = share of edits strictly worse, ties half
leave-one-out cloze on a symbol x_k with neighbours a = x_{k-1}, b = x_{k+1} (ends = a marker), V = 25:
  P(x)     = (U_-k(x) + 0.5) / (L - 1 + 12.5)
  P(x|a)   = (B_-k(a,x) + P(x)) / (Bc_-k(a) + 1)
  P(x|a,b) = (T_-k(a,x,b) + P(x|a)) / (C_-k(a,b) + 1)
restored_k = 1 if P(x_k|a,b) > max over substitutes P(s|a,b), 0.5 if tied, else 0
A(x; subs) = mean_k [ -log2 P(x_k) * restored_k ]            # bits a listener's slip would get back
code: /tmp/claude-0/-home-claude-zeneng-pipeline/b767866a-3503-598e-b6d3-7c3e0253dddd/scratchpad/inv17/pilot2.py att(); pilot.py (E1, E2)
```

**O1. The pitch attractor (lead).** A(p; p_k ±1, ±2), on one-note edits. Pilot: real 0.777, engine 0.615, +16.2 points (bootstrap over engine songs 10.8 to 20.6). Every engine song sits below the real median; ρ with peak16's I1 only 0.42; +7.8 left with repetition, note count and I1 held; shuffled pitches 0.563.
- *Predictions, whole songs on peak16's sets:* real minus engine +8 ± 4 points (killed outside 4 to 12; peak16's whole-song gaps were about half its section-level ones). Residual after joint_rep4, n and I1: at least +3. Fresh clips against sections: +16 ± 5.
- *Within artist:* songs taken up by others sit at least 1.5 percentile points above their artist's other songs (artist-demeaned). Killed if the 95% upper bound is below +1.5.

**O2. The rhythm attractor.** A(r; r_k ± 2), on one-rhythm edits (one IOI doubled or halved). Pilot: real 0.593, engine 0.678. The engine's rhythms restore themselves better.
- *Predictions:* whole songs, real minus engine −5 ± 4 (killed outside −9 to −1). Within artist, no difference: killed if the 95% interval lies wholly outside ±1 point. Engine: do not tune rhythm toward self-restoration.

**O3 (strange; carries P11-5). The world's own edits.** Two arrangers' Lakh files of one song are a natural neighbourhood. Prediction: notes the second file keeps were restored in the first file's skyline more often than notes it changed, by at least 10 points (killed below +3). Within artist: the plain share restored (the mean of restored_k) is higher for covered songs by at least 1.0 point (killed if the upper bound is below 1.0).

```
O3: pairs = Lakh songs with >= 2 files (run12 canal_pilot, 159); skyline both (lakh14.skyline), best of 12 transpositions;
    align by onset (|d| <= 0.125 beat); keep pairs with >= 60% of onsets matched; 'kept' = same pitch at a matched onset
    stat = mean restored_k (file A, kept) - mean restored_k (file A, changed); both orders A/B averaged
```
