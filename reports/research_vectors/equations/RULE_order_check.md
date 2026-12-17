# RULE for the order check of EQUATIONS part 9, falsifier 1 (written 17 Dec, 19:00 ET, before the run)

**Why it is needed.** The tune-only listener of `jmel2.py` read the retrograde and 2 of 3 re-dealings at or above the tune. That listener lacks what part 1 of EQUATIONS gives the listener: the metre and the place in the form. This check builds that part of Q as part 1 specified it, and reads the same probes once.

**The listener Q_full** (`jmel3.py`) is jmel2's listener with two additions, no others:
1. **Metre in the style.** Each note has a position in its 2-bar unit (quarter notes, 8 positions). The style's pitch profile is sharpened at strong positions: P(pc | key, prev, pos) ∝ PROF[key][pc]^γ(pos) · PROX(interval).
   - γ = 1 + 2·w(pos), with w taken from PATH's 4/4 metric weights scaled so the downbeat is 1: positions 0 and 4 (downbeats) w = 1; 2 and 6 w = 0.4; 1, 3, 5 and 7 w = 0.13.
   - The unit's last note (position 7) also gets γ = 3: the style knows that 2-bar units close (Huron 2006).
2. **Place in the form in the song model.** The song's own contexts (orders 1 to 4) are kept separately for each of the 8 positions, and blended with the position-free counts by the same escape (κ = 0.5).

**Constants unchanged:** τ = 64 notes, κ = 0.5, ρ = 1/32, W = 2, σ = 2 semitones.

**Probes:** the same, with the same seeds as `jmel2.py` (the tune, the retrograde, re-dealings 0 to 2, the vamp, one phrase ×8, 6 wrong notes, random in key).

**Expectation:**
- the tune reads above the retrograde and above each of the three re-dealings;
- the vamp and one phrase ×8 fall to about 0 in their second halves;
- wrong notes and random notes read below 0.

**Verdict:**
- If the tune is above all four reorderings, falsifier 1 is answered on the tune alone for this tune, and on nothing more.
- If not, falsifier 1 stands for the tune-only J, and that is recorded.
- No change to Q after the reading.
