# RULE: is time away paid, in the set's own terms? (research vectors, 19 Dec 13:55 ET, before the run)
**A named gap ("time away is cheap"), put as a scaling argument and then a bare-path check.** core at be156c00, one stream, notes of 1 s, H = 4 s. No song or mark.

**The argument, to leading order:**
- One journey: the stream stands at z for L seconds, then comes home, in a song of fixed length T.
- What is paid at the return is the held store: the deviation weighted by the fade, ∫ z·k ≈ z·2√(HL) for L ≫ H. Its worth goes as (z√(HL))^p.
- The effort is z²·L.
- So Q ∝ (W/T)/(C/T)^(p/2) ∝ z^p (HL)^(p/2) / (z²L)^(p/2) = H^(p/2): **independent of both z and L.**
- So a journey of 8 s and one of 64 s read the same: staying away is neither paid nor charged.

**Bare path:** T = 128 s at home (0), with one stay at height 1 for L seconds starting at 16 s, then home. Lines of 8 s, sections of 64 s. φ none. L = 2, 4, 8, 16, 32, 64.

**Expected:**
- TA1. For L ≥ 8 (well past H), Q varies by less than 15 percent across L.
- TA2. For L of 2 and 4 (at or under H), Q is lower; the journey is too short to be held.

**False if** Q rises or falls with L by more than 15 percent between 8 and 64 (then time away *is* priced by the set, and the gap is misnamed).
